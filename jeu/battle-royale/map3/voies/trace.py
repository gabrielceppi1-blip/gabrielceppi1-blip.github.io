"""trace.py : le nouveau reseau, entre les lieux. Cherche chaque route (courbes larges, loin des murs, ponts en travers de la riviere, carrefours francs), puis l'adoucit. -> neuf.json"""
from bases import *
import heapq,time
from numba import njit
from scipy.ndimage import gaussian_filter,binary_opening,binary_closing
from scipy.interpolate import interp1d
t0=time.time();CEL=4.;M=460;X00,Y00=JX-M*CEL/2,JY-M*CEL/2
H=np.load('base.npz')['H'];RV=np.array(C['riviere'])[:,:2]
L_=binary_opening(LIEU,iterations=5);DL=edt(~L_).astype('f4');np.save('lieu.npy',L_)
gx=X00+np.arange(M)*CEL;gy=Y00+np.arange(M)*CEL;GX,GY=np.meshgrid(gx,gy,indexing='ij')        # [i=x][j=y]
Hb=gaussian_filter(H,9);hb=at(Hb,GX,GY).astype('f4');hh=at(H,GX,GY);dl=at(DL,GX,GY).astype('f4')
from scipy.spatial import cKDTree
def dens(p,pas=2.):
    p=np.asarray(p,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];n=max(2,int(d[-1]/pas)+1);s=np.linspace(0,d[-1],n);return np.stack([np.interp(s,d,p[:,c]) for c in(0,1)],1)
rv=dens(RV);tv=np.gradient(rv,axis=0);tv/=np.hypot(*tv.T)[:,None];dr,kr=cKDTree(rv).query(np.stack([GX.ravel(),GY.ravel()],1));dr=dr.reshape(M,M).astype('f4');ar=np.arctan2(tv[:,1],tv[:,0])[kr].reshape(M,M).astype('f4')
mer=(hh<.7)&(dr>17)
# groupes poses a la campagne : a contourner, sauf ceux qui etaient sur une route
old=np.concatenate([np.stack(TS.T(*(np.array(w['P'])*[1,-1]).T),1) for w in W0 if not w['rail']]);ol=np.concatenate([np.full(len(w['P']),w['l']/2) for w in W0 if not w['rail']]);TO=cKDTree(old);obs=np.zeros((M,M),bool);GR=[]
for i,g in enumerate(Q['groupes']):
    g=np.stack(TS.T(*np.array(g).T),1);d,k=TO.query(g);sur=bool((d<ol[k]+.8).any());GR.append(dict(i=i,c=g.mean(0).tolist(),sur=sur,r=float(np.hypot(*(g-g.mean(0)).T).max())))
    if not sur: d=cKDTree(g).query(np.stack([GX.ravel(),GY.ravel()],1))[0].reshape(M,M);obs|=d<8
json.dump(GR,open('groupes.json','w'));print('groupes',len(GR),'dont sur une route',sum(g['sur'] for g in GR))
for l in C['lacs']: obs|=cKDTree(dens(np.array(l['contour']))).query(np.stack([GX.ravel(),GY.ravel()],1))[0].reshape(M,M)<7
DIR=np.array([(2,0),(2,1),(2,2),(1,2),(0,2),(-1,2),(-2,2),(-2,1),(-2,0),(-2,-1),(-2,-2),(-1,-2),(0,-2),(1,-2),(2,-2),(2,-1)]);AN=np.arctan2(DIR[:,1],DIR[:,0]);LO=np.hypot(DIR[:,0],DIR[:,1])
RD=np.full((M,M),1e3,'f4');RA=np.zeros((M,M),'f4');VD=RD.copy();VA=RA.copy()      # routes neuves, rail : distance et cap
@njit
def pose_axe(D,A,p,t,x0,y0,c,r):
    n=int(r/c)+1
    for k in range(len(p)):
        i0=int(round((p[k,0]-x0)/c));j0=int(round((p[k,1]-y0)/c))
        for i in range(max(0,i0-n),min(D.shape[0],i0+n+1)):
            for j in range(max(0,j0-n),min(D.shape[1],j0+n+1)):
                d=((x0+i*c-p[k,0])**2+(y0+j*c-p[k,1])**2)**.5
                if d<D[i,j]: D[i,j]=d;A[i,j]=t[k]
