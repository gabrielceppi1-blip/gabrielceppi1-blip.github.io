# neuf_br.py (29 dec.) : murs, fenetres, portes et toits de l'acierie, avec le kit du chef (batir). Trois couleurs : brique, pierre creme, rouge oxyde (le fer). Execute par bat_br.py.
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees');import facade as FA,kiti as _ki,kit31 as _k31,base as _ba
ROX,PIE,BRI,GRS,ARD=3,FA.PIERRE,FA.ROUGE_B,FA.GRES,FA.ARD;_bo,_tri=FA._bo,FA._tri;ENT,SAU,OCB,PLF='ind_im_enduit','ind_im_sauge','ind_im_ocre','ind_im_plafond';VER=_ki.VE
_k31.MATS31.update(FA.MATN);[COTE.setdefault(m_,2.) for m_ in(ENT,SAU,OCB,PLF)];COTE.setdefault(ARD,1.)
_k31.NEUVES.update({MQ:BRI,'ind_brique':BRI,MC:ENT,'ind_brique_claire':ENT,YL:RG,OT:RG,CI:BW,BT:CT,VT:CT})
ENS='ind_signes_b29';_k31.MATS31[ENS]=dict(couleur='br_enseigne_col.webp',rugosite=.8,metal=0.,verre=False);COTE[ENS]=1.;_ba.SANS=tuple(_ba.SANS)+(ENS,)
def ens(B,r,x,y,w,k=0,z=.14):
    h=w/8;_bo(B,r,x-w/2-.07,x+w/2+.07,y-h/2-.07,y+h/2+.07,0,z-.015,PE,'xXyYZ',ROX);B.face(r,[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],ENS,0,uv=np.array([(.002,.498+.5*k),(.998,.498+.5*k),(.998,.002+.5*k),(.002,.002+.5*k)]))
LUT=np.arange(64.);LUT[1]=LUT[9]=ROX;LUT[4]=8      # jaune et orange -> rouge oxyde, bleu -> creme
_co=_ba.couleurs;PROPRE={PIE:(.45,.3),BRI:(.6,.45),ENT:(.6,.3)}
def _coul(B,*a,**k):
    K,C=_co(B,*a,**k)
    for q,v in C.items():
        f=PROPRE.get(q[1])
        if f: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]=A[...,0]*f[0];A[...,1]=A[...,1]*f[1];A[...,2]=A[...,2]*.85
    return K,C
_ba.couleurs=_coul
import kit_br as _kbr;_sg0=_kbr.sg;_kbr.sg=lambda B,r,k,*a,**q:None if k in('brumal','nordal','marnac','iso','nom') else _sg0(B,r,k,*a,**q)      # plus de vieux noms a moitie effaces sur les tuyaux
def teinte(f):
    def g(B):
        f(B)
        for (l,m),v in B.T.items():
            if m in(PE,TO):
                for i,A in enumerate(v): A=np.array(A);A[...,8]=LUT[np.clip(np.round(A[...,8]),0,63).astype(int)];v[i]=A
    return g
S_BR=dict(FA.STYLES['rouge'],bois=ROX,linteau='arc',carreaux=2,corniche=PIE,bandeau=(),chaine=False)
S_PI=dict(FA.STYLES['pierre'],bois=ROX,linteau='cle',carreaux=2,corniche=PIE,bandeau=())
def dedans_(r,lg,ep): return R(r.p(lg,0,-ep),-r.x,r.y,-r.z)
def poly(B,r,P,z,m,inv=False):
    a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1]));P=P if (a>0)!=inv else P[::-1];B.face(r,[(x,y,z) for x,y in P],m);B.bute([r.p(x,y,z) for x,y in P])
def fen(B,r,q,st,num=(0,1),ouv=False,ep=.3):
    """an iron window with small panes, seen from both sides; ouv: no glass, one shoots through"""
    a0,a1,b0,b1=q;t=st['bois'];p=st['pierre'];w,h=a1-a0,b1-b0;z=-.17;e=.06
    if not ouv: B.bloc(r,a0,a1,b0,b1,z-.03,z+.03,'zZ')
    if B.loin: FA.vitre(B,r,a0,a1,b0,b1,.02,num);return
    _bo(B,r,a0-.12,a1+.12,b0-.14,b0,-.04,.10,p);_bo(B,r,a0-.06,a1+.06,b0-.05,b0,-ep-.10,-ep+.05,p,'xXyYz');FA.linteau(B,r,q,st)
    if B.moyen: ouv or B.face(r,[(a0,b0,z),(a1,b0,z),(a1,b1,z),(a0,b1,z)],VER);return
    b=lambda x0,x1,y0,y1,z0=z-.05,z1=z+.05,f='xXyYzZ':_bo(B,r,x0,x1,y0,y1,z0,z1,PE,f,t)
    b(a0,a0+e,b0,b1);b(a1-e,a1,b0,b1);b(a0,a1,b1-e,b1);b(a0,a1,b0,b0+e*.6)
    if ouv: [b(x-.03,x+.03,b0,b1) for x in np.linspace(a0,a1,max(1,round(w/1.5))+1)[1:-1]];return
    nx,ny=max(2,round(w/.5)),max(2,round(h/.55));X=np.linspace(a0+e,a1-e,nx+1);Y=np.linspace(b0+e*.6,b1-e,ny+1)
    [b(x-.014,x+.014,Y[0],Y[-1],z-.02,z+.02,'xXzZ') for x in X[1:-1]];[b(X[0],X[-1],y-.014,y+.014,z-.02,z+.02,'yYzZ') for y in Y[1:-1]];B.face(r,[(X[0],Y[0],z),(X[-1],Y[0],z),(X[-1],Y[-1],z),(X[0],Y[-1],z)],VER)
