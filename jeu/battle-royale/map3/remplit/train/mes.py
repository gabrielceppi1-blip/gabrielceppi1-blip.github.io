import numpy as np,json
from scipy.ndimage import map_coordinates as mc
from scipy.spatial import cKDTree
R=1280;L=json.load(open('ligne.json'));V=np.array(L['voie']);z=np.load('../voies/base.npz');bs=z['bs'];HB=np.where(bs,z['HN'],z['H']);eau=z['eau'];HS=np.load('../serre/sol_neuf.npz')['H'];pi=np.load('../voies/tenu_exact.npz')['pieds']
at=lambda F,p,o=1:mc(F.astype('f4'),[R-p[:,1],p[:,0]+R],order=o)
b,s=at(HB,V),at(HS,V);d,e=V[:,2]-b,V[:,2]-s
print('ecart voie-base: remblai max',d.max().round(1),d.argmax(),'deblai',d.min().round(1),d.argmin(),'| base-sol_neuf >1m :',int((abs(b-s)>1).sum()))
def pl(m,n=4):
    q=np.flatnonzero(np.diff(np.r_[0,m.astype(int),0]));return[(int(a),int(c)) for a,c in zip(q[::2],q[1::2]) if c-a>=n]
print('remblai>4.4',pl(d>4.4));print('eau',pl(at(eau,V,0)>b+.05,1));print('deblai>5.6',pl(d<-5.6),'deblai>8',pl(d<-8.3));print('ville',pl(at(bs,V,0)>.5))
for m in(770,780,790,800,820,850,882,914,920,930,940,2130,2140,2150,2170,2181,2200,2230,2250,2260,2270): print(m,V[m,:2].round(),'prof base',round(-d[m],1),'sol',round(-e[m],1),end=' ; ')
print()
O=json.load(open('../final/etat/pret/m2_reseau.json'));w=O['W'][0];P=np.array(w['P'])*[1,-1];h=np.array(w['h']);T=cKDTree(V[:,:2]);dd=T.query(P)[0];print('ancienne',len(P),'P480',P[480],'P1760',P[1760],'loin de la neuve',pl(dd>15,30));print('f',pl(np.array(list(w['f']))=='1'),w['tunnels'],w['ds'])
print([ (c['a'],c['b'],c['ka'],round(c['x']),round(-c['z'])) for c in O['croix'] if c.get('passage')])
g=json.load(open('../final/etat/data/m2_placements.json'))['rail']['gares'];print([(q['nom'],q['x'],q['y'],int(cKDTree(P).query((q['x'],q['y']))[1]),round(float(T.query((q['x'],q['y']))[0]),1)) for q in g])
