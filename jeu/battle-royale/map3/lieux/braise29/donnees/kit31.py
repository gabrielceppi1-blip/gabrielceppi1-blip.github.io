"""Le kit neuf de TOLE-FROIDE : petits objets et outils communs. x est, y nord, z haut ; chaque objet pose sur z=0, centre."""
import sys, json, os, math
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/braise29/'
sys.path[:0]=[D+'donnees','/tmp/claude-0/s/676820219990/scratchpad/v27/lieux2/outils']
from base27 import *
import base, base26, base27
mur6=base26.mur
MS,MB,MQ,MC,MT,W_,WC,SG='ind_tf_sol','ind_tf_beton','ind_tf_brique','ind_tf_chaux','ind_tf_tole','ind_tf_bois','ind_tf_caisse','ind_signes_tf'
PT={c:'ind_tf_'+c for c in('bleu','orange','vert','creme')}
MATS31={}
def _m(n,c,r=None,k=2.,fil=None):
    MATS31[n]=dict(couleur='tf_%s_col.webp'%c,**(dict(relief='tf_%s_nor.webp'%(r or c),rugosite_metal='tf_%s_arm.webp'%(r or c)) if r!=0 else {}),rugosite=.9,metal=0.,verre=False);COTE[n]=k
    if fil: FIL[n]=fil
_m(MS,'sol',k=4.);_m(MB,'beton',k=3.);_m(MQ,'brique',k=2.);_m(MC,'chaux',k=2.4);_m(MT,'tole',k=2.,fil='v');_m(W_,'bois',k=1.6,fil='v');_m(WC,'caisse',k=1.2,fil='u');_m(SG,'signes',0,1.)
for c in PT: _m(PT[c],c,'peint',2.6,'v')
SR,GT='ind_signes_tf2','ind_grille_tf_wire'      # 2e planche (vraie rouille, bouts de planches, mousse, deux noms) ; grillage fin et clair (l'ancien virait au panneau noir de loin)
_m(SR,'rouille',0,1.);_m(GT,'grille',0,.5);MATS31[GT]['rugosite']=.7
base.SANS=tuple(base.SANS)+(SG,SR,GT);PN=D+os.environ.get('TF_PRET','pret_neuf/')
# les matieres d'avant prennent les neuves : (neuve, cote ancien / cote neuf)
NEUVES={'ind_brique':MQ,'ind_beton':MB,'ind_beton_use':MB,'ind_dalle':MS,'ind_ondulee':MT,'ind_planches':W_,'ind_brique_claire':MC,'ind_moellon':MB}
CEL=dict(brumal=(0,0,512,128),nordal=(512,0,512,128),n07=(0,128,256,128),n12=(256,128,256,128),q3=(512,128,256,128),q4=(768,128,256,128),nom=(0,256,1024,128),iso=(0,384,256,128),atelier=(256,384,256,128),haut=(512,384,256,128),tare=(768,384,256,128),raies=(0,512,1024,128),danger=(0,644,128,122),f4=(132,644,122,122),sortie=(260,644,244,122),marnac=(512,640,512,128),coule=(0,768,256,256),tache=(256,768,256,256),bas=(512,768,256,256),pneus=(768,768,256,256))
def sg(B,r,k,x,y,w,h=None,dz=.012,tour=0,coupe=1.):
    a,b_,cw,ch=CEL[k];h=h or w*ch/cw
    if B.loin and w*h<4: return
    if B.moyen and w*h<.5: return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/1024,(a+(cw-1)*coupe)/1024,(b_+ch-1)/1024;q=[(u0,v1),(u1,v1),(u1,v0),(u0,v0)];q=q[tour:]+q[:tour]
    B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SG,0,uv=np.array(q))
CEL2=dict(run1=(0,0,256,256),run2=(256,0,256,256),run3=(512,0,256,256),bord1=(0,256,256,256),bord2=(256,256,256,256),eclat1=(512,256,256,256),eclat2=(768,256,256,256),bout=(0,512,256,256),terre=(256,512,256,256),mousse=(512,512,256,256),raye=(768,512,256,256),ostreval=(0,768,512,128),kolmarn=(512,768,512,128),n03=(0,896,256,128),n21=(256,896,256,128),veltorn_n=(512,896,512,128))
def sr(B,r,k,x,y,w,h=None,dz=.012,miroir=False,force=False):
    a,b_,cw,ch=CEL2[k];h=h or w*ch/cw
    if not force and (B.loin and w*h<4 or B.moyen and w*h<.5): return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/1024,(a+cw-1)/1024,(b_+ch-1)/1024
    if miroir: u0,u1=u1,u0
    B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SR,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def rouille(B,r,x0,x1,y0,y1,g,n=3,bas=2,ecl=2,dz=.007,ht=None):
    """true rust on a wall of r (x0..x1, y0..y1): runs that come down from the top edge or from a weld, bitten foot, chips. g: seed, never the same twice"""
    if B.loin: return
    q=np.random.default_rng(g);H=y1-y0;X=x1-x0
    for i in range(n): w=min(X,q.uniform(.55,1.15));h=min(H*.95,q.uniform(1.0,2.1));y=(y1 if q.random()<.65 else y0+H*q.uniform(.55,.95))-h/2+.1*h;sr(B,r,('run1','run2','run3')[q.integers(3)],x0+w/2+(X-w)*(i+q.random())/n,max(y0+h/2,min(y,y1-h/2)),w,h,dz+i*.0006,q.random()<.5)
    for i in range(bas): w=min(X,q.uniform(.7,1.7));h=q.uniform(.25,.6);sr(B,r,('bord1','bord2')[q.integers(2)],x0+w/2+(X-w)*(i+q.random())/bas,y0+h/2,w,h,dz+.003+i*.0006,q.random()<.5,force=B.moyen and w*h>.4)
    for i in range(ecl): w=min(X,q.uniform(.35,.8));sr(B,r,('eclat1','eclat2','raye')[q.integers(3)],x0+w/2+(X-w)*q.random(),y0+w/2+(H-w)*q.random(),w,w*q.uniform(.6,1.1),dz+.005+i*.0006,q.random()<.5)
def au_sol(s,k,x,y,w,l,a=0.,z=0.,dz=.004,mat=None):
    """the marks of the old atlas are changed on this island (dark squares): oil, tyres and cracks come from ours"""
    g=math.radians(a);r=R((x,y,z),(math.cos(g),math.sin(g),0),(-math.sin(g),math.cos(g),0))
    if k[:5] in('huile','pneus','fissu'):
        if k[0]=='p': r=R(r.o,r.y,-r.x,r.z);sg(s,r,'pneus',0,0,l*1.7,w,dz)
        elif k[0]=='h': sg(s,r,'tache',0,0,w,l,dz)
        return
    s.signe(r,k,-w/2,w/2,-l/2,l/2,dz,*([mat] if mat else []))
