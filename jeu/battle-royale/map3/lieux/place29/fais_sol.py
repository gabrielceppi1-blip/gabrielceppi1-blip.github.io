"""fais_sol.py [plan] [vue] : le sol tel que le jeu le relira -> dalles.json ; controles (trous, recouvrements, seuils, pentes) ; plan: essai/plan.png ; vue: essai/vue/sol_vue + place.json pour vue_sol.py"""
import sys,json,os,math,numpy as np
A=sys.argv[1:];sys.argv=['x','pose'];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import lieu_cm as LB,plan_cm as PB,un_sol as US,rues_vt as RV,dalles_cm,shapely as sh
D=PB.D;P=D+'../final/pret3/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);H0=H.copy()
ZL=LB.refait(H,S,G);t=D+'essai/_sol.bin.gz';LB.ecrit_sol(t,C,H,S);h1,_=LB.lis_sol(t,C);os.remove(t);dalles_cm.faire(h1,ZL);FO=LB.FO;Z=LB.ZO;F=LB.nappes(h1);hz=lambda u,v,h=h1:RV.lit(h,*PB.W(np.asarray(u,float),np.asarray(v,float)))-ZL
K=dict(rue=Z['rue'],trot=Z['trot'],vert=Z['vert'],**{'dal%d'%k:g for k,g in enumerate(Z['dal'])});n=list(K);print({k:round(g.area) for k,g in K.items()},'recouvrement',{a+'/'+b:round(K[a].intersection(K[b]).area,2) for i,a in enumerate(n) for b in n[i+1:] if K[a].intersection(K[b]).area>.05})
tr=Z['clos'].difference(sh.union_all([*K.values(),Z['ba'],Z['voie'],*sum(Z['ex'],[])]).buffer(.03)).difference(Z['ro'].buffer(5.));print('trous %.1f m2'%tr.area,[(round(q.area,1),*[round(c) for c in q.centroid.coords[0]]) for q in sh.get_parts(tr) if q.area>.3][:8])
ch=[k for k in range(4) if False]
# le terrain ne depasse jamais la pierre ; ou il est plus bas, la pierre porte
q=[]
for k,g in enumerate(Z['dal']):
    x0,y0,x1,y1=g.bounds;X,Y=np.meshgrid(np.arange(x0,x1,.35),np.arange(y0,y1,.35));i=sh.contains_xy(g,X.ravel(),Y.ravel());e=hz(X.ravel()[i],Y.ravel()[i])-PB.HE*k;j=np.argmax(e);q.append((k,'max %.3f'%e.max(),[round(float(v),1) for v in(X.ravel()[i][j],Y.ravel()[i][j])],'plus haut que la pierre %.1f m2'%((e>.028).sum()*.1225),'creux %.0f m2'%((e<-.03).sum()*.1225)))
