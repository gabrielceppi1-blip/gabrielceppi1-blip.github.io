"""fac_gf.py : facades de fete foraine ancienne, avec le kit batir/donnees/facade.py (FK). Lu par bat_gf.py (exec, memes noms). 29 dec.
 Trois couleurs passees : creme, rouge brique, vert bouteille ; touches de bleu. Un mot par etage, une lettre par travee (f F fenetre, . porte, m plein)."""
RC,BC2,VC2=(FK.T_ROUGE,FK.T_CREME),(FK.T_BLEU,FK.T_CREME),(FK.T_VERT,FK.T_CREME);LAMPE='ind_lampe';ARD=FK.ARD;_bo=FK._bo
FK.enseigne=lambda *a,**k:None      # les enseignes du centre-ville ne vont pas ici : les notres (gf_signes)
S_=lambda b_,**k:dict(FK.STYLES[b_],**k)
CR_E,SAU_E,BLE_E,OCR_E='ind_im_enduit','ind_im_sauge','ind_im_bleu','ind_im_ocre'
# ---------- petites formes
def ampo(B,P,pas=.42,e=.05):
    "warm bulbs along a line"
    if B.pres and not B.moyen:
        for a,b_ in zip(P,P[1:]):
            a,b_=V3(*a),V3(*b_);n=max(1,round(float(np.linalg.norm(b_-a))/pas))
            for i in range(n): B.tour(tuple(a+(b_-a)*(i+.5)/n),[(0,-e),(e,0),(0,e)],LAMPE,4)
def chaud(B,p,f=1.,port=5.): B.pres and B.lampes.append((float(p[0]),float(p[1]),float(p[2]),(1.5*f,1.05*f,.55*f),port,False))
def guirlande(B,a,b_,mou=.45,n=14):
    if not B.pres or B.moyen: return
    a,b_=V3(*a),V3(*b_);FK.cable(B,a,b_,mou)
    for i in range(1,n): f=i/n;B.tour(tuple(a+(b_-a)*f-V3(0,0,mou*4*f*(1-f)+.07)),[(0,-.07),(.06,0),(.02,.05),(0,.08)],LAMPE,5)
FORMES=dict(
 accolade=[(0,1.),(.09,.975),(.18,.90),(.25,.77),(.285,.62),(.36,.62),(.42,.655),(.50,.58),(.60,.43),(.70,.34),(.78,.335),(.84,.39),(.90,.36),(.93,.24),(1,.24)],
 marches=[(0,1),(.10,.985),(.20,.93),(.28,.83),(.28,.66),(.55,.66),(.55,.44),(.80,.44),(.80,.22),(1,.22)],
 oignon=[(0,1.),(.025,.90),(.07,.80),(.15,.73),(.25,.67),(.33,.57),(.37,.44),(.40,.33),(.50,.33),(.555,.42),(.64,.47),(.725,.42),(.78,.33),(.80,.25),(1,.25)])
def fronton(B,r,xc,w,y,h,forme,m,t,tb,sig=None,med=None,ep=.26,dz=.05,ws=None):
    """a cut-out front board above the roof line: curved outline, painted border, bulbs, a sign and a medal"""
    P=[(xc+w/2*a,y+h*b_) for a,b_ in FORMES[forme]];P=[(2*xc-a,b_) for a,b_ in P[:0:-1]]+P;P=P if not B.loin else [P[0],*P[2:-2:3],P[-1]];q=r.a(0,0,dz)
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        if x1-x0>1e-4: B.face(q,[(x0,y,0),(x1,y,0),(x1,y1,0),(x0,y0,0)],m,t);B.face(q,[(x1,y,-ep),(x0,y,-ep),(x0,y0,-ep),(x1,y1,-ep)],m,t);B.bloc(q,x0,x1,y,min(y0,y1),-ep,0)
        if not B.loin: B.face(q,[(x0,y0,.05),(x1,y1,.05),(x1,y1,-ep-.03),(x0,y0,-ep-.03)],PE,tb);B.barre(q.p(x0,y0-.08,.03),q.p(x1,y1-.08,.03),r.z,.17,.09,PE,tb,False)
    _bo(B,q,P[0][0],P[-1][0],y,P[0][1],-ep,0,m,'xX',t);_bo(B,q,P[0][0]-.12,P[-1][0]+.12,y-.14,y+.05,-.06,.16,PE,'xXyYZ',tb)
    if B.loin: return
    ampo(B,[q.p(a,b_-.27,.05) for a,b_ in P[1:-1]],.36);[B.barre(q.p(xc+s*w*.22,y+h*.52,-ep),q.p(xc+s*w*.22,y,-ep-h*.45),r.x,.09,.09,PE,FK.T_ACIER,False) for s in(-1,1)]
    if med: B.tube([q.p(xc,y+h*.70,.0),q.p(xc,y+h*.70,.05)],h*.215,PE,20 if B.pres else 10,tb,True);ec(B,q,med,xc,y+h*.70,h*.36,dz=.06)
    if sig: enseigne(B,q,sig,xc,y+h*.27,ws or w*.5,tb);[chaud(B,q.p(xc+s*w*.2,y+h*.45,1.1),1.1,6.) for s in(-1,1)]
