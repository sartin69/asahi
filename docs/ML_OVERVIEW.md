# WarNarrative: ML and NLP overview

## 1. Problem

The Asahi Shimbun's *Vox Populi, Vox Dei* is a short daily column of about 420 words in about 17 paragraphs. Humanities researchers study how it writes about war and suffering. They want answers to four questions:

- **What** themes of suffering appear?
- **How** does a column build its argument, from an opening image to lived experience, reflection and a closing message?
- **How** do paragraphs connect, for example through a historical analogy or a past-to-present link?
- **Where** is the evidence? Every judgement must point to exact source text.

This leads to four ML tasks at three levels of granularity.

| Level | Task | Type |
|---|---|---|
| Article | Thematic (suffering) relevance, narrative suitability, subject domain, **war focus** | 4-way ordinal / multi-class |
| Paragraph | Narrative **role**: Opening/Framing, Narrative Development/Evidence, Lived Reality of Violence/Suffering, Reflection/Interpretation, Message/Present Relevance, Other | Multi-class sequence labelling |
| Paragraph | 8 **themes** and 8 **rhetorical features** | Multi-label |
| Paragraph pair | **Relationships**: historical analogy, thematic continuity, contrast, cause and consequence, ethical generalisation, personal-to-collective, past-to-present | Pairwise / link prediction |
| Every label | **Evidence**: the verbatim supporting sentence or paragraph | Rationale extraction |

## 2. Data

```mermaid
flowchart LR
    S["1,270 source records<br/>3 scraped sources"] -->|"normalise URL, dedupe"| M["970 unique columns<br/>2020-12 to 2026-03"]
    M -->|"conflict / humanitarian /<br/>historical-violence screen<br/>+ researcher approval"| C["413 approved articles"]
    C -->|"codebook v0.2 / v0.3"| A["7,171 paragraphs<br/>6,096 relationship edges<br/>413 article label sets"]
```

**Provenance.** Each record keeps its source file names, source type, duplicate count, quality flags and a SHA-256 hash of its body text.

**Stable IDs.** Paragraphs are identified as `<ArticleID>-P###`, and their text is checked against the source on every rebuild.

**Annotation status.**
- Labels were drafted by an AI assistant under the codebook, with verbatim evidence for every label.
- The researcher skim-approved them and settled specific calibration rulings. Examples: death tolls also carry *Lived Reality*; state violence counts as war-related at the *Secondary* level; disasters in war-torn countries rate low on war focus. These rulings are logged in `outputs/full_corpus_annotation/calibration_log_2026-12-20.md` and the v0.3 codebook.
- The labels are **not** independently double-coded gold. Adjudication fields are left blank.

**Quality gate.** `audit_full_corpus_drafts.py` checks the following, and the dataset currently passes with 0 errors:
- one row per article
- paragraph counts and verbatim text match the source
- every value is from the controlled vocabulary
- every evidence span is a substring of its paragraph
- every edge endpoint exists
- coverage totals reconcile

**Label distribution (paragraph roles).**

| Role | Paragraphs |
|---|---|
| Narrative Development | 2,809 |
| Reflection | 1,417 |
| Other (bylines and boilerplate) | 1,238 |
| Lived Reality | 583 |
| Opening | 566 |
| Message | 543 |
| Uncertain or Mixed | 15 |

**War focus (codebook v0.3, articles).** This is a separate rating from suffering relevance.

| Rating | Articles |
|---|---|
| Central | 137 |
| Substantial | 74 |
| Secondary | 77 |
| Incidental | 125 |

## 3. Unsupervised analysis of the full archive (`analysis/`)

