"""murs_bf.py <pret neuf> [n] : cherche les palissades qui coupent les longues vues, sur une trame paralleles aux rues du chantier (0 ou 90 degres du repere local). -> donnees/murs_bf.json. Python de Blender, sans verrou."""
import sys,json,math,time,numpy as np
from numba import njit
A=sys.argv;import verifie_bf as V_
from verifie_bf import *
H,S=ouvre_sol();ZL=LB.refait(H,S,G);V_.ZL=ZL;V_.H=H;co=LB.contour(G);t0=time.time()
soL=lambda u,v:nd.map_coordinates(H,[[LB.R_-PB.W(u,v)[1]],[PB.W(u,v)[0]+LB.R_]],order=1)[0]-ZL
dr1=lambda u,v:float(LB.droutes(G,*PB.W(np.array(float(u)),np.array(float(v)))));dans=lambda u,v:bool(LB.dedans(co,np.array(float(u)),np.array(float(v))))
main=[q for q in LB.I if q[3] is not None or dans(q[1],q[2]) and dr1(q[1],q[2])>5.2];print('ecartes',[(q[0],q[1],q[2]) for q in LB.I if q not in main])
fix=[q[:3]+[LB.base(q[0],q[1],q[2],q[4],soL) if q[3] is None else q[3]]+q[4:] for q in main]
u,v,x,y,h,gz,V=etat(fix,H,G);D_=LB.dedans(co,u,v);dr=LB.droutes(G,x,y);zz=np.arange(NZ)[None,None];VT=V|(zz<gz[...,None]);SO=np.arange(NU)[:,None],np.arange(NV)[None];BATm=~np.array(nd.map_coordinates(LB.empreinte().astype(float),[LB.R_-y-LB.I0,x+LB.R_-LB.J0],order=1)>1.2);jou=D_&~BATm
print('pret %.0f s'%(time.time()-t0),flush=True)
@njit(cache=True)
def trait(LI,viv,ci,cj,ca,sa,hw,gz,E,haut,net):
    n=0
    for q in range(len(LI)):
        if not viv[q]: continue
        k=LI[q,2]*sa-LI[q,3]*ca
        if abs(k)<.10: continue
        dx,dy=ci-LI[q,0],cj-LI[q,1];t=(dx*sa-dy*ca)/k;w=(dx*LI[q,3]-dy*LI[q,2])/k
        if t<5 or t>LI[q,4]-5 or abs(w)>hw: continue
        a,b=int(LI[q,0]+t*LI[q,2]),int(LI[q,1]+t*LI[q,3]);z=(gz[int(LI[q,0]),int(LI[q,1])]+6.2)*(1-t/LI[q,4])+LI[q,5]*t/LI[q,4]
        if z<gz[a,b]+haut:
            n+=1
            if net: viv[q]=False
    return n
libre0=~(V[SO[0],SO[1],gz+3]|V[SO[0],SO[1],gz+4]|V[SO[0],SO[1],gz+6]);murs=[];W0=4.06
f4=h
def places(occ):
    """every run of 3 to 5 panels on the grid (one line each 2.5 m), whose ground is free and slopes by less than 0.9 m for one panel"""
    P=[];ed=nd.distance_transform_edt(~occ)*E;route=(dr<6.4)|~D_
    for o in(0,1):
        for n in(5,4,3,2):
            L=n*W0/E
            for i in range(8,NU-8,10):
                for j in range(8,NV-8,10):
                    if not jou[i,j]: continue
                    k=np.arange(-L/2,L/2+.1,4);a=(i+(k if o==0 else 0*k)).astype(int);b=(j+(0*k if o==0 else k)).astype(int)
                    if a[0]<1 or b[0]<1 or a[-1]>=NU-1 or b[-1]>=NV-1: continue
                    if route[a,b].any() or BATm[a,b].any() or (ed[a,b]<.9).any(): continue
                    g=h[a,b]
                    if np.abs(g[4:]-g[:-4]).max()>1.25: continue
                    m0,m1=ed[a[0],b[0]],ed[a[-1],b[-1]]
                    if .9<m0<2.4 or .9<m1<2.4:       # un trou trop etroit pour passer : non
                        if min(m0,m1)<1.6: continue
                    P.append((i,j,o,L/2,n))
    return P
