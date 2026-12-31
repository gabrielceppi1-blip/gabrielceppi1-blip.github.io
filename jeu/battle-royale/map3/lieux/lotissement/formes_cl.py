"""formes_cl.py : formes communes de l'ecole (toles, voutes, murs, arches, pans d'ardoise, marches). Sorties : ecole/pret seulement."""
import sys,os,math,random,time
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/lotissement/';sys.path.insert(0,D+'donnees')
from outils_vt import *
import outils_vt as OV
from lettres_cl import CEL
import re as _re,json as _js
_P=np.array(_js.loads(_re.sub(r'(?<![\d])\.','0.',_re.search(r'PAL=(\[\[.*?\]\])',open('/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/donnees/applique.py').read()).group(1))));_d=lambda c:int(np.argmin(((_P[:,:3]**.45-np.array(c)**.45)**2).sum(1)));OXY=_d((.34,.075,.045));DORE=_d((.62,.38,.10));print('peintures : rouge oxyde',OXY,_P[OXY],'dore',DORE,_P[DORE])
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/lotissement/';FA=OV.FA;VE_,CREM,ROU,BLA,ACI=OXY,FA.T_CREME,FA.T_ROUGE,FA.T_BLANC,FA.T_ACIER;OND='ind_ondulee';BET='ind_beton';SL='ind_signes_cl';BIT='ind_cl_bitume';TER='ind_cl_terre';BRI=FA.ROUGE_B;CRB=FA.BLANC_B;PIE,MUE,ACJ,DAM='ind_im_enduit_cl_taille','ind_im_enduit_cl_mur','ind_im_enduit_cl_acajou','ind_im_enduit_cl_damier';Z3=(0,0,1)
MATL={SL:dict(couleur='cl_lettres_col.webp',rugosite=.85,metal=0.,verre=False),BIT:dict(couleur='cl_rue_col.webp',relief='route_relief.webp',rugosite=.95,metal=0.,verre=False),TER:dict(couleur='cl_terre_col.webp',rugosite=.97,metal=0.,verre=False),'ind_cl_vert':dict(couleur='cl_tole_verte_col.webp',relief='tf_tole_nor.webp',rugosite_metal='tf_tole_arm.webp',rugosite=.9,metal=0.,verre=False)}
EN_=dict(relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp');MATL.update({PIE:dict(couleur='cl_taille_col.webp',**EN_,rugosite=.85,metal=0.,verre=False),MUE:dict(couleur='cl_mur_col.webp',relief='cl_mur_nor.webp',rugosite_metal='cl_mur_arm.webp',rugosite=.85,metal=0.,verre=False),ACJ:dict(couleur='cl_acajou_col.webp',relief='tf_bois_nor.webp',rugosite_metal='tf_bois_arm.webp',rugosite=.85,metal=0.,verre=False),DAM:dict(couleur='cl_damier_col.webp',rugosite=.55,metal=0.,verre=False)});COTE.update({PIE:3.,MUE:3.,ACJ:1.8,DAM:3.2});COTE[SL]=1.;COTE[BIT]=8.;COTE[TER]=4.;COTE['ind_cl_vert']=2.;FIL['ind_cl_vert']='v';TOLE={VE_:'ind_cl_vert'};TL=lambda m,t:(TOLE.get(t,OND),0) if m==OND else (m,t);base.SANS=tuple(base.SANS)+(SL,)
PI=PIE;_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/donnees/base27.py',encoding='utf8').read();exec('def arc(B, r'+_t.split('def arc(B, r')[1].split('\ndef baie')[0])
u3=lambda a:np.array(a,float)
def lettre(B,r,k,x,y,w,dz=.03):
    a,b_,cw,ch=CEL[k];h=w*ch/cw
    if B.loin and w*h<5 or B.moyen and w*h<.5: return
    u0,v0,u1,v1=(a+2)/2048,(b_+2)/2048,(a+cw-2)/2048,(b_+ch-2)/2048;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SL,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def raies(B,r,x0,x1,y,h,dz=.03):
    n=max(1,round((x1-x0)/(h*16)));w=(x1-x0)/n;a,b_,cw,ch=CEL['raie']
    if B.loin: return
    for i in range(n): B.face(r,[(x0+i*w,y,dz),(x0+i*w+w,y,dz),(x0+i*w+w,y+h,dz),(x0+i*w,y+h,dz)],SL,0,uv=np.array([(0,(b_+ch-3)/2048),(1,(b_+ch-3)/2048),(1,(b_+3)/2048),(0,(b_+3)/2048)]))
def blocs(B,r,L,z0,z1,T,ep):
    X=sorted({0.,L,*[v for h in T for v in h[:2]]})
    for a,b_ in zip(X,X[1:]):
        m=(a+b_)/2;y=z0
        for y0,y1 in sorted((h[2],h[3]) for h in T if h[0]<m<h[1])+[(z1,z1)]:
            if y0-y>.02 and b_-a>.01: B.bloc(r,a,b_,y,y0,-ep,0.)
            y=y1
def mur_p(B,p,q,z0,z1,m,T=(),ep=.24,mi=ENDUIT,t=0):
    r,L=FA.repere(p,q)
    if B.loin: B.nappe(r,0,L,z0,z1,m,t);return r,L
    B.nappe(r,0,L,z0,z1,m,t,'plat',list(T),rangs=(z0,z0+.9));[B.tableau(r,*h,ep,m,t) for h in T]
    if mi: B.nappe(r,ep*.4,L-ep*.4,z0,z1,mi,0,'plat',list(T),rangs=(z0,),dz=-ep,envers=True)
    blocs(B,r,L,z0,z1,T,ep);return r,L
def verr(B,r,q,num=0,t=VE_,p=PIE,plein=False):
    """a steel window with small panes"""
    a,b_,c0,c1=q
    if B.loin: FA.vitre(B,r,a,b_,c0,c1,.03,(num,0));return
    FA.vitre(B,r,a,b_,c0,c1,-.13,(num,0),FA.CLAIR);plein and B.bloc(r,a,b_,c0,c1,-.16,-.12,'zZ');nx=max(2,round((b_-a)/.6));ny=max(2,round((c1-c0)/.55))
    p and (FA._bo(B,r,a-.1,b_+.1,c0-.13,c0,-.03,.09,p,'xXyYZ'),FA._bo(B,r,a-.14,b_+.14,c1,c1+.24,-.03,.05,p,'xXyYZ'))
    [FA._bo(B,r,a+(b_-a)*k/nx-.02,a+(b_-a)*k/nx+.02,c0,c1,-.17,-.09,PE,'xXzZ',t) for k in range(nx+1)];[FA._bo(B,r,a,b_,c0+(c1-c0)*k/ny-.02,c0+(c1-c0)*k/ny+.02,-.17,-.09,PE,'yYzZ',t) for k in range(ny+1)]
def huis(B,r,a0,a1,y0,y1,t=VE_,ep=.24,lampe_=True,s=1):
    """an outside door: frame, open leaf, lantern"""
    if B.loin: return
    for q in((a0-.09,a0,y0,y1+.1),(a1,a1+.09,y0,y1+.1),(a0,a1,y1,y1+.1)): FA._bo(B,r,*q,-ep-.02,.05,PE,'xXyYzZ',t)
    if B.pres:
        w=a1-a0-.04;h=r.a(a0+.03,y0+.02,-ep).ry(math.radians(82));B.boite(h,0,w,0,y1-y0-.04,-.025,.025,PE,'xXyYzZ',t);[B.boite(h,.12,w-.12,p_,q_,.025,.04,PIE,'xXyYZ',0) for p_,q_ in((.18,.95),(1.1,y1-y0-.2))]
        lampe_ and FA.lanterne_mur(B,r,a1+.45,y0+1.75,.9)
def pan(B,A,Bb,D_,t=VE_,ds=PLAF,bord=CREM,prof='onde',ep=.16,cotes_=(1,1),dt=0):
    """one slope of corrugated iron: A, Bb = the eave from left to right seen from outside, D_ above A"""
    A,Bb,D_=u3(A),u3(Bb),u3(D_);L,l=np.linalg.norm(Bb-A),np.linalg.norm(D_-A);r=R(A,(Bb-A)/L,(D_-A)/l);B.nappe(r,0,L,0,l,*TL(OND,t),prof,rangs=(0,l/2));B.bute([r.p(0,0),r.p(L,0),r.p(L,l),r.p(0,l)])
    if B.loin: return r
    B.nappe(r,0,L,0,l,ds,dt,'plat',dz=-.07,envers=True,rangs=(0,3.));B.boite(r,-.02,L+.02,-.04,.05,-ep,.035,PE,'xXyYzZ',bord);[B.boite(r,a,b_,0,l,-ep,.04,PE,'xXyYzZ',bord) for a,b_,c in((-.05,.06,cotes_[0]),(L-.06,L+.05,cotes_[1])) if c]
    if B.pres: B.tube([r.p(-.05,-.10,-.012),r.p(L+.05,-.10,-.012)],.075,PE,8,ACI)
    return r
def pente(B,P,t=VE_,m=OND):
    P=[u3(p) for p in P];x=N3(P[1]-P[0]);n=N3(np.cross(P[1]-P[0],P[2]-P[0]));r=R(P[0],x,np.cross(n,x));B.face(r,[((p-P[0])@r.x,(p-P[0])@r.y,0) for p in P],*TL(m,t));B.bute(P)
def hip(B,R_,z,h,deb=.9,t=VE_):
    """a four-sided roof with a wide edge"""
    x0,x1,y0,y1=R_;x0-=deb;x1+=deb;y0-=deb;y1+=deb;xc,yc=(x0+x1)/2,(y0+y1)/2;e=min(x1-x0,y1-y0)/2;a,b_=((x0+e,yc),(x1-e,yc)) if x1-x0>=y1-y0 else ((xc,y0+e),(xc,y1-e));T_=z+h;C=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)];a,b_=(*a,T_),(*b_,T_);lx=x1-x0>=y1-y0
    F=[[C[0],C[1],b_,a],[C[1],C[2],b_],[C[2],C[3],a,b_],[C[3],C[0],a]] if lx else [[C[0],C[1],a],[C[1],C[2],b_,a],[C[2],C[3],b_],[C[3],C[0],a,b_]]
    for f in F: f=[p for i,p in enumerate(f) if math.dist(p,f[i-1])>.01];pente(B,f,t)
    FA._tri(B,C[::-1],PE,CREM,(0,0,-1))
    if B.loin: return
    [B.barre(u3(C[i])-(0,0,.06),u3(C[(i+1)%4])-(0,0,.06),Z3,.08,.2,PE,CREM,True) for i in range(4)];[B.barre(u3(C[i])+(0,0,.03),u3(p)+(0,0,.03),Z3,.16,.07,PE,ACI,False) for i,p in enumerate((a,b_,b_,a) if lx else (a,a,b_,b_))];math.dist(a,b_)>.1 and B.barre(u3(a)+(0,0,.03),u3(b_)+(0,0,.03),Z3,.2,.08,PE,ACI,True)
def toit2p(B,R_,z,h,deb=.7,t=VE_,mg=BRI,mi=ENDUIT,num=0):
    """two slopes, ridge along x, gables of wall"""
    x0,x1,y0,y1=R_;yc=(y0+y1)/2;w=(y1-y0)/2;p=h/w;zb=z-p*deb;d=deb;pan(B,(x0-d,y0-d,zb),(x1+d,y0-d,zb),(x0-d,yc,z+h));pan(B,(x1+d,y1+d,zb),(x0-d,y1+d,zb),(x1+d,yc,z+h));bx(B,SOL,x0-d,x1+d,yc-.2,yc+.2,z+h-.04,z+h+.06,PE,'xXyYZ',ACI)
    for x,s in((x0,-1),(x1,1)):
        r=R((x,yc,z),(0,s,0),Z3);Q=[(-w,0,0),(w,0,0),(0,h,0)];B.face(r,Q,mg);B.bute([r.p(*q) for q in Q]);B.loin or B.face(r,[(a,b_,-.24) for a,b_,_ in Q[::-1]],mi)
        if not B.loin: FA._bo(B,r,-w-.02,w+.02,-.12,.1,-.02,.09,PIE);FA.vitre(B,r,-.55,.55,h*.22,h*.22+1.1,.02,(num,2));[FA._bo(B,r,*q,.0,.07,PE,'xXyYZ',CREM) for q in((-.62,-.52,h*.22-.06,h*.22+1.16),(.52,.62,h*.22-.06,h*.22+1.16),(-.62,.62,h*.22-.1,h*.22),(-.62,.62,h*.22+1.1,h*.22+1.2),(-.03,.03,h*.22,h*.22+1.1))]
def arc_(a,f,n): Rr=(a*a+f*f)/(2*f);t=math.asin(a/Rr);return [(Rr*math.sin(g),Rr*math.cos(g)-Rr+f) for g in np.linspace(-t,t,n+1)]
def voute(B,P,y0,y1,t,ds=PLAF,dt=0):
    """a barrel of corrugated iron along y; P: points (x, z) from left to right"""
    if B.loin: P=P[::2] if len(P)%2 else P
    for (xa,za),(xb,zb) in zip(P,P[1:]):
        l=math.hypot(xb-xa,zb-za);r=R((xa,y1,za),(0,-1,0),((xb-xa)/l,0,(zb-za)/l));B.nappe(r,0,y1-y0,0,l,*TL(OND,t),'onde',rangs=(0,));B.loin or B.nappe(r,0,y1-y0,0,l,ds,dt,'plat',dz=-.08,envers=True,rangs=(0,));B.bute([r.p(0,0),r.p(y1-y0,0),r.p(y1-y0,l),r.p(0,l)])
def rive(B,P,y,w,h,t=CREM,dz=0.): B.loin or [B.barre((xa,y,za+dz),(xb,y,zb+dz),N3(V3(za-zb,0,xb-xa)),w,h,PE,t,True) for (xa,za),(xb,zb) in zip(P,P[1:])]
def ferme(B,P,y,h=.7,t=VE_):
    """a curved truss under the barrel"""
    if B.loin: return
    n=len(P);O=[u3((x,y,z-.22)) for x,z in P];I=[]
    for i in range(n): a,b_=P[max(0,i-1)],P[min(n-1,i+1)];v=N3(V3(-(b_[1]-a[1]),0,b_[0]-a[0]));I.append(O[i]-v*h)
    for i in range(n-1):
        q=lambda a,b_,w:B.barre(a,b_,(0,1,0),w,w,PE,t,False);q(O[i],O[i+1],.14);q(I[i],I[i+1],.12)
        if B.pres: q(O[i],I[i+1],.055) if i%2 else q(I[i],O[i+1],.055);q(O[i],I[i],.05)
def tympan(B,r,a0,a1,bas,fn,m,t=0,T=(),mi=(ENDUIT,0),prof='plat',ep=.26,n=26):
    """the wall under an arch: fn(a) = its height"""
    m,t=TL(m,t)
    if B.pres: B.nappe(r,a0,a1,bas,fn,m,t,prof,list(T),rangs=(bas,),pas=.8);B.nappe(r,a0,a1,bas,fn,*mi,'plat',list(T),rangs=(bas,),dz=-ep,envers=True,pas=.8)
    E=sorted({round(float(v),4) for v in [*np.linspace(a0,a1,(10 if B.loin else n)+1),*[v for h in T for v in h[:2]]]})
    for a,b_ in zip(E,E[1:]):
        if b_-a<.01: continue
        c=(a+b_)/2;y=bas
        for y0,y1 in sorted((h[2],h[3]) for h in T if h[0]<c<h[1])+[(None,None)]:
            Q=[(a,y),(b_,y),(b_,y0),(a,y0)] if y0 is not None else [(a,y),(b_,y),(b_,fn(b_)),(a,fn(a))]
            if min(Q[2][1],Q[3][1])>y-.001 and max(Q[2][1],Q[3][1])>y+.02:
                B.pres or B.face(r,Q,m,t);B.moyen and B.face(r,[(u,v,-ep) for u,v in Q[::-1]],*mi);W3=[r.p(*k) for k in Q];B.bute(W3);B.bute([r.p(u,v,-ep) for u,v in Q[::-1]])
            y=y1
    B.loin or [B.tableau(r,*h,ep,m,t) for h in T]
def vantaux(B,r,x0,x1,y0,h,w,n,t=VE_,dedans=False,pas=.45):
    """sliding doors, n leaves pushed to each side; dedans: they stay inside the opening"""
    if B.loin: return
    za=(lambda k:-.18-.17*k) if dedans else (lambda k:.20+.17*k);zz=[za(k) for k in range(n)];zl,zh=min(zz)-.1,max(zz)+.1;FA._bo(B,r,(x0 if dedans else x0-w-.3),(x1 if dedans else x1+w+.3),y0+h,y0+h+.26,zl,zh,PE,'xXyYzZ',ACI);dedans and FA._bo(B,r,x0,x1,y0-.02,y0+.02,zl,zh,PE,'Y',ACI)
    for s in(0,1):
        for k in range(n):
            a=(x0+.05+pas*k if dedans else x0-w+.12+pas*k) if s==0 else (x1-.05-pas*k-w if dedans else x1-.12-pas*k);z=zz[k];f=r.a(a,y0,z);B.nappe(f,0,w,.03,h,*TL(OND,t),'onde',rangs=(0,),dz=.02);B.nappe(f,0,w,.03,h,*TL(OND,t),'plat',rangs=(0,),dz=-.02,envers=True)
            for q in((0,.12,0,h),(w-.12,w,0,h),(0,w,h-.14,h),(0,w,0,.14),(0,w,h*.5-.06,h*.5+.06)): FA._bo(B,f,*q,-.05,.05,PE,'xXyYzZ',CREM)
            raies(B,f,.12,w-.12,.16,.34,.055);B.bloc(f,0,w,0,h,-.05,.05)
            if B.pres: [B.boite(f,u-.05,u+.05,h-.02,h+.12,-.03,.03,PE,'xXzZ',FA.T_NOIR) for u in(.4,w-.4)]
def pylone(B,x0,x1,y0,y1,h,m=BRI):
    f='xXyY';bx(B,SOL,x0,x1,y0,y1,0,h,m,f,0,True);bx(B,SOL,x0-.08,x1+.08,y0-.08,y1+.08,0,1.0,PIE,'xXyYZ');bx(B,SOL,x0-.10,x1+.10,y0-.10,y1+.10,h,h+.26,PIE,'xXyYzZ');bx(B,SOL,x0+.18,x1-.18,y0+.18,y1-.18,h+.26,h+.62,PIE,'xXyYZ');B.loin or bx(B,SOL,x0-.05,x1+.05,y0-.05,y1+.05,h-1.5,h-1.2,PIE,'xXyYzZ')
def halo(B,x,y,z): lampe_halle(B,x,y,z);B.lampes.append((x,y,z-1.,(1.5,1.36,1.1),15.,False))
def pilastres(B,r,A,h,m=BRI): B.loin or [(FA._bo(B,r,a-.28,a+.28,.0,h-.35,-.02,.20,m,'xXyYZ'),FA._bo(B,r,a-.34,a+.34,h-.35,h-.12,-.02,.27,PIE,'xXyYzZ')) for a in A]
def soubas(B,r,L,h,T=(),m='ind_beton_use'): FA.soubassement(B,r,L,.0,h,.07,m,[(a,b_) for a,b_,c,_ in T if c<h])
def trait(B,x0,x1,y0,y1,z,t): bx(B,SOL,x0,x1,y0,y1,z-.001,z,PE,'Z',t)

# ---------------------------------------------------------------- formes neuves de l'ecole
def lampe(B,x,y,z,f=1.9,port=11.,bas=False): OV.lampe(B,x,y,z,f*1.15,port+1.,bas)
def decale(P,d):
    """the outline pushed out by d metres (in when d<0); P turns left"""
    o=[]
    for i in range(len(P)):
        a,b_,c=[np.array(P[j%len(P)],float) for j in(i-1,i,i+1)];u,v=(b_-a)/np.linalg.norm(b_-a),(c-b_)/np.linalg.norm(c-b_);n1,n2=np.array((u[1],-u[0])),np.array((v[1],-v[0]));o.append(tuple(b_+(n1+n2)*d/(1+n1@n2)))
    return o
def pan_ard(B,a,b_,c,d,T=(),mi=None,ep=.14,m=FA.ARD):
    """one face of a slate roof: a, b_ the foot, c above b_, d above a; T: holes (u0,u1,w0,w1) in its plane, all at the same height; mi: what one sees from under it"""
    a,b_,c,d=[u3(q) for q in(a,b_,c,d)];L=np.linalg.norm(b_-a);x=(b_-a)/L;y=(d-a)-((d-a)@x)*x;Wd=np.linalg.norm(y);y/=Wd;n=np.cross(x,y);n=n if n[2]>0 else -n;ud=(d-a)@x;uc=(c-a)@x;lo=lambda w:ud*w/Wd;hi=lambda w:L+(uc-L)*w/Wd
    R0=[0.,*([T[0][2],T[0][3]] if T else []),Wd]
    for k,(w0,w1) in enumerate(zip(R0,R0[1:])):
        tr=sorted(t[:2] for t in T) if k==1 and T else [];l,h=max(lo(w0),lo(w1)),min(hi(w0),hi(w1));X=sorted({*[v for t in tr for v in t]});pas=1.8
        if B.pres and mi and h-l>pas: X=sorted({*X,*[float(v) for v in np.linspace(l,h,int((h-l)/pas)+1)[1:-1] if not any(t[0]<v<t[1] for t in tr)]})
        E=[None,*X,None]
        for p,q in zip(E,E[1:]):
            c0=((lo((w0+w1)/2) if p is None else p)+(hi((w0+w1)/2) if q is None else q))/2
            if any(t[0]<c0<t[1] for t in tr): continue
            Q=[(lo(w0) if p is None else p,w0),(hi(w0) if q is None else q,w0),(hi(w1) if q is None else q,w1),(lo(w1) if p is None else p,w1)];Q=[a+x*s+y*w for s,w in Q];Q=[s for i,s in enumerate(Q) if np.linalg.norm(s-Q[i-1])>.01]
            if len(Q)<3: continue
            FA._tri(B,Q,m,0,n);B.bute(Q);mi and not B.loin and FA._tri(B,[s-n*ep for s in Q],mi,0,-n)
def lucarne_o(B,r,u,z,st,num,dep,w=1.15,h=1.5,t=CREM):
    """an open dormer one can look out of; dep(height) = how far in the slope is"""
    q=w/2+.2;f0=lambda a,b_,c,d,e,f,s,m=PIE,tt=0:FA._bo(B,r,u+a,u+b_,c,d,e,f,m,s,tt);zf=z-dep.z0
    if B.loin: f0(-q,q,z-.2,z+h+.2,-dep(zf+h),0,'xXYZ');FA.vitre(B,r,u-w/2,u+w/2,z,z+h,.02,num);return
    pr=dep(zf+h)+.12
    for a,b_ in((-q,-w/2),(w/2,q)): f0(a,b_,z-.25,z+h+.06,-pr,0,'xXzZ');B.pres and f0(a+.03,b_-.03,z,z+h,0,.035,'xXyYZ')
    f0(-q,q,z-.25,z,-pr,.05,'xXYzZ');f0(-w/2,w/2,z+h,z+h+.06,-pr,0,'yzZ');s=dict(st);s['linteau']='';s['bois']=t;FA.fenetre(B,r,(u-w/2,u+w/2,z,z+h),s,num,ep=.12,fausse=not B.pres);B.pres and (FA.vitre(B,r,u-w/2+.05,u+w/2-.05,z+.05,z+h-.05,-.124,num,FA.CLAIR),dos_f(B,r,(u-w/2,u+w/2,z,z+h),t,.13));B.bloc(r,u-q,u+q,z-.25,z,-pr,0);[B.bloc(r,u+a,u+b_,z,z+h,-pr,0) for a,b_ in((-q,-w/2),(w/2,q))]
    y=z+h+.06;f=y+.62;o=q+.16;A=lambda x,yy,zz:r.p(u+x,yy,zz);B.face(r,[(u-q,y,0),(u+q,y,0),(u,f-.06,0)],PE,t)
    for sg in(-1,1): FA._tri(B,[A(sg*o,y-.10,.16),A(0,f,.16),A(0,f,-dep(f-dep.z0)-.06),A(sg*o,y-.10,-dep(y-.1-dep.z0)-.06)],FA.ARD,0,r.x*sg*.6+np.array([0,0,1.]));B.barre(A(sg*o,y-.12,.14),A(0,f-.02,.14),r.z,.05,.13,PE,t,False) if B.pres else None
def dos_f(B,r,q,t,z=.175):
    """the inside face of a window: its frame and bars"""
    a,b_,c,d=q;m=(a+b_)/2;k=(c+d)/2;ma,t=(PIE,0) if t==CREM else (PE,t)
    for s in((a,a+.07,c,d),(b_-.07,b_,c,d),(a+.07,b_-.07,c,c+.08),(a+.07,b_-.07,d-.07,d),(a+.07,b_-.07,k-.03,k+.03),(m-.016,m+.016,c+.08,d-.07)): FA._bo(B,r,*s,-z-.05,-z,ma,'xXyYz',t)
    FA._bo(B,r,a-.05,b_+.05,c-.05,c,-z-.16,-z,ma,'xXyYz',t)
def cl2(B,p,q,z0,z1,m1,m2,portes=(),ep=.14,w=1.15,h=2.2,t=FA.T_BRUN,cadre=True):
    """an inside wall: m1 on the right hand of p->q, m2 on the left; doors at portes"""
    r,L=repere(p,q);T=[(a,a+w,z0,z0+h) for a in portes];K=dict(rangs=tuple(np.arange(z0,z1,.9)),pas=1.2)
    B.nappe(r,0,L,z0,z1,m1,0,'plat',T,**K);B.nappe(r,0,L,z0,z1,m2,0,'plat',T,dz=-ep,envers=True,**K);[B.tableau(r,*t_,ep,m1,0,False) for t_ in T];[B.boite(r,u,v,z0,z1,-ep,0,m1,f) for u,v,f in((0,.01,'x'),(L-.01,L,'X'))];blocs(B,r,L,z0,z1,T,ep)
    if cadre: [huisserie(B,p,q,a,a+w,z0,h,ep,t) for a in portes]
    return r
def bas_mur(B,R_,z,T=(),t=VE_,h=.8,cap=CREM,m=PE):
    t=0 if m!=PE else t
    """a painted band along the four walls of a room, cut at the doors (T: boxes x0,x1,y0,y1), with its rail and skirting"""
    if not B.pres: return
    x0,x1,y0,y1=R_
    for (a,b_),(c,d) in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))):
        L=math.dist((a,b_),(c,d));u=((c-a)/L,(d-b_)/L);n=(-u[1],u[0]);K=[]
        for t_ in T:
            P=[(x-a)*u[0]+(y-b_)*u[1] for x in t_[:2] for y in t_[2:]];Q=[(x-a)*n[0]+(y-b_)*n[1] for x in t_[:2] for y in t_[2:]]
            if min(Q)<.1 and max(Q)>-.1 and max(P)>0 and min(P)<L: K.append((max(0,min(P)),min(L,max(P))))
        r=R((c,d,z),(-u[0],-u[1],0),Z3);s=0.
        for p,q in sorted(K)+[(L,L)]:
            if p-s>.05: A=(L-p,L-s);h and B.boite(r,*A,.12,h,0,.012,m,'Z',t);h and B.boite(r,*A,h,h+.06,0,.03,PIE if cap==CREM else PE,'xXyYZ',0 if cap==CREM else cap);B.boite(r,*A,0,.12,0,.024,PE,'xXYZ',SOMBRE)
            s=max(s,q)
