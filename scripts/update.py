"""Fetch documented AA free API language metrics. Requires user authorization to publish."""
import json, os, urllib.request, datetime, pathlib, math
root=pathlib.Path(__file__).resolve().parents[1]
if os.environ.get('ALLOW_PUBLIC_DATA')!='yes':
    raise SystemExit('Public redistribution not enabled. Confirm data-use terms first.')
key=os.environ.get('AA_API_KEY')
if not key: raise SystemExit('AA_API_KEY missing; previous snapshot retained.')
def read(endpoint):
    page=1; rows=[]; version=None
    while True:
        req=urllib.request.Request('https://artificialanalysis.ai/api/v2/'+endpoint+'?page='+str(page),headers={'x-api-key':key,'Accept':'application/json','User-Agent':'AI-Model-Radar/1.0'})
        with urllib.request.urlopen(req,timeout=45) as f: p=json.load(f)
        if not isinstance(p.get('data'),list): raise ValueError('Unexpected response')
        v=p.get('intelligence_index_version');
        if version is not None and version!=v: raise ValueError('Version changed during pagination')
        version=v
        rows+=p['data']
        if not p.get('pagination',{}).get('has_more'): return rows,version
        page+=1
        if page>100: raise ValueError('Pagination limit')
def num(n): return n if isinstance(n,(int,float)) and not isinstance(n,bool) and math.isfinite(n) and n>=0 else None
raw,version=read('language/models/free')
if version is None: raise ValueError('No benchmark version supplied')
models=[]
for row in raw:
    if not row.get('id') or not row.get('name'): continue
    ev=row.get('evaluations') or {}; p=row.get('pricing') or {}; creator=row.get('model_creator') or {}
    scores={name:val for name,k in [('综合推理','artificial_analysis_intelligence_index'),('编程','artificial_analysis_coding_index'),('Agent','artificial_analysis_agentic_index')] if (val:=num(ev.get(k))) is not None}
    if not scores: continue
    models.append({'id':row['id'],'name':row['name'],'provider':creator.get('name') or '未知厂商','type':'文本','scores':scores,'prices':{'input':num(p.get('price_1m_input_tokens')),'output':num(p.get('price_1m_output_tokens')),'cache':num(p.get('price_1m_cache_hit_tokens'))},'released':row.get('release_date'),'source':'https://artificialanalysis.ai/leaderboards/models'})
if not models: raise ValueError('No valid models; previous snapshot retained')
if len({m['id'] for m in models})!=len(models): raise ValueError('Duplicate model ids')
date=datetime.datetime.now(datetime.timezone.utc).date().isoformat()
# Release dates are deliberately not described as verified announcements.
snapshot={'date':date,'mode':'live','method':f'Artificial Analysis · Intelligence Index v{version} / 同源专项指标','models':models,'releases':[]}
p=root/'data'/'snapshots.json'; old=json.loads(p.read_text(encoding='utf8')); old=[s for s in old if s['mode']!='demo' and s['date']!=date]; old.append(snapshot); old.sort(key=lambda s:s['date']);
# Write only after successful complete validation.
p.write_text(json.dumps(old,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf8'); (root/'data'/'snapshots.js').write_text('window.RADAR_SNAPSHOTS = '+json.dumps(old,ensure_ascii=False,allow_nan=False).replace('<','\\u003c')+';',encoding='utf8')
print(f'Saved {len(models)} language models on {date}')
