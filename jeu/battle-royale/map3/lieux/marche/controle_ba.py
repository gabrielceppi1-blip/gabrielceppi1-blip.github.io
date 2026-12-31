"""controle_ba.py : apres tout_ba.sh ; lignes de flotte.py a nous, terrain pose contre rue et place, bots par hauteur, images absentes de fichiers.json"""
import sys,json,math,re,glob,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/marche/';sys.path.insert(0,D+'donnees')
import lieu_ba as LB,plan_ba29 as PB
from scipy import ndimage as nd
P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);h=lambda u,v:round(float(nd.map_coordinates(H,[[LB.R_-PB.W(u,v)[1]],[PB.W(u,v)[0]+LB.R_]],order=1)[0])-PB.P9.ZL,2)
n=0
for l in open(D+'essai/flotte.log'):
    m=re.search(r'(\S+)\s+(-?[\d.]+),(-?[\d.]+) z',l)
    if m:
        u,v=PB.L(float(m[2]),float(m[3]))
        if m[1].startswith(('ba_','ml_mb','cm_','entrepot_ba')) and math.hypot(u,v)<140 or PB.clos(u,v): n+=1;print('A NOUS',round(u,1),round(v,1),l.strip()[:120])
print('flotte, lignes a nous',n);print('terrain contre rue',[(u,v,h(u,v),round(float(PB.pente(u,v)),2)) for u in(-12,0,8) for v in(-34,-37,-39)],'bords',[(q,h(*q)) for q in((-24,-6),(-30,-6),(-36,-6),(0,26),(0,32),(50,-6),(56,-6),(20,-26),(30,14))])
q=[(p[0],p[1],p[2]-PB.P9.ZL) for p in G['bots']['points'] if max(map(abs,PB.L(p[0],p[1])))<130];print('bots par hauteur',{e:sum(abs(p[2]-e)<.35 for p in q) for e in(0.,3.6,-.4)},'total',len(q))
F={x[0] for x in json.load(open(D+'essai/etat/data/fichiers.json'))};need=set()
for f in glob.glob(D+'pret/*.json'):
    j=json.load(open(f));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};need|={v for m in u for v in(j['mats'][m].get('couleur'),j['mats'][m].get('relief'),j['mats'][m].get('rugosite_metal')) if v}
print('images',len(need),'absentes de fichiers.json',sorted(need-F)[:12],'neuves',sorted(n for n in need if n.startswith('ba_')))

W_={};[W_.update({n:a for n,a in json.load(open(f))['assets'].items()}) for f in glob.glob(D+'pret/*.json')+[D+'../'+q+'.json' for q in('manoir/pret/ml_kit_meubles','place_cm/pret/cm_kit','transport/pret/tv_kit')]]
for l in('near','moyen','far'): print('triangles',l,sum(sum(p['i'] for p in W_[q[0]]['parts'][l])//3 for q in [['entrepot_ba_'+n] for n in[*PB.BAT,'sol']]+PB.OBJ))
