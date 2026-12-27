# Asahi Vox Populi Narrative Analysis (WarNarrative)

A computational NLP research project on how the Asahi Shimbun's daily **Vox Populi, Vox Dei** column writes about war and other forms of suffering. It covers what themes appear, how each column builds its narrative, and how every judgement can be traced back to exact source text.

**Stack:** Python (spaCy, scikit-learn, UMAP), HTML/JS dashboards, Excel reviewer workbooks.

## At a glance

| | |
|---|---|
| Archive | **970** unique columns (Dec 2020 – Mar 2026), deduplicated from about 1,270 scraped source copies |
| Annotated corpus | **413** approved articles · **7,171** paragraphs · **6,096** paragraph-to-paragraph relationship edges |
| Unsupervised NLP | spaCy NER and lemmas · embedding clustering (k-means, c-TF-IDF labels, UMAP) · 12-topic LDA |
| Supervised baselines | TF-IDF with logistic regression or a linear SVM · 5-fold cross-validation grouped by article |
| Review tooling | 2 offline HTML/JS dashboards (search, provenance, CSV export) · Excel reviewer workbooks · structural audit (0 errors) |

## Workflow

```mermaid
flowchart TD
    A["Scraped HTML / DOCX sources<br/>~1,270 article copies"] --> B["Reconciliation<br/>reconcile_dataset.py<br/>dedupe by normalised URL,<br/>body SHA-256, provenance, quality flags"]
    B --> C[("Cleaned master archive<br/>970 unique columns")]
    C --> D["Screening + researcher approval<br/>keyword cues, relevance review"]
    D --> E[("Approved corpus<br/>413 articles")]

    C --> N1["spaCy pipeline<br/>boilerplate removal, lemmas, NER"]
    N1 --> N2["Document embeddings<br/>IDF-weighted word vectors"]
    N2 --> N3["k-means clustering<br/>k by silhouette, c-TF-IDF labels, UMAP map"]
    N1 --> N4["LDA topic model<br/>12 topics"]
    N3 --> DB2["Archive NLP dashboard<br/>archive_nlp.html"]
    N4 --> DB2

    E --> F["Codebook v0.2 / v0.3<br/>roles, themes, features,<br/>relations, war focus"]
    F --> G["Paragraph-level annotation<br/>(assistant drafts, user-approved)<br/>verbatim evidence, stable IDs"]
    G --> H["Consolidation + structural audit<br/>consolidate_annotation_drafts.py<br/>audit_full_corpus_drafts.py"]
    H --> I[("Annotation dataset<br/>JSONL + CSV + reviewer workbook")]
    I --> J["Calibration with researcher<br/>rulings logged as codebook changes"]
    J --> F
    I --> M1["Stage 1 baselines<br/>TF-IDF + LR / SVM<br/>article-grouped 5-fold CV"]
    I --> M2["Stage 2: fine-tuned DeBERTa-v3<br/>roles + themes + features"]
    I --> M3["Stage 3: BiGRU / CRF<br/>role sequence"]
    I --> M4["Stage 4: paragraph-link<br/>ranking + relation type"]
    M2 --> M5["Stage 5: article labels<br/>from paragraph predictions"]
    M2 --> M6["Stage 6: evidence +<br/>faithfulness tests"]
    M1 --> M7["Stage 7: error analysis"]
    M3 --> M7
    M4 --> M7
    M5 --> M7
    M6 --> M8["Stage 8: Streamlit explorer<br/>app/streamlit_app.py"]
    M7 --> M8
    E --> DB1["Annotated-corpus dashboard<br/>index.html"]
```

## What the ML is trying to do

The research questions:
1. **Themes.** Which suffering themes appear in each paragraph? Examples include war, civilian casualties, displacement, disaster and historical memory. This is multi-label.
2. **Narrative structure.** What role does each paragraph play (opening, evidence, lived reality, reflection, message), and how do paragraphs link (historical analogy, past-to-present, cause and consequence and so on)?
3. **Auditability.** Can every prediction point to the exact sentence or paragraph that supports it?

The design is deliberately distinct from the author's earlier *Spatiotemporal Semantic Drift GNN* project. That project tracks how single words drift over time. This one models the discourse structure of whole articles, using human-readable labels and evidence.

Full details are in **[docs/ML_OVERVIEW.md](docs/ML_OVERVIEW.md)**: methods, results, limitations and roadmap.

### Results

**Unsupervised, on all 970 articles:**
- k-means chose k = 6 (silhouette 0.12).
- The clusters are: everyday life and schools · economy and governance · nature, seasons and disasters · war and human suffering · party politics and scandals · geopolitics, nuclear and Okinawa.
- LDA found 12 topics, including Russia–Ukraine and world conflicts, Gaza and Palestine, Japan's wartime history and Okinawa, and nuclear power and weapons.
- Cluster and topic structure overlap only partly (NMI 0.22).

**Supervised models, Stages 1 to 7, on 413 articles with 5-fold cross-validation grouped by article (all out-of-fold):**

