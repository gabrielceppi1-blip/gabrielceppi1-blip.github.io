"""fais_sol.py [vue] : the ground of the place as the game will read it -> enceinte.json (wall), sorties/sol.json (figures); vue: pret-like model essai/vue/sol_vue for the viewer; plan: essai/plan.png"""
import sys,json,os,math,numpy as np
A=sys.argv[1:];sys.argv=['x','pose'];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lieu_vt as LB,plan_vt as PB,un_sol as US,shapely as sh
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';P=D+'../final/pret3/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C)
ZL=LB.refait(H,S,G);t=D+'essai/_sol.bin.gz';LB.ecrit_sol(t,C,H,S);h1,_=LB.lis_sol(t,C);os.remove(t)
FO=LB.FO;ro=sh.union_all([sh.LineString([PB.W(*q) for q in r]) for r in PB.routes(G,175)]);w=PB.W
print('ZL',ZL,{k:round(float(v),2) for k,v in LB.ZB.items()});print({k:round(v.area) for k,v in FO.items() if k!='axes' and hasattr(v,'area')},'morceaux de pelouse',len(sh.get_parts(FO['vert'])))
F=US.faces(FO,FO['axes'],h1,LB.NIV['base'],LB.NIV['creux'])
# recouvrements et trous
K=['rue','trot','place','vert'];print('recouvrement',{a+'/'+b:round(FO[a].intersection(FO[b]).area,2) for i,a in enumerate(K) for b in K[i+1:] if FO[a].intersection(FO[b]).area>.5},'trous dans l enceinte %.1f m2'%FO['clos'].difference(sh.union_all([FO[k] for k in K]+[FO['bati'],ro.buffer(5.1)]).buffer(.03)).area)
# seuils : sol visible devant chaque porte, a 0,3 / 1 / 2 m
R=[];SE=.13
for n in PB.BAT:      # every wall, each metre: the doors are somewhere on it
    P_=PB.contour_b(n)
    for i,(p,q) in enumerate(zip(P_,P_[1:]+P_[:1])):
        p,q=np.array(p),np.array(q);l=np.hypot(*(q-p));e=(q-p)/l;o=np.array([e[1],-e[0]])
        for s in np.arange(1.2,l-1.,1.5):
            for d in(.2,1.,2.):
                m=p+e*s+o*d
                if all(b==n or not sh.Polygon(PB.contour_b(b)).buffer(.1).contains(sh.Point(m)) for b in PB.BAT) and FO['clos'].contains(sh.Point(w(*m))): R.append((n,i,round(float(s),1),d,*w(*m),LB.ZB[n]+ZL+SE))
Z=US.hauteur(F,[r[4] for r in R],[r[5] for r in R]);e=np.array([r[6] for r in R])-Z
print('seuils :',len(R)//3,'points au pied des murs, ecart seuil-sol min %.3f max %.3f, sans sol %d'%(np.nanmin(e),np.nanmax(e),np.isnan(e).sum()));print('hors norme',[(r[0],r[1],r[2],r[3],round(float(x),2)) for r,x in zip(R,e) if np.isnan(x) or abs(x)>.12][:24])
# pentes du sol dur
I=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1));h=h1[I];du=sh.contains_xy(sh.union_all([FO[k] for k in K[:3]]).buffer(-.6),LB._x.ravel().astype(float),LB._y.ravel().astype(float)).reshape(h.shape);nb=LB.NIV['base'][I];gy,gx=np.gradient(nb);g=np.hypot(gx,gy);cu=abs(LB.nd.laplace(nb));o_=[(i_,j_) for i_,j_ in zip(*np.nonzero(du&(g>.33)))];q_=[]
[q_.append(o) for o in o_ if all(abs(o[0]-e_[0])+abs(o[1]-e_[1])>12 for e_ in q_)];print('raide (> 33 %%) : %d m2, en'%len(o_),[(round(float(LB.U[o])),round(float(LB.V[o])),round(float(g[o]),2)) for o in q_][:14],'bosse en',[round(float(q[np.argmax(np.where(du,cu,0))])) for q in(LB.U.ravel(),LB.V.ravel())]);print('pente du sol dur : mediane %.0f %%, 99 %% %.0f %%, max %.0f %% en'%(100*np.median(g[du]),100*np.percentile(g[du],99),100*g[du].max()),[round(float(q[np.argmax(np.where(du,g,0))]),0) for q in(LB.U.ravel(),LB.V.ravel())],'; bosse max %.2f m'%cu[du].max())
import ville29 as V29;sol=lambda x,y:float(LB.nd.map_coordinates(H,[[LB.R_-y],[x+LB.R_]],order=1)[0]);OB=V29.compose(PB,LB,sol,ZL)
print('ZB',sorted((round(v,2),n) for n,v in LB.ZB.items()));pp=[(n,m,round(sh.Polygon(PB.contour_b(n)).distance(sh.Polygon(PB.contour_b(m))),1),round(LB.ZB[n]-LB.ZB[m],2)) for i,n in enumerate(PB.BAT) for m in list(PB.BAT)[i+1:]];print('voisins a moins de 9 m, ecart > 15 cm :',[q for q in pp if q[2]<9 and abs(q[3])>.15])
VE=dict(vt_bus=(5.6,1.25));mal=[]
for o in OB:
    if o[0].startswith(('gm_t','tv_','break','fourgon','vt_cam','vt_bus')) and o[3] is None:
        a,b=VE.get(o[0],(2.2,.85));g=sh.Polygon([w(*q) for q in PB.tourne(PB.rc(-a,a,-b,b),o[1],o[2],o[4])]);k=g.difference(FO['rue']).area/g.area
        if k>.02: mal.append((o[0],round(o[1]),round(o[2]),round(k,2)))