def tour_fete(B,cx,cy,ra,z0,z1,st,T,fl=3.4,n=8,vit=(),dedans_=None,zr=0.,pied=1.1,forme='pointu',m=None,g=60,tb=FK.T_CREME,drap=True):
    """a corner turret under a striped pointed roof: it hangs on a stone foot; the sides that fall inside the house are not drawn below the roof"""
    A=lambda i:2*math.pi*(i+.5)/n;P=[(cx+ra*math.cos(A(i)),cy+ra*math.sin(A(i))) for i in range(n)]
    for i in range(n):
        p,q=P[i],P[(i+1)%n];r,L=FK.repere(p,q);mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2;ext=not(dedans_ and dedans_(mx,my));za=z0 if ext else max(z0,zr);V=[(L*.17,L*.83,a,b_) for a,b_ in vit if a>za+.05]
        if B.loin: B.nappe(r,0,L,za,z1,st['mur'],0);[FK.vitre(B,r,*v,.015,(g+i,2)) for v in V]
        else:
            B.nappe(r,0,L,za,z1,st['mur'],0,'plat',V,rangs=(za,));[(B.tableau(r,*v,.2,st['mur'],0),FK.fenetre(B,r,v,{**st,'linteau':'plat','carreaux':1},(g+i+j*3,j+1),ep=.16)) for j,v in enumerate(V)]
            for y in sorted({za,*[v[2]-.32 for v in V]}): _bo(B,r,-.05,L+.05,y-.10,y+.10,-.02,.08,st['pierre'],'xXyYZ')
            _bo(B,r,-.10,L+.10,z1-.30,z1+.05,-.02,.10,PE,'xXyYZ',tb)
        B.bute([np.array((*p,za)),np.array((*q,za)),np.array((*q,z1)),np.array((*p,z1))]);o=(mx-cx,my-cy)
        if pied and ext and not B.loin:
            for f0,f1,y0,y1 in((1.,.62,0,pied*.5),(.62,.22,pied*.5,pied)): Q=[(cx+(v[0]-cx)*f0,cy+(v[1]-cy)*f0,z0-y0) for v in(p,q)];U_=[(cx+(v[0]-cx)*f1,cy+(v[1]-cy)*f1,z0-y1) for v in(p,q)];FK._tri(B,[U_[0],U_[1],Q[1],Q[0]],st['pierre'],0,(*o,-.8))
    AN=dict(pointu=[(1.30,0),(.93,.15),(.63,.38),(.33,.70),(.0,1.)],oignon=[(1.18,0),(1.30,.10),(1.27,.24),(1.0,.41),(.58,.56),(.27,.69),(.10,.82),(0,1.)],raide=[(1.32,0),(.90,.13),(.52,.45),(.25,.74),(0,1.)])[forme]
    if B.loin: AN=[AN[0],AN[len(AN)//2],AN[-1]]
    E=[P[i] if k==0 else ((P[i][0]+P[(i+1)%n][0])/2,(P[i][1]+P[(i+1)%n][1])/2) for i in range(n) for k in((0,1) if not B.loin else (0,))];N_=len(E);pt=lambda j,a:(cx+(E[j%N_][0]-cx)*a[0],cy+(E[j%N_][1]-cy)*a[0],z1+fl*a[1])
    for j in range(N_):
        c=(E[j][0]+E[(j+1)%N_][0])/2-cx,(E[j][1]+E[(j+1)%N_][1])/2-cy
        for a,b_ in zip(AN,AN[1:]): Q=[pt(j,a),pt(j+1,a),pt(j+1,b_)]+([pt(j,b_)] if b_[0]>0 else []);FK._tri(B,Q,m or PE,0 if m else T[j%2],(*c,.45 if a[0]>=b_[0] else -.6))
        a,b_=pt(j,AN[0]),pt(j+1,AN[0]);FK._tri(B,[a,b_,(cx,cy,z1)],PE,tb,(0,0,-1))
        if not B.loin: d=((a[0]+b_[0])/2,(a[1]+b_[1])/2,z1-.42);[FK._tri(B,[a,b_,(b_[0],b_[1],z1-.20),d,(a[0],a[1],z1-.20)],PE,T[(j+1)%2],(s*c[0],s*c[1],0)) for s in(1,-1)]
    if not B.loin:
        ampo(B,[(p_[0],p_[1],z1-.02) for p_ in[pt(j,(AN[0][0]+.02,0)) for j in range(N_+1)]],.40);B.tour((cx,cy,z1+fl-.12),[(.05,0),(.05,.12),(.17,.24),(.17,.36),(.03,.5),(.02,.9),(0,.92)],PE,9,JAUNE);drap and fanion(B,cx,cy,z1+fl+.5,FK.T_ROUGE,1.1)
def couronne(B,P,z,h=1.,rec=.5,deb=.45,m=None,t=0,tb=FK.T_CREME,sauf={},ep=.16):
    """the edge of the roof: a slope with its eaves on brackets outside, a parapet to hide behind inside. sauf: {side: [(x0,x1)]} left open for a front board"""
    n=len(P);O,I,J=offset(P,deb),offset(P,-rec),offset(P,-rec-ep);m=m or PE
    for i in range(n):
        p,q=P[i],P[(i+1)%n];r,L=FK.repere(p,q);lx=lambda Q:float((Q[0]-p[0])*r.x[0]+(Q[1]-p[1])*r.x[1]);X=[0.,*[v for s in sorted(sauf.get(i,())) for v in s],L]
        for a,b_ in zip(X[::2],X[1::2]):
            if b_-a<.15: continue
            ca,cb=a==0,b_==L;f=lambda K,z_,o:(r.p(lx(K[i]) if ca else a,z_,o),r.p(lx(K[(i+1)%n]) if cb else b_,z_,o));A,A1=f(O,z-.12,deb);C,C1=f(I,z+h,-rec);G,G1=f(J,0,0)
            FK._tri(B,[A,A1,C1,C],m,t,r.z+r.y*.7);B.bute([A,A1,C1,C]);FK._tri(B,[A,A1,r.p(b_,z-.12,0),r.p(a,z-.12,0)],PE,tb,(0,0,-1));B.bloc(r,a,b_,z-.12,z+h,-rec-ep,0)
            v0,v1=[float((V3(*g)-V3(p[0],p[1],0))@r.x) for g in(G,G1)];_bo(B,r,v0,v1,z-.05,z+h+.05,-rec-ep,-rec+.03,EN['blanc'],'xXYz')
            for c,s in((a,-1),(b_,1)):
                if not(ca if s<0 else cb): FK._tri(B,[r.p(c,z-.12,deb),r.p(c,z+h,-rec),r.p(c,z-.12,-rec)],PE,tb,r.x*s)
            if B.loin: continue
            B.barre(A,A1,(0,0,1),.13,.14,PE,tb,True);B.barre(C,C1,(0,0,1),.22,.09,PE,tb,True)
            if B.pres and not B.moyen: [_bo(B,r,x-.05,x+.05,z-.44,z-.12,0,deb-.05,PE,'xXyZ',tb) for x in np.linspace(a+.25,b_-.25,max(2,round((b_-a)/.95)))]
        B.loin or _bo(B,r,0,L,z-.62,z-.12,0,.05,PE,'xXyYZ',tb)
def chapeau(B,x0,x1,y0,y1,z,h,T=RC,deb=.45,m=None,tb=FK.T_CREME):
    "a steep hipped roof in stripes, for the house of the stairs"
    w=min(x1-x0,y1-y0)/2*.88;a=[(x0-deb,y0-deb),(x1+deb,y0-deb),(x1+deb,y1+deb),(x0-deb,y1+deb)];c=[(x0+w,y0+w),(x1-w,y0+w),(x1-w,y1-w),(x0+w,y1-w)];le=lambda p,q,f:(p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f)
    for i in range(4):
        p,q,u,v=a[i],a[(i+1)%4],c[i],c[(i+1)%4];k=max(3,round(math.dist(p,q)/.55))|1 if not(B.loin or m) else 1;o=((0,-1),(1,0),(0,1),(-1,0))[i]
        for j in range(k): FK._tri(B,[(*le(p,q,j/k),z),(*le(p,q,(j+1)/k),z),(*le(u,v,(j+1)/k),z+h),(*le(u,v,j/k),z+h)],m or PE,0 if m else T[j%2],(*o,.6))
        B.bute([V3(*p,z),V3(*q,z),V3(*v,z+h),V3(*u,z+h)]);B.loin or B.barre((*p,z-.04),(*q,z-.04),(0,0,1),.12,.18,PE,tb,True)
    FK._tri(B,[(*q,z+h) for q in c],m or PE,0 if m else T[0],(0,0,1));FK._tri(B,[(*q,z) for q in a],PE,tb,(0,0,-1))
    if not B.loin: [B.tour(((u[0]+v[0])/2,(u[1]+v[1])/2,z+h-.02),[(.16,0),(.05,.12),(.13,.28),(.05,.42),(.015,.8),(0,.82)],PE,8,JAUNE) for u,v in((c[0],c[1]),(c[2],c[3]))]
def marquise(B,r,x0,x1,y,l=1.5,T=RC,h=.5):
    "a striped awning on irons, bulbs along its edge, warm light under it"
    FK.store(B,r,x0,x1,y,*T,l,h);ampo(B,[r.p(x0,y-h+.03,l+.04),r.p(x1,y-h+.03,l+.04)],.45)
    if B.pres: [B.tube([r.p(x,y-h-.55,.03),r.p(x,y-h-.25,l*.4),r.p(x,y-h,l-.05)],.02,PE,5,FK.T_NOIR) for x in np.linspace(x0+.12,x1-.12,max(2,round((x1-x0)/2.6)+1))];[chaud(B,r.p(x,y-h-.1,.6),.9,4.5) for x in np.linspace(x0,x1,max(2,round((x1-x0)/4)+1))[:-1]+(x1-x0)/max(2,round((x1-x0)/4)+1)/2]
def lambrequin(B,r,x0,x1,y,h=.42,T=RC,z=0.):
    n=max(2,round((x1-x0)/.42)) if not B.loin else 1
    for i in range(n):
        a,b_=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;Q=[(a,y-h*.6,z),((a+b_)/2,y-h,z),(b_,y-h*.6,z),(b_,y,z),(a,y,z)];B.face(r,Q,PE,T[i%2]);B.face(r,[(u,v,z-.02) for u,v,_ in Q[::-1]],PE,T[i%2])
def volet_clos(B,r,x,y0,y1,w,st,t):
    "closed shutters where a wall stands behind"
    if B.loin: _bo(B,r,x-w/2,x+w/2,y0,y1,0,.05,PE,'Z',t);return
    for a,b_ in((x-w/2,x-.012),(x+.012,x+w/2)):
        _bo(B,r,a,b_,y0,y1,0,.045,PE,'xXyYZ',t)
        if B.pres and not B.moyen: [_bo(B,r,a+.07,b_-.07,y,y+.045,.045,.062,PE,'yYZ',t) for y in np.arange(y0+.12,y1-.12,.115)]
    _bo(B,r,x-w/2-.11,x+w/2+.11,y0-.12,y0,-.03,.09,st['pierre']);FK.linteau(B,r,(x-w/2,x+w/2,y0,y1),st)
def cadre_porte(B,r,o,st,H=(),L=99.,lant=True):
    a0,a1,y,h=o;p=st['pierre']
    if B.loin: return
    for a,b_ in((a0-.24,a0),(a1,a1+.24)): _bo(B,r,a,b_,y,h,-.03,.10,p);B.pres and _bo(B,r,a-.03,b_+.03,y,y+.35,-.03,.13,p)
    _bo(B,r,a0-.28,a1+.28,h,h+.24,-.03,.12,p);_bo(B,r,a0-.36,a1+.36,h+.24,h+.33,-.03,.24,p)
    if lant:
        for x in(a0-.52,a1+.52):
            if .2<x<L-.2 and not any(q[0]-.25<x<q[1]+.25 for q in H if q is not o and tuple(q)!=tuple(o)): FK.lanterne_mur(B,r,x,min(y+1.75,h-.75))
# ---------- un mur entier : fenetres du kit, vraies vitres, portes a leur place
REC=[None];_mm=mur_m
def mur_m(B,p,q,*a,**k):
    if REC[0] is not None: REC[0].append((tuple(p[:2]),tuple(q[:2])))
    return _mm(B,p,q,*a,**k)
def mur_k(B,p,q,Z,st,plan,portes=(),blk=(),sep=None,g=0,mi=None,pied=True,coins=(1,1),lant=True,tv=None,nus=(),**kw):
    """portes: holes (x0,x1,y0,y1) with a stone frame; nus: holes left as they are (shop fronts, big doors); blk: rooms (x0,x1,y0,y1) right behind the wall; sep: per floor, the inner walls [(p,q)]. A window that would show one of them becomes a pair of closed shutters"""
    r,L=FK.repere(p,q);la,ha_,ap=kw.get('larg',1.12),kw.get('haut',1.85),kw.get('appui',.78);mots=[];VV=[];tv=st['bois'] if tv is None else tv
    for e,mot in enumerate(plan):
        w=L/len(mot);o='';S1=[s for s in (sep[e] if sep else ())]
        for i,c in enumerate(mot):
            if c in 'fF':
                x=(i+.5)*w;hw=la/2 if c=='f' else la*.92+.09;bad=False
                for s in S1:
                    for u in s: d=np.array([u[0]-p[0],u[1]-p[1],0.]);bad|=abs(float(d@r.z))<.5 and abs(float(d@r.x)-x)<hw+.12
                for b0,b1,c0,c1 in blk: bad|=any(b0-.05<v[0]<b1+.05 and c0-.05<v[1]<c1+.05 for v in(r.p(x+k*hw,0,-.75) for k in(-1,0,1)))
                if bad: VV.append((x,e,min(1.3,2*hw)));c='m'
            o+=c
        mots.append(o)
    r,H=FK.facade(B,p,q,Z,st,mots,mi=mi or EN['blanc'],g=g,ferme=set(range(len(plan))),troue=(*portes,*nus),soub=0,coins=coins,cor=False,**kw)
    if pied: FK.soubassement(B,r,L,Z[0],.72,.06,st['pierre'],[(o[0],o[1]) for o in(*portes,*nus) if o[2]<Z[0]+.1],coins)
    for x,e,w in VV: y0=Z[e]+ap;y1=y0+min(ha_+(.25 if e==1 else 0),Z[e+1]-Z[e]-ap-.5);volet_clos(B,r,x,y0,y1,w,st,tv)
    [cadre_porte(B,r,o,st,H,L,lant) for o in portes]
    if B.pres and not B.moyen and L>8 and pied: FK.coffret(B,r,L-.62,1.2)
    return r,L
def murs_n(B,P,k,z,zt,me,t,mots,mi,ens_=None,sauf=()):
    "same words as before (d D doors, f window, v wide window), now with the kit"
    st=me if isinstance(me,dict) else S_('blanc',mur=me,bois=t,linteau='plat',bandeau=());n=getattr(B,'gf_n',None);blk=CAGES.get(n,());sep=[CLOS.get(n,[[]]*9)[k] if k<len(CLOS.get(n,[])) else []]
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        if i in sauf: continue
        L=math.dist(p,q);mo=mots[i] or 'm';w=L/len(mo);po=[]
        for j,c in enumerate(mo):
            if c in 'dD': x=(j+.5)*w;v=.8 if c=='d' else 1.6;po.append((x-v,x+v,z,z+(2.45 if c=='d' else 2.8)))
        r,_=mur_k(B,p,q,[z,zt],st,[''.join({'f':'f','v':'F','d':'.','D':'.'}.get(c,'m') for c in mo)],po,blk,sep,g=k*11+i+len(n or 'g'),mi=mi,pied=k==0,bas=.9 if k==0 else .02);k and FK.bandeau(B,r,L,z-.02,st)
# ---------- immeubles : direction, gaufrerie, cantine
FA_=dict(
 direction=dict(st=S_('rouge',bois=FK.T_CREME,linteau='cle',bandeau=(1,2),chaine=True),tv=FK.T_VERT,
  mots=[['fff.ffm','fmf.ffm','fmf.ffm'],['mfff','mfff','mfff'],['ff.ff','fffff','fffff'],['f','f','f'],['fff','fff','fff']],balc=(1,2),toit=dict(m=ARD),front=(9.,8.4,2.9,'accolade',CR_E,0,FK.T_VERT,'direction','etoile',3.6),T=RC,chem=[(-6.6,-1.),(6.8,4.2)]),
 gaufre=dict(st=S_('blanc',mur=CR_E,bois=FK.T_BLEU,linteau='chapeau',bandeau=(1,),chaine=True),tv=FK.T_BLEU,
  mots=[['.......','mff.ffm'],['ff.ff','mffff'],['fff.fff','fffffff'],['ffff','ffffm']],balc=(1,),toit=dict(t=FK.T_ROUGE),front=(9.,10.4,3.3,'accolade',CR_E,0,FK.T_ROUGE,'gaufre','cornet',5.6),T=RC,chem=[(-6.6,4.),(-3.,-3.2)]),
 cantine=dict(st=S_('chamois',mur=OCR_E,bois=FK.T_VERT,linteau='plat',bandeau=(),chaine=False),tv=FK.T_VERT,
  mots=[['fff.fff','fff.fff'],['ffff','ffff'],['fff.fff','fffffff'],['ffff','ffff']],balc=(),toit=dict(t=FK.T_VERT),front=(9.,7.6,2.4,'marches',CR_E,0,FK.T_VERT,'cantine',None,3.4),T=VC2,chem=[(-6.6,3.6)]))
def cheminee_(B,x,y,z,h=1.9): bx(B,SOL,x-.6,x+.6,y-.34,y+.34,z,z+h,FK.ROUGE_B,"xXyY",0,True);bx(B,SOL,x-.72,x+.72,y-.46,y+.46,z+h,z+h+.16,FK.PIERRE,"xXyYzZ");bx(B,SOL,x-.66,x+.66,y-.40,y+.40,z,z+.3,FK.PIERRE,"xXyYZ");B.loin or [B.tour((x+u,y,z+h+.16),[(.15,0),(.13,.40),(.16,.42),(.16,.48),(0,.48)],PE,8,FK.T_ROUGE) for u in(-.32,.32)]
def galerie(B,r,L,z,zt,t,l=1.7):
    "the wooden gallery of the show people: a deck along the first floor, posts, rail, its own lean-to roof"
    p0,p1=r.p(0,0,l),r.p(L,0,0);x0,x1,y0,y1=min(p0[0],p1[0]),max(p0[0],p1[0]),min(p0[1],p1[1]),max(p0[1],p1[1]);dalle_poly(B,rect(x0,x1,y0,y1),z,.2,(),W_,EN['blanc'],2.6);h=zt-.75
    for x in np.linspace(.12,L-.12,7):
        _bo(B,r,x-.08,x+.08,0,h,l-.20,l-.04,PE,'xXzZ',t);B.bloc(r,x-.08,x+.08,0,h,l-.20,l-.04)
        if B.pres:
            for y in(z-.2,h): [B.barre(r.p(x+s*.06,y-.75,l-.12),r.p(x+s*.72,y-.03,l-.12),r.z,.07,.07,PE,t,False) for s in(-1,1) if .2<x+s*.7<L-.2]
    garde(B,[tuple(r.p(.05,z,.0)),tuple(r.p(.05,z,l-.10)),tuple(r.p(L-.05,z,l-.10)),tuple(r.p(L-.05,z,.0))],1.05,t);_bo(B,r,-.02,L+.02,z-.22,z+.04,l-.02,l+.05,PE,'xXyYZ',t);n=max(5,round(L/.6))|1 if not B.loin else 1
    for i in range(n): a,b_=-.35+(L+.7)*i/n,-.35+(L+.7)*(i+1)/n;Q=[r.p(a,h-.02,l+.35),r.p(b_,h-.02,l+.35),r.p(b_,zt-.18,.0),r.p(a,zt-.18,.0)];FK._tri(B,Q,PE,VC2[i%2],r.y+r.z*.3);FK._tri(B,[v-r.y*.06 for v in Q],PE,FK.T_CREME,-r.y)
    B.bute([r.p(-.35,h-.02,l+.35),r.p(L+.35,h-.02,l+.35),r.p(L+.35,zt-.18,0),r.p(-.35,zt-.18,0)]);lambrequin(B,r,-.35,L+.35,h,.34,VC2,l+.36);ampo(B,[r.p(-.2,h-.03,l+.40),r.p(L+.2,h-.03,l+.40)],.5);[chaud(B,r.p(x,y,l*.5),.9,5.) for x in(L*.2,L*.5,L*.8) for y in(z-.5,h-.35)]
def imm2(n):
    S,F,Z=ST[n],FA_[n],BAT[n]['Z'];nb=len(Z)-1;st=F['st']
    def f(B):
        P=[tuple(map(float,p)) for p in BAT[n]['P']];xc,ys=S['esc'];RUN=3.;T=(xc-1.6,xc+1.6,ys,ys+RUN+1.45);TS=tuple(range(len(P)));SEP=[];zr=Z[nb]
        dalle_poly(B,P,0.,1.2,(),S['sol'],BB,2.6,sauf=TS);trottoir(B,P);[dalle_poly(B,P,Z[k],EP,[T],(S['sol'] if k%2 else CA) if k<nb else TO_,CR['blanc'],2.6,sauf=TS) for k in range(1,nb+1)]
        DO=[[] for _ in P];nbf=[len(m[0]) for m in F['mots']]
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            L=math.dist(p,q);mo=RDCF[n][i]
            for j,c in enumerate(mo):
                if c=='d' and not(n=='gaufre' and i==0): x=(j+.5)*L/len(mo);DO[i].append((x-.72,x+.72,0.,2.45))
        for k in F['balc'] if n!='cantine' else (1,): DO[0].append((9-.8,9+.8,Z[k],Z[k]+2.35))
        for k in range(nb):
            z,zt=Z[k],Z[k+1]-EP;pd=[]
            for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])): r,L=FK.repere(p,q);pd+=[tuple(r.p((o[0]+o[1])/2,0,-.5)[:2]) for o in DO[i]+([(8.3,9.7,0.,2.4)] if n=='gaufre' and i==0 else []) if abs(o[2]-z)<.1]
            volees(B,xc-.775,xc+.775,ys,ys+RUN,T[3],z,Z[k+1]-z,1.45,BB);cage(B,T,z,zt,k);REC[0]=[];salles(B,n,k,P,z,zt,T,pd,sum(map(ord,n))%17+k*2,S);SEP.append(REC[0]);REC[0]=None;B.pres and k%2==0 and B.lampes.append((xc,ys-.8,zt-.3,(1.8,1.6,1.3),7.,False))
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            shop=n=='gaufre' and i==0;r,L=mur_k(B,p,q,list(Z),st,F['mots'][i],DO[i],[T],SEP,g=len(n)*3+i,nus=[(.5,17.5,0.,3.5)] if shop else (),tv=F['tv'],coins=(1,1) if len(P)==4 else (0,0),tuyaux=(.22,) if i in(2,) else ())
            if i: continue
            if shop: FK.boutique(B,r,.5,17.5,0.,3.5,st,0,FK.T_BLEU,.5,None,True);[marquise(B,r,a,b_,3.66,1.45,RC,.55) for a,b_ in((.35,7.2),(10.8,17.65))];[FK.lanterne_mur(B,r,x,2.75) for x in(7.7,10.3)]
            for k in F['balc']: FK.balcon_fer(B,r,9-1.7,9+1.7,Z[k],FK.T_NOIR,1.05)
            if n=='direction': FK.oriel(B,r,3.857,list(Z),1,3,st,2.5,.8,7,FK.T_VERT);marquise(B,r,7.5,10.5,3.35,1.5,RC,.45)
            if n=='cantine': galerie(B,r,L,Z[1],Z[2],FK.T_VERT)
            c,w,h,fo,m,t,tb,sig,med,ws=F['front'];fronton(B,r,c,w,zr+.02,h,fo,m,t,tb,sig,med,ws=ws);sf={0:[(c-w/2-.1,c+w/2+.1)]}
        couronne(B,P,zr,sauf=sf,tb=FK.T_CREME if n!='cantine' else FK.T_CREME,**F['toit']);ded=lambda x,y:dans(P,x,y,.1)
        if n=='direction': tour_fete(B,8.95,-5.95,1.55,Z[1]+.1,zr+2.6,st,RC,4.2,vit=((4.75,6.5),(7.95,9.6),(11.05,12.2)),dedans_=ded,zr=zr,g=61)
        if n=='gaufre': [tour_fete(B,s*8.95,-5.95,1.3,Z[1]+.25,zr+2.2,st,RC,3.5,vit=((4.9,6.4),(7.75,8.75)),dedans_=ded,zr=zr,g=65+s,pied=.9) for s in(-1,1)];[guirlande(B,(s*7.6,-6.6,zr+1.9),(s*2.2,-6.3,zr+2.6),.5) for s in(-1,1)]
        if n=='cantine': FK.reservoir(B,-5.4,-2.6,zr,1.35,2.3,2.1)
        # the house of the stairs and the chimneys
        a,b_,c,d=T;o=.12;W1=st['mur']
        for p,q,t in(((a-o,c),(b_+o,c),[(1.8,3.1,zr,zr+2.36)]),((b_+o,c),(b_+o,d+o),[]),((b_+o,d+o),(a-o,d+o),[(1.2,2.2,zr+1.2,zr+1.9)]),((a-o,d+o),(a-o,c),[])): mur_m(B,p,q,zr,zr+2.6,W1,t,.14,3,EN['blanc'])
        B.loin or [_bo(B,FK.repere((a-o,c),(b_+o,c))[0],*q_,-.12,.03,PE,'xXyYzZ',FK.T_CREME) for q_ in((1.8,1.84,zr,zr+2.36),(2.83,3.1,zr,zr+2.36),(1.84,2.83,zr+2.11,zr+2.36))];chapeau(B,a-o,b_+o,c,d+o,zr+2.6,2.1,F['T'],.55 if n!='direction' else .5);nm='entrepot_gf_'+n;B.pres and not B.moyen and nm not in BATT and batt(nm,a-o+1.83,c-.07,zr,0)
        [cheminee_(B,x,y,zr) for x,y in F['chem']];B.loin or [pots(B,x,y,zr,i,1.2,g,1.6) for i,(x,y,g) in enumerate(((0,4.9,0),(-6.,1.,90)))]
        X,Y=[p[0] for p in P],[p[1] for p in P];B.dedans.append((min(X),min(Y),max(X),max(Y),-.1,Z[nb]-.3))
    return f
