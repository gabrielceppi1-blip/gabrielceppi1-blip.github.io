"""planche_gf.py N out.jpg : une vue du stade POSE (positions et terrain de essai/pret), un seul rendu par calcul. N : numero de VUES ; « sol » fabrique le terrain"""
import sys,json,math
A=sys.argv[1:];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/fete29/donnees')
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/fete29/';PR=D+'essai/pret/'
VUES=[(-104,-92,66,2,-2,0,50,'moyen'),(-75,-12,0,-58,-7,4.2,74,0),(-49,-8.6,0,10,-7.6,3.4,72,0),(5,-15.5,0,25,18,4.6,80,0),(21,-6,0,50,-9,5.2,74,0),(-24.6,-6,0,-19,40,6.5,78,0),(0,0,0,0,0,0,80,0),(0,0,0,0,0,0,80,0),(0,0,0,0,0,0,80,0),(6,-4,200,6.01,-3.5,0,48,'moyen')]
_u=lambda n,x,y:__import__('plan_gf').tourne([(x,y)],*[__import__('plan_gf').BAT[n][q] for q in 'uva'])[0]
_z=json.load(open(D+'donnees/zb.json'));VUES[6]=(*_u('cirque',-1.,-10.6),_z['cirque']+1.75,*_u('cirque',-3.5,8.),_z['cirque']+3.6,86,0);VUES[7]=(*_u('hante',.4,-5.8),_z['hante']+1.7,*_u('hante',-.6,6.),_z['hante']+1.3,82,0);VUES[8]=(*_u('entree',9.6,-3.),_z['entree']+5.1,*_u('entree',13.2,-.6),_z['entree']+4.6,80,0)
if A[0]=='sol':
    from lib_gf import *
    import lieu_gf as LB,plan_gf as PB,rues_vt as RV,shapely as sh
    C=json.load(open(PR+'m2_carte.json'));G=json.load(open(PR+'m2_jeu.json'));H,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);F=LB.formes(G);[sh.prepare(F[k]) for k in('rue','trot','place','bati')];ZL=float(H[int(round(1280-PB.O[1])),int(round(1280+PB.O[0]))])+.12
    def sol_(B):
        P=.75;U=np.arange(-135,135,P);V_=np.arange(-108,111,P);u,v=np.meshgrid(U,V_);x,y=PB.W(u,v);h=RV.lit(H,x,y)-ZL;pt=sh.points(*PB.W(u+P/2,v+P/2));k={n:sh.contains(F[n],pt) for n in('rue','trot','place')};dr=LB.droutes(G,*PB.W(u+P/2,v+P/2));L={}
        for i in range(len(V_)-1):
            for j in range(len(U)-1):
                m,t=(MS,0) if k['rue'][i,j] or dr[i,j]<3.6 else (PV,CREME) if k['place'][i,j] else (DL,0) if k['trot'][i,j] else (GZ,VTENDRE);quad(B,[(u[i+a,j+b_],v[i+a,j+b_],h[i+a,j+b_]) for a,b_ in((0,0),(0,1),(1,1),(1,0))],(0,0,1),m,t)
    P_=Paquet();fab(P_,'gf_sol',sol_,2);P_.ecrit(D+'essai/gf_sol',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV});json.dump(ZL,open(D+'essai/zl.json','w'));sys.exit()
import plan_gf as PB
C=json.load(open(PR+'m2_carte.json'));ZL=json.load(open(D+'essai/zl.json'));q=VUES[int(A[0])];px,py,pz,tx,ty,tz,fov,lod=q;OU=set()
if int(A[0]) in(1,2,3,4,5):      # eye height above the nearest point a bot can stand on
    J=json.load(open(D+'donnees/bots_gf.json'));p=min((p for p in J['points']),key=lambda p:math.hypot(p[0]-px,p[1]-py)+4*(p[2]>4.5));pz=p[2]+1.7;tz+=p[2] if int(A[0])==1 else 0;print('oeil',px,py,pz)
import glob
for f in glob.glob(D+'pret/*.json')+[D+'../vertige/pret/vt_kit.json']: OU|=set(json.load(open(f))['assets'])
out=['gf_sol@0,0,0,0:near'];ang=math.atan2(ty-py,tx-px)
for n,L in C['inst'].items():
    if n not in OU: continue
    for o in L:
        u,v=PB.L(o[0],o[1]);d=math.hypot(u-px,v-py);gr=n.startswith('entrepot')
        if abs(u)>135 or abs(v)>112: continue
        if not lod and not gr and (d>75 or d>6 and abs((math.atan2(v-py,u-px)-ang+math.pi)%(2*math.pi)-math.pi)>1.0): continue
        out.append('%s@%g,%g,%g,%g:%s'%(n,u,v,o[2]-ZL,o[3]-PB.TOUR,'moyen' if lod or (d>45 and not gr) or (gr and d>85) else 'near'))
src=open(D+'donnees/rendu_gf.py').read();zs=0 if lod else 0
sys.argv=['x','scene',A[1],'1',*(['1280','560'] if lod else ['640','420']),*out,'sol=non','spp=16','--','%g,%g,%g>%g,%g,%g,%g'%(px,py,pz,tx,ty,tz,fov)];exec(compile(src,'rendu_gf','exec'),{'__name__':'__main__','__file__':D+'donnees/rendu_gf.py'})
