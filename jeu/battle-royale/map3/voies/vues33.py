"""vues33.py : photos A PIED sur les routes neuves : les endroits des 12 photos du joueur, les ponts, les passages a niveau, le quai du port."""
import json
src=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/vues31.py').read().split("ciel('geantes_ciel'")[0];exec(src)
W={w['nom']:w for w in json.load(open(F+'pret/m2_reseau.json'))['W']}
def pied(nom,voie,pt,recul=26,cote=1.2,haut=3.2,vise=22):      # derriere le point, sur la route, l'oeil un peu haut comme sur ses photos
    w=W[voie];p=np.array(w['P'])*[1,-1];hh=np.array(w['h']);i=int(np.hypot(*(p-pt).T).argmin());a=max(0,i-int(recul/w['ds']));b=min(len(p)-1,i+int(vise/w['ds']))
    if i-a<6: a,b=min(len(p)-1,i+int(recul/w['ds'])),max(0,i-int(vise/w['ds']))
    t=p[b]-p[a];t/=np.hypot(*t);e=p[a]+np.array([-t[1],t[0]])*cote;libre(nom,e[0],e[1],hh[a]+haut,p[b][0],p[b][1],hh[b]+.6)
pied('v1_pont_rail','RAIL',(285,450),60,2.2,5,30);pied('v2_passage_nord','nord',(772,306));pied('v3_passage_hopital','hopital',(118,89));pied('v4_milieu_pont','milieu',(285,385),45,1.5,4);pied('v5_autoroute_pont','autoroute',(-60,-145),45,2,4)
pied('v6_mortelune_beton','milieu',(-80,330),30);pied('v7_nord_moulin','nord',(520,680),30);pied('v8_corniche','corniche',(-60,-396),30);pied('v9_est','est',(560,-300),30);pied('v10_gare','gare',(440,180),30)
pied('v13_rail_gare','RAIL',(561,-20),26,2.2,3.2,24);pied('v14_beton_nord','p24',(-8,628),18)
pied('v15_entree_bonne','p21',(-178,-310),30);pied('v16_entree_pierre','p19',(-272,512),26);pied('v17_entree_plein','passage',(-172,80),22)
ciel('v11_quai',-470,-300,70,16,235,1);ciel('v12_plein_cent',-165,75,60,20,120,1)
import sys as _s
L=O;k=_s.argv[1].split(',') if len(_s.argv)>1 else None
if k: L=[l for l in O if l.split('|')[0].split('_')[0] in k]
open('jeu/sortie/v33.vues','w').write(';'.join(L));print([l.split('|')[0] for l in L])