def baie(B,r,xc,w,y0,ys,st,mi=None,ep=.3,plein=False,num=(3,2),dy=1.05):
    """a great round-headed bay: stone ring, iron bars. plein: laid on a full wall (closed attic), glass that shows rooms"""
    R_=w/2;top=ys+R_;n=18 if B.pres else 8;p=st['pierre'];A=[(xc-R_*math.cos(math.pi*i/n),ys+R_*math.sin(math.pi*i/n)) for i in range(n+1)];O=[(xc-(R_+.42)*math.cos(math.pi*i/n),ys+(R_+.42)*math.sin(math.pi*i/n)) for i in range(n+1)];C=r.p(xc,ys,0);Yt=lambda x:ys+math.sqrt(max(0.,R_*R_-(x-xc)**2))
    if B.loin: FA.vitre(B,r,xc-R_*.93,xc+R_*.93,y0,ys+R_*.62,.03,num);return
    z=.035 if plein else -.17
    for (x,y),(x2,y2),(u,v),(u2,v2) in zip(A,A[1:],O,O[1:]):
        if not plein:
            B.face(r,[(x,y,0),(x2,y2,0),(x2,top,0),(x,top,0)],st['mur']);B.face(r,[(x2,y2,-ep),(x,y,-ep),(x,top,-ep),(x2,top,-ep)],mi or st['mur'])
            quad(B,[r.p(x,y,.10),r.p(x2,y2,.10),r.p(x2,y2,-ep),r.p(x,y,-ep)],C-r.p((x+x2)/2,(y+y2)/2,0),p)
        B.face(r,[(x,y,.12),(x2,y2,.12),(u2,v2,.12),(u,v,.12)],p);quad(B,[r.p(u,v,.12),r.p(u2,v2,.12),r.p(u2,v2,0),r.p(u,v,0)],r.p((u+u2)/2,(v+v2)/2,0)-C,p);plein and quad(B,[r.p(x,y,.12),r.p(x2,y2,.12),r.p(x2,y2,0),r.p(x,y,0)],C-r.p((x+x2)/2,(y+y2)/2,0),p)
    _bo(B,r,xc-.2,xc+.2,top-.04,top+.60,0,.2,p)
    for a,b in((xc-R_-.42,xc-R_),(xc+R_,xc+R_+.42)): _bo(B,r,a,b,y0,ys-.2,0,.10,p);_bo(B,r,a-.06,b+.06,ys-.2,ys+.02,0,.17,p)
    _bo(B,r,xc-R_-.52,xc+R_+.52,y0-.22,y0,-.05,.20,p);nx=max(2,round(w/1.05));X=np.linspace(xc-R_,xc+R_,nx+1)
    for i,(x,x2) in enumerate(zip(X,X[1:])):
        if plein: P=[(x,y0),(x2,y0),(x2,Yt(x2)),((x+x2)/2,Yt((x+x2)/2)),(x,Yt(x))];U=np.array([((q[0]-xc)/4.+num[0]+.5,num[1]+.12+(q[1]-y0)/3.2*.5) for q in P]);B.face(r,[(*q,z) for q in P],FA.PIECE,0,uv=U)
        else: B.face(r,[(x,y0,z),(x2,y0,z),(x2,Yt(x2),z),((x+x2)/2,Yt((x+x2)/2),z),(x,Yt(x),z)],VER)
    [_bo(B,r,x-.035,x+.035,y0,Yt(x),z-.05,z+.05,PE,'xXzZ',ROX) for x in X[1:-1]]
    if B.pres:
        for y in np.arange(y0+dy,top-.3,dy): h=R_ if y<=ys else math.sqrt(R_*R_-(y-ys)**2);_bo(B,r,xc-h,xc+h,y-.025,y+.025,z-.04,z+.04,PE,'yYzZ',ROX)
        B.tube([r.p(x,y,z) for x,y in A],.05,PE,6,ROX)
    plein or B.bloc(r,xc-R_,xc+R_,y0,top,z-.04,z+.04,'zZ')
