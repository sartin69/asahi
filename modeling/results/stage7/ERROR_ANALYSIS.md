# Stage 7: error analysis

All numbers compare out-of-fold model predictions with the **AI-drafted, researcher-approved labels**. They measure agreement with those labels, not accuracy against an independent human gold standard.

## 1. Narrative roles (Stage 2 fine-tuned transformer)

Rows are the approved label, columns the prediction.

| approved \ predicted | Opening | Development | Lived reality | Reflection | Message | Other |
|---|---|---|---|---|---|---|
| Opening | 456 | 51 | 8 | 47 | 4 | 0 |
| Development | 103 | 1956 | 399 | 305 | 37 | 9 |
| Lived reality | 2 | 89 | 426 | 52 | 14 | 0 |
| Reflection | 33 | 192 | 102 | 966 | 124 | 0 |
| Message | 7 | 29 | 13 | 81 | 411 | 2 |
| Other | 5 | 4 | 0 | 2 | 2 | 1225 |

### Most common confusions

* **Development predicted as Lived reality**: 399 paragraphs. Example (14108388-P006): “Nakagawa alerted the nation to the latest surge of serious cases of COVID-19 that are getting out of hand for front-line medical personnel.”
* **Development predicted as Reflection**: 305 paragraphs. Example (14062298-P005): “But he also wrote many songs that captured the intricate emotions of lovers in messy relationships, causing my teenage pulse to race in front of television.”
* **Reflection predicted as Development**: 192 paragraphs. Example (14062298-P002): “The show featured five of Nakanishi's big hits, including "Tegami" (The letter), "Anata nara Dosuru" (What would you do?) and "Kyo de Owakare" (We part today).”
* **Reflection predicted as Message**: 124 paragraphs. Example (14108388-P014): “And seeing to this, I believe, merits priority over discussing penalties for wayward businesses and individuals, especially if overworked front-line medical…”
* **Development predicted as Opening**: 103 paragraphs. Example (14191005-P002): “The words are: "umi" (sea), "inochi" (life), "ai" (love) "yujo" (friendship), "kibo" (hope), "heiwa" (peace), "inori" (prayer), "yasuragi" (peace of mind) and…”
* **Reflection predicted as Lived reality**: 102 paragraphs. Example (14191005-P010): ““I feel unbearably sad,” he wrote. When the cause of the accident was announced, it was “incredible.””

### Agreement by position in the article

| position | agreement | paragraphs |
|---|---|---|
| end (last 20%) | 0.95 | 1506 |
| middle | 0.68 | 4133 |
| start (first 20%) | 0.79 | 1517 |

### Agreement by the draft's own confidence

If the drafts' High/Medium/Low confidence is meaningful, the model should agree more often on High-confidence labels.

| draft confidence | agreement | paragraphs |
|---|---|---|
| High | 0.77 | 3473 |
| Low | 0.56 | 27 |
| Medium | 0.75 | 3656 |

## 2. Themes (frozen-encoder model)

| theme | approved positives | false positives | false negatives |
|---|---|---|---|
| war_armed_conflict | 2328 | 525 | 628 |
| civilian_suffering_casualties | 802 | 745 | 256 |
| humanitarian_displacement_hunger_aid | 393 | 244 | 211 |
| natural_disaster_public_health | 239 | 625 | 95 |
| historical_memory_atrocity_trauma | 1643 | 1165 | 428 |
| institutional_violence_responsibility | 1529 | 1059 | 355 |
| ethical_responsibility_justice | 1708 | 1148 | 399 |
| other_suffering | 914 | 1084 | 417 |

## 3. Article war focus (Stage 5, from paragraph predictions)

| approved \ predicted | Central | Substantial | Secondary | Incidental |
|---|---|---|---|---|
| Central | 77 | 38 | 16 | 6 |
| Substantial | 31 | 17 | 16 | 10 |
| Secondary | 5 | 19 | 24 | 29 |
| Incidental | 2 | 7 | 23 | 93 |

### Misses of two or more levels (46 articles)