@njit
def ec(a,b): d=abs(a-b)%np.pi;return min(d,np.pi-d)
@njit
def cherche(si,sj,sd,gm,gmode,gd,pas,cel,DIR,AN,LO,hb,dl,dr,ar,mer,obs,RD,RA,VD,VA,cir,ctour,marge,libre_i,libre_j,libre2_i,libre2_j,tmin,rail,hx,hy):
    """gm : cases d'arrivee. gmode 0 : n'importe quel cap ; 1 : cap gd (a 1 pres) ; 2 : sur une route neuve, en travers"""
    M=hb.shape[0];INF=1e9;D=np.full((M,M,16),INF,np.float32);PR=np.full((M,M,16),-1,np.int32);h=[(0.,0)];h.pop()
    for d in range(16):
        e=abs((d-sd+8)%16-8) if sd>=0 else 0
        if e<=(0 if sd>=0 else 0): D[si,sj,d]=0;heapq.heappush(h,(0.,(si*M+sj)*16+d))
    n=0
    while h:
        c,s=heapq.heappop(h);d=s%16;q=s//16;i=q//M;j=q%M;c0=D[i,j,d]
        if c>c0+hx*0+1e9: continue
        g=c0
        if gm[i,j] and (i!=si or j!=sj):
            ok=True
            if gmode==1: ok=abs((d-gd+8)%16-8)<=1
            if gmode==2: ok=ec(AN[d],RA[i,j])>1.0 and RD[i,j]<3.2 and PR[i,j,d]>=0
            if ok: return s,D,PR
        n+=1
        for dt in(0,-1,1):
            e=(d+dt)%16;ni=i+DIR[e,0]*pas;nj=j+DIR[e,1]*pas
            if ni<2 or nj<2 or ni>=M-2 or nj>=M-2: continue
            L=LO[e]*cel*pas;add=0.;m=4*pas;bad=False
            for k in range(1,m+1):
                a=i+DIR[e,0]*pas*k/m;b=j+DIR[e,1]*pas*k/m;ia=int(round(a));ib=int(round(b));l=L/m
                pres_=((a-libre_i)**2+(b-libre_j)**2)**.5*cel<17 or ((a-libre2_i)**2+(b-libre2_j)**2)**.5*cel<17
                if not pres_:
                    if dl[ia,ib]<marge or obs[ia,ib]: bad=True;break
                    if dl[ia,ib]<marge+6: add+=1.2*l
                if mer[ia,ib]: add+=40*l
                if dr[ia,ib]<15: add+=6*l+(25*l if ec(AN[e],ar[ia,ib])<.9 else 0)
                elif dr[ia,ib]<22: add+=1.5*l
                if cir[ia,ib]>0: add+=cir[ia,ib]*l
                if not rail:
                    v=VD[ia,ib];w=ec(AN[e],VA[ia,ib])
                    if v<4.5:
                        if w<.95: bad=True;break
                        add+=42*l
                    elif v<17 and w<.7: add+=5*l
                r=RD[ia,ib];w=ec(AN[e],RA[ia,ib])
                if r<4.5 and not (gmode==2 and gm[ia,ib]):
                    if w<.85: bad=True;break
                    add+=4*l
                elif r<26 and w<.6 and g>tmin: add+=5*l*(1-r/30)
            if bad: continue
            sl=abs(hb[ni,nj]-hb[i,j])/L;add+=L*(14*max(0.,sl-.05)+40*max(0.,sl-.13))+(ctour if dt else 0)
            nc=c0+L+add
            if nc<D[ni,nj,e]-1e-4: D[ni,nj,e]=nc;PR[ni,nj,e]=s;heapq.heappush(h,(nc,(ni*M+nj)*16+e))
    return -1,D,PR