def emmarch(B,r,x0,x1,h,n,z=0.,g=.34,m=PIE):
    """steps in front of a wall (r: its frame, outward = z), and the slope one walks on"""
    for k in range(n): FA._bo(B,r,x0,x1,-.4,h-h*(k+1)/(n+1),z+g*k,z+g*(k+1),m,'xXYZ')
    B.bute([r.p(x0,0,z+g*(n+.6)),r.p(x1,0,z+g*(n+.6)),r.p(x1,h,z-.02),r.p(x0,h,z-.02)]);[B.bute([r.p(x,0,z+g*(n+.6)),r.p(x,h,z),r.p(x,-.2,z)]) for x in(x0,x1)]
def porte_x(B,r,q,st,ep=.24,pas=2,lampe_=True,perron=0.,t=VE_,cote=1):
    """an outside door: stone frame, sill, open leaf, lantern, steps"""
    a,b_,c,d=q
    if B.loin: FA._bo(B,r,a,b_,c,d,0,.02,PE,'Z',t);return
    p=st['pierre'];[FA._bo(B,r,*k,p) for k in((a-.28,a-.09,c,d+.1,-.02,.07),(b_+.09,b_+.28,c,d+.1,-.02,.07),(a-.34,b_+.34,d+.1,d+.36,-.02,.10),(a-.42,b_+.42,d+.36,d+.46,-.02,.18))];FA._bo(B,r,a,b_,c-.45,c+.006,-ep-.02,.05,p,'xXYZ');huis(B,r,a,b_,c,d,t,ep,lampe_)
    if c>.2:
        if perron: FA._bo(B,r,a-.5,b_+.5,-.4,c,0,perron,p,'xXYZ');B.bloc(r,a-.5,b_+.5,-.4,c,0,perron)
        emmarch(B,r,a-.5,b_+.5,c,pas,perron)
