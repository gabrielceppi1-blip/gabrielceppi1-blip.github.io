"""fais_sol.py [vue] : the ground of the place as the game will read it -> enceinte.json (wall), sorties/sol.json (figures); vue: pret-like model essai/vue/sol_vue for the viewer; plan: essai/plan.png"""
import sys,json,os,math,numpy as np
A=sys.argv[1:];sys.argv=['x','pose'];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lieu_cf as LB,plan_cf as PB,un_sol as US,shapely as sh
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';P=D+'../final/pret3/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C)
if os.path.exists(D+'donnees/enceinte.json') and 'murs' in A: os.remove(D+'donnees/enceinte.json')
ZL=LB.refait(H,S,G);t=D+'essai/_sol.bin.gz';LB.ecrit_sol(t,C,H,S);h1,_=LB.lis_sol(t,C);os.remove(t)
if 'murs' in A: E=LB.enceinte(h1,ZL);json.dump(E,open(D+'donnees/enceinte.json','w'));print('enceinte',len(E),'morceaux',sum(len(m['N']) for q in E for m in q['murs']),'noeuds')
FO=LB.FO;ro=sh.union_all([sh.LineString([PB.W(*q) for q in r]) for r in PB.routes(G,175)]);w=PB.W
for P_,w_ in PB.RUES:
    for q in(P_[0],P_[-1]): print('bout de rue',q,'route a %.1f'%ro.distance(sh.Point(*w(*q))))
print('objets refuses',LB.RATE)
print('ZL',ZL,{k:round(float(v),2) for k,v in LB.ZB.items()});print({k:round(v.area) for k,v in FO.items() if k!='axes' and hasattr(v,'area')},'morceaux de pelouse',len(sh.get_parts(FO['vert'])))
F=US.faces(FO,FO['axes'],h1,LB.NIV['base'],LB.NIV['creux'])
# recouvrements et trous
K=['rue','trot','place','vert'];print('recouvrement',{a+'/'+b:round(FO[a].intersection(FO[b]).area,2) for i,a in enumerate(K) for b in K[i+1:] if FO[a].intersection(FO[b]).area>.5},'trous dans l enceinte %.1f m2'%FO['clos'].difference(sh.union_all([FO[k] for k in K]+[FO['bati'],ro.buffer(5.1)]).buffer(.03)).area)
# seuils : sol visible devant chaque porte, a 0,3 / 1 / 2 m
R=[];pb=[]
import math
for i,p in enumerate(PB.portes()):
    n=min(PB.BAT,key=lambda n:abs(float(PB.dpoly(np.array(p[0]),np.array(p[1]),PB.contour_b(n)))));g=lambda u,v:float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(n)));o=np.array([g(p[0]+.05,p[1])-g(p[0]-.05,p[1]),g(p[0],p[1]+.05)-g(p[0],p[1]-.05)]);o/=np.hypot(*o)+1e-9
    [R.append((n,i,0,d,*w(*(np.array(p)+o*(d-g(*p)))),LB.ZB[n]+(.15 if PB.BAT[n]['g']=='B' else 0)+ZL)) for d in(.2,1.,2.)]
