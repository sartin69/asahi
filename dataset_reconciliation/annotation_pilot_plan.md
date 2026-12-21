# Annotation Pilot Preparation and Decision Log

## Status

Annotation-development approval has been given, and the user approved all 30 proposed pilot articles on 2026-11-14. Assistant-generated first-pass suggestions now cover all 30 articles, 522 paragraphs, and 125 proposed relationship edges. Each populated row is marked for human review. No human annotation or adjudication has been completed, and no model has been trained. The 413 approved records remain unchanged.

## Pilot selection

The pilot contains 30 unique articles already in the approved 413. It is a purposive codebook stress test, not a random or representative sample. It retains conflict-focused narratives and adds five records selected for broader suffering themes: pandemic triage, tsunami memory, accidental civilian loss, refugees, and historical/institutional violence. The sample spans 2020–2025; it has no 2026 article. Its design intentionally over-represents narrative contrasts and should not be used to estimate corpus distributions.

| Sampling view | Records | Basis |
|---|---:|---|
| War/conflict and historical narratives | 25 | Covers Russia–Ukraine, Gaza–Israel, World War II, Hiroshima/Nagasaki, nuclear risk, civilian experience, testimony, art, historical analogy, institutional responsibility, and ethical appeals. |
| Broader non-war or cross-domain suffering cases added | 5 | Pandemic/public health, natural disaster, accident, refugees, and historical social violence. |
| Paragraphs supplied verbatim with stable IDs | 522 | Paragraphs split from the reconciled master article bodies; paragraph counts match the approved inventory for all 30 selected articles. All 522 now have assistant-draft labels. |
| Proposed relationship edges | 125 | Positive candidate links across all 30 articles. The sheet also retains unused slots for additional human-suggested edges; blank slots are not negative labels. |

The sample is distributed across years as follows: 2020 (1), 2021 (3), 2022 (7), 2023 (5), 2024 (1), and 2025 (13). The sample is weighted toward 2025 and does not cover 2026. It is not suitable for year-level trend claims.

Primary subject-domain values shown in the pilot sheet are still preliminary lexical cues: War and armed conflict (23), Social tragedies (3), Humanitarian crises (2), Natural disasters (1), Historical suffering (1). The five broader-domain cases are deliberate oversampling, not a sample estimate. Multiple additional domain cues can overlap. Original conflict-category cues are preserved in separate columns, including apparent mismatches such as a tsunami article receiving an Hiroshima/Nagasaki cue; those cues must not be treated as truth.

## Annotation steps

1. The user reviews the assistant draft labels for all 30 articles, returns corrections, and confirms the codebook interpretation. Draft labels and confidence ratings are suggestions, not labels of record.
2. For inter-annotator agreement, two annotators independently code from the source text and frozen codebook without seeing the assistant draft; keep their files separate from the review workbook.
3. Compare independent human coding, document revisions, freeze a codebook version, then independently recode the five calibration articles and code the other 25. Keep submissions separate and locked until both are complete.
4. Calculate agreement before adjudicating. Use the methods in the codebook; report prevalence and uncertainty alongside statistics. If the class support is too low, mark the measure as unstable instead of implying a reliable estimate.
5. Adjudicate after the reliability snapshot and preserve raw labels, adjudicated labels, notes, annotator IDs, timestamps, and codebook version.
6. Revisit label definitions and relationship support before deciding whether a relation extraction task is learnable. Blank relation rows are unannotated, not negatives; a future supervised extractor needs a fixed candidate-pair set and explicitly reviewed hard negatives.

## Main files

- `annotation_codebook_v0.2.md` — operational definitions, boundaries, overlap rules, evidence rules, agreement protocol.
- `pilot_article_selection.csv` — 30 article IDs, actual headlines, URLs, sampling rationale, and clearly marked preliminary cues.
- `../outputs/annotation_pilot/annotation_pilot_workbook.xlsx` — review workbook with assistant-draft suggestions for all 30 articles and 522 paragraphs; proposed relationships are recorded for all 30; source article text is prefilled verbatim.

## Gate after preparation

The next action is for the user to review and correct the assistant drafts. Any later inter-annotator study should use separate copies without draft labels to reduce anchoring. Model implementation remains out of scope until human labels, agreement, and task support have been reviewed.
