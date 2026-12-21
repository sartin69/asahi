# Approved Computational Research Corpus

## Corpus decision

On 2026-11-03, the user approved all 413 unique records in the `Review 413` collection for the initial computational research corpus. The 296 literal `war` body matches are already contained within those 413 records. They remain a subset and were not added as extra records. Approval represents the user's corpus decision; it does not assert that every article is centrally about war or is suitable for every narrative analysis.

## Separate corpus layers

| Layer | Records | Use |
|---|---:|---|
| Complete canonical archive | 970 | Preserved as the full source archive and expansion pool. |
| Approved initial computational corpus | 413 | The unique records approved from the broad screening collection. |
| Literal `war` body matches | 296 | A screening subset of the approved 413; do not add to the corpus count. |
| Expanded-keyword possible misses | 129 | Leads outside the 413 for later consideration; not included in the approved corpus by this decision. |
| Archive records outside the approved 413 | 557 | Retained in the archive; not automatically excluded from future human review. |

The 413 records retain source paths, canonical Asahi URLs, article IDs, original conflict-category screening cues, and the matched screening keywords. The original 970-file archive was not edited. The previously discussed 188-article humanities corpus and 59-article detailed-analysis subset remain historically distinct claims and are not silently equated with this 413-record computational corpus.

## Subject-domain scheme

Each approved article has a preliminary primary subject-domain cue and any additional domain cues. The categories are:

- War and armed conflict
- Humanitarian crises
- Natural disasters
- Historical suffering
- Social tragedies
- Other relevant subject

Multiple domains may apply to one article. The primary domain is the highest-scoring lexical cue under the transparent keyword rules in `approve_corpus.py`; secondary domains are retained rather than discarded. The original conflict-category screening cue is stored in its own field and is not overwritten by the subject-domain classification.

These labels are provisional metadata for exploration, not human-validated content codes. The counts do not establish that one subject domain is more common in the underlying publication population, and they should be checked during any later human review. In particular, the lexicon can miss implicit suffering or over-trigger on words used in another sense.

## Independent analytical dimensions

Thematic relevance (`Central`, `Substantial`, `Secondary`, `Incidental`) and narrative suitability (`Strong`, `Partial`, `Limited`, `Unclear`) remain separate from each other, from subject domain, and from corpus inclusion. Current values are inherited rule-based screening cues, not annotations. Every one of the 413 rows remains approved irrespective of those values.

This preserves an exploratory comparison of narrative structure across war-related and non-war-related representations of suffering, and across thematic relevance levels. No relationship or model performance claims have been made. Annotation materials are prepared for a 30-article pilot; assistant-generated draft labels now cover the 30 article records and their 522 paragraphs, with 125 proposed relationship edges for review. No human/gold labels, adjudications, or model training have started.

## Current statistics

- 413 approved unique articles; 0 duplicate additions from the 296 subset.
- 970 unique archive articles retained separately.
- Article-body text totals 7,171 extracted paragraphs and 173,378 words in the approved corpus; means are 17.4 paragraphs and 419.8 words per article.
- Publication dates span 2020-12-26 to 2026-03-25, based on the reconciled archive metadata.
- Sentence totals are not reported because sentence segmentation has not been performed.
- Preliminary primary-domain counts: War and armed conflict 326; Social tragedies 46; Humanitarian crises 19; Historical suffering 10; Natural disasters 8; Other relevant subject 4. These primary labels total 413.
- Additional domain cues overlap. Articles with any cue: War and armed conflict 389; Social tragedies 224; Historical suffering 206; Humanitarian crises 96; Natural disasters 42; Other relevant subject 8. These counts must not be summed as unique articles.
- Preserved conflict-screening cue counts (overlap allowed): World War II 160; Other war/conflict 112; Russia–Ukraine 102; Hiroshima–Nagasaki 53; Gaza–Israel 41; not identifiable from text screen 25. These are screening cues, separate from the subject domains.
- Existing heuristic thematic relevance counts: Central 133; Substantial 155; Secondary 60; Incidental 65.
- Existing heuristic narrative suitability counts: Strong 197; Partial 216. No records received Limited or Unclear from this preliminary rule set; this absence is not a human finding.

## Files

- `approved_computational_corpus_413.jsonl`: one JSON record per approved article, retaining article text-derived cues and provenance.
- `approved_corpus_inventory.csv`: spreadsheet-friendly inventory with approval, domains, original conflict cues, independent heuristic ratings, and provenance.
- `corpus_statistics.json`: archive and approved-corpus counts with caveats.
- `../outputs/human_review/approved_computational_corpus_human_review.xlsx`: review workbook with Review 413, Literal war 296, Possible misses, Archive 970, and a populated Approved corpus sheet.

The former `war_related_candidate_human_review.xlsx` is retained as the pre-approval review version. The approved workbook is a new file so an open copy of the former workbook cannot be overwritten accidentally.
