"""mesure6.py <pret> modele… : par morceau, matiere, image, surface et points par metre (mediane pesee par la surface)"""
import sys,os;M=sys.argv[2:];A=sys.argv[1].rstrip('/')+'/';sys.path[:0]=[os.path.dirname(os.path.realpath(__file__))+'/../dessin4'];sys.argv=['x',A,'/x']
from uv import *
from PIL import Image
pq=json.load(open(A+'m2_paquets.json'))
for n in M:
    f=A+pq[n][0];j=json.load(open(f+'.json'));B=np.memmap(f+'.bin',np.uint8,'r');a=j['assets'][n]
    print('##',n,pq[n],{k:v for k,v in a.items() if k!='parts'} if len(str(a.keys()))<300 else '',{c:len(L) for c,L in a['parts'].items()})
    for co,L in a['parts'].items():
        for k in L:
            if not k.get('i'): continue
            t=place(B,k)[rangs(B,k)];d=j['mats'].get(k['m']) or {};ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;s='-'
            if d.get('couleur') and k.get('u') is not None and os.path.exists(A+d['couleur']):
                W=Image.open(A+d['couleur']).size;w=lire(B,k,'u')[rangs(B,k)]*W;au=np.abs(np.linalg.det(w[:,1:]-w[:,:1]))/2;p=np.sqrt(au/np.maximum(ar,1e-9));o=p.argsort();s='%s %s med %d p10 %d'%(W,os.path.getsize(A+d['couleur'])//1024,p[o][np.searchsorted(ar[o].cumsum(),ar.sum()/2)],p[o][np.searchsorted(ar[o].cumsum(),ar.sum()*.1)])
            print(' ',co,k['m'],k['i']//3,'tri %.1f m2'%ar.sum(),t.reshape(-1,3).min(0).round(2),t.reshape(-1,3).max(0).round(2),s,str({c:v for c,v in d.items()})[:230])
