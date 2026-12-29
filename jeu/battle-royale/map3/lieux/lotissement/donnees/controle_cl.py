"""controle_cl.py : flotte.py filtre sur nos objets et notre lieu ; cloture, objets et bouts de rue contre le terrain pose ; images du jeu ; bots par etage"""
import sys,json,math,re,gzip,hashlib,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/lotissement/';sys.path.insert(0,D+'donnees')
import lieu_cl as LB,plan_cl29 as PB
from scipy import ndimage as nd
P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);h=lambda u,v:float(nd.map_coordinates(H,[[LB.R_-PB.W(u,v)[1]],[PB.W(u,v)[0]+LB.R_]],order=1)[0])-PB.P9.ZL
n=0
for l in open(D+'essai/flotte.log'):
    m=re.search(r'(\S+)\s+(-?[\d.]+),(-?[\d.]+) z',l)
    if m:
        u,v=PB.L(float(m[2]),float(m[3]))
        if m[1].startswith(('cl_','ml_mb','sf_m','entrepot_cl','br_camion','break','ht_camion')) and math.hypot(u,v)<140 or PB.clos(u,v): n+=1;print('A NOUS',round(u,1),round(v,1),l.strip()[:120])
print('flotte, lignes a nous',n)
for i,(a,b) in enumerate(PB.CL): L_=math.dist(a,b);k=max(2,int(L_/4));print('cloture',i,[round(h(a[0]+(b[0]-a[0])*t/k,a[1]+(b[1]-a[1])*t/k),2) for t in range(k+1)])
for nom,a,b in(('entree',PB.P9.ent(2),PB.P9.ent(23)),('bord nord',(42,24),(42,44)),('bord sud',(42,-22),(42,-42)),('sud ouest',(8,-15),(2,-33)),('ouest',(-15,11),(-34,11))): print('rue',nom,[(round(h(a[0]+(b[0]-a[0])*t/8,a[1]+(b[1]-a[1])*t/8),2),round(float(PB.pente(a[0]+(b[0]-a[0])*t/8,a[1]+(b[1]-a[1])*t/8)),2)) for t in range(9)])
gy,gx=np.gradient(H[LB.I0:LB.I1,LB.J0:LB.J1]);s=np.degrees(np.arctan(np.hypot(gx,gy)));w=(LB.U>-20)&(LB.U<92)&(LB.V>-27)&(LB.V<34);k=np.argwhere(w&(s>38));print('pentes > 38 deg',len(k),'cases, max',round(float(s[w].max())),[(round(float(LB.U[tuple(q)])),round(float(LB.V[tuple(q)]))) for q in k[::max(1,len(k)//10)]])
q=[(p[0],p[1],p[2]-PB.P9.ZL) for p in G['bots']['points'] if max(map(abs,PB.L(p[0],p[1])))<130];print('bots par hauteur',{e:sum(abs(p[2]-e)<.4 for p in q) for e in(0.,.5,3.25)})
F={x[0] for x in json.load(open(D+'essai/etat/data/fichiers.json'))};need=set()
import glob,os
for f in glob.glob(D+'pret/*.json'):
    j=json.load(open(f));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};need|={v for m in u for v in(j['mats'][m].get('couleur'),j['mats'][m].get('relief'),j['mats'][m].get('rugosite_metal')) if v}
print('images dont le lieu se sert',len(need),'absentes de fichiers.json',sorted(need-F)[:12]);print('sol',hashlib.md5(gzip.open(P+'m2_sol.bin.gz').read()).hexdigest()[:8],'loin',hashlib.md5(gzip.open(P+'m2_loin.bin.gz').read()).hexdigest()[:8])