# ---------- entree, palais des glaces, maison hantee
CAGES={n:[(cx-1.62,cx+1.62,y0-1.4,y0+4.15)] for n,cx,y0 in(('entree',13.15,-.36),('glaces',-7.1,1.64),('hante',5.9,2.64))};CLOS={}
STE=[S_('rouge',bois=FK.T_VERT,linteau='plat',bandeau=(),chaine=True),S_('blanc',mur=CR_E,bois=FK.T_VERT,linteau='cle',bandeau=(),chaine=False)]
STG=[S_('blanc',mur=BLE_E,bois=FK.T_CREME,linteau='arc',bandeau=(),chaine=True)]
STH=[S_('rouge',bois=FK.T_CREME,linteau='arc',bandeau=(),chaine=True),S_('blanc',mur=BT,bois=FK.T_CREME,linteau='chapeau',bandeau=(),chaine=False,pierre=FK.PIERRE)]
def arche(B,r,a,b_,ys,fl,zt,ep=.5,m=FK.PIERRE):
    "a flat arch between two piers: spandrels on both faces, its underside, a ring of stones, bulbs"
    c,w=(a+b_)/2,(b_-a)/2;n=12 if not B.loin else 4;P=[(c-w*math.cos(math.pi*i/n),ys+fl*math.sin(math.pi*i/n)) for i in range(n+1)]
    for (x0,y0),(x1,y1) in zip(P,P[1:]): B.face(r,[(x0,y0,0),(x1,y1,0),(x1,zt,0),(x0,zt,0)],m);B.face(r,[(x1,y1,-ep),(x0,y0,-ep),(x0,zt,-ep),(x1,zt,-ep)],m);B.face(r,[(x0,y0,-ep),(x1,y1,-ep),(x1,y1,0),(x0,y0,0)],m);B.loin or B.barre(r.p(x0,y0+.12,.03),r.p(x1,y1+.12,.03),r.z,.26,.10,FK.PIERRE,0,False);B.bloc(r,x0,x1,max(y0,y1),zt,-ep,0)
    ampo(B,[r.p(x,y+.32,.05) for x,y in P],.4);chaud(B,r.p(c,ys+fl-.3,.5),1.1,6.)
