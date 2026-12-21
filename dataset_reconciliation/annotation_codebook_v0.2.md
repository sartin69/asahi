# WarNarrative Human Annotation Codebook v0.2

## Status and scope

This is the proposed operational codebook for a human pilot on the user-approved 413-article computational corpus. It prepares annotation; it does not remove articles or start model training. All 413 remain in the approved corpus irrespective of suitability, relevance, or annotation judgments. The original 970-record archive remains separate. The workbook now contains assistant-generated draft suggestions for all 30 pilot articles; these are visibly marked, uncalibrated, and awaiting human review.

Article-level labels, paragraph-level labels, evidence spans, and relationship edges are distinct records. Do not infer one from another. The existing keyword-based relevance, suitability, subject-domain, and conflict-cue fields are screening metadata only; they must be hidden or visually separated during annotation to reduce anchoring.

## Annotation units and stable IDs

- **Article:** one canonical Asahi URL / article ID. Article-level judgments describe the whole editorial.
- **Paragraph:** the primary narrative unit, preserved in source order and copied verbatim. Stable ID: `article_id-P001`, `article_id-P002`, etc. Do not merge across source paragraph boundaries.
- **Sentence:** use sentence IDs such as `article_id-P003-S02` only when evidence is shorter than a paragraph or a paragraph has distinct functions that cannot be represented clearly at paragraph level. Keep the original paragraph ID as the parent.
- **Evidence span:** select the shortest complete sentence(s) that support a label. Copy text exactly; do not paraphrase. Store sentence IDs and exact text. If a spreadsheet cannot preserve character offsets reliably, sentence IDs plus verbatim text are the primary locator.
- **Relationship edge:** a directed link between source and target paragraph/sentence IDs. Source is the segment that provides the premise, case, memory, cause, or contrast; target is the segment that uses, interprets, generalizes from, or contrasts with it. Direction is rhetorical, not necessarily chronological.

## Article-level dimensions (independent)

### 1. Research-scope fit

Mark **In scope**, **Out of scope**, or **Unclear** for whether the article substantively represents pain, suffering, violence, loss, displacement, humanitarian need, or ethical responsibility concerning human harm. This is an annotation flag, not permission to remove a record. If Out of scope, retain it and explain why; the corpus owner decides any later scope change.

### 2. Subject domain

Choose one primary domain and any number of secondary domains. Use the dominant subject of the editorial, not a keyword match. Multiple domains are valid.

| Domain | Include |
|---|---|
| War and armed conflict | Current or historical organized armed conflict, occupation, military violence, or its consequences. |
| Humanitarian crises | Displacement, refugee protection, famine, aid access, or large-scale urgent civilian need. It can overlap war. |
| Natural disasters | Earthquake, tsunami, typhoon, flood, epidemic/pandemic, or other hazard and its consequences. |
| Historical suffering | Past atrocity, persecution, disaster, or collective trauma treated as a subject of memory or interpretation. |
| Social tragedies | Accidents, disease, institutional abuse, civilian deaths, or other non-war harms and losses. |
| Other relevant subject | In-scope human suffering not captured above; explain it in notes. |

Record the original conflict-category screening cue in its own field; never overwrite it with this human label.

### 3. Thematic relevance to pain and suffering

Rate **Central**, **Substantial**, **Secondary**, or **Incidental** based on the article's overall focus and development, not the headline alone.

| Level | Decision rule |
|---|---|
| Central | Human pain, suffering, harm, loss, or responsibility is the organizing subject; removing it would change the article's central argument. |
| Substantial | Developed through multiple passages or a major part of the argument, but shares focus with another subject. |
| Secondary | Meaningful and more than a passing mention, but supports a different primary argument. |
| Incidental | Brief mention, analogy, or context only; the article would retain its main argument without it. |

Record a brief rationale and evidence paragraph IDs. If no qualifying human suffering is identifiable, use Incidental plus **research-scope fit = Out of scope** and explain. Do not silently omit the record.

### 4. Narrative suitability

Rate **Strong**, **Partial**, **Limited**, or **Unclear** for whether the article provides observable, annotatable narrative functions and links. This is suitability for the proposed analysis, not writing quality or thematic relevance.

| Level | Decision rule |
|---|---|
| Strong | Several clearly identifiable functions and at least one meaningful development, interpretive move, or cross-paragraph relation; boundaries and evidence are reasonably clear. |
| Partial | Some identifiable functions, but progression or links are sparse, compressed, or mixed. |
| Limited | Mostly list-like, expository, or single-function text with few defensible changes in narrative function or inter-segment relations. Keep and annotate what is present. |
| Unclear | Text quality, extraction, context, or genuine ambiguity prevents a confident suitability judgment. Describe the issue. |

Rate suitability independently from thematic relevance. A central suffering article can be Limited; an incidental reference article can still have a Strong narrative structure about another subject.

## A. Paragraph narrative roles

Assign one **primary role** when a function dominates. Add one **secondary role** only when a second function is also substantial. Use Mixed only when two or more roles cannot reasonably be ranked; use Uncertain only when the text/context is insufficient. These roles can recur, be skipped, and appear in any order. There is no required four-stage sequence.

