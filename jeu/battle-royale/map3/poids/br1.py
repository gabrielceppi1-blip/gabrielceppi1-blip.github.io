"""Vue : ce qui n'est tenu que par les vieux modes."""
import pickle,re,collections
from base import *
from graphe import SRC,mots
import motifs
A,DE,M,dbl,U,JS=pickle.load(open(D+'g.pkl','rb'))
CARTE={'cartes.js','cartes_esc.js','petites26.js','deux_cartes.js','deux_data.js','deux_pose.js','lieux_esc.js','liste_esc.js','lieux_g2.js','matieres_g2.js','decor_liste.js','nav_esc.js','serre_esc.js','nuit.js','carte_bus.js','carte_ville.js','toits27_data.js'}
Z=set('armee behemoth betes bus butinz cendres convoi courant defis dialogues exfil finale finale2 finale2_foule finale2_mots finale2_objets finale2_plans finale2_scene finale2_vallee finale3_objets finales manches quetes recrues reperes salon sauve soldats survie telephone triche decor manche modes modes_plus g2 blasons numero ralenti series tournoi vote dur forge finale_objets'.split());Z={x+'.js' for x in Z}
inst=set(json.loads(lire('m2_placements.json'))['inst'])
def tient(n):
    if n in inst: return {'BR'}
    return {x for x in U.get(n,()) if not x.startswith(('carte:','json:m2_murs','json:butin_2','json:portes_2','json:plus_esc','json:m2_p')) and x.split(':')[1] not in CARTE}
per=collections.defaultdict(list)
for n in A: per[DE[n]].append(n)
rows=[]
for b,L in per.items():
    if b+'.bin' not in E or b.startswith('m2p'): continue
    ev=collections.Counter(x for n in L for x in tient(n));vz=[x for x in ev if x.split(':')[-1] not in Z]
    rows.append((E[b+'.bin'][1]/1e6,b,len(L),sum(1 for n in L if tient(n)),'mort' if not ev else 'zombies' if not vz else 'vivant',[(x.replace('code:','').replace('cle:','~'),ev[x]) for x in sorted(vz or ev,key=lambda x:-ev[x])[:5]]))
c=collections.Counter();n_=collections.Counter()
for r in rows: c[r[4]]+=r[0];n_[r[4]]+=1
print({k:(round(v,1),n_[k]) for k,v in c.items()})
for k in('vivant','zombies'):
    print('##',k)
    for r in sorted(rows,reverse=True):
        if r[4]==k and r[0]>.25: print(round(r[0],1),*r[1:4],str(r[5])[:190])
print('## autres .bin',[(e[0],round(e[1]/1e6,1)) for e in sorted(J['f'],key=lambda e:-e[1]) if e[0].endswith('.bin') and e[0][:-4] not in per and e[1]>1.5e5])
