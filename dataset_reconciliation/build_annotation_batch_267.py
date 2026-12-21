"""Assistant draft annotations for approved articles (batch 267); human review required."""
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
BATCH=267
CASES={
"15715122":{
"scope":"Out of scope","scope_r":"The column concerns Japan-U.S. tariff negotiations in 1995 and 2025; 'sword', 'battlefield' and kendo imagery are metaphors and no human suffering or harm is described.","domain":"Other relevant subject","secondary":[],"rel":"Incidental","rel_r":"No passage presents pain, violence or loss; the only security reference is host-nation cost-sharing as a bargaining chip (P011).","suit":"Strong","suit_r":"A 1995 negotiation anecdote frames a clear historical analogy to the 2025 talks, with a kendo motif carried through to a closing exhortation.","unc":"Retained in the approved corpus; out-of-scope is a draft flag for reviewer decision.","conf":"High",
"P":[("Opening / Framing",[],["Historical allusion"],"U.S. frustration over Japan's closed market (1995)."),
("Narrative Development / Evidence",[],["Historical allusion"],"Threat of a 100-percent tariff on luxury cars."),
("Narrative Development / Evidence",[],["Metaphor","Historical allusion"],"Washington 'brandished the sword' of punitive tariffs in 1995."),
("Narrative Development / Evidence",[],["Historical allusion"],"Hashimoto flies to Switzerland for the talks."),
("Narrative Development / Evidence",[],["Personal anecdote","Quotation"],"Kantor's gift of a shinai and praise of kendo."),
("Narrative Development / Evidence",[],["Quotation","Irony"],"Hashimoto's retort about needing perseverance with Kantor."),
("Narrative Development / Evidence",[],["Personal anecdote"],"Hashimoto guides the shinai tip to his throat."),
("Reflection / Interpretation",[],["Metaphor"],"The gesture symbolized fierce talks and resolve."),
("Narrative Development / Evidence",[],["Metaphor"],"Kendo's boundary lines: stay within them."),
("Reflection / Interpretation",[],["Metaphor","Historical analogy"],"The 2025 talks are vexing because no one knows where the lines are."),
("Narrative Development / Evidence",[],["Moral questioning"],"Cars, rice, steel and base cost-sharing may be bargaining chips.",{"unc":"Questions are rhetorical-strategic, arguably not moral questioning."}),
("Reflection / Interpretation",[],["Quotation","Metaphor","Irony"],"Trump plays athlete and referee: 'I make the rules.'"),
("Narrative Development / Evidence",[],[],"Trump inserts himself into talks without warning."),
("Reflection / Interpretation",[],["Metaphor"],"Likely only the opening act of a familiar drama."),
("Narrative Development / Evidence",[],["Quotation","Historical allusion"],"Hashimoto's 1995 call for reasonable talks within global rules."),
("Message / Present Relevance",[],[],"How can Japan protect its interests while curbing U.S. behavior?"),
("Message / Present Relevance",[],["Metaphor"],"Eyes turn to Ishiba stepping onto the 'economic battlefield'."),
("Message / Present Relevance",[],["Metaphor"],"Ishiba must act like a kendo lead fighter."),
]+B3,
"edges":[(1,2,"Thematic continuity","Frustration escalates into a tariff threat."),(2,3,"Thematic continuity","The threat is framed as a sword."),(3,4,"Thematic continuity","Hashimoto goes to face the talks."),(4,5,"Thematic continuity","The meeting opens with the shinai gift."),(5,6,"Thematic continuity","Hashimoto replies."),(6,7,"Thematic continuity","He adds a theatrical gesture."),(7,8,"Ethical generalisation","The gesture is interpreted as a symbol of the talks.",{"conf":"Low","unc":"Interpretive generalisation, not a moral principle."}),
(9,10,"Contrast","Kendo's clear lines contrast with the absence of lines in the 2025 talks.",{"conf":"High"}),
(10,11,"Thematic continuity","Uncertainty is illustrated by possible bargaining chips."),(11,12,"Cause and consequence","The bewildering standoff is attributed to Trump making the rules."),(12,13,"Thematic continuity","Trump's unpredictability is illustrated."),(13,14,"Thematic continuity","The behavior is framed as a familiar drama."),
(8,10,"Historical analogy","The 1995 negotiation is mapped onto the 2025 talks.",{"temporal":"Past-to-present"}),
(15,16,"Past-to-present connection","Hashimoto's 1995 aim is restated as today's challenge.",{"temporal":"Past-to-present"}),
(16,17,"Thematic continuity","The challenge falls to Ishiba."),(17,18,"Thematic continuity","The kendo motif returns as a directive."),(5,18,"Thematic continuity","The shinai motif from 1995 frames the closing advice.")]},
"15735978":{
"scope":"In scope","scope_r":"The column revisits the Vietnam War, elite decision-making, the war's harm to civilians (children and farmers), veterans' PTSD and the duty to preserve painful memory.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Central","rel_r":"The war's causes, its civilian and veteran toll and lessons from it organize the whole column (P001-P010).","suit":"Strong","suit_r":"Historical framing, Halberstam's personal responsibility, contrast between official and reported truth, civilian harm, and a closing past-to-present lesson.","unc":"Civilian and veteran harm is summarized in two passages rather than narrated in detail.","conf":"High",
"P":[("Opening / Framing",[W,I],["Historical allusion","Irony","Metaphor"],"The 'best and brightest' steered the U.S. into the Vietnam 'quagmire'."),
("Narrative Development / Evidence",[W,I,M],["Historical allusion"],"Halberstam's 500 interviews on how elites led to disaster."),
("Narrative Development / Evidence",[W,E],["Personal anecdote"],"Halberstam's sense of personal responsibility and initial belief in the cause."),
("Narrative Development / Evidence",[W],["Quotation","Personal anecdote"],"His quoted former confidence in American values."),
("Narrative Development / Evidence",[W,I],["Historical allusion"],"The domino theory justified intervention."),
("Narrative Development / Evidence",[W,I],["Irony"],"Official optimism vs reports of a resilient enemy winning local trust."),
("Lived Reality of Violence / Suffering",[W,C,I],["Emotional appeal"],"Journalists' images of harm to civilians, especially children and farmers, spark antiwar sentiment."),
("Lived Reality of Violence / Suffering",[W,M,O],["Historical allusion"],"Fall of Saigon 50 years ago; veterans' psychological toll and recognition of PTSD.",{"sec":"Narrative Development / Evidence"}),
("Reflection / Interpretation",[M,E],["Quotation"],"Halberstam: the present seeks to obliterate the past; do not accept it lightly."),
("Message / Present Relevance",[M,E],[],"Preserve painful memories and learn from past mistakes; still relevant today."),
]+B3,
"edges":[(1,2,"Thematic continuity","The elites' role is investigated by Halberstam."),(2,3,"Thematic continuity","His investigation is driven by personal responsibility."),(3,4,"Thematic continuity","His former belief is quoted."),
(4,6,"Contrast","His initial belief in the U.S. cause contrasts with ground reports of a resilient enemy."),
(5,6,"Contrast","The official justification and optimism contrast with correspondents' reports.",{"conf":"High"}),
(6,7,"Thematic continuity","Reporting of 'truths' extends to civilian harm."),
(7,8,"Thematic continuity","Civilian harm is followed by defeat and veterans' trauma."),
(1,8,"Cause and consequence","Elite decisions are presented as leading the U.S. into a war that ended in defeat."),
(8,9,"Thematic continuity","The anniversary leads to Halberstam's letter on memory."),
(9,10,"Ethical generalisation","His words are generalized into a duty to preserve painful memory.",{"conf":"High"}),
(7,10,"Past-to-present connection","The war's harms ground a lesson stated as relevant today.",{"temporal":"Past-to-present"}),
(3,10,"Personal-to-collective transition","Halberstam's personal responsibility becomes a general obligation to learn from mistakes.",{"scale":"Individual journalist → society"})]},
"15749738":{
"scope":"In scope","scope_r":"Kastner's wartime diary, the end of WWII in Europe, Russia's invasion of Ukraine and a historical analogy to the Anschluss frame a critique of condoning aggression.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Central","rel_r":"War, totalitarianism and the failure to learn from it organize the column (P001-P014).","suit":"Strong","suit_r":"A diary anecdote frames the 80th anniversary, Churchill's warning, a present-day analogy and a closing quotation that generalizes the lesson.","unc":"The equation of the U.S. 'peace plan' with appeasement is the writer's analogy; it is recorded as analogy, not equivalence.","conf":"High",
"P":[("Opening / Framing",[W,M],["Historical allusion","Personal anecdote"],"Kastner secretly kept a diary resisting the Nazis."),
("Narrative Development / Evidence",[W,M],["Quotation","Historical allusion","Metaphor"],"Liberation ends the blackout: 'The light is back on in the window!'"),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Villagers remove Nazi symbols."),
("Narrative Development / Evidence",[W,M],["Quotation","Metaphor","Emotional appeal"],"'The flag of freedom fluttered.'"),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Germany surrendered 80 years ago."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Jubilation in Britain and the U.S."),
("Reflection / Interpretation",[W,I,E],["Historical allusion","Quotation"],"Churchill: punishing Hitler is pointless if a police state replaces the invaders."),
("Reflection / Interpretation",[W],["Irony"],"Churchill's apprehension may have proven valid."),
("Narrative Development / Evidence",[W,I,E],["Irony"],"Putin's annexation and invasion are condoned in the White House 'peace plan'."),
("Reflection / Interpretation",[E],["Moral questioning"],"'How can this be?'"),
("Message / Present Relevance",[W,M,E],["Historical analogy","Historical allusion"],"The world ignored the Anschluss; the lesson resonates now."),
("Narrative Development / Evidence",[W,M],["Historical allusion","Metaphor"],"Kastner's 'The Animals' Conference' about humans unable to stop fighting."),
("Reflection / Interpretation",[W,C,E],["Quotation","Metaphor","Irony"],"'Wars, agony and stupidity everywhere... they don't try to learn anything.'"),
("Message / Present Relevance",[E],["Emotional appeal"],"'These words sting.'"),
]+B3,
"edges":[(1,2,"Thematic continuity","The diary records liberation."),(2,3,"Thematic continuity","Liberation scenes continue."),(3,4,"Thematic continuity","The scene culminates in the flag of freedom."),(4,5,"Thematic continuity","The diary is dated to the surrender 80 years ago."),(5,6,"Thematic continuity","Victory celebrations."),
(6,7,"Contrast","Jubilation is qualified by Churchill's warning.",{"conf":"High"}),(7,8,"Thematic continuity","The warning is judged prescient."),
(8,9,"Past-to-present connection","Churchill's warning is applied to Russia and the U.S. peace plan.",{"temporal":"Past-to-present"}),
(9,10,"Thematic continuity","The present situation prompts a moral question."),
(9,11,"Historical analogy","Condoning Crimea's annexation is compared with ignoring the Anschluss.",{"temporal":"Past-to-present","conf":"High"}),
(1,12,"Thematic continuity","The column returns to Kastner's postwar work."),(12,13,"Thematic continuity","The storybook is quoted."),
(13,14,"Thematic continuity","The quotation is received with personal sting."),
(11,13,"Ethical generalisation","The failure to learn from history is generalized through the elephants' lament."),
(13,9,"Past-to-present connection","The postwar lament is implicitly applied to present failures.",{"conf":"Low","unc":"Implicit application; the text does not explicitly connect P013 to P009.","dir":"later quotation interprets earlier present-day case"})]}}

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
