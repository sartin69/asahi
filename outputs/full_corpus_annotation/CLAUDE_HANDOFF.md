# Claude Handoff — WarNarrative Full-Corpus Annotation

## Start here

This is a handoff for continuing the WarNarrative project from the current workspace. Assistant-draft, full-depth annotation of all 413 user-approved articles was completed on 2026-12-20. The immediate task is the user's review of those drafts. Do not begin model training or full ML implementation until the user approves the reviewed annotation dataset.

Workspace: `C:\Users\sarth\Desktop\Asahi`

## Project aim and research objective

WarNarrative investigates whether computational NLP can identify both (1) what themes appear in Asahi Shimbun Vox Populi editorials about war, tragedy, pain, and suffering, and (2) how those themes develop through narrative structure. The research also asks whether predictions can be made interpretable and auditable by identifying the exact supporting sentences or paragraphs.

The approved computational corpus is 413 unique articles. The larger 970-article archive is preserved separately. The original 188-article humanities collection and Claude's 59-article convenience subset are historical research context; the 59 are not a representative sample or gold standard. The user explicitly approved all 413 articles for the initial computational corpus, including articles about non-war suffering. Do not drop records based on a later low-relevance or low-suitability judgment. Record such judgments while retaining articles.

## Current immediate task

Assistant-draft annotation of all 413 approved articles is complete (verified 2026-12-20). The current task is the user's review of the draft annotation dataset. Do not start model training, baselines, or dataset freezing until the user has reviewed and approved the annotations.

Completed draft coverage:

- Article-level scope fit, subject domain(s), thematic relevance, narrative suitability, rationale, confidence/uncertainty, and supporting paragraph IDs for 413/413 articles.
- Paragraph-level primary role, independent theme and rhetorical-feature labels, verbatim evidence, confidence, uncertainty and note for 7,171/7,171 paragraphs, including attribution and boilerplate paragraphs labelled `Other`.
- 6,096 positive candidate relationship edges. No edge does not mean a negative edge; relation scans remain candidates for human review.

All assistant work is marked `Assistant draft — user review`; adjudication fields are blank.

## Research roadmap and architecture constraints

The eventual system should be technically distinct from the user's prior project, “Spatiotemporal Semantic Drift GNN,” which already uses RoBERTa embeddings, GAT-GRU spatiotemporal graph modeling, custom directional drift loss, Wasserstein distance, semantic drift prediction, and PCA trajectories. Do not make those techniques central or replicate that pipeline.

## What happens after labeling

The next phase is annotation review and dataset preparation. Model training has not started. Follow this sequence and do not skip the human review gate:

1. **Complete pilot review.** The user approved all 30 pilot articles for inclusion, but assistant draft labels in the pilot workbook are not yet human-reviewed or adjudicated. Have the user review/correct the pilot labels and refine the codebook where categories overlap or cause confusion.
2. **Apply the settled codebook to the full corpus.** Review the 413-article draft labels against the finalized definitions. Keep article-, paragraph-, evidence-, and relationship-level annotations distinct. Preserve provenance and uncertainty.
3. **Measure annotation agreement.** Arrange independent coding of a shared sample, calculate agreement separately for each label dimension, inspect disagreements, and preserve each annotator's raw labels. Record adjudicated labels and reasons separately; never overwrite the original decisions.
4. **Freeze and validate a versioned dataset.** Validate stable IDs, paragraph boundaries, verbatim evidence, and relationship endpoints. Report actual label distributions, missingness, and class imbalance from the reviewed data.
5. **Assess what the data can support.** Check example counts and agreement for every relationship type and narrative label. If a class is too rare or unreliable, keep it exploratory or qualitative rather than implying a model can learn it robustly.
6. **Only after the user approves the reviewed dataset, run experiments.** Start with traditional ML baselines (for example TF-IDF with logistic regression or linear SVM), then compare suitable contextual classifiers. Evaluate multi-label thematic classification and narrative-stage detection separately. Use splits that prevent article or paragraph leakage.
7. **Evaluate evidence and analyze errors.** Compare sentence/paragraph evidence identification with human spans; test whether explanations faithfully reflect model behavior. Inspect ambiguous or overlapping narrative stages and compare predictions with human judgments.
8. **Build/update the Streamlit dashboard and roadmap.** Present reviewed corpus statistics and model results with provenance, evidence, and limitations. Keep the interactive audit experience usable for non-technical viewers.