def volets(B,r,q,t=VE_):
    if B.loin: return
    a,b_,c,d=q;w=(b_-a)/2
    for x in(a-.13-w,b_+.13): FA._bo(B,r,x,x+w,c,d,.0,.045,PE,'xXyYZ',t);B.pres and [FA._bo(B,r,x+.06,x+w-.06,y,y+.05,.045,.06,PE,'yYZ',t) for y in np.arange(c+.12,d-.1,.16)]
def cheminee_(B,x,y,z0,z1,m=BRI,l=.55,p=.34,n=2):
    bx(B,SOL,x-l,x+l,y-p,y+p,z0,z1,m,'xXyY',0,True);bx(B,SOL,x-l-.08,x+l+.08,y-p-.08,y+p+.08,z1,z1+.14,PIE,'xXyYzZ');B.pres and [B.tour((x+(i-(n-1)/2)*.5,y,z1+.14),[(.13,0),(.11,.42),(.14,.45),(.10,.46)],PE,8,FA.T_BRUN) for i in range(n)]
def pyramide(B,cx,cy,a,z,h,t=CREM,epi=True):
    """a pointed roof of slate on a square, with a small flare"""
    k=[(a,0.),(a*.72,h*.24),(0.,h)]
    for i in range(4):
        n=((0,-1),(1,0),(0,1),(-1,0))[i];d=(-n[1],n[0]);P=lambda w,zz,s:(cx+n[0]*w+d[0]*w*s,cy+n[1]*w+d[1]*w*s,z+zz)
        for (w0,z0),(w1,z1) in zip(k,k[1:]): q=[P(w0,z0,-1),P(w0,z0,1),P(w1,z1,1),P(w1,z1,-1)];FA._tri(B,q if w1 else q[:3],FA.ARD,0,(*n,.4))
        FA._tri(B,[P(a,0,-1),P(a,0,1),(cx,cy,z)],PE,t,(0,0,-1));B.loin or B.barre(u3(P(a,.0,-1)),u3(P(a,.0,1)),Z3,.05,.14,PE,t,True)
    if epi and not B.loin: B.tour((cx,cy,z+h-.12),[(.09,0),(.13,.14),(.04,.24),(.03,1.1),(0,1.2)],PE,8,JAUNE)
