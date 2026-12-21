"""Assistant-draft labels for article 14991210; human review required."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = {r["Article ID"]: r for r in map(json.loads, (ROOT / "dataset_reconciliation/approved_computational_corpus_413.jsonl").open(encoding="utf-8"))}
SRC = {r["canonical_url"].rstrip("/").split("/")[-1]: r for r in map(json.loads, (ROOT / "dataset_reconciliation/cleaned_master_dataset.jsonl").open(encoding="utf-8"))}
aid = "14991210"
a = APP[aid]
body = SRC[aid]["body"].split("\n\n")
theme_names = [
    "War / armed conflict", "Civilian suffering or casualties",
    "Humanitarian crisis / displacement / hunger / aid",
    "Natural disaster or public-health catastrophe",
    "Historical memory / atrocity / trauma",
    "Institutional violence / state or organizational responsibility",
    "Ethical responsibility / justice / obligation", "Other suffering (describe)",
]
theme_keys = [
    "theme_war_armed_conflict", "theme_civilian_suffering_casualties",
    "theme_humanitarian_displacement_hunger_aid", "theme_natural_disaster_public_health",
    "theme_historical_memory_atrocity_trauma", "theme_institutional_violence_responsibility",
    "theme_ethical_responsibility_justice", "theme_other_suffering",
]
feature_names = ["Personal anecdote", "Historical allusion", "Metaphor", "Irony", "Quotation", "Moral questioning", "Historical analogy", "Emotional appeal"]
feature_keys = ["feature_personal_anecdote", "feature_historical_allusion", "feature_metaphor", "feature_irony", "feature_quotation", "feature_moral_questioning", "feature_historical_analogy", "feature_emotional_appeal"]
# primary role, secondary role, themes, features, annotation rationale
P = [
    ("Opening / Framing", None, ["Natural disaster or public-health catastrophe"], ["Historical allusion"], "The 2018 Henoko land-reclamation dispute and a tanka poem establish the analogy that frames the Fukushima water-release argument."),
    ("Opening / Framing", "Reflection / Interpretation", ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Quotation", "Moral questioning"], "The quoted poem directly questions a political promise to respect local will; the question is rhetorical and frames the editorial's ethical concern."),
    ("Reflection / Interpretation", None, ["Natural disaster or public-health catastrophe", "Institutional violence / state or organizational responsibility"], ["Historical analogy", "Metaphor"], "The writer explicitly transfers the poem's Okinawa reference to Fukushima; 'changing' the place name signals an interpretive analogy."),
    ("Narrative Development / Evidence", None, ["Natural disaster or public-health catastrophe", "Institutional violence / state or organizational responsibility"], ["Quotation"], "A recent visit by Kishida and local fishers' concerns provide the contemporary event and reported context."),
    ("Narrative Development / Evidence", "Reflection / Interpretation", ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Quotation"], "The prime minister's assurance is placed against the water release four days later, developing the argument through a promise-action contrast."),
    ("Narrative Development / Evidence", None, ["Natural disaster or public-health catastrophe"], [], "The editorial acknowledges the IAEA's reported assessment of technical safety, a qualification distinct from its later concern about consent and trust."),
    ("Narrative Development / Evidence", "Reflection / Interpretation", ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Quotation", "Historical allusion"], "A prior written government pledge supplies documentary evidence against which the action is judged."),
    ("Reflection / Interpretation", None, ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Moral questioning"], "The writer argues that a necessary decision still requires a proper process, articulating a normative standard."),
    ("Reflection / Interpretation", None, ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Quotation", "Emotional appeal"], "The absence of an apology is made concrete through the short quoted words the editorial says have not been offered."),
    ("Reflection / Interpretation", None, ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Quotation", "Irony", "Emotional appeal"], "The prime minister's claimed solidarity is contrasted with the described failure to hear fishers and the editorial's judgment of his demeanor."),
    ("Reflection / Interpretation", None, ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Quotation", "Irony"], "The phrase 'a degree of understanding' is interpreted critically as inadequate sympathy; the irony is evaluative rather than a literal contradiction."),
    ("Narrative Development / Evidence", "Reflection / Interpretation", ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Historical allusion", "Quotation", "Emotional appeal"], "Nonaka's apology to an Okinawan assembly member provides a past counterexample concerning the burden of U.S. bases."),
    ("Reflection / Interpretation", None, ["Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Quotation", "Historical analogy"], "The text presents Nonaka's apology as the attitude from which meaningful solidarity language can arise, linking the earlier example to the current claim."),
    ("Message / Present Relevance", "Reflection / Interpretation", ["Natural disaster or public-health catastrophe", "Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation"], ["Moral questioning", "Emotional appeal"], "The conclusion connects an unfulfilled pledge and lack of apology to distrust and future responsibility for fishing communities."),
    ("Other", None, [], [], "Publication attribution; not substantive article discourse."),
    ("Other", None, [], [], "Column boilerplate and separator; not substantive article discourse."),
    ("Other", None, [], [], "Generic column description; not part of this editorial's argument or narrative."),
]
article = {
    "record_type": "article", "article_id": aid, "headline": a["Headline"], "publication_date": a["Publication date"], "canonical_url": a["Original Asahi URL"],
    "annotator": "Assistant draft — user review", "codebook": "v0.2", "scope_fit": "In scope",
    "scope_rationale": "Although this editorial is not centrally about armed conflict, it discusses Fukushima's disaster aftermath, local livelihood concerns, government accountability and ethical responsibility, and uses the Okinawa base-burden dispute as a historical-political analogy. It fits the user's expanded suffering-and-narrative scope.",
    "scope_confidence": "High", "primary_domain": "Natural disasters", "secondary_domains": ["Social tragedies", "Institutional responsibility", "War and armed conflict (historical analogy: Okinawa base burden)"],
    "thematic_relevance": "Substantial", "relevance_rationale": "Fukushima's nuclear disaster aftermath and the consequences for fishing communities are central to the present argument; the article is not principally about war.", "relevance_confidence": "High",
    "narrative_suitability": "Strong", "suitability_rationale": "A poem and Okinawa example frame the issue; current evidence develops the case; the ending returns to trust, responsibility and future livelihood. The article contains a clear non-adjacent past-to-present analogy.", "suitability_confidence": "High",
    "uncertainty": "The editorial reports the IAEA's assessment and the government's account but does not independently establish technical safety or the degree of local consent. The Okinawa-Fukushima comparison is rhetorical and concerns political assurances and local burdens, not equivalence between the underlying events.",
    "adjudication": {"scope_fit": "", "primary_domain": "", "relevance": "", "suitability": "", "rationale": ""}, "draft_status": "Assistant draft — user review",
    "screening_conflict_cue": a["Conflict category (screening cue)"], "screening_keywords": a["Keywords responsible for selection"], "source_provenance": a["Source provenance"],
    "scope_evidence_ids": [f"{aid}-P001", f"{aid}-P003", f"{aid}-P004", f"{aid}-P014"],
    "relevance_evidence_ids": [f"{aid}-P004", f"{aid}-P005", f"{aid}-P014"],
    "suitability_evidence_ids": [f"{aid}-P001", f"{aid}-P003", f"{aid}-P007", f"{aid}-P012", f"{aid}-P014"],
}
out = [article]
for i, (role, secondary, themes, features, note) in enumerate(P, 1):
    sid = f"{aid}-P{i:03d}"
    out.append({
        "record_type": "paragraph", "article_id": aid, "headline": a["Headline"], "publication_date": a["Publication date"], "canonical_url": a["Original Asahi URL"],
        "paragraph_index": i, "segment_id": sid, "text": body[i-1], "annotator": "Assistant draft — user review", "codebook": "v0.2",
        "primary_role": role, "secondary_role": secondary, "confidence": "High" if i <= 14 else "High",
        "uncertainty": i in (1, 3, 5, 6, 7, 10, 11, 12, 13, 14),
        "uncertainty_note": "Interpretive analogy or evaluative claim; preserve the distinction between the article's framing and independently verified fact." if i in (1, 3, 5, 6, 7, 10, 11, 12, 13, 14) else "",
        "evidence_sentence_ids": [sid + "-S01"], "evidence_text": body[i-1], "themes": themes,
        "theme_labels": {k: ("Yes" if n in themes else "No") for k, n in zip(theme_keys, theme_names)},
        "no_target_theme": "Yes" if not themes else "No", "rhetorical_features": features,
        "rhetorical_feature_labels": {k: ("Yes" if n in features else "No") for k, n in zip(feature_keys, feature_names)}, "note": note, "draft_status": "Assistant draft — user review",
    })
edges_spec = [
    (1, 3, "Historical analogy", "Paragraph 3 explicitly substitutes Fukushima for Okinawa in the poem's frame."),
    (3, 4, "Past-to-present connection", "The earlier Okinawa frame is applied to Kishida's current Fukushima visit and water-release decision."),
    (4, 5, "Contrast", "The assurance during the visit is juxtaposed with the release four days later."),
    (5, 7, "Contrast", "The action is compared with the government's earlier written pledge to obtain affected parties' understanding."),
    (7, 8, "Ethical generalisation", "The earlier pledge supports the normative claim that a decision must still follow a proper process."),
    (8, 9, "Thematic continuity", "The process standard is followed by the concrete absence of an apology."),
    (9, 10, "Thematic continuity", "The missing apology is developed through the prime minister's conduct during the visit."),
    (10, 11, "Thematic continuity", "The described disregard is extended to the minister's characterization of fishers' understanding."),
    (10, 12, "Historical analogy", "The current visit is implicitly contrasted with Nonaka's earlier apology over Okinawa's base burden."),
    (12, 13, "Ethical generalisation", "The Nonaka example is generalized into a claim about the attitude required for solidarity."),
    (13, 14, "Thematic continuity", "The solidarity claim leads to the conclusion about broken promises, responsibility and trust."),
    (7, 14, "Cause and consequence", "The failure to honor the pledge is linked in the conclusion to inability to trust the government's words."),
    (1, 12, "Thematic continuity", "Both the opening poem and Nonaka example concern Okinawa and political respect for local people."),
]
for s, t, typ, note in edges_spec:
    sid, tid = f"{aid}-P{s:03d}", f"{aid}-P{t:03d}"
    st, tt = body[s-1], body[t-1]
    out.append({"record_type": "relationship", "article_id": aid, "source_segment_id": sid, "target_segment_id": tid, "relationship_type": typ,
                "direction": f"{sid} → {tid}", "source_evidence_text": st, "target_evidence_text": tt, "evidence_text": st + " || " + tt,
                "evidence_sentence_ids": [sid + "-S01", tid + "-S01"], "confidence": "Medium", "uncertainty": True,
                "uncertainty_note": note + " This is a positive candidate edge for human review; it does not assert causal equivalence between Fukushima and Okinawa.",
                "edge_status": "Positive candidate edge — unreviewed; scan still needs review.", "draft_status": "Assistant draft — user review"})
(ROOT / "outputs/full_corpus_annotation/annotation_batch_125.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out), encoding="utf-8")
print(f"wrote {len(out)} records: 1 article, {len(P)} paragraphs, {len(edges_spec)} candidate edges for {aid}")
