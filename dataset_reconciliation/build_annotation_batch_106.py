"""Assistant-draft labels for article 14945030."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
APP={r["Article ID"]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/approved_computational_corpus_413.jsonl").open(encoding="utf-8"))}
SRC={r["canonical_url"].rstrip("/").split("/")[-1]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/cleaned_master_dataset.jsonl").open(encoding="utf-8"))}
aid="14945030"; a=APP[aid]; body=SRC[aid]["body"].split("\n\n")
tk=["theme_war_armed_conflict","theme_civilian_suffering_casualties","theme_humanitarian_displacement_hunger_aid","theme_natural_disaster_public_health","theme_historical_memory_atrocity_trauma","theme_institutional_violence_responsibility","theme_ethical_responsibility_justice","theme_other_suffering"]
tn=["War / armed conflict","Civilian suffering or casualties","Humanitarian crisis / displacement / hunger / aid","Natural disaster or public-health catastrophe","Historical memory / atrocity / trauma","Institutional violence / state or organizational responsibility","Ethical responsibility / justice / obligation","Other suffering (describe)"]
fk=["feature_personal_anecdote","feature_historical_allusion","feature_metaphor","feature_irony","feature_quotation","feature_moral_questioning","feature_historical_analogy","feature_emotional_appeal"]
fn=["Personal anecdote","Historical allusion","Metaphor","Irony","Quotation","Moral questioning","Historical analogy","Emotional appeal"]
# role, secondary role, themes, rhetorical features, rationale
P=[
("Opening / Framing",None,[],["Metaphor"],"Aggressive language introduces shareholder activism through the article's war-metaphor topic."),
("Opening / Framing","Narrative Development / Evidence",[],["Metaphor","Historical allusion"],"The writer introduces the source book and states that corporate activism borrows military terms."),
("Narrative Development / Evidence",None,[],["Metaphor"],"The wolf-pack example explains a coordinated shareholder tactic using animal and military imagery."),
("Narrative Development / Evidence",None,["War / armed conflict"],["Historical allusion","Metaphor"],"The article traces the wolf-pack tactic's origin to a Nazi-era admiral's U-boat strategy."),
("Narrative Development / Evidence",None,[],[],"The narrator signals further examples from the book and additional research."),
("Narrative Development / Evidence",None,[],["Metaphor"],"Dawn raid is defined as an early-session share purchase, a military phrase used figuratively."),
("Narrative Development / Evidence",None,[],["Metaphor"],"Capitulation is defined as selling shares, using another military term in a business context."),
("Reflection / Interpretation",None,[],["Metaphor","Emotional appeal"],"The narrator comments on the chilling tone of military vocabulary applied to investment."),
("Opening / Framing",None,[],["Historical allusion"],"The article returns to the current annual season of shareholder meetings."),
("Narrative Development / Evidence",None,[],[],"The number of meetings held the previous day quantifies the season's activity."),
("Narrative Development / Evidence",None,[],[],"The article reports a record number of companies receiving shareholder proposals."),
("Narrative Development / Evidence",None,[],[],"Examples of proposals describe their range from immediate returns to longer-term plans."),
("Narrative Development / Evidence",None,[],[],"Sokaiya racketeers provide context on past misconduct at shareholder meetings."),
("Narrative Development / Evidence",None,["Institutional violence / state or organizational responsibility"],["Historical allusion"],"Scheduling practices and legal changes are credited with reducing corporate racketeering."),
("Reflection / Interpretation",None,[],["Quotation"],"The book's author cautions that there is no single correct response to activism."),
("Message / Present Relevance",None,[],["Moral questioning"],"The writer invites readers to consider whom companies should serve."),
("Message / Present Relevance",None,[],["Metaphor","Emotional appeal"],"The final wish for peaceful terminology returns to the article's critique of martial business language."),
("Other",None,[],[],"Publication credit and date."),
("Other",None,[],[],"Source separator; not article content."),
("Other",None,[],[],"Generic column description, not article-specific narrative content."),
]
if len(body)!=len(P): raise ValueError(f"paragraph mismatch: {len(body)} != {len(P)}")
article={"record_type":"article","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"annotator":"Assistant draft — user review","codebook":"v0.2","scope_fit":"Out of scope","scope_rationale":"The article discusses corporate shareholder activism and the figurative use of military terminology. One paragraph refers to a Nazi-era naval tactic, but the article does not substantively represent war-related human suffering or other human harm.","scope_confidence":"High","primary_domain":"Other relevant subject","secondary_domains":["War and armed conflict"],"thematic_relevance":"Incidental","relevance_rationale":"World War II appears briefly as the historical origin of a business metaphor; the article's subject is corporate governance and activist shareholders.","relevance_evidence_ids":[f"{aid}-P004"],"relevance_confidence":"High","narrative_suitability":"Partial","suitability_rationale":"The article explains several examples and moves to a reflection on business purpose, but it is an explanatory business column rather than a developed narrative of suffering or conflict.","suitability_evidence_ids":[f"{aid}-P001",f"{aid}-P002",f"{aid}-P003",f"{aid}-P008",f"{aid}-P009",f"{aid}-P015",f"{aid}-P017"],"suitability_confidence":"High","uncertainty":"War language is figurative throughout most of the text. The single World War II reference is historical context for terminology, not evidence of an account of war victims.","adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""},"draft_status":"Assistant draft — user review","screening_conflict_cue":a["Conflict category (screening cue)"],"screening_keywords":a["Keywords responsible for selection"],"source_provenance":a["Source provenance"]}
out=[article]
for i,(role,secondary,themes,features,note) in enumerate(P,1):
 sid=f"{aid}-P{i:03d}"; text=body[i-1]
 out.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":text,"annotator":"Assistant draft — user review","codebook":"v0.2","primary_role":role,"secondary_role":secondary,"confidence":"High" if i in range(1,18) else "Medium","uncertainty":i in (1,2,3,4,6,7,8,13,14,17),"uncertainty_note":"Military vocabulary is mostly metaphorical and used in a corporate context; distinguish figurative language from thematic war content." if i in (1,2,3,4,6,7,8,13,14,17) else "","evidence_sentence_ids":[sid+"-S01"],"evidence_text":text,"themes":themes,"theme_labels":{k:("Yes" if n in themes or (n=="Other suffering (describe)" and any(x.startswith(n+":") for x in themes)) else "No") for k,n in zip(tk,tn)},"no_target_theme":"Yes" if not themes else "No","rhetorical_features":features,"rhetorical_feature_labels":{k:("Yes" if n in features else "No") for k,n in zip(fk,fn)},"note":note,"draft_status":"Assistant draft — user review"})
edges=[(1,2,"Thematic continuity"),(2,3,"Thematic continuity"),(3,4,"Historical analogy"),(4,5,"Thematic continuity"),(5,6,"Thematic continuity"),(6,7,"Thematic continuity"),(7,8,"Thematic continuity"),(8,9,"Contrast"),(9,10,"Thematic continuity"),(10,11,"Cause and consequence"),(11,12,"Thematic continuity"),(12,13,"Thematic continuity"),(13,14,"Cause and consequence"),(14,15,"Thematic continuity"),(15,16,"Thematic continuity"),(16,17,"Thematic continuity"),(2,17,"Contrast")]
for s,t,typ in edges:
 sid,tid=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
 note="The historical reference explains a figurative corporate term; it does not compare the severity or consequences of business activism with military conflict." if typ=="Historical analogy" else "Candidate relation between these passages; confirm direction and function in human review."
 out.append({"record_type":"relationship","article_id":aid,"source_segment_id":sid,"target_segment_id":tid,"relationship_type":typ,"direction":f"{sid} → {tid}","source_evidence_text":st,"target_evidence_text":tt,"evidence_text":st+" || "+tt,"evidence_sentence_ids":[sid+"-S01",tid+"-S01"],"confidence":"Low","uncertainty":True,"uncertainty_note":note,"edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":"Assistant draft — user review"})
(ROOT/"outputs/full_corpus_annotation/annotation_batch_106.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out),encoding="utf-8")
print(f"wrote {len(out)} records: 1 article, {len(P)} paragraphs, {len(edges)} positive candidate edges for {aid}")