def e_rdc(B,z,zt):
    B.gf_n='entree';st=STE[0]
    for x0,x1,M in((-15.,-8.,('ff','d','fdf','ff')),(8.,15.,('df','f','fd','d'))): murs_n(B,rect(x0,x1,-4.,4.),0,z,zt,st,0,M,EN['blanc'])
    for x in(-2.7,2.7): bx(B,SOL,x-.45,x+.45,-4,4,0,zt-.2,CR_E,"xXyY",0,True);B.loin or [(_bo(B,FA(s*4.0,s),-x*s*-1*-1-.52 if 0 else (x if s<0 else -x)-.52,(x if s<0 else -x)+.52,0,.7,-.1,.08,FK.PIERRE,'xXYZ'),ec(B,FA(s*4.0,s),'af%d'%(1+(x>0)*2+(s>0)),x*-s,1.75,.8,dz=.03)) for s in(-1,1)]
    for s in(-1,1): [arche(B,FA(s*4.0,s),a,b_,2.15,.95,zt,.45,st['mur']) for a,b_ in((-8.,-3.15),(-2.25,2.25),(3.15,8.))]
    [(B.tour((x,y,0),[(.2,0),(.2,.04),(.04,.08),(.04,1.0),(0,1.05)],PE,8,JAUNE),B.bloc(SOL,x-.08,x+.08,y-.08,y+.08,0,1.)) for x in(-6.2,-1.2,1.2,6.2) for y in(-1.5,)]
