"""Stage 4: predict links between paragraphs of the same article, and their type.

Candidates: every ordered pair (i, j) with i < j inside an article (links run forward in
6,081 of 6,096 annotated edges). A pair is positive if an annotated edge joins it.

Important: edges were recorded as positive candidates only, so an unlinked pair is
"not annotated", not a confirmed negative. We therefore score link detection as RANKING
inside each article (does the model put the annotated links near the top?):
  * P@k with k = the article's number of annotated links (R-precision)
  * mean average precision (MAP) over articles
  * ROC-AUC over all pairs
plus relation TYPE classification on the annotated links (macro-F1, 7 types; see relation_types()).

Pair features (no gold roles, so nothing leaks from the labels of the test article):
  embeddings of both paragraphs (|a-b| and a*b), cosine similarity, TF-IDF cosine,
  distance j-i, relative positions, first/last flags, shared named entities by capital
  word overlap and paragraph lengths.
Models: logistic regression and gradient boosting (HistGradientBoosting).
Same article-grouped 5 folds as every other stage.

Outputs: modeling/results/stage4/{metrics.json, pair_scores.csv.gz}
"""
import gzip
import json
import re
import sys
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, f1_score, roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

EMB = "all-MiniLM-L12-v2"
CAP = re.compile(r"\b[A-Z][a-zA-Z\-]{2,}\b")


def relation_types():
    """Relation TYPE of each annotated link (7 classes), out-of-fold.

    Direction matters for types such as cause-and-consequence or past-to-present, so the pair is
    represented by the source and target embeddings side by side (not the symmetric |a-b|, a*b
    used for ranking), plus their product and relative positions. Balanced logistic regression.
    Writes relation_type_predictions.csv and returns the metrics.
    """
    arts, paras, edges, fold_of = C.load()
    d = np.load(C.RES / "embeddings" / f"{EMB}.npz"); emb = dict(zip(d["sid"], d["E"]))
    pos = {p["segment_id"]: (i, len(ps)) for ps in C.by_article(paras).values() for i, p in enumerate(ps)}
    X, y, fo, keep = [], [], [], []
    for e in edges:
        s, t = e["source_segment_id"], e["target_segment_id"]
        if s not in emb or t not in emb:
            continue
        (i, n), (j, _) = pos[s], pos[t]
        X.append(np.concatenate([emb[s], emb[t], emb[s] * emb[t], [abs(j - i) / n, i / n, j / n, abs(j - i)]]))
        y.append(e["relationship_type"]); fo.append(fold_of[e["article_id"]]); keep.append(e)
    X, y, fo = np.array(X), np.array(y), np.array(fo); P = np.empty(len(y), dtype=object)
    for k in range(C.K):
        m = LogisticRegression(max_iter=2000, class_weight="balanced", C=1.0).fit(X[fo != k], y[fo != k])
        P[fo == k] = m.predict(X[fo == k])
    labels = [r for r in C.RELS if (y == r).any()]
    out = C.RES / "stage4"; out.mkdir(parents=True, exist_ok=True)
    with (out / "relation_type_predictions.csv").open("w", encoding="utf-8") as f:
        f.write("article_id,source,target,annotated_type,predicted_type\n")
        for e, pt in zip(keep, P):
            f.write(f"{e['article_id']},{e['source_segment_id']},{e['target_segment_id']},{e['relationship_type']},{pt}\n")
    return {"model": "balanced logistic regression on [source emb, target emb, product, positions]",
            "macro_f1": round(f1_score(y, P, average="macro", labels=labels), 3),
            "accuracy": round(float((y == P).mean()), 3),
            "majority_share": round(float((y == "Thematic continuity").mean()), 3),
            "per_type_f1": dict(zip(labels, [round(v, 3) for v in f1_score(y, P, average=None, labels=labels)])),
            "support": {r: int((y == r).sum()) for r in labels}}