print('terrain sous la pierre',q)
R=[]
for n_,k,u,v,a,b in PB.portes_sol(): [R.append((n_,k,d,u+a*d,v+b*d)) for d in(.2,1.,2.)]
pts=sh.points([r[3] for r in R],[r[4] for r in R]);zs=np.full(len(R),np.nan)
for k,g in enumerate(Z['dal']): i=sh.contains(g.buffer(.02),pts)&np.array([r[1]==k for r in R]);zs[i]=PB.HE*k+.03
i=np.isnan(zs);W_=[PB.W(r[3],r[4]) for r in R];zz=US.hauteur([f for f in F if f['n']!='bordure'],[w[0] for w in W_],[w[1] for w in W_])-ZL;zs=np.where(i,zz,zs);e=np.array([PB.HE*r[1]+.04+(1.88 if r[0]=='mairie' else 0) for r in R])-zs
print('seuils : %d portes, ecart min %.3f max %.3f, sans sol %d'%(len(R)//3,np.nanmin(e),np.nanmax(e),np.isnan(e).sum()),'hors norme',[(r[0],r[1],r[2],round(r[3]),round(r[4]),round(float(x),2)) for r,x in zip(R,e) if (np.isnan(x) or abs(x)>.12) and r[0]!='mairie'][:12])
for f,(p,l) in zip('OE',PB.RUES): L=sh.LineString(p);print('rue',f,[round(float(hz(*L.interpolate(s).coords[0])),2) for s in range(0,int(L.length),3)])
g=sh.union_all([Z['rue'],Z['trot']]).buffer(-.6);x0,y0,x1,y1=g.bounds;X,Y=[a.ravel() for a in np.meshgrid(np.arange(x0,x1,.5),np.arange(y0,y1,.5))];i=sh.contains_xy(g,X,Y);X,Y=X[i],Y[i];h_=lambda a,b:RV.lit(LB.NIV['base'],*PB.W(a,b));s=np.hypot(h_(X+.7,Y)-h_(X-.7,Y),h_(X,Y+.7)-h_(X,Y-.7))/1.4;j=np.argsort(-s)[:400:80];print('pente des sols gris et rues : max %.2f, > 25 %% : %.0f m2'%(s.max(),(s>.25).sum()*.25),[(round(float(X[a])),round(float(Y[a])),round(float(s[a]),2)) for a in j])
b=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1));dr=LB.droutes(G,LB._x,LB._y);print('route : ecart max a moins de 4,4 m %.3f'%abs(H[b]-H0[b])[dr<4.4].max(),'; bord du carre %.3f'%max(abs(H[b]-H0[b])[0].max(),abs(H[b]-H0[b])[-1].max(),abs(H[b]-H0[b])[:,0].max(),abs(H[b]-H0[b])[:,-1].max()));print('pied des murets (sol dehors)',[round(float(min(hz(a[0],a[1]),hz(a[2],a[3]),hz((a[0]+a[2])/2,(a[1]+a[3])/2)))-(0 if a[1]<30 else 10.2),2) for a in PB.MURETS])
J=json.load(open(P+'m2_voies.json'));print('routes',{(f['n'],f['m']) for f in J if 'chaussee' in f['n']})
if 'plan' in A:
    from PIL import Image,ImageDraw
    k=8;p=lambda q:((q[0]+72)*k,(68-q[1])*k);im=Image.new('RGB',(150*k,140*k),(150,180,120));d=ImageDraw.Draw(im)
    def pol(g,c,T=(255,0,200)):
        for q in sh.get_parts(g):
            if q.geom_type=='Polygon' and q.area>1e-3:
                m=Image.new('L',im.size,0);dm=ImageDraw.Draw(m);dm.polygon([p(a) for a in q.exterior.coords],fill=255);[dm.polygon([p(a) for a in r.coords],fill=0) for r in q.interiors];im.paste(c,mask=m)
    im.paste((255,0,200),mask=Image.new('L',im.size,0));pol(Z['clos'],(255,0,200))
    for q in Z['dal']: pol(q,(235,222,190))
    pol(Z['trot'],(165,163,158));pol(Z['rue'],(74,76,84));pol(Z['vert'],(110,165,85));d=ImageDraw.Draw(im)
    for r in PB.routes(G,175): len(r)>1 and d.line([p(q) for q in r],fill=(40,40,50),width=8*k)
    for n_ in PB.BAT: d.polygon([p(q) for q in PB.contour_b(n_)],fill=(250,246,236),outline=(200,40,30));d.text(p((PB.BAT[n_]['u']-3,PB.BAT[n_]['v'])),n_,fill=(0,0,0))
    for m in PB.MURETS: d.line([p(m[:2]),p(m[2:4])],fill=(110,60,30),width=4)
    for r in PB.ruelles(): d.polygon([p(q) for q in r],fill=(255,240,150),outline=(90,80,60))
    for a,(x,y) in zip(PB.VOLU,PB.VOL): [d.polygon([p(q) for q in PB.rc(*c,x,y)],fill=(255,240,150),outline=(90,80,60)) for c in a]
    for f in F:
        if f['n']=='bordure':
            for a in range(0,len(f['x']),4): q=f['p'][f['x'][a]].mean(0);x,y=p(PB.L(q[0],-q[2]));d.ellipse((x-1.5,y-1.5,x+1.5,y+1.5),fill=(200,30,30))
    for o in LB.I:
        hx,hy=PB.HAUTS.get(o[0],(2.2,.95) if o[0][:2] in('gm','tv') or 'camion' in o[0] else (1.,.4));t=math.radians(o[4]);d.polygon([p((o[1]+a*math.cos(t)-e*math.sin(t),o[2]+a*math.sin(t)+e*math.cos(t))) for a,e in((-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy))],fill=(40,90,220))
    for a in LB.ARB: x,y=p(a[1:3]);d.ellipse((x-6,y-6,x+6,y+6),outline=(10,110,30),width=2)
    im.save(D+'essai/plan.png')
if 'vue' in A:
    US.modele(F,D+'essai/vue/sol_vue','sol_vue',*PB.O,H=h1,vert=sh.union_all([FO['rue'],FO['trot']]).buffer(-.4),zz=ZL)
    json.dump(dict(ZL=ZL,bats=LB.BATS,objets=[[o[0],o[1],o[2],float(hz(o[1],o[2])) if o[3] is None else o[3],o[4]] for o in LB.I],arbres=[]),open(D+'essai/vue/place.json','w'))
