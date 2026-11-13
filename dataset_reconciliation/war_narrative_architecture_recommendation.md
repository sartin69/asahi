# WarNarrative Architecture Recommendation

## Decision status

This is a pre-implementation architecture recommendation. It authorizes no annotation, model training, or relation-label production. Human approval is still required before annotation development begins.

## Research objective

WarNarrative should test whether computational NLP can identify both the themes an editorial discusses and the narrative functions through which it develops them. It should also test whether sentence or paragraph evidence makes those predictions easier to inspect and whether the evidence reflects the model's actual behavior.

## Technical separation from the existing GNN project

The supplied [Spatiotemporal Semantic Drift GNN README](https://github.com/sartin69/Spatiotemporal-Semantic-Drift-GNN/blob/main/README.md) describes RoBERTa representations, GAT message passing over social-network topologies, GRU temporal forecasting, and a custom directional loss; it also describes Wasserstein evaluation. WarNarrative should use a different task formulation and output: supervised multi-label theme decisions, paragraph-level narrative-stage labels, supporting evidence spans, narrowly defined entity/relation records, and human-auditable article views.

WarNarrative should not implement semantic-drift forecasting, community influence graphs, PCA trajectories, custom directional drift loss, or Wasserstein semantic divergence. A pretrained encoder may appear as one classifier baseline. The contribution would be its direct supervision for discourse functions and its human-evaluated evidence, not a new embedding-drift architecture.

## Data readiness and constraints

The current approved set has 413 unique articles, 7,171 extracted paragraphs, and 173,378 words. It has no human gold labels for themes, narrative stages, evidence spans, entities, or relations. Existing subject-domain, thematic-relevance, and narrative-suitability values are rule-based preliminary cues; they must not be used as training targets or held out as test truth.

The effective training sample size depends on the annotation unit and label support. The 7,171 paragraphs are nested in only 413 articles, so they are not 7,171 independent documents. Paragraph splits from one article must remain in the same evaluation fold. Rare relationship types may not support supervised extraction after annotation.

## Recommended architecture

Use a modular pipeline with paragraph IDs and offset-preserving text segmentation as the shared record layer:

1. **Multi-label theme classification.** Predict independently whether each approved theme applies to an article. For evidence inspection, add paragraph-level theme labels to the pilot schema. Start with TF–IDF word unigrams/bigrams and character n-grams using one-vs-rest logistic regression. Compare a one-vs-rest linear SVM as a second traditional baseline. These models are fast on CPU, work with sparse annotated data, and expose class-specific feature weights; they can miss long-distance context and may overvalue vocabulary. Scikit-learn supports one-vs-rest multi-label learning with a binary-indicator target matrix. [Scikit-learn OneVsRestClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.multiclass.OneVsRestClassifier.html)
2. **Contextual classification comparison.** Fine-tune a compact encoder-only transformer directly for the same article-level and paragraph-level targets, after traditional baselines and a label-volume check. Use the same article-level folds and target definitions. The transformer can represent context and paraphrase beyond exact lexical matches, but requires more labeled examples, more compute, and careful handling of long articles. Do not train on weak screening cues as if they were gold labels. If 413 article labels are the only human labels available, treat transformer results as exploratory and report uncertainty.
3. **Narrative-stage detection.** Annotate paragraphs as the unit of progression, preserving the refined categories and the `Other`, `Mixed`, and `Uncertain` outcomes. First compare an independent paragraph classifier (TF–IDF linear model) with a contextual paragraph classifier. Then, only if dense sequence annotations show repeatable transitions and adequate support, test a linear-chain CRF over paragraph representations or classifier scores. A CRF models a label sequence conditioned on observations; it does not require a GNN or a recurrent drift model. [Lafferty, McCallum & Pereira, Conditional Random Fields](https://repository.upenn.edu/cis_papers/159/)

   Do not hard-code the four humanities stages as a mandatory order. Permit skipped, repeated, mixed, and uncertain stages where annotators find them. Compare the original four-stage interpretation to the refined operational labels as a documented mapping, not as forced one-to-one equivalence.
4. **Evidence and explainability.** Ask annotators to mark the sentence or paragraph evidence supporting each theme and stage. For the linear baseline, rank evidence using signed feature contributions aggregated to source spans. For a transformer, compare Integrated Gradients with sentence/paragraph deletion or occlusion. Integrated Gradients is a model attribution method, not proof that a highlighted passage is a complete explanation. Evaluate both alignment to human evidence and behavioral faithfulness. The ERASER benchmark frames rationale evaluation around human-rationale alignment and faithfulness; later work cautions that individual faithfulness metrics can be manipulated or incomplete, so use complementary tests rather than one score. [Integrated Gradients paper](https://arxiv.org/abs/1703.01365), [ERASER](https://aclanthology.org/2020.acl-main.408/), [Goodhart’s Law Applies to NLP’s Explanation Benchmarks](https://aclanthology.org/2024.findings-eacl.88/)
5. **Named entities and relations.** Use a pretrained spaCy NER pipeline as an exploratory entity layer, then manually audit a stratified sample for people, organizations, places, conflicts/events, and dates. The default NER recognizer predicts contiguous spans and can be adapted with labeled examples; its off-the-shelf output is not a gold layer. [spaCy NER documentation](https://spacy.io/usage/linguistic-features#named-entities)

   Keep relation extraction limited to the human-defined narrative relationship schema. First count relation types during the pilot and build candidate segment pairs. If enough positive and negative article-level pairs exist, compare a transparent pair classifier with a contextual pair classifier. Require source segment, target segment, type, direction, evidence, confidence, and uncertainty in the gold format. Pair counts grow quickly and rare links create severe imbalance, so a descriptive human-coded analysis may be more defensible than a learned extractor.
6. **Human-facing application.** After a later approval, use Streamlit for article lookup, filters, model comparison, paragraph-level predictions, highlighted evidence, confidence/uncertainty, source links, and human corrections stored separately from model output. The interface should distinguish model predictions from human adjudications and expose the model version and explanation method used for each display.

## Architecture comparison

| Approach | Role in WarNarrative | Data required | Limitations | Compute | Evaluation |
|---|---|---|---|---|---|
| Traditional ML: TF–IDF + one-vs-rest logistic regression / linear SVM | Mandatory multi-label theme baseline; paragraph-stage baseline | Human article labels; passage labels for passage analysis; positive and negative examples for each label | Sparse context, lexical shortcuts, threshold sensitivity, weak handling of long-range relations | Low; CPU | Article-grouped macro/micro F1, per-class precision/recall and PR-AUC, calibration, error review |
| Contextual transformer classifier | Comparison for article themes and paragraph stages, only after label audit | Same gold labels as baseline; enough examples across classes; article IDs and fixed paragraph boundaries | Higher variance with small data, long-input handling, attribution is not inherently faithful, higher compute | Moderate; GPU helpful for tuning, CPU inference possible but slower | Same folds and labels as traditional models; per-class metrics, calibration, bootstrap intervals at article level |
| Sequence labeling: independent stage classifier, then CRF if justified | Detect narrative progression across paragraph order | Dense paragraph labels over complete articles; consistent boundary guidance; enough transition examples | Annotation-intensive; local transition bias can force stereotyped order; mixed/uncertain labels complicate transitions | Low to moderate for CRF; transformer emissions cost more | Paragraph macro-F1/confusion, exact and ±1-paragraph boundary F1, sequence-level error analysis |
| Evidence methods: linear feature contribution, Integrated Gradients, deletion/occlusion | Return candidate supporting sentences/paragraphs for a predicted theme or stage | Human evidence spans for a held-out article sample; fixed explanation unit and tie rules | Attribution can be unstable; deletion can create out-of-distribution text; agreement is not the same as causal faithfulness | Low for linear; moderate for transformer attribution; occlusion can be costly | Span/token precision-recall/F1 or overlap against human spans; sufficiency/comprehensiveness or deletion effect; stability under small input changes; qualitative error review |
| Information extraction: pretrained NER, scoped relation classifier | Surface named actors/events and optionally typed links between annotated segments | NER audit spans; relation source/target/type labels and hard negatives; domain-specific adjudication | Off-the-shelf NER misses historical names and ambiguous roles; relation pairs are sparse and easy to overgenerate | Low for existing NER; moderate for fine-tuning/pair inference | Exact and relaxed span F1 for NER; relation detection/type F1 plus exact source-target-direction match |

## Experimental protocol

### Human labels before model labels

- Preserve article-level and paragraph-level annotation separately. Annotators label themes, narrative function, supporting evidence spans, and confidence/uncertainty; relation edges are separate records.
- Use independent double annotation for the pilot subset, then adjudicate. Report agreement by class and unit using an appropriate chance-corrected statistic such as Krippendorff's alpha, alongside raw agreement and disagreement examples. Rare labels should not be summarized by one aggregate score.
- Keep existing keyword-screening and heuristic ratings as metadata only. They can support stratified sampling but cannot define the gold target.

### Model comparison and splitting

- Compare the same TF–IDF linear baseline and contextual classifier on article-level, group-aware splits. No paragraph from a test article may appear in training.
- If class counts permit, use repeated article-level cross-validation with multi-label balance. Keep model selection/threshold tuning inside training folds. Add a later-year holdout only as a clearly labeled temporal stress test; the short and incomplete 2026 period may leave too few examples for stable estimates.
- For multi-label themes, report per-class and macro/micro F1, precision, recall, PR-AUC where defined, calibration, and confusion/error examples. Treat exact-set accuracy as supplementary because it penalizes a partly correct multi-label set heavily.
- Evaluate narrative-stage detection independently from theme classification. Report per-stage confusion, macro-F1 and boundary agreement. Audit overlapping/ambiguous stages separately and retain Mixed/Uncertain errors instead of silently converting them to a single stage.
- Evaluate explanations against human-marked evidence and with model-behavior perturbations. Report both; do not describe a highlight as faithful because it merely resembles a human rationale.
- Evaluate entity/relation extraction on article-grouped examples. Relation metrics must include source/target/direction correctness, not just relation-type accuracy.
- Compare predictions with human judgments and preserve disagreements as an analysis set. Do not make claims about category differences, predictive improvement, or narrative relationships until these tests have been run.

## Recommended implementation sequence after approval

1. Approve annotation-development scope, units, codebook and annotator workflow.
2. Pilot and adjudicate theme, stage, evidence-span and entity/relation labels. Revise the codebook based on disagreement.
3. Calculate class and relation support. Decide which tasks have enough data for supervised experiments; keep unsupported tasks descriptive.
4. Implement and evaluate traditional baselines.
5. Add the contextual classifier comparison and sequence model only where the label support justifies them.
6. Evaluate explanations independently and complete ambiguity-focused error analysis.
7. Build the Streamlit inspection interface around the evaluated model outputs and human audit trail.

No training run, annotation record, named-entity output, relation output, or Streamlit application has been created in this planning phase.
