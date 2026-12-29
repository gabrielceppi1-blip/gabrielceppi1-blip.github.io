"""bat_cl.py [noms] : les 6 maisons (3 modeles, chacun retourne et recolore), le sol avec ses haies, le petit kit -> pret/entrepot_cl_<nom>, pret/cl_kit. Repere local de plan_cl.BAT ; z = 0 au sol. bash py.sh bat_cl.py [pierre1 bois1 brique1 brique2 pierre2 bois2 sol kit herbe]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/lotissement/donnees')
from formes_cl import *
from formes_cl import _d,_P
import plan_cl as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/lotissement/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_cl_'+n;q=nor or c;MATL[m]=dict(couleur='cl_%s_col.webp'%c,relief='cl_%s_nor.webp'%q,rugosite_metal='cl_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);ECO,COU=_m('eco','eco',1.1,'v'),_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
BOU,SCI='ind_im_enduit_cl_bout','ind_im_enduit_cl_sciure';MATL[BOU]=dict(couleur='cl_bout_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[BOU]=1.;MATL[SCI]=dict(couleur='cl_sciure_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SCI]=2.
PLAF='ind_im_enduit_cl_plaf';MATL[PLAF]=dict(couleur='cl_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5
X3,Y3=(1,0,0),(0,1,0);NOI='ind_noir'
import inspect;exec(inspect.getsource(huis).replace('PIE','PLA'))      # panneaux de porte en bois miel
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
SPI,BLE,BLD,TOM,CIT,SAL=('ind_im_enduit_cl_spi',*['ind_grille_cl_'+k for k in('ble','bled','tom','cit','sal')])
CRW,_dl='ind_im_enduit_cl_crm',b.MATS.get(DL) or MATV.get(DL) or FA.MATN.get(DL) or MATL.get(DL);MATL[CRW]=dict(couleur='cl_crm_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.8,metal=0.,verre=False);COTE[CRW]=1.5
DLO=DL;DL='ind_im_enduit_cl_dal';MATL[DL]=dict(_dl,couleur='cl_dal_col.webp');COTE[DL]=COTE[DLO]
_K=kit31.Kit;_boi,_bar=_K.boite,_K.barre
def _boite(self,r,x0,x1,y0,y1,z0,z1,m,f='xXyYZ',t=0,*a,**k): return _boi(self,r,x0,x1,y0,y1,z0,z1,*((CRW,f,0) if m==PE and t==CREM else (m,f,t)),*a,**k)
def _barre(self,a,b_,up,w,h,m,t=0,*q,**k): return _bar(self,a,b_,up,w,h,*((CRW,0) if m==PE and t==CREM else (m,t)),*q,**k)
_K.boite,_K.barre=_boite,_barre      # cream paint: warm painted wood, no more worn grey metal
MATL[SPI]=dict(couleur='cl_spi_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SPI]=1.
for _k,_n in((BLE,'ble'),(BLD,'bled'),(TOM,'tom'),(CIT,'cit'),(SAL,'sal')): MATL[_k]=dict(couleur='cl_%s_col.webp'%_n,rugosite=.95,metal=0.,verre=False);COTE[_k]=1.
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
# ================================================================ CLAIR-ALLÉE : trois modeles de maisons
F0,F1,HC,HE,EP=.45,3.25,5.75,6.0,.22;CLS,CLC=_m('cls','cls',2.,'u','clins'),_m('clc','clc',2.,'u','clins');SA=_m('sa','sa',2.,'v','bv');PI2=_m('pi2','pi2',2.,None,'pie');HAI=_m('haie','haie',1.2);MATL[HAI].pop('rugosite_metal')
for _k,_n in(('BRI','brq'),('BRA','bra')): _q='ind_im_enduit_cl_'+_n;MATL[_q]=dict(FA.MATN[FA.ROUGE_B],couleur='cl_%s_col.webp'%_n);COTE[_q]=COTE[FA.ROUGE_B];FIL.update({_q:FIL[FA.ROUGE_B]} if FA.ROUGE_B in FIL else {});globals()[_k]=_q
FRA,FLE='ind_grille_cl_fra','ind_grille_cl_fle'
for _k,_n in((FRA,'fra'),(FLE,'fle')): MATL[_k]=dict(couleur='cl_%s_col.webp'%_n,rugosite=.95,metal=0.,verre=False);COTE[_k]=1.
SAU=_d((.20,.27,.155));print('peinture sauge',SAU,_P[SAU])
def cartes(B,m,a,b_,h,l,d=0.):
    a,b_=u3(a),u3(b_);L_=np.linalg.norm(b_-a)/l;deux(B,m,[a,b_,b_+UP*h,a+UP*h],[(d,.998),(d+L_,.998),(d+L_,.004),(d,.004)])
def deux(B,m,P,U,e=.012):
    """a leaf picture seen from both sides: two sheets back to back, else its back is black in the game"""
    P=np.array(P,float);U=np.array(U,float);n=np.cross(P[1]-P[0],P[2]-P[0]);n/=np.linalg.norm(n);up=np.array([0.,0,1]);B.tri(m,P+n*e,up,U,0);B.tri(m,(P-n*e)[::-1],up,U[::-1],0)
def cote_(p,q): x,y=q[0]-p[0],q[1]-p[1];return 'S' if x>5*abs(y) else 'N' if -x>5*abs(y) else 'E' if y>5*abs(x) else 'W' if -y>5*abs(x) else ''
def fen(B,r,q,num,st,vol=False):
    """window with small panes: stone lintel and sill, or a cream frame ; board shutters"""
    pi=st['lin']=='pierre';verr(B,r,q,num,CREM,PIE if pi else None)
    if B.loin: return
    a,b_,c,d=q;w=(b_-a)/2;pi or cad(B,r,q,.13,-.05,.07,CREM,True)
    if vol:
        for x in(a-.16-w,b_+.16): FA_(B,r,x,x+w,c,d,.0,.05,st['vol'],'xXyYZ');B.pres and [FA_(B,r,x+.03,x+w-.03,y,y+.09,.05,.075,st['vol'],'xXyYZ') for y in(c+.18,d-.28)]
def enveloppe(B,P,st,OUV,HA={},num=0,diag=()):
    """the outside walls along an outline that turns left; OUV: (side, middle, width, bottom, top, kind) in the axes of the house"""
    n=len(P);V=[np.array(p,float) for p in P];U=[(V[(i+1)%n]-V[i])/np.linalg.norm(V[(i+1)%n]-V[i]) for i in range(n)];cr=[float(U[i-1][0]*U[i][1]-U[i-1][1]*U[i][0]) for i in range(n)];m,mi=st['m'],PLAF
    for i in range(n):
        p,q=P[i],P[(i+1)%n];r,L=FA.repere(p,q);s=cote_(p,q);T=[];o,sg=dict(S=(p[0],1),N=(p[0],-1),E=(p[1],1),W=(p[1],-1)).get(s,(0,1))
        for s_,c,w,b0,b1,g in OUV:
            a=(c-o)*sg
            if s_==s and a-w/2>.08 and a+w/2<L-.08: T.append((a-w/2,a+w/2,b0,b1,g))
        if not s and L>1.2: T=[(L/2-.4,L/2+.4,b0,b1,'f') for b0,b1 in diag]
        T4=[t[:4] for t in T];fn=HA.get(i)
        if fn is None: murb(B,p,q,-.3,HE,m,T4,mi,EP)
        else: tympan(B,r,0,L,-.3,(lambda f,o,sg:lambda a:f(o+sg*np.asarray(a,float)))(fn,o,sg),m,0,[] if B.loin else T4,(mi,0),'plat',EP)
        for k,t in enumerate(T):
            if t[4] in 'fv': fen(B,r,t[:4],num+i*7+k,st,t[4]=='v');continue
            a,b_,c,d=t[:4]
            if t[4]=='g': continue
            huis(B,r,a,b_,c,d,st['porte'],EP+.02,t[4]!='i')
            if B.loin: FA_(B,r,a,b_,c,d,0,.03,PE,'Z',st['porte']);continue
            if st['lin']=='pierre': [FA_(B,r,*k_,-.02,.09,PIE,'xXyYZ') for k_ in((a-.32,a-.09,c,d+.10),(b_+.09,b_+.32,c,d+.10),(a-.40,b_+.40,d+.10,d+.36))]
            else: cad(B,r,(a-.09,b_+.09,c,d+.1),.14,-.02,.08,CREM)
        if B.loin: continue
        if st['lin']=='pierre': FA_(B,r,-.05,L+.05,F1-.12,F1+.10,-.02,.07,PIE,'xXyYZ')
        else: FA_(B,r,-.02,L+.02,F1-.10,F1+.10,-.01,.05,PE,'xXyYZ',CREM)
        if fn is None: FA_(B,r,-.05,L+.05,HE-.28,HE+.02,-.02,.12 if m in(PIB,PI2) else .07,PIE if m in(PIB,PI2) else PE,'xXyYZ',0 if m in(PIB,PI2) else CREM)
        for e,k in((0,cr[i]),(1,cr[(i+1)%n])):      # corner boards or quoins
            if k<.7 or L<1.: continue
            if st['lin']=='bois': FA_(B,r,*((-.05,.17) if e==0 else (L-.17,L+.05)),.0,HE-.05,-.01,.05,PE,'xXyYZ',CREM)
            elif B.pres: [FA_(B,r,*((-.04,l) if e==0 else (L-l,L+.04)),z,z+.36,-.02,.05,PIE,'xXyYZ') for j in range(13) for z,l in((.36+j*.41,.50 if (j+e)%2 else .28),)]
        if cr[i]<-.2:                               # inside of a re-entrant corner
            b=V[i];n1,n2=np.array((-U[i-1][1],U[i-1][0])),np.array((-U[i][1],U[i][0]));mt=b+(n1+n2)*EP/(1+n1@n2)
            for a_,c_,nn in((b+n1*EP-U[i-1]*.1,mt,n1),(mt,b+n2*EP+U[i]*.1,n2)): 
                e_=np.array((-nn[1],nn[0]));a_,c_=(a_,c_) if (c_-a_)@e_>0 else (c_,a_);quad(B,[(*a_,F0-.1),(*c_,F0-.1),(*c_,HE),(*a_,HE)],(*nn,0),mi)
def nap2(B,Q,m,ds=None): nap(B,Q,ds or BH,.13,m)
def toit_x(B,X,Y,p,m,cut=(),deb=.5,dp=.5):
    """main roof, ridge along x; cut: stretches of the front slope that stop at the wall (another roof goes over them)"""
    zt=lambda y:HE+p*(Y-abs(y));hf=zt(0);ye=Y+deb;x0,x1=-X-dp,X+dp;pan_ard(B,(x1,ye,zt(ye)),(x0,ye,zt(ye)),(x0,0,hf),(x1,0,hf),(),BH,.13,m);E=sorted({x0,x1,*[v for c in cut for v in c]})
    for a,b_ in zip(E,E[1:]):
        k=any(c[0]<=(a+b_)/2<=c[1] for c in cut);y=-Y+.05 if k else -ye;pan_ard(B,(a,y,zt(y)),(b_,y,zt(y)),(b_,0,hf),(a,0,hf),(),BH,.13,m);k or riv(B,(a,y,zt(y)),(b_,y,zt(y)),.2,CREM)
    riv(B,(x0,ye,zt(ye)),(x1,ye,zt(ye)),.2,CREM)
    for x in(x0,x1): riv(B,(x,ye,zt(ye)),(x,0,hf),.26,CREM);riv(B,(x,-ye,zt(ye)),(x,0,hf),.26,CREM)
    bx(B,SOL,x0,x1,-.15,.15,hf-.06,hf+.07,PE,'xXyYZ',FA.T_ACIER);return hf
def croupe(B,xc,w,yf,pw,p,Y,m,d=.4,av=.45):
    """the crossed gable: its two slopes run back into the main roof"""
    hr=HE+pw*w;yr=-(Y-(hr-HE)/p)+.15;ze=HE-pw*d;yb=-(Y+pw*d/p)
    for s in(-1,1):
        xe=xc+s*(w+d);y0=yf-av;Q=[(xe,y0,ze)]+([(xe,yb+.1,ze)] if yb>y0+.1 else [])+[(xc,yr,hr),(xc,y0,hr)];nap2(B,Q if s>0 else Q,m);riv(B,(xe,y0,ze),(xc,y0,hr),.26,CREM);yb>y0+.3 and riv(B,(xe,y0,ze),(xe,yb,ze),.2,CREM)
    bx(B,SOL,xc-.13,xc+.13,yf-av,yr-.1,hr-.06,hr+.06,PE,'xXyYZ',FA.T_ACIER);return hr
def oeil(B,r,a,z,ra=.34):
    """a round louvre in a gable"""
    if B.loin: return
    n=16 if B.pres else 8;A=[2*math.pi*k/n for k in range(n)];B.face(r,[(a+ra*math.cos(t),z+ra*math.sin(t),.03) for t in A],PE,SOMBRE)
    for t,u in zip(A,A[1:]+A[:1]): B.barre(r.p(a+(ra+.04)*math.cos(t),z+(ra+.04)*math.sin(t),.05),r.p(a+(ra+.04)*math.cos(u),z+(ra+.04)*math.sin(u),.05),r.z,.13,.10,PE,CREM,False)
    B.pres and [FA_(B,r,a-math.sqrt(ra*ra-y*y),a+math.sqrt(ra*ra-y*y),z+y-.03,z+y+.03,.03,.07,PE,'yYZ',CREM) for y in(-.18,-.06,.06,.18)]
def massif(B,x0,x1,y,h=.55,ax='x'):
    """a bed of flowers against the wall"""
    if B.loin: return
    P=lambda s,o:(s,y+o,.35) if ax=='x' else (y+o,s,.35)
    [cartes(B,FLE,P(x0,o),P(x1,o),h*k,2.*h/.6,d) for o,k,d in(((-.2,.8,.1),(0,1.,.43),(.2,1.05,.7)) if B.pres else ((0,1.,0.),))]
    if B.pres: [cartes(B,FLE,P(x,-.3),P(x,.3),h*.95,2.*h/.6,x*.37) for x in np.arange(x0+.35,x1-.1,.8)]
def foyer(B,xi,F):
    """an inside fireplace on the left wall"""
    if not B.loin:
        [bx(B,SOL,xi,xi+.55,y0,y1,F,F+1.1,PIB,'xXyY') for y0,y1 in((-.98,-.55),(.55,.98))];bx(B,SOL,xi,xi+.65,-1.1,1.1,F+1.1,F+1.26,PLA,'xXyYzZ',0,False,'y');bx(B,SOL,xi,xi+.32,-.8,.8,F+1.26,F1-.24,PIB,'xXyY');bx(B,SOL,xi,xi+.07,-.55,.55,F,F+1.1,NOI,'X')
        if B.pres: [rondin(B,(xi+.27,-.36+k*.05,F+.12+.16*k),(xi+.37,.36-k*.05,F+.12+.16*k),.08) for k in range(2)];B.lampes.append((xi+.8,0.,F+.6,(1.5,.85,.38),4.5,False))
    B.bloc(SOL,xi,xi+.55,-.98,.98,F,F+1.2)
def cuisine(B,x,y0,y1,yh,c,e=None):
    """kitchen along the right wall: low units and sink from y0 to y1, high units from y0 to yh"""
    B.bloc(SOL,x-.6,x,y0,y1,F0,F0+.9)
    if B.loin: return
    bx(B,SOL,x-.52,x,y0,y1,F0,F0+.1,PE,'xyY',SOMBRE);bx(B,SOL,x-.58,x,y0,y1,F0+.1,F0+.86,c,'xyYz');bx(B,SOL,x-.63,x,y0-.02,y1+.02,F0+.86,F0+.92,PIE,'xXyYzZ');bx(B,SOL,x-.36,x,y0,yh,F0+1.45,F0+2.2,c,'xyYzZ')
    if not B.pres: return
    for a,b_,z0,z1,xf in((y0,y1,F0+.14,F0+.82,x-.58),(y0,yh,F0+1.49,F0+2.16,x-.36)):
        k=max(1,round((b_-a)/.6));w=(b_-a)/k
        for i in range(k): bx(B,SOL,xf-.022,xf,a+i*w+.025,a+(i+1)*w-.025,z0,z1,c,'xyYzZ');bx(B,SOL,xf-.05,xf-.022,a+i*w+w/2-.07,a+i*w+w/2+.07,z1-.10 if z0<F0+1 else z0+.07,z1-.08 if z0<F0+1 else z0+.09,PE,'xyYzZ',ACI)
    ym=(yh+y1)/2;bx(B,SOL,x-.50,x-.14,ym-.3,ym+.3,F0+.922,F0+.926,PE,'Z',ACI);bx(B,SOL,x-.46,x-.18,ym-.26,ym+.26,F0+.927,F0+.93,PE,'Z',SOMBRE);B.tube([(x-.1,ym,F0+.92),(x-.1,ym,F0+1.2),(x-.2,ym,F0+1.24),(x-.27,ym,F0+1.16)],.016,PE,6,ACI)
def interieur(B,X,Y,ext,part,xB,xC,st,portes=(),ypart=None):
    """two levels: living room and kitchen ; two bedrooms, a bathroom, the landing ; the stair along the back wall"""
    top=X-5.8;xs=top+4.2;xi,yi=X-EP+.01,Y-EP+.01;trou=[(top,xs+.3,2.76,yi)];K=dict(m=PLA,mb=PLAF)
    dalle_poly(B,rect(-X+.02,X-.02,-Y+.02,Y-.02),F0,.75,(),m=PLA,mb=PIE);dalle_poly(B,rect(-xi,xi,-yi,yi),F1,.24,trou,sauf=(0,1,2,3),**K);dalle_poly(B,rect(-xi,xi,-yi,yi),HC+.2,.2,(),sauf=(0,1,2,3),**K);B.dedans.append((-X,-Y,X,Y,F0,HC))
    for E in ext: [dalle_poly(B,E,z+.004,e,(),sauf=tuple(range(len(E))),**K) for z,e in((F0,.7),(F1,.24),(HC+.2,.2))]
    if B.loin: return
    escal(B,(xs,3.5,F0),(-1,0),4.2,F1-F0,1.35,(1,0));garde_b(B,[(top+.12,2.70,F1),(xs+.33,2.70,F1),(xs+.33,yi-.05,F1)],1.0)
    C=dict(ep=.14,t=CREM);y0=ypart if ypart is not None else -yi;cl2(B,(part,y0),(part,2.3),F0,F1-.24,PLAF,PLAF,(-y0-1.1,),w=1.5,h=2.32,**C)
    cl2(B,(-xi,1.25),(xi,1.25),F1,HC,PLAF,PLAF,(top-2.55+xi,top+.45+xi),w=1.3,h=2.3,**C);cl2(B,(xB,-yi if not ext or ypart is None else -yi),(xB,1.12),F1,HC,PLAF,PLAF,(),w=1.,h=2.1,**C);cl2(B,(xC,1.25),(xC,yi),F1,HC,PLAF,PLAF,(.35,),w=1.25,h=2.3,**C)
    bas_mur(B,(-xi,part-.14,-yi,yi),F0,list(portes)+[(part-.4,part+.2,-1.1+0,.42),(part-.4,part+.2,2.25,yi+.2)],0,.82,CREM,st['bas']);bas_mur(B,(-xi,xi,-yi,yi),F1,[e[:4] for e in portes if e[4:]]+[(top-.2,xs+.4,2.7,yi+.2)],0,0)
    bx(B,SOL,-X+1.45,-X+4.5,-.95,1.25,F0+.0,F0+.022,st['tap'],'xXyYZ');[bx(B,SOL,*q,F0+.02,F0+.034,CRW,'xXyYZ') for q in((-X+1.6,-X+4.35,-.80,-.74),(-X+1.6,-X+4.35,1.04,1.10),(-X+1.6,-X+1.66,-.74,1.04),(-X+4.29,-X+4.35,-.74,1.04))]
    if B.pres: [lampe(B,x,y,z,1.8,8.) for x,y,z in(((-X+part)/2,-1.2,F1-.26),((X+part)/2,-1.8,F1-.26),((-X+xB)/2,-1.6,HC-.02),((X+xB)/2,-1.6,HC-.02),(top-1.2,2.7,HC-.02),((-X+xC)/2,2.8,HC-.02))]
    B.pres and lampe(B,(-X+part)/2,2.4,F1-.26,1.4,6.)
S1,S2=1.35,4.1
def m_bois(B,st):
    X,Y,p=6.,4.5,.85;P=PL.MP['bois'];gz=lambda y:HE-.10+p*np.maximum(0.,Y-np.abs(y));OUV=[('S',-1.2,1.3,F0,2.78,'q'),('S',-4.7,1.1,S1,2.75,'f'),('S',-2.95,1.1,S1,2.75,'f'),('S',-4.8,.9,S2,5.4,'v'),('S',-2.42,.9,S2,5.4,'v'),('S',-.02,.9,S2,5.4,'v'),('S',3.6,2.2,1.2,2.8,'f'),('S',3.6,1.7,4.0,5.45,'v'),
      ('E',-2.6,1.1,1.45,2.75,'f'),('E',-2.2,.95,S2,5.4,'v'),('N',-1.75,1.2,F0,2.78,'p'),('N',-4.3,1.1,S1,2.75,'v'),('N',-4.3,.8,4.4,5.4,'f'),('N',2.5,1.,4.4,5.5,'f'),('N',5.15,.8,S1,2.75,'f'),('N',5.15,.8,S2,5.4,'f'),('W',-2.8,1.,S1,2.75,'v'),('W',2.8,1.,S1,2.75,'v'),('W',-2.8,.95,S2,5.4,'v'),('W',2.8,.95,S2,5.4,'v')]
    enveloppe(B,P,st,OUV,{2:lambda x:HE-.10+np.maximum(0.,2.4-np.abs(x-3.6)),4:gz,6:gz},100);interieur(B,X,Y,[rect(1.42,5.78,-5.8,-4.2)],.9,-.75,-2.5,st,[(-1.9,-.5,-5,-4),(-2.4,-1.1,4,5),(-7,-5.2,-1.1,1.1),(1.2,6.2,-6.2,-4,1)]);foyer(B,-X+.21,F0);cuisine(B,X-.21,-5.7,-1.7,-3.4,st['cui'])
    hf=toit_x(B,X,Y,p,st['toit'],[(1.2,6.5)]);croupe(B,3.6,2.4,-6.,1.,p,Y,st['toit']);[FA.lucarne(B,(x,-3.75),(0,-1),6.85,1.,1.1,1.75,FA.STYLES['blanc'],(num,3),CREM,st['toit']) for x,num in((-4.4,5),(-1.6,6))];[FA.lucarne(B,(x,3.75),(0,1),6.85,1.,1.1,1.75,FA.STYLES['blanc'],(num,3),CREM,st['toit']) for x,num in((-2.6,7),(2.6,8))]
    if not B.loin: oeil(B,FA.repere((1.2,-6.),(6.,-6.))[0],2.4,6.9);[oeil(B,FA.repere(*q)[0],4.5,7.6) for q in(((6.,-4.5),(6.,4.5)),((-6.,4.5),(-6.,-4.5)))];FA_(B,FA.repere((1.2,-6.),(6.,-6.))[0],.1,4.7,HE-.16,HE+.04,-.01,.06,PE,'xXyYZ',CREM)
    cheminee_(B,-X-.44,0.,-.3,11.2,BRI,.46,.72,2);B.loin or bx(B,SOL,-X-1.0,-X,-.95,.95,-.3,1.7,BRI,'xXyYZ',0,True)
    # la galerie : plancher, quatre poteaux creme, barriere blanche, toit bas
    yg=-6.9;PX=(-5.85,-4.0,-2.25,-.15,1.05)
    for x in PX: pot(B,x,yg+.2,0.,2.85,.17,PE,CREM);B.loin or bx(B,SOL,x-.14,x+.14,yg+.06,yg+.34,F0,F0+.16,PE,'xXyYZ',CREM);[ba(B,(x+s*.06,yg+.2,2.3),(x+s*.5,yg+.2,2.75),.08,.09,PE,CREM,Y3) for s in(-1,1) if -6.<x+s*.5<1.2]
    ba(B,(-6.,yg+.2,2.86),(1.2,yg+.2,2.86),.18,.22,PE,CREM);pan_ard(B,(-6.5,yg-.3,2.82),(1.55,yg-.3,2.82),(1.2,-Y,3.72),(-6.3,-Y,3.72),(),BH,.12,st['toit']);riv(B,(-6.5,yg-.3,2.82),(1.55,yg-.3,2.82),.18,CREM);riv(B,(-6.5,yg-.3,2.82),(-6.3,-Y,3.72),.18,CREM);riv(B,(1.55,yg-.3,2.82),(1.2,-6.1,3.2),.18,CREM)
    [garde_b(B,q,.9,True,CREM) for q in([(-2.25,yg+.2,F0),(-5.85,yg+.2,F0),(-5.85,-Y-.05,F0)],[(-.15,yg+.2,F0),(1.05,yg+.2,F0),(1.05,-6.05,F0)])]
    if B.pres: [lampe(B,x,-5.7,3.0,1.5,6.) for x in(-4.,0.)]
    massif(B,1.5,5.7,-6.45);massif(B,-5.8,-2.5,-7.2)
def m_brique(B,st):
    X,Y,p=5.4,4.5,.8;P=PL.MP['brique'];gz=lambda y:HE-.10+p*np.maximum(0.,Y-np.abs(y));OUV=[('S',-.7,1.2,F0,2.78,'d'),('S',-3.3,1.2,1.1,2.75,'f'),('S',-3.3,1.2,3.95,5.45,'f'),('S',2.8,1.5,1.45,2.75,'v'),('S',-.75,.85,S2,5.4,'f'),('S',2.8,1.5,S2,5.4,'v'),('E',.6,1.2,F0,2.78,'i'),('E',-2.7,.95,S2+.3,5.4,'f'),('E',3.6,.8,1.6,2.6,'f'),
      ('N',-2.35,1.2,F0,2.78,'p'),('N',-4.3,.8,4.4,5.4,'f'),('N',2.1,1.,4.4,5.5,'f'),('N',4.6,.8,S1,2.75,'f'),('N',4.6,.8,S2,5.4,'f'),('N',-4.3,.9,S1,2.75,'f'),('W',-2.8,1.,S1,2.75,'v'),('W',2.8,1.,S1,2.75,'v'),('W',-2.8,.95,S2,5.4,'v'),('W',2.8,.95,S2,5.4,'v')]
    enveloppe(B,P,st,OUV,{5:gz,7:gz},200,((1.1,2.75),(3.95,5.45)));interieur(B,X,Y,[[(-4.62,-4.2),(-3.96,-5.4),(-2.64,-5.4),(-1.98,-4.2)]],.3,-1.35,-3.1,st,[(-1.4,0.,-5,-4),(-3.,-1.7,4,5),(-7,-4.6,-1.1,1.1),(-4.8,-1.8,-5,-4,1)]);foyer(B,-X+.21,F0);cuisine(B,X-.21,-4.2,-.3,-2.2,st['cui'])
    xc=-3.3;hf=toit_x(B,X,Y,p,st['toit'],[(xc-2.35,xc+2.35)]);croupe(B,xc,2.05,-Y,1.05,p,Y,st['toit'],.3,.4);r,_=FA.repere((xc-2.05,-Y),(xc+2.05,-Y));tympan(B,r,0,4.1,HE-.15,lambda a:HE-.10+1.05*(2.05-np.abs(np.asarray(a,float)-2.05)),st['m'],0,(),(PLAF,0),'plat',.2);oeil(B,r,2.05,7.45,.26)
    Q=[(-5.1,-Y),(-4.25,-5.88),(-2.35,-5.88),(-1.5,-Y)];z=HE+.0;[FA._tri(B,[(*a,z),(*b_,z),(xc+(b_[0]-xc)*.5,-Y,z+.95),(xc+(a[0]-xc)*.5,-Y,z+.95)],st['toit'],0,((a[1]-b_[1])*-.5,-.6 if a[1]==b_[1] else -.3,.8)) for a,b_ in zip(Q,Q[1:])]
    B.loin or [B.barre((*a,z-.05),(*b_,z-.05),Z3,.08,.2,PE,CREM,True) for a,b_ in zip(Q,Q[1:])];FA._tri(B,[(*q,z-.02) for q in Q],PE,CREM,(0,0,-1))
    # le petit porche
    rs,_=FA.repere((-1.7,-Y),(X,-Y));x=-.7
    for s in(-1,1): pot(B,x+s*.86,-Y-1.18,0.,2.85,.17,PE,CREM);nap2(B,[(x+s*1.16,-6.05,2.82),(x+s*1.16,-Y,2.82),(x,-Y,3.68),(x,-6.05,3.68)],st['toit']);riv(B,(x+s*1.16,-6.05,2.82),(x,-6.05,3.68),.2,CREM);ba(B,(x+s*.86,-Y-1.3,2.9),(x+s*.86,-Y,2.9),.16,.18,PE,CREM)
    ba(B,(x-.95,-Y-1.18,2.9),(x+.95,-Y-1.18,2.9),.16,.18,PE,CREM);B.face(R((x,-Y-1.24,2.95),X3,Z3),[(-.95,0,0),(.95,0,0),(0,.66,0)],PE,CREM);cheminee_(B,-X-.40,0.,-.3,11.,st['m'],.42,.68,2)
    # le garage : pignon sur rue, porte relevee, passage vers la maison
    Fg,hg,xm=F0,3.2,7.65;gg=lambda a:hg-.08+.72*(2.25-np.abs(np.asarray(a,float)-2.25));dalle_poly(B,rect(X,9.88,-3.58,2.98),Fg,.6,(),m=DL,mb=PIE);B.dedans.append((X,-3.6,9.9,3.,Fg,hg));G=PL.GAR
    for i,T in((0,[(.75,3.75,Fg,2.85)]),(1,[(1.6,2.7,1.65,2.65),(4.2,5.3,1.65,2.65)]),(2,[(1.0,2.3,Fg,2.78)])):
        r,L_=FA.repere(G[i],G[i+1])
        if i==1: murb(B,G[i],G[i+1],-.3,hg,st['m'],T,PLAF,EP)
        else: tympan(B,r,0,L_,-.3,gg,st['m'],0,[] if B.loin else T,(PLAF,0),'plat',EP);i==0 and oeil(B,r,2.25,3.8,.22)
        [fen(B,r,t,230+k,st) for k,t in enumerate(T) if t[2]>1]
        if i==0: B.loin and FA_(B,r,*T[0],0,.03,PE,'Z',CREM);cad(B,r,T[0],.18,-.24,.08,CREM);B.loin or [FA.lanterne_mur(B,r,x_,2.35,.9) for x_ in(.32,4.18)]
        if i==2: huis(B,r,*T[0],st['porte'],EP+.02);cad(B,r,(.91,2.39,Fg,2.88),.12,-.02,.08,CREM)
    for s in(-1,1): xe=xm+s*(2.25+(.4 if s>0 else 0));ze=hg-(.4*.72 if s>0 else 0);nap2(B,[(xe,-4.05,ze),(xe,3.4,ze),(xm,3.4,hg+1.62),(xm,-4.05,hg+1.62)],st['toit'],PLAF);[riv(B,(xe,y,ze),(xm,y,hg+1.62),.24,CREM) for y in(-4.05,3.4)];s>0 and riv(B,(xe,-4.05,ze),(xe,3.4,ze),.18,CREM)
    bx(B,SOL,xm-.12,xm+.12,-4.05,3.4,hg+1.56,hg+1.68,PE,'xXyYZ',FA.T_ACIER)
    if B.pres: bx(B,SOL,6.2,9.1,-3.2,-.8,2.97,3.03,PE,'xXyYzZ',CREM);[bx(B,SOL,x_-.03,x_+.03,-3.3,.6,3.03,3.09,PE,'xXyYz',ACI) for x_ in(6.25,9.05)];lampe(B,7.65,1.2,3.75,1.7,8.);bx(B,SOL,8.6,9.66,.3,1.15,1.3,1.38,PLA,'xXyYzZ');[bx(B,SOL,x_-.05,x_+.05,.35,1.1,Fg,1.3,POU,'xXyY') for x_ in(8.7,9.55)]
    B.bloc(SOL,8.6,9.66,.3,1.15,Fg,1.38);massif(B,1.2,4.6,-4.95);massif(B,-4.2,-2.4,-6.05)
def m_pierre(B,st):
    X,Y,p=5.6,4.5,1.;P=PL.MP['pierre'];OUV=[('S',-.2,1.25,F0,2.75,'p'),('S',2.05,.95,S1,2.75,'v'),('S',4.25,.95,S1,2.75,'v'),('S',-2.0,.9,S1,2.75,'f'),*[('S',x,.95,S2,5.45,'f') for x in(-2.,-.2,2.05,4.25)],*[(s,c,.95,b0,b1,'f') for s,c in(('S',-5.),('W',-3.9)) for b0,b1 in((1.2,2.75),(3.98,5.45))],
      ('E',-1.7,1.1,1.45,2.75,'f'),('E',-2.4,.95,S2,5.45,'f'),('E',2.6,.95,1.5,2.75,'f'),('N',-2.15,1.2,F0,2.78,'p'),('N',-4.4,1.,S1,2.75,'f'),('N',-4.4,.8,4.4,5.4,'f'),('N',2.3,1.,4.4,5.5,'f'),('N',4.8,.8,S1,2.75,'f'),('N',4.8,.8,S2,5.45,'f'),('W',1.2,1.1,S1,2.75,'f'),('W',2.7,.9,S2,5.45,'f')]
    oc=[(-5.0+q*math.cos(math.radians(22.5+45*i)),-3.9+q*math.sin(math.radians(22.5+45*i))) for q in(1.92,) for i in range(8)];enveloppe(B,P,st,OUV,{},300,((1.2,2.75),(3.98,5.45)))
    interieur(B,X,Y,[oc],1.,-1.15,-2.9,st,[(-.9,.5,-5,-4),(-2.8,-1.5,4,5),(-7,-2.9,-7,-1.8,1)]);cuisine(B,X-.21,-4.2,-.8,-2.4,st['cui'])
    # le toit d'ardoise a quatre pans, la tourelle et sa fleche
    xe,ye,z=X+.45,Y+.45,HE+.05;h=z+ye*p;xr=xe-ye;m=st['toit'];E=[(-xe,-ye,z),(xe,-ye,z),(xe,ye,z),(-xe,ye,z)];a,b_=(-xr,0,h),(xr,0,h)
    pan_ard(B,E[0],E[1],b_,a,(),PLAF,.13,m);pan_ard(B,E[2],E[3],a,b_,(),PLAF,.13,m);[nap2(B,q,m,PLAF) for q in([E[1],E[2],b_],[E[3],E[0],a])];[riv(B,E[i],E[(i+1)%4],.2,CREM) for i in range(4)]
    B.loin or [B.barre(u3(p_)+(0,0,.03),u3(q)+(0,0,.03),Z3,.16,.07,PE,FA.T_ACIER,False) for p_,q in((E[0],a),(E[3],a),(E[1],b_),(E[2],b_))];bx(B,SOL,-xr-.1,xr+.1,-.14,.14,h-.06,h+.07,PE,'xXyYZ',FA.T_ACIER);[FA.lucarne(B,(x,-3.7),(0,-1),7.0,.95,1.1,1.5,FA.STYLES['pierre'],(n_,4),CREM,m) for x,n_ in((-.2,15),(2.35,16))];FA.lucarne(B,(0.,3.7),(0,1),7.0,.95,1.1,1.5,FA.STYLES['pierre'],(17,4),CREM,m);cheminee_(B,3.1,1.7,8.4,11.9,st['m'],.6,.4,2)
    if not B.loin:
        for x in(-xr,xr): B.tour((x,0,h),[(.10,0),(.14,.12),(.05,.22),(.03,.7),(0,.78)],PE,8,FA.T_ACIER)
    c_=(-5.,-3.9);ra,zt=2.15,7.55;V=[(c_[0]+ra*math.cos(math.radians(22.5+45*i)),c_[1]+ra*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    for i in range(8):
        q0,q1=V[i],V[(i+1)%8];r,L_=FA.repere(q0,q1);B.nappe(r,0,L_,HE-.1,zt,st['m'],0,'plat',(),rangs=(HE-.1,));B.bute([(*q0,HE-.1),(*q1,HE-.1),(*q1,zt),(*q0,zt)])
        if not B.loin: FA_(B,r,-.05,L_+.05,HE-.2,HE+.02,-.02,.10,PIE,'xXyYZ');FA_(B,r,-.08,L_+.08,zt-.26,zt+.04,-.02,.16,PIE,'xXyYzZ');i in(3,4,5,6,2,7) and B.pres and oeil(B,r,L_/2,6.75,.24)
        K=lambda v,f:(c_[0]+(v[0]-c_[0])*f,c_[1]+(v[1]-c_[1])*f);o=((q0[0]+q1[0])/2-c_[0],(q0[1]+q1[1])/2-c_[1],.6);FA._tri(B,[(*K(q0,1.2),zt),(*K(q1,1.2),zt),(*K(q1,.78),zt+1.15),(*K(q0,.78),zt+1.15)],m,0,o);FA._tri(B,[(*K(q0,.78),zt+1.15),(*K(q1,.78),zt+1.15),(*c_,zt+4.7)],m,0,o);FA._tri(B,[(*K(q0,1.2),zt),(*K(q1,1.2),zt),(*c_,zt)],PE,CREM,(0,0,-1))
    if not B.loin: B.tour((*c_,zt+4.62),[(.08,0),(.13,.14),(.05,.24),(.03,1.0),(0,1.1)],PE,8,FA.T_ACIER)
    massif(B,1.3,5.3,-4.95);massif(B,-2.7,-1.15,-4.95)
BAS=.38      # le plancher arrive au ras du dallage : aucune marche, aucun socle ; les murs descendent 68 cm sous le sol
def descend(f):
    def g(B):
        f(B);k=np.array([0.,0.,BAS])
        for q,v in B.T.items():
            N_=[]
            for A in v: A=np.array(A).copy();A[...,2]-=BAS;N_.append(A)
            B.T[q]=N_
        B.col[:]=[np.array(t)-k for t in B.col];B.lampes[:]=[(l[0],l[1],l[2]-BAS,*l[3:]) for l in B.lampes];B.dedans[:]=[(*d[:4],d[4]-BAS,d[5]-BAS) for d in B.dedans]
    return g
def miroir(f):
    """the same house turned over: everything goes to -x"""
    def g(B):
        f(B)
        for k,v in B.T.items():
            N_=[]
            for A in v: A=np.array(A)[:,::-1].copy();A[...,0]*=-1;A[...,3]*=-1;N_.append(A)
            B.T[k]=N_
        B.col[:]=[np.array(t)[::-1]*np.array([-1.,1.,1.]) for t in B.col];B.lampes[:]=[(-l[0],*l[1:]) for l in B.lampes];B.dedans[:]=[(-d[2],d[1],-d[0],d[3],d[4],d[5]) for d in B.dedans]
    return g
_c3=lambda **k:k;TEI=dict(bois1=_c3(m=CLS,lin='bois',vol=CRW,porte=VE_,toit=FA.ARD,cui=CRW,bas=SA,tap=SA),bois2=_c3(m=CLC,lin='bois',vol=SA,porte=SAU,toit=TUI,cui=SA,bas=SA,tap=RV),brique1=_c3(m=BRI,lin='pierre',vol=CRW,porte=SAU,toit=FA.ARD,cui=SA,bas=CRW,tap=RV),brique2=_c3(m=BRA,lin='pierre',vol=SA,porte=VE_,toit=TUI,cui=CRW,bas=SA,tap=SA),pierre1=_c3(m=PIB,lin='pierre',vol=SA,porte=SAU,toit=FA.ARD,cui=CRW,bas=SA,tap=RV),pierre2=_c3(m=PI2,lin='pierre',vol=RV,porte=VE_,toit=FA.ARD,cui=SA,bas=CRW,tap=SA))
def maison_(n): f=dict(bois=m_bois,brique=m_brique,pierre=m_pierre)[n[:-1]];g=lambda B:f(B,TEI[n]);g=descend(g);return miroir(g) if PL.LOT[n]['s']<0 else g
# ================================================================ le sol, les haies, les barrieres
def haie(B,P,h=1.12,w=.8,g=0):
    """a clipped hedge along a line: rounded, uneven, with loose twigs on its shoulders"""
    P=[u3((*p[:2],0.)) for p in P];D_=[np.linalg.norm(b_-a) for a,b_ in zip(P,P[1:])];L=sum(D_);n=max(1,round(L/(.8 if B.pres else 3. if B.moyen else 9.)));S_=np.concatenate([[0],np.cumsum(D_)]);A=np.array(P);s=np.linspace(0,L,n+1);C=np.stack([np.interp(s,S_,A[:,k]) for k in range(3)],1);T_=np.gradient(C,axis=0) if n>1 else np.repeat((C[1]-C[0])[None],2,0);T_/=np.linalg.norm(T_,axis=1,keepdims=True);N_=np.stack([T_[:,1],-T_[:,0],0*T_[:,0]],1);q=np.random.default_rng(int(abs(P[0][0]*7+P[0][1]*13)*10)%9999+g)
    F=np.array([(-.46,-.06),(-.53,.42),(-.46,.84),(-.22,1.),(.22,1.),(.46,.84),(.53,.42),(.46,-.06)] if not B.loin else [(-.5,-.05),(-.45,1.),(.45,1.),(.5,-.05)]);m=len(F);d=np.gradient(F*[w,h],axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);no=np.stack([-d[:,1],d[:,0]],1);arc=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(F*[w,h],axis=0),axis=1))]);V,Nn,Uu=[],[],[]
    for i in range(n+1):
        for j in range(m): e=1+(q.uniform(-.07,.07) if B.pres else 0);z=F[j,1]*h*(1+(q.uniform(-.05,.05) if B.pres and F[j,1]>.5 else 0));V.append(C[i]+N_[i]*F[j,0]*w*e+UP*z);Nn.append(N_[i]*no[j,0]+UP*no[j,1]);Uu.append((s[i]/1.2,-arc[j]/1.2))
    X_=[t for i in range(n) for j in range(m-1) for a in(i*m+j,) for t in((a,a+1,a+m+1),(a,a+m+1,a+m))];B.tri(HAI,np.array(V),np.array(Nn),np.array(Uu),0,X_)
    for i,sg in((0,-1),(n,1)):
        Q=[V[i*m+j] for j in range(m)];U_=[(F[j,0]*w/1.2,-F[j,1]*h/1.2) for j in range(m)];k=np.cross(Q[3]-Q[0],Q[-1]-Q[0])@T_[i]*sg if m>4 else np.cross(Q[1]-Q[0],Q[-1]-Q[0])@T_[i]*sg
        if k<0: Q,U_=Q[::-1],U_[::-1]
        B.tri(HAI,np.array(Q),T_[i]*sg,np.array(U_),0)
    if B.pres:
        for e in(-1,1):
            for i in range(n):
                a,b_=[C[k]+N_[k]*e*.33*w+UP*h*.84 for k in(i,i+1)];o=[N_[k]*e*.05+UP*.30 for k in(i,i+1)];deux(B,FRA,[a,b_,b_+o[1],a+o[0]],[(s[i]/1.2+.3*e,.998),(s[i+1]/1.2+.3*e,.998),(s[i+1]/1.2+.3*e,.01),(s[i]/1.2+.3*e,.01)])
    for a,b_,l in zip(P,P[1:],D_): B.bloc(R(a,(b_-a)/l,Z3),0,l,-.1,h*.95,-w*.42,w*.42)
def cloture_(B,P,h=.98):
    """a white picket fence; boards stop bullets"""
    P=[u3((*p[:2],0.)) for p in P]
    for k,(a,b_) in enumerate(zip(P,P[1:])):
        L=np.linalg.norm(b_-a);r=R(a,(b_-a)/L,Z3);B.bloc(r,0,L,-.1,h,-.05,.05)
        if B.loin: FA_(B,r,0,L,.1,h,-.02,.02,PE,'zZY',CREM);continue
        for x in((0,L) if k==len(P)-2 else (0,)): FA_(B,r,x-.06,x+.06,-.3,h+.10,-.06,.06,PE,'xXzZ',CREM);FA_(B,r,x-.09,x+.09,h+.10,h+.16,-.09,.09,PE,'xXyYzZ',CREM)
        [FA_(B,r,.06,L-.06,z,z+.08,-.045,-.012,PE,'yYzZ',CREM) for z in(.24,.70)];n=max(2,round(L/(.17 if B.pres else .5)))
        for i in range(n):
            x0,x1=L*(i+.2)/n,L*(i+.8)/n;z1=h-.07;FA_(B,r,x0,x1,.09,z1,-.012,.014,PE,'xXzZ' if B.pres else 'zZ',CREM)
            if B.pres: xm=(x0+x1)/2;B.face(r,[(x0,z1,.014),(x1,z1,.014),(xm,z1+.07,.014)],PE,CREM);B.face(r,[(x1,z1,-.012),(x0,z1,-.012),(xm,z1+.07,-.012)],PE,CREM)
def muret_(B,P,h=.8):
    P=[u3((*p[:2],0.)) for p in P]
    for a,b_ in zip(P,P[1:]): L=np.linalg.norm(b_-a);r=R(a,(b_-a)/L,Z3);FA_(B,r,-.02,L+.02,-.4,h,-.2,.2,PIB,'xXzZ');FA_(B,r,-.04,L+.04,h,h+.10,-.26,.26,PIE,'xXyYzZ');B.bloc(r,0,L,-.1,h+.1,-.24,.24)
    for p in(P[0],P[-1]): bx(B,SOL,p[0]-.3,p[0]+.3,p[1]-.3,p[1]+.3,-.4,h+.3,PIB,'xXyY',0,True);bx(B,SOL,p[0]-.37,p[0]+.37,p[1]-.37,p[1]+.37,h+.3,h+.42,PIE,'xXyYzZ')
def sol(B):
    sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    Z_=PL.surfaces(sh,AF);ru,pav,bat=[Z_[k] for k in('ru','da','bat')];pe=lambda c:float(PL.pente(*c[:2]));p=5. if B.pres else 9. if B.moyen else 40.;bas=sh.Polygon([PL.ent(4.,-12),PL.ent(40,-12),PL.ent(40,12),PL.ent(4.,12)])
    def pose_(G,m,z,t=0,bute=True,pas=None):
        pas=pas or p
        for g0 in sh.get_parts(G):
            if g0.geom_type!='Polygon': continue
            x0,y0,x1,y1=g0.bounds
            for u in np.arange(math.floor(x0/pas)*pas,x1,pas):
                for v in np.arange(math.floor(y0/pas)*pas,y1,pas):
                    for g in sh.get_parts(g0.intersection(sh.box(u,v,u+pas,v+pas))):
                        if g.geom_type!='Polygon' or g.area<.0004: continue
                        for q in([g] if len(g.exterior.coords)==5 and not g.interiors and g.equals(g.convex_hull) else sh.get_parts(sh.constrained_delaunay_triangles(g))): q=sh.geometry.polygon.orient(q);quad(B,[(*c[:2],z+pe(c)) for c in list(q.exterior.coords)[:-1]],Z3,m,t,bute=bute)
    def bord(G,z,m):
        if B.loin: return
        for g in sh.get_parts(G):
            if g.geom_type!='Polygon': continue
            for kr,ri in enumerate([g.exterior,*g.interiors]):
                c=list((sh.geometry.polygon.orient(sh.Polygon(ri))).exterior.coords);s=-1 if kr else 1
                for a,b_ in zip(c,c[1:]):
                    l=math.dist(a,b_)
                    if s<0: a,b_=b_,a
                    l>.04 and quad(B,[(*a[:2],z-.35+pe(a)),(*b_[:2],z-.35+pe(b_)),(*b_[:2],z+pe(b_)),(*a[:2],z+pe(a))],((b_[1]-a[1])/l,-(b_[0]-a[0])/l,0),m)
    f=1.9 if B.pres else 4.5
    for G,m,z in((ru,BIT,-.06),(pav.difference(bat.buffer(-.3)),DL,.05)): pose_(G.difference(bas),m,z);pose_(G.intersection(bas),m,z,pas=f)
    bord(pav.segmentize(2.),.05,PIE)
    for g,P in PL.bords(): dict(haie=haie,clot=cloture_,mur=muret_)[g](B,P)
    # la place : l'ilot du grand arbre, son banc de pierre rond, les fleurs
    x,y=PL.PC;cyl(B,x,y,PL.RI,-.2,.42,PIB,28 if B.pres else 12);cyl(B,x,y,PL.RI-.36,-.2,.42,PIB,28 if B.pres else 12,0,{},True,False);n=28 if B.pres else 12
    for i in range(n): a,b_=2*math.pi*i/n,2*math.pi*(i+1)/n;Q=[(x+q*math.cos(t),y+q*math.sin(t),.5) for q,t in((PL.RI+.05,a),(PL.RI+.05,b_),(PL.RI-.40,b_),(PL.RI-.40,a))];quad(B,Q,Z3,PIE,bute=True);B.loin or [quad(B,[(*Q[j][:2],.42),(*Q[k][:2],.42),Q[k],Q[j]],((1 if j==0 else -1)*math.cos((a+b_)/2),(1 if j==0 else -1)*math.sin((a+b_)/2),0),PIE) for j,k in((0,1),(2,3))]
    if not B.loin:
        k=12 if B.pres else 6;W_=[(x+2.55*math.cos(2*math.pi*i/k),y+2.55*math.sin(2*math.pi*i/k),0.) for i in range(k+1)];[cartes(B,FLE,a,b_,.62,2.1,i*.63) for i,(a,b_) in enumerate(zip(W_,W_[1:]))];B.pres and [cartes(B,FLE,(x+1.9*math.cos(t),y+1.9*math.sin(t),0.),(x+2.85*math.cos(t),y+2.85*math.sin(t),0.),.6,2.1,t) for t in np.linspace(0,6.283,13)[:-1]]
    # l'enseigne de l'entree, sur son muret
    c=u3((*PL.ent(3.6,8.2),0.));t=u3((-PL.DE[1],PL.DE[0],0.));r=R(c-t*1.7,t,Z3);FA_(B,r,0,3.4,-.4,.62,-.2,.2,PIB,'xXzZ');FA_(B,r,-.06,3.46,.62,.72,-.26,.26,PIE,'xXyYzZ');B.bloc(r,0,3.4,-.1,.7,-.2,.2);[(FA_(B,r,a-.07,a+.07,.72,1.62,-.07,.07,POU,'xXyYzZ')) for a in(.35,3.05)]
    if not B.loin: FA_(B,r,.15,3.25,.86,1.44,-.05,.05,SA,'xXyYzZ');lettre(B,r,'nom',1.7,1.15,2.95,.06);lettre(B,R(r.p(3.4,0,0),-r.x,r.y,-r.z),'nom',1.7,1.15,2.95,.06);w_=r.p(0,0,.5);[cartes(B,FLE,r.p(.1,0,s*.42),r.p(3.3,0,s*.42),.42,1.5,.2) for s in(1,-1)]
    if B.loin: return
    li=pav.difference(pav.buffer(-.18,join_style='mitre')).difference(bat.buffer(.03));pose_(li.difference(bas),PIE,.056,0,False,20.);pose_(li.intersection(bas),PIE,.058,0,False,f)
def herbe(B):
    """for the viewer only: a lawn with the street cut out"""
    sys.path.insert(0,D+'../aerodrome/pylib');import shapely as sh;from shapely import affinity as AF
    for q in sh.get_parts(sh.constrained_delaunay_triangles(sh.box(-220,-200,220,200).difference(PL.surfaces(sh,AF)['ru']))): quad(B,[(*c[:2],-.03) for c in list(sh.geometry.polygon.orient(q).exterior.coords)[:-1]],Z3,'ind_herbe2')
# ================================================================ le petit kit
def lit(B):
    """a wooden bed, headboard towards +y"""
    B.bloc(SOL,-.72,.72,-1.02,1.02,0,.55)
    if B.loin: bx(B,SOL,-.7,.7,-1.,1.,0,.52,CLC,'xXyYZ');return
    bx(B,SOL,-.76,.76,.98,1.05,0,1.1,PLA,'xXyYZ');bx(B,SOL,-.80,.80,.96,1.07,1.1,1.16,POU,'xXyYzZ');bx(B,SOL,-.76,.76,-1.05,-.99,0,.55,PLA,'xXyYZ');[bx(B,SOL,s*.73-.03,s*.73+.03,-1.,1.,.2,.38,PLA,'xXzZ') for s in(-1,1)];bx(B,SOL,-.70,.70,-.98,.97,.30,.54,'ind_im_enduit','xXyYZ')
    P=[(-.74,.30),(-.74,.52),(-.66,.60),(.66,.60),(.74,.52),(.74,.30)]
    for a,b_ in zip(P,P[1:]): quad(B,[(b_[0],-1.0,b_[1]),(b_[0],.35,b_[1]),(a[0],.35,a[1]),(a[0],-1.0,a[1])],N3(V3(a[1]-b_[1],0,b_[0]-a[0])),SA)
    B.face(R((0,-1.0,0),X3,Z3),[(x,z,0) for x,z in P[::-1]],SA);bx(B,SOL,-.70,.70,.18,.42,.602,.618,'ind_im_enduit','yYZ')
    for x in(-.35,.35): Q=[(x-.29,.50),(x+.29,.50),(x+.29,.90),(x-.29,.90)];q=[(x+(a-x)*.72,.70+(b_-.70)*.62) for a,b_ in Q];[FA._tri(B,[(*Q[i],.56),(*Q[(i+1)%4],.56),(*q[(i+1)%4],.70),(*q[i],.70)],'ind_im_enduit',0,((Q[i][0]+Q[(i+1)%4][0])/2-x,(Q[i][1]+Q[(i+1)%4][1])/2-.7,.12)) for i in range(4)];FA._tri(B,[(*k,.70) for k in q],'ind_im_enduit',0,Z3)
def table_(X,Y,H,ep=.05):
    def f(B):
        B.bloc(SOL,-X,X,-Y,Y,0 if H<.6 else H-.12,H);bx(B,SOL,-X,X,-Y,Y,H-ep,H,PLA,'xXyYzZ')
        if not B.loin: [bx(B,SOL,i*(X-.09)-.04,i*(X-.09)+.04,j*(Y-.09)-.04,j*(Y-.09)+.04,0,H-ep,POU,'xXyY') for i in(-1,1) for j in(-1,1)];[bx(B,SOL,-X+.1,X-.1,j*(Y-.09)-.015,j*(Y-.09)+.015,H-ep-.1,H-ep,POU,'yYz') for j in(-1,1)];[bx(B,SOL,j*(X-.09)-.015,j*(X-.09)+.015,-Y+.1,Y-.1,H-ep-.1,H-ep,POU,'xXz') for j in(-1,1)]
    return f
def etagere(B):
    """a book case, its back towards +y"""
    B.bloc(SOL,-.6,.6,-.17,.17,0,1.75)
    if B.loin: bx(B,SOL,-.6,.6,-.17,.17,0,1.75,PLA,'xXyYZ');return
    [bx(B,SOL,s*.58-.02,s*.58+.02,-.17,.17,0,1.75,PLA,'xXyYZ') for s in(-1,1)];bx(B,SOL,-.58,.58,.14,.17,0,1.75,PLA,'yY');q=random.Random(5);[bx(B,SOL,-.58,.58,-.165,.14,z-.03,z,PLA,'yzZ') for z in(.12,.52,.92,1.32,1.75)]
    for z in(.12,.52,.92,1.32):
        x=-.54
        while B.pres and x<.42: w=q.uniform(.09,.2);bx(B,SOL,x,x+w-.012,-.10-q.uniform(0,.04),.12,z,z+q.uniform(.22,.33),PE,'xXyZ',q.choice((VE_,SAU,CREM,ACI,VE_,SAU)));x+=w if q.random()>.16 else w+.14
def boite(B):
    """a letter box on its post"""
    if B.loin: bx(B,SOL,-.1,.1,-.2,.2,.9,1.2,PE,'xXyYZ',VE_);return
    bx(B,SOL,-.05,.05,-.05,.05,-.2,.95,PE,'xXyY',CREM);n=8 if B.pres else 4;A=[(.11*math.cos(math.pi*i/n),1.10+.11*math.sin(math.pi*i/n)) for i in range(n+1)];Q=[(.11,.95),*A,(-.11,.95)]
    for a,b_ in zip(Q,Q[1:]): FA._tri(B,[(a[0],-.24,a[1]),(a[0],.24,a[1]),(b_[0],.24,b_[1]),(b_[0],-.24,b_[1])],PE,VE_,((a[0]+b_[0])/2,0,(a[1]+b_[1])/2-1.06))
    [FA._tri(B,[(x,s*.24,z) for x,z in Q],PE,VE_,(0,s,0)) for s in(-1,1)];bx(B,SOL,.11,.125,-.02,.02,1.05,1.32,PE,'xXyYZ',CREM);bx(B,SOL,.11,.125,-.14,-.02,1.22,1.32,PE,'xXyYzZ',CREM);B.bloc(SOL,-.1,.1,-.2,.2,0,1.2)
def reverbere(B):
    """a street lamp: turned post, curved arm towards +y... the street, warm lantern"""
    n=12 if B.pres else 6;B.tour((0,0,0),[(.17,0),(.17,.12),(.12,.2),(.12,.62),(.07,.74),(.055,3.5),(.075,3.56),(.03,3.66),(0,3.7)],PE,n,FA.T_NOIR if 0 else SOMBRE);B.bloc(SOL,-.1,.1,-.1,.1,0,3.5)
    P=[(0,.0,3.3),(0,.25,3.62),(0,.6,3.72),(0,.86,3.60)];B.tube([u3(p) for p in P],.028,PE,6,SOMBRE);y=.86
    B.tour((0,y,3.06),[(0,0),(.10,.02),(.15,.38),(0,.38)],'ind_lampe',n);B.tour((0,y,3.42),[(.21,0),(.17,.07),(.06,.16),(.03,.24),(0,.25)],PE,n,SOMBRE);B.pres and [B.barre((math.cos(t)*.105,y+math.sin(t)*.105,3.07),(math.cos(t)*.155,y+math.sin(t)*.155,3.44),(math.cos(t),math.sin(t),0),.018,.018,PE,SOMBRE,False) for t in np.linspace(0,6.283,7)[:-1]]
def chaise(B):
    """a plain wooden chair, its back towards +y"""
    B.bloc(SOL,-.2,.2,-.2,.2,0,.46)
    if B.loin: bx(B,SOL,-.2,.2,-.2,.2,.38,.45,PLA,'xXyYzZ');bx(B,SOL,-.2,.2,.17,.2,.45,.9,PLA,'yY');return
    [bx(B,SOL,s*.18-.02,s*.18+.02,-.20,-.16,0,.42,POU,'xXyY') for s in(-1,1)];[ba(B,(s*.18,.18,0),(s*.18,.23,.95),.04,.04,POU,0,X3) for s in(-1,1)];bx(B,SOL,-.21,.21,-.22,.20,.42,.455,PLA,'xXyYzZ')
    for z,h,d in((.62,.05,.0),(.74,.05,.006),(.86,.09,.012)): bx(B,SOL,-.17,.17,.205+d,.225+d,z,z+h,PLA,'yYzZ')
KIT=dict(cl_chaise=chaise,cl_lit=lit,cl_table=table_(.8,.45,.75),cl_basse=table_(.5,.3,.42),cl_etagere=etagere,cl_boite=boite,cl_reverbere=reverbere)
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
TOUS={**{n:maison_(n) for n in PL.BAT},"sol":sol}
if __name__=='__main__':
    import traceback,json;MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL}
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('cl_kit' if n=='kit' else 'entrepot_cl_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_cl_'+n,rentre(avec(n,TOUS.get(n,herbe))),8)
            [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{c:sum(p['i'] for p in a['parts'][c])//3 for a in list(P_.assets.values())[:1] for c in a['parts']},'col',[a['col']['n'] for a in P_.assets.values()][:4],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-1100:],flush=True)
