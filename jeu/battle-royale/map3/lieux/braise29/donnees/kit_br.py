"""Le kit neuf de BRAISE-NOIRE : outils (plateaux a garde-corps automatique, viroles, spirales, tuyaux geants) et petits objets.  py.sh kit_br.py [vite] -> pret/br_kit"""
import sys
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/braise29/';sys.path.insert(0,D+'donnees')
import kit31,kit_bf
from kit_bf import *
from kit_bf import _b
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/braise29/'
YL,CI,RG,BW,CH,EA,SB='ind_br_jaune','ind_br_ciel','ind_br_rouge','ind_br_blanc','ind_br_charbon','ind_br_eau','ind_signes_br'
for m,c in((YL,'jaune'),(CI,'ciel'),(RG,'rouge'),(BW,'blanc')): MATB[m]=dict(couleur='br_%s_col.webp'%c,relief='tf_peint_nor.webp',rugosite_metal='tf_peint_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[m]=4.6;FIL[m]='v'
MATB[CH]=dict(couleur='br_charbon_col.webp',relief='br_charbon_nor.webp',rugosite_metal='br_charbon_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[CH]=2.2
NT='ind_br_tole';MATB[NT]=dict(couleur='br_tole_col.webp',relief='tf_tole_nor.webp',rugosite_metal='tf_tole_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[NT]=4.;FIL[NT]='v';MT=NT;NEUVES['ind_ondulee']=NT
MATB[EA]=dict(couleur='br_eau_col.webp',rugosite=.12,metal=0.,verre=False);COTE[EA]=5.
MATB[SB]=dict(couleur='br_signes_col.webp',rugosite=.9,metal=0.,verre=False);COTE[SB]=1.
kit31.SG=SB;kit_bf.SG=SB;SG=SB;base.SANS=tuple(base.SANS)+(SB,EA)
BT,OT,VT,CT=PT['bleu'],PT['orange'],PT['vert'],PT['creme']
rad=math.radians;pol=lambda r_,n=24,d=0.:[(r_*math.cos(2*math.pi*i/n+d),r_*math.sin(2*math.pi*i/n+d)) for i in range(n)]
def tg(r_,a,z): c,s=math.cos(rad(a)),math.sin(rad(a));return R((r_*c,r_*s,z),(-s,c,0),(0,0,1))       # repere tangent a un cylindre, dehors
def deux(B,Q): B.bute(Q);B.bute(Q[::-1])
def cercle(B,r_,z,e=.03,t=GRIS,m=PE,a0=0.,a1=360.,x=0.,y=0.):
    if B.loin: return
    n=max(3,int((a1-a0)/(9 if B.pres else 24)));B.tube([(x+r_*math.cos(rad(a0+(a1-a0)*i/n)),y+r_*math.sin(rad(a0+(a1-a0)*i/n)),z) for i in range(n+1)],e,m,5,t)
def plate(B,z,Rs,T=(),ouv=(),m=LM,t=JAUNE,ts=SOMBRE):
    """a deck made of rectangles (x0,x1,y0,y1) less holes T; the rail follows its outline, except inside ouv"""
    A=[*Rs,*T,*ouv];X=sorted({round(q,3) for a in A for q in a[:2]});Y=sorted({round(q,3) for a in A for q in a[2:]});dans=lambda x,y,L_:any(a[0]<x<a[1] and a[2]<y<a[3] for a in L_);C={(i,j) for i in range(len(X)-1) for j in range(len(Y)-1) if dans((X[i]+X[i+1])/2,(Y[j]+Y[j+1])/2,Rs) and not dans((X[i]+X[i+1])/2,(Y[j]+Y[j+1])/2,T)}
    vu=set()
    for i,j in sorted(C,key=lambda c:(c[1],c[0])):       # grands rectangles
        if (i,j) in vu: continue
        a=i
        while (a+1,j) in C and (a+1,j) not in vu: a+=1
        b_=j
        while all((k,b_+1) in C and (k,b_+1) not in vu for k in range(i,a+1)): b_+=1
        vu|={(k,l) for k in range(i,a+1) for l in range(j,b_+1)};B.tablier(X[i],Y[j],X[a+1],Y[b_+1],z,m,.14,ts)
    S_={}
    for i,j in C:
        for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
            if (i+di,j+dj) in C: continue
            if di: x=X[i+(di>0)];y=(Y[j]+Y[j+1])/2;dans(x-di*.02,y,ouv) or dans(x+di*.02,y,ouv) or S_.setdefault(('x',x,di),[]).append((Y[j],Y[j+1]))
            else: y=Y[j+(dj>0)];x=(X[i]+X[i+1])/2;dans(x,y-dj*.02,ouv) or dans(x,y+dj*.02,ouv) or S_.setdefault(('y',y,dj),[]).append((X[i],X[i+1]))
    for (k,c,d),l in S_.items():
        l.sort();q=[list(l[0])]
        for a,b_ in l[1:]: 
            if abs(a-q[-1][1])<1e-6: q[-1][1]=b_
            else: q.append([a,b_])
        for a,b_ in q: c_=c-d*.05;garde(B,[(c_,a,z),(c_,b_,z)] if k=='x' else [(a,c_,z),(b_,c_,z)],1.05,t)
def virole(B,r_,z0,z1,m,n=28,T=(),mi=None,x=0.,y=0.,bute=True,rangs=4):
    """a round wall; T: openings (angle0, angle1, z0, z1) in degrees; mi: also drawn inside"""
    n=n if B.pres else max(12,n//2) if B.moyen else max(8,n//3);n=max(n,24) if T and not B.loin else n;K=sorted({*[360.*i/n for i in range(n+1)],*[q%360 for t in T for q in t[:2]]});Z=sorted({z0,z1,*[z0+(z1-z0)*i/rangs for i in range(rangs) if B.pres],*[q for t in T for q in t[2:4] if z0<q<z1]});k=COTE[m]
    for a,b_ in zip(K,K[1:]):
        for c,d in zip(Z,Z[1:]):
            if any(t[0]%360<(a+b_)/2<(t[1]%360 or 360) and t[2]<(c+d)/2<t[3] for t in T): continue
            Q=[V3(x+r_*math.cos(rad(g)),y+r_*math.sin(rad(g)),z) for g,z in((a,c),(b_,c),(b_,d),(a,d))];Nn=[V3(math.cos(rad(g)),math.sin(rad(g)),0) for g in(a,b_,b_,a)];Uu=[(rad(g)*r_/k,-z/k) for g,z in((a,c),(b_,c),(b_,d),(a,d))]
            B.tri(m,np.array(Q),np.array(Nn),np.array(Uu),0,[(0,1,2),(0,2,3)])
            if mi: B.tri(mi,np.array(Q)-np.array(Nn)*.06,-np.array(Nn),np.array(Uu),0,[(0,2,1),(0,3,2)])
            if bute and (B.pres): B.bute(Q);mi and B.bute([q-n_*.06 for q,n_ in zip(Q,Nn)][::-1])
def spirale(B,r0,r1,a0,z0,a1,z1,t=JAUNE,porte=2.):
    """steel stairs that climb round a tank"""
    P=lambda a,q,z:(q*math.cos(rad(a)),q*math.sin(rad(a)),z);n=max(3,round((z1-z0)/.19));H=lambda f:z0+(z1-z0)*f;A=lambda f:a0+(a1-a0)*f;k=max(2,round(abs(a1-a0)/9))
    if B.pres:
        for i in range(n): a,b_,z=A(i/n),A((i+1.12)/n),H((i+1)/n);quad(B,[P(a,r0,z),P(a,r1,z),P(b_,r1,z),P(b_,r0,z)],(0,0,1),LM);quad(B,[P(a,r0,z-.03),P(a,r1,z-.03),P(b_,r1,z-.03),P(b_,r0,z-.03)],(0,0,-1),LM);quad(B,[P(a,r0,z-.05),P(a,r1,z-.05),P(a,r1,z),P(a,r0,z)],(math.sin(rad(a))*(1 if a1>a0 else -1),-math.cos(rad(a))*(1 if a1>a0 else -1),0),LM)
    else:
        for i in range(k): a,b_=A(i/k),A((i+1)/k);quad(B,[P(a,r0,H(i/k)),P(a,r1,H(i/k)),P(b_,r1,H((i+1)/k)),P(b_,r0,H((i+1)/k))],(0,0,1),LM)
    if not B.loin: B.tube([P(A(i/k),r1,H(i/k)-.10) for i in range(k+1)],.09,PE,5,SOMBRE);[B.tube([P(A(i/k),r0-.02,H(i/k)-1.1),P(A(i/k),r1-.05,H(i/k)-.16)],.035,PE,5,SOMBRE) for i in range(2,k+1,2) if H(i/k)-z0>1.3]
    garde(B,[P(A(i/k),r1-.05,H(i/k)) for i in range(k+1)],1.02,t,plinthe=False)
    for i in range(k):
        a,b_=A(i/k),A((i+1)/k);Q=[P(a,r0-.1,H(i/k)),P(a,r1,H(i/k)),P(b_,r1,H((i+1)/k)),P(b_,r0-.1,H((i+1)/k))];Q=Q if a1>a0 else Q[::-1];B.bute(Q[:3]);B.bute([Q[0],Q[2],Q[3]]);D_=[(q[0],q[1],q[2]-.2) for q in Q];B.bute(D_[:3][::-1]);B.bute([D_[0],D_[2],D_[3]][::-1])
def dome(B,r_,z,h,m,n=24,x=0.,y=0.): B.tour((x,y,z),[(r_*math.cos(rad(a)),h*math.sin(rad(a))) for a in((0,25,50,72,90) if not B.loin else(0,45,90))],m,n if B.pres else 12,0)
def gros(B,P,ri=1.75,m=OT,mi=MT,trous=(),e=.13,n=18,sol=True):
    """a giant pipe along the points P (x,y,z of its axis): one runs inside. trous: (s0,s1,angle0,angle1) cut in the side, 0 = to the right, 90 = top"""
    P=[V3(*p) for p in P];n=n if not B.loin else 8;re=ri+e;S_=[0.]
    for a,b_ in zip(P,P[1:]): S_.append(S_[-1]+np.linalg.norm(b_-a))
    T=[N3(b_-a) for a,b_ in zip(P,P[1:])];Tj=[T[0]]+[N3(a+b_) for a,b_ in zip(T,T[1:])]+[T[-1]]
    def pt(s):
        i=min(len(T)-1,max(0,int(np.searchsorted(S_,s,'right'))-1));return P[i]+T[i]*(s-S_[i]),i
    def anneau(s,q):
        c,i=pt(s);j=[k for k,v in enumerate(S_) if abs(v-s)<1e-6];d=T[i];g=N3(np.cross((0,0,1),d));u=np.cross(d,g);o=[]
        for a in np.linspace(0,2*math.pi,n+1):
            p=c-g*math.cos(a)*q+u*math.sin(a)*q
            if j: t=Tj[j[0]];p=p-d*((p-c)@t/(d@t))
            o.append(p)
        return np.array(o)
    st=1.5 if B.pres else 4.;K=sorted({*S_,*[q for t in trous for q in t[:2]]});G=[K[0]]
    for a,b_ in zip(K,K[1:]): k=max(1,round((b_-a)/st)) if not B.loin else 1;G+=[a+(b_-a)*i/k for i in range(1,k+1)]
    ab=[360.*(i+.5)/n for i in range(n)];co=COTE[m];ouvert=lambda s,a:any(t[0]<s<t[1] and (t[2]<a<t[3] or t[2]<a-360<t[3]) for t in trous)
    for a,b_ in zip(G,G[1:]):
        E,F=anneau(a,re),anneau(b_,re);Ei,Fi=anneau(a,ri),anneau(b_,ri);ca,cb=pt(a)[0],pt(b_)[0]
        for i in range(n):
            if ouvert((a+b_)/2,ab[i]): continue
            Q=[E[i],F[i],F[i+1],E[i+1]];N_=[N3(Q[0]-ca),N3(Q[1]-cb),N3(Q[2]-cb),N3(Q[3]-ca)];U_=[(s/co,k*2*math.pi*re/n/co) for s,k in((a,i),(b_,i),(b_,i+1),(a,i+1))];o=np.cross(Q[1]-Q[0],Q[2]-Q[0])@(Q[0]-ca)>0;X=[(0,1,2),(0,2,3)] if o else [(0,2,1),(0,3,2)]
            B.tri(m,np.array(Q),np.array(N_),np.array(U_),0,X);q=[Ei[i],Fi[i],Fi[i+1],Ei[i+1]];B.tri(mi,np.array(q),-np.array(N_),np.array(U_),0,[x[::-1] for x in X])
    L_=S_[-1];ko=[K[0]]
    for a,b_ in zip(K,K[1:]): ko+=[a+(b_-a)*i/max(1,round((b_-a)/6.)) for i in range(1,max(1,round((b_-a)/6.))+1)]
    if B.pres:
        for a,b_ in zip(ko,ko[1:]):
            E,F=anneau(a,re),anneau(b_,re);Ei,Fi=anneau(a,ri),anneau(b_,ri)
            for i in range(0,n): 
                if not ouvert((a+b_)/2,ab[i]): deux(B,[E[i],F[i],F[i+1],E[i+1]]);deux(B,[Ei[i],Fi[i],Fi[i+1],Ei[i+1]])
    for s in(0.,L_):         # la tranche
        E,I_=anneau(s,re+.02),anneau(s,ri-.02);d=T[0]*-1 if s==0 else T[-1]
        for i in range(n): quad(B,[E[i],E[i+1],I_[i+1],I_[i]],d,m)
    if sol:                  # un chemin plat au fond
        h=-ri*.80;w=ri*.58
        for a,b_ in zip(ko,ko[1:]):
            (p,i),(q,_)=pt(a),pt(b_-1e-6);g=N3(np.cross((0,0,1),T[i]));f=lambda c,s,k:c+g*s*w+V3(0,0,h) ;Q=[f(p,-1,0),f(q,-1,0),f(q,1,0),f(p,1,0)];quad(B,Q,(0,0,1),MS);B.bute(Q[::-1] if np.cross(Q[1]-Q[0],Q[2]-Q[0])[2]<0 else Q)
        for k in range(1,len(P)-1): c=P[k]+V3(0,0,h);Q=[c+V3(x,y,.004) for x,y in((-w,-w),(w,-w),(w,w),(-w,w))];quad(B,Q,(0,0,1),MS);B.bute(Q)
    if not B.loin:
        for s in np.arange(1.1,L_-.5,3.1):
            if any(t[0]-.2<s<t[1]+.2 for t in trous): continue
            for k in(0,.16): B.tube(list(anneau(s+k,re+.05)),.055,PE,5,SOMBRE)
            c,i=pt(s+1.5);d=T[i];g=N3(np.cross((0,0,1),d));B.boite(R(c-V3(0,0,re),d,(0,0,1)),-.3,.3,-1.,.42,-1.5,1.5,MB,"xXYzZ",ch=.03)
        for t in trous:      # bord decoupe, tordu
            for s in t[:2]: E=anneau(s,re);B.tube([E[i] for i in range(n+1) if t[2]-12<360.*i/n<t[3]+12 or t[2]-12<360.*i/n-360<t[3]+12],.05,PE,5,SOMBRE)
        for s in np.arange(4.,L_,8.5):
            c,i=pt(s);g=N3(np.cross((0,0,1),T[i]))
            for k in(-1,1):
                r=R(c+g*k*re*1.0,-T[i]*k,(0,0,1));any(t[0]-2<s<t[1]+2 for t in trous) or(sg(B,r,('brumal','nordal')[int(s)%2],0,.15,3.,.7,.07),sg(B,r,'coule',1.9,-.2,1.2,1.4,.075))
# ---------- les objets ----------
def roue(B,x,y,r_=.5,w=.3): B.tube([(x,y-w/2,r_),(x,y+w/2,r_)],r_,PE,16 if B.pres else 8,NOIR,True);B.loin or B.tube([(x,y-w/2-.01,r_),(x,y+w/2+.01,r_)],r_*.55,PE,10,GRIS,True)
def camion(B,m=BW,mc=RG,g=0):
    """our tank lorry: 11 m, cab and tank"""
    L=11.;B.boite(SOL,-5.4,5.3,-.45,.45,.72,1.02,PE,"xXyYzZ",SOMBRE);[roue(B,x,s*.98) for x in(-4.5,-3.3,1.55,4.1) for s in(-1,1)]
    P_=[(3.05,.55),(5.45,.55),(5.5,1.35),(5.28,1.62),(4.98,2.72),(4.6,2.86),(3.05,2.86)]
    prisme(B,P_,-1.2,1.2,mc,0,SOL,False) if not B.loin else B.boite(SOL,3.05,5.4,-1.2,1.2,.55,2.8,mc)
    if not B.loin:
        f=R((5.13,0,2.17),(0,1,0),N3(V3(-.30,0,1.10)));B.boite(f,-1.02,1.02,-.45,.45,-.02,.022,PE,"xXyYZ",NOIR);[B.boite(R((4.2,s*1.2,2.15),(-s,0,0),(0,0,1)),-.55,.45,-.38,.42,0,.02,PE,"xXyYZ",NOIR) for s in(-1,1)];B.boite(SOL,5.3,5.62,-1.22,1.22,.42,.86,PE,"xXyYzZ",SOMBRE,ch=.03)
        [B.tube([(5.5,s*.85,1.05),(5.56,s*.85,1.05)],.15,LA_,10,0,True) for s in(-1,1)];[B.boite(SOL,5.49,5.53,-.6,.6,z,z+.06,PE,"xXyYZ",GRIS) for z in(1.,1.12,1.24)];[B.tube([(4.95,s*1.22,2.45),(5.15,s*1.42,2.4),(5.15,s*1.42,1.9)],.05,PE,5,SOMBRE) for s in(-1,1)];B.tube([(3.0,-1.05,.9),(3.0,-1.05,3.1)],.08,PE,8,GRIS)
    zc,r_=2.08,1.12;n=24 if B.pres else 12;B.tube([(-5.35,0,zc),(-5.2,0,zc),(-2.6,0,zc),(0.,0,zc),(2.6,0,zc),(2.75,0,zc)],[r_*.6,r_,r_,r_,r_,r_*.6],m,n,0,True)
    if not B.loin:
        for x in(-5.15,-2.6,0.,2.55): B.tube([(x,r_*1.012*math.cos(a),zc+r_*1.012*math.sin(a)) for a in np.linspace(0,6.283,n+1)],.03,PE,5,GRIS)
        B.tablier(-4.6,-.36,2.,.36,zc+r_+.1,GR,.06);garde(B,[(-4.6,.36,zc+r_+.1),(2.,.36,zc+r_+.1)],.8,JAUNE,plinthe=False,bute=False);[B.tour((x,0,zc+r_+.08),[(.27,0),(.27,.17),(0,.2)],PE,12,SOMBRE) for x in(-3.8,-1.3,1.3)];[B.tube([(-5.42,s*.2,.7),(-5.42,s*.2,3.2)],.02,PE,5,JAUNE) for s in(-1,1)];[B.tube([(-5.42,-.2,z),(-5.42,.2,z)],.015,PE,5,JAUNE) for z in np.arange(.8,3.1,.3)]
        for s in(-1,1): r=R((0,s*r_,zc),(-s,0,0),(0,0,1));sg(B,r,'brumal',s*-1.2,.1,3.,.74,.02);sg(B,r,'f4',s*2.0,.1,.5,dz=.03);[sg(B,r,'coule',x,-.15,1.,.9,.028) for x in(-3.4,-.2)];B.boite(r,-2.2,.6,-1.42,-.86,-.24,.0,PE,"xXyYzZ",SOMBRE)
    B.bloc(SOL,-5.4,2.8,-1.05,1.05,.4,3.1);B.bloc(SOL,3.05,5.5,-1.2,1.2,.3,2.8)
def cale(B,L,r_,m,z,g=0,bandes=()):
    """a lying vessel on two saddles"""
    n=24 if B.pres else 12;B.tube([(-L/2-r_*.42,0,z),(-L/2-r_*.3,0,z),(-L/2,0,z),(L/2,0,z),(L/2+r_*.3,0,z),(L/2+r_*.42,0,z)],[r_*.3,r_*.75,r_,r_,r_*.75,r_*.3],m,n,0,True);[B.boite(SOL,x-.18,x+.18,-r_*.85,r_*.85,-.4,z-r_*.45,MB,"xXyYZ") for x in(-L*.3,L*.3)]
    if not B.loin: [B.tube([(x,r_*1.02*math.cos(a),z+r_*1.02*math.sin(a)) for a in np.linspace(0,6.283,n+1)],.04,PE,5,SOMBRE) for x in(-L/2,-L*.16,L*.16,L/2)]
def echangeur(B):
    cale(B,5.4,.82,CI,1.55);B.bloc(SOL,-3.1,3.1,-.72,.72,0,2.35)
    if B.loin: return
    B.tuyau([(-1.8,0,2.3),(-1.8,0,2.9),(-1.8,-1.25,2.9),(-1.8,-1.25,0.)],.13,PE,JAUNE);B.tuyau([(1.6,0,2.3),(1.6,0,3.1),(3.4,0,3.1),(3.4,0,0)],.16,PE,ROUGE);B.tuyau([(-3.2,0,1.5),(-3.7,0,1.5),(-3.7,0,0)],.12,PE,GRIS);r=R((0,-.82,1.55),(1,0,0),(0,0,1));sg(B,r,'q3',.3,0,.9,dz=.03);sg(B,r,'coule',-1.2,-.1,1.1,1.1,.03);sg(B,R((0,.82,1.55),(-1,0,0),(0,0,1)),'n12',0,0,1.,dz=.03)
def cuve_v(B):
    B.boite(SOL,-1.5,1.5,-1.5,1.5,-.5,.25,MB,"xXyYZ",ch=.03);virole(B,1.2,.95,5.,YL,20);dome(B,1.2,5.,.55,YL,20);B.tour((0,0,.3),[(0,0),(.35,.1),(1.2,.66)],YL,20 if B.pres else 10);B.bloc(SOL,-1.02,1.02,-1.02,1.02,0,5.2)
    if B.loin: return
    [B.boite(sols(1.02*math.cos(rad(a)),1.02*math.sin(rad(a)),0,a),-.09,.09,-.09,.09,.25,1.3,PE,"xXyY",SOMBRE) for a in(45,135,225,315)];[cercle(B,1.22,z,.035,SOMBRE) for z in(1.2,3.,4.9)];B.tuyau([(0,0,5.5),(0,0,6.1),(1.5,0,6.1),(1.5,0,0)],.11,PE,ROUGE);r=tg(1.2,-90,0);sg(B,r,'f4',0,2.4,.7,dz=.03);sg(B,r,'coule',.1,3.9,1.2,1.7,.03);sg(B,tg(1.2,90,0),'tare',0,2.6,.9,dz=.03)
def transfo(B):
    B.boite(SOL,-2.3,2.3,-1.5,1.5,-.4,.22,MB,"xXyYZ",ch=.03);B.boite(SOL,-1.25,1.25,-.75,.75,.3,2.2,VT,"xXyYzZ",ch=.03);B.bloc(SOL,-1.9,1.9,-1.2,1.2,0,2.25)
    if B.loin: return
    for s in(-1,1): [B.boite(SOL,x,x+.05,min(s*.75,s*1.2),max(s*.75,s*1.2),.5,1.95,PE,"xXyYzZ",VERT) for x in np.arange(-1.1,1.1,.16 if B.pres else .5)]
    [B.tour((x,0,2.2),[(.13,0),(.07,.06),(.14,.12),(.07,.2),(.14,.27),(.07,.35),(.04,.5),(0,.52)],PE,8,BRUN) for x in(-.7,0,.7)];B.tube([(1.7,-.5,1.9),(1.7,.5,1.9)],.32,VT,12,0,True);B.tuyau([(1.7,0,1.6),(1.7,0,.3)],.05,PE,GRIS);sg(B,R((-1.25,0,0),(0,-1,0),(0,0,1)),'danger',0,1.4,.6,dz=.02)
def soute(B):
    """a coal bay: three walls and the heap"""
    for p,q in(((-4.1,3.),(4.1,3.)),((4.1,3.),(4.1,-3.)),((-4.1,-3.),(-4.1,3.))):
        r,l=repere(q,p);B.boite(r,0,l,-.6,2.5,-.34,0,MB,"xXyYzZ",ch=.03);B.bloc(r,0,l,-.6,2.5,-.34,0);[sg(B,k,'bas',l/2,.42,min(l,5),.8,.012) for k in(r,R(r.p(l,0,-.34),-r.x,r.y,-r.z))];[sg(B,k,'coule',l*f,1.6,1.7,1.7,.014) for k in(r,R(r.p(l,0,-.34),-r.x,r.y,-r.z)) for f in(.2,.7)];sg(B,r,'raies',l/2,2.3,min(l,6.),.3,.012)
    butte(B,3.6,3.1,2.3,CH,4,0,.35)
def tubes_br(B):
    k=0
    for i,n in enumerate((4,3,2)):
        for j in range(n): y=(j-(n-1)/2)*.62;z=.42+i*.54;m=(OT,CI,YL,RG)[(k*3+i)%4];k+=1;tube_creux(B,-3.+.1*(j%2),3.-.12*(i%2),y,z,.27,.035,16,m,0,False,2,8)
    [B.boite(SOL,x-.08,x+.08,-1.35,1.35,0,.14,WC,"xXyYZ") for x in(-1.8,1.8)];[B.boite(SOL,x-.05,x+.05,s*1.3-.05,s*1.3+.05,0,1.5,PE,"xXyYZ",JAUNE) for x in(-1.8,1.8) for s in(-1,1)];B.bloc(SOL,-3.,3.,-1.2,1.2,0,1.75)
def palettes_br(B):
    for x,y,n,a in((-.75,0,12,3),(.62,.1,8,-6),(.55,-.05,0,0)):
        if B.pres: [palette(B,x+.03*math.sin(i*2.),y+.03*math.cos(i*3.),i*.146,a+3*math.sin(i*1.7),False) if i==n-1 else [B.boite(sols(x+.03*math.sin(i*2.),y+.03*math.cos(i*3.),i*.146,a+3*math.sin(i*1.7)),*c,WC,'xXyY',fil='x') for c in((-.6,.6,-.4,.4,.105,.144),(-.6,-.46,-.4,.4,0,.105),(-.07,.07,-.4,.4,0,.105),(.46,.6,-.4,.4,0,.105))] for i in range(n)]
        elif n: B.boite(sols(x,y,0,a),-.6,.6,-.4,.4,0,n*.146,WC,"xXyYZ",fil='x')
        n and B.bloc(sols(x,y,0,a),-.6,.6,-.4,.4,0,n*.146)
def pied_mur(B,L,W=.5): B.boite(SOL,-L/2,L/2,-W/2,W/2,-.7,.32,MB,"xXyYZ",ch=.03);B.bloc(SOL,-L/2,L/2,-W/2,W/2,-.7,.32)
def mur_tole(B,m=CI,H=2.95,L=6.,g=0):
    pied_mur(B,L);r=R((0,-.05,0),(1,0,0),(0,0,1));B.nappe(r,-L/2,L/2,.3,H,m,0,"tole",rangs=(.3,1.2,2.2));B.nappe(R((0,.05,0),(-1,0,0),(0,0,1)),-L/2,L/2,.3,H-.06,(MT,m)[g%2],0,"tole",rangs=(.3,1.2,2.2));B.bloc(SOL,-L/2,L/2,-.07,.07,.3,H)
    if B.loin: return
    [B.boite(SOL,x-.07,x+.07,.06,.22,.3,H+.05,PE,"xXyYZ",SOMBRE) for x in(-2.9,-1.,1.,2.9)];B.boite(SOL,-L/2,L/2,-.12,.12,H-.03,H+.05,PE,"xXyYzZ",SOMBRE)
    for q,b_ in((r,.06),(R((0,.05,0),(-1,0,0),(0,0,1)),.03)): [sg(B,q,'coule',x,H-.95,1.3,1.8,b_) for x in(-1.9+g*.4,.6,2.3)];[sg(B,q,'bas',x,.66,2.6,.75,b_) for x in(-1.6,1.5)]
    sg(B,r,('nordal','q4','marnac','danger')[g%4],-.6,1.9,(2.6,1.2,2.6,.8)[g%4],dz=.05)
def mur_brique(B):
    pied_mur(B,6.,.6);B.boite(SOL,-3,3,-.15,.15,.3,2.9,MQ,"xXyYZ");B.bloc(SOL,-3,3,-.15,.15,.3,3.);[B.boite(SOL,x-.24,x+.24,-.24,.24,.3,3.05,MQ,"xXyYZ") for x in(-2.75,0,2.75)];B.boite(SOL,-3.05,3.05,-.24,.24,2.9,3.02,MB,"xXyYzZ",ch=.02)
    for s in(-1,1): r=R((0,s*.15,0),(-s,0,0),(0,0,1));[sg(B,r,'coule',x,2.1,1.6,1.6,.02) for x in(-1.4,1.3)];[sg(B,r,'bas',x,.7,2.4,.9,.02) for x in(-1.5,1.4)];sg(B,r,'n07' if s<0 else 'q3',1.35*s,1.75,1.1,dz=.015);B.loin or grille_aer(B,r,-1.35*s,1.5,.8,.5)
def mur_tuyau(B):
    B.boite(SOL,-3,3,-.18,.18,-.7,2.6,BB,"xXyYZ",ch=.03);B.bloc(SOL,-3,3,-.18,.18,-.7,2.6);B.bloc(SOL,-3,3,-.62,-.18,.5,2.2);r=R((0,-.18,0),(1,0,0),(0,0,1))
    for z,q,c in((.75,.16,ROUGE),(1.25,.2,JAUNE),(1.85,.24,BLEU)): B.tube([(-3,-.44,z),(3,-.44,z)],q,PE,14 if B.pres else 7,c);B.loin or [B.tube([(x,-.44,z),(x+.07,-.44,z)],q*1.35,PE,12,SOMBRE,True) for x in(-2.2,.4,2.3)]
    if B.loin: return
    [B.boite(SOL,x-.05,x+.05,-.68,-.16,.35,2.15,PE,"xXyYzZ",SOMBRE) for x in(-1.6,1.5)];cercle(B,.2,2.25,.022,ROUGE,x=.9,y=-.44);B.tube([(.9,-.44,2.05),(.9,-.44,2.27)],.025,PE,5,GRIS);q=R((0,.18,0),(-1,0,0),(0,0,1));[sg(B,q,'coule',x,1.8,1.5,1.5,.012) for x in(-1.8,1.2)];sg(B,q,'tare',0,1.5,1.3,dz=.014);[sg(B,k,'bas',x,.4,2.8,.8,.012) for k in(r,q) for x in(-1.5,1.5)]
def silo_br(B):
    [B.boite(SOL,x*1.35-.16,x*1.35+.16,y*1.35-.16,y*1.35+.16,-.6,3.1,PE,"xXyY",SOMBRE) for x in(-1,1) for y in(-1,1)];[B.bloc(SOL,x*1.35-.16,x*1.35+.16,y*1.35-.16,y*1.35+.16,-.6,3.) for x in(-1,1) for y in(-1,1)];virole(B,1.85,3.,9.6,BW,24);dome(B,1.85,9.6,.9,BW,24);B.tour((0,0,1.5),[(.3,0),(.3,.15),(1.85,1.5)],BW,24 if B.pres else 10);B.bloc(SOL,-.75,.75,-.75,.75,0,3.)
    B.boite(SOL,-.75,.75,-.75,.75,0,1.5,CI,"xXyYZ",ch=.03)
    if B.loin: return
    [cercle(B,1.88,z,.05,SOMBRE) for z in(3.1,5.3,7.5,9.55)];[B.corn((x*1.35,-1.35,.3),(x*1.35,1.35,2.8),(1,0,0),.08,PE,SOMBRE) for x in(-1,1)];r=tg(1.85,-90,0);sg(B,r,'brumal',0,7.,2.2,.6,.06);sg(B,r,'coule',.4,8.4,1.6,2.2,.05);sg(B,tg(1.85,100,0),'coule',0,5.2,1.6,2.2,.05);B.tuyau([(0,1.9,.4),(0,2.1,1.),(0,2.1,10.6),(0,.6,10.9)],.09,PE,ROUGE)
def pompe(B):
    B.boite(SOL,-1.5,1.5,-.6,.6,-.3,.3,MB,"xXyYZ",ch=.03);B.tube([(-1.1,0,.8),(-1.05,0,.8),(.1,0,.8),(.15,0,.8)],[.2,.36,.36,.2],PE,14,BLEU,True);B.tube([(.15,0,.8),(.55,0,.8)],.09,PE,8,GRIS);B.tube([(.55,0,.8),(.62,0,.8),(.95,0,.8),(1.02,0,.8)],[.25,.45,.45,.25],PE,16,ORANGE,True);B.bloc(SOL,-1.5,1.5,-.5,.5,0,1.25)
    if B.pres: [B.boite(R((0,0,.8),(1,0,0),(0,math.cos(a),math.sin(a))),-.95,0,.35,.40,-.02,.02,PE,"xXyYZz",BLEU) for a in np.arange(0,6.2,.5)]
    B.loin or(B.tuyau([(.8,0,1.2),(.8,0,2.1),(.8,1.5,2.1),(.8,1.5,0)],.13,PE,JAUNE),B.tuyau([(1.,0,.8),(1.7,0,.8),(1.7,0,0)],.13,PE,GRIS))
# ---------- 2e serie : de vrais ensembles (train, tuyaux bas, bacs, ferraille) ----------
def bogie(B,x):
    "steel wheels, flange inside, bright tread, on their axle; 1,44 m apart like the rails"
    for a in(-.85,.85):
        for s in(-1,1): B.tube([(x+a,s*.72-.07,.62),(x+a,s*.72+.07,.62)],.42,PE,18 if B.pres else 8,GRIS,True);B.loin or(B.tube([(x+a,s*.62-.02,.62),(x+a,s*.62+.02,.62)],.47,PE,18 if B.pres else 8,SOMBRE,True),B.tube([(x+a,s*.80-.012,.62),(x+a,s*.80+.012,.62)],.30,PE,14,SOMBRE,True),B.tube([(x+a,s*.82-.03,.62),(x+a,s*.82+.03,.62)],.12,PE,10,GRIS,True))
        B.loin or B.tube([(x+a,-.7,.62),(x+a,.7,.62)],.085,PE,8,GRIS)
    for s in(-1,1): B.boite(SOL,x-1.35,x+1.35,s*.98-.07,s*.98+.07,.62,.9,PE,"xXyYzZ",NOIR);B.loin or [B.boite(SOL,x+a-.14,x+a+.14,s*1.02-.08,s*1.02+.08,.5,.8,PE,"xXyYzZ",SOMBRE) for a in(-.85,.85)]
def chassis(B,L,t=SOMBRE):
    h=L/2;B.boite(SOL,-h,h,-1.2,1.2,1.02,1.24,PE,"xXyYzZ",t);[B.boite(SOL,-h,h,s*1.22-.07,s*1.22+.07,.9,1.28,PE,"xXyYzZ",t) for s in(-1,1)];[bogie(B,x) for x in(-h+2.1,h-2.1)]
    if B.loin: return
    for s in(-1,1): [B.tube([(s*h,y,1.12),(s*(h+.42),y,1.12)],[.09,.2][:1]*2,PE,8,GRIS) for y in(-.8,.8)];[B.tube([(s*(h+.40),y,1.12),(s*(h+.46),y,1.12)],.21,PE,12,GRIS,True) for y in(-.8,.8)];B.boite(SOL,min(s*h,s*(h+.5)),max(s*h,s*(h+.5)),-.09,.09,1.04,1.2,PE,"xXyYzZ",NOIR)
def wagon_citerne(B,m=BW,mb=OT,g=0):
    """a tank wagon, 10 m, standing on its rails (rail head at 0,20)"""
    L=10.;chassis(B,L);zc,r_=2.62,1.3;n=24 if B.pres else 12;P=[(-4.7,0,zc),(-4.5,0,zc),(-1.5,0,zc),(1.5,0,zc),(4.5,0,zc),(4.7,0,zc)];B.tube(P,[r_*.55,r_,r_,r_,r_,r_*.55],m,n,0,True);B.tube([(-1.1,0,zc),(1.1,0,zc)],r_+.012,mb,n)
    B.bloc(SOL,-5.,5.,-1.25,1.25,.45,3.85)
    if B.loin: return
    for x in(-4.4,-1.5,1.5,4.4): B.tube([(x,r_*1.015*math.cos(a),zc+r_*1.015*math.sin(a)) for a in np.linspace(0,6.283,n+1)],.035,PE,5,GRIS)
    B.tablier(-1.6,-.5,1.6,.5,zc+r_+.1,GR,.06);[garde(B,[(-1.6,s*.5,zc+r_+.1),(1.6,s*.5,zc+r_+.1)],.8,JAUNE,plinthe=False,bute=False) for s in(-1,1)];B.tour((0,0,zc+r_+.1),[(.34,0),(.34,.2),(0,.26)],PE,12,SOMBRE);[B.tube([(s*-1.55,s*1.36+k*0,1.1),(s*-1.55,s*1.36,zc+r_*.6),(s*-1.55,s*.5,zc+r_+.1)],.03,PE,5,JAUNE) for s in(-1,1) for k in(0,)]
    if B.pres: [B.tube([(s*-1.55,s*1.36,z),(s*-1.15,s*1.36,z)],.02,PE,4,JAUNE) for s in(-1,1) for z in np.arange(1.3,3.3,.32)];[B.tube([(s*-1.15,s*1.36,1.1),(s*-1.15,s*1.36,zc+r_*.6)],.03,PE,5,JAUNE) for s in(-1,1)]
    for s in(-1,1): r=R((0,s*r_,zc),(-s,0,0),(0,0,1));sg(B,r,('brumal','nordal')[g%2],s*-2.9,.1,2.4,.6,.02);sg(B,r,'danger',s*2.2,.1,.6,.6,.02);[sg(B,r,'coule',x,-.1,1.1,1.1,.03) for x in(-3.6,-.3,3.3)]
def wagon_charbon(B,m=TO if 'TO' in globals() else OT,g=0):
    """an open wagon heaped with coal"""
    L=9.;chassis(B,L);z0,z1,w,h=1.24,2.95,1.35,4.4
    for a,b_,l in((R((0,-w,0),(1,0,0),(0,0,1)),1,2*h),(R((0,w,0),(-1,0,0),(0,0,1)),1,2*h),(R((h,0,0),(0,1,0),(0,0,1)),0,2*w),(R((-h,0,0),(0,-1,0),(0,0,1)),0,2*w)): B.boite(a,-l/2,l/2,z0,z1,-.06,0,m,"xXyYzZ");B.loin or [B.boite(a,x-.06,x+.06,z0,z1+.02,0,.1,PE,"xXyYZ",SOMBRE) for x in np.arange(-l/2+.06,l/2+.01,(l-.12)/(6 if b_ else 2))];B.loin or [B.boite(a,-l/2-.05,l/2+.05,z,z+.1,-.09,.12,PE,"xXyYzZ",SOMBRE) for z in(z1-.06,)];B.loin or [sg(B,a,'coule',x,z1-.75,1.7,1.4,.012) for x in((-3.,.2,3.1) if b_ else (0,))];b_ and not B.loin and sg(B,a,('n07','n12')[g%2],-1.5,2.1,1.3,dz=.02)
    butte(B,4.3,1.32,.75,CH,3+g,0,0,z1-.42,bute=False,raide_=1.6);B.bloc(SOL,-4.5,4.5,-1.38,1.38,.45,3.1)
def loco(B):
    """a small yellow shunting engine, ours: 7,6 m"""
    chassis(B,7.6,NOIR);B.boite(SOL,-3.6,.9,-.85,.85,1.24,2.75,YL,"xXyYzZ",ch=.06);B.boite(SOL,.9,3.1,-1.3,1.3,1.24,3.75,YL,"xXyYzZ",ch=.05);B.boite(SOL,.7,3.35,-1.42,1.42,3.75,3.88,PE,"xXyYzZ",SOMBRE,ch=.03);B.bloc(SOL,-3.7,.9,-1.2,1.2,.4,2.78);B.bloc(SOL,.9,3.4,-1.32,1.32,.4,3.88)
    if B.loin: return
    for s in(-1,1):
        r=R((0,s*1.3,0),(-s,0,0),(0,0,1));B.boite(r,-s*2.-.8,-s*2.+.8,2.6,3.45,0,.02,PE,"xXyYZ",NOIR);q=R((0,s*.85,0),(-s,0,0),(0,0,1));[B.boite(q,s*x-.55,s*x+.55,1.5,2.4,0,.03,PE,"xXyYZ",SOMBRE) for x in(.6,2.,3.)];B.pres and [B.boite(q,s*x-.5,s*x+.5,z,z+.04,.03,.05,PE,"xXyYzZ",GRIS) for x in(.6,2.,3.) for z in np.arange(1.6,2.35,.14)];sg(B,r,'nom',-s*2.,2.0,1.9,.4,.02);sg(B,r,'raies',-s*2.,1.42,2.1,.22,.02);garde(B,[(-3.65,s*1.15,1.26),(.8,s*1.15,1.26)],.95,ROUGE,plinthe=False,bute=False)
    for x,s in((-3.6,-1),(3.1,1)): f=R((x,0,0),(0,s,0),(0,0,1));sg(B,f,'raies',0,1.42,1.6 if s<0 else 2.4,.25,.02);[B.tube([(x,y,2.35 if s<0 else 1.8),(x+s*.09,y,2.35 if s<0 else 1.8)],.15,LA_,12,0,True) for y in(-.55,.55)];s>0 and [B.boite(f,a,a+.95,2.6,3.45,0,.02,PE,"xXyYZ",NOIR) for a in(-1.1,.15)]
    B.tube([(-1.4,.35,2.75),(-1.4,.35,3.5)],.1,PE,10,SOMBRE);B.tour((2.,0,3.88),[(.12,0),(.12,.12),(.05,.2),(0,.2)],LA_,10)
def tuyaux_bas(B,passe=False):
    """6 m of low pipes on steel frames: laid end to end they make a line. passe: the pipes climb over a way through (3,4 m)"""
    LI=((.42,-.42,.27,CREME),(.42,.40,.24,VERT),(1.02,-.36,.2,ROUGE),(1.02,.34,.26,BLEU),(1.56,-.40,.24,JAUNE),(1.56,.36,.16,GRIS),(2.02,0.,.22,ORANGE))
    if not passe:
        for z,y,q,t in LI: B.tube([(-3,y,z),(3,y,z)],q,PE,12 if B.pres else 6,t);B.loin or [B.tube([(x,y,z),(x+.08,y,z)],q*1.32,PE,12,SOMBRE,True) for x in((-1.1,2.4) if q>.2 else (.9,))]
        for x in(-2.,2.):
            B.boite(SOL,x-.3,x+.3,-.95,.95,-1.3,.12,MB,"xXyYZ",ch=.02)
            if not B.loin: [B.boite(SOL,x-.06,x+.06,s*.78-.06,s*.78+.06,.12,2.3,PE,"xXyYZ",SOMBRE) for s in(-1,1)];[B.boite(SOL,x-.05,x+.05,-.8,.8,z,z+.09,PE,"xXyYzZ",SOMBRE) for z in(.06,.68,1.22,1.72)]
        B.bloc(SOL,-3,3,-.7,.7,.0,2.26)
        if B.pres: cercle(B,.24,1.98,.025,ROUGE,x=.3,y=-.4);B.tube([(.3,-.4,1.56),(.3,-.4,1.98)],.03,PE,6,GRIS);cercle(B,.2,1.42,.022,JAUNE,x=-.6,y=-.36);B.tube([(-.6,-.36,1.02),(-.6,-.36,1.42)],.03,PE,6,GRIS)
        return
    for i,(z,y,q,t) in enumerate(LI): h=3.05+.62*(i//2)*.8+(.0 if i%2 else .05);x=1.95+.27*(i//2)*.5;B.tuyau([(-3,y,z),(-x,y,z),(-x,y,h),(x,y,h),(x,y,z),(3,y,z)],q,PE,t,12 if B.pres else 6,bute=False)
    for s in(-1,1): B.bloc(SOL,min(s*1.75,s*3),max(s*1.75,s*3),-.7,.7,0,4.5);B.boite(SOL,s*2.7-.25,s*2.7+.25,-.95,.95,-1.3,.12,MB,"xXyYZ",ch=.02);[B.boite(SOL,s*2.75-.06,s*2.75+.06,y*.85-.06,y*.85+.06,.1,4.6,PE,"xXyYZ",JAUNE) for y in(-1,1)]
    B.bloc(SOL,-1.75,1.75,-.7,.7,2.75,4.5);B.loin or [sg(B,R((0,s*-.75,3.),(s,0,0),(0,0,1)),'raies',0,-.1,3.2,.26,.03) for s in(-1,1)]
def bac(B,g=0):
    """a retaining wall round the tanks: 6 m, laid end to end"""
    B.boite(SOL,-3.02,3.02,-.17,.17,-1.4,1.95,MB,"xXyY",ch=0);B.boite(SOL,-3.02,3.02,-.24,.24,1.95,2.1,MB,"xXyYzZ",ch=.03);B.bloc(SOL,-3.02,3.02,-.2,.2,-1.4,2.1);[B.boite(SOL,x-.2,x+.2,-.3,.3,-1.4,1.95,MB,"xXyYZ",ch=.03) for x in(-2.8,)]
    if B.loin: return
    for s in(-1,1): r=R((0,s*.17,0),(-s,0,0),(0,0,1));sg(B,r,'raies',0,1.76,6.,.3,.012);[sg(B,r,'coule',x,1.05,1.7,1.4,.01) for x in(-1.7+g*.5,1.3)];[sg(B,r,'bas',x,.42,2.8,.85,.008) for x in(-1.5,1.5)];g and sg(B,r,('danger','f4')[g%2],.2*s,1.1,.7,dz=.02)
def bac_marches(B):
    """over the retaining wall: steps on both sides"""
    bac(B)
    for s in(-1,1): B.escalier((0,s*3.0,0),(0,-s),2.8,2.12,1.3,JAUNE,SOMBRE)
    B.tablier(-.65,-.3,.65,.3,2.16,LM)
def fer(B,q,rx,ry,h,n):
    """scrap thrown on a heap"""
    T=(ROUGE,BLEU,JAUNE,GRIS,BRUN,ORANGE,CREME,SOMBRE,VERT)
    for i in range(n):
        a=q.uniform(0,6.283);f=math.sqrt(q.random())*.92;x,y=rx*f*math.cos(a),ry*f*math.sin(a);z=h*max(0,1-f**1.25)+q.uniform(.0,.16);d=N3(V3(q.uniform(-1,1),q.uniform(-1,1),q.uniform(-.35,.35)));up=N3(V3(x/rx*.8+q.uniform(-.5,.5),y/ry*.8+q.uniform(-.5,.5),1.));up=N3(up-d*(up@d));r=R((x,y,z),d,N3(np.cross(up,d)));k=i%6;t=T[q.randrange(9)]
        if k==0: B.boite(r,-q.uniform(.6,1.1),q.uniform(.6,1.1),-.5,.5,-.02,.03,(NT,MT,OT,CI,PE)[q.randrange(5)],"xXyYzZ",0)
        elif k==1: l=q.uniform(.9,1.9);[B.boite(r,-l,l,-.11,.11,z_,z_+.025,PE,"xXyYzZ",t if t!=CREME else BRUN) for z_ in(-.12,.1)];B.boite(r,-l,l,-.015,.015,-.1,.1,PE,"yY",BRUN)
        elif k==2: c=V3(x,y,z+.05);B.tube([c-d*q.uniform(.6,1.4),c+d*q.uniform(.6,1.4)],q.uniform(.07,.2),PE,10,t)
        elif k==3: B.tube([V3(x,y,z)-up*.1,V3(x,y,z)+up*.13],.36,PE,14,NOIR,True);B.tube([V3(x,y,z)-up*.11,V3(x,y,z)+up*.14],.19,PE,10,GRIS,True)
        elif k==4: s_=q.uniform(.16,.32);B.boite(r,-s_,s_,-s_*.8,s_*.8,-s_*.5,s_*.7,PE,"xXyYzZ",t,ch=.03)
        else: B.tube([V3(x,y,z)-d*.42,V3(x,y,z)+d*.42],.29,PE,12,t,True)
def ferraille(B,g=0,rx=4.3,ry=3.3,h=2.9):
    q=random.Random(40+g);butte(B,rx,ry,h,'ind_bf_terre' if 'ind_bf_terre' in MATB and 0 else CH,6+g)
    if B.loin: [B.boite(sols(rx*.5*math.cos(a),ry*.5*math.sin(a),h*.5,a*50),-1.,1.,-.7,.7,-.5,.5,m,"xXyYZ") for a,m in((.4,OT),(2.3,CI),(4.4,NT))];return
    fer(B,q,rx,ry,h,130 if B.pres else 44)
def carcasses(B,g=0):
    """crushed cars, in stacks"""
    q=random.Random(70+g);M=(CI,RG,BW,YL,VT,OT,BT)
    for j,n in enumerate((3,4,2) if g==0 else (4,2,3)):
        y=(j-1)*2.0
        for i in range(n):
            z=i*.66;r=sols(q.uniform(-.18,.18),y+q.uniform(-.1,.1),z,q.uniform(-5,5));m=M[(i*3+j*2+g)%7];w=.86
            if B.loin: B.boite(r,-1.95,1.95,-w,w,.02,.64,m,"xXyYZ");continue
            B.boite(r,-1.98,1.98,-w,w,.14,.44,m,"xXyYzZ",ch=.07);B.boite(r,-.95,.85,-w+.08,w-.08,.44,.64,m,"xXyYzZ",ch=.06);B.boite(r,-.8,.7,-w+.05,w-.05,.46,.6,PE,"xXyY",NOIR)
            [B.tube([r.p(x,s*(w-.12),.24),r.p(x,s*(w+.02),.24)],.24,PE,12 if B.pres else 8,NOIR,True) for x in(-1.25,1.2) for s in(-1,1)]
            if B.pres: [B.boite(r,s*1.98-.04,s*1.98+.05,-w+.1,w-.1,.2,.32,PE,"xXyYzZ",GRIS) for s in(-1,1)];[sg(B,R(r.p(0,s*w,0),(-s*r.x[0],-s*r.x[1],0),(0,0,1)),'coule',q.uniform(-1,1),.3,1.2,.5,.02) for s in(-1,1)]
        B.bloc(SOL,-1.98,1.98,y-.9,y+.9,0,n*.66)
def tas_charbon(B): butte(B,5.4,4.3,3.3,CH,9,0,0)
def portail(B):
    """a gateway over the street: two brick piers, a lattice beam with the name, and a sliding gate that stops half way"""
    for x in(-4.4,4.4): B.boite(SOL,x-.55,x+.55,-.55,.55,-1.2,4.9,MQ,"xXyY");B.boite(SOL,x-.68,x+.68,-.68,.68,4.9,5.12,MB,"xXyYzZ",ch=.03);B.boite(SOL,x-.62,x+.62,-.62,.62,-1.2,.5,MB,"xXyYZ",ch=.03);B.bloc(SOL,x-.6,x+.6,-.6,.6,-1.2,5.1)
    for z in(5.2,6.1): [B.boite(SOL,-5.,5.,y-.07,y+.07,z,z+.14,PE,"xXyYzZ",JAUNE) for y in(-.35,.35)]
    B.boite(SOL,.25,6.9,-.95,-.83,.16,3.0,CI,"xXyYzZ");B.bloc(SOL,.25,6.9,-.97,-.8,0,3.0);B.boite(SOL,-3.8,8.2,-1.,-.76,-.1,.05,PE,"xXyYZ",SOMBRE)
    if B.loin: return
    [B.corn((-5+10*i/10,y,5.3 if i%2 else 6.1),(-5+10*(i+1)/10,y,6.1 if i%2 else 5.3),(0,1,0),.07,PE,JAUNE) for i in range(10) for y in(-.35,.35)];[(lambda e:(B.boite(e,-3.3,3.3,-.42,.42,-.04,0,PE,"xXyYzZ",BLEU),sg(B,e,'nom',0,0,6.2,.72,.01)))(R((0,s*.46,5.73),(-s,0,0),(0,0,1))) for s in(-1,1)]
    for s,y in((-1,-.95),(1,-.83)): r=R((0,y,0),(-s,0,0),(0,0,1));[B.boite(r,-s*x-.05,-s*x+.05,.16,3.02,0,.05,PE,"xXyYZ",SOMBRE) for x in(.32,2.4,4.6,6.84)];[B.boite(r,min(-s*.25,-s*6.9),max(-s*.25,-s*6.9),z,z+.1,0,.05,PE,"xXyYzZ",SOMBRE) for z in(.18,1.5,2.9)];sg(B,r,'raies',-s*3.5,2.3,6.2,.3,.055);[sg(B,r,'coule',-s*x,1.6,1.8,2.,.012) for x in(1.4,3.5,5.7)]
    [B.lampe(x,0,5.1,4.6,JAUNE,1.4,.2,8.) for x in(-3.,3.)]
def cuve_couchee(B):
    """a gas tank on saddles, 7 m"""
    cale(B,5.6,1.15,BW,1.75);B.bloc(SOL,-3.4,3.4,-1.1,1.1,0,2.95);B.loin or(sg(B,R((0,-1.16,1.75),(1,0,0),(0,0,1)),'danger',-1.6,.1,.7,.7,.03),sg(B,R((0,1.16,1.75),(-1,0,0),(0,0,1)),'brumal',.4,.1,2.6,.66,.03),B.tuyau([(2.,0,2.8),(2.,0,3.3),(2.,-1.5,3.3),(2.,-1.5,0)],.1,PE,JAUNE))
KBR={'br_camion':camion,'br_camion_b':lambda B:camion(B,CT,BT,1),'br_echangeur':echangeur,'br_cuve_v':cuve_v,'br_transfo':transfo,'br_soute':soute,'br_tubes':tubes_br,'br_palettes':palettes_br,'br_mur':mur_tole,'br_mur_b':lambda B:mur_tole(B,YL,2.75,6.,1),'br_mur_c':lambda B:mur_tole(B,VT,3.05,6.,2),'br_mur_brique':mur_brique,'br_mur_tuyau':mur_tuyau,'br_silo':silo_br,'br_pompe':pompe}
KBR.update(br_wagon_citerne=wagon_citerne,br_wagon_citerne_b=lambda B:wagon_citerne(B,CI,BW,1),br_wagon_charbon=wagon_charbon,br_wagon_charbon_b=lambda B:wagon_charbon(B,VT,1),br_loco=loco,br_tuyaux_bas=tuyaux_bas,br_tuyaux_passe=lambda B:tuyaux_bas(B,True),br_bac=bac,br_bac_b=lambda B:bac(B,1),br_bac_marches=bac_marches,br_ferraille=ferraille,br_ferraille_b=lambda B:ferraille(B,1,3.4,2.8,2.4),br_carcasses=carcasses,br_carcasses_b=lambda B:carcasses(B,1),br_tas_charbon=tas_charbon,br_portail=portail,br_cuve_couchee=cuve_couchee)
if __name__=='__main__':
    P=Paquet()
    for n in ([a for a in sys.argv[1:] if a!='vite'] or KBR):
        try: fab(P,n,KBR[n],5 if 'vite' in sys.argv else 16)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-500:],flush=True)
    ecrit(P,'br_kit')
