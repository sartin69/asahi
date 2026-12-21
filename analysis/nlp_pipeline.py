"""Asahi Vox Populi archive: spaCy NLP, embedding clustering and topic modeling.

Runs over the full 970-record archive (dataset_reconciliation/cleaned_master_dataset.jsonl).

Steps
 1. spaCy (en_core_web_md): tokenization, lemmatization, stop-word removal, named-entity
    recognition (places, nationalities, people, events, dates).
 2. Document embeddings: IDF-weighted mean of spaCy's 300-d word vectors over content
    tokens (standard column boilerplate removed), centred and L2-normalized.
 3. Embedding clustering: k-means on the embeddings, k chosen by silhouette score;
    each cluster is labelled with class-based TF-IDF (c-TF-IDF, the BERTopic method),
    and projected to 2-D with UMAP for the map.
 4. Topic modeling: LDA on lemma counts, compared with the clusters (NMI).
 5. Joins the draft annotations for the 413 approved articles (war focus, relevance).

Outputs go to analysis/outputs/. Usage:
  pip install -r analysis/requirements.txt
  python -m spacy download en_core_web_md
  python analysis/nlp_pipeline.py
"""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import spacy
from sklearn.cluster import KMeans
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import normalized_mutual_info_score, silhouette_score
from sklearn.preprocessing import normalize

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "dataset_reconciliation" / "cleaned_master_dataset.jsonl"
ANN = ROOT / "outputs" / "full_corpus_annotation" / "article_labels_draft.csv"
OUT = ROOT / "analysis" / "outputs"
SEED = 42
ENT_TYPES = {"GPE", "NORP", "PERSON", "EVENT", "LOC", "ORG"}
EXTRA_STOP = {"say", "year", "time", "people", "day", "like", "know", "think", "come", "go", "take",
              "make", "way", "thing", "include", "tell", "write", "ask", "get", "look", "see", "want",
              "asahi", "shimbun", "also", "even", "just", "may", "many", "much", "one", "two", "first", "new"}


BOILER = re.compile(r"(^--\s*The Asahi Shimbun.*$|^\*\s*\*\s*\*$|^Vox Populi, Vox Dei is a popular daily column.*$)", re.M)


def clean_body(body):
    """Strip the attribution line and the standard column blurb repeated in every article."""
    return re.sub(r"\n{3,}", "\n\n", BOILER.sub("", body)).strip()