Kit.au_sol=au_sol
def fr4(L,W): return [R((0,-W/2,0),(1,0,0),(0,0,1)),R((L/2,0,0),(0,1,0),(0,0,1)),R((0,W/2,0),(-1,0,0),(0,0,1)),R((-L/2,0,0),(0,-1,0),(0,0,1))]
NOMS_C={('bleu',0):'brumal',('vert',0):'brumal',('orange',0):'nordal',('creme',0):'veltorn_n',('bleu',1):'ostreval',('vert',1):'kolmarn',('orange',1):'ostreval',('creme',1):'veltorn_n'}
def conteneur(B,c='bleu',g='f',va=0,ouvre=118):
    """va 0 or 1: another name, other rust, same steel. Two leaves on the corner posts: every frame turns to the RIGHT hand (a frame turned the other way drew its faces backwards: one saw through the door)"""
    L,W,H=6.06,2.44,2.59;m=PT[c];S,E,N,O=fr4(L,W);k=.17;pr=B.pres;gr=('bleu','orange','vert','creme').index(c)*10+va*100+dict(f=0,o=3,t=6)[g];cl=c=='creme'
    def signe(r,k_,*a,**q): (sr if k_ in CEL2 else sg)(B,r,k_,*a,**q)
    for x in(-1,1):
        for y in(-1,1):
            r=R((x*(L/2-k/2),y*(W/2-k/2),0),(1,0,0),(0,1,0));B.boite(r,-k/2,k/2,-k/2,k/2,0,H,m,"xXyYZz")
            if pr:
                for z in(0,H-.12): B.boite(r,-k/2-.006,k/2+.006,-k/2-.006,k/2+.006,z,z+.124,PE,"xXyYzZ",SOMBRE);[B.boite(q,-.035,.035,-.025,.025,0,.002,"ind_noir","Z") for q in(R(r.p(0,y*(k/2+.007),z+.06),(-y,0,0),(0,0,1)),R(r.p(x*(k/2+.007),0,z+.06),(0,x,0),(0,0,1)))]
    for i,r in enumerate((S,N)):
        B.boite(r,-L/2+k,L/2-k,.0,.16,-.10,-.004,m,"yYZz");B.boite(r,-L/2+k,L/2-k,H-.09,H-.005,-.07,-.004,m,"yYZz")
        B.nappe(r,-L/2+k,L/2-k,.16,H-.09,m,0,"tole",dz=-.012,rangs=(.16,.6,1.6),dec=(i*1.3+gr*.37,gr*.21))
        if g!='f':
            r2=R(r.p(0,0,-.088),-r.x,r.y);B.nappe(r2,-L/2+.02,L/2-.02,.16,H-.04,m,0,"tole",rangs=(.16,1.2),dec=(i*.9+gr*.51,.4));rouille(B,r2,-L/2+.3,L/2-.3,.17,H-.06,900+gr+i,2,3,1,.004)
            if pr: [B.boite(r2,x-.02,x+.02,.17,H-.06,0,.03,PE,"xXyYZ",SOMBRE) for x in(-2.,0.,2.)]
        if pr: [B.boite(r,x-.18,x+.18,.03,.13,-.004,.001,"ind_noir","Z") for x in(-1.03,1.03)]
        signe(r,NOMS_C[c,va],(-.5+.35*i,.35-.4*i)[va],1.62,3.4,.85,.011)
        if cl: sg(B,r,('q3','q4')[i],2.15,2.12,.75,dz=.011)
        else: sg(B,r,'iso',2.05,2.18,.62,dz=.011);sg(B,r,'tare',2.05,1.92,.5,dz=.011)
        rouille(B,r,-L/2+.2,L/2-.2,.17,H-.08,gr*7+i*3+1,4,3,3,.004);sg(B,r,'bas',-1.3+i*2.,.42,2.6,.7,.0035)
    rt=R((0,0,H-.012),(1,0,0),(0,1,0));B.nappe(rt,-L/2+.05,L/2-.05,-W/2+.05,W/2-.05,m,0,"tole",rangs=(-W/2,),amp=.022);sg(B,rt,'tache',-1.2,.1,2.3,1.9);sg(B,rt,'tache',1.7,-.2,1.9,1.6);sr(B,rt,'eclat1',.6,.3,1.3,1.1,.014);sr(B,rt,'eclat2',-2.1,-.4,1.1,1.,.014)
    if g!='f':
        pl=R((0,0,H-.045),(-1,0,0),(0,1,0));B.nappe(pl,-L/2+.05,L/2-.05,-W/2+.05,W/2-.05,m,0,"plat",rangs=(-W/2,),dec=(.7,.3));sr(B,pl,'eclat1',1.4,-.2,1.2,1.,.004);sr(B,pl,'mousse',-1.6,.3,1.3,1.,.004)
        if pr: [B.boite(pl,x-.025,x+.025,-W/2+.06,W/2-.06,0,.04,m,"xXZ") for x in np.arange(-2.6,2.7,.87)]
    fl=R((0,0,.17),(1,0,0),(0,1,0));g!='f' and(B.nappe(fl,-L/2+.02,L/2-.02,-W/2+.05,W/2-.05,W_,0,"plat",rangs=(-W/2,-.4,.4),pas=1.),sg(B,fl,'pneus',.4,.1,3.,1.5,.004,1),sg(B,fl,'tache',-1.5,.5,1.4,1.2,.005))
    if g!='f': B.nappe(R((0,0,.02),(-1,0,0),(0,1,0)),-L/2+.1,L/2-.1,-W/2+.05,W/2-.05,PE,SOMBRE,"plat",rangs=(-W/2,),pas=9.)
    def porte(r,ang,gp):
        """two leaves hung on the corner posts; ang: how far they stand open"""
        B.boite(r,-W/2+k,W/2-k,0,.15,-.12,-.01,m,"yYZz");B.boite(r,-W/2+k,W/2-k,H-.12,H-.005,-.12,-.01,m,"yYzZ");w=W/2-k-.01;ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang))
        for s in(-1,1):
            # d: from the hinge to the free edge ; z: the painted side. x is r.x when shut, so words read well on both leaves
            d=r.x*(-s*ca)+r.z*sa;q=R(r.p(s*(W/2-k),0,-.03) if ang<200 else r.p(s*(W/2+.03),0,-.02),d*-s,r.y);f="xXyYzZ";X=lambda a,b_:(a,b_) if s<0 else(-b_,-a);e=-s
            def bx(a,b_,*u): u0,u1=X(a,b_);B.boite(q,u0,u1,*u)
            bx(0,w,.16,H-.13,-.045,0,m,f)
            if B.loin: continue
            for a,b_ in((.17,.24),(H-.21,H-.14)): bx(.01,w-.01,a,b_,0,.022,m,"xXyYZ")
            for a in(.012,w-.075): bx(a,a+.063,.24,H-.21,0,.022,m,"xXZ")
            if pr:
                for a in np.arange(.2,w-.18,.235): bx(a,a+.10,.25,H-.22,0,.016,m,"xXZ");bx(a,a+.10,.25,H-.22,-.056,-.045,m,"xXz")
                for a in(.30,w-.24):
                    B.tube([q.p(e*a,.05,.05),q.p(e*a,H-.03,.05)],.017,'ind_zinc',7);[bx(a-.05,a+.05,z,z+.09,.012,.075,PE,"xXyYzZ",GRIS) for z in(.17,.62,1.15,1.9,H-.25)];bx(a-.02,a+.30,1.06,1.10,.055,.075,PE,"xXyYzZ",GRIS)
                [bx(-.035,.05,z,z+.11,-.02,.032,PE,"xXyYzZ",SOMBRE) for z in(.3,.9,1.55,2.15)]
            if s<0: sg(B,q,'q3' if cl else 'iso',w/2+.06,2.1,.55,dz=.026);sg(B,q,'f4',w/2+.05,1.42,.26,dz=.026)
            else: sg(B,q,'danger',-w/2-.02,1.45,.24,dz=.026)
            u0,u1=X(.03,w-.03);rouille(B,q,u0,u1,.17,H-.15,gr*11+gp+s+1,1,1,1,.0245);qi=R(q.p(0,0,-.057),-q.x,q.y);rouille(B,qi,-u1,-u0,.17,H-.15,gr*13+gp+s+1,1,1,0,.003)
            if ang: B.bloc(q,*X(0,w),.12,H-.1,-.05,.05)
    if g=='f': porte(E,0,1);B.bloc(SOL,-L/2,L/2,-W/2,W/2,0,H)
    else:
        porte(E,ouvre,2)
        if g=='t': porte(O,ouvre,5)
        [B.bloc(r,-L/2,L/2,0,H,-.09,0) for r in(S,N)];B.bloc(SOL,-L/2,L/2,-W/2,W/2,H-.1,H);B.bloc(SOL,-L/2,L/2,-W/2,W/2,.0,.17);[B.bute([r.p(-1.2,0,.42),r.p(1.2,0,.42),r.p(1.2,.17,0),r.p(-1.2,.17,0)]) for r in((E,O) if g=='t' else(E,))]
    if g!='t':
        B.nappe(O,-W/2+k,W/2-k,.15,H-.1,m,0,"tole",dz=-.012,rangs=(.15,1.),dec=(gr*.4,0));B.boite(O,-W/2+k,W/2-k,0,.15,-.1,-.004,m,"yYZz");B.boite(O,-W/2+k,W/2-k,H-.1,H-.005,-.1,-.004,m,"yYZz");signe(O,('q4' if cl else 'n12') if va==0 else('n03' if cl else 'n21'),(.35,-.3)[va],1.75,1.05,dz=.01);sg(B,O,'bas',0,.42,2.,.6,.0035);rouille(B,O,-W/2+k,W/2-k,.16,H-.1,gr*5+2,2,2,1,.004)
        if g=='o': o2=R(O.p(0,0,-.09),-O.x,O.y);B.nappe(o2,-W/2+k-.02,W/2-k+.02,.15,H-.1,m,0,"tole",rangs=(.15,1.),dec=(.3,.2));rouille(B,o2,-W/2+k,W/2-k,.17,H-.1,gr*5+4,2,1,1,.004);B.bloc(O,-W/2,W/2,0,H,-.09,0)