cir=np.clip((np.hypot(GX-JX,GY-JY)-JR-25)/30,0,1).astype('f4')*2.5
ij=lambda x,y:(int(round((x-X00)/CEL)),int(round((y-Y00)/CEL)))
cap=lambda x,y:int(round(math.atan2(y,x)/(math.pi/8)))%16
capv=lambda dx,dy:int(np.argmin(np.abs(np.angle(np.exp(1j*(AN-math.atan2(dy,dx)))))))
def suit(s,PR):
    o=[]
    while s>=0: q=s//16;o.append((X00+(q//M)*CEL,Y00+(q%M)*CEL));s=PR[q//M,q%M,s%16]
    return o[::-1]
def va(dep,d0,mode,but=None,db=None,ctour=3.,marge=5.,pas=1,rail=0,porte2=None,tmin=25.,rayon=12.):
    i,j=ij(*dep);gm=np.zeros((M,M),bool);k2=(-99,-99)
    if mode==2: gm=RD<3.0;cible=(0,0)
    else:
        gm=np.hypot(GX-but[0],GY-but[1])<rayon
        if porte2 is not None: k2=ij(*porte2)
    s,D,PR=cherche(i,j,d0,gm,mode,-1 if db is None else db,pas,CEL,DIR,AN,LO,hb,dl,dr,ar,mer,obs,RD,RA,VD,VA,cir,ctour,marge,i,j,*k2,tmin,rail,0.,0.)
    if s<0: return None,None
    return suit(s,PR),s%16
from scipy.sparse import diags,identity
from scipy.sparse.linalg import splu
def doux(p,L,f0=2,f1=2,dmax=7.):
    """courbes larges : la moins tordue, a dmax metres au plus du chemin trouve ; les bouts gardent leur cap"""
    q=dens(p,2.);n=len(q)
    if n<8: return q
    fx=np.zeros(n,bool);fx[:f0+1]=fx[n-1-f1:]=1;la=1/(L/2)**4;A=(diags([1.,-2.,1.],[0,1,2],shape=(n-2,n)).T@diags([1.,-2.,1.],[0,1,2],shape=(n-2,n))+la*identity(n)).tocsc();r=q.copy()
    for t in range(4):
        fr=np.flatnonzero(~fx);fi=np.flatnonzero(fx);b=la*q[fr]-A[fr][:,fi]@r[fi];z=r.copy();z[fr]=splu(A[fr][:,fr].tocsc()).solve(b);d=np.hypot(*(z-q).T);r=z
        if d.max()<dmax: break
        la*=3;A=(diags([1.,-2.,1.],[0,1,2],shape=(n-2,n)).T@diags([1.,-2.,1.],[0,1,2],shape=(n-2,n))+la*identity(n)).tocsc()
    return r
def rayon(q,k=4):
    q=dens(q,2.);
    if len(q)<3*k: return 99
    a=q[2*k:]-q[k:-k];c=q[k:-k]-q[:-2*k];an=np.abs(np.arctan2(a[:,0]*c[:,1]-a[:,1]*c[:,0],(a*c).sum(1)));return float((np.hypot(*a.T)/np.maximum(an,1e-6)).min())
RES=[]
def ajoute(nom,q,l,genre='route',rail=0,**k):
    d=dens(q,2.);t=np.gradient(d,axis=0);pose_axe(*(VD,VA) if rail else (RD,RA),d,np.arctan2(t[:,1],t[:,0]),X00,Y00,CEL,30.);RES.append(dict(nom=nom,genre=genre,l=l,pts=q.round(2).tolist(),**k));print('%-12s %4.0f m rayon %3.0f'%(nom,np.hypot(*np.diff(d,axis=0).T).sum(),rayon(q)),round(time.time()-t0,1),flush=True)

def dessine(f='reseau.png'):
    from PIL import Image,ImageDraw,ImageFont
    I=Image.open('fond.png').convert('RGB');d=ImageDraw.Draw(I);q=lambda x,y:(x+R_-530,R_-y-360);ft=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',15)
    for r in RES:
        p=[q(*a[:2]) for a in r['pts']];g=r['genre'];d.line(p,fill=(20,20,20) if g=='rail' else (255,255,255) if g=='route' else (240,220,150),width=6 if g=='rail' else int(max(4,r['l'])),joint='curve')
        if g!='rail': d.text(p[len(p)//2],r['nom'],fill=(0,0,255),font=ft)
    I.save(f)
