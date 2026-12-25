import json,glob,os
S='/tmp/claude-0/s/676820219990/scratchpad'
P={}
for f in sorted(glob.glob(S+'/plus25/*.json')):
    b=os.path.basename(f)
    try:d=json.load(open(f))
    except: continue
    if isinstance(d,dict) and isinstance(d.get('assets'),dict):
        for k,a in d['assets'].items():
            if k in P and not b.startswith('plus_'): continue
            P[k]=(b,a)
portes=json.load(open(S+'/plus25/portes.json'))
out={}
for k,(f,a) in P.items():
    parts=a.get('parts') or {}
    N=parts.get('near') or parts.get('far') or []
    if not N: continue
    mn=[min(p['mn'][i] for p in N) for i in range(3)];mx=[max(p['mn'][i]+p['sz'][i] for p in N) for i in range(3)]
    out[k]=dict(f=f,pied=a.get('pied'),box=[round(v,2) for v in mn+mx],tri={l:sum(p.get('i',0) for p in v)//3 for l,v in parts.items()},portes=a.get('portes') or portes.get(k),ferme=a.get('ferme',0),garni=len((a.get('garni') or {}).get('l',[])),bat=len(a.get('battants') or []),lamps=len(a.get('lamps') or []),mats=[p['m'] for p in N],col=(a.get('col')or{}).get('n',0),keys=[x for x in a if x not in('parts','col','lamps','garni','battants','pied','portes','ferme')])
json.dump(out,open(S+'/v26/valbrune/outils/catalogue.json','w'))
print(len(out))