def palette(B,x=0,y=0,z=0.,a=0,bute=True):
    r=sols(x,y,z,a);q=B.loc((x,y,z))
    if B.loin: B.boite(r,-.6,.6,-.4,.4,0,.144,WC,"xXyYZ",fil='x');return
    for i in range(7): v=-.4+i*.8/6.98;B.boite(r,-.6+q.uniform(-.008,.008),.6,v,v+.098,.122,.144,WC,"xXyYzZ",fil='x')
    for u in(-.6,-.0725,.455): B.boite(r,u,u+.145,-.4,.4,.10,.122,WC,"xXyYzZ" if B.pres else "xX",fil='y');[B.boite(r,u,u+.145,v,v+.1,.022,.10,WC,"xXyY",fil='y') for v in(-.4,-.05,.3)];B.boite(r,u,u+.145,-.4,.4,0,.022,WC,"xXyY",fil='y')
    if B.pres: [B.boulon(r.p(u+.07,v,.144),(0,0,1),.008,PE,SOMBRE) for u in(-.6,-.0725,.455) for v in np.arange(-.35,.4,.114)]
    bute and B.bloc(r,-.6,.6,-.4,.4,0,.144)
def planches(B,H=1.62,L=3.2,W=1.16,t=VERT):
    q=B.loc((1,2,3));[B.boite(SOL,x-.05,x+.05,-W/2,W/2,0,.1,WC,"xXyYz") for x in(-1.15,0,1.15)];z=.1;n=0
    while z<H-.06:
        h=.075 if n%5 else .055;w=.193;m=W_ if n%7<5 else WC
        if n%5==4: [B.boite(SOL,x-.03,x+.03,-W/2,W/2,z,z+.03,WC,"xXyY") for x in(-1.2,-.1,1.1)];z+=.03
        if B.pres:
            for i in range(6): e=q.uniform(-.014,.014);B.boite(SOL,-L/2+e,L/2+e*q.random(),-W/2+i*w+.004,-W/2+(i+1)*w-.004,z+.003,z+h,W_ if q.random()<.86 else WC,"xX"+("y" if i==0 else "")+("Y" if i==5 else "")+("Z" if z>H-.16 else ""),fil='x')
        else: B.boite(SOL,-L/2,L/2,-W/2,W/2,z+(.004 if B.moyen else 0),z+h,m,"xXyY",fil='x')
        z+=h;n+=1
    B.boite(SOL,-L/2+.03,L/2-.03,-W/2+.03,W/2-.03,.11,z-.03,PE,"xXyYZ",BRUN) if B.pres else B.boite(SOL,-L/2,L/2,-W/2,W/2,z-.02,z,W_,"Z",fil='x')
    if not B.loin:                                   # the ends: sawn wood, rings and dark gaps, one picture for five rows, turned over from row to row
        nb=max(1,round((z-.1)/.385));hb=(z-.1)/nb
        for s in(-1,1):
            r=R((s*(L/2+.017),0,0),(0,s,0),(0,0,1))
            for i in range(nb): sr(B,r,'bout',0,.1+(i+.5)*hb,W,hb,0.,(i+(s>0))%2==1,force=True)
        for s in(-1,1): sr(B,R((0,s*W/2,0),(-s,0,0),(0,0,1)),'terre',.4*s,.34,2.4,.5,.006)
    # the cover: it hangs in folds, tied down
    X=np.linspace(-L/2-.05,L/2-.75,15 if B.pres else 5);a=np.array([-1.,-.93,-.6,-.2,.2,.6,.93,1.]);P=[];G=[];Q=W/2+.035
    for i,x in enumerate(X):
        lo=.92+.05*math.sin(i*.9)+.06*math.sin(i*.37);row=[(-Q-.02*math.sin(i*2.2),z-lo),(-Q-.012*math.sin(i*2.2+1),z-lo*.5),(-Q,z-.03),(-Q+.07,z+.03),(-.2,z+.045+.016*math.sin(i*2.9)),(.2,z+.04+.016*math.sin(i*2.1+1)),(Q-.07,z+.03),(Q,z-.03),(Q+.012*math.sin(i*2.7),z-lo*.45),(Q+.03*math.sin(i*1.9),z-lo*.9)];P+=[(x,*v) for v in row]
    m=10;P=np.array(P);X_=[f for i in range(len(X)-1) for j in range(m-1) for f in((i*m+j,(i+1)*m+j,(i+1)*m+j+1),(i*m+j,(i+1)*m+j+1,i*m+j+1))];A=P[np.array(X_)];nn=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]);N=np.zeros_like(P);[np.add.at(N,np.array(X_)[:,j],nn) for j in range(3)];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;d=np.cumsum(np.r_[0,np.linalg.norm(np.diff(P[:m],axis=0),axis=1)]);U=np.stack([P[:,0],np.tile(d,len(X))],1)/COTE['ind_toile'];B.tri('ind_toile',P,N,U,t,X_);B.tri('ind_toile',P-N*.004,-N,U,t,[f[::-1] for f in X_])
    if B.pres: [B.tube([(x,-Q-.03,.12),(x,-Q-.03,z-.02),(x,-Q+.05,z+.055),(x,Q-.05,z+.055),(x,Q+.03,z-.02),(x,Q+.03,.12)],.012,PE,5,ORANGE) for x in(-1.1,.35)]
    sg(B,R((0,-W/2,0),(1,0,0),(0,0,1)),'n07',1.2,.7,.5);B.bloc(SOL,-L/2,L/2,-W/2,W/2,0,H+.04)
def caisse(B,L,W,H,k='danger'):
    b=.085;e=.022;B.boite(SOL,-L/2+e,L/2-e,-W/2+e,W/2-e,.05,H-.02,WC,"xXyYZ",fil='x');r4=fr4(L,W)
    for i,r in enumerate(r4+[R((0,0,H),(1,0,0),(0,1,0))]):
        l,h=((L,H) if i in(0,2) else(W,H) if i<4 else(L,W));y0=0 if i<4 else -h/2;y1=y0+h
        if B.loin: continue
        for a,c in((y0,y0+b),(y1-b,y1)): B.boite(r,-l/2,l/2,a,c,-e,0,W_,"xXyYZ",fil='x',ch=.004)
        for a in(-l/2,l/2-b): B.boite(r,a,a+b,y0+b,y1-b,-e,0,W_,"xXZ",fil='y',ch=.004)
        if B.pres:
            x0,x1,z0,z1=-l/2+b,l/2-b,y0+b,y1-b;d=N3(V3(x1-x0,z1-z0,0))*(1 if i%2 else 1);c=r.p(0,(z0+z1)/2,-e*.55);u=r.x*d[0]*(1 if i%2 else -1)+r.y*d[1];q=R(c,u,np.cross(r.z,u),r.z);s=math.hypot(x1-x0,z1-z0)/2-.05;B.boite(q,-s,s,-b/2,b/2,-.01,e*.5,W_,"yYZ",fil='x')
            [B.boulon(r.p(x,y,0),r.z,.007,PE,SOMBRE) for x in(-l/2+.03,-l/2+.06,l/2-.03,l/2-.06) for y in(y0+.03,y0+.06,y1-.03,y1-.06)]
    sg(B,r4[0],k,L*.18,H*.62,H*.26,dz=-e+.004);sg(B,r4[2],'haut',0,H*.6,L*.4,dz=-e+.004);sg(B,r4[1],'bas',0,H*.26,W*.9,H*.4,.004);B.bloc(SOL,-L/2,L/2,-W/2,W/2,0,H)