PTS=np.argwhere(jou[::10,::10])*10;PTS=PTS[dr[PTS[:,0],PTS[:,1]]>5.]
def mesure(VT,d=48,s=0): return lignes(VT,gz,D_,PTS,d,E,45.,s)
def dit(LI,t): print(t,'%.0f s'%(time.time()-t0),'lignes %.2f %%'%(100*len(LI)/len(PTS)/48),'places qui voient a plus de 45 m : %.3f'%(len(np.unique(LI[:,0]*1000+LI[:,1]))/len(PTS)),'murs',len(murs),flush=True)
occ=~libre0;MAX=int(A[2]) if len(A)>2 else 60;VV=VT.copy()
for passe in range(5):
    LI=mesure(VV,48,passe);dit(LI,'passe %d'%passe);viv=np.ones(len(LI),bool);id_=LI[:,0]*1000+LI[:,1]
    P=places(occ);fait=0
    for tour in range(14 if passe<4 else 10):
        if len(murs)>=MAX: break
        # poids : une place presque a l'abri compte plus
        best=(0,None);R=np.random.default_rng(passe*50+tour);sub=np.nonzero(viv)[0]
        if len(sub)<60: break
        cn=dict(zip(*np.unique(id_[sub],return_counts=True)));pick=sub if len(sub)<9000 else R.choice(sub,9000,False);Lp=LI[pick];vv=np.ones(len(Lp),bool)
        for p in P:
            c=trait(Lp,vv,p[0],p[1],1. if p[2]==0 else 0.,0. if p[2]==0 else 1.,p[3],gz,E,11.4,False)/(p[4]+1.5)
            if c>best[0]: best=(c,p)
        if best[1] is None: break
        i,j,o,l,n=best[1];trait(LI,viv,i,j,1. if o==0 else 0.,0. if o==0 else 1.,l,gz,E,11.4,True);murs.append((float(u[i,j]),float(v[i,j]),o*90,n));q=slice(int(i-l),int(i+l)+1) if o==0 else slice(i-1,i+2);r=slice(j-1,j+2) if o==0 else slice(int(j-l),int(j+l)+1);occ[q,r]=True
        ii,jj=np.mgrid[q,r]
        for a,b in zip(ii.ravel(),jj.ravel()): VV[a,b,:gz[a,b]+12]=True
        lo=o==0
        P=[p for p in P if not (abs(p[0]-i)<(l if lo else 0)+(p[3] if p[2]==0 else 0)+10 and abs(p[1]-j)<(0 if lo else l)+(p[3] if p[2]==1 else 0)+10)]
        # on se touche en angle : permis seulement bout a bout, laisse a la passe suivante
    json.dump(murs,open(D+'donnees/murs_bf.json','w'))
LI=mesure(VV,72,9);print('FIN : places %.3f'%(len(np.unique(LI[:,0]*1000+LI[:,1]))/len(PTS)));w=np.unique(LI[:,:2].astype(int),axis=0);uu,vv=u[w[:,0],w[:,1]],v[w[:,0],w[:,1]];Hh,_,_=np.histogram2d(uu,vv,[np.arange(-120,130,20),np.arange(-100,110,20)]);T,_,_=np.histogram2d(u[PTS[:,0],PTS[:,1]],v[PTS[:,0],PTS[:,1]],[np.arange(-120,130,20),np.arange(-100,110,20)]);print('part des places a decouvert, colonnes u de -120 a 120, lignes v de haut en bas');print((100*Hh/np.maximum(T,1)).T[::-1].astype(int))
