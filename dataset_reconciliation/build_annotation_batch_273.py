"""Assistant draft annotations for approved articles (batch 273); human review required."""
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
BATCH=273
CASES={
"15946512":{
"scope":"In scope","scope_r":"The column contrasts Murayama's 1995 apology for Japan's wartime acts with Ishiba's decision to forgo an 80th-anniversary statement, arguing leaders must reflect on wartime history.","domain":"Historical suffering","secondary":["War and armed conflict"],"rel":"Substantial","rel_r":"Responsibility for wartime acts and remembrance is the central ethical concern, but the column is about political statements rather than the suffering itself.","suit":"Strong","suit_r":"A news frame, historical evidence of Murayama's resolve, a sharp contrast with Ishiba, and a closing message on trust.","unc":"Victims of the war are not described; relevance depends on whether official apology counts as substantial engagement with suffering.","conf":"Medium",
"P":[("Opening / Framing",[W,M],["Historical allusion"],"Ishiba plans no 80th-anniversary statement."),
("Narrative Development / Evidence",[M],[],"No Cabinet or personal statement, breaking a 1995 practice."),
("Narrative Development / Evidence",[M],["Historical allusion"],"Statements every 10 years since Murayama."),
("Narrative Development / Evidence",[I],[],"Deference to LDP conservatives who cite the Abe Statement."),
("Reflection / Interpretation",[W,M,E],["Historical allusion"],"Murayama Statement as Japan's unequivocal apology for wartime acts."),
("Narrative Development / Evidence",[E],["Quotation","Historical allusion"],"Murayama: only his Cabinet could do it."),
("Narrative Development / Evidence",[],["Historical allusion"],"His coalition government."),
("Narrative Development / Evidence",[E],["Quotation"],"'If we fail, I'll resign.'"),
("Narrative Development / Evidence",[E],[],"He lobbied and secured unanimous approval."),
("Narrative Development / Evidence",[M,E],[],"Ishiba's commitment to confronting the past."),
("Narrative Development / Evidence",[W,M],["Quotation"],"80th anniversary as the last milestone with survivors alive."),
("Reflection / Interpretation",[I],["Irony"],"He forgoes a statement to avoid party backlash."),
("Reflection / Interpretation",[E],["Irony"],"One leader risked office to issue it; another avoids it to keep office."),
("Message / Present Relevance",[M,E],[],"Leaders must reflect at milestones; Ishiba should have stood his ground."),
("Narrative Development / Evidence",[E],["Quotation","Historical allusion"],"Murayama's closing aphorism on trust."),
("Message / Present Relevance",[M,E],[],"Never forgetting the past is the foundation of trust."),
]+B3,
"edges":[(1,2,"Thematic continuity","Detail of the decision."),(2,3,"Thematic continuity","The tradition."),(1,4,"Cause and consequence","The decision is attributed to deference to conservatives."),(3,5,"Thematic continuity","The question leads back to Murayama."),(5,6,"Thematic continuity","Murayama's memoir."),(6,7,"Thematic continuity","His coalition."),(7,8,"Thematic continuity","His resolve."),(8,9,"Cause and consequence","His resolve and lobbying yield approval."),
(10,12,"Contrast","Ishiba's professed commitment contrasts with his decision.",{"conf":"High"}),(10,11,"Thematic continuity","His remark."),
(8,13,"Contrast","Murayama's willingness to resign contrasts with Ishiba's caution.",{"conf":"High"}),(12,13,"Thematic continuity","The contrast stated."),
(13,14,"Ethical generalisation","The contrast grounds a principle that leaders must reflect on history."),
(15,16,"Past-to-present connection","Murayama's 1995 aphorism is applied as a present principle.",{"temporal":"Past-to-present"}),(14,16,"Thematic continuity","The message culminates in trust.")]},
"15948594":{
"scope":"In scope","scope_r":"The column uses Godzilla and Astro Boy to trace Japan's experience of atomic bombing, Bikini fallout, the Fukushima disaster, renewed nuclear construction and present nuclear threats.","domain":"War and armed conflict","secondary":["Natural disasters","Historical suffering"],"rel":"Substantial","rel_r":"Nuclear harm (bombing, fallout, Fukushima) is developed across passages (P006-P017), shared with a cultural analysis of nuclear symbolism.","suit":"Strong","suit_r":"A symbolic pair frames linguistic analysis, historical evidence, a present turn, rhetorical questions and a reflective close.","unc":"Suffering is referenced through 'extreme grief' and disasters rather than described concretely.","conf":"Medium",
"P":[("Opening / Framing",[W],["Metaphor"],"Godzilla as the horror of nuclear weapons."),
("Opening / Framing",[],["Metaphor"],"Astro Boy as peaceful use of nuclear power."),
("Reflection / Interpretation",[],["Quotation"],"Kato: Godzilla inspired terror, Astro Boy hope."),
("Narrative Development / Evidence",[W],[],"'Kaku' has an ominous ring."),
("Narrative Development / Evidence",[],[],"'Genshiryoku' is associated with a bright future."),
("Reflection / Interpretation",[W,M],["Irony"],"As an atomic-bombed nation Japan held high hopes for nuclear power."),
("Narrative Development / Evidence",[W,M],["Historical allusion","Irony"],"The U.S. considered gifting Hiroshima a nuclear plant."),
("Narrative Development / Evidence",[W,N,M,I],["Historical allusion"],"Bikini fallout spurred anti-nuclear movements; Washington sought to 'pacify' Tokyo."),
("Reflection / Interpretation",[],[],"Inconceivable today."),
("Narrative Development / Evidence",[N,I],["Metaphor","Historical allusion"],"The safety myth shattered after Fukushima."),
("Narrative Development / Evidence",[I],["Irony"],"Government advancing new plant construction in the 80th anniversary year."),
("Reflection / Interpretation",[],["Moral questioning","Metaphor"],"How could this be? Astro Boy returns."),
("Reflection / Interpretation",[W],["Metaphor"],"Godzilla as high-spirited as ever."),
("Narrative Development / Evidence",[W,E],[],"Superpower leaders threaten nuclear use."),
("Narrative Development / Evidence",[W],["Quotation","Irony"],"A politician praised for 'Nuclear armament is the cheapest option.'"),
("Message / Present Relevance",[E],["Moral questioning"],"How should we deal with nuclear power?"),
("Message / Present Relevance",[W,N,M],["Metaphor","Emotional appeal"],"We learned Godzilla's power through extreme grief; Astro Boy hopes became disillusionment."),
("Message / Present Relevance",[],["Irony"],"'Isn't that usually the case?'"),
]+B3,
"edges":[(1,2,"Contrast","Godzilla and Astro Boy embody opposing sides.",{"conf":"High"}),(2,3,"Thematic continuity","Kato's reading."),(4,5,"Contrast","Two Japanese words for nuclear carry opposite connotations.",{"conf":"High"}),(5,6,"Thematic continuity","Hope for peaceful use."),
(6,7,"Thematic continuity","U.S. gift idea."),(8,7,"Cause and consequence","Bikini fallout and protest motivated the 'peace offering'.",{"conf":"High","dir":"later explanation of earlier proposal"}),(7,9,"Contrast","Then conceivable, now inconceivable."),
(6,10,"Contrast","Hopes for nuclear power are shattered by Fukushima."),(10,11,"Contrast","Despite Fukushima, new construction proceeds."),(11,12,"Thematic continuity","Astro Boy returns."),(12,13,"Thematic continuity","Godzilla too."),(13,14,"Thematic continuity","Nuclear threats."),(14,15,"Thematic continuity","Domestic remark."),
(15,16,"Thematic continuity","Leads to question."),(1,17,"Thematic continuity","Godzilla returns as grief."),(10,17,"Thematic continuity","Fukushima as disillusionment."),(17,18,"Ethical generalisation","Experience generalized.")]},
"15963388":{
"scope":"In scope","scope_r":"The sculptor of the original Hachiko statue died in the 1945 Yamanote air raid, his works burned and the statue was requisitioned for metal; the column recovers his memory.","domain":"War and armed conflict","secondary":["Historical suffering"],"rel":"Secondary","rel_r":"War loss is a meaningful turn (P007, P009-P011) in a column mainly about Hachiko and the sculptor's art.","suit":"Strong","suit_r":"A famous icon frames a hidden history, biography, wartime loss, recovery by his son and a closing scene.","unc":"The air raid is described factually without broader civilian toll.","conf":"Medium",
"P":[("Opening / Framing",[],[],"Hachiko as Japan's most famous dog."),
("Narrative Development / Evidence",[],["Historical allusion"],"Hachiko's devotion story."),
("Opening / Framing",[W,M],["Irony"],"The current statue is the second; the original sculptor died in an air raid."),
("Narrative Development / Evidence",[],[],"Retrospective of Teru Ando."),
("Narrative Development / Evidence",[],[],"Ando's training and Kaijin-sha."),
("Narrative Development / Evidence",[],[],"The meaning of 'kai' and his style."),
("Narrative Development / Evidence",[W,M],["Historical allusion"],"Kaijin-sha kept its style while wartime art promoted prestige."),
("Narrative Development / Evidence",[],[],"Chosen to create the first Hachiko."),
("Lived Reality of Violence / Suffering",[W,M,I],["Historical allusion","Irony"],"Real Hachi at the unveiling; statue requisitioned for metal in 1944."),
("Lived Reality of Violence / Suffering",[W,C,M],["Historical allusion"],"Ando died in a shelter during the Yamanote incendiary raid."),
("Lived Reality of Violence / Suffering",[W,M],[],"Most works perished; his name faded."),
("Narrative Development / Evidence",[M],[],"His son recreated the statue."),
("Narrative Development / Evidence",[],[],"Plaster prototype on show."),
("Narrative Development / Evidence",[],[],"Comparison with the second statue."),
("Message / Present Relevance",[M],["Personal anecdote"],"At Shibuya, Hachiko gazes straight ahead amid young people."),
]+B3,
"edges":[(1,2,"Thematic continuity","Hachiko's story."),(2,3,"Contrast","The familiar statue hides a lost original."),(3,4,"Thematic continuity","Retrospective."),(4,5,"Thematic continuity","Biography."),(5,6,"Thematic continuity","Style."),(6,7,"Contrast","His gentle style contrasts with wartime propaganda art."),(7,8,"Thematic continuity","Commission."),
(8,9,"Thematic continuity","Unveiling and loss."),(9,10,"Thematic continuity","Ando's death."),(10,11,"Cause and consequence","The raid destroyed his works and memory faded.",{"conf":"High"}),
(11,12,"Contrast","Despite loss, the image endured and was recreated."),(12,13,"Thematic continuity","Prototype."),(13,14,"Thematic continuity","Comparison."),
(3,10,"Thematic continuity","The opening fact is narrated."),(10,15,"Past-to-present connection","The war-lost sculptor's work endures in present-day Shibuya.",{"temporal":"Past-to-present"})]}}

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
