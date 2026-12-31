import os
# vrais_sf.py (relu a la fin de lib_sf.py) : les vrais modeles gratuits (mod/meubles.npz, planche sf_meubles) prennent la place des meubles faits a la main, memes noms, meme sens (dos vers +y quand a = 0). Un seul dessin de plus par batiment
VRM='ind_tv_sf_meubles';MATV[VRM]=dict(couleur='sf_meubles_col.webp',rugosite_metal='sf_meubles_arm.webp',rugosite=.6,metal=0.,verre=False);COTE[VRM]=1.;base.SANS=tuple(base.SANS)+(VRM,)
_VR=dict(np.load(D+'mod/meubles.npz'));_VT=json.load(open(D+'mod/meubles.json'))
GARDE=None;BAT_=PIECE=None
def prend_garde(e): f=D+'donnees/meubles_garde.json';globals().update(BAT_=e);globals().update(GARDE={(q[0],round(q[1],2),round(q[2],2),round(q[3],2)) for q in json.load(open(f)).get(e,[])} if os.path.exists(f) else None)      # choisit.py : 300 meubles au plus
def garde_(n,x,y,z): return GARDE is None or any((n,round(float(x)+i,2),round(float(y)+j,2),round(float(z),2)) in GARDE for i in(0,.01,-.01) for j in(0,.01,-.01))
FUSION=False;MEUB=[]      # FUSION=True : meubles fondus dans le batiment (152 Mo au total : trop lourd). False : on note leur place, ils sont poses comme objets repetes (paquet sf_meubles, kit_meubles.py)
def fond_(B,n,mat=None):
    """the true model alone, front toward +x"""
    A=_VR[n+('_0' if B.pres else '_1' if B.moyen else '_2')].astype(float);B.tri(mat or VRM,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
def vrai(B,n,x,y,z,a,k=(1.,1.,1.),h=None,bl=True):
    """n: name in meubles.json; k: scale (depth, width, height), the mean of it when the piece is repeated; h: height of its collision box"""
    if B.loin or not garde_(n,x,y,z): return False
    k=np.array(k,float)
    if not FUSION: B.pres and MEUB.append([n,round(float(x),3),round(float(y),3),round(float(z),3),round(float(a-90)%360,1),round(float(k.mean()),2)])
    else: A=_VR[n+('_0' if B.pres else '_1')].astype(float);V=A[...,:3].reshape(-1,3)*k;N=A[...,3:6].reshape(-1,3);g=math.radians(a-90);c,s=math.cos(g),math.sin(g);ro=lambda P:np.stack([P[:,0]*c-P[:,1]*s,P[:,0]*s+P[:,1]*c,P[:,2]],1);B.tri(VRM,ro(V)+np.array([x,y,z],float),ro(N),A[...,6:8].reshape(-1,2),0,np.arange(len(V)).reshape(-1,3))
    t=np.array(_VT[n])*np.concatenate([k,k]);bl and B.bloc(sols(x,y,z,a-90),t[0]+.03,t[3]-.03,t[1]+.03,t[4]-.03,0,h or t[5],"xXyYZ");return True
def ecrit_meubles(e):
    f=D+'donnees/meubles_pose.json';J=json.load(open(f)) if os.path.exists(f) else {};J[e]=list(MEUB);json.dump(J,open(f,'w'))
_s0=salle
def salle(B,p,*q,**k): globals()['PIECE']=p;_s0(B,p,*q,**k);globals()['PIECE']=None
def lit_h(B,x,y,z,a,t): vrai(B,'lit_vieux' if BAT_=='entrepot_sf_ancienne' else 'lit',x,y,z,a,h=.62)
def brancard(B,x,y,z,a,t): vrai(B,'table_ex' if PIECE=='o' else 'brancard',x,y,z,a,h=.95)
def moniteur(B,x,y,z,a,t=0): vrai(B,'moniteur',x,y,z,a)
def sieges(B,x,y,z,a,t,n=4): vrai(B,'sieges',x,y,z,a,(1.,n*.6/2.52 if n!=4 else 1.,1.),h=.45)
def canape(B,x,y,z,a,t): vrai(B,'sofa',x,y,z,a,(1.05,.94,1.2),h=.5)
def chaise_(B,x,y,z,a,t): vrai(B,'chaise',x,y,z,a,(.95,.9,1.05),h=.46)
def armoire(B,x,y,z,a,t,L=1.1,H=1.95):
    r=_m(B,x,y,z,a);n=max(1,round(L/.55));v=[vrai(B,'casier',*r.p(-L/2+L*(i+.5)/n,0,0)[:2],z,a,(1.1,L/n/.735,1.),bl=False) for i in range(n)];[B.bloc(r,-L/2+L*i/n,-L/2+L*(i+1)/n,-.27,.25,0,1.95,"xXyYZ") for i in range(n) if v[i]]
def lavabo(B,x,y,z,a,t,n=1,glace=True):
    r=_m(B,x,y,z,a)
    for i in range(n): u=(i-(n-1)/2)*.8;vrai(B,'lavabo',*r.p(u,.02,0)[:2],z,a) and glace and bx(B,r,u-.28,u+.28,.24,.26,1.3,1.9,PE,"xXyYzZ",CIELP)
def wc_(B,x,y,z,a,t): r=_m(B,x,y,z,a);vrai(B,'wc',*r.p(0,.0,0)[:2],z,a,h=.42);[(bx(B,r,u-.02,u+.02,-1.0,.33,.15,2.0,PE,"xXyYzZ",t,True),bx(B,r,u-.02,u+.02,-.98,-.94,0,.15,PE,"xXyY",GRIS)) for u in(-.52,.52)]
def machine_l(B,x,y,z,a,t,n=3): r=_m(B,x,y,z,a);[vrai(B,'laveuse',*r.p((i-(n-1)/2)*1.,.05,0)[:2],z,a,(1.15,1.,1.25)) for i in range(n)]
def table_op(B,x,y,z,a,t=0): vrai(B,'table_op',x,y,z,a,h=.95)
def radio_x(B,x,y,z,a,t=0): vrai(B,'radio',x,y,z,a,bl=False) and B.bloc(sols(x,y,z,a),-.95,.95,-.4,.4,0,.8,"xXyYZ")
def bureau(B,x,y,z,a,t):
    r=_m(B,x,y,z,a)
    if not vrai(B,'bureau',x,y,z,a,(1.05,1.18,1.)): return
    vrai(B,'pc',*r.p(-.12,.02,0)[:2],z+.72,a,(.78,.78,.78),bl=False);vrai(B,'chaise_b',*r.p(0,-.74,0)[:2],z,a+172,h=.5)
def pots(B,x,y,z,g=0,h=1.5,a=0,*q): vrai(B,'plante',x,y,z,a+g*70,(max(.7,min(1.25,h/1.48)),)*3,bl=False) and B.bloc(sols(x,y,z,a),-.2,.2,-.2,.2,0,.75,"xXyYZ")
def clim(B,r,x,y): p=r.p(x,y-.28,.24);vrai(B,'clim',p[0],p[1],p[2],math.degrees(math.atan2(r.z[1],r.z[0]))+90,bl=False)