def pignon_y(B,R_,z,h,deb=.45,mur=BRI,t=CREM,avant=True,arriere=False,m=FA.ARD):
    """two slopes with the ridge along y; a gable in front (y0)"""
    x0,x1,y0,y1=R_;toit_pente(B,R_,z,h,'y',deb,m,t,(1,1 if arriere else 0))
    for on,p,q in((avant,(x0,y0),(x1,y0)),(arriere,(x1,y1),(x0,y1))):
        if on: r,L=repere(p,q);B.face(r,[(0,z,0),(L,z,0),(L/2,z+h-.12,0)],mur);B.loin or B.face(r,[(L,z,-.2),(0,z,-.2),(L/2,z+h-.12,-.2)],PLAF)

_coul=base.couleurs;CLAIRS={CRB,BRI,ENDUIT,PLAF,W_,'ind_tf_bois',*CR.values()}
def claire(B,*a):
    """29 dec. : channels are damp, streaks, shade (1 = dark), tint. The corners of the windows sit inside the lintels and came out black: on every ind_im_* wall and light material the shade is capped, damp and streaks almost gone"""
    K,C=_coul(B,*a)
    for k,c in C.items():
        if k[1] in CLAIRS or k[1].startswith('ind_im_') or k[1] in(PE,BIT):
            A,E_=c if isinstance(c,(tuple,list)) else (c,None)
            if A is not None and k[1]==BIT: A[...,0]=0.      # la rue est 6 cm sous zero : sans ca elle sort brune et mouillee
            if A is not None: A[...,0]*=.30;A[...,1]*=.15;A[...,2]=np.minimum(A[...,2]*.5,.16)
            if E_ is not None:
                for i in range(3): q=np.median(E_[...,i]);E_[...,i]=np.clip(E_[...,i],q*.6,max(q*2.2,.25*float(E_[...,i].max())))
    return K,C
base.couleurs=claire
def rentre(f):
    """the 'inside' boxes stop 40 cm before the walls: else the outside of the walls is baked black"""
    def g(B): f(B);B.dedans=[(a+.4,b_+.4,c-.4,d-.4,e,h) for a,b_,c,d,e,h in B.dedans]
    return g
