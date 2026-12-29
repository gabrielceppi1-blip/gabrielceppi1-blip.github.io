"""mesure.py : ce que consomment le chef et les equipes, avant et apres Ponytail + Graphify (22 h 05 UTC). Lit seulement les compteurs."""
import json,glob,os,statistics as st
P='/root/.claude/projects/-home-user-gabrielceppi1-blip-github-io/';T='/tmp/claude-0/-home-user-gabrielceppi1-blip-github-io/da990838-a54a-54ca-9449-267c5b5602b5/tasks/';SEUIL='2026-12-29T22:00';DEB='2026-12-29T20:17'
def lire(f):
    vu={};n=set()
    h=open(f,encoding='utf8',errors='ignore');lo,hi=0,os.path.getsize(f)      # le journal du chef fait 1,4 Go : on saute par moities jusqu'a DEB
    while hi-lo>8_000_000:
        m=(lo+hi)//2;h.seek(m);h.readline();t=''
        for _ in range(60):
            l=h.readline()
            if '"timestamp":"' in l: t=l.rsplit('"timestamp":"',1)[1][:16];break
        lo,hi=(m,hi) if t and t<DEB else (lo,m)
    h.seek(lo);h.readline() if lo else None
    for l in h:
        if '"usage"' not in l and '"tool_use"' not in l: continue
        try: d=json.loads(l)
        except ValueError: continue
        g=d.get('message') or {};t=d.get('timestamp','')
        if d.get('type')!='assistant' or t<DEB: continue
        u=g.get('usage') or {};vu[g.get('id')]=(t,u.get('input_tokens',0)+u.get('cache_creation_input_tokens',0),u.get('cache_read_input_tokens',0),u.get('output_tokens',0));n|={(c['id'],t) for c in g.get('content') or [] if isinstance(c,dict) and c.get('type')=='tool_use'}
    return list(vu.values()),n
def bilan(v,n): return dict(etapes=len(n),neuf=sum(a[1] for a in v)//1000,relu=sum(a[2] for a in v)//1000,ecrit=sum(a[3] for a in v)//1000)
E=[]
for f in glob.glob(T+'a*.output'):
    v,n=lire(f)
    if v: E.append((min(a[0] for a in v)[11:16],os.path.basename(f)[:6],bilan(v,n)))
for h,a,b in sorted(E): print(h,a,b,'par etape : neuf %.1f k, ecrit %.1f k'%(b['neuf']/max(1,b['etapes']),b['ecrit']/max(1,b['etapes'])))
for nom,L in(('AVANT',[b for h,_,b in E if h<SEUIL[11:]]),('APRES',[b for h,_,b in E if h>=SEUIL[11:]])):
    if L: print(nom,len(L),'equipes ; mediane par etape : neuf %.1f k, ecrit %.2f k'%(st.median(b['neuf']/max(1,b['etapes']) for b in L),st.median(b['ecrit']/max(1,b['etapes']) for b in L)))
v,n=lire(P+'da990838-a54a-54ca-9449-267c5b5602b5.jsonl')
for nom,ok in(('CHEF V3.3',lambda t:t<SEUIL),('CHEF V3.4',lambda t:t>=SEUIL)): print(nom,bilan([a for a in v if ok(a[0])],{x for x in n if ok(x[1])}))
assert v and E
