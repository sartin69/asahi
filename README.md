# Asahi Vox Populi Computational Discourse Project

WarNarrative is a computational NLP research project on thematic and narrative development in Asahi Shimbun Vox Populi editorials about war and other forms of suffering.

## Current project state

- The canonical archive contains 970 unique article records.
- The initial computational corpus contains 413 user-approved unique articles.
- The 296 literal `war` matches are a subset of those 413 records.
- The 129 expanded-keyword possible-miss leads remain outside the approved set, in the separately retained archive pool.
- No annotation or model training has started.
- Subject-domain, thematic-relevance, and narrative-suitability values in the current files are preliminary rule-based cues, not gold labels.

## Main deliverables

- `outputs/dashboard/index.html` — standalone interactive dashboard with charts, filters, article search, full extracted text, provenance, and filtered CSV export.
- `outputs/dashboard/process-map.svg` — process map for the current corpus workflow.
- `outputs/human_review/approved_computational_corpus_human_review.xlsx` — review workbook with the approved 413 corpus and the separate archive and screening views.
- `dataset_reconciliation/approved_computational_corpus_413.jsonl` — approved corpus data.
- `dataset_reconciliation/approved_corpus_inventory.csv` — spreadsheet-friendly approved inventory.
- `dataset_reconciliation/approved_corpus_documentation.md` — corpus scope, statistics, and classification caveats.
- `dataset_reconciliation/war_narrative_architecture_recommendation.md` — pre-implementation technical design that differentiates WarNarrative from the GNN semantic-drift project.
- `dataset_reconciliation/revised_roadmap.md` — next research gates.

## Data handling

This repository includes article text extracted from the user-provided archive and records with local-source provenance. Keep the GitHub repository private unless the source and redistribution rights have been reviewed. The original HTML archive files remain in their original locations and are not duplicated here.

## Rebuild and review

The reconciliation and screening scripts are in the project root and `dataset_reconciliation/`. The dashboard can be opened directly in a browser from `outputs/dashboard/index.html`; it has no external runtime dependencies. The review workbook is in `outputs/human_review/`.

The prior humanities corpus claim of 188 articles and its 59-article convenience subset remain separate from the current 413-article computational corpus. Their exact manifests remain unresolved.