The central checkpoint before any model development is a reviewed, quality-checked, versioned annotation dataset. The user's approval of all 413 articles approves corpus membership; it does not constitute approval of draft labels or authorize training before annotation review.

For each method, report data requirements, limits, cost, class imbalance, and task-appropriate metrics. Compare automated outputs to human judgments. Do not add complex neural architectures for appearance alone.

## Annotation dimensions and controlled labels

Narrative role is separate from themes/features. Current role labels:
- Opening / Framing
- Narrative Development / Evidence
- Lived Reality of Violence / Suffering
- Reflection / Interpretation
- Message / Present Relevance
- Other
- Mixed
- Uncertain

Use the codebook in `dataset_reconciliation/annotation_codebook_v0.2.md`; do not force every article into the old four-stage humanities framework. Preserve the relationship between the original humanities framework and refined computational labels in documentation.

Themes (multi-label): War / armed conflict; Civilian suffering or casualties; Humanitarian crisis / displacement / hunger / aid; Natural disaster or public-health catastrophe; Historical memory / atrocity / trauma; Institutional violence / state or organizational responsibility; Ethical responsibility / justice / obligation; Other suffering (describe).

Rhetorical features (multi-label and independent): Personal anecdote; Historical allusion; Metaphor; Irony; Quotation; Moral questioning; Historical analogy; Emotional appeal.

Relationship types: Historical analogy; Thematic continuity; Contrast; Cause and consequence; Ethical generalisation; Personal-to-collective transition; Past-to-present connection. Be conservative: distinguish analogy from equivalence, avoid inventing causality, and preserve uncertainty.

Article dimensions must remain independent:
- Scope fit: In scope / Out of scope / Unclear.
- Subject domains: War and armed conflict; Humanitarian crises; Natural disasters; Historical suffering; Social tragedies; Other relevant subject.
- Thematic relevance: Central / Substantial / Secondary / Incidental.
- Narrative suitability: Strong / Partial / Limited / Unclear.

## Authoritative data and current files

- Approved corpus manifest: `dataset_reconciliation/approved_computational_corpus_413.jsonl`
- Source-derived master: `dataset_reconciliation/cleaned_master_dataset.jsonl`
- Codebook: `dataset_reconciliation/annotation_codebook_v0.2.md`
- Pilot workbook: `outputs/annotation_pilot/annotation_pilot_workbook.xlsx` (user approved all 30 pilot articles; assistant drafts are not gold labels)
- Consolidator: `dataset_reconciliation/consolidate_annotation_drafts.py`
- Structural audit: `dataset_reconciliation/audit_full_corpus_drafts.py` → `outputs/full_corpus_annotation/structural_audit_report.json`
- Current combined draft: `outputs/full_corpus_annotation/draft_annotations_current.jsonl`
- Spreadsheet-friendly exports: `outputs/full_corpus_annotation/article_labels_draft.csv`, `paragraph_labels_draft.csv`, `relationship_edges_draft.csv`
- Review workbook: `outputs/full_corpus_annotation/WarNarrative_Annotated_Draft_413.xlsx` (built by `build_review_workbook.py`; the 344-article workbook is kept unchanged)
- Coverage table: `outputs/full_corpus_annotation/annotation_coverage.csv`
- Progress/readme: `outputs/full_corpus_annotation/README.md`
- Incremental annotation builders: `dataset_reconciliation/build_annotation_batch_<number>.py` (latest 287); superseded unexecuted batch 265 draft in `dataset_reconciliation/superseded/`
- Incremental data: `outputs/full_corpus_annotation/annotation_batch_<number>.jsonl`

Do not assume these counts are current; re-run the consolidator and audit first. At the 2026-12-20 checkpoint: 413/413 article label rows, 7,171/7,171 paragraph rows, 6,096 edges, 0 articles and 0 paragraphs remaining. The audit passes every check except two pre-existing issues from earlier batches, left unchanged for the user to decide. Resolved 2026-12-20 at the user's request: both issues are now corrected by logged rules in the consolidator (14 entries marked 'User-approved' in `schema_normalization_log.csv`), source batches are unchanged, and the audit passes with zero errors. A focused review file for batches 265-287 is `Review_batches_265-287_suitability_and_edges.xlsx`. Original issues:

