"""Assistant draft labels for article 15614544; human review required."""
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
read = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
A = {x["Article ID"]: x for x in read(R / "dataset_reconciliation/approved_computational_corpus_413.jsonl")}
S = {x["canonical_url"].rstrip("/").split("/")[-1]: x for x in read(R / "dataset_reconciliation/cleaned_master_dataset.jsonl")}
aid = "15614544"
a, src = A[aid], S[aid]
body = src["body"].split("\n\n")
TN = ["War / armed conflict", "Civilian suffering or casualties", "Humanitarian crisis / displacement / hunger / aid", "Natural disaster or public-health catastrophe", "Historical memory / atrocity / trauma", "Institutional violence / state or organizational responsibility", "Ethical responsibility / justice / obligation", "Other suffering (describe)"]
TK = ["theme_war_armed_conflict", "theme_civilian_suffering_casualties", "theme_humanitarian_displacement_hunger_aid", "theme_natural_disaster_public_health", "theme_historical_memory_atrocity_trauma", "theme_institutional_violence_responsibility", "theme_ethical_responsibility_justice", "theme_other_suffering"]
FN = ["Personal anecdote", "Historical allusion", "Metaphor", "Irony", "Quotation", "Moral questioning", "Historical analogy", "Emotional appeal"]
FK = ["feature_personal_anecdote", "feature_historical_allusion", "feature_metaphor", "feature_irony", "feature_quotation", "feature_moral_questioning", "feature_historical_analogy", "feature_emotional_appeal"]
W, C, H, M, I, E = TN[0], TN[1], TN[2], TN[4], TN[5], TN[6]
# (narrative role, themes, rhetorical features, annotation rationale)
P = [
 ("Opening / Framing", [C,H], ["Personal anecdote","Emotional appeal"], "A first-person interview opens through a refugee's preserved papers and house key."),
 ("Narrative Development / Evidence", [C,H,M], ["Personal anecdote","Historical allusion"], "The documents and key concretize the property and home the family had to abandon."),
 ("Lived Reality of Violence / Suffering", [C,H,M], ["Quotation","Emotional appeal"], "The refugee's quoted vow and naming of the Nakba convey continuing memory and return claims."),
 ("Narrative Development / Evidence", [C,H,M], ["Historical allusion"], "The article gives the 1948 displacement context and explains the term Nakba."),
 ("Reflection / Interpretation", [C,H,M], ["Metaphor","Emotional appeal"], "The held documents and keys are generalized to Palestinians who retain material links to homes now in Israeli territory."),
 ("Opening / Framing", [C,H,I,E], ["Moral questioning"], "A rhetorical question shifts from past displacement to the contemporary possibility of further removal."),
 ("Narrative Development / Evidence", [W,C,H,I], ["Personal anecdote","Quotation","Emotional appeal"], "The writer reports Trump's proposal for permanent relocation from Gaza and reacts with disbelief."),
 ("Narrative Development / Evidence", [W,I], ["Quotation"], "The statement's official setting is specified as a news conference."),
 ("Narrative Development / Evidence", [W,C,H,I,E], ["Quotation","Irony"], "The proposal is itemized: relocation, U.S. ownership, debris clearance, and redevelopment as a Riviera."),
 ("Lived Reality of Violence / Suffering", [C,H,E], ["Personal anecdote","Emotional appeal"], "The writer imagines the affected Gazans' feelings and states an emotional response."),
 ("Reflection / Interpretation", [W,I,E], ["Moral questioning"], "Questions challenge the proposal's implications for the two-state solution and legal authority."),
 ("Reflection / Interpretation", [W,C,H,I,E], ["Quotation","Historical allusion"], "The proposed forced transfer is characterized by others as ethnic cleansing and unlawful; attribution remains indirect."),
 ("Narrative Development / Evidence", [C,H,M], ["Historical allusion","Personal anecdote"], "The contemporary proposal recalls a poem by a Palestinian poet whose family background is linked to Gaza refugees."),
 ("Reflection / Interpretation", [C,H,M,E], ["Quotation","Metaphor","Emotional appeal"], "The poem renders refugee status, homeland, and repatriation through images of queues, documents, and myth."),
 ("Other", [], [], "Newspaper attribution and publication date."),
 ("Other", [], [], "Column separator."),
 ("Other", [], [], "Generic column description, outside this editorial's argument."),
]
assert len(body) == len(P), (len(body), len(P))
scope_e = [1,2,3,4,5,6,7,9,10,11,12,13,14]
structure_e = [1,2,3,4,5,6,7,9,10,11,12,13,14]
rationale = "The editorial centers Palestinian displacement and the proposed forced relocation of Gaza residents, linking a refugee's remembered Nakba, present-day policy, legality, and literary testimony."
rows = [{
 "record_type":"article", "article_id":aid, "headline":a["Headline"], "publication_date":a["Publication date"], "canonical_url":a["Original Asahi URL"],
 "annotator":"Assistant draft — user review", "codebook":"v0.2", "scope_fit":"In scope", "scope_rationale":rationale, "scope_confidence":"High",
 "primary_domain":"War and armed conflict", "secondary_domains":["Humanitarian crises","Historical suffering"],
 "thematic_relevance":"Central", "relevance_rationale":rationale, "relevance_confidence":"High",
 "narrative_suitability":"Strong", "suitability_rationale":"The editorial uses an eyewitness opening, historical context, current political development, ethical and legal questions, and a literary return to refugee experience.", "suitability_confidence":"High",
 "uncertainty":"The article reports a proposal and characterizations of its legality; labels do not independently verify either. Keep historical Nakba displacement distinct from the proposed contemporary Gaza relocation. The poem is excerpted in translation.",
 "adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""}, "draft_status":"Assistant draft — user review",
 "screening_conflict_cue":a["Conflict category (screening cue)"], "screening_keywords":a["Keywords responsible for selection"], "source_provenance":a["Source provenance"],
 "scope_evidence_ids":[f"{aid}-P{i:03d}" for i in scope_e], "relevance_evidence_ids":[f"{aid}-P{i:03d}" for i in scope_e], "suitability_evidence_ids":[f"{aid}-P{i:03d}" for i in structure_e]
}]
for i,(role,themes,features,note) in enumerate(P,1):
 sid=f"{aid}-P{i:03d}"; txt=body[i-1]
 rows.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":txt,"annotator":"Assistant draft — user review","codebook":"v0.2","primary_role":role,"secondary_role":None,"confidence":"High" if i in [1,2,3,4,7,9,10,11,12,14] else "Medium","uncertainty":i in [5,6,8,12,14],"uncertainty_note":"Distinguish historical displacement from the proposed contemporary relocation; legal characterization is reported with indirect attribution." if i in [5,6,8,12,14] else "","evidence_sentence_ids":[sid+"-S01"],"evidence_text":txt,"themes":themes,"theme_labels":{k:("Yes" if n in themes else "No") for k,n in zip(TK,TN)},"no_target_theme":"Yes" if not themes else "No","rhetorical_features":features,"rhetorical_feature_labels":{k:("Yes" if n in features else "No") for k,n in zip(FK,FN)},"note":note,"draft_status":"Assistant draft — user review"})
