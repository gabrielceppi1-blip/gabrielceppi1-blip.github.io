"""verifie29.py <pret> : ou l on marche dans VENT-DEBOUT (grille de 25 cm, vraies collisions), places de coffres et points de bots -> coffres_gt.json, bots_gt.json. bash py.sh verifie29.py <pret>"""
"""verifie_bf.py <dossier pret> [pose] : grille des collisions du chantier. « pose » : ajoute seul les abris et les ecrans qui manquent -> donnees/ajouts_bf.json, points de bots et coffres -> donnees/bots_bf.json
a lancer avec le python de Blender (numba), sans verrou"""
import sys,os,json,math,numpy as np
from numba import njit
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/';sys.path.insert(0,D+'donnees')
import lieu_gt as LB,plan_gt29 as PB
from scipy import ndimage as nd
PRET=sys.argv[1].rstrip('/')+'/';POSE='pose' in sys.argv;C=json.load(open(PRET+'m2_carte.json'));G=json.load(open(PRET+'m2_jeu.json'));AV=D+'donnees/avant_gt.npz'
def ouvre_sol():
    H,S=LB.lis_sol(PRET+'m2_sol.bin.gz',C)
    if os.path.exists(AV):
        z=np.load(AV)
        if np.abs(H[LB.I0:LB.I1,LB.J0:LB.J1]-z['H1']).max()<.02: H[LB.I0:LB.I1,LB.J0:LB.J1]=z['H0'];S[:,LB.I0:LB.I1,LB.J0:LB.J1]=z['S0']
    return H,S
E=.25;U0,V0,Z0=-66.,-66.,-10.;NU,NV,NZ=528,528,330
KITS={}
for f in(D+'../../manoir/pret/ml_kit_meubles',D+'../../place_cm/pret/cm_kit',D+'../../gare/pret/gm_kit',D+'../../port/pret/pr_kit',D+'../../vertige/pret/vt_kit',D+'../../beton/pret/bf_kit',D+'../../temoin/pret/tf_kit',D+'../../transport/pret/tv_kit',D+'../../mobilier/pret/mo_kit',D+'../../campagne/pret/ca_kit',*[D+'pret/entrepot_gt_'+n for n in[*PB.BAT,'sol']]):
    if not os.path.exists(f+'.json'): continue
    j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read()
    for n,a in j['assets'].items(): KITS[n]=(a,b)
