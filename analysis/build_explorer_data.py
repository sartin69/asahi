"""Data for the interactive cluster explorer (outputs/dashboard/explorer.html).

Level 1: the 6 archive clusters from nlp_pipeline.py (unchanged, so the documented results hold).
Level 2: sub-topics inside each cluster. Each of the 970 articles is embedded with a sentence
         encoder (all-MiniLM-L12-v2; mean of its ~200-word chunks), and k-means runs inside
         the cluster with k (3-7) chosen by silhouette. Each sub-topic is named by its most
         distinctive named entities (people, places, events) and c-TF-IDF terms, so names such
         as "Ukraine · Russia · Putin" come from the articles themselves.
Level 3: a 2-D map of each sub-topic's articles (UMAP on the same embeddings; PCA when small).

Output: analysis/outputs/explorer_data.json
Run: python analysis/build_explorer_data.py   (needs sentence-transformers, scikit-learn, umap-learn)
"""
import csv
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import silhouette_score

A = Path(__file__).resolve().parent / "outputs"
SEED = 42
ENT_LABELS = {"PERSON", "GPE", "NORP", "EVENT", "LOC", "ORG", "FAC"}
STOP_ENTS = {"japan", "japanese", "the asahi shimbun", "asahi shimbun", "tokyo", "vox populi", "vox dei", "japan news", "asahi"}
ALIAS = {"vladimir putin": "Putin", "russian": "Russia", "russians": "Russia", "the united states": "U.S.", "united states": "U.S.",
         "american": "U.S.", "americans": "U.S.", "u.s": "U.S.", "us": "U.S.", "israeli": "Israel", "israelis": "Israel",
         "ukrainian": "Ukraine", "ukrainians": "Ukraine", "chinese": "China", "german": "Germany", "germans": "Germany",
         "the soviet union": "Soviet Union", "soviet": "Soviet Union", "palestinian": "Palestine", "palestinians": "Palestine",
         "the world war ii": "World War II", "world war 2": "World War II", "wwii": "World War II", "second world war": "World War II",
         "the imperial japanese army": "Imperial Japanese Army", "donald trump": "Trump", "iranian": "Iran", "koreans": "Korea",
         "korean": "Korea", "south korea": "Korea", "south korean": "Korea", "north korean": "North Korea", "british": "Britain",
         "the liberal democratic party": "LDP", "liberal democratic party": "LDP", "ishiba": "Shigeru Ishiba", "kishida": "Fumio Kishida"}
BOILER = re.compile(r"(—The Asahi Shimbun.*|Vox Populi, Vox Dei.*|This is a translation of.*)$", re.S)

# Icons for article tiles (no photos exist in the archive): first keyword group that matches.
ICON_RULES = [
    ("nuclear", r"\b(atomic|nuclear|hiroshima|nagasaki|hibakusha|radiation|fukushima)\b"),
    ("war", r"\b(war|wars|wartime|army|military|soldier|soldiers|troops|invasion|missile|bomb|bombing|battle|gaza|ukraine|hamas)\b"),
    ("disaster", r"\b(earthquake|tsunami|quake|typhoon|flood|disaster|landslide|eruption)\b"),
    ("politics", r"\b(ldp|minister|diet|election|party|cabinet|lawmaker|politic\w*|parliament)\b"),
    ("economy", r"\b(yen|price|prices|wage|economy|economic|inflation|company|tax)\b"),
    ("crime", r"\b(police|crime|murder|court|trial|arrest\w*|victim)\b"),
    ("school", r"\b(school|student|students|child|children|teacher|university)\b"),
    ("nature", r"\b(flower|flowers|season|spring|autumn|summer|winter|bird|birds|tree|trees|sea|mountain)\b"),
    ("culture", r"\b(book|novel|film|movie|song|music|artist|poet|poem|writer)\b"),
    ("health", r"\b(hospital|doctor|covid|pandemic|virus|disease|medical)\b"),
]


ALIAS.update({"abe": "Shinzo Abe", "the family federation for world peace and unification": "Unification Church",
              "family federation for world peace and unification": "Unification Church", "takaichi": "Sanae Takaichi",
              "the great east japan earthquake": "Great East Japan Earthquake", "hiroshima": "Hiroshima", "nagasaki": "Nagasaki"})


def norm_ent(e):
    e = re.sub(r"^(the|The)\s+", "", e.strip().strip("'’").replace("’s", "").replace("'s", ""))
    k = e.lower()
    if k in STOP_ENTS or len(k) < 2:
        return None
    return ALIAS.get(k, e)


def embed(texts):
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer("sentence-transformers/all-MiniLM-L12-v2", device="cpu")
    m.max_seq_length = 256
    chunks, owner = [], []
    for i, t in enumerate(texts):
        w = t.split()
        for s in range(0, max(len(w), 1), 180):
            chunks.append(" ".join(w[s:s + 200])); owner.append(i)
    E = m.encode(chunks, batch_size=32, normalize_embeddings=True, show_progress_bar=False)
    out = np.zeros((len(texts), E.shape[1]), np.float32); n = np.zeros(len(texts))
    for e, i in zip(E, owner):
        out[i] += e; n[i] += 1
    out /= n[:, None]
    return out / np.linalg.norm(out, axis=1, keepdims=True)


