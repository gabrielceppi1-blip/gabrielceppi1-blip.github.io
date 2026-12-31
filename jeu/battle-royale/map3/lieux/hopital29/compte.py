"""compte.py : passe a blanc des batiments (rien n'est ecrit dans pret) ; note chaque meuble avec sa piece et les triangles de collision -> meubles_tous.pkl, lu par choisit.py"""
import sys,pickle,numpy as np
import bat_sf as BS,lib_sf as LS
LS.GARDE=None;CTX=[];R_=[];PI=[]
v0=LS.vrai;s0=LS.salle;t0=LS.tab
def vrai(B,n,x,y,z,a,k=(1.,1.,1.),h=None,bl=True):
    i=len(LS.MEUB);v=v0(B,n,x,y,z,a,k,h,bl)
    if len(LS.MEUB)>i: R_.append((LS.MEUB[-1],CTX[0] if CTX else None,'tab' in CTX))
    return v
def salle(B,p,cx,cy,w,d,a,z,*q,**k): PI.append((p,cx,cy,w,d,a,z));CTX.insert(0,len(PI)-1);s0(B,p,cx,cy,w,d,a,z,*q,**k);CTX.pop(0)
def tab(B,*q,**k): CTX.append('tab');t0(B,*q,**k);CTX.pop()
for m in(LS,BS): m.vrai=vrai;m.salle=salle;m.tab=tab
S={}
for n in BS.F_:
    LS.prend_garde('entrepot_sf_'+n);LS.GARDE=None;LS.MEUB.clear();R_.clear();PI.clear();BS.LARG.clear();B=LS.Kit(3,False,False);BS.F_[n](B);S[n]=dict(m=list(R_),p=list(PI),col=np.array(B.col,'f4') if B.col else np.zeros((0,3,3),'f4'));print(n,len(R_),'pieces',len(PI),'col',len(B.col),'tab',sum(r[2] for r in R_))
pickle.dump(S,open(LS.D+'donnees/meubles_tous.pkl','wb'));print('total',sum(len(s['m']) for s in S.values()))
