"""Assistant draft annotations for approved articles (batch 279); human review required."""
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
BATCH=279
CASES={
"16139291":{
"scope":"In scope","scope_r":"Cheney's role in the 'war on terror' and the Iraq War, launched on false WMD claims, in which about 200,000 civilians were said to have been killed, is linked to present disinformation and division.","domain":"War and armed conflict","secondary":["Social tragedies"],"rel":"Central","rel_r":"The Iraq War, its false premise and civilian toll organize the column (P004-P009).","suit":"Strong","suit_r":"A reflection on contingency frames a historical chain of decisions, their consequence, a present-day extension and a closing lesson.","unc":"The link from the Iraq War to today's disinformation is the writer's interpretation.","conf":"High",
"P":[("Opening / Framing",[],["Historical allusion"],"No 'if' in history, but coincidences change its course."),
("Reflection / Interpretation",[W],["Personal anecdote","Emotional appeal"],"Cheney's death brings complex emotions."),
("Narrative Development / Evidence",[],["Historical allusion"],"Post-Cold War search for a U.S.-centered order."),
("Narrative Development / Evidence",[W,C,M],["Historical allusion"],"After 9/11, the war on terror with Cheney as standard bearer."),
("Reflection / Interpretation",[I],["Moral questioning"],"Bush's inexperience; reliance on neocons."),
("Narrative Development / Evidence",[I],["Quotation","Metaphor"],"Cheney as 'shadow president'."),
("Narrative Development / Evidence",[W,I],[],"Without evidence, Cheney steered the U.S. into Iraq."),
("Lived Reality of Violence / Suffering",[W,C,I],["Irony"],"No WMD; about 200,000 civilians killed."),
("Reflection / Interpretation",[I,E],[],"False information dividing friend and foe extends that mistake."),
("Message / Present Relevance",[],["Moral questioning"],"A new NYC mayor: division or hope?"),
("Message / Present Relevance",[E],[],"Learn from the past."),
]+B3,
"edges":[(1,2,"Thematic continuity","Cheney prompts the reflection."),(2,3,"Thematic continuity","Historical context."),(3,4,"Thematic continuity","9/11."),(4,5,"Thematic continuity","Bush."),(5,6,"Cause and consequence","Bush's reliance elevated Cheney."),(6,7,"Thematic continuity","Cheney's claims."),
(7,8,"Cause and consequence","The unfounded war led to civilian deaths.",{"conf":"High"}),(8,9,"Past-to-present connection","The Iraq mistake is extended to present disinformation.",{"temporal":"Past-to-present"}),
(9,10,"Thematic continuity","Division."),(1,11,"Thematic continuity","History returns."),(8,11,"Ethical generalisation","The war's toll grounds learning from the past.")]},
"16178508":{
"scope":"In scope","scope_r":"Survivors of the Rwandan genocide and how they heal emotional wounds through community, documented by researcher Yuko Otake.","domain":"Historical suffering","secondary":["War and armed conflict"],"rel":"Central","rel_r":"Grief, trauma and recovery after genocide are the organizing subject (P001-P012).","suit":"Strong","suit_r":"A personal question frames a book's findings, a contrast with Western trauma models, local concepts, testimony and a closing message.","unc":"The genocide is named but not described; focus is on healing.","conf":"High",
"P":[("Opening / Framing",[W,C],["Moral questioning","Personal anecdote"],"How does one recover from anguish? The writer asks on meeting war victims."),
("Reflection / Interpretation",[O],[],"Healing varies by culture."),
("Narrative Development / Evidence",[],["Personal anecdote"],"Otake's book."),
("Narrative Development / Evidence",[M,W,C],["Historical allusion"],"Documents survivors of the Rwandan genocide."),
("Narrative Development / Evidence",[],[],"Fieldwork in northern Rwanda."),
("Narrative Development / Evidence",[M],[],"Verbalization was not the key in Rwanda."),
("Lived Reality of Violence / Suffering",[M,C],["Irony"],"Western trauma concept alien; suffering deeper than words."),
("Lived Reality of Violence / Suffering",[M],[],"'Ibikomere': scar, alienation, loneliness, helplessness."),
("Lived Reality of Violence / Suffering",[M],["Quotation","Personal anecdote"],"'The ibikomere that I cannot forget...'"),
("Narrative Development / Evidence",[M,E],[],"Reconnection through community and prayer."),
("Narrative Development / Evidence",[M],["Metaphor"],"'Gusunika iminshi': moving a heavy object every day."),
("Message / Present Relevance",[O],[],"No magic formula, but a solution exists."),
]+B3,
"edges":[(1,2,"Thematic continuity","Cultural variation."),(2,3,"Thematic continuity","The book confirms it."),(3,4,"Thematic continuity","Subject."),(4,5,"Thematic continuity","Method."),(5,6,"Thematic continuity","Findings."),(6,7,"Cause and consequence","Trauma's Western premise explains why verbalization failed.",{"conf":"High"}),(7,8,"Thematic continuity","Local expressions."),(8,9,"Thematic continuity","Testimony."),(9,10,"Thematic continuity","Healing."),(10,11,"Thematic continuity","Living fully."),
(6,10,"Contrast","Western verbal therapy contrasts with communal healing."),(1,12,"Thematic continuity","The opening question is answered."),(10,12,"Ethical generalisation","Rwandan healing grounds a general conclusion.",{"scale":"Rwandan survivors → people generally"})]},
"16180459":{
"scope":"Unclear","scope_r":"The P.E.N. Club's history through militarism and war, its peace principles and a dystopian novel about state coercion of writers; harm is political repression rather than described suffering.","domain":"Other relevant subject","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"War and authoritarianism appear as context (P003-P005, P014); the main argument concerns freedom of expression.","suit":"Strong","suit_r":"A founding date frames a history across war, postwar principles, present leadership, a fictional dystopia and a closing call.","unc":"Scope depends on whether threats to expression count as in-scope harm.","conf":"Medium",
"P":[("Opening / Framing",[],["Historical allusion"],"Founding ceremony in 1935."),
("Narrative Development / Evidence",[],["Quotation","Historical allusion"],"Shimazaki's mission statement."),
("Narrative Development / Evidence",[W,M],["Historical allusion","Irony"],"Japan descending into militarism."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Reborn in 1947 after a devastating war."),
("Narrative Development / Evidence",[W,E],[],"Peace and opposition to war as principles."),
("Narrative Development / Evidence",[I],["Historical allusion"],"Opposition to the Chatterley ruling."),
("Narrative Development / Evidence",[I],[],"Protest of an anti-espionage bill."),
("Narrative Development / Evidence",[],[],"90th anniversary; Kirino as president."),
("Narrative Development / Evidence",[],["Quotation"],"Kirino on why she was chosen."),
("Narrative Development / Evidence",[I],["Metaphor"],"'Nichibotsu' depicts erosion of free expression."),
("Narrative Development / Evidence",[I],[],"The protagonist is summoned by an ethics committee."),
("Lived Reality of Violence / Suffering",[I],["Quotation","Irony"],"Detained in a 'rehabilitation' facility.",{"unc":"Fictional coercion; could be Narrative Development."}),
("Narrative Development / Evidence",[],[],"PEN International affiliation."),
("Narrative Development / Evidence",[W,E],[],"Call to defend expression amid authoritarianism and conflict."),
("Reflection / Interpretation",[I],["Moral questioning"],"Are we witnessing ominous signs?"),
("Message / Present Relevance",[E],[],"Writers must detect and respond to dangers."),
]+B3,
"edges":[(1,2,"Thematic continuity","Mission."),(2,3,"Contrast","Cultural outreach amid descent into militarism."),(3,4,"Thematic continuity","After the war."),(4,5,"Cause and consequence","Postwar rebirth grounded in peace principles."),(5,6,"Thematic continuity","Defending expression."),(6,7,"Thematic continuity","More examples."),(7,8,"Thematic continuity","Today."),(8,9,"Thematic continuity","Kirino."),(9,10,"Thematic continuity","Novel."),(10,11,"Thematic continuity","Plot."),(11,12,"Thematic continuity","Detention."),(13,14,"Thematic continuity","PEN International."),
(3,15,"Historical analogy","Prewar militarism implicitly parallels present threats to expression.",{"temporal":"Past-to-present","conf":"Low","unc":"The comparison is implied by the column's structure."}),
(12,15,"Thematic continuity","The fictional dystopia informs the question."),(14,15,"Thematic continuity","Global call."),(15,16,"Ethical generalisation","Signs of danger ground writers' responsibility.")]}}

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
