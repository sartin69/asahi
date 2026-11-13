# Original Corpus Provenance Audit

## Findings

### Filtering script

The only Python script in `C:\Users\sarth\Desktop\Article combo final` is `add_years.py`. It reads `Numbered_Combined_Articles.docx`, fetches Asahi publication-year metadata from each linked URL, and writes `Strict_Verified_Combined_LR1.docx`. It does not filter HTML for war mentions, create conflict categories, or select 188 articles. No original war-filter script was found in that project folder. The supplied clarification establishes the intended inclusion rule (retain an article if war is mentioned, including in passing), but not the exact keyword list, source directory, code version, or output manifest. An exact 188-item reproduction is therefore not possible from the available script.

### Conflict categories

No Russia–Ukraine, Gaza–Israel, World War II, or Other Wars directories are present under the supplied project folder. It contains `articles` (172 HTML files) and `shamshad sir project` (970 HTML files). Category-level overlap, missing items, and ambiguous assignments cannot be audited until the categorized folders or their manifest are supplied. The existing 970-URL archive remains the broader source archive, not an automatically eligible corpus.

### Combined Word files and analysis subset

Three 128-link Word versions contain the same 128 unique article IDs. Their linked articles map into the 970-URL archive. The earlier `Strict_Verified_Combined_LR1.docx` contains 128 article texts and source links. Three detailed-analysis Word versions contain the same 60 unique article IDs, not 59; those 60 also map into the archive. The files do not identify the single item to exclude to recover Claude's claimed 59. The 60-item list is preserved as a candidate mapping, not certified as the exact analytical subset. The review itself does not provide a 59-item manifest.

The article source map records URL, title, body-character count and body hash for each embedded item. It does not prove paragraph-perfect extraction: paragraph boundaries were flattened in Word, and exact comparison against HTML needs article-body-only extraction. The initial HTML pipeline also extracted every page paragraph, which can include related-story teasers. Its prior cleaned master and length/paragraph statistics are provisional and must not be treated as final body-validated data.

### Reproduction status and closest next step

Do not substitute a newly invented keyword list for the original script. The closest reproducible reconstruction is to apply the clarified broad rule to the initial 970-URL collection using a logged, explicit term search as a candidate generator, preserve all 970 records, and manually verify each candidate against the *article body only*. This would be labeled a reconstruction, not a reproduction, until the original script/keyword list or 188-item output is found. No candidate count is asserted here because the previous extraction mixed editorial text with page recommendations.

## Provisional corpus structure

```text
archive_all_970/                 all canonical URLs; source of potential expansion
original_war_188/                pending: exact manifest, categories, and script unavailable
analysis_subset_candidate_60/    preserved 60-link compilation; exact 59 unresolved
annotation_pilot/                pending human review; no annotations started
```

The 188 collection remains the intended primary historical corpus once its manifest or reproducible filter output is recovered. The 60-link set remains separate for comparison with the detailed humanities analysis. The remaining archive stays available for potential expansion.

## Review decision needed

The historical 188 corpus cannot be frozen from the present files alone. To complete exact reproduction, provide the original filtering script/output folder or approve the explicitly labeled body-only reconstruction procedure above. No model training or annotation has begun.
