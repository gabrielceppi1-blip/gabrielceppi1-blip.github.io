"""tris.py <dossier> : triangles dessines de chaque piece, de pres (murs + meubles faits + meubles du jeu allegees par garnir27) et au-dela de 25 m."""
import json,sys,os,re
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v27/dedans/';M=sys.argv[1].rstrip('/')+'/'
F=json.loads(re.search(r'export const F=(\{.*?\});\n',open(D+'neuf/meubles27.js').read(),re.S)[1]);A=json.load(open(S+'v25/industrie/actifs.json'));P={}
petit=lambda n:'tapis' not in n and (max(max(p['sz']) for p in A[n][0]['parts']['near'])<.55 or re.search('plante_c|vase|lampe|livres|bol|cruche|radio|cadre|horloge_mur|reveil|bouge|coussins|service|marmite|bouilloire|micro',n))
for f in sorted(os.listdir(M)):
    if not f.endswith('.json') or os.path.islink(M+f): continue
    n=f[:-5];a=json.load(open(M+f))['assets'].get(n)
    if not a: continue
    q={k:sum(p['i'] for p in v)//3 for k,v in a['parts'].items()};G=[i[0] for i in a.get('garni',{}).get('l',[])];pr=lo=0
    for g in G:
        N=A[g][0]['parts']['near'];e=F.get(g);pr+=sum(x[1] for x in e)//3 if e else sum(p['i'] for p in N)//3;lo+=0 if petit(g) else sum(x[3] for x in e)//3 if e else sum(p['i'] for p in N)//3
    P[n]=(q.get('near',0)+q.get('meuble',0)+pr,q.get('near',0),q.get('meuble',0),pr,lo,len(G))
T={}
for n,v in P.items():
    m=re.sub(r'_m\d$','',n);T.setdefault(m,{})[n]=v
for m,d in sorted(T.items(),key=lambda q:-max(v[0] for v in q[1].values())):
    c=d.get(m,(0,)*6);e=[v for k,v in d.items() if k!=m];print(m,'murs',c[1],'faits',c[2],'du jeu',c[3],'= pres',c[0],'| loin',c[4],('| etages %s -> au plus un etage + murs %d'%([v[0] for v in e],c[0]+max(v[0] for v in e))) if e else '', '***' if c[0]+max([v[0] for v in e] or [0])>35000 else '')