* 14191005: approved **Incidental**, predicted **Substantial**: 20 years on from submarine-boat collision that claimed 9 lives
* 14328942: approved **Incidental**, predicted **Central**: Gagarin led life of agony after the first manned flight into space
* 14422595: approved **Substantial**, predicted **Incidental**: Japan is in crisis, and this is no time to be complacent
* 14546996: approved **Central**, predicted **Secondary**: Ukrainian poet’s anger at tyranny rings out with painful urgency
* 14556473: approved **Central**, predicted **Incidental**: An everyday morning routine is a luxury denied by war
* 14561385: approved **Central**, predicted **Secondary**: Is Putin feigning madness as a strategy, or has he really lost it?
* 14576585: approved **Central**, predicted **Incidental**: Mariupol a replay of the Nazi Siege of Leningrad
* 14585680: approved **Substantial**, predicted **Incidental**: Quotable lines from ‘Belfast’ hit home on sorrow of conflicts
* 14600643: approved **Central**, predicted **Secondary**: Easter 2022 will be remembered for Russia’s dark war in Ukraine
* 14636486: approved **Secondary**, predicted **Central**: Photographer spent his life capturing faces of smiling kids
* 14642707: approved **Central**, predicted **Secondary**: Leaders deserve to be judged for trying, not just failed diplomacy
* 14689925: approved **Central**, predicted **Secondary**: Letters from soldier killed at Iwojima exude a love for family
* 14717280: approved **Substantial**, predicted **Incidental**: Okinawans have spoken again, but Tokyo will still ignore them
* 14767521: approved **Substantial**, predicted **Incidental**: Kurt Vonnegut’s ‘So it goes’ spirit is comforting in these trying days
* 14836317: approved **Incidental**, predicted **Central**: Deadly quake adds to plight of victims of Syrian civil war

### Agreement by year

| year | war-focus agreement | articles | role agreement |
|---|---|---|---|
| 2020 | 0.00 | 1 | 0.62 |
| 2021 | 0.48 | 29 | 0.74 |
| 2022 | 0.42 | 85 | 0.77 |
| 2023 | 0.55 | 101 | 0.74 |
| 2024 | 0.53 | 90 | 0.76 |
| 2025 | 0.56 | 88 | 0.77 |
| 2026 | 0.42 | 19 | 0.77 |

### Agreement by primary domain

| domain | war-focus agreement | articles |
|---|---|---|
| War and armed conflict | 0.49 | 175 |
| Other relevant subject | 0.51 | 84 |
| Social tragedies | 0.70 | 63 |
| Historical suffering | 0.33 | 55 |
| Natural disasters | 0.71 | 21 |
| Humanitarian crises | 0.33 | 15 |

## 4. Paragraph links (Stage 4)

Gradient boosting puts an annotated link in its top-k for 76% of slots (k = the article's number of links), against 67% for 'link adjacent paragraphs' and 11% at random. Relation-type macro-F1 is 0.279; rare types are the weak spot:

| type | F1 | support |
|---|---|---|
| Thematic continuity | 0.502 | 3977 |
| Cause and consequence | 0.308 | 667 |
| Contrast | 0.235 | 514 |
| Past-to-present connection | 0.31 | 403 |
| Ethical generalisation | 0.336 | 310 |
| Historical analogy | 0.115 | 153 |
| Personal-to-collective transition | 0.144 | 72 |

Caveat: unlinked pairs were never labelled as 'no link', so some 'false positives' may be plausible links the drafts skipped.

## 5. What the errors suggest

* The commonest role confusions are Development vs Lived reality (399), Development vs Reflection (305), Reflection vs Development (192). These are neighbouring roles in the arc, and the boundaries the codebook itself calls hardest (when does narrated evidence become lived reality, or interpretation?), so part of this is label ambiguity, not only model error.
* Errors concentrate in the middle of the article; openings and the closing message/boilerplate are easy because position gives them away.
* Agreement is higher on paragraphs the drafts marked High confidence than on Low, so the drafts' confidence carries some signal (Low has very few paragraphs).
* The fine-tuned transformer reads each paragraph with its neighbours. That helps roles but blurs themes, which belong to the paragraph itself: it predicts the war theme on far more paragraphs than are labelled. The frozen encoder, which sees one paragraph at a time, is better for themes.
* War focus is ordinal: most article misses are one level apart, so within-one-level agreement is far higher than exact agreement.
* What would help most: an independent human-coded sample to separate label noise from model error, more examples of rare roles and relation types, and the larger DeBERTa-v3-base run (Colab notebook).
