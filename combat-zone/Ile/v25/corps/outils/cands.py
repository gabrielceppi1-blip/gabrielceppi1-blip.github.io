"""cands.py: the candidates"""
import numpy as np,mh,perso
HD={'arms/l-lowerarm-muscle-incr':.8,'arms/l-upperarm-shoulder-muscle-incr':.25,'arms/l-upperarm-muscle-incr':.3,'hands/l-hand-scale-incr':.35,'hands/l-hand-fingers-diameter-incr':.35,'legs/l-lowerleg-muscle-incr':.7,'legs/l-upperleg-muscle-incr':.5,'neck/neck-scale-horiz-incr':.45,'neck/neck-scale-depth-incr':.3,'torso/torso-vshape-incr':.15,'torso/torso-muscle-dorsi-incr':.4,'torso/torso-muscle-pectoral-incr':.35}
FD={'arms/l-lowerarm-muscle-incr':.5,'arms/l-upperarm-muscle-incr':.25,'legs/l-lowerleg-muscle-incr':.4,'legs/l-upperleg-muscle-incr':.35,'torso/torso-muscle-dorsi-incr':.25}
PH='middleage_caucasian_male/middleage_lightskinned_male_diffuse.png';PF='young_caucasian_female/young_lightskinned_female_diffuse.png'
VIS={'chin/chin-width-incr':.35,'head/head-square':.35,'eyebrows/eyebrows-trans-down':.3,'cheek/l-cheek-bones-incr':.35}
def dedans():
    I=set();O=set()
    for i in mh.BODY:
        u=mh.BT[mh.BFT[i]].mean(0);(I if .762<u[0]<.86 and u[1]<.175 else O).update(mh.BF[i])
    return I-O
def mains(X,sx):
    """the fingers of the MakeHuman mesh, each phalanx laid at its best place"""
    V=mh.echelle(mh.forme(sx,age=.55,muscle=.8,poids=.5,prop=.5,detail={'hands/l-hand-fingers-diameter-incr':.2} if sx=='male' else {}),np.ptp(X[:mh.NB,1]));n=mh.NB;Y=X.copy();ids=[i for i,b in enumerate(mh.OS) if b[:-5] in('index','middle','ring','pinky','thumb') or b.startswith('hand')];A=np.zeros((n,3))
    for i in ids:
        b=mh.OS[i];w=mh.W0[:n,i]
        if not b.startswith('hand'): # a phalanx follows with its neighbours of the same finger, for a steady direction
            for q in(1,2,3): w=w+.12*mh.W0[:n,mh.OS.index(b[:-4]+f'0{q}'+b[-2:])]
        a=(w[:,None]*V[:n]).sum(0)/w.sum();c=(w[:,None]*X[:n]).sum(0)/w.sum();H=((V[:n]-a)*w[:,None]).T@(X[:n]-c);U,D,Vt=np.linalg.svd(H);d=np.sign(np.linalg.det(Vt.T@U.T));R=Vt.T@np.diag([1,1,d])@U.T;s=np.clip((D*[1,1,d]).sum()/(w*((V[:n]-a)**2).sum(1)).sum(),.88,1.12);f=lambda P:(P-a)@R.T*s+c
        A+=mh.W0[:n,i][:,None]*f(V[:n]);r=mh.RIG[b]
        if not b.startswith('hand'):
            for e in('head','tail'):
                if r[e]['strategy']=='CUBE' and (e=='head' or '_03' in b): k=mh.CUBE[r[e]['cube_name']];Y[k]=f(V[k])
    g=mh.W0[:n][:,ids].sum(1)[:,None];Y[:n]=A+(1-g)*X[:n];return Y
def bs(m):
    X=mains(np.load(mh.C+f"sortie/bs_{'male' if m else 'female'}.npy"),'male' if m else 'female');O=np.array(sorted(dedans()))
    # the inside of the mouth follows the lips instead of being laid on the skin
    V=mh.echelle(mh.forme('male',age=.55,muscle=.85,poids=.5,prop=.5) if m else mh.forme('female',age=.52,muscle=.65,poids=.48,prop=.5,cup=.45),np.ptp(X[:mh.NB,1]));c=V[mh.CUBE['joint-mouth']].mean(0);d=np.linalg.norm(V[:mh.NB]-c,axis=1);B=np.setdiff1d(np.where(d<.055)[0],O);A=np.linalg.lstsq(np.c_[V[B],np.ones(len(B))],X[B],rcond=None)[0];Y=np.c_[V[O],np.ones(len(O))]@A;g=np.r_[c,1]@A;X[O]=g+(Y-g)*[.6,.45,.8]-[0,0,.010];print('bouche',len(O),len(B));return mh.echelle(X,1.82 if m else 1.72)
