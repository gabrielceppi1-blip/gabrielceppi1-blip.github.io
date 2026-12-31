"""bat29.py (29 dec.) : tout COUP-FRANC refait. 2 tribunes, 2 virages, club-house, gymnase, maison d'angle, pelouse, petit kit.
bash py.sh bat29.py [vite] [noms | kit | sol] -> pret/entrepot_cf_<nom> ; « kit » = cf_kit ; « sol » = essai/vuesol (rues, place et herbe, pour la visionneuse seulement)"""
import sys
_a=sys.argv[:];sys.argv=sys.argv[:1]
from trib_cf import *
import lib_cf as LC,kit_cf as KC_,kit31 as _k31,kit_bf as _kb,base as _ba,plan_cf as PC,re
from kit_bf import pose
from bat_cf import panier,tondeuse
E_='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,E_+'vertige/pylib');sys.path.insert(0,E_+'batir/donnees');import facade as FA
PIE,BRI,ARD=FA.PIERRE,FA.ROUGE_B,FA.ARD;_bo,_tri=FA._bo,FA._tri;ENT,OCB,PLF,BLU='ind_im_enduit','ind_im_ocre','ind_im_plafond','ind_im_bleu';TOLE='ind_tole';W2='ind_planches';repere=FA.repere
MATV.update(FA.MATN);GZ2=LC._c('gazon2','cf_gazon2_col.webp',2.2,relief='cf_gazon_nor.webp',rugosite_metal='cf_lisse_arm.webp');BOB=LC._c('boisbleu','cf_boisbleu_col.webp',2.,relief='cf_bois_nor.webp',rugosite_metal='cf_lisse_arm.webp');BOC=LC._c('boiscreme','cf_boiscreme_col.webp',2.,relief='cf_bois_nor.webp',rugosite_metal='cf_lisse_arm.webp')
ENS,SF='ind_signes_cf2','ind_cf_horloge';MATV[ENS]=dict(couleur='cf_enseigne_col.webp',rugosite=.8,metal=0.,verre=False);MATV[SF]=dict(couleur='cf_horloge_col.webp',rugosite=.7,metal=0.,verre=False);COTE.update({ENS:1.,SF:1.});COTE.setdefault(ARD,1.);_ba.SANS=tuple(_ba.SANS)+(ENS,SF)
_co=_ba.couleurs;PROPRE={PIE:(.45,.3),BRI:(.6,.45),ENT:(.6,.3),OCB:(.6,.3),BLU:(.6,.3),BOB:(.6,.4),BOC:(.6,.4)}
def _coul(B,*a,**k):
    K,C=_co(B,*a,**k)
    for q,v in C.items():
        f=PROPRE.get(q[1])
        if f: A=v[0] if isinstance(v,(tuple,list)) else v;A[...,0]=A[...,0]*f[0];A[...,1]=A[...,1]*f[1];A[...,2]=A[...,2]*.85
    return K,C