def e_deco(B):
    ded=lambda x,y:abs(x)<14.9 and abs(y)<3.9
    for (p,q),med in((((-15.,-4.),(15.,-4.)),'roue'),(((15.,4.),(-15.,4.)),'cheval')):
        r,L=FK.repere(p,q);fronton(B,r,15.,17.,6.84,4.6,'accolade',CR_E,0,FK.T_ROUGE,'nom',med,ws=9.6);[enseigne(B,r,'caisses',15+s*11.5,3.14,1.8,FK.T_VERT) for s in(-1,1)];FK.balustrade(B,r,7.2,22.8,3.42) if 0 else None
        for s in(-1,1): guirlande(B,r.p(15+s*13.2,8.5,1.1),r.p(15+s*8.4,8.2,.3),.5);guirlande(B,r.p(15+s*7.6,8.7,.3),r.p(15+s*2.6,11.2,.3),.35)
        lambrequin(B,r,6.9,23.1,3.52,.36,RC,.14);_bo(B,r,6.9,23.1,3.46,3.62,0,.16,PE,'xXyYZ',FK.T_ROUGE)
    [tour_fete(B,x*14.95,y*3.95,1.65,3.75,9.0,STE[1],RC,4.6,vit=((4.45,6.2),(7.35,8.35)),dedans_=ded,zr=6.8,g=70+x+y*2,pied=1.2) for x in(-1,1) for y in(-1,1)]
