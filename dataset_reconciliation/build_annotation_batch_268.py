"""Assistant draft annotations for approved articles (batch 268); human review required."""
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
BATCH=268
CASES={
"15752081":{
"scope":"In scope","scope_r":"The column rebuts a lawmaker's remarks about the Himeyuri memorial by recounting the Battle of Okinawa, mass civilian deaths, the student nurses who died, and postwar suffering under U.S. rule.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Central","rel_r":"War deaths, civilian suffering and the integrity of their memory are the organizing subject (P001-P015).","suit":"Strong","suit_r":"A present controversy frames historical evidence, a rebuttal, a broader revisionist pattern, and a closing image of the dead with a moral appeal.","unc":"The column's characterization of the revisionist trend is argumentative; edges reflect the writer's framing.","conf":"High",
"P":[("Opening / Framing",[W,M],["Historical allusion"],"Nishida criticizes the Himeyuri memorial."),
("Narrative Development / Evidence",[W,C,M],["Historical allusion"],"The student corps, ages 15-19, mobilized as nursing aides in 1945."),
("Narrative Development / Evidence",[W,M],["Quotation"],"Nishida's quoted characterization of the memorial's narrative."),
("Narrative Development / Evidence",[M],[],"He calls it a revision of history."),
("Reflection / Interpretation",[M,E],["Moral questioning","Irony"],"Is it not Nishida who rewrites history? The museum contains no such description."),
("Narrative Development / Evidence",[W,M,I],["Historical allusion","Quotation"],"The Japanese military's all-out defense despite no chance of victory."),
("Lived Reality of Violence / Suffering",[W,C,I],[],"This stance led to the deaths of countless civilians."),
("Lived Reality of Violence / Suffering",[W,C,M,I],["Historical allusion"],"Some survivors were aided by U.S. forces, but Okinawans suffered under decades of U.S. rule."),
("Reflection / Interpretation",[M],["Moral questioning","Irony"],"Did they truly praise Americans as 'liberators'?"),
("Narrative Development / Evidence",[W,M,I],["Metaphor"],"Okinawa as a focus of distortion; denial of its 'sacrificial stone' role."),
("Reflection / Interpretation",[M],[],"Nishida's challenge aligns with a broader revisionist trend."),
("Narrative Development / Evidence",[M,E],[],"Lessons of war shared across divides; local LDP opposes Nishida."),
("Narrative Development / Evidence",[],[],"Nishida's visit was more than 20 years ago."),
("Lived Reality of Violence / Suffering",[W,C,M],["Emotional appeal","Metaphor"],"Names and photographs of 227 who perished 'solemnly stare back'."),
("Message / Present Relevance",[M,E],["Moral questioning","Emotional appeal"],"What might they tell us? He should listen quietly."),
]+B3,
"edges":[(1,2,"Thematic continuity","The memorial's subject is explained."),(1,3,"Thematic continuity","Nishida's criticism is quoted."),(3,4,"Thematic continuity","He labels it revisionism."),
(4,5,"Contrast","His charge of revisionism is turned back on him.",{"conf":"High"}),
(6,7,"Cause and consequence","The military's all-out defense led to countless civilian deaths.",{"conf":"High"}),
(3,6,"Contrast","His simplified narrative is answered with the historical record."),
(7,8,"Thematic continuity","Civilian suffering continues under postwar U.S. rule."),
(8,9,"Contrast","Postwar suffering undercuts the 'liberator' framing."),
(3,9,"Contrast","The question directly challenges Nishida's 'liberated' claim."),
(10,11,"Thematic continuity","Nishida's remarks are placed in the wider revisionist trend."),
(11,12,"Contrast","Revisionism contrasts with Okinawa's shared lessons and LDP opposition."),
(13,14,"Contrast","His dated visit contrasts with what he would see today."),
(2,14,"Thematic continuity","The student corps introduced early is commemorated through the 227 names."),
(14,15,"Ethical generalisation","The faces of the dead ground an obligation to listen.",{"conf":"High"}),
(7,15,"Past-to-present connection","Wartime deaths are invoked as a present lesson.",{"temporal":"Past-to-present"})]},
"15761539":{
"scope":"Unclear","scope_r":"A biographical sketch of Hana Glover Bennett set against Meiji modernization, colonization, upheaval and the Korean War destruction of her home; suffering is alluded to rather than described.","domain":"Historical suffering","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"War and upheaval are background (P005, P011, P013, P017); the column focuses on an individual life and historical photographs.","suit":"Strong","suit_r":"A biography framed by a gallery visit, a photograph, unanswered questions and a closing image of her tombstone give clear narrative functions.","unc":"Scope depends on whether historical upheaval as context meets the codebook's suffering threshold.","conf":"Medium",
"P":[("Opening / Framing",[],[],"'This is the story of a remarkable woman.'"),
("Narrative Development / Evidence",[],["Historical allusion"],"Born in Nagasaki in 1876."),
("Narrative Development / Evidence",[],["Historical allusion"],"Her father Thomas Glover and Glover House."),
("Narrative Development / Evidence",[],[],"Her mother Tsuru."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Marriage shortly after the First Sino-Japanese War."),
("Narrative Development / Evidence",[],[],"Move to Incheon."),
("Narrative Development / Evidence",[],["Historical allusion"],"She spent the rest of her life there."),
("Narrative Development / Evidence",[],["Personal anecdote"],"The writer learns of Hana from Ikuko Toda."),
("Narrative Development / Evidence",[],["Personal anecdote"],"Gallery visit and family photographs."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Images of Incheon before colonization."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"The family mansion later destroyed in the Korean War."),
("Narrative Development / Evidence",[],[],"Raising four children there."),
("Reflection / Interpretation",[M],["Quotation"],"Toda: a time of great upheaval and deep uncertainty."),
("Narrative Development / Evidence",[],[],"Photograph of Hana atop a cow."),
("Reflection / Interpretation",[],["Emotional appeal"],"Her eyes are haunting."),
("Reflection / Interpretation",[M],["Metaphor","Emotional appeal"],"What did she think amid 'the shadows of East Asian history'? Her words are lost."),
("Narrative Development / Evidence",[W],["Historical allusion","Irony"],"She died a few years before Japan declared war on Britain."),
("Message / Present Relevance",[],["Emotional appeal"],"Her tombstone in Incheon."),
("Message / Present Relevance",[],["Metaphor"],"The inscription stands out in sharp relief."),
]+B3,
"edges":[(1,2,"Thematic continuity","The story begins with her birth."),(2,3,"Thematic continuity","Her father."),(3,4,"Thematic continuity","Her mother."),(4,5,"Thematic continuity","Upbringing and marriage."),(5,6,"Thematic continuity","Move to Incheon."),(6,7,"Thematic continuity","Life in Korea."),(8,9,"Thematic continuity","Toda leads to the gallery visit."),(9,10,"Thematic continuity","The photographs are described."),(10,11,"Thematic continuity","A photograph of the mansion."),(11,12,"Thematic continuity","Family life at the mansion."),
(11,13,"Ethical generalisation","The family's circumstances lead Toda to generalize about uncertainty in an age of upheaval.",{"conf":"Low","scale":"Family → people of the era"}),
(14,15,"Thematic continuity","The photograph's gaze."),(15,16,"Thematic continuity","The gaze prompts unanswered questions."),(13,16,"Thematic continuity","Upheaval returns as 'shadows of East Asian history'."),(16,17,"Thematic continuity","Her death before war with Britain."),(17,18,"Thematic continuity","Her grave."),(18,19,"Thematic continuity","The inscription."),(1,18,"Thematic continuity","The 'remarkable woman' is commemorated at her grave.")]},
"15767600":{
"scope":"Unclear","scope_r":"A reflection on wealth, poverty and happiness prompted by Jose Mujica's death; poverty as deprivation of choice and early-20th-century starvation are mentioned, but no war or violence.","domain":"Social tragedies","secondary":["Other relevant subject"],"rel":"Secondary","rel_r":"Poverty and helplessness are meaningful themes (P009-P010, P013), but the column's main argument is philosophical reflection on happiness.","suit":"Strong","suit_r":"Questions frame quotations from Mujica, a Japanese context, a student's letter, Gates and Kawakami, and a return to Mujica's question; functions are clear.","unc":"Whether poverty discussed in the abstract qualifies as in-scope suffering is for reviewer decision.","conf":"Medium",
"P":[("Opening / Framing",[O],["Moral questioning"],"What does it mean to be poor, or rich?"),
("Narrative Development / Evidence",[],[],"Mujica's death invites reflection."),
("Narrative Development / Evidence",[O],["Quotation"],"Mujica's definition of a poor person."),
("Narrative Development / Evidence",[],[],"The speech made him globally known."),
("Narrative Development / Evidence",[],["Quotation"],"'I am not poor; I am sober.'"),
("Reflection / Interpretation",[],["Moral questioning"],"Why do his words resonate? An era of eroding affluence."),
("Narrative Development / Evidence",[O],["Irony"],"Japan's declining GDP rank and shrinking society."),
("Reflection / Interpretation",[O],["Moral questioning"],"What exactly is poverty?"),
("Narrative Development / Evidence",[O,E],["Quotation"],"A student supporting orphans: poverty is 'being stripped of the ability to choose'."),
("Reflection / Interpretation",[O],["Emotional appeal"],"The remark reflects frustration and helplessness."),
("Narrative Development / Evidence",[E],["Quotation"],"Capitalism concentrates wealth; Gates' pledge."),
("Narrative Development / Evidence",[E],[],"Gates' $200 billion pledge."),
("Narrative Development / Evidence",[O],["Historical allusion"],"Kawakami examined luxury when poverty meant starvation."),
("Reflection / Interpretation",[],["Quotation","Metaphor"],"'One can also die from drowning.'"),
("Message / Present Relevance",[],["Quotation"],"Mujica: we came to this planet to be happy."),
("Message / Present Relevance",[],["Moral questioning"],"What is human happiness?"),
("Message / Present Relevance",[],[],"A question without answer yet eternally relevant."),
]+B3,
"edges":[(1,2,"Thematic continuity","Mujica's death prompts the opening questions."),(2,3,"Thematic continuity","His definition of poverty."),(3,4,"Thematic continuity","The speech's impact."),(3,5,"Thematic continuity","A related statement."),(5,6,"Thematic continuity","Why the words resonate."),(6,7,"Thematic continuity","Japan's declining affluence."),
(3,8,"Contrast","Mujica's spiritual definition of poverty is set against material poverty."),
(8,9,"Thematic continuity","A student's answer."),(9,10,"Thematic continuity","Interpreted as helplessness."),
(11,12,"Thematic continuity","Gates' pledge."),(13,14,"Thematic continuity","Kawakami's metaphor."),
(14,5,"Thematic continuity","Dying from 'drowning' in luxury echoes Mujica's warning about wanting more.",{"conf":"Low","dir":"later quotation echoes earlier"}),
(1,16,"Thematic continuity","The opening questions return as a question about happiness."),(15,16,"Thematic continuity","Mujica's words prompt the closing question."),(16,17,"Thematic continuity","The question is judged eternally relevant.")]}}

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