def cadre(B,r,w,st,ep=.3):
    """a doorway: stone sides, stone head (small) or iron beam (large), iron trim inside"""
    a,b,z,h=w
    if B.loin: return
    for u,v in((a-.28,a),(b,b+.28)): _bo(B,r,u,v,z,h,-.02,.08,PIE);_bo(B,r,u-.03,v+.03,z-.1,z+.5,-.02,.12,PIE)
    if b-a>2.6: _bo(B,r,a-.5,b+.5,h,h+.46,-.03,.08,PE,'xXyYZ',ROX);[_bo(B,r,a-.5,b+.5,y,y+.06,0,.15,PE,'xXyYZ',ROX) for y in(h,h+.40)];B.pres and [B.tour(r.p(x,h+.23,.08),[(.045,0),(.03,.03),(0,.04)],PE,6,ROX) if 0 else _bo(B,r,x-.03,x+.03,h+.2,h+.26,.08,.10,PE,'xXyYZ',ROX) for x in np.arange(a-.3,b+.4,.45)]
    else: FA.linteau(B,r,w,dict(st,linteau='cle'))
    for u,v in((a-.10,a),(b,b+.10)): _bo(B,r,u,v,z,h+.10,-ep-.04,-ep+.02,PE,'xXyYz',ROX)
    _bo(B,r,a,b,h,h+.10,-ep-.04,-ep+.02,PE,'xXyYz',ROX);_bo(B,r,a,b,z-.02,z,-ep,.1,PIE,'xXYZ')
    if h<6: [FA.lanterne_mur(B,r,x,min(h-.5,z+2.5),port=7.) for x in((a-.62,b+.62) if b-a>2.6 else (b+.62,))]
def pilastre(B,r,x,y0,y1,T=(),w=.8,d=.16,m=BRI):
    c=[t for t in T if t[0]-.45<x+w/2 and t[1]+.45>x-w/2 and t[2]<y0+1.5]
    if c: y0=max(t[3] for t in c)+.95;_bo(B,r,x-w/2-.05,x+w/2+.05,y0-.18,y0,0,d+.06,PIE);_bo(B,r,x-w/2+.12,x+w/2-.12,y0-.40,y0-.18,0,d*.7,PIE)
    elif not B.loin: _bo(B,r,x-w/2-.06,x+w/2+.06,y0-.9,y0+.75,0,d+.07,PIE,'xXYZ')
    V=np.linspace(y0,y1,max(1,round((y1-y0)/1.4) if B.pres else 1)+1);[_bo(B,r,x-w/2,x+w/2,a,b,0,d,m,'xXZ') for a,b in zip(V,V[1:])];B.loin or _bo(B,r,x-w/2-.06,x+w/2+.06,y1-.3,y1,0,d+.06,PIE)
def corn_br(B,r,L,y,c=(1,1)):
    """a brick cornice: stone string, brick teeth, stone slab"""
    _bo(B,r,-.26*c[0],L+.26*c[1],y-.22,y,-.02,.26,PIE)
    if B.loin: return
    _bo(B,r,0,L,y-.74,y-.62,-.02,.08,PIE);_bo(B,r,-.1*c[0],L+.1*c[1],y-.32,y-.22,-.02,.17,PIE)
    if B.pres: n=round(L/.46);[_bo(B,r,(i+.25)*L/n,(i+.75)*L/n,y-.60,y-.32,0,.13,BRI,'xXyZ') for i in range(n)]
def details(B,r,L,T,g,z,haut):
    """small true things on the wall, one group every 6 to 8 m, clear of the openings"""
    if B.loin: return
    lib=lambda x,w,a,b:x-w>.3 and x+w<L-.3 and not any(t[0]-.5<x+w and t[1]+.5>x-w and t[2]<b and t[3]>a for t in T);i=g;a=1.5+(g%3)*.5
    while a<L-.6:
        k=i%4
        if k==0 and lib(a,.35,z,z+2.9): FA.coffret(B,r,a,z+1.05,haut=min(haut-.8,z+3.6))
        elif k==1 and lib(a,.5,z+.1,z+1.): FA.grille(B,r,a,z+.95,.8,.5)
        elif k==2 and lib(a,.2,z,haut): FA.descente(B,r,a,z,haut-.8,ROX)
        elif k==3 and lib(a,.3,z+2.2,z+3.3): FA.applique(B,r,a,z+2.7)
        else: a+=.8;i+=(k!=2)*0;i+=1 if lib(a,.1,z,z+1) else 0;continue
        i+=1;a+=5.6+(i%3)*.8
