"""The new ground of Montambre: holes of the mountains filled, banks one can walk down and up again, everywhere the water meets a gentle shore. Writes sol_neuf.npy (heights) and what changed."""
from lire import *
from boites import BX
from scipy import ndimage as nd
import math,sys,time
T0=time.time()
def top(s): print('%5.1f s %s'%(time.time()-T0,s),flush=True)
C=np.load('/tmp/claude-0/s/676820219990/scratchpad/v17/carte2/fab/champs.npz'); H=H0(); rnd=np.random.default_rng(11); I=PL['inst']
S=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
Zg,Xg=np.mgrid[-448:449,-448:449].astype(float)
def nuage(k,o=4,seed=1):
    g=np.random.default_rng(seed); a=0; w=0
    for i in range(o): n=min(k<<i,N); a=a+np.asarray(Image.fromarray(g.random((n,n),np.float32)).resize((N,N),Image.BICUBIC))/(1<<i); w+=1/(1<<i)
    return a/w
n1,n2,n3=nuage(40,3,5)-.5,nuage(90,3,6)-.5,nuage(18,3,7)-.5
# ---------- What must not move: houses, roads, rails, walls, masts, quays ----------
SUIT=('sapin','arbre','buisson','rocher','bois_mort','bois_arbre','stere','grumes','souche','caisse','caisse_b','caisse_armee','fut','pneu','groupe','jerrican','sac','carton','bidons','futs_peints','touret','tas_','parpaings','sacs_','palettes','cone','botte','table_pique','banc_','barque','barriere','armoire','poubelle','bac_','velo','tricycle','herissons','gabions','sacs_sable','terre_','tombe','muret_ruine','tonneaux','borne_feu')
SEC=('chalutier','bateau_peche','cargo','navire','balise','jetee','voie','quai')
top('champs lus')
fixe=np.zeros((N,N),bool)
def rect(x,y,d,mn,mx,m):
    a=math.radians(d); c,s=math.cos(a),math.sin(a); r=int(math.hypot(max(-mn[0],mx[0]),max(-mn[1],mx[1]))+m+2); i,j=int(round(-y))+448,int(round(x))+448; a0,a1,b0,b1=max(0,i-r),min(N,i+r+1),max(0,j-r),min(N,j+r+1)
    if a0>=a1 or b0>=b1: return
    u=Xg[a0:a1,b0:b1]-x; v=-Zg[a0:a1,b0:b1]-y; p=u*c+v*s; q=-u*s+v*c; fixe[a0:a1,b0:b1]|=(p>mn[0]-m)&(p<mx[0]+m)&(q>mn[1]-m)&(q<mx[1]+m)
for k,L in I.items():
    if k.startswith(SUIT) or k.startswith(SEC): continue
    b=BX.get(k,([-1.3,-1.3,0],[1.3,1.3,2])); m=1.6 if max(b[1][0]-b[0][0],b[1][1]-b[0][1])>5 else .7
    if k in('viaduc','digue'): continue
    if k=='conteneur_a' or k.startswith('conteneur'): b=([-3,-1.3,0],[3,1.3,2.6])
    for q in L: rect(q[0],q[1],q[3],[v*q[4] for v in b[0]],[v*q[4] for v in b[1]],m)
for f in PL['fils']:
    for p in f[:2]: rect(p[0],p[1],0,[-1,-1],[1,1],.6)
for g in PL['grues']:
    if isinstance(g,dict): rect(g['sol'][0],g['sol'][1],0,[-2,-2],[2,2],1)
    else: rect(g[0],g[1],0,[-5,-5],[5,5],1)
for h in PL['helis']: rect(h[0],h[1],0,[-6,-6],[6,6],1)
for h in PL['shops']: rect(h[0],h[1],0,[-3,-3],[3,3],1)
for v in PL['vehicules']: rect(v[1],v[2],0,[-2.5,-2.5],[2.5,2.5],.5)
for v in PL['quads']: rect(v[0],v[1],0,[-1,-1],[1,1],.5)
# roads and rails: the ones that lie on the ground, not the bridges
sol=np.zeros((N,N),bool); pont=np.zeros((N,N),bool)
def trace(P,f,w):
    for i in range(len(P)-1):
        a,b=P[i],P[i+1]; n=max(2,int(math.hypot(b[0]-a[0],b[1]-a[1])*2)); br=bool(f and (f[i] or f[min(i+1,len(f)-1)]))
        for t in np.linspace(0,1,n):
            x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; I_,J_=int(round(-y))+448,int(round(x))+448
            if 0<=I_<N and 0<=J_<N: (pont if br else sol)[I_,J_]=1
