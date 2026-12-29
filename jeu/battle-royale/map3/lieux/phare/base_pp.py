"""bat_pp.py [noms] : les 5 batiments de la ferme, son sol et son petit kit (bottes, ble, tracteur, remorque) -> pret/entrepot_pp_<nom>, pret/pp_kit. Repere local de plan_pp.BAT ; z = 0 au sol. bash py.sh bat_pp.py [grange ferme silos serre hangar sol kit herbe]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/phare/donnees')
from formes_pp import *
import plan_pp as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/phare/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_pp_'+n;q=nor or c;MATL[m]=dict(couleur='bo_%s_col.webp'%c,relief='bo_%s_nor.webp'%q,rugosite_metal='bo_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);ECO,COU=_m('eco','eco',1.1,'v'),_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
BOU,SCI='ind_im_enduit_pp_bout','ind_im_enduit_pp_sciure';MATL[BOU]=dict(couleur='bo_bout_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[BOU]=1.;MATL[SCI]=dict(couleur='bo_sciure_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SCI]=2.
PLAF='ind_im_enduit_pp_plaf';MATL[PLAF]=dict(couleur='bo_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5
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
SPI,BLE,BLD,TOM,CIT,SAL=('ind_im_enduit_pp_spi',*['ind_grille_bo_'+k for k in('ble','bled','tom','cit','sal')])
CRW,_dl='ind_im_enduit_pp_crm',b.MATS.get(DL) or MATV.get(DL) or FA.MATN.get(DL) or MATL.get(DL);MATL[CRW]=dict(couleur='bo_crm_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.8,metal=0.,verre=False);COTE[CRW]=1.5
DLO=DL;DL='ind_im_enduit_pp_dal';MATL[DL]=dict(_dl,couleur='bo_dal_col.webp');COTE[DL]=COTE[DLO]
_K=kit31.Kit;_boi,_bar=_K.boite,_K.barre
def _boite(self,r,x0,x1,y0,y1,z0,z1,m,f='xXyYZ',t=0,*a,**k): return _boi(self,r,x0,x1,y0,y1,z0,z1,*((PMAP[t],f,0) if m==PE and t in PMAP else (m,f,t)),*a,**k)
def _barre(self,a,b_,up,w,h,m,t=0,*q,**k): return _bar(self,a,b_,up,w,h,*((PMAP[t],0) if m==PE and t in PMAP else (m,t)),*q,**k)
_tub,_tou=_K.tube,_K.tour
def _tube(self,p,ra,m,n=8,t=0,*q,**k): return _tub(self,p,ra,*((PMAP[t],n,0) if m==PE and t in PMAP else (m,n,t)),*q,**k)
def _tour(self,p,pr,m,n=8,t=0,*q,**k): return _tou(self,p,pr,*((PMAP[t],n,0) if m==PE and t in PMAP else (m,n,t)),*q,**k)
PMAP={CREM:CRW}
_K.boite,_K.barre,_K.tube,_K.tour=_boite,_barre,_tube,_tour      # cream paint: warm painted wood, no more worn grey metal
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
