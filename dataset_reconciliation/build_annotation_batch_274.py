"""Assistant draft annotations for approved articles (batch 274); human review required."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
read=lambda p:[json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
A={x["Article ID"]:x for x in read(R/"dataset_reconciliation/approved_computational_corpus_413.jsonl")}; S={x["canonical_url"].rstrip("/").split("/")[-1]:x for x in read(R/"dataset_reconciliation/cleaned_master_dataset.jsonl")}
TN=["War / armed conflict","Civilian suffering or casualties","Humanitarian crisis / displacement / hunger / aid","Natural disaster or public-health catastrophe","Historical memory / atrocity / trauma","Institutional violence / state or organizational responsibility","Ethical responsibility / justice / obligation","Other suffering (describe)"]
TK=["theme_war_armed_conflict","theme_civilian_suffering_casualties","theme_humanitarian_displacement_hunger_aid","theme_natural_disaster_public_health","theme_historical_memory_atrocity_trauma","theme_institutional_violence_responsibility","theme_ethical_responsibility_justice","theme_other_suffering"]
FN=["Personal anecdote","Historical allusion","Metaphor","Irony","Quotation","Moral questioning","Historical analogy","Emotional appeal"]
FK=["feature_personal_anecdote","feature_historical_allusion","feature_metaphor","feature_irony","feature_quotation","feature_moral_questioning","feature_historical_analogy","feature_emotional_appeal"]
W,C,H,N,M,I,E,O=TN[0],TN[1],TN[2],TN[3],TN[4],TN[5],TN[6],TN[7]
B3=[("Other",[],[],"Newspaper attribution and date."),("Other",[],[],"Column separator."),("Other",[],[],"Standard column description outside the editorial.")]
BATCH=274
CASES={
"15968379":{
"scope":"In scope","scope_r":"An obituary of tea master Sen Genshitsu centered on his training as a kamikaze pilot, survivor's shame and regret, and his postwar peace work.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Substantial","rel_r":"Wartime trauma and survivor's guilt are a major strand (P001-P008, P013-P014), shared with his tea philosophy.","suit":"Strong","suit_r":"A biographical anecdote with a delayed revelation, an interpretive turn, postwar teaching and a closing temporal frame linking his death to the war's end.","unc":"His inner feelings are partly inferred by the writer ('must have been quite complex').","conf":"High",
"P":[("Opening / Framing",[W,M],["Historical allusion"],"Drafted into the naval air service as a student."),
("Narrative Development / Evidence",[W],["Personal anecdote","Quotation"],"His father shows him a short sword: 'take a good look.'"),
("Narrative Development / Evidence",[],["Personal anecdote"],"He did not understand why."),
("Narrative Development / Evidence",[M],["Historical allusion"],"The sword was believed used by Sen no Rikyu at his forced seppuku."),
("Narrative Development / Evidence",[W],["Personal anecdote"],"He grasped his father's intent after pilot training."),
("Reflection / Interpretation",[W,E],["Quotation"],"The message: 'Never choose to die.'"),
("Lived Reality of Violence / Suffering",[W,C,M],["Personal anecdote","Emotional appeal","Irony"],"Trained as kamikaze; spared while others died; deep shame and regret."),
("Reflection / Interpretation",[W,O],[],"His complex feelings as heir apparent."),
("Narrative Development / Evidence",[W,E],[],"Preached peace through tea; died at 102."),
("Narrative Development / Evidence",[],["Metaphor"],"A teacup as the Earth; harmony with nature."),
("Narrative Development / Evidence",[],["Metaphor"],"Low tearoom entrance forced samurai to remove swords."),
("Narrative Development / Evidence",[],["Quotation","Historical allusion"],"'Enter through the narrow gate.'"),
("Lived Reality of Violence / Suffering",[W,M],["Emotional appeal"],"For him the war would not end until his death.",{"sec":"Reflection / Interpretation"}),
("Message / Present Relevance",[W,M],["Irony"],"It ended one day before the 80th anniversary of defeat."),
]+B3,
"edges":[(1,2,"Thematic continuity","Before reporting for duty."),(2,3,"Thematic continuity","Puzzlement."),(2,4,"Thematic continuity","The sword's history."),(3,5,"Thematic continuity","Later understanding."),(5,6,"Thematic continuity","The message."),
(4,6,"Contrast","A sword of forced suicide becomes a message not to die.",{"conf":"High"}),
(6,7,"Thematic continuity","He was spared."),(7,8,"Thematic continuity","Complex feelings."),
(7,9,"Contrast","Survivor's shame contrasts with a postwar life preaching peace."),(9,10,"Thematic continuity","Teaching."),(10,11,"Thematic continuity","Tearoom equality."),(11,12,"Thematic continuity","Theory of the gate."),
(7,13,"Cause and consequence","His wartime survival experience means the war never ended for him."),(13,14,"Thematic continuity","Death as the war's end."),(1,14,"Past-to-present connection","His war service is linked to his death on the eve of the 80th anniversary.",{"temporal":"Past-to-present"})]},
"15972215":{
"scope":"In scope","scope_r":"The Trump-Putin meeting on ending the Ukraine war is framed by the Diomede islands and 19th-century border-drawing that erased Indigenous people, ending with a call not to abandon war-torn Ukraine.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Substantial","rel_r":"The war in Ukraine and the fate of its people drive the argument (P011-P014), alongside a geographical framing.","suit":"Strong","suit_r":"A geographical puzzle frames historical context, a present summit, a critique, and a past-to-present ethical message.","unc":"Ukrainian suffering is invoked in one closing sentence.","conf":"Medium",
"P":[("Opening / Framing",[],[],"Two islands in the Bering Strait."),
("Narrative Development / Evidence",[],["Metaphor"],"An invisible divide."),
("Narrative Development / Evidence",[],[],"Different days on each island."),
("Other",[],[],"Rhetorical question 'Why is that?'"),
("Narrative Development / Evidence",[],[],"The International Date Line."),
("Reflection / Interpretation",[],[],"A man-made demarcation."),
("Narrative Development / Evidence",[],[],"U.S. and Russian territory."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Russia sold Alaska in 1867; border drawn."),
("Narrative Development / Evidence",[W],[],"Trump and Putin conferred in Alaska."),
("Narrative Development / Evidence",[W],["Quotation","Irony"],"Putin: 'close neighbors only 4 kilometers apart.'"),
("Reflection / Interpretation",[W,E],[],"Dialogue is needed, but the red carpet for the aggressor is doubtful."),
("Reflection / Interpretation",[W],[],"Trump may play into Putin's hands."),
("Reflection / Interpretation",[M,I,E],["Historical allusion"],"In the 19th century, Alaska's original inhabitants were treated as nonexistent."),
("Message / Present Relevance",[W,C,E],["Historical analogy","Emotional appeal"],"No such absurdity today; no deal leaving war-torn Ukraine in misery."),
]+B3,
"edges":[(1,2,"Thematic continuity","The divide."),(2,3,"Thematic continuity","Time difference."),(3,5,"Cause and consequence","The date line explains it."),(5,6,"Thematic continuity","Interpretation."),(6,7,"Thematic continuity","National territories."),(7,8,"Thematic continuity","Origin of the border."),
(9,10,"Thematic continuity","Putin's remark."),(1,10,"Thematic continuity","The islands motivate the reflection on Putin's '4 kilometers'."),(10,11,"Thematic continuity","Assessment."),(11,12,"Thematic continuity","Worry."),
(8,13,"Thematic continuity","Border-drawing is interpreted as erasing inhabitants."),
(13,14,"Historical analogy","19th-century great-power deals are mapped to a potential Ukraine deal.",{"temporal":"Past-to-present","conf":"High"}),
(12,14,"Thematic continuity","The worry leads to the closing demand.")]},
"15977011":{
"scope":"Unclear","scope_r":"A satirical piece about attire and flattery at the Trump-Zelensky summit; the Russian invasion and Ukraine's security are referenced but no suffering is described.","domain":"War and armed conflict","secondary":[],"rel":"Incidental","rel_r":"The war appears as context (P007, P009, P012); the argument concerns appearances and vanity.","suit":"Strong","suit_r":"A literary anecdote frames a present-day parallel, political detail and a return to the story with an ironic close.","unc":"Scope depends on whether war-as-context counts; the article is retained.","conf":"Medium",
"P":[("Opening / Framing",[],["Quotation","Historical allusion"],"The Little Prince's tiny planet."),
("Narrative Development / Evidence",[],[],"An asteroid found by a Turkish astronomer."),
("Narrative Development / Evidence",[],["Irony"],"Disbelieved because of Turkish garb."),
("Narrative Development / Evidence",[],["Quotation","Irony"],"Applauded in European costume."),
("Reflection / Interpretation",[],["Quotation","Irony"],"'Grown-ups are like that.'"),
("Reflection / Interpretation",[],["Historical analogy","Irony"],"Did a change of attire work for Zelensky?"),
("Narrative Development / Evidence",[W],[],"Collarless shirts since the invasion caused a 'scene' in February."),
("Reflection / Interpretation",[],[],"He did not want a repeat."),
("Narrative Development / Evidence",[W],["Irony"],"Security promise while dropping the cease-fire demand."),
("Narrative Development / Evidence",[],["Irony"],"European leaders heap praise on Trump."),
("Narrative Development / Evidence",[],[],"Trump looked pleased."),
("Reflection / Interpretation",[W,E],["Quotation","Moral questioning","Irony"],"'Clothes make the man'; how seriously is he thinking of Ukraine's future?"),
("Narrative Development / Evidence",[],["Historical allusion"],"The prince meets a conceited man."),
("Narrative Development / Evidence",[],["Quotation"],"'What is there in that to interest you so much?'"),
("Message / Present Relevance",[],["Irony"],"Perhaps he thinks he is nearer a Nobel Peace Prize."),
]+B3,
"edges":[(1,2,"Thematic continuity","The planet."),(2,3,"Thematic continuity","The astronomer."),(3,4,"Contrast","Disbelief vs applause after a costume change.",{"conf":"High"}),(4,5,"Ethical generalisation","The narrator generalizes about grown-ups."),
(4,6,"Historical analogy","The astronomer's costume change is mapped onto Zelensky's suit.",{"conf":"Low","unc":"Literary, not historical, analogy; recorded as analogy for review."}),
(6,7,"Thematic continuity","His usual attire."),(7,8,"Thematic continuity","Motivation."),(8,9,"Thematic continuity","Outcomes."),(9,10,"Thematic continuity","Flattery."),(10,11,"Cause and consequence","Praise pleases Trump."),
(11,12,"Thematic continuity","Questioning his seriousness."),(13,14,"Thematic continuity","The prince's reply."),(13,10,"Historical analogy","The conceited man who hears only compliments parallels Trump's response to praise.",{"conf":"Low","dir":"later story element maps onto earlier scene","unc":"Literary analogy."}),(14,15,"Thematic continuity","Ironic close.")]}}

ROLES={"Opening / Framing","Narrative Development / Evidence","Lived Reality of Violence / Suffering","Reflection / Interpretation","Message / Present Relevance","Other","Mixed","Uncertain"}
RELS={"Historical analogy","Thematic continuity","Contrast","Cause and consequence","Ethical generalisation","Personal-to-collective transition","Past-to-present connection"}
DOMS={"War and armed conflict","Humanitarian crises","Natural disasters","Historical suffering","Social tragedies","Other relevant subject"}
LEV={"High","Medium","Low"}
DRAFT="Assistant draft — user review"
rows=[]
for aid,c in CASES.items():
 a=A[aid]; body=S[aid]["body"].split("\n\n"); P=c["P"]
 assert len(body)==len(P)==int(S[aid]["paragraph_count"]),(aid,len(body),len(P))
 assert c["scope"] in {"In scope","Out of scope","Unclear"} and c["domain"] in DOMS and set(c["secondary"])<=DOMS
 assert c["rel"] in {"Central","Substantial","Secondary","Incidental"} and c["suit"] in {"Strong","Partial","Limited","Unclear"}
 ev=[i for i,p in enumerate(P,1) if p[1]]
 core=[i for i,p in enumerate(P,1) if p[0]!="Other"]
 aconf=c.get("conf","Medium"); assert aconf in LEV
 rows.append({"record_type":"article","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"annotator":DRAFT,"codebook":"v0.2","scope_fit":c["scope"],"scope_rationale":c["scope_r"],"scope_confidence":aconf,"primary_domain":c["domain"],"secondary_domains":c["secondary"],"thematic_relevance":c["rel"],"relevance_rationale":c["rel_r"],"relevance_confidence":aconf,"narrative_suitability":c["suit"],"suitability_rationale":c["suit_r"],"suitability_confidence":aconf,"uncertainty":c["unc"],"adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""},"draft_status":DRAFT,"screening_conflict_cue":a["Conflict category (screening cue)"],"screening_keywords":a["Keywords responsible for selection"],"source_provenance":a["Source provenance"],"scope_evidence_ids":[f"{aid}-P{i:03d}" for i in (ev or core)],"relevance_evidence_ids":[f"{aid}-P{i:03d}" for i in (ev or core)],"suitability_evidence_ids":[f"{aid}-P{i:03d}" for i in core]})
 for i,p in enumerate(P,1):
  role,themes,features,note=p[:4]; x=p[4] if len(p)>4 else {}
  assert role in ROLES and set(themes)<=set(TN) and set(features)<=set(FN),(aid,i,role,themes,features)
  assert not (role=="Other" and themes),(aid,i)
  sec=x.get("sec"); assert sec is None or (sec in ROLES and sec!=role)
  unc=x.get("unc",""); conf=x.get("conf","High" if role=="Other" else ("Low" if unc else "Medium")); assert conf in LEV
  sid=f"{aid}-P{i:03d}"; txt=body[i-1]
  rows.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":txt,"annotator":DRAFT,"codebook":"v0.2","primary_role":role,"secondary_role":sec,"confidence":conf,"uncertainty":bool(unc),"uncertainty_note":unc,"evidence_sentence_ids":[sid+"-S01"],"evidence_text":txt,"themes":themes,"theme_labels":{k:("Yes" if n in themes else "No") for k,n in zip(TK,TN)},"no_target_theme":"Yes" if not themes else "No","rhetorical_features":features,"rhetorical_feature_labels":{k:("Yes" if n in features else "No") for k,n in zip(FK,FN)},"note":note,"draft_status":DRAFT})
 seen=set()
 for e in c["edges"]:
  s,t,typ,why=e[:4]; x=e[4] if len(e)>4 else {}
  assert typ in RELS and s!=t and 1<=s<=len(P) and 1<=t<=len(P) and P[s-1][0]!="Other" and P[t-1][0]!="Other",(aid,e)
  assert (s,t) not in seen,(aid,s,t); seen.add((s,t))
  si,ti=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
  unc=x.get("unc","Candidate relationship for human review; analogy is not equivalence and past-to-present links depend on the writer's framing." if typ in ("Historical analogy","Past-to-present connection") else "")
  r={"record_type":"relationship","article_id":aid,"source_segment_id":si,"target_segment_id":ti,"relationship_type":typ,"direction":f"{si} → {ti}"+(" ("+x["dir"]+")" if x.get("dir") else ""),"source_evidence_text":st,"target_evidence_text":tt,"evidence_text":why+" Source: "+st+" Target: "+tt,"evidence_sentence_ids":[si+"-S01",ti+"-S01"],"confidence":x.get("conf","Medium"),"uncertainty":bool(unc),"uncertainty_note":unc,"edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":DRAFT}
  if x.get("temporal"): r["temporal_attribute"]=x["temporal"]
  if x.get("scale"): r["scale_shift_attribute"]=x["scale"]
  rows.append(r)
out=R/f"outputs/full_corpus_annotation/annotation_batch_{BATCH}.jsonl"
with out.open("w",encoding="utf-8") as f:
 for row in rows:f.write(json.dumps(row,ensure_ascii=False)+"\n")
print(f"batch={BATCH} articles={len(CASES)} paragraphs={sum(len(c['P']) for c in CASES.values())} edges={sum(len(c['edges']) for c in CASES.values())} records={len(rows)}")
