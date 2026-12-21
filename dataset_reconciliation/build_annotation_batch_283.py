"""Assistant draft annotations for approved articles (batch 283); human review required."""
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
BATCH=283
CASES={
"16292843":{
"scope":"Out of scope","scope_r":"A comparison of Paine's and Trump's uses of 'common sense'; the Revolutionary War is historical context and no suffering is described.","domain":"Other relevant subject","secondary":[],"rel":"Incidental","rel_r":"War is mentioned only as context (P006); the argument concerns persuasion and exclusion.","suit":"Strong","suit_r":"A conceptual frame, historical case, present contrast and a closing generalization.","unc":"Retained in the corpus; out-of-scope is a draft flag.","conf":"High",
"P":[("Opening / Framing",[],[],"'Common sense' is troublesome."),
("Reflection / Interpretation",[],[],"Self-righteous use blocks discussion."),
("Reflection / Interpretation",[],["Personal anecdote"],"Feeling branded unreasonable."),
("Narrative Development / Evidence",[],["Historical allusion"],"Paine's 1776 pamphlet."),
("Narrative Development / Evidence",[],["Quotation","Irony"],"Its unexpected opening line."),
("Narrative Development / Evidence",[W],["Historical allusion"],"War had begun, yet reconciliation was more common."),
("Narrative Development / Evidence",[],["Historical allusion"],"Paine attacked hereditary monarchy."),
("Narrative Development / Evidence",[],[],"Independence as the common-sense conclusion."),
("Narrative Development / Evidence",[],["Quotation","Historical analogy"],"Trump's 'revolution of common sense'."),
("Reflection / Interpretation",[I],["Irony"],"Trump's common sense treats dissent as disqualification."),
("Message / Present Relevance",[],[],"Common sense can widen or narrow persuasion."),
]+B3,
"edges":[(1,2,"Thematic continuity","Problem."),(2,3,"Thematic continuity","Effect."),(4,5,"Thematic continuity","Opening."),(5,6,"Thematic continuity","Context."),(6,7,"Thematic continuity","Argument."),(7,8,"Thematic continuity","Conclusion."),(8,9,"Historical analogy","Paine's use is set beside Trump's.",{"temporal":"Past-to-present"}),(9,10,"Thematic continuity","Examples."),(2,10,"Thematic continuity","The self-righteous use is exemplified."),(8,11,"Contrast","Paine built common sense; Trump imposes it.",{"conf":"High"}),(10,11,"Ethical generalisation","Generalized principle.")]},
"16301076":{
"scope":"In scope","scope_r":"The sentencing of Abe's assassin is used to reflect on his ruined upbringing under a religious group, his despair, and society's responsibility to notice and save suffering people.","domain":"Social tragedies","secondary":[],"rel":"Central","rel_r":"The defendant's despair, his family's destruction and collective responsibility organize the column (P001-P014).","suit":"Strong","suit_r":"A haunting yearbook quote frames a verdict, a moral dilemma, testimony, questions, a historical maxim and a closing redefinition of strength.","unc":"The column foregrounds the perpetrator's victimhood; reviewers may weigh the framing of the assassination itself.","conf":"High",
"P":[("Opening / Framing",[O],["Quotation","Metaphor","Emotional appeal"],"'A pebble' as his dream."),
("Lived Reality of Violence / Suffering",[O],["Quotation","Emotional appeal"],"'Nothing good would ever happen'; 'shouldn't have continued living'."),
("Narrative Development / Evidence",[C,I],[],"Life sentence for the assassination of Abe."),
("Reflection / Interpretation",[E],["Moral questioning"],"Is the verdict too harsh?"),
("Reflection / Interpretation",[O,E],["Irony"],"Perpetrator and victim of a deplorable upbringing."),
("Reflection / Interpretation",[E],[],"Keeping his two faces separate is hard."),
("Lived Reality of Violence / Suffering",[O,I],["Quotation","Emotional appeal"],"Sister: 'Our home was destroyed by the Unification Church.'"),
("Lived Reality of Violence / Suffering",[O,I],["Quotation"],"'There was no legal recourse.'"),
("Reflection / Interpretation",[E],["Moral questioning"],"What did society, including me, do for them?"),
("Reflection / Interpretation",[I,E],["Moral questioning"],"What political community colluded with the group?"),
("Narrative Development / Evidence",[E],["Quotation","Metaphor","Historical allusion"],"Motoyama: a finger's ache is the whole body's pain."),
("Reflection / Interpretation",[E],["Metaphor"],"Treat the suffering individual's plight as society's."),
("Reflection / Interpretation",[E],["Moral questioning","Irony"],"What makes society strong? Not weapons or stocks."),
("Message / Present Relevance",[O,E],["Metaphor","Emotional appeal"],"Noticing and saving a soul wanting to 'become a pebble'."),
("Message / Present Relevance",[],[],"A reminder of the obvious."),
]+B3,
"edges":[(1,2,"Thematic continuity","Explanation."),(2,3,"Thematic continuity","Verdict."),(3,4,"Thematic continuity","Question."),(4,5,"Thematic continuity","Dilemma."),(5,6,"Thematic continuity","Difficulty."),(5,7,"Thematic continuity","Upbringing evidenced."),(7,8,"Thematic continuity","No recourse."),
(7,9,"Personal-to-collective transition","A family's ruin becomes a question for society.",{"scale":"Family → society","conf":"High"}),(9,10,"Thematic continuity","Political collusion."),(11,12,"Ethical generalisation","Motoyama's metaphor yields a principle."),(12,13,"Thematic continuity","Strength."),(13,14,"Thematic continuity","Answer."),(1,14,"Thematic continuity","The pebble returns."),(8,14,"Ethical generalisation","Absent help grounds the definition of a strong society."),(14,15,"Thematic continuity","Closing.")]},
"16324207":{
"scope":"In scope","scope_r":"Takao Saito's 1940 anti-military speech questioning the war in China and sacrifices demanded of citizens, his expulsion, and lessons for lawmakers today.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Substantial","rel_r":"Wartime sacrifice and resistance to militarism are a major strand (P003-P010), shared with a present-day argument about legislators' role.","suit":"Strong","suit_r":"An opening question frames a historical narrative, archival evidence, earlier warnings, a principle, a question and a closing image.","unc":"Citizens' sacrifices are referenced through Saito's speech rather than described.","conf":"High",
"P":[("Opening / Framing",[E],["Moral questioning"],"What is a member of parliament for?"),
("Narrative Development / Evidence",[W,I,M],["Historical allusion"],"Saito's 1940 anti-military speech."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"The year before war with the U.S."),
("Narrative Development / Evidence",[W,C,E],["Moral questioning","Historical allusion"],"Why fight China? Why demand sacrifices without explaining?"),
("Narrative Development / Evidence",[W,I],["Quotation"],"Accused of blaspheming the war dead; speech struck; expelled."),
("Narrative Development / Evidence",[I,M],[],"Deleted passages survive marked 'Top Secret'."),
("Narrative Development / Evidence",[W,C,I],["Quotation","Irony"],"'Hiding behind the beautiful name of a holy war, and ignoring the sacrifices of the people'."),
("Narrative Development / Evidence",[W,I],["Quotation","Historical allusion"],"1936 'military purge speech': 'If we expand, they will also expand.'"),
("Narrative Development / Evidence",[W],[],"Unchecked spending risked war."),
("Message / Present Relevance",[W,E],["Quotation"],"'Great diplomatic maneuvering' resonates today."),
("Reflection / Interpretation",[I,E],[],"The Diet's role as check on government."),
("Message / Present Relevance",[E],[],"Confront authority as representatives."),
("Reflection / Interpretation",[E],["Moral questioning","Irony"],"Why does a basic standard shine so brightly now?"),
("Narrative Development / Evidence",[E],[],"Re-elected two years after expulsion."),
("Message / Present Relevance",[W,M],["Metaphor"],"A small but enduring light against wartime darkness."),
]+B3,
"edges":[(1,2,"Thematic continuity","Saito answers the question by example."),(2,3,"Thematic continuity","Timing."),(2,4,"Thematic continuity","Speech content."),(4,5,"Cause and consequence","His questions provoked expulsion.",{"conf":"High"}),(5,6,"Contrast","Struck passages survive."),(6,7,"Thematic continuity","Quoted passage."),(8,9,"Thematic continuity","Warning."),(9,10,"Thematic continuity","Alternative."),
(10,11,"Past-to-present connection","His arguments resonate today.",{"temporal":"Past-to-present"}),(2,11,"Ethical generalisation","His conduct embodies the Diet's role."),(11,12,"Thematic continuity","Standard."),(12,13,"Thematic continuity","Question."),(5,14,"Contrast","Expulsion contrasts with re-election."),(14,15,"Thematic continuity","Light."),(1,13,"Thematic continuity","Opening question returns.")]}}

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
