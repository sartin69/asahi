# Calibration with the user — 2026-12-20

The user skimmed and approved the 413-article drafts, then answered five calibration questions shown with full source excerpts. Assistant draft vs user judgment:

| # | Item | Assistant draft | User judgment | Result |
|---|---|---|---|---|
| 1 | Scope when war is background: 15963388 (Hachiko sculptor killed in air raid) / 15922028 (Snufkin; WWII only as creation context) | In scope, Secondary / Out of scope, Incidental | Agrees | Match |
| 2 | Narrative suitability of 16014613 (Ishiba resignation) | Strong | Strong | Match |
| 3 | 15683750-P012 / P014 / P015 roles | Reflection / Narrative Development / Reflection | Reflection ("reflection and realization") / Lived Reality of Violence plus Narrative Development / Reflection ("reflection and contemplation") | P014 differs |
| 4 | Record plain continuation edges (15695299-P005 → P006, Thematic continuity) | Recorded | Keep | Match |
| 5 | Confidence: stated link = High; juxtaposition-only causal inference = Medium (15968379) | As described | Agrees; inference judged accurate | Match |

Rule adopted from item 3: a paragraph that reports a death or casualty toll also carries Lived Reality of Violence / Suffering. Applied in batches 265, 266 and 285 as a secondary role (15683750-P010, 15683750-P014, 15690579-P003, 16383071-P004), each with an uncertainty note. Whether Lived Reality should be primary instead is still open.

## Confidence calibration: article 15683750 (RIP Mohammed Mansour)

After confidence and labels were explained, the user reviewed every role label (P001-P017), every edge (20) and the three article labels for 15683750, agreed with all of them, and rated them all High. The assistant had rated most of them Medium and three paragraphs Low. User decisions are stored separately in `user_review_2026-12-20.csv`; assistant drafts and their confidences are not overwritten.

Interpretation: the assistant's confidence is more conservative than the user's. Assistant Medium should not be read as "probably wrong". Treat it as "defensible interpretation". When confidence is used to select evaluation data, prefer user-reviewed confidence where it exists.

## Round 3 (2026-12-20 17:34 UTC)

| # | Item | Assistant draft | User judgment | Result |
|---|---|---|---|---|
| 1 | Main role of a bare death-toll paragraph (15683750-P014) | Narrative Development primary, Lived Reality secondary | Same (option B) | Match; rule confirmed |
| 2 | 15715122 (tariff talks, war metaphors only) / 15696873 (tariffs, closing "global tragedy") | Out of scope, Incidental / Unclear, Incidental | Out of scope correct; second "not that relevant, not actually about war" | Match on relevance |
| 3 | 15749738-P013 / P014 | Reflection / Message | Reflection / Message connecting to present relevance | Match |
| 4 | 15690579-P003 → P004 (2025 quake vs 2008 cyclone) | Historical analogy | Historical analogy: same kind of event, not the same event | Match |
| 4b | Relevance of 15690579 (earthquake under military rule) | Central | "Kinda low relevance": the project focuses on war-based suffering, and this article is mainly natural-disaster suffering | Differs: user treats relevance as war-focused, whereas codebook v0.2 defines it as relevance to pain and suffering of any kind |
