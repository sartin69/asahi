"""Assistant draft annotations for approved articles (batch 286); human review required."""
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
BATCH=286
CASES={
"16388883":{
"scope":"In scope","scope_r":"U.S. and Israeli attacks on Iran killing children, Trump's call for Iranians to overthrow their regime, and Iranian rappers' resistance to domestic oppression and detention.","domain":"War and armed conflict","secondary":["Social tragedies"],"rel":"Central","rel_r":"War casualties and state oppression of dissidents organize the column (P001-P012).","suit":"Strong","suit_r":"Horror at an address frames its quotation, cultural context, a dissident's story and lyrics, and a closing interpretation.","unc":"Casualty reports are not quantified.","conf":"High",
"P":[("Opening / Framing",[W,C],["Emotional appeal"],"Continued attacks; many victims are children."),
("Narrative Development / Evidence",[W],["Emotional appeal","Personal anecdote"],"The writer is horrified by Trump's address."),
("Narrative Development / Evidence",[W],["Quotation"],"Trump urges Iranians to seize their destiny."),
("Reflection / Interpretation",[W],["Irony"],"He set the stage; now overthrow the regime yourselves."),
("Narrative Development / Evidence",[I,O],["Moral questioning"],"How did Iranians receive it? Rap as resistance."),
("Narrative Development / Evidence",[],["Historical allusion"],"Rooted in poetry and wordplay."),
("Lived Reality of Violence / Suffering",[I],[],"Rappers forced underground and detained."),
("Lived Reality of Violence / Suffering",[I],[],"Salehi arrested and sentenced to death, later released."),
("Narrative Development / Evidence",[I,E],["Quotation","Moral questioning","Metaphor"],"'If you saw peoples' pain but looked away... you're a criminal too.'"),
("Narrative Development / Evidence",[E],["Quotation","Metaphor"],"'Don't await a savior... You're your own savior.'"),
("Reflection / Interpretation",[W,I,E],[],"Resisting oppression does not mean wanting outside destruction."),
("Message / Present Relevance",[E],["Emotional appeal"],"The cry heard in those words."),
]+B3,
"edges":[(1,2,"Thematic continuity","Address."),(2,3,"Thematic continuity","Quoted."),(3,4,"Thematic continuity","Interpretation."),(4,5,"Thematic continuity","Reception."),(5,6,"Thematic continuity","Origins."),(5,7,"Thematic continuity","Repression."),(7,8,"Thematic continuity","Salehi."),(8,9,"Thematic continuity","Lyrics."),(9,10,"Thematic continuity","Ending."),
(3,10,"Contrast","Trump's offer of backing contrasts with 'Don't await a savior'.",{"conf":"High"}),(10,11,"Ethical generalisation","The lyrics ground the conclusion."),(11,12,"Thematic continuity","Cry."),(1,11,"Thematic continuity","Attacks vs domestic resistance.")]},
"16409707":{
"scope":"Unclear","scope_r":"A column on Japan's move to scrap its arms-export ban, recalling the 2016 submarine contest; war appears as aversion and 'merchants of death' rhetoric, with no described harm.","domain":"Other relevant subject","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"Pacifism and arms trade are the subject; suffering is not described.","suit":"Strong","suit_r":"A past headline frames a personal reporting memory, a policy history, a present proposal, a rebuttal and a closing question.","unc":"Attribution line is embedded in P016 and preserved as source text.","conf":"Medium",
"P":[("Opening / Framing",[],["Quotation","Historical allusion"],"2016 headline on losing the submarine contest."),
("Narrative Development / Evidence",[],[],"Australia chose a French group."),
("Narrative Development / Evidence",[W],["Metaphor"],"The 'arms sales war'."),
("Narrative Development / Evidence",[],["Personal anecdote"],"The writer reported from Sydney."),
("Narrative Development / Evidence",[],["Quotation"],"Japan seen as top contender."),
("Narrative Development / Evidence",[W,E],["Historical allusion"],"2014 lifting of the export ban."),
("Reflection / Interpretation",[],[],"Abe administration thrilled."),
("Reflection / Interpretation",[W,E],["Personal anecdote","Irony"],"Consoled for loss, the writer was relieved."),
("Other",[],[],"'That was 10 years ago.' (temporal transition)"),
("Narrative Development / Evidence",[W],[],"Proposal to scrap the export ban."),
("Narrative Development / Evidence",[W],["Quotation","Metaphor"],"Maehara: bought from 'merchants of death'."),
("Reflection / Interpretation",[W,E],["Irony"],"Joining the merchants of death is flawed logic."),
("Narrative Development / Evidence",[],[],"15 percent approved expansion."),
("Reflection / Interpretation",[W,E],["Personal anecdote"],"A pacifist nation's aversion to war."),
("Narrative Development / Evidence",[],[],"Government poised to accept."),
("Message / Present Relevance",[W,E],["Moral questioning","Metaphor"],"Collapse of the last bastion of pacifism?"),
]+B3[1:],
"edges":[(1,2,"Thematic continuity","Outcome."),(2,3,"Thematic continuity","Competition."),(3,4,"Thematic continuity","Reporting."),(4,5,"Thematic continuity","Optimism."),(6,7,"Thematic continuity","Expectation."),(5,8,"Contrast","Expected win vs writer's relief."),(8,10,"Contrast","Relief at loss vs scrapping the ban.",{"temporal":"Past-to-present"}),(10,11,"Thematic continuity","Maehara."),(11,12,"Contrast","Rebuttal."),(13,14,"Thematic continuity","Public aversion."),(14,16,"Past-to-present connection","Past aversion frames the present question.",{"temporal":"Past-to-present"}),(15,16,"Thematic continuity","Question."),(6,16,"Thematic continuity","Erosion from 2014 to now.")]},
"16419110":{
"scope":"Unclear","scope_r":"Sakaiya's novel about an oil blockade in which people freeze and riot is mapped onto the current Hormuz closure amid attacks on Iran; the critique centers on Japan's diplomacy.","domain":"Other relevant subject","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"Harm appears in the novel's fictional scenario (P007) and war as context; the argument concerns energy security and diplomacy.","suit":"Strong","suit_r":"A novel frames a historical anecdote, a fiction-to-present mapping, policy detail, diplomatic history and a closing critique.","unc":"Scope depends on fictional harm and war context.","conf":"Medium",
"P":[("Opening / Framing",[],["Historical allusion"],"Sakaiya's debut novel."),
("Narrative Development / Evidence",[],["Metaphor"],"'Yudan!' as oil cut-off and complacency."),
("Narrative Development / Evidence",[W],["Historical allusion","Irony"],"Publication delayed by the 1973 oil crisis."),
("Other",[],[],"Transition: Sakaiya explained why."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Fear of fueling anxiety."),
("Narrative Development / Evidence",[W],["Quotation","Personal anecdote"],"Rereading chills: Hormuz blockaded."),
("Lived Reality of Violence / Suffering",[O],["Emotional appeal"],"Outages, freezing deaths and riots in the novel.",{"unc":"Fictional harm."}),
("Reflection / Interpretation",[W],["Historical analogy"],"All too relevant as Hormuz is closed."),
("Narrative Development / Evidence",[],[],"Release of strategic reserves."),
("Reflection / Interpretation",[],["Historical allusion"],"Japan once played a bridging role."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Ties with both sides in the Iran-Iraq War."),
("Narrative Development / Evidence",[W],[],"Takaichi criticizes Iran but not U.S./Israeli attacks."),
("Reflection / Interpretation",[E],[],"Diplomacy centered too heavily on the alliance."),
("Narrative Development / Evidence",[W],[],"Trump's erratic remarks."),
("Message / Present Relevance",[E],[],"An alliance is not trailing behind."),
]+B3,
"edges":[(1,2,"Thematic continuity","Title."),(2,3,"Thematic continuity","Delay."),(3,5,"Cause and consequence","The real crisis delayed publication.",{"conf":"High"}),(5,6,"Thematic continuity","Rereading."),(6,7,"Thematic continuity","Scenario."),(7,8,"Historical analogy","Fiction maps onto present closure.",{"temporal":"Past-to-present","conf":"High"}),(8,9,"Thematic continuity","Response."),(10,11,"Thematic continuity","Example."),(11,12,"Contrast","Past balance vs present one-sidedness.",{"temporal":"Past-to-present","conf":"High"}),(12,13,"Thematic continuity","Critique."),(13,14,"Thematic continuity","Trump."),(14,15,"Ethical generalisation","Closing principle."),(2,15,"Thematic continuity","Complacency motif.",{"conf":"Low"})]}}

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