def ctfidf(labels, docs, top=8):
    """Class-based TF-IDF: treat each cluster as one document, score terms (BERTopic)."""
    classes = sorted(set(labels))
    joined = [" ".join(d for d, l in zip(docs, labels) if l == c) for c in classes]
    cv = CountVectorizer(min_df=2, max_df=1.0)
    X = cv.fit_transform(joined).toarray().astype(float)
    tf = X / X.sum(axis=1, keepdims=True)
    avg_words = X.sum() / len(classes)
    idf = np.log(1 + avg_words / X.sum(axis=0))
    score = tf * idf
    vocab = np.array(cv.get_feature_names_out())
    return {c: list(vocab[np.argsort(-score[i])[:top]]) for i, c in enumerate(classes)}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    recs = [json.loads(l) for l in SRC.open(encoding="utf-8")]
    ann = {}
    if ANN.exists():
        for r in csv.DictReader(ANN.open(encoding="utf-8-sig")):
            ann[r["article_id"]] = r
    nlp = spacy.load("en_core_web_md")
    lemmas, vecs, ents_all = [], [], []
    bodies = [clean_body(r["body"]) for r in recs]
    for r, doc in zip(recs, nlp.pipe(bodies, batch_size=32)):
        toks = [t for t in doc if t.is_alpha and not t.is_stop and len(t) > 2]
        lem = [t.lemma_.lower() for t in toks if t.lemma_.lower() not in EXTRA_STOP and t.ent_type_ not in ("DATE", "CARDINAL", "ORDINAL")]
        lemmas.append(" ".join(lem))
        vecs.append([(t.lemma_.lower(), t.vector) for t in toks if t.has_vector])
        ents = [(e.text.strip(), e.label_) for e in doc.ents if e.label_ in ENT_TYPES and len(e.text.strip()) > 1]
        years = sorted({int(y) for y in re.findall(r"\b(1[5-9]\d\d|20[0-2]\d)\b", r["body"])})
        ents_all.append((ents, years))
    # TF-IDF-weighted average of word vectors (down-weights words common to every column)
    df = Counter()
    for tv in vecs:
        df.update({w for w, _ in tv})
    N = len(vecs)
    pooled = []
    for tv in vecs:
        if not tv:
            pooled.append(np.zeros(nlp.vocab.vectors_length)); continue
        wts = np.array([np.log(N / df[w]) for w, _ in tv])
        pooled.append((wts[:, None] * np.array([v for _, v in tv])).sum(0) / max(wts.sum(), 1e-9))
    E = normalize(np.array(pooled))
    # Centre the embeddings: averaged word vectors share a large common component.
    E = normalize(E - E.mean(axis=0))

    # Embedding clustering, k by silhouette
    sil = {}
    for k in range(6, 15):
        km = KMeans(n_clusters=k, n_init=10, random_state=SEED).fit(E)
        sil[k] = float(silhouette_score(E, km.labels_, metric="cosine"))
    best_k = max(sil, key=sil.get)
    km = KMeans(n_clusters=best_k, n_init=20, random_state=SEED).fit(E)
    clabels = km.labels_.tolist()
    cterms = ctfidf(clabels, lemmas)
    try:
        import umap
        xy = umap.UMAP(n_neighbors=15, min_dist=0.1, metric="cosine", random_state=SEED).fit_transform(E)
    except ImportError:
        from sklearn.decomposition import PCA
        xy = PCA(n_components=2, random_state=SEED).fit_transform(E)

    # LDA topic model
    cv = CountVectorizer(min_df=5, max_df=0.5)
    X = cv.fit_transform(lemmas)
    n_topics = 12
    lda = LatentDirichletAllocation(n_components=n_topics, learning_method="batch", max_iter=50, random_state=SEED)
    theta = lda.fit_transform(X)
    vocab = np.array(cv.get_feature_names_out())
    tterms = {t: list(vocab[np.argsort(-lda.components_[t])[:8]]) for t in range(n_topics)}
    tdom = theta.argmax(axis=1)

    # Write outputs
    year_counts = Counter(r["publication_date"][:4] for r in recs)
    rows = []
    ent_rows = []
    for i, r in enumerate(recs):
        aid = r["canonical_url"].rstrip("/").split("/")[-1]
        a = ann.get(aid, {})
        ents, years = ents_all[i]
        ec = Counter(e for e, _ in ents)
        for (e, lab), n in Counter(ents).items():
            ent_rows.append({"article_id": aid, "entity": e, "label": lab, "count": n})
        rows.append({
            "article_id": aid, "record_id": r["record_id"], "title": r["title"], "publication_date": r["publication_date"],
            "year": r["publication_date"][:4], "url": r["canonical_url"], "word_count": r.get("word_count", ""),
            "paragraph_count": r.get("paragraph_count", ""),
            "cluster": clabels[i], "cluster_label": ", ".join(cterms[clabels[i]][:4]),
            "lda_topic": int(tdom[i]), "lda_label": ", ".join(tterms[int(tdom[i])][:4]), "lda_weight": round(float(theta[i].max()), 3),
            "x": round(float(xy[i, 0]), 4), "y": round(float(xy[i, 1]), 4),
            "top_entities": "; ".join(e for e, _ in ec.most_common(6)),
            "years_mentioned": " ".join(map(str, years)),
            "in_annotated_corpus_413": "Yes" if a else "No",
            "war_focus_draft": a.get("war_focus", ""), "suffering_relevance_draft": a.get("thematic_relevance", ""),
            "primary_domain_draft": a.get("primary_domain", ""),
            "keyword_screen": r.get("keyword_screen", ""), "relevance_status": r.get("relevance_status", ""),
            "quality_flags": r.get("quality_flags", ""), "source_type": r.get("source_type", ""),
            "provenance_sources": r.get("provenance_sources", ""), "provenance_paths": r.get("provenance_paths", ""),
            "body_sha256": r.get("body_sha256", ""), "body": bodies[i],
        })
    with (OUT / "articles_enriched.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    with (OUT / "entities.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["article_id", "entity", "label", "count"])
        w.writeheader(); w.writerows(ent_rows)
    csize = Counter(clabels)
    with (OUT / "clusters.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["cluster", "size", "ctfidf_terms", "example_titles"])
        for c in sorted(csize):
            idx = np.where(np.array(clabels) == c)[0]
            # examples nearest the centroid
            d = E[idx] @ normalize(km.cluster_centers_[c:c + 1]).T
            ex = [recs[j]["title"] for j in idx[np.argsort(-d.ravel())[:3]]]
            w.writerow([c, csize[c], " | ".join(cterms[c]), " || ".join(ex)])
    tsize = Counter(tdom.tolist())
    with (OUT / "lda_topics.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["topic", "dominant_in_articles", "top_terms", "example_titles"])
        for t in range(n_topics):
            ex = [recs[j]["title"] for j in np.argsort(-theta[:, t])[:3]]
            w.writerow([t, tsize.get(t, 0), " | ".join(tterms[t]), " || ".join(ex)])
    ent_tot = Counter()
    for er in ent_rows:
        ent_tot[(er["entity"], er["label"])] += 1
    metrics = {
        "records": len(recs), "years": dict(sorted(year_counts.items())),
        "embedding": "spaCy en_core_web_md word vectors, IDF-weighted mean over content tokens (boilerplate removed), centred and L2-normalised (300-d)",
        "kmeans_silhouette_by_k": {k: round(v, 4) for k, v in sil.items()}, "chosen_k": best_k,
        "lda": {"n_topics": n_topics, "vocab_size": int(len(vocab)), "perplexity": round(float(lda.perplexity(X)), 1)},
        "nmi_clusters_vs_lda": round(float(normalized_mutual_info_score(clabels, tdom)), 3),
        "annotated_articles_joined": sum(r["in_annotated_corpus_413"] == "Yes" for r in rows),
        "top_entities_by_article_frequency": [[e, l, n] for (e, l), n in ent_tot.most_common(30)],
        "spacy": spacy.__version__,
    }
    (OUT / "pipeline_metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: metrics[k] for k in ("records", "chosen_k", "kmeans_silhouette_by_k", "lda", "nmi_clusters_vs_lda", "annotated_articles_joined")}, indent=1))


if __name__ == "__main__":
    main()
