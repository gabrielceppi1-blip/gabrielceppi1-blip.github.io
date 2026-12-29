"""bat_rp.py [noms|herbe] : les constructions des trois reperes -> pret/entrepot_rp_<nom>, pret/rp_kit. RP=aq|ob|ci bash py.sh bat_rp.py …"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/reperes/donnees')
from base_rp import *
import plan_rp as PL,json
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/reperes/';E_=D+'../';rad=math.radians;GR=FA.T_VERT
def mat(n,c,k,fil=None,nor='im_enduit_nor.webp',ar='im_enduit_arm.webp',base_='ind_im_enduit_rp_'):
    m=base_+n;MATL[m]=dict(couleur=c+'_col.webp',relief=nor,rugosite_metal=ar,rugosite=.88,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
_pl=dict(nor='lc_pl_nor.webp',ar='lc_pl_arm.webp');RR,CV,BL=[mat(n,'lc_'+n,2.,'v',**_pl) for n in('rr','cv','bl')];MOU=mat('mou','rp_mou',4.,None,'bo_pie_nor.webp','bo_pie_arm.webp');CU=mat('cu','rp_cuivre',4.);CIEL=mat('ciel','rp_ciel',1.);TOI_=mat('ecran','rp_ecran',1.);CB=mat('cb','lc_cb',3.);TOUF='ind_grille_rp_touffe';MATL[TOUF]=dict(couleur='rp_touffe_col.webp',rugosite=.95,metal=0.,verre=False);COTE[TOUF]=1.;TS=PIB
PIE=mat('ta','rp_taille',3.)
_t=open(E_+'rue/donnees/base27.py',encoding='utf8').read();exec('def colimacon'+_t.split('\ndef colimacon')[1].split('\ndef marches')[0])
_T={}
def fond(n,x,y):
    if not _T: z=np.load(D+'essai/terrain_%s.npz'%PL.SC);_T.update(h=z['z'])
    b=PL.BAT[n];a=rad(b['a']);u=b['u']+x*math.cos(a)-y*math.sin(a);v=b['v']+x*math.sin(a)+y*math.cos(a);i=min(max((u+108)/1.5,0),142.9);j=min(max((v+108)/1.5,0),142.9);p,q=int(i),int(j);f,g=i-p,j-q;h=_T['h'];return float((h[p,q]*(1-f)+h[p+1,q]*f)*(1-g)+(h[p,q+1]*(1-f)+h[p+1,q+1]*f)*g)-b['z']
def fa(B,r,P,m,c=True): B.face(r,[(*p,0) if len(p)==2 else p for p in P],m);c and B.bute([r.p(*(p if len(p)==3 else (*p,0))) for p in P])
def cotes4(B,x0,x1,y0,y1,g,z0,z1,m,c=True):
    """four stone sides, height counted from the ground g (moss at the foot)"""
    for o,x,a,b_ in(((0,y0,g),X3,x0,x1),((0,y1,g),(-1,0,0),-x1,-x0),((x0,0,g),(0,-1,0),-y1,-y0),((x1,0,g),Y3,y0,y1)): B.face(R(o,x,Z3),[(a,z0,0),(b_,z0,0),(b_,z1,0),(a,z1,0)],m)
    c and B.bloc(SOL,x0,x1,y0,y1,g+z0,g+z1,'xXyY')
def touffe(B,x,y,z,s=.5,a=0.):
    if B.loin: return
    for k in((0,90) if B.pres else (0,)):
        c,q=math.cos(rad(a+k))*s*.6,math.sin(rad(a+k))*s*.6;P=np.array([(x-c,y-q,z),(x+c,y+q,z),(x+c,y+q,z+s),(x-c,y-q,z+s)]);U_=np.array([(0,1),(1,1),(1,0),(0,0)],float);N=np.array([(0,0,1.)]*4);B.tri(TOUF,P,N,U_,0);B.tri(TOUF,P[::-1],N,U_[::-1],0)
def gros(B,c,s,yaw,rx=0.,ry=0.,m=None,q_=None):
    """a big fallen block, turned and tilted; s: full size"""
    cy,sy=math.cos(rad(yaw)),math.sin(rad(yaw));M=np.array([[cy,-sy,0],[sy,cy,0],[0,0,1.]])@np.array([[1,0,0],[0,math.cos(rad(rx)),-math.sin(rad(rx))],[0,math.sin(rad(rx)),math.cos(rad(rx))]])@np.array([[math.cos(rad(ry)),0,math.sin(rad(ry))],[0,1,0],[-math.sin(rad(ry)),0,math.cos(rad(ry))]]);M=M if q_ is None else q_[1]@M;c=u3(c) if q_ is None else q_[0]+q_[1]@u3(c);X,Y,Z=M.T;x,y,z=[v/2 for v in s];p=lambda a,b_,d:c+X*a*x+Y*b_*y+Z*d*z
    for o,e,f,w,h in((p(-1,-1,1),X,Y,s[0],s[1]),(p(1,-1,-1),-X,Y,s[0],s[1]),(p(-1,-1,-1),X,Z,s[0],s[2]),(p(1,1,-1),-X,Z,s[0],s[2]),(p(1,-1,-1),Y,Z,s[1],s[2]),(p(-1,1,-1),-Y,Z,s[1],s[2])): fa(B,R(o,e,f),[(0,0),(w,0),(w,h),(0,h)],m or TS)
def pyr(B,cx,cy,a,z,h,m,b_=None):
    b_=b_ or a;K=[(cx-a,cy-b_,z),(cx+a,cy-b_,z),(cx+a,cy+b_,z),(cx-a,cy+b_,z)]
    for i in range(4):
        p,q=u3(K[i]),u3(K[(i+1)%4]);s=u3((cx,cy,z+h));n=N3(np.cross(q-p,s-p));e=N3(q-p);f=np.cross(n,e);k=COTE.get(m,1);P=[p,q,s];B.tri(m,np.array(P),n,np.array([((v-p)@e/k,-(v-p)@f/k) for v in P]),0);B.bute(P)
    B.loin or quad(B,[u3(q)-(0,0,.02) for q in K],(0,0,-1),BH)
# ================================================================ 1. L'AQUEDUC
XT,HP,PAS,UA=PL.XT,.9,PL.PAS,PL.UA;AR=(PAS-2.6)/2;ZS=XT-1.15-AR;Y_=1.4;YI=.85
def aqueduc(B):
    rg=np.random.default_rng(3);n=12 if B.pres else 8 if B.moyen else 5;xp=[UA+PAS*i for i in range(PL.NBAIES+1)];xf=52.2;F0,F1=R((0,-Y_,0),X3,Z3),R((0,Y_,0),(-1,0,0),Z3)
    def deux(P,m,c=True,d=0.):          # the same outline on both sides
        fa(B,R((0,-Y_-d,0),X3,Z3),P,m,c);fa(B,R((0,Y_+d,0),(-1,0,0),Z3),[(-x,z) for x,z in P[::-1]],m,c)
    runs=[];deb=-63.05
    # les piles
    for i,x in enumerate(xp[:-1]):
        g=min(fond('aqueduc',x+a,b_) for a in(-1.6,1.6) for b_ in(-1.9,1.9));gm=max(fond('aqueduc',x+a,b_) for a in(-1.6,1.6) for b_ in(-1.9,1.9));hb=3.6 if ZS-g>6 else 0
        if i==0: g=PL.ZT-1.;hb=0
        if hb: cotes4(B,x-1.6,x+1.6,-1.95,1.95,g,-1.,hb,MOU);bx(B,SOL,x-1.72,x+1.72,-2.07,2.07,g+hb,g+hb+.24,PIE,'xXyYzZ' if not B.loin else 'xXyYZ')
        cotes4(B,x-1.3,x+1.3,-Y_-.12,Y_+.12,g,hb+.2 if hb else -1.,ZS-g if hb else min(ZS-g,3.95),TS if hb else MOU);hb or ZS-g>3.95 and cotes4(B,x-1.3,x+1.3,-Y_-.12,Y_+.12,g,3.95,ZS-g,TS)
        bx(B,SOL,x-1.48,x+1.48,-Y_-.3,Y_+.3,ZS-.16,ZS+.16,PIE,'xXyYzZ' if not B.loin else 'xXyY');deux([(x-1.3,ZS),(x+1.3,ZS),(x+1.3,XT+HP),(x-1.3,XT+HP)],TS)
        if not B.loin and 0<i: [bx(B,SOL,x-.6,x+.6,*q,ZS+.16,XT-.2,TS,'xXyY') for q in((-Y_-.24,-Y_),(Y_,Y_+.24))]
    # les arches
    for i in range(PL.NBAIES):
        xm=xp[i]+PAS/2;A=[(xm-AR*math.cos(math.pi*k/n),ZS+AR*math.sin(math.pi*k/n)) for k in range(n+1)];E=[(xm-(AR+.62)*math.cos(math.pi*k/n),ZS+(AR+.62)*math.sin(math.pi*k/n)) for k in range(n+1)];ks=range(n)
        if i in PL.CASS: a,b_=[max(1,round(v*n/12)) for v in PL.CASS[i]];ks=[*range(a),*range(n-b_,n)]
        for k in ks:
            (xa,za),(xb,zb)=A[k],A[k+1];nn=N3((xm-(xa+xb)/2,0,ZS-(za+zb)/2));quad(B,[(xa,-Y_-.07,za),(xb,-Y_-.07,zb),(xb,Y_+.07,zb),(xa,Y_+.07,za)],nn,TS,bute=True);deux([(xa,za),(xb,zb),(xb,XT+HP),(xa,XT+HP)],TS)
            j=(E[k],E[k+1]);deux([A[k],A[k+1],j[1],j[0]],PIE,False,.07)
            if B.pres: [quad(B,[(j[0][0],y0,j[0][1]),(j[1][0],y0,j[1][1]),(j[1][0],y1,j[1][1]),(j[0][0],y1,j[0][1])],-nn,PIE) for y0,y1 in((-Y_-.07,-Y_),(Y_,Y_+.07))]
        if i in PL.CASS:
            xa,za=A[a];xb,zb=A[n-b_];runs.append((deb,xa));deb=xb
            for x,z,s in((xa,za,1),(xb,zb,-1)):
                r=R((x,-Y_ if s>0 else Y_,0),(0,s,0),Z3);fa(B,r,[(0,z),(2*Y_,z),(2*Y_,XT+HP),(2*Y_-(Y_-YI),XT+HP),(2*Y_-(Y_-YI),XT)] ,TS) if 0 else [fa(B,r,q,TS) for q in([(0,z),(2*Y_,z),(2*Y_,XT),(0,XT)],[(0,XT),(Y_-YI,XT),(Y_-YI,XT+HP),(0,XT+HP)],[(Y_+YI,XT),(2*Y_,XT),(2*Y_,XT+HP),(Y_+YI,XT+HP)])]
                if not B.loin:          # les pierres arrachees
                    for y,zz,l,w,h in((-1.05,z+.35,.55,.62,.5),(.1,z+.28,.85,.9,.46),(1.0,z+.5,.4,.7,.55),(-.45,z+.95,.35,.8,.42),(.75,z+1.02,.6,.66,.4),(-1.12,XT-.1,.42,.5,.6),(1.13,XT+.25,.6,.5,.5)):
                        if zz+h/2<XT-.08 or abs(y)>1.: gros(B,(x+s*l/2-s*.05,y,zz),(l,w,h),rg.uniform(-6,6),0,0,TS if rg.random()<.6 else PIE)
    # l'about : une grosse culee, et les deux murs qui tiennent le talus
    x=xp[-1]-1.3;g=fond('aqueduc',x-1.,0);[bx(B,SOL,x,xf,*q,2.,XT+HP,TS,'xXyY',0,True) for q in((-2.7,-YI),(YI,2.7))];cotes4(B,x,xf-.02,-YI,YI,XT,-9.,-.02,TS);bx(B,SOL,x-.1,xf+.12,-2.8,-YI+.02,XT+HP,XT+HP+.16,PIE,'xXyYzZ');bx(B,SOL,x-.1,xf+.12,YI-.02,2.8,XT+HP,XT+HP+.16,PIE,'xXyYzZ');runs.append((deb,xf));deux([(x,ZS-.5),(x+.01,ZS-.5),(x+.01,XT),(x,XT)],TS,False)
    # le canal : fond de terre, murets, chaperon, corniche
    for xa,xb in runs:
        k=max(1,round((xb-xa)/6));X_=[xa+(xb-xa)*i/k for i in range(k+1)]
        for p,q in zip(X_,X_[1:]): quad(B,[(p,-YI,XT),(q,-YI,XT),(q,YI,XT),(p,YI,XT)],Z3,TER if not B.loin else TS,bute=True)
        for s in(-1,1):
            r=R((0,s*YI,0),(1 if s>0 else -1,0,0),Z3);a,b_=(xa,xb) if s>0 else (-xb,-xa);fa(B,r,[(a,XT),(b_,XT),(b_,XT+HP),(a,XT+HP)],TS)
            xe=min(xb,xp[-1]-1.4);bx(B,SOL,xa,xe,*sorted((s*(YI-.05),s*(Y_+.07))),XT+HP,XT+HP+.13,PIE,'xXyYzZ' if not B.loin else 'yYZ',0,True)
            if not B.loin: bx(B,SOL,xa+.02,xe,*sorted((s*Y_,s*(Y_+.17))),XT-.22,XT-.02,PIE,'xXyYzZ')
        if not B.loin:
            for _ in range(int((xb-xa)*(.9 if B.pres else .35))):
                x=rg.uniform(xa+.3,xb-.5);h=rg.random()<.3;touffe(B,x,rg.choice([-1,1])*(1.12 if h else rg.uniform(.6,.78)),XT+(HP+.12 if h else -.02),rg.uniform(.22,.42),rg.uniform(0,180))
    # les planches au-dessus des trous
    for (_,xa),(xb,_) in zip(runs,runs[1:]):
        xa-=.45;xb+=.45;B.bute([(xa,-.72,XT+.05),(xb,-.72,XT+.05),(xb,.72,XT+.05),(xa,.72,XT+.05)]);B.bute([(xa,.72,XT-.1),(xb,.72,XT-.1),(xb,-.72,XT-.1),(xa,-.72,XT-.1)]);[B.barre((xa,y,XT-.10),(xb,y,XT-.10),Z3,.16,.2,POU,0,True) for y in(-.5,.5)]
        if not B.pres: quad(B,[(xa,-.72,XT+.05),(xb,-.72,XT+.05),(xb,.72,XT+.05),(xa,.72,XT+.05)],Z3,PLA);continue
        x=xa+.12
        while x<xb-.1:
            l=rg.uniform(.2,.28);v=rg.uniform(-.02,.02)
            if rg.random()>.07 or x<xa+1 or x>xb-1: B.barre((x+v,-.74-rg.uniform(0,.1),XT+.025),(x-v,.74+rg.uniform(0,.1),XT+.025),Z3,l,.05,PLA if rg.random()>.3 else POU,0,True)
            x+=l+.025
def tour(B):
    zc,zt,a,b_=XT-PL.ZT,XT-PL.ZT+3.7,3.2,2.7;C=(0.,0.);ab=[(1.0,2.1,zc+.95,zt-.55),(4.3,5.4,zc+.95,zt-.55)]
    To=dict(S=((-a,-a),(a,-a)),E=((a,-a),(a,a)),N=((a,a),(-a,a)),W=((-a,a),(-a,-a)));TT=dict(S=ab+[(2.9,3.5,2.6,4.2),(2.9,3.5,5.9,7.5)],E=[(2.35,4.05,zc,zc+2.5)],N=ab+[(2.5,3.9,0,2.5),(2.9,3.5,5.2,6.8)],W=ab+[(2.9,3.5,4.2,5.8)])
    for k,(p,q) in To.items():
        T=TT[k];r,L=mur_p(B,p,q,-1.2,zt,TS,T,.5,CB);rm=R(r.p(0,0,.015),r.x,r.y)
        if not B.loin: [B.face(rm,[(x0,0,0),(x1,0,0),(x1,3.2,0),(x0,3.2,0)],MOU) for x0,x1 in(((.55,2.24),(4.16,L-.55)) if k=='N' else ((.55,L-.55),))]
        for t in T:
            if B.loin: FA_(B,r,*t,0,.02,'ind_noir','Z');continue
            l=.24 if t[1]-t[0]>1.2 else .15;[FA_(B,r,*z,-.52,.08,PIE,'xXyYzZ') for z in((t[0]-l,t[0],t[2],t[3]+l),(t[1],t[1]+l,t[2],t[3]+l),(t[0],t[1],t[3],t[3]+l))];t[2]>1 and t[1]-t[0]<1.2 and FA_(B,r,t[0]-l-.05,t[1]+l+.05,t[2]-.14,t[2],-.5,.13,PIE,'xXyYzZ')
        if B.loin: continue
        for x in((-.0,.6),(L-.6,L)): FA_(B,r,*x,-1.2,6.2,0,.34,TS,'xXyYZ');B.face(R(r.p(x[0],6.2,.34),r.x,N3(u3(r.p(0,.7,-.34))-u3(r.p(0,0,0)))),[(0,0,0),(.6,0,0),(.6,.78,0),(0,.78,0)],PIE)
        for z in((zc-.42,) if k!='E' else ())+(zt-.14,): FA_(B,r,-.09,L+.09,z,z+.2,0,.11,PIE,'xXyYzZ')
        B.pres and [FA_(B,r,x-.13,x+.13,zt+.06,zt+.34,.0,.3,PIE,'xXyYZ') for x in np.linspace(.4,L-.4,7)]
        if k=='N': lampion(B,r,4.6,1.95)
    pyr(B,0,0,3.68,zt+.34,3.1,TUI)
    if B.loin: return
    dalle_poly(B,rect(-b_,b_,-b_,b_),0,.3,(),m=DL,mb=TS);bx(B,SOL,-.72,.72,2.6,3.26,-.6,.0,PIE,'YZ',0,True);bx(B,SOL,2.6,3.3,-.82,.82,zc-.3,zc,PIE,'Z',0,True);s=115;e=1010;colimacon(B,C,.22,2.62,[(s,0),(e,zc),(e+150,zc)],m=PIE,mb=TS,noyau=(0,zc+1.05),marche=.17)
    fo=lambda g:2.72/max(abs(math.cos(rad(g))),abs(math.sin(rad(g))));P=lambda g,r_:(r_*math.cos(rad(g)),r_*math.sin(rad(g)))
    for k in range(4):
        g0=45+90*k;G=[g0+v for v in(-30,-15,0,15,30)]
        for u,v in zip(G,G[1:]): quad(B,[(*P(u,2.6),zc),(*P(u,fo(u)),zc),(*P(v,fo(v)),zc),(*P(v,2.6),zc)],Z3,PIE,bute=True);quad(B,[(*P(u,2.6),zc-.2),(*P(u,fo(u)),zc-.2),(*P(v,fo(v)),zc-.2),(*P(v,2.6),zc-.2)],(0,0,-1),TS,bute=True)
    garde_b(B,[(*P(e+152,.25),zc),(*P(e+152,2.55),zc)]);[ba(B,(-2.8,y,zt-.1),(2.8,y,zt-.1),.2,.26) for y in(-1.3,1.3)];lampe(B,0,1.3,zt-.25,1.4,8.);B.dedans.append((-a,-a,a,a,0,zt));[B.lampes.append((*P(g,1.9),z,(.95,.82,.62),5.5,False)) for g,z in((150,2.2),(330,4.4),(120,6.6))]
def blocs(B):
    f=lambda x,y:fond('blocs',x,y)
    # la clef de voute tombee d'une piece : on passe dessous
    c=u3((5.8,4.1,min(f(5.8,4.1),f(2.,3.2),f(9.6,5.))));t=rad(14);M=np.array([[math.cos(t),-math.sin(t),0],[math.sin(t),math.cos(t),0],[0,0,1.]]);G=np.linspace(-68,68,9 if not B.loin else 4);za=AR*math.cos(rad(68))+.25;T=lambda x,y,z:c+M@u3((x,y,z));P=lambda g,r_,y:T(r_*math.sin(rad(g)),y,r_*math.cos(rad(g))-za);w=1.35
    for g,h in zip(G,G[1:]):
        o=M@u3((math.sin(rad((g+h)/2)),0,math.cos(rad((g+h)/2))));quad(B,[P(g,AR,-w),P(h,AR,-w),P(h,AR,w),P(g,AR,w)],-o,TS,bute=True);quad(B,[P(g,AR+1.05,-w),P(h,AR+1.05,-w),P(h,AR+1.05,w),P(g,AR+1.05,w)],o,TS,bute=True)
        for s in(-1,1): quad(B,[P(g,AR,s*w),P(h,AR,s*w),P(h,AR+1.05,s*w),P(g,AR+1.05,s*w)],M@u3((0,s,0)),PIE,bute=True)
    for g,s in((-68,-1),(68,1)): quad(B,[P(g,AR,-w),P(g,AR,w),P(g,AR+1.05,w),P(g,AR+1.05,-w)],M@u3((s*math.cos(rad(68)),0,-math.sin(rad(68)))),TS,bute=True)
    # un morceau de canal couche sur le cote, puis les gros blocs, du plus gros au plus petit en s'eloignant
    q=(u3((-6.2,-3.3,f(-6.2,-3.3)+1.2)),np.array([[math.cos(rad(-24)),-math.sin(rad(-24)),0],[math.sin(rad(-24)),math.cos(rad(-24)),0],[0,0,1.]])@np.array([[1,0,0],[0,math.cos(rad(82)),-math.sin(rad(82))],[0,math.sin(rad(82)),math.cos(rad(82))]]));[gros(B,*v,0,0,0,m,q) for v,m in((((0,0,-.35),(3.6,2.8,.7)),TS),(((0,-1.12,.42),(3.6,.55,.85)),PIE),(((0,1.12,.42),(3.6,.55,.85)),PIE))]
    for x,y,s,yaw,rx,ry,m in((-5.0,1.6,(2.6,1.9,1.7),12,6,-9,TS),(3.1,-2.6,(2.3,2.0,1.5),-28,-10,6,TS),(8.6,-1.2,(2.0,1.5,1.35),40,7,12,PIE),(-2.2,4.9,(1.9,1.4,1.2),64,-9,5,TS),(-8.6,3.6,(1.6,1.3,1.1),20,12,-6,PIE),(1.0,1.9,(1.5,1.2,.9),-50,5,14,PIE),(9.6,-4.6,(1.4,1.1,.9),15,-14,4,TS),(-1.6,-4.6,(1.2,1.0,.8),35,8,-12,PIE)): gros(B,(x,y,f(x,y)+s[2]*.5-.28),s,yaw,rx,ry,m)
    if B.pres:
        rg=np.random.default_rng(12)
        for _ in range(26): g=rg.uniform(0,6.28);x,y=8.6*math.cos(g)*rg.uniform(.3,1),5.*math.sin(g)*rg.uniform(.4,1)+.4;s=rg.uniform(.22,.5);gros(B,(x,y,f(x,y)+s*.2),(s*1.4,s,s*.8),rg.uniform(0,180),rg.uniform(-15,15),rg.uniform(-15,15),PIE if rg.random()<.5 else TS)
# ================================================================ 2. L'OBSERVATOIRE
RE,RI,NF=6.4,5.92,32;ZB_,ZD=4.0,6.75
def rmur(B,z0,z1,T,me,mi):
    A=lambda i:2*math.pi*i/NF;P=lambda a,r_,z:(r_*math.cos(a),r_*math.sin(a),z)
    for i in range(NF):
        h=T.get(i)
        for a,b_ in([(z0,z1)] if not h else [q for q in((z0,h[0]),(h[1],z1)) if q[1]-q[0]>.01]):
            for ra,s,m in((RE,1,me),(RI,-1,mi)):
                if B.loin and s<0: continue
                Q=[(A(i),a),(A(i+1),a),(A(i+1),b_),(A(i),b_)][::s];k=COTE.get(m,1);V=[P(t,ra,z) for t,z in Q];B.tri(m,np.array(V),np.array([(s*math.cos(t),s*math.sin(t),0.) for t,_ in Q]),np.array([(t*RE/k,-z/k) for t,z in Q]),0);B.bute(V)
        if h and not B.loin:
            for j,s in((i,1),(i+1,-1)):
                if T.get((i-1 if s>0 else i+1)%NF)!=h: t=A(j);quad(B,[P(t,RI,h[0]),P(t,RE,h[0]),P(t,RE,h[1]),P(t,RI,h[1])],(-s*math.sin(t),s*math.cos(t),0),PIE,bute=True)
            for z,s in((h[0],1),(h[1],-1)): quad(B,[P(A(i),RI,z),P(A(i),RE,z),P(A(i+1),RE,z),P(A(i+1),RI,z)],(0,0,s),PIE,bute=True)
def bague(B,r0,r1,z0,z1,m,f='eihb',n=NF,g0=0,c=False):
    A=[rad(g0)+2*math.pi*i/n for i in range(n+1)]
    for a,b_ in zip(A,A[1:]):
        P=lambda t,r_,z:(r_*math.cos(t),r_*math.sin(t),z);o=((a+b_)/2);u=(math.cos(o),math.sin(o),0)
        if 'e' in f: quad(B,[P(a,r1,z0),P(b_,r1,z0),P(b_,r1,z1),P(a,r1,z1)],u,m,bute=c)
        if 'h' in f: quad(B,[P(a,r0,z1),P(a,r1,z1),P(b_,r1,z1),P(b_,r0,z1)],Z3,m,bute=c)
        if 'b' in f and not B.loin: quad(B,[P(a,r0,z0),P(a,r1,z0),P(b_,r1,z0),P(b_,r0,z0)],(0,0,-1),m,bute=c)
def garde_fer(B,P,h=1.,t=GR,pas=1.6):
    P=[u3(p) for p in P];up=u3((0,0,h))
    for a,b_ in zip(P,P[1:]):
        B.bute_barre(a+up,b_+up,.05);B.bute_barre(a+up*.5,b_+up*.5,.05);B.barre(a+up,b_+up,Z3,.07,.06,PE,t,False)
        if B.loin: continue
        [B.barre(a+up*q,b_+up*q,Z3,.03,.04,PE,t,False) for q in((.12,.5) if B.pres else (.5,))];k=max(1,round(np.linalg.norm(b_-a)/pas));[B.barre(a+(b_-a)*i/k,a+(b_-a)*i/k+up,X3,.05,.05,PE,t,False) for i in range(k)]
        if B.pres: n=max(1,round(np.linalg.norm(b_-a)/.2));[B.barre(a+(b_-a)*(i+.5)/n+up*.12,a+(b_-a)*(i+.5)/n+up,X3,.018,.018,PE,t,False) for i in range(n)]
def rotonde(B):
    P=lambda g,r_,z:(r_*math.cos(rad(g)),r_*math.sin(rad(g)),z);F=360/NF;zt=ZD;D1={22:(.0,2.75),23:(.0,2.75)};W1={i:(1.05,3.15) for i in(3,7,11,15,19,27,31)};D2={9:(ZB_,ZB_+2.3),10:(ZB_,ZB_+2.3)};W2={i:(4.95,6.15) for i in(1,5,14,18,22,26,29)}
    rmur(B,-1.2,ZB_,{**D1,**W1},TS,CB);rmur(B,ZB_,zt,{**D2,**W2},CB,CB);bague(B,RE-.02,RE+.16,-1.2,.62,PIE,'eh')
    for i,(a,b_) in {**W1,**W2}.items():
        r,L=FA.repere(P(i*F,RE,0)[:2],P(i*F+F,RE,0)[:2])
        if B.loin: FA_(B,r,.12,L-.12,a,b_,.0,.02,'ind_noir','Z');continue
        verr(B,r,(.1,L-.1,a,b_),i,GR,PIE)
    for z,e in((ZB_-.34,.12),(zt-.3,.16)): bague(B,RE-.02,RE+e,z,z+.3,PIE)
    # le balcon : dalle de pierre sur consoles
    bague(B,RI,7.95,ZB_-.2,ZB_,PIE,'ehb',c=True);garde_fer(B,[P(i*F,7.82,ZB_) for i in range(NF+1)])
    if not B.loin:
        for i in range(0,NF,2):
            r=R(P(i*F,RE,0),P(i*F,1.,0),Z3)
            if i in(22,24): pass
            FA_(B,r,0,1.25,ZB_-.42,ZB_-.2,-.13,.13,PIE,'xXyYzZ');B.pres and FA_(B,r,0,.7,ZB_-.8,ZB_-.42,-.11,.11,PIE,'xXyYzZ')
    # la grande porte (vers l'allee) et la porte du balcon
    if not B.loin:
        for i,s,h,m in((22,0,2.7,BL),(23,1,2.7,BL),(9,0,2.25,BL),(10,1,2.25,BL)):
            z=0 if h>2.5 else ZB_;g=(i if s==0 else i+1)*F;q=u3(P(g,RI+.05,z));d=u3(P(g+(28 if s==0 else -28),-1.,0));r=R(q,d,Z3);FA_(B,r,0,1.12,.03,h,-.03,.03,m,'xXyYzZ');B.bloc(r,0,1.12,.03,h,-.03,.03);B.pres and [FA_(B,r,.08,1.04,y,y+.12,.03,.05,PE,'xXyYZ',CREM) for y in(.25,h/2,h-.3)]
        r,L=FA.repere(P(22*F,RE,0)[:2],P(24*F,RE,0)[:2]);ens(B,r.a(0,0,.06),'obs',L/2,3.06,2.1,.06);[FA.lanterne_mur(B,r.a(0,0,.05),x,2.2,1.2,7.) for x in(-.42,L+.42)]
    # la coupole de cuivre, fendue : tranches paralleles a la fente
    R0=6.62;zc=zt+.12;bague(B,RE-.5,R0+.12,zt,zt+.26,PE if 0 else CU,'ehb');nt,ny=(20,7) if B.pres else (14,5) if B.moyen else (9,3);yb=.98;S0=math.asin(yb/R0);TH=[math.pi*i/nt for i in range(nt+1)];kf=max(1,round(nt*.60));PS=[S0+(math.pi/2-S0)*i/ny for i in range(ny+1)]
    q=lambda t,p,r_=R0:np.array([r_*math.cos(p)*math.cos(t),r_*math.sin(p),zc+r_*math.cos(p)*math.sin(t)])
    def peau(t0,t1,p0,p1):
        K=[(t0,p0),(t1,p0),(t1,p1),(t0,p1)];V=[q(*k) for k in K];N=[N3(v-(0,0,zc)) for v in V];o=[0,1,2,3] if np.cross(V[1]-V[0],V[2]-V[0])@N[0]>0 else [3,2,1,0]
        if np.linalg.norm(np.cross(V[1]-V[0],V[2]-V[0]))+np.linalg.norm(np.cross(V[2]-V[0],V[3]-V[0]))<1e-5: return
        U_=np.array([(t*R0/4,p*R0/4) for t,p in K])[:,::-1];B.tri(CU,np.array(V)[o],np.array(N)[o],U_[o],0);B.bute([V[i] for i in o])
        if not B.loin: B.tri(BH,np.array([v-n*.14 for v,n in zip(V,N)])[o[::-1]],-np.array(N)[o[::-1]],np.array([(k[0]*3,k[1]*3) for k in K])[o[::-1]],0)
    for i in range(nt):
        for s in(-1,1): [peau(TH[i],TH[i+1],s*PS[j],s*PS[j+1]) for j in range(ny)]
        if i>=kf: peau(TH[i],TH[i+1],-S0,S0)
    for s in(-1,1):
        for i in range(kf): B.barre(q(TH[i],s*S0,R0+.03),q(TH[i+1],s*S0,R0+.03),N3(q((TH[i]+TH[i+1])/2,s*S0)-(0,0,zc)),.14,.34,PE,GR,True)
        for i in range(kf):      # les volets ouverts, ranges de chaque cote
            for j in((S0+.03,S0+.18),): K=[q(TH[i],s*j[0],R0+.13),q(TH[i+1],s*j[0],R0+.13),q(TH[i+1],s*j[1],R0+.13),q(TH[i],s*j[1],R0+.13)];n=N3(K[0]+K[2]-(0,0,2*zc));B.tri(CU,np.array(K if np.cross(K[1]-K[0],K[2]-K[0])@n>0 else K[::-1]),n,np.array([(0,0),(.3,0),(.3,.25),(0,.25)]),0)
    B.barre(q(TH[kf],-S0,R0+.03),q(TH[kf],S0,R0+.03),N3(q(TH[kf],0)-(0,0,zc)),.16,.3,PE,GR,True)
    # la lunette
    e=rad(47);d=u3((math.cos(e),0,math.sin(e)));pv=u3((0,0,6.55));a,b_=pv-d*2.0,pv+d*8.35;ns=18 if B.pres else 10 if B.moyen else 7;T=lambda s0,s1,ra,t:B.tube([pv+d*s0,pv+d*s1],ra,PE,ns,t)
    [B.tube([pv+d*s0,pv+d*s1],ra,CRW,ns) for s0,s1,ra in((-2.0,4.2,.44),(4.2,8.1,.50))];B.bute_barre(a,b_,.45)
    def disque(p,ra,n,m,t=0): u=N3(np.cross(n,(0,1,0)));v=np.cross(n,u);A=[2*math.pi*i/ns for i in range(ns)];B.tri(m,np.array([p+(u*math.cos(x)+v*math.sin(x))*ra for x in A]),n,np.array([(math.cos(x),math.sin(x)) for x in A]),t)
    disque(pv+d*8.36,.5,d,PE,CREM);disque(pv+d*8.375,.44,d,'ind_noir');T(7.75,8.36,.58,DORE)
    if not B.loin:
        [T(s,s+.16,r_,DORE) for s,r_ in((-1.95,.49),(-.55,.52),(.5,.52),(4.1,.55),(6.1,.54))];disque(pv-d*2.0,.44,-d,PE,DORE);T(-2.5,-1.95,.16,FA.T_NOIR);T(-2.75,-2.5,.1,DORE);n=N3(np.cross(d,(0,1,0)));o=-n*.62 if (-n)[2]>0 else n*.62;B.tube([pv-d*1.5+o,pv+d*1.0+o],.09,PE,8,DORE);[B.barre(pv+d*s,pv+d*s+o,(0,1,0),.05,.05,PE,GR) for s in(-1.,.6)]
        for s in(-1,1): FA_(B,R((0,s*.62,0),X3 if s<0 else (-1,0,0),Z3),-.3,.3,5.2,6.9,-.09,.09,PE,'xXyYzZ',GR);B.tube([(0,s*.7,6.55),(0,s*.45,6.55)],.2,PE,10,DORE)
    B.tour((0,0,ZB_),[(.95,0),(.95,.2),(.75,.28),(.7,1.1),(.85,1.2),(.85,1.32),(0,1.32)],PE,14 if B.pres else 8,GR);B.bloc(SOL,-.7,.7,-.7,.7,ZB_,ZB_+1.3)
    if B.loin: return
    # dedans : sol de pierre, gros pilier, plancher, escalier qui suit le mur
    N_=lambda g0,g1:[g0+(g1-g0)*i/max(1,round((g1-g0)/F)) for i in range(max(1,round((g1-g0)/F))+1)]
    def sect(g0,g1,r0,r1,z,ep,m,mb):
        for a_,b2 in zip(N_(g0,g1),N_(g0,g1)[1:]): quad(B,[P(a_,r0,z),P(a_,r1,z),P(b2,r1,z),P(b2,r0,z)],Z3,m,bute=True);ep and quad(B,[P(a_,r0,z-ep),P(a_,r1,z-ep),P(b2,r1,z-ep),P(b2,r0,z-ep)],(0,0,-1),mb,bute=True)
    r1=RI+.03;sect(0,360,0.,3.,.06,0,DL,DL);sect(0,360,3.,r1,.06,0,DL,DL);sect(247.5,270,RI,RE+.02,.06,0,PIE,PIE);sect(101.25,123.75,RI-.02,RE+.05,ZB_+.004,0,PIE,PIE);bague(B,0.,.85,.06,.42,PIE,'eh',12);bague(B,0.,.85,3.3,3.74,PIE,'eb',12);[cyl(B,0,0,RI-.035,.06,1.05,CV,NF,0,{i:9. for i in(22,23)},True,False)];bague(B,RI-.1,RI,1.05,1.10,POU,'h');B.bloc(SOL,-.55,.55,-.55,.55,0,3.8);cyl(B,0,0,.61,.4,3.4,TS,12,0,{},False,False)
    A0,AH,A1=290.,326.,415.;RS=4.3;sect(0,360,0.,RS,ZB_,.24,PLA,BH);sect(A1,360+AH,RS,r1,ZB_,.24,PLA,BH);colimacon(B,(0.,0.),RS,r1-.04,[(A0,.06),(A1,ZB_)],m=PLA,mb=BH,noyau=(-.4,-.39),marche=.18)
    H_=lambda g:.06+(ZB_-.06)*(g-A0)/(A1-A0);garde_fer(B,[P(g,RS+.05,H_(g)) for g in np.linspace(A0+8,AH-2,6)],.95,GR);garde_fer(B,[P(g,RS+.02,ZB_) for g in np.linspace(AH,A1,8)],1.,GR);garde_fer(B,[P(AH,RS+.02,ZB_),P(AH,r1-.1,ZB_)],1.,GR)
    for g in range(0,360,30): ba(B,P(g,.6,ZB_-.36),P(g,RS+(1.5 if not AH-10<(g if g>200 else g+360)<A1+5 else 0),ZB_-.36),.16,.22)
    # quatre cartes du ciel au mur, entre les fenetres
    for k,i in enumerate((9,13,17,21)):
        g=(i+.5)*F-2;o=u3(P(g,RI-.12,0));r=R(o,(math.sin(rad(g)),-math.cos(rad(g)),0),Z3);FA_(B,r,-.62,.62,1.0,3.2,-.06,-.01,POU,'xXyYZ');B.tri(CIEL,np.array([r.p(*v) for v in((-.55,1.08,.0),(.55,1.08,.0),(.55,3.12,.0),(-.55,3.12,.0))]),r.z,np.array([(k/4+.002,.995),((k+1)/4-.002,.995),((k+1)/4-.002,.005),(k/4+.002,.005)]),0)
    B.dedans.append((-RI,-RI,RI,RI,0,zt+2));[lampe(B,*P(g,2.6,ZB_-.34),1.3,8.) for g in(110,230)];lampe(B,-3.4,2.4,zt+1.9,1.2,8.)
def maison(B):
    X,Y,ze,h=3.4,2.7,2.75,2.9;zr=ze+h;N_=dict(S=((-X,-Y),(X,-Y)),E=((X,-Y),(X,Y)),N=((X,Y),(-X,Y)),W=((-X,Y),(-X,-Y)));TT=dict(S=[(1.2,2.3,.95,2.15),(4.4,5.5,.95,2.15)],E=[(2.1,3.3,.95,2.15)],N=[(2.7,3.95,0,2.3),(4.9,5.9,.95,2.15)],W=[(2.2,3.2,3.35,4.4)])
    for k,(p,q) in N_.items():
        T=[t for t in TT[k] if t[3]<ze];r,L=mur_p(B,p,q,-1.,ze,TS,T,.36,CB)
        for i,t in enumerate(T):
            if t[2]>.5: fe(B,r,t,i,True,True)
            elif B.loin: FA_(B,r,*t,0,.02,BL,'Z')
            else: [FA_(B,r,*z,-.38,.09,PIE,'xXyYzZ') for z in((t[0]-.2,t[0],0,t[3]+.22),(t[1],t[1]+.2,0,t[3]+.22),(t[0],t[1],t[3],t[3]+.22))];v=R(r.p(t[1],.03,-.3),N3(r.x*.35-r.z*.94),r.y);FA_(B,v,0,1.2,0,2.25,-.03,.03,BL,'xXyYzZ');B.bloc(v,0,1.2,0,2.25,-.03,.03);lampion(B,r,t[0]-.75,1.8);FA_(B,r,t[0],t[1],-.05,.03,-.36,.2,PIE,'xXYZ')
        if k in 'EW':
            G_=[(0,ze,0),(L,ze,0),(L/2,zr,0)];B.face(r,G_,TS);B.bute([r.p(*g) for g in G_]);B.loin or B.face(r,[(a,b_,-.36) for a,b_,_ in G_[::-1]],CB)
            if k=='W': fe(B,r.a(0,0,.02),TT['W'][0],3,True,False) if not B.loin else None
    d=.6;zb=ze-h/Y*d;x0,x1=-X-.5,X+.5
    for s in(-1,1): a,b_,c,e=(x0,s*(Y+d),zb),(x1,s*(Y+d),zb),(x1,0,zr+.04),(x0,0,zr+.04);pan_ard(B,*((a,b_,c,e) if s<0 else (b_,a,e,c)),(),BH,.13,TUI)
    B.loin or [B.barre((x,s*(Y+d),zb-.03),(x,0,zr-.02),X3,.06,.24,PE,GR,True) for s in(-1,1) for x in(x0,x1)];B.barre((x0,0,zr+.08),(x1,0,zr+.08),Z3,.24,.12,TUI,0,True)
    bx(B,SOL,1.75,2.65,-1.55,-.75,ze-.2,zr+.75,BRI,'xXyYZ',0,True);bx(B,SOL,1.66,2.74,-1.64,-.66,zr+.75,zr+.9,PIE,'xXyYzZ')
    if B.loin: return
    [B.tour((x,-1.15,zr+.9),[(.15,0),(.12,.35),(0,.36)],PE,8,OXY) for x in(1.98,2.42)];dalle_poly(B,rect(-X+.3,X-.3,-Y+.3,Y-.3),.06,.2,(),m=PLA,mb=BH);[ba(B,(x,-Y+.2,ze),(x,Y-.2,ze),.18,.22) for x in(-1.7,0.,1.7)];ba(B,(x0+.2,0,zr-.2),(x1-.2,0,zr-.2),.16,.2)
    bx(B,SOL,1.6,2.8,-Y+.36,-1.6,.06,1.15,BRI,'xXyYZ',0,True);bx(B,SOL,1.5,2.9,-Y+.36,-1.5,1.15,1.28,POU,'xXyYzZ');bx(B,SOL,1.85,2.55,-1.62,-1.57,.12,.8,'ind_noir','Y');bx(B,SOL,-2.95,-2.4,-1.5,.4,.72,.78,PLA,'xXyYzZ',0,True);[bx(B,SOL,x-.03,x+.03,y-.03,y+.03,.06,.72,POU,'xXyY') for x in(-2.9,-2.46) for y in(-1.44,.34)];B.dedans.append((-X,-Y,X,Y,0,ze+1));lampe(B,0,0,ze-.1,1.4,8.)
def terrasse(B):
    f=lambda a:(12.4*math.cos(rad(a)),12.4*math.sin(rad(a)))
    for a0,a1 in((146,226),(238,292)):
        n=round((a1-a0)/8);G=[a0+(a1-a0)*i/n for i in range(n+1)]
        for a,b_ in zip(G,G[1:]):
            p,q=u3((*f(a),0)),u3((*f(b_),0));o=N3(p+q);k=lambda v,e,z:v+N3(v)*e+u3((0,0,z))
            for e,s in((.24,1),(-.24,-1)): quad(B,[k(p,e,-1.4),k(q,e,-1.4),k(q,e,.62),k(p,e,.62)],o*s,TS,bute=True)
            quad(B,[k(p,-.31,.76),k(q,-.31,.76),k(q,.31,.76),k(p,.31,.76)],Z3,PIE,bute=True)
            if not B.loin: [quad(B,[k(p,e,.62),k(q,e,.62),k(q,e,.76),k(p,e,.76)],o*s,PIE) for e,s in((.31,1),(-.31,-1))];[quad(B,[k(p,e0,.62),k(q,e0,.62),k(q,e1,.62),k(p,e1,.62)],(0,0,-1),PIE) for e0,e1 in((.24,.31),(-.31,-.24))]
        for a in(a0-1.2,a1+1.2): x,y=f(a);bx(B,SOL,x-.36,x+.36,y-.36,y+.36,-1.4,1.05,TS,'xXyY',0,True);bx(B,SOL,x-.45,x+.45,y-.45,y+.45,1.05,1.2,PIE,'xXyYzZ')
# ================================================================ 3. LE CINEMA
def ecran(B):
    z0,z1,Y=3.,11.,8.;r=R((-.06,Y,0),(0,-1,0),Z3);K=8 if B.pres else 4 if B.moyen else 1
    for i in range(K): x0,x1=2*Y*i/K,2*Y*(i+1)/K;B.tri(TOI_,np.array([r.p(*v) for v in((x0,z0,.0),(x1,z0,.0),(x1,z1,.0),(x0,z1,.0))]),r.z,np.array([(i/K,1),((i+1)/K,1),((i+1)/K,0),(i/K,0)],float),0)
    bx(B,SOL,-.05,.12,-Y,Y,z0,z1,BH,'XyYzZ');B.bloc(SOL,-.06,.12,-Y,Y,z0,z1,'xXyYzZ')
    for q in((-Y-.3,Y+.3,z0-.34,z0),(-Y-.3,Y+.3,z1,z1+.3),(-Y-.3,-Y,z0,z1),(Y,Y+.3,z0,z1)): bx(B,SOL,-.24,.22,*q,PE,'xXyYzZ',FA.T_NOIR,True)
    PY=(-7.4,-3.7,0.,3.7,7.4)
    for y in PY:
        pot(B,.36,y,-1.,z1+.1,.32);pot(B,4.4,y,-1.,.25,.5,PIE)
        if not B.loin: ba(B,(4.4,y,.2),(.5,y,8.6),.24,.26,None,0,Y3);ba(B,(.4,y,4.2),(2.4,y,4.2),.16,.2)
        bx(B,SOL,-.05,.8,y-.4,y+.4,-1.,.22,PIE,'xXyYZ',0,True)
    if not B.loin:
        for a,b_ in zip(PY,PY[1:]): B.pres and ba(B,(.45,a,4.),(.45,b_,8.4),.1,.2,None,0,X3)
        [ba(B,(.5,-Y,z),(.5,Y,z),.14,.22) for z in(3.6,6.6)]
    zc=9.9;ya,yb=-1.35,.15          # la passerelle et ses trois volees, la 1re part de y = -7,4
    def plancher(x0,x1,y0,y1,z): dalle_poly(B,rect(x0,x1,y0,y1),z,.12,(),pas=3.4,m=PLA,mb=BH);B.loin or [ba(B,(x0,y,z-.2),(x1,y,z-.2),.12,.16) for y in np.arange(y0+.2,y1,1.9)]
    plancher(.15,1.85,-Y,Y,zc);plancher(1.95,4.55,ya,yb,3.3);plancher(1.95,4.55,-8.55,-7.1,6.6);plancher(1.85,4.55,ya,yb,zc)
    LA,LB_=2.6,3.92;V_=5.75;escal(B,(LB_,-7.1,0),(0,1),V_,3.3,1.14,(1,1));escal(B,(LA,ya,3.3),(0,-1),V_,3.3,1.14,(1,1));escal(B,(LB_,-7.1,6.6),(0,1),V_,3.3,1.14,(1,1))
    for x,y in((4.5,ya+.05),(4.5,yb-.05),(2.0,yb-.05),(4.5,-8.5),(2.,-8.5)): pot(B,x,y,-1.,zc-.1 if y>-3 else 6.5,.2)
    if B.loin: return
    garde_b(B,[(1.8,yb,zc),(1.8,Y-.05,zc)],1.02);garde_b(B,[(1.8,-Y+.05,zc),(1.8,ya-.02,zc)],1.02);[garde_b(B,[(.2,y,zc),(1.8,y,zc)],1.02) for y in(-Y+.05,Y-.05)];garde_b(B,[(1.95,yb-.03,zc),(4.5,yb-.03,zc),(4.5,ya,zc)],1.02);garde_b(B,[(2.,yb-.03,3.3),(4.5,yb-.03,3.3),(4.5,ya+.9,3.3)],1.);garde_b(B,[(2.,-7.2,6.6),(2.,-8.5,6.6),(4.5,-8.5,6.6),(4.5,-7.2,6.6)],1.)
    for y in(-5.2,0.,5.2): B.tube([(.2,y,z1+.28),(-.6,y,z1+.75),(-1.2,y,z1+.5)],.035,PE,5,FA.T_NOIR);B.tour((-1.25,y,z1+.2),[(.24,0),(.22,.08),(.08,.3),(0,.32)],PE,9,GR)
def hutte(B,X,Y,ze,h,m,TT,k_toit,deb=.55):
    """a small wooden hut, ridge along y; TT: holes by side"""
    N_=dict(S=((-X,-Y),(X,-Y)),E=((X,-Y),(X,Y)),N=((X,Y),(-X,Y)),W=((-X,Y),(-X,-Y)));RP_={};zr=ze+h;bx(B,SOL,-X-.04,X+.04,-Y-.04,Y+.04,-.7,.05,PIB,'xXyY')
    for k,(p,q) in N_.items():
        r,L=mur_p(B,p,q,0.,ze,m,TT.get(k,[]),.12,BH);RP_[k]=(r,L);B.loin or [FA_(B,r,x-.07,x+.07,0,ze,0,.05,PE,'xXZ',CREM) for x in(.07,L-.07)]
        if k in 'SN': G_=[(0,ze,0),(L,ze,0),(L/2,zr,0)];B.face(r,G_,m);B.bute([r.p(*g) for g in G_]);B.loin or B.face(r,[(a,b_,-.12) for a,b_,_ in G_[::-1]],BH)
    zb=ze-h/X*deb;y0,y1=-Y-.55,Y+.55
    for s in(-1,1): a,b_,c,e=(s*(X+deb),y0,zb),(s*(X+deb),y1,zb),(0,y1,zr+.03),(0,y0,zr+.03);pan_ard(B,*((a,b_,c,e) if s>0 else (b_,a,e,c)),(),BH,.1,k_toit);B.loin or [B.barre((s*(X+deb),y,zb-.03),(0,y,zr-.02),Y3,.05,.2,PE,CREM,True) for y in(y0,y1)]
    B.loin or (B.barre((0,y0,zr+.07),(0,y1,zr+.07),Z3,.2,.07,PE,GR,True),dalle_poly(B,rect(-X+.1,X-.1,-Y+.1,Y-.1),.06,.12,(),m=PLA,mb=BH),B.dedans.append((-X,-Y,X,Y,0,ze+.6)),lampe(B,0,0,ze-.05,1.2,7.));return RP_
def cabine(B):
    Q=hutte(B,2.3,2.,2.75,1.5,BL,dict(E=[(1.3,2.7,1.45,2.25)],N=[(1.7,2.9,0,2.3)],W=[(1.4,2.6,1.1,2.1)]),TAV)
    if B.loin: return
    r,L=Q['E'];cad(B,r,(1.3,2.7,1.45,2.25),.12,-.14,.08,CREM,True);v=R(r.p(1.25,2.33,.08),r.x,N3(r.z*.8+r.y*.6));FA_(B,v,0,1.5,0,.82,0,.05,BL,'xXyYzZ');ens(B,r,'proj',L/2,2.78,1.9,.06);r,L=Q['N'];cad(B,r,(1.7,2.9,0,2.3),.13,-.14,.08,CREM);FA_(B,R(r.p(1.7,.03,.09)-r.x*1.16-r.x*.15,r.x,r.y),0,1.15,0,2.25,0,.05,CV,'xXyYZ');lampion(B,r,3.4,1.9);r,L=Q['W'];verr(B,r,(1.4,2.6,1.1,2.1),2,CREM,None);cad(B,r,(1.4,2.6,1.1,2.1),.12,-.05,.07,CREM,True)
    # le projecteur
    for s,q in((-.35,-.4),(-.35,.4),(.45,0)): B.barre((.75+s,q,.06),(.75,0,1.15),X3,.07,.07,PE,FA.T_NOIR)
    bx(B,SOL,.35,1.2,-.2,.2,1.15,1.72,PE,'xXyYzZ',GR);B.tube([(1.2,0,1.72-.22),(1.62,0,1.72-.2)],.11,PE,12,DORE);B.bloc(SOL,.3,1.3,-.35,.35,.06,1.7)
    for x,z in((.5,2.02),(1.05,2.08)): B.tube([(x,-.05,z),(x,.05,z)],.29,PE,16 if B.pres else 9,FA.T_ACIER);B.tri(PE,np.array([(x+.29*math.cos(a),-.052,z+.29*math.sin(a)) for a in np.arange(0,6.2,math.pi/8)]),(0,-1,0),np.zeros((16,2)),FA.T_ACIER);B.tri(PE,np.array([(x+.29*math.cos(a),.052,z+.29*math.sin(a)) for a in np.arange(0,6.2,math.pi/8)[::-1]]),(0,1,0),np.zeros((16,2)),FA.T_ACIER)
    for z in(.9,1.5,2.0): bx(B,SOL,-1.3,1.2,-1.86,-1.5,z,z+.05,PLA,'xXyYzZ');[B.tour((x,-1.68,z+.05),[(.16,0),(.16,.06),(0,.06)],PE,10,(DORE,FA.T_ACIER,ROU)[i%3]) for i,x in enumerate(np.arange(-1.1,1.1,.42))]
def buvette(B):
    Q=hutte(B,2.3,3.8,2.7,1.45,RR,dict(E=[(.9,5.5,1.05,2.3)],N=[(1.7,2.95,0,2.3)],W=[(2.4,3.6,1.1,2.1),(4.8,6.,1.1,2.1)]),TOI,.6)
    r,L=Q['E'];FA.store(B,r,.6,5.8,2.5,ROU,CREM,1.35,.55)
    if B.loin: return
    ens(B,r.a(0,0,.12),'buv',3.2,2.98,3.,.06);cad(B,r,(.9,5.5,1.05,2.3),.12,-.14,.07,CREM);FA_(B,r,.75,5.65,.97,1.05,-.42,.38,PLA,'xXyYzZ');B.bloc(r,.75,5.65,.97,1.05,-.42,.38);r2,L=Q['N'];cad(B,r2,(1.7,2.95,0,2.3),.13,-.14,.08,CREM);FA_(B,R(r2.p(1.7,.03,.09)-r2.x*1.35,r2.x,r2.y),0,1.2,0,2.25,0,.05,CV,'xXyYZ');lampion(B,r2,3.5,1.9);r3,L=Q['W'];[(verr(B,r3,t,i,CREM,None),cad(B,r3,t,.12,-.05,.07,CREM,True)) for i,t in enumerate(((2.4,3.6,1.1,2.1),(4.8,6.,1.1,2.1)))]
    for z in(.95,1.5,2.05): bx(B,SOL,-2.16,-1.8,-3.6,-1.6,z,z+.05,PLA,'xXyYzZ');[B.tour((-1.98,y,z+.05),[(.05,0),(.05,.17),(.02,.24),(.02,.3),(0,.3)],PE,7,(GR,OXY,DORE,CREM)[i%4]) for i,y in enumerate(np.arange(-3.5,-1.65,.17 if B.pres else .5))]
    bx(B,SOL,.7,1.5,-3.6,-2.9,.06,1.0,PE,'xXyYZ',CREM,True);bx(B,SOL,.75,1.45,-3.55,-2.95,1.,1.55,'ind_im_enduit_rp_dal','xXyYZ');bx(B,SOL,-2.14,-1.45,1.75,2.75,.06,.95,PE,'xXyYZ',ROU,True)
    for k,y in enumerate((-2.4,-1.,.4)): B.tour((3.2,y,0.),[(.05,-.1),(.05,.62),(.19,.64),(.19,.7),(0,.7)],PE,10,ROU if k%2 else CREM)
def entree(B):
    """ticket booth, barrier, tall sign, two lengths of fence ; the lane is y = 0"""
    c=(0.,4.5);h=1.05;To=dict(S=((-h,c[1]-h),(h,c[1]-h)),E=((h,c[1]-h),(h,c[1]+h)),N=((h,c[1]+h),(-h,c[1]+h)),W=((-h,c[1]+h),(-h,c[1]-h)));TT=dict(S=[(.45,1.65,1.05,2.05)],W=[(.45,1.65,1.05,2.05)],E=[(.5,1.6,0,2.15)])
    for k,(p,q) in To.items():
        r,L=mur_p(B,p,q,-.6,2.6,RR,TT.get(k,[]),.1,BH)
        if B.loin: continue
        [FA_(B,r,x-.06,x+.06,0,2.6,0,.05,PE,'xXZ',CREM) for x in(.06,L-.06)]
        for t in TT.get(k,[]): cad(B,r,t,.1,-.12,.07,CREM,t[2]>.5);t[2]>.5 and FA_(B,r,t[0]-.1,t[1]+.1,.98,1.05,-.25,.3,PLA,'xXyYzZ')
    pyr(B,*c,1.6,2.6,1.35,TOI);B.loin or (B.tour((*c,3.9),[(.12,0),(.12,.1),(.05,.2),(.09,.32),(0,.45)],PE,8,DORE),dalle_poly(B,rect(-h+.08,h-.08,c[1]-h+.08,c[1]+h-.08),.05,.1,(),m=PLA,mb=BH),lampe(B,*c,2.5,1.,5.),B.dedans.append((-h,c[1]-h,h,c[1]+h,0,2.6)))
    # la barriere levee
    x=-.2;pot(B,x,2.75,-.6,1.1,.24,PE,GR);p,q=u3((x,3.1,1.0)),N3((0,-math.cos(rad(62)),math.sin(rad(62))));N=9 if not B.loin else 3;[B.barre(p+q*5.4*i/N,p+q*5.4*(i+1)/N,X3,.1,.12,PE,ROU if i%2 else CREM,True) for i in range(N)];bx(B,SOL,x-.16,x+.16,2.95,3.4,.72,1.12,PE,'xXyYzZ',FA.T_NOIR)
    # la grande enseigne, des deux cotes de la route
    y0,y1=-9.8,-3.;[pot(B,-.6,y,-1.2,8.6,.34) for y in(y0,y1)];ba(B,(-.6,y0,3.5),(-.6,y1,3.5),.2,.26);bx(B,SOL,-.86,-.34,y0-.5,y1+.5,5.55,7.35,PE,'xXyYzZ',ROU,True);bx(B,SOL,-.76,-.44,y0+.2,y1-.2,4.45,5.45,PE,'xXyYzZ',CREM,True);[bx(B,SOL,-.6-.5,-.1,y-.5,y+.5,-1.2,.35,PIE,'xXyYZ',0,True) for y in(y0,y1)]
    for s,o in((-1,-.86),(1,-.34)):
        r=R((o,(y0+y1)/2,0),(0,s,0),Z3)
        if B.loin: B.face(r.a(0,0,.02),[(-3.6,5.7,0),(3.6,5.7,0),(3.6,7.2,0),(-3.6,7.2,0)],TOI_) if 0 else None;continue
        lettre(B,r,'cine',0,6.45,7.3,.03);lettre(B,r.a(0,0,-.1),'soir',0,4.95,6.1,.03)
        if B.pres: [B.tour(u3(r.p(x,z,.05)),[(.0,-.06),(.06,0),(0,.06)],PE,6,DORE) for x in np.linspace(-3.75,3.75,16) for z in(5.63,7.27)];[B.lampes.append((*r.p(x,6.4,1.),(1.2,.95,.6),6.,False)) for x in(0,)]
    # la cloture, qui suit le terrain
    for A in((3.4+3.,3.4+20.),(-10.8,-24.)):
        n=round(abs(A[1]-A[0])/2.2);P=[(-1.2,A[0]+(A[1]-A[0])*i/n) for i in range(n+1)];Q=[u3((x,y,fond('entree',x,y))) for x,y in P];[pot(B,p[0],p[1],-0.6+p[2],p[2]+1.1,.13,None,0,False) for p in Q]
        for a,b_ in zip(Q,Q[1:]): [B.barre(a+(0,0,z),b_+(0,0,z),Z3,.05,.15,CRW,0,True) for z in((.35,.65,.95) if not B.loin else (.8,))];B.bute([a,b_,b_+(0,0,1.05),a+(0,0,1.05)]);B.bute([a+(0,0,1.05),b_+(0,0,1.05),b_,a])
def poteau(B):
    B.tube([(0,0,-.4),(0,0,1.35)],.05,PE,8 if B.pres else 5,GR);B.tour((0,0,-.02),[(.2,-.2),(.2,.06),(.06,.12),(0,.12)],PE,8,FA.T_ACIER);B.bloc(SOL,-.08,.08,-.08,.08,0,1.4)
    for s in(-1,1):
        bx(B,SOL,*sorted((s*.06,s*.32)),-.09,.09,.98,1.34,PE,'xXyYzZ',CREM)
        if B.pres: [bx(B,SOL,s*.19-.09,s*.19+.09,y-.004,y+.004,1.06+.05*k,1.08+.05*k,PE,'yYz',FA.T_NOIR) for k in range(5) for y in(-.092,.092)]
KIT=dict(rp_poteau=poteau)
def herbe(B):
    """the real ground, for the viewer only"""
    z=np.load(D+'essai/terrain_%s.npz'%PL.SC);u,v,h,t,g,r_=[z[k] for k in 'uvztgr'];MATL['ind_rp_grav']=dict(couleur='bo_cour_col.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_rp_grav']=5.2
    for i in range(u.shape[0]-1):
        for j in range(u.shape[1]-1): I_=((i,j),(i+1,j),(i+1,j+1),(i,j+1));m=lambda A:np.mean([A[k] for k in I_]);quad(B,[(u[k],v[k],h[k]) for k in I_],Z3,'ind_rp_grav' if m(r_)<2.4 or m(g)>105 else TER if m(t)>120 else 'ind_herbe2')
TOUS=dict(aq=dict(aqueduc=aqueduc,tour=tour,blocs=blocs),ob=dict(rotonde=rotonde,maison=maison,terrasse=terrasse),ci=dict(ecran=ecran,cabine=cabine,buvette=buvette,entree=entree))[PL.SC]
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or [*TOUS,*(['kit'] if PL.SC=='ci' else []),'herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('rp_kit' if n=='kit' else 'entrepot_rp_'+n+('_'+PL.SC if n=='herbe' else ''))
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_rp_'+n+('_'+PL.SC if n=='herbe' else ''),rentre(TOUS.get(n,herbe)),2 if n=='herbe' else 8)
            MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{k:[sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']] for k,a in P_.assets.items()},'col',[a['col']['n'] for a in P_.assets.values()][:4],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-700:],flush=True)
