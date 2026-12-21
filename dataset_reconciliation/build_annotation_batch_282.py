"""Assistant draft annotations for approved articles (batch 282); human review required."""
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
BATCH=282
CASES={
"16266695":{
"scope":"Unclear","scope_r":"Nakasone's 1985 time-capsule letter hoping for nuclear abolition is set against continuing wars and a superpower's disregard of international law; suffering is invoked only generally.","domain":"Other relevant subject","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"Nuclear fear and ongoing wars appear as context (P007-P008, P010); the column critiques political leadership.","suit":"Strong","suit_r":"A dramatic reveal frames a historical letter, Cold War context, a present comparison and a closing reflection on its weight.","unc":"Scope depends on whether generalized references to war and nuclear threat qualify.","conf":"Medium",
"P":[("Opening / Framing",[],["Historical allusion"],"A break from tradition in 2001."),
("Narrative Development / Evidence",[],["Quotation"],"Mori holds up an envelope."),
("Narrative Development / Evidence",[],["Quotation"],"'To the Prime Minister of Japan.'"),
("Narrative Development / Evidence",[],["Historical allusion"],"Sender Nakasone."),
("Narrative Development / Evidence",[],["Historical allusion"],"Expo '85."),
("Narrative Development / Evidence",[],[],"Postal time capsule."),
("Narrative Development / Evidence",[W,E],[],"Hopes: nuclear abolition, science respecting dignity, a trusted Japan."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Cold War nuclear fears in 1985."),
("Reflection / Interpretation",[],["Moral questioning"],"How much progress in 25 years?"),
("Narrative Development / Evidence",[W,I,E],["Irony"],"Wars continue; a superpower ignores law; PM silent."),
("Narrative Development / Evidence",[],["Quotation"],"Takaichi's slogans."),
("Reflection / Interpretation",[E],["Moral questioning"],"What can Japan contribute internationally?"),
("Message / Present Relevance",[E],[],"The letter was meant for her too."),
("Message / Present Relevance",[E],["Emotional appeal","Metaphor"],"The weight of his message with order shaking."),
]+B3,
"edges":[(1,2,"Thematic continuity","Envelope."),(2,3,"Thematic continuity","Address."),(3,4,"Thematic continuity","Sender."),(4,5,"Thematic continuity","Context."),(5,6,"Thematic continuity","Capsule."),(6,7,"Thematic continuity","Content."),(7,8,"Thematic continuity","Cold War context."),
(7,9,"Past-to-present connection","1985 hopes are measured against today.",{"temporal":"Past-to-present"}),(9,10,"Thematic continuity","Wars and silence."),(10,11,"Contrast","Silence on international law vs domestic slogans."),(11,12,"Thematic continuity","Question."),(7,13,"Past-to-present connection","Letter addressed to present leaders.",{"temporal":"Past-to-present","conf":"High"}),(13,14,"Thematic continuity","Weight.")]},
"16271702":{
"scope":"Unclear","scope_r":"A linguistic reflection on the 'Trump Corollary' tracing U.S. military intervention in Latin America from Roosevelt to the Venezuela operation; no suffering is described.","domain":"War and armed conflict","secondary":[],"rel":"Incidental","rel_r":"Military intervention is the topic (P001, P005) but no harm is presented; focus is the history of a doctrine.","suit":"Strong","suit_r":"A translation puzzle frames a historical genealogy, a present application, and an evaluative close.","unc":"Scope depends on whether interventions without described harm qualify.","conf":"Medium",
"P":[("Opening / Framing",[W],["Personal anecdote"],"Brooding over translating 'Trump Corollary' after Venezuela."),
("Narrative Development / Evidence",[],[],"Candidate translations make no sense."),
("Other",[],[],"Transition to the origin."),
("Narrative Development / Evidence",[],["Historical allusion"],"Monroe's non-intervention."),
("Narrative Development / Evidence",[W,I],["Historical allusion"],"Roosevelt's 1904 justification for intervention."),
("Narrative Development / Evidence",[],["Historical allusion"],"Footnote source."),
("Reflection / Interpretation",[],[],"Corollary as logical conclusion."),
("Narrative Development / Evidence",[I],["Quotation"],"Trump's NSS names a 'Trump Corollary'."),
("Reflection / Interpretation",[],["Irony"],"Using his own name shows a desire for a historical mark."),
("Narrative Development / Evidence",[W],["Irony"],"'Donroe Doctrine' after the Venezuelan 'mission'."),
("Narrative Development / Evidence",[],["Quotation","Irony"],"'We've superseded it.'"),
("Reflection / Interpretation",[E],[],"Neither is an inevitable consequence."),
("Message / Present Relevance",[],[],"A name does not earn history's approval."),
]+B3,
"edges":[(1,2,"Thematic continuity","Translation problem."),(2,4,"Thematic continuity","Origin."),(4,5,"Thematic continuity","Roosevelt."),(5,6,"Thematic continuity","Source."),(6,7,"Thematic continuity","Meaning."),(5,8,"Historical analogy","Roosevelt's corollary is mapped onto Trump's.",{"temporal":"Past-to-present","conf":"High"}),(8,9,"Thematic continuity","Interpretation."),(9,10,"Thematic continuity","Donroe."),(10,11,"Thematic continuity","Boast."),(7,12,"Contrast","Logical corollary vs not inevitable.",{"conf":"High"}),(12,13,"Ethical generalisation","Closing judgment.")]},
"16282137":{
"scope":"Out of scope","scope_r":"An obituary of broadcaster Hiroshi Kume; the JAL 123 crash memorial segment and a remark about media and war are brief examples within a career profile.","domain":"Other relevant subject","secondary":["Social tragedies"],"rel":"Incidental","rel_r":"The 520 crash victims (P011) and war remark (P016) are passing illustrations.","suit":"Strong","suit_r":"A nickname frames a biographical arc, a turn to news anchoring, illustrative segments, a motto and a farewell.","unc":"Retained in the corpus; out-of-scope is a draft flag.","conf":"High",
"P":[("Opening / Framing",[],["Quotation","Irony"],"'Show-Killer Kume.'"),
("Narrative Development / Evidence",[],[],"Programs canceled after his assignment."),
("Narrative Development / Evidence",[],["Personal anecdote"],"Nerves tangled his tongue."),
("Reflection / Interpretation",[],["Irony"],"Later famous for rapid-fire speech."),
("Narrative Development / Evidence",[],[],"Hit shows."),
("Reflection / Interpretation",[],["Personal anecdote"],"Surprise at his move to news."),
("Narrative Development / Evidence",[],["Personal anecdote"],"First broadcast of 'News Station'."),
("Narrative Development / Evidence",[],["Quotation"],"Opening line."),
("Reflection / Interpretation",[],[],"Said without sarcasm."),
("Narrative Development / Evidence",[],[],"Pioneering visual explanations."),
("Lived Reality of Violence / Suffering",[O,C],["Emotional appeal","Metaphor"],"Shoes for each of 520 JAL crash victims.",{"unc":"An illustrative example of his journalism."}),
("Narrative Development / Evidence",[],["Quotation"],"His motto."),
("Narrative Development / Evidence",[],[],"He lived by it."),
("Narrative Development / Evidence",[],[],"Died at 81."),
("Reflection / Interpretation",[],[],"Final episode distilled his character."),
("Message / Present Relevance",[W,E],["Quotation"],"Commercial broadcasting never misled the public toward war."),
("Message / Present Relevance",[],[],"A beer: 'Cheers.'"),
]+B3,
"edges":[(1,2,"Thematic continuity","Jinx."),(2,3,"Thematic continuity","Nerves."),(3,4,"Contrast","Tongue-tied rookie vs fluent star.",{"conf":"High"}),(4,5,"Thematic continuity","Hits."),(5,6,"Contrast","Breezy persona vs serious news."),(6,7,"Thematic continuity","First broadcast."),(7,8,"Thematic continuity","Line."),(8,9,"Thematic continuity","Delivery."),(9,10,"Thematic continuity","Innovation."),(10,11,"Thematic continuity","Crash special."),(11,12,"Thematic continuity","Motto."),(12,13,"Thematic continuity","Lived by it."),(14,15,"Thematic continuity","Final episode."),(15,16,"Thematic continuity","Farewell."),(16,17,"Thematic continuity","Cheers.")]}}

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
