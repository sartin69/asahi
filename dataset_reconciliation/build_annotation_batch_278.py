"""Assistant draft annotations for approved articles (batch 278); human review required."""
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
BATCH=278
CASES={
"16094434":{
"scope":"Out of scope","scope_r":"A column on the history and rising price of eggs; postwar scarcity and bird flu are mentioned only as price context, and the critique concerns cost of living.","domain":"Other relevant subject","secondary":[],"rel":"Incidental","rel_r":"No human suffering is developed; postwar scarcity (P001, P003) and bird flu (P008) are passing context.","suit":"Strong","suit_r":"A historical frame, cultural anecdotes, a present price spike with causes, and a closing political critique.","unc":"Retained in the corpus; out-of-scope is a draft flag.","conf":"High",
"P":[("Opening / Framing",[M],["Historical allusion"],"Eggs were a luxury; 10 per capita in 1945."),
("Narrative Development / Evidence",[],["Quotation","Personal anecdote"],"Eggs as a reverent get-well gift."),
("Narrative Development / Evidence",[W],["Metaphor","Historical allusion"],"Stable prices after the war: 'model student'."),
("Narrative Development / Evidence",[],[],"Eggs became affordable staples."),
("Narrative Development / Evidence",[],["Personal anecdote","Historical allusion"],"Mukoda's essay."),
("Narrative Development / Evidence",[],["Quotation"],"Mukoda's calculation."),
("Narrative Development / Evidence",[],[],"Japan now eats 300-plus eggs per capita."),
("Narrative Development / Evidence",[N],[],"Price spikes with bird flu and now again."),
("Narrative Development / Evidence",[],[],"Causes: feed, fuel, heat, weak yen."),
("Reflection / Interpretation",[],["Personal anecdote","Emotional appeal"],"Shock at bills and rice prices."),
("Reflection / Interpretation",[I],["Moral questioning"],"What of politicians' promises on prices?"),
("Message / Present Relevance",[I],["Metaphor","Irony"],"Irresponsibility makes even a 'model student' act up."),
]+B3,
"edges":[(1,2,"Thematic continuity","Luxury status."),(1,3,"Contrast","From luxury to stable price."),(3,4,"Thematic continuity","Affordability."),(4,5,"Thematic continuity","Mukoda."),(5,6,"Thematic continuity","Calculation."),(6,7,"Thematic continuity","Consumption now."),(7,8,"Contrast","Abundance meets price spikes."),(9,8,"Cause and consequence","Causes of rising prices.",{"conf":"High","dir":"later explanation"}),(8,10,"Thematic continuity","Personal impact."),(10,11,"Thematic continuity","Political promises."),(11,12,"Thematic continuity","Closing."),(3,12,"Thematic continuity","The 'model student' motif returns.")]},
"16101849":{
"scope":"Unclear","scope_r":"A column on press freedom using the Pentagon Papers and Bradlee's courage; the Vietnam War is the subject of the documents but no suffering is described.","domain":"Other relevant subject","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"War appears as the documents' subject (P002-P003); the argument concerns journalism and government pressure.","suit":"Strong","suit_r":"A memoir frame, a dilemma narrative, quoted resolve, a present parallel and a closing judicial quotation.","unc":"Government deception about war escalation could be read as institutional responsibility for harm.","conf":"Medium",
"P":[("Opening / Framing",[],["Historical allusion"],"Bradlee's autobiography shows grit."),
("Narrative Development / Evidence",[W,I],["Historical allusion"],"Pentagon Papers on U.S. involvement in Vietnam."),
("Narrative Development / Evidence",[W,I],["Historical allusion"],"Documents revealed deception and secret escalation."),
("Narrative Development / Evidence",[I],["Historical allusion"],"Nixon's injunction against the Times."),
("Narrative Development / Evidence",[E],[],"Bradlee's dilemma."),
("Reflection / Interpretation",[E],["Quotation"],"Failure to publish would be an abdication."),
("Narrative Development / Evidence",[E],[],"Decision to publish."),
("Narrative Development / Evidence",[I],["Quotation","Personal anecdote","Emotional appeal"],"Espionage threats; 'My hands and legs were shaking.'"),
("Reflection / Interpretation",[E],[],"Duty to defend the right to know."),
("Narrative Development / Evidence",[I],["Historical analogy"],"Under Trump, renewed pressure on media."),
("Narrative Development / Evidence",[I],[],"Pentagon reporting guidelines refused."),
("Narrative Development / Evidence",[I],["Historical allusion"],"Supreme Court struck down the injunction."),
("Message / Present Relevance",[E],["Quotation"],"Justice Black: the press serves the governed."),
]+B3,
"edges":[(1,2,"Thematic continuity","His defining role."),(2,3,"Thematic continuity","The Times' scoop."),(3,4,"Cause and consequence","Publication triggered the injunction."),(4,5,"Thematic continuity","The Post's dilemma."),(5,6,"Thematic continuity","His resolve."),(6,7,"Cause and consequence","Resolve led to publication."),(7,8,"Cause and consequence","Publication drew threats."),(8,9,"Contrast","Fear contrasts with conviction."),
(4,10,"Historical analogy","Nixon-era pressure is mapped onto Trump-era pressure.",{"temporal":"Past-to-present","conf":"High"}),(10,11,"Thematic continuity","Pentagon rules."),(4,12,"Contrast","Injunction overturned."),(12,13,"Thematic continuity","Justice Black."),(13,11,"Past-to-present connection","Black's principle is implicitly applied to present refusal to comply.",{"temporal":"Past-to-present","conf":"Low","dir":"earlier principle applied to present"})]},
"16104052":{
"scope":"In scope","scope_r":"The 1995 Okinawa protest over the gang rape of a schoolgirl by U.S. servicemen, unmet demands, and Okinawa's continued burden as a defense stronghold.","domain":"Social tragedies","secondary":["War and armed conflict","Historical suffering"],"rel":"Substantial","rel_r":"Military-related violence and Okinawa's burden drive the column (P002-P014), though the rape itself is mentioned briefly and the focus is political stasis.","suit":"Strong","suit_r":"A personal televised memory frames a protest narrative, a 30-year assessment, questions and a closing poem.","unc":"The assault is referenced only as the protest's cause.","conf":"High",
"P":[("Opening / Framing",[],["Personal anecdote","Metaphor"],"A blazing conflagration of outrage in 1995."),
("Lived Reality of Violence / Suffering",[C,I,O],["Historical allusion"],"85,000 protest the gang rape of a schoolgirl by U.S. servicemen."),
("Narrative Development / Evidence",[],["Personal anecdote"],"The writer's surprise at Okinawans' intensity."),
("Lived Reality of Violence / Suffering",[I,O],["Quotation","Emotional appeal"],"'We cannot bear this anymore.'"),
("Narrative Development / Evidence",[],["Personal anecdote"],"Ota goes off script."),
("Narrative Development / Evidence",[I,E],["Quotation"],"Now Tokyo and Washington must cooperate with Okinawa."),
("Other",[],[],"Date marker: 30 years ago."),
("Reflection / Interpretation",[M],["Metaphor"],"The clock keeps ticking."),
("Narrative Development / Evidence",[I],["Irony"],"SOFA review unrealized even under a pro-review PM."),
("Narrative Development / Evidence",[W,I],[],"Base downscaling overshadowed by growing SDF presence."),
("Reflection / Interpretation",[W,I,M],["Quotation","Historical allusion"],"Ota: Okinawa once again a defense stronghold."),
("Reflection / Interpretation",[M],[],"His words weigh heavily today."),
("Message / Present Relevance",[I,E],["Moral questioning"],"What is Okinawa to Japan?"),
("Message / Present Relevance",[I,O],["Quotation","Metaphor","Emotional appeal"],"Poem: a mirror house with no exit."),
]+B3,
"edges":[(1,2,"Thematic continuity","The scene."),(2,3,"Thematic continuity","Writer's reaction."),(2,4,"Thematic continuity","Placards."),(4,5,"Cause and consequence","The placard prompts Ota to go off script.",{"conf":"High"}),(5,6,"Thematic continuity","His speech."),
(6,9,"Contrast","Rally demands contrast with lack of progress."),(8,9,"Thematic continuity","Time passes."),(9,10,"Thematic continuity","Downscaling."),(10,11,"Thematic continuity","Ota's warning."),
(11,12,"Past-to-present connection","Ota's words weigh on the present.",{"temporal":"Past-to-present"}),(12,13,"Thematic continuity","Questions."),(13,14,"Thematic continuity","Poem."),
(2,14,"Personal-to-collective transition","One assault leads to the island's collective entrapment.",{"scale":"Individual victim → Okinawa","conf":"Low"})]}}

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
