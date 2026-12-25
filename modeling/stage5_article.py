"""Stage 5: predict article-level labels FROM the paragraph-level predictions.

Question: can war focus, suffering relevance and narrative suitability be explained by
what the paragraphs contain? Each article is summarised by its paragraphs' out-of-fold
predictions from Stage 2 (fine-tuned), Stage 2b (frozen encoder) or the hybrid of the two (roles
from fine-tuning, themes and features from the frozen encoder; see SOURCES):
  * per theme: mean probability, max probability, share of paragraphs predicted positive
  * per role: share of paragraphs predicted in that role
  * per rhetorical feature: share predicted positive
  * number of paragraphs
A logistic regression on these ~45 readable features is compared with Stage 1's TF-IDF
article model. Because the features have names ("share of war paragraphs"), the model's
coefficients explain each article label in terms of its paragraphs.

Same article-grouped 5 folds. Outputs: modeling/results/stage5/{metrics.json, predictions.csv,
coefficients.csv, model_full.json}
"""
import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

TARGETS = {"war_focus": C.LEVELS, "thematic_relevance": C.LEVELS,
           "narrative_suitability": ["Strong", "Partial", "Limited", "Unclear"]}


def article_features(paras, oof, tk, fk, drop=None):
    """Aggregate paragraph predictions per article. `drop` = set of segment ids to leave out."""
    sid_ix = {s: i for i, s in enumerate(oof["sid"])}
    by = C.by_article(paras)
    names = ([f"{t}:mean" for t in tk] + [f"{t}:max" for t in tk] + [f"{t}:share" for t in tk]
             + [f"role:{r}:share" for r in C.ROLE_SHORT] + [f"{f}:share" for f in fk] + ["n_paragraphs_log"])
    feats = {}
    for a, ps in by.items():
        ix = [sid_ix[p["segment_id"]] for p in ps if not drop or p["segment_id"] not in drop]
        if not ix:
            feats[a] = np.zeros(len(names)); continue
        T = oof["themes"][ix]; TP = oof["theme_pred"][ix]; R = oof["role"][ix].argmax(1); FP = oof["feat_pred"][ix]
        feats[a] = np.concatenate([T.mean(0), T.max(0), TP.mean(0), np.bincount(R, minlength=6) / len(ix), FP.mean(0), [np.log(len(ix))]])
    return feats, names


SOURCES = {  # paragraph-prediction sources compared in Stage 5
    "fine-tuned": ("deberta-v3-xsmall", "deberta-v3-xsmall"),
    "frozen": ("minilm-frozen", "minilm-frozen"),
    # Each paragraph task from the model that was better at it at PARAGRAPH level (chosen before
    # looking at article scores): roles from fine-tuning, themes/features from the frozen encoder.
    "hybrid": ("deberta-v3-xsmall", "minilm-frozen"),
}
MAIN = "hybrid"


