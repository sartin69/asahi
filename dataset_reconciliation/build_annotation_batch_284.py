"""Assistant draft annotations for approved articles (batch 284); human review required."""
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
BATCH=284
CASES={
"16358648":{
"scope":"In scope","scope_r":"An Olympic venue's history as a WWI mountain front where soldiers died from guns and avalanches, recalled through the writer's peace-education visit.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Substantial","rel_r":"The 'White War' and its dead are developed through multiple passages (P002-P011), sharing focus with the Olympics.","suit":"Strong","suit_r":"A present event frames a historical reveal, a personal memory with a guide's testimony, and a closing reinterpretation of the Games.","unc":"Casualties are summarized via the guide's account.","conf":"High",
"P":[("Opening / Framing",[],[],"Excitement over Japan's medal count."),
("Opening / Framing",[W,M],["Historical allusion","Irony"],"Cortina was a WWI front 110 years ago."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Italy vs Austria-Hungary; bombs to control peaks."),
("Narrative Development / Evidence",[M,E],["Personal anecdote"],"The writer's high-school peace-education visit."),
("Narrative Development / Evidence",[W],["Personal anecdote"],"A guide who served as a mountain trooper."),
("Narrative Development / Evidence",[W,M],[],"Trenches, tunnels, gun platforms."),
("Lived Reality of Violence / Suffering",[W,M],["Metaphor","Emotional appeal","Personal anecdote"],"Terrain and weather as enemies; 'scars of war' make the writer weak-kneed."),
("Narrative Development / Evidence",[W,M],["Historical allusion","Metaphor"],"The 'forgotten front line'."),
("Lived Reality of Violence / Suffering",[W,C,M],[],"Many soldiers killed by guns and avalanches."),
("Narrative Development / Evidence",[W,M],[],"Open-air War Museum visited by hikers and skiers."),
("Message / Present Relevance",[W,M,E],["Historical allusion"],"The Games can remind people of the 'White War'."),
("Reflection / Interpretation",[],["Irony"],"Athletes of different nations share a goal."),
("Message / Present Relevance",[M],[],"Knowing history changes the scenery."),
]+B3,
"edges":[(1,2,"Contrast","Olympic excitement vs forgotten war history.",{"conf":"High"}),(2,3,"Thematic continuity","Detail."),(3,4,"Thematic continuity","The writer's visit."),(4,5,"Thematic continuity","Guide."),(5,6,"Thematic continuity","Sites."),(6,7,"Thematic continuity","Harsh conditions."),(7,8,"Thematic continuity","Forgotten front."),(8,9,"Thematic continuity","Deaths."),
(9,10,"Past-to-present connection","The war is preserved as a museum.",{"temporal":"Past-to-present"}),(10,11,"Thematic continuity","Olympics as reminder."),(9,11,"Past-to-present connection","The dead are recalled through the present Games.",{"temporal":"Past-to-present"}),(3,12,"Contrast","Nations once fighting now compete peacefully.",{"conf":"Low"}),(11,13,"Thematic continuity","Changed scenery.")]},
"16367181":{
"scope":"In scope","scope_r":"A Palestinian NGO leader's life under occupation, the intifada, unrealized freedom after Oslo, and rising domestic violence against women.","domain":"War and armed conflict","secondary":["Social tragedies","Humanitarian crises"],"rel":"Central","rel_r":"Occupation and its layered harms to women organize the column (P001-P017).","suit":"Strong","suit_r":"An opening question frames a profile through historical stages, a turn to gendered violence, an interpretive generalization and a personal close.","unc":"Domestic violence is reported via the interviewee.","conf":"High",
"P":[("Opening / Framing",[W,I],["Moral questioning"],"What does it mean to be a Palestinian woman under occupation?"),
("Narrative Development / Evidence",[],["Personal anecdote"],"Interview with Abeer Zayyad in Japan."),
("Narrative Development / Evidence",[E],[],"Her NGO empowers women."),
("Lived Reality of Violence / Suffering",[W,I],[],"Daily pressures of occupation in contested space."),
("Narrative Development / Evidence",[W],[],"Her path tracks the Palestinian struggle."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"The First Intifada in 1987."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Youths throw stones against overwhelming military power."),
("Narrative Development / Evidence",[],["Quotation","Personal anecdote"],"'I want to be independent, too.'"),
("Narrative Development / Evidence",[],["Personal anecdote"],"First in family at university."),
("Narrative Development / Evidence",[],["Personal anecdote"],"First licensed female guide."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Hope around the Oslo Accords."),
("Reflection / Interpretation",[O],["Irony"],"No greater freedom for women."),
("Lived Reality of Violence / Suffering",[W,O],[],"Returning men; women less free."),
("Lived Reality of Violence / Suffering",[O,C],[],"Patriarchal norms and joblessness drive domestic violence."),
("Narrative Development / Evidence",[E],["Personal anecdote"],"Founding the NGO for her daughters' futures."),
("Reflection / Interpretation",[W,I,O,E],["Metaphor"],"Under occupation, frustration is redirected at the more powerless."),
("Reflection / Interpretation",[W,M,O],["Metaphor","Emotional appeal"],"Generational hardship as a single painful current."),
("Message / Present Relevance",[],["Personal anecdote","Emotional appeal"],"Her hand was warm."),
]+B3,
"edges":[(1,2,"Thematic continuity","Interview."),(2,3,"Thematic continuity","NGO."),(3,4,"Thematic continuity","Context."),(4,5,"Thematic continuity","Arc."),(5,6,"Thematic continuity","Intifada."),(6,7,"Thematic continuity","Stones."),(7,8,"Cause and consequence","Seeing women resist sparked her resolve.",{"conf":"High"}),(8,9,"Thematic continuity","Education."),(9,10,"Thematic continuity","Career."),
(11,12,"Contrast","Hope for peace vs no freedom for women.",{"conf":"High"}),(12,13,"Thematic continuity","Men return."),(13,14,"Cause and consequence","Frustration and norms increased violence."),(14,15,"Thematic continuity","Response."),
(14,16,"Ethical generalisation","Domestic violence is generalized as frustration redirected under occupation."),(16,17,"Personal-to-collective transition","Her story becomes generational current.",{"scale":"Individual → generations of women"}),(1,17,"Thematic continuity","The question is answered."),(17,18,"Thematic continuity","Parting.")]},
"16372269":{
"scope":"In scope","scope_r":"A 1944 newspaper article criticizing bamboo-spear civilian mobilization led to its author's punitive conscription and that of 250 others; the column reflects on wartime folly and journalistic courage.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Substantial","rel_r":"Civilian mobilization and punitive conscription are developed (P004-P010) within a reflection on journalism.","suit":"Strong","suit_r":"A headline frames historical narrative, retaliation, irony of inter-service strife, and a closing self-questioning.","unc":"The fate of the 250 others is reported as 'some accounts suggest'.","conf":"High",
"P":[("Opening / Framing",[W],["Quotation","Historical allusion"],"'Victory or annihilation / Takeyari won't be enough.'"),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Mainichi front page, Feb. 23, 1944."),
("Narrative Development / Evidence",[W],["Quotation"],"'We cannot fight them with bamboo spears.'"),
("Narrative Development / Evidence",[W,C,I],["Historical allusion"],"Army clings to a decisive homeland battle; civilians mobilized."),
("Lived Reality of Violence / Suffering",[W,C,I],["Irony"],"Many armed only with bamboo poles."),
("Narrative Development / Evidence",[W],[],"The article urged naval and air power."),
("Narrative Development / Evidence",[I],["Quotation"],"Tojo: 'Shut down the Mainichi.'"),
("Lived Reality of Violence / Suffering",[W,I],[],"Reporter punitively drafted despite exemption."),
("Lived Reality of Violence / Suffering",[W,I,C],["Moral questioning","Irony"],"250 others drafted to fake fairness."),
("Lived Reality of Violence / Suffering",[W,C],[],"Discharged; others possibly sent to the front.",{"unc":"Others' fate is uncertain in the source."}),
("Narrative Development / Evidence",[W,I],["Irony"],"The navy welcomed and shielded him."),
("Narrative Development / Evidence",[W,I],["Quotation"],"'A history of conflict with the Imperial Army.'"),
("Reflection / Interpretation",[W,I],["Emotional appeal","Irony"],"Military leadership in strife as the nation hurtled to ruin."),
("Message / Present Relevance",[M,E],["Moral questioning","Personal anecdote"],"What would I have written in that era?"),
("Message / Present Relevance",[],[],"The questions refuse to fade."),
]+B3,
"edges":[(1,2,"Thematic continuity","Source."),(2,3,"Thematic continuity","Warning."),(3,4,"Thematic continuity","Context."),(4,5,"Thematic continuity","Bamboo spears."),(5,6,"Contrast","Policy vs article's call."),(6,7,"Cause and consequence","The article enraged Tojo.",{"conf":"High"}),(7,8,"Cause and consequence","Retaliatory conscription."),(8,9,"Thematic continuity","Cover-up draft."),(9,10,"Thematic continuity","Outcomes."),
(8,11,"Contrast","Army punishes; navy shields."),(11,12,"Thematic continuity","Officer's remark."),(12,13,"Ethical generalisation","Strife exemplifies folly."),(5,13,"Thematic continuity","Folly."),
(2,14,"Past-to-present connection","The 1944 article prompts present self-questioning.",{"temporal":"Past-to-present","conf":"High"}),(14,15,"Thematic continuity","Persisting.")]}}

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
