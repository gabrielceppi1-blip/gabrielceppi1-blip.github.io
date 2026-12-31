"""sol.py : le sol de la foret. seme(K, HF, bs) change K sur place (12 couches, nord en haut) : 0 terre, 5 sous-bois, 8 herbe haute, 11 gravier.
Lit plan.json et masque.npz, ecrits par pose_foret.pose : lancer pose.py une fois AVANT (le plan ne bouge pas d'une fois a l'autre si le sol ne bouge pas). A appeler apres le calcul de K, juste avant ecrit_sol."""
import os,json,numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
D=os.path.dirname(os.path.abspath(__file__));R_=1280;q8=lambda a:np.clip(np.round(a*255/11)*11,0,255)
def _dist(P,Z):
    x0,x1,y0,y1=Z;gx,gy=np.meshgrid(np.arange(x0,x1+1),np.arange(y1,y0-1,-1));Q=np.concatenate([a+(b-a)*np.linspace(0,1,max(2,int(2*np.hypot(*(b-a)))+1))[:,None] for a,b in zip(P[:-1],P[1:])]);return cKDTree(Q).query(np.stack([gx,gy],-1).reshape(-1,2))[0].reshape(gx.shape)
def seme(K,HF,bs):
    P=json.load(open(D+'/bon/plan.json'));M=np.load(D+'/bon/masque.npz')      # bon/ : copie faite par la chaine (final/pose_lieux.py) ; les essais des equipes reecrivent plan.json
    g=np.random.default_rng(58);bilan={}
    for nom,Z in(('foret',P['Z']),('bosquets',P['ZB'])):
        x0,x1,y0,y1=Z;s=np.s_[R_-y1:R_-y0+1,x0+R_:x1+R_+1];m=M[nom]/255.;sh=m.shape;b=lambda k:(lambda a:a/a.std())(gaussian_filter(g.standard_normal(sh),k));n1,n2=b(5),b(1.6);nu=(K[7][s]<20)&(K[2][s]<140)      # ni route, ni dalle, ni roche
        pose=lambda k,a:K[k].__setitem__(s,np.where(nu,np.maximum(K[k][s],q8(a)),K[k][s]).astype(K.dtype))
        pose(5,.62*np.clip(m*1.25+.10*n2*(m>.1),0,1));he=.85*np.clip(m*1.2,0,1)*np.clip(.45+.8*n1,0,1);pose(8,he);pose(0,.42*m*np.clip(.15-.6*n1+.25*n2,0,1))
        if nom=='foret':
            d=np.min([_dist(np.array(p),Z) for p in P['sentiers']],0)+.22*n2;t=np.clip((1.35-d)/.6,0,1);r=np.clip((1.7-_dist(np.array(P['ruisseau']),Z)+.25*n2)/.8,0,1);t=np.where(nu,t,0);r=np.where(nu,r,0)
            for k,a in((0,.85*t),(11,.75*r)): pose(k,a)
            h=1-np.maximum(np.clip((1.9-d)/.8,0,1),r)
            for x,y,R in P['clairieres']: xx,yy=np.meshgrid(np.arange(x0,x1+1),np.arange(y1,y0-1,-1));c=np.clip((R*.55-np.hypot(xx-x,yy-y)+1.2*n2)/3,0,1);pose(0,.5*c);h=h*(1-.7*c)
            K[8][s]=np.where(nu,q8(K[8][s]/255.*h),K[8][s]).astype(K.dtype);K[5][s]=np.where(nu,q8(K[5][s]/255.*(1-.8*t)),K[5][s]).astype(K.dtype)
        bilan[nom]=int((m>.5).sum())
    print('sol de la foret : m2 de sous-bois',bilan);return K
if __name__=='__main__':
    K=np.zeros((12,2561,2561),'u1');seme(K,None,None);print({k:(int((K[k]>0).sum()),int(K[k].max())) for k in (0,5,8,11)});np.savez_compressed(D+'/essai/k.npz',**{str(k):K[k][R_-790:R_-384,420+R_:801+R_] for k in (0,5,8,11)})
