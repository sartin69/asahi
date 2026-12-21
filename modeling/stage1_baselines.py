"""WarNarrative Stage 1: traditional ML baselines (TF-IDF + logistic regression / linear SVM).

IMPORTANT CAVEAT: the labels are ASSISTANT DRAFTS that the user approved after a skim
(2026-12-20), not independent human gold. Scores measure how well a model reproduces
the draft annotation, not agreement with human coders.

Tasks
  A. Paragraph themes (8 binary labels, multi-label)
  B. Paragraph rhetorical features (8 binary labels, multi-label)
  C. Paragraph primary narrative role (6-way; Mixed/Uncertain excluded), text only
     vs text + relative position in the article
  D. Article war focus (codebook v0.3, 4-way) and thematic relevance (4-way)

Leakage control: 5-fold cross-validation grouped by ARTICLE (no article's paragraphs
appear in both train and test). Fold assignment is fixed (seed 42) and saved, so later
stages reuse the same splits. TF-IDF is fit inside each training fold only.

Input : outputs/full_corpus_annotation/draft_annotations_current.jsonl
Output: modeling/results/stage1_*  and modeling/splits/article_folds.csv
Usage : python modeling/stage1_baselines.py   (needs scikit-learn, numpy, scipy)
"""
import csv
import hashlib
import json
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.sparse import hstack, csr_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_recall_fscore_support, accuracy_score, confusion_matrix
from sklearn.svm import LinearSVC

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "outputs" / "full_corpus_annotation" / "draft_annotations_current.jsonl"
RES = ROOT / "modeling" / "results"
SPL = ROOT / "modeling" / "splits"
SEED, K = 42, 5
ROLES = ["Opening / Framing", "Narrative Development / Evidence", "Lived Reality of Violence / Suffering",
         "Reflection / Interpretation", "Message / Present Relevance", "Other"]
LEVELS = ["Central", "Substantial", "Secondary", "Incidental"]


def tfidf():
    return TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_df=0.9, sublinear_tf=True, strip_accents="unicode")


def models():
    return {
        "logreg": lambda: LogisticRegression(max_iter=2000, class_weight="balanced", C=4.0),
        "linsvm": lambda: LinearSVC(class_weight="balanced", C=0.5),
    }


def position_features(pos):
    # relative position bins (deciles) plus first/last flags
    out = np.zeros((len(pos), 12))
    for i, (idx, n) in enumerate(pos):
        rel = (idx - 1) / max(n - 1, 1)
        out[i, min(int(rel * 10), 9)] = 1
        out[i, 10] = idx == 1
        out[i, 11] = idx == n
    return csr_matrix(out * 3.0)


def cv_predict(texts, y, folds, make, extra=None):
    pred = np.empty(len(y), dtype=object)
    for f in range(K):
        tr, te = folds != f, folds == f
        v = tfidf()
        Xtr, Xte = v.fit_transform(texts[tr]), v.transform(texts[te])
        if extra is not None:
            Xtr, Xte = hstack([Xtr, extra[tr]]).tocsr(), hstack([Xte, extra[te]]).tocsr()
        m = make()
        if len(set(y[tr])) < 2:
            pred[te] = y[tr][0]
            continue
        m.fit(Xtr, y[tr])
        pred[te] = m.predict(Xte)
    return pred


