"""controle_pk.py : pour les trois lieux, raccord du chemin avec la vraie route, pentes, hauteur des points de bots (sur essai/etat)"""
import sys,json,math,os,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits4/';sys.path.insert(0,D+'donnees')
import lieu_pk as LB,plan_pk29 as PB
from scipy import ndimage as nd
P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);h=lambda u,v:round(float(nd.map_coordinates(H,[[LB.R_-PB.W(u,v)[1]],[PB.W(u,v)[0]+LB.R_]],order=1)[0])-PB.P9.ZL,2)
(a,b),(c,d),_=PB.P9.CHEM;print(PB.NOM,'chemin (terrain, cour)',[(h(a+(c-a)*t,b+(d-b)*t),round(float(PB.pente(a+(c-a)*t,b+(d-b)*t)),2)) for t in(0,.25,.5,.75,.9,1.,1.1,1.25)])
gy,gx=np.gradient(H[LB.I0:LB.I1,LB.J0:LB.J1]);s=np.degrees(np.arctan(np.hypot(gx,gy)));w=np.hypot(LB.U,LB.V)<34;k=np.argwhere(w&(s>38));print('pentes > 38 deg',len(k),[(round(float(LB.U[tuple(q)])),round(float(LB.V[tuple(q)]))) for q in k[::max(1,len(k)//6)]])
q=[round(p[2]-PB.P9.ZL) for p in G['bots']['points'] if max(map(abs,PB.L(p[0],p[1])))<34];print('bots par hauteur',{e:q.count(e) for e in sorted(set(q))});dB=np.array([float(LB.BIT_.distance(LB.sh.Point(o[1],o[2]))) for o in PB.OBJ]);print('objets hors du sol de la cour',[o[0] for o,x in zip(PB.OBJ,dB) if x>.3 and o[0][:2]!='ml'])
