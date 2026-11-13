# Combined Word Document Validation

Three 128-link Word versions contain the same 128 unique Asahi IDs; all map to the 970-URL archive. Three detailed-analysis Word versions contain the same 60 unique IDs; all map to the archive. The 60 compilation does not identify which one of its 60 articles should be excluded to recover the claimed 59.

A normalized word-token presence check compared each Word article body with its matching corrected HTML `ArticleText` body. All 60 articles in the detailed set had at least 98% of their Word-body tokens present in HTML (mean 99.7% for the initial compilation, 100% for the numbered version). All 128 articles in the longer compilation versions had at least 98% (mean 100% for the numbered compilation and 99.7% for the updated version). This is a one-way token coverage check, not proof of exact paragraph order or completeness; duplicated terms can mask an omitted passage.

The Word extraction flattens paragraph boundaries, so paragraph-level loss cannot be certified from the DOCX alone. The corrected HTML master preserves paragraph segmentation from `ArticleText`. The 128- and 60-link Word sets are not a verifiable 188-item list. The original 188 manifest and category folders remain unavailable.
