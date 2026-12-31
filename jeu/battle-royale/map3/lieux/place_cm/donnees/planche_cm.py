"""planche_cf.py N out.jpg : une vue du stade POSE (positions et terrain de essai/pret), un seul rendu par calcul. N : numero de VUES ; « sol » fabrique le terrain"""
import sys,json,math
A=sys.argv[1:];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/place_cm/donnees')
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/place_cm/';PR=D+'essai/pret/'
_u=lambda n,x,y:__import__('plan_cm').tourne([(x,y)],*[__import__('plan_cm').BAT[n][q] for q in 'uva'])[0]
H_=3.4
VUES=[(-52,-104,50,8,2,4,46,'moyen'),(8.,-58.,1.75,8,20,10.,72,0),(-2.6,-13.,1.0,-27,-38,1.8,74,0),(15.,-2.2,H_+1.75,31,-4.5,H_+2.2,76,0),(8.,30.5,3*H_-.2,8,54,3*H_+7.5,74,0),(-3.,7.5,H_+1.75,-26,-8.,H_+1.8,74,0),(*_u('biblio',-5.6,-4.6),1.7,*_u('biblio',4.,2.5),1.2,82,0),(*_u('theatre',-2.4,-3.6),2.6,*_u('theatre',7.5,1.5),2.4,84,0),(*_u('cafe',-1.2,-4.9),1.7,*_u('cafe',4.,3.2),1.1,84,0),(8.,-104,95,8,-4,0,50,'moyen')]
if A[0]=='sol':
    from lib_cm import *
    import lieu_cm as LB,plan_cm as PB,rues_vt as RV,shapely as sh
    C=json.load(open(PR+'m2_carte.json'));G=json.load(open(PR+'m2_jeu.json'));H,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);F=LB.formes(G);[sh.prepare(F[k]) for k in('rue','trot','place','bati')];ZL=float(H[int(round(1280-PB.O[1])),int(round(1280+PB.O[0]))])+.12
    def sol_(B):
        P=1.5;U=np.arange(-135,135,P);V_=np.arange(-108,111,P);u,v=np.meshgrid(U,V_);x,y=PB.W(u,v);h=RV.lit(H,x,y)-ZL;pt=sh.points(*PB.W(u+P/2,v+P/2));k={n:sh.contains(F[n],pt) for n in('rue','trot','place')};dr=LB.droutes(G,*PB.W(u+P/2,v+P/2));L={}
        for i in range(len(V_)-1):
            for j in range(len(U)-1):
                m,t=(MS,0) if k['rue'][i,j] or dr[i,j]<3.6 else (PV,CREME) if k['place'][i,j] else (DL,0) if k['trot'][i,j] else (HF,VTENDRE);quad(B,[(u[i+a,j+b_],v[i+a,j+b_],h[i+a,j+b_]) for a,b_ in((0,0),(0,1),(1,1),(1,0))],(0,0,1),m,t)
    P_=Paquet();fab(P_,'cm_sol',sol_,2);P_.ecrit(D+'essai/cm_sol',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV});json.dump(ZL,open(D+'essai/zl.json','w'));sys.exit()
import plan_cm as PB
C=json.load(open(PR+'m2_carte.json'));ZL=json.load(open(D+'essai/zl.json'));q=VUES[int(A[0])];px,py,pz,tx,ty,tz,fov,lod=q;OU=set()
import glob
for f in glob.glob(D+'pret/*.json')+[D+'../vertige/pret/vt_kit.json']: OU|=set(json.load(open(f))['assets'])
out=['cm_sol@0,0,0,0:near'];ang=math.atan2(ty-py,tx-px)
for n,L in C['inst'].items():
    if n not in OU: continue
    for o in L:
        u,v=PB.L(o[0],o[1]);d=math.hypot(u-px,v-py);gr=n.startswith('entrepot')
        if abs(u)>135 or abs(v)>112: continue
        if not lod and not gr and (d>75 or d>6 and abs((math.atan2(v-py,u-px)-ang+math.pi)%(2*math.pi)-math.pi)>1.0): continue
        out.append('%s@%g,%g,%g,%g:%s'%(n,u,v,o[2]-ZL,o[3]-PB.TOUR,'moyen' if lod or (d>45 and not gr) or (gr and d>85) else 'near'))
src=open(D+'donnees/rendu_cm.py').read();zs=0 if lod else 0
sys.argv=['x','scene',A[1],'1',*(['1280','560'] if lod else ['640','420']),*out,'sol=non','spp=16','--','%g,%g,%g>%g,%g,%g,%g'%(px,py,pz,tx,ty,tz,fov)];exec(compile(src,'rendu_cm','exec'),{'__name__':'__main__','__file__':D+'donnees/rendu_cm.py'})
