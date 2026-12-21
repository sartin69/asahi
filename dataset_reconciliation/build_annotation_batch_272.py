"""Assistant draft annotations for approved articles (batch 272); human review required."""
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
BATCH=272
CASES={
"15907907":{
"scope":"In scope","scope_r":"The Trinity test, the unquestioned decision to bomb Japan, Truman's lack of regret, and the continuing nuclear threat are the subject.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Central","rel_r":"The decision to use atomic weapons and the ongoing nuclear threat organize the column (P001-P016).","suit":"Strong","suit_r":"A historical sequence, quoted decision-makers, an emotional reaction, a present-day turn with data, and a closing quotation.","unc":"Victims are not described directly; relevance rests on the weapon's devastation and moral responsibility.","conf":"High",
"P":[("Opening / Framing",[W,M],["Historical allusion"],"First nuclear detonation, July 16, 1945."),
("Narrative Development / Evidence",[W,M],["Metaphor","Emotional appeal"],"A blinding flash ushers in a new era."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"News of Trinity conveyed to leaders."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Truman and Churchill at Potsdam."),
("Narrative Development / Evidence",[W,M],["Quotation","Irony","Metaphor"],"'Babies satisfactorily born.'"),
("Narrative Development / Evidence",[W,I,E],[],"Scientists' warnings failed to sway Truman."),
("Narrative Development / Evidence",[W,I,E],["Historical allusion"],"Use of the bomb was never seriously debated."),
("Narrative Development / Evidence",[W,I],["Quotation","Irony"],"'Unanimous, automatic, unquestioned agreement.'"),
("Narrative Development / Evidence",[W,E],["Moral questioning"],"A docudrama asks Truman if the decision was morally difficult."),
("Narrative Development / Evidence",[W,I,E],["Quotation"],"'Hell no, I made it like that.'"),
("Reflection / Interpretation",[E],["Emotional appeal"],"Enough to make one tremble with anger."),
("Message / Present Relevance",[W,M],["Metaphor"],"80 years on, the world remains under nuclear terror."),
("Narrative Development / Evidence",[W],[],"12,340 nuclear warheads."),
("Narrative Development / Evidence",[W],[],"Numbers rising again."),
("Message / Present Relevance",[W,E],[],"No winners in nuclear war."),
("Message / Present Relevance",[W,C],["Quotation"],"Einstein: WWIV with sticks and stones."),
]+B3,
"edges":[(1,2,"Thematic continuity","The test's significance."),(1,3,"Thematic continuity","News of success."),(3,4,"Thematic continuity","Potsdam."),(4,5,"Thematic continuity","How Churchill heard."),
(6,7,"Contrast","Scientists' warnings contrast with the absence of debate."),(7,8,"Thematic continuity","Churchill's account."),(9,10,"Thematic continuity","Truman's reply."),
(10,11,"Cause and consequence","Truman's words provoke anger.",{"conf":"High"}),
(6,10,"Contrast","Warnings of devastation contrast with Truman's casual dismissal."),
(1,12,"Past-to-present connection","The 1945 test is linked to the present nuclear shadow.",{"temporal":"Past-to-present","conf":"High"}),
(12,13,"Thematic continuity","Warhead count."),(13,14,"Thematic continuity","Trend."),(14,15,"Ethical generalisation","Rising arsenals ground the principle of no winners."),(15,16,"Thematic continuity","Einstein's warning.")]},
"15922028":{
"scope":"Out of scope","scope_r":"An essay on Snufkin, freedom and solitude; World War II is mentioned only as the context in which Jansson created the Moomins.","domain":"Other relevant subject","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"War appears in a single passage (P011) as background to the author's creativity.","suit":"Strong","suit_r":"A quotation frames character analysis, exhibition context, the author's view, biography and personal interpretation.","unc":"Retained in the corpus; out-of-scope is a draft flag.","conf":"High",
"P":[("Opening / Framing",[],["Quotation"],"Snufkin on freedom and admiration."),
("Narrative Development / Evidence",[],["Metaphor"],"Snufkin as philosophical wanderer."),
("Reflection / Interpretation",[],[],"Advice against attachment."),
("Narrative Development / Evidence",[],[],"His seasonal ritual of departing and returning."),
("Narrative Development / Evidence",[],[],"Tokyo exhibition."),
("Narrative Development / Evidence",[],[],"Admirers gather at his illustrations."),
("Reflection / Interpretation",[],[],"His appeal rooted in freedom."),
("Narrative Development / Evidence",[],[],"Jansson reflected on his contradictions."),
("Narrative Development / Evidence",[],["Quotation"],"Longing for freedom drawn to solitude."),
("Reflection / Interpretation",[],["Quotation"],"'A self-centered weakness.'"),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Jansson created the Moomins to escape wartime turmoil between hostile powers."),
("Narrative Development / Evidence",[],["Personal anecdote"],"Advice to keep gemstones as memories."),
("Narrative Development / Evidence",[],["Quotation","Metaphor"],"'Keep things in your head than in a suitcase.'"),
("Reflection / Interpretation",[],["Personal anecdote"],"He travels because he composes only when tested by harsh environments."),
("Reflection / Interpretation",[],[],"He embraces solitude with dignity."),
("Message / Present Relevance",[],["Emotional appeal"],"Something profoundly moving in that image."),
]+B3,
"edges":[(1,2,"Thematic continuity","The speaker."),(2,3,"Thematic continuity","The advice."),(2,4,"Thematic continuity","His ritual."),(5,6,"Thematic continuity","Exhibition."),(6,7,"Thematic continuity","His appeal."),(7,8,"Thematic continuity","The author's view."),(8,9,"Thematic continuity","Citation."),
(9,10,"Contrast","Freedom is qualified as containing weakness."),(11,2,"Cause and consequence","Wartime turmoil prompted the creation of the Moomin world.",{"conf":"Low","dir":"background explains character origin"}),(12,13,"Thematic continuity","His words."),(4,14,"Thematic continuity","The seasonal departure is interpreted."),(14,15,"Thematic continuity","Solitude."),(15,16,"Thematic continuity","The writer is moved.")]},
"15943536":{
"scope":"In scope","scope_r":"Two soldiers hide in a tree for two years on Iejima after the Battle of Okinawa while U.S. forces deport islanders and build a base; the column links this to the August anniversaries and the war dead.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Central","rel_r":"Wartime ordeal, displacement and the war dead organize the column (P001-P015).","suit":"Strong","suit_r":"A survival narrative, contrast with U.S. actions, a film scene, a present-day fact, a historiographical maxim and a closing resolve.","unc":"Details come via a film adaptation and historical summary.","conf":"High",
"P":[("Opening / Framing",[W,M],["Historical allusion"],"Surrender in Okinawa did not bring immediate peace."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Two soldiers hole up in a banyan tree."),
("Narrative Development / Evidence",[W],[],"Sashida and Yamaguchi fleeing U.S. soldiers."),
("Lived Reality of Violence / Suffering",[W,C],["Emotional appeal"],"Hiding by day, scavenging at night."),
("Lived Reality of Violence / Suffering",[W,C],["Emotional appeal"],"Presuming families killed, praying daily to go home."),
("Lived Reality of Violence / Suffering",[W],[],"Two years in the tree."),
("Reflection / Interpretation",[W],[],"What were U.S. forces doing?"),
("Lived Reality of Violence / Suffering",[W,H,I],[],"Islanders deported; half the island bulldozed into a base."),
("Narrative Development / Evidence",[W,M],[],"The film 'Ki no Ue no Guntai'."),
("Narrative Development / Evidence",[],[],"Actor plays the recruit modeled after Sashida."),
("Lived Reality of Violence / Suffering",[W,M],["Quotation","Emotional appeal"],"'This island will probably never go back to being what it was.'"),
("Message / Present Relevance",[W,I],["Irony"],"35 percent of Iejima remains a U.S. base."),
("Reflection / Interpretation",[M],["Quotation","Historical allusion"],"Carr: the present understood in light of the past."),
("Reflection / Interpretation",[W,C,M],["Moral questioning","Historical allusion"],"What was WWII about? Hiroshima, Nagasaki, war's end."),
("Message / Present Relevance",[W,M,E],["Emotional appeal"],"Prayers for the war dead and resolve never to go to war."),
]+B3,
"edges":[(1,2,"Thematic continuity","No immediate peace illustrated."),(2,3,"Thematic continuity","The soldiers."),(3,4,"Thematic continuity","Daily survival."),(4,5,"Thematic continuity","Their hopes."),(5,6,"Thematic continuity","Duration."),(6,7,"Thematic continuity","Meanwhile..."),
(4,8,"Contrast","The soldiers' hiding is juxtaposed with U.S. transformation of the island."),
(2,9,"Thematic continuity","The ordeal is adapted into a film."),(9,10,"Thematic continuity","Cast."),(10,11,"Thematic continuity","Scene."),
(11,12,"Past-to-present connection","The character's prediction is confirmed by today's base.",{"temporal":"Past-to-present","conf":"High"}),(8,12,"Cause and consequence","The postwar base-building results in today's base presence."),
(12,13,"Ethical generalisation","The Iejima case illustrates Carr's maxim."),(13,14,"Thematic continuity","The maxim prompts a question about the war."),
(14,15,"Past-to-present connection","The August dates ground a present resolve.",{"temporal":"Past-to-present"}),(5,15,"Personal-to-collective transition","Individual soldiers' ordeal leads to prayers for all war dead.",{"scale":"Individuals → all war dead"})]}}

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