| Role | Operational definition | Include | Do not confuse with |
|---|---|---|---|
| Opening / Framing | Establishes the scene, object, question, premise, voice, or anecdote that gives the editorial its entry point. | An everyday detail or question that frames the later argument. | A later paragraph that adds evidence to an already established frame. |
| Narrative Development / Evidence | Supplies event sequence, background, testimony, quotation, facts, or reasoning that advances the account or argument. | Historical account, reported event, supporting explanation. | Pure evaluation without new development or support. |
| Lived Reality of Violence / Suffering | Makes the material, bodily, emotional, or social consequences of harm concrete. Includes war and non-war suffering. | Civilian experience, displacement, grief, deprivation, injury, disruption, fear. | A bare conflict/hazard mention without lived consequence; historical information serving only as context. |
| Reflection / Interpretation | Interprets evidence, identifies irony/contradiction, raises an ethical dilemma, or evaluates significance. | A moral question or explicit inference. | A quotation or fact with no interpretive function in its paragraph. |
| Message / Present Relevance | States a warning, lesson, responsibility, implication, or call that makes the argument relevant beyond the immediate account. | A past-to-present implication or concluding appeal. | A conclusion that merely restates facts without broader relevance. |
| Other | Coherent function not covered above, such as a brief transition or unrelated editorial aside. State the function. | A meaningful but out-of-scheme passage. | Mixed, which means multiple listed roles are inseparable. |
| Mixed | Two or more listed roles are both substantial and no primary role is defensible. Record the component roles in notes. | A paragraph that simultaneously presents lived harm and interprets it with no dominant function. | A paragraph where one role is primary and another can be secondary. |
| Uncertain | Available text or context does not support a reliable decision. State what is missing or ambiguous. | Corrupt/truncated text or unresolved local ambiguity. | Mixed or Other. |

**Legacy humanities mapping:** “Idea and Narrative” informs Opening / Framing; “Reality of War” informs Lived Reality of Violence / Suffering; “Reflection and Irony” informs Reflection / Interpretation and can also motivate rhetorical tags; “Message and Relevance” informs Message / Present Relevance. Narrative Development / Evidence is explicit in the computational scheme to capture intervening exposition and argument. This is a conceptual mapping, not a one-to-one conversion or mandatory sequence. The broadened “Lived Reality” label extends the old war-focused stage to non-war suffering while retaining the original construct as a subset.

## B. Paragraph themes and rhetorical features

These are independent multi-label fields. A theme says **what subject/content is present**; a rhetorical feature says **how the passage is expressed**; a narrative role says **what the paragraph does in the editorial**. Do not infer a feature from a role or vice versa. Mark every feature Yes/No/Unclear; blank means not yet annotated, never No.

### Thematic tags (multi-label)

- War / armed conflict.
- Civilian suffering or casualties.
- Humanitarian crisis / displacement / hunger / aid.
- Natural disaster or public-health catastrophe.
- Historical memory / atrocity / trauma.
- Institutional violence / state or organizational responsibility.
- Ethical responsibility / justice / obligation.
- Other suffering (describe).
- No target theme evident.

Multiple tags can co-occur; tag only when the passage supports it. “No target theme evident” should not co-occur with any positive target theme.

### Rhetorical features (multi-label)

| Feature | Include | Boundary |
|---|---|---|
| Personal anecdote | A narrator's, family's, or named person's lived experience is used as an illustrative account. | A biographical fact alone is not an anecdote unless narrated as experience. |
| Historical allusion | A past event, period, person, or cultural work is invoked. | Reference alone; no comparative claim is required. |
| Metaphor | A non-literal mapping frames the topic. | Do not tag conventional literal terms unless they carry a clear figurative use in context. |
| Irony | A marked gap between expectation/claim and reality creates critical meaning. | Mere misfortune or contrast without an ironic stance is not enough. |
| Quotation | Attributed direct speech or quoted text is reproduced. | Paraphrase is not quotation; record attribution when available. |
| Moral questioning | A question evaluates obligation, justice, complicity, or responsibility. | Information-seeking questions are excluded. |
| Historical analogy | The text explicitly compares distinct events across time. | A historical allusion alone is insufficient; identify both poles. Link the passages when they are separately expressed. |
| Emotional appeal | Emotionally salient language is used to shape interpretation or response. | Ordinary negative/positive description alone is not enough; record the textual cue. |

## C. Narrative relationships

Create an edge only when the target uses, develops, interprets, explains, contrasts with, or generalizes from the source. Shared topic or temporal order alone is not a relationship. Review adjacent paragraph pairs and then scan the full article for non-adjacent links. Record positive edges; retain uncertain candidates in notes. A blank row is unannotated, not a negative edge.