_ba.couleurs=_coul
CRE,VB,BC,NO,WB,RB=FA.T_CREME,FA.T_BLEU,FA.T_BLEUCL,FA.T_NOIR,FA.T_BLANC,FA.T_ROUGE;CB=CRE;PIB=PIE;PEI=PE;JAU=PE;EPN=.26
# shapes already drawn for the harbour (clock, round window, arches, two-slope roof, cut gable, lattice), taken from their file as they are
_t=open(E_+'port29/donnees/neuf_pr.py',encoding='utf8').read()+'\n'+open(E_+'port29/donnees/lib_pr.py',encoding='utf8').read()
for _n in('horloge','oculus','arcade','pan2','pignon_d','treil'): exec('def '+_n+re.split(r'\n(?=\S)',_t.split('\ndef '+_n,1)[1],maxsplit=1)[0])
S_BR=dict(FA.STYLES['rouge'],bois=CRE,linteau='cle',carreaux=2,corniche=PIE,bandeau=(),chaine=True);S_PI=dict(FA.STYLES['pierre'],bois=VB,linteau='plat',carreaux=2,corniche=PIE,bandeau=(),chaine=False);S_BO=dict(FA.STYLES['blanc'],mur=BOB,pierre=BOC,bois=CRE,linteau='plat',carreaux=2,corniche=CRE,bandeau=(),chaine=False);S_BB=dict(S_BR,bois=VB,linteau='arc')
def ens(B,r,x,y,w,k,z=.12,bo=PIE):
    """k 0: the great name (8 to 1); 1 to 12: small plates"""
    u0,u1,v0,v1=(0,1,0,1/6) if k==0 else ((k-1)%2*.5,(k-1)%2*.5+.5,(256+(k-1)//2*128)/1536,(384+(k-1)//2*128)/1536);h=w/8;_bo(B,r,x-w/2-.07,x+w/2+.07,y-h/2-.07,y+h/2+.07,0,z-.015,bo,'xXyYZ')
    B.face(r,[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],ENS,0,uv=np.array([(u0+.002,v1-.002),(u1-.002,v1-.002),(u1-.002,v0+.002),(u0+.002,v0+.002)]))
def pubb(B,r,x,y,w,h,k,z): u,v=.5+k%2*.25,(1024+k//2*128)/1536;B.face(r,[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],ENS,0,uv=np.array([(u+.002,v+.0813),(u+.248,v+.0813),(u+.248,v+.002),(u+.002,v+.002)]))
def lampe(B,x,y,z,f=1.,port=9.):
    if not B.loin: B.tube([(x,y,z),(x,y,z-.55)],.012,PE,4,NO);B.pres and B.tour((x,y,z-.9),[(.34,0),(.32,.05),(.12,.24),(.05,.38),(0,.38)],PE,12,VB);B.tour((x,y,z-.95),[(0,0),(.13,.02),(.11,.1)],'ind_lampe',8)
    B.lampes.append((x,y,z-1.2,(2.3*f,1.95*f,1.45*f),port,False))
def seuil(B,r,x0,x1,z=.3):
    _bo(B,r,x0-.05,x1+.05,-.6,z-.01,-.02,.12,PIE,'xXYZ')      # a flush sill: the ground of the place comes up to the wall (rule 11)
def cadre(B,r,o,h=.26,m=PIE):
    if B.loin: return
    [_bo(B,r,a,b_,o[2]-.05,o[3],-.02,.09,m) for a,b_ in((o[0]-h,o[0]),(o[1],o[1]+h))];_bo(B,r,o[0]-h-.06,o[1]+h+.06,o[3],o[3]+.3,-.02,.12,m)
def lambris(B,p,q,T=(),z=0.,h=1.15,t=VB):
    """painted boards at the foot of an inner wall, on the right side going from p to q"""
    if B.loin: return
    r,L=repere(p,q);E=[0.,*[v for t_ in sorted(T) for v in t_[:2]],L]
    for a,b_ in zip(E[::2],E[1::2]):
        if b_-a>.1: _bo(B,r,a,b_,z,z+h,0,.03,BOB if t==VB else BOC,'xXYZ');_bo(B,r,a,b_,z+h,z+h+.07,0,.06,PE,'xXyYZ',CRE);_bo(B,r,a,b_,z,z+.12,.03,.05,PE,'xXYZ',CRE)
def chem(B,x,y,z0,z1,w=.5,d=.36):
    B.boite(SOL,x-w,x+w,y-d,y+d,z0,z1,BRI,'xXyY');B.boite(SOL,x-w-.08,x+w+.08,y-d-.08,y+d+.08,z1,z1+.16,PIE,'xXyYzZ');B.bloc(SOL,x-w,x+w,y-d,y+d,z0,z1);B.pres and [B.tour((x+u,y,z1+.16),[(.12,0),(.10,.45),(.12,.5),(0,.5)],BRI,8) for u in(-.24,.24)]
def fonte(B,x,y,z0,z1,axe=(1,0),br=1.35,ra=.10):
    """a cast iron column with its base, its rings and two curved brackets under the beam"""
    B.tour((x,y,z0),[(ra*2.1,0),(ra*2.1,.18),(ra*1.5,.24),(ra*1.4,.8),(ra*1.7,.86),(ra,.95),(ra*.85,z1-z0-1.55),(ra*1.7,z1-z0-1.5),(ra*1.7,z1-z0-1.4),(ra*.9,z1-z0-1.3),(ra*.9,z1-z0)] if not B.loin else [(ra*1.4,0),(ra,z1-z0)],PE,10 if B.pres else 5,VB);B.bloc(SOL,x-.13,x+.13,y-.13,y+.13,z0,z1,'xXyY')
    if B.loin or not br: return
    for s in(-1,1):
        P=[(x+axe[0]*s*(.05+br*(1-math.cos(w))),y+axe[1]*s*(.05+br*(1-math.cos(w))),z1-br+br*math.sin(w)) for w in np.linspace(0,math.pi/2,6 if B.pres else 3)];B.tube(P,.045,PE,5,VB)
        if B.pres: c=(x+axe[0]*s*br*.32,y+axe[1]*s*br*.32,z1-br*.30);B.tube([(c[0]+axe[0]*.24*math.cos(w),c[1]+axe[1]*.24*math.cos(w),c[2]+.24*math.sin(w)) for w in np.linspace(0,6.283,11)],.028,PE,4,VB)
def lambrequin(B,r,x0,x1,y,h=.42,t=CRE,m=PE):
    """the row of pointed boards under an eave"""
    B.loin or _bo(B,r,x0,x1,y-.16,y+.04,-.03,.03,PE,'xXyYzZ',VB)
    if B.pres:
        n=round((x1-x0)/.42);w=(x1-x0)/n
        for i in range(n): a=x0+i*w;[B.face(r,q,m,t) for q in([(a+.02,y-.16,.02),(a+.02,y-h+.1,.02),(a+w/2,y-h-.06,.02),(a+w-.02,y-h+.1,.02),(a+w-.02,y-.16,.02)],[(a+.02,y-.16,-.02),(a+w-.02,y-.16,-.02),(a+w-.02,y-h+.1,-.02),(a+w/2,y-h-.06,-.02),(a+.02,y-h+.1,-.02)])]
def tri_pignon(B,x,y0,y1,z,h,m,s,ep=.14,ouvert=False):
    """the triangle that closes a two-slope roof at x, seen from both sides"""
    c=(y0+y1)/2;r=R((x,c,0),(0,s,0),(0,0,1));a=(y1-y0)/2
    for zz,rv in((0,0),(-ep,1)): B.face(r,[(-a,z,zz),(a,z,zz),(0,z+h,zz)][::-1 if rv else 1],m)
    B.bute([r.p(-a,z,0),r.p(a,z,0),r.p(0,z+h,0)]);B.loin or _bo(B,r,-a,a,z-.14,z+.12,-ep-.05,.07,PE,'xXyYzZ',CRE);return r
def murp(B,p,q,z0,z1,m,mi=ENT,T=(),ep=.24): r=mur6(B,p,q,z0,z1,ep,m,mi,trous=sorted(T));return r
# ---------- 1. la grande tribune ----------
def honneur(B):
    L,X=60.,30.;yf=-8.;h0=1.2;cuts=[(-20.3,-17.9),(-2.,2.),(17.9,20.3)];AL=[-25.5,-12.5,-6.,6.,12.5,25.5];z1,z2=4.98,9.3;c5=[(-20.3,-17.9),(-2.,2.),(17.9,20.3)]
    C=texte(112,9,'COUP-FRANC',JPALE,BC);dalle_poly(B,rect(-X,X,-8.,8.),0.,1.0,(),DL,BB,3.);dalle_poly(B,rect(-7.5,7.5,8.,9.4),0.,1.0,(),DL,BB,3.);yb,zb,ic,yk=gradin(B,L,yf+1.3,h0,9,.42,.82,cuts,AL,C,mat=PIE);flancs(B,L,yf+1.3,h0,yb,zb,BRI,CRE);devant(B,L,yf,h0,cuts,[-12.5,12.5])
    esc=[(19.4,24.3,6.15,7.72),(-24.3,-19.4,6.15,7.72)];dalle_poly(B,rect(-X+.1,0.,yb,7.9),z1,.3,[esc[1]],W2,PLF,3.);dalle_poly(B,rect(0.,X-.1,yb,7.9),z1,.3,[esc[0]],W2,PLF,3.);dalle_poly(B,rect(-7.4,7.4,7.9,9.3),z1,.3,(),W2,PLF,3.)
    # street front: a stone arcade, brick above, a middle part that comes forward
    g=dict(mi=ENT,ferme={0},clims=0,cor=False);dor=(9.3,11.7,0.,2.9)
    for s,(p,q) in((1,((X,8.),(7.5,8.))),(-1,((-7.5,8.),(-X,8.)))):
        l=22.5;b_=l/7;o=(b_*3+.4,b_*4-.4,0.,2.75);r,H=FA.facade(B,p,q,[0,z1],S_PI,['fff.fff'],troue=[o],larg=1.5,haut=1.9,soub=0,g=3+s,**{**g,'mi':OCB});cadre(B,r,o,.2);FA.soubassement(B,r,l,-.2,.75,.08,PIE,[o[:2]])
        for h in H: a=(h[0]+h[1])/2;arcade(B,r,(a-1.,a+1.,0,2.85),4.3,VB)
        FA.facade(B,p,q,[z1,z2],S_BR,['fffffff'],bas=0,soub=0,haut=2.05,g=7+s,coins=(1,0) if s>0 else (0,1),tuyaux=(.35,) if s>0 else (l-.35,),**{**g,'cor':True})
        B.loin or [_bo(B,r,-.05,l+.05,z1-.32,z1+.06,-.02,.14,PIE,'xXyYZ')];B.pres and [FA.lanterne_mur(B,r,x,2.35) for x in(o[0]-.45,o[1]+.45)];B.pres and(FA.coffret(B,r,b_*6-.2 if s>0 else b_*1.05,1.25),FA.grille(B,r,b_*2,.62),FA.grille(B,r,b_*5,.62))
        ens(B,r,l/2,4.62,2.6,4,.05)
    p,q=(7.5,9.4),(-7.5,9.4);A=[(1.35,4.15,0.,3.1),(6.,9.,0.,3.1),(10.85,13.65,0.,3.1)];r,_=FA.facade(B,p,q,[0,z1],S_PI,['...'],troue=A,soub=0,g=12,**{**g,'mi':OCB})
    for a in A: cadre_a(B,r,a);arcade(B,r,a,4.5,VB)
    FA.facade(B,p,q,[z1,z2],S_BR,['fffff'],bas=0,soub=0,haut=2.0,appui=.55,larg=1.3,g=13,**g);B.loin or _bo(B,r,-.08,15.08,z1-.32,z1+.06,-.02,.16,PIE,'xXyYZ');ens(B,r,7.5,8.55,10.4,0,.14);B.pres and [FA.lanterne_mur(B,r,x,2.9) for x in(.55,5.08,9.92,14.45)]
    for s in(1,-1):
        a=((7.5,8.),(7.5,9.4)) if s>0 else ((-7.5,9.4),(-7.5,8.));rr,l=repere(*a);B.nappe(rr,0,l,-.6,z1,PIE,0);B.nappe(rr,0,l,z1,z2,BRI,0);B.bloc(rr,0,l,-.6,z2,-.24,0);B.nappe(rr,0,l,0,z2,ENT,0,dz=-.24,envers=True)
        a=((X,yb),(X,8.)) if s>0 else ((-X,8.),(-X,yb));l=8.-yb;d=(l-2.95,l-1.45) if s>0 else (1.45,2.95);rr,_=FA.facade(B,*a,[0,z1],S_PI,['f.'] if s>0 else ['.f'],troue=[(*d,0,2.5)],soub=0,g=15+s,**{**g,'mi':OCB});cadre(B,rr,(*d,0,2.5));FA.facade(B,*a,[z1,z2],S_BR,['ff'],bas=0,soub=0,haut=2.05,g=18+s,coins=(0,1) if s>0 else (1,0),**{**g,'cor':True});B.loin or _bo(B,rr,-.02,l+.05,z1-.32,z1+.06,-.02,.14,PIE,'xXyYZ');B.pres and FA.lanterne_mur(B,rr,d[0]-.5,2.5)
    pignon_d(B,r,0,15.,z2+.05,4.9,S_BR,.4,'horloge')
    # the roof: faded blue tin, a cross roof in the middle with its own gable and clock on the pitch side
    pan2(B,-X-.6,X+.6,-8.,8.,9.42,3.1,TOLE,BC,.55,(1,1),dessous=W2 if not B.loin else None);pose(B,lambda K:pan2(K,-9.,9.1,-6.4,6.4,10.2,3.5,TOLE,BC,.35,(1,0),dessous=None,goutt=False),0,0,0,90)
    [tri_pignon(B,s*X,-8.,8.,9.3,3.0,BOC,s) and None for s in(-1,1)];[oculus(B,R((s*(X+.02),0,0),(0,s,0),(0,0,1)),0,10.6,.95,s+3,VB) for s in(-1,1)]
    k=R((0,-8.95,0),(1,0,0),(0,0,1));[B.face(k,[(-6.7,9.7,z),(6.7,9.7,z),(6.7,10.05,z),(0,13.65,z),(-6.7,10.05,z)][::o],BOC) for z,o in((0,1),(-.14,-1))];B.bute([k.p(-6.7,9.7,0),k.p(6.7,9.7,0),k.p(0,13.65,0)]);horloge(B,k,0,11.9,1.5,.02);ens(B,k,0,10.35,6.2,7,.07,PE);B.loin or [B.barre(V3(s*6.8,-8.97,10.),V3(0,-8.97,13.72),(0,1,0),.2,.22,PE,CRE,False) for s in(-1,1)]
    e=R((0,-8.5,0),(1,0,0),(0,0,1));lambrequin(B,e,-X-.5,X+.5,9.18)
    XS=(-29.6,-22.6,-15.2,-8.6,8.6,15.2,22.6,29.6);B.loin or [B.barre(V3(-X,y,z),V3(X,y,z),(0,0,1),.16,.26,PE,VB,False) for y,z in((-7.1,9.32),(yb+.45,12.0-.25))]
    for x in XS+(-2.6,2.6):
        if abs(x)>3: fonte(B,x,-7.1,h0,9.2)
        fonte(B,x,yb+.45,z1,11.75,br=0,ra=.12)
        if not B.loin: B.barre(V3(x,-7.1,9.3),V3(x,7.8,9.3),(0,0,1),.12,.18,PE,VB,False);[B.barre(V3(x,a_,9.35),V3(x,b_,c_),(1,0,0),.08,.1,PE,VB,False) for a_,b_,c_ in((-3.6,-3.6,10.9),(-3.6,-.2,12.1),(4.2,4.2,10.7))]
    # under the rows: way through, corridor all along the front, two changing rooms, two stores
    yc,yw=3.7,-2.1;for_=[(x,yk+.2) for q_ in cuts for x in q_]
    for i,(x,y) in enumerate(for_): mur_m(B,(x,y),(x,yc),0,z1-.3 if y>yw else 3.0,(ENT,BLU)[i in(2,3)],[(3.9,5.4,0,2.35)] if i in(0,5) else [],.16,i,lint=False)
    for a,b_ in((-X+.24,-20.3),(-17.9,-2.),(2.,17.9),(20.3,X-.24)): mur_m(B,(a,yw),(b_,yw),0,3.1,ENT,[],.16,3,lint=False)
    T=[(a+29.76,b_+29.76,0,2.95) for a,b_ in cuts]+[(x-.8+29.76,x+.8+29.76,0,2.35) for x in(-25.,-10.,10.,25.)];T.sort();mur_m(B,(-29.76,yc),(29.76,yc),0,z1-.3,ENT,T,.18,4,lint=False);lambris(B,(29.76,yc),(-29.76,yc),[(59.52-b_,59.52-a) for a,b_,*_ in T]);lambris(B,(-29.76,yc-.18),(29.76,yc-.18),T);nk=repere((29.76,yc),(-29.76,yc))[0];[ens(B,nk,29.76-x,2.72,1.7,k_,.05) for x,k_ in((-10.,10),(10.,11),(0.,9))]
    for s in(-1,1):
        marches(B,(s*16.2,6.95,0),(s,0),8.1,z1,1.45,PIE,PIE,plein=False,ep=.2);a,b_=sorted((s*19.4,s*24.3));garde(B,[(s*19.4,7.72,z1),(s*19.4,6.1,z1),(s*24.3,6.1,z1)],1.05,VB,plinthe=False);garde(B,[(s*16.4,6.2,.15),(s*22.6,6.2,3.95)],1.0,VB,plinthe=False)
        for i,x in enumerate((4.2,8.2,15.8)): casier(B,s*x,yc-.55 if i<2 and x!=8.2 else yc-.55,0,0,VB if s<0 else CRE,4 if i<2 else 3)
        for x in(6.,13.): casier(B,s*x,yw+.5,0,180,VB if s<0 else CRE,5)
        B.boite(SOL,s*10-2.,s*10+2.,.5,1.0,.42,.48,W_,'xXyYzZ');B.boite(SOL,s*10-1.8,s*10+1.8,.6,.9,0,.42,PE,'xXyY',VB);B.bloc(SOL,s*10-2,s*10+2,.5,1.,0,.48);[lampe(B,s*x,.8,4.) for x in(6.,14.)];lampe(B,s*25.,1.4,4.4);[lampe(B,s*x,5.6,4.7) for x in(5.,13.,27.)];[bx(B,SOL,s*25+u-.6,s*25+u+.6,-1.6,-1.,0,.9,W_,'xXyYZ',0,True) for u in(-2.6,-1.2,1.6)]
        for x in(7.5,13.5): B.pres and banc(B,s*x,4.05,0,0,2.2)
    lampe(B,0,1.,4.6,1.2);lampe(B,0,7.,4.7,1.2)
    # upstairs: promenade behind the last row, the club room in the middle
    M=[(1.2,3.6,z1,z1+2.4),(5.,7.8,z1+.85,z1+2.5),(9.2,12.,z1+.85,z1+2.5),(13.4,15.8,z1,z1+2.4)];rm=mur6(B,(-8.5,3.3),(8.5,3.3),z1,8.3,.18,BOC,ENT,trous=M);[cadre(B,rm,m,.14,BOB) for m in M];ens(B,rm,8.5,7.85,4.,8,.05,PE)
    [(lambda w_:cadre(B,w_,(1.35,3.15,z1+.85,z1+2.5),.14,BOB))(mur6(B,p_,q_,z1,8.3,.18,BOC,ENT,trous=[(1.35,3.15,z1+.85,z1+2.5)])) for p_,q_ in(((8.5,3.3),(8.5,7.76)),((-8.5,7.76),(-8.5,3.3)))];dalle_poly(B,rect(-8.6,8.6,3.2,7.8),8.45,.15,(),PLF,PLF);lambris(B,(-7.4,9.14),(7.4,9.14),z=z1,h=.5,t=CRE)
    meuble(B,-6.6,3.75,z1,180,VB);meuble(B,0,3.75,z1,180,VB);[tab(B,x,6.6,z1,0,VB) for x in(-3.4,3.4)];[lampe(B,x,6.,8.3) for x in(-4.5,4.5)]
    lambris(B,(7.6,7.76),(29.76,7.76),(),z1,.7);lambris(B,(-29.76,7.76),(-7.6,7.76),(),z1,.7)
    for s in(-1,1): [B.pres and banc(B,s*x,7.35 if x<18 else 3.4,z1,0,2.2) for x in(11.5,15.5,27.)];[lampe(B,s*x,4.8,9.2) for x in(13.,22.,28.)]
    B.dedans+=[(-X+.3,yw,X-.3,7.7,0.,z1-.2),(-X+.3,yb,X-.3,7.7,z1,9.3),(-7.3,7.7,7.3,9.2,0.,9.3)]
def cadre_a(B,r,a): B.loin or [_bo(B,r,u,v,-.05,a[3],-.02,.1,PIE) for u,v in((a[0]-.24,a[0]),(a[1],a[1]+.24))]
def devant(B,L,yf,h0,cuts,ST_,m=BRI):
    """the low wall along the pitch: brick, stone coping, a blue rail, steps up to the first row"""
    G=sorted([(a-.18,b_+.18) for a,b_ in cuts]+[(x-.9,x+.9) for x in ST_]);e=-L/2;W=[]
    for a,b_ in G+[(L/2,0)]: a-e>.2 and W.append((e,a));e=b_
    for a,b_ in W:
        r=R((a,yf,0),(1,0,0),(0,0,1));l=b_-a;_bo(B,r,0,l,-.5,h0+.12,-.2,0,m,'xXyYzZ');B.bloc(r,0,l,-.5,h0+.2,-.2,0);B.loin or(_bo(B,r,-.02,l+.02,h0+.12,h0+.22,-.25,.05,PIE,'xXyYzZ'),garde(B,[(a+.05,yf+.1,h0+.2),(b_-.05,yf+.1,h0+.2)],.8,VB,plinthe=False));dalle_poly(B,rect(a,b_,yf+.2,yf+1.32),h0,.2,(),PIE,BB,3.)
    for x in ST_:
        n=round(h0/.2)
        for k in range(n): bx(B,SOL,x-.9,x+.9,yf-.3*(n-1-k)+.2,yf+1.32,h0*k/n,h0*(k+1)/n,PIE,"xXyZ",0,True)
# ---------- 2. la tribune d'en face, en bois peint ----------
def bois(B):
    L,X=44.,22.;yf=-6.;h0=1.;cuts=[(-13.3,-10.7),(10.7,13.3)];AL=[-17.,-5.,5.,17.];z1=4.2;z2=7.6;C=np.full((8,88),BC);C[3,:]=JPALE
    dalle_poly(B,rect(-X,X,-6,6),0.,1.0,(),DL,BB,3.);yb,zb,ic,yk=gradin(B,L,yf+1.3,h0,8,.40,.82,cuts,AL,C,banc=True,mat=W2);flancs(B,L,yf+1.3,h0,yb,zb,BOB,CRE);devant(B,L,yf,h0,cuts,[0.],BOB)
    H=(4.4,9.2,4.3,5.75);dalle_poly(B,rect(-X+.05,X-.05,yb,5.95),z1,.25,[H],W2,PLF,3.);marches(B,(2.,5.05,0),(1,0),7.2,z1,1.4,W2,W2,plein=False,ep=.18);garde(B,[(4.4,5.75,z1),(4.4,4.25,z1),(9.2,4.25,z1)],1.05,VB,plinthe=False);garde(B,[(2.3,4.36,.15),(7.4,4.36,3.1)],1.,VB,plinthe=False)
    g=dict(mi=BOC,ferme={0},clims=0,soub=0);D_=[(8.7,11.3,0,2.8),(20.4,23.6,0,2.8),(32.7,35.3,0,2.8)];r,_=FA.facade(B,(X,6.),(-X,6.),[0,z1],S_BO,['ff.fff.ff.fff.ff'[:15].replace('f.f','f.f')],troue=D_,g=31,cor=False,**g) if 0 else FA.facade(B,(X,6.),(-X,6.),[0,z1],S_BO,['f..f..f'],troue=D_,g=31,cor=False,**g)
    FA.facade(B,(X,6.),(-X,6.),[z1,z2],dict(S_BO,mur=BOC,pierre=BOB,bois=VB),['ffffffffffff'],bas=0,haut=1.5,g=32,cor=False,**g);[cadre(B,r,d,.2,BOC) for d in D_];B.loin or _bo(B,r,-.05,44.05,z1-.16,z1+.12,-.02,.12,BOC,'xXyYZ');FA.soubassement(B,r,44.,-.2,.7,.07,BRI,[d[:2] for d in D_]);B.pres and [FA.lanterne_mur(B,r,x,2.6) for d in D_ for x in(d[0]-.6,d[1]+.6)];ens(B,r,22.,3.5,4.2,5,.08,PE)
    for s in(-1,1):
        a=((X,yb),(X,6.)) if s>0 else ((-X,6.),(-X,yb));rr,l=repere(*a);FA.facade(B,*a,[0,z1],S_BO,['f'],g=33+s,cor=False,**g);FA.facade(B,*a,[z1,z2],dict(S_BO,mur=BOC,pierre=BOB,bois=VB),['f'],bas=0,haut=1.5,g=36+s,cor=False,**g);B.loin or _bo(B,rr,-.05,l+.05,z1-.16,z1+.12,-.02,.12,BOC,'xXyYZ')
        r2=tri_pignon(B,s*X,-6.,6.,7.72,3.3,BOB,s);oculus(B,r2,0,9.4,.9,s+5,CRE);ens(B,r2,0,8.35,4.6,5,.09,PE)
    pan2(B,-X-.7,X+.7,-6.,6.,7.8,3.4,TOLE,BC,.6,(1,1),dessous=W2 if not B.loin else None)
    for x in(-21.6,-15.4,-9.2,-3.,3.,9.2,15.4,21.6):
        for y,z in((-5.15,h0),(yb+.35,z1)): bx(B,SOL,x-.11,x+.11,y-.11,y+.11,z,7.65 if y<0 else 9.6,PE,'xXyY',CRE,True);B.loin or [B.barre(V3(x,y,7.65-1.1),V3(x+q,y,7.6),(0,1,0),.09,.11,PE,CRE,False) for q in(-1.05,1.05) if y<0]
        if not B.loin: B.barre(V3(x,-5.9,7.7),V3(x,5.9,7.7),(0,0,1),.12,.18,PE,CRE,False);[B.barre(V3(x,s*5.8,7.8),V3(x,0,10.95),(1,0,0),.1,.14,PE,CRE,False) for s in(-1,1)];B.barre(V3(x,0,7.7),V3(x,0,10.9),(1,0,0),.1,.1,PE,CRE,False)
    B.loin or B.barre(V3(-X,-5.15,7.62),V3(X,-5.15,7.62),(0,0,1),.14,.24,PE,CRE,False);lambrequin(B,R((0,-6.55,0),(1,0,0),(0,0,1)),-X-.6,X+.6,7.48)
    [mur_m(B,(x,yk+.15),(x,3.4),0,z1-.25,BOC,[(2.,3.4,0,2.3)] if i in(1,2) else [],.14,i,lint=False) for i,x in enumerate((-13.3,-10.7,10.7,13.3))];yw=-.3;[mur_m(B,(a,yw),(b_,yw),0,2.75,BOC,[],.14,3,lint=False) for a,b_ in((-X+.2,-13.3),(-10.7,10.7),(13.3,X-.2))]
    bar(B,-4.5,1.6,0,180,VB,4.6);[lampe(B,x,3.,3.95) for x in(-17.,-6.,5.,17.)];[lampe(B,x,3.9,7.6) for x in(-16.,-5.,6.,16.)];[B.pres and banc(B,x,5.5,z1,0,2.2) for x in(-15.,-7.,14.)];[tab(B,x,2.2,0,0,VB) for x in(-18.,18.)];B.dedans+=[(-X+.2,yw,X-.2,5.8,0,z1-.2),(-X+.2,yb,X-.2,5.8,z1,7.6)]
# ---------- 3. les virages de pierre ----------
def virage(B):
    R0,T,N,D_,H,P=PC.VR,math.radians(PC.VT),PC.VN,PC.VD,PC.VH,PC.VP;n=16 if B.pres else 8 if B.moyen else 5;A=np.linspace(-T,T,n+1);e=lambda r,t,z:(r*math.sin(t),r*math.cos(t)-R0,z);Ro=R0+N*D_+P;top=N*H;Al=[math.radians(t) for t in(-20,0,20)]
    for t0,t1 in zip(A,A[1:]):
        m=(t0+t1)/2;dn=(-math.sin(m),-math.cos(m),0)
        for i in range(N):
            a,b_=R0+i*D_,R0+(i+1)*D_+(P if i==N-1 else 0);z=H*(i+1);quad(B,[e(a,t0,z-H-(.5 if i==0 else 0)),e(a,t1,z-H-(.5 if i==0 else 0)),e(a,t1,z),e(a,t0,z)],dn,PIE,bute=True);quad(B,[e(a,t0,z),e(a,t1,z),e(b_,t1,z),e(b_,t0,z)],(0,0,1),PIE,bute=True)
            if B.pres: quad(B,[e(a+.02,t0,z+.006),e(a+.02,t1,z+.006),e(a+.12,t1,z+.006),e(a+.12,t0,z+.006)],(0,0,1),PE,BC if i%2 else CRE,bute=False)
        porte=abs(m)*Ro<1.9;o=(math.sin(m),math.cos(m),0)
        if porte: quad(B,[e(Ro,t0,-.6),e(Ro,t1,-.6),e(Ro,t1,top),e(Ro,t0,top)],o,BRI,bute=True);continue
        quad(B,[e(Ro,t0,-.6),e(Ro,t1,-.6),e(Ro,t1,top+1.),e(Ro,t0,top+1.)],o,BRI,bute=True);quad(B,[e(Ro-.3,t0,top),e(Ro-.3,t1,top),e(Ro-.3,t1,top+1.),e(Ro-.3,t0,top+1.)],dn,BRI,bute=True)
        quad(B,[e(Ro-.38,t0,top+1.12),e(Ro-.38,t1,top+1.12),e(Ro+.08,t1,top+1.12),e(Ro+.08,t0,top+1.12)],(0,0,1),PIE,bute=True);[quad(B,[e(q,t0,top+.98),e(q,t1,top+.98),e(q,t1,top+1.12),e(q,t0,top+1.12)],(s*o[0],s*o[1],0),PIE,bute=False) for q,s in((Ro+.08,1),(Ro-.38,-1))]
        B.loin or [quad(B,[e(Ro+.06,t0,a),e(Ro+.06,t1,a),e(Ro+.06,t1,b_),e(Ro+.06,t0,b_)],o,PIE,bute=False) or quad(B,[e(Ro+.06,t0,b_),e(Ro+.06,t1,b_),e(Ro,t1,b_+.03),e(Ro,t0,b_+.03)],(0,0,1),PIE,bute=False) for a,b_ in((-.6,.55),(top-.25,top))]
    for s in(-1,1):      # stone cheeks with a ball at each end
        t=s*T;q=[e(R0,t,-.5),e(Ro,t,-.5),e(Ro,t,top+1.)]+[e(Ro-.38,t,top+1.)]+[v for i in range(N-1,-1,-1) for v in(e(R0+i*D_+(D_+P-.38 if i==N-1 else D_),t,H*(i+1)),e(R0+i*D_,t,H*(i+1)))];no=(s*math.cos(T),-math.sin(T),0)
        for i in range(N): a,b_=R0+i*D_,R0+(i+1)*D_+(P if i==N-1 else 0);quad(B,[e(a,t,-.5),e(b_,t,-.5),e(b_,t,H*(i+1)),e(a,t,H*(i+1))],no,BRI,bute=True)
        for rr,z0,h in((R0-.1,-.5,1.5),(Ro-.15,-.5,top+1.9)):
            c=e(rr,t,0);k=sols(c[0],c[1],0,math.degrees(-t));B.boite(k,-.42,.42,-.42,.42,z0,h,BRI,'xXyY');B.bloc(k,-.42,.42,-.42,.42,z0,h);B.boite(k,-.52,.52,-.52,.52,h,h+.16,PIE,'xXyYzZ');B.loin or B.tour((c[0],c[1],h+.16),[(.14,0),(.12,.1),(.3,.3),(.33,.5),(.2,.74),(0,.8)],PIE,12 if B.pres else 6)
        B.barre(e(R0,t,H+.75),e(Ro-.4,t,top+.95),(0,0,1),.07,.07,PE,VB,True)
    if not B.loin:
        for t in Al:
            for i in range(N): c=e(R0+i*D_-.21,t,0);k=sols(c[0],c[1],0,math.degrees(-t));B.boite(k,-.75,.75,-.21,.21,H*i-(.3 if i==0 else 0),H*i+H/2,PIE,'xXyZ');B.bloc(k,-.75,.75,-.21,.21,H*i-.1,H*i+H/2)
        for i,t in((2,-29),(2,-10),(2,10),(2,29),(5,-29),(5,-12),(5,12),(5,29)):      # blue crush barriers
            c=e(R0+i*D_+.55,math.radians(t),0);k=sols(c[0],c[1],H*(i+1),-t);B.tube([k.p(-1.2,0,0),k.p(-1.2,0,1.05),k.p(1.2,0,1.05),k.p(1.2,0,0)],.04,PE,6,BC);B.tube([k.p(0,0,0),k.p(0,0,1.05)],.03,PE,5,BC);B.bloc(k,-1.2,1.2,-.05,.05,0,1.05)
    y=Ro-R0;marches(B,(0,y+4.4,0),(0,-1),4.4,top,2.9,PIE,BRI,plein=True);[garde(B,[(s*1.4,y+.1,top),(s*1.4,y+4.3,.1)],1.,VB,plinthe=False) for s in(-1,1)]
# ---------- 4. le club-house ----------
def club(B):
    X,Y=10.,6.;z0,z1,z2=.15,3.95,7.3;H=(6.3,9.7,.2,5.7);g=dict(ferme={0},clims=0,cor=False,soub=0)
    dalle_poly(B,rect(-9.9,9.9,-5.9,5.9),z0,.9,(),W2,BB);dalle_poly(B,rect(-10,10,-8.6,-5.9),z0,.9,(),PIE,BB);dalle_poly(B,rect(-9.9,9.9,-5.9,5.9),z1,.28,[H],W2,PLF);dalle_poly(B,rect(-9.9,9.9,-5.9,5.9),z2,.25,(),PLF,PLF)
    d,b2,n_=(8.75,11.25,z0,2.95),(9.,11.,z1,z1+2.4),(9.1,10.9,z0,2.7)
    r,_=FA.facade(B,(-X,-Y),(X,-Y),[z0,z1],S_BR,['fff..fff'],troue=[d],mi=OCB,g=41,**g);FA.facade(B,(-X,-Y),(X,-Y),[z1,z2],S_BR,['fff..fff'],troue=[b2],mi=ENT,bas=0,haut=1.9,g=42,**{**g,'cor':True});cadre(B,r,d);cadre(B,r,b2,.2)
    r2,_=FA.facade(B,(X,Y),(-X,Y),[z0,z1],S_BR,['fff..fff'],troue=[n_],mi=OCB,g=43,**g);FA.facade(B,(X,Y),(-X,Y),[z1,z2],S_BR,['ffffffff'],mi=ENT,bas=0,haut=1.9,g=44,tuyaux=(.4,19.6),**{**g,'cor':True});cadre(B,r2,n_);seuil(B,r2,n_[0],n_[1],z0)
    for s in(1,-1):
        a=((X,-Y),(X,Y)) if s>0 else ((-X,Y),(-X,-Y));rr,l=repere(*a);FA.facade(B,*a,[z0,z1],S_BR,['fff'],mi=OCB,g=45+s,**g);FA.facade(B,*a,[z1,z2],S_BR,['fff'],mi=ENT,bas=0,haut=1.9,g=48+s,**g);B.loin or _bo(B,rr,-.05,l+.05,z1-.2,z1+.05,-.02,.1,PIE,'xXyYZ');FA.soubassement(B,rr,l,-.5,1.05,.07,PIE)
        k=tri_pignon(B,s*X,-Y,Y,z2+.05,3.35,BRI,s,.24);oculus(B,k,0,z2+1.5,1.1,s+7,CRE)
    FA.soubassement(B,r2,20.,-.5,1.05,.07,PIE,[n_[:2]]);B.loin or _bo(B,r2,-.05,20.05,z1-.2,z1+.05,-.02,.1,PIE,'xXyYZ')
    pan2(B,-X-.5,X+.5,-Y,Y,z2+.1,3.4,ARD,0,.42,(1,1));pignon_d(B,r,6.4,13.6,z2,3.6,S_BR,.35,'horloge');pose(B,lambda K:pan2(K,-6.,-.5,-3.2,3.2,z2+.1,2.7,ARD,0,.2,(0,0),goutt=False),0,0,0,90);[FA.lucarne(B,(x,-Y),(0,-1),z2+.55,st=S_BR,num=(int(x)%7,3),t=CRE) for x in(-6.4,6.4)];chem(B,-7.2,1.6,z2+1.5,z2+4.6);chem(B,7.2,1.6,z2+1.5,z2+4.6)
    # the wooden gallery and its terrace
    PX=(-9.7,-6.5,-3.3,-1.75,1.75,3.3,6.5,9.7);dalle_poly(B,rect(-10.,10.,-8.7,-6.),z1,.2,(),W2,W2);e=R((0,-8.72,0),(1,0,0),(0,0,1));B.loin or _bo(B,e,-10.05,10.05,z1-.34,z1+.04,-.06,.05,PE,'xXyYzZ',CRE);lambrequin(B,e,-10.,10.,z1-.22,.36)
    for x in PX: bx(B,SOL,x-.09,x+.09,-8.55,-8.37,z0,z1-.2,PE,'xXyY',CRE,True);B.loin or [B.barre(V3(x,-8.46,z1-1.05),V3(x+q,-8.46,z1-.3),(0,1,0),.07,.09,PE,CRE,False) for q in(-.6,.6)]
    garde(B,[(-9.9,-6.1,z1),(-9.9,-8.55,z1),(9.9,-8.55,z1),(9.9,-6.1,z1)],1.0,VB,plinthe=False);[(bx(B,SOL,a,b_,-8.5,-8.42,z0+.75,z0+.85,PE,'xXyYzZ',CRE),B.bloc(SOL,a,b_,-8.5,-8.42,z0,z0+.85),B.pres and [bx(B,SOL,u-.025,u+.025,-8.48,-8.44,z0,z0+.75,PE,'xXyY',CRE) for u in np.arange(a+.15,b_,.24)]) for a,b_ in((-9.6,-1.85),(1.85,9.6))]
    ens(B,e,0,z1-.62,4.4,1,.09,PE);B.pres and [FA.lanterne_mur(B,r,x,2.35) for x in(8.2,11.8)]
    volees(B,7.1,8.9,.25,4.2,5.7,z0,z1-z0,1.45,W2);garde(B,[(8.05,.22,z1),(6.3,.22,z1),(6.3,5.7,z1),(9.7,5.7,z1)],1.05,VB,plinthe=False);lambris(B,(-9.76,5.76),(9.76,5.76),[(8.86,10.66)],z0) if 0 else None
    lambris(B,(-9.76,5.76),(9.76,5.76),[(8.86,10.66)],z0,.75);lambris(B,(-9.76,-5.76),(-9.76,5.76),(),z0,.75);lambris(B,(9.76,-5.76),(-9.76,-5.76),[(8.5,11.05)],z0,.75)
    bar(B,-6.2,3.7,z0,0,VB,5.);[tab(B,x,-3.3,z0,0,VB) for x in(-7.,-3.6,4.2)];meuble(B,3.6,5.5,z0,0,VB);meuble(B,-2.2,5.5,z1,0,VB);[tab(B,x,-1.,z1,0,VB) for x in(-5.4,-.6)];canape(B,-8.8,3.,z1,90,VB);[lampe(B,x,y,z) for x in(-6.,0.,6.) for y,z in((-1.6,z1-.28),(-1.6,z2-.25))];B.dedans+=[(-9.7,-5.7,9.7,5.7,z0,z1-.25),(-9.7,-5.7,9.7,5.7,z1,z2-.2)]
# ---------- 5. le gymnase ----------
def gymnase(B):
    X,Y=15.,11.;z0=.15;h=5.5;Hh=10.2;n=14 if B.pres else 8 if B.moyen else 6;P=[(Y*math.sin(t),h+(Hh-h)*math.cos(t)**.9) for t in np.linspace(-math.pi/2,math.pi/2,n+1)];dalle_poly(B,rect(-14.9,14.9,-10.9,10.9),z0,.9,(),W2,BB);g=dict(ferme={0},clims=0,mi=ENT,larg=1.35,haut=2.9,appui=1.35)
    r,_=FA.facade(B,(-X,-Y),(X,-Y),[z0,h],S_BB,['ffffffff'],g=61,**g);d=(5.1,6.9,z0,2.7);r2,_=FA.facade(B,(X,Y),(-X,Y),[z0,h],S_BB,['f.ffffff'],troue=[d],g=62,**g);cadre(B,r2,d);seuil(B,r2,d[0],d[1],z0);FA.soubassement(B,r2,30.,-.6,1.2,.06,PIE,[d[:2]])
    for s in(-1,1):
        a=((-X,Y),(-X,-Y)) if s<0 else ((X,-Y),(X,Y));o=[(9.4,12.6,z0,3.2)] if s<0 else [];rr,l=FA.facade(B,*a,[z0,h],S_BB,['ff..ff'] if s<0 else ['ffffff'],troue=o,g=64+s,cor=False,**g)
        for zz,q_ in((0,1),(-.24,-1)): [B.face(rr,[(11+u,h,zz),(11+v,h,zz),(11+v,b_,zz),(11+u,a_,zz)][::q_],BRI if q_>0 else ENT) for (u,a_),(v,b_) in zip(P,P[1:])]
        [B.bute([rr.p(11+u,h,-.1),rr.p(11+v,h,-.1),rr.p(11+v,b_,-.1),rr.p(11+u,a_,-.1)]) for (u,a_),(v,b_) in zip(P,P[1:])];[B.barre(rr.p(11+u,a_+.08,-.1),rr.p(11+v,b_+.08,-.1),rr.z,.42,.24,PIE,0,False) for (u,a_),(v,b_) in zip(P,P[1:])]
        B.loin or _bo(B,rr,.9,21.1,h-.16,h+.16,-.02,.14,PIE,'xXyYZ');arcade(B,rr,(7.8,14.2,0,h+.2),9.1,VB)
        for x in(.1,21.9): B.boite(rr,x-.75,x+.75,-.6,7.,-.9,.35,BRI,'xXyYzZ');B.bloc(rr,x-.75,x+.75,-.6,7.,-.9,.35);B.boite(rr,x-.88,x+.88,7.,7.22,-1.03,.48,PIE,'xXyYzZ');B.loin or(_bo(B,rr,x-.8,x+.8,-.6,1.,-.95,.4,PIE,'xXYzZ'),B.tour(tuple(rr.p(x,7.22,-.28)),[(.2,0),(.18,.1),(.4,.4),(.42,.62),(.25,.92),(0,1.)],PIE,12 if B.pres else 6))
        if s<0:
            q=o[0];cadre(B,rr,q,.34);seuil(B,rr,q[0],q[1],z0);ens(B,rr,11,4.6,6.4,2,.12);B.pres and [FA.lanterne_mur(B,rr,x,2.6) for x in(8.5,13.5)]
        else: ens(B,rr,11,4.6+.35,0.01,2,.12) if 0 else None
    for (u,a_),(v,b_) in zip(P,P[1:]):
        no=V3(0,-(b_-a_),v-u);k=1.035;q=[(-X+.1,u*k,a_+.1),(X-.1,u*k,a_+.1),(X-.1,v*k,b_+.1),(-X+.1,v*k,b_+.1)];m_=3 if B.pres else 1
        for i in range(m_): x0,x1=-X+.1+(2*X-.2)*i/m_,-X+.1+(2*X-.2)*(i+1)/m_;quad(B,[(x0,*q[0][1:]),(x1,*q[0][1:]),(x1,*q[2][1:]),(x0,*q[2][1:])],no,TOLE,BC,bute=False)
        quad(B,[(x,y,z-.14) for x,y,z in q],-no,W2,bute=False);B.bute([V3(*w) for w in q])
        if not B.loin: [B.barre(V3(x,u,a_-.12),V3(x,v,b_-.12),(1,0,0),.18,.26,PE,VB,False) for x in(-11.25,-7.5,-3.75,0,3.75,7.5,11.25)];B.pres and [B.barre(V3(x,u*k,a_+.12),V3(x,v*k,b_+.12),(1,0,0),.05,.06,PE,BC,False) for x in np.arange(-13.5,14,1.5)]
    bx(B,SOL,-9.,9.,-1.1,1.1,Hh-.1,Hh+.62,PE,'xXyY',CRE);pan2(B,-9.4,9.4,-1.1,1.1,Hh+.6,.55,TOLE,BC,.3,(1,1),goutt=False);B.pres and [bx(B,R((0,s*1.1,0),(-s,0,0),(0,0,1)),x-.6,x+.6,Hh+.12,Hh+.48,0,.03,FA.PIECE,'Z') for x in np.arange(-8.,8.1,1.6) for s in ()]
    z=z0+.012;ligne_(B,[(-12,-6.),(12,-6.),(12,6.),(-12,6.),(-12,-6.)],z);ligne_(B,[(0,-6.),(0,6.)],z);ligne_(B,arc_(0,0,1.8,0,360,24),z);[(ligne_(B,arc_(s*10.6,0,5.2,90 if s>0 else -90,270 if s>0 else 90),z),panier(B,s*10.8,0,-s)) for s in(-1,1)]
    for s in(-1,1): lambris(B,(s*14.76,-s*10.76),(-s*14.76,-s*10.76) ,[(23.,24.9)] if 0 else (),z0,1.2) if s>0 else (lambris(B,(-14.76,10.76),(14.76,10.76),[(22.8,24.75)],z0,1.2),lambris(B,(14.76,10.76),(14.76,-10.76),(),z0,1.2),lambris(B,(-14.76,-10.76),(-14.76,10.76),[(9.1,12.4)],z0,1.2))
    lambris(B,(14.76,-10.76),(14.76,10.76),(),z0,1.2) if 0 else None
    for x in(-10.5,-6.5,-2.5,1.5): [bx(B,SOL,x,x+3.4,-10.4+j*.7,-9.7+j*.7,z0,z0+.42*(3-j),W_,"xXyYZ",0,True) for j in range(3)]
    for x in(-8.,-4.,0.): bx(B,SOL,x-1.1,x+1.1,8.9,10.3,z0,z0+.45,'ind_toile',"xXyYZ",VB,True)
    B.pres and [ballon(B,3.2+i*.3,9.8,z0,.13) for i in range(5)];[lampe(B,x,y,9.) for x in(-9.4,0.,9.4) for y in(-4.,4.)];B.dedans.append((-14.7,-10.7,14.7,10.7,z0,h+3.))
# ---------- 6. la maison d'angle et le bar ----------
def barm(B):
    X,Y=7.,6.;Z=[.15,4.2,7.6,10.8];z0,z1=Z[:2];H=(3.3,6.7,-2.2,3.3);g=dict(ferme={0},clims=0,cor=False);st=S_BR
    dalle_poly(B,rect(-6.9,6.9,-5.9,5.9),z0,.9,(),'ind_vt_carreau',BB);dalle_poly(B,rect(-6.9,6.9,-5.9,5.9),z1,.28,[H],W2,PLF);dalle_poly(B,rect(-6.9,6.9,-5.9,5.9),Z[2],.25,(),PLF,PLF)
    n_=(6.2,8.6,z0,3.);w_=(4.9,7.3,z0,3.);s_=(1.6,3.0,z0,2.6)
    N=[((X,Y),(-X,Y),'f....f' if 0 else 'ff.f' if 0 else 'f.f','fffff',[n_],0),((-X,Y),(-X,-Y),'f.f','ffff',[w_],1),((-X,-Y),(X,-Y),'..fff','fffff',[s_],2),((X,-Y),(X,Y),'fff','ffff',[],3)]
    for p,q,a,b_,T,i in N:
        r,l=repere(p,q);FA.facade(B,p,q,[z0,z1],dict(S_PI,linteau='cle'),[a],troue=T,mi=OCB,g=71+i,larg=2.2 if i<2 else 1.2,haut=2.15,soub=0,**{**g});FA.facade(B,p,q,[z1,Z[2],Z[3]],st,[b_,b_],mi=ENT,bas=0,soub=0,haut=1.95,g=75+i,coins=(1,0) if i==0 else (0,1) if i==1 else (1,1),tuyaux=(.35,) if i in(0,3) else (),ferme={0},clims=0,cor=True)
        FA.soubassement(B,r,l,-.6,1.0,.08,PIE,[t[:2] for t in T]);B.loin or _bo(B,r,-.05,l+.05,z1-.3,z1+.06,-.02,.14,PIE,'xXyYZ')
        for t in T: cadre(B,r,t,.28);seuil(B,r,t[0],t[1],z0)
        if i<2: ens(B,r,l/2,3.62,4.4,3,.13);[B.loin or FA.store(B,r,c-1.35,c+1.35,2.98,VB,CRE) for c in(l/6,l*5/6)];B.pres and [FA.lanterne_mur(B,r,x,2.2,.4,4.5) for x in(T[0][0]-.55,T[0][1]+.55)]
        else: B.pres and(FA.coffret(B,r,l-.9,1.2),FA.grille(B,r,l*.5,.6))
    FA.oriel(B,repere((X,Y),(-X,Y))[0],7.,Z,1,3,st,w=2.5,d=.8,num=8);FA.mansarde(B,(-X,X,-Y,Y),Z[3],h=3.,rec=1.6,st=st,luc=dict(N=3,W=2,S=3,E=2),g=5,t=CRE);FA.tourelle(B,-X,Y,1.7,Z,st,n=8,fleche=3.6,depuis=1);chem(B,3.8,-2.,Z[3]+2.2,Z[3]+4.6);chem(B,-3.6,-3.2,Z[3]+2.2,Z[3]+4.6)
    volees(B,4.1,5.9,-2.15,1.9,3.3,z0,z1-z0,1.45,W2);garde(B,[(5.05,-2.18,z1),(3.3,-2.18,z1),(3.3,3.3,z1),(6.7,3.3,z1)],1.05,VB,plinthe=False)
    lambris(B,(6.76,-5.76),(-6.76,-5.76),[(10.7,12.2)],z0,.75);bar(B,-1.2,-3.8,z0,180,VB,4.4);[tab(B,x,y,z0,0,VB) for x,y in((-5.2,-1.),(-4.6,3.6),(1.6,3.8))];canape(B,-5.9,-2.,z1,90,VB);tab(B,-2.,1.,z1,0,VB);meuble(B,-1.,-5.5,z1,180,VB);[lampe(B,x,y,z) for x,y in((-3.,-2.),(-3.,3.),(2.,.5)) for z in(z1-.28,Z[2]-.25)];B.dedans+=[(-6.7,-5.7,6.7,5.7,z0,z1-.25),(-6.7,-5.7,6.7,5.7,z1,Z[2]-.2)]
# ---------- 7. la pelouse et le petit kit ----------
def pelouse(B):
    """mown bands from goal to goal, chalk lines, a strip of brick-red cinders with rounded ends and its stone kerb"""
    z=.05;P=PC.PISTE;a,c,d,e=-42.,30.,-23.,23.;m=12;n=6 if B.pres else 2;cx=(P[0][0]+P[21 if len(P)>21 else 0][0])/2
    from shapely.geometry import Polygon;import shapely as sh
    for q in sh.get_parts(sh.constrained_delaunay_triangles(Polygon(P,[PC.rc(a,c,d,e)]))): quad(B,[(x,y,z) for x,y in list(q.exterior.coords)[:3]],(0,0,1),PIS,bute=False)
    for i in range(m):
        for j in range(n): u0,u1,v0,v1=a+(c-a)*i/m,a+(c-a)*(i+1)/m,d+(e-d)*j/n,d+(e-d)*(j+1)/n;quad(B,[(u0,v0,z),(u1,v0,z),(u1,v1,z),(u0,v1,z)],(0,0,1),(GZ,GZ2)[i%2],bute=False)
    h=z+.014;A,C_,E,F=a+1.2,c-1.2,d+1.2,e-1.2;o=(A+C_)/2;w=.14;ligne_(B,[(A,E),(C_,E),(C_,F),(A,F),(A,E)],h,w);ligne_(B,[(o,E),(o,F)],h,w);ligne_(B,arc_(o,0,7.,0,360,32),h,w);ligne_(B,arc_(o,0,.12,0,360,8),h,.2)
    for x,s in((A,1),(C_,-1)): ligne_(B,[(x,-14.),(x+s*12.,-14.),(x+s*12.,14.),(x,14.)],h,w);ligne_(B,[(x,-6.5),(x+s*4.6,-6.5),(x+s*4.6,6.5),(x,6.5)],h,w);ligne_(B,arc_(x+s*9.,0,6.,-60 if s>0 else 120,60 if s>0 else 240,12),h,w)
    if B.pres:
        for x in(A,C_):
            for y in(E,F): B.tube([(x,y,z),(x,y,z+1.5)],.025,PE,5,CRE);[quad(B,[(x,y,z+1.1),(x+.42,y,z+1.1),(x+.42,y,z+1.48),(x,y,z+1.48)],(0,s,0),'ind_toile',JPALE,bute=False) for s in(-1,1)]
    c0=(-6.,0.)
    for p,q in zip(P,P[1:]+P[:1]):
        if math.dist(p,q)<.01: continue
        B.bute([V3(*c0,z),V3(*p,z),V3(*q,z)]);r,l=repere(p,q);B.boite(r,0,l,-.6,z+.06,-.12,.12,PIE,'YZz') if B.pres else B.boite(r,0,l,-.6,z,-.02,.0,PIE,'Z')
def pubbas(B,k):
    """a low ad board on two feet, painted on both sides"""
    for s in(-1,1):
        r=R((0,s*.045,0),(-s,0,0),(0,0,1));_bo(B,r,-2.4,2.4,.08,1.14,-.05,0,PE,'xXyYZ',VB);[pubb(B,r,x,.61,2.3,.92,(k+i+(s>0)*2)%8,.012) for i,x in enumerate((-1.17,1.17))]
    [bx(B,SOL,x-.05,x+.05,-.34,.34,0,.08,PE,'xXyYZ',VB) for x in(-1.9,0,1.9)];B.pres and [B.barre(V3(x,s*.32,.06),V3(x,s*.05,.8),(1,0,0),.04,.04,PE,VB,False) for x in(-1.9,0,1.9) for s in(-1,1)];B.bloc(SOL,-2.4,2.4,-.06,.06,0,1.14)
def rouleau(B): B.tube([(-1.2,0,.6),(1.2,0,.6)],.6,GZ,20 if B.pres else 8,0,True);B.pres and [B.tour((s*1.205,0,.6),[(0,0)],PE) for s in ()];B.bloc(SOL,-1.2,1.2,-.42,.42,0,1.2);[bx(B,SOL,x-.06,x+.06,-.5,.5,0,.06,W_,'xXyYZ') for x in(-.8,.8)]
def mat(B):
    """a lattice mast of riveted steel, sixteen lamps; looks towards -y"""
    bx(B,SOL,-1.1,1.1,-1.1,1.1,-.4,.7,BRI,'xXyYZ',0,True);bx(B,SOL,-1.2,1.2,-1.2,1.2,.7,.85,PIE,'xXyYzZ',0,True);Z=[.85,6.,11.,16.,20.];W=[.95,.75,.58,.45,.36]
    for i in range(4):
        for s,t in((-1,-1),(1,-1),(1,1),(-1,1)): B.tube([(s*W[i],t*W[i],Z[i]),(s*W[i+1],t*W[i+1],Z[i+1])],.075,PE,6 if B.pres else 4,BC)
        if B.loin: continue
        n=4 if B.pres else 2
        for f in range(4):
            c=[(-1,-1),(1,-1),(1,1),(-1,1)];a,b_=c[f],c[(f+1)%4]
            for k in range(n): g=lambda v,t:(v[0]*(W[i]+(W[i+1]-W[i])*t),v[1]*(W[i]+(W[i+1]-W[i])*t),Z[i]+(Z[i+1]-Z[i])*t);t0,t1=k/n,(k+1)/n;B.tube([g(a if k%2 else b_,t0),g(b_ if k%2 else a,t1)],.035,PE,4,BC);B.pres and B.tube([g(a,t1),g(b_,t1)],.03,PE,4,BC)
    B.bloc(SOL,-.7,.7,-.7,.7,.8,20.,'xXyY');bx(B,SOL,-2.6,2.6,-.5,-.38,19.2,22.4,PE,'xXyYzZ',VB);[B.tube([(-2.6,-.2,z),(2.6,-.2,z)],.06,PE,5,BC) for z in(19.4,20.8,22.2)]
    for i in range(4):
        for j in range(4): B.boite(R((0,-.5,0),(1,0,0),(0,0,1)),-2.35+i*1.22,-2.35+i*1.22+1.02,19.32+j*.77,19.32+j*.77+.62,0,.16,'ind_lampe' if not B.loin else PE,'xXyYZ',WB)
def tableau(B):
    """the score board: two brick piers, a wooden board under its own small roof; looks towards -y"""
    for s in(-1,1): bx(B,SOL,s*4.4-.55,s*4.4+.55,-.55,.55,-.4,4.2,BRI,'xXyY',0,True);[bx(B,SOL,s*4.4-w,s*4.4+w,-w,w,a,b_,PIE,'xXyYzZ') for w,a,b_ in((.65,-.4,.7),(.66,4.2,4.4))];bx(B,SOL,s*4.4-.16,s*4.4+.16,-.16,.16,4.4,9.6,PE,'xXyY',VB)
    bx(B,SOL,-5.,5.,-.3,.3,4.6,9.5,BOB,'xXyYzZ',0,True);r=R((0,-.31,0),(1,0,0),(0,0,1));B.face(r,[(-4.6,4.75,.02),(4.6,4.75,.02),(4.6,9.35,.02),(-4.6,9.35,.02)],ENS,0,uv=np.array([(.002,.998),(.498,.998),(.498,.669),(.002,.669)]));B.loin or [_bo(B,r,*q,0,.12,PE,'xXyYZ',CRE) for q in((-5.05,-4.6,4.55,9.55),(4.6,5.05,4.55,9.55),(-4.6,4.6,4.55,4.75),(-4.6,4.6,9.35,9.55))]
    B.loin or [B.barre(V3(s*4.2,0,3.4),V3(s*2.9,0,4.6),(0,1,0),.12,.14,PE,VB,False) for s in(-1,1)];pan2(B,-5.6,5.6,-.7,.7,9.7,.75,TOLE,BC,.35,(1,1),goutt=False,dessous=W2);[tri_pignon(B,s*5.2,-.7,.7,9.6,.75,BOC,s) for s in(-1,1)];horloge(B,R((0,.31,0),(-1,0,0),(0,0,1)),0,7.2,2.2,.02)
def grille_e(B):
    """six metres of enclosure: brick foot, stone coping, blue iron bars, one pier at each end"""
    bx(B,SOL,-3.,3.,-.15,.15,-.4,.75,BRI,'yYZ');bx(B,SOL,-3.,3.,-.2,.2,.75,.87,PIE,'yYzZ')
    for s in(-1,1): bx(B,SOL,s*2.8-.25,s*2.8+.25,-.25,.25,-.4,2.35,BRI,'xXyY');bx(B,SOL,s*2.8-.32,s*2.8+.32,-.32,.32,2.35,2.5,PIE,'xXyYzZ');B.loin or B.tour((s*2.8,0,2.5),[(.1,0),(.2,.14),(.22,.26),(.12,.42),(0,.46)],PIE,8)
    [B.tube([(-2.6,0,z),(2.6,0,z)],.025,PE,5,VB) for z in(1.05,2.05)];B.loin or [B.tube([(x,0,.87),(x,0,2.3)],.016,PE,4 if B.pres else 3,VB) for x in np.arange(-2.4,2.45,.16 if B.pres else .32)];B.bloc(SOL,-3.05,3.05,-.15,.15,-.4,2.3)
def grille_arbre(B):
    """an iron grate round the foot of a tree, flush with the paving, nothing to stumble on"""
    for a,b_,c,d in((-.8,.8,-.8,-.7),(-.8,.8,.7,.8),(-.8,-.7,-.7,.7),(.7,.8,-.7,.7)): bx(B,SOL,a,b_,c,d,-.12,.035,PE,'xXyYZ',NO)
    for k in range(4 if B.pres else 2):
        h=.62-k*(.13 if B.pres else .26)
        for a,b_,c,d in((-h,h,-h,-h+.07),(-h,h,h-.07,h),(-h,-h+.07,-h,h),(h-.07,h,-h,h)): bx(B,SOL,a,b_,c,d,-.02,.028,PE,'Z',NO)
    B.loin or [B.barre(V3(s*.75,t*.75,.02),V3(s*.2,t*.2,.02),(0,0,1),.05,.03,PE,NO,False) for s in(-1,1) for t in(-1,1)];bx(B,SOL,-.7,.7,-.7,.7,-.12,.012,'ind_tf_terre' if 'ind_tf_terre' in MATV else W_,'Z')
def vuesol(B):
    """for the viewer only: grass, streets, paving seen from the sky"""
    import shapely as sh;G=PC.donnees();ro=sh.union_all([sh.LineString([p for p in P if math.hypot(*p)<190] ).buffer(3.) for P in PC.routes(G,150) if sum(math.hypot(*p)<190 for p in P)>1]);ru=sh.union_all([sh.LineString(P).buffer(w) for P,w in PC.RUES]);ba={n:sh.Polygon(PC.contour_b(n)) for n in PC.BAT};pi=sh.Polygon(PC.PISTE);im=sh.union_all([*ba.values(),pi]);pl=sh.union_all([sh.Polygon(PC.PLACE).buffer(2.),sh.union_all([ba[n].buffer(5.2) for n in ba if PC.BAT[n]['g']=='T']+[pi.buffer(3.)]).buffer(5.).buffer(-5.)]).difference(ru).difference(im);tr=sh.union_all([ru.buffer(1.7)]+[ba[n].buffer(3.) for n in ba if PC.BAT[n]['g']=='B']).difference(ru).difference(pl).difference(im).difference(ro)
    for g,m,t,z in((sh.box(-130,-110,130,110).difference(sh.union_all([ro,ru,pl,tr,im])),GZ,0,.0),(ro.union(ru).difference(im),'ind_beton_use',0,.01),(tr,PIE,0,.03),(pl,DL,0,.03)):
        for q in sh.get_parts(sh.constrained_delaunay_triangles(g)): quad(B,[(x,y,z) for x,y in list(q.exterior.coords)[:3]],(0,0,1),m,t,bute=False)
F29=dict(honneur=honneur,bois=bois,virage_o=virage,virage_e=virage,club=club,gymnase=gymnase,bar=barm,pelouse=pelouse)
K29=dict(cf_pubbas=lambda B:pubbas(B,0),cf_pubbas2=lambda B:pubbas(B,3),cf_rouleau=rouleau,cf_tondeuse=lambda B:tondeuse(B,0,0,0,0,RB),cf_mat=mat,cf_tableau=tableau,cf_grille=grille_e,cf_but=lambda B:but(B,0,0,0,0),cf_banc=KC_.banc_touche,cf_ballon=KC_.gros_ballon,cf_drapeaux=KC_.drapeaux,cf_grille_arbre=grille_arbre)
if __name__=='__main__':
    import traceback;v='vite' in _a
    for n in [a for a in _a[1:] if a!='vite'] or [*F29,'kit','sol']:
        try:
            P=Paquet()
            if n=='kit': [fab(P,k,f,4 if v else 12) for k,f in K29.items()];ecrit(P,'cf_kit')
            elif n=='sol': fab(P,'vuesol',vuesol,1);ecrit(P,'../essai/vuesol')
            else: fab(P,'entrepot_cf_'+n,F29[n],4 if v else 14);ecrit(P,'entrepot_cf_'+n)
        except Exception: print('RATE',n,traceback.format_exc()[-800:],flush=True)