def env(B,X,Y,ht,T,z0=.1,sauf=(),g=0,st=S_BR,mi=ENT,ep=.3,soc=.7,pil={},baies={},cor='',sols=(),bd=(),pierre=''):
    """four walls. ht: height, or one by side. T[side]: openings (a0,a1,z0,z1), a along the wall, outside on the right hand. baies[side]: (centre, width, foot, spring)"""
    o={};sols=(z0,)+tuple(sols)
    for i,(c,p,q) in enumerate((("s",(-X,-Y),(X,-Y)),("e",(X,-Y),(X,Y)),("n",(X,Y),(-X,Y)),("w",(-X,Y),(-X,-Y)))):
        t=T.get(c,[]);lg=2*X if c in"sn" else 2*Y;h=ht[c] if isinstance(ht,dict) else ht;bb=baies.get(c,[]);tb=[(x-w/2,x+w/2,y,ys+w/2) for x,w,y,ys in bb]
        _n=B.nappe;B.nappe=(lambda r,x0,x1,y0,y1,*a,**k_:_n(r,x0,x1,y0,y1,*a,**{**k_,'rangs':tuple(np.linspace(y0,y1,max(2,round((y1-y0)/1.7))+1)[:-1])})) if B.pres else _n;mur6(B,p,q,z0,h,ep,st['mur'],mi,0,0,trous=t+([] if B.loin else tb),prof='plat');del B.__dict__['nappe'];r,_=repere(p,q);o[c]=r;B.bloc(r,0,lg,-1.4,z0,-ep,.02);por=[w for w in t if min(abs(w[2]-s) for s in sols)<.06];bas=sorted((w[0]-.28,w[1]+.28) for w in por if w[2]<z0+.1);x=-.07
        for a,b in bas+[(lg+.07,0)]:
            if a-x>.05: _bo(B,r,x,a,-1.4,z0+soc,0,.07,PIE,'xXZ');B.loin or B.face(r,[(x,z0+soc,.07),(a,z0+soc,.07),(a,z0+soc+.07,0),(x,z0+soc+.07,0)],PIE)
            x=b
        for k,w in enumerate(t):
            if w in por: cadre(B,r,w,st,ep)
            else: fen(B,r,w,st,(g*13+i*7+k,1+k%3),w in sauf,ep)
        [baie(B,r,*b,st,mi,ep,num=(g*13+i*5,2)) for b in bb];[pilastre(B,r,x_,z0,h-.2,t,m=PIE if c in pierre else st['mur']) for x_ in pil.get(c,())];[FA.bandeau(B,r,lg,y,st) for y in bd];c in cor and corn_br(B,r,lg,h)
        details(B,r,lg,t+tb+[(x_-.5,x_+.5,0,h) for x_ in pil.get(c,())],g+i,z0,min(h,9.))
        if not B.loin:      # inside: dark skirting board, a few boxes and grilles
            ri=dedans_(r,lg,ep+.002);x=ep;ti=[(lg-w[1],lg-w[0],w[2],w[3]) for w in t]
            for a,b in sorted((w[0]-.1,w[1]+.1) for w in ti if w[2]<z0+.1)+[(lg-ep,0)]: a-x>.05 and _bo(B,ri,x,a,z0,z0+.2,0,.035,PE,'xXYZ',SOMBRE);x=b
            details(B,ri,lg,ti,g+i+1,z0,3.4)
    return o
def parapet(B,p,q,z,h=.95,st=S_BR,ep=.3,trous=()):
    r,L=repere(p,q);x=0.
    for a,b in sorted(trous)+[(L,L)]:
        if a-x>.05: B.nappe(r,x,a,z,z+h,st['mur'],0);B.loin or (B.nappe(r,x,a,z,z+h,st['mur'],0,dz=-ep,envers=True),_bo(B,r,x,a,z,z+h,-ep,0,st['mur'],'xX'),_bo(B,r,x-.06,a+.06,z+h,z+h+.13,-ep-.06,.10,PIE,'xXyYzZ'));B.bloc(r,x,a,z,z+h+.1,-ep,0)
        x=b
def redents(B,r,L,z,h,n,st=S_BR,ep=.4):
    """a gable that goes up in steps, with its stone caps and a stone knob"""
    c=L/2;l=L/2/n
    for k in range(n):
        x0,x1=c-L/2*(1-k/n),c+L/2*(1-k/n);a,b=z+h*k/n,z+h*(k+1)/n;B.nappe(r,x0,x1,a,b,st['mur'],0);B.bloc(r,x0,x1,a,b,-ep,0)
        if B.loin: continue
        B.nappe(r,x0,x1,a,b,st['mur'],0,dz=-ep,envers=True);_bo(B,r,x0,x1,a,b,-ep,0,st['mur'],'xX');[_bo(B,r,u-.08,v+.08,b,b+.15,-ep-.07,.12,PIE,'xXyYzZ') for u,v in((x0,x0+l),(x1-l,x1))]
    B.pres and B.tour(r.p(c,z+h+.14,-ep/2),[(.2,0),(.1,.12),(.24,.34),(.16,.56),(0,.64)],PIE,8)
