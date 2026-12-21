"""Assistant draft annotations for approved articles (batch 285); human review required."""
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
BATCH=285
CASES={
"16375884":{
"scope":"In scope","scope_r":"Kurkov's novel about a beekeeper in Ukraine's 'gray zone' is linked to four years of full-scale war, attacks on energy infrastructure, cut-off villages and the suffering of Ukrainians.","domain":"War and armed conflict","secondary":["Humanitarian crises"],"rel":"Central","rel_r":"Wartime deprivation in Ukraine organizes the column (P002-P012).","suit":"Strong","suit_r":"A literary scene frames the novel, an explicit fiction-to-present mapping, current hardship, responsibility and a closing toast.","unc":"Present hardship is summarized via a news report.","conf":"High",
"P":[("Opening / Framing",[],["Metaphor"],"Spring arrives; the beekeeper decides."),
("Narrative Development / Evidence",[W],[],"A journey away from gunfire."),
("Narrative Development / Evidence",[W],[],"'Grey Bees' set in war-torn eastern Ukraine."),
("Lived Reality of Violence / Suffering",[W,C,H],["Metaphor"],"Gray zone; shells overhead; no electricity, no store."),
("Narrative Development / Evidence",[W,M],["Quotation","Historical allusion"],"Published 2018; author: the war made it more relevant."),
("Lived Reality of Violence / Suffering",[W,C,H],["Emotional appeal"],"Kyiv residents without heat in subzero cold."),
("Lived Reality of Violence / Suffering",[W,H,C],[],"Occupation; villages cut off from aid."),
("Reflection / Interpretation",[W,C],["Metaphor","Historical analogy"],"A nightmare worse than the novel for four years."),
("Reflection / Interpretation",[W,C,E],[],"Suffering lies chiefly at Putin's feet."),
("Reflection / Interpretation",[E],["Quotation","Irony"],"Trump: 'I don't need international law.' An age of absurdity."),
("Message / Present Relevance",[W],["Quotation"],"Toast to a quick end."),
("Message / Present Relevance",[W],["Metaphor"],"May a true spring come to Ukraine."),
]+B3,
"edges":[(1,2,"Thematic continuity","Journey."),(2,3,"Thematic continuity","Novel."),(3,4,"Thematic continuity","Village."),(4,5,"Thematic continuity","Publication."),
(4,6,"Historical analogy","The novel's deprivation is mapped onto present Kyiv.",{"temporal":"Past-to-present"}),(5,6,"Thematic continuity","Relevance now."),(6,7,"Thematic continuity","Occupied areas."),(7,8,"Thematic continuity","Worse nightmare."),(8,9,"Thematic continuity","Responsibility."),(9,10,"Contrast","Putin violates law; mediator also disregards it."),(10,11,"Thematic continuity","Toast."),(1,12,"Thematic continuity","Spring returns."),(11,12,"Thematic continuity","Wish.")]},
"16383071":{
"scope":"In scope","scope_r":"The 1936 coup attempt in which officers who had murdered the finance minister stormed the Asahi at gunpoint, and the paper's silence, frame a lesson about defending free speech.","domain":"Historical suffering","secondary":["War and armed conflict"],"rel":"Substantial","rel_r":"Political violence and institutional submission are a major strand (P001-P010) within a press-freedom argument.","suit":"Strong","suit_r":"A snowy scene opens a narrative, an admission of failure, a poem, reflection and a closing quotation reusing the snow motif.","unc":"The murders are mentioned briefly.","conf":"High",
"P":[("Opening / Framing",[I,M],["Historical allusion"],"Officers storm the Asahi on a snowy morning."),
("Lived Reality of Violence / Suffering",[I,M],["Quotation"],"Pistols pressed to employees' chests."),
("Narrative Development / Evidence",[W,I,M],["Historical allusion"],"The February 26 Incident, 90 years ago."),
("Narrative Development / Evidence",[C,I,M],["Historical allusion"],"The leader had just murdered Takahashi.",{"sec":"Lived Reality of Violence / Suffering","unc":"Calibrated with user 2026-12-20: a reported death or toll is also Lived Reality of Violence / Suffering; which role is primary is for review."}),
("Narrative Development / Evidence",[I,M],["Quotation"],"Staff expelled; type cases overturned as 'heaven's punishment'."),
("Reflection / Interpretation",[I,E,M],["Irony"],"Spare type existed, but fear prevented publication."),
("Narrative Development / Evidence",[I,M],["Irony"],"Next day's paper silent on the attack."),
("Reflection / Interpretation",[I,E],["Quotation"],"Toki's lament: 'Pitiful, this speechless newspaper.'"),
("Reflection / Interpretation",[M,E],[],"A disgraceful stain; defending speech is hard."),
("Message / Present Relevance",[I,E],[],"Once society is bound by oppressive power, it is too late."),
("Reflection / Interpretation",[I,M],["Historical allusion"],"Warning signs preceded the incident."),
("Message / Present Relevance",[E],[],"Media must read signs and speak out."),
("Other",[],[],"Transition to the quotation; snow motif noted."),
("Message / Present Relevance",[E],["Quotation","Metaphor","Historical allusion"],"Kaestner: crush the snowball before it becomes an avalanche."),
]+B3,
"edges":[(1,2,"Thematic continuity","Raid."),(2,3,"Thematic continuity","Context."),(3,4,"Thematic continuity","Leader."),(2,5,"Thematic continuity","Aftermath."),(5,6,"Contrast","Destroyed type vs spare type left unused.",{"conf":"High"}),(6,7,"Cause and consequence","Fear led to silence."),(7,8,"Thematic continuity","Lament."),(8,9,"Thematic continuity","Reflection."),(9,10,"Ethical generalisation","The episode grounds the principle.",{"conf":"High"}),(10,11,"Thematic continuity","Warning signs."),(11,12,"Ethical generalisation","Media's role."),
(1,14,"Thematic continuity","Snow motif returns."),(11,14,"Thematic continuity","Snowball as early warning.")]},
"16386733":{
"scope":"In scope","scope_r":"Tokyo's shifting promises over the Futenma air base and Okinawa's continuing burden of military aircraft over homes.","domain":"Other relevant subject","secondary":["War and armed conflict"],"rel":"Secondary","rel_r":"Okinawa's burden and residents' exposure (P013, P015-P016) give meaningful harm content, but the column mainly parses policy language.","suit":"Strong","suit_r":"A recent statement frames close textual analysis, a historical record of broken promises, and a personal closing image.","unc":"Harm is limited to aircraft over homes and residents' discontent.","conf":"Medium",
"P":[("Opening / Framing",[W],[],"Pentagon: Futenma will not be returned until a longer runway is chosen."),
("Narrative Development / Evidence",[],["Quotation"],"Defense minister: no news."),
("Narrative Development / Evidence",[],[],"2013 'Eight Conditions'."),
("Other",[],[],"Transition: something else bothers the writer."),
("Narrative Development / Evidence",[I],["Quotation"],"Takaichi: relocation the 'only solution'."),
("Reflection / Interpretation",[I],["Quotation"],"Precisely: only solution to prevent continued use."),
("Narrative Development / Evidence",[I],[],"Wording in joint statements and white paper."),
("Reflection / Interpretation",[I],["Moral questioning"],"Why not 'return' or 'prevent use'?"),
("Reflection / Interpretation",[I],[],"Suspected temporary use."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Hashimoto announced return 30 years ago."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Proposals over the years."),
("Reflection / Interpretation",[I,E],["Irony"],"Promises scrapped readily."),
("Reflection / Interpretation",[I,O],[],"Okinawa understandably displeased."),
("Narrative Development / Evidence",[W],["Irony"],"Runway overhaul planned for 8-10 years."),
("Message / Present Relevance",[O,W],["Personal anecdote","Moral questioning"],"Will aircraft ever stop flying over homes?"),
("Message / Present Relevance",[O],["Emotional appeal"],"Disconsolate."),
]+B3,
"edges":[(1,2,"Thematic continuity","Reaction."),(2,3,"Thematic continuity","Basis."),(5,6,"Thematic continuity","Interpretation."),(6,7,"Thematic continuity","Documented."),(7,8,"Thematic continuity","Question."),(8,9,"Thematic continuity","Suspicion."),(10,11,"Thematic continuity","Proposals."),(11,12,"Thematic continuity","Scrapped."),(12,13,"Cause and consequence","Dishonesty explains displeasure.",{"conf":"High"}),(9,14,"Thematic continuity","Overhaul supports suspicion."),(10,14,"Contrast","Promised return vs long-term repairs.",{"temporal":"Past-to-present"}),(14,15,"Thematic continuity","Question."),(15,16,"Thematic continuity","Feeling.")]}}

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
