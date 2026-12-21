"""Assistant draft annotations for approved articles (batch 269); human review required."""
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
BATCH=269
CASES={
"15771819":{
"scope":"In scope","scope_r":"The column links the wartime incineration of documents to evade war responsibility with the Finance Ministry's destruction of Moritomo Gakuen records, arguing for accountability and honoring those who died fighting injustice.","domain":"Other relevant subject","secondary":["Historical suffering"],"rel":"Secondary","rel_r":"Institutional responsibility and accountability are central, but human suffering is invoked only through war responsibility (P004) and 'those who died fighting injustice' (P012).","suit":"Strong","suit_r":"An evocative image frames a historical case, an explicit analogy to a present scandal, moral questions and a closing demand.","unc":"'Those who died fighting injustice' is not specified; the column does not narrate the Moritomo-related suicide, so it is not inferred.","conf":"Medium",
"P":[("Opening / Framing",[],["Emotional appeal","Metaphor"],"Sadness at imagining black smoke billowing."),
("Narrative Development / Evidence",[W,I,M],["Historical allusion"],"The military destroyed documents 80 years ago."),
("Narrative Development / Evidence",[W,I,M],["Historical allusion"],"The Foreign Ministry incinerated 6,698 volumes around the defeat."),
("Narrative Development / Evidence",[W,I,E],["Historical allusion"],"Officials feared questions about war responsibility."),
("Narrative Development / Evidence",[W,I,M],["Historical allusion","Irony"],"The decision came the day after Hiroshima's atomic bombing."),
("Reflection / Interpretation",[I],["Historical analogy"],"How many documents has the Finance Ministry destroyed?"),
("Narrative Development / Evidence",[I],[],"Declassified Moritomo documents were missing vital parts."),
("Narrative Development / Evidence",[I],[],"The ministry admits destroying them."),
("Reflection / Interpretation",[I],["Historical analogy"],"Bureaucrats feared Diet questioning."),
("Narrative Development / Evidence",[I],["Quotation"],"Abe's pledge to resign if involved."),
("Reflection / Interpretation",[I,E],["Moral questioning","Irony"],"Are we to believe no politician was involved?"),
("Message / Present Relevance",[I,E,M],["Emotional appeal"],"Inconvenient documents preserve lessons and protect the honor of those who died fighting injustice."),
("Reflection / Interpretation",[I],["Moral questioning"],"Why was land sold so cheaply?"),
("Reflection / Interpretation",[I,E],["Moral questioning","Irony"],"Did the ministry think it could investigate itself and claim ignorance?"),
("Reflection / Interpretation",[E],[],"That position is wrong."),
("Reflection / Interpretation",[I],[],"Those who created and destroyed documents are still around."),
("Message / Present Relevance",[I,E],[],"Demand for thorough re-examination."),
]+B3,
"edges":[(1,2,"Thematic continuity","The image of smoke is located 80 years ago."),(2,3,"Thematic continuity","Destruction extended to the Foreign Ministry."),(3,4,"Cause and consequence","Fear of war-responsibility questioning motivated the incineration.",{"conf":"High"}),(3,5,"Thematic continuity","The date of the decision."),
(4,6,"Historical analogy","Wartime destruction is mapped to the Finance Ministry.",{"temporal":"Past-to-present","conf":"High"}),
(6,7,"Thematic continuity","Missing Moritomo documents."),(7,8,"Thematic continuity","The ministry's admission."),
(4,9,"Historical analogy","'What they feared most' parallels the wartime bureaucrats' fear.",{"temporal":"Past-to-present"}),
(10,11,"Contrast","Abe's denial is met with skepticism."),(11,13,"Thematic continuity","Further unanswered questions."),(13,14,"Thematic continuity","Questions about self-investigation."),(14,15,"Thematic continuity","The position is rejected."),(15,16,"Thematic continuity","Those responsible remain."),(16,17,"Cause and consequence","Their presence makes a re-examination possible and justified."),
(4,12,"Ethical generalisation","Document destruction to avoid responsibility grounds a principle about records as public assets.",{"conf":"High"}),
(12,17,"Thematic continuity","The principle supports the demand.")]},
"15774066":{
"scope":"Unclear","scope_r":"The canceled 1940 Tokyo Expo is tied to Japan's invasion of northeastern China and escalating war; war is context for an urban-memory essay rather than described suffering.","domain":"Historical suffering","secondary":["War and armed conflict"],"rel":"Incidental","rel_r":"The Manchurian Incident and conflict with China are named (P011, P013) but no harm is described; the focus is memory of a phantom event.","suit":"Strong","suit_r":"A walking frame, historical account, an explicit irony, present-day echoes and questions, and a return to the walk give clear functions.","unc":"Scope depends on whether war as context meets the suffering threshold.","conf":"Medium",
"P":[("Opening / Framing",[],[],"A walk to Kachidokibashi bridge."),
("Opening / Framing",[],["Personal anecdote"],"Crossing the bridge, imagining its former glory."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Completed in 1940 for a grand event."),
("Narrative Development / Evidence",[M],["Historical allusion"],"The expo never took place."),
("Narrative Development / Evidence",[],["Historical allusion"],"The planned venue, now Harumi and Toyosu."),
("Narrative Development / Evidence",[],["Historical allusion"],"Period illustrations of the venue."),
("Narrative Development / Evidence",[],["Historical allusion"],"Some 50 countries and interactive exhibits planned."),
("Narrative Development / Evidence",[],[],"A circus was planned."),
("Narrative Development / Evidence",[],["Historical allusion"],"Source book on the phantom 1940 events."),
("Reflection / Interpretation",[],["Irony"],"The timing was steeped in irony."),
("Narrative Development / Evidence",[W,M,I],["Historical allusion"],"The Manchurian Incident and withdrawal from the League of Nations."),
("Reflection / Interpretation",[W,M],["Irony"],"A celebration of peace that feels ceremonial."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Escalating conflict with China led to cancellation."),
("Narrative Development / Evidence",[M],["Personal anecdote"],"A reader finds a 1940 ticket among a grandfather's belongings."),
("Reflection / Interpretation",[M],[],"Similar mementos may be tucked away."),
("Narrative Development / Evidence",[M,E],["Quotation"],"Osaka Expo honors 1940 tickets acknowledging 'the weight of the history'."),
("Reflection / Interpretation",[],["Moral questioning"],"What is the true purpose of an expo?"),
("Reflection / Interpretation",[M],["Historical allusion"],"Expos once displayed national power or fueled yearning."),
("Message / Present Relevance",[],["Moral questioning"],"What message should the latest expo impart?"),
("Narrative Development / Evidence",[],["Personal anecdote"],"Return to the walk among condominiums."),
("Narrative Development / Evidence",[],[],"An unassuming signboard."),
("Message / Present Relevance",[M],["Metaphor"],"A remnant of a dream that never came to pass."),
]+B3,
"edges":[(1,2,"Thematic continuity","Walking across the bridge."),(2,3,"Thematic continuity","The bridge's origin."),(3,4,"Thematic continuity","The event never happened."),(4,5,"Thematic continuity","Planned venue."),(5,6,"Thematic continuity","Illustrations."),(6,7,"Thematic continuity","Plans."),(7,8,"Thematic continuity","Entertainment."),(8,9,"Thematic continuity","Source."),
(10,11,"Thematic continuity","The irony is explained by military aggression."),
(11,12,"Contrast","Aggression contrasts with billing as a peace celebration.",{"conf":"High"}),
(11,13,"Cause and consequence","Escalating conflict caused the cancellation.",{"conf":"High"}),
(14,15,"Personal-to-collective transition","One family's ticket suggests many forgotten mementos.",{"scale":"Family → society"}),
(14,16,"Past-to-present connection","Old tickets are honored at the current expo.",{"temporal":"Past-to-present"}),
(16,17,"Thematic continuity","The gesture prompts a question about expos' purpose."),(17,18,"Thematic continuity","Historical purposes."),(18,19,"Past-to-present connection","Past purposes lead to the question for the latest expo.",{"temporal":"Past-to-present"}),
(2,20,"Thematic continuity","The walk resumes."),(20,21,"Thematic continuity","The signboard."),(21,22,"Thematic continuity","Its meaning."),(4,22,"Thematic continuity","The expo that never was returns as a 'dream that never came to pass'.")]},
"15822546":{
"scope":"In scope","scope_r":"The column profiles Xu Qinxian, who refused to suppress Tiananmen protesters, was imprisoned, and whose story is tied to the unmentionable 1989 massacre.","domain":"Historical suffering","secondary":["Social tragedies"],"rel":"Substantial","rel_r":"State violence against students and punishment of dissent are a major part of the argument (P008-P016), shared with the writer's journalistic practice.","suit":"Strong","suit_r":"A filing habit frames a biography, a moral refusal, unanswered questions, a failed interview and a closing link to present censorship.","unc":"The massacre itself is not described; harm is referred to rather than shown.","conf":"High",
"P":[("Opening / Framing",[],["Personal anecdote"],"The writer's habit of filing material."),
("Opening / Framing",[],["Personal anecdote"],"Tidying growing files."),
("Opening / Framing",[],[],"Some materials make the writer pause."),
("Narrative Development / Evidence",[],[],"The Xu Qinxian dossier."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Poor family; volunteered at 15; Korean War combat."),
("Narrative Development / Evidence",[],[],"Quiet soldier promoted to major general."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Became known during the 1989 Tiananmen protests."),
("Narrative Development / Evidence",[I,E,M],["Historical allusion"],"He refused orders to suppress pro-democracy students by force."),
("Lived Reality of Violence / Suffering",[I],[],"Arrested and imprisoned for insubordination."),
("Narrative Development / Evidence",[],[],"Resurfaced in a 2011 Apple Daily scoop."),
("Narrative Development / Evidence",[E],["Quotation"],"'It's all in the past. I have no regrets.'"),
("Reflection / Interpretation",[I],[],"What was happening within the military?"),
("Reflection / Interpretation",[I,E,M],["Moral questioning"],"How was the decision made to use force against unarmed students?"),
("Narrative Development / Evidence",[],["Personal anecdote"],"Interview request unanswered."),
("Narrative Development / Evidence",[],[],"Xu died at 85."),
("Message / Present Relevance",[I,M,C],["Irony"],"The 36th anniversary of the massacre cannot be mentioned in China."),
("Message / Present Relevance",[M],["Metaphor","Emotional appeal"],"Questions remain; the writer cannot discard the file."),
]+B3,
"edges":[(1,2,"Thematic continuity","Files grow."),(2,3,"Thematic continuity","Some make the writer pause."),(3,4,"Thematic continuity","Xu's dossier is an example."),(4,5,"Thematic continuity","Biography."),(5,6,"Thematic continuity","Career."),(6,7,"Thematic continuity","Tiananmen."),(7,8,"Thematic continuity","His refusal."),
(8,9,"Cause and consequence","Insubordination led to arrest and imprisonment.",{"conf":"High"}),
(9,10,"Thematic continuity","Silence until 2011."),(10,11,"Thematic continuity","His statement."),
(8,12,"Thematic continuity","The refusal prompts questions about the military."),(12,13,"Thematic continuity","Further questions."),
(13,14,"Thematic continuity","The writer seeks answers through an interview."),(14,15,"Thematic continuity","Xu's death ends the possibility."),
(13,16,"Past-to-present connection","Questions about 1989 meet present-day censorship.",{"temporal":"Past-to-present"}),
(4,17,"Thematic continuity","The file motif returns."),(16,17,"Thematic continuity","Unanswered questions keep the file open.")]}}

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
