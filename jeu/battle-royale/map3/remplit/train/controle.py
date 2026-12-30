"""controle.py : la ligne finale contre les regles de la mission. Doit finir par MAUVAIS 0."""
import json,numpy as np
from mesure import rayon,pente
f=json.load(open('ligne.json'));L=np.array(f['voie']);z=np.load('base_train.npz');i,j=np.round((L[:,0]+1280)/2).astype(int),np.round((L[:,1]+1280)/2).astype(int);g=lambda n:z[n][i,j]
r,p=rayon(L),np.abs(pente(L));out=np.ones(len(L),bool);gm=np.hypot(L[:,0]-440,L[:,1]-60)<190
for a,b in f['ponts']+f['tunnels']: out[a:b]=0
q=np.array([abs(pente(L)[s-45:s+46]).max() for _,s,_ in f['gares']]);R={'rayon < 120':int((r<120).sum()),'pente > 3,02 %':int((p>3.02).sum()),'eau hors pont':int((g('eau')&out).sum()),'lac < 5 m':int((g('dL')<5).sum()),'batiment < 5 m (hors GARE-MINUIT)':int(((g('dB')<5)&~gm).sum()),'hors cercle':int((np.hypot(L[:,0]-165,L[:,1]-70)>822).sum()),'quai en pente > 0,5 %':int((q>.5).sum()),'gares':int(not 8<=len(f['gares'])<=10),'tunnel hors 60-160 m':sum(not 60<=b-a<=160 for a,b in f['tunnels'])}
print('rayon min %.0f, pente max %.2f, quais %s, lac le plus pres %.0f m'%(r.min(),p.max(),q.round(2).tolist(),g('dL').min()));print(R);print('MAUVAIS',sum(R.values()))
h=g('H')-L[:,2];k=(h>5)&out;print('tranchees de plus de 5 m :',[(int(a),int(b)) for a,b in zip(np.flatnonzero(np.diff(np.r_[0,k.astype(int),0])==1),np.flatnonzero(np.diff(np.r_[0,k.astype(int),0])==-1))])
e=np.flatnonzero(g('eau')&out);print('eau hors pont aux metres',e[:3].tolist(),e[-3:].tolist())
