"""Assistant-draft labels for article 14910574."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
APP={r["Article ID"]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/approved_computational_corpus_413.jsonl").open(encoding="utf-8"))}
SRC={r["canonical_url"].rstrip("/").split("/")[-1]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/cleaned_master_dataset.jsonl").open(encoding="utf-8"))}
aid="14910574"; a=APP[aid]; body=SRC[aid]["body"].split("\n\n")
tk=["theme_war_armed_conflict","theme_civilian_suffering_casualties","theme_humanitarian_displacement_hunger_aid","theme_natural_disaster_public_health","theme_historical_memory_atrocity_trauma","theme_institutional_violence_responsibility","theme_ethical_responsibility_justice","theme_other_suffering"]
tn=["War / armed conflict","Civilian suffering or casualties","Humanitarian crisis / displacement / hunger / aid","Natural disaster or public-health catastrophe","Historical memory / atrocity / trauma","Institutional violence / state or organizational responsibility","Ethical responsibility / justice / obligation","Other suffering (describe)"]
fk=["feature_personal_anecdote","feature_historical_allusion","feature_metaphor","feature_irony","feature_quotation","feature_moral_questioning","feature_historical_analogy","feature_emotional_appeal"]
fn=["Personal anecdote","Historical allusion","Metaphor","Irony","Quotation","Moral questioning","Historical analogy","Emotional appeal"]
# role, secondary role, themes, rhetorical features, rationale
P=[
("Opening / Framing",None,[],["Quotation"],"The opening offers the Japanese ordering of the cardinal directions as an introductory frame."),
("Narrative Development / Evidence",None,[],["Quotation","Historical allusion"],"The Chinese ordering extends the cross-language comparison, with a mah-jongg reference."),
("Narrative Development / Evidence",None,[],["Quotation"],"The English ordering completes the three-part comparison."),
("Reflection / Interpretation",None,[],[],"The writer draws attention to how the same directional concepts vary across languages."),
("Opening / Framing",None,[],["Historical allusion"],"The G7 summit in Hiroshima and Kishida's use of Global South introduce the contemporary diplomatic question."),
("Narrative Development / Evidence",None,[],[],"The writer describes the government's apparent aim to bring developing nations closer to the G7."),
("Narrative Development / Evidence",None,[],[],"The decision to omit the term from the summit declaration advances the policy context."),
("Narrative Development / Evidence",None,[],["Quotation"],"Reported objections explain why some participants opposed the phrase."),
("Narrative Development / Evidence",None,[],[],"The Japanese government's proposed distinction between domestic and international usage adds a practical inconsistency."),
("Narrative Development / Evidence",None,["War / armed conflict"],["Historical allusion"],"The article reaches back to Cold War categories of East, West, South and North."),
("Narrative Development / Evidence",None,["War / armed conflict"],["Historical allusion","Quotation"],"The writer explains how Cold War-era bloc and Third World labels were used."),
("Narrative Development / Evidence",None,[],["Historical allusion"],"U.S.-China rivalry and democracy-authoritarian divisions are presented as current geopolitical context."),
("Reflection / Interpretation",None,[],[],"The writer concludes that the growing influence of Southern nations has made diplomacy more complex."),
("Reflection / Interpretation",None,[],["Historical analogy","Moral questioning"],"Questions about who belongs to the South return to the opening image of varying directional conventions."),
("Message / Present Relevance",None,[],["Moral questioning","Irony"],"The final question criticizes the government's inconsistent use of the phrase as difficult to understand."),
("Other",None,[],[],"Publication credit and date."),
("Other",None,[],[],"Source separator; not article content."),
("Other",None,[],[],"Generic column description, not article-specific narrative content."),
]
if len(body)!=len(P): raise ValueError(f"paragraph mismatch: {len(body)} != {len(P)}")
article={"record_type":"article","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"annotator":"Assistant draft — user review","codebook":"v0.2","scope_fit":"Out of scope","scope_rationale":"The editorial concerns diplomatic terminology and the meaning of Global South. It discusses Cold War alignments and current geopolitical rivalry, but it does not substantively represent human pain, suffering, violence, loss, displacement or humanitarian need.","scope_confidence":"High","primary_domain":"Other relevant subject","secondary_domains":["War and armed conflict"],"thematic_relevance":"Incidental","relevance_rationale":"War enters through brief references to Cold War blocs and geopolitical framing; the article's main concern is terminology and diplomacy.","relevance_evidence_ids":[f"{aid}-P010",f"{aid}-P011",f"{aid}-P012"],"relevance_confidence":"High","narrative_suitability":"Partial","suitability_rationale":"The piece has an opening comparison, contextual development and concluding questions, but its progression is primarily explanatory and conceptual rather than a sustained narrative of suffering or linked events.","suitability_evidence_ids":[f"{aid}-P001",f"{aid}-P004",f"{aid}-P005",f"{aid}-P010",f"{aid}-P014",f"{aid}-P015"],"suitability_confidence":"High","uncertainty":"The word South is both a cardinal direction and diplomatic label; the opening analogy organizes the editorial but does not imply equivalent meanings. Cold War references count as historical conflict context, not a humanitarian-suffering account.","adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""},"draft_status":"Assistant draft — user review","screening_conflict_cue":a["Conflict category (screening cue)"],"screening_keywords":a["Keywords responsible for selection"],"source_provenance":a["Source provenance"]}
out=[article]
for i,(role,secondary,themes,features,note) in enumerate(P,1):
 sid=f"{aid}-P{i:03d}"; text=body[i-1]
 out.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":text,"annotator":"Assistant draft — user review","codebook":"v0.2","primary_role":role,"secondary_role":secondary,"confidence":"High" if i in range(1,16) else "Medium","uncertainty":i in (4,10,11,12,14,15),"uncertainty_note":"Conceptual or historical framing is interpretive; the war label is limited to explicit Cold War references and should not be read as evidence of humanitarian suffering." if i in (4,10,11,12,14,15) else "","evidence_sentence_ids":[sid+"-S01"],"evidence_text":text,"themes":themes,"theme_labels":{k:("Yes" if n in themes or (n=="Other suffering (describe)" and any(x.startswith(n+":") for x in themes)) else "No") for k,n in zip(tk,tn)},"no_target_theme":"Yes" if not themes else "No","rhetorical_features":features,"rhetorical_feature_labels":{k:("Yes" if n in features else "No") for k,n in zip(fk,fn)},"note":note,"draft_status":"Assistant draft — user review"})
edges=[(1,2,"Thematic continuity"),(2,3,"Thematic continuity"),(3,4,"Thematic continuity"),(4,5,"Thematic continuity"),(5,6,"Cause and consequence"),(6,7,"Contrast"),(7,8,"Cause and consequence"),(8,9,"Thematic continuity"),(9,10,"Contrast"),(10,11,"Thematic continuity"),(11,12,"Past-to-present connection"),(12,13,"Cause and consequence"),(13,14,"Thematic continuity"),(14,15,"Thematic continuity"),(1,14,"Thematic continuity")]
for s,t,typ in edges:
 sid,tid=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
 note="The relation links a historical term or framing to the contemporary argument; it is an editorial analogy, not a claim that the periods are equivalent." if (s,t)==(11,12) else "Candidate relation between these passages; confirm direction and function in human review."
 out.append({"record_type":"relationship","article_id":aid,"source_segment_id":sid,"target_segment_id":tid,"relationship_type":typ,"direction":f"{sid} → {tid}","source_evidence_text":st,"target_evidence_text":tt,"evidence_text":st+" || "+tt,"evidence_sentence_ids":[sid+"-S01",tid+"-S01"],"confidence":"Low","uncertainty":True,"uncertainty_note":note,"edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":"Assistant draft — user review"})
(ROOT/"outputs/full_corpus_annotation/annotation_batch_93.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out),encoding="utf-8")
print(f"wrote {len(out)} records: 1 article, {len(P)} paragraphs, {len(edges)} positive candidate edges for {aid}")