print('vehicules hors chaussee',mal);print('lanternes',sum(o[0].startswith('vt_lant') for o in OB),'mal posees',[(round(o[1],1),round(o[2],1)) for o in OB if o[0]=='vt_lanterne1' and not .15<FO['rue'].distance(sh.Point(w(*o[1:3])))<1.2])
o2=[]
for n,b in PB.BAT.items():      # how low the ground goes along each wall, against the foot of the model
    g=sh.Polygon([w(*q) for q in PB.contour_b(n)]);z=[float(US.RV.lit(h1,*g.exterior.interpolate(s).coords[0]))-ZL-LB.ZB[n] for s in np.arange(0,g.length,.5)];j=json.load(open(D+'pret/entrepot_vt_'+n+'.json'))['assets']['entrepot_vt_'+n];min(z)<j['taille'][2]+.1 and o2.append((n,round(min(z),2),j['taille'][2]))
print('murs trop courts (sol au plus bas, pied du modele)',o2)
# on foot: a 0.5 m grid of the town; walls, objects and steps over 0.5 m stop; how much of the free ground is one piece
q=.5;gx,gy=np.meshgrid(np.arange(-125,120,q),np.arange(-90,80,q));X,Y=w(gx,gy);X_,Y_=X.ravel(),Y.ravel();lb=sh.contains_xy(FO['clos'],X_,Y_).reshape(gx.shape);K_=dict(vt_bus=(5.8,1.3),vt_fontaine=(3.3,3.3),vt_kiosque=(1.8,1.8),vt_abribus=(2.4,.9));hb=[sh.Polygon([w(*z) for z in PB.contour_b(n)]).buffer(.3) for n in PB.BAT]
for o in OB:
    if o[3] is None: a,b=K_.get(o[0],(2.3,.95) if o[0].startswith(('gm_t','tv_','break','fourgon','vt_cam')) else (.3,.3) if 'lant' in o[0] else (.95,.5));hb.append(sh.Polygon([w(*z) for z in PB.tourne(PB.rc(-a,a,-b,b),o[1],o[2],o[4])]).buffer(.3))
hb=sh.union_all(hb);sh.prepare(hb);lb&=~sh.contains_xy(hb,X_,Y_).reshape(gx.shape);la,_=LB.nd.label(lb);c_=np.bincount(la[la>0]);print('sol libre a pied : %d m2, d un seul tenant %.1f %%'%(lb.sum()*q*q,100*c_.max()/lb.sum()),[(round(float(gx[la==k].mean())),round(float(gy[la==k].mean())),round(c_[k]*q*q,1)) for k in np.argsort(-c_)[1:6] if c_[k]*q*q>2])
if 'plan' in A or 'vue' in A:
    from PIL import Image,ImageDraw
    k=9;im=Image.new('RGB',(250*k,180*k),(206,214,190));d=ImageDraw.Draw(im);p=lambda x,y:tuple(((np.array(PB.L(x,y))-[-125,85])*[k,-k]).tolist())
    for n,c in(('trot',(176,172,164)),('place',(214,196,160)),('vert',(120,170,96)),('rue',(92,94,98))):
        for q in sh.get_parts(FO[n]):
            if q.geom_type=='Polygon': d.polygon([p(*z) for z in q.exterior.coords],fill=c);[d.polygon([p(*z) for z in r.coords],fill=(176,172,164)) for r in q.interiors]
    for n,c in(('place',(214,196,160)),('vert',(120,170,96)),('rue',(92,94,98)),('mur',(236,230,216))):
        for q in sh.get_parts(FO[n]): q.geom_type=='Polygon' and (n=='place' or q.interiors.__len__()==0) and d.polygon([p(*z) for z in q.exterior.coords],fill=c)
    [d.polygon([p(*w(*z)) for z in PB.contour_b(n)],fill=(236,230,216),outline=(90,60,50)) for n in PB.BAT];[d.line([p(*c) for c in g_.coords],fill=(240,200,40),width=4) for g_ in sh.get_parts(ro)]
    for o in OB:
        if o[3] is None: x,y=p(*w(o[1],o[2]));hx,hy=PB.HAUTS.get(o[0],(.6,.6));t=math.radians(o[4]);d.polygon([p(*w(o[1]+a*math.cos(t)-b*math.sin(t),o[2]+a*math.sin(t)+b*math.cos(t))) for a,b in((-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy))],outline=(200,40,160))
    [d.ellipse([p(*w(a[1],a[2]))[0]-7,p(*w(a[1],a[2]))[1]-7,p(*w(a[1],a[2]))[0]+7,p(*w(a[1],a[2]))[1]+7],outline=(20,110,40),width=3) for a in LB.ARB];im.resize((250*k*3//4,180*k*3//4)).save(D+'essai/plan.png')
if 'vue' in A:
    os.makedirs(D+'essai/vue',exist_ok=True);US.modele(F,D+'essai/vue/sol_vue','sol_vue',*PB.O,H=h1,vert=sh.union_all([FO['rue'],FO['trot'],FO['place']]).buffer(-.4),zz=ZL)
    json.dump(dict(ZL=ZL,bats=LB.BATS,objets=[[o[0],o[1],o[2],float(US.RV.lit(h1,*w(o[1],o[2])))-ZL+(o[3][1] if o[3] else 0.) if o[3] is None or isinstance(o[3],tuple) else o[3],o[4]] for o in OB],arbres=[[a[0],a[1],a[2],float(US.RV.lit(h1,*w(a[1],a[2])))-ZL-.05,a[3]] for a in LB.ARB]),open(D+'essai/vue/place.json','w'))
