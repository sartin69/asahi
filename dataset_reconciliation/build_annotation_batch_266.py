"""Assistant draft annotations for approved articles (batch 266); human review required."""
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
BATCH=266
CASES={
"15690579":{
"scope":"In scope","scope_r":"The column connects the March 2025 Myanmar earthquake to the 2008 cyclone, the junta's earlier refusal of aid, ongoing civil war and the suffering of a people 'silenced by oppression'.","domain":"Natural disasters","secondary":["Humanitarian crises","War and armed conflict"],"rel":"Central","rel_r":"Disaster casualties, blocked aid, civil war and repression are the organizing subject (P003-P012).","suit":"Strong","suit_r":"Vivid disaster footage opens; a historical comparison with 2008, a colleague's testimony, the civil-war context, a resistance poem and a closing hope give several linked functions.","unc":"Casualty figures are as reported by the military; the writer's hope about the regime's intent is explicitly tentative.","conf":"High",
"P":[("Opening / Framing",[N],["Emotional appeal"],"Social-media videos of a collapsing building and cascading water open the column."),
("Narrative Development / Evidence",[N],[],"The scenes come from Bangkok after the March 28 earthquake."),
("Narrative Development / Evidence",[N,C],[],"Epicenter in Myanmar; reported dead and missing climb.",{"sec":"Lived Reality of Violence / Suffering","unc":"Calibrated with user 2026-12-20: a reported death or toll is also Lived Reality of Violence / Suffering; which role is primary is for review."}),
("Reflection / Interpretation",[N,I,M],["Historical allusion","Historical analogy"],"The quake under military rule evokes the cyclone of 17 years earlier."),
("Narrative Development / Evidence",[N,H,I],["Historical allusion"],"The regime then refused international aid for about three weeks."),
("Lived Reality of Violence / Suffering",[H,I],["Quotation","Personal anecdote"],"A colleague recalls being turned away by soldiers at a checkpoint.",{"unc":"The testimony concerns obstruction of reporting rather than victims' harm; could be Narrative Development."}),
("Lived Reality of Violence / Suffering",[N,C,I],["Historical allusion"],"About 140,000 dead and missing; international condemnation."),
("Narrative Development / Evidence",[N,H,I],[],"This time the regime quickly called for international help."),
("Narrative Development / Evidence",[W,I],[],"Civil war continues; Myanmar remains isolated under sanctions."),
("Narrative Development / Evidence",[W,I],["Personal anecdote","Historical allusion"],"The writer introduces a collection of resistance poems."),
("Lived Reality of Violence / Suffering",[W,C,I],["Quotation","Metaphor","Emotional appeal"],"A father's poem for his martyred son: 'blood-soaked democracy', fallen flowerets on the asphalt."),
("Message / Present Relevance",[N,C,I,E],["Metaphor","Emotional appeal"],"A natural disaster adds a layer of suffering to an oppressed people; hope that aid reflects intent to put lives first."),
]+B3,
"edges":[(1,2,"Thematic continuity","The videos are located in Bangkok after the earthquake."),
(2,3,"Thematic continuity","Attention shifts from Bangkok to the epicenter in Myanmar and the toll."),
(3,4,"Historical analogy","The current quake under military rule recalls the 2008 cyclone under the same kind of regime.",{"temporal":"Past-to-present"}),
(4,5,"Thematic continuity","The cyclone memory is developed through the refusal of aid."),
(5,6,"Thematic continuity","The refusal is illustrated by a colleague's checkpoint testimony."),
(5,7,"Cause and consequence","Refusal of aid is juxtaposed with the eventual toll and condemnation.",{"conf":"Low","unc":"The column implies but does not assert that the refusal raised the toll."}),
(5,8,"Contrast","The 2008 refusal of aid contrasts with this regime's prompt request for assistance.",{"conf":"High"}),
(8,9,"Thematic continuity","The aid request is set within ongoing civil war and isolation."),
(9,10,"Thematic continuity","The resistance against military rule is voiced through a poetry collection."),
(10,11,"Thematic continuity","The collection is illustrated by a quoted poem."),
(11,12,"Thematic continuity","The poem's grief informs the claim that the people are already silenced by oppression."),
(3,12,"Thematic continuity","The disaster's toll returns as 'another layer of suffering'."),
(9,12,"Thematic continuity","Civil war and oppression are the earlier layer the disaster compounds."),
(8,12,"Thematic continuity","The aid request is reinterpreted with hope that it reflects concern for life.")]},
"15695299":{
"scope":"In scope","scope_r":"A biography of Iwo Jima flag raiser Ira Hayes, his postwar trauma and early death, connected to the battle's nearly 30,000 dead and a moral question about why they died.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Central","rel_r":"The battle, Hayes' wartime use as a symbol and his troubled death organize the column, culminating in reflection on lives manipulated by power (P003-P016).","suit":"Strong","suit_r":"Biographical sequence, a turn to a recent controversy, and an explicit reflection and present-day link give clear stages and links.","unc":"The link between Hayes' wartime experience and his death relies on a cited book's inference ('must have been deeply troubled').","conf":"High",
"P":[("Opening / Framing",[],["Historical allusion"],"Hayes' birth and Pima heritage introduce the subject."),
("Narrative Development / Evidence",[],[],"Personal temperament."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Pearl Harbor and his enlistment."),
("Narrative Development / Evidence",[W,C,M],["Historical allusion"],"The photo taken on one of the bloodiest Pacific battlegrounds."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Description of the flag-raising photograph."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Pulitzer Prize and the memorial."),
("Narrative Development / Evidence",[W,I],["Irony"],"Survivors mobilized for national prestige; surviving when comrades died made him a hero."),
("Lived Reality of Violence / Suffering",[W,O],["Historical allusion"],"Per a book, Hayes must have been deeply troubled.",{"unc":"Psychological suffering is inferred by the cited authors."}),
("Lived Reality of Violence / Suffering",[O],[],"Found dead from alcohol poisoning and exposure in 1955."),
("Lived Reality of Violence / Suffering",[O],["Emotional appeal"],"He was 32.",{"unc":"A single-sentence paragraph whose force depends on P009."}),
("Narrative Development / Evidence",[],[],"Transition: his name returns to the news."),
("Narrative Development / Evidence",[I],["Irony"],"The photo is temporarily deleted from the Defense Department site under anti-DEI policy."),
("Narrative Development / Evidence",[M,E],[],"The caption had recalled Native Americans' contributions and sacrifices."),
("Reflection / Interpretation",[W,C,M,I,E],["Moral questioning","Emotional appeal"],"Iwo Jima as manipulation of lives by power; nearly 30,000 dead; 'What did those men die for? How can peace be built?'"),
("Message / Present Relevance",[M,E],["Quotation"],"Ishiba's quoted pledge to keep examining the past."),
("Message / Present Relevance",[W,M],["Historical allusion"],"80 years since Japan's defeat this summer."),
]+B3,
"edges":[(1,2,"Thematic continuity","Biography continues with character."),
(3,4,"Thematic continuity","Enlistment leads to Iwo Jima."),
(4,5,"Thematic continuity","The battle is linked to the photo."),
(5,6,"Thematic continuity","The photo's acclaim."),
(6,7,"Thematic continuity","The photo's fame leads to state use of the survivors."),
(7,8,"Contrast","Public heroism contrasts with private distress.",{"conf":"High"}),
(8,9,"Cause and consequence","His distress is presented as the background to his death.",{"conf":"Low","unc":"The text juxtaposes rather than asserts causation."}),
(9,10,"Thematic continuity","His age at death."),
(11,12,"Thematic continuity","The news concerns the photo's deletion."),
(12,13,"Contrast","Deletion under anti-DEI policy contrasts with the caption honoring Native American sacrifice."),
(7,14,"Ethical generalisation","State use of the flag raisers supports the claim that Iwo Jima's history is one of manipulation of lives by power.",{"scale":"Individual → soldiers on both sides"}),
(12,14,"Thematic continuity","The latest political use of the photo extends the pattern of manipulation."),
(9,14,"Personal-to-collective transition","Hayes' death leads to the collective toll and moral questions.",{"scale":"Individual → ~30,000 dead"}),
(14,15,"Past-to-present connection","The question of how to build peace is connected to a present leader's pledge.",{"temporal":"Past-to-present"}),
(15,16,"Thematic continuity","The pledge is set against the 80th anniversary of defeat."),
(4,14,"Thematic continuity","'One of the bloodiest battlegrounds' is quantified in the reflection.")]},
"15696873":{
"scope":"Unclear","scope_r":"The column is about trade policy, China's WTO accession and Trump's tariffs; human harm appears only as metaphorical 'economic war' and a speculative 'global tragedy'.","domain":"Other relevant subject","secondary":[],"rel":"Incidental","rel_r":"Suffering is invoked only through the economic-war framing (P012) and the closing worry about a global tragedy (P017); no concrete harm is described.","suit":"Strong","suit_r":"A poetic quotation frames a historical account, a turn to present tariffs, and a return to the verse for a closing interpretation; functions and links are clear.","unc":"Whether economic disruption counts as in-scope suffering is a corpus-scope decision for the reviewer; the article is retained.","conf":"Medium",
"P":[("Opening / Framing",[],["Quotation","Metaphor"],"A Song Dynasty line opens the column."),
("Narrative Development / Evidence",[],["Historical allusion"],"The verse's appearance in the People's Daily in 1999."),
("Narrative Development / Evidence",[],["Historical allusion","Metaphor"],"Jiang Zemin used it for China's WTO momentum."),
("Other",[],[],"Transition signalling historical context."),
("Narrative Development / Evidence",[],["Historical allusion"],"Post-Soviet commitment to free trade."),
("Narrative Development / Evidence",[],["Historical allusion"],"Jiang's diplomacy and internal persuasion."),
("Narrative Development / Evidence",[],["Historical allusion"],"China joins the WTO in 2001 and accelerates growth."),
("Reflection / Interpretation",[],[],"A quarter-century later, a consequence of China's rise and U.S. decline may be visible."),
("Reflection / Interpretation",[],[],"Question whether the economic order faces irreversible change."),
("Narrative Development / Evidence",[],["Metaphor"],"Trump's announcement sends 'shock waves'."),
("Narrative Development / Evidence",[],["Quotation","Irony"],"Trump's triumphant declaration leaves observers speechless."),
("Reflection / Interpretation",[W],["Metaphor"],"Question whether the uniform tariff amounts to declaring 'economic war'.",{"unc":"War theme is metaphorical only."}),
("Narrative Development / Evidence",[],[],"Details of reciprocal tariffs."),
("Reflection / Interpretation",[],["Irony"],"Harm may rebound on the United States."),
("Reflection / Interpretation",[],["Quotation","Metaphor"],"Return to the verse: 'All water flows to the east.'"),
("Reflection / Interpretation",[],["Metaphor"],"Questions where the 'east' points."),
("Message / Present Relevance",[O],["Emotional appeal"],"Wondering whether the world stands at the brink of global tragedy.",{"unc":"'Global tragedy' is speculative and unspecified."}),
]+B3,
"edges":[(1,2,"Thematic continuity","The quote is located in the People's Daily."),
(2,3,"Thematic continuity","Its use by Jiang is explained."),
(3,5,"Thematic continuity","The WTO push is given historical context."),
(5,6,"Thematic continuity","Context continues with Jiang's diplomacy."),
(6,7,"Cause and consequence","Negotiations result in WTO membership and rapid growth."),
(7,8,"Cause and consequence","China's integration is linked to the present shift in power.",{"temporal":"Past-to-present"}),
(8,9,"Thematic continuity","The power shift raises a question about the economic order."),
(9,10,"Thematic continuity","Trump's announcement is introduced as the disruptor."),
(10,11,"Thematic continuity","The announcement is quoted."),
(11,12,"Contrast","Trump's triumphal framing contrasts with the characterization as economic war."),
(12,13,"Thematic continuity","Tariff details extend the description."),
(13,14,"Contrast","Aggressive tariffs are expected to harm the U.S. itself."),
(1,15,"Thematic continuity","The column returns to the opening verse."),
(15,16,"Thematic continuity","The second line prompts questions about direction."),
(16,17,"Thematic continuity","Uncertainty about direction leads to the fear of global tragedy."),
(7,15,"Past-to-present connection","The verse that symbolized China's WTO entry is reread in light of current events.",{"temporal":"Past-to-present"})]}}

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
