# Dataset Reconciliation Report

## Current canonical archive

The corrected parser extracts editorial paragraphs from the Asahi `ArticleText` container. Across the 172-file folder, the 970-file archive, and the 128-link Word compilation, the canonical master contains **970 unique Asahi URLs** from 1,270 source records. URL matching normalizes HTTP/HTTPS and removes query/fragment strings and trailing slashes. Original source files are untouched.

- 689 articles occur in the broad archive only.
- 109 occur in the archive and the 128-link Word compilation.
- 153 occur in the archive and the 172-file HTML folder.
- 19 occur in all three sources.
- 281 URL groups have multiple source records; 300 source records are duplicates beyond one record per URL.
- Article-body extraction yields a mean of 421.8 words (median 419.0) and 16799 HTML article paragraphs (mean 17.3).
- Two records fail the 500-character body check; one is a short page and one is the Vox Populi landing page. Both remain in the inventory and are flagged.

## Filter reconstruction

No original war-filter script or 188-item manifest was found. `add_years.py` updates publication years in a Word compilation; it does not filter for war or create conflict folders. A literal `war` token appears in 296 article bodies in the 970 archive. A broader, explicitly listed conflict/humanitarian/historical-violence keyword screen yields 413 candidate URLs. These are reconstruction candidates only; neither is represented as the original 188. The broader search is included in `war_filter_reconstruction_candidates.csv` with matched terms and provenance. Human review is required; no article has been silently removed.

## Count discrepancies and subset mapping

The research documents describe 188 articles as the output of the original broad war-mention filter and 59 as a later convenience subset. The currently available files instead provide 970 unique archive URLs, 172 HTML pages, and 128 unique links in each of three Word compilation versions. All 128 links map to the archive. The detailed-analysis Word set appears in three identical versions with **60 unique links**, not 59; all 60 map to the archive. The exact item to exclude to recreate Claude's 59 is not identified. The parent-folder review and slides provide no 188 manifest. The archive date range recoverable from metadata is 2020-12-26 through 2026-03-25; the literature review cites later 2026 articles, so the provided archive snapshot does not fully reproduce its cited range.

## Original conflict categories

No Russia–Ukraine, Gaza–Israel, World War II, or Other Wars category folders were found under the supplied project directory. Their overlap and missing membership cannot be validated. Original category labels have not been inferred or reassigned.

## Thematic relevance and narrative suitability

The 188-item historical corpus should remain inclusive under the original rule once recovered. Add separate human ratings for thematic relevance and narrative suitability; do not drop articles with limited narrative structure. The codebook, article-screening template, and pilot list are preparatory materials only.

## Data files

The corrected master files are `canonical_article_inventory.csv`, `cleaned_master_dataset.jsonl`, `source_records.csv`, `duplicate_report.csv`, `incomplete_record_report.csv`, and `source_overlap_report.csv`. Parent-folder Word provenance is preserved in `document_source_map.csv`; `claimed_59_subset_candidates.csv` retains the full 60-link candidate set and marks it unresolved. The 188 manifest status is recorded separately.
