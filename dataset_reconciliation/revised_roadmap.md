# Revised Computational Research Roadmap

## Current corpus state

The initial computational corpus is the 413 unique articles approved by the user on 2026-11-03. The 296 literal `war` matches are a subset. The 970-article canonical archive remains separate, and 129 expanded-keyword leads outside the 413 remain available for future review. See `approved_corpus_documentation.md` and `approved_corpus_inventory.csv` for counts, provenance, and current provisional classifications.

The 413 do not replace or recreate the claimed original 188-article humanities corpus. The exact 188-item list and the exact 59-item detailed-analysis subset remain unresolved. Preserve their provenance separately if those items become available.

## Technical direction

The pre-implementation architecture recommendation is in `war_narrative_architecture_recommendation.md`. WarNarrative is framed around supervised multi-label thematic classification, paragraph-level narrative-stage detection, human-evaluated evidence spans, scoped NER/relation extraction, and a later Streamlit audit interface. The core comparison is a TF–IDF linear baseline against a compact contextual classifier; a CRF sequence layer and supervised relation extraction are conditional on pilot label support.

This design is distinct from the existing Spatiotemporal Semantic Drift GNN project. WarNarrative will not center GAT–GRU drift forecasting, custom directional drift loss, Wasserstein semantic divergence, community drift modeling, or PCA semantic trajectories. A pretrained transformer may be used as a task-specific classifier comparison, not as a repeat of the drift-embedding pipeline.

## Next gates

1. **Human approval of annotation development.** Do not start annotation, pilot annotation, or model training until the user approves that phase.
2. **Refine annotation units and labels.** Define paragraph boundaries and evidence spans; keep themes, narrative stages, subject domains, suitability and relations as separate targets. Do not force every article into a fixed four-stage order or remove articles for limited narrative suitability.
3. **Pilot and assess agreement.** After approval, select a diverse pilot across war and non-war suffering domains and narrative forms. Independently annotate and adjudicate, then report label counts, disagreement, confidence and uncertainty.
4. **Check task support.** Determine whether each theme, stage, entity and relation has enough positive and negative examples. Unsupported relation types remain descriptive or qualitative.
5. **Run the model comparison after approval.** Use article-grouped evaluation to compare TF–IDF linear baselines with a compact contextual classifier. Evaluate stage detection separately. Keep all paragraphs from an article in one fold.
6. **Evaluate evidence and errors.** Compare evidence spans with human marks and test whether removing cited evidence changes predictions. Analyze ambiguous and overlapping stage labels and compare model predictions with adjudicated judgments.
7. **Build the Streamlit audit interface after model evaluation.** Show predictions, supporting text, uncertainty, model/version information and human corrections as separate layers. No model training, annotation, NER, relation extraction, or Streamlit app has started.
