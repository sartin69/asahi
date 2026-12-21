"""Assistant-draft labels for article 14935871."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
APP={r["Article ID"]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/approved_computational_corpus_413.jsonl").open(encoding="utf-8"))}
SRC={r["canonical_url"].rstrip("/").split("/")[-1]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/cleaned_master_dataset.jsonl").open(encoding="utf-8"))}
aid="14935871"; a=APP[aid]; body=SRC[aid]["body"].split("\n\n")
tk=["theme_war_armed_conflict","theme_civilian_suffering_casualties","theme_humanitarian_displacement_hunger_aid","theme_natural_disaster_public_health","theme_historical_memory_atrocity_trauma","theme_institutional_violence_responsibility","theme_ethical_responsibility_justice","theme_other_suffering"]
tn=["War / armed conflict","Civilian suffering or casualties","Humanitarian crisis / displacement / hunger / aid","Natural disaster or public-health catastrophe","Historical memory / atrocity / trauma","Institutional violence / state or organizational responsibility","Ethical responsibility / justice / obligation","Other suffering (describe)"]
fk=["feature_personal_anecdote","feature_historical_allusion","feature_metaphor","feature_irony","feature_quotation","feature_moral_questioning","feature_historical_analogy","feature_emotional_appeal"]
fn=["Personal anecdote","Historical allusion","Metaphor","Irony","Quotation","Moral questioning","Historical analogy","Emotional appeal"]
# role, secondary role, themes, rhetorical features, rationale
P=[
("Opening / Framing",None,[],["Historical allusion","Emotional appeal"],"A dramatic stadium entrance introduces Berlusconi through a memorable public spectacle."),
("Narrative Development / Evidence",None,[],["Historical allusion"],"The man is identified and the scene situated in his early ownership of AC Milan."),
("Narrative Development / Evidence",None,[],["Metaphor"],"The paragraph recounts how Berlusconi rebuilt the soccer club through investment and recruitment."),
("Narrative Development / Evidence",None,[],["Metaphor","Historical allusion"],"The article traces his business and media career and the public image attached to it."),
("Narrative Development / Evidence",None,[],["Historical allusion"],"The account shifts to his political entry amid postwar corruption investigations."),
("Narrative Development / Evidence",None,[],["Quotation","Metaphor","Historical allusion"],"Berlusconi's soccer language and the party's stadium slogan connect sport to political mobilization."),
("Narrative Development / Evidence",None,[],["Metaphor"],"A landslide election victory completes the campaign-to-office narrative."),
("Narrative Development / Evidence",None,[],["Historical allusion"],"The obituary summarizes his long tenure, resignations and political comebacks."),
("Reflection / Interpretation",None,[],["Historical analogy"],"The writer compares Berlusconi's populist profile with Donald Trump."),
("Reflection / Interpretation",None,[],["Irony","Historical allusion"],"The article interprets his political impact and notes the irony of his opponents uniting against him."),
("Message / Present Relevance",None,[],["Metaphor","Emotional appeal"],"The funeral crowd, club ownership change and closing lines mark the end of an era."),
("Other",None,[],[],"Publication credit and date."),
("Other",None,[],[],"Source separator; not article content."),
("Other",None,[],[],"Generic column description, not article-specific narrative content."),
]
if len(body)!=len(P): raise ValueError(f"paragraph mismatch: {len(body)} != {len(P)}")
article={"record_type":"article","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"annotator":"Assistant draft — user review","codebook":"v0.2","scope_fit":"Out of scope","scope_rationale":"The article is a political and sports-media profile of Silvio Berlusconi. Its references to postwar politics and World War II are contextual; it does not substantively represent human suffering, violence, loss or humanitarian need.","scope_confidence":"High","primary_domain":"Other relevant subject","secondary_domains":["War and armed conflict"],"thematic_relevance":"Incidental","relevance_rationale":"War appears only as a historical reference for the postwar Italian political setting and the length of a government leader's tenure; the article's focus is populism and Berlusconi's career.","relevance_evidence_ids":[f"{aid}-P005",f"{aid}-P008"],"relevance_confidence":"High","narrative_suitability":"Partial","suitability_rationale":"The article has a chronological profile, a clear transition from sport and business to politics, and an ending that marks a public era's close. It does not develop the project's human-suffering narrative themes.","suitability_evidence_ids":[f"{aid}-P001",f"{aid}-P005",f"{aid}-P006",f"{aid}-P008",f"{aid}-P010",f"{aid}-P011"],"suitability_confidence":"High","uncertainty":"The postwar and World War II references are chronological context rather than discussion of war suffering. The final phrase about an era ending is figurative, not evidence of a conflict-related loss theme.","adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""},"draft_status":"Assistant draft — user review","screening_conflict_cue":a["Conflict category (screening cue)"],"screening_keywords":a["Keywords responsible for selection"],"source_provenance":a["Source provenance"]}
out=[article]
for i,(role,secondary,themes,features,note) in enumerate(P,1):
 sid=f"{aid}-P{i:03d}"; text=body[i-1]
 out.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":text,"annotator":"Assistant draft — user review","codebook":"v0.2","primary_role":role,"secondary_role":secondary,"confidence":"High" if i in range(1,12) else "Medium","uncertainty":i in (5,8,9,10,11),"uncertainty_note":"This paragraph's political or historical language is contextual; do not interpret a reference to the postwar era as a developed war-suffering theme." if i in (5,8,9,10,11) else "","evidence_sentence_ids":[sid+"-S01"],"evidence_text":text,"themes":themes,"theme_labels":{k:("Yes" if n in themes or (n=="Other suffering (describe)" and any(x.startswith(n+":") for x in themes)) else "No") for k,n in zip(tk,tn)},"no_target_theme":"Yes","rhetorical_features":features,"rhetorical_feature_labels":{k:("Yes" if n in features else "No") for k,n in zip(fk,fn)},"note":note,"draft_status":"Assistant draft — user review"})
edges=[(1,2,"Thematic continuity"),(2,3,"Cause and consequence"),(3,4,"Thematic continuity"),(4,5,"Thematic continuity"),(5,6,"Thematic continuity"),(6,7,"Cause and consequence"),(7,8,"Thematic continuity"),(8,9,"Historical analogy"),(9,10,"Thematic continuity"),(10,11,"Cause and consequence"),(4,6,"Thematic continuity")]
for s,t,typ in edges:
 sid,tid=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
 note="The comparison is a rhetorical profile analogy, not a claim that the political figures or contexts are identical." if typ=="Historical analogy" else "Candidate relation between these passages; confirm direction and function in human review."
 out.append({"record_type":"relationship","article_id":aid,"source_segment_id":sid,"target_segment_id":tid,"relationship_type":typ,"direction":f"{sid} → {tid}","source_evidence_text":st,"target_evidence_text":tt,"evidence_text":st+" || "+tt,"evidence_sentence_ids":[sid+"-S01",tid+"-S01"],"confidence":"Low","uncertainty":True,"uncertainty_note":note,"edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":"Assistant draft — user review"})
(ROOT/"outputs/full_corpus_annotation/annotation_batch_103.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out),encoding="utf-8")
print(f"wrote {len(out)} records: 1 article, {len(P)} paragraphs, {len(edges)} positive candidate edges for {aid}")
