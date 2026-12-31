"""controle.py : nos objets dans essai/, avec un calcul a part (shapely) : flotte, chaussee, portes, coffres, bots, murs, chevauchements, passage de 1,2 m, stations atteignables et visibles ; vue.jpg"""
import sys;sys.path[:0]=['..','.'];from outil import *
import pose_rues as pr;from pose_rues import *
X=Map('essai/pret','essai/data');X.DI.update(js('kit/dims_ru.json'));X._mis=[];X._bp=np.array([p[:2] for p in X.PL['bots']['points']]);M=js('mis.json');objets(X);n0=len(M);P=[sh.Polygon(p) for _,p,_ in M]
av=js('avant/pret/m2_carte.json')['inst'];fl=[];us=set()
for n,l in X.C['inst'].items():
    for q in l[len(av.get(n,[])):]:
        us.add(n);b=X.DI.get(n)
        if b: c=coins(X,n,q[0],q[1],q[3]);g=q[2]+max(b[0][2],0)-min(X.sol(*p) for p in c);g>.35 and fl.append((n,round(g,2)))
print('objets',n0,'flottent',len(fl),fl[:6]);kit=set()
for f in glob.glob('../modeles2/pret/*.json')+glob.glob('avant/pret/*_kit*.json')+['kit/pret/ru_kit.json']:
    j=js(f);kit|=set(j['assets']) if isinstance(j,dict) and 'assets' in j else set()
print('sans modele 3D',sorted(us-kit)[:12]);T=sh.STRtree(P);k=T.query(P,'intersects');print('entre nous',[(M[a][0],M[b][0]) for a,b in k.T if a<b and P[a].intersection(P[b]).area>.02][:6])
print('sur une voie',[(M[i][0]) for i,p in enumerate(P) if min(X.route(*c)[0] for c in p.exterior.coords)<.0][:12]);D=sh.points(X._pc);print('devant une porte',[M[i][0] for i in T.query(D.tolist() and sh.buffer(D,1.2),'intersects')[1]][:8]);C=sh.points(np.array([c[:2] for c in X.C['coffres']+X.PL['coffres_fixes'] if isinstance(c,list)],float));print('sur un coffre',[M[i][0] for i in T.query(sh.buffer(C,.8),'intersects')[1]][:8],'sur un bot',len(T.query(sh.points(X._bp),'intersects')[1]))
al=[];n=len(X.PL['quartiers'])
for i,h in enumerate(X.PL['shops']):
    s=Lieu(X,n+i);lib=edt(s.G&(MUR|OBJ|EAU)==0)/K>.4
    from scipy.ndimage import label
    lab=label(lib)[0];c=rad(h[3]);cl=(h[0]+2.4*math.sin(c),h[1]-2.4*math.cos(c));al.append((lab[s.ij(cl)]>0 and lab[s.ij(cl)] in np.unique(lab[(s.vo==1)&lib]),not s.G[s.ij(cl)]&TOIT))
print('stations : reliees a la route, dehors',al)
# vue : six lieux, dessus
I=Image.new('RGB',(1500,1000));V=[(12,None),(11,None),(0,'SHOP')]
for m,(kk,cx,cy,R) in enumerate([(11,190,-20,60),(7,68,190,60),(18,398,-250,60),(12,480,75,60),(22+4,-494,33,20),(22+8,-412,193,20)]):
    s=Lieu(X,kk);w=500;g=(np.arange(w)+.5)*2*R/w-R;p=np.stack(np.meshgrid(cx+g,cy-g),-1);i=s.ij(p);G=s.G[i];im=np.full((w,w,3),(196,206,176),'u1');im[s.vo[i]==1]=(120,120,124);im[s.vo[i]==2]=(214,200,180);im[s.vo[i]==3]=(150,140,130);im[(G&TOIT)>0]=(150,110,96);im[(G&MUR)>0]=(70,40,36);t=Image.fromarray(im);d=ImageDraw.Draw(t);f=lambda q:[((a-cx+R)*w/2/R,(cy+R-b)*w/2/R) for a,b in q]
    for j in range(X._on):
        if X._op[j] is not None and abs(X._oc[j]-[cx,cy]).max()<R+5: d.polygon(f(X._op[j]),fill=(140,160,140))
    for nn,q,h in M:
        if abs(q[0][0]-cx)<R+5 and abs(q[0][1]-cy)<R+5: d.polygon(f(q),fill=(30,90,220) if nn in AUTOS else (230,60,30),outline=(0,0,0));R<30 and d.text(f(q)[0],nn[3:],fill=(0,0,0))
    I.paste(t,(m%3*500,m//3*500))
I.save('vue.jpg',quality=85)
