"""Assistant-draft labels for article 15022522; human review required."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
APP={r["Article ID"]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/approved_computational_corpus_413.jsonl").open(encoding="utf-8"))}
SRC={r["canonical_url"].rstrip("/").split("/")[-1]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/cleaned_master_dataset.jsonl").open(encoding="utf-8"))}
aid="15022522"; a=APP[aid]; body=SRC[aid]["body"].split("\n\n")
tk=["theme_war_armed_conflict","theme_civilian_suffering_casualties","theme_humanitarian_displacement_hunger_aid","theme_natural_disaster_public_health","theme_historical_memory_atrocity_trauma","theme_institutional_violence_responsibility","theme_ethical_responsibility_justice","theme_other_suffering"]
tn=["War / armed conflict","Civilian suffering or casualties","Humanitarian crisis / displacement / hunger / aid","Natural disaster or public-health catastrophe","Historical memory / atrocity / trauma","Institutional violence / state or organizational responsibility","Ethical responsibility / justice / obligation","Other suffering (describe)"]
fk=["feature_personal_anecdote","feature_historical_allusion","feature_metaphor","feature_irony","feature_quotation","feature_moral_questioning","feature_historical_analogy","feature_emotional_appeal"]
fn=["Personal anecdote","Historical allusion","Metaphor","Irony","Quotation","Moral questioning","Historical analogy","Emotional appeal"]
# role, secondary role, themes, rhetoric, rationale
P=[
("Opening / Framing",None,[],["Metaphor"],"A hypothetical hole in a wall opens the editorial with a figurative image of looking into unknown worlds."),
("Reflection / Interpretation",None,[],["Metaphor","Emotional appeal"],"The columnist reflects on curiosity, excitement, superiority and possible danger as motives for looking."),
("Narrative Development / Evidence",None,[],["Quotation","Historical allusion"],"The exhibition title introduces the subject of historical visual media and the gaze."),
("Reflection / Interpretation",None,[],["Personal anecdote","Emotional appeal"],"The columnist reports being awed by the exhibit, establishing a personal response."),
("Narrative Development / Evidence",None,[],[],"A list of display objects provides descriptive evidence about the exhibition."),
("Reflection / Interpretation",None,[],["Metaphor"],"The writer interprets the evolution of visual devices as a broad history of peeping."),
("Reflection / Interpretation",None,[],["Historical allusion"],"The author adds a claim about perspective and lenses to the account of visual culture."),
("Narrative Development / Evidence",None,[],["Historical allusion"],"A Japanese peep-show device and its Edo-period context provide a historical example."),
("Narrative Development / Evidence",None,[],["Personal anecdote"],"The columnist's curiosity leads to a visit with a visual-culture expert."),
("Narrative Development / Evidence",None,[],["Historical allusion"],"The expert recommends a stereoscope and describes its historical popularity and physical form."),
("Narrative Development / Evidence",None,[],["Personal anecdote","Emotional appeal"],"The columnist tries the device and describes a comic visual sequence about infidelity."),
("Narrative Development / Evidence",None,["War / armed conflict"],["Historical allusion"],"A World War I battlefield appears among example photographs; the text does not describe casualties or suffering."),
("Message / Present Relevance",None,[],["Quotation","Metaphor"],"The expert's quotation generalizes the enduring appeal of looking through a little window."),
("Reflection / Interpretation",None,[],["Personal anecdote","Metaphor"],"The writer connects the exhibit's theme to solitary smartphone use in the present."),
("Other",None,[],[],"Publication attribution; not substantive article discourse."),
("Other",None,[],[],"Column separator; not substantive article discourse."),
("Other",None,[],[],"Generic column description; not part of this editorial's argument."),
]
article={"record_type":"article","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"annotator":"Assistant draft — user review","codebook":"v0.2","scope_fit":"Out of scope","scope_rationale":"The article is about visual culture and curiosity. War appears only as the subject of one photograph of a World War I battlefield; it does not discuss human harm, suffering, or responsibility. Retain the record and its incidental war cue in the approved corpus.","scope_confidence":"High","primary_domain":"Other relevant subject","secondary_domains":["Visual culture","Historical media"],"thematic_relevance":"Incidental","relevance_rationale":"A battlefield image is one example among exhibition photographs and is not developed as a subject of the article. The editorial's central topic is looking and visual media.","relevance_confidence":"High","narrative_suitability":"Strong","suitability_rationale":"Independent of thematic relevance, the text has a clear hypothetical opening, exhibition evidence, an experiential visit and a present-day reflection. It offers readily identifiable narrative functions, though those functions concern visual culture rather than suffering.","suitability_confidence":"High","uncertainty":"The battlefield photograph's specific context is not provided. Do not infer that it depicts a particular battle, casualties, or suffering, and do not expand the article's war relevance beyond this incidental mention.","adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""},"draft_status":"Assistant draft — user review","screening_conflict_cue":a["Conflict category (screening cue)"],"screening_keywords":a["Keywords responsible for selection"],"source_provenance":a["Source provenance"],"scope_evidence_ids":[f"{aid}-P012"],"relevance_evidence_ids":[f"{aid}-P012"],"suitability_evidence_ids":[f"{aid}-P001",f"{aid}-P003",f"{aid}-P009",f"{aid}-P011",f"{aid}-P014"]}
out=[article]
for i,(role,secondary,themes,features,note) in enumerate(P,1):
 sid=f"{aid}-P{i:03d}"
 out.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":body[i-1],"annotator":"Assistant draft — user review","codebook":"v0.2","primary_role":role,"secondary_role":secondary,"confidence":"High" if i in (1,2,3,5,6,8,9,10,11,12,13,14) else "Medium","uncertainty":i in (1,2,6,7,11,12,13,14),"uncertainty_note":"Interpretive metaphor or historical context is briefly described; do not infer that the article develops a war or suffering theme." if i in (1,2,6,7,11,12,13,14) else "","evidence_sentence_ids":[sid+"-S01"],"evidence_text":body[i-1],"themes":themes,"theme_labels":{k:("Yes" if n in themes else "No") for k,n in zip(tk,tn)},"no_target_theme":"Yes" if not themes else "No","rhetorical_features":features,"rhetorical_feature_labels":{k:("Yes" if n in features else "No") for k,n in zip(fk,fn)},"note":note,"draft_status":"Assistant draft — user review"})
edges=[(1,2,"Thematic continuity"),(2,3,"Thematic continuity"),(3,4,"Thematic continuity"),(4,5,"Thematic continuity"),(5,6,"Thematic continuity"),(6,8,"Thematic continuity"),(8,9,"Cause and consequence"),(9,10,"Thematic continuity"),(10,11,"Thematic continuity"),(11,13,"Thematic continuity"),(12,13,"Thematic continuity"),(13,14,"Past-to-present connection")]
for s,t,typ in edges:
 sid,tid=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
 note="Candidate link within the visual-culture narrative. The World War I photograph is only briefly named and does not establish suffering content."
 out.append({"record_type":"relationship","article_id":aid,"source_segment_id":sid,"target_segment_id":tid,"relationship_type":typ,"direction":f"{sid} → {tid}","source_evidence_text":st,"target_evidence_text":tt,"evidence_text":st+" || "+tt,"evidence_sentence_ids":[sid+"-S01",tid+"-S01"],"confidence":"Medium","uncertainty":True,"uncertainty_note":note,"edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":"Assistant draft — user review"})
(ROOT/"outputs/full_corpus_annotation/annotation_batch_135.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out),encoding="utf-8")
print(f"wrote {len(out)} records: 1 article, {len(P)} paragraphs, {len(edges)} candidate edges for {aid}")
