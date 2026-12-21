"""Draft full-depth labels for the next approved article."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
OUT=R/'outputs/full_corpus_annotation/annotation_batch_23.jsonl'
APP={json.loads(x)['Article ID']:json.loads(x) for x in open(R/'dataset_reconciliation/approved_computational_corpus_413.jsonl',encoding='utf8')}
SRC={json.loads(x)['canonical_url'].rstrip('/').split('/')[-1]:json.loads(x) for x in open(R/'dataset_reconciliation/cleaned_master_dataset.jsonl',encoding='utf8')}
aid='14642707'; a=APP[aid]; body=SRC[aid]['body'].split('\n\n')
T=['War / armed conflict','Civilian suffering or casualties','Humanitarian crisis / displacement / hunger / aid','Natural disaster or public-health catastrophe','Historical memory / atrocity / trauma','Institutional violence / state or organizational responsibility','Ethical responsibility / justice / obligation','Other suffering (describe)']
F=['Personal anecdote','Historical allusion','Metaphor','Irony','Quotation','Moral questioning','Historical analogy','Emotional appeal']
TK=['theme_war_armed_conflict','theme_civilian_suffering_casualties','theme_humanitarian_displacement_hunger_aid','theme_natural_disaster_public_health','theme_historical_memory_atrocity_trauma','theme_institutional_violence_responsibility','theme_ethical_responsibility_justice','theme_other_suffering']
FK=['feature_personal_anecdote','feature_historical_allusion','feature_metaphor','feature_irony','feature_quotation','feature_moral_questioning','feature_historical_analogy','feature_emotional_appeal']
# role, secondary role, themes, features, short annotation rationale
P=[
('Opening / Framing','Narrative Development / Evidence',[],[],"Chamberlain's labor reforms introduce his historical legacy."),
('Narrative Development / Evidence',None,[],[],"Legislation on working conditions is summarized."),
('Reflection / Interpretation',None,[],[],"The text pivots from labor policy to the basis of Chamberlain's reputation."),
('Reflection / Interpretation','Narrative Development / Evidence',['War / armed conflict','Historical memory / atrocity / trauma','Ethical responsibility / justice / obligation'],['Historical allusion'],"Appeasement of Hitler is linked to World War II."),
('Opening / Framing','Reflection / Interpretation',['War / armed conflict','Ethical responsibility / justice / obligation'],['Historical analogy'],"Merkel is presented as facing a comparable judgment."),
('Narrative Development / Evidence',None,['War / armed conflict','Institutional violence / state or organizational responsibility'],[],"Merkel's talks with Putin and support for Nord Stream 2 are described."),
('Reflection / Interpretation','Narrative Development / Evidence',['War / armed conflict','Institutional violence / state or organizational responsibility','Ethical responsibility / justice / obligation'],[],"The article says collaboration did not stop Russia's invasion."),
('Narrative Development / Evidence','Reflection / Interpretation',['War / armed conflict','Ethical responsibility / justice / obligation'],['Quotation'],"Merkel defends the value of diplomacy despite its failure."),
('Reflection / Interpretation',None,['War / armed conflict','Ethical responsibility / justice / obligation'],[],"The narrator interprets her point as defending the attempt to seek compromise."),
('Reflection / Interpretation',None,['War / armed conflict','Ethical responsibility / justice / obligation'],[],"Her approach is praised where shared democratic values exist."),
('Narrative Development / Evidence',None,['Historical memory / atrocity / trauma','Ethical responsibility / justice / obligation'],['Historical allusion'],"Examples from Greece and the G7 illustrate Merkel's prior diplomacy."),
('Reflection / Interpretation',None,['War / armed conflict'],[],"The article states that diplomacy did not work with Putin."),
('Message / Present Relevance','Reflection / Interpretation',['War / armed conflict','Ethical responsibility / justice / obligation'],[],"The author argues that coexistence requires dialogue even across value differences."),
('Reflection / Interpretation','Message / Present Relevance',['War / armed conflict','Ethical responsibility / justice / obligation'],['Moral questioning'],"The article asks how dialogue and common ground can be maintained."),
('Message / Present Relevance',None,['War / armed conflict','Ethical responsibility / justice / obligation'],[],"The conclusion rejects blame as a sufficient answer."),
('Other',None,[],[],"Publication line."),('Other',None,[],[],"Source separator."),('Other',None,[],[],"Publisher boilerplate.")]
article={'record_type':'article','article_id':aid,'headline':a['Headline'],'publication_date':a['Publication date'],'canonical_url':a['Original Asahi URL'],'annotator':'Assistant draft — user review','codebook':'v0.2','scope_fit':'In scope','scope_rationale':'The editorial analyzes responsibility and diplomacy around World War II and Russia’s invasion of Ukraine; direct civilian suffering is not developed.','scope_confidence':'Medium','primary_domain':'War and armed conflict','secondary_domains':['Historical suffering','Other relevant subject'],'thematic_relevance':'Secondary','relevance_rationale':'War and the ethical responsibility of diplomacy are discussed, while human suffering is mostly background to a political argument.','relevance_evidence_ids':[aid+'-P004',aid+'-P007',aid+'-P013'],'relevance_confidence':'Medium','narrative_suitability':'Strong','suitability_rationale':'It moves from Chamberlain to Merkel, evaluates diplomatic outcomes, and ends with a broader question about continued dialogue.','suitability_evidence_ids':[aid+'-P001',aid+'-P004',aid+'-P005',aid+'-P008',aid+'-P013',aid+'-P015'],'suitability_confidence':'High','uncertainty':'The Chamberlain-Merkel comparison is the editorial’s framing, not a claim that their situations are equivalent.','draft_status':'Assistant draft — unreviewed'}
rows=[article]
for i,(role,sub,themes,features,note) in enumerate(P,1):
 sid=f'{aid}-P{i:03d}'; txt=body[i-1]
 rows.append({'record_type':'paragraph','article_id':aid,'headline':a['Headline'],'publication_date':a['Publication date'],'canonical_url':a['Original Asahi URL'],'paragraph_index':i,'segment_id':sid,'text':txt,'annotator':'Assistant draft — user review','codebook':'v0.2','primary_role':role,'secondary_role':sub,'confidence':'High','uncertainty':False,'uncertainty_note':'','evidence_sentence_ids':[sid+'-S01'] if txt else [],'evidence_text':txt,'themes':themes,'theme_labels':{k:('Yes' if t in themes else 'No') for k,t in zip(TK,T)},'no_target_theme':'Yes' if not themes else 'No','rhetorical_features':features,'rhetorical_feature_labels':{k:('Yes' if f in features else 'No') for k,f in zip(FK,F)},'note':note,'draft_status':'Assistant draft — unreviewed'})
E=[(1,2,'Thematic continuity'),(2,3,'Thematic continuity'),(3,4,'Cause and consequence'),(4,5,'Historical analogy'),(5,6,'Thematic continuity'),(6,7,'Cause and consequence'),(7,8,'Thematic continuity'),(8,9,'Thematic continuity'),(9,10,'Thematic continuity'),(10,11,'Thematic continuity'),(11,12,'Contrast'),(12,13,'Thematic continuity'),(13,14,'Thematic continuity'),(14,15,'Thematic continuity')]
for s,t,typ in E:
 st=f'{aid}-P{s:03d}';tt=f'{aid}-P{t:03d}';se=body[s-1];te=body[t-1]
 rows.append({'record_type':'relationship','article_id':aid,'source_segment_id':st,'target_segment_id':tt,'relationship_type':typ,'direction':f'{st} → {tt}','source_evidence_text':se,'target_evidence_text':te,'evidence_text':se+' || '+te,'evidence_sentence_ids':[st+'-S01',tt+'-S01'],'confidence':'Medium','uncertainty':False,'uncertainty_note':'Verify relation and evidence boundaries.','edge_status':'Positive candidate edge — unreviewed; scan still needs review.','draft_status':'Assistant draft — unreviewed'})
OUT.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows),encoding='utf8')
print('records',len(rows),'paragraphs',len(P),'edges',len(E))
