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
    M1 --> M2["Next: contextual encoder, sequence model<br/>for narrative roles, relation ranking,<br/>evidence faithfulness"]
    E --> DB1["Annotated-corpus dashboard<br/>index.html"]
```

## What the ML is trying to do

The research questions:
1. **Themes.** Which suffering themes appear in each paragraph? Examples include war, civilian casualties, displacement, disaster and historical memory. This is multi-label.
2. **Narrative structure.** What role does each paragraph play (opening, evidence, lived reality, reflection, message), and how do paragraphs link (historical analogy, past-to-present, cause and consequence and so on)?
3. **Auditability.** Can every prediction point to the exact sentence or paragraph that supports it?

The design is deliberately distinct from the author's earlier *Spatiotemporal Semantic Drift GNN* project. That project tracks how single words drift over time. This one models the discourse structure of whole articles, using human-readable labels and evidence.

Full details are in **[docs/ML_OVERVIEW.md](docs/ML_OVERVIEW.md)**: methods, results, limitations and roadmap.

### Results so far

**Unsupervised, on all 970 articles:**
- k-means chose k = 6 (silhouette 0.12).
- The clusters are: everyday life and schools · economy and governance · nature, seasons and disasters · war and human suffering · party politics and scandals · geopolitics, nuclear and Okinawa.
- LDA found 12 topics, including Russia–Ukraine and world conflicts, Gaza and Palestine, Japan's wartime history and Okinawa, and nuclear power and weapons.
- Cluster and topic structure overlap only partly (NMI 0.22).

**Supervised Stage 1 baselines, on 413 articles with 5-fold cross-validation grouped by article:**

| Task | Model | Macro-F1 | Reference |
|---|---|---|---|
| Paragraph narrative role (6 classes), text + position | Logistic regression | **0.70** | Majority class: 0.09 |
| Paragraph narrative role, text only | Logistic regression | 0.53 | |
| Paragraph themes (8 labels) | Logistic regression | 0.51 | |
| Rhetorical features (8 labels) | Logistic regression | 0.41 | |
| Article war focus (4 levels) | Logistic regression | 0.49 | Accuracy 0.63; 0.90 within one level |

> Annotation status: the labels are assistant-drafted under the project codebook, approved by the researcher after a skim and calibrated on specific rulings. They are **not** independently double-coded gold labels, so these scores measure how well a model reproduces the draft annotation.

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
| `modeling/` | Stage 1 supervised baselines, fixed article-level folds and metrics |
| `outputs/dashboard/index.html` | Dashboard for the 413 approved articles: search, filters, full text, provenance, CSV export |
| `outputs/dashboard/archive_nlp.html` | Archive NLP dashboard for all 970 articles: embedding map, topics, topics over time, entities, explorer, provenance, CSV export |
| `outputs/human_review/`, `outputs/annotation_pilot/` | Reviewer workbooks used for corpus approval and the pilot |
| `docs/` | ML overview and workflow documentation |

## Running it

Both dashboards are single HTML files: open them in a browser. They need no server or internet.

```bash
# NLP analysis of the archive (about 1 minute)
pip install -r analysis/requirements.txt
python -m spacy download en_core_web_md
python analysis/nlp_pipeline.py
python analysis/build_nlp_dashboard.py

# Rebuild the annotation dataset, run the war-focus rating, rebuild the workbook, and audit
python dataset_reconciliation/consolidate_annotation_drafts.py
python dataset_reconciliation/build_war_focus_v03.py
python dataset_reconciliation/consolidate_annotation_drafts.py
python outputs/full_corpus_annotation/build_review_workbook.py
python dataset_reconciliation/audit_full_corpus_drafts.py

# Stage 1 supervised baselines (needs scikit-learn)
python modeling/stage1_baselines.py
```

## Data handling

This repository contains article text extracted from a user-provided archive of Asahi Shimbun columns. Keep the repository **private** unless redistribution rights have been reviewed. The original HTML source files are not included; every record carries source file names and a SHA-256 hash of its body text for provenance.
