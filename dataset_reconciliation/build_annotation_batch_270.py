"""Assistant draft annotations for approved articles (batch 270); human review required."""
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
BATCH=270
CASES={
"15842297":{
"scope":"In scope","scope_r":"Israel's offensive on Iran prompts reflection on pre-emptive war, aggression, international law and the human inability to stop going to war.","domain":"War and armed conflict","secondary":[],"rel":"Substantial","rel_r":"Armed conflict and its legality are central to the argument; human harm is referenced through despair at war (P011) rather than described.","suit":"Strong","suit_r":"A current attack frames a recalled interview, a stated legal test, a historical allusion, an emotional reflection and a closing counterfactual message.","unc":"No casualties are described; relevance could be read as Central given the war subject.","conf":"Medium",
"P":[("Opening / Framing",[W],[],"Israel's offensive against Iran on June 13."),
("Reflection / Interpretation",[W],["Moral questioning"],"Why now, given the risk of global crisis?"),
("Narrative Development / Evidence",[W,E],["Personal anecdote","Quotation"],"Israel's 'self-defense' claim recalls a scholar's words."),
("Narrative Development / Evidence",[W,E],["Personal anecdote"],"Interview with Antonio Cassese on war and international justice."),
("Narrative Development / Evidence",[W],["Personal anecdote"],"Asked about preventive pre-emptive strikes."),
("Narrative Development / Evidence",[W,E],["Quotation"],"Cassese's hypothetical about Iran and three conditions."),
("Narrative Development / Evidence",[W,E,I],["Quotation"],"The three conditions: proof, dangerous targets only, accept trial."),
("Reflection / Interpretation",[W,E],["Quotation"],"Failing them is 'an act of aggression'."),
("Message / Present Relevance",[W,E],[],"Conflicts can be resolved only by international law."),
("Narrative Development / Evidence",[W,E],["Historical allusion"],"Grotius' 'On the Law of War and Peace' 400 years ago."),
("Reflection / Interpretation",[W],["Emotional appeal"],"Despair that humans cannot stop going to war."),
("Reflection / Interpretation",[W],[],"How would Cassese react today?"),
("Reflection / Interpretation",[W,E],["Moral questioning"],"Would he rage at Israel for ignoring his conditions?"),
("Message / Present Relevance",[W,E],[],"He would appeal to act on international law."),
]+B3,
"edges":[(1,2,"Thematic continuity","The offensive prompts a question."),(1,3,"Thematic continuity","Israel's justification recalls Cassese."),(3,4,"Thematic continuity","The interview."),(4,5,"Thematic continuity","Question on pre-emption."),(5,6,"Thematic continuity","His hypothetical."),(6,7,"Thematic continuity","The conditions."),(7,8,"Thematic continuity","Consequence of failing them."),
(8,9,"Ethical generalisation","The legal test grounds the principle that law, not force, resolves conflict.",{"conf":"High"}),
(9,10,"Thematic continuity","International law is traced to Grotius."),
(10,11,"Contrast","Four centuries of international law contrast with humans' inability to stop war."),
(7,13,"Past-to-present connection","Cassese's conditions are applied to the current offensive.",{"temporal":"Past-to-present","conf":"High"}),
(12,13,"Thematic continuity","Counterfactual reaction."),(13,14,"Thematic continuity","His likely appeal."),(9,14,"Thematic continuity","The principle returns as the closing message."),
(3,12,"Past-to-present connection","The recalled interview frames how he would judge today.",{"temporal":"Past-to-present"})]},
"15844129":{
"scope":"Out of scope","scope_r":"The column traces the travels of a melody attributed to Rousseau; a film about a mother's illness and a past adaptation as a military song are mentioned, but the focus is cultural history and nostalgia.","domain":"Other relevant subject","secondary":["Social tragedies"],"rel":"Incidental","rel_r":"Illness and impending loss appear briefly in the film description (P005); the military song is a passing mention (P012).","suit":"Strong","suit_r":"A familiar song frames a cultural journey through a film, director's explanation, scholarship and a reflective close.","unc":"Retained in the corpus; out-of-scope is a draft flag for reviewer decision.","conf":"High",
"P":[("Opening / Framing",[],["Quotation"],"Opening lines of 'Musunde hiraite'."),
("Opening / Framing",[],["Personal anecdote"],"Nearly every Japanese person sang it."),
("Narrative Development / Evidence",[],["Historical allusion"],"The melody attributed to Rousseau traveled the world."),
("Narrative Development / Evidence",[],["Personal anecdote"],"In a Chinese film it is sung as a lullaby."),
("Lived Reality of Violence / Suffering",[O],["Emotional appeal"],"Children grapple with their mother's brain disease; daughter sings by her bedside.",{"unc":"Suffering is fictional and illness-related; could be Narrative Development."}),
("Narrative Development / Evidence",[],["Quotation","Metaphor"],"Chinese lyrics about a small boat on high waves."),
("Narrative Development / Evidence",[],["Personal anecdote"],"The writer queries the director."),
("Narrative Development / Evidence",[],["Quotation","Metaphor"],"Director: a child in a cradle is like a boat."),
("Narrative Development / Evidence",[],[],"Jiangnan setting evokes life among boats."),
("Reflection / Interpretation",[],["Metaphor"],"The song as a vessel for recalling daily rhythms."),
("Narrative Development / Evidence",[],["Historical allusion"],"Ebisawa's book traces the song's journey."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Entered Japan as a hymn; adapted as a military song.",{"unc":"Military adaptation is a passing mention."}),
("Reflection / Interpretation",[],["Moral questioning"],"Why does the tune resonate?",{"unc":"Not a moral question; feature may be No."}),
("Message / Present Relevance",[],["Personal anecdote","Emotional appeal","Metaphor"],"A faint fragrance of nostalgia; the writer is quietly moved."),
]+B3,
"edges":[(1,2,"Thematic continuity","The song's familiarity."),(2,3,"Contrast","A familiar Japanese song turns out to be by Rousseau."),(3,4,"Thematic continuity","Its travels reach China."),(4,5,"Thematic continuity","The film scene."),(5,6,"Thematic continuity","The lyrics."),(6,7,"Thematic continuity","Inquiry about the choice."),(7,8,"Thematic continuity","The reply."),(8,9,"Thematic continuity","Setting."),(9,10,"Thematic continuity","Cultural rooting."),(3,11,"Thematic continuity","Scholarship on its journey."),(11,12,"Thematic continuity","Arrival in Japan."),(12,13,"Thematic continuity","Reshaping prompts a question."),(13,14,"Thematic continuity","Personal response.")]},
"15847339":{
"scope":"In scope","scope_r":"The column contrasts the Statue of Liberty's welcome to the 'huddled masses' with forcible seizure of immigrants, troops against protesters and mass protests, warning of democratic collapse.","domain":"Other relevant subject","secondary":["Social tragedies"],"rel":"Secondary","rel_r":"State coercion of immigrants and protesters is meaningful (P006) but the main argument concerns democratic values.","suit":"Strong","suit_r":"A historical arrival frames founding ideals, a sharp contrast with present policy, protests, a historical lesson and a closing image.","unc":"Harm to immigrants is summarized in one sentence.","conf":"Medium",
"P":[("Opening / Framing",[],["Historical allusion"],"The statue arrives in New York in 1885."),
("Narrative Development / Evidence",[],["Historical allusion"],"Shipped in 214 crates."),
("Narrative Development / Evidence",[],["Historical allusion"],"Declaration and torch."),
("Narrative Development / Evidence",[H],["Quotation","Historical allusion","Emotional appeal"],"'Give me your tired, your poor...'"),
("Reflection / Interpretation",[E],[],"The words embody an open founding spirit."),
("Narrative Development / Evidence",[I,H],["Irony"],"Trump seizes immigrants, sends troops against protesters, blocks students."),
("Reflection / Interpretation",[I,E],["Metaphor"],"Trump has 'trashed' the founding spirit."),
("Narrative Development / Evidence",[I],[],"'No Kings' rallies."),
("Narrative Development / Evidence",[],[],"Also called 'No Dictators' protests."),
("Reflection / Interpretation",[I],["Irony"],"Such protests in the U.S. of all places."),
("Narrative Development / Evidence",[W],["Historical allusion"],"Independence and the Civil War."),
("Message / Present Relevance",[E],[],"Society can fall apart if we don't speak out."),
("Message / Present Relevance",[],["Metaphor"],"The U.S. at a crossroads."),
("Message / Present Relevance",[E],["Metaphor","Emotional appeal"],"Turn the statue around to see what is behind it."),
]+B3,
"edges":[(1,2,"Thematic continuity","Arrival details."),(2,3,"Thematic continuity","The assembled statue."),(3,4,"Thematic continuity","The poem."),(4,5,"Thematic continuity","Its meaning."),
(5,6,"Contrast","The open founding spirit contrasts with Trump's policies.",{"conf":"High"}),
(6,7,"Thematic continuity","Judgment of the policies."),(7,8,"Thematic continuity","Protests."),(8,9,"Thematic continuity","Alternative names."),(9,10,"Contrast","Anti-dictator protests in the U.S. defy expectation."),
(11,12,"Ethical generalisation","American history grounds the principle that freedom requires speaking out.",{"temporal":"Past-to-present"}),
(12,13,"Thematic continuity","Crossroads."),(3,14,"Thematic continuity","The torch image returns."),(6,14,"Contrast","The statue looks outward while abuses happen behind it."),
(4,6,"Past-to-present connection","The 1885 welcome is set against present treatment of immigrants.",{"temporal":"Past-to-present"})]}}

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
