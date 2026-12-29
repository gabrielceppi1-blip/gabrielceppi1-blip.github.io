"""lib_cm.py : matieres, enseignes, balustres, toits de tuile et meubles de CENT-MARCHES, au-dessus de lib_vt (centre-ville) et de quelques outils du stade."""
import lib_vt
from lib_vt import *
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees')
import facade as FA
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/place_cm/';SG='ind_signes_cm';_l='cm_lisse_arm.webp'
def _c(n,c,k,**q): MATV['ind_cm_'+n]=dict(couleur=c,rugosite=.88,metal=0.,verre=False,**q);COTE['ind_cm_'+n]=k;return 'ind_cm_'+n
EN={c:_c(c,'cm_%s_col.webp'%c,4.2) for c in('blanc','creme','ocre','corail','ciel','eau')};PI_=FA.PIERRE;TA_=_c('taille','cm_taille_col.webp',3.,relief='cm_taille_nor.webp',rugosite_metal='cm_taille_arm.webp');DA_=_c('dalle','cm_dalle_col.webp',2.,relief='cm_dalle_nor.webp',rugosite_metal='cm_dalle_arm.webp');DB_=_c('dalle2','cm_dalle2_col.webp',2.,relief='cm_dalle_nor.webp',rugosite_metal='cm_dalle_arm.webp');DL=DA_;lib_vt.DL=DA_;TU_=_c('tuile','cm_tuile_col.webp',2.,relief='cm_tuile_nor.webp',rugosite_metal='cm_tuile_arm.webp');TM_=_c('tomette','cm_tomette_col.webp',1.8)
EN['soleil'],EN['abricot']=EN['ocre'],EN['corail']
MATV[SG]=dict(couleur='cm_signes_col.webp',rugosite=.8,metal=0.,verre=False);COTE[SG]=1.;base.SANS=tuple(base.SANS)+(SG,);CF=SG
C_={**{k:(i%2*512,i//2*80,512,80) for i,k in enumerate(('mairie','theatre','banque','biblio','halle','garage'))},**{k:(i%4*256,240+i//4*64,256,64) for i,k in enumerate(('poste','cafe','librairie','boulangerie','mercerie','pension','luthier','horloger','musique','docteur','bains','coiffeur','funi','guichets','coffres','atelier'))},**{'rue%d'%i:(i*160,496,160,48) for i in range(4)},**{'af%d'%i:(i*128,544,128,192) for i in range(4)},'menu':(512,544,128,192),'horloge':(640,544,200,200),'livres':(0,740,1024,192),**{'tab%d'%i:(843+i%2*90,545+i//2*96,86,92) for i in range(4)},'fresque':(0,934,1024,200),**{k:(i*256,1136,256,64) for i,k in enumerate(('attente','mairie2','sortie','caisse'))}}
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
CR=dict(blanc=EN['blanc'],jaune=EN['creme'],corail=EN['corail'],bleu=EN['ciel'],menthe=EN['eau'],rose=EN['blanc'])
def en(B,r,k,x,y,w,h=None,dz=.012):
    "the blurred sheet of the town is not used here: its posters become ours, its tags and cracks go"
    if k[0]=='a' and k[1:].isdigit(): ec(B,r,'af%d'%(int(k[1:])%4),x,y,min(w,1.15),dz=dz+.01)
lib_vt.en=en
def ec(B,r,k,x,y,w,h=None,dz=.02):
    a,b_,cw,ch=C_[k];h=h or w*ch/cw
    if B.loin and w*h<2.5 or B.moyen and w*h<.3: return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/1280,(a+cw-1)/1024,(b_+ch-1)/1280;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],CF,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def enseigne(B,r,k,x,y,w,t=BLEU): h=w*C_[k][3]/C_[k][2];B.loin or B.boite(r,x-w/2-.06,x+w/2+.06,y-h/2-.06,y+h/2+.06,.02,.12,PE,"xXyYZ",t);ec(B,r,k,x,y,w,dz=.13)
def frigo(B,x,y,z,a,t): r=sols(x,y,z,a);bx(B,r,-.7,.7,-.33,.33,0,2.0,PE,"xXYZ",t,True);bx(B,r,-.64,.64,.2,.24,.15,1.8,PE,"y",BL_);[bx(B,r,-.64,.64,-.2,.2,h,h+.02,PE,"yZ",GRIS) for h in(.15,.55,.95,1.35)];B.face(R(tuple(r.p(0,-.33,0)),tuple(r.x),(0,0,1)),[(-.66,.12),(.66,.12),(.66,1.8),(-.66,1.8)],VE);bx(B,r,-.7,.7,-.34,-.3,1.8,2.,PE,"yzZ",t);B.pres and [B.tour(tuple(r.p(-.55+i*.157,-.05,h+.02)),[(.045,0),(.045,.16),(.02,.22),(0,.23)],PE,6,(ROUGE,ORANGE,VERT,CIELP)[(i//2+int(h*5))%4]) for h in(.15,.55,.95,1.35) for i in range(8)]
def bar(B,x,y,z,a,t,L=5.,k='buvette'):
    """a real counter: tiled front, wooden top, taps, stools, fridges and shelves of bottles behind"""
    r=sols(x,y,z,a);f=R(tuple(r.p(0,-.35,0)),tuple(r.x),(0,0,1));bx(B,r,-L/2,L/2,-.35,.25,0,1.02,PE,"xXyY",t,True);bx(B,r,-L/2-.08,L/2+.08,-.48,.32,1.02,1.09,W_,"xXyYzZ");B.pres and [B.boite(f,-L/2+.1+i*.62,-L/2+.62+i*.62,.14,.9,0,.02,PE,"xXyYZ",BL_) for i in range(int((L-.1)/.62))];bx(B,r,-.6,.2,-.05,.05,1.09,1.42,PE,"xXyYZ",GRIS)
    B.pres and [B.tour(tuple(r.p(-L/2+.6+i*.95,-.95,0)),[(.2,0),(.2,.03),(.03,.05),(.03,.68),(.18,.7),(.18,.76),(0,.76)],PE,8,(ROUGE,JPALE,CIELP)[i%3]) for i in range(int(L/.95))];frigo(B,*r.p(-L/2+.75,1.55,0)[:2],z,a,t);bx(B,r,-L/2+1.6,L/2,1.3,1.85,0,.92,PE,"xXyY",BL_,True);bx(B,r,-L/2+1.58,L/2,1.26,1.85,.92,.96,W_,"xXyYZ");g=R(tuple(r.p(0,1.84,0)),tuple(r.x),(0,0,1))
    for h in(1.4,1.8): bx(B,r,-L/2+1.7,L/2-.1,1.6,1.84,h,h+.03,W_,"xXyzZ");B.pres and [B.tour(tuple(r.p(-L/2+1.85+i*.19,1.72,h+.03)),[(.045,0),(.045,.17),(.018,.23),(.018,.29),(0,.29)],PE,6,(VERT,ORANGE,BORDEAUX,JPALE,BL_)[(i*3+int(h*9))%5]) for i in range(int((L-2.)/.19)) if (i*5+int(h*3))%7]
    ec(B,g,k,L*.12,2.45,2.4)

def balustre(B,p,q,z,h=1.0,plein=False):
    """stone balustrade: plinth, turned balusters, coping, a pier every 3 m"""
    r,L=repere(p,q);r=r.a(0,z,0)
    if L<.25: return
    B.boite(r,0,L,0,.16,-.13,.13,PI_,"xXyYzZ");B.boite(r,-.02,L+.02,h-.14,h,-.16,.16,PI_,"xXyYzZ");B.bloc(r,0,L,0,h,-.13,.13,"xXzZY");n=max(1,round(L/3.))
    [B.boite(r,x-.17,x+.17,0,h+.06,-.18,.18,PI_,"xXYzZ") for i in range(n+1) for x in(min(max(L*i/n,.17),L-.17),)]
    if plein or not B.pres: B.boite(r,0,L,.16,h-.14,-.05,.05,PI_,"zZ");return
    m=max(1,round(L/.30));[B.tour(tuple(r.p(L*(i+.5)/m,.16,0)),[(.045,0),(.095,.20),(.04,.48),(.075,h-.31)],PI_,5) for i in range(m)]
def dec(P,D):
    """outline moved edge by edge (positive: outwards)"""
    n=len(P);H=[]
    for i in range(n): p,q=np.array(P[i],float),np.array(P[(i+1)%n],float);u=(q-p)/np.linalg.norm(q-p);m=np.array([u[1],-u[0]]);H.append((m,m@p+D[i]))
    return [tuple(np.linalg.solve(np.array([H[i-1][0],H[i][0]]),np.array([H[i-1][1],H[i][1]]))) for i in range(n)]
def toit_v(B,P,zs,dz,K,T=(),sol=TM_,deb=.5,l=1.9):
    """old roof one walks on: tiled slopes on the free sides (K: s = slope, m = party wall), a flat drying terrace in the middle; closed underneath"""
    pt=dz/l;E=dec(P,[deb if k=='s' else 0 for k in K]);I_=dec(P,[-l if k=='s' else 0 for k in K]);ze=lambda k:zs-(deb*pt if k=='s' else 0)
    dalle_poly(B,I_,zs+dz,.10,list(T),sol,EN['blanc'],2.6)
    for i,k in enumerate(K):       # straight sides: a stone cornice and a row of tiles laid flat on the edge
        if k=='w': j_=(i+1)%len(P);e0,e1=[.14 if K[q]!='s' else 0. for q in(i-1,j_)];r,L=repere(I_[i],I_[j_]);B.boite(r,-e0,L+e1,zs+dz-.24,zs+dz-.06,-.02,.16,PI_,'xXyYZ');B.boite(r,-e0-.05,L+e1+.05,zs+dz-.06,zs+dz+.05,-.30,.24,TU_,'xXyYzZ')
    for i,k in enumerate(K):
        j=(i+1)%len(P);n=V3(P[j][1]-P[i][1],P[i][0]-P[j][0],0);n=n/np.linalg.norm(n)
        if k!='s': quad(B,[(*P[i],zs-.02),(*P[j],zs-.02),(*I_[j],zs+dz),(*I_[i],zs+dz)],n,EN['creme'],bute=True);continue
        e=zs-deb*pt;a,b_,c,d=(*E[i],e),(*E[j],e),(*I_[j],zs+dz),(*I_[i],zs+dz);N=N3(n*pt+V3(0,0,1));L=math.dist(E[i],E[j]);m=max(1,round(L/3.)) if B.pres else 1;f=lambda u,v,t:tuple(np.array(u)+(np.array(v)-np.array(u))*t)
        [quad(B,[f(a,b_,s/m),f(a,b_,(s+1)/m),f(d,c,(s+1)/m),f(d,c,s/m)],N,TU_) for s in range(m)];B.bute([a,b_,c,d]);w=(*P[j],zs-.06),(*P[i],zs-.06);quad(B,[(a[0],a[1],e-.12),(b_[0],b_[1],e-.12),w[0],w[1]],-N,W_);quad(B,[(a[0],a[1],e-.12),(b_[0],b_[1],e-.12),b_,a],n,PE,VERT);B.bute([w[1],w[0],(b_[0],b_[1],e-.12),(a[0],a[1],e-.12)])
        if B.pres: B.tube([V3(*a)+n*.07-V3(0,0,.04),V3(*b_)+n*.07-V3(0,0,.04)],.07,PE,6,(BRUN,GRIS)[i%2])
        for u,v in((a,d),): B.loin or (K[i-1]=='s' and B.barre(u,v,(0,0,1),.22,.12,TU_))
def bandeau(B,r,L,y,h=.16,s=.10,m=None): B.boite(r,-s*.5,L+s*.5,y,y+h,-.02,s,m or PI_,"xXyYZ")
def chaine(B,r,L,z0,z1):
    """dressed stones at both ends of a front"""
    if B.loin: return
    n=max(2,round((z1-z0)/(.42 if B.pres else 1.7)));e=(z1-z0)/n;[B.boite(r,*((0,w) if s else (L-w,L)),z0+i*e+.012,z0+(i+1)*e-.012,0,.035,PI_,"xXyYZ") for i in range(n) for s in(0,1) for w in((.52,.34)[i%2],)]
def ferronnerie(B,r,a0,a1,z,l=.75,t=SOMBRE,fl=False):
    """a small iron balcony on two brackets, flower box"""
    B.boite(r,a0,a1,z-.13,z,0,l,PI_,"xXyYZ");B.pres and B.bloc(r,a0,a1,z-.13,z,0,l);P=[r.p(a0+.04,z,.02),r.p(a0+.04,z,l-.05),r.p(a1-.04,z,l-.05),r.p(a1-.04,z,.02)]
    if B.loin: return
    for p,q in zip(P,P[1:]):
        L=np.linalg.norm(q-p);k=max(1,round(L/.16)) if B.pres else 2;B.barre(p+V3(0,0,1.),q+V3(0,0,1.),(0,0,1),.05,.04,PE,t);B.barre(p+V3(0,0,.12),q+V3(0,0,.12),(0,0,1),.03,.03,PE,t);B.bute_barre(p+V3(0,0,.97),q+V3(0,0,.97),.03);B.bute_barre(p+V3(0,0,.5),q+V3(0,0,.5),.03);[B.tube([p+(q-p)*i/k,p+(q-p)*i/k+V3(0,0,1.)],.011,PE,3,t) for i in range(k+1)]
    if fl and B.pres: jard(B,r,(a0+a1)/2,z+.62,(a1-a0)*.8,l+.10)
def jard(B,r,x,y,w,d=.17,g=0):
    """window box with geraniums"""
    if B.loin: return
    B.boite(r,x-w/2,x+w/2,y-.2,y,d-.12,d+.12,PE,"xXyYzZ",ORANGE)
    if B.pres: q=random.Random(int(x*31+y*7+g));n=max(3,round(w/.17));[B.tour(tuple(r.p(x-w/2+w*(i+.5)/n,y-.02,d+q.uniform(-.05,.05))),[(.09,0),(.13,.10),(.05,.22)],PE,5,(VERT,ROUGE,VTENDRE,ROSE,VERT,BL_)[(i*5+int(x*3))%6]) for i in range(n)]
# ---------- meubles ----------
def rayon(B,x,y,z,a,t,L=2.,H=2.2,k='livres'):
    """a wall of books: wooden case, the books drawn on a sunk panel, a few pulled out"""
    r=sols(x,y,z,a);q=random.Random(int(x*13+y*7+z));bx(B,r,-L/2,L/2,.12,.19,0,H,W_,"yYXxZ");[bx(B,r,u,u+.05,-.19,.19,0,H,W_,"xXyYZ") for u in(-L/2,L/2-.05)];bx(B,r,-L/2-.03,L/2+.03,-.22,.19,H,H+.08,W_,"xXyYzZ");bx(B,r,-L/2+.05,L/2-.05,-.19,.12,0,.12,W_,"yZ");B.bloc(r,-L/2,L/2,-.19,.19,0,H,"xXyYZ");f=R(tuple(r.p(0,.02,0)),tuple(r.x),(0,0,1));u0=q.random()*(1-L/5.4);hh=(H-.14)/4;[bx(B,r,-L/2+.05,L/2-.05,-.17,.12,.12+i*hh-.02,.12+i*hh+.015,W_,"yzZ") for i in range(1,4)]
    v0,v1=741/1280,931/1280;B.face(f,[(-L/2+.05,.13),(L/2-.05,.13),(L/2-.05,H-.01),(-L/2+.05,H-.01)],SG,0,uv=np.array([(u0,v1),(u0+L/5.4,v1),(u0+L/5.4,v0),(u0,v0)]))
def lecture(B,x,y,z,a,t):
    r=sols(x,y,z,a);tab(B,x,y,z,a,t,1.7,4)
    if B.pres: B.tour(tuple(r.p(0,0,.75)),[(.09,0),(.02,.03),(.02,.32)],PE,8,JAUNE);B.tour(tuple(r.p(0,0,1.02)),[(.17,0),(.05,.15),(0,.15)],PE,10,VERT);[bx(B,r.a(u,v,.75).rz(g),-.14,.14,-.10,.10,0,h,PE,"xXyYZ",c) for u,v,g,h,c in((-.5,.1,.3,.05,ROUGE),(.55,-.12,-.2,.09,BLEU),(.3,.2,.7,.03,BL_))]
def guichet(B,x,y,z,a,t,L=2.8):
    """a counter with a wooden and brass screen"""
    r=sols(x,y,z,a);bx(B,r,-L/2,L/2,-.3,.3,0,1.02,W_,"xXyY",0,True);bx(B,r,-L/2-.05,L/2+.05,-.4,.36,1.02,1.08,W_,"xXyYzZ");n=2;bx(B,r,-L/2,L/2,-.04,.04,2.02,2.14,W_,"xXyYzZ");[bx(B,r,u-.04,u+.04,-.04,.04,1.08,2.02,W_,"xXyY") for u in np.linspace(-L/2+.04,L/2-.04,n+1)];B.pres and [B.tube([r.p(u,0,1.3),r.p(u,0,2.02)],.010,PE,4,JAUNE) for u in np.arange(-L/2+.16,L/2-.1,.13)];[bx(B,r,u-.5,u+.5,-.33,-.3,.14,.88,PE,"xXyYZ",t) for u in(-L/4,L/4)]
def coffre_mur(B,x,y,z,a,t):
    """safe-deposit boxes"""
    r=sols(x,y,z,a);bx(B,r,-1.,1.,-.2,.2,0,2.1,PE,"xXyYZ",GRIS,True);B.loin or [bx(B,r,-.94+i*.38,-.6+i*.38,-.225,-.2,.10+j*.33,.38+j*.33,PE,"xXyYZ",(SOMBRE,JAUNE,GRIS)[(i*3+j*2)%5%3] if (i*3+j*2)%5<1 else (GRIS,BL_)[(i+j)%2]) for i in range(5) for j in range(6)]
def pains(B,x,y,z,a,t,L=2.4):
    """bakery case: glass, trays of loaves; baskets of baguettes above"""
    r=sols(x,y,z,a);bx(B,r,-L/2,L/2,-.32,.32,0,.5,PE,"xXyYZ",BL_,True);bx(B,r,-L/2,L/2,-.02,.32,.5,1.12,W_,"xXyYZ",0,True);bx(B,r,-L/2,L/2,-.32,.32,1.12,1.17,W_,"xXyYzZ");B.face(R(tuple(r.p(0,-.31,0)),tuple(r.x),(0,0,1)),[(-L/2,.5),(L/2,.5),(L/2,1.12),(-L/2,1.12)],VE)
    if B.pres: [B.tour(tuple(r.p(-L/2+.2+i*.27,-.17,.5+.02)),[(.10,0),(.115,.05),(.05,.11),(0,.12)],PE,7,(OCRE,ORANGE,BRUN)[(i+j)%3]) for j in(0,) for i in range(int(L/.27))];[B.tube([r.p(-L/2+.25+i*.11,.05,1.18),r.p(-L/2+.21+i*.13,.14,1.72)],.035,PE,5,(OCRE,ORANGE)[i%2]) for i in range(int(L/.16))]
def four(B,x,y,z,a,t):
    r=sols(x,y,z,a);bx(B,r,-1.1,1.1,-.6,.6,0,2.2,PI_,"xXyYZ",0,True);bx(B,r,-1.2,1.2,-.66,.6,1.05,1.15,PI_,"xXyYzZ");bx(B,r,-.45,.45,-.63,-.6,1.2,1.75,PE,"xXyYZ",SOMBRE);bx(B,r,-.38,.38,-.65,-.63,1.27,1.62,PE,"y",ORANGE);[bx(B,r,u,u+.7,-.55,-.05,.06,.85,W_,"yZ") for u in(-.9,.2)]
def billard(B,x,y,z,a,t):
    r=sols(x,y,z,a);bx(B,r,-1.25,1.25,-.68,.68,.62,.84,W_,"xXyYzZ",0,True);bx(B,r,-1.13,1.13,-.56,.56,.84,.852,'ind_toile',"Z",VERT);[bx(B,r,u-.08,u+.08,v-.08,v+.08,0,.62,W_,"xXyY") for u in(-1.05,1.05) for v in(-.5,.5)];B.pres and [B.tour(tuple(r.p(u,v,.852)),[(.0,0),(.035,.02),(.035,.045),(0,.065)],PE,6,c) for u,v,c in((-.6,.1,BL_),(.5,.05,ROUGE),(.62,.12,JAUNE),(.6,-.06,BLEU))]
def colis(B,x,y,z,a,t):
    """sorting frame: pigeonholes with letters, parcels at its foot"""
    r=sols(x,y,z,a);bx(B,r,-1.,1.,.12,.17,0,2.,W_,"yYXxZ");B.bloc(r,-1.,1.,-.17,.17,0,2.,"xXyYZ");[bx(B,r,-1.,1.,-.17,.12,.75+i*.31,.77+i*.31,W_,"yzZX") for i in range(5)];[bx(B,r,-1.+i*.4-.012,-1.+i*.4+.012,-.17,.12,.0 if i in(0,5) else .75,2.,W_,"xXy") for i in range(6)];q=random.Random(int(x*9+y));B.pres and [bx(B,r,-.95+i*.4,-.95+i*.4+q.uniform(.12,.3),-.14,.1,.78+j*.31,.78+j*.31+q.uniform(.04,.2),PE,"XxyZ",q.choice((BL_,CREME,OCRE,CIELP))) for i in range(5) for j in range(4) if q.random()<.8];[bx(B,r,u-.2,u+.2,-.18,.1,0,h,WC,"xXyYZ") for u,h in((-.65,.35),(-.1,.5),(.55,.3))]
def piano(B,x,y,z,a,t):
    r=sols(x,y,z,a);bx(B,r,-.75,.75,-.02,.3,0,1.2,W_,"xXyYZ",0,True);bx(B,r,-.75,.75,-.32,-.02,.62,.74,W_,"xXyYzZ",0,True);bx(B,r,-.68,.68,-.30,-.06,.74,.755,PE,"yZ",BL_);B.pres and [bx(B,r,-.64+i*.09,-.6+i*.09,-.2,-.06,.755,.775,PE,"xXyYZ",NOIR) for i in range(15) if i%7 not in(2,6)];bx(B,r,-.3,.3,-.85,-.5,.44,.5,'ind_toile',"xXyYzZ",ROUGE);[bx(B,r,u-.03,u+.03,-.7,-.64,0,.44,W_,"xXyY") for u in(-.22,.22)]
def horloges(B,x,y,z,a,t):
    """a tall clock between two smaller ones"""
    r=sols(x,y,z,a);f=R(tuple(r.p(0,-.17,0)),tuple(r.x),(0,0,1))
    for u,w,h in((-.62,.4,1.6),(0,.52,2.2),(.62,.42,1.8)): bx(B,r,u-w/2,u+w/2,-.16,.18,0,h,W_,"xXyYZ",0,True);bx(B,r,u-w/2-.04,u+w/2+.04,-.19,.18,h-.05,h+.03,W_,"xXyYzZ");ec(B,f,'horloge',u,h-.32,w*.84,dz=.012);bx(B,r,u-w*.3,u+w*.3,-.17,-.16,.3,h-.68,PE,"y",(BRUN,JPALE,BRUN)[int(u*2)%3])
def etabli_(B,x,y,z,a,t):
    r=sols(x,y,z,a);bx(B,r,-.95,.95,-.36,.36,.82,.92,W_,"xXyYzZ",0,True);[bx(B,r,u-.06,u+.06,v-.06,v+.06,0,.82,W_,"xXyY") for u in(-.85,.85) for v in(-.28,.28)];bx(B,r,-.85,.85,-.28,.28,.2,.25,W_,"yYZz");B.bloc(r,-.95,.95,-.36,.36,0,.9)
    if B.pres: [B.tour(tuple(r.p(u,.12,.92)),[(.17,0),(.17,.06),(0,.06)],W_,9) for u in(-.5,-.1)];bx(B,r,-.55,-.05,.02,.2,.98,1.0,W_,"xXyYZ");bx(B,r,.35,.75,-.1,.05,.92,1.05,PE,"xXyYZ",ROUGE);B.tube([r.p(.1,-.2,.94),r.p(.45,-.25,.94)],.02,PE,5,GRIS);[bx(B,r,-.7+i*.35,-.45+i*.35,-.2,.2,.25,.5,PE,"xXyYZ",(OCRE,BLEU,GRIS)[i%3]) for i in range(4)]
def chevalet(B,x,y,z,a,t):
    r=sols(x,y,z,a);[B.tube([r.p(u,-.1,0),r.p(u*.3,.12,1.9)],.02,W_,5) for u in(-.42,.42)];B.tube([r.p(0,.5,0),r.p(0,.1,1.8)],.02,W_,5);f=R(tuple(r.p(0,-.04,0)),tuple(r.x),(0,.12,1));B.boite(f,-.48,.48,.72,1.62,-.03,.0,PE,"xXyYzZ",BL_);ec(B,f,'tab%d'%(int(abs(x*3+y))%4),0,1.17,.84,.8,.01);B.bloc(r,-.45,.45,-.15,.3,0,1.7)
def exam(B,x,y,z,a,t): r=sols(x,y,z,a);bx(B,r,-.95,.95,-.33,.33,.62,.74,'ind_toile',"xXyYzZ",CIELP);bx(B,r,.62,.92,-.2,.2,.74,.82,'ind_toile',"xXyYZ",BL_);B.bloc(r,-.95,.95,-.33,.33,0,.74);[bx(B,r,u-.03,u+.03,v-.03,v+.03,0,.62,PE,"xXyY",GRIS) for u in(-.8,.8) for v in(-.26,.26)]
def baignoire(B,x,y,z,a,t): r=sols(x,y,z,a);bx(B,r,-.85,.85,-.38,.38,.06,.62,PE,"xXyY",BL_,True);bx(B,r,-.85,.85,-.38,.38,.58,.62,PE,"Z",BL_);bx(B,r,-.72,.72,-.27,.27,.62,.625,PE,"Z",CIELP);B.tube([r.p(.7,.3,.62),r.p(.7,.3,1.0),r.p(.55,.15,1.0)],.02,PE,5,JAUNE);[bx(B,r,u-.06,u+.06,v-.06,v+.06,0,.06,PE,"xXyY",JAUNE) for u in(-.7,.7) for v in(-.3,.3)]
def coiffe(B,x,y,z,a,t):
    r=sols(x,y,z,a);bx(B,r,-.6,.6,.18,.32,0,2.,W_,"xXyYZ",0,True);B.boite(R(tuple(r.p(0,.17,0)),tuple(r.x),(0,0,1)),-.45,.45,.95,1.85,0,.01,PE,"Z",CIELP);bx(B,r,-.6,.6,-.02,.2,.78,.84,PE,"xXyYzZ",BL_);bx(B,r,-.27,.27,-.85,-.35,.42,.52,'ind_toile',"xXyYzZ",ROUGE);bx(B,r,-.27,.27,-.92,-.85,.5,1.1,'ind_toile',"xXyYzZ",ROUGE);B.tour(tuple(r.p(0,-.6,0)),[(.26,0),(.26,.05),(.05,.08),(.05,.42)],PE,10,GRIS)
def tissus(B,x,y,z,a,t):
    r=sols(x,y,z,a);bx(B,r,-.95,.95,.14,.2,0,2.,W_,"yYXxZ");B.bloc(r,-.95,.95,-.2,.2,0,2.);[bx(B,r,u,u+.04,-.2,.2,0,2.,W_,"xXyYZ") for u in(-.95,.91)];[bx(B,r,-.95,.95,-.2,.14,h,h+.03,W_,"yzZ") for h in(.1,.55,1.,1.45,1.95)];B.loin or [B.tube([r.p(-.8+i*.29,-.16,.24+j*.45),r.p(-.8+i*.29,.12,.24+j*.45)],.10,'ind_toile',7,(ROUGE,BLEU,JPALE,VERT,ROSE,CIELP,ORANGE)[(i*3+j*2)%7],True) for i in range(6) for j in range(4)]
def armoire(B,x,y,z,a,t): r=sols(x,y,z,a);bx(B,r,-.7,.7,-.28,.28,.08,2.,W_,"xXyYZ",0,True);bx(B,r,-.76,.76,-.33,.3,2.,2.1,W_,"xXyYzZ");[bx(B,r,s*.35-.3,s*.35+.3,-.3,-.28,.2,1.88,W_,"xXyYZ") for s in(-1,1)];[bx(B,r,s*.06-.015,s*.06+.015,-.33,-.3,.95,1.12,PE,"xXyYZ",JAUNE) for s in(-1,1)]
def tableau(B,r,x,y,w=.8,g=0): B.pres and (B.boite(r,x-w/2-.03,x+w/2+.03,y-w*.5-.03,y+w*.5+.03,0,.03,W_,"xXyYZ"),ec(B,r,'tab%d'%(g%4),x,y,w,w*.98,.036))
TAILLE.update({rayon:(1.05,.25),lecture:(1.05,1.0),guichet:(1.5,.42),coffre_mur:(1.05,.26),pains:(1.3,.36),four:(1.25,.68),billard:(1.5,1.1),colis:(1.05,.24),piano:(.8,.62),horloges:(.95,.24),etabli_:(1.,.4),chevalet:(.55,.5),exam:(1.,.4),baignoire:(.9,.42),coiffe:(.65,.65),tissus:(1.,.24),armoire:(.8,.36),frigo:(.75,.4)})
MUS=dict(banque=[guichet,bureau,guichet,armoire,bureau,tab],coffre=[coffre_mur,coffre_mur,bureau,coffre_mur],livres=[rayon,rayon,lecture,rayon,comptoir,rayon,canape],boulange=[pains,four,tab,pains,armoire,comptoir],cafe=[tab,billard,tab,tab,frigo,tab],poste=[guichet,colis,guichet,colis,bureau,colis],luthier=[etabli_,armoire,etabli_,comptoir,rayon],horloger=[horloges,comptoir,horloges,etabli_,horloges],musique=[piano,tab,armoire,piano,rayon],docteur=[exam,bureau,armoire,canape,exam],bains=[baignoire,coiffe,baignoire,coiffe,armoire,coiffe],peintre=[chevalet,etabli_,chevalet,canape,armoire,chevalet],mercerie=[tissus,comptoir,tissus,tab,tissus],mairie=[bureau,canape,rayon,tab,armoire,bureau],logis=[lit,canape,cuisine,tab,armoire,rayon,tab,canape],chambre=[lit,armoire,lit,tab,canape],attente=[canape,guichet,tab,canape])
def ecrit(P,f): [q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/'+f,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN})
