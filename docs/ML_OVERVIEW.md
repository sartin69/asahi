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

## 5. Stages 2 to 8: the full system

Every stage uses the same fixed 5 folds grouped by article, so every number below is **out-of-fold**: each article is scored by a model that never saw it. Every number is **agreement with the AI-drafted, researcher-approved labels**, not accuracy against independent human gold.

```mermaid
flowchart LR
  P["7,171 paragraphs<br/>(413 articles)"] --> S2["Stage 2<br/>fine-tuned DeBERTa-v3<br/>role + themes + features"]
  P --> EMB["Frozen sentence<br/>embeddings (MiniLM)"]
  EMB --> S2b["Stage 2b<br/>frozen encoder +<br/>logistic regression"]
  S2b --> S5
  S2b --> S6
  EMB --> S3["Stage 3<br/>BiGRU / BiGRU+CRF<br/>role sequence"]
  EMB --> S4["Stage 4<br/>link ranking +<br/>relation type"]
  S2 --> S5["Stage 5<br/>article labels from<br/>paragraph predictions"]
  S2 --> S6["Stage 6<br/>evidence +<br/>faithfulness"]
  S5 --> S7["Stage 7<br/>error analysis"]
  S3 --> S7
  S4 --> S7
  S6 --> S8["Stage 8<br/>Streamlit explorer"]
  S7 --> S8
```

### Stage 2: does context beat word counts? (`modeling/stage2_finetune.py`)

- **Model:** `microsoft/deberta-v3-xsmall` (22M backbone parameters), fine-tuned end-to-end with three heads on one shared encoder (multi-task learning): role (6-way softmax, class-weighted cross-entropy), themes (8 sigmoid outputs, BCE with positive-class weights) and rhetorical features (8 sigmoid outputs).
- **Input:** the paragraph, paired with its context: "Paragraph i of n. Before: <previous paragraph> After: <next paragraph>". Truncation cuts the context, never the paragraph. Mean pooling over tokens.
- **Training:** AdamW, lr 5e-5, linear warm-up and decay, 2 epochs, batch 16, max 128 tokens, gradient clipping. Inside each training fold, 10% of articles are held out to pick the best epoch and to tune a decision threshold per theme and feature.
- **Why xsmall:** the run was CPU-only (about 22 minutes per fold). `modeling/colab_stage2.ipynb` runs the same script with `deberta-v3-base` on a free Colab GPU.
- **Why not RoBERTa:** the brief asked for a non-RoBERTa encoder. DeBERTa-v3 separates content and position attention and is a strong small encoder for classification.

**Stage 2b, the comparison** (`modeling/stage2b_frozen_encoder.py`): the same tasks with a **frozen** `all-MiniLM-L12-v2` sentence encoder and logistic-regression heads (role also gets the 12 position features). This asks whether full fine-tuning is worth it.

| Task (macro-F1) | Stage 1 TF-IDF | Stage 2b frozen MiniLM | **Stage 2 fine-tuned DeBERTa** |
|---|---|---|---|
| Role (6) | 0.70 | 0.71 | **0.75** (accuracy 0.76) |
| Role excluding *Other* | 0.64 | 0.65 | **0.70** |
| Themes (8) | 0.51 | **0.53** | 0.46 |
| Rhetorical features (8) | 0.41 | 0.44 | **0.46** |

Per role (fine-tuned): Other 0.99, Opening 0.78, Development 0.76, Message 0.72, Reflection 0.67, Lived reality 0.56. The two hard, meaning-dependent roles gain most over the baseline (Reflection 0.58 → 0.67, Lived reality 0.41 → 0.56, Message 0.64 → 0.72).

**Finding: fine-tuning with context helps roles but hurts themes.** A role depends on what is around the paragraph, so seeing the neighbours helps. A theme belongs to the paragraph itself, and the neighbours blur it: the fine-tuned model predicts the war theme on 58% of paragraphs, while 32% are labelled with it (war-theme F1 0.60, against 0.75 for the frozen encoder). The small model, 2 epochs and the class weights add to this. So the later stages take **roles from the fine-tuned model and themes from the frozen encoder** (a choice made on paragraph-level scores, before looking at any article-level result).

### Stage 3: do columns follow a narrative arc? (`modeling/stage3_sequence.py`)