def main():
    sha = hashlib.sha256(SRC.read_bytes()).hexdigest()
    recs = [json.loads(l) for l in SRC.open(encoding="utf-8")]
    arts = {r["article_id"]: r for r in recs if r["record_type"] == "article"}
    paras = sorted((r for r in recs if r["record_type"] == "paragraph"), key=lambda r: (r["article_id"], r["paragraph_index"]))
    nparas = Counter(p["article_id"] for p in paras)

    # Fixed article-level folds
    ids = sorted(arts)
    rng = random.Random(SEED)
    rng.shuffle(ids)
    fold_of = {a: i % K for i, a in enumerate(ids)}
    SPL.mkdir(parents=True, exist_ok=True)
    RES.mkdir(parents=True, exist_ok=True)
    with (SPL / "article_folds.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["article_id", "fold"])
        for a in sorted(arts):
            w.writerow([a, fold_of[a]])

    ptext = np.array([p["text"] for p in paras], dtype=object)
    pfold = np.array([fold_of[p["article_id"]] for p in paras])
    rows, summary = [], {}

    # A/B multi-label
    for task, field in (("themes", "theme_labels"), ("features", "rhetorical_feature_labels")):
        keys = list(paras[0][field])
        for mname, make in models().items():
            f1s, Y, P = [], [], []
            for k in keys:
                y = np.array(["Yes" if p[field].get(k) == "Yes" else "No" for p in paras], dtype=object)
                pr = cv_predict(ptext, y, pfold, make)
                yb, pb = (y == "Yes").astype(int), (pr == "Yes").astype(int)
                p_, r_, f_, _ = precision_recall_fscore_support(yb, pb, average="binary", zero_division=0)
                rows.append({"task": task, "model": mname, "label": k, "support_yes": int(yb.sum()), "n": len(yb),
                             "precision": round(p_, 3), "recall": round(r_, 3), "f1": round(f_, 3),
                             "majority_baseline_f1": 0.0})
                f1s.append(f_); Y.append(yb); P.append(pb)
            Y, P = np.array(Y).T, np.array(P).T
            summary[f"{task}/{mname}"] = {"macro_f1": round(float(np.mean(f1s)), 3),
                                          "micro_f1": round(f1_score(Y, P, average="micro"), 3)}
            print(task, mname, summary[f"{task}/{mname}"], flush=True)

    # C roles
    keep = np.array([p["primary_role"] in ROLES for p in paras])
    yrole = np.array([p["primary_role"] for p in paras], dtype=object)[keep]
    rt, rf = ptext[keep], pfold[keep]
    pos = position_features([(p["paragraph_index"], nparas[p["article_id"]]) for p in paras])[np.where(keep)[0]]
    maj = Counter(yrole).most_common(1)[0][0]
    summary["roles/majority"] = {"macro_f1": round(f1_score(yrole, [maj] * len(yrole), average="macro", labels=ROLES, zero_division=0), 3),
                                 "accuracy": round(accuracy_score(yrole, [maj] * len(yrole)), 3)}
    role_cm = None
    for mname, make in models().items():
        for variant, extra in (("text", None), ("text+position", pos)):
            pr = cv_predict(rt, yrole, rf, make, extra)
            p_, r_, f_, s_ = precision_recall_fscore_support(yrole, pr, labels=ROLES, zero_division=0)
            for lab, a, b, c, d in zip(ROLES, p_, r_, f_, s_):
                rows.append({"task": f"roles[{variant}]", "model": mname, "label": lab, "support_yes": int(d), "n": len(yrole),
                             "precision": round(a, 3), "recall": round(b, 3), "f1": round(c, 3), "majority_baseline_f1": ""})
            nonother = yrole != "Other"
            key = f"roles[{variant}]/{mname}"
            summary[key] = {"macro_f1": round(f1_score(yrole, pr, labels=ROLES, average="macro", zero_division=0), 3),
                            "accuracy": round(accuracy_score(yrole, pr), 3),
                            "macro_f1_excluding_Other": round(f1_score(yrole[nonother], pr[nonother], labels=ROLES[:5], average="macro", zero_division=0), 3)}
            print(key, summary[key], flush=True)
            if mname == "logreg" and variant == "text+position":
                role_cm = confusion_matrix(yrole, pr, labels=ROLES).tolist()

    # D article level
    by_art = {}
    for p in paras:
        by_art.setdefault(p["article_id"], []).append(p["text"])
    aids = sorted(arts)
    atext = np.array([arts[a]["headline"] + "\n" + "\n".join(by_art[a]) for a in aids], dtype=object)
    afold = np.array([fold_of[a] for a in aids])
    for target in ("war_focus", "thematic_relevance"):
        y = np.array([arts[a].get(target, "") for a in aids], dtype=object)
        maj = Counter(y).most_common(1)[0][0]
        summary[f"{target}/majority"] = {"macro_f1": round(f1_score(y, [maj] * len(y), average="macro", labels=LEVELS, zero_division=0), 3),
                                         "accuracy": round(accuracy_score(y, [maj] * len(y)), 3)}
        for mname, make in models().items():
            pr = cv_predict(atext, y, afold, make)
            within1 = np.mean([abs(LEVELS.index(a) - LEVELS.index(b)) <= 1 for a, b in zip(y, pr)])
            p_, r_, f_, s_ = precision_recall_fscore_support(y, pr, labels=LEVELS, zero_division=0)
            for lab, a, b, c, d in zip(LEVELS, p_, r_, f_, s_):
                rows.append({"task": target, "model": mname, "label": lab, "support_yes": int(d), "n": len(y),
                             "precision": round(a, 3), "recall": round(b, 3), "f1": round(c, 3), "majority_baseline_f1": ""})
            summary[f"{target}/{mname}"] = {"macro_f1": round(f1_score(y, pr, labels=LEVELS, average="macro", zero_division=0), 3),
                                            "accuracy": round(accuracy_score(y, pr), 3),
                                            "within_one_level": round(float(within1), 3)}
            print(target, mname, summary[f"{target}/{mname}"], flush=True)

    meta = {"source": str(SRC.relative_to(ROOT)), "source_sha256": sha, "articles": len(arts), "paragraphs": len(paras),
            "role_paragraphs_used": int(keep.sum()), "role_excluded_mixed_uncertain": int((~keep).sum()),
            "cv": f"{K}-fold grouped by article, seed {SEED}", "label_status": "Assistant drafts, skim-approved by user; not independent human gold",
            "python": sys.version.split()[0]}
    import sklearn
    meta["sklearn"] = sklearn.__version__
    (RES / "stage1_metrics.json").write_text(json.dumps({"meta": meta, "summary": summary, "role_confusion_logreg_text+position": {"labels": ROLES, "matrix": role_cm}}, indent=2), encoding="utf-8")
    with (RES / "stage1_per_label.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    print("done", RES)


if __name__ == "__main__":
    main()
