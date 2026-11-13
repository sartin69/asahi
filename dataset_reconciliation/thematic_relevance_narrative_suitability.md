# Thematic Relevance and Narrative Suitability Rubric

These are independent article-level screening dimensions. Score them separately; an article may be highly relevant but structurally limited, or narratively rich with only secondary war content. These are pilot categories, not established gold labels.

## A. Thematic relevance

Rate the article body, not its title or related-story text. Consider war/armed conflict, civilian suffering, humanitarian crisis, historical memory, institutional violence, and ethical responsibility. Record the evidence paragraph IDs and a brief rationale.

| Rating | Operational definition |
|---|---|
| Central theme | War, suffering, memory, institutional violence, or ethical responsibility organizes the editorial's main argument |
| Substantial discussion | The issue receives sustained evidence or interpretation but is not the sole organizing subject |
| Secondary discussion | The issue contributes a meaningful example or supporting point to a broader topic |
| Incidental reference | A brief mention with little development or effect on the argument |
| Uncertain | Insufficient context or evidence to distinguish levels |

## B. Narrative suitability

Rate whether a computational annotator could identify a progression of meaningful segments and relationships. Do not infer suitability from thematic relevance alone. Record the specific segment IDs that support the rating.

| Rating | Operational definition |
|---|---|
| Strong narrative structure | Clear framing or opening device, developed evidence/story, interpretive movement, and present relevance; one or more explicit or inferable links between segments |
| Partial narrative structure | Some progression or link is identifiable, but one or more stages are weak, compressed, or absent |
| Limited narrative structure | Primarily expository or topical; little segment progression or few defensible relationships |
| Unclear or unsuitable | Boundaries or progression cannot be reliably identified from the article text |

## C. Article-level annotation fields

Use one row per article. Preserve annotator confidence and uncertainty. Do not use LLM-generated values as gold labels.

| Field | Entry |
|---|---|
| Article key / canonical URL / title / date | Exact values from canonical inventory |
| Thematic relevance | One rating above |
| Theme evidence | Paragraph IDs and short verbatim spans |
| Narrative suitability | One rating above |
| Narrative evidence | Paragraph IDs plus notes on framing, development, interpretation, relevance, and any links |
| Candidate relationship availability | None / adjacent only / non-adjacent / both / uncertain |
| Confidence | High / medium / low |
| Uncertainty note | Ambiguity, missing context, or competing readings |
| Adjudicated rating and rationale | Completed only after independent ratings are retained |

## D. Exploratory analyses enabled

After annotation, report cross-tabulations and article-level plots for thematic relevance by narrative suitability, and relationship presence/type by relevance category. Treat these as descriptive until sample size, category counts, and article-level uncertainty support inferential testing. To test whether relevance improves prediction, compare the same article-level split and model configuration with and without relevance metadata; prevent the metadata from leaking the answer into narrative-role labels. Compare the full 188-item corpus with a preregistered high-suitability subset, but retain and report all 188 articles in the primary historical corpus.

Do not claim a statistical association or predictive gain before annotation and evaluation. If the exact 188-item corpus is not recovered, run these analyses only on a clearly labeled reconstructed set and keep it separate from the historical primary corpus.
