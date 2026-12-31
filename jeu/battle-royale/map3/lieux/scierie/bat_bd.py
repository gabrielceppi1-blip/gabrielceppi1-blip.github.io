"""bat_bd.py [noms] : les 4 batiments de la scierie, son sol et son petit kit (troncs, planches) -> pret/entrepot_bd_<nom>, pret/bd_kit. Repere local de plan_bd.BAT ; z = 0 au sol. bash py.sh bat_bd.py [halle maison sechoir bureau sol kit herbe]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/scierie/donnees')
from formes_bd import *
import plan_bd as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/scierie/';FIL=base.FIL
def _m(n,c,k,fil=None,nor=None):
    m='ind_im_enduit_bd_'+n;q=nor or c;MATL[m]=dict(couleur='bd_%s_col.webp'%c,relief='bd_%s_nor.webp'%q,rugosite_metal='bd_%s_arm.webp'%q,rugosite=.9,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,BV,BR=_m('bh','bh',1.87,'u'),_m('bv','bv',2.,'v'),_m('br','br',1.,'u');PIB,PLA,POU,TAV=_m('pie','pie',2.),_m('pl','pl',1.5,'u'),_m('pou','pou',.8,'v'),_m('tav','tav',2.4);ECO,COU=_m('eco','eco',1.1,'v'),_m('cour','cour',5.2);TRA=_m('trace','trace',5.2,None,'cour');BRC=_m('brc','brc',1.,'u','br')
BOU,SCI='ind_im_enduit_bd_bout','ind_im_enduit_bd_sciure';MATL[BOU]=dict(couleur='bd_bout_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[BOU]=1.;MATL[SCI]=dict(couleur='bd_sciure_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False);COTE[SCI]=2.
PLAF='ind_im_enduit_bd_plaf';MATL[PLAF]=dict(couleur='bd_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF;COTE[DL]=1.5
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
# ---------------------------------------------------------------- 1. la grande halle de sciage (facade ouverte : y mini, vers la cour)
def halle(B):
    F,G,he,p,hf=.15,3.75,6.,.675,11.4;zt=lambda y:he+p*(8-abs(y));c=cotes((-18.,18.,-8.,8.));XP=[-18+4.5*k for k in range(9)];c0,c1,cm,zc=4.5,13.5,9.,10.05;LX,ly=14.,1.5
    dalle_poly(B,rect(-18,18,-8,8),F,.7,(),m=DL,mb=PIE);B.dedans.append((-18,-8,18,8,0,10.))
    # pignons et mur du fond : pierre claire en bas, planches au-dessus
    fn=lambda a:he-.12+p*(8-abs(a-8));W_T=[(9.2,14.2,F,3.9),(7.2,8.8,7.3,9.)];E_T=[(1.1,3.3,F,2.75),(11.1,12.5,G,5.9),(4.,5.2,4.7,5.8),(7.4,8.6,4.7,5.8),(7.2,8.8,7.3,9.)]
    for s,T in(('W',W_T),('E',E_T)):
        r,L=FA.repere(*c[s]);tympan(B,r,0,16,-.2,fn,BH,0,T,(BV,0),'plat',.24);FA.soubassement(B,r,16,.0,1.25,.13,PIB,[t[:2] for t in T if t[2]<1]);[fv(B,r,t,20) for t in T if t[2]>4.];rs=r
        if B.loin: [FA._bo(B,r,*t,0,.03,PE,'Z',SOMBRE) for t in T[:1]];continue
        [FA._bo(B,r,*q,-.27,.07,POU,'xXyYzZ') for t in T if t[2]<4. for q in((t[0]-.18,t[0],t[2],t[3]+.2),(t[1],t[1]+.18,t[2],t[3]+.2),(t[0]-.3,t[1]+.3,t[3],t[3]+.26))]
        [FA._bo(B,r,a-.11,a+.11,1.25,fn(a)-.05,-.01,.07,POU,'xXZ') for a in(.12,4.,8.,12.,15.88) if not any(t[0]-.1<a<t[1]+.1 for t in T)];FA._bo(B,r,0,16,5.75,6.0,-.01,.09,POU,'yYZ')
        if s=='W':        # la grande porte coulissante, ouverte, sur son rail
            FA._bo(B,r,8.6,16.6-.6,4.02,4.16,.10,.26,PE,'xXyYzZ',ACI)
            f=r.a(5.9,F,.12);FA._bo(B,f,0,3.2,0,3.85,0,.07,BV,'xXyYzZ');[FA._bo(B,f,*q,.07,.10,PE,'xXyYZ',VE_) for q in((0,3.2,.0,.2),(0,3.2,1.8,2.),(0,3.2,3.65,3.85),(0,.2,0,3.85),(3.,3.2,0,3.85))];B.bloc(f,0,3.2,0,3.85,0,.1)
        else: huis(B,r,11.1,12.5,G,5.9,VE_,.24,False)
        lampion(B,r,14.75 if s=='W' else .6,2.7)
    NT=[(24.05,25.45,F,2.55)]+[(18-x-.65,18-x+.65,1.5,2.95) for x in(-15.75,-11.25,-2.25,2.25,6.75,11.25,15.75)]+[(18-x-.55,18-x+.55,4.6,5.55) for x in(-11.25,-2.25,6.75,15.75)]
    r,L=murb(B,*c['N'],-.2,5.95,BH,NT,BV);FA.soubassement(B,r,L,.0,1.25,.13,PIB,[NT[0][:2]]);[fv(B,r,t,40+i,vol=B.pres and i<7) for i,t in enumerate(NT[1:])];nap(B,[(-8.1,9.5,2.78),(-5.4,9.5,2.78),(-5.4,8.02,3.4),(-8.1,8.02,3.4)]);riv(B,(-8.1,9.5,2.78),(-5.4,9.5,2.78),.2);[ba(B,(x,8.,2.1),(x,9.35,2.62),.11,.12,None,0,X3) for x in(-7.95,-5.55)];huis(B,r,*NT[0]);B.loin or [FA._bo(B,r,18-x-.12,18-x+.12,1.25,5.95,-.01,.08,POU,'xXZ') for x in XP];FA.descente(B,r,.3,.0,5.2);FA.descente(B,r,35.7,.0,5.2);FA.coffret(B,r,22.6)
    # facade : 5 travees ouvertes, 2 sous le pignon de l'atelier, 1 fermee
    for x in XP[:6]+[13.5,18.]:
        if x<=c0: pot(B,x if abs(x)<18 else x*.99,-7.83,.9 if x<c0 else 0,5.6,.34);bx(B,SOL,x-.32,x+.32,-8.12,-7.5,-.3,.95,PIB,'xXyYZ',0,True);
        if x<c0 and not B.loin: [ba(B,(x+s*.1,-7.83,4.1),(x+s*1.35,-7.83,5.5),.16,.18,None,0,Y3) for s in((1,) if x<-17 else (-1,1))]
    B.loin or [ba(B,(-18.,-7.83,5.72),(c0,-7.83,5.72),.3,.36),ba(B,(-18.,-7.83,5.42),(c0,-7.83,5.42),.2,.12)]
    for k in(0,3):        # murets d'appui : deux abris dans la facade ouverte
        x0,x1=XP[k]+.32,XP[k+1]-.32;bx(B,SOL,x0,x1,-8.05,-7.6,-.3,1.05,PIB,'yY',0,True);bx(B,SOL,x0-.02,x1+.02,-8.12,-7.53,1.05,1.17,PIE,'yYzZ',0,True)
    T=[(3.3,5.7,F,2.9),(3.8,5.2,G,5.9),(1.,2.3,1.5,2.8),(6.7,8.,1.5,2.8),(1.1,2.4,4.5,5.7),(6.6,7.9,4.5,5.7),(3.8,5.2,7.45,8.7)];r,L=FA.repere((c0,-8.),(c1,-8.));gn=lambda a:he-.12+.9*(4.5-abs(a-4.5));tympan(B,r,0,9,-.2,gn,BH,0,T,(BV,0),'plat',.24);FA.soubassement(B,r,9,.0,1.25,.13,PIB,[T[0][:2]]);[fv(B,r,t,60+i,vol=i<4 and B.pres) for i,t in enumerate(T[2:])]
    r3,_=murb(B,(c1,-8.),(18.,-8.),-.2,5.95,BH,[(1.5,3.,1.5,2.8),(1.6,2.9,4.5,5.6)],BV);FA.soubassement(B,r3,4.5,.0,1.25,.13,PIB);[fv(B,r3,t,70) for t in((1.5,3.,1.5,2.8),(1.6,2.9,4.5,5.6))]
    if not B.loin:
        [FA._bo(B,r,*q,-.27,.07,POU,'xXyYzZ') for t in T[:2] for q in((t[0]-.16,t[0],t[2],t[3]+.2),(t[1],t[1]+.16,t[2],t[3]+.2),(t[0]-.26,t[1]+.26,t[3],t[3]+.24))];[FA._bo(B,r,a-.14,a+.14,1.25,5.9,-.01,.09,POU,'xXZ') for a in(.05,8.95)];[FA._bo(B,r3,a-.12,a+.12,1.25,5.9,-.01,.09,POU,'xXZ') for a in(4.38,)]
        ens(B,r,'nom',4.5,6.62,5.6,.06);[lampion(B,r,x,2.6) for x in(2.75,6.25)];ba(B,(cm,-9.9,9.35),(cm,-8.,9.35),.2,.24,None,0,Z3,True);B.pres and (B.tube([(cm,-9.7,9.25),(cm,-9.7,6.9)],.015,PE,5,SOMBRE),B.tour((cm,-9.7,6.6),[(0,0),(.09,.04),(.1,.2),(.04,.3),(0,.3)],PE,8,ACI))
        for s,x in((0,3.4),(1,5.6)): f=r.a(x,F,.02).ry(math.radians(-100 if s==0 else -80));FA._bo(B,f,0,1.15,0,2.7,-.03,.03,BV,'xXyYzZ');[FA._bo(B,f,*q,.03,.05,PE,'xXyYZ',VE_) for q in((0,1.15,.1,.28),(0,1.15,2.4,2.58))];[FA._bo(B,f,*q,-.05,-.03,PE,'xXyYz',VE_) for q in((0,1.15,.1,.28),(0,1.15,2.4,2.58))];B.bloc(f,0,1.15,0,2.7,-.04,.04)
    # balcon de chargement
    dalle_poly(B,rect(6.,12.,-9.6,-8.),G,.18,(),m=PLA,mb=BH);garde_b(B,[(6.05,-8.,G),(6.05,-9.55,G),(11.95,-9.55,G),(11.95,-8.,G)],1.0,True);[ba(B,(x,-8.,2.7),(x,-9.45,3.55),.16,.16,None,0,X3) for x in(6.2,11.8)]
    # l'etage, la passerelle, trois montees
    dalle_poly(B,rect(4.4,17.76,-7.76,7.76),G,.28,(),m=PLA,mb=BH);dalle_poly(B,rect(-17.74,4.42,6.1,7.76),G,.18,(),m=PLA,mb=BH)
    for x in(4.55,9.,13.5): ba(B,(x,-7.7,3.32),(x,7.7,3.32),.26,.32);[pot(B,x,y,F,3.2,.28) for y in((-3.9,.6) if x<5 else (-2.6,2.6))]
    B.loin or [ba(B,(x,6.2,3.45),(x,7.8,2.6),.14,.14,None,0,X3) for x in XP[1:5]];ba(B,(-17.7,6.2,3.48),(4.4,6.2,3.48),.16,.24)
    garde_b(B,[(-16.25,6.16,G),(4.45,6.16,G)]);garde_b(B,[(4.5,-7.7,G),(4.5,4.2,G)]);garde_b(B,[(4.5,5.68,G),(4.5,6.16,G)]);escal(B,(-16.95,.5,F),(0,1),5.6,G-F,1.3,(1,0));escal(B,(-1.6,4.94,F),(1,0),6.05,G-F,1.3,(1,1))
    dalle_poly(B,rect(18.,19.55,3.,4.9),G,.18,(),m=PLA,mb=BH);garde_b(B,[(18.1,4.85,G),(19.5,4.85,G),(19.5,3.05,G)],1.,True);escal(B,(18.85,-2.9,0.),(0,1),5.95,G,1.3,(0,1));[pot(B,19.42,y,-.3,G-.1,.16) for y in(3.1,4.8)]
    # charpente
    zl=zt(ly)-.32;[ferme_b(B,x,7.85,5.85,ly,zl,avant=abs(x-cm)>1) for x in XP[1:-1]];B.pres and [ba(B,(-17.9,s*y,zt(y)-.27),(x1,s*y,zt(y)-.27),.12,.18) for y in(3.6,5.8) for s,x1 in((1,17.9),(-1,4.6+(8-y)*.75))]
    # le toit : bardeaux, planches miel dessous, rives vertes ; pignon de l'atelier ; lanterneau
    x0,x1,ye=-19.2,19.2,9.3;pn(B,x0,c0,-ye,zt(ye),-ly,zt(ly));pn(B,c1,x1,-ye,zt(ye),-ly,zt(ly));pn(B,x0,x1,ye,zt(ye),ly,zt(ly));[nap(B,[(a,-8.,he),(cm,-2.,zc),(cm,-ly,zt(ly)),(a,-ly,zt(ly))]) for a in(c0,c1)]
    for a,b_ in((x0,-LX),(LX,x1)): [pn(B,a,b_,s*ly,zt(ly),0.,hf) for s in(-1,1)];bx(B,SOL,a,b_,-.18,.18,hf-.05,hf+.08,PE,'xXyYZ',VE_)
    for s in(-1,1): xe=cm+s*5.2;ze=he-.9*.7;yv=-8-.9*.7/.675;nap(B,[(xe,-9.7,ze),(cm,-9.7,zc),(cm,-2.,zc),(xe,yv,ze)]);riv(B,(xe,-9.7,ze),(cm,-9.7,zc),.3);riv(B,(xe,-9.7,ze),(xe,yv,ze))
    [ba(B,(a,-8.,he-.27),(cm,-1.9,zc-.27),.3,.34) for a in(c0,c1)];ba(B,(cm,-9.6,zc-.26),(cm,-1.5,zc-.26),.2,.3);[ba(B,(a,0,hf-.26),(b_,0,hf-.26),.2,.3) for a,b_ in((x0+.1,-LX),(LX,x1-.1))];[ba(B,(-LX,s*(ly+.02),zt(ly)-.13),(LX,s*(ly+.02),zt(ly)-.13),.14,.34) for s in(-1,1)];ba(B,(-LX-.5,0,zt(ly)+1.2+ly*.675-.2),(LX+.5,0,zt(ly)+1.2+ly*.675-.2),.16,.2)
    bx(B,SOL,cm-.18,cm+.18,-9.75,-2.,zc-.05,zc+.08,PE,'xXyYZ',VE_)
    for x in(x0,x1): [(riv(B,(x,s*ye,zt(ye)),(x,s*ly if 0 else 0,hf),.3)) for s in(-1,1)]
    [riv(B,a,b_) for a,b_ in(((x0,-ye,zt(ye)),(c0,-ye,zt(ye))),((c1,-ye,zt(ye)),(x1,-ye,zt(ye))),((x0,ye,zt(ye)),(x1,ye,zt(ye))))]
    if B.pres: [ba(B,(x,s*7.9,he-.24),(x,s*9.2,zt(9.2)-.22),.09,.14,None,0,X3) for x in np.arange(-18.9,19.,.9) for s in(-1,1) if s>0 or not c0-.8<x<c1+.8]
    zb,zh=zt(ly)-.05,zt(ly)+1.2;zf=zh+(ly)*.675
    for s in(-1,1):
        rl=R((-s*LX*-1 if 0 else (-LX if s<0 else LX),s*ly,0),(1 if s<0 else -1,0,0),Z3)
        if B.loin: FA._bo(B,rl,0,2*LX,zb,zh,-.02,0,PE,'Z',VE_)
        else: [FA._bo(B,rl,0,2*LX,zb+.12+k*.235,zb+.12+k*.235+.15,-.05,-.01,PE,'yYzZ',VE_) for k in range(5)];[B.barre((x,s*(ly-.06),zb-.2),(x,s*(ly-.06),zh+.05),X3,.14,.14,POU,0,False) for x in np.linspace(-LX+.07,LX-.07,15)]
        pn(B,-LX-.6,LX+.6,s*(ly+.55),zh-.55*.675,0.,zf);riv(B,(-LX-.6,s*(ly+.55),zh-.37),(LX+.6,s*(ly+.55),zh-.37),.2);[riv(B,(x,s*(ly+.55),zh-.37),(x,0,zf),.22) for x in(-LX-.6,LX+.6)]
        Q=[(s*LX,-ly,zt(ly)-.1),(s*LX,ly,zt(ly)-.1),(s*LX,ly,zh),(s*LX,0,zf-.05),(s*LX,-ly,zh)];FA._tri(B,Q,BV,0,(s,0,0));B.loin or FA._tri(B,[(x-s*.05,y,z) for x,y,z in Q],BV,0,(-s,0,0))
    bx(B,SOL,-LX-.6,LX+.6,-.16,.16,zf-.05,zf+.08,PE,'xXyYZ',VE_)
    # la scie : rails, chariot et son tronc, lame, table a rouleaux
    yc=-3.7
    if not B.loin:
        for s in(-.55,.55): bx(B,SOL,-25.5,-6.4,yc+s-.05,yc+s+.05,.17,.29,PE,'xXyYZ',ACI)
        [bx(B,SOL,x-.1,x+.1,yc-.85,yc+.85,-.1,.17,POU,'xXyYZ') for x in np.arange(-25.3,-18.2,.95 if B.pres else 1.9)]
        [bx(B,SOL,-15.2,-9.2,yc+s-.08,yc+s+.08,.42,.62,PE,'xXyYzZ',VE_) for s in(-.5,.5)];[bx(B,SOL,x-.09,x+.09,yc-.62,yc+.62,.44,.60,PE,'xXyYzZ',VE_) for x in(-15.,-12.2,-9.4)];B.pres and [B.tube([(x,yc+s-.05,.42),(x,yc+s+.05,.42)],.14,PE,10,SOMBRE,True) for x in(-14.5,-9.9) for s in(-.55,.55)];[bx(B,SOL,x-.05,x+.05,yc-.62,yc-.5,.6,1.45,PE,'xXyYZ',VE_) for x in(-14.6,-12.2,-9.8)]
        n=40 if B.pres else 14;o=(-6.6,yc+.46,.98);A=[2*math.pi*i/n for i in range(n)];rr=lambda i:.82 if i%2 else .75
        for s in(-1,1): P=np.array([(o[0]+math.cos(a)*rr(i),o[1]+s*.006,o[2]+math.sin(a)*rr(i)) for i,a in enumerate(A)]);B.tri(PE,P if s<0 else P[::-1],(0,s,0),np.zeros((n,2)),BLA)
        B.pres and B.tube([(o[0],o[1]-.06,o[2]),(o[0],o[1]+.5,o[2])],.07,PE,8,SOMBRE,True);bx(B,SOL,-7.3,-5.9,yc+.62,yc+1.5,F,1.0,PE,'xXyYZ',VE_);bx(B,SOL,-7.0,-6.2,yc+.7,yc+1.4,1.0,1.35,PE,'xXyYZ',SOMBRE);FA._bo(B,R((0,yc+.62,0),(1,0,0),Z3),-7.2,-6.0,.25,.9,-.0,.02,PE,'Z',JAUNE)
        [bx(B,SOL,-5.6,2.6,yc+s-.06,yc+s+.06,.74,.94,PE,'xXyYzZ',VE_) for s in(-.55,.55)];[bx(B,SOL,x-.06,x+.06,yc+s-.05,yc+s+.05,F,.74,PE,'xXyY',VE_) for x in(-5.4,-1.5,2.4) for s in(-.55,.55)];B.pres and [B.tube([(x,yc-.52,.92),(x,yc+.52,.92)],.06,PE,8,ACI) for x in np.arange(-5.3,2.5,.65)]
        [bx(B,SOL,-4.8+k*.5,-.6+k*.6,yc-.42+k*.3,yc-.16+k*.3,.99,1.05,BR,'xXyYZ',0,False,'x') for k in range(3)]
        rondin(B,(-15.6,yc-.02,1.02),(-9.,yc-.02,1.02),.41,.3)
    B.bloc(SOL,-15.6,-9.,yc-.6,yc+.6,0,1.42);B.bloc(SOL,-7.3,-5.9,yc+.4,yc+1.5,0,1.35);B.bloc(SOL,-5.6,2.6,yc-.6,yc+.6,.0,1.05)
    B.pres and butte(B,1.5,1.1,.75,SCI,3,-8.4,-.9,F,True)
    # atelier du bas : etabli, trois lames au mur
    bx(B,SOL,16.6,17.5,.8,4.2,.86,.96,PLA,'xXyYzZ',0,False);bx(B,SOL,16.8,17.4,1.,4.,F,.86,PE,'xXyY',VE_);B.bloc(SOL,16.6,17.5,.8,4.2,0,.96)
    if B.pres:
        for i,y in enumerate((1.3,2.5,3.7)): ra=.42+.06*i;A=[2*math.pi*k/30 for k in range(30)];P=np.array([(17.70,y-math.cos(a)*ra*(1 if k%2 else .92),2.1+math.sin(a)*ra*(1 if k%2 else .92)) for k,a in enumerate(A)]);B.tri(PE,P,(-1,0,0),np.zeros((30,2)),ACI)
        [lampe_halle(B,x,y,4.9) for x,y in((-13.5,-1.),(-4.5,-1.),(11.2,0.))];[lampe(B,x,y,3.4,1.9,9.) for x,y in((9.,-5.),(9.,4.5))]
# ---------------------------------------------------------------- 2. la maison du patron (facade : y mini)
def maison(B):
    F0,F1,he,p=.45,3.55,6.15,.93;hf=he+4.5*p;zt=lambda y:he+p*(4.5-abs(y));c=cotes((-6.,6.,-4.5,4.5));B.dedans.append((-6,-4.5,6,4.5,F0,9.))
    dalle_poly(B,rect(-6,6,-4.5,4.5),F0,.8,(),m=PLA,mb=PIE);dalle_poly(B,rect(-5.78,5.78,-4.28,4.28),F1,.24,[(.4,3.95,2.74,4.28)],m=PLA,mb=BH)
    # rez-de-chaussee de pierre
    fe=lambda *X:[(x-.55,x+.55,1.35,2.8) for x in X];RT=dict(S=[(5.3,6.7,F0,2.8)]+fe(1.7,3.7,8.3,10.3),E=fe(2.4,5.4),N=[(8.3,9.7,F0,2.65)]+fe(6.7),W=fe(1.6,7.4))
    for i,(s,T) in enumerate(RT.items()):
        r,L=murb(B,*c[s],-.3,F1,PIB,T,PLAF);[fv(B,r,t,100+i*9+k,True,s in'SE' and B.pres) for k,t in enumerate(T) if t[2]>1];FA.soubassement(B,r,L,.0,.42,.10,PIE,[t[:2] for t in T if t[2]<1])
        if s in'SN': huis(B,r,*T[0]);B.loin or [FA._bo(B,r,*q,-.02,.08,PIE,'xXyYZ') for q in((T[0][0]-.3,T[0][0]-.09,F0,2.9),(T[0][1]+.09,T[0][1]+.3,F0,2.9),(T[0][0]-.36,T[0][1]+.36,2.9,3.14))]
        if s=='N': emmarch(B,r,8.1,9.9,F0,2)
        B.loin or FA._bo(B,r,-.08,L+.08,F1-.18,F1+.12,-.02,.10,POU,'xXyYZ')
    # etage de planches, pignons
    HT=lambda *X:[(x-.55,x+.55,F1+.8,F1+2.1) for x in X];r,L=murb(B,(-6.,-4.5),(-2.2,-4.5),F1,he-.05,BH,HT(1.8),BV);[fv(B,r,t,140,vol=B.pres) for t in HT(1.8)];r,L=murb(B,(2.2,-4.5),(6.,-4.5),F1,he-.05,BH,HT(2.),BV);[fv(B,r,t,141,vol=B.pres) for t in HT(2.)]
    r,L=FA.repere((-2.2,-4.5),(2.2,-4.5));T=[(1.5,2.9,F1,5.75),(1.75,2.65,6.55,7.5)];tympan(B,r,0,4.4,F1,lambda a:he-.12+1.15*(2.2-abs(a-2.2)),BH,0,T,(BV,0),'plat',.22);huis(B,r,*T[0],VE_,.22,False);fv(B,r,T[1],142);lampion(B,r,3.35,F1+1.9);B.loin or [FA._bo(B,r,a-.1,a+.1,F1+.1,he-.1,-.01,.07,POU,'xXZ') for a in(.02,4.38)]
    r,L=murb(B,*c['N'],F1,he-.05,BH,HT(2.,7.,10.),BV);[fv(B,r,t,150+k) for k,t in enumerate(HT(2.,7.,10.))]
    for s,X in(('E',(2.6,6.)),('W',(1.6,7.4))):
        r,L=FA.repere(*c[s]);T=HT(*X)+[(4.05,4.95,7.3,8.4)]*(s=='E');tympan(B,r,0,9,F1,lambda a:he-.12+p*(4.5-abs(a-4.5)),BH,0,T,(BV,0),'plat',.22);[fv(B,r,t,160+k,vol=B.pres and k<2) for k,t in enumerate(T)];B.loin or [FA._bo(B,r,a-.1,a+.1,F1+.1,he,-.01,.07,POU,'xXZ') for a in(.1,8.9)]
    # toits
    x0,x1,ye=-6.8,6.8,5.;[pn(B,a,b_,-ye,zt(ye),0,hf) for a,b_ in((x0,-2.2),(2.2,x1))];pn(B,x0,x1,ye,zt(ye),0,hf);zc=he+2.2*1.15;yv=-(4.5-(zc-he)/p);ze=he-.575;yb=-4.5-.575/p
    for s in(-1,1): nap(B,[(s*2.2,-4.5,he),(0,yv,zc),(0,0,hf),(s*2.2,0,hf)]);nap(B,[(s*2.7,-5.4,ze),(0,-5.4,zc),(0,yv,zc),(s*2.7,yb,ze)]);riv(B,(s*2.7,-5.4,ze),(0,-5.4,zc),.24);riv(B,(s*2.7,-5.4,ze),(s*2.7,yb,ze),.2);riv(B,(s*2.2,-ye,zt(ye)),(s*x1,-ye,zt(ye)),.2);[riv(B,(s*x1,e*ye,zt(ye)),(s*x1,0,hf),.24) for e in(-1,1)]
    ba(B,(x0+.1,0,hf-.26),(x1-.1,0,hf-.26),.2,.3);[ba(B,(s*2.2,-4.5,he-.27),(0,yv+.1,zc-.27),.26,.3) for s in(-1,1)];ba(B,(0,-5.3,zc-.26),(0,yv+.2,zc-.26),.18,.26)
    riv(B,(x0,ye,zt(ye)),(x1,ye,zt(ye)),.2);bx(B,SOL,x0,x1,-.15,.15,hf-.05,hf+.07,PE,'xXyYZ',VE_);bx(B,SOL,-.14,.14,-5.4,yv,zc-.05,zc+.07,PE,'xXyYZ',VE_)
    if B.pres: [ba(B,(x,s*4.45,he-.2),(x,s*4.95,zt(4.95)-.2),.09,.13,None,0,X3) for x in np.arange(-6.6,6.7,.8) for s in(-1,1) if s>0 or abs(x)>2.9]
    # la grande cheminee de pierre, dehors contre le pignon ouest, et son foyer dedans
    bx(B,SOL,-7.05,-6.,-1.,1.,-.6,5.0,PIB,'xXyYZ',0,True);bx(B,SOL,-6.9,-6.05,-.62,.62,5.0,11.6,PIB,'xXyYZ',0,True);B.loin or (bx(B,SOL,-7.12,-6.,-1.07,1.07,4.95,5.12,PIE,'xXyYzZ'),bx(B,SOL,-7.02,-5.93,-.74,.74,11.6,11.8,PIE,'xXyYzZ'));B.pres and [B.tour((-6.47,y,11.8),[(.15,0),(.13,.4),(.16,.44),(.11,.45)],PE,8,FA.T_BRUN) for y in(-.3,.3)]
    if not B.loin:
        [bx(B,SOL,-5.79,-5.2,y0,y1,F0,F0+1.2,PIB,'xXyY') for y0,y1 in((-1.05,-.6),(.6,1.05))];bx(B,SOL,-5.79,-5.1,-1.2,1.2,F0+1.2,F0+1.4,POU,'xXyYzZ',0,False,'y');bx(B,SOL,-5.79,-5.45,-.85,.85,F0+1.4,F1-.25,PIB,'xXyY');bx(B,SOL,-5.79,-5.72,-.6,.6,F0,F0+1.2,NOI,'X')
        if B.pres: [rondin(B,(-5.5,-.4+k*.05,F0+.12+.17*k),(-5.4,.4-k*.05,F0+.12+.17*k),.09) for k in range(2)];B.lampes.append((-5.,0.,F0+.6,(1.7,.95,.42),5.,False))
    B.bloc(SOL,-5.79,-5.2,-1.05,1.05,F0,F0+1.3)
    # galerie couverte, balcon au-dessus
    dalle_poly(B,rect(-6.3,6.3,-7.1,-4.5),F0,.8,(),m=DL,mb=PIE,sauf=(2,));dalle_poly(B,rect(-6.3,6.3,-7.1,-4.5),F1,.18,(),m=PLA,mb=BH,sauf=(2,));rg=R((0,-7.1,0),X3,Z3);emmarch(B,rg,-1.5,1.5,F0,2);PX=(-6.12,-2.1,2.1,6.12)
    for x in PX: pot(B,x,-6.92,F0,F1-.3,.22);[ba(B,(x+s*.08,-6.92,2.4),(x+s*.85,-6.92,3.2),.12,.13,None,0,Y3) for s in(-1,1) if abs(x+s*.85)<6.4]
    ba(B,(-6.3,-6.92,F1-.32),(6.3,-6.92,F1-.32),.2,.26);[ba(B,(x,-6.92,F1-.28),(x,-4.5,F1-.28),.14,.2) for x in PX];B.loin or FA._bo(B,rg,-6.3,6.3,F1-.2,F1+.02,-.02,.03,PE,'xXyYZ',VE_)
    [garde_b(B,q,.95) for q in([(-2.1,-6.95,F0),(-6.15,-6.95,F0),(-6.15,-4.5,F0)],[(2.1,-6.95,F0),(6.15,-6.95,F0),(6.15,-4.5,F0)])];garde_b(B,[(-6.18,-4.5,F1),(-6.18,-6.98,F1),(6.18,-6.98,F1),(6.18,-4.5,F1)],1.0,True)
    if B.pres: [(bx(B,SOL,x-.6,x+.6,-7.3,-7.04,F1+.62,F1+.86,POU,'xXyYzZ'),touffe(B,x,-7.17,F1+.80,.52,.14,.30,7+i)) for i,x in enumerate((-4.1,0.,4.1))]
    # dedans : cloisons, escalier
    cl2(B,(1.15,-4.28),(1.15,2.45),F0,F1-.24,BH,BH,(3.4,),.14,1.4,2.25,FA.T_BRUN);cl2(B,(-2.3,-4.28),(-2.3,4.28),F1,he-.1,BV,BV,(4.0,),.12,1.4,2.1,FA.T_BRUN);cl2(B,(2.4,-4.28),(2.4,2.6),F1,he-.1,BV,BV,(3.0,),.12,1.4,2.1,FA.T_BRUN)
    escal(B,(4.5,3.55,F0),(-1,0),4.1,F1-F0,1.4,(1,0));garde_b(B,[(.55,2.68,F1),(4.02,2.68,F1),(4.02,4.2,F1)]);[ba(B,(x,-4.28,F1-.32),(x,4.28 if x<.4 else 2.7,F1-.32),.18,.2) for x in(-4.,-1.9,2.2,4.3)];[ferme_b(B,x,4.3,he-.05,.2,hf-.45,.15,avant=abs(x)>2.3) for x in(-3.6,3.6)]
    bas_mur(B,(-5.78,5.78,-4.28,4.28),F0,[(-.8,.8,-5,-4),(-3.7,-2.3,4,5),(-6,-5.5,-1.3,1.3)],0,.85,CREM,BV)
    if B.pres: [lampe(B,x,y,F1-.34,1.9,8.) for x,y in((-3.,-1.),(3.2,-1.6))];[lampe_halle(B,x,y,5.75) for x,y in((-4.1,.2),(0.,.4),(4.1,-1.4))]
# ---------------------------------------------------------------- 3. le hangar de sechage a claire-voie (porte du milieu : y mini, vers la cour)
def sechoir(B):
    X,Y,F,he,p=12.,5.,.30,4.6,.74;hf=he+Y*p;zt=lambda y:he+p*(Y-abs(y));dalle_poly(B,rect(-X,X,-Y,Y),F,.7,(),m=PLA,mb=PIB);B.dedans.append((-12,-5,12,5,0,7.5));XP=[-12+3*k for k in range(9)]
    for s in(-1,1):
        r=R((0,s*Y,0),(-s,0,0),Z3) if s>0 else R((0,-Y,0),X3,Z3)
        if B.loin: FA._bo(B,r,-X,X,F,he,-.04,0,BRC,'Z');FA._bo(B,r,-1.3,1.3,F,3.1,0,.02,PE,'Z',SOMBRE);continue
        for k in range(17):
            z=F+.12+k*.25
            for a,b_ in((-X,-1.3),(1.3,X)) if z<3.05 else ((-X,X),): FA._bo(B,r,a,b_,z,z+.17,-.045,0.,BRC,'yYzZ' if B.pres else 'zZ');B.bloc(r,a,b_,z,z+.17,-.045,0.,'yYzZ')
        [ba(B,(x,s*(Y-.14),F),(x,s*(Y-.14),he),.2,.2,None,0,X3) for x in XP if abs(x)>.1];[ba(B,(x,s*(Y-.14),F),(x,s*(Y-.14),3.2),.2,.2,None,0,X3) for x in(-1.4,1.4)];ba(B,(-1.6,s*(Y-.05),3.2),(1.6,s*(Y-.05),3.2),.26,.24);ba(B,(-X,s*(Y-.1),he-.05),(X,s*(Y-.1),he-.05),.24,.26);[B.bloc(SOL,x-.1,x+.1,*sorted((s*(Y-.24),s*(Y-.04))),F,he,'xXyY') for x in XP if abs(x)>.1]
    for s in(-1,1):
        r=R((s*X,0,0),(0,s,0),Z3);w=lambda z:Y if z<he else max(0.,(hf-.15-z)/p)
        if B.loin: B.face(r,[(-Y,F,0),(Y,F,0),(Y,he,0),(0,hf-.1,0),(-Y,he,0)],BR);FA._bo(B,r,-1.7,1.7,F,3.6,0,.02,PE,'Z',SOMBRE);continue
        for k in range(32):
            z=F+.12+k*.25;v=w(z+.17)
            if v<.2: break
            for a,b_ in((-v,-1.7),(1.7,v)) if z<3.55 else ((-v,v),): FA._bo(B,r,a,b_,z,z+.17,-.045,0.,BRC,'xXyYzZ' if B.pres else 'zZ');B.bloc(r,a,b_,z,z+.17,-.045,0.,'yYzZ')
        [ba(B,(s*(X-.14),y,F),(s*(X-.14),y,zt(y)-.2 if abs(y)>1.8 else 3.7),.2,.2,None,0,X3) for y in(-4.86,-3.2,-1.8,1.8,3.2,4.86)];ba(B,(s*(X-.05),-2.,3.72),(s*(X-.05),2.,3.72),.26,.26);ba(B,(s*(X-.1),0,3.8),(s*(X-.1),0,hf-.3),.18,.18,None,0,X3)
        emmarch(B,r,-1.9,1.9,F,1);s<0 and 0
    [emmarch(B,q,-1.5,1.5,F,1) for q in(R((0,-Y,0),X3,Z3),R((0,Y,0),(-1,0,0),Z3))]
    xe,yo=X+.9,Y+.95;[pan(B,(-xe*-s if 0 else s*xe*-1,s*-yo*-1 if 0 else -s*yo*-1*-1,zt(yo)),(s*xe,-s*yo,zt(yo)),(-s*xe,0,hf),VE_,BH,VE_) for s in(1,-1)];ba(B,(-xe+.1,0,hf-.25),(xe-.1,0,hf-.25),.24,.34);bx(B,SOL,-xe,xe,-.2,.2,hf-.04,hf+.08,PE,'xXyYZ',VE_)
    [ferme_b(B,x,4.85,he-.02,.25,hf-.35,.17) for x in XP[1:-1]]
    for x in(-7.5,0.,7.5):        # trois petites tours d'aeration
        a=.85;zb,zh=hf-.75,hf+.75
        if B.loin: bx(B,SOL,x-a,x+a,-a,a,zb,zh,BRC,'xXyY')
        else: [bx(B,SOL,x-a,x+a,-a,a,zb+k*.25,zb+k*.25+.17,BRC,'xXyYZz') for k in range(6)];[ba(B,(x+i*(a-.05),j*(a-.05),zb-.2),(x+i*(a-.05),j*(a-.05),zh),.14,.14,None,0,X3) for i in(-1,1) for j in(-1,1)]
        hip(B,(x-a,x+a,-a,a),zh,.85,.35,VE_)
    r=R((0,-Y,0),X3,Z3);ens(B,r,'sech',0,3.50,3.1,.80);B.pres and [B.tube([r.p(x,3.8,.84),r.p(x,4.,.84)],.02,PE,5,SOMBRE) for x in(-1.3,1.3)];[lampion(B,r,x,2.4) for x in(-1.95,)];B.pres and [(lampe_halle(B,x,0,3.7),B.lampes.append((*B.lampes.pop()[:3],(.75,.65,.48),9.,True))) for x in(-6.5,6.5)]
# ---------------------------------------------------------------- 4. le bureau de l'entree (facade : y mini, vers le chemin)
def bureau(B):
    F,he=.30,3.15;c=cotes((-3.5,3.5,-2.75,2.75));dalle_poly(B,rect(-3.5,3.5,-4.4,2.75),F,.7,(),m=PLA,mb=PIB);B.dedans.append((-3.5,-2.75,3.5,2.75,F,3.));dalle_poly(B,rect(-3.3,3.3,-2.55,2.55),he,.08,(),m=BV,mb=BH,bute=False)
    for i,(s,T) in enumerate(dict(S=[(.55,1.95,F,2.55),(3.2,5.8,1.3,2.5)],E=[(2.1,3.4,1.3,2.5)],N=[(4.4,5.7,1.3,2.5),(1.1,2.4,1.3,2.5)],W=[(2.1,3.4,1.3,2.5)]).items()):
        r,L=murb(B,*c[s],-.2,he,BH,T,PLAF);FA.soubassement(B,r,L,.0,1.05,.11,PIB,[t[:2] for t in T if t[2]<1]);[fv(B,r,t,200+i*5+k,vol=B.pres and s!='S') for k,t in enumerate(T) if t[2]>1];B.loin or [FA._bo(B,r,a-.1,a+.1,1.05,he,-.01,.06,POU,'xXZ') for a in(.1,L-.1)]
        if s=='S': huis(B,r,*T[0]);B.loin or FA._bo(B,r,3.05,5.95,1.12,1.22,-.05,.42,POU,'xXyYzZ')
    # toit a quatre pans, plus grand que la maison : il couvre le perron
    x0,x1,y0,y1=-4.2,4.2,-5.1,3.45;z=2.72;h=3.3;ym=(y0+y1)/2;C=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)];K=[(0,ym-.2,z+h),(0,ym+.2,z+h)]
    for q in([C[0],C[1],K[0]],[C[1],C[2],K[1],K[0]],[C[2],C[3],K[1]],[C[3],C[0],K[0],K[1]]): nap(B,q)
    [ba(B,u3(C[i])+(0,0,-.2),u3(K[0 if i<2 else 1])-(0,0,.26),.2,.24) for i in range(4)];[riv(B,C[i],C[(i+1)%4],.24) for i in range(4)];B.loin or [B.barre(u3(C[i])+(0,0,.02),u3(K[0 if i<2 else 1])+(0,0,.02),Z3,.16,.07,PE,VE_,False) for i in range(4)];pyramide(B,0,ym,.34,z+h-.18,.7,VE_)
    for x in(-3.3,3.3): pot(B,x,-4.22,F,2.95,.2);[ba(B,(x-math.copysign(.08,x),-4.22,2.),(x-math.copysign(.75,x),-4.22,2.62),.11,.12,None,0,Y3)]
    ba(B,(-3.6,-4.22,2.72),(3.6,-4.22,2.72),.18,.22);r=R((0,-4.4,0),X3,Z3);emmarch(B,r,-3.4,3.4,F,1);garde_b(B,[(.4,-4.25,F),(3.25,-4.25,F),(3.25,-2.75,F)],.95)
    # la grande enseigne sur le toit
    rs=R((0,-4.75,0),X3,Z3);ens(B,rs,'nom',0,3.62,4.9,0,True);[ba(B,(x,-4.79,2.85),(x,-4.79,4.15),.13,.13,None,0,X3) for x in(-2.1,2.1)];B.pres and [ba(B,(x,-4.75,3.9),(x,-3.7,3.9),.07,.07) for x in(-2.1,2.1)]
    r=FA.repere(*c['S'])[0];ens(B,r,'bur',1.3,2.80,1.5,.04) if 0 else None;lampion(B,r,2.45,2.05);B.pres and [lampe(B,x,0,he-.1,1.9,7.) for x in(-1.5,1.7)]
# ---------------------------------------------------------------- 5. le sol : la cour et le chemin en terre battue claire, dalles autour des batiments
import sol_brun as SB
FRG='ind_grille_bd_frange';MATL[FRG]=dict(couleur='bd_frange_col.webp',rugosite=.95,metal=0.,verre=False);COTE[FRG]=1.      # terre brune et bord effiloche (sol_brun.py)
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
    ch=sh.box(-16,22,0,40);s0=ru.difference(Z_['mur'].buffer(-.06));pose_(s0.difference(ch),COU,0.);pose_(s0.intersection(ch),COU,0.,pas=1.9 if B.pres else 4.);SB.frange(B,sh,ru,lambda u,v:float(PL.pente(u,v)),FRG,'',Z_['mur'],None,sh.LineString([(-30,PL.Y_CH),(10,PL.Y_CH)]));bord(ru.segmentize(2.),0.,COU)
    for x,s in((-12.7,-1),(-3.3,1)):
        bx(B,SOL,x-.42,x+.42,28.1,28.94,-1.2,1.75,PIB,'xXyY',0,True);bx(B,SOL,x-.52,x+.52,28.,29.04,1.75,1.93,PIE,'xXyYzZ')
        xa,xb=sorted((x+s*.42,x+s*3.2));bx(B,SOL,xa,xb,28.3,28.74,-1.2,.72,PIB,'xXyY',0,True);bx(B,SOL,xa,xb,28.22,28.82,.72,.84,PIE,'xXyYzZ')
    if B.loin: return
    def voie(P):
        l=sh.LineString(P);l=sh.LineString([l.interpolate(q,True) for q in np.linspace(0,1,40)]);l=sh.LineString([np.mean([l.coords[max(0,min(39,i+j))] for j in range(-3,4)],0) for i in range(40)]);return sh.union_all([l.parallel_offset(.92,k).buffer(.17,cap_style='flat') for k in('left','right')])
    tr=sh.union_all([voie([(-8,31.5),(-8,12),(-11,1),(-15,-12),(-21,-21.5)]),voie([(-9,16),(-13,3),(-30,-1.5),(-52,-1.8)])]).intersection(ru).intersection(sh.box(-90,-60,40,30.3)).difference(da)
    pose_(tr.difference(ch),TRA,.012,0,False,20.);pose_(tr.intersection(ch),TRA,.014,0,False,1.9 if B.pres else 4.)
def herbe(B): quad(B,[(-220,-200,-.03),(220,-200,-.03),(220,200,-.03),(-220,200,-.03)],Z3,'ind_herbe2')
# ---------------------------------------------------------------- 6. le petit kit : troncs, planches
def troncs(B):
    """logs in a neat heap, 5-4-3-2, held by four stakes; along x"""
    q=random.Random(5);ra=.29;L=3.5
    if B.loin: Q=[(-1.5,0),(1.5,0),(.6,2.05),(-.6,2.05)];r=R((-L,0,0),(0,-1,0),Z3);[B.face(R((s*L,0,0),(0,s,0),Z3),Q,BOU) for s in(-1,1)];[B.face(SOL,[(-L,s*1.5,0),(L,s*1.5,0),(L,s*.6,2.05),(-L,s*.6,2.05)][::1 if s<0 else -1],ECO) for s in(-1,1)];B.face(SOL,[(-L,-.6,2.05),(L,-.6,2.05),(L,.6,2.05),(-L,.6,2.05)],ECO)
    else:
        [bx(B,SOL,x-.12,x+.12,-1.75,1.75,0,.14,POU,'xXyYZ',0,False,'y') for x in(-2.2,2.2)]
        for k in range(4):
            for i in range(5-k): d=q.uniform(-.14,.14);y=(i-(4-k)/2)*2*ra*1.02;z=.14+ra+k*ra*1.74;rondin(B,(-L+d,y,z),(L+d+q.uniform(-.1,.1),y+q.uniform(-.02,.02),z),ra*q.uniform(.90,1.0),q.uniform(0,6))
        [B.barre((x,s*1.62,-.2),(x,s*1.62,1.35),X3,.12,.12,POU,0,True) for x in(-2.2,2.2) for s in(-1,1)]
    H=2.02;P=lambda x:[(x,-1.6,0),(x,1.6,0),(x,1.6,.75),(x,.68,H),(x,-.68,H),(x,-1.6,.75)];a,b_=P(-L),P(L);B.bute(b_);B.bute(a[::-1]);[B.bute([a[i],b_[i],b_[(i+1)%6],a[(i+1)%6]][::-1]) for i in range(6)]
def pile_pl(B,x0,x1,y0,y1,z0,n,e=.075):
    """sawn boards in layers, a thin stick between two layers"""
    if B.loin: bx(B,SOL,x0,x1,y0,y1,z0,z0+n*(e+.035)+.12,BRC,'xXyYZ');return z0+n*(e+.035)+.12
    q=random.Random(int(n*7+x0*10));[bx(B,SOL,x-.06,x+.06,y0,y1,z0,z0+.12,POU,'xXyY') for x in(x0+.35,(x0+x1)/2,x1-.35)];z=z0+.12;nb=6 if B.pres else 1;w=(y1-y0)/nb
    for k in range(n):
        for i in range(nb): d=q.uniform(-.035,.035);bx(B,SOL,x0+d,x1+d,y0+i*w+.006,y0+(i+1)*w-.006,z,z+e,BRC,'xXyY'+('Z' if k==n-1 or nb==1 else ''),0,False,'x')
        z+=e
        if k<n-1: B.pres and [bx(B,SOL,x-.03,x+.03,y0+.02,y1-.02,z,z+.035,POU,'xXyY') for x in(x0+.35,(x0+x1)/2,x1-.35)];z+=.035
    return z
def planches1(B): z=pile_pl(B,-2.,2.,-.62,.62,0,12);B.bloc(SOL,-2.,2.,-.62,.62,0,z)
def planches2(B): z=pile_pl(B,-2.,2.,-.62,.62,0,9);B.bloc(SOL,-2.,2.,-.62,.62,0,z)
def billots(B):
    for i,(x,y,ra,h) in enumerate(((0,0,.38,.5),(.95,.1,.34,.42),(.4,.85,.36,.46))): rondin(B,(x,y,0),(x,y+.001,h),ra,i);B.bloc(SOL,x-ra*.8,x+ra*.8,y-ra*.8,y+ra*.8,0,h)
KIT=dict(bd_troncs=troncs,bd_planches=planches1,bd_planches_b=planches2,bd_billots=billots)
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
TOUS=dict(halle=halle,maison=maison,sechoir=sechoir,bureau=bureau,sol=sol)
if __name__=='__main__':
    import traceback,json;MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL}
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('bd_kit' if n=='kit' else 'entrepot_bd_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_bd_'+n,rentre(avec(n,TOUS.get(n,herbe))),8)
            [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{c:sum(p['i'] for p in a['parts'][c])//3 for a in list(P_.assets.values())[:1] for c in a['parts']},'col',[a['col']['n'] for a in P_.assets.values()][:4],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-1100:],flush=True)
