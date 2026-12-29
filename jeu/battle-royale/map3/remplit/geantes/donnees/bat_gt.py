"""bat_gt.py [ainee cadette sol herbe] : les deux tours, le sol d un seul morceau -> pret/entrepot_gt_<nom>. Repere local : x vers le fond (u), y (v) ; la face d entree est x = -7,5 (W), la cage d escalier au fond, x 1 a 7,26, y -1,75 a 1,75. bash py.sh bat_gt.py [noms]"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/donnees')
from formes_gt import *
import plan_gt as PL
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/';FIL=base.FIL;E_=D+'../../'
def _m(n,c,k,fil=None,nor=None,rug=.9):
    m='ind_im_enduit_gt_'+n;q=nor or c;MATL[m]=dict(couleur='bo_%s_col.webp'%c,relief='bo_%s_nor.webp'%q,rugosite_metal='bo_%s_arm.webp'%q,rugosite=rug,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
BH,PIB,PLA,POU=_m('bh','bh',1.87,'u'),_m('pie','pie',2.),_m('pl','pl',1.5,'u',None,.6),_m('pou','pou',.8,'v');TOM='ind_im_enduit_gt_tomette';MATL[TOM]=dict(MATL[DAM],couleur='gt_tomette_col.webp');COTE[TOM]=3.2;COTE[DL]=1.5
PLAF='ind_im_enduit_gt_plaf';MATL[PLAF]=dict(couleur='bo_plafond_col.webp',relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.9,metal=0.,verre=False);COTE[PLAF]=2.;OV.PLAF=PLAF
X3,Y3=(1,0,0),(0,1,0);H,Z=PL.H,PL.Z;XS,XL,XM,XE,YS=1.,3.,5.52,7.26,1.75;OCRE=1;NU=FA.T_BLEU;ETG=(VE_,ROU,NU,DORE);ROUGE_,SAU,OCR=FA.ROUGE_B,'ind_im_sauge','ind_im_ocre'
bo=lambda B,r,*a,**k:FA._bo(B,r,*a,**k)
def mur2(B,p,q,z0,z1,m,T=(),ep=.14,m2=None,col=True,pas=2.4):
    """an inside wall seen from both sides, holes T=(a0,a1,z0,z1)"""
    if B.loin: return None
    r,L=FA.repere(p,q);rg=(z0,z0+1.62) if B.pres else (z0,);B.nappe(r,0,L,z0,z1,m,0,'plat',list(T),rangs=rg,pas=pas);m2!=0 and B.nappe(r,0,L,z0,z1,m2 or m,0,'plat',list(T),rangs=rg,pas=pas,dz=-ep,envers=True)
    if m2!=0: [B.tableau(r,*t,ep,m,0,False) for t in T]
    col and blocs(B,r,L,z0,z1,T,ep);return r
def pano(B,p,q,z0,z1,m,T=()): return mur2(B,p,q,z0,z1,m,T,m2=0,col=False)
def battant(B,r,a0,a1,y0,y1,t,ep=.14,ang=80,gauche=True,verre=False):
    """a real open leaf in its frame"""
    if B.loin: return
    for q in((a0-.08,a0,y0,y1+.08),(a1,a1+.08,y0,y1+.08),(a0,a1,y1,y1+.08)): bo(B,r,*q,-ep-.025,.025,PE,'xXyYzZ',t)
    w=a1-a0-.03;h=(r.a(a0+.02,y0+.015,-ep) if gauche else r.a(a1-.02,y0+.015,-ep)).ry(math.radians(ang if gauche else 180-ang));B.boite(h,0,w,0,y1-y0-.03,-.022,.022,PE,'xXyYzZ',t)
    if B.pres: [B.boite(h,.12,w-.12,a,b_,s*.022-(.012 if s<0 else 0),s*.022+(.012 if s>0 else 0),BH,'zZ',0) for a,b_ in((.2,.95),(1.12,y1-y0-.2)) for s in(-1,1)];[B.boite(h,w-.13,w-.05,.98,1.06,s*.05-.03,s*.05+.03,PE,'xXyYzZ',DORE) for s in(-1,1)]
CLA=FA.CLAIR
def fermee(B,r,a,y0,t,g=0,w=.92,h=2.14):
    """a closed flat door, painted"""
    if not B.pres: B.moyen and bo(B,r,a-w/2,a+w/2,y0,y0+h,0,.03,PE,'Z',t);return
    bo(B,r,a-w/2-.09,a+w/2+.09,y0,y0+h+.09,0,.05,PE,'xXYZ',CREM);bo(B,r,a-w/2,a+w/2,y0+.01,y0+h,.05,.065,PE,'Z',t);[bo(B,r,a-w/2+.13,a+w/2-.13,y0+u,y0+v,.065,.082,PE,'xXyYZ',t) for u,v in((.2,.92),(1.1,1.95))];s=1 if g else -1
    bo(B,r,a+s*(w/2-.11)-.03,a+s*(w/2-.11)+.03,y0+.98,y0+1.04,.065,.13,PE,'xXyYZ',DORE);bo(B,r,a-.015,a+.015,y0+1.5,y0+1.53,.082,.09,PE,'Z',DORE)
def carte(B,x0,x1,y0,y1,z,k,tourne=False):
    """a rug: a picture of the sheet, flat on the floor"""
    if B.loin: return
    a,b_,w,h=CEL[k];u0,v0,u1,v1=(a+3)/2048,(b_+3)/2048,(a+w-3)/2048,(b_+h-3)/2048;U=[(u0,v1),(u1,v1),(u1,v0),(u0,v0)];U=U[1:]+U[:1] if tourne else U;B.face(SOL,[(x0,y0,z+.012),(x1,y0,z+.012),(x1,y1,z+.012),(x0,y1,z+.012)],SL,0,uv=np.array(U))
def cadre_t(B,r,k,a,y,w,t=DORE):
    """a painting in its frame"""
    if B.loin: return
    h=w*CEL[k][3]/CEL[k][2];B.pres and bo(B,r,a-w/2-.05,a+w/2+.05,y-h/2-.05,y+h/2+.05,0,.03,t if isinstance(t,str) else PE,'xXyYZ',0 if isinstance(t,str) else t);u,v,cw,ch=CEL[k];B.face(r,[(a-w/2,y-h/2,.034),(a+w/2,y-h/2,.034),(a+w/2,y+h/2,.034),(a-w/2,y+h/2,.034)],SL,0,uv=np.array([((u+2)/2048,(v+ch-2)/2048),((u+cw-2)/2048,(v+ch-2)/2048),((u+cw-2)/2048,(v+2)/2048),((u+2)/2048,(v+2)/2048)]))
def plante(B,x,y,z,h=1.1,t=ROU):
    if B.loin: return
    B.tour((x,y,z),[(.13,0),(.19,.30),(.21,.30),(.21,.36),(.16,.36),(0,.33)],PE,9 if B.pres else 5,t);q=B.loc((x,y,z))
    for i in range(10 if B.pres else 4):
        g=2*math.pi*(i*.382)+q.uniform(-.2,.2);l=h*q.uniform(.55,.95);e=(.16+.26*(i%3)/2)*h;c,s=math.cos(g),math.sin(g);w=.085*h/1.1+.02;a,m,b_=np.array([x,y,z+.34]),np.array([x+c*e*.45,y+s*e*.45,z+.34+l*.72]),np.array([x+c*e,y+s*e,z+.34+l*(.9 if i%3 else .62)]);n=np.array([-s,c,0])*w
        for P in([a-n*.3,m-n,b_,m+n],[a+n*.3,m+n,b_,m-n]): B.face(SOL,P,PE,FA.T_VERTCL if i%3 else VE_)
def lampe_p(B,x,y,z,f=1.,port=6.5):
    """a square ceiling light"""
    if B.pres: bx(B,SOL,x-.17,x+.17,y-.17,y+.17,z-.07,z,PE,'xXyY',SOMBRE);bx(B,SOL,x-.15,x+.15,y-.15,y+.15,z-.075,z-.07,'ind_lampe','z')
    B.lampes.append((x,y,z-.4,(1.25*f,1.08*f,.80*f),port,False))
SOMBRE=OV.SOMBRE
def radiateur(B,r,a,y,w=1.):
    if B.pres: [bo(B,r,a-w/2+i*.1,a-w/2+i*.1+.075,y+.12,y+.68,.03,.13,PE,'xXYZ',CREM) for i in range(int(w/.1))];bo(B,r,a-w/2,a+w/2,y+.16,y+.2,.02,.1,PE,'YZ',CREM)
def velo(B,x,y,z,t=ROU):
    """a bicycle leaning on a wall, along x"""
    if not B.pres: B.moyen and bx(B,SOL,x-.8,x+.8,y-.02,y+.02,z+.2,z+.8,PE,'yY',t);return
    for u in(-.54,.54): B.tube([(x+u+.33*math.cos(i*math.pi/7),y,z+.34+.33*math.sin(i*math.pi/7)) for i in range(15)],.018,PE,4,SOMBRE);[B.barre((x+u-.31*math.cos(g),y,z+.34-.31*math.sin(g)),(x+u+.31*math.cos(g),y,z+.34+.31*math.sin(g)),Y3,.006,.006,PE,ACI,False) for g in(0.,1.05,2.1)]
    P=lambda a,b_:(x+a,y,z+b_)
    for a,b_ in(((-.54,.34),(-.08,.32)),((-.54,.34),(-.18,.78)),((-.08,.32),(-.2,.86)),((-.18,.76),(.36,.8)),((-.08,.32),(.36,.76)),((.54,.34),(.33,.95))): B.barre(P(*a),P(*b_),Y3,.03,.03,PE,t,False)
    bx(B,SOL,x-.33,x-.08,y-.06,y+.06,z+.86,z+.91,PE,'xXyYzZ',SOMBRE);B.barre((x+.33,y-.25,z+.97),(x+.33,y+.25,z+.97),Z3,.03,.03,PE,SOMBRE)
BOI=(OCRE,NU,ROU,CREM)
def objet(B,k,x,y,z,g=0):
    """one small thing under the painted number of a landing (x: against the wall behind, it looks to +x)"""
    if B.loin or not B.pres and k not in('plante','meuble','malle','cartons'): return
    if k=='plante': plante(B,x+.24,y,z,1.25,BOI[g%4])
    elif k=='meuble': bx(B,SOL,x,x+.3,y-.42,y+.42,z,z+.85,BH,'XyYZ',0,True);[bx(B,SOL,x+.3,x+.315,y-.39,y+.39,z+.06+.27*i,z+.29+.27*i,PLA,'XyYZz') for i in range(3)];B.tour((x+.15,y-.2,z+.85),[(.05,0),(.08,.12),(.03,.24),(.045,.28)],PE,8,NU);bx(B,SOL,x+.05,x+.25,y+.05,y+.32,z+.85,z+.89,PE,'XyYZ',ROU)
    elif k=='parapluies': B.tour((x+.2,y,z),[(.13,0),(.14,.52),(.12,.52),(.12,.04),(0,.04)],PE,10,VE_);[(B.barre((x+.2+.05*c,y+.05*s,z+.06),(x+.2+.1*c,y+.1*s,z+.82),X3,.035,.035,PE,t),B.tube([(x+.2+.1*c,y+.1*s,z+.82),(x+.2+.13*c,y+.1*s,z+.92),(x+.2+.18*c,y+.1*s,z+.9)],.012,POU,4)) for c,s,t in((1,0,SOMBRE),(-.6,.8,ROU),(-.4,-.9,NU))]
    elif k=='cartons': [bx(B,SOL,x+a,x+a+w,y+b_,y+b_+l,z+c,z+c+h,BH,'xXyYZ') for a,w,b_,l,c,h in((0,.42,-.45,.5,0,.36),(.02,.34,-.4,.4,.36,.28),(.03,.38,.1,.38,0,.3))];B.bloc(SOL,x,x+.42,y-.45,y+.48,z,z+.36)
    elif k=='chaise': [bx(B,SOL,x+.06+a,x+.1+a,y+b_,y+b_+.04,z,z+(.92 if a==0 else .44),POU,'xXyY') for a in(0,.36) for b_ in(-.2,.16)];bx(B,SOL,x+.05,x+.47,y-.21,y+.21,z+.44,z+.48,PE,'xXyYzZ',VE_);[bx(B,SOL,x+.065,x+.095,y-.17,y+.17,z+u,z+u+.09,POU,'xXyYzZ') for u in(.6,.8)];bx(B,SOL,x+.12,x+.4,y-.14,y+.1,z+.48,z+.51,PE,'xXyYZ',BLA)
    elif k=='trottinette': [B.tour((x+.12,y+u,z+.0),[(0,.0)],PE,4) for u in()];bx(B,SOL,x+.08,x+.2,y-.35,y+.32,z+.09,z+.12,PE,'xXyYzZ',NU);[bx(B,SOL,x+.12,x+.16,y+u-.08,y+u+.08,z,z+.16,PE,'xXyYZ',SOMBRE) for u in(-.38,.4)];B.barre((x+.14,y+.38,z+.12),(x+.1,y+.3,z+.95),X3,.035,.035,PE,ACI);B.barre((x-.0,y+.3,z+.95),(x+.3,y+.3,z+.95),Z3,.035,.035,PE,ROU)
    elif k=='lampadaire': B.tour((x+.22,y,z),[(.15,0),(.15,.03),(.02,.05),(.015,1.4),(.02,1.42)],PE,8,SOMBRE);B.tour((x+.22,y,z+1.38),[(.2,0),(.13,.26)],'ind_lampe',10)
    elif k=='malle': bx(B,SOL,x,x+.42,y-.42,y+.42,z,z+.4,PE,'xXyY',NU);bx(B,SOL,x-.0,x+.44,y-.44,y+.44,z+.4,z+.5,PE,'xXyYZ',NU);[bx(B,SOL,x+.42,x+.45,y+u-.03,y+u+.03,z,z+.5,POU,'XyYZ') for u in(-.25,.25)];bx(B,SOL,x+.08,x+.34,y-.2,y+.2,z+.5,z+.56,PE,'xXyYZ',OCRE);B.bloc(SOL,x,x+.44,y-.44,y+.44,z,z+.5)
OBJ_=('plante','meuble','parapluies','malle','chaise','cartons','plante','trottinette','lampadaire','meuble','plante','chaise','cartons','parapluies','malle')
def volee(B,xa,za,s,y0,y1,m):
    """one flight of 9 steps; s: +1 climbs to +x, -1 to -x"""
    w,Lg,h=y1-y0,XM-XL,H/2;r=R((xa,(y0+y1)/2,za),(s,0,0),(0,s,0));B.bute([r.p(-.02,-w/2,0),r.p(Lg,-w/2,h),r.p(Lg,w/2,h),r.p(-.02,w/2,0)]);B.bute([r.p(-.02,w/2,-.26),r.p(Lg,w/2,h-.26),r.p(Lg,-w/2,h-.26),r.p(-.02,-w/2,-.26)])
    if B.loin: return
    n=9
    if B.pres: [(B.face(r,[(Lg*i/n,w/2,h*i/n),(Lg*i/n,-w/2,h*i/n),(Lg*i/n,-w/2,h*(i+1)/n),(Lg*i/n,w/2,h*(i+1)/n)],PE,CREM),B.boite(r,Lg*i/n-.03,Lg*(i+1)/n+.01,-w/2,w/2,h*(i+1)/n-.045,h*(i+1)/n,m,'xZ')) for i in range(n)]
    else: B.face(r,[(0,-w/2,.05),(Lg,-w/2,h+.05),(Lg,w/2,h+.05),(0,w/2,.05)],m)
    B.face(r,[(0,w/2,-.2),(Lg,w/2,h-.2),(Lg,-w/2,h-.2),(0,-w/2,-.2)],PLAF);e=(w/2 if s*(y0+y1)<0 else -w/2)*1.;a,b_=r.p(-.02,e,-.03),r.p(Lg,e,h-.03);B.barre(a,b_,Z3,.05,.36,PE,VE_,True)      # limon du cote du vide
    up=lambda u,k:r.p(Lg*u,e,h*u+k);B.barre(up(0,.98),up(1,.98),Z3,.07,.05,POU,0,True);B.bute_barre(up(0,.95),up(1,.95),.05);B.bute_barre(up(0,.5),up(1,.5),.04)
    if B.pres: [B.barre(up(0,k),up(1,k),Z3,.025,.025,PE,VE_,False) for k in(.35,.66)];[B.barre(up(u,.1),up(u,.96),X3,.035,.035,PE,VE_,False) for u in(.02,.5,.98)]
def cage(B,N,sol_,g=0,st=None,porte=None):
    """the staircase from the hall to the roof: two flights a floor, a window and something else to see on every landing"""
    q=rect(XS,XE,-YS,YS)
    for k in range(N):
        z=Z(k);zm=z+H/2;volee(B,XL,z,1,-YS,-.1,BH if g else PIB);volee(B,XM,zm,-1,.1,YS,BH if g else PIB);B.bloc(SOL,XM,XE,-YS,YS,zm-.2,zm);B.bloc(SOL,XS-.14,XL,-YS,YS,z+H-.2,z+H)
        if B.loin: continue
        bx(B,SOL,XM,XE,-YS,YS,zm-.2,zm,sol_,'Z');bx(B,SOL,XM,XE,-YS,YS,zm-.2,zm,PLAF,'xz');bx(B,SOL,XS-.14,XL,-YS,YS,z+H-.2,z+H,sol_,'Z');bx(B,SOL,XS,XL,-YS,YS,z+H-.2,z+H,PLAF,'Xz')
        rN=pano(B,(XS,YS),(XE,YS),z,z+H,ENDUIT);rS=pano(B,(XE,-YS),(XS,-YS),z,z+H,ENDUIT);rE=pano(B,(XE,YS),(XE,-YS),zm-H/2 if k==0 else zm,zm+H if k<N-1 else z+H,ENDUIT,[(YS-.85,YS+.85,zm+.85,zm+2.35)] if k<N-1 else [(YS-.85,YS+.85,zm+.85,z+H-.12)]);c=ETG[k%4]
        if k in(0,porte): rW=None
        elif k<N-1:
            rW=pano(B,(XS,-YS),(XS,YS),z,z+H-.2,ENDUIT);[fermee(B,rW,a,z,ETG[(k+(a>2)+g)%4],a>2) for a in(.62,2.88)]
            B.pres and (carte(B,XS+.1,XS+.62,.9,1.5,z,'r%d'%((k+g)%4),True),objet(B,OBJ_[(k*1+g*4)%len(OBJ_)],XS,0.,z,k))
        else: rW=None
        if B.moyen: k and rW and lettre(B,rW,'n%d'%k,YS,z+1.95,.95,.02);continue
        if rW: lettre(B,rW,'n%d'%k,YS,z+1.95,.95,.02)
        else: lettre(B,rN,'n%d'%k,1.2,z+1.95,.8,.02)
        cd=ROU if g else VE_      # le bas des murs est peint et suit l escalier, avec un filet creme
        for r,a,b_,u,v in((rS,4.26,6.26,z,z),(rS,1.74,4.26,zm,z),(rS,0.,1.74,zm,zm),(rE,0.,.9,zm,zm),(rE,2.6,3.5,zm,zm),(rN,4.52,6.26,zm,zm),(rN,2.,4.52,z+H,zm),(rN,0.,2.,z,z),*(((rW,1.17,2.33,z,z),) if rW else ()),*(((rN,0.,2.,z+H,z+H),(rS,4.26,6.26,z+H,z+H)) if k==N-1 else ())): B.face(r,[(a,u,.01),(b_,v,.01),(b_,v+1.1,.01),(a,u+1.1,.01)],PE,cd);B.face(r,[(a,u+1.1,.014),(b_,v+1.1,.014),(b_,v+1.17,.014),(a,u+1.17,.014)],PE,CREM)
        lampe_p(B,2.,0.,z+H-.2,1.,6.);lampe_p(B,6.4,0.,zm+H-.2 if k<N-1 else z+H+.5,.8,5.5)
        i=(k+2*g)%6     # le palier du milieu
        if i in(0,3): radiateur(B,rE,YS,zm)
        if i==1: plante(B,6.95,1.4,zm,1.0,NU if g else ROU)
        if i in(2,5): cadre_t(B,rN if i==2 else rS,'t%d'%((k+g*3)%8),5.45 if i==2 else .85,zm+1.7,1.05,DORE if k%2 else SOMBRE)
        if i==4: bx(B,SOL,6.86,7.2,-.7,.7,zm+.40,zm+.46,PLA,'xXyYzZ');[bx(B,SOL,6.9,7.16,s*.55-.04,s*.55+.04,zm,zm+.40,PE,'xXyY',VE_) for s in(-1,1)];B.bloc(SOL,6.86,7.2,-.7,.7,zm,zm+.46)
        if i in(0,4): cadre_t(B,rS,'t%d'%((k+4+g)%8),.85,zm+1.7,.9,POU if 0 else VE_)
        if k==3: velo(B,2.02,1.45,z,ROU if k==3 else NU)
        if k%4==2: B.tour((XE-.14,-1.55,zm+.75),[(.0,0),(.075,.0),(.075,.42),(.03,.5),(.03,.56),(0,.56)],PE,8,ROU)
    zt=Z(N);B.dedans.append((XS,-YS,XE,YS,0.,zt+2.7));B.bute([(XL,-YS,zt),(XL,-.1,zt),(XL,-.1,zt+1.),(XL,-YS,zt+1.)]);B.bute([(XL,-YS,zt+1.),(XL,-.1,zt+1.),(XL,-.1,zt),(XL,-YS,zt)])
    if B.pres: B.barre((XL,-YS,zt+1.),(XL,-.1,zt+1.),Z3,.07,.05,POU,0,True);[B.barre((XL,-YS,zt+u),(XL,-.1,zt+u),Z3,.025,.025,PE,VE_,False) for u in(.3,.65)];[B.barre((XL,y,zt),(XL,y,zt+1.),X3,.035,.035,PE,VE_,False) for y in(-1.7,-.9,-.12)]
    for s in(-1,1): B.bloc(SOL,XS-.14,7.5,min(s*YS,s*1.99),max(s*YS,s*1.99),-.9,zt+2.7)
    [B.bloc(SOL,XS-.14,XS,-YS,YS,a,b_) for a,b_ in(((Z(1)-.2,Z(N-1)),) if porte is None else ((Z(1)-.2,Z(porte)),(Z(porte+1)-.2,Z(N-1))))]      # le mur des portes fermees
# ---------------------------------------------------------------- facades
def fen(B,r,h,st,num,ouv=False,simple=False):
    a,b_,c,d=h
    if B.loin: FA.vitre(B,r,a,b_,c,d,.02,num);return
    if B.moyen: FA.vitre(B,r,a,b_,c,d,.02,num);bo(B,r,a-.08,b_+.08,c-.12,c,0,.07,st['pierre'],'YZ');bo(B,r,a-.1,b_+.1,d,d+.22,0,.05,st['pierre'],'Z');return
    if not ouv and num[1]>3:      # haut perche : l essentiel seulement
        FA.vitre(B,r,a,b_,c,d,-.17,num);[bo(B,r,*q,-.17,-.12,PE,'Z',st['bois']) for q in(((a+b_)/2-.04,(a+b_)/2+.04,c,d),(a,b_,c+(d-c)*.64,c+(d-c)*.64+.07))];bo(B,r,a-.09,b_+.09,c-.13,c,-.02,.085,st['pierre'],'YZ');bo(B,r,a-.12,b_+.12,d,d+.24,-.02,.055,st['pierre'],'Z');return
    FA.vitre(B,r,a,b_,c,d,-.17,num,CLA if ouv else FA.PIECE);t=st['bois'];f='xXyYzZ' if ouv else 'Z';za,zb=-.2 if ouv else -.17,-.115
    for q in((a,a+.06,c,d),(b_-.06,b_,c,d),(a+.06,b_-.06,c,c+.07),(a+.06,b_-.06,d-.06,d),((a+b_)/2-.028,(a+b_)/2+.028,c+.07,d-.06),(a+.06,b_-.06,c+(d-c)*.64,c+(d-c)*.64+.05)): bo(B,r,*q,za,zb,PE,f,t)
    bo(B,r,a-.09,b_+.09,c-.13,c,-.02,.085,st['pierre'],'xXyYZ');simple or bo(B,r,a-.12,b_+.12,d,d+.24,-.02,.055,st['pierre'],'xXyYZ')
    if ouv: [B.bute_barre(r.p(a,c+(d-c)*k,-.1),r.p(b_,c+(d-c)*k,-.1),.05) for k in(.33,.7)]
def fac(B,R_,c,e0,Zs,C,st,larg=1.25,haut=1.95,appui=.72,spec={},trous=(),ouv=(),mi=ENDUIT,bas=0.,g=0,bars=True):
    """one side of a volume. C: middles of the bays in the frame of the tower; spec {floor:(C,larg,appui,haut)}; trous: doors (w0,w1,z0,z1); ouv: floors one walks in"""
    (p,q)=cotes(R_)[c];r,L=FA.repere(p,q);x0,x1,y0,y1=R_;s_={'S':lambda a:a-x0,'E':lambda a:a-y0,'N':lambda a:x1-a,'W':lambda a:y1-a}[c];W_=[]
    for i in range(len(Zs)-1):
        e=e0+i;C_,l,ap,h=spec.get(e,(C,larg,appui,haut));W_+=[((s_(a)-l/2,s_(a)+l/2,Zs[i]+ap,Zs[i]+ap+h),e,j,i) for j,a in enumerate(C_)]
    T_=[(min(s_(a),s_(b_)),max(s_(a),s_(b_)),u,v) for a,b_,u,v in trous];z0,z1=Zs[0]-bas,Zs[-1];ho=[w[0] for w in W_ if w[1] in ouv]
    if not B.pres: B.nappe(r,0,L,z0,z1,st['mur'],0,'plat',[] if B.loin else T_+ho,rangs=(z0,))
    else:           # un pan par groupe d etages aux memes fenetres : bien moins de triangles
        n=len(Zs)-1;k_=[id(spec.get(e0+i)) if e0+i in spec and (i==0 or spec.get(e0+i)!=spec.get(e0+i-1)) else (repr(spec.get(e0+i))) for i in range(n)];k_=[repr(spec.get(e0+i)) for i in range(n)];i=0
        while i<n:
            j=i+1
            while j<n and k_[j]==k_[i]: j+=1
            za,zb=(z0 if i==0 else Zs[i]),Zs[j];B.nappe(r,0,L,za,zb,st['mur'],0,'plat',[h for h in T_+[w[0] for w in W_] if za-.05<=h[2]<zb-.1],rangs=(za,));i=j
    if not B.loin: [B.tableau(r,*h,.24 if h in T_ or h in ho else .2,st['mur'],0,h[2]>z0+1.) for h in T_+(ho if B.moyen else [w[0] for w in W_])]
    if B.loin and (c=='E' or st['mur']==FA.PIERRE):      # de tres loin : une bande de vitres par travee
        for a in sorted({(round(w[0][0],2),round(w[0][1],2)) for w in W_}): k=[w for w in W_ if abs(w[0][0]-a[0])<.02];u,v=min(w[0][2] for w in k),max(w[0][3] for w in k);n_=g*37+k[0][2]*3;q=[(a[0],u,.02),(a[1],u,.02),(a[1],v,.02),(a[0],v,.02)];B.face(r,q,FA.PIECE,0,uv=np.array([(n_+.35,k[0][1]+1.15),(n_+.65,k[0][1]+1.15),(n_+.65,k[-1][1]+1.75),(n_+.35,k[-1][1]+1.75)]))
    else:
        for h,e,j,i in W_: fen(B,r,h,st,(g*37+j*3+e*5,e+1),e in ouv)
    blocs(B,r,L,z0,z1,T_+ho,.24)
    if not B.loin:
        for e in ouv:
            i=e-e0
            if 0<=i<len(Zs)-1: B.nappe(r,.24,L-.24,Zs[i],Zs[i+1]-.2,mi,0,'plat',[h for h in T_+ho if Zs[i]-.05<=h[2]<Zs[i+1]-.1],rangs=(Zs[i],Zs[i]+1.62),pas=2.4,dz=-.24,envers=True)
    return r,L,s_
def rebord(B,R_,z,m,trou=(XS-.14,7.6,-1.99,1.99),ep=.25,f='Z',mb=None,col=True):
    """a flat top (terrace, roof, floor) round the shaft"""
    x0,x1,y0,y1=R_;a,b_,c,d=trou;n=lambda u,v:max(1,round((v-u)/4.)) if B.pres else 1
    for q in((x0,a,y0,y1),(a,x1,d,y1),(a,x1,y0,c)):
        if q[1]-q[0]<.02 or q[3]-q[2]<.02: continue
        nx,ny=n(q[0],q[1]),n(q[2],q[3])
        for i in range(nx):
            for j in range(ny): k=(q[0]+(q[1]-q[0])*i/nx,q[0]+(q[1]-q[0])*(i+1)/nx,q[2]+(q[3]-q[2])*j/ny,q[2]+(q[3]-q[2])*(j+1)/ny);bx(B,SOL,*k,z-ep,z,m,f);mb and bx(B,SOL,*k,z-ep,z,mb,'z')
        col and B.bloc(SOL,*q,z-ep,z)
def parapet(B,R_,z,m,cap,T=(),h=1.,ep=.26,sauf='',capt=0):
    """a low wall with its stone cap round a roof; T: openings (side, w0, w1); sauf: sides left out"""
    x0,x1,y0,y1=R_
    for c,(p,q) in cotes(R_).items():
        if c in sauf: continue
        r,L=FA.repere(p,q);s_={'S':lambda a:a-x0,'E':lambda a:a-y0,'N':lambda a:x1-a,'W':lambda a:y1-a}[c];K=sorted(v for k,a,b_ in T if k==c for v in(s_(a),s_(b_)));K=[0.,*K,L]
        for a,b_ in zip(K[::2],K[1::2]):
            if b_-a<.05: continue
            if B.loin: bo(B,r,a,b_,z,z+h,-ep,0,m,'zZ');continue
            bo(B,r,a,b_,z,z+h,-ep,0,m,'xXzZ');bo(B,r,a-(0 if a else .05),b_+(.05 if b_==L else 0),z+h,z+h+.1,-ep-.05,.05,cap,'xXyYzZ' if B.pres else 'YzZ',capt);B.bloc(r,a,b_,z,z+h+.1,-ep,0)
def souche(B,x,y,z,m,cap,h=1.5,a=.6,b_=.42,n=2):
    bx(B,SOL,x-a,x+a,y-b_,y+b_,z,z+h,m,'xXyY',0,True);bx(B,SOL,x-a-.08,x+a+.08,y-b_-.08,y+b_+.08,z+h,z+h+.14,cap,'xXyYzZ')
    if B.pres: [B.tour((x+(i-(n-1)/2)*.55,y,z+h+.14),[(.14,0),(.12,.42),(.15,.46),(.10,.47),(0,.3)],PE,8,FA.T_BRUN) for i in range(n)]
def clim_t(B,x,y,z,w=1.6,l=1.1,h=1.15,t=FA.T_GRIS):
    """a ventilation block on its feet"""
    bx(B,SOL,x-w/2,x+w/2,y-l/2,y+l/2,z+.12,z+h,PE,'xXyYzZ',t,True)
    if B.pres: bx(B,SOL,x-w/2+.1,x+w/2-.1,y-l/2+.1,y+l/2-.1,z,z+.12,PE,'xXyY',SOMBRE);[B.tour((x+u,y,z+h),[(.36,0),(.36,.06),(.3,.07),(.1,.04),(0,.05)],PE,14,SOMBRE) for u in((-w/4,w/4) if w>1.5 else (0,))];[FA.grille(B,R((x,y+s*l/2,z+.32),(-s,0,0),Z3),0,0,w-.3,h-.55,t) for s in(-1,1)]
def porche(B,r,a0,a1,y,d,nom,t=VE_,m=PIE):
    """a glass canopy on two iron arms, the name of the tower above"""
    if B.loin: return
    Q=[r.p(a0,y,d),r.p(a1,y,d),r.p(a1,y+.28,.05),r.p(a0,y+.28,.05)];FA._tri(B,Q,CLA,0,(0,0,1));B.barre(r.p(a0-.04,y-.05,d),r.p(a1+.04,y-.05,d),Z3,.09,.2,PE,t,True);n=6
    if B.pres: [B.barre(r.p(a0+(a1-a0)*i/n,y-.02,d),r.p(a0+(a1-a0)*i/n,y+.26,.04),Z3,.05,.07,PE,t,False) for i in range(n+1)];[B.barre(r.p(a,y-.75,.06),r.p(a,y-.06,d-.25),Z3,.06,.06,PE,t,False) for a in(a0+.06,a1-.06)]
    lettre(B,r,nom,(a0+a1)/2,y+.56,4.6,d+.06);bo(B,r,(a0+a1)/2-2.38,(a0+a1)/2+2.38,y+.05,y+1.07,d-.03,d+.05,PE,'xXyYzZ',DORE)
def rez(B,R_,g,nom,sol_,st):
    """the ground floor: two doors, a hall, a room on the left, a room on the right"""
    x0,x1,y0,y1=R_;z=Z(0);zp=Z(1)-.2;i=(x0+.24,XS,y0+.24,y1-.24);yh=2.6
    if B.loin: return
    dalle_poly(B,rect(*i),z,.3,(),m=sol_,mb=PLAF);dalle_poly(B,rect(XS-.1,XE,-YS,YS),z,.3,(),m=sol_,mb=PLAF);dalle_poly(B,rect(*i),Z(1),.2,(),m=BB,mb=PLAF);B.dedans+=[(i[0],i[2],i[1],i[3],0.,Z(1))]
    T_=(2.3,3.6,z,z+2.3);dr=mur2(B,(i[0],yh+.14),(XS,yh+.14),z,zp,ENDUIT,[T_],.14,SAU if not g else OCR);ga=mur2(B,(XS,-yh-.14),(i[0],-yh-.14),z,zp,ENDUIT,[(8.26-3.6,8.26-2.3,z,z+2.3)],.14,OCR if not g else SAU)
    [pano(B,(XS-.02,a),(XS-.02,b_),z,zp,m) if 0 else mur2(B,(XS,b_),(XS,a),z,zp,m,(),.14,ENDUIT) for a,b_,m in((yh+.27,i[3],ENDUIT),(YS,yh+.16,ENDUIT),(-yh-.16,-YS,ENDUIT),(i[2],-yh-.27,ENDUIT))]
    battant(B,dr,*T_,VE_,.14,84,False);battant(B,ga,8.26-3.6,8.26-2.3,z,z+2.3,VE_,.14,84,True);bas_mur(B,(i[0],XS,-yh-.14,yh+.14),z,[(-8.,-7.,-1.8,1.8),(-4.96,-3.66,2.6,2.9),(-4.96,-3.66,-2.9,-2.6),(.9,1.1,-1.75,1.75)],VE_,1.1,CREM)
    if B.pres: lettre(B,dr,'gardien',1.45,z+1.95,.95,.02);lettre(B,ga,'linge' if not g else 'courrier',8.26-1.45,z+1.95,.95,.02)
    for x,y in((-4.9,0.),(-1.4,0.),(-3.2,5.7),(-3.2,-5.7)): lampe_p(B,x,y,zp,1.5,9.5)
    carte(B,-5.9,-2.6,-.9,.9,z,'r%d'%(1 if g else 0));plante(B,.62,2.25,z,1.35,ROU);plante(B,.62,-2.25,z,1.35,ROU);velo(B,4.2,1.42,z,NU if g else ROU)
    # la piece du gardien (y > 0) : boites aux lettres, comptoir, clefs, bureau
    rE=R((XS,i[3],z),(0,-1,0),Z3);rN=R((i[0],i[3],z),X3,Z3);rS=R((XS,i[2],z),(-1,0,0),Z3);rE2=R((XS,-yh-.28,z),(0,-1,0),Z3);cadre_t(B,rE,'boites',1.6,1.35,2.6,POU);cadre_t(B,rE,'clefs',4.6,1.6,1.5,POU);bx(B,SOL,.5,1.,3.4,8.6,z,z+.72,BH,'xyYZ',0,True)
    bx(B,SOL,-4.6,-2.3,6.0,6.62,z,z+1.0,PE,'xXyY',VE_,True);bx(B,SOL,-4.66,-2.24,5.94,6.7,z+1.,z+1.06,PLA,'xXyYzZ');B.pres and (bx(B,SOL,-4.2,-3.75,6.2,6.45,z+1.06,z+1.42,PE,'xXyYZ',SOMBRE),bx(B,SOL,-3.3,-2.9,6.1,6.4,z+1.06,z+1.09,PE,'xXyYZ',BLA),B.tour((-2.55,6.3,z+1.06),[(.08,0),(.02,.03),(.015,.3)],PE,8,DORE),B.tour((-2.55,6.3,z+1.32),[(.15,0),(.07,.15)],'ind_lampe',8))
    chaise_(B,-1.3,7.4,z,20);chaise_(B,-6.6,7.7,z,-60,ROU);cadre_t(B,rN,'t2',2.6,1.75,1.1,DORE);carte(B,-4.7,-2.2,7.0,8.5,z,'r2')
    # l autre piece : buanderie (ainee) ou courrier (cadette)
    if not g:
        for k in range(5):
            y=-3.4-k*.98;bx(B,SOL,.2,1.,y-.36,y+.36,z,z+.9,PE,'xyYZ',BLA,k==0)
            if B.pres: q=R((.2,y,z),(0,-1,0),Z3);B.tube([(.185,y+.23*math.cos(a),z+.45+.23*math.sin(a)) for a in np.linspace(0,2*math.pi,13)],.025,PE,4,ACI);bo(B,q,-.19,.19,.29,.62,.0,.006,FA.PIECE if 0 else 'ind_noir','Z');bo(B,q,-.3,.3,.76,.86,0,.012,PE,'xXyYZ',FA.T_BLEUCL)
        B.bloc(SOL,.2,.86,-7.8,-3.04,z,z+.9);bx(B,SOL,-5.6,-2.,-8.3,-7.6,z+.82,z+.88,PLA,'xXyYzZ',0,True);[bx(B,SOL,x-.05,x+.05,-8.2,-7.7,z,z+.82,POU,'xXyY') for x in(-5.5,-3.8,-2.1)]
        B.pres and [(bx(B,SOL,x-.24,x+.24,-8.15,-7.8,z+.88,z+1.12,BH,'xXyYZ'),bx(B,SOL,x-.2,x+.2,-8.1,-7.85,z+1.12,z+1.18,PE,'xXyYZ',t)) for x,t in((-5.,BLA),(-3.9,NU),(-2.8,CREM))];B.barre((-6.4,-4.4,z+2.2),(-1.6,-4.4,z+2.2),Z3,.03,.03,PE,ACI)
        if B.pres: [[B.face(SOL,P if s else P[::-1],PE,t) for s in(0,1)] for x,w,h,t in((-5.6,.9,1.0,BLA),(-4.3,.7,.8,NU),(-3.2,1.,1.1,CREM)) for P in([(x,-4.4,z+2.2-h),(x+w,-4.4,z+2.2-h),(x+w,-4.4,z+2.2),(x,-4.4,z+2.2)],)]
        cadre_t(B,rS,'t7',2.2,1.8,1.1,SOMBRE);radiateur(B,rS,6.2,0,1.2)
    else:
        for x,l in((-5.2,1.9),(-2.1,1.9)): bx(B,SOL,x-l/2,x+l/2,-8.7,-8.3,z,z+2.05,BH,'xXYz',0,True);[(bx(B,SOL,x-l/2+.05,x+l/2-.05,-8.32,-8.28,z+.1+u*.48,z+.5+u*.48,'ind_noir','Y'),B.pres and [bx(B,SOL,x-l/2+.12+v*.44,x-l/2+.44+v*.44,-8.28,-8.05,z+.1+u*.48,z+.1+u*.48+.2+.06*((u+v)%3),BH,'xXyYZ') for v in range(4) if (u+v)%3]) for u in range(4)]
        bx(B,SOL,-4.6,-1.8,-5.9,-5.0,z+.8,z+.87,PLA,'xXyYzZ',0,True);[bx(B,SOL,x-.05,x+.05,y-.05,y+.05,z,z+.8,POU,'xXyY') for x in(-4.5,-1.9) for y in(-5.8,-5.1)];B.bloc(SOL,-4.6,-1.8,-5.9,-5.,z,z+.8);cadre_t(B,rE2,'boites',3.,1.4,2.6,POU)
        B.pres and [bx(B,SOL,x,x+w,y,y+l,z+.87,z+.87+h,BH,'xXyYZ') for x,w,y,l,h in((-4.3,.5,-5.75,.4,.3),(-3.5,.35,-5.6,.35,.2),(-2.6,.6,-5.8,.5,.36))];radiateur(B,rE2,.7,0,.8)
def entree(B,r,s_,nom,z,st):
    """the two real doors side by side, their stone frame, the lanterns"""
    if B.loin: return
    a=s_(0.)
    for q in((a-1.85,a-1.6,z,z+2.75,0,.16),(a+1.6,a+1.85,z,z+2.75,0,.16),(a-.19,a+.19,z,z+2.3,0,.12),(a-1.95,a+1.95,z+2.42,z+2.8,0,.22)): bo(B,r,*q[:4],*q[4:],PIE,'xXyYZ')
    for s in(-1,1): h=(a+.2,a+1.55) if s>0 else (a-1.55,a-.2);battant(B,r,*h,z,z+2.3,VE_,.24,82,s<0);FA.lanterne_mur(B,r,a+s*2.35,z+1.75,1.)
    porche(B,r,a-2.6,a+2.6,z+2.95,1.5,nom)
def haut_porte(B,z,g):
    """the last landing: its wall, the open door of the flat"""
    r=mur2(B,(XS,-YS),(XS,YS),z,z+H-.2,ENDUIT,[(1.1,2.4,z,z+2.3)],.14,ENDUIT);r and battant(B,r,1.1,2.4,z,z+2.3,VE_ if g else ROU,.14,86,True);r and [bx(B,SOL,XS-.14,XS,min(s*YS,s*1.99),max(s*YS,s*1.99),z,z+H-.2,ENDUIT,'x') for s in(-1,1)]
def murs_cage(B,z0,z1,R_,mi=ENDUIT):
    """the outside of the shaft, seen from the rooms of the last floor"""
    if not B.loin: pano(B,(R_[1]-.24,1.99),(XS-.14,1.99),z0,z1,mi);pano(B,(XS-.14,-1.99),(R_[1]-.24,-1.99),z0,z1,mi)
def etagere(B,r,w,h,n,t=0):
    """shelves full of books against a wall"""
    bo(B,r,0,w,0,h,0,.03,BH,'Z');[bo(B,r,a,a+.04,0,h,0,.3,BH,'xXYZ') for a in(0,w-.04)]
    for i in range(n+1):
        y=(h-.04)*i/n;bo(B,r,.04,w-.04,y,y+.04,0,.3,BH,'yYZ')
        if i<n and B.pres: a,b_,cw,ch=CEL['livres'];e=min(.3,(h/n)-.1);o=.13*(i%3);u0,u1=(a+o*cw+4)/2048,(a+(o+.55)*cw)/2048;B.face(r,[(.06,y+.04,.24),(w-.3,y+.04,.24),(w-.3,y+.04+e,.24),(.06,y+.04+e,.24)],SL,0,uv=np.array([(u0,(b_+ch-3)/2048),(u1,(b_+ch-3)/2048),(u1,(b_+3)/2048),(u0,(b_+3)/2048)]));bo(B,r,.06,w-.3,y+.04,y+.04+e*.6,.05,.236,PE,'XY',CREM)
    B.bloc(r,0,w,0,h,0,.3)
def table_(B,x,y,z,L,l,h=.76):
    bx(B,SOL,x-L/2,x+L/2,y-l/2,y+l/2,z+h-.05,z+h,PLA,'xXyYzZ');bx(B,SOL,x-L/2+.08,x+L/2-.08,y-l/2+.08,y+l/2-.08,z+h-.13,z+h-.05,POU,'xXyY');[bx(B,SOL,x+s*(L/2-.1)-.04,x+s*(L/2-.1)+.04,y+q*(l/2-.1)-.04,y+q*(l/2-.1)+.04,z,z+h-.05,POU,'xXyY') for s in(-1,1) for q in(-1,1)];B.bloc(SOL,x-L/2,x+L/2,y-l/2,y+l/2,z,z+h)
def chaise_(B,x,y,z,a,t=VE_):
    r=sols(x,y,z,a);[B.boite(r,u-.02,u+.02,v-.02,v+.02,0,.44 if v<0 else .95,POU,'xXyYZ') for u in(-.19,.19) for v in(-.19,.19)];B.boite(r,-.22,.22,-.22,.22,.43,.48,PE,'xXyYzZ',t);B.pres and [B.boite(r,-.17,.17,.18,.205,k,k+.1,POU,'yYzZ') for k in(.6,.8)];B.bloc(r,-.21,.21,-.21,.21,0,.46)
def banquette(B,x,y,z,a,w_=1.9,t=NU):
    r=sols(x,y,z,a);b=lambda *q,f='xXyYZ',m=PE,t=t:B.boite(r,*q,m,f,t);b(-w_/2,w_/2,-.4,.4,.1,.26,m=POU,t=0,f='xXyY');[b(-w_/2+.14+(w_-.28)*i/2+.01,-w_/2+.14+(w_-.28)*(i+1)/2-.01,-.42,.2,.26,.45) for i in(0,1)];b(-w_/2,w_/2,.2,.42,.1,.86);[b(min(s*w_/2,s*(w_/2-.14)),max(s*w_/2,s*(w_/2-.14)),-.42,.3,.1,.62) for s in(-1,1)];B.bloc(r,-w_/2,w_/2,-.4,.4,0,.45);B.bloc(r,-w_/2,w_/2,.2,.42,0,.86)
exec(open(D+'donnees/tours_gt.txt',encoding='utf8').read())
exec(open(D+'donnees/deco_gt.py').read());exec(open(D+'donnees/ainee2.txt',encoding='utf8').read())
exec(open(D+'donnees/cadette2.txt',encoding='utf8').read());exec(open(D+'donnees/sol_gt.txt',encoding='utf8').read())
_h=herbe
def herbe(B): _h(B);[B.tube([PL.L(*PL.W(*a[:2]))+(a[2],),PL.L(*PL.W(*b_[:2]))+(b_[2],)],.05,PE,5,SOMBRE) for _,a,b_ in PL.TYRO]      # les cables, pour la visionneuse seulement
BX_={}
def avec(n,f):
    def g(B):
        f(B)
        if not B.pres: return
        if not BX_:
            for q in('manoir/pret/ml_kit_meubles',):
                for n_,a in json.load(open(E_+q+'.json'))['assets'].items(): P=a['parts']['near'];BX_[n_]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
        for b_,o,x,y,z,a in PL.DEDANS:
            if b_==n and o in BX_: m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g
import json;TOUS=dict(ainee=ainee,cadette=cadette,sol=sol)
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or [*TOUS,'herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+'entrepot_gt_'+n;fab(P_,'entrepot_gt_'+n,rentre(avec(n,TOUS.get(n,herbe))),2 if n=='herbe' else 8)
            MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{k:[sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']] for k,a in P_.assets.items()},'col',[a['col']['n'] for a in P_.assets.values()],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-900:],flush=True)