def bidon(B,x,y,z=0.,c='bleu',couche_=False,a=0):
    n=22 if B.pres else 12;h=.93;Rr=.292;lie=[]
    if c=='bleu': prof=[(.0,.02),(.25,.0),(.283,.03),(Rr,.09),(Rr,.27),(Rr-.012,.285),(Rr-.012,.30),(Rr,.315),(Rr,.60),(Rr-.012,.615),(Rr-.012,.63),(Rr,.645),(Rr,.80),(.284,.85),(.262,.885),(.262,.93),(.245,.93),(.24,.905),(0,.90)]
    else: prof=[(0,.015),(.275,.015),(.285,0),(.292,.012),(.285,.03),(.285,.28),(.298,.30),(.285,.32),(.285,.58),(.298,.60),(.285,.62),(.285,.86),(.292,.878),(.285,.89),(.274,.888),(.272,.865),(0,.865)]
    if B.loin: prof=[(.29,0),(.29,h*.97),(0,h*.97)]
    sv=B.dep
    if couche_: g=math.radians(a);d=V3(math.cos(g),math.sin(g),0);p=V3(-d[1],d[0],0);B.dep=lambda P:(lambda Q:V3(x,y,z+.292)+Q[:,2:]*d-d*h/2+Q[:,:1]*p+Q[:,1:2]*V3(0,0,1))(np.asarray(P,float));o=(0,0,0)
    else: o=(x,y,z)
    nt=B.T;B.T={};mat,t=(PE,BLEU) if c=='bleu' else(PE,VERT if (x*7+y*3)%2<1 else ORANGE);B.tour(o,prof,mat,n,t)
    if B.pres: [B.tour((o[0]+u,o[1]+.13*(1 if u>0 else -1),o[2]+.875),[(.034,0),(.034,.032),(0,.032)],PE,9,NOIR if c=='bleu' else GRIS) for u in(-.1,.1)]
    if couche_:                                     # the normals turn with it
        for k_,v in B.T.items():
            for A in v: M=A[...,3:6].copy();A[...,3:6]=M[...,2:]*d+M[...,:1]*p+M[...,1:2]*V3(0,0,1)
    for k_,v in B.T.items(): nt.setdefault(k_,[]).extend(v)
    B.T=nt;B.dep=sv
def bidons(B,c):
    P=((-.42,-.28),(.22,-.33),(-.1,.31)) if c=='bleu' else((-.45,.2),(.17,.26),(.05,-.42));[bidon(B,*q,0,c) for q in P[:2 if c!='bleu' else 3]]
    if c!='bleu': bidon(B,.1,-.42,0,c,True,12)
    if B.pres: sg(B,R((P[0][0],P[0][1]-.293,0),(1,0,0),(0,0,1)),'danger',0,.47,.17,dz=.003);f=R((0,0,0),(1,0,0),(0,1,0));sg(B,f,'tache',.1,0,1.5,1.3,.012)
    for q in P: B.bloc(SOL,q[0]-.26,q[0]+.26,q[1]-.26,q[1]+.26,0,.92 if not(c!='bleu' and q is P[2]) else .58)
def muret(B,L=3.):
    S_=[(-.31,0),(.31,0),(.31,.12),(.17,.36),(.11,1.0),(.09,1.03),(-.09,1.03),(-.11,1.0),(-.17,.36),(-.31,.12)];B.profil((-L/2,0,0),(L/2,0,0),(0,0,1),S_,MB)
    for s in(-1,1):
        for lo,hi,a,b_ in((0,.12,.31,.31),(.12,.36,.31,.17),(.36,1.03,.17,.10)): B.face(R((s*L/2,0,0),(0,s,0),(0,0,1)),[(-a,lo),(a,lo),(b_,hi),(-b_,hi)],MB)
    for s in(-1,1):
        r=R((0,s*.11,.36),(-s,0,0),N3(V3(0,-s*.06,.64)))
        if B.pres: [B.boite(R((x,s*.30,.0),(-s,0,0),(0,0,1)),-.22,.22,.0,.09,-.05,.012,"ind_noir","Z") for x in(-.8,.8)];B.tube([(1.25*s,0,1.02),(1.25*s,0,1.09),(1.12*s,0,1.09),(1.12*s,0,1.02)],.011,PE,6,SOMBRE)
        sg(B,r,'raies',0,.42,2.9,.24,.004) if s<0 else sg(B,r,'marnac',.2,.36,1.3,.3,.004);sg(B,r,'coule',-1.0,.3,.7,.55,.006);sg(B,r,'bas',.7,.10,1.7,.42,.006)
    B.bloc(SOL,-L/2,L/2,-.31,.31,0,.12);B.bloc(SOL,-L/2,L/2,-.16,.16,.12,1.03)
def bloc(B):
    B.boite(R((0,0,0),(1,0,0),(0,1,0)),-.8,.8,-.4,.4,0,.8,MB,"xXyYZ",ch=.03);r=R((0,-.4,0),(1,0,0),(0,0,1));sg(B,r,'bas',0,.24,1.5,.46,.004);sg(B,r,'q3',.3,.48,.5,dz=.005);sg(B,R((0,.4,0),(-1,0,0),(0,0,1)),'coule',.2,.42,.9,.7,.004)
    if B.pres: [B.tube([(x-.07,0,.79),(x-.07,0,.88),(x+.07,0,.88),(x+.07,0,.79)],.012,PE,6,SOMBRE) for x in(-.45,.45)]
    B.bloc(SOL,-.8,.8,-.4,.4,0,.8)
def grillage(B,L=4.):
    B.boite(SOL,-L/2,L/2,-.12,.12,-.5,.5,MB,"xXyY");B.boite(R((0,0,.5),(1,0,0),(0,1,0)),-L/2,L/2,-.16,.16,0,.07,MB,"xXyYzZ",ch=.015);H=2.35
    for x in(-L/2+.03,0,L/2-.03): B.boite(SOL,x-.028,x+.028,-.028,.028,.57,H+.06,PE,"xXyYZ",ROUGE);B.pres and(B.platine(R((x,0,.571),(1,0,0),(0,1,0)),.15,.15,.01,PE,SOMBRE))
    for z in(.70,H): B.boite(SOL,-L/2,L/2,-.02,.02,z-.02,z+.02,PE,"yYzZ",ROUGE)
    r=R((0,0,0),(1,0,0),(0,0,1));B.nappe(r,-L/2,L/2,.70,H,GT,0,"plat",rangs=(.7,1.5),pas=1.);[sg(B,q,'coule',x,.28,.8,.42,.124) for q in(r,R((0,0,0),(-1,0,0),(0,0,1))) for x in(-1.2,.9)];[sg(B,q,'bas',0,.17,3.8,.36,.123) for q in(r,R((0,0,0),(-1,0,0),(0,0,1)))]
    B.bloc(SOL,-L/2,L/2,-.14,.14,-.5,.57);B.bloc(SOL,-L/2,L/2,-.04,.04,.57,H)
def escalier_(B,H=2.59): B.pres or quad(B,[(-2.45,-.6,-.03),(1.25,-.6,H-.05),(1.25,.6,H-.05),(-2.45,.6,-.03)],(.5,0,-1),LM);B.pres or quad(B,[(-2.45,-.6,.0),(1.25,-.6,H-.02),(1.25,.6,H-.02),(-2.45,.6,.0)],(-.5,0,1),LM);B.escalier((-2.45,0,0),(1,0),3.7,H,1.2,JAUNE,SOMBRE,marche=.2);x=1.25;B.tablier(x,-.6,2.45,.6,H,LM);[B.poteau(u,v,0,H-.14,"x",.12,.10,SOMBRE) for u in(1.4,2.3) for v in(-.52,.52)];[B.garde([(x,s*.57,H),(2.45,s*.57,H)],1.05,JAUNE) for s in(-1,1)]
def passerelle_(B,L=4.4): B.tablier(-L/2,-.6,L/2,.6,.12,LM,.16);[B.garde([(-L/2,s*.57,.12),(L/2,s*.57,.12)],1.05,JAUNE) for s in(-1,1)];[sg(B,R((0,s*.6,0),(-s,0,0),(0,0,1)),'raies',x,.05,2.0,.14,.035) for s in(-1,1) for x in(-1.05,1.05)]
def rampe_(B):
    a=(-2.1,0);b_=(2.1,1.3);r=R((-2.1,0,0),N3(V3(4.2,0,1.3)),(0,1,0));l=math.hypot(4.2,1.3)
    for i in range(8 if B.pres else 1): w=1.6/(8 if B.pres else 1);B.boite(r,-.0+.02*(i%3),l-.03*(i%2),-.8+i*w+.004,-.8+(i+1)*w-.004,-.045,.0,W_,"xXyYzZ",fil='x')
    if not B.loin:
        [B.boite(r,u,u+.07,-.8,.8,0,.03,WC,"xXyYZ",fil='y') for u in np.arange(.4,l,.5)];[B.barre((-1.9,y,.01),(2.05,y,1.21),(0,0,1),.07,.12,WC) for y in(-.62,.62)]
        for x in(.2,1.95): z=(x+2.1)*1.3/4.2-.1;[B.boite(SOL,x-.05,x+.05,y-.05,y+.05,0,z,WC,"xXyY",fil='z') for y in(-.62,.62)];B.barre((x,-.62,.08),(x,.62,z-.06),(1,0,0),.03,.09,WC)
    B.bute([(-2.12,-.8,0),(2.1,-.8,1.3),(2.1,.8,1.3),(-2.12,.8,0)]);B.bloc(SOL,1.95,2.1,-.8,.8,0,1.3,"xXyY");[B.bute([(-2.1,y,0),(2.1,y,0),(2.1,y,1.3)][::s]) for y,s in((-.8,1),(.8,-1))]