| Task | Best model | Score | Reference |
|---|---|---|---|
| Paragraph narrative role (6 classes) | Fine-tuned DeBERTa-v3-xsmall with neighbour context (Stage 2) | macro-F1 **0.75** | TF-IDF + position 0.70; frozen MiniLM 0.71; majority 0.09 |
| Role sequence (Stage 3) | BiGRU + CRF on frozen embeddings | macro-F1 0.69 | Independent classifier 0.71: the sequence layer adds nothing once position is known |
| Paragraph themes (8 labels) | Frozen MiniLM + logistic regression (Stage 2b) | macro-F1 **0.53** | TF-IDF 0.51; fine-tuned 0.46 (context blurs themes) |
| Rhetorical features (8 labels) | Fine-tuned DeBERTa (Stage 2) | macro-F1 0.46 | TF-IDF 0.41 |
| Paragraph links (ranking, Stage 4) | Gradient boosting on pair features | R-precision **0.76**, MAP 0.80 | "Link neighbours" 0.67; random 0.11 |
| Link relation type (7 classes) | Logistic regression on directional pair features | macro-F1 0.28 | 65% of links are one type |
| Article war focus (Stage 5) | From paragraph predictions | macro-F1 0.46, 0.89 within one level | TF-IDF on full text 0.49 |
| Article suffering relevance (Stage 5) | From paragraph predictions | macro-F1 **0.45** | TF-IDF 0.32 |
| Evidence (Stage 6) | Top-3 war paragraphs vs annotated evidence | precision@3 **0.79** | Occlusion evidence is faithful: removing it hurts the prediction 10x more than random |

Details, design choices and caveats: [docs/ML_OVERVIEW.md](docs/ML_OVERVIEW.md) section 5. Error analysis: [modeling/results/stage7/ERROR_ANALYSIS.md](modeling/results/stage7/ERROR_ANALYSIS.md). Explore the predictions with `streamlit run app/streamlit_app.py`:

![Streamlit explorer](docs/img/streamlit_explorer.png)

> Annotation status: the labels are assistant-drafted under the project codebook, approved by the researcher after a skim and calibrated on specific rulings. They are **not** independently double-coded gold labels, so these scores measure **agreement with AI-drafted, researcher-approved labels**, not accuracy against independent human gold.

## Repository map

| Path | Contents |
|---|---|
| `reconcile_dataset.py`, `dataset_reconciliation/` | Source reconciliation, deduplication reports, the cleaned 970-record archive, the approved 413 corpus, and codebooks (`annotation_codebook_v0.2.md`, `annotation_codebook_v0.3_war_focus.md`) |
| `dataset_reconciliation/build_annotation_batch_*.py` | Reproducible annotation batch builders (one per batch) |
| `dataset_reconciliation/consolidate_annotation_drafts.py` | Merges all batches into the consolidated dataset and CSV exports |
| `dataset_reconciliation/audit_full_corpus_drafts.py` | Structural audit: IDs, verbatim evidence, controlled values, edge endpoints, coverage |
| `dataset_reconciliation/build_war_focus_v03.py` | Article-level war-focus rating (codebook v0.3) |
| `outputs/full_corpus_annotation/` | Batch JSONL, `draft_annotations_current.jsonl`, article/paragraph/edge CSVs, the reviewer workbook `WarNarrative_Annotated_Draft_413.xlsx`, the audit report, the calibration log and the handoff notes |
| `analysis/` | spaCy, clustering and topic-modeling pipeline and its outputs; see `analysis/README.md` |
| `modeling/` | Stages 1 to 7: baselines, fine-tuning, sequence models, link ranking, article labels, evidence, error analysis; fixed article-level folds; `results/` holds every metric file; `colab_stage2.ipynb` runs the larger model on a GPU |
| `app/streamlit_app.py` | Stage 8 explorer: predictions next to the approved labels, evidence, links and all metrics |
| `outputs/dashboard/index.html` | Dashboard for the 413 approved articles: search, filters, full text, provenance, CSV export |
| `outputs/dashboard/explorer.html` | Interactive cluster explorer for all 970 articles: hover clusters for previews, zoom into sub-topics (e.g. WWII/Okinawa, Russia–Ukraine, Israel–Gaza), open an article map, click to read. Built by `analysis/build_explorer_data.py` + `analysis/build_explorer.py` |
| `outputs/dashboard/archive_nlp.html` | Archive NLP dashboard for all 970 articles: embedding map, topics, topics over time, entities, explorer, provenance, CSV export |
| `outputs/human_review/`, `outputs/annotation_pilot/` | Reviewer workbooks used for corpus approval and the pilot |
| `docs/` | ML overview and workflow documentation |

## Running it

The dashboards are single HTML files: open them in a browser. They need no server or internet.

![Cluster explorer](docs/img/explorer_hover.png)

```bash
# NLP analysis of the archive (about 1 minute)
pip install -r analysis/requirements.txt
python -m spacy download en_core_web_md
python analysis/nlp_pipeline.py
python analysis/build_nlp_dashboard.py
python analysis/build_explorer_data.py   # sub-topics + article maps (needs sentence-transformers, umap-learn)
python analysis/build_explorer.py

# Rebuild the annotation dataset, run the war-focus rating, rebuild the workbook, and audit
python dataset_reconciliation/consolidate_annotation_drafts.py
python dataset_reconciliation/build_war_focus_v03.py
python dataset_reconciliation/consolidate_annotation_drafts.py
python outputs/full_corpus_annotation/build_review_workbook.py
python dataset_reconciliation/audit_full_corpus_drafts.py

# Stage 1 supervised baselines (needs scikit-learn)
python modeling/stage1_baselines.py

# Stages 2-8 (see docs/ML_OVERVIEW.md section 5 for details)
pip install -r modeling/requirements.txt
python modeling/embed_paragraphs.py
python modeling/stage2_finetune.py --fold all && python modeling/stage2_finetune.py --summarize
python modeling/stage3_sequence.py && python modeling/stage4_links.py
python modeling/stage5_article.py && python modeling/stage6_evidence.py && python modeling/stage7_error_analysis.py
streamlit run app/streamlit_app.py
```

## Data handling

This repository contains article text extracted from a user-provided archive of Asahi Shimbun columns. Keep the repository **private** unless redistribution rights have been reviewed. The original HTML source files are not included; every record carries source file names and a SHA-256 hash of its body text for provenance.
