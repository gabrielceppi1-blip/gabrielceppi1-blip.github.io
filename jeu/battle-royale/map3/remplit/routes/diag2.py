import sys;sys.path.insert(0,'..');sys.path.insert(0,'.')
from outil import *
import pose_routes as R,collections
X=Map('base','base') if 0 else None
import shutil,os
for f in('m2_carte.json','m2_reseau.json'): shutil.copy('base/'+f,'essai/pret/'+f)
shutil.copy('base/m2_placements.json','essai/data/')
X=Map('essai/pret','essai/data');s=R.A(X);s.noms=json.load(open(S+'final/etat/pret/m2_jeu.json'))['noms']
for n in('ca_panneau','ca_affiche_duo_0','ca_abribus','rp_tracteur','rp_moissonneuse','bo_ble','botte_ronde','ca_tournesols'): print(n,X.DI.get(n))
# champs : qui refuse, autour des vides
V={v[0]:v[1:] for v in json.load(open('vides.json'))}
nom={1:'objet',2:'route',4:'eau',8:'pt bot',16:'vert',32:'lieu',64:'cime',128:'lien'}
for v in(5,17,21,22,23,25,14,11,3):
    x0,y0,r=V[v];c=collections.Counter();n=0
    for a in range(-32,33,4):
        for b in range(-32,33,4):
            x,y=x0+a,y0+b
            if math.hypot(a,b)>r+4 or math.hypot(x-R.JX,y-R.JY)>R.JR-8: continue
            n+=1;q=s.monde('botte_ronde',x,y,0,1.0);i,j=s.ij(q);g=int(np.bitwise_or.reduce(s.G[j,i]))
            for k in nom:
                if g&k: c[nom[k]]+=1
            if g&(1|2|4|8|32)==0: c['LIBRE']+=1
            if X.pente(x,y,3)>.2: c['pente>.2']+=1
    print(v,(x0,y0,r),n,dict(c),'jeu',round(math.hypot(x0-R.JX,y0-R.JY)))