def lanterneau(B,xa,xb,ym,zr,p,hw=.9,hv=.9):
    """a glazed lantern along a ridge"""
    zb=zr-p*hw-.06;zt=zb+hv
    for s in(-1,1):
        r=R((0,ym+s*hw,0),(-s,0,0),(0,0,1));x0,x1=(xa,xb) if s<0 else (-xb,-xa);_bo(B,r,x0,x1,zb-.3,zb+.16,-.1,.04,PE,'xXyYZ',ROX);_bo(B,r,x0,x1,zt-.1,zt,-.1,.04,PE,'xXyYZ',ROX);n=max(1,round((xb-xa)/3.4))
        for i in range(n): a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;FA.vitre(B,r,a,b,zb+.16,zt-.1,-.02,(40+i,3))
        B.loin or [_bo(B,r,x-.035,x+.035,zb+.1,zt-.05,-.04,.035,PE,'xXZ',ROX) for x in np.linspace(x0+.03,x1-.03,round((xb-xa)/.85)+1)]
        o=hw+.28;Q=[(xa-.25,ym+s*o,zt-.06),(xb+.25,ym+s*o,zt-.06),(xb+.25,ym,zt+.55),(xa-.25,ym,zt+.55)];_tri(B,Q,ARD,0,(0,s*.5,1));B.bute(Q if s<0 else Q[::-1]);_tri(B,[(a,b,c-.03) for a,b,c in Q],PE,ROX,(0,-s*.5,-1))
    for x,s in((xa,-1),(xb,1)): Q=[(x,ym-hw,zb-.4),(x,ym+hw,zb-.4),(x,ym+hw,zt),(x,ym,zt+.5),(x,ym-hw,zt)];_tri(B,Q,PE,ROX,(s,0,0))
    B.bloc(SOL,xa,xb,ym-hw,ym+hw,zb-.3,zt)
def comble(B,x0,x1,y0,y1,z,g,h,st=S_BR,sud=False,deb=(.42,.10),lan=True,n=4,ep=.35):
    """a closed attic: slate slopes, ridge along x, stepped gables with a round-headed bay, a glazed lantern. sud: the south wall already goes up to z+g"""
    ym,H_=(y0+y1)/2,(y1-y0)/2;p=h/H_;L=y1-y0
    for s,y,d in((-1,y0,deb[0]),(1,y1,deb[1])):
        if not(s<0 and sud): r,l=repere(*(((x0,y),(x1,y)) if s<0 else ((x1,y),(x0,y))));B.nappe(r,0,l,z,z+g,st['mur'],0);B.bloc(r,0,l,z,z+g,-ep,0);B.loin or _bo(B,r,0,l,z,z+.16,0,.05,PIE)
        Q=[(x0+ep*.5,y+s*d,z+g+.10-p*d),(x1-ep*.5,y+s*d,z+g+.10-p*d),(x1-ep*.5,ym,z+g+.10+h),(x0+ep*.5,ym,z+g+.10+h)];_tri(B,Q,ARD,0,(0,s*p,1));B.bute(Q if s<0 else Q[::-1]);B.loin or (_tri(B,[(a,b,c-.12) for a,b,c in Q],PLF,0,(0,-s*p,-1)),B.tube([(x0+ep,y+s*(d+.07),Q[0][2]-.04),(x1-ep,y+s*(d+.07),Q[0][2]-.04)],.085,PE,8,ROX))
    for a,b in(((x0,y1),(x0,y0)),((x1,y0),(x1,y1))):
        r,l=repere(a,b);B.nappe(r,0,l,z,z+g,st['mur'],0);B.nappe(r,0,l,z,z+g,st['mur'],0,dz=-ep,envers=True);B.bloc(r,0,l,z,z+g,-ep,0);redents(B,r,l,z+g,h+.55,n,st,ep);w=min(4.2,l*.36);baie(B,r,l/2,w,z+.45,z+g+h*.24,st,plein=True,num=(int(abs(a[0]*7))+30,2),dy=.9);FA.bandeau(B,r,l,z-.06,st)
    lan and lanterneau(B,x0+1.7,x1-1.7,ym,z+g+.10+h,p)
def horloge(B,r,x,y,d=1.7,z=.03):
    h=d/2;n=24 if B.pres else 10;ci=lambda k,zz:[(x+k*h*math.cos(2*math.pi*i/n),y+k*h*math.sin(2*math.pi*i/n),zz) for i in range(n)];O,I,J=ci(1.16,z+.10),ci(.98,z+.10),ci(1.16,0)
    for i in range(n): j=(i+1)%n;B.face(r,[I[i],O[i],O[j],I[j]],PIE);B.face(r,[O[i],J[i],J[j],O[j]],PIE)
    B.face(r,ci(1.,z+.05),PE,20)
    if B.loin: return
    for i in range(12): a=math.pi*i/6;u=R(r.p(x,y,0),r.x*math.cos(a)+r.y*math.sin(a),r.y*math.cos(a)-r.x*math.sin(a),r.z);_bo(B,u,h*(.70 if i%3 else .62),h*.88,-.028,.028,z+.05,z+.07,PE,'xXyYZ',13)
    for a,l,e in((math.radians(148),.50,.05),(math.radians(38),.78,.035)): u=R(r.p(x,y,0),r.x*math.cos(a)+r.y*math.sin(a),r.y*math.cos(a)-r.x*math.sin(a),r.z);_bo(B,u,-.12,h*l,-e,e,z+.07,z+.095,PE,'xXyYZ',ROX)
