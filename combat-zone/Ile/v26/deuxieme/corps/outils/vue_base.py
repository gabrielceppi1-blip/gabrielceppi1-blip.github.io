"""vue_base.py : the base man and woman in the plain sports layer (work layer, never an outfit), for the guide"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,perso,sq,cands,numpy as np,pickle,json
C=mh.C;J=[];su=[]
for s,x in(('h',-.62),('f',.62)):
    b=np.load(C+f'sortie/base_{s}.npz');V=b['V']+np.load(C+f'garde/visage_1_{s}.npy');p=perso.mh_perso(V,cands.PH if s=='h' else cands.PF,None if s=='h' else 'ponytail01',barbe=.4 if s=='h' else 0,sourcil='eyebrow009' if s=='h' else 'eyebrow004');L=[l for l in p['L'] if l['nom'] not in('tshirt','pantalon','bottes')]
    ca=set(np.load(C+f'garde/cache_dessous_{s}.npy').tolist());F=[mh.BF[i] for k,i in enumerate(mh.BODY) if k not in ca];FT=[mh.BFT[i] for k,i in enumerate(mh.BODY) if k not in ca];L[0]['F']=F;L[0]['UV']=perso.coins(mh.BT,FT);d=np.load(C+f'garde/dessous_{s}.npz')
    for z,c in((0,(.20,.23,.22)),(1,(.13,.15,.15))): f=d['F'][d['zone'][d['F'][:,0]]==z];L.append(dict(nom='dessous',P=d['P'],Z=p['K'].poids(d['P'],d['W']),F=f.tolist(),UV=np.zeros((f.size,2)),mat=dict(genre='uni',col=c)))
    p['L']=L;R,_=perso.fige(p,sq.POSES['debout']);su.append((R,x))
for k,rz in((0,.15),(1,2.6)): J.append(dict(out=C+f'rendus/base_{k}.png',w=900,h=760,sujets=[(R,x,0,rz) for R,x in su],de=(0,-10,1.3),vise=(0,0,.94),champ=11.6,samples=14))
pickle.dump(J,open(C+'sortie/base.pkl','wb'))