def g_deco(B):
    f=FA(-6.02);r,L=FK.repere((-9.,-6.),(9.,-6.))
    for i in range(6): x=-4.6+1.84*i;A=[(x-.62,.85),(x+.62,.85),(x+.62,2.1)]+[(x+.62*math.cos(a),2.1+.62*math.sin(a)) for a in(.52,1.05,1.57,2.09,2.62)]+[(x-.62,2.1)];B.face(f.a(0,0,.03),A,MIR);[B.barre(f.p(*a,.05),f.p(*b_,.05),f.z,.13,.12,PE,(FK.T_CREME,JAUNE)[i%2]) for a,b_ in zip(A,A[1:]+A[:1])] if not B.loin else None
    fronton(B,r,9.,12.,3.64,3.9,'oignon',CR_E,0,FK.T_BLEU,'glaces','etoile',ws=5.4);enseigne(B,FA(6.02,1),'glaces',0,3.12,2.6,FK.T_BLEU);ded=lambda x,y:abs(x)<8.9 and abs(y)<5.9
    for s in(-1,1): tour_fete(B,s*8.95,-5.95,1.4,3.75,6.5,STG[0],BC2,3.9,vit=((4.3,5.8),),dedans_=ded,zr=3.6,forme='oignon',g=80+s,pied=.95);guirlande(B,(s*7.5,-7.,6.2),(s*2.,-6.4,6.6),.5)
