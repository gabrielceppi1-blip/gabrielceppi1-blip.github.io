"""controle_mr.py : apres tout_mr.sh ; lignes de flotte.py a nous, terrain pose contre jetee, plage et chemin, bots par hauteur, images absentes de fichiers.json"""
import sys,json,math,re,glob,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/plage/';sys.path.insert(0,D+'donnees')
import lieu_mr as LB,plan_mr29 as PB
from scipy import ndimage as nd
P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);h=lambda u,v:round(float(nd.map_coordinates(H,[[LB.R_-PB.W(u,v)[1]],[PB.W(u,v)[0]+LB.R_]],order=1)[0])-PB.P9.ZL,2)
n=0
for l in open(D+'essai/flotte.log'):
    m=re.search(r'(\S+)\s+(-?[\d.]+),(-?[\d.]+) z',l)
    if m:
        u,v=PB.L(float(m[2]),float(m[3]))
        if m[1].startswith(('mr_','ml_mb','cm_','entrepot_mr')) and math.hypot(u,v)<140 or PB.clos(u,v): n+=1;print('A NOUS',round(u,1),round(v,1),l.strip()[:120])
print('flotte, lignes a nous',n);print('plage u=-40',[h(-40,v) for v in(1,-10,-20,-30,-40,-50,-60,-70)],'u=60',[h(60,v) for v in(1,-20,-40,-60)],'chemin',[(h(61,v),round(float(PB.pente(61,v)),2)) for v in(12,18,24,28,31,33,35)],'est',[h(u,4) for u in(66,70,76,82,90)],'ouest',[h(u,4) for u in(-86,-90,-96,-104)])
q=[(p[0],p[1],p[2]-PB.P9.ZL) for p in G['bots']['points'] if max(map(abs,PB.L(p[0],p[1])))<130];print('bots par hauteur',{e:sum(abs(p[2]-e)<.35 for p in q) for e in(0.,.25,3.6,.4,15.8)},'total',len(q))
F={x[0] for x in json.load(open(D+'essai/etat/data/fichiers.json'))};need=set()
for f in glob.glob(D+'pret/*.json'):
    j=json.load(open(f));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};need|={v for m in u for v in(j['mats'][m].get('couleur'),j['mats'][m].get('relief'),j['mats'][m].get('rugosite_metal')) if v}
print('images',len(need),'absentes de fichiers.json',sorted(need-F)[:12],'neuves',sorted(n for n in need if n.startswith('mr_')))

W_={};[W_.update({n:a for n,a in json.load(open(f))['assets'].items()}) for f in glob.glob(D+'pret/*.json')+[D+'../'+q+'.json' for q in('manoir/pret/ml_kit_meubles','place_cm/pret/cm_kit')]]
for l in('near','moyen','far'): print('triangles',l,sum(sum(p['i'] for p in W_[q[0]]['parts'][l])//3 for q in [['entrepot_mr_'+n] for n in[*PB.BAT,'sol']]+PB.OBJ))
