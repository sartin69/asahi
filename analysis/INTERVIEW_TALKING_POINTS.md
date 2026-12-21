# Asahi Vox Populi Narrative Analysis: interview talking points

## If the interviewer asks about the numbers on your CV (it is already submitted)
- **"~1000+ articles":** "We collected roughly 1,270 article files from several scraped sources. After deduplicating by normalised article URL, there were 970 unique columns, so about a thousand." This is accurate: 281 articles appeared in 2 or 3 source files.
- **"2020–2025":** "The core collection spans 2020 to 2025. The archive was later extended with 41 columns from early 2026, so the dashboard shows 2020–2026." This is accurate: 929 of the 970 are from 2020–2025.
- If it comes up, mention it plainly and move on. Explaining the deduplication actually shows good data practice.

## 30-second pitch
"A humanities research group studies how the Asahi Shimbun's daily Vox Populi column writes about war and suffering. They needed to go from about 1,000 columns to an organised, searchable corpus, see what topics the column covers, and audit every record back to its source. I reconciled the scraped archive into 970 unique articles with provenance. I ran a spaCy pipeline for lemmatisation and named entities, and clustered the articles on embeddings with k-means, labelling each cluster with c-TF-IDF. I ran an LDA topic model alongside it to compare. Everything is surfaced in an offline HTML/JS dashboard with search, a provenance view and CSV export, plus an Excel reviewer workbook for the researchers' label review."

## Bullet 1: stakeholders, scope and the NLP pipeline

**Requirements, in the researchers' terms:**
- Which themes of war and suffering appear.
- How the columns build a narrative: framing, then lived experience, reflection and a closing message.
- Every judgment must point to exact source text, because humanities readers need evidence.
- Keep every article, including the non-war ones; record relevance instead of dropping them.

**How you translated that into ML/NLP:**
- A codebook of controlled labels.
- Paragraph-level IDs, so annotations stay attached to exact text.
- Unsupervised exploration across the whole archive: spaCy, clustering, topics.
- A 413-article subset annotated in depth (7,171 paragraphs, 6,096 paragraph links) for supervised work.

**spaCy (`en_core_web_md`):**
- Tokenisation, lemmatisation, stop-word removal, and named-entity recognition for places, nationalities, people and events.
- The most frequent entities are Japan, the U.S., Tokyo, World War II, China, Ukraine, Russia, Okinawa and Hiroshima.
- Before any of this, the standard attribution line and column blurb are stripped, otherwise every article looks alike.

**Embedding clustering:**
- Each article becomes a 300-d vector: an IDF-weighted average of spaCy word vectors, centred and L2-normalised.
- k-means was run for k = 6 to 14, and k was picked by cosine silhouette. The best was k = 6, at 0.12.
- Each cluster is labelled with **class-based TF-IDF**, BERTopic's labelling trick: treat each cluster as one document and find the terms that distinguish it.
- UMAP projects the vectors to 2-D for the map.
- The six clusters are: everyday life and schools; economy and governance; nature, seasons and disasters; war and human suffering; party politics and scandals; geopolitics, nuclear and Okinawa.

**Topic modeling:**
- LDA with 12 topics on lemma counts. Examples are Russia–Ukraine and world conflicts, Gaza and Palestine, Japan's wartime history and Okinawa, nuclear power and weapons, party politics, crime and justice, and disasters.
- The dashboard heatmap shows topics over time. For example, the war and conflict topic peaks in 2022, at 24% of that year's columns, the year Russia invaded Ukraine.

**Why both methods:**
- Clusters capture an article's overall vocabulary, while LDA lets one article mix topics.
- Their agreement is NMI 0.22: related but different structure, which is useful to show the researchers.

## Bullet 2: dashboard and reviewer workbook

**Dashboards:** both are single-file HTML/JS, work offline, and need no server.
- `outputs/dashboard/archive_nlp.html` covers all 970 articles: the embedding map, topic bars, topics over time, entity chips, and an explorer with full-text search, filters, a provenance panel and CSV export of the filtered rows.
- `outputs/dashboard/index.html` covers the 413 approved articles, with the same search, provenance and export.

**Provenance:** every record shows its source file name(s), source type, how many duplicate copies were merged, any quality flags, the SHA-256 hash of its body text, and a link to the original asahi.com page. A reviewer can trace any number back to the raw file.

**Reviewer workbook (Excel):**
- Sheets for article labels, paragraph labels, relationship edges and coverage.
- Controlled vocabularies, verbatim evidence for every label, blank adjudication columns for the reviewers, and focused review sheets with highlighted decision columns.

**Quality control:** a structural audit script checks the following, and the dataset passes with 0 errors:
- one row per article
- paragraph text matches the source exactly
- every label value is valid
- every link's endpoints exist
- the totals add up

## Likely questions, with honest answers

**Why spaCy vectors and not a sentence-transformer?**
spaCy gave one consistent pipeline (NER, lemmas and vectors) that runs on a laptop. Averaged word vectors are a fair baseline for long opinion pieces. A sentence-transformer or BERTopic end-to-end is the obvious upgrade.

**The silhouette of 0.12 is low. Is the clustering meaningful?**
Columns mix subjects; one piece can move from cherry blossoms to Ukraine. Low separation is expected, so the clusters are broad themes, not hard categories. I checked them by reading the c-TF-IDF terms and the titles nearest each centroid, and they are coherent. That is also why I added LDA, which handles mixed membership.

**How did you choose 12 LDA topics?**
I read the topics at nearby counts: 12 gives distinct, interpretable topics, with one small leftover topic. Topic coherence (c_v) would be the formal check.

**How did you deal with non-technical stakeholders?**
- Their language became controlled labels with written definitions in a codebook.
- They were given Excel and a browser dashboard rather than code.
- Disagreements were settled with concrete examples. For instance, they wanted war-based suffering specifically, so I added a separate "war focus" rating instead of changing the existing labels.

**What's next?**
Supervised models on the annotated paragraphs. A TF-IDF + logistic regression baseline already reaches macro-F1 of about 0.70 on narrative role, using paragraph position, with 5-fold cross-validation grouped by article. The caveat is that those labels are drafts, not independent gold.