def campanile(B,x0,x1,y0,y1,z,zh,st=S_PI,fl=4.6):
    """the clock tower: four stone walls, four clocks, a pointed slate roof and its spike"""
    c=((x0+x1)/2,(y0+y1)/2);P=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for i in range(4):
        r,L=repere(P[i],P[(i+1)%4]);B.nappe(r,0,L,z,zh,st['mur'],0,rangs=tuple(np.arange(z,zh,1.4)) if B.pres else (z,));B.bloc(r,0,L,z,zh,-.3,0);horloge(B,r,L/2,zh-1.75);B.loin or (FA.chaine(B,r,0.,1,z,zh-.5,PIE),FA.chaine(B,r,L,-1,z,zh-.5,PIE),_bo(B,r,-.06,L+.06,zh-3.25,zh-3.05,-.02,.10,PIE));FA.corniche(B,r,L,zh-.75,PIE,h=.85,pas=.62)
    o=.62;E=[(x0-o,y0-o),(x1+o,y0-o),(x1+o,y1+o),(x0-o,y1+o)];M=[(c[0]+(p[0]-c[0])*.52,c[1]+(p[1]-c[1])*.52) for p in P];zb=zh+.1
    for i in range(4):
        a,b,m,k=E[i],E[(i+1)%4],M[(i+1)%4],M[i];d=((0,-1),(1,0),(0,1),(-1,0))[i];_tri(B,[(*a,zb),(*b,zb),(*m,zb+1.5),(*k,zb+1.5)],ARD,0,(*d,.7));_tri(B,[(*k,zb+1.5),(*m,zb+1.5),(*c,zb+fl)],ARD,0,(*d,.4));B.bute([(*a,zb),(*b,zb),(*c,zb+fl)])
    B.loin or B.tour((*c,zb+fl-.06),[(.10,0),(.16,.16),(.05,.3),(.03,1.5),(0,1.56)],PE,8,ROX)
def porche(B,r,x,y,w,h=2.85,prof=1.8,signe=None):
    p=PIE;a,b=x-w/2,x+w/2
    if not B.loin:
        for u in(a+.18,b-.18): c=r.p(u,y,prof-.25);B.tour(tuple(c),[(.22,-.6),(.22,.32),(.16,.36),(.15,h-.46),(.22,h-.40),(.22,h-.34)],p,12);B.bloc(r,u-.15,u+.15,y,y+h-.3,prof-.4,prof-.1);_bo(B,r,u-.16,u+.16,y,y+h-.34,-.02,.12,p,'xXZ')
    _bo(B,r,a-.05,b+.05,y+h-.36,y+h,0,prof,p,'xXyYZ');_bo(B,r,a-.16,b+.16,y+h,y+h+.09,0,prof+.13,p,'xXyYZ');B.bloc(r,a,b,y+h-.36,y+h+.09,0,prof);k=y+h+.09;f=w*.26;B.face(r,[(a-.1,k,prof),(b+.1,k,prof),(x,k+f,prof)],p);s=lambda u,v,z:r.p(u,v,z);o=.2
    for sg_ in(-1,1): _tri(B,[s(x+sg_*(w/2+.3),k-.03,prof+o),s(x,k+f+.05,prof+o),s(x,k+f+.05,0),s(x+sg_*(w/2+.3),k-.03,0)],ARD,0,r.x*sg_*.5+np.array([0,0,1.]));B.loin or B.barre(s(x+sg_*(w/2+.3),k-.03,prof+o-.03),s(x,k+f+.03,prof+o-.03),(0,0,1),.08,.13,p,0,False)
    if signe and not B.loin: ens(B,r.a(0,0,prof-.02),x,y+h-.18,2.2,0,.05)
    if B.pres: B.tube([r.p(x,y+h-.36,prof*.55),r.p(x,y+h-.6,prof*.55)],.014,PE,5,13);B.tour(tuple(r.p(x,y+h-.96,prof*.55)),[(0,0),(.1,0),(.15,.3),(.05,.42),(0,.42)],'ind_lampe',6);B.lampes.append((*r.p(x,y+h-1.05,prof*.55),(1.6,1.1,.6),6.5,False))
