"""Assistant draft annotations for approved articles (batch 276); human review required."""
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
BATCH=276
CASES={
"16014613":{
"scope":"Out of scope","scope_r":"A political essay on Ishiba's resignation framed by Weber's 'Politics as a Vocation'; the WWII anniversary statement and slush-fund scandal are mentioned only as political failures.","domain":"Other relevant subject","secondary":[],"rel":"Incidental","rel_r":"No human suffering is described; the war appears only as the occasion for a statement (P009).","suit":"Strong","suit_r":"A question and quotation frame a present event, evaluation, a further quotation, open questions and an imagistic close.","unc":"Retained in the corpus; out-of-scope is a draft flag.","conf":"High",
"P":[("Opening / Framing",[],["Moral questioning"],"Who merits politics as a 'calling'?"),
("Narrative Development / Evidence",[],["Quotation","Historical allusion"],"Weber's answer."),
("Narrative Development / Evidence",[],[],"Ishiba clung to power until options ran out."),
("Narrative Development / Evidence",[],["Quotation"],"Announced resignation with 'deep regret'."),
("Narrative Development / Evidence",[],["Metaphor"],"A man collapsing under the weight."),
("Reflection / Interpretation",[],[],"Departure inevitable after the election defeat."),
("Narrative Development / Evidence",[],["Quotation"],"A year ago: 'I am but an imperfect man.'"),
("Reflection / Interpretation",[],["Emotional appeal"],"A tinge of sadness; a leader who spoke his own words."),
("Reflection / Interpretation",[I],[],"Words lacked weight in action: slush funds, anniversary statement.",{"unc":"Institutional theme refers to political accountability, not violence."}),
("Reflection / Interpretation",[],["Quotation","Historical allusion"],"Churchill: criticism is easy."),
("Message / Present Relevance",[],[],"Deliberative democracy or populism?"),
("Message / Present Relevance",[E],["Quotation"],"Weber: responsibility toward the future."),
("Message / Present Relevance",[],["Metaphor","Emotional appeal"],"Heavy heart; the full moon on the eclipse night."),
]+B3,
"edges":[(1,2,"Thematic continuity","Weber answers."),(2,3,"Contrast","Weber's steadfastness contrasts with Ishiba's collapse.",{"conf":"Low"}),(3,4,"Thematic continuity","Announcement."),(4,5,"Thematic continuity","Atmosphere."),(5,6,"Thematic continuity","Inevitability."),(7,8,"Thematic continuity","His candor."),(8,9,"Contrast","Words vs action.",{"conf":"High"}),(9,10,"Ethical generalisation","Churchill's maxim generalizes the failure."),(10,11,"Thematic continuity","Where next."),(11,12,"Thematic continuity","Weber's responsibility."),(2,12,"Thematic continuity","Weber returns."),(12,13,"Thematic continuity","Closing image.")]},
"16035084":{
"scope":"In scope","scope_r":"The Asahi's turn from criticizing the military to fanning the war after the Mukden Incident, and its 1945 suspension for reporting condemnation of the atomic bombings, frame a reflection on journalistic responsibility.","domain":"Historical suffering","secondary":["War and armed conflict"],"rel":"Secondary","rel_r":"War and institutional complicity are central to the argument, but suffering is not described; the focus is press independence.","suit":"Strong","suit_r":"Two dated turning points are narrated, followed by an interpretive question and a closing act of remembrance.","unc":"Responsibility for war is the ethical frame; relevance could be Substantial.","conf":"Medium",
"P":[("Opening / Framing",[M],["Personal anecdote"],"Sept. 18 is significant twice for Asahi reporters."),
("Other",[],[],"The writer will go over it again (transition)."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"First: the Mukden Incident."),
("Narrative Development / Evidence",[W,I,M],["Historical allusion"],"The Kwantung Army engineered the incident."),
("Narrative Development / Evidence",[I,M],["Quotation","Historical allusion"],"The editorial board had vowed to resist the military."),
("Narrative Development / Evidence",[I],[],"The incident changed the paper's stance."),
("Narrative Development / Evidence",[I,M],[],"Pressure from the military and rightists; boycott."),
("Narrative Development / Evidence",[W,I,E],["Irony"],"The board leaned pro-military until fanning the war."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Second turning point: Sept. 18, 1945."),
("Narrative Development / Evidence",[I,M],["Historical allusion"],"GHQ suspended publication."),
("Narrative Development / Evidence",[I],[],"No Tokyo edition for two days."),
("Narrative Development / Evidence",[W,C,I,M],["Irony"],"Reports quoted condemnation of the atomic bombings as war crimes."),
("Reflection / Interpretation",[I,E],["Moral questioning"],"What is journalism? Distance from power."),
("Message / Present Relevance",[M,E],["Emotional appeal"],"The writer bows in remembrance of the paper's dark period."),
]+B3,
"edges":[(1,3,"Thematic continuity","First occasion."),(3,4,"Thematic continuity","The incident."),(4,6,"Cause and consequence","The incident changed the stance.",{"conf":"High"}),(5,6,"Contrast","Prior criticism vs changed stance."),(6,7,"Thematic continuity","Pressure."),(7,8,"Cause and consequence","Pressure and hardship pushed the paper toward supporting war."),
(1,9,"Thematic continuity","Second occasion."),(9,10,"Thematic continuity","Suspension."),(10,11,"Thematic continuity","Effect."),(12,10,"Cause and consequence","Atomic-bomb reporting caused the suspension.",{"conf":"High","dir":"later explanation"}),
(8,12,"Contrast","Surrender to the military contrasts with later censorship from the occupier."),
(8,13,"Ethical generalisation","Wartime complicity grounds a principle of distance from power."),(12,13,"Ethical generalisation","Occupation censorship also grounds it."),
(13,14,"Past-to-present connection","The history is applied to the present reporter's stance.",{"temporal":"Past-to-present"})]},
"16045413":{
"scope":"In scope","scope_r":"Gaza's devastation, more than 65,000 dead, a UN commission's genocide finding, the Holocaust's legacy and a call to halt the assault.","domain":"War and armed conflict","secondary":["Humanitarian crises","Historical suffering"],"rel":"Central","rel_r":"Mass killing, displacement and genocide are the organizing subject (P001-P013).","suit":"Strong","suit_r":"A poem frames present devastation, legal definition, historical analogy and a historian's reflection, closing with an urgent appeal.","unc":"The genocide characterization is attributed to a UN commission and the column's headline; Bartov's analysis is quoted, not verified.","conf":"High",
"P":[("Opening / Framing",[H,C],["Quotation","Metaphor","Emotional appeal"],"Darwish: 'We will die here, here in the last passage.'"),
("Narrative Development / Evidence",[H],["Historical allusion"],"The poem and poet."),
("Lived Reality of Violence / Suffering",[W,C,H],["Historical analogy","Emotional appeal"],"As if foreseeing Gaza: homeless, hungry and despairing."),
("Lived Reality of Violence / Suffering",[W,C],["Emotional appeal"],"Over 65,000 dead; nearly a third children."),
("Narrative Development / Evidence",[W,C,I,E],[],"UN commission concludes genocide."),
("Narrative Development / Evidence",[M,E],["Quotation","Historical allusion"],"The 1948 Genocide Convention definition."),
("Reflection / Interpretation",[M,E,C],["Historical allusion","Moral questioning","Irony"],"How could a people who endured genocide stand accused of it?"),
("Narrative Development / Evidence",[M,W],["Historical allusion"],"Bartov's book."),
("Narrative Development / Evidence",[M,H],["Historical analogy"],"Connecting Jewish fate in WWII and Palestinian plight."),
("Reflection / Interpretation",[H,M],["Quotation"],"Expulsion as 'a war of revenge for acts committed by others'."),
("Message / Present Relevance",[H,E],["Quotation"],"Bring in rather than push out; a homeland for all."),
("Message / Present Relevance",[W,E],[],"Halt the military assault."),
("Message / Present Relevance",[C,H,E],["Metaphor","Emotional appeal"],"People forced toward 'the last passage' must be saved."),
]+B3,
"edges":[(1,2,"Thematic continuity","Source."),(1,3,"Historical analogy","The poem's 'last passage' is mapped onto present Gaza.",{"temporal":"Past-to-present","conf":"High"}),(3,4,"Thematic continuity","Death toll."),(4,5,"Thematic continuity","Genocide finding."),(5,6,"Thematic continuity","Legal definition."),(6,7,"Thematic continuity","Convention's origin."),
(7,8,"Thematic continuity","Bartov addresses the question."),(8,9,"Thematic continuity","His method."),(9,10,"Thematic continuity","Revenge interpretation."),(10,11,"Thematic continuity","Resolution."),
(5,7,"Contrast","The genocide accusation contrasts with Jewish history as genocide victims.",{"conf":"High"}),
(4,12,"Ethical generalisation","The toll grounds the demand to halt the assault.",{"conf":"High"}),(12,13,"Thematic continuity","Urgency."),(1,13,"Thematic continuity","The 'last passage' returns.")]}}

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