def benne_(B,t='vert'):
    m=PT[t];L,W,H=3.5,1.75,1.4
    for s in(-1,1):
        r=R((0,s*W/2,0),(-s,0,0),(0,0,1));P=[(-1.35,.18),(1.35,.18),(1.75,.95),(1.75,H),(-1.75,H),(-1.75,.95)];B.face(r,P,m);B.face(R((0,s*(W/2-.05),0),(s,0,0),(0,0,1)),P,m)
        if not B.loin: [B.boite(r,x,x+.09,.2,H-.02,0,.07,m,"xXyYZ") for x in(-1.2,-.4,.31,1.11)]
        B.boite(r,-1.8,1.8,H-.08,H+.02,-.06,.09,m,"xXyYzZ");sg(B,r,'marnac',0,1.05,1.5,.36,.075);[sg(B,r,'coule',x,.8,.5,.9,.004) for x in(-.75,.75)];B.pres and[B.tube([r.p(x,.9,.05),r.p(x,.9,.19)],.035,PE,8,SOMBRE,True) for x in(-1.45,1.45)]
    for s in(-1,1): q=[(s*1.35,.18),(s*1.75,.95),(s*1.75,H)];[quad(B,[(q[i][0],-W/2,q[i][1]),(q[i+1][0],-W/2,q[i+1][1]),(q[i+1][0],W/2,q[i+1][1]),(q[i][0],W/2,q[i][1])],(s,0,-.4),m) for i in(0,1)];[quad(B,[(q[i][0]-s*.05,-W/2,q[i][1]),(q[i+1][0]-s*.05,-W/2,q[i+1][1]),(q[i+1][0]-s*.05,W/2,q[i+1][1]),(q[i][0]-s*.05,W/2,q[i][1])],(-s,0,.4),m) for i in(0,1)];B.boite(R((s*1.75,0,0),(0,s,0),(0,0,1)),-W/2,W/2,H-.08,H+.02,-.06,.05,m,"xXyYzZ")
    quad(B,[(-1.35,-W/2,.18),(1.35,-W/2,.18),(1.35,W/2,.18),(-1.35,W/2,.18)],(0,0,-1),m);[B.boite(SOL,x-.06,x+.06,-W/2+.1,W/2-.1,0,.18,PE,"xXyY",SOMBRE) for x in(-1.1,1.1)]
    base26.tas(B,.1,0,.8,.75,'ind_enduit',OCRE,.55,False);n=B.loc((5,5,5))
    if B.pres:
        for i in range(11): a=n.uniform(0,6.28);d=N3(V3(math.cos(a),math.sin(a),n.uniform(-.3,.5)));p_=V3(n.uniform(-.9,.9),n.uniform(-.45,.45),1.05+n.uniform(0,.25));B.barre(p_,p_+d*n.uniform(.5,1.1),(0,0,1),n.uniform(.06,.16),.03,(W_,WC,MB)[i%3])
    B.bloc(SOL,-1.75,1.75,-W/2,W/2,0,H)
def bobine_(B):
    """a cable drum standing on its edge"""
    Rr=.85;w=.42;n=32 if B.pres else 14 if B.moyen else 8;A=np.linspace(0,2*math.pi,n+1)
    for s in(-1,1):
        for z,d in((s*w,s),(s*(w-.07),-s)): B.tri(W_,[(Rr*math.cos(a),z,Rr+Rr*math.sin(a)) for a in A[:-1]][::-1 if d>0 else 1],(0,d,0),[(Rr*math.cos(a)/1.6,Rr*math.sin(a)/1.6) for a in A[:-1]][::-1 if d>0 else 1])
        for i in range(n): a,b_=A[i],A[i+1];P=[(Rr*math.cos(q),z,Rr+Rr*math.sin(q)) for q,z in((a,s*w),(b_,s*w),(b_,s*(w-.07)),(a,s*(w-.07)))];quad(B,P,(math.cos((a+b_)/2),0,math.sin((a+b_)/2)),W_)
        if B.pres: [B.boulon((.33*math.cos(a),s*w,Rr+.33*math.sin(a)),(0,s,0),.02,PE,SOMBRE) for a in np.arange(0,6.2,math.pi/3)];B.boite(R((0,s*w,Rr),(1,0,0),(0,0,1),(0,s,0)),-.06,.06,-.06,.06,-.02,.012,"ind_noir","Z")
        sg(B,R((0,s*w,Rr),(-s,0,0),(0,0,1)),'marnac',0,.42,.9,dz=.006);sg(B,R((0,s*w,Rr),(-s,0,0),(0,0,1)),'bas',0,-.45,1.2,.5,.007)
    k=9 if B.pres else 3
    for i in range(k): y=-w+.09+(i+.5)*(2*w-.18)/k;e=(w-.09)/k;B.tri(PE,[(q*math.cos(a),y+z,Rr+q*math.sin(a)) for a in A for q,z in((.555,-e),(.595,0),(.555,e))],[N3(V3(math.cos(a),z,math.sin(a))) for a in A for z in(-.7,0,.7)],np.zeros((3*len(A),2)),NOIR if i%9 else ORANGE,[f for j in range(n) for c in(0,1) for f in((j*3+c,j*3+c+1,j*3+c+4),(j*3+c,j*3+c+4,j*3+c+3))])
    B.bloc(SOL,-.62,.62,-w,w,0,1.7);B.bloc(SOL,-.85,.85,-w,w,.4,1.3)
def chariot_(B): 
    B.boite(SOL,-.75,.75,-.38,.38,.24,.28,W_,"xXyYzZ",fil='x');B.boite(SOL,-.77,.77,-.4,.4,.20,.25,PE,"xXyYz",ORANGE)
    if not B.loin: [B.tour((x,y,.02),[(.03,0),(.09,.02),(.09,.14),(.03,.18)],PE,8,NOIR) for x in(-.6,.6) for y in(-.28,.28)];B.tube([(-.74,-.34,.25),(-.80,-.34,1.0),(-.80,.34,1.0),(-.74,.34,.25)],.018,PE,7,ORANGE);B.tube([(-.77,-.34,.6),(-.77,.34,.6)],.012,PE,5,ORANGE)
    sv=B.dep;B.dep=lambda P:np.asarray(P,float)+V3(.1,0,.28);c=B.col;B.col=[];caisse(B,.62,.5,.42,'f4');B.col=c;B.dep=sv;B.bloc(SOL,-.77,.77,-.4,.4,0,.75)
def citerne_(B):
    L,r_=6.6,1.18;zc=1.62;n=28 if B.pres else 14 if B.moyen else 8;m=PT['creme'];A=np.linspace(0,2*math.pi,n+1);pr=[(-L/2-.34,.0),(-L/2-.30,.42),(-L/2-.16,.86),(-L/2,1.12),(-L/2+.06,r_),(-L/6,r_),(L/6,r_),(L/2-.06,r_),(L/2,1.12),(L/2+.16,.86),(L/2+.30,.42),(L/2+.34,0)]
    V=[];N=[];U=[]
    for i,(x,q) in enumerate(pr): a_,b_=pr[max(0,i-1)],pr[min(len(pr)-1,i+1)];d=N3(V3(b_[0]-a_[0],b_[1]-a_[1],0));V+=[(x,-q*math.sin(a),zc+q*math.cos(a)) for a in A];N+=[N3(V3(-d[1],-d[0]*math.sin(a),d[0]*math.cos(a))) for a in A];U+=[(x/2.6,a*r_/2.6) for a in A]
    k=n+1;B.tri(m,V,N,U,0,[f for i in range(len(pr)-1) for j in range(n) for f in((i*k+j,i*k+j+1,(i+1)*k+j+1),(i*k+j,(i+1)*k+j+1,(i+1)*k+j))])
    if not B.loin:
        for x in(-2.1,-.7,.7,2.1): B.tube([(x,-(r_+.012)*math.sin(a),zc+(r_+.012)*math.cos(a)) for a in A],.022,PE,5,SOMBRE)
        for x in(-2.1,2.1): B.boite(SOL,x-.16,x+.16,-1.05,1.05,0,.62,MB,"xXyYZ",ch=.02);[B.boite(SOL,x-.13,x+.13,s*.98-.1,s*.98+.1,.6,1.25,MB,"xXyYZ") for s in(-1,1)]
        B.tour((0,0,zc+r_-.03),[(.32,0),(.32,.2),(.36,.2),(.36,.25),(0,.25)],PE,14,SOMBRE);B.tablier(-1.6,-.42,-.5,.42,zc+r_+.10,GR,.08);B.garde([(-1.6,-.42,zc+r_+.1),(-1.6,.42,zc+r_+.1),(-.5,.42,zc+r_+.1)],.9,JAUNE,plinthe=False,bute=False)
        [B.tube([(x,-r_-.12,.05),(x,-r_-.12,zc+r_*.6),(x,-.42,zc+r_+.12)],.02,PE,6,JAUNE) for x in(-1.3,-.85)];[B.tube([(-1.3,-r_-.12,z),(-.85,-r_-.12,z)],.013,PE,5,JAUNE) for z in np.arange(.3,2.5,.28)];B.tuyau([(2.9,0,zc-r_+.1),(2.9,0,.35),(3.7,0,.35)],.07,PE,ROUGE)
    for s in(-1,1): r=R((0,s*(r_+.0),zc),(-s,0,0),(0,0,1),(0,s,0));sg(B,r,'brumal',.6*s,.1,2.4,.6,.02);[sg(B,r,'coule',x,-.05,.7,.7,.022) for x in(-1.7,1.9)]
    B.bloc(SOL,-3.6,3.6,-1.0,1.0,.4,2.5);B.bloc(SOL,-3.3,3.3,-.6,.6,2.5,2.85);B.bloc(SOL,-2.3,2.3,-1.05,1.05,0,.6)