def chateau(B,x,y,z,ra=2.0,hf=9.2,ht=4.4):
    """the water tower: brick shaft, stone rings, riveted tank, pointed slate roof"""
    n=10;P=[(x+ra*math.cos(2*math.pi*(i+.5)/n),y+ra*math.sin(2*math.pi*(i+.5)/n)) for i in range(n)];zt=z+hf;rt=ra+.95;m=24 if B.pres else 14
    for i in range(n):
        r,L=repere(P[i],P[(i+1)%n]);B.nappe(r,0,L,z,zt,BRI,0,rangs=tuple(np.arange(z,zt,1.5)) if B.pres else (z,));B.bute([r.p(0,z,0),r.p(L,z,0),r.p(L,zt,0),r.p(0,zt,0)])
        if B.loin: continue
        for y_ in(z+hf*.46,z+hf*.82): _bo(B,r,-.04,L+.04,y_,y_+.22,-.02,.09,PIE)
        if i%2==0:
            for y_ in(z+hf*.56,): q=(L/2-.3,L/2+.3,y_,y_+1.5);FA.vitre(B,r,*q,.015,(50+i,3));[_bo(B,r,a,b,q[2]-.1,q[3]+.12,0,.07,PIE) for a,b in((q[0]-.14,q[0]),(q[1],q[1]+.14))];_bo(B,r,q[0]-.2,q[1]+.2,q[3],q[3]+.24,0,.10,PIE);_bo(B,r,q[0]-.2,q[1]+.2,q[2]-.16,q[2],0,.12,PIE)
    B.tour((x,y,zt-.1),[(ra+.05,0),(ra+.3,.3),(ra+.3,.45),(rt+.2,.95),(rt+.2,1.2),(0,1.2)],PIE,m);z1=zt+1.1;virole(B,rt,z1,z1+ht,BW,m,x=x,y=y);virole(B,rt+.02,z1+ht*.42,z1+ht*.62,RG,m,x=x,y=y,bute=False,rangs=1);B.loin or [cercle(B,rt+.04,z1+ht*f,.055,ROX,x=x,y=y) for f in(.05,.40,.64,.96)]
    B.tour((x,y,z1+ht),[(rt+.4,-.10),(rt+.42,.05),(rt*.62,1.15),(.35,2.5),(0,2.6)],ARD,m);B.loin or (B.tour((x,y,z1+ht+2.45),[(.14,0),(.2,.18),(.05,.35),(.03,1.7),(0,1.76)],PE,8,ROX),[cercle(B,rt+.75,zt+1.1+d,.03,ROX,x=x,y=y) for d in(.05,.55,1.05)],[B.tube([(x+(rt+.75)*math.cos(a),y+(rt+.75)*math.sin(a),zt+1.05),(x+(rt+.75)*math.cos(a),y+(rt+.75)*math.sin(a),zt+2.15)],.025,PE,5,ROX) for a in np.arange(0,6.2,.45)],B.tour((x,y,zt+.98),[(rt,0),(rt+.8,0),(rt+.8,.09),(rt,.09)],PE,m,ROX))
