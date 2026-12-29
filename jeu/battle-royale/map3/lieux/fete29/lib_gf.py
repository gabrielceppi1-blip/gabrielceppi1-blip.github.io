"""lib_gf.py : matieres, enseignes et petits meubles du stade, au-dessus de lib_vt (copie du centre-ville)."""
import sys,lib_vt
from lib_vt import *
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/fete29/';CF='ind_signes_gf';_l='gf_lisse_arm.webp'
def _c(n,c,k,**q): MATV['ind_gf_'+n]=dict(couleur=c,rugosite=.85,metal=0.,verre=False,**q);COTE['ind_gf_'+n]=k;return 'ind_gf_'+n
EN={c:_c(c,'gf_%s_col.webp'%c,4.2) for c in('blanc','ciel','soleil','abricot')};GZ=_c('gazon','gf_gazon_col.webp',2.2,);PIS=_c('sciure','gf_sciure_col.webp',3.);BD=BC=_c('bcreme','gf_bcreme_col.webp',1.2,relief='gf_bois_nor.webp',rugosite_metal=_l);BR_,BT,BJ=[_c(k,'gf_%s_col.webp'%k,1.2,relief='gf_bois_nor.webp',rugosite_metal=_l) for k in('brouge','bturq','bjaune')];MIR=_c('miroir','gf_miroir_col.webp',2.)
for _k in(BC,BR_,BT,BJ): FIL[_k]='v'
MATV[CF]=dict(couleur='gf_signes_col.webp',rugosite=.8,metal=0.,verre=False);COTE[CF]=1.;base.SANS=tuple(base.SANS)+(CF,)
C_={'nom':(0,0,1024,112),**{s:(i%2*512,112+i//2*80,512,80) for i,s in enumerate(('cirque','hante','glaces','autos','gare','gaufre','jeux','manege'))},**{s:(i%4*256,432+i//4*64,256,64) for i,s in enumerate(('caisses','tir','peche','gaufres','barbe','loterie','direction','cantine','atelier','secours','chute','toboggan','sortie','prive','tasses','avions'))},**{s:(128*i,688,128,128) for i,s in enumerate(('etoile','roue','cheval','clown','cible','cornet','ballons','point'))},'fres0':(0,816,512,208),'fres1':(512,816,512,208),**{'af%d'%i:(160*i,1024,160,256) for i in range(6)}}
_g0=garde
def garde(s,P,h=1.05,t=JAUNE,z=None,bute=True,pas=1.,plinthe=True): return _g0(s,P,h,t,z,bute,min(pas,1.),plinthe)      # a post every metre at most
for _m in(kit_bf,lib_vt): _m.garde=garde
Kit.garde=garde
def volees(B,x0,x1,y0,ym,yn,zk,h,w=1.45,m=BB):
    """two flights and a landing that reaches the walls; the rail follows the steps on posts and turns at the landing"""
    marches(B,(x0,y0,zk),(0,1),ym-y0,h/2,w,m,m,plein=False,ep=.2);dalle_poly(B,rect(min(x0,x1)-w/2-.16,max(x0,x1)+w/2+.16,ym,yn+.06),zk+h/2,.2,(),m,EN['blanc']);marches(B,(x1,ym,zk+h/2),(0,-1),ym-y0,h/2,w,m,m,plein=False,ep=.2);xm=(x0+x1)/2;garde(B,[(xm-.05,y0+.1,zk+.1),(xm-.05,ym+.06,zk+h/2),(xm+.05,ym+.06,zk+h/2),(xm+.05,y0+.1,zk+h)],1.,BLEU,bute=False,plinthe=False)
lib_vt.volees=volees
def mur_m(B,p,q,z0,z1,m,T=(),ep=.16,g=0,mi=None,lint=True):
    """inner wall: 14 to 18 cm, smooth paint, every doorway with its frame"""
    ep=max(ep,.14);r=mur6(B,p,q,z0,z1,ep,m,mi or m,trous=list(T))
    if not B.loin:
        for t in T: [B.boite(r,*b_,-ep-.025,.025,PE,"xXyYzZ" if B.pres else "Zz",BL_) for b_ in((t[0]-.09,t[0]+.02,t[2],t[3]+.09),(t[1]-.02,t[1]+.09,t[2],t[3]+.09),(t[0]+.02,t[1]-.02,t[3]-.02,t[3]+.09))]
    return r
CR=dict(blanc=EN['blanc'],jaune=EN['soleil'],corail=EN['abricot'],bleu=EN['ciel'],menthe=EN['ciel'],rose=EN['blanc'])
def en(B,r,k,x,y,w,h=None,dz=.012):
    "the blurred sheet of the town is not used here: its posters become ours, its tags and cracks go"
    if k[0]=='a' and k[1:].isdigit(): ec(B,r,'af%d'%(int(k[1:])%6),x,y,min(w,1.15),dz=dz+.01)
lib_vt.en=en
def meuble(B,x,y,z,a,t,L=1.8,H=1.9,n=4,plein=1,prof=.4):
    """the club's trophy cabinet: glass doors, cups, balls and books"""
    r=sols(x,y,z,a);q=random.Random(int(x*31+y*7));bx(B,r,-L/2,L/2,.16,.2,0,H,W_,"yYXxZ");[bx(B,r,u,u+.05,-.2,.2,0,H,W_,"xXyYZ") for u in(-L/2,L/2-.05)];[bx(B,r,-L/2,L/2,-.2,.18,h,h+.04,W_,"yzZ") for h in(.45,.92,1.38,H-.04)];bx(B,r,-L/2+.03,L/2-.03,-.19,.18,0,.45,PE,"y",t);[bx(B,r,u-.03,u+.03,-.215,-.19,.2,.28,PE,"xXyYzZ",JAUNE) for u in(-.12,.12)];B.bloc(r,-L/2,L/2,-.2,.2,0,H,"xXyYZ");B.face(R(tuple(r.p(0,-.2,0)),tuple(r.x),(0,0,1)),[(-L/2+.05,.5),(L/2-.05,.5),(L/2-.05,H-.05),(-L/2+.05,H-.05)],VE)
    if B.pres:
        for h in(.49,.96,1.42):
            u=-L/2+.2
            while u<L/2-.18:
                k=q.random();p=tuple(r.p(u,0,h))
                if k<.45: B.tour(p,[(.07,0),(.07,.05),(.02,.08),(.02,.14),(.09,.24),(.10,.32),(.085,.32),(0,.2)],PE,9,JAUNE);u+=.3
                elif k<.6: ballon(B,p[0],p[1],p[2],.11);u+=.3
                else: [bx(B,r,u-.1+.045*j,u-.062+.045*j,-.1,.12,h,h+.22+.05*(j%3),PE,"xXyYZ",(ROUGE,BLEU,VERT,CREME,ORANGE)[(j+int(h*9))%5]) for j in range(5)];u+=.3
def gondole(B,x,y,z,a,t,L=2.4):
    """a rail of shirts"""
    r=sols(x,y,z,a);[(B.tube([r.p(s*L/2,0,0),r.p(s*L/2,0,1.62)],.025,PE,6,GRIS),B.tube([r.p(s*L/2,-.32,.03),r.p(s*L/2,.32,.03)],.025,PE,6,GRIS)) for s in(-1,1)];B.tube([r.p(-L/2,0,1.62),r.p(L/2,0,1.62)],.025,PE,6,GRIS);B.bloc(r,-L/2,L/2,-.25,.25,0,1.6,"xXyYZ");n=int(L/.16)
    if not B.loin: [bx(B,r,u-.03,u+.03,-.26,.26,.82,1.5,'ind_toile',"xXyYzZ",(BLEU,BL_,JAUNE,BLEU,VERT)[(i//3)%5]) for i,u in enumerate(np.linspace(-L/2+.14,L/2-.14,n if B.pres else 5))];[ec(B,R(tuple(r.p(s*(L/2-.09),0,0)),tuple(np.array(r.y)*s),(0,0,1)),'maillot%d'%(1 if s>0 else 2),0,1.18,.5,.74,.012) for s in(-1,1)]
def cartons(B,x,y,z,a,t): r=sols(x,y,z,a);[ballon(B,*r.p(u,v,h),.12) for u,v,h in((-.4,0,0),(-.15,.05,0),(.1,-.03,0),(.35,.04,0),(-.28,.02,.2),(-.03,0,.2),(.22,.02,.2))];B.bloc(r,-.5,.5,-.2,.2,0,.35,"xXyYZ")
TAILLE={**TAILLE,meuble:(.95,.24),gondole:(1.3,.4),cartons:(.6,.25)}
def ec(B,r,k,x,y,w,h=None,dz=.02):
    if k not in C_: return
    a,b_,cw,ch=C_[k];h=h or w*ch/cw
    if B.loin and w*h<2.5 or B.moyen and w*h<.3: return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/1280,(a+cw-1)/1024,(b_+ch-1)/1280;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],CF,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def enseigne(B,r,k,x,y,w,t=BLEU): h=w*C_[k][3]/C_[k][2];B.loin or B.boite(r,x-w/2-.06,x+w/2+.06,y-h/2-.06,y+h/2+.06,.02,.12,PE,"xXyYZ",t);ec(B,r,k,x,y,w,dz=.13)
def casier(B,x,y,z,a,t,n=5):
    """a changing room bench: a place per player, shirt on its hook, shelf, bench"""
    L=n*.72;r=sols(x,y,z,a);bx(B,r,-L/2,L/2,.26,.30,0,2.05,W_,"yYXxZ",0,True);bx(B,r,-L/2,L/2,-.2,.24,.40,.45,W_,"xXyYzZ",0,True);bx(B,r,-L/2,L/2,-.05,.26,1.78,1.82,PE,"xXyYzZ",t);f=R(tuple(r.p(0,.25,0)),tuple(r.x),(0,0,1))
    for i in range(n+1): bx(B,r,-L/2+i*.72-.015,-L/2+i*.72+.015,-.1,.26,.45,2.05,PE,"xXyZ",t)
    if B.pres: [ec(B,f,'maillot%d'%((i+int(abs(x)))%2*2),-L/2+.36+i*.72,1.32,.46,.7,.03) for i in range(n) if (i*7+int(x))%5]
def massage(B,x,y,z,a,t): r=sols(x,y,z,a);bx(B,r,-.95,.95,-.33,.33,.62,.74,'ind_toile',"xXyYzZ",t);bx(B,r,.62,.92,-.2,.2,.74,.82,'ind_toile',"xXyYZ",BL_);B.bloc(r,-.95,.95,-.33,.33,0,.74,"xXyYZ");[bx(B,r,u-.03,u+.03,v-.03,v+.03,0,.62,PE,"xXyY",GRIS) for u in(-.8,.8) for v in(-.26,.26)]
def frigo(B,x,y,z,a,t): r=sols(x,y,z,a);bx(B,r,-.7,.7,-.33,.33,0,2.0,PE,"xXYZ",t,True);bx(B,r,-.64,.64,.2,.24,.15,1.8,PE,"y",BL_);[bx(B,r,-.64,.64,-.2,.2,h,h+.02,PE,"yZ",GRIS) for h in(.15,.55,.95,1.35)];B.face(R(tuple(r.p(0,-.33,0)),tuple(r.x),(0,0,1)),[(-.66,.12),(.66,.12),(.66,1.8),(-.66,1.8)],VE);bx(B,r,-.7,.7,-.34,-.3,1.8,2.,PE,"yzZ",t);B.pres and [B.tour(tuple(r.p(-.55+i*.157,-.05,h+.02)),[(.045,0),(.045,.16),(.02,.22),(0,.23)],PE,6,(ROUGE,ORANGE,VERT,CIELP)[(i//2+int(h*5))%4]) for h in(.15,.55,.95,1.35) for i in range(8)]
def velo_(B,x,y,z,a,t): r=sols(x,y,z,a);bx(B,r,-.5,.5,-.06,.06,.0,.08,PE,"xXyYZ",SOMBRE);bx(B,r,-.05,.45,-.05,.05,.3,.5,PE,"xXyYzZ",t);bx(B,r,-.32,-.26,-.04,.04,.08,.85,PE,"xXyY",GRIS);bx(B,r,-.42,-.14,-.1,.1,.85,.93,PE,"xXyYzZ",NOIR);bx(B,r,.38,.44,-.04,.04,.08,1.1,PE,"xXyY",GRIS);bx(B,r,.3,.55,-.24,.24,1.08,1.13,PE,"xXyYzZ",NOIR);B.tube([r.p(.3,-.04,.4),r.p(.3,.04,.4)],.26,PE,12,t,True);B.bloc(r,-.5,.5,-.25,.25,0,1.1,"xXyYZ")
def muscu(B,x,y,z,a,t): r=sols(x,y,z,a);[bx(B,r,u-.04,u+.04,v-.04,v+.04,0,2.1,PE,"xXyYZ",t,True) for u in(-.55,.55) for v in(-.5,.5)];[bx(B,r,-.59,.59,v-.04,v+.04,2.02,2.1,PE,"yYzZ",t) for v in(-.5,.5)];bx(B,r,-.16,.16,-.9,.4,.40,.50,'ind_toile',"xXyYzZ",SOMBRE,True);B.tube([r.p(-.95,.05,1.05),r.p(.95,.05,1.05)],.02,PE,6,GRIS);[B.tube([r.p(s*.70,.05,1.05),r.p(s*.86,.05,1.05)],.22,PE,12,NOIR,True) for s in(-1,1)]
def bar(B,x,y,z,a,t,L=5.,k='gaufres'):
    """a real counter: tiled front, wooden top, taps, stools, fridges and shelves of bottles behind"""
    r=sols(x,y,z,a);f=R(tuple(r.p(0,-.35,0)),tuple(r.x),(0,0,1));bx(B,r,-L/2,L/2,-.35,.25,0,1.02,PE,"xXyY",t,True);bx(B,r,-L/2-.08,L/2+.08,-.48,.32,1.02,1.09,W_,"xXyYzZ");B.pres and [B.boite(f,-L/2+.1+i*.62,-L/2+.62+i*.62,.14,.9,0,.02,PE,"xXyYZ",BL_) for i in range(int((L-.1)/.62))];bx(B,r,-.6,.2,-.05,.05,1.09,1.42,PE,"xXyYZ",GRIS)
    B.pres and [B.tour(tuple(r.p(-L/2+.6+i*.95,-.95,0)),[(.2,0),(.2,.03),(.03,.05),(.03,.68),(.18,.7),(.18,.76),(0,.76)],PE,8,(ROUGE,JPALE,CIELP)[i%3]) for i in range(int(L/.95))];frigo(B,*r.p(-L/2+.75,1.55,0)[:2],z,a,t);bx(B,r,-L/2+1.6,L/2,1.3,1.85,0,.92,PE,"xXyY",BL_,True);bx(B,r,-L/2+1.58,L/2,1.26,1.85,.92,.96,W_,"xXyYZ");g=R(tuple(r.p(0,1.84,0)),tuple(r.x),(0,0,1))
    for h in(1.4,1.8): bx(B,r,-L/2+1.7,L/2-.1,1.6,1.84,h,h+.03,W_,"xXyzZ");B.pres and [B.tour(tuple(r.p(-L/2+1.85+i*.19,1.72,h+.03)),[(.045,0),(.045,.17),(.018,.23),(.018,.29),(0,.29)],PE,6,(VERT,ORANGE,BORDEAUX,JPALE,BL_)[(i*3+int(h*9))%5]) for i in range(int((L-2.)/.19)) if (i*5+int(h*3))%7]
    ec(B,g,k,L*.12,2.35,2.4)
def tatami(B,x0,x1,y0,y1,z,a,b_):
    n,m=round((x1-x0)/2),round((y1-y0)/2);[bx(B,SOL,x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n,y0+(y1-y0)*j/m,y0+(y1-y0)*(j+1)/m,z,z+.04,'ind_toile',"xXyYZ",a if 0<i<n-1 and 0<j<m-1 else b_) for i in range(n) for j in range(m)]
def ligne_(B,P,z,w=.1,t=BL_):
    for a,b_ in zip(P,P[1:]): L=math.dist(a,b_);e=((b_[0]-a[0])/L,(b_[1]-a[1])/L);n=(-e[1]*w/2,e[0]*w/2);quad(B,[(a[0]-n[0],a[1]-n[1],z),(b_[0]-n[0],b_[1]-n[1],z),(b_[0]+n[0],b_[1]+n[1],z),(a[0]+n[0],a[1]+n[1],z)],(0,0,1),PE,t)
arc_=lambda x,y,r,a0,a1,n=16:[(x+r*math.cos(math.radians(a0+(a1-a0)*i/n)),y+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def but(B,x,y,z,a,L=7.32,H=2.44,P=1.9):
    """a goal and its net"""
    r=sols(x,y,z,a);B.tube([r.p(-L/2,0,0),r.p(-L/2,0,H),r.p(L/2,0,H),r.p(L/2,0,0)],.06,PE,8,BL_);[B.bloc(r,u-.06,u+.06,-.06,.06,0,H,"xXyY") for u in(-L/2,L/2)];[B.tube([r.p(u,0,H),r.p(u,P*.45,H*.97),r.p(u,P,0),r.p(u,0,.02)],.025,PE,5,GRIS) for u in(-L/2,L/2)];B.tube([r.p(-L/2,P,.02),r.p(L/2,P,.02)],.025,PE,5,GRIS)
    if B.loin: return
    k=.32 if B.pres else .9;n=round(L/k);m=round(math.hypot(P*.55,H)/k);b0=lambda u,f:r.p(u,P*.45+P*.55*f,H*.97*(1-f)+.02)
    [B.tube([b0(-L/2+L*i/n,0),b0(-L/2+L*i/n,1)],.007,PE,3,BL_) for i in range(n+1)];[B.tube([b0(-L/2,j/m),b0(L/2,j/m)],.007,PE,3,BL_) for j in range(m+1)];[B.tube([r.p(-L/2+L*i/n,0,H),b0(-L/2+L*i/n,0)],.007,PE,3,BL_) for i in range(0,n+1,2)]
def ballon(B,x,y,z,r_): B.tour((x,y,z),[(0.001,0)]+[(r_*math.sin(math.pi*i/8),r_-r_*math.cos(math.pi*i/8)) for i in range(1,8)]+[(0,2*r_)],PE,10,BL_)
import vrais as VR
def ecrit(P,f): [q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**VR.MATT,**(sys.modules['facade'].MATN if 'facade' in sys.modules else {})});VR.finit(f)