_hd=h_deco
def h_deco(B):
    _hd(B);tour_fete(B,7.95,-6.95,1.75,3.7,10.6,STH[1],VC2,6.2,vit=((4.4,6.2),(7.9,9.5)),dedans_=lambda x,y:abs(x)<7.9 and abs(y)<6.9,zr=6.8,forme='raide',m=ARD,g=90,pied=1.3);[chaud(B,(x,-7.9,y),1.,5.) for x,y in((-4.,6.9),(4.,6.9),(0,2.2))]
TOIT2=dict(entree=dict(m=ARD,sauf={0:[(6.4,23.6)],2:[(6.4,23.6)]}),glaces=dict(m='ind_zinc',tb=FK.T_BLEU,sauf={0:[(2.9,15.1)]}),hante=dict(m=ARD,sauf={0:[(-.6,16.6)]}))
def toit2(B,n,P,zr):
    couronne(B,P,zr,**TOIT2[n]);a,b_,c,d=CAGES[n][0];chapeau(B,a+.05,b_-.05,c+.05,d-.05,zr+2.78,2.0 if n!='hante' else 2.8,RC if n=='entree' else BC2,.4,ARD if n=='hante' else None);n!='glaces' and cheminee_(B,*dict(entree=(-10.6,0.),hante=(-5.6,3.6))[n],zr)
