"""planche_pr.py : la planche de vues du port assemble, terrain du moment compris.  py.sh planche_pr.py [image] [vues : x,y,z>x,y,z,champ …]"""
import sys,json,math
A=sys.argv[1:];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/port29/donnees')
from lib_pr import *
import plan_pr as PB,lieu_pr as LB
PRE=D+'essai/pret3/';C=json.load(open(PRE+'m2_carte.json'));G=json.load(open(PRE+'m2_jeu.json'));H,S_=LB.lis_sol(PRE+'m2_sol.bin.gz',C);DEJA=any(q['n']=='entrepot_pr_cargo' for q in C['bat'])
if DEJA: z_=np.load(D+'donnees/avant_pr.npz');b_=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1));H[b_]=z_['H0'];S_[(slice(None),)+b_]=z_['S0']
ZL=LB.refait(H,S_,G);K=S_[:,LB.I0:LB.I1,LB.J0:LB.J1]
def sol_(B):
    st=2;uu=np.arange(-176,176,st);vv=np.arange(-88,140,st);Ug,Vg=np.meshgrid(uu,vv,indexing='ij');x,y=PB.W(Ug,Vg);f=lambda M:LB.nd.map_coordinates(M,[LB.R_-y,x+LB.R_],order=1);h=f(H)-ZL;vo=f(S_[7].astype('f4'));to=S_[3][np.clip(np.round(LB.R_-y).astype(int),0,2560),np.clip(np.round(x+LB.R_).astype(int),0,2560)];he=f(S_[8].astype('f4'))
    ni,nj=h.shape;T={}
    for i in range(ni-1):
        for j in range(nj-1):
            m=('ind_vt_dalle' if 0 else 'ind_bf_terre') if vo[i,j]<110 else QUA if to[i,j]<200 and to[i,j]>120 else MS if to[i,j]>200 else 'ind_bf_sable' if to[i,j]>60 else BB
            if vo[i,j]<110 and he[i,j]>120: m='ind_vt_feuille'
            T.setdefault(m,[]).append((i,j))
    V=np.stack([Ug,Vg,h],2);gx,gy=np.gradient(h,st);N=np.stack([-gx,-gy,np.ones_like(h)],2);N/=np.linalg.norm(N,axis=2,keepdims=True)
    for m,c in T.items():
        for i,j in c: P=[V[i,j],V[i+1,j],V[i+1,j+1],V[i,j+1]];B.tri(m,np.array(P),np.array([N[i,j],N[i+1,j],N[i+1,j+1],N[i,j+1]]),np.array([(p[0],p[1]) for p in P])/COTE.get(m,3.),0)
    pass
P_=Paquet();fab(P_,'pr_solrendu',sol_,4);P_.ecrit(D+'essai/pr_solrendu',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV})
aj=json.load(open(D+'donnees/ajouts_pr.json')) if os.path.exists(D+'donnees/ajouts_pr.json') else [];out=['pr_solrendu@0,0,0,0'];CONNUS=set(json.load(open(D+'pret/pr_kit.json'))['assets'])
for n,u,v,z,a in LB.BATS: os.path.exists(D+'pret/'+n+'.json') and out.append('%s@%g,%g,%g,%g'%(n,u,v,z,a))
for n,u,v,z,a in LB.I+aj:
    if n.startswith(('tf_','bf_')) or n in CONNUS: out.append('%s@%g,%g,%g,%g'%(n,u,v,LB._pied(u,v,a,.6,.5) if z is None else z,a))
def cam(b,x,y,z,r,zc,f,angs):
    """the clearest place to look at a point from, r metres away"""
    u,v=LB._w(b,x,y) if b else (x,y);o=(0,)
    for a in angs:
        c,s_=math.cos(math.radians(a)),math.sin(math.radians(a));p=(u+r*c,v+r*s_);d=min([min(math.hypot(u+t*c-q[1],v+t*s_-q[2])-(4.2 if q[0].startswith(('tf_cont','pr_tr','pr_mur','pr_wa','pr_ba','pr_fi')) else 1.5) for t in np.arange(4 if not b else r*.35,r+1.5,1.)) for q in LB.I+aj if (q[3] or 0)<2 and math.hypot(q[1]-u,q[2]-v)<r+8]+[min(float(PB.dpoly(np.array(p[0]),np.array(p[1]),PB.contour_b(n))) for n in PB.BAT if n!=b and n not in('jetee','cale'))-1.])
        if o[0]==0 or d>o[0]: o=(d,'%g,%g,%g>%g,%g,%g,%g'%(*p,zc,u,v,z,f))
    return o[1]
h1,h2=LB._w('hangar',15.,-8.8),LB._w('hangar',-9.,5.)
V=A[1:] or ['-150,-165,36>-24,-72,0,50','8,-85.5,1.9>-52,-95,6.5,74',cam('criee',0,-7.5,3.4,17.,2.4,72,range(230,290,5)),'34.,-22,2.6>39,-72,-1.2,70','%g,%g,1.8>%g,%g,3.4,80'%(*h1,*h2),'14,-103,13.4>-64,-100,8,66']
OUT=D+(A[0] if A else 'planche.jpg');src=open(D+'donnees/rendu_pr.py').read();sys.argv=['x','scene',OUT,'3','640','420',*out,'spp=16','sol=non','eau=-3.2','--',*V];exec(compile(src,'rendu_pr','exec'),{'__name__':'__main__','__file__':D+'donnees/rendu_pr.py'})
