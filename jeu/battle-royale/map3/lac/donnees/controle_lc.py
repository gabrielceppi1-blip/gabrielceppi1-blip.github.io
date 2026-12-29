"""controle_lc.py : apres tout_lc.sh ; lignes de flotte.py a nous, donnees posees, images, triangles"""
import sys,json,math,re,glob,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/lac/';sys.path.insert(0,D+'donnees')
import lieu_lc as LB,plan_lc29 as PB
P=D+'essai/etat/pret/';Q=D+'../final/avant_lieux/pret3/';C,C0=[json.load(open(p+'m2_carte.json')) for p in(P,Q)];G,G0=[json.load(open(p+'m2_jeu.json')) for p in(P,Q)];n=0
for l in open(D+'essai/flotte.log'):
    m=re.search(r'(\\S+)\\s+(-?[\\d.]+),(-?[\\d.]+) z',l)
    if m:
        u,v=PB.L(float(m[2]),float(m[3]))
        if math.hypot(u,v)<112: n+=1;print('PRES DE NOUS',round(u,1),round(v,1),l.strip()[:120])
print('flotte, lignes a nous',n);H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);H0,S0=LB.lis_sol(Q+'m2_sol.bin.gz',C0);d=np.abs(H-H0)>.03;yy,xx=np.nonzero(d);print('terrain change : rayon max',round(float(np.hypot(xx-1280-290,1280-yy-330).max()),1),'distance mini route',round(float(LB.droutes(G,(xx-1280).astype(float),(1280-yy).astype(float)).min()),1),'rail',round(min(math.hypot(p[0]-290,p[1]-330) for p in G['rail']['voie'])))
print('riviere : points changes',sum(a!=b for a,b in zip(C['riviere'],C0['riviere'])),'lacs',len(C['lacs']),'routes pareilles',G['routes']==G0['routes'],'autres lieux pareils',all(q in G['petits']+G['quartiers'] for q in G0['petits']+G0['quartiers']))
h=lambda x,y:H[1280-round(y),round(x)+1280];wl=lambda x,y:float(LB.eau(*[np.array([q]) for q in PB.L(x,y)])[0]);b=[p for p in G['bots']['points'] if math.hypot(p[0]-290,p[1]-330)<112];print('bots',len(b),'dans l eau',sum(p[2]-PB.P9.ZL<wl(p[0],p[1])+.02 and wl(p[0],p[1])>-50 for p in b),[(round(p[0]-290,1),round(p[1]-330,1),p[2]) for p in b if p[2]-PB.P9.ZL<wl(p[0],p[1])+.02 and wl(p[0],p[1])>-50],'coffres C',len([q for q in C['coffres'] if q[4]=='LE LAC']))
pa=list(range(len(G['bots']['points'])))
def tr(i):
    while pa[i]!=i: pa[i]=pa[pa[i]];i=pa[i]
    return i
for a,c in (q[:2] for q in G['bots']['liens']): pa[tr(a)]=tr(c)
gr=np.bincount([tr(i) for i in range(len(pa))]);ib=[i for i,p in enumerate(G['bots']['points']) if math.hypot(p[0]-290,p[1]-330)<112];print('groupes de bots chez nous',{int(gr[r]):sum(tr(i)==r for i in ib) for r in {tr(i) for i in ib}},'plus grand de la map',gr.max())
na=[(n_,q) for n_,L in C['inst'].items() for q in L if math.hypot(q[0]-290,q[1]-330)<110];nw=[(n_,q) for n_,q in na if wl(q[0],q[1])>-50 and h(q[0],q[1])-PB.P9.ZL<wl(q[0],q[1])-.05 and not n_.startswith(('entrepot','lc_roseaux'))];print('objets',len(na),'sous l eau',[(n_,round(q[0]-290,1),round(q[1]-330,1)) for n_,q in nw][:8])
W_={};[W_.update({n_:a for n_,a in json.load(open(f))['assets'].items()}) for f in glob.glob(D+'pret/*.json')+[D+'../place_cm/pret/cm_kit.json']]
for l in('near','moyen','far'): print('triangles',l,sum(sum(p['i'] for p in W_[n_]['parts'][l])//3 for n_,q in na if n_ in W_),end=' ; ')
F={x[0] for x in json.load(open(D+'essai/etat/data/fichiers.json'))};need=set()
for f in glob.glob(D+'pret/*.json'):
    j=json.load(open(f));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};need|={v for m in u for v in(j['mats'][m].get('couleur'),j['mats'][m].get('relief'),j['mats'][m].get('rugosite_metal')) if v}
import os
print('images',len(need),'absentes de la liste',sorted(need-F)[:9],'absentes du dossier',[q for q in need if not os.path.exists(P+q)][:9],'neuves',sorted(n_ for n_ in need if n_.startswith('lc_')))