# ---------- les grandes salles : jeux, atelier, autos tamponneuses
STJ=S_('rouge',bois=FK.T_VERT,linteau='cle',bandeau=(1,),chaine=True);STA=S_('rouge',bois=FK.T_VERT,linteau='arc',bandeau=(),chaine=True);STT=S_('blanc',mur=CR_E,bois=FK.T_ROUGE,linteau='plat',bandeau=(),chaine=True)
cote4=lambda P:list(zip(P,P[1:]+P[:1]))
def k_jeux(B,P,h):
    Z=[0.,4.05,h];M=[['.......','fffffff'],['f.f','fff'],['F.FF','ffffff'],['fff','fff']];D_=[[],[(5.2,6.8,0.,2.5)],[(5.95,7.55,0.,2.5)],[]]
    for i,(p,q) in enumerate(cote4(P)): r,L=mur_k(B,p,q,Z,STJ,M[i],D_[i],g=40+i,nus=[(.8,17.2,0.,3.75)] if i==0 else ());i or (FK.boutique(B,r,.8,17.2,0.,3.75,STJ,0,FK.T_VERT,.5,None,True),marquise(B,r,.7,17.3,3.98,1.5,VC2,.55),fronton(B,r,9.,13.,h+.14,3.6,'accolade',CR_E,0,FK.T_VERT,'jeux','cible',ws=6.2,dz=.75))
    [tour_fete(B,s*8.95,-5.95,1.35,4.45,h+1.9,STJ,VC2,3.7,vit=((5.2,6.6),),dedans_=lambda x,y:abs(x)<8.9 and abs(y)<5.9,zr=h+.3,g=44+s,pied=.95) for s in(-1,1)];[guirlande(B,(s*7.6,-7.1,h+1.6),(s*2.6,-6.85,h+3.),.5) for s in(-1,1)]
def k_hangar(B,P,h):
    M=['.F.','F.F','F.FF','F.F'];G=[[(3.667-1.9,3.667+1.9,0.,3.5),(18.333-1.9,18.333+1.9,0.,3.5)],[(5.1,8.9,0.,3.5)],[(7.45,9.05,0.,2.5)],[(5.1,8.9,0.,3.5)]]
    for i,(p,q) in enumerate(cote4(P)):
        gr=[o for o in G[i] if o[1]-o[0]>3];r,L=mur_k(B,p,q,[0.,h],STA,[M[i]],[o for o in G[i] if o not in gr],g=50+i,nus=gr,appui=3.15,haut=1.6)
        for o in gr:      # a sliding leaf of boards, pushed aside on its rail
            B.loin or cadre_porte(B,r,o,STA,lant=False);s=1 if o[1]+3.6<L else -1;a=o[1]+.28 if s>0 else o[0]-2.9;a=max(.1,min(a,L-2.75));_bo(B,r,a,a+2.62,.06,3.5,.13,.21,BR_,'xXyYZ');B.bloc(r,a,a+2.62,.06,3.5,.0,.21);B.loin or (_bo(B,r,min(a,o[0])-.05,max(a+2.62,o[1])+.05,3.52,3.62,.25,.31,PE,'xXyYzZ',FK.T_ACIER),[_bo(B,r,a+u,a+v,y,y+.16,.21,.25,PE,'xXyYZ',FK.T_CREME) for u,v,y in((0,2.62,.06),(0,2.62,1.7),(0,2.62,3.34))],B.barre(r.p(a+.08,.2,.23),r.p(a+2.54,1.7,.23),r.z,.16,.05,PE,FK.T_CREME,False))
        if i==0: enseigne(B,r,'atelier',L/2,2.35,3.,FK.T_VERT);[FK.lanterne_mur(B,r,x,2.6) for x in(8.,14.)]
def k_autos(B,P,h):
    for i,(p,q) in enumerate(cote4(P)):
        if i%2: mur_k(B,p,q,[0.,h],STT,['F.F'],[(7.2,8.8,0.,2.5)],g=56+i);r,L=FK.repere(p,q);marquise(B,r,6.3,9.7,3.42,1.3,RC,.4);[ec(B,r,'af%d'%k,x,1.75,.95,dz=.03) for k,x in((i%3,5.15),(i%3+2,10.85))];FK.bandeau(B,r,L,h-.12,STT)
        else: r,L=FK.repere(p,q);lambrequin(B,r,-.3,L+.3,h-.06,.46,RC,.78);ampo(B,[r.p(-.2,h-.05,.84),r.p(L+.2,h-.05,.84)],.5);fronton(B,r,L/2,11.,h-.02,3.,'accolade',CR_E,0,FK.T_ROUGE,'autos','etoile',ws=5.4,dz=.95);[chaud(B,r.p(x,h-.6,.3),1.,6.) for x in(4.,12.,20.)]
KS=dict(jeux=k_jeux,hangar=k_hangar,autos=k_autos)
