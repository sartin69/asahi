# Revised Computational Research Roadmap

## Current corpus state

The initial computational corpus is the 413 unique articles approved by the user on 2026-11-03. The 296 literal `war` matches are a subset. The 970-article canonical archive remains separate, and 129 expanded-keyword leads outside the 413 remain available for future review. See `approved_corpus_documentation.md` and `approved_corpus_inventory.csv` for counts, provenance, and current provisional classifications.

The 413 do not replace or recreate the claimed original 188-article humanities corpus. The exact 188-item list and the exact 59-item detailed-analysis subset remain unresolved. Preserve their provenance separately if those items become available.

## Technical direction

The pre-implementation architecture recommendation is in `war_narrative_architecture_recommendation.md`. WarNarrative is framed around supervised multi-label thematic classification, paragraph-level narrative-stage detection, human-evaluated evidence spans, scoped NER/relation extraction, and a later Streamlit audit interface. The core comparison is a TF–IDF linear baseline against a compact contextual classifier; a CRF sequence layer and supervised relation extraction are conditional on pilot label support.

This design is distinct from the existing Spatiotemporal Semantic Drift GNN project. WarNarrative will not center GAT–GRU drift forecasting, custom directional drift loss, Wasserstein semantic divergence, community drift modeling, or PCA semantic trajectories. A pretrained transformer may be used as a task-specific classifier comparison, not as a repeat of the drift-embedding pipeline.

## Current gate: annotation materials prepared

The user approved proceeding with the recommended roadmap on 2026-11-14 and approved all 30 proposed pilot articles. The annotation-development package is prepared: `annotation_codebook_v0.2.md`, `pilot_article_selection.csv`, `annotation_pilot_plan.md`, and `../outputs/annotation_pilot/annotation_pilot_workbook.xlsx`. All 30 article rows and 522 source paragraphs now contain assistant-draft labels; 125 proposed relationship edges span all 30 articles. No human annotation/adjudication or model training has been completed.

## Next gates

1. **User review of assistant drafts.** The user reviews and corrects the draft annotations across all 30 articles; draft decisions and qualitative confidence are not gold labels.
2. **Human agreement study.** If measuring inter-annotator agreement, two annotators work independently from source text and a frozen codebook without seeing the assistant draft; keep their copies separate and locked until both finish.
3. **Independent pilot coding.** Under the frozen version, both annotators independently code the five calibration articles and the other 25. Preserve raw submissions.
4. **Agreement and adjudication.** Calculate per-label and per-task agreement before adjudication; report raw counts, prevalence, confidence, ambiguity, and unstable estimates. Preserve raw and adjudicated values.
5. **Check task support.** Count positive/negative support for themes, narrative roles, features, evidence spans, entities, and relations. Do not train an extractor for unsupported relation classes. Empty relation cells are missing annotation, not negative examples.
6. **After human review, implement baselines.** Compare article-grouped TF–IDF one-vs-rest logistic regression / linear SVM with a compact contextual classifier, only where label support permits. Evaluate narrative-stage detection independently and keep all paragraphs of an article within a single fold.
7. **Evaluate evidence and errors.** Compare evidence spans with human marks and test faithfulness using deletion/occlusion. Analyze ambiguous/overlapping stage labels and compare predictions to adjudicated judgments.
8. **Build the Streamlit audit interface after model evaluation.** Show predictions, supporting text, uncertainty, model/version information, and human corrections as separate layers.

No human/gold labels, adjudicated labels, NER output, model training, or Streamlit app have been created in this phase. The workbook contains assistant-generated draft labels for five articles and 39 draft relationship edges, clearly marked for human review.