def layout(X):
    if len(X) < 12:
        P = PCA(n_components=2, random_state=SEED).fit_transform(X) if len(X) > 2 else np.random.default_rng(SEED).normal(size=(len(X), 2))
    else:
        import umap
        P = umap.UMAP(n_neighbors=min(10, len(X) - 1), min_dist=0.3, metric="cosine", random_state=SEED).fit_transform(X)
    P = P - P.mean(0); P = P / (np.abs(P).max() or 1)
    return np.round(P, 3)


def main():
    arts = list(csv.DictReader((A / "articles_enriched.csv").open(encoding="utf-8-sig")))
    ents = defaultdict(Counter)
    for e in csv.DictReader((A / "entities.csv").open(encoding="utf-8-sig")):
        if e["label"] in ENT_LABELS:
            n = norm_ent(e["entity"])
            if n:
                ents[e["article_id"]][n] += int(e["count"])
    bodies = [BOILER.sub("", a["body"]).strip() for a in arts]
    X = embed([a["title"] + ". " + b for a, b in zip(arts, bodies)])
    df_all = Counter(k for a in arts for k in ents[a["article_id"]])
    N = len(arts)
    cv = CountVectorizer(stop_words="english", min_df=3, max_df=0.5, token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z\-]{2,}\b")
    W = cv.fit_transform(bodies); vocab = np.array(cv.get_feature_names_out())
    clusters = json.loads((A / "pipeline_metrics.json").read_text(encoding="utf-8"))
    from build_nlp_dashboard import CLUSTER_NAMES, name_for  # same analyst names as the archive dashboard
    cl_terms = {c["cluster"]: c["ctfidf_terms"].split(" | ") for c in csv.DictReader((A / "clusters.csv").open(encoding="utf-8-sig"))}

    def icon(text):
        t = text.lower()
        for name, rx in ICON_RULES:
            if re.search(rx, t):
                return name
        return "culture"

    def top_ents(idx, k=8):
        c = Counter()
        for i in idx:
            for e in ents[arts[i]["article_id"]]:
                c[e] += 1
        scored = [(e, n, n * math.log(N / df_all[e])) for e, n in c.items() if n >= 2 or len(idx) < 6]
        scored.sort(key=lambda x: -x[2])
        return [{"name": e, "articles": n} for e, n, _ in scored[:k]]

    def ctfidf(idx, others, k=6):
        tf = np.asarray(W[idx].sum(0)).ravel(); tf_all = np.asarray(W.sum(0)).ravel()
        score = (tf / max(tf.sum(), 1)) * np.log(1 + len(arts) / (1 + tf_all))
        return list(vocab[np.argsort(-score)[:k]])

    def years(idx):
        c = Counter(arts[i]["year"] for i in idx)
        return {y: c.get(y, 0) for y in sorted({a["year"] for a in arts})}

    out = {"clusters": [], "articles": {}, "method": __doc__.split("Output:")[0].strip(),
           "years": sorted({a["year"] for a in arts})}
    for a, b in zip(arts, bodies):
        out["articles"][a["article_id"]] = {
            "t": a["title"], "d": a["publication_date"], "u": a["url"], "w": int(a["word_count"]), "b": b,
            "i": icon(a["title"] + " " + b[:600]), "wf": a.get("war_focus_draft") or "", "rel": a.get("suffering_relevance_draft") or "",
            "ann": a.get("in_annotated_corpus_413") in ("True", "true", "1", "Yes"),
            "e": [e for e, _ in ents[a["article_id"]].most_common(8)],
        }
    for c in sorted({a["cluster"] for a in arts}, key=int):
        idx = np.array([i for i, a in enumerate(arts) if a["cluster"] == c])
        Xc = X[idx]
        best = (None, -1, 3)
        for k in range(3, 8):
            if len(idx) <= k * 4:
                break
            lab = KMeans(k, n_init=10, random_state=SEED).fit_predict(Xc)
            s = silhouette_score(Xc, lab, metric="cosine")
            if s > best[1]:
                best = (lab, s, k)
        lab, sil, k = best
        subs = []
        for j in range(k):
            sidx = idx[lab == j]
            te = top_ents(sidx)
            terms = ctfidf(sidx, None)
            short = [e["name"] for e in te if len(e["name"]) <= 26]
            name = " · ".join(short[:3]) or ", ".join(terms[:3])
            P = layout(X[sidx])
            cen = X[sidx].mean(0); order = np.argsort(-(X[sidx] @ cen))
            subs.append({"id": f"{c}-{j}", "name": name, "size": int(len(sidx)), "entities": te, "terms": terms,
                         "years": years(sidx), "icon": Counter(out["articles"][arts[i]["article_id"]]["i"] for i in sidx).most_common(1)[0][0],
                         "representative": [arts[sidx[o]]["article_id"] for o in order[:4]],
                         "points": [{"id": arts[i]["article_id"], "x": float(p[0]), "y": float(p[1])} for i, p in zip(sidx, P)]})
        subs.sort(key=lambda s: -s["size"])
        cen = Xc.mean(0); order = np.argsort(-(Xc @ cen))
        out["clusters"].append({"id": c, "name": name_for(cl_terms[c], CLUSTER_NAMES, ", ".join(cl_terms[c][:3])),
                                "size": int(len(idx)), "terms": cl_terms[c][:6], "entities": top_ents(idx, 10), "years": years(idx),
                                "silhouette_sub": round(float(sil), 3), "representative": [arts[idx[o]]["article_id"] for o in order[:4]],
                                "subtopics": subs})
        print(c, out["clusters"][-1]["name"], "k=", k, [s["name"] for s in subs], flush=True)
    (A / "explorer_data.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
