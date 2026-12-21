"""Assistant draft labels for 15316869; human review required."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
read=lambda p:[json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
A={x["Article ID"]:x for x in read(R/"dataset_reconciliation/approved_computational_corpus_413.jsonl")}
S={x["canonical_url"].rstrip("/").split("/")[-1]:x for x in read(R/"dataset_reconciliation/cleaned_master_dataset.jsonl")}
aid="15316869"; a=A[aid]; body=S[aid]["body"].split("\n\n")
tn=["War / armed conflict","Civilian suffering or casualties","Humanitarian crisis / displacement / hunger / aid","Natural disaster or public-health catastrophe","Historical memory / atrocity / trauma","Institutional violence / state or organizational responsibility","Ethical responsibility / justice / obligation","Other suffering (describe)"]
tk=["theme_war_armed_conflict","theme_civilian_suffering_casualties","theme_humanitarian_displacement_hunger_aid","theme_natural_disaster_public_health","theme_historical_memory_atrocity_trauma","theme_institutional_violence_responsibility","theme_ethical_responsibility_justice","theme_other_suffering"]
fn=["Personal anecdote","Historical allusion","Metaphor","Irony","Quotation","Moral questioning","Historical analogy","Emotional appeal"]
fk=["feature_personal_anecdote","feature_historical_allusion","feature_metaphor","feature_irony","feature_quotation","feature_moral_questioning","feature_historical_analogy","feature_emotional_appeal"]
P=[
("Opening / Framing",["War / armed conflict","Civilian suffering or casualties","Historical memory / atrocity / trauma"],["Emotional appeal"],"The lead frames Okinawa’s wartime tragedy by anchoring it to the U.S. landing and its timing."),
("Narrative Development / Evidence",["War / armed conflict","Civilian suffering or casualties","Historical memory / atrocity / trauma"],["Historical allusion","Emotional appeal"],"The location, cave, number of residents, deaths, and desperate circumstances establish the event’s scale."),
("Narrative Development / Evidence",["Historical memory / atrocity / trauma"],["Historical allusion"],"The article cites the municipal history as a documentary source for victims’ names and ages."),
("Narrative Development / Evidence",["Civilian suffering or casualties","Historical memory / atrocity / trauma"],["Emotional appeal"],"The list of three young victims makes the loss concrete through ages and names."),
("Reflection / Interpretation",["Civilian suffering or casualties","Historical memory / atrocity / trauma","Ethical responsibility / justice / obligation"],["Moral questioning","Emotional appeal"],"The passage challenges the label ‘mass suicide’ by emphasizing that most victims were children."),
("Opening / Framing",["War / armed conflict","Historical memory / atrocity / trauma"],["Moral questioning","Quotation"],"A direct question introduces the explanation, followed by a villager’s reported wartime reasoning."),
("Narrative Development / Evidence",["War / armed conflict","Historical memory / atrocity / trauma"],["Quotation","Historical allusion"],"The narrative identifies a villager’s experience on the Chinese front and describes his action in the cave."),
("Narrative Development / Evidence",["War / armed conflict","Historical memory / atrocity / trauma","Civilian suffering or casualties"],["Quotation","Historical allusion"],"Testimony links a woman’s return from Manchuria with fear about the treatment of women after defeat."),
("Narrative Development / Evidence",["Civilian suffering or casualties","Historical memory / atrocity / trauma"],["Quotation","Emotional appeal"],"The reported words convey the perceived choice between suicide and capture, explicitly as testimony."),
("Reflection / Interpretation",["War / armed conflict","Civilian suffering or casualties","Historical memory / atrocity / trauma","Ethical responsibility / justice / obligation"],["Historical analogy","Cause and consequence","Emotional appeal"],"The article interprets prior Japanese violence in China as returning through the cave residents’ fear; this is the column’s causal reading."),
("Narrative Development / Evidence",["War / armed conflict","Historical memory / atrocity / trauma"],["Historical allusion"],"A historical account connects the Japanese forces in Okinawa with soldiers transferred from China’s battlefields."),
("Reflection / Interpretation",["War / armed conflict","Civilian suffering or casualties","Historical memory / atrocity / trauma","Ethical responsibility / justice / obligation"],["Metaphor","Moral questioning","Emotional appeal"],"The writer generalizes from the event to blurred victim-perpetrator and civilian-soldier boundaries and the sacrifice of the weak."),
("Message / Present Relevance",["War / armed conflict","Historical memory / atrocity / trauma","Ethical responsibility / justice / obligation"],["Historical allusion","Emotional appeal"],"Okinawa Memorial Day is presented as a present occasion to reflect on past wartime horrors."),
("Message / Present Relevance",["Historical memory / atrocity / trauma","Ethical responsibility / justice / obligation"],["Quotation","Moral questioning","Emotional appeal"],"The editorial urges readers to attend seriously to the distressing words left by the dead and their implications."),
("Other",[],[],"Publication attribution and date."),
("Other",[],[],"Column separator."),
("Other",[],[],"Generic Vox Populi column description; not part of the article’s argument."),
]
assert len(body)==len(P),(len(body),len(P))
thesis="This Okinawa Memorial Day editorial recounts civilian deaths in a cave during the Battle of Okinawa, including the reported fears and wartime experiences that shaped the deaths. It connects violence committed in China, fear in Okinawa, and a present-day ethical appeal to remember the dead."
art={"record_type":"article","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"annotator":"Assistant draft — user review","codebook":"v0.2","scope_fit":"In scope","scope_rationale":"The article centrally examines wartime civilian deaths, historical violence, fear, and memorial responsibility; retain it as a strong example within the approved corpus.","scope_confidence":"High","primary_domain":"War and armed conflict","secondary_domains":["Historical suffering","Civilian suffering or casualties","Ethical responsibility / justice / obligation"],"thematic_relevance":"Central","relevance_rationale":"Nearly the whole editorial narrates the Battle of Okinawa cave deaths, wartime testimony, violence in China, and the ethical meaning of remembrance.","relevance_confidence":"High","narrative_suitability":"Strong","suitability_rationale":"It moves from a specific tragedy and named victims through testimony and historical context to an interpretive generalization and explicit present-day memorial appeal.","suitability_confidence":"High","uncertainty":"The label ‘mass suicide’ is problematized by the article. Reported testimony and the causal interpretation about prior violence shaping later fear should remain attributed to the source; do not recast them as independently verified motivations for every victim.","adjudication":{"scope_fit":"","primary_domain":"","relevance":"","suitability":"","rationale":""},"draft_status":"Assistant draft — user review","screening_conflict_cue":a["Conflict category (screening cue)"],"screening_keywords":a["Keywords responsible for selection"],"source_provenance":a["Source provenance"],"scope_evidence_ids":[f"{aid}-P001",f"{aid}-P002",f"{aid}-P005",f"{aid}-P010",f"{aid}-P012",f"{aid}-P013",f"{aid}-P014"],"relevance_evidence_ids":[f"{aid}-P001",f"{aid}-P002",f"{aid}-P005",f"{aid}-P008",f"{aid}-P010",f"{aid}-P011",f"{aid}-P012",f"{aid}-P013"],"suitability_evidence_ids":[f"{aid}-P001",f"{aid}-P002",f"{aid}-P003",f"{aid}-P005",f"{aid}-P006",f"{aid}-P008",f"{aid}-P010",f"{aid}-P011",f"{aid}-P012",f"{aid}-P013",f"{aid}-P014"],"article_thesis_draft":thesis}
out=[art]
for i,(role,th,fe,note) in enumerate(P,1):
 sid=f"{aid}-P{i:03d}"; txt=body[i-1]
 uncertain=i in (5,6,7,8,9,10,11,12)
 out.append({"record_type":"paragraph","article_id":aid,"headline":a["Headline"],"publication_date":a["Publication date"],"canonical_url":a["Original Asahi URL"],"paragraph_index":i,"segment_id":sid,"text":txt,"annotator":"Assistant draft — user review","codebook":"v0.2","primary_role":role,"secondary_role":None,"confidence":"Medium" if uncertain else "High","uncertainty":uncertain,"uncertainty_note":"Interpretive, attributed, or generalized historical claim; review whether the source supports this function and causal reading." if uncertain else "","evidence_sentence_ids":[sid+"-S01"],"evidence_text":txt,"themes":th,"theme_labels":{k:("Yes" if n in th else "No") for k,n in zip(tk,tn)},"no_target_theme":"Yes" if not th else "No","rhetorical_features":fe,"rhetorical_feature_labels":{k:("Yes" if n in fe else "No") for k,n in zip(fk,fn)},"note":note,"draft_status":"Assistant draft — user review"})
spec=[
(1,2,"Thematic continuity","The opening’s event and timing are followed by the cave location, deaths, and circumstances."),
(2,3,"Thematic continuity","The casualty account is followed by a named documentary source for the victims."),
(3,4,"Thematic continuity","The cited register is illustrated with the names and ages of child victims."),
(4,5,"Contrast","The children’s ages challenge the seemingly voluntary framing implied by ‘mass suicide.’"),
(5,6,"Thematic continuity","The emphasis on children’s deaths leads to the question of how the tragedy occurred."),
(6,7,"Cause and consequence","The villager’s reported wartime reasoning is followed by his act of setting the fire; relation reflects the article’s account."),
(7,8,"Thematic continuity","A second reported account broadens the explanation from one villager to another person’s remembered fear."),
(8,9,"Thematic continuity","The woman’s reported warning is given as direct quoted speech in the next paragraph."),
(9,10,"Cause and consequence","The reported fear is interpreted alongside prior violence committed in China as contributing to suicidal action; this is the editorial’s causal interpretation."),
(10,11,"Historical analogy","The article’s account of violence in China is connected to the later Okinawa battlefield through soldiers’ histories."),
(11,12,"Thematic continuity","The military-historical link leads to a general reflection on blurred moral and social boundaries in war."),
(12,13,"Past-to-present connection","The reflection on war’s historical horrors leads to present memorial observance and remembrance."),
(13,14,"Ethical generalisation","The invitation to reflect on history is specified as attending to the dead’s words and implications."),
(2,12,"Ethical generalisation","The specific cave deaths become the basis for a general statement about the weak being sacrificed in war."),
(10,12,"Thematic continuity","The account of fear shaped by prior violence informs the later interpretation of victim and perpetrator boundaries."),
(1,13,"Past-to-present connection","The opening’s wartime tragedy is revisited through the current Memorial Day reflection."),
(1,14,"Thematic continuity","The opening’s account of deaths is ultimately linked to the appeal to listen to the dead’s words."),
]
for s,t,typ,why in spec:
 si,ti=f"{aid}-P{s:03d}",f"{aid}-P{t:03d}"; st,tt=body[s-1],body[t-1]
 out.append({"record_type":"relationship","article_id":aid,"source_segment_id":si,"target_segment_id":ti,"relationship_type":typ,"direction":f"{si} → {ti}","source_evidence_text":st,"target_evidence_text":tt,"evidence_text":why+" Source: "+st+" Target: "+tt,"evidence_sentence_ids":[si+"-S01",ti+"-S01"],"confidence":"Medium","uncertainty":True,"uncertainty_note":"Candidate relationship for human review; reported motivations and causal interpretation are source-attributed, and the generalization about war is interpretive.","edge_status":"Positive candidate edge — unreviewed; scan still needs review.","draft_status":"Assistant draft — user review"})
out_path=R/"outputs/full_corpus_annotation/annotation_batch_197.jsonl"
with out_path.open("w",encoding="utf-8") as f:
 for x in out: f.write(json.dumps(x,ensure_ascii=False)+"\n")
print(f"wrote {len(out)} records for {aid}; paragraphs={len(P)} edges={len(spec)}")
