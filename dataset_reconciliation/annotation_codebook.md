# Narrative Annotation Codebook v0.1 (superseded)

> Historical draft retained for provenance. Use [`annotation_codebook_v0.2.md`](annotation_codebook_v0.2.md) for the approved annotation-development phase; v0.2 broadens the suffering role beyond war, separates article-level dimensions, and revises relation-overlap and agreement procedures.

## Purpose and unit

Annotate English Vox Populi editorials to test how narrative roles, rhetorical choices, and relationships between passages construct meaning. The primary unit is a paragraph in source order. Preserve article ID, paragraph index, and exact text. Split a paragraph into sentence spans only when two functions cannot reasonably share one paragraph label or when the evidence span is shorter than the paragraph.

The original humanities framework is retained as a sensitizing framework, not a required sequence. “Idea and Narrative” informs Opening/Framing; “Reality of War” informs Reality of War; “Reflection and Irony” informs Reflection/Interpretation and selected rhetorical tags; “Message and Relevance” informs Message/Present Relevance. Narrative Development/Evidence is added to capture the middle of an argument. Roles may recur, overlap, or be absent; do not force an editorial into a four-stage arc.

## A. Narrative roles

Choose one primary role per paragraph when possible. Add a secondary role only when both functions are substantial. Use Mixed when no single role is dominant; Uncertain when evidence is insufficient; Other when the paragraph is meaningful but outside this scheme.

| Code | Definition | Include | Exclude |
|---|---|---|---|
| Opening / Framing | Establishes a scene, object, question, premise, or anecdote that frames the editorial | Everyday observation used as an entry point | Later evidence that develops the case |
| Narrative Development / Evidence | Adds event sequence, background, testimony, facts, or explanation that advances the editorial | Historical account, quotation, reported event | Pure evaluation without new support |
| Reality of War | Makes violence, deprivation, displacement, fear, death, or disruption concrete | Civilian experience and material consequences | General mention of war without human or material consequence |
| Reflection / Interpretation | Interprets evidence, raises a dilemma, expresses irony, or evaluates responsibility | Moral question, contradiction, inference | Mere quotation without editorial interpretation |
| Message / Present Relevance | Connects the discussion to a present responsibility, warning, lesson, or call | Past-to-present application or closing appeal | Historical fact with no present implication |
| Other | Coherent paragraph not represented above | Topic transition or unrelated editorial material | Use only after considering Mixed |
| Mixed | Two or more roles are inseparable and none is primary | Paragraph simultaneously narrates and interprets | Use secondary-role field if one role is dominant |
| Uncertain | Annotator cannot decide from local context | Ambiguous boundary, insufficient context | Do not use as a synonym for mixed |

## B. Rhetorical features (multi-label)

Tag only when the feature is textually evidenced. Multiple tags are allowed; absence is not a negative finding about the article as a whole.

| Feature | Operational definition |
|---|---|
| Personal anecdote | First-person or personal/family experience used in the argument |
| Historical allusion | Reference to a past event, figure, work, or period without asserting a comparison |
| Metaphor | Figurative mapping that frames an issue beyond literal description |
| Irony | Explicit or implied gap between stated position and observed reality |
| Quotation | Verbatim attributed speech or text used as evidence or framing |
| Moral questioning | A question that evaluates responsibility, justice, or obligation rather than requesting information |
| Historical analogy | Rhetorical comparison between distinct events across time; also annotate a relationship edge if two segments are linked |
| Emotional appeal | Language foregrounds affect (grief, fear, hope, shame) to shape interpretation |

## C. Narrative relationships (directed edges)

First annotate whether a meaningful relationship exists; only then assign one or more types. Source is the segment that supplies the premise, memory, evidence, or cause. Target is the segment that is interpreted, contrasted, explained, or generalized. Direction follows the rhetorical movement, not article chronology alone. An edge may point from a later paragraph back to an earlier one if the later paragraph reinterprets it. “Past-to-present” and “personal-to-collective” are also recorded as attributes because they can co-occur with other edge types.

| Type | Definition | Boundary rule |
|---|---|---|
| Historical analogy | One event is presented as a meaningful comparison to a distinct historical event | Require a comparative mapping, not merely a historical reference |
| Thematic continuity | Segments develop the same theme or motif without a stronger specific relation | Use as fallback; do not use when contrast, cause, or analogy applies |
| Contrast | Segments are juxtaposed to emphasize difference, contradiction, or reversal | Record the contrasted dimension in evidence |
| Cause and consequence | One segment explains, enables, or results from the other | Distinguish editorially asserted causality from temporal sequence |
| Ethical generalisation | A concrete case is used to support a broader moral principle or obligation | Link the case to the principle; do not label any concluding sentence automatically |
| Personal-to-collective transition | Individual or family experience is explicitly extended to a group, institution, or society | Also set scale-shift attribute; may co-occur with ethical generalisation |
| Past-to-present connection | A past event or memory is explicitly made relevant to a current event or responsibility | Also set temporal attribute; may co-occur with historical analogy |

For every candidate edge, record source segment ID, target segment ID, relation type(s), direction, exact supporting text span(s), annotator confidence (high/medium/low), uncertainty flag, and a short note. Annotate adjacent and non-adjacent pairs. A shared topic alone is not an edge. For pilot annotation, exhaustively review all ordered paragraph pairs in the selected article; mark unrelated pairs as no-edge so relation recall can be evaluated.

## Annotation procedure and agreement

1. Two annotators independently code the same 5 calibration articles, discuss disagreements, and revise examples and boundary rules.
2. Independently annotate a further 10 pilot articles. Double-code all pilot articles if feasible; for the full corpus, double-code at least 20% stratified by conflict/theme and year.
3. Calculate Krippendorff’s alpha (nominal) for primary role; report per-label agreement and confusion matrix. For multi-label rhetorical features, report per-label agreement/F1 and prevalence. For relations, measure agreement separately for edge existence and relation type on the same candidate pair set; report precision/recall/F1 and alpha where appropriate.
4. Adjudicate after agreement statistics are computed. Keep original labels, adjudicated labels, disagreement reason, confidence, and codebook version.
5. Do not use LLM output as gold. If used to help screening, keep it separate from annotation and require human verification.

## Unresolved decisions for the pilot

Check whether Reality of War is a role that can be distinguished from Narrative Development/Evidence, whether paragraphs often require multi-role labels, and whether Personal-to-collective is sufficiently distinct from Ethical generalisation. If agreement is low, revise definitions or merge labels before training. Do not report model suitability by label until human counts exist.