# ---------- la halle : quatre dents de scie vitrees ----------
XL=(-23.,-11.5,0.,11.5,23.);HE,DENT=10.4,3.5
def ZT(x): i=min(3,max(0,int((x+23.)//11.5)));return HE+DENT*(x-XL[i])/11.5-.2
def halle_murs(B,X,Y,z0,he,m):
    w=1.36;tri=lambda c,d=2.5:[(c+k*d-w/2,c+k*d+w/2,6.5,9.2) for k in(-1,0,1)];b=(5.75,17.25,28.75,40.25);hs=he+DENT;ep=.35
    T=dict(s=[(5,10,z0,4.2),(35,40.5,z0,4.2),(21,22.4,z0,2.4),(13.4,16.6,1.05,2.3),(27,30.2,1.05,2.3)]+[q for c in b for q in tri(c)],n=[(8,13,z0,4.2),(29.,30.4,z0,2.4),(37.6,39.,m,m+2.3),(19,22.2,1.05,2.3)]+[q for c in b for q in tri(c)],
        e=[(9.5,15.5,z0,4.2),(20.,23.,1.05,2.3),(4.,5.36,6.5,9.2),(20.7,22.06,6.5,9.2)],w=[(10,15,z0,4.2),(3,4.4,m,m+2.3),(18.4,21.6,1.05,2.3),(6.4,7.76,6.5,9.2),(19.2,20.56,6.5,9.2)])
    T['n']=[q for q in T['n'] if not(q[2]==6.5 and 37.0<(q[0]+q[1])/2<39.6)]+[(37.62,38.98,7.5,9.2)];ou=[q for l in T.values() for q in l if q[2]<1.2];lp=[.45,11.5,23.,34.5,45.55]
    r=env(B,X,Y,dict(s=he,n=he,w=he,e=hs),T,z0,ou,1,S_BR,ENT,ep,1.,pil=dict(s=lp,n=lp,e=(.45,7.4,18.6,25.55),w=(.45,8.7,17.3,25.55)),baies=dict(e=[(13.,7.4,5.9,8.9)],w=[(13.,6.2,5.5,6.6)]),cor='snew',sols=(m,),pierre='ew')
    B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MB,1.5);B.dedans.append((-X+.02,-Y+.02,X-.02,Y-.02,z0-.4,he+.2));redents(B,r['w'].a(2.9,0,0),20.2,he,5.2,4);redents(B,r['e'],26.,hs,3.6,4)
    for c in'we': q=r[c];y=he+1.5 if c=='w' else hs+.55;baie(B,q,13.,2.6,y,y+.9,S_BR,plein=True,num=(9,3),dy=.8)
    pk=DENT/11.5;yi=Y-ep
    for i in range(4):
        x0,x1=XL[i],XL[i+1]
        for c,s in(('s',1),('n',-1)):
            q=r[c];lo,hi=(x0+23,x1+23) if s>0 else (23-x0,23-x1);Q=[(lo,he),(hi,he),(hi,hs+.4),(lo,he+.4)];poly(B,q,Q,0.,BRI)
            if B.loin: continue
            poly(B,q,Q,-ep,BRI,True);quad(B,[q.p(hi,he,0),q.p(hi,he,-ep),q.p(hi,hs+.4,-ep),q.p(hi,hs+.4,0)],(1,0,0),BRI,bute=True);B.barre(q.p(lo,he+.46,-ep/2),q.p(hi,hs+.46,-ep/2),(0,0,1),ep+.24,.16,PIE);a,b_=sorted((hi-s*.75,hi+s*.08));_bo(B,q,a,b_,hs+.30,hs+.72,-ep-.10,.16,PIE,'xXyYzZ')
            xg=hi-s*2.1;FA.grille(B,q,xg,he+.75,1.2,1.2,ROX);_bo(B,q,xg-.8,xg+.8,he+.55,he+.75,0,.12,PIE);_bo(B,q,xg-.78,xg+.78,he+1.95,he+2.2,0,.10,PIE)
        d=N3(V3(x1-x0,0,DENT));l=math.hypot(x1-x0,DENT);rt=R((x0,0,he+.02),(0,-1,0),tuple(d));B.nappe(rt,-yi,yi,0,l,ARD,0,'plat',rangs=tuple(np.linspace(0,l,6)[:-1]) if B.pres else (0,),pas=2.);B.bute([rt.p(-yi,0,0),rt.p(yi,0,0),rt.p(yi,l,0),rt.p(-yi,l,0)])
        if B.loin: B.face(R((x1+.02,0,0),(0,1,0),(0,0,1)),[(-yi,he+.4,0),(yi,he+.4,0),(yi,hs,0),(-yi,hs,0)],FA.PIECE,0,uv=np.array([(0,1.1),(6,1.1),(6,1.9),(0,1.9)]));continue
        B.nappe(rt,-yi,yi,0,l,PLF,0,'plat',rangs=tuple(np.linspace(0,l,6)[:-1]),pas=2.,dz=-.16,envers=True) if 0 else B.nappe(rt,-yi,yi,0,l,W_,0,'plat',rangs=tuple(np.linspace(0,l,6)[:-1]),pas=2.,dz=-.16,envers=True);[B.barre((x0+.1,y,he-.24),(x1-.1,y,hs-.24-.03),(0,0,1),.12,.22,PE,ROX) for y in np.linspace(-yi+.1,yi-.1,7)];[B.barre((x0+11.5*f,-yi,he+DENT*f-.18),(x0+11.5*f,yi,he+DENT*f-.18),(0,0,1),.07,.1,PE,ROX) for f in(.25,.5,.75)]
        if i==3: continue
        g=R((x1,0,0),(0,1,0),(0,0,1));_bo(B,g,-yi,yi,he-.42,he+.42,-.10,.10,PE,'yYzZ',ROX);_bo(B,g,-yi,yi,hs-.22,hs+.04,-.12,.22,PE,'yYzZ',ROX);B.bloc(g,-yi,yi,he-.3,hs,-.08,.08);n=18;Y_=np.linspace(-yi,yi,n+1)
        [_bo(B,g,y-(.07 if k%3==0 else .03),y+(.07 if k%3==0 else .03),he+.42,hs-.2,-.06,.07,PE,'xXzZ',ROX) for k,y in enumerate(Y_)];B.pres and [_bo(B,g,-yi,yi,z-.02,z+.02,-.04,.04,PE,'yYzZ',ROX) for z in np.linspace(he+.42,hs-.2,5)[1:-1]];[B.face(g,[(a,he+.42,0),(b_,he+.42,0),(b_,hs-.2,0),(a,hs-.2,0)],VER) for a,b_ in zip(Y_[::3],Y_[3::3])]
        [B.corn((x1-.16,Y_[k],he+.1 if (k//3)%2 else hs-.2),(x1-.16,Y_[k+3],hs-.2 if (k//3)%2 else he+.1),(1,0,0),.09,PE,ROX) for k in range(0,n,3)]
        for s in(-1,1):
            if not(s>0 and 9.5<x1<15.5) and not(s<0 and -18.5<x1<-12.5): B.poteau(x1,s*(yi-.2),z0,he-.3,"y",.28,.2,ROX)
            B.corn((x1,s*(yi-.3),he-2.2),(x1,s*(yi-2.2),he-.4),(1,0,0),.10,PE,ROX)
        s=1 if i%2 else -1;ya=-s*3.4;B.escalier((x1+1.12,ya,he+.12),(0,s),4.4,DENT-.10,1.7,ROX,SOMBRE,dessous=False);u,v=sorted((ya+s*4.4,ya+s*6.8));plate(B,hs+.03,[(x1-.05,x1+2.05,u,v)],(),[(x1-.2,x1+.1,u,v),(x1+.1,x1+2.1,*sorted((ya+s*4.3,ya+s*4.5)))])
    for c,x,z,l in(('s',28.75,5.42,8.2),('e',13.,5.12,6.6),('n',17.25,5.42,6.)): ens(B,r[c],x,z,l,int(c!='e'))
    return r
