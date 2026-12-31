"""bat_mr.py [jetee cabines phare secours sol kit herbe] : les 4 constructions de la plage, le pave de la promenade, le petit kit (barques retournees, parasol, transat) -> pret/entrepot_mr_<nom>, pret/mr_kit. Repere local de plan_mr.BAT. bash py.sh bat_mr.py …"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/plage/donnees')
from base_mr import *
import base_mr as BM,plan_mr as PL,json
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/plage/';E_='/tmp/claude-0/s/676820219990/scratchpad/equipes/';PY,DK=PL.PY,PL.DK
def mat(n,c,k,fil=None,nor='mr_pl_nor.webp',ar='mr_pl_arm.webp'):
    m='ind_im_enduit_mr_'+n;MATL[m]=dict(couleur=c+'_col.webp',relief=nor,rugosite_metal=ar,rugosite=.85,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
RB,RR,CV,BL=[mat(n,'mr_'+n,2.,'v') for n in('rb','rr','cv','bl')];EN=dict(nor='im_enduit_nor.webp',ar='im_enduit_arm.webp');CB,CG=mat('cb','mr_cb',3.,nor='im_enduit_nor.webp'),mat('cg','mr_cg',3.,**EN);TV=dict(nor='bo_tav_nor.webp',ar='bo_tav_arm.webp');TB,TR=mat('tb','mr_tb',2.4,**TV),mat('tr','mr_tr',2.4,**TV);PON=mat('po','mr_po',2.4,'v','mr_po_nor.webp','mr_pl_arm.webp')
_t=open(E_+'rue/donnees/base27.py',encoding='utf8').read();exec('def colimacon'+_t.split('\ndef colimacon')[1].split('\ndef marches')[0])
rad=math.radians;octo=PL.octo;BLEU=FA.T_BLEU
def garde_w(B,P,h=1.02,t=CREM,pas=2.):
    """a white wooden rail"""
    P=[u3(p) for p in P];up=u3((0,0,h))
    for a,b_ in zip(P,P[1:]):
        L=np.linalg.norm(b_-a)
        if L<.05: continue
        B.bute_barre(a+up,b_+up,.05);B.bute_barre(a+up*.5,b_+up*.5,.05);B.barre(a+up,b_+up,Z3,.15,.06,PE,t,False)
        if B.loin: continue
        k=max(1,round(L/pas));[B.barre(a+(b_-a)*i/k,a+(b_-a)*i/k+up,X3,.10,.10,PE,t,False) for i in range(k+1)];[B.barre(a+up*q,b_+up*q,Z3,.045,.09,PE,t,False) for q in((.2,.42,.64) if B.pres else (.42,))]
BM.garde_b=lambda B,P,h=1.,plein=False,t=0: garde_w(B,P,h)
def muret(B,x0,x1,y0,y1,h=.62,z=-1.): bx(B,SOL,x0,x1,y0,y1,z,h,PIB,'xXyY',0,True);bx(B,SOL,x0-.05,x1+.05,y0-.05,y1+.05,h,h+.1,PIE,'xXyYzZ' if not B.loin else 'Z')
def pilier_(B,x,y,h=1.5,a=.34): bx(B,SOL,x-a,x+a,y-a,y+a,-1.2,h,PIB,'xXyY',0,True);bx(B,SOL,x-a-.08,x+a+.08,y-a-.08,y+a+.08,h,h+.16,PIE,'xXyYzZ')
def bouee(B,r,x,y,z=.1,ra=.33,w=.075):
    if B.loin: return
    for k in range(8): B.tube([r.p(x+ra*math.cos(rad(45*k+45*i/3)),y+ra*math.sin(rad(45*k+45*i/3)),z) for i in range(4 if B.pres else 2)],w,PE,6 if B.pres else 4,ROU if k%2 else CREM)
def vant(B,r,x0,y0,w,h,m,z=.06):
    if B.loin: return
    FA_(B,r,x0,x0+w,y0,y0+h,z,z+.05,m,'xXyYZ')
    if B.pres: [FA_(B,r,*q,z+.05,z+.08,PE,'xXyYZ',CREM) for q in((x0,x0+w,y0,y0+.12),(x0,x0+w,y0+h-.12,y0+h),(x0,x0+.1,y0+.12,y0+h-.12),(x0+w-.1,x0+w,y0+.12,y0+h-.12),(x0+.1,x0+w-.1,y0+h*.45,y0+h*.45+.1))]
def anneau(B,ri,fo,z0,ep,m,mb,c=(0.,0.),n=24,ph=7.5,bord=None):
    """a floor with a round hole; fo(angle) = its outer edge"""
    G=[ph+360*i/n for i in range(n+1)];P=lambda g,r_,z:(c[0]+r_*math.cos(rad(g)),c[1]+r_*math.sin(rad(g)),z)
    for a,b_ in zip(G,G[1:]):
        o,o2=fo(a),fo(b_);mi_=lambda s:(ri+(o-ri)*s,ri+(o2-ri)*s)
        for s0,s1 in(((0,.5),(.5,1)) if B.pres and o-ri>2.5 else ((0,1),)): (i0,i1),(j0,j1)=mi_(s0),mi_(s1);quad(B,[P(a,i0,z0),P(a,j0,z0),P(b_,j1,z0),P(b_,i1,z0)],Z3,m,bute=True);B.loin or quad(B,[P(a,i0,z0-ep),P(a,j0,z0-ep),P(b_,j1,z0-ep),P(b_,i1,z0-ep)],(0,0,-1),mb,bute=True)
        g=rad((a+b_)/2);B.loin or quad(B,[P(a,ri,z0-ep),P(b_,ri,z0-ep),P(b_,ri,z0),P(a,ri,z0)],(-math.cos(g),-math.sin(g),0),mb)
# ---------------------------------------------------------------- 1. la jetee : 84 m de ponton sur pieux, palier et deux escaliers vers le sable, pavillon a huit cotes
def fond(y): v=1.9+y;return float(PL.sable(v)) if v>-62 else -5.4-(-62-v)*.075
def pieu(B,x,y,h=-.1,ra=.17,c=True):
    z=fond(y)-1.3;B.tube([(x,y,z),(x,y,h)],ra,POU,8 if B.pres else 5 if B.moyen else 4);c and B.bloc(SOL,x-ra,x+ra,y-ra,y+ra,z,h,'xXyY')
def jetee(B):
    K=dict(m=PON,mb=BH);[dalle_poly(B,rect(*q),DK,.16,(),pas=3.2,**K) for q in((-3.2,3.2,-38.,0.),(-5.6,5.6,-46.,-38.),(-3.2,3.2,-83.9,-46.))]
    for y in np.arange(-4.,-83.,-6.):
        lx=5.2 if -46<y<-38 else 2.75;[pieu(B,s*lx,y) for s in(-1,1)];ba(B,(-lx-.45,y,-.27),(lx+.45,y,-.27),.24,.3)
        if B.pres and fond(y)<-2.6: zb=max(fond(y),-5.4)+.5;[ba(B,(-lx*s,y+.2*s,zb),(lx*s,y+.2*s,-.5),.12,.18) for s in(-1,1)]
    for s in(-1,1):
        [pieu(B,s*5.2,y) for y in(-38.4,-45.6)];ba(B,(s*2.75,-83.9,-.24),(s*2.75,0,-.24),.2,.26)
        B.loin or [B.barre((s*x,y0,-.05),(s*x1,y1,-.05),Z3,.07,.26,PE,CREM,True) for x,y0,x1,y1 in((3.23,-38.,3.23,0.),(3.23,-83.9,3.23,-46.),(5.63,-46.,5.63,-38.))]
        garde_w(B,[(s*3.1,-.5,DK),(s*3.1,-38.05,DK),(s*3.85,-38.05,DK)]);garde_w(B,[(s*5.5,-38.05,DK),(s*5.5,-45.95,DK),(s*3.1,-45.95,DK),(s*3.1,-84.,DK)])
        zf=fond(-33.6)-.12;escal(B,(s*4.67,-33.6,zf),(0,-1),4.4,DK-zf,1.5,(1,1),CREM);r=R((s*5.42,-40.2,DK),(0,-s,0),Z3);bouee(B,r,0,.62,.02);r=R((s*3.1,-.5,DK),(-1,0,0),Z3)
        bx(B,SOL,s*3.1-.16,s*3.1+.16,-.55,-.23,DK-.1,1.5,PE,'xXyY',CREM,True);bx(B,SOL,s*3.1-.2,s*3.1+.2,-.59,-.19,1.5,1.6,PE,'xXyYzZ',BLEU)
    # l'enseigne a l'entree, sur deux mats
    if not B.loin: [B.barre((s*3.1,-.39,1.5),(s*3.1,-.39,3.9),X3,.14,.14,PE,CREM,True) for s in(-1,1)];B.barre((-3.3,-.39,3.95),(3.3,-.39,3.95),Z3,.14,.14,PE,CREM,True);ens(B,R((0,-.34,0),(-1,0,0),Z3),'nom',0,3.42,4.6);ens(B,R((0,-.46,0),(1,0,0),Z3),'nom',0,3.42,4.6)
    pavillon(B)
def pavillon(B):
    C=(0.,PY);A=octo(5.4,C);dalle_poly(B,octo(8.2,C),DK,.2,(),pas=3.2,m=PON,mb=BH);[pieu(B,x,y,-.12,.2) for x,y in octo(7.6,C)+([] if B.loin else octo(4.2,C))]
    O=octo(8.28,C);G=octo(8.05,C);V=octo(6.72,C)
    for k in range(8):
        B.loin or B.barre((*O[k],-.07),(*O[(k+1)%8],-.07),Z3,.08,.3,PE,CREM,True);ba(B,(*octo(7.6,C)[k],-.3),(*octo(7.6,C)[(k+1)%8],-.3),.22,.28);k==2 or garde_w(B,[(*G[k],DK),(*G[(k+1)%8],DK)])
        x,y=V[k];B.barre((x,y,DK),(x,y,3.34),X3,.2,.2,PE,CREM,False);B.bloc(SOL,x-.1,x+.1,y-.1,y+.1,DK,3.34,'xXyY')
        if B.pres:
            for q in(V[(k+1)%8],V[k-1]): e=N3(u3((q[0]-x,q[1]-y,0)));B.barre(u3((x,y,2.6)),u3((x,y,3.3))+e*.75,N3(np.cross(e,Z3)),.08,.1,PE,CREM,False)
        p,q=A[k],A[(k+1)%8];L=math.dist(p,q);T=[(L/2-.95,L/2+.95,DK,DK+2.45)] if k%2==0 else [(L/2-1.45,L/2+1.45,DK+.95,DK+2.5)] if k!=5 else []
        r,L=mur_p(B,p,q,DK-.06,3.33,CV,T,.18,CV)
        if B.loin: [FA.vitre(B,r,*t,.03,(k,0)) for t in T];continue
        B.barre((*p,DK),(*p,3.33),X3,.26,.26,PE,CREM,False)
        if k%2: FA_(B,r,.13,L-.13,DK,DK+.8,0,.05,BL,'yYZ');FA_(B,r,.13,L-.13,DK+.8,DK+.88,0,.1,PE,'yYZ',CREM);T and (verr(B,r,T[0],k,CREM,None),cad(B,r,T[0],.13,-.05,.07,CREM))
        else: cad(B,r,T[0],.14,-.19,.07,CREM);[vant(B,r,x,DK+.04,.92,2.36,BL) for x in(T[0][0]-1.09,T[0][1]+.17)];ens(B,r,'cafe',L/2,2.93,3.1,.02);lampion(B,r,.42,1.75)
    f8=lambda g:6.95/math.cos(rad((g+22.5)%45-22.5));anneau(B,2.32,f8,3.6,.24,PON,CV,C);T_=octo(7.0,C);H_=octo(6.82,C)
    for k in range(8):
        p,q=T_[k],T_[(k+1)%8];B.barre((*p,3.46),(*q,3.46),Z3,.08,.34,PE,CREM,True);garde_w(B,[(*H_[k],3.6),(*H_[(k+1)%8],3.6)])
        if not B.loin: r,L=FA.repere(p,q);r=r.a(0,0,.03);FA_(B,r,.0,L,3.13,3.34,-.03,.0,RR,'zZ')      # le lambrequin raye
    r,L=FA.repere(octo(6.92,C)[2],octo(6.92,C)[3]);ens(B,r,'nom',L/2,4.12,4.4,.04);s=100
    B.loin or (colimacon(B,C,.2,2.2,[(s,DK),(s+290,3.6),(s+360,3.6)],m=PLA,mb=BH,noyau=(DK,4.75),marche=.17,tn=CREM),garde_w(B,[(2.13*math.cos(rad(g)),PY+2.13*math.sin(rad(g)),DK+(3.6-DK)*(g-s)/290) for g in np.linspace(s+75,s+286,13)],.98,CREM,1.),garde_w(B,[(2.31*math.cos(rad(g)),PY+2.31*math.sin(rad(g)),3.6) for g in np.linspace(s+2,s+288,15)],1.02,CREM,1.))
    if B.loin: B.bloc(SOL,-.2,.2,PY-.2,PY+.2,DK,4.7)
    # en haut : le kiosque et son toit pointu
    M_=octo(4.3,C);E=octo(4.95,C)
    for k in range(8):
        x,y=M_[k];x1,y1=M_[(k+1)%8];B.barre((x,y,3.6),(x,y,6.4),X3,.2,.2,PE,CREM,False);B.bloc(SOL,x-.1,x+.1,y-.1,y+.1,3.6,6.4,'xXyY')
        if B.loin: continue
        B.barre((x,y,6.25),(x1,y1,6.25),Z3,.18,.28,PE,CREM,False);r,L=FA.repere(E[k],E[(k+1)%8]);FA_(B,r,0,L,5.95,6.38,0,.03,RB,'zZ')
        if B.pres:
            for q in(M_[(k+1)%8],M_[k-1]): e=N3(u3((q[0]-x,q[1]-y,0)));B.barre(u3((x,y,5.5)),u3((x,y,6.2))+e*.7,N3(np.cross(e,Z3)),.08,.1,PE,CREM,False)
    B.loin or FA._tri(B,[(x,y,6.38) for x,y in E[::-1]],CV,0,(0,0,-1));N_=[(5.25,6.36),(3.1,7.5),(1.35,9.3),(0.,11.3)]
    for (a0,z0),(a1,z1) in zip(N_,N_[1:]):
        P,Q=octo(a0,C),octo(a1,C)
        for k in range(8):
            j=(k+1)%8;n=rad(45*k);n=np.array([math.cos(n)*(z1-z0),math.sin(n)*(z1-z0),a0-a1]);F=[(*P[k],z0),(*P[j],z0),(*Q[j],z1),(*Q[k],z1)];F=F if a1 else F[:3];FA._tri(B,F,TB,0,n);B.bute(F);B.loin or B.barre(u3(F[0])+(0,0,.02),u3((*Q[k],z1))+(0,0,.02),Z3,.12,.08,PE,CREM,False)
    B.loin or [B.barre((*octo(5.25,C)[k],6.33),(*octo(5.25,C)[(k+1)%8],6.33),Z3,.07,.2,PE,CREM,True) for k in range(8)];B.tour((0,PY,11.15),[(.14,0),(.24,.22),(.1,.45),(.04,.6),(.03,2.1),(0,2.2)],PE,8 if B.pres else 5,ROU)
    if B.loin: return
    B.dedans.append((-5.1,PY-5.1,5.1,PY+5.1,DK,3.2));[lampe(B,x,PY+y,3.3,1.5,9.) for x,y in((3.7,.2),(-3.7,.2),(0,-3.8))];lampe(B,0,PY,6.36,1.3,9.)
    # le comptoir et son etagere, contre le mur sans fenetre
    r,L=FA.repere(A[5],A[6]);r=r.a(0,DK,0);FA_(B,r,.75,L-.75,0,1.,-2.05,-1.5,BL,'xXyYzZ');FA_(B,r,.65,L-.65,1.,1.07,-2.17,-1.4,PLA,'xXyYzZ');B.bloc(r,.7,L-.7,0,1.06,-2.1,-1.45);FA_(B,r,.6,L-.6,0,.9,-.62,-.2,CV,'xXyYzZ');FA_(B,r,.55,L-.55,.9,.96,-.68,-.18,PLA,'xXyYzZ');B.bloc(r,.6,L-.6,0,.95,-.66,-.2)
    for y in(1.45,1.95): FA_(B,r,.8,L-.8,y,y+.05,-.5,-.18,PLA,'xXyYzZ');B.pres and [B.tour(r.p(1.+.3*i,y+.05,-.34),[(.05,0),(.055,.02),(.055,.16),(.02,.22),(.02,.28),(0,.28)] if (i+int(y*2))%3 else [(.0,0),(.05,0),(.06,.11),(.045,.11),(0,.03)],PE,6,(BLEU,CREM,ROU)[i%3]) for i in range(9)]
# ---------------------------------------------------------------- 2. les 12 cabines rayees, quatre ouvertes
def cabines(B):
    dalle_poly(B,rect(-14.9,14.9,-1.9,1.6),.25,.4,(),pas=3.,m=PON,mb=BH);B.barre((-14.9,-1.93,.17),(14.9,-1.93,.17),Z3,.05,.16,PE,CREM,True);z0,z1,w=.25,2.62,1.1;ya,yb=-.8,1.4
    for i in range(12):
        x=(i-5.5)*2.44;m,mt=(RB,TB) if i%2==0 else (RR,TR);o=i in(1,4,7,10) and not B.loin;r,L=mur_p(B,(x-w,ya),(x+w,ya),z0,z1,m,[(.5,1.7,z0,z0+2.25)] if o else (),.08,CV if o else None)
        for p,q in(((x+w,ya),(x+w,yb)),((x+w,yb),(x-w,yb)),((x-w,yb),(x-w,ya))): B.loin and p[1]!=q[1] and i not in(0,11) or mur_p(B,p,q,z0,z1,m if p[1]==q[1] else CV,(),.08,CV if o else None)
        h=.86;rb_=FA.repere((x+w,yb),(x-w,yb))[0]
        for f in(r,rb_): Q=[(0,z1,0),(L,z1,0),(L/2,z1+h,0)];B.face(f,Q,m);B.bute([f.p(*q) for q in Q])
        ze,zt=z1-.08,z1+h+.03;y0,y1=ya-.34,yb+.1
        for s in(-1,1): a,b_,c,d=(x+s*(w+.1),y1,ze),(x+s*(w+.1),y0,ze),(x,y0,zt),(x,y1,zt);pan_ard(B,*((a,b_,c,d) if s<0 else (b_,a,d,c)),(),CV,.05,mt);B.loin or [B.barre((x+s*(w+.1),y,ze-.02),(x,y,zt-.02),(0,1,0),.05,.13,PE,CREM,True) for y in((y0,y1) if B.pres else (y0,))]
        if B.loin: FA_(B,r,.6,1.6,z0,z0+2.,0,.03,PE,'Z',CREM);continue
        [FA_(B,r,k-.05,k+.05,z0,z1+.02,0,.03,PE,'xXZ',CREM) for k in(.05,L-.05)]
        lettre(B,r,'n%d'%(i+1),L/2,z1+.30,.40,.04)
        if o:
            cad(B,r,(.5,1.7,z0,z0+2.25),.07,-.09,.05,CREM);[vant(B,r,q,z0+.03,.35,2.17,CV,.03) for q in(.06,1.79)];bx(B,SOL,x-.98,x+.98,yb-.5,yb-.1,z0+.42,z0+.48,PLA,'xXyYzZ');[bx(B,SOL,x+q-.03,x+q+.03,yb-.45,yb-.12,z0,z0+.42,PE,'xXyY',CREM) for q in(-.8,.8)];B.bloc(SOL,x-.98,x+.98,yb-.5,yb-.1,z0,z0+.48)
            B.dedans.append((x-1.3,ya-.3,x+1.3,yb+.3,z0,z1));B.lampes.append((x,ya+.5,2.2,(1.1,1.,.85),4.,False));B.pres and [bx(B,SOL,x-.7,x+.7,yb-.12,yb-.08,1.75,1.85,PE,'xXyYzZ',BLEU if i%2==0 else ROU)]
        else: vant(B,r,.62,z0+.03,.96,2.13,CV,.0);cad(B,r,(.60,1.60,z0,z0+2.17),.07,0,.05,CREM);B.pres and B.tour(r.p(1.48,z0+1.,.06),[(.03,0),(.035,.03),(0,.05)],PE,6,JAUNE)
# ---------------------------------------------------------------- 3. le phare : 22 m, cinq anneaux rouges et blancs, escalier rond, galerie, lanterne ; la maison du gardien
def phare(B):
    n=24;F=.15;zv=15.8;Ri=2.6;rf=lambda z:3.9-(z-.3)*.95/15.1;P=lambda i,R_,z:(R_*math.cos(2*math.pi*i/n),R_*math.sin(2*math.pi*i/n),z);H=[(315,F),(635,4.06),(675,4.06),(995,7.97),(1035,7.97),(1355,11.88),(1395,11.88),(1715,zv),(1855,zv)];hz=lambda g:float(np.interp(g,[a for a,_ in H],[z for _,z in H]))
    T={i:[(F,2.55)] for i in(17,18,11,12)};W_=[]
    if not B.loin:
        for i in(23,20,8,4):
            g=15*i+7.5;g=g if g>=315 else g+360
            for k in range(4):
                z=hz(g+360*k)+1.
                if 3.2<z<13.7: T.setdefault(i,[]).append((z,z+1.35));W_.append((i,z,z+1.35))
    BA=[(-.4,1.15,PIB)]+[(1.15+k*2.86,1.15+(k+1)*2.86,CG if k%2==0 else CB) for k in range(5)]
    def tube(Rf,bandes,s):
        for a,b_,m in bandes:
            for i in range(0,n,2 if B.loin else 1):
                j=i+(2 if B.loin else 1);y=a
                for y0,y1 in sorted(t for t in T.get(i,[]) if t[1]>a and t[0]<b_ and not B.loin)+[(b_,b_)]:
                    y0=max(y0,a);y1=min(y1,b_)
                    if y0-y>.01:
                        Q=[P(i,Rf(y),y),P(j,Rf(y),y),P(j,Rf(y0),y0),P(i,Rf(y0),y0)];g=[2*math.pi*k/n for k in(i,j,j,i)];q=COTE.get(m,1);U=np.array([(a_*3.4/q,-v[2]/q) for a_,v in zip(g,Q)]);N=np.array([(s*math.cos(a_),s*math.sin(a_),0.) for a_ in g]);o=[0,1,2,3] if s>0 else [3,2,1,0];B.tri(m,np.array(Q)[o],N[o],U[o],0);B.bute([Q[k] for k in o])
                    y=y1
    tube(rf,BA,1)
    for z,e,h in((1.1,.09,.16),(15.35,.12,.2)): B.tour((0,0,z),[(rf(z)-.02,0),(rf(z)+e,0),(rf(z)+e,h),(rf(z)-.05,h+.03)],PIE,n if not B.loin else 12)
    # la galerie et ses consoles
    anneau(B,2.55 if not B.loin else 0.,lambda g:4.55,zv,.2,DL,CB,n=n,ph=0.)
    B.tour((0,0,15.45),[(rf(15.45),0),(3.35,.12),(3.75,.15)],PE,n if not B.loin else 12,CREM);B.tour((0,0,zv-.24),[(4.5,0),(4.62,0),(4.62,.26),(4.5,.26)],PE,n if not B.loin else 12,ROU);garde_w(B,[P(i,4.42,zv) for i in range(0,25,1 if B.pres else 2)],1.05,CREM,1.4)
    B.pres and [B.barre(P(i,2.98,14.7),P(i,4.3,zv-.22),(-math.sin(2*math.pi*i/n),math.cos(2*math.pi*i/n),0),.12,.16,PE,CREM,True) for i in range(0,n,2)]
    # la lanterne : verre, montants, coupole rouge
    ou=(23,0,20,21)
    for i in range(n):
        p,q=P(i,2.95,0)[:2],P((i+1)%n,2.95,0)[:2];r,L=FA.repere(p,q)
        if B.loin: i%2 or FA.vitre(B,FA.repere(p,P((i+2)%n,2.95,0)[:2])[0],0,2*L,zv+.5,zv+2.55,0,(i,0));continue
        if i not in ou: FA_(B,r,0,L,zv,zv+.6,-.12,0,PE,'zZ',CREM);FA_(B,r,0,L,zv+.6,zv+.67,-.16,.05,PE,'yYzZ',ROU);FA.vitre(B,r,0,L,zv+.67,zv+2.45,-.06,(i,0),FA.CLAIR);B.bloc(r,0,L,zv,zv+.67,-.12,0)
        (i%2==0 or i in(23,1)) and i!=0 and B.barre((*p,zv),(*p,zv+2.6),X3,.09,.09,PE,CREM,False);FA_(B,r,0,L,zv+2.45,zv+2.75,-.12,.02,PE,'yYzZ',CREM)
    D_=[(2.9,-.02),(3.4,-.1),(3.4,.04),(3.0,.35),(2.2,1.05),(1.2,1.6),(.45,1.8),(.45,2.15),(.62,2.2),(.55,2.5),(.2,2.75),(.05,2.9),(.03,4.1),(0,4.15)];B.tour((0,0,zv+2.7),D_ if not B.loin else D_[1:7]+[(0,2.6)],PE,n if not B.loin else 10,ROU);B.bute([(2.9*math.cos(a),2.9*math.sin(a),zv+2.75) for a in np.linspace(0,2*math.pi,9)[:-1]])
    B.bloc(SOL,-.4,.4,-.4,.4,zv+.9,zv+2.4,'xXyY')
    if not B.loin:
        FA._tri(B,[P(i,2.92,zv+2.68) for i in range(n)][::-1],CB,0,(0,0,-1));B.tour((0,0,zv+.95),[(0,0),(.42,0),(.46,.1),(.3,.14)],PE,12,ROU);B.tour((0,0,zv+1.09),[(.3,0),(.46,.25),(.52,.55),(.46,.85),(.3,1.1)],'ind_lampe',12);B.tour((0,0,zv+2.19),[(.3,0),(.46,.04),(.42,.14),(0,.3)],PE,12,ROU);B.lampes.append((0,0,zv+1.7,(1.6,1.35,.95),9.,False))
        # dedans : mur creme, escalier rond, ebrasements
        tube(lambda z:Ri,[(F,5.,CB),(5.,10.,CB),(10.,zv-.2,CB)],-1);dalle_poly(B,[P(i,2.7,0)[:2] for i in range(n)],F,.2,(),m=DL,mb=PIB);colimacon(B,(0,0),.3,2.54,H,m=PLA,mb=CB,noyau=(F,zv+.95),marche=.17,tn=CREM);garde_w(B,[(q*math.cos(rad(53)),q*math.sin(rad(53)),zv) for q in(.36,2.5)]);B.dedans.append((-2.7,-2.7,2.7,2.7,F,zv));[B.lampes.append((1.9*math.cos(rad(g)),1.9*math.sin(rad(g)),z,(.9,.78,.6),5.5,False)) for g,z in((200,2.3),(300,6.2),(120,8.2),(300,10.2),(60,12.4),(300,14.3))]
        for i,j,a,b_ in[(17,19,F,2.55),(11,13,F,2.55)]+[(i,i+1,a,b_) for i,a,b_ in W_]:
            for k,s in((i,1),(j,-1)): g=2*math.pi*k/n;quad(B,[P(k,Ri,a),P(k,rf(a),a),P(k,rf(b_),b_),P(k,Ri,b_)],(-s*math.sin(g),s*math.cos(g),0),CB,bute=True)
            for k in range(i,j): quad(B,[P(k,Ri,b_),P(k,rf(b_),b_),P(k+1,rf(b_),b_),P(k+1,Ri,b_)],(0,0,-1),CB,bute=True);quad(B,[P(k,Ri,a+.004),P(k,rf(a),a+.004),P(k+1,rf(a),a+.004),P(k+1,Ri,a+.004)],Z3,PIE if a>1 else DL,bute=True)
        for i,a,b_ in W_:
            R_=(rf(b_)+Ri)/2;r,L=FA.repere(P(i,R_,0)[:2],P((i+1)%n,R_,0)[:2]);verr(B,r.a(0,0,.13),(0,L,a,b_),i,CREM,None);R_=rf(b_)+.0;r,L=FA.repere(P(i,R_,0)[:2],P((i+1)%n,R_,0)[:2]);FA_(B,r,-.08,L+.08,a-.12,a,-.02,.16,PIE,'xXyYZ')
        R_=rf(2.55);r=FA.repere(P(17,R_,0)[:2],P(19,R_,0)[:2]);r,L=r;q=(.12,L-.12,F,2.55);cad(B,r,(.02,L-.02,F,2.5),.16,-.05,.26,CREM);h=r.a(L-.02,F+.02,.2);ens(B,r,'phare',L/2,3.05,1.7,.2);lampion(B,r.a(0,0,.2),-.5,1.7);[vant(B,R(P(k,rf(1.)+.10,F+.02),N3(u3((s*.35,-1.,0))),Z3),0,0,.95,2.3,BL,-.02) for k,s in((17,-1),(19,1))]
    # la maison du gardien : crepi blanc, volets bleus, toit de bardeaux bleus
    x0,x1,Y,ze,h=-11.,-2.75,3.1,3.0,2.35;Q_=dict(S=((x0,-Y),(x1,-Y)),E=((x1,-Y),(x1,Y)),N=((x1,Y),(x0,Y)),W=((x0,Y),(x0,-Y)));TT=dict(S=[(3.4,4.5,F,F+2.15),(1.,2.05,1.05,2.4),(5.6,6.65,1.05,2.4)],E=[(2.3,3.9,F,2.55)],N=[(2.2,3.25,1.05,2.4),(5.6,6.65,1.05,2.4)],W=[(2.55,3.65,1.05,2.4)])
    for k,(p,q) in Q_.items():
        if B.loin and k=='E': continue
        r,L=mur_p(B,p,q,-.3,ze,CB,TT[k],.26,CB);k!='E' and FA_(B,r,-.04,L+.04,-.4,.7,0,.06,PIB,'xXYZ') if B.loin or k!='S' else [FA_(B,r,a,b_,-.4,.7,0,.06,PIB,'xXYZ') for a,b_ in((-.04,3.2),(4.7,L))]
        for i,t in enumerate(TT[k]):
            if B.loin: FA.vitre(B,r,*t,.03,(i,0));continue
            if k=='E': continue
            if t[2]>1.:
                verr(B,r,t,i,CREM,None);cad(B,r,t,.12,-.05,.07,CREM,True);w=.5
                for x in(t[0]-.14-w,t[1]+.14): FA_(B,r,x,x+w,t[2],t[3],.0,.05,BL,'xXyYZ')
            else: cad(B,r,t,.15,-.27,.09,CREM);vant(B,r,t[1]+.2 if 0 else t[0]-1.2+.02,F+.02,1.02,2.1,BL,.09) if 0 else huis(B,r,*t,BLEU,.26);emmarch(B,r,t[0]-.3,t[1]+.3,F,1,0.)
        if k in 'EW': G_=[(0,ze,0),(L,ze,0),(L/2,ze+h,0)];B.face(r,G_,CB);B.bute([r.p(*g) for g in G_]);B.loin or B.face(r,[(a,b_,-.26) for a,b_,_ in G_[::-1]],CB)
        if k=='W' and not B.loin: FA.vitre(B,r,L/2-.4,L/2+.4,3.45,4.35,.02,(3,2));cad(B,r,(L/2-.4,L/2+.4,3.45,4.35),.1,0,.08,CREM,True)
    d=.55;zb=ze-h/Y*d;xw,xe=x0-.45,-2.95
    for s in(-1,1): a,b_,c,e=(xw,s*(Y+d),zb),(xe,s*(Y+d),zb),(xe,0,ze+h),(xw,0,ze+h);pan_ard(B,*((a,b_,c,e) if s<0 else (b_,a,e,c)),(),BH,.12,TB);B.loin or (B.barre((xw,s*(Y+d),zb-.04),(xw,0,ze+h-.04),X3,.06,.2,PE,CREM,True),B.barre((xw,s*(Y+d),zb-.05),(xe+.3,s*(Y+d),zb-.05),Z3,.06,.18,PE,CREM,True))
    B.loin or B.barre((xw-.02,0,ze+h+.03),(-3.3,0,ze+h+.03),Z3,.2,.08,PE,CREM,True);cheminee_(B,x0+1.1,1.1,4.3,6.4,PIB,.42,.34,1)
    if B.loin: return
    dalle_poly(B,rect(x0+.1,-2.9,-3.0,3.0),F,.3,(),m=PLA,mb=PIB);[ferme_b(B,x,Y-.2,ze,.25,ze+h-.25,.16) for x in(-8.6,-5.9)];B.dedans.append((x0,-Y,-3.2,Y,F,ze+1.));[lampe(B,x,-.0,ze+.1,1.5,8.) for x in(-9.4,-7.2)];lampion(B,FA.repere(*Q_['S'])[0],4.95,1.6)
# ---------------------------------------------------------------- 4. le poste de secours sur pilotis
def secours(B):
    G=2.4;x0,x1,y0,y1=-1.75,1.75,-.7,2.2;ze,h=G+2.65,1.15;dalle_poly(B,rect(-2.9,3.2,-3.,2.6),G,.16,(),m=PON,mb=BH)
    for x in(-2.6,0.,2.6):
        for y in(-2.7,0.,2.3): x==0 and y==0 or B.tube([(x,y,-1.5),(x,y,G-.1)],.13,POU,8 if B.pres else 5 if B.moyen else 4) is None and B.bloc(SOL,x-.13,x+.13,y-.13,y+.13,-1.5,G-.1,'xXyY')
    for y in(-2.7,0.,2.3): ba(B,(-2.9,y,G-.26),(3.2,y,G-.26),.18,.24)
    if B.pres: [ba(B,(-2.6*s,2.36,.1),(2.6*s,2.36,G-.4),.1,.14) for s in(-1,1)];[ba(B,(x,-2.7,.1),(x,2.3,G-.4),.1,.14) for x in(-2.66,)]
    B.loin or [B.barre((*p,G-.09),(*q,G-.09),Z3,.07,.24,PE,CREM,True) for p,q in(((-2.93,-3.03),(3.23,-3.03)),((3.23,-3.03),(3.23,2.63)),((3.23,2.63),(-2.93,2.63)),((-2.93,2.63),(-2.93,-3.03)))]
    garde_w(B,[(3.1,-1.12,G),(3.1,-2.9,G),(-2.8,-2.9,G),(-2.8,2.5,G),(3.1,2.5,G),(3.1,.42,G)]);escal(B,(7.9,-.35,-.80),(-1,0),4.7,G+.80,1.5,(1,1),CREM)
    Q_=dict(S=((x0,y0),(x1,y0)),E=((x1,y0),(x1,y1)),N=((x1,y1),(x0,y1)),W=((x0,y1),(x0,y0)));TT=dict(S=[(.45,3.05,G+.95,G+1.95)],E=[(.65,1.85,G,G+2.27)],N=[(1.2,2.3,G+.95,G+1.9)],W=[(.9,2.,G+.95,G+1.9)])
    for k,(p,q) in Q_.items():
        t=TT[k][0];r,L=mur_p(B,p,q,G,ze,RR if k in 'SN' else CV,TT[k],.12,CV)
        if B.loin: FA.vitre(B,r,*t,.03,(1,0))
        elif k=='S': cad(B,r,t,.1,-.13,.06,CREM,True);a=u3(r.p(t[0]-.05,t[3]+.06,.04));b_=u3(r.p(t[1]+.05,t[3]+.06,.04));v=u3(r.p(0,.42,.95))-u3(r.p(0,0,0));nap(B,[a,a+v,b_+v,b_],BL,.04,BL);[B.barre(u3(r.p(x,t[2]+.3,.05)),u3(r.p(x,t[3]+.42,.9)),X3,.04,.04,PE,CREM,False) for x in(t[0]+.05,t[1]-.05)]
        elif k=='E': cad(B,r,t,.1,-.13,.06,CREM);vant(B,r,t[1]+.12,G+.03,.9,2.2,BL,.03)
        else: verr(B,r,t,2,CREM,None);cad(B,r,t,.1,-.05,.06,CREM,True)
        [FA_(B,r,x-.06,x+.06,G,ze,0,.03,PE,'xXZ',CREM) for x in(.06,L-.06)]
        if k in 'SN': Q=[(0,ze,0),(L,ze,0),(L/2,ze+h,0)];B.face(r,Q,RR);B.bute([r.p(*g) for g in Q]);B.loin or (B.face(r,[(a,b_,-.12) for a,b_,_ in Q[::-1]],CV),ens(B,r,'sec',L/2,ze+.28,1.9,.02))
        if k=='W': bouee(B,r,.42,G+1.45,.09)
        if k=='S': bouee(B,r,.2,G+.5,.09,.27,.06) if 0 else None
    d=.4;zb=ze-h/1.75*d;yf,yr=y0-1.15,y1+.35
    for s in(-1,1): a,b_,c,e=(s*(1.75+d),yr,zb),(s*(1.75+d),yf,zb),(0,yf,ze+h),(0,yr,ze+h);pan_ard(B,*((a,b_,c,e) if s<0 else (b_,a,e,c)),(),CV,.08,TB);B.loin or ([B.barre((s*(1.75+d),y,zb-.03),(0,y,ze+h-.03),(0,1,0),.06,.17,PE,CREM,True) for y in(yf,yr)],B.barre((s*1.6,yf+.1,G),(s*1.6,yf+.1,ze+.04),X3,.12,.12,PE,CREM,False),B.barre((s*1.6,yf+.1,ze-.05),(s*1.6,y0,ze-.05),Z3,.1,.14,PE,CREM,False),B.bloc(SOL,s*1.6-.06,s*1.6+.06,yf+.04,yf+.16,G,zb,'xXyY'))
    B.barre((0,yf-.02,ze+h+.03),(0,yr+.02,ze+h+.03),Z3,.16,.07,PE,CREM,True) if not B.loin else None
    # le mat et son drapeau bleu
    B.tube([(-2.72,-2.82,G),(-2.72,-2.82,G+5.6)],.045,PE,6 if B.pres else 4,CREM);W3=[[(-2.72-1.5*k/6,-2.82+.12*math.sin(k*1.1),G+z+.05*math.sin(k*.9)) for z in(4.55,5.5)] for k in range(7)]
    for (a,b_),(c,e) in zip(W3,W3[1:]):
        for q,s in(([a,c,e,b_],1),([b_,e,c,a],-1)): FA._tri(B,q,RR,0,(0,s*1.,0))
    if B.loin: return
    B.dedans.append((x0,y0,x1,y1,G,ze));lampe(B,0,.8,ze+.05,1.2,6.);bx(B,SOL,x0+.14,x1-.14,y0+.14,y0+.6,G+.78,G+.84,PLA,'xXyYzZ');B.bloc(SOL,x0+.14,x1-.14,y0+.14,y0+.6,G+.7,G+.84);bx(B,SOL,x0+.14,x0+1.9,y1-.75,y1-.14,G+.4,G+.5,BL,'xXyYzZ');bx(B,SOL,x0+.2,x0+1.84,y1-.7,y1-.2,G,G+.4,CV,'xXyY');B.bloc(SOL,x0+.14,x0+1.9,y1-.75,y1-.14,G,G+.5);r=FA.repere(*Q_['W'])[0]
# ---------------------------------------------------------------- le sol, et le vrai terrain pour la visionneuse
exec(open(D+'donnees/sol_mr.txt',encoding='utf8').read())
def herbe(B):
    z=np.load(D+'essai/terrain.npz');u,v,h,s=z['u'],z['v'],z['z'],z['s'];MATL['ind_mr_sable']=dict(couleur='bf_sable_col.webp',relief='bf_sable_nor.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_mr_sable']=2.4;MATL['ind_mr_eau']=dict(couleur='mr_eau_col.webp',rugosite=.25,metal=0.,verre=False);COTE['ind_mr_eau']=6.
    for i in range(u.shape[0]-1):
        for j in range(u.shape[1]-1): I_=((i,j),(i+1,j),(i+1,j+1),(i,j+1));quad(B,[(u[k],v[k],h[k]) for k in I_],Z3,'ind_mr_sable' if np.mean([s[k] for k in I_])>110 else 'ind_herbe2')
    quad(B,[(-130,-130,-5.4),(130,-130,-5.4),(130,-50,-5.4),(-130,-50,-5.4)],Z3,'ind_mr_eau')
# ---------------------------------------------------------------- 5. le petit kit : vrais modeles, a nous (transport, fete) ou CC Attribution (transat)
def lod(f,n,l):
    j=json.load(open(E_+f+'.json'));b_=open(E_+f+'.bin','rb').read();o=[]
    for p in j['assets'][n]['parts'][l]: g=lambda t,k,m:np.frombuffer(b_,t,p['n']*m,p[k]).reshape(-1,m).astype(float);o.append((p['m'],g('<u2','p',4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']),g('i1','r',4)[:,:3]/127.,g('<f4','u',2),np.frombuffer(b_,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3)));MATL[p['m']]=j['mats'][p['m']];COTE[p['m']]=1.
    return o
def parasol(B):
    for m,P,N,U,I_ in lod('fete/pret/gf_kit','gf_parasol','moyen' if B.pres or B.moyen else 'far'): MATL['ind_tv_mr_parasol']=dict(MATL[m],couleur='mr_parasol_col.webp');COTE['ind_tv_mr_parasol']=1.;B.tri('ind_tv_mr_parasol',P,N,U,0,I_)
    B.bloc(SOL,-.1,.1,-.1,.1,0,2.2)
_G={}
def gltf():
    if _G: return _G['P'],_G['N'],_G['U']
    d=D+'outils/sk/transat/';g=json.load(open(d+'scene.gltf'));bb=open(d+g['buffers'][0]['uri'],'rb').read();O=[]
    def acc(i): a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];t={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']];k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];s=v.get('byteStride') or k*np.dtype(t).itemsize;o=v.get('byteOffset',0)+a.get('byteOffset',0);return np.stack([np.frombuffer(bb,t,k,o+s*q) for q in range(a['count'])]).astype(float)
    def nd_(i,M):
        q=g['nodes'][i];m=np.array(q['matrix'],float).reshape(4,4).T if 'matrix' in q else np.eye(4)
        if 'rotation' in q: x,y,z,w=q['rotation'];m[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]
        if 'scale' in q: m[:3,:3]=m[:3,:3]*np.array(q['scale'])
        if 'translation' in q: m[:3,3]=q['translation']
        M=M@m
        if 'mesh' in q:
            for p in g['meshes'][q['mesh']]['primitives']: a=p['attributes'];I_=acc(p['indices']).astype(int).ravel();V=acc(a['POSITION'])@M[:3,:3].T+M[:3,3];N=acc(a['NORMAL'])@np.linalg.inv(M[:3,:3]);O.append((V[I_],N[I_],acc(a['TEXCOORD_0'])[I_]));print('  transat',q.get('name'),len(I_)//3,'tri',V.min(0).round(2).tolist(),V.max(0).round(2).tolist())
        [nd_(c,M) for c in q.get('children',[])]
    [nd_(i,np.eye(4)) for i in g['scenes'][g.get('scene',0)]['nodes']]
    P=np.concatenate([o[0] for o in O]);N=np.concatenate([o[1] for o in O]);T_=np.array([[1,0,0],[0,0,-1],[0,1,0]],float);P,N=P@T_.T,N@T_.T;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    if np.ptp(P[:,0])>np.ptp(P[:,1]): q=np.array([[0,-1,0],[1,0,0],[0,0,1]],float);P,N=P@q.T,N@q.T
    P-=[(P[:,0].min()+P[:,0].max())/2,(P[:,1].min()+P[:,1].max())/2,P[:,2].min()];P*=1.35/np.ptp(P[:,1]);print('  transat taille',np.ptp(P,axis=0).round(2).tolist());_G.update(P=P,N=N,U=np.concatenate([o[2] for o in O]));return P,N,_G['U']
def transat(B):
    m='ind_tv_mr_transat';MATL[m]=dict(couleur='mr_transat_col.webp',relief='mr_transat_nor.webp',rugosite_metal='mr_transat_arm.webp',rugosite=.8,metal=0.,verre=False);COTE[m]=1.
    if not os.path.exists(D+'pret/mr_transat_col.webp'):
        from PIL import Image
        for k,s in(('baseColor','col'),('normal','nor'),('metallicRoughness','arm')): im=Image.open(D+'outils/sk/transat/textures/DeckChair_%s.png'%k).convert('RGB').resize((1024,1024) if s=='col' else (512,512),Image.LANCZOS);a=np.asarray(im).copy();s=='arm' and a.__setitem__((...,0),235);Image.fromarray(a).save(D+'pret/mr_transat_%s.webp'%s,quality=84,method=5)
    P,N,U=gltf();n=len(P);a,b_=P.min(0),P.max(0)
    if B.loin: bx(B,SOL,a[0],b_[0],a[1],b_[1],.3,.36,PE,'yYzZ',ROU)
    else: B.tri(m,P,N,U,0,np.arange(n).reshape(-1,3))
    B.bloc(SOL,a[0],b_[0],a[1],b_[1],0,.42)
def coque(t,s):
    """the upturned hull: t from the stern (0) to the stem (1), s from the keel (0) to the gunwale (1); half a section"""
    b=.80*(1-((t-.42)/.58)**2.5) if t>.42 else .80-.24*((.42-t)/.42)**2;b=max(b,.012);q=max(0.,(t-.55)/.45);a=s*math.pi/2;zg=.05*(1-(2*t-1)**2);H=.70-.09*(2*t-.9)**2
    return np.array([-2.2+4.25*t+.32*s*q*q,b*((1-.8*q)*math.sin(a)+.8*q*s),zg+(H-zg)*((1-.7*q)*math.cos(a)**.85+.7*q*(1-s))])
def barque(m):
    def f(B):
        nt,ns=(18,6) if B.pres else (10,6) if B.moyen else (6,3);T=[i/nt for i in range(nt+1)];e=1e-3
        def pn_(t,s,c):
            t0,s0=min(max(t,e),1-e),min(max(s,e),1-e);n=N3(np.cross(coque(t0+e,s0)-coque(t0-e,s0),coque(t0,s0+e)-coque(t0,s0-e)));n=n*(1,-1,1) if n[1]<0 and s>.3 else n;n=-n if n[2]<-.05 or (n[1]<0) else n;return coque(t,s)+n*c,n
        for sg in(1,-1):
            for i in range(ns):
                s0,s1=i/ns,(i+1)/ns;col=.1*(1 if i==ns-1 else 2*(i%5));lap=0. if B.loin else .02
                for a,b_ in zip(T,T[1:]):
                    K=[pn_(a,s0,lap if i else 0.),pn_(b_,s0,lap if i else 0.),pn_(b_,s1,0.),pn_(a,s1,0.)];P=np.array([k[0]*(1,sg,1) for k in K]);N=np.array([k[1]*(1,sg,1) for k in K]);U=np.array([(col+.006,P[0][0]/2),(col+.006,P[1][0]/2),(col+.094,P[2][0]/2),(col+.094,P[3][0]/2)])
                    o=[0,1,2,3] if np.cross(P[1]-P[0],P[2]-P[0])@N[0]>0 else [3,2,1,0];B.tri(m,P[o],N[o],U[o],0)
                    if i and B.pres: q=[pn_(a,s0,0.)[0]*(1,sg,1),pn_(b_,s0,0.)[0]*(1,sg,1),P[1],P[0]];FA._tri(B,q,POU,0,(0,sg*.2,1))
            for a,b_ in zip(T,T[1:]): B.loin or B.barre(coque(a,1.)*(1,sg,1)+(0,sg*.015,.03),coque(b_,1.)*(1,sg,1)+(0,sg*.015,.03),Z3,.05,.06,PE,CREM,True)
            for a,b_ in zip((0,.3,.6,.85),(.3,.6,.85,1.)):
                for s0,s1 in((0,.5),(.5,1)): Q=[coque(*q)*(1,sg,1) for q in((a,s0),(b_,s0),(b_,s1),(a,s1))];B.bute(Q if np.cross(Q[1]-Q[0],Q[2]-Q[0])[2]+sg*np.cross(Q[1]-Q[0],Q[2]-Q[0])[1]>0 else Q[::-1])
        S_=[coque(0.,s/8) for s in range(9)];Q=[p*(1,-1,1) for p in S_[::-1]]+S_[1:];FA._tri(B,Q,PLA,0,(-1,0,0));B.bute([Q[k] for k in(0,4,8,12,16)][::-1])
        for a,b_ in zip(T,T[1:]): B.barre(coque(a,0.)+(0,0,.03),coque(b_,0.)+(0,0,.03),Z3,.06,.11,POU,0,True)
        for a,b_ in((0,.34),(.34,.67),(.67,1.)): B.barre(coque(1.,a)+(.02,0,0),coque(1.,b_)+(.02,0,0),(1,0,0),.06,.09,POU,0,True)
        B.bloc(SOL,-2.1,1.1,-.55,.55,0,.45)
    return f
def gueridon(B):
    """a small round bistro table"""
    n=20 if B.pres else 12 if B.moyen else 8;B.tour((0,0,0),[(0,.70),(.33,.70),(.36,.712),(.36,.735),(.345,.747),(0,.747)],PE,n,CREM);B.tour((0,0,0),[(.075,.05),(.05,.10),(.028,.16),(.026,.55),(.05,.64),(.13,.70)],PE,10 if B.pres else 6,BLEU)
    B.loin or [B.barre((.03*math.cos(g),.03*math.sin(g),.11),(.27*math.cos(g),.27*math.sin(g),.025),Z3,.045,.05,PE,BLEU,True) for g in(.5,.5+2*math.pi/3,.5+4*math.pi/3)];B.bloc(SOL,-.25,.25,-.25,.25,0,.747)
KIT=dict(mr_barque=barque(RR),mr_barque2=barque(RB),mr_gueridon=gueridon,mr_parasol=parasol,mr_transat=transat);BX_={}
def avec(n,f):
    def g(B):
        f(B)
        if not B.pres: return
        if not BX_:
            for q in('manoir/pret/ml_kit_meubles','place_cm/pret/cm_kit'):
                for n_,a in json.load(open(E_+q+'.json'))['assets'].items(): P=a['parts']['near'];BX_[n_]=(np.min([p['mn'] for p in P],0),np.max([np.add(p['mn'],p['sz']) for p in P],0))
        for b_,o,x,y,z,a in PL.DEDANS:
            if b_!=n or not o.startswith('ml_') or o not in BX_: continue
            m,M=BX_[o];h=min(M[2],{'ml_mb_chaise':.46,'ml_mb_lit_fer':.6}.get(o,9.));B.bloc(sols(x,y,z,a),m[0]+.03,M[0]-.03,m[1]+.03,M[1]-.03,0,h)
    return g
TOUS=dict(jetee=jetee,cabines=cabines,phare=phare,secours=secours,sol=sol)
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time()
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('mr_kit' if n=='kit' else 'entrepot_mr_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_mr_'+n,rentre(avec(n,TOUS.get(n,herbe))),2 if n=='herbe' else 8)
            MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{k:[sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']] for k,a in P_.assets.items()},'col',[a['col']['n'] for a in P_.assets.values()][:4],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-900:],flush=True)