- 8 article rows with non-controlled scope values: 14995805 (`Outside scope`); 15103717, 15158507, 15218430, 15227579, 15238008, 15248647, 15285885 (`Borderline / review`).
- 6 boilerplate paragraphs (15603946-P017-P019, 15603947-P017-P019, from batch 254) with `theme_other_suffering = Yes` and `no_target_theme = Yes`.

## Exact continuation point

1. Wait for the user's review of `WarNarrative_Annotated_Draft_413.xlsx` / the CSV exports. Record any corrections as versioned review data; never overwrite the assistant drafts or treat them as gold.
2. Done: the two audit issues were resolved with the user's approval (see above).
3. Await the user's return of `Review_batches_265-287_suitability_and_edges.xlsx`, then apply decisions as versioned review data. Review points flagged in batches 265-287: narrative suitability is Strong for 68 of 69 articles (possibly lenient); Thematic continuity is the dominant edge type; 16085951-P003 contains a source-text date oddity (Xinhai Revolution, 1922), preserved verbatim.
4. Done (2026-12-20): codebook v0.3 war-focus rating drafted for all 413 articles (see the v0.3 section below). The user ruled on state violence and on disasters in war zones (applied). Six boundary cases remain flagged for an optional ruling.
5. Only after the user approves the reviewed dataset, continue with the "What happens after labeling" sequence above.

## Reproducibility and validation expectations

For each batch, use stable IDs `<ArticleID>-P###` and retain exact paragraph boundaries/text from the source master. Keep provenance and screening cues as metadata; screening cues are not human labels. Each paragraph gets an explicit Yes/No for each theme and rhetorical-feature label, plus a no-target-theme indicator. Use exact source text for evidence; never paraphrase evidence. Mark all assistant work as `Assistant draft — user review`; leave adjudication fields blank.

After consolidation, audit:
- Exactly one article row per drafted article.
- Paragraph count and verbatim text match source for every drafted article.
- Every article label has rationale and controlled domain/value.
- Every paragraph has role, all theme/feature fields, and evidence.
- Every edge uses allowed relationship type, resolves both endpoints, and contains evidence.
- No duplicate article or paragraph IDs.
- Coverage totals agree with the approved manifest and source paragraph count.

Preserve the original 970 archive and approved corpus. Do not commit or push unless the user asks. No model training until the user has reviewed/approved the annotations.

## User approval record (2026-12-20)

The user skimmed the 413-article drafts and approved them on 2026-12-20, saying a line-by-line review was too much work, and offered to answer calibration questions about how they judge labels. This is a skim approval, not a line-by-line human review or adjudication. Labels remain marked as assistant drafts. Any model trained on them learns the assistant's judgments, and evaluation against them is not evaluation against independent human labels. Calibration answers from the user should be recorded with the codebook version and compared with the drafts before freezing a dataset version.

Calibration (2026-12-20): the user answered five calibration questions; 4 of 5 matched the drafts. One rule was adopted: paragraphs reporting deaths or casualty tolls also carry Lived Reality of Violence / Suffering (applied as a secondary role in batches 265, 266, 285). See `calibration_log_2026-12-20.md`. Model training has not started.

## Codebook v0.3: war-focus rating (2026-12-20)

The user chose to keep the v0.2 suffering-relevance labels and add a separate article-level **war-focus** rating (Central / Substantial / Secondary / Incidental). See `dataset_reconciliation/annotation_codebook_v0.3_war_focus.md`.

- Builder: `dataset_reconciliation/build_war_focus_v03.py`. It uses a reproducible baseline from the paragraph war-theme labels plus 98 reviewed overrides, each with a reason. 75 of the overrides change the baseline.
- Outputs: `outputs/full_corpus_annotation/war_focus_ratings_v03.jsonl` and `.csv`. The consolidator merges them into `draft_annotations_current.jsonl`, `article_labels_draft.csv` and `WarNarrative_Annotated_Draft_413.xlsx`, using the new `war_focus*` columns.
- Initial assistant distribution: Central 137, Substantial 77, Secondary 73, Incidental 126. This was superseded by the user rulings below.
- 13 boundary cases are flagged at Low confidence. They cover non-war state violence, peacetime military incidents, disasters in war zones, and Cold War tension.
- 15690579 (Myanmar earthquake) is rated Secondary, which matches the user's calibration.
- Run order: `consolidate_annotation_drafts.py` -> `build_war_focus_v03.py` -> `consolidate_annotation_drafts.py` -> `outputs/full_corpus_annotation/build_review_workbook.py` -> `audit_full_corpus_drafts.py`.
- Verified: the builder is byte-identical on re-run, and the audit reports `passed: true` with no errors. The audit now also checks the war-focus values, rationale, evidence IDs, blank adjudication and draft status.
- All war-focus ratings are assistant drafts, and `adjudication_war_focus` is blank. No model training until the user approves.

