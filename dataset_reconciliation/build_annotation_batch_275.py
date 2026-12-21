"""Assistant draft annotations for approved articles (batch 275); human review required."""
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
BATCH=275
CASES={
"15982875":{
"scope":"In scope","scope_r":"The column links Live Aid's 1985 famine relief to Bono's condemnation of Israel's government amid UN-confirmed famine in Gaza, lamenting the loss of global solidarity.","domain":"Humanitarian crises","secondary":["War and armed conflict"],"rel":"Central","rel_r":"Famine, starvation and the absence of help organize the column (P001-P013).","suit":"Strong","suit_r":"A personal memory of Live Aid frames a 40-year comparison, Bono's statement, UN data and a closing ethical lament.","unc":"Bono's 'man-made famine' characterization is quoted, not adopted as a causal claim.","conf":"High",
"P":[("Opening / Framing",[H,M],["Historical allusion"],"Live Aid 1985 for African famine relief."),
("Narrative Development / Evidence",[H],["Historical allusion"],"Scale of the event."),
("Narrative Development / Evidence",[H,C,E],["Personal anecdote","Quotation","Emotional appeal"],"The writer watched; Geldof: 'There are people dying now.'"),
("Narrative Development / Evidence",[H,E],[],"More than $100 million donated."),
("Narrative Development / Evidence",[W,H],[],"Forty years on, Bono speaks on Gaza."),
("Lived Reality of Violence / Suffering",[W,H,C,M],["Quotation","Personal anecdote","Historical analogy","Emotional appeal"],"Starving children in Gaza recall Ethiopia: 'Another man-made famine.'"),
("Narrative Development / Evidence",[H],[],"Bono kept distance from Middle East politics."),
("Narrative Development / Evidence",[],["Quotation"],"'I have generally tried to stay out...'"),
("Reflection / Interpretation",[W,I,E],["Quotation","Emotional appeal"],"Netanyahu's government 'deserves our categorical and unequivocal condemnation'."),
("Lived Reality of Violence / Suffering",[W,H,C],[],"UN-linked experts confirm famine; half a million face starvation and death."),
("Narrative Development / Evidence",[H],["Historical allusion"],"Gaza is only the fifth declared famine."),
("Reflection / Interpretation",[H,E,M],["Historical analogy"],"Forty years ago solidarity surged; today it is absent."),
("Message / Present Relevance",[H,E],["Emotional appeal"],"If even the impulse to help is lost, the tragedy is greater."),
]+B3,
"edges":[(1,2,"Thematic continuity","Scale."),(2,3,"Thematic continuity","The writer's memory."),(3,4,"Cause and consequence","Geldof's appeal drove donations.",{"conf":"High"}),(4,5,"Thematic continuity","Forty years later."),(5,6,"Thematic continuity","Bono's statement."),
(1,6,"Historical analogy","Bono maps the Ethiopian famine onto Gaza.",{"temporal":"Past-to-present","conf":"High"}),
(6,7,"Thematic continuity","His usual stance."),(7,8,"Thematic continuity","Quoted."),(8,9,"Contrast","His reticence gives way to condemnation.",{"conf":"High"}),
(6,10,"Thematic continuity","Famine is confirmed by experts."),(10,11,"Thematic continuity","Rarity."),
(4,12,"Contrast","1985 solidarity contrasts with today's absence.",{"conf":"High","temporal":"Past-to-present"}),(12,13,"Ethical generalisation","Loss of solidarity is judged a greater tragedy."),(10,13,"Thematic continuity","The people in need.")]},
"16002640":{
"scope":"In scope","scope_r":"Shigemitsu's account of the surrender ceremony, officials evading responsibility, and averting direct military administration, with a reminder that fighting continued after Aug. 15.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Secondary","rel_r":"Defeat and accountability are central, but human suffering appears only in the reference to continued fighting (P014) and the 'stark reality of defeat' (P008).","suit":"Strong","suit_r":"A documentary chronology, an account of evaded responsibility, a turning point, interpretive questions and a closing message to the media.","unc":"Relevance may be Substantial if responsibility for war is treated as in-scope ethical content.","conf":"Medium",
"P":[("Opening / Framing",[W,M],["Historical allusion"],"Shigemitsu signed the surrender and kept notes."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Up at 3 a.m.; aboard the Missouri at 9."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"MacArthur's speech; signature at 9:04."),
("Narrative Development / Evidence",[W,I],["Irony"],"Government disarray; everyone denying responsibility."),
("Reflection / Interpretation",[I,E],["Quotation"],"'Beyond lamentable' that no officials could be found."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Shigemitsu and Umezu named six days before."),
("Narrative Development / Evidence",[E],["Quotation"],"The emperor: 'I am sorry to assign you this task.'"),
("Lived Reality of Violence / Suffering",[W],[],"The stark reality of defeat felt after the ceremony.",{"unc":"Abstract; little lived detail."}),
("Narrative Development / Evidence",[W,I],[],"Allies announce occupation policy."),
("Narrative Development / Evidence",[W,I],[],"Military administration with English as official language."),
("Narrative Development / Evidence",[W],[],"He persuades MacArthur to accept indirect administration."),
("Reflection / Interpretation",[W,M],[],"Sept. 2's significance: Japan spared military administration."),
("Reflection / Interpretation",[W,M],["Moral questioning"],"Did the war end on Aug. 15?"),
("Lived Reality of Violence / Suffering",[W,C],[],"Fighting continued in China and the northern islands.",{"unc":"Fighting is noted without description of harm."}),
("Reflection / Interpretation",[W,E],[],"The difficulty of accepting defeat and responsibility."),
("Message / Present Relevance",[M,E],[],"Media must face history and pass on what happened."),
]+B3,
"edges":[(1,2,"Thematic continuity","Morning of the ceremony."),(2,3,"Thematic continuity","Signing."),(1,4,"Thematic continuity","The notes reveal disarray."),(4,5,"Thematic continuity","His anger."),(4,6,"Cause and consequence","Evasion delayed the naming of representatives."),(6,7,"Thematic continuity","Emperor's words."),
(3,8,"Thematic continuity","After the signing."),(8,9,"Thematic continuity","Occupation policy."),(9,10,"Thematic continuity","Shock."),(10,11,"Contrast","He reverses the plan."),(11,12,"Cause and consequence","His intervention spared Japan military administration.",{"conf":"High"}),
(12,13,"Thematic continuity","Significance raises a question."),(13,14,"Contrast","Aug. 15 as the end contrasts with continued fighting."),
(4,15,"Ethical generalisation","Officials' evasion grounds the lesson about taking responsibility."),(15,16,"Past-to-present connection","The difficulty of accepting responsibility calls for present media duty.",{"temporal":"Past-to-present"})]},
"16007668":{
"scope":"In scope","scope_r":"A Beijing military-parade photo of Xi, Putin and Kim is contrasted with the 1987 INF signing amid Russia's ongoing invasion of Ukraine, North Korean troops and a 'divided world'.","domain":"War and armed conflict","secondary":[],"rel":"Secondary","rel_r":"War and militarism frame the argument (P010, P013) but no harm is described; the focus is symbolic politics.","suit":"Strong","suit_r":"A present image frames a personal memory, a 38-year contrast, a critique and a closing call.","unc":"No concrete suffering; relevance could be Incidental.","conf":"Medium",
"P":[("Opening / Framing",[],[],"Xi flanked by Putin and Kim."),
("Narrative Development / Evidence",[],[],"Beijing ceremony aired live."),
("Reflection / Interpretation",[],[],"Will this be a 'historic photograph'?"),
("Reflection / Interpretation",[],[],"Memorable photos depend on era and interest."),
("Narrative Development / Evidence",[W,M],["Historical allusion","Personal anecdote"],"Reagan and Gorbachev signing the INF Treaty."),
("Narrative Development / Evidence",[W,M],["Quotation","Historical allusion"],"'The first nuclear arms reduction in history.'"),
("Narrative Development / Evidence",[M],["Personal anecdote"],"As a student, the image seemed to point toward peace."),
("Other",[],[],"'That was 38 years ago.' (temporal transition)"),
("Reflection / Interpretation",[],["Historical analogy"],"Nothing uplifting about the trio photo."),
("Narrative Development / Evidence",[W],[],"Invasion continues; China backs Russia; North Korean troops in Ukraine."),
("Reflection / Interpretation",[W],["Emotional appeal","Metaphor"],"The photo depresses as an image of a divided world."),
("Narrative Development / Evidence",[W],["Irony"],"Xi spoke repeatedly of 'peace'."),
("Reflection / Interpretation",[W,E],["Irony"],"The parade was a show of power; peace needs no missiles."),
("Reflection / Interpretation",[],["Moral questioning"],"How will the photo be remembered?"),
("Message / Present Relevance",[W,E],[],"Things can be done; do not dismiss them as from another world."),
]+B3,
"edges":[(1,2,"Thematic continuity","Occasion."),(2,3,"Thematic continuity","Question of historic status."),(3,4,"Thematic continuity","General reflection."),(4,5,"Thematic continuity","Personal choice."),(5,6,"Thematic continuity","Headline."),(6,7,"Thematic continuity","Personal reaction."),
(7,9,"Contrast","The hopeful 1987 photo contrasts with the depressing trio.",{"conf":"High","temporal":"Past-to-present"}),(9,10,"Cause and consequence","The war context explains the lack of uplift."),(10,11,"Thematic continuity","Divided world."),
(12,13,"Contrast","Talk of peace contrasts with a show of military power.",{"conf":"High"}),(3,14,"Thematic continuity","The historic-photo question returns."),(11,15,"Thematic continuity","Divided world prompts a call to act."),(14,15,"Thematic continuity","Closing.")]}}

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