# Positive candidate links only; non-adjacent edges capture the article's main narrative returns.
spec = [
 (1,2,"Thematic continuity","The refugee's papers and key are explained as proof of the lost family home."),
 (2,3,"Thematic continuity","The material evidence of loss is followed by the refugee's vow and naming of the catastrophe."),
 (3,4,"Thematic continuity","The named Nakba is contextualized historically and defined."),
 (4,5,"Past-to-present connection","The 1948 displacement is connected to Palestinians' present retention of deeds and keys."),
 (5,6,"Thematic continuity","Present-day possession claims lead to a question about further displacement."),
 (6,7,"Thematic continuity","The question about future removal is answered by the reported Gaza proposal."),
 (7,8,"Thematic continuity","The report specifies the official context of the proposal."),
 (8,9,"Thematic continuity","The press-conference statement is followed by its summarized provisions."),
 (9,10,"Cause and consequence","The relocation and redevelopment proposal prompts the writer to imagine its emotional effect on Gazans."),
 (10,11,"Ethical generalisation","The imagined human impact leads to questions about legal authority and the political settlement."),
 (11,12,"Thematic continuity","The questions about legality are followed by a reported legal and ethical characterization."),
 (12,13,"Thematic continuity","The forced-transfer issue prompts a recollection of a refugee poet."),
 (13,14,"Thematic continuity","The poet's refugee family background introduces the quoted poem about displacement and return."),
 (1,5,"Thematic continuity","The interviewee's key and deed recur in the discussion of Palestinians still preserving such objects."),
 (1,7,"Contrast","A 2003 refugee interview is set against the reported 2025 proposal for additional displacement."),
 (3,7,"Past-to-present connection","The refugee's 1948 Nakba memory is connected to the contemporary Gaza relocation proposal."),
 (4,12,"Historical analogy","The article places the Nakba's historical displacement alongside a proposal described as forced transfer; this is a comparison of displacement, not an assertion that contexts are identical."),
 (5,9,"Contrast","The refugees' attachment to homes contrasts with the proposal to clear Gaza and redevelop it."),
 (7,10,"Cause and consequence","The proposal directly prompts the writer's empathetic imagining of Gaza residents' feelings."),
 (7,12,"Thematic continuity","The reported plan to relocate Gaza residents is linked to the reported ethnic-cleansing and international-law concern."),
 (7,14,"Thematic continuity","The current proposal is brought into interpretive relation with the poem's images of refugeehood and unrealized return."),
 (4,14,"Thematic continuity","The explanation of Nakba and the poem's language both frame displacement and the difficulty of return."),
]
for s,t,typ,why in spec:
 si,ti=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
 rows.append({"record_type":"relationship","article_id":aid,"source_segment_id":si,"target_segment_id":ti,"relationship_type":typ,"direction":f"{si} → {ti}","source_evidence_text":st,"target_evidence_text":tt,"evidence_text":why+" Source: "+st+" Target: "+tt,"evidence_sentence_ids":[si+"-S01",ti+"-S01"],"confidence":"Medium","uncertainty":typ=="Historical analogy" or s in [1,4,7,12],"uncertainty_note":"Candidate edge for human review; historical displacement and the contemporary proposal are related thematically without assuming equivalence." if typ=="Historical analogy" or s in [1,4,7,12] else "","edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":"Assistant draft — user review"})
out=R/"outputs/full_corpus_annotation/annotation_batch_258.jsonl"
with out.open("w",encoding="utf-8") as f:
 for row in rows: f.write(json.dumps(row,ensure_ascii=False)+"\n")
print(f"wrote {len(rows)} records; paragraphs={len(P)} edges={len(spec)}")
