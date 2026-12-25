"""Stage 2b: frozen sentence encoder + linear heads, the comparison for Stage 2 fine-tuning.

Same paragraphs, labels and article-grouped folds as Stage 2, but the encoder is NOT trained:
each paragraph is embedded once with all-MiniLM-L12-v2 (modeling/embed_paragraphs.py) and
logistic regressions are trained on top:
  * role: embedding + the same 12 position features used in Stage 3 (Stage 2 sees position
    as text, "Paragraph i of n")
  * each theme and rhetorical feature: one balanced logistic regression on the embedding
Decision thresholds per theme/feature are tuned on 10% of the training articles, as in Stage 2.

Question answered: is full fine-tuning worth it, or does a frozen encoder do as well?
Outputs: modeling/results/stage2/minilm-frozen/{oof.npz, metrics.json} (same format as Stage 2)
"""
import json
import sys
from pathlib import Path

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
from stage3_sequence import pos_feats  # noqa: E402

EMB = "all-MiniLM-L12-v2"


def tune(p, y):
    grid = np.arange(0.1, 0.91, 0.05)
    return np.array([grid[np.argmax([f1_score(y[:, j], p[:, j] >= t, zero_division=0) for t in grid])] for j in range(y.shape[1])])


def main():
    arts, paras, _, fold_of = C.load()
    tk, fk = C.theme_keys(paras), C.feature_keys(paras)
    d = np.load(C.RES / "embeddings" / f"{EMB}.npz"); emb = dict(zip(d["sid"], d["E"]))
    by = C.by_article(paras)
    posf = {p["segment_id"]: pos_feats(i, len(ps)) for ps in by.values() for i, p in enumerate(ps)}
    E = np.array([emb[p["segment_id"]] for p in paras]); P = np.array([posf[p["segment_id"]] for p in paras])
    XR = np.hstack([E, P])
    yr = np.array([C.ROLES.index(p["primary_role"]) if p["primary_role"] in C.ROLES else -1 for p in paras])
    YT = np.array([[p["theme_labels"][k] == "Yes" for k in tk] for p in paras]).astype(int)
    YF = np.array([[p["rhetorical_feature_labels"][k] == "Yes" for k in fk] for p in paras]).astype(int)
    aid = np.array([p["article_id"] for p in paras]); fo = np.array([fold_of[a] for a in aid])
    R = np.zeros((len(paras), 6)); T = np.zeros(YT.shape); F = np.zeros(YF.shape)
    TP = np.zeros(YT.shape, bool); FP = np.zeros(YF.shape, bool)
    rng = np.random.default_rng(42)
    for k in range(C.K):
        tr, te = fo != k, fo == k
        tr_arts = np.unique(aid[tr]); val_arts = set(rng.choice(tr_arts, int(0.1 * len(tr_arts)), replace=False))
        va = tr & np.isin(aid, list(val_arts)); fit = tr & ~va
        m = LogisticRegression(max_iter=3000, C=1.0, class_weight="balanced").fit(XR[tr & (yr >= 0)], yr[tr & (yr >= 0)])
        R[np.ix_(te, m.classes_)] = m.predict_proba(XR[te])
        for Y, OUT, PRED in ((YT, T, TP), (YF, F, FP)):
            pv = np.zeros((va.sum(), Y.shape[1]))
            for j in range(Y.shape[1]):
                mj = LogisticRegression(max_iter=2000, C=1.0, class_weight="balanced").fit(E[fit], Y[fit, j])
                pv[:, j] = mj.predict_proba(E[va])[:, 1]
                OUT[te, j] = LogisticRegression(max_iter=2000, C=1.0, class_weight="balanced").fit(E[tr], Y[tr, j]).predict_proba(E[te])[:, 1]
            PRED[te] = OUT[te] >= tune(pv, Y[va])
        print("fold", k, flush=True)
    keep = yr >= 0; pr = R.argmax(1)
    res = {
        "model": f"frozen {EMB} + logistic regression",
        "role_macro_f1": round(f1_score(yr[keep], pr[keep], average="macro", labels=list(range(6))), 3),
        "role_accuracy": round(float((yr[keep] == pr[keep]).mean()), 3),
        "role_macro_f1_excluding_Other": round(f1_score(yr[keep & (yr != 5)], pr[keep & (yr != 5)], average="macro", labels=list(range(5)), zero_division=0), 3),
        "role_f1_per_class": dict(zip(C.ROLE_SHORT, [round(x, 3) for x in f1_score(yr[keep], pr[keep], average=None, labels=list(range(6)))])),
        "theme_macro_f1": round(f1_score(YT, TP, average="macro"), 3), "theme_micro_f1": round(f1_score(YT, TP, average="micro"), 3),
        "theme_f1_per_label": dict(zip(tk, [round(x, 3) for x in f1_score(YT, TP, average=None)])),
        "feature_macro_f1": round(f1_score(YF, FP, average="macro"), 3),
        "feature_f1_per_label": dict(zip(fk, [round(x, 3) for x in f1_score(YF, FP, average=None)])),
        "label_status": "Agreement with AI-drafted, researcher-approved labels (not independent human gold)",
    }
    out = C.RES / "stage2" / "minilm-frozen"; out.mkdir(parents=True, exist_ok=True)
    np.savez(out / "oof.npz", sid=np.array([p["segment_id"] for p in paras]), role=R, themes=T, feats=F, theme_pred=TP, feat_pred=FP)
    (out / "metrics.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
