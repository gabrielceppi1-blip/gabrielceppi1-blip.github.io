"""base25.py : THE RECIPE of the base man and woman of the V2.5 (choice no 5). Another choice = change corps_nu() only. -> sortie/base_h.npz, base_f.npz : V (all the points of the MakeHuman mesh, metres, x left, y up, z forward), W (52 bones), J"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,cands,numpy as np
from volume import coupe
def tourde(V,J,a,b,t,r=.15):
    P=V[:mh.NB];o=J[a]+(J[b]-J[a])*t;d=J[b]-J[a];d/=np.linalg.norm(d);F=[f for f in (mh.BF[i] for i in mh.BODY) if np.linalg.norm(P[f[0]]-o)<.28];A,_=coupe(P,F,o,d,r);return 200*np.sqrt(np.pi*A)
def corps_nu(s,force):
    """force 0 = number 3, 1 = number 5"""
    X=cands.bs(s=='h');Y=cands.costaud(X,'male' if s=='h' else 'female');V=X+(Y-X)*force(X) if callable(force) else X+(Y-X)*force
    return mh.echelle(V,1.82 if s=='h' else 1.72)
if __name__=='__main__':
    for s,k in(('h',.36),('f',.80)):
        # the arms at 44 cm (man); neck, shoulders and thighs keep the whole strength of number 5
        def f(X,k=k): bras=mh.W0[:,[mh.OS.index(f'{b}_{c}') for b in('upperarm','lowerarm') for c in 'lr']].sum(1);j=mh.joints(X);t=np.clip((abs(X[:,0])-abs(j['upperarm_l'][0]))/.10,0,1);return (1-(1-k)*np.minimum(bras,t))[:,None]
        V=corps_nu(s,f);J=mh.joints(V);print(s,{n:round(float(tourde(V,J,a,b,t)),1) for n,a,b,t in(('bras','upperarm_l','lowerarm_l',.5),('avantbras','lowerarm_l','hand_l',.25),('cuisse','thigh_l','calf_l',.3),('mollet','calf_l','foot_l',.3))},'epaules',round(200*J['upperarm_l'][0],1),flush=True)
        np.savez(mh.C+f'sortie/base_{s}.npz',V=V,W=mh.W0,os=np.array(mh.OS),J=np.array([J[b] for b in mh.OS]),NB=mh.NB)