- **User rulings (2026-12-20):** state violence outside armed conflict is war-related but Secondary (7 articles). Natural disasters in war-torn nations are rated low, applied as Incidental (4 articles, including 15690579). These rows are marked `war_focus_user_ruling = Yes`. After the rulings, the distribution is Central 137, Substantial 74, Secondary 77, Incidental 125. Six peacetime-military and Cold War boundary cases remain at Low confidence.

## Archive NLP analysis and Stage 1 baselines (2026-12-20)

**Archive NLP analysis.** At the user's request, ahead of an interview, the staged training plan was paused and an unsupervised analysis of all 970 archive records was added.
- Location: `analysis/`. Steps and re-run commands are in `analysis/README.md`.
- Methods: spaCy `en_core_web_md` (lemmas, NER), IDF-weighted word-vector embeddings, and k-means with k = 6 chosen by silhouette. Clusters are labelled with c-TF-IDF and mapped with UMAP. LDA uses 12 topics; cluster/topic NMI is 0.22.
- Dashboard: `outputs/dashboard/archive_nlp.html` (offline, search, provenance, CSV export). The builder is standard-library only and gives byte-identical output on the device.
- Talking points: `analysis/INTERVIEW_TALKING_POINTS.md`.

**Stage 1 baselines.** `modeling/stage1_baselines.py` was run in the cloud container; the device cannot pip-install scikit-learn. Results are in `modeling/results/`. Setup: TF-IDF with logistic regression or a linear SVM, 5-fold CV grouped by article.

| Task | Macro-F1 | Notes |
|---|---|---|
| Themes | 0.51 | |
| Rhetorical features | 0.41 | |
| Paragraph role, text + position | 0.70 | 0.53 text only |
| War focus | 0.49 | Accuracy 0.63; 0.90 within one level |
| Suffering relevance | 0.32 | |

The labels are assistant drafts, so these scores do not measure agreement with human gold.

## Stages 2–8 built (2026-12-25)

The user asked to build the full system ("ok lets do it fully now") and declined a hand-coded gold sample ("i approved your labels and analysis, that should be enough"). Every score is therefore reported as **agreement with AI-drafted, researcher-approved labels**, never as human gold.

- Code: `modeling/common.py`, `embed_paragraphs.py`, `stage2_finetune.py`, `stage2b_frozen_encoder.py`, `stage3_sequence.py`, `stage4_links.py`, `stage5_article.py`, `stage6_evidence.py`, `stage7_error_analysis.py`, `colab_stage2.ipynb`, `app/streamlit_app.py`. Results are in `modeling/results/stage2…stage7/`.
- All stages use the fixed article-grouped folds in `modeling/splits/article_folds.csv`; all predictions are out-of-fold.
- Headline results: roles 0.75 macro-F1 (fine-tuned DeBERTa-v3-xsmall, CPU, 2 epochs); themes 0.53 (frozen MiniLM, which beats fine-tuning on themes); BiGRU/CRF adds nothing over an independent classifier with position; link ranking R-precision 0.76 (vs 0.67 for adjacency); relation type 0.28; article relevance from paragraph predictions 0.45 (vs 0.32); evidence precision@3 0.79; occlusion evidence is faithful (ERASER comprehensiveness 0.079 vs 0.008 random).
- Environment notes: transformers 5 loads checkpoints in their stored dtype (fp16 for deberta-v3), which caused NaN after the first AdamW step on CPU, so the encoder is loaded with `dtype=torch.float32`. DeBERTa tokenizers need `sentencepiece`, `tiktoken` and `protobuf`.
- Next useful steps: run `colab_stage2.ipynb` (deberta-v3-base on GPU); a blind human-coded sample would separate label noise from model error; a cross-encoder for relation types.
