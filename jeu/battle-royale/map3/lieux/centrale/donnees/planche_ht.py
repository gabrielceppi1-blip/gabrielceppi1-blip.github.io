"""planche_ht.py : la planche de vues de la centrale assemblee, terrain du moment compris.  py.sh planche_ht.py [image cols w h spp] [vues : x,y,z>x,y,z,champ …]"""
import sys,json,math
A=sys.argv[1:];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/centrale/donnees')
from lib_ht import *
import plan_ht as PB,lieu_ht as LB
PRE=PB.S+'equipes/final/pret3/';C=json.load(open(PRE+'m2_carte.json'));G=json.load(open(PRE+'m2_jeu.json'));H,S_=LB.lis_sol(PRE+'m2_sol.bin.gz',C);ZL=LB.refait(H,S_,G);K=S_[:,LB.I0:LB.I1,LB.J0:LB.J1]
VERTP,ROUT='ind_ht_pre','ind_ht_rue'
for n_,c_,k_ in((VERTP,'nat_sol0.webp',4.),(ROUT,'sol_asphalte',4.)): pass
import shapely as sh
def sol_(B):
    st=(3. if os.environ.get('VUE')=='A' else 2.);uu=np.arange(-176,176,st);vv=np.arange(-130,130,st);Ug,Vg=np.meshgrid(uu,vv,indexing='ij');x,y=PB.W(Ug,Vg);h=LB.nd.map_coordinates(H,[LB.R_-y,x+LB.R_],order=1)-ZL;dr=LB.droutes(G,x,y);c=lambda P:sh.contains_xy(P,(x+st/2).ravel(),(y+st/2).ravel()).reshape(x.shape);ru=c(LB.FO['rue'])|(dr<4.1);pl=c(LB.FO['place']);da=c(LB.FO['dalle']);po=PB.dpoly(Ug,Vg,PB.contour_b('poste'))<1.
    ni,nj=h.shape;T={}
    for i in range(ni-1):
        for j in range(nj-1): T.setdefault('ind_vt_toit' if ru[i,j] else PV if pl[i,j] else DL if da[i,j] else MS if po[i,j] else 'ind_herbe',[]).append((i,j))
    V=np.stack([Ug,Vg,h],2);gx,gy=np.gradient(h,st);N=np.stack([-gx,-gy,np.ones_like(h)],2);N/=np.linalg.norm(N,axis=2,keepdims=True)
    for m,c_ in T.items():
        I_=np.array(c_);k=len(I_);q=lambda A_:np.concatenate([A_[I_[:,0]+a,I_[:,1]+b_] for a,b_ in((0,0),(1,0),(1,1),(0,1))]);P=q(V);B.tri(m,P,q(N),P[:,:2]/COTE.get(m,3.),0,[t for i in range(k) for t in((i,i+k,i+2*k),(i,i+2*k,i+3*k))])
P_=Paquet();fab(P_,'ht_solrendu',sol_,2);P_.ecrit(D+'essai/ht_solrendu',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV})
aj=json.load(open(D+'donnees/ajouts_ht.json')) if os.path.exists(D+'donnees/ajouts_ht.json') else [];out=['ht_solrendu@0,0,0,0'];CONNUS=set(json.load(open(D+'pret/ht_kit.json'))['assets'])
for n,u,v,z,a in LB.BATS: os.path.exists(D+'pret/'+n+'.json') and out.append('%s@%g,%g,%g,%g'%(n,u,v,z,a))
for n,u,v,z,a in LB.I+aj:
    if n.startswith(('tf_','bf_')) or n in CONNUS: out.append('%s@%g,%g,%g,%g'%(n,u,v,LB._pied(u,v,a,.6,.5) if z is None else z,a))
def arbre(k):
    def f(B):
        if k: B.tour((0,0,0),[(.16,-.2),(.12,1.4)],W_,8);[B.tour((0,0,0),[(1.9-.42*i,1.1+1.15*i),(.35,2.6+1.2*i)],HF,11) for i in range(4)]
        else: B.tour((0,0,0),[(.2,-.2),(.14,2.6)],W_,8);touffe(B,0,0,2.2,1.9,1.8,3.4,3)
    return f
P_=Paquet();fab(P_,'ht_solarbre0',arbre(0),2);fab(P_,'ht_solarbre1',arbre(1),2);P_.ecrit(D+'essai/ht_solarbre',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV})
for n,u,v,a in LB.ARB: out.append('ht_solarbre%d@%g,%g,%g,%g'%(n.startswith('sapin'),u,v,LB._HL(u,v),a))
z=lambda u,v,h:'%g,%g,%g'%(u,v,LB._HL(u,v)+h);w=lambda n,x,y,h:'%g,%g,%g'%(*LB._w(n,x,y),LB.ZB[n]+h)
V=[eval(q,dict(z=z,w=w)) for q in A[5:]] or ['-165,-150,95>8,-8,6,50',z(-74,-5,1.7)+'>'+w('turbines',-20,0,8)+',74',z(66,-28,1.7)+'>'+w('tour_a',0,0,15)+',78',z(-61,22.5,1.7)+'>'+w('turbines',-20,0,7)+',74',w('poste',-14.7,11.6,1.7)+'>'+w('poste',1,-7,3.6)+',76',z(18,69,1.7)+'>'+w('cantine',2,-1,2.5)+',74' if 0 else z(-24,46,1.7)+'>'+w('bureaux',6,-2,4)+',72',w('bureaux',-7.4,2.7,1.7)+'>'+w('bureaux',-3.9,7.4,1.7)+',80',w('turbines',-26.,-4.6,1.7)+'>'+w('turbines',6,1,4)+',80',w('controle',2.2,4.6,5.4)+'>'+w('controle',10,-1.6,4.5)+',80']
# en deux moities (VUE=A : vue generale ; VUE=B : a hauteur de joueur) : moins de 2 Go chacune
VU=os.environ.get('VUE')
if VU: V=V[:1] if VU=='A' else V[1:];CA=[tuple(map(float,q.split('>')[0].split(',')[:2])) for q in V];PET=('tf_','bf_','ht_bac','ht_banc','ht_iso','ht_lampe','ht_chantier','ht_armoires');out=[o for o in out if o.startswith(('entrepot','ht_sol')) or (not o.startswith(PET+('ht_haie3','ht_haie2')) if VU=='A' else min(math.hypot(float(o.split('@')[1].split(',')[0])-x,float(o.split('@')[1].split(',')[1])-y) for x,y in CA)<30)]
OUT=D+(A[0] if A else 'planche.jpg');cols,wi,he,spp=(A[1:5] if len(A)>4 else ['2','800','480','16']);src=open(D+'donnees/rendu_ht.py').read();sys.argv=['x','scene',OUT,cols,wi,he,*out,'spp='+spp,'sol=non','--',*V];exec(compile(src,'rendu_ht','exec'),{'__name__':'__main__','__file__':D+'donnees/rendu_ht.py'})