def main():
    if "--types-only" in sys.argv:   # refresh only the relation-type part of an existing run
        path = C.RES / "stage4" / "metrics.json"
        m = json.loads(path.read_text(encoding="utf-8")); m["relation_type"] = relation_types()
        path.write_text(json.dumps(m, indent=2), encoding="utf-8"); print(json.dumps(m["relation_type"], indent=1)); return

    arts, paras, edges, fold_of = C.load()
    d = np.load(C.RES / "embeddings" / f"{EMB}.npz"); emb = dict(zip(d["sid"], d["E"]))
    by = C.by_article(paras)
    gold = {}
    for e in edges:
        gold[(e["source_segment_id"], e["target_segment_id"])] = e["relationship_type"]
        gold.setdefault((e["target_segment_id"], e["source_segment_id"]), None)  # backward edges count for the unordered pair
    rows, X, y, rtype, aid_of = [], [], [], [], []
    for a, ps in by.items():
        n = len(ps)
        tf = TfidfVectorizer(stop_words="english").fit([p["text"] for p in ps])
        T = tf.transform([p["text"] for p in ps]); cos_tf = (T @ T.T).toarray()
        caps = [set(CAP.findall(p["text"])) for p in ps]
        for i in range(n):
            for j in range(i + 1, n):
                si, sj = ps[i]["segment_id"], ps[j]["segment_id"]
                ei, ej = emb[si], emb[sj]
                lab = gold.get((si, sj)) or gold.get((sj, si))
                pos = (si, sj) in gold or (sj, si) in gold
                f = np.concatenate([np.abs(ei - ej), ei * ej, [
                    float(ei @ ej), cos_tf[i, j], j - i, (j - i) / n, i / max(n - 1, 1), j / max(n - 1, 1),
                    i == 0, j == n - 1, len(caps[i] & caps[j]), np.log1p(len(ps[i]["text"])), np.log1p(len(ps[j]["text"]))]])
                X.append(f); y.append(int(pos)); rtype.append(lab if pos else ""); aid_of.append(a)
                rows.append((a, si, sj))
    X = np.array(X, dtype=np.float32); y = np.array(y); aid_of = np.array(aid_of); rtype = np.array(rtype, dtype=object)
    folds = np.array([fold_of[a] for a in aid_of])
    print("pairs", len(y), "positives", y.sum(), flush=True)
    scores = {"logreg": np.zeros(len(y)), "gboost": np.zeros(len(y))}
    for k in range(C.K):
        tr, te = folds != k, folds == k
        lr = LogisticRegression(max_iter=3000, C=0.5, class_weight="balanced").fit(X[tr], y[tr])
        scores["logreg"][te] = lr.predict_proba(X[te])[:, 1]
        gb = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.08, class_weight="balanced", random_state=42).fit(X[tr], y[tr])
        scores["gboost"][te] = gb.predict_proba(X[te])[:, 1]
        print("fold", k, flush=True)
    metrics = {}
    for name, s in scores.items():
        rprec, aps = [], []
        for a in np.unique(aid_of):
            m = aid_of == a
            if y[m].sum() == 0:
                continue
            kk = int(y[m].sum()); top = np.argsort(-s[m])[:kk]
            rprec.append(y[m][top].mean()); aps.append(average_precision_score(y[m], s[m]))
        # distance-only baseline for reference: adjacent pairs first
        metrics[name] = {"roc_auc": round(roc_auc_score(y, s), 3), "r_precision": round(float(np.mean(rprec)), 3), "map": round(float(np.mean(aps)), 3)}
    # Baselines: random and "adjacent paragraphs are linked" (rank by -distance)
    dist = X[:, -11 + 2]  # j - i
    rp_adj, ap_adj, rp_rand = [], [], []
    rng = np.random.default_rng(0)
    for a in np.unique(aid_of):
        m = aid_of == a
        if y[m].sum() == 0:
            continue
        kk = int(y[m].sum())
        sc = -dist[m] + rng.random(m.sum()) * 1e-3
        rp_adj.append(y[m][np.argsort(-sc)[:kk]].mean()); ap_adj.append(average_precision_score(y[m], sc))
        rp_rand.append(y[m].mean())
    metrics["baseline_adjacent_first"] = {"roc_auc": round(roc_auc_score(y, -dist), 3), "r_precision": round(float(np.mean(rp_adj)), 3), "map": round(float(np.mean(ap_adj)), 3)}
    metrics["baseline_random"] = {"r_precision": round(float(np.mean(rp_rand)), 3)}
    metrics["relation_type"] = relation_types()
    metrics["pairs"] = int(len(y)); metrics["positive_pairs"] = int(y.sum())
    metrics["label_status"] = "Positive-only AI-drafted, researcher-approved edges; unlinked pairs are unlabeled, not negatives"
    out = C.RES / "stage4"; out.mkdir(parents=True, exist_ok=True)
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    with gzip.open(out / "pair_scores.csv.gz", "wt", encoding="utf-8") as f:
        f.write("article_id,source,target,annotated,annotated_type,score_gboost\n")
        for (a, si, sj), yy, rt, sc in zip(rows, y, rtype, scores["gboost"]):
            f.write(f"{a},{si},{sj},{yy},{rt or ''},{sc:.4f}\n")
    print(json.dumps(metrics, indent=1))


if __name__ == "__main__":
    main()