Three models on identical inputs (frozen `all-MiniLM-L12-v2` sentence embeddings plus relative-position features):

| Model | Role macro-F1 | Accuracy |
|---|---|---|
| A. Independent logistic regression | **0.71** | 0.72 |
| B. BiGRU over the article's paragraphs | 0.69 | 0.71 |
| C. BiGRU + CRF (learned role transitions, Viterbi decoding) | 0.69 | 0.71 |

**Finding: the sequence layer does not help.** Once each paragraph knows its relative position, the arc is already captured; the GRU and CRF add parameters (overfitting on 330 training articles) without new information. This is a useful negative result. The arc itself is clear in the labels and in the learned CRF transitions: Opening is followed by Development 77% of the time, Development continues (54%) or turns to Reflection (27%), Lived reality is most often followed by Reflection, and the closing Message is followed by the end-of-column boilerplate (*Other*). See `modeling/results/stage3/transitions.csv`.

### Stage 4: can links between paragraphs be found? (`modeling/stage4_links.py`)

- **Candidates:** every pair of paragraphs (i < j) inside an article: 59,690 pairs, 6,089 of them annotated links.
- **The edges are positive-only**, so an unlinked pair is unlabelled, not a confirmed negative. Link detection is therefore scored as **ranking within each article**: R-precision (precision at k, with k = the article's number of annotated links), mean average precision (MAP) and ROC-AUC.
- **Features:** symmetric embedding features (|a−b|, a·b), cosine and TF-IDF similarity, distance, relative positions, shared capitalised names, lengths. Gradient boosting (HistGradientBoosting) vs logistic regression.

| Ranker | R-precision | MAP | ROC-AUC |
|---|---|---|---|
| Random | 0.11 | | |
| "Link adjacent paragraphs first" | 0.67 | 0.65 | 0.89 |
| Logistic regression | 0.55 | 0.60 | 0.90 |
| **Gradient boosting** | **0.76** | **0.80** | **0.95** |

Most links join nearby paragraphs, which is why the adjacency baseline is strong; gradient boosting beats it by learning when distant paragraphs connect (shared names, similar content, position).

**Relation type** (7 classes, on annotated links): balanced logistic regression on directional features (source and target embeddings side by side) reaches macro-F1 **0.28** (accuracy 0.38; 65% of links are *Thematic continuity*). Per type: Thematic continuity 0.50, Ethical generalisation 0.34, Past-to-present 0.31, Cause and consequence 0.31, Contrast 0.24, Personal-to-collective 0.14, Historical analogy 0.12. Relation type is the weakest task: the classes are rare and need reasoning about both paragraphs together (a cross-encoder would be the next step).

### Stage 5: can article labels be explained by their paragraphs? (`modeling/stage5_article.py`)

Each article becomes about 45 readable numbers built from its paragraphs' out-of-fold predictions: for each theme the mean probability, the maximum and the share of paragraphs predicted positive; the share of each role; the share of each rhetorical feature; and the number of paragraphs. A logistic regression on these predicts the article labels, and its coefficients say which paragraph signals push an article towards each label (`coefficients.csv`).

| Article label (macro-F1) | Stage 1 TF-IDF on the full text | **Stage 5 from paragraph predictions** |
|---|---|---|
| War focus (4 levels) | 0.49 | 0.46 (within one level: 0.89) |
| Suffering relevance (4 levels) | 0.32 | **0.45** |
| Narrative suitability | | 0.35 (342 of 413 are *Strong*) |

War focus from paragraph predictions is on a par with reading the whole text (on 413 articles a 0.03 gap is within noise), and relevance is clearly better. The main gain is **explainability**: the article label is now a function of named paragraph signals such as "share of war paragraphs". Using only the fine-tuned model's paragraph predictions gives war focus 0.29, because of the over-predicted war theme above; using only the frozen encoder gives 0.51 (all three are in `stage5/metrics.json`).

### Stage 6: is the evidence right, and is it faithful? (`modeling/stage6_evidence.py`)

Evidence was annotated at **paragraph level** (sentence spans were not narrowed), so evidence is evaluated per paragraph.

**A. Does the model point to the same paragraphs as the annotation?** For each article, the model's evidence is the 3 paragraphs with the highest war-theme probability. **Precision@3 = 0.79** with the frozen encoder (0.69 fine-tuned): about 4 of every 5 paragraphs the model highlights are annotated war-focus evidence. Caveat: the annotated war-focus evidence is the set of paragraphs labelled with the war theme, so this also measures war-paragraph detection.

**B. Is the evidence faithful?** This asks whether the prediction really depends on the highlighted text. It uses the ERASER tests (DeYoung et al., 2020) on a text model (TF-IDF + logistic regression for war focus, out-of-fold). The model's evidence is the 3 paragraphs whose removal lowers the predicted class probability most (occlusion).

| Evidence set (k = 3 paragraphs) | Comprehensiveness ↑ (drop when removed) | Sufficiency ↓ (drop when kept alone) |
|---|---|---|
| Model evidence (occlusion) | **0.079** | **−0.081** |
| Annotated evidence | 0.013 | 0.053 |
| Random paragraphs | 0.008 | 0.063 |

Removing the model's evidence hurts its prediction ten times more than removing random paragraphs, and the evidence alone keeps the prediction (even strengthens it: negative sufficiency), so the evidence is **faithful**. 60% of the occlusion paragraphs are also annotated evidence paragraphs. Annotated evidence is only slightly better than random for this model: the model's decision is spread over many words, not concentrated in the human-chosen paragraphs, which is a real (and common) gap between plausible and faithful explanations.

### Stage 7: error analysis (`modeling/stage7_error_analysis.py`)

The full report is `modeling/results/stage7/ERROR_ANALYSIS.md` (with `error_examples.csv`). Main points:
- Role errors are mostly between neighbouring roles in the arc: Development vs Lived reality, Development vs Reflection, Reflection vs Message. These are the boundaries the codebook calls hardest, so part of this is label ambiguity.
- Errors sit in the middle of articles: agreement is 0.79 for the first 20% of paragraphs, 0.68 for the middle and 0.95 for the last 20%.
- The model agrees more with labels the drafts marked High confidence (0.77) than Low (0.56; only 27 paragraphs), so the drafts' confidence carries some signal.
- War focus misses are mostly one level apart (46 of 413 articles miss by two or more levels); agreement is similar across years.
- Relation types other than *Thematic continuity* are the weakest point of the system.

### Stage 8: Streamlit explorer (`app/streamlit_app.py`)

`streamlit run app/streamlit_app.py` opens two pages:
- **Article explorer:** search and filter articles; for each, the approved vs predicted article labels, every paragraph's approved role, fine-tuned role and BiGRU+CRF role (disagreements highlighted), war-theme probability, approved vs predicted themes, the model's evidence paragraphs next to the annotated evidence, and the annotated links next to the model's top-ranked links.
- **Model results:** all stages' metrics side by side and the error-analysis report.

### How to run Stages 2 to 8

```bash
pip install -r modeling/requirements.txt
python modeling/embed_paragraphs.py            # frozen embeddings for Stages 2b-4 (a few minutes)
python modeling/stage2b_frozen_encoder.py
python modeling/stage2_finetune.py --fold all  # about 2 h on CPU; or use colab_stage2.ipynb
python modeling/stage2_finetune.py --summarize
python modeling/stage3_sequence.py
python modeling/stage4_links.py
python modeling/stage5_article.py
python modeling/stage6_evidence.py
python modeling/stage7_error_analysis.py
streamlit run app/streamlit_app.py
```

## 6. Limitations

- The labels are assistant drafts with researcher approval and calibration. They are not inter-annotator-validated gold.
- The archive analysis (section 3) uses averaged spaCy word vectors; Stages 3 and 4 use a sentence-transformer (MiniLM).
- Evidence was annotated at paragraph level, so evidence is evaluated per paragraph, not per sentence.
- Stage 2 was run with the smallest DeBERTa-v3 on CPU; the base model (Colab notebook) is expected to score higher.
- No independent human gold set: the researcher approved the drafts rather than coding a held-out sample blind, so label noise cannot be measured separately from model error.
- The relationship edges record positive links only. A missing edge is not a negative label.
- The archive is a snapshot (Dec 2020 to Mar 2026), and 2020 and 2026 are partial years.