def costaud(V,sx):
    a=mh.forme(sx,age=.55,muscle=.7,poids=.5,prop=.5);b=mh.forme(sx,age=.55,muscle=1. if sx=='male' else .92,poids=.70 if sx=='male' else .60,prop=.5,detail=HD if sx=='male' else FD)
    k=np.ptp(V[:mh.NB,1])/np.ptp(a[:mh.NB,1]);ja,jb=mh.joints(a),mh.joints(b);d=(b-a)-mh.W0@np.array([jb[o]-ja[o] for o in mh.OS]);F=np.array([mh.BF[i] for i in mh.BODY])
    def nor(P):
        x=np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]]);N=np.zeros((mh.NB,3))
        for q in range(4): np.add.at(N,F[:,q],x)
        return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
    e=(d[:mh.NB]*nor(a)).sum(1)*k;E=np.vstack([F[:,[q,(q+1)%4]] for q in range(4)]);n=np.bincount(E.ravel(),minlength=mh.NB)
    e*=1-mh.W0[:mh.NB,mh.OS.index('head')]
    for _ in range(6): e=.5*e+.5*(np.bincount(E[:,0],e[E[:,1]],mh.NB)+np.bincount(E[:,1],e[E[:,0]],mh.NB))/n
    e=np.clip(e,-.004,.035);X=V.copy();D=e[:,None]*nor(V);X[:mh.NB]+=D;from scipy.spatial import cKDTree
    dd,ii=cKDTree(V[:mh.NB]).query(V[mh.NB:],k=24);w=1/(dd+.004)**2;X[mh.NB:]+=(D[ii]*w[:,:,None]).sum(1)/w.sum(1,keepdims=True);return X
NOMS={'1':'Athlétique','2':'Lourd','3':'Sculpté','4':'Rocketbox','5':'Sculpté costaud'}
SRC={'1':'MakeHuman (CC0)','2':'MakeHuman (CC0)','3':'Blender Studio (CC0)','4':'Microsoft Rocketbox (MIT)','5':'Blender Studio + MakeHuman (CC0)'}
def fais(n):
    if n in('5h','5f'):
        m=n=='5h';V=costaud(bs(m),'male' if m else 'female');V=mh.echelle(V,1.82 if m else 1.72)
        return perso.mh_perso(V,PH,None,barbe=.5,serre=1) if m else perso.mh_perso(V,PF,'ponytail01',sourcil='eyebrow004')
    if n=='1h': V=mh.forme('male',age=.60,muscle=.92,poids=.52,prop=.62,haut=.5,detail={**HD,**VIS});return perso.mh_perso(mh.echelle(V,1.82),PH,None,barbe=.5)
    if n=='1f': V=mh.forme('female',age=.55,muscle=.80,poids=.48,prop=.85,cup=.42,ferme=.75,detail=FD);return perso.mh_perso(mh.echelle(V,1.72),PF,'ponytail01',sourcil='eyebrow004')
    if n=='2h': V=mh.forme('male',age=.62,muscle=1.,poids=.78,prop=.55,haut=.5,detail={**HD,**VIS,'arms/l-lowerarm-fat-incr':.3,'neck/neck-scale-horiz-incr':.8,'stomach/stomach-tone-incr':.5});return perso.mh_perso(mh.echelle(V,1.82),PH,None,barbe=.5)
    if n=='2f': V=mh.forme('female',age=.58,muscle=.95,poids=.68,prop=.8,cup=.5,ferme=.75,detail={**FD,'arms/l-lowerarm-muscle-incr':.8,'stomach/stomach-tone-incr':.5});return perso.mh_perso(mh.echelle(V,1.72),PF,'ponytail01',sourcil='eyebrow004')
    if n in('3h','3f'):
        V=bs(n=='3h')
        return perso.mh_perso(V,PH,None,barbe=.5) if n=='3h' else perso.mh_perso(V,PF,'ponytail01',sourcil='eyebrow004')
    if n in('4h','4f'): import rb;return rb.rb_perso(n[1],1.82 if n=='4h' else 1.72)
