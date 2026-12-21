"""Assistant draft annotations for approved articles (batch 287); human review required."""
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
BATCH=287
CASES={
"16430033":{
"scope":"In scope","scope_r":"Trump's demand that allies police Hormuz after attacking Iran is set against U.S. imperial history and the failed Afghanistan and Iraq wars.","domain":"War and armed conflict","secondary":[],"rel":"Substantial","rel_r":"War and imperial use of force are the main subject (P002-P013), though human harm is not described.","suit":"Strong","suit_r":"Two phrases frame a past-present comparison, a critique, a historian's argument and a closing ironic lesson.","unc":"Casualties are not mentioned; relevance rests on war itself.","conf":"Medium",
"P":[("Opening / Framing",[W],["Quotation","Metaphor"],"'Show the flag' and 'boots on the ground'."),
("Narrative Development / Evidence",[W],["Historical allusion"],"U.S. pressure on Japan during the war on terror and Iraq."),
("Reflection / Interpretation",[],["Historical analogy"],"Then behind the scenes; now on social media."),
("Narrative Development / Evidence",[W],[],"Trump urges navies to Hormuz."),
("Narrative Development / Evidence",[W,I,E],["Irony"],"After attacks condemned as illegal, Trump laments costs."),
("Reflection / Interpretation",[E],[],"Brazen geopolitical selfishness."),
("Reflection / Interpretation",[W],[],"The assault obviously jeopardized shipping."),
("Reflection / Interpretation",[W,E],["Quotation","Metaphor","Irony"],"Those who set the world on fire complain about smoke."),
("Reflection / Interpretation",[W,I],["Metaphor","Moral questioning"],"What design does he have for Iran next?"),
("Narrative Development / Evidence",[I],["Historical allusion"],"Immerwahr: U.S. imperial behavior."),
("Narrative Development / Evidence",[W],["Quotation","Irony"],"'War is God's way of teaching Americans geography.'"),
("Narrative Development / Evidence",[W,M],["Historical allusion","Irony"],"Wars in Afghanistan without a postwar vision."),
("Reflection / Interpretation",[W],["Irony"],"Those wars eroded American power."),
("Message / Present Relevance",[M,E],["Irony"],"History should have been part of the lesson."),
]+B3,
"edges":[(1,2,"Thematic continuity","Origin of phrases."),(2,3,"Historical analogy","Iraq-era pressure compared with present pressure.",{"temporal":"Past-to-present","conf":"High"}),(3,4,"Thematic continuity","Demand."),(4,5,"Thematic continuity","Context."),(5,6,"Thematic continuity","Judgment."),(6,7,"Thematic continuity","Obvious consequence."),(5,7,"Cause and consequence","Attacks endanger shipping.",{"conf":"High"}),(7,8,"Thematic continuity","Sanchez."),(8,9,"Thematic continuity","Next."),(9,10,"Thematic continuity","Imperial history."),(10,11,"Thematic continuity","Joke."),(11,12,"Thematic continuity","Afghanistan."),(12,13,"Cause and consequence","The wars eroded power."),(13,14,"Ethical generalisation","Lesson."),(2,12,"Thematic continuity","Earlier wars revisited.")]},
"16437963":{
"scope":"Out of scope","scope_r":"A commentary on the Takaichi-Trump summit and diplomatic fawning, framed by Perry's Black Ships; the war against Iran is context and no suffering is described.","domain":"Other relevant subject","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"The war is referenced (P007, P015) only as diplomatic context.","suit":"Strong","suit_r":"A historical dilemma frames anticipation, relief, skepticism, a literary definition and a closing worry.","unc":"Retained in the corpus; out-of-scope is a draft flag.","conf":"High",
"P":[("Opening / Framing",[],[],"The U.S. demands something like breaking national law."),
("Reflection / Interpretation",[],["Metaphor"],"Giving in or refusing both risky."),
("Other",[],[],"'What to do?' (rhetorical transition)"),
("Narrative Development / Evidence",[],["Historical allusion","Historical analogy"],"The shogunate's 1853 dilemma with Perry."),
("Narrative Development / Evidence",[],["Personal anecdote"],"Awaiting live summit footage."),
("Narrative Development / Evidence",[],["Personal anecdote"],"Relief at the first 30 minutes."),
("Narrative Development / Evidence",[W],[],"Worry about demands to send vessels to Hormuz."),
("Narrative Development / Evidence",[W],["Quotation","Irony"],"Trump praises Japan 'unlike NATO'."),
("Reflection / Interpretation",[],["Irony"],"An 11-trillion-yen 'gift' may have done the trick."),
("Reflection / Interpretation",[],["Metaphor"],"Black one day, white the next."),
("Reflection / Interpretation",[],[],"Too early to assume Japan is off the hook."),
("Narrative Development / Evidence",[],["Quotation","Historical allusion","Irony"],"Bierce: diplomacy as patriotic lying."),
("Reflection / Interpretation",[],["Quotation","Irony"],"'Only Donald can bring peace.'"),
("Reflection / Interpretation",[],["Irony"],"No comment on appropriateness."),
("Narrative Development / Evidence",[W],[],"Takaichi says nothing negative about the war on Iran."),
("Message / Present Relevance",[E],["Moral questioning","Emotional appeal"],"Is Japan being pitied as fawning?"),
]+B3,
"edges":[(1,2,"Thematic continuity","Dilemma."),(2,4,"Historical analogy","Present dilemma mapped to 1853.",{"temporal":"Past-to-present","conf":"High"}),(4,5,"Thematic continuity","Thinking while waiting."),(5,6,"Thematic continuity","Relief."),(7,6,"Cause and consequence","Prior worry explains relief.",{"dir":"later explanation"}),(7,8,"Contrast","Feared pressure vs praise.",{"conf":"High"}),(8,9,"Thematic continuity","Explanation."),(9,10,"Contrast","Praise is unreliable."),(10,11,"Thematic continuity","Caution."),(12,13,"Thematic continuity","Lying applied."),(13,14,"Thematic continuity","Restraint."),(13,16,"Thematic continuity","Flattery leads to worry about pity."),(15,16,"Thematic continuity","Silence on war.")]},
"16445018":{
"scope":"In scope","scope_r":"Fumiko Kaneko's poverty, abuse, death sentence for high treason and suicide in prison, and state suppression of dissent, are linked to whether today's vulnerable still suffer.","domain":"Historical suffering","secondary":["Social tragedies"],"rel":"Central","rel_r":"Her suffering, state repression and present-day vulnerability organize the column (P001-P015).","suit":"Strong","suit_r":"A centenary frames a life of suffering, her words, a judge's sympathy, a historical generalization and closing past-to-present questions.","unc":"Her suicide is reported briefly; no further detail is inferred.","conf":"High",
"P":[("Opening / Framing",[I,M],["Historical allusion"],"Kaneko sentenced to death for high treason 100 years ago."),
("Narrative Development / Evidence",[I],[],"Definition of 'taigyaku-zai'."),
("Lived Reality of Violence / Suffering",[I,O,M],["Irony"],"Commuted sentence; refused to recant; took her own life."),
("Narrative Development / Evidence",[O],["Quotation"],"Her autobiographical writings."),
("Lived Reality of Violence / Suffering",[O],["Emotional appeal","Metaphor"],"Crushing poverty and abuse; misery never left her."),
("Narrative Development / Evidence",[E],["Quotation"],"'Human beings must be equal.'"),
("Reflection / Interpretation",[O,I,E],["Irony"],"The poor denied study; the powerful unaccountable."),
("Reflection / Interpretation",[O,E],["Quotation"],"'Impossible to transform this society.'"),
("Narrative Development / Evidence",[E],[],"The pretrial judge sympathized."),
("Reflection / Interpretation",[O],["Quotation"],"'This is what it means to lose the will to live.'"),
("Reflection / Interpretation",[O,E],["Quotation"],"'Only natural to want to curse the world.'"),
("Reflection / Interpretation",[I,M],["Historical allusion"],"The state swept individual lives aside; dissent suppressed."),
("Narrative Development / Evidence",[W,M,E],["Historical allusion"],"Postwar fresh start."),
("Message / Present Relevance",[W,O,M,E],["Moral questioning"],"Has society changed? Have we seen the last of such agony?"),
("Message / Present Relevance",[E],["Emotional appeal","Metaphor"],"Why her words still pierce the heart."),
]+B3,
"edges":[(1,2,"Thematic continuity","Definition."),(1,3,"Thematic continuity","Fate."),(3,4,"Thematic continuity","Writings."),(4,5,"Thematic continuity","Upbringing."),(5,6,"Contrast","Misery vs belief in equality."),(6,7,"Contrast","Ideal vs reality.",{"conf":"High"}),(7,8,"Cause and consequence","Inequality leads to her despairing conclusion."),(8,9,"Thematic continuity","Judge."),(9,10,"Thematic continuity","Quote."),(10,11,"Thematic continuity","Quote."),(5,10,"Cause and consequence","Her suffering explains loss of will to live.",{"conf":"Low"}),
(3,12,"Personal-to-collective transition","Her case generalized to state suppression of dissent.",{"scale":"Individual → society"}),(12,13,"Contrast","Prewar suppression vs postwar fresh start."),(13,14,"Past-to-present connection","Questions whether society has changed.",{"temporal":"Past-to-present","conf":"High"}),(5,14,"Thematic continuity","Her agony returns."),(14,15,"Thematic continuity","Closing.")]}}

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