_M={}
def nuage(n):
    if n not in _M:
        if n not in KITS:
            if n[12:] in PB.BAT:
                b=PB.BAT[n[12:]];P=b['P'];o=[]
                for p,q in zip(P,P[1:]+P[:1]):
                    L=math.dist(p,q)
                    for s in np.arange(0,L,.2):
                        f=s/L;o+=[(p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f,z) for z in np.arange(0,b['Z'][-1],.2) if not(L>4 and abs(s-L*.3)<.8 and z<2.4)]
                _M[n]=np.array(o);return _M[n]
            if n not in PB.HAUTS: _M[n]=np.zeros((0,3)) if n.startswith(('vd_m_','vd_feu','buisson','arbre')) else np.array([(x,y,z) for x in np.arange(-.5,.51,.2) for y in np.arange(-.4,.41,.2) for z in np.arange(0,1.1,.2)]);return _M[n]
            a,b=PB.HAUTS[n];x,y,z=[q.ravel() for q in np.meshgrid(np.arange(-a,a+.01,.2),np.arange(-b,b+.01,.2),np.arange(0,PB.HZ.get(n,2.6),.2))];m=(abs(x)>a-.3)|(abs(y)>b-.3)
            if n in PB.CREUX: m=(abs(y)>b-.4)|(x<-a+.4)&bool(PB.CREUX[n][0])
            _M[n]=np.stack([x,y,z],1)[m];return _M[n]
        a,b=KITS[n];c=a['col'];T=np.frombuffer(b,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float) if c['n'] else np.zeros((0,3,3));O=[np.zeros((0,3),'i2')]
        for t in T:
            l=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));m=int(l/.17)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;O.append(np.round((t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0]))/.08).astype('i2'))
        Q=np.concatenate(O).astype('i4');Q=Q-(m0:=Q.min(0)) if len(Q) else Q;m0=m0 if len(Q) else np.zeros(3,'i4');e=Q.max(0)+1 if len(Q) else np.ones(3,'i4');k=np.unique(Q[:,0].astype('i8')*e[1]*e[2]+Q[:,1]*e[2]+Q[:,2]);_M[n]=((np.stack([k//(e[1]*e[2]),k//e[2]%e[1],k%e[2]],1)+m0)*.08).astype('f4')
    return _M[n]
def met(V,n,u,v,z,a):
    g=math.radians(a);c,s=math.cos(g),math.sin(g);Q=nuage(n);P=np.stack([Q[:,0]*c-Q[:,1]*s+u,Q[:,0]*s+Q[:,1]*c+v,Q[:,2]+z],1);I=np.floor((P-[U0,V0,Z0])/E).astype(int);w=((I>=0)&(I<[NU,NV,NZ])).all(1);V[tuple(I[w].T)]=True
@njit(cache=True)
def inonde(V,cor,si,sj,sk,HMAX):
    NU,NV,NZ=V.shape;vu=np.zeros((NU,NV,NZ),np.bool_);F=np.empty((6000000,3),np.int16);a=0;b=1;F[0]=(si,sj,sk);vu[si,sj,sk]=True
    while a<b:
        i,j,k=F[a];a+=1
        for d in range(4):
            x=i+(1,-1,0,0)[d];y=j+(0,0,1,-1)[d]
            if x<3 or y<3 or x>NU-4 or y>NV-4: continue
            q=min(k+2,NZ-9)
            while q>max(1,k-HMAX):
                if V[x,y,q-1] and not V[x,y,q]:
                    ok=True
                    for h in range(3,8):
                        if cor[x,y,q+h]: ok=False;break
                    if ok and not vu[x,y,q] and b<6000000: vu[x,y,q]=True;F[b]=(x,y,q);b+=1
                    break
                q-=1
    return vu

import random as RD
H,S_=ouvre_sol();ZL=LB.refait(H,S_,G);H=np.load(D+'../../serre/sol_neuf.npz')['H'].astype('f8');V=np.zeros((NU,NV,NZ),bool)
uu=U0+(np.arange(NU)+.5)*E;vv=V0+(np.arange(NV)+.5)*E;UU,VV=np.meshgrid(uu,vv,indexing='ij');X_,Y_=PB.W(UU,VV);gz=nd.map_coordinates(H,[LB.R_-Y_,X_+LB.R_],order=1)-ZL
gk=np.clip(np.floor((gz-Z0)/E).astype(int),1,NZ-2);V|=(np.arange(NZ)[None,None,:]<gk[:,:,None])
sol=lambda u,v:float(gz[int((u-U0)/E),int((v-V0)/E)]);garde=[list(q) for q in LB.I];clo=PB.cloture();inst=[[q[0],q[1],q[2],q[3],q[4]] for q in garde+clo]+[list(q) for q in LB.BATS]
for n,u,v,z,a in inst: met(V,n,u,v,sol(u,v) if z is None else z,a)
c4=np.zeros_like(V);c4|=V
for ax in(0,1):
    for s in(-1,1): c4|=np.roll(V,s,ax)
cor=c4;s0=(0.,0.);i0,j0=int((s0[0]-U0)/E),int((s0[1]-V0)/E);k0=next(k for k in range(int(-Z0/E)-3,NZ-9) if V[i0,j0,k-1] and not V[i0,j0,k]);vu=inonde(V,cor,i0,j0,k0,5);VT=V
W_=np.argwhere(vu);up=W_*E+[U0+E/2,V0+E/2,Z0];NB={'ainee':4,'cadette':4};ESC={};CM={};pt_=np.array([(999.,999.)]);ok_=np.ones(len(W_),bool)
for n,b in PB.BAT.items():
    w=PB.dpoly(up[:,0],up[:,1],PB.contour_b(n))<-.55;q=np.round(up[w][:,2]/E).astype(int);h=np.bincount(q-int(Z0/E),minlength=NZ) if len(q) else np.zeros(NZ,int);Z_=[(k+int(Z0/E))*E for k in range(1,NZ-1) if h[k]>90 and h[k]>=h[k-1] and h[k]>h[k+1]];Z_=[z for z in Z_ if z>-.3];b['Z']=[z-.02-LB.ZB[n] for z in Z_] or [0.];print('  ',n,'niveaux ou l on marche',{round(z,2):round(float(h[int(round(z/E))-int(Z0/E)])*E*E) for z in Z_},'m2')
for n,b in PB.BAT.items():
    g=math.radians(b['a']);R2=RD.Random(len(n)*7);L_=[];par=[]
    for z in b['Z']:
        kz=int(round((LB.ZB[n]+z-Z0)/E));m=vu[:,:,max(0,kz-1):kz+2].any(2);w=np.argwhere(m);p=w*E+[U0+E/2,V0+E/2];x_=(p[:,0]-b['u'])*math.cos(g)+(p[:,1]-b['v'])*math.sin(g);y_=-(p[:,0]-b['u'])*math.sin(g)+(p[:,1]-b['v'])*math.cos(g);ok=PB.dpoly(p[:,0],p[:,1],PB.contour_b(n))<-.55;e_=ESC.get(n)
        if e_: ok&=np.hypot(x_-e_[0],y_-e_[1])>3.2
        i_=np.nonzero(ok)[0];i_=np.array([i for i in i_ if np.hypot(*(pt_-p[i]).T).min()>1.9],int);c_=[]
        for i in i_:
            a_,b__=w[i]
            if cor[a_-1:a_+2,b__-1:b__+2,kz+2:kz+5].any(): continue
            for r in range(4):
                h=g+r*math.pi/2;dx,dy=-math.sin(h),math.cos(h);t=lambda s:VT[int(a_-dx*s/E),int(b__-dy*s/E),kz+2:kz+4].any()
                if (t(.5) or t(.75)) and not any(VT[int(a_+dx*s/E),int(b__+dy*s/E),kz+2:kz+7].any() for s in(.5,.75,1.,1.25)): c_.append((float(x_[i]),float(y_[i]),float(z),r));break
        R2.shuffle(c_);par.append(c_)
    for tour in range(6):
        for c_ in par[::-1]:
            q=next((q for q in c_ if all(math.dist(q[:2],o[:2])>3. or abs(q[2]-o[2])>2 for o in L_)),None)
            if q and len(L_)<14: L_.append(q)
    CM['entrepot_gt_'+n]=[NB.get(n,1)]+[t for q in L_ for t in(round(q[0]*100),round(q[1]*100),round(q[2]*100)+2,q[3])]

from plan_gt import Z as Z__,NA,NC
AT={'parking':(-9.,0.,0.),'entre les tours':(19.,0.,.05),'pied tyro 4':(28.5,11.,.05),'pied tyro 1':(-11.,10.6,.05),'pied tyro 2':(-11.,-10.6,.05)}
for n_,v_,N_ in(('ainee',23.,NA),('cadette',-23.,NC)):
    AT.update({n_+' hall':(20.,v_,.06),n_+' gauche':(21.,v_+5.,.06),n_+' droite':(21.,v_-5.,.06),n_+' etage 1':(27.,v_,Z__(1)),n_+' etage 7':(27.,v_,Z__(7)),n_+' haut':(23.5,v_,Z__(N_-1)),n_+' toit':(23.5,v_,Z__(N_))})
AT.update({'terrasse ainee':(22.5,16.,Z__(NA-1)),'balcon cadette':(16.9,-23.,Z__(NC-1)),'arrivee 1':(19.9,20.,Z__(NA)),'arrivee 2':(20.5,-16.9,Z__(NC)),'cadette jardin':(21.,-17.5,Z__(10)),'estrade':(13.,3.,.77),'fontaine':(6.5,0.,.05),'arrivee 3':(22.5,18.5,Z__(NA)),'depart 3':(23.4,-15.8,Z__(NC)),'arrivee 4':(28.5,-14.9,Z__(NC))})
print('ATTEINT',{n:bool((vu[int((u-U0)/E)-3:int((u-U0)/E)+4,int((v-V0)/E)-3:int((v-V0)/E)+4,int((z-Z0)/E)-1:int((z-Z0)/E)+3]).any()) for n,(u,v,z) in AT.items()})

i_,j_,k_=W_.T;br_=np.zeros(len(W_),bool)       # relais 3 : cases ou l'on tient debout, pour brancher.py
for a in(-1,0,1):
    for b_ in(-1,0,1):
        for h in range(3,8): br_|=cor[i_+a,j_+b_,k_+h]
g2=np.full((NU,NV),-1,'i2');m_=up[:,2]<2.2;g2[i_[m_],j_[m_]]=k_[m_];m_=~br_&(np.hypot(up[:,0]-12,up[:,1])<48);np.savez_compressed(D+'donnees/marche_gt.npz',M=up[m_].astype('f4'),g2=g2,U0=U0,V0=V0,Z0=Z0,E=E)
json.dump(CM,open(D+'donnees/coffres_gt.json','w'));print('coffres possibles',{k[12:]:len(q)//4 for k,q in CM.items()})
CO=[];rng=np.random.default_rng(3);co_=PB.contour_l(G);dd=PB.dedans(co_,up[:,0],up[:,1])&(up[:,1]>P9_V) if False else (PB.dedans(co_,up[:,0],up[:,1])|(np.min([PB.dpoly(up[:,0],up[:,1],PB.contour_b(n)) for n in PB.BAT],0)<0))&(up[:,2]>-5.2);M=W_[dd&(W_[:,0]%3==0)&(W_[:,1]%3==0)&(up[:,2]<70)];rng.shuffle(M);X=[];T={};Mp=M*E+[U0+E/2,V0+E/2,Z0];pr=np.zeros(len(M),bool)
for q in inst:
    if q[0] in PB.ENTRE: a_=math.radians(q[4]);lx,ly,za,zb=PB.ENTRE[q[0]];x_,y_=(Mp[:,0]-q[1])*math.cos(a_)+(Mp[:,1]-q[2])*math.sin(a_),-(Mp[:,0]-q[1])*math.sin(a_)+(Mp[:,1]-q[2])*math.cos(a_);w=(abs(x_)<lx)&(abs(y_)<ly)&(Mp[:,2]>za)&(Mp[:,2]<zb);pr|=w;print('DEDANS',q[0],int(w.sum()),'cellules atteintes')
for n in PB.BAT: pr|=(PB.dpoly(Mp[:,0],Mp[:,1],PB.contour_b(n))<-.4)
M=np.concatenate([M[pr],M[~pr]])
for n_p,p in enumerate(M):
    i,j,k=p;ec_=15 if n_p<pr.sum() else 24
    if cor[i-1:i+2,j-1:j+2,k+3:k+8].any(): continue
    c=(i//24,j//24);
    if any((q[0]-i)**2+(q[1]-j)**2<ec_**2 and abs(q[2]-k)<7 for a in(-1,0,1) for b in(-1,0,1) for q in T.get((c[0]+a,c[1]+b),())): continue
    T.setdefault(c,[]).append((i,j,k));X.append((i,j,k))
X=np.array(X);li=[]
@njit
def lie(vu,a,b,c,x,y,z):
    n=int(max(abs(x-a),abs(y-b)));k=c
    for s in range(1,n+1):
        i=int(round(a+(x-a)*s/n));j=int(round(b+(y-b)*s/n));f=False
        for q in(0,1,-1,2,-2):
            if vu[i,j,k+q]: k+=q;f=True;break
        if not f: return False
    return abs(k-z)<2
for a in range(len(X)):
    for b in np.nonzero((np.abs(X[:,0]-X[a,0])<44)&(np.abs(X[:,1]-X[a,1])<44))[0]:
        if b>a and np.hypot(*(X[a,:2]-X[b,:2]))<44 and lie(vu,*X[a],*X[b]): li.append([int(a),int(b)])
@njit
def proche(vu,a,b,c,lim):
    NU,NV,NZ=vu.shape;F=[(a,b,c,0)];d={(a,b,c):0};i=0
    while i<len(F):
        x,y,z,n=F[i];i+=1
        if n>=lim: continue
        for e in range(4):
            X_=x+(1,-1,0,0)[e];Y_=y+(0,0,1,-1)[e]
            for q in(0,1,-1,2,-2):
                if vu[X_,Y_,z+q]:
                    if (X_,Y_,z+q) not in d: d[(X_,Y_,z+q)]=n+1;F.append((X_,Y_,z+q,n+1))
                    break
    return d
pa=list(range(len(X)))
def tr(i):
    while pa[i]!=i: pa[i]=pa[pa[i]];i=pa[i]
    return i
for a,b in li: pa[tr(a)]=tr(b)
ix={tuple(int(c) for c in p):a for a,p in enumerate(X)}
for a in range(len(X)):       # ce qui reste coupe est relie en suivant l'escalier ou la porte
    if np.bincount([tr(i) for i in range(len(X))])[tr(a)]>len(X)*.5: continue
    d=proche(vu,*(int(c) for c in X[a]),260);c=sorted((n,ix[p]) for p,n in d.items() if p in ix and tr(ix[p])!=tr(a))
    for n,b in c[:6]:
        if tr(b)!=tr(a): li.append([min(a,b),max(a,b)]);pa[tr(a)]=tr(b)
gr=np.bincount([tr(i) for i in range(len(X))]);ok=[gr[tr(i)]>=5 for i in range(len(X))];nv=np.cumsum(ok)-1;li=[[int(nv[a]),int(nv[b])] for a,b in li if ok[a] and ok[b]];X=X[ok]
json.dump(dict(points=[[round(float(p[0]*E+U0+E/2),2),round(float(p[1]*E+V0+E/2),2),round(float(p[2]*E+Z0),2),2] for p in X],liens=li,coffres=CO,cloture=clo,garde=garde),open(D+'donnees/bots_gt.json','w'));pa=list(range(len(X)))
def tr(i):
    while pa[i]!=i: pa[i]=pa[pa[i]];i=pa[i]
    return i
for a,b in li: pa[tr(a)]=tr(b)
gr=np.bincount([tr(i) for i in range(len(X))]);print('PRIORITE dedans',int(sum(1 for p in X if 0)));print('BOTS',len(X),'points',len(li),'liens, plus grand groupe',gr.max(),'isoles',int((gr[gr>0]<4).sum()),'groupes de moins de 4')
json.dump(dict(json.load(open(D+'donnees/bots_gt.json')),coffres=[]),open(D+'donnees/bots_gt.json','w'));Xp=X*E+[U0,V0,Z0]
print('points par batiment',{n:int((PB.dpoly(Xp[:,0],Xp[:,1],PB.contour_b(n))<-.4).sum()) for n in PB.BAT})
