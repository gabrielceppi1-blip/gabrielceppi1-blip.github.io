"""lib_cf.py : matieres, enseignes et petits meubles du stade, au-dessus de lib_vt (copie du centre-ville)."""
import lib_vt
from lib_vt import *
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/stade/';CF='ind_signes_cf';_l='cf_lisse_arm.webp'
def _c(n,c,k,**q): MATV['ind_cf_'+n]=dict(couleur=c,rugosite=.85,metal=0.,verre=False,**q);COTE['ind_cf_'+n]=k;return 'ind_cf_'+n
EN={c:_c(c,'cf_%s_col.webp'%c,4.2) for c in('blanc','ciel','soleil','abricot')};GZ=_c('gazon','cf_gazon_col.webp',2.2,relief='cf_gazon_nor.webp',rugosite_metal=_l);PIS=_c('piste','cf_piste_col.webp',3.);BD=_c('bardage','cf_bardage_col.webp',2.,relief='cf_bardage_nor.webp',rugosite_metal=_l)
MATV[CF]=dict(couleur='cf_signes_col.webp',rugosite=.8,metal=0.,verre=False);COTE[CF]=1.;base.SANS=tuple(base.SANS)+(CF,)
C_={'stade':(0,0,1024,112),'honneur':(0,112,512,80),'kop':(512,112,512,80),'visiteurs':(0,192,512,80),'populaire':(512,192,512,80),**{s:(i%4*256,272+i//4*64,256,64) for i,s in enumerate(('guichets','buvette','vestiaires','boutique','secours','gymnase','dojo','formation','soins','foot5','guinguette','atelier'))},**{'pub%d'%i:(i%2*512,464+i//2*64,512,64) for i in range(6)},**{s:(128*i,656,128,128) for i,s in enumerate(('A','B','C','D','E','F','blason','blason2'))},'fresque':(0,784,1024,240),'ecran':(0,1024,448,256),'tactique':(448,1024,256,160),**{'maillot%d'%i:(448+64*i,1184,64,96) for i in range(4)},'derby':(704,1024,160,256),'gala':(864,1024,160,256)}
def ec(B,r,k,x,y,w,h=None,dz=.02):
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
def bar(B,x,y,z,a,t,L=5.,k='buvette'):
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
def ecrit(P,f): [q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV})
