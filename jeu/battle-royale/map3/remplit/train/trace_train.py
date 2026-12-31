"""trace_train.py [variante] : cherche la ligne depuis la gare centrale (GARE-MINUIT, voie gardee) vers les deux terminus, virages de RM metres au moins par construction. -> ligne_<variante>.npy (x, y au pas de 1 m, du bas a droite vers le haut)"""
import sys,math,heapq,time,numpy as np
from numba import njit
from scipy.ndimage import gaussian_filter,gaussian_filter1d
z=np.load('base_train.npz');V=z['V'];RM=128.;NA=72;DA=2*math.pi/NA;PAS=RM*DA;CE=8.;X0,Y0,NX,NY=-420.,-620.,178,168
H=z['H'].astype('f4');HS=gaussian_filter(H,22).astype('f4')          # cible de hauteur : le relief lisse sur 44 m
gx=np.arange(1281)*2-1280.;GX,GY=np.meshgrid(gx,gx,indexing='ij');jr=np.hypot(GX-165,GY-70);dB,dG,dV,dVP,dL,dR=(z[k] for k in('dB','dG','dV','dVP','dL','dR'));gare=np.hypot(GX-440,GY-60)<190
import json;from scipy.spatial import cKDTree
W=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret/m2_reseau.json'))['W'];_r=[np.array(w['P'])*[1,-1] for w in W if not w.get('rail')];_t=np.concatenate([np.arctan2(*np.gradient(p,axis=0).T[::-1]) for p in _r]);AR=_t[cKDTree(np.concatenate(_r)).query(np.stack([GX.ravel(),GY.ravel()],1))[1]].reshape(H.shape).astype('f4');DR=np.where(gare,99,dR).astype('f4')   # cap de la route la plus proche : on la croise en travers
K=np.zeros_like(H);K+=np.where(dG<4,14,0)+np.where(dB<12,3,0)+np.where(z['eau'],9,0)+np.where(jr>780,4,0)
K+=np.where((dV<4)&~gare,5,0)+np.where((dV<-14)&~gare,14,0)+np.where(dVP<3,5,0)
K[(dB<5)|(dL<6)|(jr>812)|((dV<-45)&~gare)]=1e6
@njit
def etage(HP,SX,SY,SZ,SA,SC,gxy,cap,K,H,HS,AR,DR):
    n=NX*NY*NA;D=np.full(n,1e9,np.float32);P=np.zeros((n,3),np.float32);PR=np.full(n,-1,np.int32);h=[(0.,0)];h.pop()
    for k in range(len(SX)):
        i=int((SX[k]-X0)/CE);j=int((SY[k]-Y0)/CE);s=(i*NY+j)*NA+SA[k]
        if SC[k]<D[s]: D[s]=SC[k];P[s,0]=SX[k];P[s,1]=SY[k];P[s,2]=SZ[k];PR[s]=-2-k;heapq.heappush(h,(SC[k]*1.,s))
    out=[0];out.pop();fini=1e9
    while h:
        c,s=heapq.heappop(h)
        if c>D[s]+1e-3: continue
        if c>fini: break
        a=s%NA;x,y,zz=P[s]
        if (x-gxy[0])**2+(y-gxy[1])**2<gxy[2]**2 and (cap<0 or abs((a-cap+NA//2)%NA-NA//2)<=1):
            out.append(s)
            if fini>1e8: fini=c+400
        for dt in(-1,0,1):
            nx,ny,nz=float(x),float(y),float(zz);add=PAS+1.2*abs(dt);bad=False
            for m in range(4):
                an=(a+dt*(m+.5)/4)*DA;nx+=math.cos(an)*PAS/4;ny+=math.sin(an)*PAS/4;I=int(round((nx+1280)/2));J=int(round((ny+1280)/2))
                if nx<X0+9 or ny<Y0+9 or nx>X0+NX*CE-9 or ny>Y0+NY*CE-9 or K[I,J]>1e5: bad=True;break
                w=abs(math.sin(an-AR[I,J]));r=DR[I,J];add+=(3.+22.*max(0.,.92-w) if r<5 else 7.*max(0.,.8-w) if r<11 else 0.)*PAS/4;q=HS[I,J]-nz;nz+=min(max(q,-.027*PAS/4),.027*PAS/4);e=H[I,J]-nz
                add+=(K[I,J]+(min(.22*max(0.,e-1.2)**2,9.) if e>0 else min(.3*max(0.,-e-1.)**2,12.)))*PAS/4
            if bad: continue
            b=(a+dt)%NA;t=(int((nx-X0)/CE)*NY+int((ny-Y0)/CE))*NA+b
            if t!=s and c+add<D[t]-1e-3: D[t]=c+add;P[t,0]=nx;P[t,1]=ny;P[t,2]=nz;PR[t]=s;heapq.heappush(h,(c+add,t))
    return np.array(out),D,P,PR
def cherche(p,cap,zz,portes):
    S=[np.array([v],t) for v,t in((p[0],'f4'),(p[1],'f4'),(zz,'f4'),(int(round(cap/DA))%NA,'i8'),(0,'f4'))];E=[]
    for g in portes:
        o,D,P,PR=etage(0,*S,np.array(g[:3],float),int(round(math.radians(g[3])/DA))%NA if len(g)>3 else -1,K,H,HS,AR,DR)
        if not len(o): print('  BLOQUE avant',g);return None,1e9
        E.append((o,P,PR));S=[P[o,0],P[o,1],P[o,2],o%NA,D[o]]
    k=int(np.argmin(S[4]));cout=float(S[4][k]);T=[]
    for o,P,PR in E[::-1]:
        s=o[k]
        while s>=0: T.append(P[s,:2].copy());s=PR[s]
        k=-2-s;T.pop()
    T.append(np.array(p,'f4'));return np.array(T[::-1],float),cout
def metre(p,pas=1.):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];s=np.linspace(0,d[-1],int(d[-1]/pas)+1);return np.stack([np.interp(s,d,p[:,c]) for c in(0,1)],1)
OUEST=[(-200,65,40),(-185,-250,60),(-20,-345,60)];RIV=[(10,-40,45),(0,-330,60)]
SUD=[(150,-490,45),(505,-460,30),(715,-378,25)]
COURT=[(655,130,50),(520,400,40),(320,455,35),(70,612,25)];EST=[(865,-100,45),(930,130,60),(520,400,40),(320,455,35),(70,612,25)]
VAR=dict(ouest=(OUEST+SUD,COURT),riviere=(RIV+SUD,COURT),ouest_est=(None,EST))
if __name__=='__main__':
    from mesure import rayon
    ia,ib=215,25;ca=math.atan2(*(V[ia+6]-V[ia-6])[1::-1]);cb=math.atan2(*(V[ib-6]-V[ib+6])[1::-1]);t=time.time()
    for n in(sys.argv[1:] or VAR):
        for q,(p,c,g) in enumerate(((V[ia],ca,VAR[n][0]),(V[ib],cb,VAR[n][1]))):
            if g is None: continue
            T,co=cherche(p[:2],c,p[2],g);print(n,'AB'[q],'cout',round(co),'' if T is None else 'long %d'%(len(T)*PAS),round(time.time()-t),'s')
            if T is not None: np.save(f'm_{n}_{"AB"[q]}.npy',T)
