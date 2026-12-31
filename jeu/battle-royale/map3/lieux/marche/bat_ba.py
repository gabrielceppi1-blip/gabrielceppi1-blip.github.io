"""bat_ba.py [halle cafe boucherie sol kit herbe] : les 3 batiments du marche, la place d un seul morceau, le petit kit (etals, fontaine, grilles) -> pret/entrepot_ba_<nom>, pret/ba_kit. Repere local de plan_ba.BAT. bash py.sh bat_ba.py [noms]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/marche/donnees')
from formes_ba import *
import plan_ba as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/marche/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_ba_'+n;q=nor or c;MATL[m]=dict(couleur='bo_%s_col.webp'%c,relief='bo_%s_nor.webp'%q,rugosite_metal='bo_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);ECO,COU=_m('eco','eco',1.1,'v'),_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
BOU,SCI='ind_im_enduit_ba_bout','ind_im_enduit_ba_sciure';MATL[BOU]=dict(couleur='bo_bout_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[BOU]=1.;MATL[SCI]=dict(couleur='bo_sciure_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SCI]=2.
PLAF='ind_im_enduit_ba_plaf';MATL[PLAF]=dict(couleur='bo_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5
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
SPI,BLE,BLD,TOM,CIT,SAL=('ind_im_enduit_ba_spi',*['ind_grille_bo_'+k for k in('ble','bled','tom','cit','sal')])
CRW,_dl='ind_im_enduit_ba_crm',b.MATS.get(DL) or MATV.get(DL) or FA.MATN.get(DL) or MATL.get(DL);MATL[CRW]=dict(couleur='bo_crm_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.8,metal=0.,verre=False);COTE[CRW]=1.5
DLO=DL;DL='ind_im_enduit_ba_dal';MATL[DL]=dict(_dl,couleur='bo_dal_col.webp');COTE[DL]=COTE[DLO]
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
# ================================================================ BONNE-AFFAIRE
from cases_ba import CASES
E_=D+'../';F0=.05;CLA=FA.CLAIR;SUCRE='ind_im_enduit_ba_prod';EAU='ind_im_enduit_ba_eau';TOI_='ind_im_enduit_ba_toile';N_=dict(relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',metal=0.,verre=False)
MATL.update({SUCRE:dict(couleur='ba_prod_col.webp',rugosite=.8,metal=0.,verre=False),EAU:dict(couleur='ba_eau_col.webp',rugosite=.2,metal=0.,verre=False),TOI_:dict(couleur='ba_toile_col.webp',**N_,rugosite=.95)});COTE.update({SUCRE:1.,EAU:2.,TOI_:2.});FA_=FA._bo;MATL[TUI]=dict(MATL[TUI],couleur='ba_tui_col.webp')      # tuiles passees
# ---------------------------------------------------------------- petites formes
class Tas:
    """many small smooth shapes in one mesh; each takes its colour in one square of the picture of goods"""
    def __init__(s): s.P,s.N,s.U,s.I,s.n=[],[],[],[],0
    def met(s,P,N,U,I_,c): k=CASES[c];s.P.append(P);s.N.append(N);s.U.append((np.array([k%8,k//8])+.08+.84*np.clip(U,0,1))/8);s.I.append(np.array(I_)+s.n);s.n+=len(P)
    def oeuf(s,c,ra,cas,n=(2,5),M=None,fin=1.75):
        """an egg seen from above, down to the angle fin (pi: whole)"""
        a,b_=n;T=[(0.,0.)]+[(fin*(i+1)/a,2*math.pi*(j+.5*i)/b_) for i in range(a) for j in range(b_)];Q=np.array([(math.sin(t)*math.cos(g),math.sin(t)*math.sin(g),math.cos(t)) for t,g in T]);ra=np.array(ra,float);P=Q*ra;N=Q/ra;N/=np.linalg.norm(N,axis=1,keepdims=True)
        U=np.array([((g/(2*math.pi))%1,t/math.pi) for t,g in T]);I_=[(0,1+j,1+(j+1)%b_) for j in range(b_)]+[f for i in range(a-1) for j in range(b_) for p,q,u,v in[(1+i*b_+j,1+i*b_+(j+1)%b_,1+(i+1)*b_+j,1+(i+1)*b_+(j+1)%b_)] for f in((p,u,q),(q,u,v))]
        if M is not None: P,N=P@M.T,N@M.T
        s.met(P+np.array(c,float),N,U,I_,cas)
    def boite(s,x0,x1,y0,y1,z0,z1,cas,f='xXyYZ',M=None,o=(0,0,0)):
        for k,(n,q) in dict(x=((-1,0,0),((x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1))),X=((1,0,0),((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1))),y=((0,-1,0),((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1))),Y=((0,1,0),((x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1))),Z=((0,0,1),((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)))).items():
            if k in f:
                P,N=np.array(q,float),np.array([n]*4,float)
                if M is not None: P,N=P@M.T,N@M.T
                s.met(P+np.array(o,float),N,np.array([(0,1),(1,1),(1,0),(0,0)],float),[(0,1,2),(0,2,3)],cas)
    def fin(s,B): s.n and B.tri(SUCRE,np.concatenate(s.P),np.concatenate(s.N),np.concatenate(s.U),0,np.concatenate(s.I))
def rot(z=0.,x=0.,y=0.):
    c,s=math.cos(z),math.sin(z);A=np.array([[c,-s,0],[s,c,0],[0,0,1.]]);c,s=math.cos(x),math.sin(x);X=np.array([[1.,0,0],[0,c,-s],[0,s,c]]);c,s=math.cos(y),math.sin(y);return A@X@np.array([[c,0,s],[0,1.,0],[-s,0,c]])
def garde_f(B,P,h=1.0):
    """an iron rail with thin bars"""
    P=[u3(p) for p in P];up=u3((0,0,h))
    for a,b_ in zip(P,P[1:]):
        L=np.linalg.norm(b_-a);B.bute_barre(a+up,b_+up,.05);B.bute_barre(a+up*.5,b_+up*.5,.05)
        if B.loin: continue
        B.barre(a+up,b_+up,Z3,.07,.06,PE,VE_,True);B.barre(a+(0,0,.12),b_+(0,0,.12),Z3,.04,.04,PE,VE_,False);k=max(1,round(L/2.4));[B.barre(a+(b_-a)*i/k,a+(b_-a)*i/k+up,X3,.07,.07,PE,VE_,False) for i in range(k+1)];B.barre(a+up*.86,b_+up*.86,Z3,.03,.03,PE,VE_,False)
        if B.pres: n=max(2,round(L/.17));[B.barre(a+(b_-a)*(i+.5)/n+(0,0,.12),a+(b_-a)*(i+.5)/n+up*.86,X3,.02,.02,PE,VE_,False) for i in range(n)]
def fer(B,a,b_,w=.1,h=.1,up=Z3): B.loin or B.barre(a,b_,up,w,h,PE,VE_,False)
def cadran(B,r,x,y,ra,z,s=1):
    """the clock: a round face and its iron ring"""
    a,b_,c,_=CEL['heure'];n=28 if B.pres else 16;A=[2*math.pi*i/n for i in range(n)];A=A if s>0 else A[::-1];q=c/2-4;P=np.array([r.p(x+ra*math.cos(t),y+ra*math.sin(t),z) for t in A]);B.tri(SL,P,u3(r.z)*s,np.array([((a+c/2+s*q*math.cos(t))/2048,(b_+c/2-q*math.sin(t))/2048) for t in A]))
    if s>0 and not B.loin: K=[r.p(x+ra*math.cos(t),y+ra*math.sin(t),z) for t in A];B.tube(K+[K[0]],.09,PE,6 if B.pres else 4,VE_)
def panneau(B,r,k,x,y,w,z):
    """a flat painted sign with a thin green frame"""
    c=CEL[k];h=w*c[3]/c[2];lettre(B,r,k,x,y,w,z+.01)
    if not B.loin: FA_(B,r,x-w/2-.07,x+w/2+.07,y-h/2-.07,y+h/2+.07,z-.06,z,PE,'xXyYzZ',VE_)
def vit(B,r,Q,z=0.): Q=[q for i,q in enumerate(Q) if math.dist(q,Q[i-1])>.02];len(Q)>2 and B.face(r,[(a,y,z) for a,y in Q],CLA,0,uv=np.array([(a/4.,y/3.2) for a,y in Q]))
# ---------------------------------------------------------------- 1. la halle : 34 x 20 m, fer vert, brique, verre
def halle(B):
    he,p,ly,G=6.4,.62,1.9,3.55;zt=lambda y:he+p*(10.-abs(y));zl=zt(ly);hl=zl+1.05;hf=hl+.95;c=cotes((-17.,17.,-10.,10.));l=34/7.;XF=[-17+l*k for k in range(1,7)];ev=.28
    # les quatre murs de brique, percages
    fen=lambda C,y0,y1,w=1.2:[(a-w/2,a+w/2,y0,y1) for a in C];TR=[l*(k+.5)+s*1.02 for k in(0,1,2,4,5,6) for s in(-1,1)]
    T=dict(N=[(15.1,18.9,F0,3.2)]+fen(TR,2.2,4.5),S=[(15.1,18.9,F0,3.0)]+fen(TR,1.15,2.95)+fen(TR+[17-1.02,17+1.02],4.35,5.6),W=[(7.5,12.5,F0,4.2)]+fen((2.4,4.9,15.1,17.6),1.3,3.7),E=[(7.9,12.1,F0,3.4)]+fen((2.4,4.9,15.1,17.6),1.3,3.7))
    for k,(a,b_) in c.items():
        t=T[k];r,L=mur_p(B,a,b_,-.45,6.2,BRI,t,ev,ENDUIT);FA.soubassement(B,r,L,-.4,1.3,.09,PIB,[t[0][:2]])
        for i,q in enumerate(t[1:]): verr(B,r,q,i+7*ord(k),VE_,PIE)
        d=t[0]
        if B.loin: FA_(B,r,*d,0,.03,PE,'Z',SOMBRE)
        else:
            for q in((d[0]-.22,d[0],-.1,d[3]+.22),(d[1],d[1]+.22,-.1,d[3]+.22),(d[0],d[1],d[3],d[3]+.22)): FA_(B,r,*q,-ev-.03,.13,PE,'xXyYzZ',VE_)
            FA_(B,r,d[0],d[1],-.1,F0+.012,-ev,.02,PIE,'Z')
            if k in 'WE':        # imposte vitree au-dessus du passage
                y=d[3]-.85;FA_(B,r,d[0],d[1],y,y+.1,-.2,-.06,PE,'yYzZ',VE_);FA.vitre(B,r,d[0],d[1],y+.1,d[3],-.13,(3,0),CLA);n=8;[FA_(B,r,d[0]+(d[1]-d[0])*i/n-.02,d[0]+(d[1]-d[0])*i/n+.02,y+.1,d[3],-.17,-.09,PE,'xXzZ',VE_) for i in range(1,n)]
            [FA.lanterne_mur(B,r,x,2.15,1.) for x in(d[0]-.62,d[1]+.62)]
        # poteaux de fer, frise, consoles sous le toit
        A=[l*i for i in range(1,7)]+[.14,L-.14] if k in 'NS' else [.14,6.35,13.65,L-.14]
        if not B.loin:
            for a_ in A: FA_(B,r,a_-.13,a_+.13,.9,6.1,-.01,.12,PE,'xXZ',VE_);FA_(B,r,a_-.19,a_+.19,-.3,.95,-.01,.17,PIE,'xXYZ')
            FA_(B,r,-.02,L+.02,5.82,6.2,-.01,.10,PE,'yYZ',VE_)
            if B.pres and k in 'NS': [(fer(B,r.p(a_,4.75,.12),r.p(a_,5.62,1.0),.09,.09),fer(B,r.p(a_,5.68,.1),r.p(a_,5.62,1.1),.09,.12)) for a_ in A]
    # les deux pignons vitres, l'horloge, le nom
    fn=lambda a:zt(a-10)-.12 if abs(a-10)>ly else hl-.05+.5*(ly-abs(a-10))
    for k in 'WE':
        r,L=FA.repere(*c[k]);z0=6.55;A=[.65,2.0,3.35,4.7,6.05,7.4,8.1];A=A+[9.05,10.]+[20-a for a in A+[9.05]][::-1];FA_(B,r,0,20,6.2,z0,-.26,.10,PE,'xXyYzZ',VE_)
        for a,b_ in zip(A,A[1:]): e=1e-4;vit(B,r,[(a,z0),(b_,z0),(b_,fn(b_-e)),(a,fn(a+e))],-.10)
        if B.loin: cadran(B,r,10,9.35,1.35,.06);lettre(B,r,'nom',10,5.42,7.6,.14);continue
        for a in A: y=max(fn(a-1e-4),fn(a+1e-4));FA_(B,r,a-.035,a+.035,z0,y,-.17,-.03,PE,'xXzZ',VE_)
        for y in(8.0,9.4,10.7): d=(y-he+.12)/p;FA_(B,r,d,20-d,y-.035,y+.035,-.16,-.04,PE,'yYzZ',VE_)
        FA_(B,r,8.1,11.9,hl-.09,hl+.02,-.17,-.03,PE,'yYzZ',VE_);cadran(B,r,10,9.35,1.35,.06);cadran(B,r,10,9.35,1.35,-.24,-1);B.bloc(r,8.65,11.35,8.0,10.7,-.24,.05);panneau(B,r,'nom',10,5.42,7.6,.22)
        for s in(-1,1): B.barre(r.p(10+s*10.,zt(10)-.16,.02),r.p(10+s*ly,zl-.16,.02),r.z,.28,.24,PE,VE_,False)
    # la marquise de verre devant la grande porte
    r=FA.repere(*c['W'])[0];B.bute([r.p(6.5,4.5,2.),r.p(13.5,4.5,2.),r.p(13.5,4.72,0),r.p(6.5,4.72,0)])
    if not B.loin:
        Q=[r.p(6.5,4.5,2.),r.p(13.5,4.5,2.),r.p(13.5,4.72,.0),r.p(6.5,4.72,.0)];FA._tri(B,Q,CLA,0,(0,0,1));B.barre(r.p(6.45,4.47,2.),r.p(13.55,4.47,2.),Z3,.08,.2,PE,VE_,True)
        for i in range(8): x=6.5+i;fer(B,r.p(x,4.47,2.),r.p(x,4.69,0),.05,.07)
        for x in(6.5,13.5): fer(B,r.p(x,3.7,.1),r.p(x,4.42,1.1),.08,.08);fer(B,r.p(x,4.42,1.1),r.p(x,4.47,1.9),.08,.08)
    # le toit de tuiles, plafond de planches creme
    x0,x1,ye=-18.,18.,11.15
    for s in(-1,1):
        a,b_,d,e=(x0,s*ye,zt(ye)),(x1,s*ye,zt(ye)),(x1,s*ly,zl),(x0,s*ly,zl);pan_ard(B,*((a,b_,d,e) if s<0 else (b_,a,e,d)),(),CRW,.14,TUI)
        riv(B,a,b_,.24);[riv(B,(x,s*ye,zt(ye)),(x,s*ly,zl),.3) for x in(x0,x1)]
        if not B.loin: B.tube([(x0,s*(ye+.09),zt(ye)-.06),(x1,s*(ye+.09),zt(ye)-.06)],.08,PE,6,ACI);[FA.descente(B,FA.repere(*c['S' if s<0 else 'N'])[0],x,-.0,5.6) for x in(.5,33.5)]
        # le lanterneau : cote vitre et versant vitre
        r=R((x0 if s<0 else x1,s*ly,0),(-s,0,0),Z3);vit(B,r,[(0,zl),(36,zl),(36,hl),(0,hl)]);w=ly+.3;q=[(x0-.1,s*w,hl-.14),(x1+.1,s*w,hl-.14),(x1+.1,0,hf),(x0-.1,0,hf)];FA._tri(B,q if s<0 else q[::-1],CLA,0,(0,s*.4,1));B.bute([u3(v) for v in q])
        if B.loin: B.barre(q[0],q[1],Z3,.12,.2,PE,VE_,False);continue
        B.barre((x0,s*ly,zl+.05),(x1,s*ly,zl+.05),Z3,.16,.24,PE,VE_,True);B.barre((x0-.1,s*w,hl-.16),(x1+.1,s*w,hl-.16),Z3,.1,.16,PE,VE_,True);n=18 if B.pres else 9
        for i in range(n+1): x=x0+36.*i/n;fer(B,(x,s*ly,zl),(x,s*ly,hl),.06,.06,X3);fer(B,(x,s*w,hl-.12),(x,0,hf+.02),.05,.07,X3)
    B.barre((x0-.15,0,hf+.04),(x1+.15,0,hf+.04),Z3,.2,.1,PE,VE_,True)
    if B.loin: return
    B.pres and [B.tour((x,0,hf+.06),[(.1,0),(.14,.12),(.05,.2),(.03,.9),(0,1.)],PE,8,JAUNE) for x in(x0+.05,x1-.05)]
    # la charpente de fer
    for x in XF:
        for e in(-1,1):
            f=lambda y,d=.32:(x,e*y,zt(y)-d);P1=(x,e*5.3,7.35);fer(B,f(9.75),f(ly),.16,.26,X3);fer(B,(x,e*9.7,6.0),P1,.07,.07,X3);fer(B,P1,(x,0,7.75),.07,.07,X3);fer(B,P1,f(5.3),.08,.08,X3);B.barre((x,e*9.62,F0),(x,e*9.62,6.2),X3,.18,.18,PE,VE_,False)
            if B.pres: fer(B,P1,f(7.6),.06,.06,X3);fer(B,P1,f(3.1),.06,.06,X3);fer(B,(x,0,7.75),f(ly),.05,.05,X3);fer(B,(x,e*9.55,4.9),(x,e*8.6,6.05),.08,.08,X3)
        fer(B,(x,-ly,zl-.3),(x,ly,zl-.3),.12,.16)
    [fer(B,(-17.8,s*y,zt(y)-.2),(17.8,s*y,zt(y)-.2),.09,.14) for y in(3.6,5.6,7.7) for s in(-1,1)]
    # dedans : le meme pave que la place, un soubassement vert, la galerie et ses deux escaliers
    dalle_poly(B,rect(-17+ev,17-ev,-10+ev,10-ev),F0,.2,(),m=DL,mb=PIE);bas_mur(B,(-17+ev,17-ev,-10+ev,10-ev),F0,[(-2.1,2.1,-10.2,-9.6),(-2.1,2.1,9.6,10.2),(-17.2,-16.6,-2.7,2.7),(16.6,17.2,-2.3,2.3)],VE_,1.05,CREM);B.dedans.append((-17,-10,17,10,0,10.5))
    yg=-6.95;dalle_poly(B,rect(-10.,10.,-9.72,yg),G,.18,(),m=PLA,mb=BH);B.barre((-10.,yg,G-.13),(10.,yg,G-.13),Z3,.12,.26,PE,VE_,True);[fer(B,(x,-9.7,G-.24),(x,yg,G-.24),.1,.14) for x in(-9.95,*XF[1:5],9.95)]
    for x in(-9.9,*XF[1:5],9.9): B.barre((x,yg-.02,F0),(x,yg-.02,G-.2),X3,.13,.13,PE,VE_,False);B.bloc(SOL,x-.08,x+.08,yg-.1,yg+.06,F0,G,'xXyY');B.pres and [fer(B,(x+s*.06,yg-.02,G-.95),(x+s*.75,yg-.02,G-.24),.06,.06,Y3) for s in(-1,1) if abs(x+s*.75)<10]
    garde_f(B,[(-9.95,-8.2,G),(-9.95,yg+.03,G),(9.95,yg+.03,G),(9.95,-8.2,G)])
    for s in(-1,1):
        x=s*15.75;L=5.75;d=(-s,0);H=G-F0;escal(B,(x,-8.95,F0),d,L,H,1.35,(0,0));garde_f(B,[(x-s*.15,-8.24,F0+.08),(s*10.,-8.24,G)],.95)
    [halo(B,x,0.,7.5) for x in(-12.14,-4.86,4.86,12.14)];[lampe(B,x,-8.3,G-.2,1.2,7.) for x in(-7.,0.,7.)]
# ---------------------------------------------------------------- 2. le cafe : maison d'angle, brique et pierre, tourelle, combles d'ardoise
CASEB=('boite_r','boite_v','boite_c','boite_b','creme','cuivre','dore')
def rayon(B,r,L,H,g=0,larg=.34):
    """a wall of shelves with its boxes and jars. r: at the foot, back against the wall, outward = z"""
    n=max(2,round(H/.42));bx(B,r,0,L,0,H,0,.03,BH,'Z');B.bloc(r,0,L,0,H,0,larg);[FA_(B,r,x,x+.05,0,H,0,larg,BH,'xXYZ') for x in(0,L-.05)];q=random.Random(g);T_=Tas()
    for k in range(n+1):
        y=.08+k*(H-.12)/n;FA_(B,r,.05,L-.05,y-.035,y,.02,larg,BH,'yYZ')
        if k==n or not B.pres: continue
        x=.12
        while x<L-.3:
            w=q.choice((.12,.12,.2,.26));h=q.uniform(.14,.28);m=q.choice(CASEB);A=u3(r.x)*1.,u3(r.y)*1.,u3(r.z)*1.;M=np.stack([A[0],-A[2],A[1]],1)
            if w<.15: T_.oeuf(r.p(x+w/2,y+h*.62,larg*.55),(w*.42,w*.42,h*.42),m,(2,6),M,2.2);T_.boite(-w*.36,w*.36,-w*.36,w*.36,0,h*.66,m,'xXy',M,r.p(x+w/2,y,larg*.55))
            else: T_.boite(0,w,-.09,.09,0,h,m,'xXyZ',M,r.p(x,y,larg*.55))
            x+=w+q.uniform(.03,.09)
    T_.fin(B)
def cafe(B):
    x1,y1=6.,5.5;R_=(-x1,x1,-y1,y1);Z=[.06,4.15,7.85];st=S_('rouge',bois=CREM,linteau='plat',corniche=FA.T_VERT,bandeau=(1,),chaine=True);K=dict(haut=1.5)
    o=coque(B,R_,Z,st,dict(S=(['ffff','ffff'],{}),E=(['fmf','fff'],{}),N=(['f...','fffm'],dict(troue=[(4.68,11.52,Z[0],Z[0]+3.8)])),W=(['....','mfff'],dict(troue=[(.48,10.52,Z[0],Z[0]+3.8)],tuyaux=(10.8,)))),{0},ENDUIT,11,clims=0,**K)
    for k,a,b_ in(('N',4.6,11.6),('W',.4,10.6)):
        r=o[k][0];FA.boutique(B,r,a,b_,Z[0],3.8,st,k=0,t=VE_,porte=.5,sto=(FA.T_ROUGE,CREM),ouverte=True,num=(20,0));lettre(B,r,'cafe',(a+b_)/2,Z[0]+3.8-.485,3.75,.24);B.loin or [FA.lanterne_mur(B,r,x,2.7,1.) for x in((a-.35,) if k=='N' else ())]
    combles(B,R_,Z,st,dict(W=2,N=2,S=2,E=1),11,2.6,1.2,1);FA.tourelle(B,-x1+.45,y1-.45,1.75,Z,st,8,3.1,64,1,CREM)
    if B.loin: return
    FA.coffret(B,o['E'][0],5.5);i=(-x1+.24,x1-.24,-y1+.24,y1-.24);dalle_poly(B,rect(*i),Z[0],.2,(),m=DAM,mb=PLAF);dalle_poly(B,rect(*i),Z[1],.24,(),m=BB,mb=PLAF);B.dedans.append((i[0],i[2],i[1],i[3],0.,Z[1]));bas_mur(B,i,Z[0],[(-6.2,-5.6,-5.2,5.2),(-5.6,1.4,5.2,5.7)],VE_,.95,CREM)
    bx(B,SOL,i[0],-3.72,3.22,i[3],2.93,Z[1]-.2,ENDUIT,'Xyz');bx(B,SOL,i[0],-3.69,3.19,i[3],2.88,2.96,PE,'Xyz',VE_)      # caisson sous la tourelle
    comptoir(B,2.9,-.2,Z[0],90,VE_,4.6);rayon(B,R((i[1]-.01,-2.3,Z[0]),(0,1,0) if 0 else (0,1,0),Z3) if 0 else R((i[1],2.1,Z[0]),(0,-1,0),Z3),4.4,2.2,3);[lampe(B,x,y,Z[1]-.24,1.7,9.) for x in(-3.2,2.6) for y in(-2.8,2.8)]
    B.pres and [(B.tube([(2.9,y,Z[1]-.24),(2.9,y,2.75)],.012,PE,4,SOMBRE),B.tour((2.9,y,2.5),[(.17,0),(.13,.12),(.04,.24),(0,.26)],PE,10,VE_)) for y in(-1.7,-.2,1.3)]
# ---------------------------------------------------------------- 3. la boucherie-epicerie : pignon, marquise, toit de tuiles
def boucherie(B):
    a_=4.5;R_=(-a_,a_,-a_,a_);Z=[.06,4.35];st=S_('chamois',bois=FA.T_VERT,linteau='plat',bandeau=(),chaine=True);h=3.3;K=dict(cor=False,haut=1.7)
    o=coque(B,R_,Z,st,dict(S=(['fff'],{}),N=(['fff'],{}),W=(['...'],dict(troue=[(.48,8.52,Z[0],Z[0]+3.7)])),E=(['fmf'],dict(troue=[(3.9,5.1,Z[0],2.46)]))),{0},ENDUIT,23,clims=0,**K);r=o['W'][0]
    FA.boutique(B,r,.4,8.6,Z[0],3.7,st,k=1,t=VE_,porte=.5,ouverte=True,num=(40,0));lettre(B,r,'bouch',4.5,Z[0]+3.7-.485,3.75,.24);huis(B,o['E'][0],3.9,5.1,Z[0],2.46,VE_)
    [FA.pignon_facade(B,o[k][0],9.,Z[1],st,h,0) for k in 'WE'];toit_pente(B,R_,Z[1],h,'x',.55,TUI,CREM);cheminee_(B,2.2,1.7,5.2,8.5,BRI,.45,.32,2)
    # la marquise de fer et de verre
    y0,y1,d=4.12,3.86,1.55;Q=[r.p(.3,y1,d),r.p(8.7,y1,d),r.p(8.7,y0,.05),r.p(.3,y0,.05)];FA._tri(B,Q,CLA,0,(0,0,1));B.bute(Q)
    if B.loin: return
    B.barre(r.p(.25,y1-.03,d),r.p(8.75,y1-.03,d),Z3,.07,.18,PE,VE_,True);[fer(B,r.p(.3+1.2*i,y1-.03,d),r.p(.3+1.2*i,y0-.03,.05),.05,.07) for i in range(8)];[(fer(B,r.p(x,3.2,.1),r.p(x,3.72,.85),.06,.06),fer(B,r.p(x,5.1,.05),r.p(x,y1,d-.1),.03,.03)) for x in(.36,8.64)]
    i=(-a_+.24,a_-.24,-a_+.24,a_-.24);dalle_poly(B,rect(*i),Z[0],.2,(),m=DAM,mb=PLAF);dalle_poly(B,rect(*i),Z[1],.24,(),m=BB,mb=PLAF);B.dedans.append((i[0],i[2],i[1],i[3],0.,Z[1]));bas_mur(B,i,Z[0],[(-4.6,-4.1,-4.1,4.1),(4.1,4.6,-.7,.7)],VE_,1.2,CREM);[lampe(B,x,y,Z[1]-.24,1.7,8.) for x in(-1.8,2.2) for y in(-2.,2.)]
    # l'etal du boucher a gauche, l'epicerie a droite
    z=Z[0];bx(B,SOL,-1.9,1.9,-2.75,-2.05,z,z+.82,PE,'xXyY',CREM);bx(B,SOL,-1.95,1.95,-2.8,-2.0,z+.82,z+.88,PIE,'xXyYzZ');B.bloc(SOL,-1.95,1.95,-2.8,-2.,z,z+1.2);T_=Tas()
    for k in range(9 if B.pres else 0):
        x=-1.65+k*.41;c=('viande','jambon','saucisse')[k%3]
        for j in range(3): T_.oeuf((x,-2.62+j*.21,z+.93),(.15,.085,.07) if k%3<2 else (.17,.04,.04),c,(2,7))
    if B.pres:
        FA.vitre(B,R((-1.9,-1.98,z+.88),X3,Z3) if 0 else R((1.9,-2.02,z+.88),(-1,0,0),Z3),0,3.8,0,.34,0,(0,0),CLA);B.barre((-1.9,-2.02,z+1.23),(1.9,-2.02,z+1.23),Z3,.03,.03,PE,ACI,True);B.barre((-2.,-4.05,z+2.35),(2.,-4.05,z+2.35),Z3,.04,.04,PE,ACI,True)
        for k in range(6): x=-1.6+k*.64;T_.oeuf((x,-4.05,z+1.93),(.13,.11,.3),('jambon','viande','saucisse')[k%3],(5,7),None,math.pi);B.barre((x,-4.05,z+2.2),(x,-4.05,z+2.35),X3,.015,.015,PE,ACI,False)
    T_.fin(B);rayon(B,R((2.1,i[3],z),(-1,0,0),Z3),4.2,2.1,5);rayon(B,R((i[1],3.9,z),(0,-1,0),Z3),2.6,2.1,8);comptoir(B,-1.2,1.9,z,0,VE_,2.2)
# ---------------------------------------------------------------- le sol, et le vrai terrain pour la visionneuse
exec(open(D+'donnees/sol_ba.txt',encoding='utf8').read())
def herbe(B):
    z=np.load(D+'essai/terrain.npz');u,v,h=z['u'],z['v'],z['z']
    for i in range(u.shape[0]-1):
        for j in range(u.shape[1]-1): I_=((i,j),(i+1,j),(i+1,j+1),(i,j+1));quad(B,[(u[k],v[k],h[k]) for k in I_],Z3,BIT if PL.ZR[0][0]-30<u[i,j]<11 and abs(v[i,j]+41-.0)<2.4 else 'ind_herbe2')
# ---------------------------------------------------------------- le petit kit : etals, fontaine, grille d'arbre, caisses, gueridon
Q6=random.Random(4)
def caissette(B,T_,x,y,z,w,l,s,cas):
    """a low open crate on the slope s, filled"""
    M=rot(0,math.atan(s));o=(x,y,z)
    if not B.pres: T_.boite(-w/2,w/2,-l/2,l/2,0,.13,'caisse','xXyY',M,o);T_.boite(-w/2+.02,w/2-.02,-l/2+.02,l/2-.02,.1,.15,cas,'Z',M,o);return
    for a,b_,c,d,f in((-w/2,w/2,-l/2,-l/2+.02,'yYZ'),(-w/2,w/2,l/2-.02,l/2,'yYZ'),(-w/2,-w/2+.02,-l/2,l/2,'xXZ'),(w/2-.02,w/2,-l/2,l/2,'xXZ')): T_.boite(a,b_,c,d,0,.13,'caisse',f,M,o)
    T_.boite(-w/2+.02,w/2-.02,-l/2+.02,l/2-.02,0,.05,cas,'Z',M,o)
    if cas=='carotte':
        for k in range(8): T_.oeuf(M@u3((-w/2+.06+k*(w-.12)/7,Q6.uniform(-.03,.03),.11))+u3(o),(.032,.19,.032),cas,(2,5),M@rot(Q6.uniform(-.15,.15)));T_.oeuf(M@u3((-w/2+.06+k*(w-.12)/7,.2,.13))+u3(o),(.04,.07,.03),'feuille',(1,4),M)
        return
    if cas=='salade': n,m,ra=3,2,.125
    else: n,m,ra=5,3,.074
    for e,(a,b_) in enumerate(((n,m),(n-1,m-1))):
        for i in range(a):
            for j in range(b_): q=ra*Q6.uniform(.92,1.06);T_.oeuf(M@u3(((i-(a-1)/2)*(w-.06)/n,(j-(b_-1)/2)*(l-.06)/m,.085+e*ra*1.0))+u3(o),(q,q,q*(.8 if cas=='salade' else .95)),cas,(2,6 if cas=='salade' else 5),M@rot(Q6.uniform(0,6)),1.6)
def etal(g):
    def f(B):
        L,ya,yb=1.6,-1.0,.28;za,zb=.76,1.06;s=(zb-za)/(yb-ya);zy=lambda y:za+(y-ya)*s;T_=Tas()
        # la toile rayee sur quatre poteaux
        zh,ze,yt=2.95,2.5,1.2
        for e in(-1,1):
            q=[(-1.75,e*yt,ze),(1.75,e*yt,ze),(1.75,0,zh),(-1.75,0,zh)];q=q if e<0 else [q[1],q[0],q[3],q[2]];l=math.hypot(yt,zh-ze);U=np.array([(-.875,l/2),(.875,l/2),(.875,0),(-.875,0)]);n=N3((0,e*(zh-ze),yt));B.tri(TOI_,np.array(q,float),n,U);B.bute([u3(v) for v in q])
            if B.loin: continue
            B.tri(TOI_,np.array(q[::-1],float)-(0,0,.012),-n,U[::-1]);r=R(q[0],(u3(q[1])-u3(q[0]))/3.5,Z3);k=17 if B.pres else 1;w=3.5/k
            for i in range(k):
                P=[(i*w,-.17),(i*w+w/2,-.24),(i*w+w,-.17),(i*w+w,0),(i*w,0)] if B.pres else [(0,-.2),(3.5,-.2),(3.5,0),(0,0)];U_=np.array([(-.875+a/2,-b_/2) for a,b_ in P]);B.face(r,[(a,b_,.004) for a,b_ in P],TOI_,0,uv=U_);B.face(r,[(a,b_,-.004) for a,b_ in P[::-1]],TOI_,0,uv=U_[::-1])
            x=e*1.75;P=[(x,-yt,ze),(x,yt,ze),(x,0,zh)];U=np.array([(0,.3),(1.2,.3),(.6,0)]);B.tri(TOI_,np.array(P if e>0 else P[::-1],float),(e,0,0),U if e>0 else U[::-1]);B.tri(TOI_,np.array(P[::-1] if e>0 else P,float)-(e*.01,0,0),(-e,0,0),U[::-1] if e>0 else U)
        for x in(-1.55,1.55):
            for y in(-1.08,1.08): B.loin or B.barre((x,y,0),(x,y,ze+.03),X3,.07,.07,BH,0,False);B.bloc(SOL,x-.04,x+.04,y-.04,y+.04,0,ze,'xXyY')
        if not B.loin: [B.barre((-1.6,y,ze-.02),(1.6,y,ze-.02),Z3,.05,.06,BH,0,True) for y in(-1.08,1.08)]
        # la table de bois, son panneau
        FA_(B,SOL,-L,L,ya,yb,.02,za-.02,BH,'xXyY');B.face(SOL,[(-L-.03,ya-.04,za),(L+.03,ya-.04,za),(L+.03,yb,zb),(-L-.03,yb,zb)],PLA);B.loin or (B.face(R((0,yb,0),(-1,0,0),Z3),[(-L,za-.03,0),(L,za-.03,0),(L,zb,0),(-L,zb,0)],BH),FA_(B,SOL,-L-.03,L+.03,ya-.06,ya-.03,za-.07,za+.05,PE,'xXyYzZ',VE_),[B.face(R((e*L,0,0),(0,e,0),Z3),[(e*ya,za-.03,0),(e*yb,za-.03,0),(e*yb,zb,0)] if e>0 else [(-yb,za-.03,0),(-ya,za-.03,0),(-yb,zb,0)],BH) for e in(-1,1)])
        r=R((0,ya-.005,0),X3,Z3);lettre(B,r,g,0,.42,1.7,.03);B.loin or FA_(B,r,-.88,.88,.23,.61,0,.024,PE,'xXyYZ',VE_);B.bloc(SOL,-L,L,ya,yb,0,1.0)
        if B.loin: return
        X=[(-1.2+.8*i) for i in range(4)];rg=random.Random(len(g)*3)
        if g=='fruit':
            for i,x in enumerate(X):
                for j,y in enumerate((-.70,-.10)): caissette(B,T_,x,y,zy(y)+.01,.74,.52,s,(('orange','tomate','verte','citron'),('pomme','carotte','salade','poire'))[j][i])
        elif g=='fleur':
            C=('rose','jaune','blanc','rouge','ciel','orangef')
            for j,y in enumerate((-.76,-.32,.1)):
                for i in range(6):
                    x=-1.33+.53*i+(.0 if j%2 else .05);z=zy(y);c=C[(i+j*2)%6];B.pres and B.tour((x,y,z),[(.10,0),(.14,.24),(.15,.25)],PE,7,ACI);B.pres or T_.boite(x-.12,x+.12,y-.12,y+.12,z,z+.24,'zinc');h=.12+.05*j;T_.oeuf((x,y,z+.27),(.20,.18,.10+h),'feuille',(2,6))
                    for k in range(7 if B.pres else 0): a=2.4*k;q=.03+.15*math.sqrt(k/7.);T_.oeuf((x+q*math.cos(a),y+q*math.sin(a),z+.36+h-1.5*q*q*2),(.062,.062,.05),c,(2,5),None,1.7)
                    B.pres or T_.oeuf((x,y,z+.36+h*.7),(.17,.16,.07),c,(1,6))
        elif g=='pain':
            T_.boite(-1.52,-.62,-.12,.24,zy(-.1),zy(-.1)+.34,'osier');T_.boite(.66,1.52,-.12,.24,zy(-.1),zy(-.1)+.2,'osier')
            for k in range(13 if B.pres else 4): T_.oeuf((-1.42+(k%7)*.115 if B.pres else -1.4+k*.22,-.03+.16*(k//7),zy(0)+.42+.02*(k%3)),(.046,.04,.34),('pain','croute')[k%2],(4,6),rot(0,rg.uniform(-.1,.12),rg.uniform(-.1,.1)),math.pi)
            for i in range(5): [T_.oeuf((-1.35+.42*i,y,zy(y)+.05),(.17,.13,.10),('croute','pain','farine')[(i+j)%3],(2,8 if B.pres else 5),rot(.3*i)) for j,y in enumerate((-.78,-.42))]
            for i in range(4): [T_.oeuf((.78+.21*i,y,zy(y)+.04),(.085,.075,.07),'brioche',(2,6)) for y in(-.82,-.62,-.42)] if B.pres else None
            [T_.oeuf((.80+.2*i,.06,zy(.06)+.2),(.1,.1,.08),'brioche',(2,6)) for i in range(4)]
        elif g=='poisson':
            M=rot(0,math.atan(s));T_.boite(-1.52,1.52,-.92,.2,.0,.07,'glace','xXyYZ',None,(0,0,za+.1));nx,ny=(15,6) if B.pres else (4,2);P=np.array([(-1.5+3.*i/nx,-.92+1.12*j/ny,zy(-.92+1.12*j/ny)+.07+(rg.uniform(0,.045) if 0<i<nx and 0<j<ny else 0)) for j in range(ny+1) for i in range(nx+1)]);I_=[f for j in range(ny) for i in range(nx) for a in[j*(nx+1)+i] for f in((a,a+1,a+nx+2),(a,a+nx+2,a+nx+1))];N=np.array([N3((rg.uniform(-.3,.3),rg.uniform(-.3,.3)-s,1.)) for _ in P]);T_.met(P,N,(P[:,:2]-P[:,:2].min(0))/np.ptp(P[:,:2],axis=0),I_,'glace')
            for i in range(6):
                for j,y in enumerate((-.76,-.40,-.04)):
                    x=-1.24+.5*i;c=('argent','saumon','bleute')[(i//2+j)%3];K=M@rot(.22+.06*(i%2));T_.oeuf((x,y,zy(y)+.125),(.2,.062,.045),c,(3,8) if B.pres else (1,5),K)
                    if B.pres: t=K@u3((-.17,0,0))+u3((x,y,zy(y)+.13));u,v=K@u3((-.11,.085,0)),K@u3((-.11,-.085,0));T_.met(np.array([t,t+u,t+v]),np.array([M@Z3]*3),np.array([(.2,.5),(.8,.2),(.8,.8)]),[(0,1,2)],c)
            [T_.oeuf((x,.13,zy(.13)+.12),(.05,.045,.045),'citron',(2,6)) for x in np.arange(-1.3,1.4,.32)]
        else:
            z=zy
            for x,y,k,c in((-1.35,-.05,1.,'faience'),(-1.05,.05,1.25,'porcelaine'),(-.75,-.08,.85,'cuivre'),(.95,.05,1.2,'faience'),(1.3,-.02,.95,'dore')): t={'faience':FA.T_BLEU,'porcelaine':FA.T_BLANC,'cuivre':9,'dore':1}[c];B.tour((x,y,z(y)),[(.07*k,0),(.11*k,.09*k),(.12*k,.16*k),(.06*k,.27*k),(.05*k,.32*k),(.085*k,.36*k)],PE,12 if B.pres else 6,t)
            T_.boite(-.38,.38,-.02,.2,z(0),z(0)+.42,'bois2');T_.boite(-.44,.44,-.05,.23,z(0)+.42,z(0)+.47,'bois');cadran(B,R((0,-.022,0),X3,Z3),0,z(0)+.23,.15,.0)
            for i,(x,n) in enumerate(((-1.25,4),(-.8,3),(1.1,5))): [T_.boite(x-.13+.01*(k%2),x+.13,-.72,-.52+.012*(k%3),z(-.6)+.01+.05*k,z(-.6)+.055+.05*k,('livre','livre2','boite_c','boite_r')[(k+i)%4]) for k in range(n)]
            for x,c in((-.25,'dore'),(.3,'bois2')): M=rot(0,-.35);T_.boite(-.24,.24,0,.035,0,.36,c,'xXyYZ',M,(x,-.42,z(-.42)));T_.boite(-.19,.19,-.006,.0,.05,.31,'ciel' if x<0 else 'salade','y',M,(x,-.42,z(-.42)))
            for x in(.62,.78): B.tour((x,-.3,z(-.3)),[(.06,0),(.06,.02),(.018,.05),(.022,.2),(.045,.22),(.018,.23),(.016,.4),(0,.41)],PE,8 if B.pres else 5,1)
            T_.boite(-.55,.0,-.9,-.68,z(-.8),z(-.8)+.16,'bois','xXyYZ');T_.oeuf((.45,-.78,z(-.78)),(.13,.13,.11),'cuivre',(3,8));T_.oeuf((.75,-.78,z(-.78)),(.1,.1,.09),'porcelaine',(3,8))
        T_.fin(B)
    return f
def fontaine(B):
    """a round fountain, whole: basin, foot, upper bowl, eight threads of water"""
    n=32 if B.pres else 18 if B.moyen else 10
    B.tour((0,0,0),[(2.55,-.35),(2.55,.08),(2.42,.14),(2.42,.40),(2.62,.46),(2.62,.58),(2.12,.58),(2.12,.1)],PIE,n);B.tour((0,0,0),[(2.13,.44),(0,.44)],EAU,n)
    B.tour((0,0,0),[(.62,.2),(.62,.55),(.42,.66),(.27,.95),(.25,1.25),(.42,1.45),(1.0,1.62),(1.16,1.74),(1.16,1.84),(1.0,1.84),(.95,1.72)],PIE,n);B.tour((0,0,0),[(.97,1.78),(0,1.78)],EAU,n);B.loin or B.tour((0,0,0),[(.22,1.7),(.15,1.85),(.13,2.2),(.24,2.34),(.46,2.44),(.5,2.52),(.42,2.52),(.12,2.48),(.1,2.62),(.17,2.76),(.12,2.92),(0,3.02)],PIE,n//2)
    for i in range(8 if B.pres else 0): g=math.pi*(i+.5)/4;c,s=math.cos(g),math.sin(g);B.tube([(c*q,s*q,z) for q,z in((1.12,1.83),(1.32,1.8),(1.5,1.55),(1.62,1.1),(1.68,.45))],.022,EAU,5)
    [B.bloc(SOL,-a,a,-b_,b_,-.3,.58,'xXyYZ') for a,b_ in((2.6,1.05),(1.05,2.6),(1.88,1.88))];B.bloc(SOL,-.45,.45,-.45,.45,.5,2.5)
def grille(B):
    """the iron grid round the foot of a tree"""
    a=.85;[bx(B,SOL,*q,-.03,.03,PE,'xXyYZ',ACI) for q in((-a,a,-a,-a+.08),(-a,a,a-.08,a),(-a,-a+.08,-a+.08,a-.08),(a-.08,a,-a+.08,a-.08))];B.face(SOL,[(-a,-a,.004),(a,-a,.004),(a,a,.004),(-a,a,.004)],TER)
    if B.loin: return
    n=16
    for i in range(n): g=2*math.pi*i/n;c,s=math.cos(g),math.sin(g);q=(a-.05)/max(abs(c),abs(s));B.barre((.32*c,.32*s,.018),(q*c,q*s,.018),Z3,.035,.02,PE,ACI,False)
    B.tube([(.32*math.cos(2*math.pi*i/12),.32*math.sin(2*math.pi*i/12),.02) for i in range(13)],.025,PE,4,ACI)
def caisses(B):
    """five crates, tidy"""
    for x,z,g in((-.62,0,0),(.12,0,1),(.86,0,0),(-.25,.42,1),(.49,.42,0)):
        x0,x1,y0,y1=x-.35,x+.35,-.24,.24
        if not B.pres: bx(B,SOL,x0,x1,y0,y1,z,z+.4,BH,'xXyYZ');continue
        bx(B,SOL,x0+.02,x1-.02,y0+.02,y1-.02,z+.01,z+.34,BH,'Z');[bx(B,SOL,x0,x1,y,y+.02,z+.02+k*.13,z+.13+k*.13,BH,'xXyYzZ') for k in range(3) for y in(y0,y1-.02)];[bx(B,SOL,x,x+.02,y0+.02,y1-.02,z+.02+k*.13,z+.13+k*.13,BH,'xXzZ') for k in range(3) for x in(x0,x1-.02)]
    B.bloc(SOL,-.98,1.22,-.25,.25,0,.42);B.bloc(SOL,-.6,.85,-.25,.25,.42,.82)
def gueridon(B):
    """a small round bistro table"""
    n=20 if B.pres else 12 if B.moyen else 8;B.tour((0,0,0),[(0,.70),(.33,.70),(.36,.712),(.36,.735),(.345,.747),(0,.747)],PE,n,CREM);B.tour((0,0,0),[(.075,.05),(.05,.10),(.028,.16),(.026,.55),(.05,.64),(.13,.70)],PE,10 if B.pres else 6,VE_)
    B.loin or [B.barre((.03*math.cos(g),.03*math.sin(g),.11),(.27*math.cos(g),.27*math.sin(g),.025),Z3,.045,.05,PE,VE_,True) for g in(.5,.5+2*math.pi/3,.5+4*math.pi/3)];B.bloc(SOL,-.25,.25,-.25,.25,0,.747)
KIT=dict(**{'ba_etal_'+k:etal(k) for k in('fruit','fleur','pain','poisson','broc')},ba_fontaine=fontaine,ba_grille=grille,ba_caisses=caisses,ba_gueridon=gueridon);BX_={}
def avec(n,f):
    def g(B):
        f(B)
        if not B.pres: return
        if not BX_:
            for q in('manoir/pret/ml_kit_meubles',):
                for n_,a in json.load(open(E_+q+'.json'))['assets'].items(): P=a['parts']['near'];BX_[n_]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
        for b_,o,x,y,z,a in PL.DEDANS:
            if b_!=n or not o.startswith('ml_') or o not in BX_: continue
            m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g
TOUS=dict(halle=halle,cafe=cafe,boucherie=boucherie,sol=sol)
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('ba_kit' if n=='kit' else 'entrepot_ba_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_ba_'+n,rentre(avec(n,TOUS.get(n,herbe))),2 if n=='herbe' else 8)
            MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{k:[sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']] for k,a in P_.assets.items()},'col',[a['col']['n'] for a in P_.assets.values()],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-900:],flush=True)