def load_oof(model, themes_from=None):
    """Out-of-fold paragraph predictions, aligned by segment id. `themes_from` swaps in another
    model's theme and feature predictions (roles stay from `model`)."""
    d = dict(np.load(C.RES / "stage2" / model / "oof.npz"))
    if themes_from and themes_from != model:
        t = np.load(C.RES / "stage2" / themes_from / "oof.npz")
        ix = {s: i for i, s in enumerate(t["sid"])}; order = [ix[s] for s in d["sid"]]
        for key in ("themes", "feats", "theme_pred", "feat_pred"):
            d[key] = t[key][order]
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default="all", help="all, or one of: " + ", ".join(SOURCES))
    args = ap.parse_args()
    srcs = list(SOURCES) if args.source == "all" else [args.source]
    allm = {}
    for src in srcs:
        allm[src] = run(src, save=(src == MAIN or len(srcs) == 1))
    out = C.RES / "stage5"
    summary = {"main_source": MAIN if MAIN in srcs else srcs[0], "sources": {k: SOURCES[k] for k in srcs},
               **allm[MAIN if MAIN in srcs else srcs[0]],
               "comparison_macro_f1": {src: {t: m[t]["macro_f1"] for t in TARGETS} for src, m in allm.items()},
               "label_status": "Agreement with AI-drafted, researcher-approved labels (not independent human gold)"}
    (out / "metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary["comparison_macro_f1"], indent=1))


def run(src, save):
    arts, paras, _, fold_of = C.load()
    tk, fk = C.theme_keys(paras), C.feature_keys(paras)
    oof = load_oof(*SOURCES[src])
    feats, names = article_features(paras, oof, tk, fk)
    aids = sorted(arts)
    X = np.array([feats[a] for a in aids]); folds = np.array([fold_of[a] for a in aids])
    stage1 = json.loads((C.RES / "stage1_metrics.json").read_text(encoding="utf-8"))["summary"]
    metrics, preds = {}, {a: {"article_id": a} for a in aids}
    coef_rows, full_models = [], {}
    for target, levels in TARGETS.items():
        y = np.array([arts[a].get(target, "") for a in aids])
        p = np.empty(len(y), dtype=object); P = np.zeros((len(y), len(levels)))
        for k in range(C.K):
            tr, te = folds != k, folds == k
            sc = StandardScaler().fit(X[tr])
            m = LogisticRegression(max_iter=5000, C=0.5, class_weight="balanced").fit(sc.transform(X[tr]), y[tr])
            p[te] = m.predict(sc.transform(X[te]))
            pr = m.predict_proba(sc.transform(X[te]))
            for j, cl in enumerate(m.classes_):
                if cl in levels:
                    P[te, levels.index(cl)] = pr[:, j]
        present = [l for l in levels if (y == l).any()]
        res = {"macro_f1": round(f1_score(y, p, average="macro", labels=present, zero_division=0), 3),
               "accuracy": round(accuracy_score(y, p), 3)}
        if target != "narrative_suitability":
            res["within_one_level"] = round(float(np.mean([abs(levels.index(a) - levels.index(b)) <= 1 for a, b in zip(y, p)])), 3)
        s1 = stage1.get(f"{target}/logreg")
        if s1:
            res["stage1_tfidf_macro_f1"] = s1["macro_f1"]
        res["distribution"] = {l: int((y == l).sum()) for l in present}
        metrics[target] = res
        for a, yy, pp, pv in zip(aids, y, p, P):
            preds[a][f"{target}"] = yy; preds[a][f"{target}_pred"] = pp
            preds[a][f"{target}_pred_confidence"] = round(float(pv.max()), 3)
        # Fit on all articles for coefficients (explanations) and for the faithfulness tests in Stage 6
        sc = StandardScaler().fit(X)
        m = LogisticRegression(max_iter=5000, C=0.5, class_weight="balanced").fit(sc.transform(X), y)
        full_models[target] = {"classes": list(m.classes_), "coef": m.coef_.tolist(), "intercept": m.intercept_.tolist(),
                               "mean": sc.mean_.tolist(), "scale": sc.scale_.tolist(), "features": names}
        for ci, cl in enumerate(m.classes_):
            order = np.argsort(-m.coef_[ci])
            for rank, j in enumerate(list(order[:6]) + list(order[-3:])):
                coef_rows.append({"target": target, "class": cl, "feature": names[j], "coef": round(float(m.coef_[ci, j]), 3),
                                  "direction": "pushes towards" if m.coef_[ci, j] > 0 else "pushes away"})
        print(src, target, res, flush=True)
    out = C.RES / "stage5"; out.mkdir(parents=True, exist_ok=True)
    if not save:
        return metrics
    (out / "model_full.json").write_text(json.dumps(full_models), encoding="utf-8")
    with (out / "predictions.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(preds[aids[0]])); w.writeheader(); w.writerows(preds.values())
    with (out / "coefficients.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(coef_rows[0])); w.writeheader(); w.writerows(coef_rows)
    return metrics


if __name__ == "__main__":
    main()
