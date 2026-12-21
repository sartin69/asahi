"""Assistant draft labels for article 14646588; source and approved corpus untouched."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = {json.loads(line)["Article ID"]: json.loads(line) for line in (ROOT / "dataset_reconciliation/approved_computational_corpus_413.jsonl").open(encoding="utf-8")}
SRC = {json.loads(line)["canonical_url"].rstrip("/").split("/")[-1]: json.loads(line) for line in (ROOT / "dataset_reconciliation/cleaned_master_dataset.jsonl").open(encoding="utf-8")}
aid = "14646588"
a = APP[aid]
body = SRC[aid]["body"].split("\n\n")

theme_keys = ["theme_war_armed_conflict", "theme_civilian_suffering_casualties", "theme_humanitarian_displacement_hunger_aid", "theme_natural_disaster_public_health", "theme_historical_memory_atrocity_trauma", "theme_institutional_violence_responsibility", "theme_ethical_responsibility_justice", "theme_other_suffering"]
theme_names = ["War / armed conflict", "Civilian suffering or casualties", "Humanitarian crisis / displacement / hunger / aid", "Natural disaster or public-health catastrophe", "Historical memory / atrocity / trauma", "Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation", "Other suffering (describe)"]
feature_keys = ["feature_personal_anecdote", "feature_historical_allusion", "feature_metaphor", "feature_irony", "feature_quotation", "feature_moral_questioning", "feature_historical_analogy", "feature_emotional_appeal"]
feature_names = ["Personal anecdote", "Historical allusion", "Metaphor", "Irony", "Quotation", "Moral questioning", "Historical analogy", "Emotional appeal"]

# Primary and secondary roles; theme labels; rhetorical feature labels; concise rationale.
P = [
    ("Opening / Framing", None, [], ["Historical allusion"], "Introduces Keene and the formative encounter with kanji."),
    ("Narrative Development / Evidence", None, [], ["Metaphor"], "Contrasts ideograms with the alphabet and reports Keene's response."),
    ("Narrative Development / Evidence", None, [], ["Quotation", "Emotional appeal"], "Concrete kanji examples develop the opening account of his fascination."),
    ("Opening / Framing", "Narrative Development / Evidence", [], ["Personal anecdote"], "The narrator's museum visit supplies the present-day frame."),
    ("Narrative Development / Evidence", None, ["War / armed conflict"], [], "A business card documents Keene's U.S. military service in China."),
    ("Narrative Development / Evidence", None, [], [], "Continues the account of Keene's adopted written name in Japan."),
    ("Narrative Development / Evidence", None, ["War / armed conflict"], [], "The wartime photograph joins military identity with Keene's scholarly life."),
    ("Lived Reality of Violence / Suffering", "Narrative Development / Evidence", ["War / armed conflict", "Civilian suffering or casualties", "Historical memory / atrocity / trauma", "Other suffering (describe): witnessed combatant suicide and psychological shock"], ["Emotional appeal"], "First-person wartime witness account reports a soldier's suicide and Keene's shock."),
    ("Lived Reality of Violence / Suffering", "Reflection / Interpretation", ["War / armed conflict", "Historical memory / atrocity / trauma", "Other suffering (describe): death and farewell writing by soldiers"], ["Emotional appeal"], "The soldiers' writings offer a response to the preceding violent death."),
    ("Reflection / Interpretation", "Narrative Development / Evidence", ["Historical memory / atrocity / trauma"], [], "The experience is explicitly linked to Keene's later literary research."),
    ("Reflection / Interpretation", "Opening / Framing", [], ["Personal anecdote"], "The museum exhibits prompt the narrator's memory of Keene's lecture."),
    ("Narrative Development / Evidence", None, [], ["Quotation"], "Examples illustrate the lecture's treatment of historical literary expressions."),
    ("Narrative Development / Evidence", None, ["Historical memory / atrocity / trauma"], ["Historical allusion"], "The range of literary and historical subjects illustrates the lecture's breadth."),
    ("Narrative Development / Evidence", "Opening / Framing", ["Natural disaster or public-health catastrophe"], ["Personal anecdote"], "Dates the remembered lecture immediately after the 2011 earthquake."),
    ("Lived Reality of Violence / Suffering", "Reflection / Interpretation", ["Natural disaster or public-health catastrophe", "Historical memory / atrocity / trauma", "Other suffering (describe): earthquake-affected communities"], ["Personal anecdote", "Emotional appeal"], "Keene's concern for affected communities is tied to his personal connection with Tohoku."),
    ("Narrative Development / Evidence", "Message / Present Relevance", [], ["Quotation"], "His stated wish to live in Japan is followed by its fulfillment."),
    ("Reflection / Interpretation", "Message / Present Relevance", [], ["Personal anecdote", "Metaphor"], "The anniversary returns to the opening kanji and closes on the coincidence of wisdom and melancholy."),
    ("Other", None, [], [], "Publication credit and date."),
    ("Other", None, [], [], "Source separator."),
    ("Other", None, [], [], "Generic column description, not article-specific narrative content."),
]

article = {
    "record_type": "article", "article_id": aid, "headline": a["Headline"], "publication_date": a["Publication date"], "canonical_url": a["Original Asahi URL"],
    "annotator": "Assistant draft — user review", "codebook": "v0.2", "scope_fit": "In scope",
    "scope_rationale": "The biography includes a developed World War II witness episode involving a soldier's suicide and a separate, explicit account of Keene's concern for earthquake-affected communities; both are integrated into his literary life.", "scope_confidence": "Medium",
    "primary_domain": "Other relevant subject", "secondary_domains": ["War and armed conflict", "Historical suffering", "Natural disasters"],
    "thematic_relevance": "Secondary", "relevance_rationale": "War-related death and post-earthquake concern are meaningful passages, but the article is organized primarily as a cultural biography of Keene.",
    "relevance_evidence_ids": [f"{aid}-P008", f"{aid}-P009", f"{aid}-P014", f"{aid}-P015"], "relevance_confidence": "Medium",
    "narrative_suitability": "Strong", "suitability_rationale": "A museum-visit frame develops through biographical, wartime, and literary episodes and returns to the opening kanji in a reflective close; the suffering themes are supporting strands rather than the main subject.",
    "suitability_evidence_ids": [f"{aid}-P001", f"{aid}-P004", f"{aid}-P008", f"{aid}-P010", f"{aid}-P011", f"{aid}-P014", f"{aid}-P015", f"{aid}-P017"], "suitability_confidence": "Medium",
    "uncertainty": "War and disaster are present but subordinate to cultural biography; whether P09's tone merits an emotional-appeal tag is interpretive. Review scope and passage labels.",
    "adjudication": {"scope_fit": "", "primary_domain": "", "relevance": "", "suitability": "", "rationale": ""}, "draft_status": "Assistant draft — unreviewed",
    "screening_conflict_cue": a["Conflict category (screening cue)"], "screening_keywords": a["Keywords responsible for selection"], "source_provenance": a["Source provenance"]
}
out = [article]
for i, (role, secondary, themes, features, note) in enumerate(P, 1):
    sid = f"{aid}-P{i:03d}"
    text = body[i-1]
    theme_labels = {k: ("Yes" if n in themes or (n == "Other suffering (describe)" and any(x.startswith(n + ":") for x in themes)) else "No") for k, n in zip(theme_keys, theme_names)}
    feature_labels = {k: ("Yes" if n in features else "No") for k, n in zip(feature_keys, feature_names)}
    out.append({"record_type": "paragraph", "article_id": aid, "headline": a["Headline"], "publication_date": a["Publication date"], "canonical_url": a["Original Asahi URL"], "paragraph_index": i, "segment_id": sid, "text": text,
        "annotator": "Assistant draft — user review", "codebook": "v0.2", "primary_role": role, "secondary_role": secondary, "confidence": "Medium", "uncertainty": False, "uncertainty_note": "",
        "evidence_sentence_ids": [sid + "-S01"], "evidence_text": text, "themes": themes, "theme_labels": theme_labels, "no_target_theme": "Yes" if not themes else "No",
        "rhetorical_features": features, "rhetorical_feature_labels": feature_labels, "note": note, "draft_status": "Assistant draft — unreviewed"})

# Positive, text-grounded relations only; unlisted pairs are not negative annotations.
edges = [
    (1, 2, "Thematic continuity"), (2, 3, "Thematic continuity"), (1, 3, "Thematic continuity"),
    (3, 4, "Thematic continuity"), (4, 5, "Thematic continuity"), (5, 7, "Thematic continuity"),
    (7, 8, "Cause and consequence"), (8, 9, "Contrast"), (8, 10, "Cause and consequence"),
    (9, 10, "Cause and consequence"), (4, 11, "Thematic continuity"), (11, 12, "Thematic continuity"),
    (12, 13, "Thematic continuity"), (11, 14, "Thematic continuity"), (14, 15, "Cause and consequence"),
    (10, 15, "Thematic continuity"), (15, 16, "Thematic continuity"), (1, 17, "Thematic continuity"),
    (3, 17, "Thematic continuity"), (16, 17, "Thematic continuity"),
]
for s, t, typ in edges:
    source_id, target_id = f"{aid}-P{s:03d}", f"{aid}-P{t:03d}"
    source_text, target_text = body[s-1], body[t-1]
    out.append({"record_type": "relationship", "article_id": aid, "source_segment_id": source_id, "target_segment_id": target_id,
        "relationship_type": typ, "direction": f"{source_id} → {target_id}", "source_evidence_text": source_text, "target_evidence_text": target_text,
        "evidence_text": source_text + " || " + target_text, "evidence_sentence_ids": [source_id + "-S01", target_id + "-S01"],
        "confidence": "Medium", "uncertainty": False, "uncertainty_note": "Review relation type and evidence spans; article-level connections may admit alternatives.",
        "edge_status": "Positive candidate edge — unreviewed; scan still needs review.", "draft_status": "Assistant draft — unreviewed"})

target = ROOT / "outputs/full_corpus_annotation/annotation_batch_25.jsonl"
target.write_text("".join(json.dumps(record, ensure_ascii=False) + "\n" for record in out), encoding="utf-8")
print(f"wrote {len(out)} records: 1 article, {len(P)} paragraphs, {len(edges)} positive candidate edges for {aid}")

