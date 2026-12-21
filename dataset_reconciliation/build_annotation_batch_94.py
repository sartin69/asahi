"""Assistant-draft labels for article 14911643."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
APP={r["Article ID"]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/approved_computational_corpus_413.jsonl").open(encoding="utf-8"))}
SRC={r["canonical_url"].rstrip("/").split("/")[-1]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/cleaned_master_dataset.jsonl").open(encoding="utf-8"))}
aid="14911643"; a=APP[aid]; body=SRC[aid]["body"].split("\n\n")
tk=["theme_war_armed_conflict","theme_civilian_suffering_casualties","theme_humanitarian_displacement_hunger_aid","theme_natural_disaster_public_health","theme_historical_memory_atrocity_trauma","theme_institutional_violence_responsibility","theme_ethical_responsibility_justice","theme_other_suffering"]
tn=["War / armed conflict","Civilian suffering or casualties","Humanitarian crisis / displacement / hunger / aid","Natural disaster or public-health catastrophe","Historical memory / atrocity / trauma","Institutional violence / state or organizational responsibility","Ethical responsibility / justice / obligation","Other suffering (describe)"]
fk=["feature_personal_anecdote","feature_historical_allusion","feature_metaphor","feature_irony","feature_quotation","feature_moral_questioning","feature_historical_analogy","feature_emotional_appeal"]
fn=["Personal anecdote","Historical allusion","Metaphor","Irony","Quotation","Moral questioning","Historical analogy","Emotional appeal"]
# role, secondary role, themes, rhetorical features, rationale
P=[
("Opening / Framing",None,[],[],"The article introduces the giant isopod with its name, size and familiar comparison to a woodlouse."),
("Narrative Development / Evidence",None,[],["Metaphor"],"The isopod's scavenger role and nickname establish the central subject and feeding behavior."),
("Narrative Development / Evidence",None,[],[],"A hypothetical dead whale illustrates how the animal feeds."),
("Narrative Development / Evidence",None,[],["Personal anecdote"],"The narrator reacts to a university feeding test and signals the evidence to come."),
("Narrative Development / Evidence",None,[],[],"The test result quantifies the isopod's unusually large meal."),
("Narrative Development / Evidence",None,[],[],"A comparison with typical animal intake contextualizes the test result."),
("Narrative Development / Evidence",None,[],[],"The test also describes the isopod's reduced metabolism and long fasting ability."),
("Narrative Development / Evidence",None,[],[],"A theoretical estimate dramatizes how long the animal can survive after one meal."),
("Reflection / Interpretation",None,[],["Metaphor","Moral questioning"],"The writer interprets the isopod's low-waste survival strategy as a lesson for people."),
("Narrative Development / Evidence",None,[],["Quotation"],"A researcher comments on the animal's way of life and its prompting of reflection."),
("Reflection / Interpretation",None,[],["Metaphor"],"The narrator contrasts human energy consumption with other species and describes its broad dependence on power."),
("Narrative Development / Evidence",None,[],["Quotation","Emotional appeal"],"The researcher characterizes humans as anomalous energy users who burden the planet."),
("Message / Present Relevance",None,[],["Personal anecdote","Moral questioning"],"The columnist relates electricity price increases and personal concern to a question about what humans can learn."),
("Other",None,[],[],"Publication credit and date."),
("Other",None,[],[],"Source separator; not article content."),
("Other",None,[],[],"Generic column description, not article-specific narrative content."),
]
if len(body)!=len(P): raise ValueError(f"paragraph mismatch: {len(body)} != {len(P)}")
article={"record_type":"article","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"annotator":"Assistant draft — user review","codebook":"v0.2","scope_fit":"Out of scope","scope_rationale":"The article is an environmental and energy-consumption reflection using an animal as an analogy. It does not substantively discuss war, human pain, suffering, violence, loss, displacement or humanitarian need.","scope_confidence":"High","primary_domain":"Other relevant subject","secondary_domains":[],"thematic_relevance":"Incidental","relevance_rationale":"No qualifying conflict or human-suffering theme is developed; the central subject is animal metabolism and human energy consumption.","relevance_evidence_ids":[f"{aid}-P009",f"{aid}-P011",f"{aid}-P012",f"{aid}-P013"],"relevance_confidence":"High","narrative_suitability":"Partial","suitability_rationale":"The article moves from animal description and test evidence to a human analogy and concluding reflection, but its narrative progression is brief and does not model the project's human-suffering focus.","suitability_evidence_ids":[f"{aid}-P001",f"{aid}-P004",f"{aid}-P005",f"{aid}-P009",f"{aid}-P011",f"{aid}-P013"],"suitability_confidence":"High","uncertainty":"The article uses terms such as burden and wastefulness in an environmental sense, not as human suffering labels. Keep it in the corpus while recording the out-of-scope judgment.","adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""},"draft_status":"Assistant draft — user review","screening_conflict_cue":a["Conflict category (screening cue)"],"screening_keywords":a["Keywords responsible for selection"],"source_provenance":a["Source provenance"]}
out=[article]
for i,(role,secondary,themes,features,note) in enumerate(P,1):
 sid=f"{aid}-P{i:03d}"; text=body[i-1]
 out.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":text,"annotator":"Assistant draft — user review","codebook":"v0.2","primary_role":role,"secondary_role":secondary,"confidence":"High" if i in range(1,14) else "Medium","uncertainty":i in (2,9,11,13),"uncertainty_note":"The animal-to-human comparison is figurative and should not be interpreted as a literal equivalence or as a human-suffering theme." if i in (2,9,11,13) else "","evidence_sentence_ids":[sid+"-S01"],"evidence_text":text,"themes":themes,"theme_labels":{k:("Yes" if n in themes or (n=="Other suffering (describe)" and any(x.startswith(n+":") for x in themes)) else "No") for k,n in zip(tk,tn)},"no_target_theme":"Yes" if not themes else "No","rhetorical_features":features,"rhetorical_feature_labels":{k:("Yes" if n in features else "No") for k,n in zip(fk,fn)},"note":note,"draft_status":"Assistant draft — user review"})
edges=[(1,2,"Thematic continuity"),(2,3,"Thematic continuity"),(3,4,"Thematic continuity"),(4,5,"Cause and consequence"),(5,6,"Thematic continuity"),(6,7,"Thematic continuity"),(7,8,"Cause and consequence"),(8,9,"Ethical generalisation"),(9,10,"Thematic continuity"),(10,11,"Thematic continuity"),(11,12,"Thematic continuity"),(12,13,"Ethical generalisation"),(8,13,"Thematic continuity")]
for s,t,typ in edges:
 sid,tid=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
 note="The editorial infers a human lesson from the animal's survival strategy; this is a figurative analogy, not a causal finding." if typ=="Ethical generalisation" else "Candidate relation between these passages; confirm direction and function in human review."
 out.append({"record_type":"relationship","article_id":aid,"source_segment_id":sid,"target_segment_id":tid,"relationship_type":typ,"direction":f"{sid} → {tid}","source_evidence_text":st,"target_evidence_text":tt,"evidence_text":st+" || "+tt,"evidence_sentence_ids":[sid+"-S01",tid+"-S01"],"confidence":"Low","uncertainty":True,"uncertainty_note":note,"edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":"Assistant draft — user review"})
(ROOT/"outputs/full_corpus_annotation/annotation_batch_94.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out),encoding="utf-8")
print(f"wrote {len(out)} records: 1 article, {len(P)} paragraphs, {len(edges)} positive candidate edges for {aid}")