def clim(B,r,x,y):
    """an outdoor unit on its brackets: cap, fan behind its guard, louvres, insulated pipes that enter the wall, drain"""
    if B.loin: return
    q=r.a(x,y);B.boite(q,-.46,.46,-.31,.30,.12,.44,PE,"xXyYzZ",CREME,ch=.012);B.boite(q,-.48,.48,.30,.345,.09,.465,PE,"xXyYzZ",GRIS)
    for u in(-.33,.33): B.boite(q,u-.02,u+.02,-.36,-.315,0,.47,PE,"xXyYzZ",SOMBRE)
    if B.moyen: B.boite(q,-.36,.14,-.25,.25,.44,.446,"ind_noir","Z");return
    for u in(-.33,.33): B.boite(q,u-.02,u+.02,-.62,-.315,0,.035,PE,"xXyYZ",SOMBRE);B.barre(q.p(u,-.60,.03),q.p(u,-.35,.40),q.x,.03,.03,PE,SOMBRE)
    c=(-.13,-.005);n=24;A=np.linspace(0,2*math.pi,n+1);o=lambda a,rr,z:q.p(c[0]+rr*math.cos(a),c[1]+rr*math.sin(a),z)
    B.tri(PE,[o(a,rr,.452) for a in A for rr in(.262,.285)],q.z,np.zeros((2*len(A),2)),GRIS,[f for i in range(n) for f in((2*i,2*i+1,2*i+3),(2*i,2*i+3,2*i+2))]);B.tri("ind_noir",[o(a,.262,.4425) for a in A[:-1]],q.z,np.zeros((n,2)))
    for k_ in range(5):
        a=k_*2*math.pi/5+.3;B.tri(PE,[o(a,.05,.446),o(a+.12,.24,.444),o(a+.75,.25,.450),o(a+.9,.10,.449)],q.z,np.zeros((4,2)),SOMBRE,[(0,1,2),(0,2,3)])
    B.tri(PE,[o(a,.055,.4555) for a in A[:-1]],q.z,np.zeros((n,2)),GRIS);[B.tube([o(a,rr,.458) for a in A],.0035,PE,4,GRIS) for rr in(.25,.20,.15,.10)];[B.tube([o(a,.05,.459),o(a,.268,.459)],.004,PE,4,GRIS) for a in np.arange(0,6.2,math.pi/4)]
    [B.boite(R(q.p(.315,v,.44),q.x,N3(q.y*.8-q.z*.6)),-.115,.115,-.017,.017,0,.004,PE,"xXyYZ",GRIS) for v in np.arange(-.24,.10,.043)];B.boite(q,.20,.43,.14,.27,.44,.447,PE,"xXyYZ",GRIS);sg(B,q,'danger',.255,.205,.07,dz=.4485);[B.boulon(q.p(u,v,.44),q.z,.007,PE,SOMBRE) for u in(-.44,.44) for v in(-.28,.27)]
    [B.boite(R(q.p(s*.46,v,.28),q.z*-s,N3(q.y*.8-q.x*.5*s)),-.12,.12,-.015,.015,0,.004,PE,"yYZ",GRIS) for s in(-1,1) for v in np.arange(-.22,.2,.05)]
    B.tube([q.p(.46,-.16,.22),q.p(.56,-.17,.22),q.p(.60,-.26,.16),q.p(.60,-.42,.06),q.p(.60,-.48,-.02)],.026,PE,7,CREME);B.tube([q.p(.46,-.23,.22),q.p(.52,-.24,.22),q.p(.55,-.32,.14),q.p(.55,-.46,.05),q.p(.55,-.50,-.02)],.018,PE,6,NOIR);B.boite(q,.50,.66,-.55,-.41,0,.018,PE,"xXyYZ",GRIS);B.tube([q.p(.38,-.31,.2),q.p(.38,-.40,.12),q.p(.38,-.46,.03),q.p(.38,-1.5,.03)],.010,PE,5,GRIS)
    sr(B,r,'run2',x-.30,y-.95,.55,1.15,.006);sr(B,r,'run3',x+.36,y-1.25,.45,1.1,.0065);sr(B,r,'mousse',x+.38,y-1.75,.5,.5,.007)
def grille_aer(B,r,x,y,w=.8,h=.5):
    if B.loin: return
    q=r.a(x,y);B.boite(q,-w/2,w/2,-h/2,h/2,0,.03,PE,"xXyYZ",SOMBRE);B.pres and[B.boite(R(q.p(0,z,.03),q.x,N3(q.y*.8-q.z*.5)),-w/2+.04,w/2-.04,-.03,.03,0,.006,PE,"yYZ",GRIS) for z in np.arange(-h/2+.07,h/2-.03,.07)];sg(B,r,'coule',x,y-h/2-.4,w,.9,.005)
def coffret(B,r,x,y):
    if B.loin: return
    q=r.a(x,y);B.boite(q,-.3,.3,-.42,.42,0,.2,PE,"xXyYzZ",GRIS,ch=.012);sg(B,q,'danger',0,.1,.24,dz=.203);B.pres and(B.tube([q.p(0,.42,.08),q.p(0,2.6,.08)],.022,PE,6,GRIS),B.tube([q.p(.14,-.42,.08),q.p(.14,-y+.02,.08)],.03,PE,6,SOMBRE),B.boite(q,.22,.26,-.06,.06,.2,.23,PE,"xXyYZ",SOMBRE))
def descente(B,r,x,h):
    if B.loin: return
    B.tuyau([r.p(x,h,.12),r.p(x,.35,.12),r.p(x,.12,.3)],.055,PE,VERT if x>0 else GRIS,8);sg(B,r,'coule',x,1.2,.7,2.,.004)
def habille(B,r,L,T=(),g=0,haut=5.,plinthe=True):
    """No bare wall: every 4 m something hangs on it, clear of the openings T (a0, a1, z0, z1). r starts at a=0."""
    q=B.loc((g,1,2));K=['coffret','grille','clim','desc','affiche','lampe','tuyaux','grille','clim'];i=g;a=1.3
    if plinthe and not B.moyen: [sg(B,r,'bas',x+1.25,.42,2.6,.85,.007) for x in np.arange(0,L-1.2,2.5) if not any(t[0]<x+2.4 and t[1]>x+.1 and t[2]<.8 for t in T)];[rouille(B,r,x-1.,x+1.,max(.9,haut-2.6),haut,g*131+int(x*10),2,0,1,.006) for x in np.arange(1.8,L-1,3.7) if not any(t[0]<x+.8 and t[1]>x-.8 and t[3]>haut-2.4 for t in T)]
    while a<L-.7:
        k=K[i%len(K)];i+=1;lib=lambda z0,z1,w:not any(t[0]-.15<a+w and t[1]+.15>a-w and t[2]<z1 and t[3]>z0 for t in T)
        if k=='coffret' and lib(0,2.5,.4): coffret(B,r,a,1.45)
        elif k=='grille' and lib(.2,1.2,.6): grille_aer(B,r,a,.62)
        elif k=='clim' and lib(2.2,3.4,.6): clim(B,r,a,2.85)
        elif k=='desc' and lib(0,haut,.25): descente(B,r,a,haut-.1)
        elif k=='affiche' and lib(1.,2.4,.7): sg(B,r,('n07','n12','atelier','q4')[i%4],a,1.75,1.1,dz=.01)
        elif k=='lampe' and lib(2.6,3.4,.4): B.hublot(r,a,2.95)
        elif k=='tuyaux' and lib(.4,1.1,1.6): [B.tuyau([r.p(a-1.6,z,.12),r.p(a+1.6,z,.12)],.04,PE,c,8) for z,c in((.55,ROUGE),(.72,GRIS))] if not B.loin else None
        a+=q.uniform(2.1,3.)