| Step | Method | Notes |
|---|---|---|
| Cleaning | Regex removal of the attribution line and the standard column blurb | Without it, every document shares the same final paragraph |
| Linguistic processing | spaCy 3.8 `en_core_web_md`: tokenisation, lemmatisation, stop words, NER (GPE, NORP, PERSON, EVENT, LOC, ORG) | 11.5k entity mentions; top entities are Japan, U.S., Tokyo, World War II, China, Ukraine |
| Document embeddings | IDF-weighted mean of 300-d spaCy word vectors over content tokens, mean-centred, L2-normalised | Centring removes the shared "average English" direction |
| Clustering | k-means for k = 6 to 14, chosen by cosine silhouette (k = 6, s = 0.12) | Low separation is expected for mixed-topic opinion columns |
| Cluster labelling | Class-based TF-IDF (BERTopic's labelling step) plus the titles nearest each centroid | Then named by hand |
| Visualisation | UMAP 2-D projection (cosine, 15 neighbours) | Shown as the dashboard's embedding map |
| Topic model | LDA, 12 topics, lemma counts (min_df 5, max_df 0.5), perplexity about 2,435 | Topic shares by year appear in the dashboard heatmap |
| Comparison | NMI between clusters and dominant topics: 0.22 | The two methods capture related but different structure |

**Clusters:**
- Everyday life, family and schools (185)
- Economy, work and governance (215)
- Nature, seasons and disasters (168)
- War and human suffering (123)
- Party politics and scandals (133)
- Geopolitics, nuclear and Okinawa (146)

**Selected LDA topics:**
- Russia–Ukraine and world conflicts: peaks at 24% of 2022's columns
- Japan's wartime history and Okinawa
- Gaza and Palestine
- Nuclear power and weapons
- Disasters and regional life
- Crime, police and justice

**Why both methods?** k-means gives each article one place in embedding space. LDA lets one column mix several topics, which suits a format that often moves from a seasonal image to a political point.

## 4. Supervised Stage 1 baselines (`modeling/`)

**Setup:**
- TF-IDF on word unigrams and bigrams, with sublinear TF, min_df 2 and max_df 0.9.
- Models: logistic regression (class-balanced) and a linear SVM.
- 5-fold cross-validation **grouped by article**, with fixed seed-42 folds saved in `modeling/splits/article_folds.csv`. No article's paragraphs appear in both train and test, and TF-IDF is fit inside each training fold only.
- The narrative-role task is run twice: text only, and text plus relative position in the article (deciles plus first/last flags).

**Summary results (logistic regression; the SVM is within about 0.02):**

| Task | Macro-F1 | Notes |
|---|---|---|
| Role, text + position | **0.70** | Accuracy 0.72. Majority-class macro-F1 0.09 |
| Role, text only | 0.53 | Position adds +0.17, so narrative roles are strongly positional |
| Role excluding *Other*, text + position | 0.64 | |
| Themes (8) | 0.51 | Micro-F1 0.57 |
| Rhetorical features (8) | 0.41 | |
| War focus (4) | 0.49 | Accuracy 0.63. 0.90 within one level. Majority class 0.125 |
| Suffering relevance (4) | 0.32 | Accuracy 0.57 |

**Per-label F1 for roles:**

| Role | F1 |
|---|---|
| Other | 0.99 |
| Opening | 0.84 |
| Narrative Development | 0.74 |
| Message | 0.64 |
| Reflection | 0.58 |
| Lived Reality | 0.41 |

**Per-label F1 for themes:**

| Theme | F1 |
|---|---|
| War / armed conflict | 0.73 |
| Ethical responsibility | 0.59 |
| Historical memory | 0.58 |
| Institutional violence | 0.57 |
| Civilian suffering | 0.48 |
| Humanitarian | 0.41 |
| Natural disaster / health | 0.38 |
| Other suffering | 0.34 |

**What the baselines show:**
1. Structure is learnable. Roles follow a strong positional arc: openings first, messages last.
2. *Lived Reality* and *Reflection* are the hard, meaning-dependent roles, which is where a contextual model should help.
3. Rare themes and the middle war-focus levels (*Substantial*, *Secondary*) are weak, which is a class-support problem.

Full metrics are in `modeling/results/stage1_metrics.json` and `stage1_per_label.csv`.

## 5. Roadmap

| Stage | Question | Plan |
|---|---|---|
| 2 | Does context beat word counts? | Fine-tune a non-RoBERTa encoder (DeBERTa-v3 or ModernBERT) with headline and neighbouring-paragraph context; per-label thresholds; class weighting |
| 3 | Do columns follow a narrative arc? | A sequence layer (BiLSTM or CRF) over paragraph embeddings; compare with Stage 2; visualise the learned role transitions |
| 4 | Can links between paragraphs be found? | Paragraph-pair cross-encoder. The edges are positive-only, so this is scored as ranking (precision@k), and rare relation types are reported rather than modelled |
| 5 | Can article labels be explained from paragraphs? | Aggregate paragraph predictions into war focus and relevance |
| 6 | Is the evidence right and faithful? | Compare attribution or select-then-predict rationales with the annotated evidence; check comprehensiveness and sufficiency |
| 7 | Does it match humans? | Error analysis, plus a small researcher-coded held-out set as real gold; an optional LLM zero-shot comparison |
| 8 | Presentation | Extend the dashboards with predictions shown next to the annotations |

## 6. Limitations

- The labels are assistant drafts with researcher approval and calibration. They are not inter-annotator-validated gold.
- The embeddings are averaged word vectors. A sentence-transformer encoder is a natural upgrade (it was not available in the build environment).
- The relationship edges record positive links only. A missing edge is not a negative label.
- The archive is a snapshot (Dec 2020 to Mar 2026), and 2020 and 2026 are partial years.
