"""Assistant draft annotations for approved articles (batch 277); human review required."""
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
BATCH=277
CASES={
"16061366":{
"scope":"Unclear","scope_r":"A column on the census and statistical integrity, framed by Yoshida's postwar famine-relief appeal and quip that bad statistics led to a foolish war.","domain":"Other relevant subject","secondary":["Historical suffering"],"rel":"Incidental","rel_r":"The postwar food crisis and war are anecdotal framing (P002-P003, P013); the argument concerns statistics and policy.","suit":"Strong","suit_r":"An anecdote frames historical legal context, the present census, policy questions and a closing contemporary parallel.","unc":"Scope depends on whether the brief famine and war references meet the threshold.","conf":"Medium",
"P":[("Opening / Framing",[],["Historical allusion"],"Anecdote about Yoshida and statistics."),
("Narrative Development / Evidence",[H,W,M],["Historical allusion"],"Postwar food crisis; millions could starve without aid."),
("Narrative Development / Evidence",[W,I],["Quotation","Irony"],"'If statistics had been accurate, we would never have fought such a foolish war.'"),
("Reflection / Interpretation",[],["Personal anecdote"],"The writer admires the humor and candor."),
("Narrative Development / Evidence",[],["Historical allusion"],"Yoshida promulgated the Statistics Law."),
("Narrative Development / Evidence",[],[],"The 22nd census date."),
("Narrative Development / Evidence",[],[],"Purpose and date selection."),
("Reflection / Interpretation",[I],[],"Government responsibility to use the results."),
("Message / Present Relevance",[],["Moral questioning"],"Demographics and regional revitalization."),
("Message / Present Relevance",[],["Metaphor"],"Who will grow rice? Statistics and policy as two wheels."),
("Message / Present Relevance",[I],["Metaphor"],"Distorted statistics make the nation's backbone crumble."),
("Narrative Development / Evidence",[I],["Quotation"],"Trump fires the statistics chief."),
("Message / Present Relevance",[W,I,M],["Historical analogy","Irony"],"He seems unaware of Japan's dangerous path when statistics distorted policy."),
]+B3,
"edges":[(1,2,"Thematic continuity","Anecdote context."),(2,3,"Thematic continuity","Yoshida's retort."),(3,4,"Thematic continuity","Writer's admiration."),(4,5,"Thematic continuity","Statistics Law."),(5,6,"Past-to-present connection","The postwar law underpins today's census.",{"temporal":"Past-to-present"}),(6,7,"Thematic continuity","Purpose."),(7,8,"Thematic continuity","Responsibility."),(8,9,"Thematic continuity","Policy challenges."),(9,10,"Thematic continuity","Rice."),(10,11,"Thematic continuity","Distortion risk."),
(11,12,"Thematic continuity","U.S. example."),(3,13,"Historical analogy","Japan's wartime statistical failure is mapped onto Trump's dismissal of data.",{"temporal":"Past-to-present","conf":"High"}),(12,13,"Thematic continuity","Interpretation."),
(3,11,"Ethical generalisation","Yoshida's quip grounds the principle that distorted statistics undermine the nation.")]},
"16085951":{
"scope":"In scope","scope_r":"The evacuation of the Palace Museum treasures across 10,000 km is told as part of Japan's invasion of China, linked to Kojima's verdict and Ishiba's 80th-anniversary reflections.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Secondary","rel_r":"The invasion of China structures the narrative (P006-P011) but human suffering is not described; the focus is cultural heritage.","suit":"Strong","suit_r":"A historian frames a chronological narrative, an interpretive synthesis, a quoted verdict and a present coincidence with an echoing image.","unc":"The 1922 date for the Xinhai Revolution in P003 appears inconsistent with the 1911-12 revolution; text preserved as source.","conf":"Medium",
"P":[("Opening / Framing",[W,M],["Historical allusion"],"Kojima's life work on Japan's wars with China."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"His book focuses on the Palace Museum."),
("Narrative Development / Evidence",[],["Historical allusion"],"The Forbidden City renamed.",{"unc":"Source text dates the revolution's effect to 1922."}),
("Narrative Development / Evidence",[],["Historical allusion"],"Puyi spat out a bite of apple when forced to leave."),
("Narrative Development / Evidence",[],["Historical allusion"],"Palace Museum founded 1925."),
("Narrative Development / Evidence",[W,M],["Quotation","Historical allusion"],"The Manchurian Incident triggered evacuation; assets irreplaceable."),
("Narrative Development / Evidence",[W,M],["Historical allusion","Metaphor"],"Treasures' 'flight' across China after 1937."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Back to Nanjing, then to Taiwan amid civil war."),
("Reflection / Interpretation",[W,M,I],[],"Their journey is part of the history of Japan's invasion."),
("Reflection / Interpretation",[M],["Metaphor"],"History woven with intricate threads."),
("Reflection / Interpretation",[W,M,E],["Quotation"],"Kojima: 'the starting point of Japan's perverted path'."),
("Narrative Development / Evidence",[W,M],["Irony"],"The museum's centenary coincides with Ishiba's 80th-anniversary reflections."),
("Message / Present Relevance",[M,E],["Metaphor","Irony"],"Thinking of what Ishiba could not say, the writer bites an apple."),
]+B3,
"edges":[(1,2,"Thematic continuity","Focus."),(2,3,"Thematic continuity","Palace history."),(3,4,"Thematic continuity","Puyi."),(4,5,"Thematic continuity","Museum founded."),
(6,7,"Cause and consequence","War drove the treasures' flight.",{"conf":"High"}),(5,6,"Thematic continuity","Evacuation."),(7,8,"Thematic continuity","Later moves."),(8,9,"Thematic continuity","Interpretation."),(9,10,"Thematic continuity","Generalization."),(9,11,"Thematic continuity","Kojima's verdict."),
(11,12,"Past-to-present connection","The war's verdict meets Ishiba's 80th-anniversary statement.",{"temporal":"Past-to-present"}),(12,13,"Thematic continuity","Reflection."),
(4,13,"Historical analogy","Puyi's bitten apple is echoed by the writer's apple as an image of what cannot be said.",{"conf":"Low","unc":"Symbolic echo, not an explicit comparison."})]},
"16089051":{
"scope":"In scope","scope_r":"A Gazan's posts about bombing, displacement and deprivation, translated into a Japanese book, and the cycle of truce and despair.","domain":"War and armed conflict","secondary":["Humanitarian crises"],"rel":"Central","rel_r":"Omar's lived experience of war and displacement organizes the column (P001-P013).","suit":"Strong","suit_r":"A personal profile, a translator's connection, quoted testimony and a closing present-day prayer.","unc":"Testimony is quoted through translation.","conf":"High",
"P":[("Opening / Framing",[W],["Personal anecdote"],"Omar, 29, ran a store until the war."),
("Lived Reality of Violence / Suffering",[W,C,H],["Personal anecdote"],"Home and store destroyed; repeated evacuation."),
("Narrative Development / Evidence",[H,E],["Quotation"],"Translator Saisho's volunteer work."),
("Narrative Development / Evidence",[C],["Quotation","Emotional appeal"],"'I don't want my words and poems to be forgotten.'"),
("Lived Reality of Violence / Suffering",[W,C,H],["Emotional appeal"],"Constant proximity to death forced him to keep fleeing."),
("Narrative Development / Evidence",[],["Personal anecdote"],"She had been translating his earlier posts."),
("Narrative Development / Evidence",[],["Personal anecdote","Quotation"],"Book proposal; 'Obachan'."),
("Narrative Development / Evidence",[],[],"The book is published."),
("Reflection / Interpretation",[W,C],["Emotional appeal"],"It shows Gaza's harrowing reality."),
("Lived Reality of Violence / Suffering",[W,C],["Quotation"],"'The bombing did not let up even for one minute.'"),
("Lived Reality of Violence / Suffering",[H,C],["Quotation"],"Women crop hair fearing parasites."),
("Narrative Development / Evidence",[W],["Quotation","Irony"],"Gratitude at the cease-fire; truce shattered."),
("Message / Present Relevance",[W,C,E],["Emotional appeal"],"Prayer the truce holds; enough relief followed by despair."),
]+B3,
"edges":[(1,2,"Thematic continuity","War destroyed his life."),(2,3,"Thematic continuity","His posts reach a translator."),(3,4,"Thematic continuity","His post."),(4,5,"Thematic continuity","Her reaction."),(5,6,"Thematic continuity","Realization."),(6,7,"Thematic continuity","Book proposal."),(7,8,"Cause and consequence","Collaboration yields the book."),(8,9,"Thematic continuity","Its content."),(9,10,"Thematic continuity","Testimony."),(10,11,"Thematic continuity","Testimony."),
(12,13,"Past-to-present connection","The broken truce shapes the present prayer.",{"temporal":"Past-to-present"}),(11,12,"Thematic continuity","Cease-fire."),
(2,13,"Personal-to-collective transition","Omar's experience extends to 'we' who have had enough.",{"scale":"Individual → shared readers","conf":"Low"})]}}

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
