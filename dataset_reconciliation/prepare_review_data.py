import csv,json,re
from pathlib import Path
from collections import Counter
P=Path('dataset_reconciliation')
master=[json.loads(x) for x in open(P/'cleaned_master_dataset.jsonl',encoding='utf-8')]
candidates={r['article_key']:r for r in csv.DictReader(open(P/'war_filter_reconstruction_candidates.csv',encoding='utf-8-sig'))}
paragraphs={}
# Raw candidates include source_paths and human-review status, using exact reconciled URL keys.
for r in master:
 paragraphs[r['article_key']]=[p.strip() for p in r['body'].split('\n\n') if p.strip()]
conflicts={
 'Russia–Ukraine':r'\brussia\b|\brussian\b|\bukraine\b|\bukrainian\b',
 'Gaza–Israel':r'\bgaza\b|\bgazan\b|\bisrael\b|\bisraeli\b|\bpalestin(?:e|ian)\b|\bhamas\b',
 'Hiroshima–Nagasaki':r'hiroshima|nagasaki|hibakusha|a-bomb|atomic bomb',
 'World War II':r'world war ii|wwii|world war 2|second world war|wartime japan|\b194[0-5]\b',
 'Other war/conflict':r'\bwar\b|\bconflict\b|\bmilitary\b|\binvasion\b|\bbattle\b|\bmassacre\b|\bterrorism\b|\bafghanistan\b|\bsyria\b|\byemen\b|\biraq\b|\biran\b'
}
relevance_terms=re.compile(r'war|conflict|battle|invasion|military|bomb|nuclear|civilian|humanitarian|famine|starv|refugee|genocide|atrocit|hiroshima|nagasaki|atomic|holocaust|nanjing|displac|occupation|suffering|victim|peace|memory|histor|witness|responsib|ethic|violence',re.I)
opening_signals=re.compile(r'when i was|as a child|i remember|one day|in early|once upon|today|yesterday|a photograph|a picture|a bowl|a song|a book|a film|a tree|a letter|a poem|at the|last week|this morning|ordinary|everyday',re.I)
interpretive=re.compile(r'we must|we should|must never|cannot|responsib|ethical|moral|justice|remember|forget|what .* mean|how .*|i think|i feel|i wonder|irony|yet|however|therefore|today|now',re.I)
linking=re.compile(r'past|present|today|now|history|historical|ago|anniversary|echo|remind|parallel|similar|unlike|just as|compared|whereas|while|because|therefore|result',re.I)

def get_category(title,body):
 t=title+' '+body
 found=[k for k,p in conflicts.items() if re.search(p,t,re.I)]
 if 'Other war/conflict' in found and len(found)>1: found.remove('Other war/conflict')
 return ' | '.join(found) if found else 'Not identifiable from text screen'

def assess_theme(title,paras):
 if not paras:return 'Unclear','No extracted article paragraphs.'
 matches=[p for p in paras if relevance_terms.search(p)]
 ratio=len(matches)/len(paras)
 title_hit=bool(relevance_terms.search(title))
 direct=sum(bool(re.search(r'war|conflict|battle|invasion|military|bomb|nuclear|civilian|humanitarian|famine|starv|refugee|genocide|atrocit|hiroshima|nagasaki|atomic|occupation|displac',p,re.I)) for p in paras)
 title_direct=bool(re.search(r'war|conflict|battle|invasion|military|bomb|nuclear|civilian|humanitarian|famine|starv|refugee|genocide|atrocit|hiroshima|nagasaki|atomic|occupation|displac',title,re.I))
 if (title_direct and direct>=4) or direct>=6 or (title_direct and ratio>=.30): return 'Central',f'Title/body focus cues and {direct} paragraphs with direct war/harm markers ({ratio:.0%} paragraphs with relevance cues).'
 if direct>=3 or (title_direct and direct>=2) or ratio>=.20:return 'Substantial',f'{direct} paragraphs with direct war/harm markers; {ratio:.0%} paragraphs contain relevance cues.'
 if direct>=2 or (title_direct and direct==1):return 'Secondary',f'{direct} paragraph(s) with direct war/harm markers; topic is present but not clearly dominant.'
 if direct==1:return 'Incidental','One paragraph contains a direct war/harm cue and the title does not frame that issue; likely a passing mention, confirm manually.'
 return 'Incidental','Only weak or sparse theme cues under the rule-based screen; verify against full article.'

def assess_narrative(paras):
 if len(paras)<3:return 'Unclear','Fewer than three extracted paragraphs or insufficient body text.'
 signals=[]
 signals.append(('opening/framing',bool(opening_signals.search(paras[0])) or len(paras[0].split())>25))
 signals.append(('development/evidence',len(paras)>=6))
 signals.append(('historical/contemporary or causal link',bool(linking.search(' '.join(paras)))))
 signals.append(('reflection/relevance',bool(interpretive.search(' '.join(paras)))))
 n=sum(v for _,v in signals)
 if n>=4: label='Strong'
 elif n>=2: label='Partial'
 else:label='Limited'
 return label,'Heuristic signals: '+', '.join(name+('='+'yes' if v else '=no') for name,v in signals)+'. Human confirmation required.'

