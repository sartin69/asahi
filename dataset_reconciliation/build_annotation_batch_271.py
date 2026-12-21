"""Assistant draft annotations for approved articles (batch 271); human review required."""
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
BATCH=271
CASES={
"15862744":{
"scope":"In scope","scope_r":"A reporter's memory of a Korean resident weeping over a colonial-era song and an interpreter's anger at Korea's division, tied to the 75th anniversary of the Korean War and separated families.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Central","rel_r":"Grief of division, colonial history and the unended war organize the column (P006-P016).","suit":"Strong","suit_r":"A scene-based anecdote builds to an emotional peak, a historical explanation, a moral question from the interpreter, and a closing past-to-present reflection.","unc":"The elderly man's personal loss is inferred by the writer as a question, not stated.","conf":"High",
"P":[("Opening / Framing",[],["Personal anecdote","Historical allusion"],"Reporting trip to Pyongyang in the early 2000s."),
("Opening / Framing",[],["Personal anecdote"],"Evening at a foreigners' karaoke lounge."),
("Narrative Development / Evidence",[],["Personal anecdote"],"An elderly man starts a conversation."),
("Narrative Development / Evidence",[],["Quotation"],"'Are you a reporter from Japan?'"),
("Narrative Development / Evidence",[M],["Personal anecdote"],"A first-generation Korean resident of Japan visiting for a wedding."),
("Narrative Development / Evidence",[O],["Quotation"],"He sings about a departing boat and a beloved."),
("Lived Reality of Violence / Suffering",[O,M],["Emotional appeal","Personal anecdote"],"Tears well; he falls silent mid-song."),
("Lived Reality of Violence / Suffering",[O],["Emotional appeal"],"The moment becomes too heavy for words."),
("Narrative Development / Evidence",[M,I],["Historical allusion"],"The song was born under Japanese colonial rule and speaks of separation."),
("Reflection / Interpretation",[O,M],["Moral questioning"],"Did he too have someone he could no longer meet?",{"unc":"Information-seeking empathy question; Moral questioning may not apply."}),
("Narrative Development / Evidence",[],["Personal anecdote","Emotional appeal"],"The interpreter speaks with low anger."),
("Reflection / Interpretation",[W,M,E,I],["Quotation","Moral questioning","Irony"],"'Japan lost the war. So why was it Korea that ended up divided?'"),
("Reflection / Interpretation",[E],["Personal anecdote"],"The writer has no response."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"75 years since the Korean War began; only an armistice."),
("Message / Present Relevance",[W,C,M],["Metaphor","Emotional appeal"],"Thoughts for those separated by history's arbitrary fault lines."),
("Message / Present Relevance",[W,M],["Metaphor"],"Three-quarters of a century under the weight of division; the war has not ended."),
]+B3,
"edges":[(1,2,"Thematic continuity","The trip leads to the lounge."),(2,3,"Thematic continuity","The encounter."),(3,4,"Thematic continuity","His question."),(4,5,"Thematic continuity","His background."),(5,6,"Thematic continuity","He sings."),(6,7,"Thematic continuity","He weeps."),(7,8,"Cause and consequence","His tears silence the listeners.",{"conf":"High"}),(6,9,"Thematic continuity","The song is explained."),(9,10,"Thematic continuity","The song's theme of separation prompts a question about the man."),
(8,11,"Thematic continuity","After the bar, the interpreter speaks."),(11,12,"Thematic continuity","Her question."),(12,13,"Cause and consequence","Her question leaves the writer speechless."),
(12,14,"Thematic continuity","Division is anchored in the war's anniversary."),(14,15,"Thematic continuity","Thoughts turn to separated people."),
(7,15,"Personal-to-collective transition","One man's grief extends to all who remain separated.",{"scale":"Individual → divided families","conf":"High"}),
(15,16,"Thematic continuity","The weight of division."),(14,16,"Past-to-present connection","The 1950 war is said not to have truly ended.",{"temporal":"Past-to-present"})]},
"15870514":{
"scope":"In scope","scope_r":"The column uses Admiral Leahy's condemnation of the atomic bombings and their civilian toll to criticize Trump's comparison of the Iran strike to Hiroshima and Nagasaki.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Central","rel_r":"The atomic bombings, their morality and current military force are the organizing subject (P002-P013).","suit":"Strong","suit_r":"A historical witness frames a contrast with a present remark, critique of governments, a legal argument and a closing moral question.","unc":"Characterization of the Iran strike as illegal is the writer's argument.","conf":"High",
"P":[("Opening / Framing",[W,M],["Historical allusion"],"Leahy as Roosevelt's chief of staff."),
("Narrative Development / Evidence",[W,C,M,E],["Quotation","Historical allusion"],"Leahy called the bomb a 'barbarous weapon' of no material help."),
("Reflection / Interpretation",[W,M],["Historical allusion"],"Many Americans believe it saved lives; Leahy disagreed."),
("Reflection / Interpretation",[W,M],["Quotation"],"Interpreting history is not simple; Japan was already defeated."),
("Other",[],[],"Transition to Trump's comment."),
("Narrative Development / Evidence",[W,M],["Quotation","Historical analogy"],"Trump compares the Iran bombing to Hiroshima and Nagasaki."),
("Reflection / Interpretation",[W,M,E],["Emotional appeal","Irony"],"Trump justifies heinous weapons; his crude 'law of might' takes the writer's breath away."),
("Narrative Development / Evidence",[I],["Quotation"],"Tokyo merely 'aware of' the remark."),
("Reflection / Interpretation",[I,E],["Irony"],"Tokyo's surreal consideration is ridiculous."),
("Narrative Development / Evidence",[W,I,E],[],"The attack violated international law; no imminent threat; no UN referral."),
("Message / Present Relevance",[E],[],"Rule of law is fundamental to peace."),
("Lived Reality of Violence / Suffering",[W,C,M,E],["Quotation","Historical allusion"],"Leahy on the civilian toll: 'an ethical standard common to the barbarians'."),
("Message / Present Relevance",[E],["Moral questioning"],"Who are the barbarians of our era?"),
]+B3,
"edges":[(1,2,"Thematic continuity","Leahy's memoir."),(2,3,"Contrast","Leahy's view contrasts with common American belief.",{"conf":"High"}),(3,4,"Thematic continuity","His reasoning."),
(6,7,"Thematic continuity","The remark is judged."),
(2,7,"Contrast","Leahy's condemnation contrasts with Trump's justification.",{"conf":"High"}),
(6,2,"Historical analogy","Trump explicitly likens the Iran strike to Hiroshima and Nagasaki.",{"temporal":"Past-to-present","dir":"present remark maps onto past event"}),
(7,8,"Thematic continuity","Tokyo's response."),(8,9,"Thematic continuity","Judged ridiculous."),(10,11,"Ethical generalisation","The violation grounds the principle that rule of law underpins peace.",{"conf":"High"}),
(2,12,"Thematic continuity","Leahy's condemnation returns with the civilian toll."),
(12,13,"Past-to-present connection","Leahy's 'barbarians' is turned on the present.",{"temporal":"Past-to-present","conf":"High"}),
(7,13,"Thematic continuity","The crude law of might is implicitly the target of the question.")]},
"15883988":{
"scope":"In scope","scope_r":"Profiles ICC President Tomoko Akane under Russian retaliation for war-crimes warrants (deportation of Ukrainian children) and her advocacy of rule of law; Sadako Ogata's 'human security' is invoked.","domain":"War and armed conflict","secondary":["Humanitarian crises"],"rel":"Substantial","rel_r":"War crimes and accountability frame the column, but its focus is a judge's conviction under pressure rather than the victims.","suit":"Strong","suit_r":"An urgent phone call frames context, retaliation, her convictions, biography, an analogy to Ogata, and a closing question.","unc":"Victims' suffering is summarized only in the warrant charge (P005).","conf":"Medium",
"P":[("Opening / Framing",[],["Quotation"],"'The southern route is dangerous.'"),
("Narrative Development / Evidence",[],[],"The call to Akane while in Japan."),
("Narrative Development / Evidence",[],[],"An alternative route via Alaska and the Arctic."),
("Narrative Development / Evidence",[I],[],"Russia had issued an arrest warrant for Akane."),
("Narrative Development / Evidence",[W,C,H,E],[],"ICC warrants against Putin for deporting Ukrainian children."),
("Reflection / Interpretation",[I],[],"Russia's move was retaliation."),
("Narrative Development / Evidence",[I],[],"Fear of a forced landing and detention."),
("Narrative Development / Evidence",[W,E],["Personal anecdote"],"The writer reads her book and is struck by her conviction."),
("Narrative Development / Evidence",[W,E],["Quotation"],"Judges have 'no choice' but evidence and law."),
("Narrative Development / Evidence",[E],[],"Warrants regardless of political backlash."),
("Narrative Development / Evidence",[],[],"Former prosecutor who dreamed of science."),
("Narrative Development / Evidence",[],["Quotation","Irony"],"'I've ended up in a field I'm terribly unsuited for.'"),
("Narrative Development / Evidence",[E],["Quotation"],"Trump's 'rule of power' makes her advocate 'rule of law'."),
("Reflection / Interpretation",[],["Historical allusion"],"Her mission recalls Sadako Ogata."),
("Narrative Development / Evidence",[H,E],["Historical allusion"],"Ogata championed 'human security' as UNHCR chief."),
("Reflection / Interpretation",[E],[],"Ogata never wavered."),
("Lived Reality of Violence / Suffering",[I],[],"Akane avoids going out in The Hague.",{"unc":"Personal constraint under threat rather than physical harm."}),
("Message / Present Relevance",[E],["Moral questioning"],"How can we respond to her hopes for peace?"),
]+B3,
"edges":[(1,2,"Thematic continuity","The call is explained."),(2,3,"Thematic continuity","The route."),(3,4,"Cause and consequence","The Russian warrant made the southern route dangerous.",{"conf":"High"}),(5,6,"Cause and consequence","The ICC warrants prompted retaliation.",{"conf":"High"}),(4,6,"Thematic continuity","Russia's warrant interpreted."),(6,7,"Thematic continuity","Fears of detention."),
(7,8,"Thematic continuity","Pressure introduces her convictions."),(8,9,"Thematic continuity","Her principles."),(9,10,"Thematic continuity","Warrants regardless of backlash."),(11,12,"Thematic continuity","Biography."),(12,13,"Contrast","Discomfort in public contrasts with her vocal advocacy."),
(13,14,"Thematic continuity","Her mission recalls Ogata."),(14,15,"Thematic continuity","Ogata's work."),(15,16,"Thematic continuity","Her character."),
(16,8,"Historical analogy","Ogata's unwavering principles are paralleled to Akane's convictions.",{"conf":"Low","dir":"later comparison maps onto earlier portrait"}),
(7,17,"Thematic continuity","Threats shape her life in The Hague."),(17,18,"Thematic continuity","Her situation prompts a question to readers."),
(10,18,"Personal-to-collective transition","Her commitment becomes a question for society.",{"scale":"Individual → readers"})]}}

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
