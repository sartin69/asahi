# Codebook v0.3 addendum: war-focus rating (article level)

**Added:** 2026-12-20, on the user's decision to "add a separate war-focus rating".
**Status:** every rating is an assistant draft for the user's review. Nothing here is human-verified, and no model training should start until the user approves.

## Why this was added

During calibration the user said, "we are focusing on war based suffering." The user rated the Myanmar earthquake article (15690579) as low relevance, even though the codebook v0.2 **thematic relevance** label calls it Central for *suffering*. So that label stays as it is, and v0.3 adds a second, independent rating: how much the article is about **war**.

## Field

`war_focus`: one of Central / Substantial / Secondary / Incidental. It comes with these companion fields:
- `war_focus_rationale`
- `war_focus_confidence` (Low / Medium / High)
- `war_focus_evidence_ids`: the paragraphs whose `theme_war_armed_conflict` label is Yes
- `war_focus_boundary_flag`
- `adjudication_war_focus`: left blank for the user

## What counts as "war"

Organized armed conflict, current or historical, and its direct consequences:
- combat, occupation, bombing and atrocities committed in war
- the atomic bombings and the hibakusha
- war memory and war refugees
- the threat, preparation or prevention of war, including nuclear war

## Levels

| Level | Definition | Examples |
|---|---|---|
| **Central** | War is what the article is about. Remove it and there is no article. | 15683750 (Gaza), the A-bomb survivor pieces, Battle of Okinawa memory |
| **Substantial** | War is developed across several passages but shares the focus with another subject, such as base politics, diplomacy, a biography or a film. | Okinawa base rulings, Totto-chan's wartime evacuation |
| **Secondary** | War is meaningful context that supports a different main story or argument. | 15690579 (Myanmar earthquake under a civil-war regime) |
| **Incidental** | War is absent, passing, or only a metaphor ("battle" with an illness, "war" between shareholders). | Minamata disease, pandemic triage |

## Boundary cases (flagged; confidence set to Low)

Confidence is set to Low for these cases. They are rated by the default rules below until the user decides otherwise.
- **Political or state violence outside armed conflict.** Examples are the Uighur repression, the 1923 Kanto massacre, Tiananmen, Gwangju 1980 and the Khmer Rouge. They are rated Incidental to Substantial, depending on how close they are to war.
- **Military presence or incidents in peacetime.** Examples are crimes by U.S. base personnel and the Ehime Maru collision. They are rated Incidental or Secondary.
- **A disaster in a war-affected setting.** Examples are the earthquakes in Syria and Myanmar. They are rated Secondary or Substantial.
- **Cold War or nuclear tension without fighting.** Examples are the U-2 and balloon incidents and the Bikini test. They are rated Substantial or Central.

## How the drafts were made

1. A **reproducible baseline** was computed from the existing paragraph labels:
   - **Central:** the primary domain is War and at least 50% of paragraphs have the war theme.
   - **Substantial:** the primary domain is War with at least 25% war paragraphs, or War is any domain of the article with at least 40%.
   - **Secondary:** at least 15% war paragraphs, or War is any domain of the article.
   - **Incidental:** everything else.
   - If an article's suffering relevance is Incidental, it has no War domain and under 25% war paragraphs, the baseline is capped at Incidental.
2. **An article-by-article review** checked the baseline against each headline and, where it was unclear, the text. There are 98 explicit assistant overrides, followed by 11 user rulings (see below); 84 final ratings differ from the baseline, each with a written reason, in `dataset_reconciliation/build_war_focus_v03.py`.

Script: `dataset_reconciliation/build_war_focus_v03.py`. Outputs: `outputs/full_corpus_annotation/war_focus_ratings_v03.jsonl` and `.csv`. The consolidator merges these into `draft_annotations_current.jsonl`, `article_labels_draft.csv` and the review workbook.

## User rulings (2026-12-20)

The user ruled on the boundary cases: "do count state violence as war related but secondary, rate natural disasters in war torn nations as low".

| Rule | Applied rating | Articles |
|---|---|---|
| State or political violence outside armed conflict | **Secondary** (it counts as war-related) | 14333072 (Uighurs), 14355611 (deaths in detention), 14727516 (Khmer Rouge), 15536839 (Gwangju), 15822546 (Tiananmen), 14998366 (1923 massacre of Koreans), 15223258 (massacre after rice-shortage rumors) |
| Natural disaster in a war-torn nation | **Incidental** ("low" read as the bottom level) | 14836317 (Syria quake), 15690579 (Myanmar quake), 15014023 (Libya flood), 15565779 (Indian Ocean tsunami / Aceh) |

These ratings are marked `war_focus_user_ruling = Yes` with confidence set to High. They are still drafts for the user to review, and the adjudication field stays blank. Six boundary cases remain at Low confidence because the user did not rule on them: peacetime military incidents and Cold War tension (14191005, 14833351, 15183709, 15328628, 15341427, 15581291).
