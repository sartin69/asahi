# Archive NLP analysis (spaCy, embedding clustering, topic modeling)

This analysis covers all 970 records in `dataset_reconciliation/cleaned_master_dataset.jsonl`. It does not change any annotation file.

## To view the results
Open `outputs/dashboard/archive_nlp.html` in any browser. It works offline, with no installation. The existing dashboard for the 413 annotated articles is `outputs/dashboard/index.html`.

## To re-run the analysis
```
pip install -r analysis/requirements.txt
python -m spacy download en_core_web_md
python analysis/nlp_pipeline.py          # about 1 minute; writes analysis/outputs/
python analysis/build_nlp_dashboard.py   # standard library only; rebuilds the HTML
```

## Outputs (`analysis/outputs/`)
- `articles_enriched.csv`: one row per article, with its cluster, LDA topic and weight, 2-D map coordinates, top entities, years mentioned, provenance, and the draft labels for the 413 annotated articles.
- `entities.csv`: every named entity per article, with its spaCy label and count.
- `clusters.csv`: each cluster's size, its c-TF-IDF terms, and the three titles nearest the centroid.
- `lda_topics.csv`: each topic's size, its top terms, and the three most representative titles.
- `pipeline_metrics.json`: silhouette score for each k, the chosen k, LDA perplexity, cluster/topic NMI, the top entities and the spaCy version.

## Method
1. **Cleaning:** the standard attribution line and the column blurb are removed from every article.
2. **spaCy `en_core_web_md`:** tokenisation, lemmatisation, stop-word removal, and named-entity recognition. The entity types kept are GPE, NORP, PERSON, EVENT, LOC and ORG.
3. **Embeddings:** an IDF-weighted average of spaCy's 300-d word vectors over each article's content words, centred and L2-normalised.
4. **Clustering:** k-means for k = 6 to 14. The best k is chosen by cosine silhouette, which gives k = 6 (silhouette 0.12). Clusters are labelled with class-based TF-IDF, the labelling step BERTopic uses. UMAP draws the 2-D map.
5. **Topic model:** LDA with 12 topics over the lemma counts (min_df=5, max_df=0.5).
6. **Comparing the two:** cluster/topic agreement is NMI = 0.22. Clusters group articles by overall register and subject; LDA separates finer topics.
7. **Names:** cluster and topic names were assigned by hand after reading each group's top terms and example titles.

## Limits
- **Embeddings:** these are averaged word vectors, not a sentence-transformer. Sentence-transformer models could not be downloaded in this environment, so a transformer encoder would be the natural upgrade.
- **Cluster separation is weak:** a silhouette of about 0.12 is typical for opinion columns, which mix subjects, so the clusters are broad themes rather than crisp categories.
- **Dates:** the archive covers 2020 to March 2026 (41 articles are from 2026).

## Interactive cluster explorer (`outputs/dashboard/explorer.html`)

A zoomable, offline view of the archive in three levels:
1. **Clusters:** the 6 k-means clusters above, drawn as circles sized by article count. Hover for a preview card (top named entities, articles per year, the four most central headlines).
2. **Sub-topics:** inside each cluster, k-means on sentence embeddings (all-MiniLM-L12-v2, mean of ~200-word chunks) with k from 3 to 7 chosen by silhouette. Each sub-topic is named by its most distinctive named entities (count × log inverse document frequency), so the names come from the articles: the war cluster splits into *World War II · Imperial Japanese Army · Okinawa*, *Russia · Ukraine · Putin* and *Israel · Gaza · Hamas*.
3. **Article map:** clicking a sub-topic opens a UMAP map of its articles (similar articles sit together), coloured light to dark by year. Entity chips highlight the articles that mention a name (e.g. Hiroshima). Clicking an article opens its full text with a link to asahi.com.

The archive has no photographs, so tiles use simple topic icons (war, nuclear, disaster, politics and so on) assigned by keyword rules. Rebuild with `python analysis/build_explorer_data.py && python analysis/build_explorer.py`. D3 v7 (ISC licence) is vendored in `analysis/vendor/` and inlined.