Z=US.hauteur(F,[r[4] for r in R],[r[5] for r in R]);e=np.array([r[6] for r in R])-Z
print('seuils :',len(R)//3,'portes, ecart seuil-sol min %.3f max %.3f, sans sol %d'%(np.nanmin(e),np.nanmax(e),np.isnan(e).sum()));print('hors norme',[(r[0],r[1],r[2],r[3],round(float(x),2)) for r,x in zip(R,e) if np.isnan(x) or abs(x)>.12][:12])
# pentes du sol dur
I=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1));h=h1[I];du=sh.contains_xy(sh.union_all([FO[k] for k in K[:3]]).buffer(-.6),LB._x.ravel().astype(float),LB._y.ravel().astype(float)).reshape(h.shape);nb=LB.NIV['base'][I];gy,gx=np.gradient(nb);g=np.hypot(gx,gy);cu=abs(LB.nd.laplace(nb));o_=[(i_,j_) for i_,j_ in zip(*np.nonzero(du&(g>.33)))];q_=[]
[q_.append(o) for o in o_ if all(abs(o[0]-e_[0])+abs(o[1]-e_[1])>12 for e_ in q_)];print('raide (> 33 %%) : %d m2, en'%len(o_),[(round(float(LB.U[o])),round(float(LB.V[o])),round(float(g[o]),2)) for o in q_][:14],'bosse en',[round(float(q[np.argmax(np.where(du,cu,0))])) for q in(LB.U.ravel(),LB.V.ravel())]);print('pente du sol dur : mediane %.0f %%, 99 %% %.0f %%, max %.0f %% en'%(100*np.median(g[du]),100*np.percentile(g[du],99),100*g[du].max()),[round(float(q[np.argmax(np.where(du,g,0))]),0) for q in(LB.U.ravel(),LB.V.ravel())],'; bosse max %.2f m'%cu[du].max())
if 'plan' in A or 'vue' in A:
    from PIL import Image,ImageDraw
    k=9;im=Image.new('RGB',(240*k//1,200*k),(206,214,190));d=ImageDraw.Draw(im);p=lambda x,y:tuple(((np.array(PB.L(x,y))-[-120,100])*[k,-k]).tolist())
    for n,c in(('trot',(176,172,164)),('place',(214,196,160)),('vert',(120,170,96)),('rue',(92,94,98))):
        for q in sh.get_parts(FO[n]):
            if q.geom_type=='Polygon': d.polygon([p(*z) for z in q.exterior.coords],fill=c);[d.polygon([p(*z) for z in r.coords],fill=(255,0,200)) for r in q.interiors]
    for n,c in(('vert',(120,170,96)),('place',(214,196,160)),('rue',(92,94,98)),('mur',(236,230,216))):
        for q in sh.get_parts(FO[n]): q.geom_type=='Polygon' and q.interiors.__len__()==0 and d.polygon([p(*z) for z in q.exterior.coords],fill=c)
    [d.polygon([p(*w(*z)) for z in PB.contour_b(n)],fill=(236,230,216),outline=(90,60,50)) for n in PB.BAT];[d.line([p(*c) for c in g_.coords],fill=(240,200,40),width=4) for g_ in sh.get_parts(ro)]
    d.polygon([p(*w(*z)) for z in PB.PISTE],fill=(196,120,84));d.polygon([p(*w(*z)) for z in PB.PELOUSE],fill=(90,190,80))
    for o in LB.I:
        if not o[0].startswith(('vt_plaque','vt_grille')): x,y=p(*w(o[1],o[2]));hx,hy=PB.HAUTS.get(o[0],(.6,.6));t=math.radians(o[4]);d.polygon([p(*w(o[1]+a*math.cos(t)-b*math.sin(t),o[2]+a*math.sin(t)+b*math.cos(t))) for a,b in((-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy))],outline=(200,40,160))
    [d.ellipse([p(*w(a[1],a[2]))[0]-7,p(*w(a[1],a[2]))[1]-7,p(*w(a[1],a[2]))[0]+7,p(*w(a[1],a[2]))[1]+7],outline=(20,110,40),width=3) for a in LB.ARB];im.resize((240*k*3//5,200*k*3//5)).save(D+'essai/plan.png')
if 'vue' in A:
    os.makedirs(D+'essai/vue',exist_ok=True);US.modele(F,D+'essai/vue/sol_vue','sol_vue',*PB.O,H=h1,vert=sh.union_all([FO['rue'],FO['trot'],FO['place']]).buffer(-.4),zz=ZL)
    json.dump(dict(ZL=ZL,bats=LB.BATS,objets=[[o[0],o[1],o[2],float(US.RV.lit(h1,*w(o[1],o[2])))-ZL if o[3] is None else o[3],o[4]] for o in LB.I],arbres=[[a[0],a[1],a[2],float(US.RV.lit(h1,*w(a[1],a[2])))-ZL-.05,a[3]] for a in LB.ARB]),open(D+'essai/vue/place.json','w'))
