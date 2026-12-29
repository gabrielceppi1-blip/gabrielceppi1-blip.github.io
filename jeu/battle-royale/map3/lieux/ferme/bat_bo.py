"""bat_bo.py [noms] : les 5 batiments de la ferme, son sol et son petit kit (bottes, ble, tracteur, remorque) -> pret/entrepot_bo_<nom>, pret/bo_kit. Repere local de plan_bo.BAT ; z = 0 au sol. bash py.sh bat_bo.py [grange ferme silos serre hangar sol kit herbe]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/ferme/donnees')
from formes_bo import *
import plan_bo as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/ferme/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_bo_'+n;q=nor or c;MATL[m]=dict(couleur='bo_%s_col.webp'%c,relief='bo_%s_nor.webp'%q,rugosite_metal='bo_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);ECO,COU=_m('eco','eco',1.1,'v'),_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
BOU,SCI='ind_im_enduit_bo_bout','ind_im_enduit_bo_sciure';MATL[BOU]=dict(couleur='bo_bout_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[BOU]=1.;MATL[SCI]=dict(couleur='bo_sciure_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SCI]=2.
PLAF='ind_im_enduit_bo_plaf';MATL[PLAF]=dict(couleur='bo_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5
X3,Y3=(1,0,0),(0,1,0);NOI='ind_noir'
import inspect;exec(inspect.getsource(huis).replace('PIE','BH'))      # panneaux de porte en bois miel
_bx=bx
def bx(B,r,x0,x1,y0,y1,z0,z1,m,f='xXyYZ',t=0,c=False,fil=None):
    """stone boxes: the courses stay level on the four sides"""
    if m!=PIB or r is not SOL: return _bx(B,r,x0,x1,y0,y1,z0,z1,m,f,t,c,fil)
    for k,o,x,a,b_ in(('y',(0,y0,0),X3,x0,x1),('Y',(0,y1,0),(-1,0,0),-x1,-x0),('x',(x0,0,0),(0,-1,0),-y1,-y0),('X',(x1,0,0),Y3,y0,y1)):
        if k in f: B.face(R(o,x,Z3),[(a,z0,0),(b_,z0,0),(b_,z1,0),(a,z1,0)],m)
    'Z' in f and B.face(SOL,[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],m);c and B.bloc(SOL,x0,x1,y0,y1,z0,z1,'xXyYZ')
# ---------------------------------------------------------------- formes de bois
def ba(B,a,b_,w,h,m=None,t=0,up=Z3,bouts=False): B.loin or B.barre(a,b_,up,w,h,m or POU,t,bouts)
def pot(B,x,y,z0,z1,w=.26,m=None,t=0,c=True): B.barre((x,y,z0),(x,y,z1),X3,w,w,m or POU,t,False);c and B.bloc(SOL,x-w/2,x+w/2,y-w/2,y+w/2,z0,z1,'xXyY')
def nap(B,Q,ds=None,ep=.15,m=None):
    """a flat piece of roof: shingles above, honey boards under"""
    Q=[u3(q) for q in Q];n=N3(np.cross(Q[1]-Q[0],Q[2]-Q[0]));n=n if n[2]>0 else -n;FA._tri(B,Q,m or TAV,0,n);B.bute(Q);B.loin or FA._tri(B,[q-n*ep for q in Q],ds or BH,0,-n)
def pn(B,x0,x1,ya,za,yb,zb): pan_ard(B,(x0,ya,za),(x1,ya,za),(x1,yb,zb),(x0,yb,zb),(),BH,.15,TAV)
def riv(B,a,b_,h=.26,t=VE_): B.loin or B.barre(u3(a)-(0,0,.07),u3(b_)-(0,0,.07),Z3,.07,h,PE,t,True)
def ens(B,r,k,x,y,w,z=0.,dos=False):
    """a painted board with cream letters"""
    c=CEL[k];h=w*c[3]/c[2]
    if B.loin: return
    FA._bo(B,r,x-w/2-.06,x+w/2+.06,y-h/2-.06,y+h/2+.06,z,z+.07,POU,'xXyYzZ');lettre(B,r,k,x,y,w,z+.082);dos and lettre(B,R(r.p(2*x,0,0),-r.x,r.y,-r.z),k,x,y,w,.012-z)
def garde_b(B,P,h=1.0,plein=False,t=VE_):
    """a wooden rail; plein: painted boards with a gap, bullets stop"""
    P=[u3(p) for p in P];up=u3((0,0,h))
    for a,b_ in zip(P,P[1:]):
        L=np.linalg.norm(b_-a)
        if L<.05: continue
        B.bute_barre(a+up,b_+up,.05);B.bute_barre(a+up*.5,b_+up*.5,.05);ba(B,a+up,b_+up,.12,.07)
        if B.loin: continue
        r=R(a,(b_-a)/L,Z3);k=max(1,round(L/1.7));[B.barre(a+(b_-a)*i/k,a+(b_-a)*i/k+up,X3,.09,.09,POU,0,False) for i in range(k+1)];ba(B,a+(0,0,.12),b_+(0,0,.12),.06,.08)
        if plein: n=max(2,round(L/(.17 if B.pres else .34)));[FA._bo(B,r,L*(i+.12)/n,L*(i+.88)/n,.16,h-.05,-.015,.015,PE,'zZ',t) for i in range(n)]
        else: ba(B,a+up*.55,b_+up*.55,.05,.09)
def escal(B,p0,d,L,H,w=1.3,g=(1,1),t=VE_):
    """an open wooden stair. p0: middle of the foot, d: the way one climbs"""
    d=u3((d[0],d[1],0));q=u3((-d[1],d[0],0));p0=u3(p0);r=R(p0,d,q);S_=d*L+u3((0,0,H));n=round(H/(.19 if B.pres else .38))
    if B.loin: B.face(r,[(0,-w/2,0),(L,-w/2,H),(L,w/2,H),(0,w/2,0)],PLA)
    else: [B.barre(p0+q*e*(w/2-.04)-(0,0,.10),p0+q*e*(w/2-.04)-(0,0,.10)+S_,Z3,.07,.30,POU,0,True) for e in(-1,1)];[B.boite(r,L*i/n,L*(i+1)/n+.04,-w/2+.07,w/2-.07,H*(i+1)/n-.05,H*(i+1)/n,PLA,'xXzZ') for i in range(n)]
    B.bute([r.p(-.02,-w/2,0),r.p(L,-w/2,H),r.p(L,w/2,H),r.p(-.02,w/2,0)]);B.bute([r.p(-.02,w/2,-.25),r.p(L,w/2,H-.25),r.p(L,-w/2,H-.25),r.p(-.02,-w/2,-.25)])
    for e,on in zip((1,-1),g): on and garde_b(B,[p0+q*e*(w/2-.03),p0+q*e*(w/2-.03)+S_],.95)
def ferme_b(B,x,W,he,yr,zr,s=.2,avant=True):
    """a wooden truss across y: tie beam, rafters up to (yr, zr), two posts, two braces"""
    if B.loin: return
    ba(B,(x,-W,he),(x,W,he),s,s*1.4);f=lambda y:he+(zr-he)*(W-abs(y))/(W-yr)
    for e in((-1,1) if avant else (1,)):
        ba(B,(x,e*W,he),(x,e*yr,zr),s,s*1.2,None,0,X3);ba(B,(x,e*W*.45,he),(x,e*W*.45,f(W*.45)),s*.8,s*.8,None,0,X3)
        if B.pres: ba(B,(x,e*W*.45,he+.1),(x,e*W*.75,f(W*.75)-.05),s*.6,s*.6,None,0,X3);ba(B,(x,e*W*.45,he+.1),(x,e*yr*1.2,f(yr*1.2)-.1),s*.6,s*.6,None,0,X3)
    ba(B,(x,-yr,zr-.05),(x,yr,zr-.05),s*.8,s*.8)
def rondin(B,a,b_,ra,k=0):
    a,b_=u3(a),u3(b_);d=N3(b_-a);B.tube([a,b_],ra,ECO,12 if B.pres else 10,a0=k,a1=k+2*math.pi)
    if B.loin: return
    e=N3(np.cross(d,Z3));f=np.cross(d,e);n=12 if B.pres else 6;A=[k+2*math.pi*i/n for i in range(n)]
    for p,s in((a,-1),(b_,1)): P=np.array([p+(e*math.cos(t)+f*math.sin(t))*ra for t in(A if s>0 else A[::-1])]);B.tri(BOU,P,d*s,np.array([(.5+.485*math.cos(t),.5+.485*math.sin(t)) for t in(A if s>0 else A[::-1])]))
def fv(B,r,q,num=0,pierre=False,vol=False,t=VE_): verr(B,r,q,num,t,PIE if pierre else POU);vol and volets(B,r,q,VE_)
def lampion(B,r,x,y): FA.lanterne_mur(B,r,x,y,1.1,6.)
def murb(B,p,q,z0,z1,m,T=(),mi=None,ep=.22): return mur_p(B,p,q,z0,z1,m,T,ep,mi or BH)
RV,TUI,TOI,CHA,PAI,SIL,CHP=_m('rv','rv',2.,'v','bv'),_m('tui','tui',2.2),_m('toi','toi',2.4,None,'tav'),_m('cha','cha',2.),_m('pai','pai',1.5,'u'),_m('sil','sil',2.),_m('chp','chp',4.)
SPI,BLE,BLD,TOM,CIT,SAL=('ind_im_enduit_bo_spi',*['ind_grille_bo_'+k for k in('ble','bled','tom','cit','sal')])
CRW,_dl='ind_im_enduit_bo_crm',b.MATS.get(DL) or MATV.get(DL) or FA.MATN.get(DL) or MATL.get(DL);MATL[CRW]=dict(couleur='bo_crm_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.8,metal=0.,verre=False);COTE[CRW]=1.5
DLO=DL;DL='ind_im_enduit_bo_dal';MATL[DL]=dict(_dl,couleur='bo_dal_col.webp');COTE[DL]=COTE[DLO]
_K=kit31.Kit;_boi,_bar=_K.boite,_K.barre
def _boite(self,r,x0,x1,y0,y1,z0,z1,m,f='xXyYZ',t=0,*a,**k): return _boi(self,r,x0,x1,y0,y1,z0,z1,*((CRW,f,0) if m==PE and t==CREM else (m,f,t)),*a,**k)
def _barre(self,a,b_,up,w,h,m,t=0,*q,**k): return _bar(self,a,b_,up,w,h,*((CRW,0) if m==PE and t==CREM else (m,t)),*q,**k)
_K.boite,_K.barre=_boite,_barre      # cream paint: warm painted wood, no more worn grey metal
MATL[SPI]=dict(couleur='bo_spi_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SPI]=1.
for _k,_n in((BLE,'ble'),(BLD,'bled'),(TOM,'tom'),(CIT,'cit'),(SAL,'sal')): MATL[_k]=dict(couleur='bo_%s_col.webp'%_n,rugosite=.95,metal=0.,verre=False);COTE[_k]=1.
FA_=FA._bo;UP=np.array([0,0,1.])
def cad(B,r,q,l=.16,z0=-.05,z1=.09,t=CREM,bas=False):
    """a painted frame round an opening"""
    a,b_,c,d=q
    if B.loin: return
    for k in((a-l,a,c,d+l),(b_,b_+l,c,d+l),(a,b_,d,d+l)): FA_(B,r,*k,z0,z1,PE,'xXyYzZ',t)
    bas and FA_(B,r,a-l-.05,b_+l+.05,c-.12,c,z0,z1+.05,PE,'xXyYzZ',t)
def fe(B,r,q,num=0,pierre=False,vol=False):
    """window: small panes; stone lintel and sill, or a cream frame ; red oxide shutters"""
    verr(B,r,q,num,CREM,PIE if pierre else None);pierre or cad(B,r,q,.13,-.05,.07,CREM,True)
    if vol and not B.loin:
        a,b_,c,d=q;w=(b_-a)/2
        for x in(a-.16-w,b_+.16): FA_(B,r,x,x+w,c,d,.0,.05,RV,'xXyYZ');B.pres and [FA_(B,r,x+.02,x+w-.02,y,y+.09,.05,.075,PE,'xXyYZ',CREM) for y in(c+.18,d-.28)]
def vantail(B,r,x0,y0,w,h,z=.10,dos=False):
    """a barn leaf: oxide boards, cream frame and crosses"""
    if B.loin: return
    f=r.a(x0,y0,z);FA_(B,f,0,w,0,h,0,.06,RV,'xXyYzZ');n=2 if h>2.6 else 1
    for s in((1,-1) if dos else (1,)):
        g=f if s>0 else R(f.p(w,0,.06),-f.x,f.y);m=.16
        for q in((0,w,0,m),(0,w,h-m,h),(0,m,m,h-m),(w-m,w,m,h-m))+(((m,w-m,h/2-m/2,h/2+m/2),) if n==2 else ()): FA_(B,g,*q,.06,.10,PE,'xXyYZ',CREM)
        for k in range(n):
            a,b_=(m,h/n-m/2) if k==0 else (h/2+m/2,h-m)
            if B.pres: [B.barre(g.p(m,ya,.078),g.p(w-m,yb,.078),g.z,.13,.035,PE,CREM,False) for ya,yb in((a+.05,b_-.05),(b_-.05,a+.05))]
    B.bloc(f,0,w,0,h,0,.1)
def cyl(B,cx,cy,Ra,z0,z1,m,n=24,t=0,trous={},dedans=False,bute=True):
    """a round wall with smooth light; trous: facet -> height of the hole"""
    k=COTE.get(m,1)
    for i in range(n):
        zb=trous.get(i,z0)
        if zb>=z1: continue
        A=[2*math.pi*i/n,2*math.pi*(i+1)/n];Q=[(A[0],zb),(A[1],zb),(A[1],z1),(A[0],z1)];Q=Q[::-1] if dedans else Q;s=-1 if dedans else 1
        P=np.array([(cx+Ra*math.cos(a),cy+Ra*math.sin(a),z) for a,z in Q]);B.tri(m,P,np.array([(s*math.cos(a),s*math.sin(a),0.) for a,_ in Q]),np.array([(a*Ra/k,-z/k) for a,z in Q]),t);bute and B.bute(list(P))
def roule(B,x,y,z,ra=.75,L=1.25,g=0.,cout=True):
    """a round bale lying down, its axis along y (turned by g degrees)"""
    n=20 if B.pres else 12 if B.moyen else 8;c,s=math.cos(math.radians(g)),math.sin(math.radians(g));T=lambda u,v,w:(x+u*c-v*s,y+u*s+v*c,z+w);A=[2*math.pi*i/n for i in range(n+1)];zz=lambda a:max(0.,ra-.05+ra*math.sin(a))
    for a,b_ in zip(A,A[1:]): P=np.array([T(ra*math.cos(q),v,zz(q)) for q,v in((a,L/2),(b_,L/2),(b_,-L/2),(a,-L/2))]);P=P[::-1];N=np.array([(math.cos(q)*c,math.cos(q)*s,math.sin(q)) for q in(a,a,b_,b_)]);B.tri(PAI,P,N,np.array([(q*ra/1.5,v/1.5) for q,v in((a,-L/2),(b_,-L/2),(b_,L/2),(a,L/2))][::-1])[[3,2,1,0]][[0,3,2,1]] if 0 else np.array([(a*ra/1.5,-L/3),(b_*ra/1.5,-L/3),(b_*ra/1.5,L/3),(a*ra/1.5,L/3)]),0)
    for e in(-1,1): q=A[:-1] if e<0 else A[:-1][::-1];P=np.array([T(ra*math.cos(a),e*L/2,zz(a)) for a in q]);B.tri(SPI,P,np.array([-s*e,c*e,0.]),np.array([(.5+.49*math.cos(a),.5+.49*math.sin(a)) for a in q]),0)
    if cout: H=[(-.72,.3),(-.42,.05),(.42,.05),(.72,.3),(.72,1.05),(.4,1.4),(-.4,1.4),(-.72,1.05)];a_,b_=[[T(u*ra/.75,e*L/2,w*ra/.75) for u,w in H] for e in(-1,1)];B.bute(b_);B.bute(a_[::-1]);[B.bute([a_[i],b_[i],b_[(i+1)%8],a_[(i+1)%8]][::-1]) for i in range(8)]
# ---------------------------------------------------------------- 1. la grange : 22 x 13 m, toit brise, fenil a l'etage (pignon x mini, vers le champ)
def grange(B):
    F,G,he,zk,hf,X,Y,K=.12,4.4,5.,8.4,10.6,11.,6.5,4.;p1,p2=(zk-he)/(Y-K),(hf-zk)/K;zt=lambda y:np.minimum(he+p1*(Y-abs(y)),zk+p2*(K-abs(y)));c=cotes((-X,X,-Y,Y));dalle_poly(B,rect(-X,X,-Y,Y),F,.7,(),m=COU,mb=PIB);B.dedans.append((-X,-Y,X,Y,0,9.6));fn=lambda a:zt(a-Y)-.12
    WT=[(4.4,8.6,F,3.9),(5.3,7.7,G,6.7),(.65,1.65,1.5,2.8),(11.35,12.35,1.5,2.8),(5.95,7.05,8.35,9.35)];ET=[(2.3,3.6,G,6.5),(9.4,10.5,1.5,2.8),(5.95,7.05,1.5,2.8),(7.4,8.6,5.3,6.6),(5.95,7.05,8.35,9.35)]
    for s,T in(('W',WT),('E',ET)):
        r,L_=FA.repere(*c[s]);tympan(B,r,0,2*Y,-.2,fn,RV,0,T,(BV,0),'plat',.24);FA.soubassement(B,r,2*Y,.0,1.0,.13,PIB,[t[:2] for t in T if t[2]<1]);[fe(B,r,t,10+i) for i,t in enumerate(T) if t[2] not in(F,G)]
        if B.loin: [FA_(B,r,*t,0,.03,PE,'Z',SOMBRE) for t in T[:2] if s=='W'];continue
        [cad(B,r,t,.2,-.27,.10) for t in T if t[2] in(F,G)];[FA_(B,r,a-.13,a+.13,1.0,5.,-.01,.08,PE,'xXZ',CREM) for a in(.12,12.88)]
        if s=='W':
            vantail(B,r,2.12,F,2.08,3.85);vantail(B,r,8.8,F,2.08,3.85);FA_(B,r,1.9,11.1,4.02,4.16,.08,.27,PE,'xXyYzZ',ACI);vantail(B,r,3.98,G+.03,1.1,2.25,.03);vantail(B,r,7.92,G+.03,1.1,2.25,.03);ens(B,r,'nom',6.5,7.5,4.6,.06);[lampion(B,r,x,4.75) for x in(2.9,10.1)]
        else: huis(B,r,2.3,3.6,G,6.5,CREM,.24,False);lampion(B,r,7.95,2.5)
    ST=[(14.,17.4,F,3.7),(1.2,2.3,1.5,2.8),(11.6,12.7,1.5,2.8)];r,L_=murb(B,*c['S'],-.2,he-.1,RV,ST,BV);FA.soubassement(B,r,L_,.0,1.0,.13,PIB,[ST[0][:2]]);[fe(B,r,t,30+i) for i,t in enumerate(ST[1:])];cad(B,r,ST[0],.2,-.27,.10);vantail(B,r,17.62,F,3.3,3.65);B.loin or (FA_(B,r,13.7,21.2,3.92,4.06,.08,.27,PE,'xXyYzZ',ACI),lampion(B,r,13.2,2.7),[FA_(B,r,a-.13,a+.13,1.0,4.9,-.01,.08,PE,'xXZ',CREM) for a in(.12,7.,21.88)])
    NT=[(15.,16.4,F,2.6)]+[(a,a+1.1,1.5,2.8) for a in(1.6,5.6,10.,19.4)];r,L_=murb(B,*c['N'],-.2,he-.1,RV,NT,BV);FA.soubassement(B,r,L_,.0,1.0,.13,PIB,[NT[0][:2]]);[fe(B,r,t,40+i) for i,t in enumerate(NT[1:])];huis(B,r,*NT[0],CREM);B.loin or [FA_(B,r,a-.13,a+.13,1.0,4.9,-.01,.08,PE,'xXZ',CREM) for a in(.12,8.3,14.,21.88)];FA.descente(B,r,.4,.0,4.3,CREM)
    # le toit brise : pan raide, pan doux, avancee au-dessus de la porte a foin
    x0,x1,ye=-X-.9,X+.9,Y+.6;ze=he-.6*p1
    for s in(-1,1):
        pan_ard(B,(x0,s*ye,ze),(x1,s*ye,ze),(x1,s*K,zk),(x0,s*K,zk),(),BH,.15,TOI);nap(B,[(x0,s*(K+.12),zk-.04),(x1,s*(K+.12),zk-.04),(x1,0,hf),(x0-1.5,0,hf)],BH,.15,TOI)
        riv(B,(x0,s*ye,ze),(x1,s*ye,ze),.24,CREM);[riv(B,(x,s*ye,ze),(x,s*K,zk),.3,CREM) for x in(x0,x1)];riv(B,(x1,s*K,zk),(x1,0,hf),.3,CREM);riv(B,(x0,s*K,zk),(x0-1.5,0,hf),.3,CREM);riv(B,(x0,s*(K+.12),zk-.02),(x1,s*(K+.12),zk-.02),.1,CREM)
    bx(B,SOL,x0-1.5,x1,-.17,.17,hf-.05,hf+.08,PE,'xXyYZ',VE_);ba(B,(-X-2.1,0,hf-.33),(-X+.2,0,hf-.33),.2,.26,None,0,Z3,True)
    if B.pres: B.tube([(-X-1.6,0,hf-.45),(-X-1.6,0,7.2)],.016,PE,5,SOMBRE);B.tour((-X-1.6,0,6.9),[(0,0),(.09,.04),(.1,.2),(.04,.3),(0,.3)],PE,8,ACI)
    # lanternon et girouette
    a=.8;zb,zh=hf-.6,hf+1.
    for xl in(1.5,):
        bx(B,SOL,xl-a,xl+a,-a,a,hf-.5,zh,RV,'yY');[FA._tri(B,[(xl+i*a,0,hf-.02),(xl+i*a,a,hf-.46),(xl+i*a,a,zh),(xl+i*a,-a,zh),(xl+i*a,-a,hf-.46)],RV,0,(i,0,0)) for i in(-1,1)];ba(B,(-X,0,hf-.3),(X,0,hf-.3),.24,.32);B.loin or [bx(B,SOL,xl+i*a-.08,xl+i*a+.08,j*a-.08,j*a+.08,hf-.5,zh,PE,'xXyY',CREM) for i in(-1,1) for j in(-1,1)];hip(B,(xl-a,xl+a,-a,a),zh,.9,.35,VE_)
        if B.pres: [FA_(B,R((xl+ox*(a+.0),oy*(a+.0),zb+.75),(-oy,ox,0),Z3),-.5,.5,k*.16,k*.16+.09,.0,.05,PE,'yYZ',CREM) for ox,oy in((1,0),(-1,0),(0,1),(0,-1)) for k in range(4)];B.tube([(xl,0,zh+.8),(xl,0,zh+2.1)],.025,PE,6,SOMBRE);B.tube([(xl-.55,0,zh+1.75),(xl+.45,0,zh+1.75)],.02,PE,5,DORE);B.tri(PE,np.array([(xl+.35,0,zh+1.6),(xl+.75,0,zh+1.75),(xl+.35,0,zh+1.9)]),np.array([0,-1.,0]),np.zeros((3,2)),DORE);B.tour((xl,0,zh+2.05),[(0,0),(.08,.06),(0,.16)],PE,8,DORE)
    # charpente : poteaux en deux files, entraits hauts, fenil
    for x in(-7.33,-3.67,0.,3.67,7.33):
        [pot(B,x,s*K,F,zk-.25,.24) for s in(-1,1)]
        if B.loin: continue
        ba(B,(x,-K,zk-.32),(x,K,zk-.32),.2,.28);[(ba(B,(x,s*(Y-.2),he-.05),(x,s*K,zk-.3),.16,.2,None,0,X3),ba(B,(x,s*K,zk-.3),(x,0,hf-.3),.16,.2,None,0,X3),B.pres and (ba(B,(x,s*K,zk-1.6),(x,s*(K-1.4),zk-.4),.13,.14,None,0,X3),ba(B,(x,s*1.2,zk-.3),(x,0,hf-.6),.12,.13,None,0,X3))) for s in(-1,1)]
    B.pres and [ba(B,(-X+.1,s*y,float(zt(y))-.3),(X-.1,s*y,float(zt(y))-.3),.12,.16) for y in(K,2.,5.4) for s in(-1,1)]
    I=X-.24;J=Y-.24;K_=dict(m=PLA,mb=BH);dalle_poly(B,rect(0.,I,-J,J),G,.22,(),**K_);dalle_poly(B,rect(-I,-8.4,-J,J),G,.22,(),**K_);dalle_poly(B,rect(-8.4,0.,4.15,J),G,.22,(),**K_);[ba(B,(x,-J,G-.36),(x,J,G-.36),.24,.28) for x in(.12,3.67,7.33,-8.52)];ba(B,(-8.4,4.25,G-.34),(0,4.25,G-.34),.18,.24)
    garde_b(B,[(.04,-4.1,G),(.04,4.2,G),(-8.4,4.2,G),(-8.4,-J,G)],1.0,False);escal(B,(-6.5,-4.9,F),(1,0),6.5,G-F,1.4,(1,0))
    for x in(3.67,7.33): bx(B,SOL,x-.05,x+.05,2.5,J,F,1.55,BH,'xXyYZ',0,True);ba(B,(x,2.5,1.6),(x,J,1.6),.14,.1)
    # l'escalier du dehors vers le fenil
    xe=X+.95;escal(B,(xe,3.5,0.),(0,-1),6.2,G,1.3,(1,0));dalle_poly(B,rect(X,X+1.62,-4.5,-2.68),G,.18,(),**K_);garde_b(B,[(X+1.57,-2.75,G),(X+1.57,-4.45,G),(X+.05,-4.45,G)]);[pot(B,X+1.5,y,-.3,G-.15,.16) for y in(-4.38,-2.8)]
    if B.pres: lampe_halle(B,-4.6,0,6.3);lampe_halle(B,5.5,0,7.);[lampe(B,x,y,G-.24,1.9,9.) for x,y in((5.5,-1.),(5.5,4.),(-9.8,0.))];butte(B,1.6,1.2,.5,PAI,3,-6.2,2.2,F,True)
# ---------------------------------------------------------------- 2. la ferme : pierre creme, galerie, lucarnes (facade : y mini)
def ferme(B):
    F0,F1,he,p,X,Y=.45,3.35,4.6,1.,6.5,4.5;hf=he+p*Y;zt=lambda y:he+p*(Y-abs(y));c=cotes((-X,X,-Y,Y));B.dedans.append((-X,-Y,X,Y,F0,8.4));st=dict(FA.STYLES['pierre'])
    dalle_poly(B,rect(-X,X,-Y,Y),F0,.8,(),m=PLA,mb=PIE);dalle_poly(B,rect(-X+.22,X-.22,-4.28,4.28),F1,.24,[(.4,4.75,2.25,3.8)],m=PLA,mb=BH)
    w=lambda *A:[(a-.55,a+.55,1.35,2.75) for a in A];RT=dict(S=[(5.8,7.2,F0,2.75)]+w(2.,4.1,8.9,11.),N=[(8.8,10.2,F0,2.65)]+w(4.,11.6))
    for i,(s,T) in enumerate(RT.items()):
        r,L_=murb(B,*c[s],-.3,he-.04,PIB,T,PLAF);[fe(B,r,t,100+i*9+k,True,s=='S') for k,t in enumerate(T) if t[2]>1];FA.soubassement(B,r,L_,.0,.45,.10,PIE,[T[0][:2]]);huis(B,r,*T[0],CREM);B.loin or [FA_(B,r,*q,-.02,.09,PIE,'xXyYZ') for a,b_ in(T[0][:2],) for q in((a-.32,a-.09,F0,2.85),(b_+.09,b_+.32,F0,2.85),(a-.4,b_+.4,2.85,3.12))];s=='N' and emmarch(B,r,8.6,10.4,F0,2);FA.descente(B,r,.35,.0,4.2,CREM)
    for i,(s,T) in enumerate(dict(E=w(2.2,6.8)+[(2.7,3.8,4.2,5.6),(5.2,6.3,4.2,5.6)],W=w(1.7,7.3)+[(1.6,2.6,4.2,5.4),(6.4,7.4,4.2,5.4)]).items()):
        r,L_=FA.repere(*c[s]);tympan(B,r,0,9,-.3,lambda a:he-.12+p*(Y-abs(a-Y)),PIB,0,T,(PLAF,0),'plat',.24);[fe(B,r,t,130+i*9+k,True,k<2) for k,t in enumerate(T)];FA.soubassement(B,r,9,.0,.45,.10,PIE,[]);B.loin or FA_(B,r,-.05,9.05,F1-.1,F1+.12,-.02,.07,PIE,'xXyYZ')
        if B.pres: [FA_(B,r,*((0,l) if e==0 else (9-l,9)),z,z+.36,-.02,.05,PIE,'xXyYZ') for e in(0,1) for k in range(10) for z,l in((.5+k*.41,.52 if k%2 else .3),)]
    for s in 'SN':
        r,L_=FA.repere(*c[s]);B.pres and [FA_(B,r,*((0,l) if e==0 else (L_-l,L_)),z,z+.36,-.02,.05,PIE,'xXyYZ') for e in(0,1) for k in range(10) for z,l in((.5+k*.41,.3 if k%2 else .52),)]
    # le toit de tuiles et ses lucarnes ouvertes
    x0,x1,ye=-X-.6,X+.6,Y+.5;q2=math.sqrt(1+p*p);dep=lambda k:k/p
    try: dep.z0=he
    except Exception: pass
    ard=FA.ARD;FA.ARD=TUI
    for s,XL in(('S',(-3.9,0.,3.9)),('N',(-3.9,))):
        e=-1 if s=='S' else 1;H=[(x-x0-.6,x-x0+.6,.92,2.86) for x in XL] if s=='S' else [(x-x0-.6,x-x0+.6,.92,2.86) for x in XL]
        pan_ard(B,(x0,e*ye,zt(ye)),(x1,e*ye,zt(ye)),(x1,0,hf),(x0,0,hf),() if B.loin else H,BH,.15,TUI);r,_=FA.repere(*c[s])
        for i,x in enumerate(XL): lucarne_o(B,r,(x+X if s=='S' else X-x),he+.12,st,(150+i,3),dep,1.1,1.35,CREM)
        riv(B,(x0,e*ye,zt(ye)),(x1,e*ye,zt(ye)),.2,CREM);[riv(B,(x,e*ye,zt(ye)),(x,0,hf),.24,CREM) for x in(x0,x1)]
    FA.ARD=ard;bx(B,SOL,x0,x1,-.16,.16,hf-.06,hf+.09,PE,'xXyYZ',VE_);ba(B,(x0+.1,0,hf-.3),(x1-.1,0,hf-.3),.2,.3)
    # la grande cheminee de pierre contre le pignon, son foyer dedans
    bx(B,SOL,-X-1.05,-X,-.95,.95,-.6,4.6,PIB,'xXyYZ',0,True);bx(B,SOL,-X-.9,-X-.03,-.6,.6,4.6,10.6,PIB,'xXyYZ',0,True);B.loin or (bx(B,SOL,-X-1.12,-X,-1.02,1.02,4.55,4.75,PIE,'xXyYzZ'),bx(B,SOL,-X-1.02,-X+.07,-.72,.72,10.6,10.8,PIE,'xXyYzZ'));B.pres and [B.tour((-X-.47,y,10.8),[(.15,0),(.13,.4),(.16,.44),(.11,.45)],PE,8,VE_) for y in(-.3,.3)]
    xi=-X+.21
    if not B.loin:
        [bx(B,SOL,xi,xi+.59,y0,y1,F0,F0+1.2,PIB,'xXyY') for y0,y1 in((-1.05,-.6),(.6,1.05))];bx(B,SOL,xi,xi+.69,-1.2,1.2,F0+1.2,F0+1.4,POU,'xXyYzZ',0,False,'y');bx(B,SOL,xi,xi+.34,-.85,.85,F0+1.4,F1-.25,PIB,'xXyY');bx(B,SOL,xi,xi+.07,-.6,.6,F0,F0+1.2,NOI,'X')
        if B.pres: [rondin(B,(xi+.29,-.4+k*.05,F0+.12+.17*k),(xi+.39,.4-k*.05,F0+.12+.17*k),.09) for k in range(2)];B.lampes.append((xi+.8,0.,F0+.6,(1.7,.95,.42),5.,False))
    B.bloc(SOL,xi,xi+.59,-1.05,1.05,F0,F0+1.3)
    # la galerie : dalles, six poteaux creme sur des des de pierre, toit de tuiles bas
    yg=-7.4;dalle_poly(B,rect(-X,X,yg,-Y),F0,.8,(),m=DL,mb=PIB,sauf=(2,));rg=R((0,yg,0),X3,Z3);emmarch(B,rg,-1.6,1.6,F0,2);PX=(-6.25,-4.1,-1.75,1.75,4.1,6.25)
    for x in PX: bx(B,SOL,x-.22,x+.22,yg+.03,yg+.47,F0,F0+.75,PIB,'xXyYZ',0,True);pot(B,x,yg+.25,F0+.75,2.95,.18,PE,CREM);[ba(B,(x+s*.06,yg+.25,2.35),(x+s*.6,yg+.25,2.85),.09,.1,PE,CREM,Y3) for s in(-1,1) if abs(x+s*.6)<6.6]
    B.loin or [ba(B,(-6.5,yg+.25,2.98),(6.5,yg+.25,2.98),.2,.24,PE,CREM)];pan_ard(B,(-7.,yg-.3,2.95),(7.,yg-.3,2.95),(7.,-Y,4.02),(-7.,-Y,4.02),(),BH,.12,TUI);riv(B,(-7.,yg-.3,2.95),(7.,yg-.3,2.95),.18,CREM);[riv(B,(x,yg-.3,2.95),(x,-Y,4.02),.18,CREM) for x in(-7.,7.)]
    [garde_b(B,q,.9,True,CREM) for q in([(-1.95,yg+.25,F0),(-6.25,yg+.25,F0),(-6.25,-Y,F0)],[(1.95,yg+.25,F0),(6.25,yg+.25,F0),(6.25,-Y,F0)])]
    if B.pres: [(bx(B,SOL,x-.6,x+.6,yg-.02,yg+.2,F0+.62,F0+.86,POU,'xXyYzZ'),touffe(B,x,yg+.09,F0+.80,.52,.13,.28,7+i)) for i,x in enumerate((-5.1,-2.95,2.95,5.1))];[lampe(B,x,-6.,3.12,1.7,7.) for x in(-3.3,3.3)]
    rs=FA.repere(*c['S'])[0];lampion(B,rs,7.75,2.05)
    # dedans : une cloison, l'escalier, le grenier ouvert sous les poutres
    cl2(B,(1.15,-4.28),(1.15,1.95),F0,F1-.24,BH,BH,(3.2,),.14,1.4,2.2,CREM);escal(B,(4.5,3.0,F0),(-1,0),4.1,F1-F0,1.4,(1,0));garde_b(B,[(.55,2.2,F1),(4.82,2.2,F1),(4.82,3.85,F1),(.55,3.85,F1)]);[ba(B,(x,-4.28,F1-.34),(x,4.28 if x<.4 else 2.2,F1-.34),.18,.2) for x in(-4.,-1.9,2.3,4.6)]
    for x in(-3.9,-1.3,1.3,3.9): ba(B,(x,-3.2,5.75),(x,3.2,5.75),.16,.2);[ba(B,(x,s*4.25,he+.05),(x,0,hf-.3),.14,.18,None,0,X3) for s in(-1,1)] if abs(x)<3 else None
    bas_mur(B,(-X+.22,X-.22,-4.28,4.28),F0,[(-.9,.9,-5,-4),(-3.9,-2.1,4,5),(-7,-X+.8,-1.3,1.3)],0,.85,CREM,BV)
    if B.pres: [lampe(B,x,y,F1-.26,1.9,8.) for x,y in((-3.,-1.),(3.4,-1.6))];[lampe_halle(B,x,.3,5.1) for x in(-2.6,2.6)]
# ---------------------------------------------------------------- 3. les deux silos et leur passerelle
def silos(B):
    F,G,Ra,H=.12,4.4,2.8,10.4;[dalle_poly(B,[(cx+(Ra+.08)*math.cos(2*math.pi*i/24),(Ra+.08)*math.sin(2*math.pi*i/24)) for i in range(24)],F,.7,(),m=DL,mb=PIB) for cx in(-4.2,4.2)]
    for k,cx in enumerate((-4.2,4.2)):
        D_=[17,18]+([0,23] if k==0 else [11,12]);tr={i:F+2.35 for i in D_};n=10 if B.loin else 24;tr={} if B.loin else tr;cyl(B,cx,0,Ra+.16,-.2,F+.95,PIB,n,0,{i:9. for i in tr});cyl(B,cx,0,Ra,.9 if B.loin else F,H,SIL,n,0,tr)
        if B.loin: B.tour((cx,0,H),[(Ra+.25,0),(Ra*.8,.75),(Ra*.42,1.35),(0,1.9)],PE,10,VE_);continue
        cyl(B,cx,0,Ra-.16,F,H,SIL,n,0,tr,True);B.dedans.append((cx-1.9,-1.9,cx+1.9,1.9,F,9.));[(cyl(B,cx,0,Ra+.05,z,z+.16,PE,24,VE_,{},False,False)) for z in(2.75,6.6,H-.2)]
        P=[(cx+(Ra+.16)*math.cos(2*math.pi*i/24),(Ra+.16)*math.sin(2*math.pi*i/24),F+.95) for i in range(24)]
        for i in range(24):
            if i in tr: continue
            a,b_=2*math.pi*i/24,2*math.pi*(i+1)/24;FA._tri(B,[(cx+q*math.cos(g),q*math.sin(g),F+.95) for q,g in((Ra+.2,a),(Ra+.2,b_),(Ra-.02,b_),(Ra-.02,a))],PIE,0,UP)
        for g in(270,0 if k==0 else 180):
            g=math.radians(g);r=R((cx+(Ra-.02)*math.cos(g),(Ra-.02)*math.sin(g),0),(-math.sin(g),math.cos(g),0),Z3);[FA_(B,r,*q,-.26,.26,PE,'xXyYzZ',CREM) for q in((-.88,-.68,-.1,F+2.4),(.68,.88,-.1,F+2.4),(-.95,.95,F+2.3,F+2.52))]
        B.tour((cx,0,H),[(Ra+.02,-.02),(Ra+.28,-.08),(Ra+.28,.02),(Ra*.82,.72),(Ra*.45,1.32),(.42,1.72),(.42,2.1),(.55,2.1),(0,2.5)],PE,24,VE_);B.bute([(cx+2.6*math.cos(a),2.6*math.sin(a),H+.35) for a in np.linspace(0,2*math.pi,9)[:-1]])
        if B.pres: lampe(B,cx,0,5.2,1.8,8.);[B.tube([(cx+s*.22+(1.9 if k else -1.9),2.12,z0_) for z0_ in(.6,H+.1)],.025,PE,5,ACI) for s in(-1,1)];[B.tube([(cx-.22+(1.9 if k else -1.9),2.12,z),(cx+.22+(1.9 if k else -1.9),2.12,z)],.018,PE,4,ACI) for z in np.arange(.9,H,.42)]
    butte(B,1.5,1.3,.8,PAI,5,4.9,.9,0.,True) if B.pres else None
    K_=dict(m=PLA,mb=BH);dalle_poly(B,rect(-4.4,4.4,-4.55,-2.35),G,.18,(),**K_);dalle_poly(B,rect(-1.5,1.5,-2.35,2.4),G,.18,(),**K_);garde_b(B,[(-4.4,-4.5,G),(4.35,-4.5,G),(4.35,-2.75,G)],1.0,False,CREM);garde_b(B,[(-1.45,.7,G),(-1.45,2.35,G),(1.45,2.35,G),(1.45,.7,G)],1.,False,CREM);escal(B,(-10.75,-3.7,0.),(1,0),6.35,G,1.4,(1,1),CREM)
    [pot(B,x,-4.4,-.2,G-.16,.2) for x in(-4.2,0,4.2)];[pot(B,x,2.25,-.2,G-.16,.2) for x in(-1.35,1.35)];B.loin or [ba(B,(-4.4,-4.4,G-.3),(4.4,-4.4,G-.3),.18,.24)]
    # l'elevateur a grain entre les deux, ses deux goulottes
    bx(B,SOL,-.32,.32,2.7,3.34,-.2,13.2,PE,'xXyY',ACI,True);bx(B,SOL,-.55,.55,2.45,3.6,13.2,14.2,PE,'xXyYzZ',VE_);B.loin or [B.tube([(s*.4,3.,13.4),(s*3.9,.5,H+2.05)],.13,PE,8,ACI) for s in(-1,1)];B.pres and [bx(B,SOL,-.36,.36,2.66,3.38,z,z+.1,PE,'xXyYzZ',VE_) for z in(3.,6.,9.,12.)]
# ---------------------------------------------------------------- 4. la serre : fer creme et verre, toit cintre, pavillon au milieu
def _arch(Y,f): Rr=(Y*Y+f*f)/(2*f);return lambda y:math.sqrt(max(0.,Rr*Rr-y*y))-Rr+f
def serre(B):
    F=.12;V=FA.CLAIR;fer=lambda a,b_,w=.05,h=.07,up=Z3:B.loin or B.barre(a,b_,up,w,h,PE,CREM,False);dalle_poly(B,rect(-10,10,-4.8,4.8),F,.7,(),m=DL,mb=PIB)
    def verre(P,n=None): 
        if B.loin: FA._tri(B,P,PE,ACI,n)
        else: FA._tri(B,P,V,0,n)
    def corps(x0,x1,Y,zs,f,pas,porte):
        h=_arch(Y,f);n=6 if B.loin else 12;E=np.linspace(-Y,Y,n+1);xs=np.linspace(x0,x1,round((x1-x0)/pas)+1)
        for s in(-1,1):
            T=[(-1.,1.)] if porte and s<0 else [];segs=[(x0,-1.),(1.,x1)] if T else [(x0,x1)]
            for a,b_ in segs: bx(B,SOL,a,b_,s*Y-.15,s*Y+.15,-.2,.78,PIB,'xXyYZ',0,True);bx(B,SOL,a-.02,b_+.02,s*Y-.2,s*Y+.2,.78,.88,PIE,'xXyYzZ');verre([(a,s*Y,.88),(b_,s*Y,.88),(b_,s*Y,zs),(a,s*Y,zs)],(0,s,0));[B.bute_barre((a,s*Y,z),(b_,s*Y,z),.05) for z in(1.3,1.8)];fer((a,s*Y,1.62),(b_,s*Y,1.62),.05,.05)
            if T: verre([(-1.,s*Y,2.55),(1.,s*Y,2.55),(1.,s*Y,zs),(-1.,s*Y,zs)],(0,s,0));[bx(B,SOL,x-.08,x+.08,s*Y-.1,s*Y+.1,F,zs,PE,'xXyY',CREM,True) for x in(-1.06,1.06)];fer((-1.,s*Y,2.5),(1.,s*Y,2.5),.1,.12)
            fer((x0,s*Y,zs),(x1,s*Y,zs),.12,.16);B.bute_barre((x0,s*Y,zs),(x1,s*Y,zs),.06)
            for x in xs:
                if not(T and abs(x)<.9): fer((x,s*Y,.88),(x,s*Y,zs),.07,.07,X3)
        for a,b_ in zip(E,E[1:]):
            za,zb=zs+h(a),zs+h(b_);nn=(0,(a+b_)/2,2.);P=[(x0,a,za),(x1,a,za),(x1,b_,zb),(x0,b_,zb)];verre(P,nn);B.bute([np.array(q) for q in P])
            if not B.loin: [B.barre((x,a,za),(x,b_,zb),X3,.07 if i%2==0 or not B.pres else .035,.08,PE,CREM,False) for i,x in enumerate(np.linspace(x0,x1,2*(len(xs)-1)+1)) if B.pres or i%2==0]
        for a in E[1:-1][::2]: fer((x0,a,zs+h(a)),(x1,a,zs+h(a)),.045,.05)
        fer((x0,0,zs+f+.03),(x1,0,zs+f+.03),.14,.16);return h
    def bout(x,s,Y,zs,f,bas=None,porte=False):
        h=_arch(Y,f);E=sorted({*[round(float(v),3) for v in np.linspace(-Y,Y,9)],*((-.9,.9) if porte else ())})
        for a,b_ in zip(E,E[1:]):
            m=(a+b_)/2;d=porte and abs(m)<.9;z0=(lambda y:bas(y)) if bas and abs(m)<4. else (lambda y:2.5 if d else .88);P=[(x,a,z0(a)),(x,b_,z0(b_)),(x,b_,zs+h(b_)),(x,a,zs+h(a))]
            if P[2][2]-P[1][2]<.02 and P[3][2]-P[0][2]<.02: continue
            verre(P,(s,0,0));fer((x,b_,z0(b_)),(x,b_,zs+h(b_)),.05,.06,X3);fer((x,a,zs+h(a)),(x,b_,zs+h(b_)),.12,.16,X3)
            if not(bas and abs(m)<4.) and not d: bx(B,SOL,x-.15,x+.15,a,b_,-.2,.78,PIB,'xXyYZ',0,True);bx(B,SOL,x-.2,x+.2,a,b_,.78,.88,PIE,'xXyYzZ');[B.bute_barre((x,a,z),(x,b_,z),.05) for z in(1.3,1.8)]
        if porte: [bx(B,SOL,x-.1,x+.1,y-.08,y+.08,F,2.6,PE,'xXyYZ',CREM,True) for y in(-.95,.95)];fer((x,-1.,2.5),(x,1.,2.5),.1,.14)
        if not bas: fer((x,-Y,zs),(x,Y,zs),.1,.12)
        if B.pres: B.tour((x,0,zs+f+.05),[(.09,0),(.12,.12),(.04,.22),(.03,.75),(0,.85)],PE,8,DORE)
    hb=corps(-10.,-3.,4.,2.35,1.95,1.75,False);corps(3.,10.,4.,2.35,1.95,1.75,False);corps(-3.,3.,4.8,3.3,2.6,1.,True);[bout(s*10.,s,4.,2.35,1.95,None,True) for s in(-1,1)];[bout(s*3.,s,4.8,3.3,2.6,lambda y:2.35+hb(y)) for s in(-1,1)]
    # le lanterneau du pavillon
    zc=5.9;bx(B,SOL,-1.6,1.6,-.6,.6,zc-.12,zc+.45,PE,'xXyY',CREM);hip(B,(-1.6,1.6,-.6,.6),zc+.45,.5,.2,VE_);r=R((0,-4.8,0),X3,Z3);ens(B,r,'serre',0,2.92,2.6,.12)
    # quatre longues planches de culture et le grand bac du milieu
    for s in(-1,1):
        for e in(-1,1):
            xa,xb=sorted((s*3.7,s*8.7));y=e*2.35;w=.75;bx(B,SOL,xa,xb,y-w,y+w,F,.52,PIB,'xXyY',0,True);bx(B,SOL,xa-.04,xb+.04,y-w-.04,y+w+.04,.52,.58,PIE,'xXyYzZ');quad(B,[(xa+.12,y-w+.12,.60),(xb-.12,y-w+.12,.60),(xb-.12,y+w-.12,.60),(xa+.12,y+w-.12,.60)],Z3,TER,bute=False)
            if B.loin: continue
            if s<0:
                for dy in(-.36,.36): cartes(B,TOM,(xa+.2,y+dy,.58),(xb-.2,y+dy,.58),1.5,1.6);B.pres and [cartes(B,TOM,(x,y+dy-.4,.58),(x,y+dy+.4,.58),1.45,1.6,x) for x in np.arange(xa+.5,xb-.2,.9)]
            elif B.pres: [(cartes(B,SAL,(xa+.2,y+dy-.03,.57),(xb-.2,y+dy+.03,.57),.42,1.26),[cartes(B,SAL,(x,y+dy-.21,.57),(x,y+dy+.21,.57),.42,1.26,.005) for x in np.arange(xa+.41,xb-.2,.42)]) for dy in(-.36,.36)]
            else: [cartes(B,SAL,(xa+.2,y+dy,.57),(xb-.2,y+dy,.57),.42,1.26) for dy in(-.36,.36)]
    cyl(B,0,.6,1.05,F,.75,PIB,16 if not B.loin else 8);B.loin or (B.tour((0,.6,.75),[(1.12,0),(1.12,.1),(.86,.1),(.86,.0)],PIE,16),B.tour((0,.6,.70),[(.9,0),(0,.06)],TER,12),B.tube([(0,.6,.7),(.05,.62,2.)],.07,POU,7),[cartes(B,CIT,(-1.05*math.cos(g),.6-1.05*math.sin(g),1.45),(1.05*math.cos(g),.6+1.05*math.sin(g),1.45),2.1,2.1) for g in(.2,.99,1.77,2.56)])
def cartes(B,m,a,b_,h,l,d=0.):
    """an upright picture cut out along its outline, lit from above"""
    a,b_=u3(a),u3(b_);L_=np.linalg.norm(b_-a)/l;deux(B,m,[a,b_,b_+UP*h,a+UP*h],[(d,.998),(d+L_,.998),(d+L_,.002),(d,.002)])
def deux(B,m,P,U,e=.012):
    """a leaf picture seen from both sides: two sheets back to back, else its back is black in the game"""
    P=np.array(P,float);U=np.array(U,float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);up=np.array([0.,0,1]);B.tri(m,P+n*e,up,U,0);B.tri(m,(P-n*e)[::-1],up,U[::-1],0)
# ---------------------------------------------------------------- 5. le hangar a tracteur : toit de chaume, ouvert sur la cour (y mini)
def hangar(B):
    F,X,Y,yr,zr=.12,6.5,3.5,.7,6.;ya,za,yb,zb=-Y-1.15,3.25,Y+.8,2.75;dalle_poly(B,rect(-X,X,-Y,Y),F,.7,(),m=COU,mb=PIB);B.dedans.append((-X,-Y,X,Y,0,5.));zt=lambda y:zr-(zr-za)*(yr-y)/(yr-ya) if y<yr else zr-(zr-zb)*(y-yr)/(yb-yr);zv=np.vectorize(zt,otypes=[float]);c=cotes((-X,X,-Y,Y))
    r,L_=murb(B,*c['N'],-.2,zt(Y)-.12,PIB,[(5.8,7.2,F,2.4),(2.,3.1,1.35,2.35),(9.9,11.,1.35,2.35)],PLAF);[fe(B,r,q,300+i,True) for i,q in enumerate(((2.,3.1,1.35,2.35),(9.9,11.,1.35,2.35)))];huis(B,r,5.8,7.2,F,2.4,CREM)
    for s in 'EW': r,L_=FA.repere(*c[s]);g=(lambda a:zv(a-Y)-.16) if s=='E' else (lambda a:zv(Y-a)-.16);tympan(B,r,0,2*Y,-.2,g,RV,0,[(2.9,4.1,3.2,4.2)],(BV,0),'plat',.22);FA.soubassement(B,r,2*Y,.0,1.3,.12,PIB,[]);fe(B,r,(2.9,4.1,3.2,4.2),310);B.loin or [FA_(B,r,a-.13,a+.13,1.3,float(g(a))-.1,-.01,.08,PE,'xXZ',CREM) for a in(.13,6.87)]
    for x in(-6.3,-2.1,2.1,6.3): bx(B,SOL,x-.26,x+.26,-Y-.12,-Y+.4,-.2,.85,PIB,'xXyYZ',0,True);pot(B,x,-Y+.14,.85,3.35,.26);[ba(B,(x+s*.1,-Y+.14,2.3),(x+s*1.05,-Y+.14,3.25),.15,.16,None,0,Y3) for s in(-1,1) if abs(x+s)<6.4]
    B.loin or ba(B,(-X,-Y+.14,3.45),(X,-Y+.14,3.45),.26,.3)
    for x in(-2.1,2.1): B.loin or (ba(B,(x,-Y+.1,3.5),(x,Y-.1,3.5),.2,.26),ba(B,(x,yr,3.5),(x,yr,zr-.4),.18,.18,None,0,X3),ba(B,(x,-Y,zt(-Y)-.3),(x,yr,zr-.35),.16,.2,None,0,X3),ba(B,(x,Y,zt(Y)-.3),(x,yr,zr-.35),.16,.2,None,0,X3))
    # le chaume : 35 cm d'epaisseur, croupes courtes aux deux bouts, faitage de paille cousue
    xe=X+.75;xr=X-.55;e=.34;H=lambda q:[(x,y,z+.16) for x,y,z in q]
    A,B_,C_,D_=(-xe,ya,za),(xe,ya,za),(xe,yb,zb),(-xe,yb,zb);ym,zm=(yr+ya)/2,(zr+za)/2;yn,zn=(yr+yb)/2,(zr+zb)/2;R0,R1=(-xr,yr,zr),(xr,yr,zr)
    nap(B,H([A,B_,(xe,ym,zm),R1,R0,(-xe,ym,zm)]),BH,.30,CHA);nap(B,H([D_,C_,(xe,yn,zn),R1,R0,(-xe,yn,zn)]),BH,.30,CHA);[nap(B,H([(s*xe,ym,zm),(s*xe,yn,zn),(s*xr,yr,zr)]),BH,.30,CHA) for s in(-1,1)]
    for a,b_ in((A,B_),(C_,D_),(A,(-xe,ym,zm)),(B_,(xe,ym,zm)),(D_,(-xe,yn,zn)),(C_,(xe,yn,zn)),((-xe,ym,zm),(-xe,yn,zn)),((xe,ym,zm),(xe,yn,zn))): B.barre(u3(a)+(0,0,.0),u3(b_)+(0,0,.0),Z3,.12,.36,CHA,0,True)
    B.barre(u3(R0)-(.25,0,-.2),u3(R1)+(.25,0,.2),Z3,.75,.2,CHA,0,True);B.pres and [B.barre((x,yr-.42,zr+.17),(x+.45,yr+.42,zr+.17),Z3,.05,.36,POU,0,True) for x in np.arange(-xr,xr-.3,.8)]
    # l'etabli du fond, les outils au mur, une lampe
    bx(B,SOL,-6.2,-3.4 if 0 else -4.4,2.55,3.2,.9,1.0,PLA,'xXyYzZ',0,False);[bx(B,SOL,x-.06,x+.06,2.6,3.15,F,.9,POU,'xXyY') for x in(-6.1,-4.5)];B.bloc(SOL,-6.2,-4.4,2.55,3.2,0,1.)
    if B.pres:
        for i,x in enumerate((-6.,-5.6,-5.2)): B.tube([(x,3.2,1.2),(x,3.2,2.5)],.018,POU,5);[B.tube([(x+k*.07,3.2,1.2),(x+k*.07,3.2,.98 if 0 else 1.02)],.01,PE,4,ACI) for k in(-1,0,1)] if i<2 else FA_(B,R((x,3.24,1.0),X3,Z3),-.12,.12,0,.28,0,.03,PE,'xXyYZz',ACI)
        lampe_halle(B,-2.1 if 0 else 0.,0.,3.1);lampe(B,3.8,.5,3.38,1.8,8.) if 0 else None
# ---------------------------------------------------------------- 6. le sol : cour, chemin, dalles, champ fauche, murets
def muret(B,x0,x1,y0,y1,h=.85,z=-1.):
    bx(B,SOL,x0,x1,y0,y1,z,h,PIB,'xXyY',0,True);bx(B,SOL,x0-.05,x1+.05,y0-.05,y1+.05,h,h+.11,PIE,'xXyYzZ')
def pilier(B,x,y,h=1.8,a=.42): bx(B,SOL,x-a,x+a,y-a,y+a,-1.2,h,PIB,'xXyY',0,True);bx(B,SOL,x-a-.1,x+a+.1,y-a-.1,y+a+.1,h,h+.18,PIE,'xXyYzZ');B.loin or B.tour((x,y,h+.18),[(.12,0),(.26,.16),(.26,.3),(.12,.46),(0,.5)],PIE,10)
import sol_brun as SB
FRG='ind_grille_bo_frange';MATL[FRG]=dict(couleur='bo_frange_col.webp',rugosite=.95,metal=0.,verre=False);COTE[FRG]=1.      # terre brune et bord effiloche (sol_brun.py)
def sol(B):
    sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    Z_=PL.surfaces(sh,AF);ru,da,bat=Z_['ru'],Z_['da'],Z_['bat'];pe=lambda c:float(PL.pente(*c[:2]));p=4. if B.pres else 8. if B.moyen else 40.
    def pose_(G,m,z,t=0,bute=True,pas=None):
        pas=pas or p
        for g0 in sh.get_parts(G):
            x0,y0,x1,y1=g0.bounds
            for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                    for g in sh.get_parts(g0.intersection(sh.box(u,v,u+pas,v+pas))):
                        if g.geom_type!='Polygon' or g.area<.0004: continue
                        for q in([g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))): q=sh.geometry.polygon.orient(q);quad(B,[(*c[:2],z+pe(c)) for c in list(q.exterior.coords)[:-1]],Z3,m,t,bute=bute)
    def bord(G,z,m):
        if B.loin: return
        for g in sh.get_parts(G):
            c=list(sh.geometry.polygon.orient(g).exterior.coords)
            for a,b_ in zip(c,c[1:]): l=math.dist(a,b_);l>.05 and quad(B,[(*a[:2],z-.4+pe(a)),(*b_[:2],z-.4+pe(b_)),(*b_[:2],z+pe(b_)),(*a[:2],z+pe(a))],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),m)
    sp=Z_['sp'];ch=sh.box(99,-44,130,-22);s0=ru.difference(Z_['mur'].buffer(-.06));pose_(s0.difference(ch),COU,0.);pose_(s0.intersection(ch),COU,0.,pas=1.9 if B.pres else 4.);SB.frange(B,sh,ru,lambda u,v:float(PL.pente(u,v)),FRG,'',Z_['mur'],sp,sh.LineString([(PL.U_CH,-50),(PL.U_CH,-16)]));bord(ru.segmentize(2.),0.,COU);pose_(sp,CHP,.02,pas=8. if B.pres else 16.);bord(sp,.02,CHP)
    for q in PL.MURETS: muret(B,*q)
    [pilier(B,49.25,y,1.45,.36) for y in(-41.6,-34.4)];[pilier(B,x,y,1.2,.34) for x,y in((49.25,-55.7),(1.45,-55.7),(1.45,-20.8),(49.25,-20.8))]
    for y,s in((-37.1,-1),(-28.9,1)): pilier(B,104.,y);ya,yb=sorted((y+s*.42,y+s*3.6));muret(B,103.75,104.25,ya,yb,.8,-1.2)
    if B.loin: return
    def voie(P):
        l=sh.LineString(P);l=sh.LineString([l.interpolate(q,True) for q in np.linspace(0,1,40)]);l=sh.LineString([np.mean([l.coords[max(0,min(39,i+j))] for j in range(-3,4)],0) for i in range(40)]);return sh.union_all([l.parallel_offset(.92,k).buffer(.17,cap_style='flat') for k in('left','right')])
    tr=sh.union_all([voie([(111.5,-33),(98,-33),(84,-34),(70,-37),(56,-38),(47,-38)]),voie([(98,-33),(84,-33.5),(66,-30),(50,-24),(41,-20.6)])]).intersection(ru).difference(da)
    pose_(tr.difference(ch),TRA,.012,0,False,20.);pose_(tr.intersection(ch),TRA,.014,0,False,1.9 if B.pres else 4.)
def herbe(B): quad(B,[(-220,-200,-.03),(220,-200,-.03),(220,200,-.03),(-220,200,-.03)],Z3,'ind_herbe2')
# ---------------------------------------------------------------- 7. le petit kit : bottes, ble, tracteur, remorque
def botte(B): roule(B,0,0,0)
def ballots(B):
    """square bales, three layers"""
    if B.loin: bx(B,SOL,-1.35,1.35,-.9,.9,0,1.3,PAI,'xXyYZ');return
    q=random.Random(4)
    for k in range(3):
        for i in range(3-(k==2)):
            for j in range(2): x,y=(i-(2-(k==2))/2)*.9+q.uniform(-.03,.03),(j-.5)*.9+q.uniform(-.03,.03);bx(B,SOL,x-.44,x+.44,y-.43,y+.43,k*.44,k*.44+.43,PAI,'xXyYZ',0,False,'x');B.pres and [bx(B,SOL,x+e*.2-.012,x+e*.2+.012,y-.44,y+.44,k*.44,k*.44+.436,PE,'yYZ',VE_) for e in(-1,1)]
    B.bloc(SOL,-1.33,1.33,-.88,.88,0,.87);B.bloc(SOL,-.88,.88,-.88,.88,.87,1.31)
def ble(B):
    """8 rows of ripe wheat, 8 m long: two leaning pictures a row, one seen from above"""
    L_,Y=4.,2.2;Q=lambda P,U,m:B.tri(m,np.array(P,float),np.array([0,0,1.]),np.array(U,float),0);v=.93
    Q([(-L_,-Y,.74),(L_,-Y,.74),(L_,Y,.74),(-L_,Y,.74)],[(0,2),(8/2.2,2),(8/2.2,0),(0,0)],BLD)
    if B.loin: return
    for k in range(8):
        y=-Y+.55*(k+.5);d=.37*k
        for e in((-1,1) if B.pres else (0,)): deux(B,BLE,*([(-L_,y-e*.02,0),(L_,y-e*.02,0),(L_,y+e*.17,v),(-L_,y+e*.17,v)],[(d+e*.2,.998),(d+e*.2+4,.998),(d+e*.2+4,.002),(d+e*.2,.002)]))
    for x in((-3.4,-1.7,0.,1.7,3.4) if B.pres else ()): deux(B,BLE,[(x,-Y+.4,0),(x+.3,Y-.4,0),(x+.3,Y-.4,.78),(x,-Y+.4,.78)],[(x*.3,.998),(x*.3+1.8,.998),(x*.3+1.8,.1),(x*.3,.1)])
_Z={}
def modele(n):
    m='ind_tv_bo_'+n;MATL[m]=dict(couleur='bo_%s_col.webp'%n,rugosite_metal='bo_%s_arm.webp'%n,rugosite=.5,metal=0.,verre=False);COTE[m]=1.
    if os.path.exists(D+'pret/bo_%s_nor.webp'%n): MATL[m]['relief']='bo_%s_nor.webp'%n
    def f(B):
        z=_Z.setdefault(n,dict(np.load(D+'mod/%s.npz'%n)));A=z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float);B.tri(m,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3));P=z['n0'][...,:3].astype(float);a,b_=P.reshape(-1,3).min(0),P.reshape(-1,3).max(0)
        if n=='tracteur': B.bloc(SOL,a[0]+.1,b_[0]-.1,a[1]+.3,b_[1]-.3,0,1.35);B.bloc(SOL,a[0]+.15,a[0]+1.4,a[1]+.15,b_[1]-.15,0,1.5);return
        q=P.reshape(-1,3);w=abs(q[:,1])>.42*(b_[1]-a[1]);xa,xb=np.percentile(q[w,0],[1,99]);N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);ar=np.linalg.norm(N,axis=1);c_=P.mean(1);g=(N[:,2]>.95*ar)&(abs(c_[:,1])<.3*(b_[1]-a[1]))&(c_[:,0]>xa)&(c_[:,0]<xb)&(c_[:,2]>.5);o=np.argsort(c_[g][:,2]);zl=float(c_[g][o,2][np.searchsorted(np.cumsum(ar[g][o]),ar[g].sum()/2)]) if g.any() else 1.
        k=max(1,int((xb-xa-.2)/1.42));B.pres and print('  remorque : caisse',round(float(xa),2),round(float(xb),2),'plancher',round(zl,2),'bottes',k,flush=True);[roule(B,(xa+xb)/2+(i-(k-1)/2)*1.42,0,zl+.02,.70,1.35,0.,False) for i in range(k)]
        B.bloc(SOL,xa,xb,a[1]+.05,b_[1]-.05,0,zl+.45);B.bloc(SOL,xa+.2,xb-.2,-.66,.66,zl+.4,zl+1.35)
    return f
KIT=dict(bo_botte=botte,bo_ballots=ballots,bo_ble=ble,bo_tracteur=modele('tracteur'),bo_remorque=modele('remorque'))
BX_={}
def avec(n,f):
    def g(B):
        f(B)
        if not B.pres: return
        if not BX_:
            import json
            for n_,a in json.load(open(D+'../manoir/pret/ml_kit_meubles.json'))['assets'].items(): P=a['parts']['near'];BX_[n_]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
        for b_,o,x,y,z,a in PL.DEDANS:
            if b_!=n or o not in BX_: continue
            m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46,'ml_mb_chaisebureau':.48,'ml_mb_club':.55,'ml_mb_canape':.5,'ml_mb_lit_b':.62}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g
TOUS=dict(grange=grange,ferme=ferme,silos=silos,serre=serre,hangar=hangar,sol=sol)
if __name__=='__main__':
    import traceback,json;MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL}
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('bo_kit' if n=='kit' else 'entrepot_bo_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_bo_'+n,rentre(avec(n,TOUS.get(n,herbe))),8)
            [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{c:sum(p['i'] for p in a['parts'][c])//3 for a in list(P_.assets.values())[:1] for c in a['parts']},'col',[a['col']['n'] for a in P_.assets.values()][:4],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-1100:],flush=True)
