"""Assistant draft annotations for approved articles (batch 265); human review required."""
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
BATCH=265
CASES={
"15676328":{
"scope":"In scope","scope_r":"The article revisits the 1995 Tokyo subway sarin attack, the young followers who committed indiscriminate murder, and the unresolved social conditions the writer fears could enable similar violence; the 1995 earthquake is also mentioned.","domain":"Social tragedies","secondary":["Historical suffering"],"rel":"Central","rel_r":"The sarin attack, what drove its perpetrators, and how society should respond organize the whole column (P004-P015).","suit":"Strong","suit_r":"A 1995 frame leads to the attack anniversary, an unresolved question, Murakami's interview evidence, an interpretation of vulnerability, and a closing present-day warning.","unc":"The writer does not identify a cause for the followers' actions; 'something Aum-like' is a warning, not a prediction. Lived harm to victims is not described in detail.","conf":"High",
"P":[("Opening / Framing",[M],["Historical allusion"],"Postwar Japan and 1995 are framed as a turning point."),
("Narrative Development / Evidence",[N,M],["Historical allusion"],"The Great Hanshin Earthquake, Aum crimes and political shifts are listed as events of 1995."),
("Narrative Development / Evidence",[],["Historical allusion"],"Windows 95 adds a technological marker to the year; no target theme."),
("Narrative Development / Evidence",[C,M],["Historical allusion"],"The 30th anniversary of the sarin attack is stated; 'shook the nation' is reported impact rather than lived detail.",{"sec":"Lived Reality of Violence / Suffering"}),
("Reflection / Interpretation",[M,E],["Personal anecdote","Moral questioning"],"The writer's long reading leaves the question of how society should have responded unanswered."),
("Reflection / Interpretation",[C,M],[],"Young followers' participation in indiscriminate murder is attributed to an unidentified collective driver."),
("Message / Present Relevance",[E],[],"Warning that unless the root 'something' is addressed, something Aum-like may recur."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Murakami's book is introduced as an attempt to understand young people seeking help."),
("Narrative Development / Evidence",[M],["Quotation"],"Murakami's interviews and quoted fear that fundamental problems were unresolved."),
("Narrative Development / Evidence",[O],[],"Interviewees' reported appeal of receiving answers without agonizing; paraphrase with quoted word only.",{"unc":"Other suffering here is the social alienation/vulnerability of followers; the passage is mainly paraphrase."}),
("Narrative Development / Evidence",[],["Quotation"],"Two direct quotations illustrate the appeal of ready-made answers; no target theme in isolation."),
("Reflection / Interpretation",[O],["Metaphor"],"The writer interprets such remarks as 'hypnotic' for people feeling like social misfits."),
("Narrative Development / Evidence",[W,C],["Historical allusion"],"Assassinations and terrorist bombings worldwide in 1995 extend the context."),
("Reflection / Interpretation",[W,C],["Metaphor"],"Domestic and international incidents read as violence and a 'wavering' value system."),
("Message / Present Relevance",[E],["Emotional appeal"],"The writer wonders whether the situation persists and states nervousness about not knowing how to respond."),
("Other",[],[],"Newspaper attribution and date."),("Other",[],[],"Column separator."),("Other",[],[],"Standard column description outside the editorial.")],
"edges":[(1,2,"Thematic continuity","The turning-point claim is developed with the year's events."),
(2,3,"Thematic continuity","The list of 1995 events continues with the internet era."),
(2,4,"Thematic continuity","Aum's crimes listed for 1995 are specified as the subway sarin attack."),
(4,5,"Thematic continuity","The anniversary prompts the writer's unanswered question about society's response."),
(5,6,"Thematic continuity","The question about society becomes a question about what drove the young perpetrators."),
(6,7,"Cause and consequence","The unaddressed driver is presented as the condition for a possible resurgence.",{"conf":"High"}),
(6,8,"Thematic continuity","Murakami's book is introduced as an attempt to understand the same young people."),
(8,9,"Thematic continuity","The book introduction is developed through his interviews and stated urgency."),
(9,10,"Thematic continuity","The interviews yield accounts of Aum's appeal."),
(10,11,"Thematic continuity","The general account is illustrated by two quotations."),
(11,12,"Ethical generalisation","Individual remarks are generalized to anyone feeling like a social misfit.",{"scale":"Individual followers → socially vulnerable people"}),
(12,6,"Cause and consequence","The hypnotic appeal of ready answers offers a candidate explanation for the 'something' that drove the followers.",{"conf":"Low","unc":"The writer implies but does not assert this explanation.","dir":"later explanation points back to earlier question"}),
(13,14,"Thematic continuity","International violence joins the domestic incidents in the writer's reading of 1995."),
(4,14,"Thematic continuity","The sarin attack is one of the incidents read as signs of violence and wavering values."),
(14,15,"Past-to-present connection","The 1995 violence and value instability are asked about as a continuing present condition.",{"temporal":"Past-to-present"}),
(9,15,"Thematic continuity","Murakami's fear that nothing was resolved is echoed by the writer's present nervousness."),
(5,15,"Thematic continuity","The unanswered question of how to respond returns in the conclusion."),
(7,15,"Thematic continuity","The warning about resurgence underlies the closing anxiety.")]},
"15677305":{
"scope":"In scope","scope_r":"Miro's life is set against the Spanish Civil War, Franco's dictatorship, ruthless suppression of Catalonia and Miro's exile-like creative life.","domain":"Historical suffering","secondary":["War and armed conflict"],"rel":"Secondary","rel_r":"Political repression is a meaningful context that the writer stresses (P002, P009-P012), but the column's main argument concerns Miro's artistic evolution and continuing growth.","suit":"Strong","suit_r":"Biographical framing, an exhibition anecdote, a stylistic chronology, a reflective turn to repression and resistance, and a closing lesson give clear functions and links.","unc":"Suppression of Catalonia is summarized rather than shown; relevance could be argued as Substantial because the headline foregrounds resistance.","conf":"Medium",
"P":[("Opening / Framing",[],["Historical allusion"],"Miro's identity and birthplace introduce the subject."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Miro's opposition to fascism from the Civil War to Franco's end."),
("Opening / Framing",[],["Personal anecdote"],"The writer's earlier image of Miro's art."),
("Narrative Development / Evidence",[],["Personal anecdote"],"An exhibition visit overturns that impression."),
("Narrative Development / Evidence",[],["Personal anecdote","Quotation"],"Another visitor's overheard question conveys shared surprise."),
("Narrative Development / Evidence",[],[],"Early landscapes and meticulous detail in his 20s."),
("Narrative Development / Evidence",[],[],"Surrealism and the development of his pictorial language."),
("Narrative Development / Evidence",[],[],"Later pottery and sculpture."),
("Reflection / Interpretation",[I],[],"The writer marvels that Miro kept exploring while fighting fascism and living in adversity."),
("Lived Reality of Violence / Suffering",[I,M],["Historical allusion"],"Catalonia as the center of resistance was ruthlessly suppressed until 1975.",{"unc":"Suppression is stated generally without concrete lived detail; could be Narrative Development."}),
("Lived Reality of Violence / Suffering",[I,M],["Metaphor"],"Miro leaves his hometown and works furtively 'like an exile'."),
("Narrative Development / Evidence",[I],["Quotation"],"Miro's quoted aim to convey 'something free and fierce' while resisting the regime."),
("Narrative Development / Evidence",[],["Quotation","Historical allusion"],"Miro attributes his fierceness to lacking Picasso's skills."),
("Message / Present Relevance",[],["Emotional appeal"],"Closing lesson that humans can keep moving forward by taking on challenges."),
("Other",[],[],"Newspaper attribution and date."),("Other",[],[],"Column separator."),("Other",[],[],"Standard column description outside the editorial.")],
"edges":[(1,2,"Thematic continuity","Miro's introduction is extended to his opposition to fascism."),
(3,4,"Contrast","The writer's longstanding image is overturned by the exhibition's evidence of stylistic change.",{"conf":"High"}),
(4,5,"Thematic continuity","The writer's surprise is echoed by another visitor."),
(4,6,"Thematic continuity","The claimed evolution is evidenced through his early work."),
(6,7,"Thematic continuity","The chronology continues to surrealism."),
(7,8,"Thematic continuity","The chronology continues to pottery and sculpture."),
(8,9,"Thematic continuity","The breadth of work leads to reflection on persistence under adversity."),
(2,9,"Thematic continuity","The opening note on opposing fascism is reactivated in the reflection."),
(9,10,"Thematic continuity","The general reference to adversity is specified through Catalonia's suppression."),
(10,11,"Cause and consequence","Suppression of Catalonia is presented as the reason Miro left home and worked furtively."),
(11,12,"Thematic continuity","Exile-like work is followed by Miro's own account of free and fierce resistance."),
(12,13,"Thematic continuity","His 'fierceness' is further explained."),
(9,14,"Ethical generalisation","Miro's persistence through adversity grounds a general lesson about continuing to grow.",{"scale":"Individual artist → humans generally"}),
(4,14,"Thematic continuity","The exhibition experience informs the closing reflection.")]},
"15683750":{
"scope":"In scope","scope_r":"The column mourns a Gaza-based colleague killed in an Israeli attack, quoting his testimony of air raids, loss and fear, and setting his death against the war's death toll.","domain":"War and armed conflict","secondary":["Humanitarian crises"],"rel":"Central","rel_r":"Mansour's wartime testimony, his death and collective grief in Gaza are the organizing subject throughout (P001-P017).","suit":"Strong","suit_r":"Quoted testimony, the writer's personal narrative of learning of the death, a scale shift to Gaza's toll and a closing commemoration give clear roles and links.","unc":"The circumstances of the attack are not described; the death toll is as reported by the column.","conf":"High",
"P":[("Opening / Framing",[W,C],["Personal anecdote","Emotional appeal"],"Mansour's stories are introduced as showing people in the war are like anyone else."),
("Lived Reality of Violence / Suffering",[W,C,H],["Emotional appeal"],"His words from a city nobody could escape conveyed a harrowing reality."),
("Lived Reality of Violence / Suffering",[W,C,E],["Quotation","Moral questioning"],"Mansour asks whether being born under Hamas rule is a crime he must pay for."),
("Lived Reality of Violence / Suffering",[W,C],["Quotation","Personal anecdote","Emotional appeal"],"He hid to weep so his family would not see."),
("Lived Reality of Violence / Suffering",[W,C,H],["Quotation","Metaphor","Emotional appeal"],"Memories of nightly air raids 'imprinted onto the fabric of relief tents'."),
("Lived Reality of Violence / Suffering",[W,C],["Quotation","Emotional appeal"],"The pain of being robbed makes him wish he had never had anything."),
("Reflection / Interpretation",[W],["Quotation"],"Resolve to keep living despite loss."),
("Narrative Development / Evidence",[W,C],["Quotation","Irony"],"'Routine life' resumes right after the cease-fire is shattered."),
("Narrative Development / Evidence",[],["Personal anecdote"],"The writer reads the report on March 24 and goes home."),
("Narrative Development / Evidence",[W,C],["Personal anecdote"],"Next morning the writer learns of Mansour's death in an Israeli attack.",{"sec":"Lived Reality of Violence / Suffering","unc":"Calibrated with user 2026-12-20: a reported death or toll is also Lived Reality of Violence / Suffering; which role is primary is for review."}),
("Lived Reality of Violence / Suffering",[C],["Personal anecdote","Emotional appeal"],"The writer is speechless.",{"unc":"Writer's own grief; could be Reflection."}),
("Reflection / Interpretation",[W,C],["Personal anecdote","Emotional appeal"],"Priceless life ends in a flash in war; the writer had assumed a colleague would be safe."),
("Reflection / Interpretation",[C],["Emotional appeal"],"The writer judges that wish sadly fragile."),
("Narrative Development / Evidence",[W,C],[],"Nearly 18 months of war and more than 50,000 lives lost.",{"sec":"Lived Reality of Violence / Suffering","unc":"Calibrated with user 2026-12-20: a reported death or toll is also Lived Reality of Violence / Suffering; which role is primary is for review."}),
("Reflection / Interpretation",[W,C],["Metaphor","Emotional appeal"],"The writer's tears are nothing against the 'oceans of tears' in Gaza."),
("Narrative Development / Evidence",[W,C],["Quotation"],"Mansour's loss of trust in the world and resolve to keep writing and photographing."),
("Message / Present Relevance",[E],["Metaphor","Emotional appeal"],"His last wishes are 'etched' in the writer's heart."),
("Other",[],[],"Newspaper attribution and date."),("Other",[],[],"Column separator."),("Other",[],[],"Standard column description outside the editorial.")],
"edges":[(1,2,"Thematic continuity","The general character of his stories is developed through the conditions they conveyed."),
(2,3,"Thematic continuity","The harrowing reality is illustrated by quoted testimony."),
(3,4,"Thematic continuity","Testimony continues with hidden grief."),
(4,5,"Thematic continuity","Testimony continues with memories of air raids."),
(5,6,"Thematic continuity","Testimony continues with the pain of loss."),
(6,7,"Contrast","The wish never to have had anything is answered by 'And yet, we must keep living.'",{"conf":"High"}),
(7,8,"Thematic continuity","Resolve to live is followed by the resumption of 'routine life' after the cease-fire collapsed."),
(8,9,"Thematic continuity","The last report is placed in the writer's evening."),
(9,10,"Contrast","Reading his report one night is juxtaposed with learning of his death the next morning."),
(10,11,"Cause and consequence","News of the death leaves the writer speechless.",{"conf":"High"}),
(11,12,"Thematic continuity","Speechlessness develops into reflection on war and the assumption of safety."),
(12,13,"Thematic continuity","The assumption is judged a fragile wish."),
(13,14,"Thematic continuity","Personal grief is placed beside the war's duration and toll."),
(14,15,"Personal-to-collective transition","The writer's tears for one colleague are set against the collective grief of Gaza.",{"conf":"High","scale":"Individual → Gaza population"}),
(10,15,"Personal-to-collective transition","The loss of one colleague is related to the much wider grief in Gaza.",{"scale":"Individual → Gaza population"}),
(15,16,"Thematic continuity","Collective grief returns to Mansour's own words."),
(6,16,"Contrast","Loss and despair are held against his resolve to keep writing and photographing."),
(7,16,"Thematic continuity","'We must keep living' anticipates his commitment to keep working."),
(16,17,"Thematic continuity","His stated commitment becomes the last wishes the writer carries."),
(1,17,"Thematic continuity","The opening appreciation of his stories frames the closing commemoration.")]}}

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
