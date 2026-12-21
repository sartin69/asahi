"""Assistant-draft labels for article 14969948."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
APP={r["Article ID"]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/approved_computational_corpus_413.jsonl").open(encoding="utf-8"))}
SRC={r["canonical_url"].rstrip("/").split("/")[-1]:r for r in map(json.loads,(ROOT/"dataset_reconciliation/cleaned_master_dataset.jsonl").open(encoding="utf-8"))}
aid="14969948"; a=APP[aid]; body=SRC[aid]["body"].split("\n\n")
tk=["theme_war_armed_conflict","theme_civilian_suffering_casualties","theme_humanitarian_displacement_hunger_aid","theme_natural_disaster_public_health","theme_historical_memory_atrocity_trauma","theme_institutional_violence_responsibility","theme_ethical_responsibility_justice","theme_other_suffering"]
tn=["War / armed conflict","Civilian suffering or casualties","Humanitarian crisis / displacement / hunger / aid","Natural disaster or public-health catastrophe","Historical memory / atrocity / trauma","Institutional violence / state or organizational responsibility","Ethical responsibility / justice / obligation","Other suffering (describe)"]
fk=["feature_personal_anecdote","feature_historical_allusion","feature_metaphor","feature_irony","feature_quotation","feature_moral_questioning","feature_historical_analogy","feature_emotional_appeal"]
fn=["Personal anecdote","Historical allusion","Metaphor","Irony","Quotation","Moral questioning","Historical analogy","Emotional appeal"]
# role, secondary role, themes, rhetorical features, rationale
P=[
("Opening / Framing",None,[],["Personal anecdote"],"The columnist's work assignment in Australia introduces a personal comparison of labor conditions."),
("Narrative Development / Evidence",None,[],["Personal anecdote"],"The steps of setting up the bureau provide background to the wage comparison."),
("Narrative Development / Evidence",None,[],["Personal anecdote","Emotional appeal"],"The columnist recalls surprise at Australia's higher minimum wage."),
("Narrative Development / Evidence",None,[],[],"A comparison with Japan's lower minimum wage at that time quantifies the initial contrast."),
("Narrative Development / Evidence",None,[],[],"Current Australian wage and inflation figures update the comparison."),
("Narrative Development / Evidence",None,[],["Quotation"],"The article describes the scale and political context of Australia's wage increase and quotes union approval."),
("Opening / Framing",None,[],["Historical allusion"],"The narrative shifts to Japan's recent minimum-wage decision."),
("Narrative Development / Evidence",None,[],["Metaphor"],"The 1,000-yen barrier is presented as a threshold reached for the first time."),
("Reflection / Interpretation",None,[],["Personal anecdote"],"The writer judges the 41-yen increase insufficient in the context of rising prices."),
("Narrative Development / Evidence",None,[],[],"Japan's comparatively low wage is stated as a broader international contrast."),
("Narrative Development / Evidence",None,["War / armed conflict"],[],"The article attributes foreign wage increases partly to inflation following Russia's invasion of Ukraine."),
("Reflection / Interpretation",None,[],[],"The writer contrasts expected Japanese raises with the much lower level relative to overseas workers."),
("Narrative Development / Evidence",None,[],["Personal anecdote","Historical allusion"],"The columnist recalls working in the Philippines and Japan's former appeal to Filipino workers."),
("Reflection / Interpretation",None,[],["Metaphor","Historical allusion"],"Stagnant wages and a weakened yen are used to explain the decline in Japan's economic appeal."),
("Reflection / Interpretation",None,[],["Metaphor"],"The writer summarizes Japan's relative decline and narrowing distance from emerging economies."),
("Narrative Development / Evidence",None,[],[],"The article notes an increase in young Japanese people leaving for work abroad amid labor shortages."),
("Message / Present Relevance",None,[],["Metaphor","Emotional appeal"],"The columnist concludes that the wage threshold was reached too late."),
("Other",None,[],[],"Publication credit and date."),
("Other",None,[],[],"Source separator; not article content."),
("Other",None,[],[],"Generic column description, not article-specific narrative content."),
]
if len(body)!=len(P): raise ValueError(f"paragraph mismatch: {len(body)} != {len(P)}")
article={"record_type":"article","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"annotator":"Assistant draft — user review","codebook":"v0.2","scope_fit":"Out of scope","scope_rationale":"The article is mainly a comparative economic analysis of minimum wages and labor markets. It briefly cites Russia's invasion of Ukraine as context for foreign inflation, without developing war-related suffering or another clear human-harm narrative.","scope_confidence":"High","primary_domain":"Other relevant subject","secondary_domains":["War and armed conflict"],"thematic_relevance":"Incidental","relevance_rationale":"The only direct war reference is a brief explanation of wage increases in other countries after Russia's invasion; the article's focus is labor policy and wages.","relevance_evidence_ids":[f"{aid}-P011"],"relevance_confidence":"High","narrative_suitability":"Partial","suitability_rationale":"A personal work experience frames a comparative progression through wages in Australia, Japan and the Philippines, but it is explanatory economic commentary rather than a developed narrative of suffering.","suitability_evidence_ids":[f"{aid}-P001",f"{aid}-P003",f"{aid}-P005",f"{aid}-P007",f"{aid}-P011",f"{aid}-P013",f"{aid}-P017"],"suitability_confidence":"High","uncertainty":"Low-wage conditions may imply economic hardship, but the article does not describe individual deprivation or suffering. The war reference explains an inflation context rather than depicting its human effects.","adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""},"draft_status":"Assistant draft — user review","screening_conflict_cue":a["Conflict category (screening cue)"],"screening_keywords":a["Keywords responsible for selection"],"source_provenance":a["Source provenance"]}
out=[article]
for i,(role,secondary,themes,features,note) in enumerate(P,1):
 sid=f"{aid}-P{i:03d}"; text=body[i-1]
 out.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":text,"annotator":"Assistant draft — user review","codebook":"v0.2","primary_role":role,"secondary_role":secondary,"confidence":"High" if i in range(1,18) else "Medium","uncertainty":i in (8,9,11,12,14,15,17),"uncertainty_note":"This passage's threshold or relative-comparison language is figurative or contextual; do not infer direct war-related suffering from it." if i in (8,9,11,12,14,15,17) else "","evidence_sentence_ids":[sid+"-S01"],"evidence_text":text,"themes":themes,"theme_labels":{k:("Yes" if n in themes or (n=="Other suffering (describe)" and any(x.startswith(n+":") for x in themes)) else "No") for k,n in zip(tk,tn)},"no_target_theme":"Yes" if not themes else "No","rhetorical_features":features,"rhetorical_feature_labels":{k:("Yes" if n in features else "No") for k,n in zip(fk,fn)},"note":note,"draft_status":"Assistant draft — user review"})
edges=[(1,2,"Thematic continuity"),(2,3,"Cause and consequence"),(3,4,"Contrast"),(4,5,"Past-to-present connection"),(5,6,"Thematic continuity"),(6,7,"Contrast"),(7,8,"Thematic continuity"),(8,9,"Contrast"),(9,10,"Thematic continuity"),(10,11,"Thematic continuity"),(11,12,"Cause and consequence"),(12,13,"Contrast"),(13,14,"Past-to-present connection"),(14,15,"Cause and consequence"),(15,16,"Cause and consequence"),(16,17,"Cause and consequence")]
for s,t,typ in edges:
 sid,tid=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
 note="The invasion is cited only as a context for inflation and wage policy; this edge does not represent the conflict's human consequences." if (s,t)==(10,11) else "Candidate relation between these passages; confirm direction and function in human review."
 out.append({"record_type":"relationship","article_id":aid,"source_segment_id":sid,"target_segment_id":tid,"relationship_type":typ,"direction":f"{sid} → {tid}","source_evidence_text":st,"target_evidence_text":tt,"evidence_text":st+" || "+tt,"evidence_sentence_ids":[sid+"-S01",tid+"-S01"],"confidence":"Low","uncertainty":True,"uncertainty_note":note,"edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":"Assistant draft — user review"})
(ROOT/"outputs/full_corpus_annotation/annotation_batch_114.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out),encoding="utf-8")
print(f"wrote {len(out)} records: 1 article, {len(P)} paragraphs, {len(edges)} positive candidate edges for {aid}")
