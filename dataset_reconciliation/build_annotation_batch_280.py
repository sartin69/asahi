"""Assistant draft annotations for approved articles (batch 280); human review required."""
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
BATCH=280
CASES={
"16201854":{
"scope":"In scope","scope_r":"A seasonal essay that turns to the hardship of snow-country life and bear attacks on residents (a man attacked, a woman's face clawed).","domain":"Natural disasters","secondary":["Social tragedies"],"rel":"Secondary","rel_r":"Harsh winter labor and bear attacks are meaningful (P007-P010) within a predominantly seasonal, poetic essay.","suit":"Strong","suit_r":"A personal morning frames a poem, national weather, hardship, bear attacks and a return to the poem as a closing wish.","unc":"Bear attacks are classed as Other suffering (wildlife attacks), not natural disaster per se.","conf":"Medium",
"P":[("Opening / Framing",[],["Personal anecdote"],"Stepping out in a down coat."),
("Opening / Framing",[],["Personal anecdote","Metaphor"],"Fluffier sparrows; winter has come."),
("Narrative Development / Evidence",[],["Quotation","Metaphor"],"Mado's poem: the bunny's message of snow."),
("Reflection / Interpretation",[],["Metaphor"],"Imagining the little rabbit."),
("Narrative Development / Evidence",[],[],"Cold air mass; first snow."),
("Narrative Development / Evidence",[N],[],"Nearly a meter of snow in Sukayu."),
("Lived Reality of Violence / Suffering",[N,O],["Emotional appeal"],"Unending hardship of snow clearing under lead-gray skies."),
("Reflection / Interpretation",[N],[],"Exacting conditions of harsh nature."),
("Narrative Development / Evidence",[O],[],"Bears still wander when they should hibernate."),
("Lived Reality of Violence / Suffering",[O,C],["Emotional appeal"],"A man attacked while clearing snow; a woman's face clawed."),
("Narrative Development / Evidence",[],["Quotation","Metaphor"],"Poem: the little bear asks to sleep until next year."),
("Message / Present Relevance",[O],["Emotional appeal","Metaphor"],"Everyone's wish: bears, sleep as you should."),
]+B3,
"edges":[(1,2,"Thematic continuity","Winter arrives."),(2,3,"Thematic continuity","Poem."),(3,4,"Thematic continuity","Imagining."),(2,5,"Thematic continuity","National cold."),(5,6,"Thematic continuity","Snow depth."),(6,7,"Thematic continuity","Hardship."),(7,8,"Ethical generalisation","Labor generalized as life with harsh nature.",{"conf":"Low"}),(8,9,"Thematic continuity","Another challenge."),(9,10,"Thematic continuity","Attacks."),(3,11,"Thematic continuity","Poem continues."),(10,12,"Thematic continuity","The attacks shape the wish."),(11,12,"Thematic continuity","Poem's wish echoed.")]},
"16207397":{
"scope":"In scope","scope_r":"Anonymous, fluid crime networks that recruit desperate people online for violent robberies, set against a TV drama's portrayal.","domain":"Social tragedies","secondary":[],"rel":"Secondary","rel_r":"Violent robberies and exploited 'executors' are meaningful (P006, P010-P012), but the column focuses on policing and organizational change.","suit":"Strong","suit_r":"A fictional scene frames a historical nod, a drama plot, a real-world parallel, analysis and a closing generalization.","unc":"Victims of robberies are not described.","conf":"Medium",
"P":[("Opening / Framing",[],["Quotation","Historical allusion"],"Chief Kakuta's rallying cry."),
("Narrative Development / Evidence",[],[],"The character steps into the spotlight."),
("Narrative Development / Evidence",[I],["Historical allusion"],"Showa-era crackdowns on yakuza bosses."),
("Narrative Development / Evidence",[O],[],"A new task force against tokuryu groups."),
("Narrative Development / Evidence",[O,I],[],"Amorphous rings recruiting strangers online."),
("Narrative Development / Evidence",[O,C],[],"Four home invasions; a coordinator arrested."),
("Narrative Development / Evidence",[],[],"The mastermind remains unmasked."),
("Other",[],[],"Transition: back to the real world."),
("Narrative Development / Evidence",[O,I],["Historical analogy"],"First arrests of alleged 'instructors'."),
("Narrative Development / Evidence",[O,C],[],"Four men in their 20s; 18 similar incidents."),
("Reflection / Interpretation",[O],["Metaphor"],"Anonymity; executors as disposable pawns."),
("Lived Reality of Violence / Suffering",[O,C],["Emotional appeal"],"Desperate executors pushed into corners; violence intensifies."),
("Reflection / Interpretation",[O],[],"Covert operations proliferate online."),
("Narrative Development / Evidence",[I],[],"Police overhaul organization."),
("Narrative Development / Evidence",[],["Metaphor"],"Drama heroes wear out shoe leather plus cyber investigation."),
("Message / Present Relevance",[],[],"Technology transforms crimes and investigations."),
]+B3,
"edges":[(1,2,"Thematic continuity","Character."),(1,3,"Thematic continuity","Historical nod."),(3,4,"Contrast","Showa hierarchies vs Reiwa fluid groups."),(4,5,"Thematic continuity","Task force."),(5,6,"Thematic continuity","Episode."),(6,7,"Contrast","Breakthrough falls short."),
(6,9,"Historical analogy","Fictional arrests parallel real arrests.",{"conf":"Low","unc":"Fiction-to-reality parallel rather than historical analogy."}),(9,10,"Thematic continuity","Detail."),(10,11,"Thematic continuity","Defining features."),(11,12,"Cause and consequence","Disposable treatment of desperate executors intensifies violence.",{"conf":"High"}),(12,13,"Thematic continuity","Proliferation."),(13,14,"Cause and consequence","New crime forms prompt police overhaul."),(14,15,"Thematic continuity","Drama methods."),(15,16,"Ethical generalisation","Fiction and reality generalized.")]},
"16229204":{
"scope":"Out of scope","scope_r":"A column on a procedural lapse in the Basic Plan for Gender Equality and the surname debate, framed by Forster's 'two cheers for democracy'; no suffering or harm is described.","domain":"Other relevant subject","secondary":[],"rel":"Incidental","rel_r":"No passage presents pain, violence or loss; the concern is democratic process.","suit":"Strong","suit_r":"A literary quotation frames a present controversy, analysis of its cause, a principle and a return to Forster.","unc":"Retained in the corpus; out-of-scope is a draft flag.","conf":"High",
"P":[("Opening / Framing",[],["Quotation","Historical allusion"],"'Two cheers for democracy.'"),
("Narrative Development / Evidence",[],["Historical allusion"],"Forster introduced."),
("Narrative Development / Evidence",[],["Quotation"],"Variety and criticism."),
("Narrative Development / Evidence",[],[],"Onodera on democracy's limits."),
("Narrative Development / Evidence",[],["Quotation"],"'Two cheers are quite enough.'"),
("Reflection / Interpretation",[I],["Metaphor","Irony"],"Policymaking disruption threatens 'zero-cheer' democracy."),
("Narrative Development / Evidence",[I],[],"Wording inserted without council discussion."),
("Narrative Development / Evidence",[I],[],"Aligned with opposition to separate surnames."),
("Narrative Development / Evidence",[],[],"Expanding maiden names as common names."),
("Narrative Development / Evidence",[],[],"No reference to separate-surname system."),
("Narrative Development / Evidence",[],[],"LDP-Ishin agreement."),
("Narrative Development / Evidence",[],[],"Legal recognition with one legal surname."),
("Reflection / Interpretation",[I],[],"Suspected 'sontaku'."),
("Narrative Development / Evidence",[I],[],"Objections postpone submission."),
("Message / Present Relevance",[E],["Emotional appeal"],"Diversity and debate are fundamental; anxiety as the foundation shakes."),
("Reflection / Interpretation",[],[],"Forster portrays people sliding into conflict."),
("Message / Present Relevance",[],[],"Two cheers reflect the gap between ideals and reality."),
]+B3,
"edges":[(1,2,"Thematic continuity","Author."),(1,3,"Thematic continuity","Reasoning."),(3,4,"Thematic continuity","Interpretation."),(4,5,"Thematic continuity","Caution."),(5,6,"Contrast","Two cheers vs zero."),(6,7,"Thematic continuity","Case."),(7,8,"Thematic continuity","Alignment."),(8,9,"Thematic continuity","Initiative."),(9,10,"Thematic continuity","Omission."),(10,11,"Thematic continuity","Agreement."),(11,12,"Thematic continuity","Law."),(7,13,"Cause and consequence","Sontaku suspected as the cause.",{"conf":"Low"}),(7,14,"Cause and consequence","Insertion led to objections and postponement."),(3,15,"Ethical generalisation","Forster's reasons ground the principle."),(14,15,"Thematic continuity","Anxiety."),(16,17,"Thematic continuity","Interpretation."),(1,17,"Thematic continuity","Two cheers returns.")]}}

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
