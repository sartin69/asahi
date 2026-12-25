"""Stage 6: evidence. Can the models point to the text behind a prediction, and is that
evidence FAITHFUL (does the prediction really depend on it)?

Annotated evidence in this dataset is paragraph-level (sentence spans were never narrowed),
so evidence is evaluated at the paragraph level.

A. Evidence selection for an article's war focus.
   The model's evidence = the paragraphs with the highest paragraph-level war-theme probability
   (frozen encoder, Stage 2b, and fine-tuned, Stage 2).
   It is compared with the annotated evidence paragraphs (war_focus_evidence_ids):
   precision@3 and recall/F1 of the selected set (paragraphs above the tuned threshold).

B. Faithfulness (ERASER-style tests, DeYoung et al. 2020) of an article war-focus model that
   reads TEXT: the Stage 1 TF-IDF + logistic regression, trained out-of-fold.
   For each held-out article and its predicted class c, three evidence sets of k = 3 paragraphs:
     * model evidence: the paragraphs whose removal lowers p(c) the most (occlusion importance)
     * annotated evidence: the approved war-focus evidence paragraphs (up to 3)
     * random paragraphs
   comprehensiveness = p(c | article) - p(c | article without the set)   (higher = the set matters)
   sufficiency       = p(c | article) - p(c | the set alone)              (lower = the set is enough)
   Model evidence is faithful if it beats random on both. We also report how often the model's
   top-3 occlusion paragraphs are annotated evidence paragraphs.

C. Edge evidence: for each article's top-ranked predicted links (Stage 4), the two endpoint
   paragraphs ARE the evidence; Stage 4's ranking metrics measure how often they are annotated.

Outputs: modeling/results/stage6/{metrics.json, article_evidence.csv}
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
from stage5_article import load_oof  # noqa: E402

K_EV = 3


def tfidf():
    return TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_df=0.9, sublinear_tf=True, strip_accents="unicode")


def evidence_selection(arts, by, oof, war_j, rows=None):
    """Model evidence = the 3 paragraphs with the highest war-theme probability; compared with
    the annotated war-focus evidence paragraphs."""
    sid_ix = {s: i for i, s in enumerate(oof["sid"])}
    p_at3, sel_tp, sel_fp, sel_fn = [], 0, 0, 0
    for a in sorted(by):
        ps = by[a]; sids = [p["segment_id"] for p in ps]
        war_p = np.array([oof["themes"][sid_ix[s], war_j] for s in sids])
        war_pred = np.array([oof["theme_pred"][sid_ix[s], war_j] for s in sids])
        gold = set(arts[a].get("war_focus_evidence_ids") or [])
        order = np.argsort(-war_p); top = [sids[i] for i in order[:K_EV]]
        if gold:
            p_at3.append(np.mean([s in gold for s in top]))
        chosen = {s for s, f in zip(sids, war_pred) if f}
        sel_tp += len(chosen & gold); sel_fp += len(chosen - gold); sel_fn += len(gold - chosen)
        if rows is not None:
            rows[a] = {"article_id": a, "war_focus": arts[a].get("war_focus", ""), "model_evidence_top3": " | ".join(top),
                   "model_war_prob": " | ".join(f"{war_p[i]:.2f}" for i in order[:K_EV]), "annotated_evidence": " | ".join(sorted(gold))}
    prec = sel_tp / max(sel_tp + sel_fp, 1); rec = sel_tp / max(sel_tp + sel_fn, 1)
    return {"precision_at_3": round(float(np.mean(p_at3)), 3), "articles_with_annotated_evidence": len(p_at3),
            "selected_set_precision": round(prec, 3), "selected_set_recall": round(rec, 3),
            "selected_set_f1": round(2 * prec * rec / max(prec + rec, 1e-9), 3)}


def main():
    arts, paras, _, fold_of = C.load()
    tk = C.theme_keys(paras)
    war_j = tk.index("theme_war_armed_conflict")
    by = C.by_article(paras)
    aids = sorted(by)
    rng = np.random.default_rng(0)
    rows = {}
    # ---- A: evidence selection from paragraph war-theme probabilities (both paragraph models)
    sel_frozen = evidence_selection(arts, by, load_oof("minilm-frozen"), war_j, rows)
    sel_ft = evidence_selection(arts, by, load_oof("deberta-v3-xsmall"), war_j)
    # ---- B: faithfulness of a text model, out-of-fold
    y = np.array([arts[a]["war_focus"] for a in aids]); folds = np.array([fold_of[a] for a in aids])
    texts = {a: [p["text"] for p in by[a]] for a in aids}
    res = {n: {"comp": [], "suff": []} for n in ("model", "annotated", "random")}
    occl_hit, agree, cls_of = [], [], []
    for k in range(C.K):
        tr = [a for a, f in zip(aids, folds) if f != k]; te = [a for a, f in zip(aids, folds) if f == k]
        vec = tfidf().fit([" ".join(texts[a]) for a in tr])
        clf = LogisticRegression(max_iter=2000, class_weight="balanced", C=4.0).fit(vec.transform([" ".join(texts[a]) for a in tr]), y[folds != k])
        for a in te:
            t = texts[a]; n = len(t)
            if n <= 2 * K_EV:
                continue
            P = lambda keep: clf.predict_proba(vec.transform([" ".join(t[i] for i in keep) or " "]))[0]  # noqa: E731
            full = P(range(n)); c = int(full.argmax())
            loo = np.array([full[c] - P([j for j in range(n) if j != i])[c] for i in range(n)])
            sets = {"model": list(np.argsort(-loo)[:K_EV]),
                    "annotated": [i for i, p in enumerate(by[a]) if p["segment_id"] in set(arts[a].get("war_focus_evidence_ids") or [])][:K_EV],
                    "random": list(rng.choice(n, K_EV, replace=False))}
            for name, S in sets.items():
                if not S:
                    continue
                res[name]["comp"].append(full[c] - P([j for j in range(n) if j not in S])[c])
                res[name]["suff"].append(full[c] - P(S)[c])
            gold = set(arts[a].get("war_focus_evidence_ids") or [])
            if gold:
                occl_hit.append(np.mean([by[a][i]["segment_id"] in gold for i in sets["model"]]))
            agree.append(clf.classes_[c] == arts[a]["war_focus"]); cls_of.append(clf.classes_[c])
            rows[a]["text_model_pred"] = clf.classes_[c]
            rows[a]["text_model_evidence_top3"] = " | ".join(by[a][i]["segment_id"] for i in sets["model"])
        print("fold", k, flush=True)
    metrics = {
        "A_evidence_selection": {
            "frozen_encoder": sel_frozen, "fine_tuned": sel_ft,
            "note": "Model evidence = the 3 paragraphs with the highest war-theme probability (rows of article_evidence.csv use the frozen encoder, the better theme model). Annotated war-focus evidence = paragraphs labelled with the war theme, so this also measures war-paragraph detection.",
        },
        "B_faithfulness_text_model": {
            "k": K_EV, "articles": len(agree), "text_model_accuracy": round(float(np.mean(agree)), 3),
            **{f"{name}_{m}": round(float(np.mean(v[m])), 3) for name, v in res.items() for m in ("comp", "suff")},
            "occlusion_top3_precision_vs_annotated": round(float(np.mean(occl_hit)), 3),
            "reading": "comp = comprehensiveness (higher = removing the set hurts the prediction), suff = sufficiency (lower = the set alone keeps the prediction). Faithful evidence beats random on both.",
            "model": "Stage 1 TF-IDF + logistic regression war-focus model, trained out-of-fold",
        },
        "label_status": "Agreement with AI-drafted, researcher-approved labels (not independent human gold)",
        "granularity": "Annotated evidence is paragraph-level; sentence spans were not narrowed, so evidence is evaluated per paragraph.",
    }
    out = C.RES / "stage6"; out.mkdir(parents=True, exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    keys = ["article_id", "war_focus", "model_evidence_top3", "model_war_prob", "annotated_evidence", "text_model_pred", "text_model_evidence_top3"]
    with (out / "article_evidence.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows.values())
    print(json.dumps(metrics, indent=1))


if __name__ == "__main__":
    main()