def excerpt(paras,terms):
 if not paras:return ''
 scores=[]
 for i,p in enumerate(paras):
  hits=len(re.findall(r'\b(?:'+ '|'.join(re.escape(x) for x in terms[:25] if len(x)>2) +r')\b',p,re.I)) if terms else 0
  scores.append((hits,i))
 best=sorted(scores,reverse=True)
 chosen=[]
 for hits,i in best:
  if hits<=0:break
  for j in [i-1,i,i+1]:
   if 0<=j<len(paras) and j not in chosen:chosen.append(j)
  if len(chosen)>=3:break
 if not chosen: chosen=list(range(1,min(3,len(paras))))
 chosen=sorted(chosen)[:3]
 text=' '.join(paras[i] for i in chosen)
 words=text.split()
 if len(words)>180:text=' '.join(words[:180])+' … [excerpt shortened]'
 return text

review=[]
for key,cr in candidates.items():
 r=next((x for x in master if x['article_key']==key),None)
 if not r:continue
 ps=paragraphs[key]; terms=[x.strip() for x in cr['matched_terms'].split('|') if x.strip()]
 tr,twhy=assess_theme(r['title'],ps); ns,nwhy=assess_narrative(ps)
 review.append({'Article ID':r['canonical_url'].rsplit('/',1)[-1],'Headline':r['title'],'Publication date':r['publication_date'],'Original Asahi URL':r['canonical_url'],'Conflict category (screening cue)':get_category(r['title'],r['body']),'Keywords responsible for selection':cr['matched_terms'],'Opening paragraph':ps[0] if ps else '', 'Relevant article excerpt (rule-selected)':excerpt(ps,terms),'Preliminary thematic relevance (heuristic)':tr,'Thematic rationale (heuristic)':twhy,'Preliminary narrative suitability (heuristic)':ns,'Narrative rationale (heuristic)':nwhy,'Human decision':'','Reviewer notes':'','Article paragraphs':r['paragraph_count'],'Body word count':r['word_count'],'Source provenance':r['provenance_paths']})
with open(P/'review_413_data.json','w',encoding='utf-8') as f:json.dump(review,f,ensure_ascii=False)
# Potential misses: screen excluded articles with a separate expansion lexicon and retain as review leads.
expanded=re.compile(r'hibakusha|A[- ]bomb|atomic|air raid|firebomb|drowned|mass displacement|displaced|occupation|siege|ethnic cleansing|war crime|war crimes|massacre|refugee|internment|prisoner of war|POW|Pearl Harbor|Manchuria|comfort women|colonial rule|military operation|shelling|Holocaust|Nanjing|Nakba|genocide|atrocity|civilian casualties',re.I)
miss=[]
for r in master:
 if r['article_key'] in candidates:continue
 t=r['title']+' '+r['body']
 hits=sorted(set(m.group(0) for m in expanded.finditer(t)))
 if not hits:continue
 ps=paragraphs[r['article_key']]; tr,twhy=assess_theme(r['title'],ps); ns,nwhy=assess_narrative(ps)
 miss.append({'Article ID':r['canonical_url'].rsplit('/',1)[-1],'Headline':r['title'],'Publication date':r['publication_date'],'Original Asahi URL':r['canonical_url'],'Expanded-screen terms': ' | '.join(hits),'Opening paragraph':ps[0] if ps else '', 'Relevant article excerpt':excerpt(ps,hits),'Preliminary thematic relevance (heuristic)':tr,'Preliminary narrative suitability (heuristic)':ns,'Human decision':'','Reviewer notes':'','Source provenance':r['provenance_paths']})
with open(P/'possible_missed_candidates.json','w',encoding='utf-8') as f:json.dump(miss,f,ensure_ascii=False)
literal=[]
for x in review:
    source=next((r for r in master if r['canonical_url'].endswith('/'+x['Article ID'])),None)
    if source and re.search(r'\bwar(?:s|time|fare)?\b',source['body'],re.I): literal.append(x)
archive=[]
candidate_keys={r['article_key'] for r in candidates.values()}
for r in master:
    archive.append({'Article ID':r['canonical_url'].rsplit('/',1)[-1],'Headline':r['title'],'Publication date':r['publication_date'],'Original Asahi URL':r['canonical_url'],'Body word count':r['word_count'],'Article paragraphs':r['paragraph_count'],'In broad 413 screen':r['article_key'] in candidate_keys,'Source provenance':r['provenance_paths']})
with open(P/'workbook_data.json','w',encoding='utf-8') as f:json.dump({'review':review,'literal':literal,'missed':miss,'archive':archive},f,ensure_ascii=False)
print('review rows',len(review),'literal war',len(literal),'possible missed',len(miss),'category',Counter(x['Conflict category (screening cue)'] for x in review),'theme',Counter(x['Preliminary thematic relevance (heuristic)'] for x in review),'narrative',Counter(x['Preliminary narrative suitability (heuristic)'] for x in review))
