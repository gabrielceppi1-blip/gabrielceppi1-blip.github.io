"""bat_pf.py [carriere tour bureau sol kit herbe] : le front de taille, le concasseur, le bureau et sa forge, le sol d un seul morceau, le petit kit -> pret/entrepot_pf_<nom>, pret/pf_kit. Repere local de plan_pf.BAT. bash py.sh bat_pf.py [noms]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/carriere/donnees')
from formes_pf import *
import plan_pf as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/carriere/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_pf_'+n;q=nor or c;MATL[m]=dict(couleur='bo_%s_col.webp'%c,relief='bo_%s_nor.webp'%q,rugosite_metal='bo_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);ECO,COU=_m('eco','eco',1.1,'v'),_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
BOU,SCI='ind_im_enduit_pf_bout','ind_im_enduit_pf_sciure';MATL[BOU]=dict(couleur='bo_bout_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[BOU]=1.;MATL[SCI]=dict(couleur='bo_sciure_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SCI]=2.
PLAF='ind_im_enduit_pf_plaf';MATL[PLAF]=dict(couleur='bo_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5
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
SPI,BLE,BLD,TOM,CIT,SAL=('ind_im_enduit_pf_spi',*['ind_grille_bo_'+k for k in('ble','bled','tom','cit','sal')])
CRW,_dl='ind_im_enduit_pf_crm',b.MATS.get(DL) or MATV.get(DL) or FA.MATN.get(DL) or MATL.get(DL);MATL[CRW]=dict(couleur='bo_crm_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.8,metal=0.,verre=False);COTE[CRW]=1.5
DLO=DL;DL='ind_im_enduit_pf_dal';MATL[DL]=dict(_dl,couleur='bo_dal_col.webp');COTE[DL]=COTE[DLO]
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
# ================================================================ PIERRE-FENDUE
E_=D+'../';F0=.05;CLA=FA.CLAIR;Y3_=(0,1,0)
for _k,_v in list(MATL.items()):          # nos teintes : pierre grise, bois brun, plus rien de jaune
    _c=str(_v.get('couleur'))
    if _c in {'bo_%s_col.webp'%q for q in('pie','taille','cour','dal','pou','bh','bv','pl')}: MATL[_k]=dict(_v,couleur='pf_'+_c[3:])
def _n(n,c,k,nor=None,arm=None,ru=.92): m='ind_im_enduit_pf_'+n;MATL[m]=dict(couleur='pf_%s_col.webp'%c,**(dict(relief=nor,rugosite_metal=arm or 'im_enduit_arm.webp') if nor else {}),rugosite=ru,metal=0.,verre=False);COTE[m]=k;return m
ROC,FOR=_n('roche','roche',3.,'pf_roche_nor.webp','pf_roche_arm.webp'),_n('foret','foret',3.,'pf_foret_nor.webp','pf_roche_arm.webp');TOL=_n('tole','tole',2.,'pf_tole_nor.webp');EAU=_n('eau','eau',3.,ru=.12);HER=_n('herbe','herbe',2.2);GRA=COU;TRC=_n('trace','trace',2.6,'bo_cour_nor.webp','bo_cour_arm.webp')
pol,rt=PL.pol,PL.rt;R1,R2,R3=PL.R1,PL.R2,PL.R3
def poly(B,Q,m,n=None,bute=True,t=0): FA._tri(B,Q,m,t,n);bute and B.bute(Q)
def touffe(B,x,y,z,s,q):
    """a tuft of grass: crossed blades, soft light"""
    if B.loin: return
    n=9 if B.pres else 4;P,U,NN=[],[],[]
    for i in range(n):
        g=q.uniform(0,6.283);a=q.uniform(.0,.16)*s;h=q.uniform(.22,.46)*s;w=(.035 if B.pres else .08)*s;c,k=math.cos(g),math.sin(g);b_=(x+c*a,y+k*a,z);t_=(x+c*(a+.16*s),y+k*(a+.16*s),z+h);d=(-k*w,c*w);T=[(b_[0]-d[0],b_[1]-d[1],z-.03),(b_[0]+d[0],b_[1]+d[1],z-.03),t_];u=q.random()
        for W_ in(T,[T[1],T[0],T[2]]): f_=N3(np.cross(u3(W_[1])-u3(W_[0]),u3(W_[2])-u3(W_[0])));NN+=[N3(f_*.85+u3((0,0,.55)))]*3;P+=W_;U+=[(u,.2),(u+.03,.2),(u,.0)]
    B.tri(HER,np.array(P),np.array(NN),np.array(U),0,[(3*i,3*i+1,3*i+2) for i in range(len(P)//3)])
# ---------------------------------------------------------------- 1. le front de taille
GAL=(-10.,37.);LARG=1.25;CH_=2.667                     # galerie : entree dans le mur 1, sortie sur le gradin 1 ; demi-largeur ; hauteur
TROUS={1:(GAL[0]-math.degrees(LARG/R1),GAL[0]+math.degrees(LARG/R1),-2.,.667),2:(GAL[1]-math.degrees(LARG/R2),GAL[1]+math.degrees(LARG/R2),2.,4.667)}
def rang(B,n,Rw,t0,t1,zt,zb,nom,pas,q):
    """one cut face: big blocks in level courses of 1.33 m, each course a little further out than the one above"""
    tr=TROUS.get(n);k=-1 if not B.loin else 0;ce=1.3333 if not B.loin else 4.
    while -2+k*ce<nom-.05:
        z0,z1=-2+k*ce,-2+(k+1)*ce;j=round((nom-z1)/1.3333);k+=1;A=[t0];o=(k%2)*.5
        while A[-1]<t1-pas*.6: A.append(A[-1]+pas*((q.uniform(.7,1.3) if B.pres else 1) if len(A)>1 else .5+o*.6))
        A[-1]=t1
        if tr and z1>tr[2]+.05 and z0<tr[3]-.05: A=sorted([a for a in A if not tr[0]-1.2<a<tr[1]+1.2]+[tr[0],tr[1]])
        for a,b_ in zip(A,A[1:]):
            if tr and a>=tr[0]-.01 and b_<=tr[1]+.01 and z1>tr[2]+.05 and z0<tr[3]-.05: continue
            ta,tb=[min(z1,float(zt(x))) for x in(a,b_)];fo=min(float(zb(x)) for x in(a,b_))
            if max(ta,tb)<max(z0,fo-.25)+.03 or z1<fo-.02 and not z1>fo-.3: continue
            z_=max(z0,fo-.5);d=.12+.28*j+(q.uniform(0,.2) if not B.loin else .1);p1,p0=pol(Rw,a),pol(Rw,b_);r,l=FA.repere(p0,p1);ta,tb=max(ta,z_),max(tb,z_)          # from b_ to a: the front looks at the centre
            m=FOR if q.random()<.34 and not B.loin and z1-z0>1.2 else ROC;Q=[(0,z_,d),(l,z_,d),(l,ta,d),(0,tb,d)];Q=[v for i,v in enumerate(Q) if math.dist(v,Q[i-1])>.01]
            if len(Q)<3: continue
            u0=0. if m==FOR else q.random();v0=0. if m==FOR else q.random();B.face(r,Q,m,0,uv=np.array([(x/3+u0,-(y+2)/3*(1. if m!=FOR else .75)+v0) for x,y,_ in Q]));B.bute([r.p(*v) for v in Q])
            T_=[(0,tb,d),(l,ta,d),(l,ta,-.35),(0,tb,-.35)];B.face(r,T_,ROC,0,uv=np.array([(x/3+u0,y_/3) for x,_,y_ in T_]));B.bute([r.p(*v) for v in T_])
            if B.loin: continue
            for x,h,s in((0,tb,1),(l,ta,0)):
                S4=[(x,z_,-.1),(x,z_,d),(x,h,d),(x,h,-.1)]
                if h-z_>.02: B.face(r,S4 if s else S4[::-1],ROC,0,uv=np.array([(w_/3+u0,-y/3+v0) for _,y,w_ in(S4 if s else S4[::-1])]))
def bande(B,ra,rb,t0,t1,zf,m,dz=(0.,0.),bute=False,pas=None):
    """a ring of floor between two radii (numbers or functions of the angle)"""
    n=max(1,round((t1-t0)/(pas or (4. if B.pres else 7. if B.moyen else 14.))));T=np.linspace(t0,t1,n+1);f=lambda r,t:r(t) if callable(r) else r;k=COTE[m]
    for a,b_ in zip(T,T[1:]):
        Q=[(*pol(f(ra,a),a),float(zf(a))+dz[0]),(*pol(f(rb,a),a),float(zf(a))+dz[1]),(*pol(f(rb,b_),b_),float(zf(b_))+dz[1]),(*pol(f(ra,b_),b_),float(zf(b_))+dz[0])];P=np.array(Q);nn=np.cross(P[1]-P[0],P[2]-P[0])+np.cross(P[2]-P[0],P[3]-P[0]);nn/=np.linalg.norm(nn);P,nn=(P,nn) if nn[2]>0 else (P[::-1],-nn);B.tri(m,P,nn,P[:,:2]*[1,-1]/k);bute and B.bute(P)
def carriere(B):
    q=random.Random(5);P=PL;z1,z2,z3=P.z1,P.z2,P.z3;pi=lambda r:(lambda t:float(P.pente(*pol(r,t))));dk=P.DK
    rang(B,1,R1,-112,125,z1,pi(R1-1),2.,6.5 if not B.loin else 16,q);rang(B,2,R2,-150,90,z2,lambda t:float(z1(t)) if t>-112 else pi(R2-1)(t),6.,5.6 if not B.loin else 16,q);rang(B,3,R3,-95,140,z3,lambda t:float(z2(t)) if t<125 else pi(R3-1)(t),10.,5. if not B.loin else 13,q)
    lar=lambda t:R3+(4.3 if t<=98 else 4.3-2.4*min(1,(t-98)/14));y=lambda f:(lambda t:float(f(t))+dk)
    for f,ra,rb,a,b_ in((z1,R1,R2,-112,125),(z2,R2,R3,-95,125)):
        if B.loin: bande(B,ra-.4,rb+.1,a,b_,y(f),GRA);continue
        bande(B,ra-.35,ra+.55,a,b_,y(f),ROC);on=lambda t,rb=rb:rb-2.0+.42*math.sin(t*.21)+.26*math.sin(t*.53+1);bande(B,ra+.55,rb-1.0,a,b_,y(f),GRA);bande(B,on,rb-1.35,a,b_,y(f),HER,(.012,.05));bande(B,rb-1.35,rb+.1,a,b_,y(f),HER,(.05,.09));B.bute and bande(B,ra-.35,rb+.1,a,b_,y(f),ROC,bute=True,pas=4.) if 0 else None
    bande(B,R3-.35,R3+.55,-95,140,y(z3),ROC);bande(B,R3+.55,lambda t:lar(t)-1.1,-95,140,y(z3),GRA);bande(B,lambda t:lar(t)-1.1,lar,-95,140,y(z3),HER,(0.,-.22));bande(B,R2-.35,R2+.5,-150,-95,y(z2),ROC,(.02,.02));bande(B,R2+.5,R2+1.9,-150,-95,y(z2),HER,(0,-.2))
    # what one walks on
    for f,ra,rb,a,b_ in((z1,R1-.35,R2+.1,-112,125),(z2,R2-.35,R3+.1,-95,125),(z3,R3-.35,R3+4.,-95,140),(z2,R2-.35,R2+1.7,-150,-95)):
        T=np.linspace(a,b_,round((b_-a)/4)+1)
        for u,v in zip(T,T[1:]): B.bute([(*pol(ra,u),float(f(u))+dk),(*pol(rb,u),float(f(u))+dk),(*pol(rb,v),float(f(v))+dk),(*pol(ra,v),float(f(v))+dk)][::-1 if 0 else 1])
    if B.loin: return
    # touffes au pied des parois et sur les bords
    for f,ra,rb,a,b_,n in((z1,R1,R2,-105,118,60),(z2,R2,R3,-90,118,74)):
        for _ in range(n):
            t=q.uniform(a,b_)
            if n==60 and abs(t-GAL[1])<5: continue
            r_=rb-q.uniform(1.0,1.55) if q.random()<.8 else ra+q.uniform(.0,.35);touffe(B,*pol(r_,t),float(f(t))+dk+.02,q.uniform(.8,1.5),q)
    for _ in range(60): t=q.uniform(-95,138);touffe(B,*pol(lar(t)-q.uniform(.7,1.5),t),float(z3(t))+dk-.05,q.uniform(.9,1.5),q)
    for _ in range(46):
        t=q.uniform(-85,105)
        if abs(t-GAL[0])>6: x,y_=pol(R1-q.uniform(1.0,1.5),t);touffe(B,x,y_,float(P.pente(x,y_))+dk,q.uniform(.8,1.4),q)
    galerie(B)
def galerie(B):
    """the little tunnel: in through the lowest face, up along a curve under the second step, out on the first step"""
    a0,a1=GAL;ri,re_=R2+1.5,R2+1.5+2*LARG;dl=lambda r:math.degrees(LARG/r);q=random.Random(8);fz=lambda t:-2+.03+4*float(np.interp(t,[a0+dl(ri)+1,a1-dl(ri)-1],[0,1]));H_=2.62
    def seg(p,q_,z0,z1_,n):          # a rough wall between two points, looking to the left of p -> q_
        p,q_=np.array(p,float),np.array(q_,float);d=q_-p;l=np.hypot(*d);d/=l;no=np.array([-d[1],d[0]])
        for i in range(n):
            f=[i/n,(i+1)/n];za=[z0+(z1_-z0)*k for k in f];x=[p+d*l*k for k in f];b_=[.07+.09*math.sin(7*(p[0]+i+k)) for k in(0,1)]
            for h0,h1,g0,g1 in((-.4,1.2,.0,1.),(1.2,H_+.1,1.,-.5)):
                Q=[(*(x[0]+no*b_[0]*g0),za[0]+h0),(*(x[1]+no*b_[1]*g0),za[1]+h0),(*(x[1]+no*b_[1]*g1),za[1]+h1),(*(x[0]+no*b_[0]*g1),za[0]+h1)];FA._tri(B,Q,ROC,0,(*no,.0))
            B.bute([(*x[0],za[0]-.4),(*x[1],za[1]-.4),(*x[1],za[1]+H_),(*x[0],za[0]+H_)])
    def droit(t,ra,rb,z,c0,c1):          # straight piece along the radius t ; c0, c1 : radii reached by the side of the small and of the big angles
        o=lambda r,s:(lambda c,n:(c[0]+n[0]*s*LARG,c[1]+n[1]*s*LARG))(pol(r,t),(-math.sin(math.radians(PL.PHI+t)),math.cos(math.radians(PL.PHI+t))))
        F=[(*o(ra,-1),z),(*o(rb,-1),z),(*o(rb,1),z),(*o(ra,1),z)];poly(B,F,GRA,(0,0,1));poly(B,[(x,y,zz+H_) for x,y,zz in F][::-1],ROC,(0,0,-1));seg(o(ra,-1),o(c0,-1),z,z,4 if B.pres else 1);seg(o(c1,1),o(ra,1),z,z,4 if B.pres else 1)
        for r in((ra-.12,ra+(rb-ra)*.45) if B.pres else (ra-.12,)): c=pol(r,t);cadre(c,t,z)
        return o
    def cadre(c,t,z,rad=True):          # props and beam, seen across the way one walks
        g=math.radians(PL.PHI+t+(90 if rad else 0));u=u3((math.cos(g),math.sin(g),0));c=u3((*c,z))
        for s in(-1,1): B.barre(c+u*s*(LARG-.13)-(0,0,.2),c+u*s*(LARG-.13)+(0,0,2.42),u3((-u[1],u[0],0)),.22,.22,POU,0,True)
        B.barre(c-u*(LARG+.12)+(0,0,2.52),c+u*(LARG+.12)+(0,0,2.52),Z3,.26,.22,POU,0,True)
    droit(a0,R1-1.2,re_,-1.97,re_,ri);droit(a1,R2-.95,re_,2.03,ri,re_);n=11 if B.pres else 5;T=np.linspace(a0+dl(ri),a1-dl(ri),n+1)
    A=lambda r,t,h:(*pol(r,t),fz(t)+h)
    for i,(a,b_) in enumerate(zip(T,T[1:])):
        poly(B,[A(ri-.1,a,0),A(re_+.1,a,0),A(re_+.1,b_,0),A(ri-.1,b_,0)],GRA,(0,0,1));poly(B,[A(ri-.1,b_,H_),A(re_+.1,b_,H_),A(re_+.1,a,H_),A(ri-.1,a,H_)],ROC,(0,0,-1));seg(pol(ri,b_)[::1],pol(ri,a),fz(b_),fz(a),1) if 0 else None
        for r,s in((ri,1),(re_,-1)):          # inner wall looks outward, outer wall looks at the centre
            m_=(a+b_)/2;c=np.array([math.cos(math.radians(PL.PHI+m_)),math.sin(math.radians(PL.PHI+m_))])*s;Q=[A(r,a,-.4),A(r,b_,-.4),A(r,b_,H_+.05),A(r,a,H_+.05)];FA._tri(B,Q,ROC,0,(*c,0.));B.bute(Q)
        if i%3==1: cadre(pol((ri+re_)/2,a),a,fz(a),False) if 0 else cadre(pol((ri+re_)/2,a),a-90,fz(a))
        if B.pres and i in(2,5,8): B.tour((*pol(re_-.35,m_),fz(m_)+1.95),[(0,0),(.09,.02),(.11,.2),(.05,.3),(0,.32)],'ind_lampe',8);B.lampes.append((*pol(re_-.5,m_),fz(m_)+1.9,(1.9,1.4,.85),8.,False))
    for t,(ra,rb),z in((a0,(re_-.0,re_+.05),-1.97),(a1,(re_-.0,re_+.05),2.03)):          # the two ends of the curve : back wall and corner
        d=dl(re_)+2;Q=[(*pol(re_,t-d),z-.4),(*pol(re_,t+d),z-.4),(*pol(re_,t+d),z+H_+.05),(*pol(re_,t-d),z+H_+.05)];c=-np.array([math.cos(math.radians(PL.PHI+t)),math.sin(math.radians(PL.PHI+t)),0]);FA._tri(B,Q,ROC,0,c);B.bute(Q)
    B.dedans.append((*np.minimum(pol(R2+3,a0),pol(R2+3,a1))+1,*np.maximum(pol(R2+3,a0),pol(R2+3,a1))-1,-2,4.)) if 0 else None
# ---------------------------------------------------------------- 2. le concasseur
def plancher(B,x0,x1,y0,y1,z,h=None,m=None,ep=.2):
    """a wooden floor with one square hole"""
    R_=[(x0,x1,y0,y1)] if not h else [(x0,x1,y0,h[2]),(x0,x1,h[3],y1),(x0,h[0],h[2],h[3]),(h[1],x1,h[2],h[3])]
    for a,b_,c,d in R_:
        if b_-a>.03 and d-c>.03: bx(B,SOL,a,b_,c,d,z-ep,z,m or PLA,'xXyYzZ' if B.pres else 'Zz',0,True);B.bloc(SOL,a,b_,c,d,z-ep,z,'zZ')
def pans4(B,a0,za,a1,zb,m,mi=None):
    """four slopes, from a big square to a small one"""
    C=lambda a,z:[(-a,-a,z),(a,-a,z),(a,a,z),(-a,a,z)];F,G_=C(a0,za),C(a1,zb)
    for i in range(4):
        j=(i+1)%4;Q=[F[i],F[j],G_[j],G_[i]] if a1>.05 else [F[i],F[j],(0,0,zb)];n=((0,-1),(1,0),(0,1),(-1,0))[i];poly(B,Q,m,(*n,.7));mi and not B.loin and FA._tri(B,[(x,y,z-.12) for x,y,z in Q[::-1]],mi,0,(-n[0],-n[1],-.7));riv(B,F[i],F[j],.24);B.loin or B.barre(u3(F[i])+(0,0,.03),u3(G_[i] if a1>.05 else (0,0,zb))+(0,0,.03),Z3,.16,.06,PE,VE_,False)
def tour(B):
    E=0.05;W=4.;C=[(-W,-W),(W,-W),(W,W),(-W,W)];Z1,Z2,Z3_=3.5,7.,10.3
    T1=[[(1.3,2.4,1.1,2.4)],[(2.6,5.4,E,2.65)],[(3.4,4.6,1.1,2.4)],[(5.6,6.9,E,2.4)]];T2=[[(1.4,2.5,4.4,5.9),(5.5,6.6,4.4,5.9)],[(5.5,6.6,4.4,5.9)],[(1.4,2.5,4.4,5.9)],[(1.4,2.5,4.4,5.9),(5.5,6.6,4.4,5.9)]];w=4.5;K=[(-w,-w),(w,-w),(w,w),(-w,w)];T3=[[(1.6,2.7,8.,9.4),(6.3,7.4,8.,9.4)],[(1.6,2.7,8.,9.4),(6.3,7.4,8.,9.4)],[(4.6,7.,Z2,Z2+2.55)],[(1.6,2.7,8.,9.4),(6.3,7.4,8.,9.4)]]
    for i in range(4):
        j=(i+1)%4;r,_=murb(B,C[i],C[j],-1.2,Z1,PIB,T1[i],PLAF,.34);[fv(B,r,h,i,True) for h in T1[i] if h[2]>.5];murb(B,C[i],C[j],Z1,Z2,BV,T2[i],BH,.16);[fv(B,r,h,i+4) for h in T2[i]];r3,_=murb(B,K[i],K[j],Z2-.05,Z3_,BV,T3[i],BH,.16);[fv(B,r3,h,i+8) for h in T3[i] if h[2]>Z2+.2]
        if not B.loin:
            for h in T1[i]:
                if h[2]<.5: a,b_=h[:2];[FA_(B,r,*k,POU,'xXyYZ') for k in((a-.26,a,-.3,2.65 if b_-a>2 else 2.4,-.06,.09),(b_,b_+.26,-.3,2.65 if b_-a>2 else 2.4,-.06,.09),(a-.4,b_+.4,h[3],h[3]+.32,-.06,.12))]
            for z,l,rr in((Z1,8,r),(Z2-.18,8,r),(Z3_-.22,9,r3)): FA_(B,rr,-.12,l+.12,z-.14,z+.14,-.02,.12,POU,'xXyYZ')
            [FA_(B,r,a,a+.2,Z2-.42,Z2-.12,-.1,.62,POU,'xXyYZ') for a in(.0,1.95,3.9,5.85,7.8)]          # beam ends under the overhang
        for (x,y),z0,z1 in((C[i],Z1,Z2),(K[i],Z2,Z3_)): B.loin or pot(B,x*.985,y*.985,z0-.1,z1,.3)
    bx(B,SOL,-w,w,-w,w,Z2-.25,Z2-.05,PLA,'z')
    r,_=FA.repere(C[1],C[2]);lettre(B,FA.repere(K[1],K[2])[0],'nom',4.5,Z2+.45,5.6,.05);B.loin or FA_(B,FA.repere(K[1],K[2])[0],1.62,7.38,Z2-.02,Z2+.92,0,.045,POU,'xXyYZ')
    i=W-.16;plancher(B,-W+.3,W-.3,-W+.3,W-.3,E,None,DL,.2);h1,h2=(-2.5,2.0,2.25,i),(-2.0,2.5,-i,-2.25);plancher(B,-i,i,-i,i,Z1,h1);plancher(B,-w+.1,w-.1,-w+.1,w-.1,Z2,h2);escal(B,(2.95,3.,E),(-1,0),5.4,Z1-E,1.35,(1,0));escal(B,(-2.95,-3.,Z1),(1,0),5.4,Z2-Z1,1.35,(1,0))
    garde_b(B,[(-2.5,2.25,Z1),(2.,2.25,Z1),(2.,i,Z1)]);garde_b(B,[(2.5,-2.25,Z2),(-2.,-2.25,Z2),(-2.,-i,Z2)])
    # toit : grande jupe de tole, lanterne aux quatre horloges, fleche
    pans4(B,5.35,9.95,1.95,12.5,TOL,BH);L_=1.75;Q=[(-L_,-L_),(L_,-L_),(L_,L_),(-L_,L_)]
    for k in range(4):
        r,l=FA.repere(Q[k],Q[(k+1)%4]);B.nappe(r,0,l,12.1,15.35,BV,0,'plat',rangs=(12.1,));B.bloc(r,0,l,12.1,15.35,-.1,0);cadran(B,r,L_,13.75,1.22,.09);B.loin or [FA_(B,r,a,b_,12.2,15.35,-.02,.1,POU,'xXyYZ') for a,b_ in((-.1,.22),(l-.22,l+.1))]
    bx(B,SOL,-L_-.25,L_+.25,-L_-.25,L_+.25,15.25,15.45,POU,'xXyYzZ');pans4(B,2.35,15.4,0,18.9,TOL,BH);B.loin or B.tour((0,0,18.75),[(.09,0),(.14,.16),(.04,.28),(.03,1.2),(0,1.3)],PE,8,ACI)
    # la grande roue contre le mur est
    if not B.loin:
        c=u3((4.62,-1.9,4.95));A=[2*math.pi*k/26 for k in range(27)];B.tube([c+(0,1.55*math.cos(a),1.55*math.sin(a)) for a in A],.10,PE,8 if B.pres else 5,VE_);[B.barre(c,c+(0,1.5*math.cos(a),1.5*math.sin(a)),X3,.07,.12,PE,VE_,False) for a in A[:-1:4]];B.tube([c-(.7,0,0),c+(.16,0,0)],.16,PE,10,ACI,True)
    # dedans : la machine, trois lampes
    for x0,x1,y0,y1,z0,z1 in((-1.7,.5,-2.4,-.8,E,.55),): bx(B,SOL,x0,x1,y0,y1,z0,z1,PIE,'xXyYZ',0,True)
    bx(B,SOL,-1.5,.3,-2.2,-1.,.55,1.7,PE,'xXyYZ',VE_,True)
    if not B.loin:
        for k in range(4): a=[(-1.5,-2.2),(.3,-2.2),(.3,-1.),(-1.5,-1.)];b_=[(-1.95,-2.6),(.75,-2.6),(.75,-.6),(-1.95,-.6)];j=(k+1)%4;V=[(*a[k],1.7),(*a[j],1.7),(*b_[j],2.5),(*b_[k],2.5)];n=((0,-1),(1,0),(0,1),(-1,0))[k];FA._tri(B,V,PE,VE_,(*n,0.));FA._tri(B,V[::-1],PE,ACI,(-n[0],-n[1],.2))
        B.tube([(-.6+.62*math.cos(a),-.93,1.12+.62*math.sin(a)) for a in A],.06,PE,6,ACI);[B.barre((-.6,-.93,1.12),(-.6+.6*math.cos(a),-.93,1.12+.6*math.sin(a)),Y3_,.05,.05,PE,ACI,False) for a in A[:-1:5]]
        [(lampe_halle(B,.4,.2,z),B.barre((.4,.2,z+.35),(.4,.2,zz),X3,.02,.02,PE,VE_,False)) for z,zz in((2.75,3.3),(6.,6.8),(9.,12.))]
    B.bloc(SOL,-1.9,.7,-2.55,-.65,1.7,2.5);B.dedans.append((-W,-W,W,W,0,Z3_));tapis(B)
YT=(4.5,24.6);zt=lambda y:7.0-(y-4.5)*.209
def tapis(B):
    """the long covered belt, down from the third floor to the heap ; one walks beside the belt"""
    y0,y1=YT;x0,x1=-2.72,.12;H=lambda y,h:zt(y)+h;P=lambda x,y,h:(x,y,zt(y)+h)
    poly(B,[P(x0,y0-.3,0),P(x1,y0-.3,0),P(x1,y1,0),P(x0,y1,0)],PLA,(0,0,1));poly(B,[P(x0,y1,-.2),P(x1,y1,-.2),P(x1,y0,-.2),P(x0,y0,-.2)],PLA,(0,0,-1));n=8 if B.pres else 4
    for x,s in((x0,-1),(x1,1)):
        V=[P(x,y0,-.3),P(x,y1,-.3),P(x,y1,1.0),P(x,y0,1.0)];FA._tri(B,V,BV,0,(s,0,0));FA._tri(B,[(a-s*.06,b_,c) for a,b_,c in V[::-1]],BH,0,(-s,0,0));B.bute(V);B.bute(V[::-1])
        if B.loin: continue
        ba(B,P(x,y0,1.02),P(x,y1,1.02),.14,.09);ba(B,P(x,y0,2.5),P(x,y1,2.5),.14,.14);ba(B,P(x,y0,-.28),P(x,y1,-.28),.16,.2);[B.barre(P(x,y,-.3),P(x,y,2.5),X3,.13,.13,POU,0,False) for y in np.linspace(y0+.1,y1-.08,n+1)]
    xm=(x0+x1)/2;d=.35
    for x,s in((x0-d,-1),(x1+d,1)): V=[P(x,y0+.02,2.42),P(x,y1+.4,2.42),P(xm,y1+.4,3.3),P(xm,y0+.02,3.3)];poly(B,V,TOL,(s,0,.8));FA._tri(B,[(a,b_,c-.05) for a,b_,c in V[::-1]],BH,0,(-s,0,-.8));riv(B,V[0],V[1],.16)
    B.loin or [riv(B,P(x0-d,y1+.4,2.42),P(xm,y1+.4,3.3),.16),riv(B,P(x1+d,y1+.4,2.42),P(xm,y1+.4,3.3),.16)]
    # le tapis : bande de caoutchouc, rouleaux, joues
    a,b_=x0+.18,x0+1.13;V=[P(a,y0-1.6,.62),P(b_,y0-1.6,.62),P(b_,y1+1.1,.62),P(a,y1+1.1,.62)];FA._tri(B,V,PE,SOMBRE,(0,0,1));FA._tri(B,[(x,y,z-.1) for x,y,z in V[::-1]],PE,SOMBRE,(0,0,-1));B.bloc(R(P(a,y0-1.6,0),(1,0,0),N3(u3((0,1,-.209)))),0,b_-a,0,y1-y0+2.6,0,.64)
    if not B.loin:
        for x in(a-.03,b_+.03): B.barre(P(x,y0-1.6,.6),P(x,y1+1.1,.6),Z3,.05,.2,PE,VE_,True);[B.barre(P(x,y,0),P(x,y,.55),X3,.07,.07,PE,VE_,False) for y in np.linspace(y0-1.2,y1-.3,9 if B.pres else 5)]
        q=random.Random(3)
        for _ in range(26 if B.pres else 10): s=q.uniform(.09,.17);caillou(B,(q.uniform(a+.2,b_-.2),0,0),s,q,P,q.uniform(y0-1.,y1+.8))
        # trois chevalets
        for y in(10.2,15.8,21.4):
            z=zt(y)-.3
            for s in(-1,1): ba(B,(xm+s*2.1,y,-.4),(xm+s*1.15,y,z),.24,.24,None,0,X3)
            ba(B,(xm-1.6,y,z),(xm+1.6,y,z),.22,.26);ba(B,(xm-1.75,y,z*.42),(xm+1.75,y,z*.42),.16,.2);z>3.2 and [ba(B,(xm-s*1.7,y,z*.45),(xm+s*1.15,y,z-.1),.12,.14) for s in(-1,1)]
    for y in(10.2,15.8,21.4): z=zt(y)-.3;[B.bloc(SOL,xm+s*1.62-.2,xm+s*1.62+.2,y-.13,y+.13,-.4,z) for s in(-1,1)]
def caillou(B,c,s,q,P=None,y=0.):
    """a broken stone: a bent box of eight corners"""
    o=u3(P(c[0],y,.62+s*.5)) if P else u3(c);g=q.uniform(0,6.28);k,l=math.cos(g),math.sin(g);J=lambda:q.uniform(.6,1.1);V=[(u3((x*k-y_*l,x*l+y_*k,z)) )*s*J()+o for z in(-.7,.7) for x,y_ in((-1,-.8),(1,-.8),(1,.8),(-1,.8))]
    for f in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)): Q=[V[i] for i in f];m=np.mean(Q,0)-o;FA._tri(B,Q,ROC,0,m/np.linalg.norm(m))
def tas(B):
    """the heap of broken stone at the end of the belt"""
    q=random.Random(6);n=30 if B.pres else 16 if B.moyen else 8;Ra=6.5;h=lambda r:2.75*min(1.,max(0.,1-r/Ra)*1.7);K=[0,1.2,2.3,3.4,4.5,5.6,6.5] if B.pres else [0,2.4,4.4,6.5];X=[[((r+(q.uniform(-.16,.16) if 0<r else 0))*math.cos(2*math.pi*i/n),(r+(q.uniform(-.2,.2) if r else 0))*math.sin(2*math.pi*i/n),(h(r)+(q.uniform(-.09,.09) if B.pres and r<6 else 0)) if r<6.5 else -.25) for i in range(n)] for r in K]
    for A,B_ in zip(X,X[1:]):
        for i in range(n):
            j=(i+1)%n;Q=[A[i],B_[i],B_[j],A[j]] if A is not X[0] else [X[0][0],B_[i],B_[j]];m=u3(np.mean(Q,0));poly(B,Q,ROC,(m[0],m[1],3.))
    if B.pres:
        for _ in range(120): r=Ra*math.sqrt(q.random())*.99;a=q.uniform(0,6.28);s=q.uniform(.12,.34);caillou(B,(r*math.cos(a),r*math.sin(a),h(r)+s*.1),s,q)
# ---------------------------------------------------------------- 3. le bureau et la forge
def bureau(B):
    X,Y=4.75,3.75;E=.05;Z1,Z2=3.15,6.1;C=[(-X,-Y),(X,-Y),(X,Y),(-X,Y)];F1=[[(1.4,2.6,.95,2.4),(4.15,5.35,E,2.35),(6.9,8.1,.95,2.4)],[(2.15,3.35,E,2.35)],[(7.35,8.55,.95,2.4)],[(3.1,4.3,.95,2.4)]];F2=[[(1.4,2.6,4.05,5.45),(4.15,5.35,4.05,5.45),(6.9,8.1,4.05,5.45)],[(1.3,2.4,4.35,5.6)],[(1.35,2.55,4.05,5.45),(7.35,8.55,4.05,5.45)],[(3.1,4.3,4.05,5.45)]]
    for i in range(4):
        r,l=murb(B,C[i],C[(i+1)%4],-1.2,Z2,PIB,F1[i]+F2[i],PLAF,.32);[fv(B,r,h,i*3+k,True,i!=1) for k,h in enumerate(F1[i]+F2[i]) if h[2]>.5]
        B.loin or FA_(B,r,-.04,l+.04,Z1-.12,Z1+.06,-.02,.06,PIE,'xXyYzZ')
        if i%2: B.face(r,[(0,Z2,0),(l,Z2,0),(l/2,9.05,0)],PIB);B.loin or B.face(r,[(l,Z2,-.3),(0,Z2,-.3),(l/2,9.0,-.3)],PLAF);B.bute([r.p(0,Z2,0),r.p(l,Z2,0),r.p(l/2,9.05,0)]);B.loin or fv(B,r,(l/2-.4,l/2+.4,7.1,7.9),i+20,True)
        [huis(B,r,*h,VE_,.32) for h in F1[i] if h[2]<.5]
        if B.pres:
            for s in(0,1):
                for k in range(11): y=-.1+k*.565;e=.62 if (k+s)%2 else .36;FA_(B,r,*((-.03,e) if s==0 else (l-e,l+.03)),y,y+.54,-.02,.035,PIE,'xXyYZ')
    pn_=lambda q,n:pan_ard(B,*q,(),BH,.14);R_=5.2;pn_(((-R_,-4.4,5.66),(R_,-4.4,5.66),(R_,0,9.2),(-R_,0,9.2)),0);pn_(((R_,4.4,5.66),(-R_,4.4,5.66),(-R_,0,9.2),(R_,0,9.2)),0)
    for s in(-1,1): riv(B,(-R_,s*4.4,5.7),(R_,s*4.4,5.7),.2);[riv(B,(e*R_,s*4.4,5.7),(e*R_,0,9.24),.24) for e in(-1,1)]
    B.loin or bx(B,SOL,-R_,R_,-.14,.14,9.12,9.26,PE,'xXyYZ',VE_);cheminee_(B,-3.2,.9,7.6,10.6,PIB)
    # porche
    A=[(-1.5,-5.5,2.62),(1.5,-5.5,2.62),(1.5,-Y,3.35),(-1.5,-Y,3.35)];pan_ard(B,*A,(),BH,.1)
    if not B.loin: riv(B,A[0],A[1],.16);[(pot(B,x,-5.3,-.4,2.55,.18),ba(B,(x,-5.3,2.5),(x,-Y,2.5),.12,.16),ba(B,(x,-5.3,1.9),(x,-4.7,2.45),.09,.1)) for x in(-1.3,1.3)];ba(B,(-1.45,-5.3,2.5),(1.45,-5.3,2.5),.14,.18)
    r,_=FA.repere(C[0],C[1]);B.loin or (FA_(B,r,3.65,5.85,3.38,3.86,0,.05,POU,'xXyYzZ'),lettre(B,r,'bureau',4.75,3.62,1.9,.062))
    # dedans : deux etages, escalier contre le mur du fond
    i,j=X-.32,Y-.32;plancher(B,-i,i,-j,j,E+.01,None,PLA);h=(-1.8,2.65,2.05,j);plancher(B,-i,i,-j,j,Z1,h,None,.22);escal(B,(2.95,2.75,E),(-1,0),4.7,Z1-E,1.25,(1,0));garde_b(B,[(-1.8,2.05,Z1),(2.65,2.05,Z1),(2.65,j,Z1)]);bx(B,SOL,-i,i,-j,j,Z2-.06,Z2,PLAF,'z')
    if B.pres: [ba(B,(x,-j,Z2-.2),(x,j,Z2-.2),.18,.24) for x in(-2.6,0,2.6)];[lampe_halle(B,x,y,z) for x,y,z in((-1.6,-.6,2.35),(1.6,-.6,5.35))];[bas_mur(B,(-i,i,-j,j),z,T_,h=0) for z,T_ in((E,[(-.7,.7,-4.2,-3.2),(4.2,5,-1.7,-.3)]),(Z1,[]))]
    B.dedans.append((-X,-Y,X,Y,0,Z2));forge(B)
def forge(B):
    X0,X1,Y0,Y1=4.75,11.25,-3.4,2.6;zr=lambda y:2.86+(y+4.3)*.262
    r,l=murb(B,(X1,Y1),(X0,Y1),-1.2,zr(Y1)-.05,PIB,[(2.3,3.5,1.2,2.5)] if 0 else [],PIB,.3);r2,l2=FA.repere((X1,Y0),(X1,Y1))
    V=[(0,-1.2,0),(l2,-1.2,0),(l2,zr(Y1),0),(0,zr(Y0),0)];B.face(r2,V,PIB);B.loin or B.face(r2,[(x,y,-.3) for x,y,_ in V[::-1]],PIB);B.bloc(r2,0,l2,-1.2,zr(Y0),-.3,0);FA_(B,r2,-.02,.0,-1.2,zr(Y0),-.3,0,PIB,'x');B.bute([r2.p(*v) for v in V])
    Q=[(X0,-4.3,zr(-4.3)),(X1+.4,-4.3,zr(-4.3)),(X1+.4,Y1+.4,zr(Y1+.4)),(X0,Y1+.4,zr(Y1+.4))];poly(B,Q,TOL,(0,-.25,1));B.loin or (FA._tri(B,[(x,y,z-.06) for x,y,z in Q[::-1]],BH,0,(0,.25,-1)),riv(B,Q[0],Q[1],.18),riv(B,Q[1],Q[2],.2),riv(B,Q[3],Q[2],.2))
    for x in(X0+.16,8.,X1-.18): pot(B,x,Y0+.1,-.4,zr(Y0)-.12,.24);B.pres and [ba(B,(x,Y0+.1,2.1),(x+s*.75,Y0+.1,zr(Y0)-.2),.11,.12) for s in(-1,1) if X0<x+s*.75<X1]
    ba(B,(X0,Y0+.1,zr(Y0)-.16),(X1,Y0+.1,zr(Y0)-.16),.2,.24);B.pres and [ba(B,(x,Y0-.8,zr(Y0-.8)-.14),(x,Y1,zr(Y1)-.14),.14,.18) for x in np.linspace(X0+.3,X1-.3,5)]
    # foyer, hotte, cheminee
    bx(B,SOL,7.2,9.2,1.05,2.3,0,.82,PIB,'xXyYZ',0,True);bx(B,SOL,7.12,9.28,.97,2.3,.82,.94,PIE,'xXyYzZ')
    if not B.loin:
        FA._tri(B,[(7.7,1.35,.955),(8.7,1.35,.955),(8.7,2.1,.955),(7.7,2.1,.955)],'ind_braise',0,(0,0,1));q=random.Random(2);[caillou(B,(q.uniform(7.7,8.7),q.uniform(1.35,2.1),.95),.09,q) for _ in range(12 if B.pres else 0)];B.lampes.append((8.2,1.2,1.4,(2.4,1.2,.45),7.,False))
        a=[(7.15,1.),(9.25,1.),(9.25,2.3),(7.15,2.3)];b_=[(7.8,1.5),(8.6,1.5),(8.6,2.3),(7.8,2.3)]
        for k in(0,1,3): j=(k+1)%4;n=((0,-1),(1,0),(0,1),(-1,0))[k];V=[(*a[j],1.95),(*a[k],1.95),(*b_[k],3.1),(*b_[j],3.1)][::-1];FA._tri(B,V,PIB,0,(*n,.4));bx(B,SOL,7.12,9.28,.97,2.3,1.85,1.97,PIE,'xXyYzZ') if k==0 else None
        [bx(B,SOL,x,x+.16,1.02,1.18,.94,1.85,POU,'xXyY') for x in(7.18,9.06)]
    bx(B,SOL,7.8,8.6,1.5,2.3,3.,6.4,PIB,'xXyY',0,True);bx(B,SOL,7.72,8.68,1.42,2.38,6.4,6.56,PIE,'xXyYzZ')
    # enclume sur son billot, bac, etabli, outils
    B.tour((7.4,-.9,0),[(.30,-.1),(.29,.52),(0,.52)],POU,14);B.bloc(SOL,7.15,7.65,-1.15,-.65,0,.86)
    if not B.loin:
        z=.52;[bx(B,SOL,7.4-a,7.4+a,-.9-b_,-.9+b_,z+c,z+d,PE,'xXyYzZ',SOMBRE) for a,b_,c,d in((.20,.13,0,.07),(.11,.075,.07,.21),(.25,.095,.21,.34))];B.tube([(7.64,-.9,z+.29),(7.8,-.9,z+.30),(7.98,-.9,z+.325)],[.085,.055,.008],PE,8,SOMBRE);B.barre((7.2,-.98,z+.36),(7.42,-.72,z+.36),Z3,.03,.03,POU,0,True);bx(B,SOL,7.36,7.48,-.76,-.68,z+.34,z+.41,PE,'xXyYzZ',SOMBRE)
        B.tour((6.1,1.7,0),[(.34,-.05),(.40,.3),(.36,.72),(.32,.72),(.33,.6)],BV,16);B.tour((6.1,1.7,0),[(.33,.62),(0,.62)],EAU,16);[B.tour((6.1,1.7,z_),[(.40,0),(.405,.05)],PE,16,SOMBRE) for z_ in(.12,.5)]
        bx(B,SOL,10.2,10.95,-2.6,.6,.8,.9,PLA,'xXyYzZ');[bx(B,SOL,x,x+.1,y,y+.1,0,.8,POU,'xXyY') for x in(10.25,10.8) for y in(-2.5,.4)];[B.barre((10.93,-2.2+k*.42,1.5),(10.93,-2.2+k*.42,2.05),X3,.03,.05,PE if k%2 else POU,SOMBRE if k%2 else 0,True) for k in range(6)];bx(B,SOL,10.88,10.95,-2.5,.3,2.05,2.15,POU,'xXyYzZ');lampe_halle(B,7.6,-1.4,2.6)
    B.bloc(SOL,5.75,6.45,1.35,2.05,0,.72);B.bloc(SOL,10.2,10.95,-2.6,.6,0,.9)
    r,_=FA.repere((X0,-4.3),(X1,-4.3));B.loin or (FA_(B,r,2.1,4.7,zr(-4.3)-.02,zr(-4.3)+.62,-.03,.03,POU,'xXyYzZ'),lettre(B,r,'forge',3.4,zr(-4.3)+.3,2.2,.045))
# ---------------------------------------------------------------- 4. le sol : un seul gravier, le bassin, la petite voie
def sol(B):
    sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    Z_=PL.surfaces(sh,AF);da=Z_['da'];trous=Z_['trous'].buffer(-.24,join_style='mitre');dk=PL.DK;pit=sh.Point(*PL.CQ).buffer(35);k=COTE[GRA]
    def nor(x,y): e=.3;a,b_=[(float(PL.pente(x+dx,y+dy))-float(PL.pente(x-dx,y-dy)))/(2*e) for dx,dy in((e,0),(0,e))];n=u3((-a,-b_,1.));return n/np.linalg.norm(n)
    def pose_(G,pas,dz=lambda x,y:0.,bute=True):
        for g0 in sh.get_parts(G):
            x0,y0,x1,y1=g0.bounds;sh.prepare(g0)
            for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                    c_=sh.box(u,v,u+pas,v+pas);L_=[c_] if g0.contains(c_) else sh.get_parts(g0.intersection(c_))
                    for g in L_:
                        if g.geom_type!='Polygon' or g.area<.0004: continue
                        for q in([g] if g is c_ else sh.get_parts(sh.constrained_delaunay_triangles(g))):
                            C=list(sh.geometry.polygon.orient(q).exterior.coords)[:-1];P=np.array([(x,y,dk+float(PL.pente(x,y))+dz(x,y)) for x,y in C]);B.tri(GRA,P,np.array([nor(x,y) for x,y in C]),P[:,:2]*[1,-1]/k);bute and B.bute(P)
    p=1.25 if B.pres else 2.5 if B.moyen else 6.;mare=sh.box(PL.BASSIN[0]-7.5,PL.BASSIN[1]-7.5,PL.BASSIN[0]+7.5,PL.BASSIN[1]+7.5);pose_(da.intersection(pit).difference(trous).difference(mare),p);pose_(da.intersection(mare),p/2);pose_(da.difference(pit).difference(trous),5. if not B.loin else 20.)
    if not B.loin: pose_(da.buffer(1.4).difference(da).difference(Z_['trous']),5.,lambda x,y:-.2*min(1.,da.distance(sh.Point(x,y))/1.4),False)
    a,b_,sa,sb=PL.BASSIN;n=40 if B.pres else 20;T=[2*math.pi*i/n for i in range(n)];P=np.array([(a+PL._pt[0]*sa*math.cos(t)*1.12+PL._bk[0]*sb*math.sin(t)*1.12,b_+PL._pt[1]*sa*math.cos(t)*1.12+PL._bk[1]*sb*math.sin(t)*1.12,PL.ZE) for t in T]);n_=np.cross(P[1]-P[0],P[2]-P[0])[2];P,T=(P,T) if n_>0 else (P[::-1],T[::-1]);B.tri(EAU,P,(0,0,1.),np.array([(.5+.48*math.cos(t),.5+.48*math.sin(t)) for t in T]))
    if B.pres:          # traces de roues : de la route au front de taille, et jusqu'au tas
        for C_ in([(34,13.5),(22,8.3),(12,3.5),(2,-2.5),(-5,-12),(-5.5,-22),(0,-30.5)],[(12,3.5),(5,.6),(-3,3.6),(-9,6.6),(-15,7.4),(-22,7.6)]):
            X=np.array(C_,float)
            for _ in range(3): Q=np.repeat(X,2,0)[1:-1];Q=np.stack([Q[0::2]*.75+Q[1::2]*.25,Q[0::2]*.25+Q[1::2]*.75],1).reshape(-1,2);X=np.concatenate([X[:1],Q,X[-1:]])
            T_=np.gradient(X,axis=0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);N_=np.stack([-T_[:,1],T_[:,0]],1)
            for s in(-.92,.92):
                for p_,q_,n1,n2 in zip(X,X[1:],N_,N_[1:]): FA._tri(B,[(*(p_+n1*(s-.24)),dk+.012),(*(q_+n2*(s-.24)),dk+.012),(*(q_+n2*(s+.24)),dk+.012),(*(p_+n1*(s+.24)),dk+.012)],TRC,0,(0,0,1))
    if B.loin: return
    X_,A_=PL.voie(.7);zz=[float(PL.pente(*x))+dk for x in X_]
    for s in(-1,1):
        P=[(x[0]-math.sin(math.radians(g))*s*.36,x[1]+math.cos(math.radians(g))*s*.36,z+.10) for x,g,z in zip(X_,A_,zz)];P=P if B.pres else P[::3]+[P[-1]];[B.barre(p_,q_,Z3,.05,.10,PE,ACI,False) for p_,q_ in zip(P,P[1:])]
    if B.pres: [B.boite(R((*x,z),(math.cos(math.radians(g)),math.sin(math.radians(g)),0),(-math.sin(math.radians(g)),math.cos(math.radians(g)),0)),-.09,.09,-.62,.62,-.04,.055,POU,'xXyYZ') for x,g,z in zip(X_,A_,zz)]
    # butoir au fond, herbe au bord de la cour
    x,g,z=X_[0],math.radians(A_[0]),zz[0];d=u3((math.cos(g),math.sin(g),0));q_=u3((-d[1],d[0],0));c=u3((*x,z));ba(B,c-q_*.7+(0,0,.55),c+q_*.7+(0,0,.55),.24,.26);[ba(B,c+q_*s*.45,c+q_*s*.45+(0,0,.6),.18,.18,None,0,X3) for s in(-1,1)]
    q=random.Random(9)
    for g0 in sh.get_parts(da):
        L_=g0.exterior
        for _ in range(150):
            p_=L_.interpolate(q.uniform(0,L_.length));r_,t_=rt(p_.x,p_.y)
            if r_<R3+1 and -151<t_<141 or abs(p_.x-35)<3: continue
            touffe(B,p_.x+q.uniform(-.5,.5),p_.y+q.uniform(-.5,.5),-.06,q.uniform(.7,1.3),q)
def herbe(B):
    z=np.load(D+'essai/terrain.npz');u,v,h=z['u'],z['v'],z['z']
    for i in range(u.shape[0]-1):
        for j in range(u.shape[1]-1): quad(B,[(u[k],v[k],h[k]) for k in((i,j),(i+1,j),(i+1,j+1),(i,j+1))],Z3 if 0 else N3(np.cross((1.25,0,h[i+1,j]-h[i,j]),(0,1.25,h[i,j+1]-h[i,j]))),'ind_herbe2')
# ---------------------------------------------------------------- le petit kit : blocs tailles, wagonnets, tas
def bloc_(g):
    def f(B):
        """a cut block ready to leave: straight sides, drill marks, slightly uneven corners"""
        q=random.Random(g);V=[u3((x+q.uniform(-.05,.05),y+q.uniform(-.05,.05),z+(q.uniform(-.05,.03) if z>1 else 0))) for z in(-.15,1.5+.12*g) for x,y in((-1.25,-.8),(1.25,-.8),(1.25,.8),(-1.25,.8))]
        for i,(k,n) in enumerate((((0,1,5,4),(0,-1,0)),((1,2,6,5),(1,0,0)),((2,3,7,6),(0,1,0)),((3,0,4,7),(-1,0,0)),((4,5,6,7),(0,0,1)))):
            Q=[V[j] for j in k];m=FOR if i in((0,1),(2,3))[g] else ROC;l=np.linalg.norm(Q[1]-Q[0]);h=np.linalg.norm(Q[3]-Q[0]);B.tri(m,np.array(Q),u3(n),np.array([(0,.75),(l/3,.75),(l/3,.75-h/2.6),(0,.75-h/2.6)])+(0 if m==FOR else .31*g))
        B.bloc(SOL,-1.25,1.25,-.8,.8,-.15,1.48+.12*g)
        if B.pres:
            for s in(0,1): x=-.7+1.4*s;B.barre((x,-.82,1.5+.12*g),(x,.82,1.5+.12*g),Z3,.09,.012,PE,ACI,False)          # iron straps
            [touffe(B,q.uniform(-1.3,1.3),s*q.uniform(.82,.92),0,q.uniform(.6,1.),q) for s in(-1,1) for _ in range(3)]
    return f
def wagonnet(plein):
    def f(B):
        """a small tipping wagon: iron frame, four wheels, V-shaped body"""
        y=.36;bx(B,SOL,-.75,.75,-.30,.30,.30,.42,PE,'xXyYzZ',ACI)
        for x in(-.45,.45):
            for s in(-1,1): B.tube([(x,s*(y-.05),.24),(x,s*(y+.05),.24)],.19,PE,12 if B.pres else 6,SOMBRE,True)
            B.loin or B.tube([(x,-y,.24),(x,y,.24)],.04,PE,6,ACI)
        S_=[(-.26,.46),(.26,.46),(.62,1.02),(.62,1.22),(-.62,1.22),(-.62,1.02)];I_=[(-.22,.52),(.22,.52),(.57,1.04),(.57,1.22),(-.57,1.22),(-.57,1.04)]
        for K_,s in((S_,1),(I_,-1)):
            for k in(0,1,2,4,5): (a,za),(b_,zb)=K_[k],K_[(k+1)%6];n=u3((0,(zb-za),-(b_-a)))*s;FA._tri(B,[(-.72,a,za),(.72,a,za),(.72,b_,zb),(-.72,b_,zb)],PE,VE_,n/np.linalg.norm(n))
            for e in(-1,1): FA._tri(B,[(e*(.72 if s>0 else .68),a,z) for a,z in K_],PE,VE_,(e*s,0,0))
        if not B.loin: B.tube([(-.74,-.6,1.22),(.74,-.6,1.22),(.74,.6,1.22),(-.74,.6,1.22),(-.74,-.6,1.22)],.035,PE,6,ACI);[B.barre((e*.76,0,.42),(e*.76,0,.95),X3,.06,.3,PE,ACI,True) for e in(-1,1)]
        if plein:
            q=random.Random(4);FA._tri(B,[(-.68,-.56,1.12),(.68,-.56,1.12),(.68,.56,1.12),(-.68,.56,1.12)],ROC,0,(0,0,1));[caillou(B,(q.uniform(-.5,.5),q.uniform(-.38,.38),1.16),q.uniform(.12,.24),q) for _ in range(16 if B.pres else 6)]
        B.bloc(SOL,-.76,.76,-.62,.62,.05,1.26)
    return f
KIT=dict(pf_bloc_a=bloc_(0),pf_bloc_b=bloc_(1),pf_wagonnet=wagonnet(True),pf_wagonnet_vide=wagonnet(False),pf_tas=tas);BX_={}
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
TOUS=dict(carriere=carriere,tour=tour,bureau=bureau,sol=sol)
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('pf_kit' if n=='kit' else 'entrepot_pf_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_pf_'+n,rentre(avec(n,TOUS.get(n,herbe))),2 if n=='herbe' else 6 if n in('carriere','sol') else 8)
            MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{k:[sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']] for k,a in P_.assets.items()},'col',[a['col']['n'] for a in P_.assets.values()],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-900:],flush=True)
