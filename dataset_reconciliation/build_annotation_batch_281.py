"""Assistant draft annotations for approved articles (batch 281); human review required."""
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
BATCH=281
CASES={
"16250233":{
"scope":"Unclear","scope_r":"A reflection on the Showa Era's 100th year: its peace-pledging name broken by war, Hando's 40-year cycles of victory and defeat, and a warning to read history correctly; war is discussed historically without described suffering.","domain":"Historical suffering","secondary":["War and armed conflict"],"rel":"Secondary","rel_r":"War and historical responsibility are meaningful (P006-P007, P010, P014-P015) but harm is not described; focus is historical interpretation.","suit":"Strong","suit_r":"An ominous scene frames the era's naming, an irony, a historian's model, a personal application, present critique and a closing warning.","unc":"Scope depends on whether historical responsibility without described harm meets the threshold.","conf":"Medium",
"P":[("Opening / Framing",[],["Metaphor","Historical allusion"],"Storm at the dying emperor's villa portends a tumultuous era."),
("Narrative Development / Evidence",[],["Historical allusion"],"Emperor Taisho dies in 1926."),
("Narrative Development / Evidence",[],["Historical allusion"],"The Showa Era dawns."),
("Narrative Development / Evidence",[],["Historical allusion"],"Yoshida proposed the name."),
("Narrative Development / Evidence",[],["Quotation","Historical allusion"],"Inspired by 'all nations are in harmony'."),
("Reflection / Interpretation",[W,E],["Irony"],"A pledge for peace Japan later broke."),
("Narrative Development / Evidence",[W,M],["Irony","Historical allusion"],"Yoshida helped draft the 1941 declaration of war."),
("Narrative Development / Evidence",[M],["Personal anecdote"],"Hando's '40-year historical perspective'."),
("Narrative Development / Evidence",[],["Historical allusion"],"Starting point 1865."),
("Narrative Development / Evidence",[W,M],["Historical allusion","Historical analogy"],"Victory in 1905; defeat in 1945."),
("Reflection / Interpretation",[],["Historical analogy"],"Applying the formula to postwar rise and decline."),
("Reflection / Interpretation",[],["Emotional appeal"],"We should have hit bottom, but it doesn't feel that way."),
("Narrative Development / Evidence",[M],["Metaphor","Irony"],"Nagatacho basks in Showa's afterglow; a centenary ceremony planned."),
("Message / Present Relevance",[M,E],[],"Hando: Showa teaches lessons only if understood correctly."),
("Message / Present Relevance",[M,E],["Quotation"],"'Without that willingness, history won't tell us anything.'"),
]+B3,
"edges":[(1,2,"Thematic continuity","Death."),(2,3,"Thematic continuity","New era."),(3,4,"Thematic continuity","Naming."),(4,5,"Thematic continuity","Inspiration."),(5,6,"Contrast","Pledge of harmony broken.",{"conf":"High"}),(6,7,"Contrast","The namer helped declare war.",{"conf":"High"}),
(8,9,"Thematic continuity","Model."),(9,10,"Thematic continuity","Cycles."),(10,11,"Historical analogy","Prewar cycle mapped to postwar cycle.",{"temporal":"Past-to-present"}),(11,12,"Thematic continuity","Present."),(12,13,"Thematic continuity","Politics."),
(13,14,"Contrast","Nostalgic celebration contrasts with Hando's call for correct understanding."),(14,15,"Thematic continuity","Warning."),(7,14,"Ethical generalisation","The era's broken pledge grounds the call to learn from history.")]},
"16258061":{
"scope":"In scope","scope_r":"A year-end review of words includes a 12-year-old trafficking victim, worries about nuclear armament 80 years after the war, and a mother receiving her daughter's remains 14 years after the 2011 tsunami.","domain":"Social tragedies","secondary":["Natural disasters"],"rel":"Substantial","rel_r":"Trafficking (P005-P007) and the tsunami victim (P014-P015) are developed passages in a list-like review that also covers sport and politics.","suit":"Partial","suit_r":"The column is a sequence of loosely linked vignettes; functions are clear within each, but cross-vignette links are sparse.","unc":"Selection of vignettes is eclectic; relations between them are weak.","conf":"Medium",
"P":[("Opening / Framing",[],["Metaphor"],"We live through words."),
("Opening / Framing",[],[],"Looking back on the year's words."),
("Narrative Development / Evidence",[],["Quotation"],"Ichiro: something good about being incomplete."),
("Reflection / Interpretation",[],["Quotation"],"Incompleteness lets us move forward."),
("Lived Reality of Violence / Suffering",[O,C,I],[],"A 12-year-old Thai girl abandoned and forced into sex work."),
("Lived Reality of Violence / Suffering",[O,C],["Quotation","Emotional appeal"],"'I hated it... my family wouldn't be able to survive.'"),
("Reflection / Interpretation",[O,E],["Emotional appeal"],"The excruciating pain of being trapped in a foreign land."),
("Reflection / Interpretation",[W,M],["Metaphor"],"Japan's 'peaceful nation' identity feels lonelier."),
("Narrative Development / Evidence",[W],["Quotation"],"A candidate: nuclear armament most cost-efficient."),
("Reflection / Interpretation",[W,E],["Quotation","Moral questioning"],"An official: Japan should possess nuclear weapons. Where is the country headed?"),
("Narrative Development / Evidence",[],["Quotation"],"Ishiba: 'I won't let them look down on us.'"),
("Narrative Development / Evidence",[I],["Quotation"],"Takaichi's dismissive pivot on the slush fund."),
("Reflection / Interpretation",[I],["Historical allusion"],"Shallow politics recalling Abe."),
("Lived Reality of Violence / Suffering",[N,C,M],[],"Remains of a 6-year-old tsunami victim returned after 14 years."),
("Lived Reality of Violence / Suffering",[N,C],["Quotation","Metaphor","Emotional appeal"],"'The clock that had stopped has finally started ticking again.'"),
("Message / Present Relevance",[],[],"A new year will arrive."),
]+B3,
"edges":[(1,2,"Thematic continuity","Year's words."),(3,4,"Thematic continuity","Ichiro continues."),(5,6,"Thematic continuity","Her words."),(6,7,"Thematic continuity","Imagined pain."),(8,9,"Thematic continuity","Nuclear remark."),(9,10,"Thematic continuity","Escalation and question."),(11,12,"Thematic continuity","Political words."),(12,13,"Historical analogy","Takaichi's remark recalls Abe's.",{"conf":"Low"}),(14,15,"Thematic continuity","Mother's words."),(1,15,"Thematic continuity","Words through sorrow."),(15,16,"Thematic continuity","Closing."),(4,16,"Thematic continuity","Moving forward into the new year.",{"conf":"Low"})]},
"16264274":{
"scope":"In scope","scope_r":"The U.S. seizure of Venezuela's president is compared with the Iraq invasion and Saddam's capture, warning that rule by force will erode international law.","domain":"War and armed conflict","secondary":[],"rel":"Substantial","rel_r":"Military force and its legality are central, but human harm is not described.","suit":"Strong","suit_r":"A shocking event frames a historical analogy, a contrast in legal pretext, an analyst's warning, a contagion argument and a closing appeal.","unc":"Iraq's toll is not mentioned here; relevance rests on use of force.","conf":"Medium",
"P":[("Opening / Framing",[W,I],[],"A leader seized by a foreign power."),
("Reflection / Interpretation",[W,M],["Historical allusion","Historical analogy"],"It recalls Saddam's capture in 2003."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Saddam's appearance."),
("Narrative Development / Evidence",[W,I],["Historical allusion"],"Invasion on WMD claims; manhunt."),
("Narrative Development / Evidence",[W,E],["Historical allusion"],"UN resolutions cited; many dismissed them."),
("Reflection / Interpretation",[W,E],["Irony"],"At least the U.S. felt compelled to observe legal formality."),
("Reflection / Interpretation",[W,E],["Emotional appeal"],"Speechless at the brazenness."),
("Narrative Development / Evidence",[W,I],[],"Trump-ordered attack seized Maduro."),
("Reflection / Interpretation",[W,E],["Moral questioning"],"No room for Washington to 'run' a country by force."),
("Narrative Development / Evidence",[I],["Quotation"],"Fukuyama: 'an old-fashioned imperialist'."),
("Reflection / Interpretation",[],[],"The warning seems prescient."),
("Reflection / Interpretation",[W,E],["Moral questioning"],"Contagion: why not us?"),
("Reflection / Interpretation",[W,E],["Moral questioning"],"What follows if Russia and China follow suit?"),
("Message / Present Relevance",[E],["Metaphor"],"The thin rule of law will be blown away."),
("Narrative Development / Evidence",[W,E],["Quotation","Historical allusion","Metaphor"],"Annan's 2003 'fork in the road'."),
("Message / Present Relevance",[E],["Emotional appeal"],"No to rule by force."),
]+B3,
"edges":[(1,2,"Historical analogy","Maduro's seizure recalls Saddam's capture.",{"temporal":"Past-to-present","conf":"High"}),(2,3,"Thematic continuity","Image."),(3,4,"Thematic continuity","Invasion."),(4,5,"Thematic continuity","Legal basis."),(5,6,"Thematic continuity","Interpretation."),
(6,7,"Contrast","Past legal pretext contrasts with present brazenness.",{"conf":"High"}),(7,8,"Thematic continuity","The attack."),(8,9,"Thematic continuity","Judgment."),(9,10,"Thematic continuity","Fukuyama."),(10,11,"Thematic continuity","Prescience."),
(8,12,"Cause and consequence","Permitting such action would invite imitation."),(12,13,"Thematic continuity","Great powers."),(13,14,"Cause and consequence","Chauvinism would destroy rule of law."),
(15,16,"Past-to-present connection","Annan's Iraq-era warning is repeated now.",{"temporal":"Past-to-present","conf":"High"}),(14,16,"Thematic continuity","Closing appeal.")]}}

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
