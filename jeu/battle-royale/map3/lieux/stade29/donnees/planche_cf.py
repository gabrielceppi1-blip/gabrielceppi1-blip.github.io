"""planche_cf.py N out.jpg : une vue du stade POSE (positions et terrain de essai/pret), un seul rendu par calcul. N : numero de VUES ; « sol » fabrique le terrain"""
import sys,json,math
A=sys.argv[1:];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/stade29/donnees')
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/stade29/';PR=D+'essai/pret/'
VUES=[(-118,-92,62,0,4,0,52,'moyen'),(-12.,8.,1.75,16,0,4.4,74,0),(26.,-59.,1.75,11,-52,3.6,74,0),(-20.,-24.,1.75,-10,32.,5.5,76,0),(-45.4,14.,7.6,4,-6,1.,74,0),(-6.,59.,1.75,-42,62.5,2.4,72,0),(-61.,-3.6,1.7,-54.,-12.6,1.2,86,0),(68.,33.6,1.75,83.,45.4,2.3,82,0),(0,0,0,0,0,0,80,0)]
_u=lambda n,x,y:__import__('plan_cf').tourne([(x,y)],*[__import__('plan_cf').BAT[n][q] for q in 'uva'])[0]
VUES[8]=(*_u('club',4.6,-5.6),5.7,*_u('club',5.6,-1.),5.3,80,0)
if A[0]=='sol':
    from lib_cf import *
    import lieu_cf as LB,plan_cf as PB,rues_vt as RV,shapely as sh
    C=json.load(open(PR+'m2_carte.json'));G=json.load(open(PR+'m2_jeu.json'));H,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);F=LB.formes(G);[sh.prepare(F[k]) for k in('rue','trot','place','bati')];ZL=float(H[int(round(1280-PB.O[1])),int(round(1280+PB.O[0]))])+.12
    def sol_(B):
        P=1.5;U=np.arange(-135,135,P);V_=np.arange(-108,111,P);u,v=np.meshgrid(U,V_);x,y=PB.W(u,v);h=RV.lit(H,x,y)-ZL;pt=sh.points(*PB.W(u+P/2,v+P/2));k={n:sh.contains(F[n],pt) for n in('rue','trot','place')};dr=LB.droutes(G,*PB.W(u+P/2,v+P/2));L={}
        for i in range(len(V_)-1):
            for j in range(len(U)-1):
                m,t=(MS,0) if k['rue'][i,j] or dr[i,j]<3.6 else (PV,CREME) if k['place'][i,j] else (DL,0) if k['trot'][i,j] else (GZ,VTENDRE);quad(B,[(u[i+a,j+b_],v[i+a,j+b_],h[i+a,j+b_]) for a,b_ in((0,0),(0,1),(1,1),(1,0))],(0,0,1),m,t)
    P_=Paquet();fab(P_,'cf_sol',sol_,2);P_.ecrit(D+'essai/cf_sol',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV});json.dump(ZL,open(D+'essai/zl.json','w'));sys.exit()
import plan_cf as PB
C=json.load(open(PR+'m2_carte.json'));ZL=json.load(open(D+'essai/zl.json'));q=VUES[int(A[0])];px,py,pz,tx,ty,tz,fov,lod=q;OU=set()
if int(A[0]) in(1,2,3):      # stand where a bot can stand, with the clearest view near the place wished for
    J=json.load(open(D+'donnees/bots_cf.json'));O=[(PB.L(o[0],o[1]),PB.HAUTS.get(n,(.8,.8))[0]) for n,L_ in C['inst'].items() if n.startswith(('cf_','vt_')) and n not in('vt_plaque',) for o in L_]
    U_,V_=PB.grille(.5);oc=PB.occupe(U_,V_,[[n,*PB.L(o[0],o[1]),o[3]-PB.TOUR] for n,L_ in C['inst'].items() if n in PB.HAUTS for o in L_],.1)
    def clair(p):
        g0=math.atan2(ty-p[1],tx-p[0]);D_=[]
        for g in PB.np.linspace(-.62,.62,15): r=next((r for r in PB.np.arange(.5,26,.5) if oc[int((p[1]+math.sin(g0+g)*r+108)*2)%432,int((p[0]+math.cos(g0+g)*r+132)*2)%528]),26.);D_.append(r)
        return min(D_)*1.6+sum(D_)/len(D_)
    k=[p for p in J['points'] if math.hypot(p[0]-px,p[1]-py)<15 and p[2]<1. and min(float(PB.dpoly(PB.np.array(p[0]),PB.np.array(p[1]),PB.contour_b(n))) for n in PB.BAT)>1.2];p=max(k,key=lambda p:clair(p)-.2*math.hypot(p[0]-px,p[1]-py));px,py,pz=p[0],p[1],p[2]+1.7;print('camera',p,round(clair(p),1))
import glob
for f in glob.glob(D+'pret/*.json')+[D+'../vertige/pret/vt_kit.json']: OU|=set(json.load(open(f))['assets'])
out=['cf_sol@0,0,0,0:near'];ang=math.atan2(ty-py,tx-px)
for n,L in C['inst'].items():
    if n not in OU: continue
    for o in L:
        u,v=PB.L(o[0],o[1]);d=math.hypot(u-px,v-py);gr=n.startswith('entrepot')
        if abs(u)>135 or abs(v)>112: continue
        if not lod and not gr and (d>75 or d>6 and abs((math.atan2(v-py,u-px)-ang+math.pi)%(2*math.pi)-math.pi)>1.0): continue
        out.append('%s@%g,%g,%g,%g:%s'%(n,u,v,o[2]-ZL,o[3]-PB.TOUR,'moyen' if lod or (d>45 and not gr) or (gr and d>85) else 'near'))
src=open(D+'donnees/rendu_cf.py').read();zs=0 if lod else 0
sys.argv=['x','scene',A[1],'1',*(['1280','560'] if lod else ['640','420']),*out,'sol=non','spp=16','--','%g,%g,%g>%g,%g,%g,%g'%(px,py,pz,tx,ty,tz,fov)];exec(compile(src,'rendu_cf','exec'),{'__name__':'__main__','__file__':D+'donnees/rendu_cf.py'})