for r,f in zip(PL['routes'],PL['ponts']): trace(r,f,0)
V=PL['rail']['voie']; hv=[H[min(896,max(0,int(round(-p[1]))+448)),min(896,max(0,int(round(p[0]))+448))] for p in V]; trace(V,[p[2]-h>.8 or abs(p[0])>352 for p,h in zip(V,hv)],0)
rz=C['roadz']; dv_=nd.distance_transform_edt(~sol); fixe|=(dv_<4.3)&(np.abs(H-rz)<1.3); fixe|=dv_<1.6
digue=np.zeros((N,N),bool); sv=fixe; fixe=digue; [rect(q[0],q[1],q[3],BX['digue'][0],BX['digue'][1],1.) for q in I['digue']]; fixe=sv; fixe|=digue; ddig=nd.distance_transform_edt(~digue)
# the heads of the bridges
dq=nd.distance_transform_edt(~pont)<4.5
top('fixe')
# ---------- 1. The two pits behind the tunnels ----------
def comble(H,x0,x1,z0,z1,bruit):
    """the pit becomes a slope that joins the mountains around: a thin plate held by its rim, then ravines like the others"""
    j0,j1,i0,i1=x0+448,x1+448,z0+448,z1+448; P=H[i0:i1+1,j0:j1+1]; m=masque_trou[i0:i1+1,j0:j1+1]; U=P.copy(); U[m]=np.nan
    from scipy.interpolate import RBFInterpolator
    bord=nd.binary_dilation(m,iterations=2)&~m; k=max(1,bord.sum()//260); a=np.argwhere(bord)[::k]; b=np.argwhere(m); f=RBFInterpolator(a.astype(float),P[bord][::k],kernel='linear',smoothing=1); v=f(b.astype(float)); U[m]=v; d=nd.distance_transform_edt(m); U=np.where(m,nd.gaussian_filter(np.where(np.isnan(U),0,U),2.2)*S(d,0,4)+U*(1-S(d,0,4)),U); U=U+bruit[i0:i1+1,j0:j1+1]*S(d,0,12); G=H.copy(); G[i0:i1+1,j0:j1+1]=U
    return G
masque_trou=np.zeros((N,N),bool)
crete=nuage(26,4,31); ravines=(1-2*np.abs(crete-.5)*2.2); ravines-=ravines.mean(); relief_=ravines*7+n1*3.2+n2*1.8
# east: the shaft lies behind the hill of the tunnel (x > 372); west the same in the mirror
masque_trou|=(Xg>374)&(Xg<447)&(Zg>31)&(Zg<95)
masque_trou|=(Xg<-386)&(Xg>-447)&(Zg>94)&(Zg<160)
masque_trou&=~fixe
G=comble(H,352,448,8,118,relief_); G=comble(G,-448,-356,72,182,relief_)
top('puits')
# ---------- 2. The banks ----------
W0=H<0; quai=np.zeros((N,N),bool)
def zone(k,m):
    for q in I.get(k,[]):
        b=BX[k]; r=np.zeros((N,N),bool); global fixe; sv=fixe; fixe=r; rect(q[0],q[1],q[3],b[0],b[1],m); quai[r]=1; fixe=sv
for k in('quai','cargo','navire'): zone(k,3.5)
zone('digue',1)
dl=np.where(W0,0,nd.distance_transform_edt(~W0)-.5); dw=np.where(W0,nd.distance_transform_edt(W0)-.5,0); d=nd.gaussian_filter(dl-dw,1.0)      # metres inland (+), out (-)
raide=np.clip(1.0+.34*n3*2+.25*n1,.80,1.16)                        # how steep a natural slope of earth and stones may be
def cone(F,h,s,n=60):
    """the highest slopes that hang under the fixed places: h - s x distance"""
    E=np.where(F,h,-99.).astype(np.float32); s=s.astype(np.float32); K=[(0,1,1),(1,0,1),(1,1,2**.5),(1,-1,2**.5),(1,2,5**.5),(2,1,5**.5),(1,-2,5**.5),(2,-1,5**.5)]
    for _ in range(n):
        A=E.copy()
        for a,b,l in K:
            for g in(1,-1):
                i,j=a*g,b*g; to=(slice(max(0,i),N+min(0,i)),slice(max(0,j),N+min(0,j))); fr=(slice(max(0,-i),N+min(0,-i)),slice(max(0,-j),N+min(0,-j))); np.maximum(A[to],E[fr]-s[to]*np.float32(l),out=A[to])
        if (A-E).max()<.02: break
        E=A
    return E
plage=np.clip(4.2+9*n3+5*n1,2.4,8.5)                              # how wide the beach is, here narrow, there wide
gorge=S(np.min([np.hypot(Xg-x,-Zg-y) for x,y in((-222,220),(-205,198),(-185,176),(-168,160),(-150,140))],0),62,40); plage=plage*(1-.45*gorge)
def plafond(d):
    a=np.clip(d,0,None); t=np.clip(a-plage,0,None); r=6.; return .03+.17*np.minimum(a,plage)+np.where(t<r,.17*t+(raide-.17)*t*t/(2*r),.17*r+(raide-.17)*r/2+raide*(t-r))
P=plafond(d); fx=fixe&~W0&(H>.15)
E=cone(fx&(d<70),H,np.clip(1.09+.16*n1,1.0,1.16)); A=np.maximum(P,E); loin=S(d,58,44)                                                 # beyond 58 m nothing changes
lac_=(Xg>-122)&(Xg<100)&(Zg>-142)&(Zg<14); av=nd.gaussian_filter(np.where(lac_|(Zg>306),6.8,2.6),3.); top('cones'); B=np.where(d>-.6,np.minimum(G,A),G); B=np.where(d>-.6,G+(B-G)*loin,G)
# the foot of what cannot move: a slope of stones into the water instead of a wall
B=np.where(quai|digue,B,np.maximum(B,np.where((d<16)&(d>-av),np.minimum(E,np.where(d<0,1.05*(d+av)-.35,99)),-99)))
# under the water: one walks in, one walks out
fond=-(.03+.26*np.clip(-d,0,None)+.05*np.clip(-d-2.5,0,None)**1.7); B=np.where((d<.6)&~quai,np.maximum(B,np.where(-d<7.5,np.minimum(fond,.02),-99)),B)
B=G+(B-G)*S(ddig,.5,11); q=(np.abs(B-G)>.03)&~fixe; w=nd.gaussian_filter(q.astype(float),1.2); L=nd.gaussian_filter(B,1.15); rav=1-2.6*np.abs(nuage(74,2,91)-.5); rav-=rav.mean(); L=L+(n2*.34+n1*.5)*S(B,.9,3.5)+rav*.85*S(B,1.4,4.5)*S(d,2.5,7); B=np.where(quai,B,np.where(fixe,G,B*(1-w)+L*w))
# the line of the water stays where it was drawn, but the dry ground never stands lower than it
B=np.where((d>.8)&~W0,np.maximum(B,.02+.05*np.clip(d,0,3)),B)
from trous import analyse
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): Fl,Dp=analyse(B,0)
lab,k=nd.label(Dp>.25,np.ones((3,3))); sz=nd.sum_labels(np.ones_like(B),lab,np.arange(k+1)); mx=nd.maximum(Dp,lab,np.arange(k+1)); has=nd.maximum((fixe&(Dp>.25)).astype(int),lab,np.arange(k+1)); hz=nd.minimum(B,lab,np.arange(k+1)); bon=(mx>.8)&(sz<3000)&(has<1)&(hz>17); bon[0]=False; m_=bon[lab]; print('creux de montagne remplis',bon.sum(),int(sz[bon].sum()),'m2'); f_=nd.gaussian_filter(np.where(m_,Dp*.82,0),2.0); B=np.where(fixe,B,B+f_)
neuf=np.clip(B,-16,143.9)
np.save('sol_neuf.npy',neuf); np.savez('masques.npz',fixe=fixe,quai=quai,trou=masque_trou,d=d,gorge=gorge,plage=plage)
D=neuf-H; print('change: %d m2, plus bas de %.1f, plus haut de %.1f'%((abs(D)>.05).sum(),D.min(),D.max())); print('fixe bouge:',(abs(D)[fixe]>.05).sum(),'max',abs(D)[fixe].max())
def ombrage(H):
    gy,gx=np.gradient(H); L=np.array([-.6,.7,-.4]); n=np.stack([-gx,np.ones_like(gx),-gy],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); L/=np.linalg.norm(L); s=np.clip(n@L,0,1); c=np.stack([np.interp(H,[0,5,30,70,144],a) for a in([90,110,130,150,250],[130,130,110,140,250],[70,80,80,130,255])],-1)*(.3+.9*s[...,None]); w=H<0; k=np.clip(-H/10,0,1)[...,None]; return np.where(w[...,None],np.array([90,170,200])*(1-k)+np.array([10,40,110])*k,c)
a=ombrage(neuf); a[fixe]=a[fixe]*.75+np.array([60,0,0]); Image.fromarray(np.clip(np.concatenate([ombrage(H),a],1),0,255).astype(np.uint8)).save('../vues/avant_neuf.png')