# ---------- writing ----------
def fab(P,nom,f,rayons=20,occ=None,graine=3,plus=None):
    import time;t0=time.time();a=dict(parts={},lamps=[],plein=1);bil={}
    for couche,lo,mo in(("near",0,0),("moyen",0,1),("far",1,0)):
        B=Kit(graine,bool(lo),bool(mo));f(B);T={}
        for(l,m),v in B.T.items():
            A=np.concatenate(v);s_=np.linalg.norm(np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]),axis=1);A=A[s_>2e-6]
            if m in NEUVES: k=COTE.get(m,1)/COTE[NEUVES[m]];A=A.copy();A[...,6:8]*=k;m=NEUVES[m]
            if len(A): T.setdefault(('near',m),[]).append(A)
        if lo: T={k:v for k,v in T.items() if k[1] not in(GR,GT,'ind_flaque')} if len(T)>2 else T
        B.T=T;oc=None
        if occ is not None and len(occ): Z_=np.zeros((len(occ),3,9));Z_[...,:3]=occ;Z_[...,5]=1;B.T[('occ',MB)]=[Z_]
        K,C=base.couleurs(B,7,rayons if couche=='near' else max(6,rayons//2));[(K.pop(k),C.pop(k,None)) for k in list(K) if k[0]=='occ']
        for v in K.values():                       # a normal of no length (tubes that turn back) gives a point that is not a number: one of them blackens the whole picture
            z_=np.linalg.norm(v[...,3:6],axis=2)<.05
            if z_.any(): fn=np.cross(v[:,1,:3]-v[:,0,:3],v[:,2,:3]-v[:,0,:3]);fn/=np.linalg.norm(fn,axis=1)[:,None]+1e-12;v[...,3:6]=np.where(z_[...,None],fn[:,None],v[...,3:6])
        a['parts'][couche]=[P.part(m,v,C[(l,m)]) for(l,m),v in sorted(K.items(),key=lambda q:q[0][1])];bil[couche]=sum(len(v) for v in K.values())
        if couche=='near': G=B;Q=np.concatenate([v[...,:3].reshape(-1,3) for v in K.values()]);nd=len(K)
    col=np.array(G.col,np.float32) if G.col else np.zeros((0,3,3),np.float32);a['col']=dict(n=len(col),p=P.store(col.reshape(-1)) if len(col) else 0);a['taille']=[round(float(v),2) for v in(*Q.min(0),*Q.max(0))];a['pied']=[a['taille'][i] for i in(0,1,3,4)]
    a['lamps']=[[round(float(v),2) for v in l[:3]] for l in G.lampes];a['dedans']=[[round(float(v),2) for v in b] for b in G.dedans];a.update(plus or {});P.assets[nom]=a;print('FAIT',nom,bil,'dessins',nd,'col',len(col),'%.2f Mo %.0f s'%(len(P.blob)/1e6,time.time()-t0),flush=True)
def ecrit(P,f): import batir as b;P.ecrit(PN+f,{**b.MATS,**MATS31})
KIT={**{'tf_conteneur_%s%s'%(c,s):(lambda B,c=c,g=g:conteneur(B,c,g)) for c in PT for s,g in(('','f'),('_ouvert','o'),('_traversant','t'))},
 **{'tf_conteneur_%s_plie'%c:(lambda B,c=c:conteneur(B,c,'t',0,270)) for c in('bleu','creme')},
 **{'tf_conteneur_%s_b'%c:(lambda B,c=c:conteneur(B,c,'f',1)) for c in PT},
 'tf_palette':palette,'tf_planches':planches,'tf_caisse_g':lambda B:caisse(B,1.4,1.1,1.1),'tf_caisse_p':lambda B:caisse(B,.8,.7,.7,'f4'),'tf_bidons_bleus':lambda B:bidons(B,'bleu'),'tf_bidons_uses':lambda B:bidons(B,'use'),'tf_muret':muret,'tf_bloc':bloc,'tf_grillage':grillage,'tf_escalier':escalier_,'tf_passerelle':passerelle_,'tf_rampe':rampe_,'tf_benne':benne_,'tf_bobine':bobine_,'tf_chariot':chariot_,'tf_citerne':citerne_}
def porte_(B):
    r=R((0,0,0),(1,0,0),(0,0,1));B.boite(r,0,1.0,0,2.1,-.025,.025,PE,"xXyYzZ",ROUGE)
    for q in(r,R((1.,0,0),(-1,0,0),(0,0,1))): [B.boite(q,.1,.9,a,b,.025,.036,PE,"xXyYZ",ROUGE) for a,b in((.14,.95),(1.08,1.94))];B.boite(q,.82 if q is r else .06,.94 if q is r else .18,1.0,1.03,.03,.09,PE,"xXyYzZ",GRIS);sg(B,q,'f4',.5,1.5,.3,dz=.038);sg(B,q,'bas',.5,.3,.9,.55,.0375)
def sacs_(B):
    from objets import sacs
    for x,n in((-.68,10),(.68,9)):
        c=CREME if x<0 else OCRE
        if B.pres: sacs(B,x,0,0,0,2,2,n,.62,.58,.155,c)
        else: B.boite(SOL,x-.6,x+.6,-.4,.4,0,.144,WC,"xXyY");[B.boite(SOL,x-.61+.02*(i%2),x+.61-.02*(i%2),-.57+.02*(i%2),.57-.02*(i%2),.144+i*.155*n/3,.144+(i+1)*.155*n/3,'ind_toile',"xXyYZ",c) for i in range(3)];B.bloc(SOL,x-.62,x+.62,-.58,.58,0,.144+n*.155)
def mat_(B):
    B.boite(R((0,0,0),(1,0,0),(0,1,0)),-.5,.5,-.5,.5,-.3,.7,MB,"xXyYZ",ch=.03);H=9.2;B.tube([(0,0,.7),(0,0,4.6),(0,0,H)],[.12,.10,.075],PE,10,GRIS);B.boite(SOL,-1.3,1.3,-.05,.05,H-.12,H,PE,"xXyYzZ",GRIS);r=R((0,-.5,0),(1,0,0),(0,0,1));sg(B,r,'raies',0,.45,.98,.24,.005);sg(B,r,'bas',0,.14,.96,.34,.004)
    for x in(-1.1,-.4,.4,1.1): q=R((x,-.1,H+.14),(1,0,0),N3(V3(0,-.5,.8)));B.boite(q,-.24,.24,-.17,.17,-.10,.06,PE,"xXyYzZ",SOMBRE);B.loin or B.face(q,[(-.2,-.13,-.101),(-.2,.13,-.101),(.2,.13,-.101),(.2,-.13,-.101)],LA_)
    if B.pres: [B.tube([(-.13,-.10,z),(.13,-.10,z)],.012,PE,4,SOMBRE) for z in np.arange(1.2,8.8,.4)];B.platine(R((0,0,.7),(1,0,0),(0,1,0)),.4,.4,.02,PE,SOMBRE);coffret(B,R((0,-.12,0),(1,0,0),(0,0,1)),0,1.9)
    B.bloc(SOL,-.5,.5,-.5,.5,0,.7);B.bloc(SOL,-.12,.12,-.12,.12,.7,H)
def palissade(B,m,L=4.,H=2.5,g=0,t=GRIS):
    """a solid fence of ribbed sheet on its footing, seen from both sides (dark net panels looked black from far)"""
    A=R((0,0,0),(1,0,0),(0,0,1));Z=R((0,0,0),(-1,0,0),(0,0,1));B.boite(SOL,-L/2,L/2,-.15,.15,-.7,.24,MB,"xXyYZ",ch=.02)
    for i,r in enumerate((A,Z)): B.nappe(r,-L/2,L/2,.24,H,m,0,"tole",dz=.022,rangs=(.24,1.),dec=(g*1.31+i*.8,g*.4),amp=.02);rouille(B,r,-L/2+.1,L/2-.1,.26,H-.04,g*17+i*5+400,3,2,2,.024);sg(B,r,'bas',.3-i*.6,.5,3.2,.6,.0235);sr(B,r,'terre',-.3+i*.6,.12,3.2,.36,.152)
    B.boite(SOL,-L/2,L/2,-.045,.045,H-.02,H+.05,PE,"xXyYzZ",t)
    for x in(-L/2+.05,L/2-.05): B.boite(SOL,x-.05,x+.05,-.075,.075,.2,H+.12,PE,"xXyYZ",t)
    if B.pres: [B.boite(Z,x-.03,x+.03,.24,H,.0,.055,PE,"xXyYZ",t) for x in(-.9,.9)];[B.boulon(r.p(x,z,.024),r.z,.012,PE,SOMBRE) for r in(A,Z) for z in(.5,1.4,2.3) for x in np.arange(-1.76,1.8,.5715)]
    k=g%4
    if k==0: sg(B,A,'n07',-.6,1.5,1.2,dz=.028)
    elif k==1: sg(B,A,'raies',0,1.0,3.7,.30,.028)
    elif k==2: sg(B,A,'marnac',.2,1.62,2.4,dz=.028)
    B.bloc(SOL,-L/2,L/2,-.15,.15,-.7,.24);B.bloc(SOL,-L/2,L/2,-.05,.05,.24,H+.05)
def mur_(B,L=4.,H=3.1,g=0):
    """a stretch of old yard wall: brick or painted brick between two piers, concrete cap"""
    m=(MQ,MC)[g%2];A=R((0,0,0),(1,0,0),(0,0,1));Z=R((0,0,0),(-1,0,0),(0,0,1));e=.14
    for i,r in enumerate((A,Z)): B.nappe(r,-L/2,L/2,-.7,H,m,0,"plat",dz=e,rangs=(-.7,.5,1.6),pas=1.,dec=(g*1.7+i*.9,i*.5));B.boite(r,-L/2,L/2,-.7,.38,e,e+.05,MB,"xXyYZ",ch=.015);sg(B,r,'bas',-.4+i*.8,.72,3.2,.7,e+.004);rouille(B,r,-L/2+.3,L/2-.3,1.2,H,g*19+i*7+700,2,0,0,e+.005);sr(B,r,'mousse',1.1-i*1.8,.55,1.2,.7,e+.054);sr(B,r,'terre',.2,.1,3.4,.42,e+.053)
    for x in(-L/2,L/2): B.boite(R((x,0,0),(1,0,0),(0,1,0)),-.22,.22,-.22,.22,-.7,H+.08,m,"xXyYZ",ch=.01)
    B.boite(SOL,-L/2,L/2,-.21,.21,H,H+.10,MB,"yYzZ",ch=.015);[B.boite(SOL,x-.27,x+.27,-.27,.27,H+.06,H+.17,MB,"xXyYzZ",ch=.015) for x in(-L/2,L/2)]
    if g%4==0: sg(B,A,'nom',0,1.95,3.2,.42,e+.006)
    elif g%4==1: sg(B,A,'atelier',-.2,1.9,1.5,dz=e+.006)
    elif g%4==2: sg(B,A,'q4',.5,1.8,1.3,dz=e+.006)
    B.bloc(SOL,-L/2,L/2,-e,e,-.7,H+.1);[B.bloc(SOL,x-.22,x+.22,-.22,.22,-.7,H+.17) for x in(-L/2,L/2)]
def remorque(B,c='bleu',va=0):
    """a road trailer left on its legs, a container on its back: a true obstacle, higher than a man"""
    h=1.16;sv,co=B.dep,B.col;B.col=[];B.dep=lambda P:np.asarray(P,float)+V3(0,0,h);conteneur(B,c,'f',va);B.dep=sv;B.col=co
    for y in(-.5,.5): (B.boite(SOL,-3.1,3.1,y-.06,y+.06,.86,h,PE,"xXyYzZ",SOMBRE) if not B.pres else B.ipe((-3.1,y,1.01),(3.1,y,1.01),(0,0,1),.30,.14,PE,SOMBRE))
    if not B.loin: [B.boite(SOL,x-.05,x+.05,-1.16,1.16,1.0,1.14,PE,"xXyYzZ",SOMBRE) for x in(-3.,-1.6,-.2,1.2,2.4,3.)]
    n=20 if B.pres else 10 if B.moyen else 7
    for x in(-2.35,-1.25):
        B.tube([(x,-1.,.5),(x,1.,.5)],.07,PE,8,SOMBRE)
        for s in(-1,1):
            B.tube([(x,s*.70,.5),(x,s*1.16,.5)],.49,PE,n,NOIR,True)
            if not B.loin: B.tube([(x,s*1.10,.5),(x,s*1.175,.5)],.26,PE,n,GRIS,True)
            if B.pres:
                B.tube([(x,s*1.15,.5),(x,s*1.22,.5)],.09,PE,9,SOMBRE,True);[B.boulon((x+.17*math.cos(a),s*1.176,.5+.17*math.sin(a)),(0,s,0),.022,PE,SOMBRE) for a in np.arange(0,6.2,math.pi/4)]
                A=np.linspace(.25,math.pi-.25,8);[quad(B,[(x+.58*math.cos(a),s*.68,.5+.58*math.sin(a)),(x+.58*math.cos(b_),s*.68,.5+.58*math.sin(b_)),(x+.58*math.cos(b_),s*1.2,.5+.58*math.sin(b_)),(x+.58*math.cos(a),s*1.2,.5+.58*math.sin(a))],(math.cos((a+b_)/2),0,math.sin((a+b_)/2)),PE,NOIR) for a,b_ in zip(A,A[1:])]
    for s in(-1,1):
        B.boite(SOL,1.75,1.89,s*.72-.07,s*.72+.07,.06,1.0,PE,"xXyYzZ",GRIS);B.boite(SOL,1.62,2.02,s*.72-.16,s*.72+.16,0,.06,PE,"xXyYZ",SOMBRE)
        if not B.loin: r=R((0,s*1.16,0),(-s,0,0),(0,0,1));[B.boite(r,*((-1.5,.6) if s>0 else(-.6,1.5)),z,z+.10,-.04,0,PE,"xXyYzZ",GRIS) for z in(.55,.80)];B.boite(r,*((-1.55,-.75) if s>0 else(.75,1.55)),.48,.98,-.42,-.045,PE,"xXyYzZ",(VERT,SOMBRE)[va],ch=.02);sg(B,r,'raies',0,1.075,5.8,.12,.004)
    b=R((-3.06,0,0),(0,-1,0),(0,0,1));B.boite(b,-1.15,1.15,.50,.64,.0,.08,PE,"xXyYzZ",GRIS);sg(B,b,'raies',0,.57,2.3,.13,.084)
    if not B.loin: [B.boite(b,s*.85-.18,s*.85+.18,.74,.86,0,.05,PE,"xXyYzZ",ROUGE) for s in(-1,1)];B.boite(b,-.26,.26,.72,.84,0,.03,PE,"xXyYzZ",CREME);B.tube([(3.1,0,1.0),(3.45,0,.98)],.05,PE,8,SOMBRE,True)
    B.bloc(SOL,-3.03,3.03,-1.22,1.22,.35,h+2.59);[B.bloc(SOL,x-.49,x+.49,-1.18,1.18,0,.98) for x in(-2.35,-1.25)];B.bloc(SOL,1.6,2.05,-.9,.9,0,.4)
KIT.update(tf_porte=porte_,tf_sacs=sacs_,tf_mat=mat_)
for i,(k,m,t_) in enumerate((('tole',MT,SOMBRE),('bleue',PT['bleu'],GRIS),('creme',PT['creme'],SOMBRE),('verte',PT['vert'],GRIS))): KIT['tf_palissade_'+k]=lambda B,m=m,i=i,t_=t_:palissade(B,m,g=i,t=t_)
for i in range(4): KIT['tf_mur_%d'%(i+1)]=lambda B,i=i:mur_(B,g=i)
if __name__=='__main__':
    P=Paquet();N=[n for n in KIT if len(sys.argv)<2 or any(n.startswith(a) for a in sys.argv[1:] if a!='vite')]or list(KIT)
    for n in N:
        try: fab(P,n,KIT[n],6 if 'vite' in sys.argv else 22)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-420:],flush=True)
    ecrit(P,'tf_kit')