| Relationship | Operational rule | Overlap rule |
|---|---|---|
| Historical analogy | Target explicitly maps one event/person/condition to a distinct historical event/person/condition. | If the analogy links past and present, also set the past-to-present attribute; do not create two duplicate edges. |
| Thematic continuity | Target deliberately continues or develops a motif/theme from source, with no more specific relation available. | Fallback only; do not use when another type states the link more precisely. |
| Contrast | Target juxtaposes source to stress a difference, contradiction, reversal, or failed expectation. | Distinguish contrast from mere different topics. |
| Cause and consequence | Source is asserted or clearly presented as causing/enabling the target, or target as a consequence of source. | Record the direction of causality; temporal sequence alone is insufficient. |
| Ethical generalisation | A concrete case/evidence is used to support a broader principle, obligation, or moral judgment. | Usually case → principle. If the text instead moves from a principle to a case, note this direction. |
| Personal-to-collective transition | A specific person's/family's experience is explicitly extended to a group, institution, or society. | Also mark the scale shift. It can coexist with ethical generalisation when a distinct moral rule is stated. |
| Past-to-present connection | A past event/memory is explicitly applied to current events or present responsibility. | Use as a temporal attribute on a more specific relation where possible; use as the primary type when no other type fits. |

For every edge record: source segment ID, target segment ID, type, source→target direction note, exact supporting text (or sentence IDs plus verbatim quote), confidence (High/Medium/Low), uncertainty (Yes/No) and a note. Relations may skip paragraphs and may point from a historical source to later contemporary interpretation. If a later paragraph reinterprets an earlier one, direction remains earlier source → interpreting target; explain the rhetorical direction in the note.

### Relation overlap decision order

When more than one description seems possible, choose the most specific **primary** relation and optionally a distinct secondary type only if the text supports both: (1) explicit event-to-event comparison → Historical analogy; (2) explicit causal claim → Cause and consequence; (3) explicit oppositional juxtaposition → Contrast; (4) concrete-to-moral principle → Ethical generalisation; (5) individual-to-group scale shift → Personal-to-collective; (6) past/current relevance → Past-to-present; (7) otherwise deliberate continuation → Thematic continuity. Past-to-present and personal-to-collective may be retained as attributes even where another primary type wins. Do not multiply edges to encode attributes.

## Evidence, confidence, and uncertainty

Use High confidence when the text directly supports the label and boundaries; Medium when supported but context-dependent; Low when plausible but ambiguous. Use Unclear/Uncertain only with an uncertainty note. Evidence should be minimal, verbatim, and tied to stable segment IDs. If a label has no defensible passage, do not invent evidence; mark uncertainty or No as appropriate.

## Pilot and agreement protocol

1. **Review the assistant drafts separately.** The suggestions across all 30 pilot articles are starting points for user review only. Correct them against the source text; do not treat the assistant's confidence as calibrated or use the draft as gold. Evidence excerpts currently copy full paragraphs and should be narrowed to minimal supporting sentences during review.
2. **Blind independent human coding for agreement.** If measuring inter-annotator agreement, give two human annotators copies without the assistant draft so they independently apply the frozen codebook. A corrected assistant draft is not an independent annotator judgment.
3. Two human annotators independently code five calibration articles. Compare interpretation and revise wording/examples. Freeze the codebook before reliability annotation.
4. Re-annotate the five calibration articles independently under the frozen version, then independently code the remaining 25. Do not discuss those records until both submissions are locked. The proposed 30-article sample is purposive and diverse, not statistically representative.
5. Record article-level scope fit, domains, thematic relevance, narrative suitability, paragraph roles, paragraph themes/features, minimal evidence, and positive relationship edges. Each annotator works from identical paragraph segmentation and stable IDs.
6. Calculate agreement before adjudication: Krippendorff's alpha (nominal) for article and primary-role categories where estimable; per-label positive/negative agreement and prevalence for multi-label fields; sentence-level exact/overlap F1 for evidence; directed edge match and type agreement for relationships. Include raw agreement and confusion/disagreement examples. Flag metrics as unstable when a class is rare or absent. Do not average away rare-class failures.
7. For positive edges nominated independently, report matched edge precision/recall/F1 over the annotators' union and adjudication. This does not estimate true negative-edge agreement. A supervised relation model needs a later fixed candidate-pair set with explicit Yes/No/Uncertain decisions and hard negatives.
8. Adjudicate only after reliability is calculated. Preserve both raw labels, adjudicated label, reason, confidence, codebook version, annotator ID, and timestamp. Never overwrite a disagreement with the adjudication.

## Pilot decision questions

- Can annotators separate Lived Reality of Violence / Suffering from Narrative Development / Evidence when a paragraph both reports and humanizes an event?
- Does Mixed occur often enough to retain, or should primary plus secondary roles suffice?
- Are Reflection / Interpretation and Message / Present Relevance distinguishable in non-concluding passages?
- Do Historical analogy and Past-to-present connection remain separable with the primary-type/attribute rule?
- Are thematic relevance and narrative suitability actually independent in practice?
- Do non-war suffering articles use the same roles and relation patterns as conflict-focused editorials?
- Do extraction or segmentation defects block reliable evidence spans?

Revise the codebook only with documented examples and version changes. Assistant-generated suggestions are not gold; only human-reviewed and, where applicable, adjudicated labels can be treated as reference annotations.
