"""terrasses4.py : la place des 8 gares neuves dans le terrain. terrasse(H, W) rend H avec une cour plate par gare ; a appeler UNE fois, juste APRES le deblai/remblai de la voie (equipe train), sur un terrain neuf.
En ligne : python terrasses4.py <sol_neuf.npz> <m2_reseau.json> (remplace le fichier)."""
import sys,json,math,os,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from voie4 import *
from scipy.spatial import cKDTree
# nom : cote (+1 = gauche du sens de la ligne), quai de a a b (metres), metre du batiment, modele, cour (m au-dessus du rail), rampes (a, b)
GARES={'VENT-DEBOUT':(-1,36,96,64,'p',-1.4,1,1),'CLAIR-ALLÉE':(1,384,444,414,'b',.3,1,1),'BONNE-AFFAIRE':(-1,997,1047,1021,'w',.3,1,0),'VERTIGE':(1,1088,1148,1120,'p',0.,1,1),'TÔLE-FROIDE':(-1,1954,2014,1982,'b',-1.,1,1),"BOTTE-D'OR":(1,2790,2850,2818,'w',.5,1,1),'HAUTE-TENSION':(-1,3165,3225,3202,'b',-.5,1,0),'FORT-SILENCE':(-1,3332,3392,3360,'p',.3,1,1)}
YB=18.5;DM=17.   # la cour : jusqu'a 18,5 m de l'axe, 17 m de part et d'autre du batiment
def zones(g): s,a,b,mb,_,dy,_,_=GARES[g];return [(a-12.5,b+12.5,1.6,5.4,-.45),(a-1,b+1,5.4,9.,dy),(mb-DM,mb+DM,5.4,YB,dy)]+([(a-1,a+8,5.4,12.6,dy)] if g=='VENT-DEBOUT' else [(b-8,b+1,5.4,12.6,dy),(a-16,a-12,1.6,5.4,-.45)] if g=='FORT-SILENCE' else [])      # + le chateau d'eau des terminus ; le bout des planches de FORT-SILENCE (le talus du pont tombait de 1,1 m)
def clampe(H,z,m,v,zr,keep):
    """aplatit les rectangles z=[(m0,m1,v0,v1,niveau)] (niveau au-dessus du rail zr), talus de 1,5 pour 1 autour ; keep : 0 = on ne touche pas, 1 = libre"""
    up=np.full(H.shape,1e9);lo=-up;de=np.full(H.shape,1e9);T=H.copy()
    for m0,m1,v0,v1,n in z: d=np.hypot(np.maximum(0,np.maximum(m0-m,m-m1)),np.maximum(0,np.maximum(v0-v,v-v1)));up=np.minimum(up,zr+n+d/1.5);lo=np.maximum(lo,zr+n-d/1.5);T=np.where(d==0,zr+n,T);de=np.minimum(de,d)
    T=np.where(de>0,np.where(lo>up,(lo+up)/2,np.clip(H,lo,up)),T);return H+(T-H)*keep
def fenetre(m0,m1,r=45):
    p=V[max(0,int(m0)):int(m1)+1,:2];x0,y0=np.floor(p.min(0)-r).astype(int);x1,y1=np.ceil(p.max(0)+r).astype(int);X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y1,y0-1,-1));m,v=mv(np.c_[X.ravel(),Y.ravel()]);return (slice(1280-y1,1280-y0+1),slice(x0+1280,x1+1281)),X,Y,m.reshape(X.shape),v.reshape(X.shape)
def routes(W,nom='RAIL'):
    q=[np.c_[np.array(w['P'])*[1,-1],np.full(len(w['P']),w['l']/2)] for w in W if w['nom']!=nom];q=np.concatenate(q);return cKDTree(q[:,:2]),q[:,2]
def terrasse(H,W):
    H=np.array(H,float);TR,l=routes(W)
    for g,(s,a,b,*_) in GARES.items():
        S_,X,Y,m,v=fenetre(a-18,b+18);d,k=TR.query(np.c_[X.ravel(),Y.ravel()]);keep=np.clip((d-l[k]-1.)/1.5,0,1).reshape(X.shape)*((v*s>1.6)&(v*s<YB+14));H[S_]=clampe(H[S_],zones(g),m,v*s,pt((a+b)/2)[2],keep)
    return H
def lit(H,W):
    """ESSAI SEULEMENT, en attendant le terrain de train : lit de la voie a rail - 0,4, talus 1,5 pour 1, routes et tunnels laisses"""
    H=np.array(H,float);TR,l=routes(W)
    for m0 in range(0,len(V)-1,60):
        S_,X,Y,m,v=fenetre(m0,min(m0+60,len(V)-1),30);k=np.clip(np.round(m).astype(int),0,len(V)-1);ok=(m>=m0-.5)&(m<=m0+60.5)&~np.any([(m>a)&(m<b) for a,b in LI['tunnels']+LI['ponts']],0);d,q=TR.query(np.c_[X.ravel(),Y.ravel()]);keep=np.clip((d-l[q])/2,0,1).reshape(X.shape);keep=np.where(np.abs(v)<3.2,1,keep)*ok;e=np.maximum(0,np.abs(v)-3.2)/1.5;H[S_]+=(np.clip(H[S_],V[k,2]-.4-e,V[k,2]-.4+e)-H[S_])*keep
    return H
if __name__=='__main__':
    f,r=sys.argv[1:3];z=dict(np.load(f));h=z['H'];n=terrasse(h,json.load(open(r))['W']);z['H']=n.astype(h.dtype);np.savez_compressed(f,**z);print('terrasses :',len(GARES),'gares,',int((abs(n-h)>.02).sum()),'m2 touches, plus grand ecart',round(float(abs(n-h).max()),1),'m')
