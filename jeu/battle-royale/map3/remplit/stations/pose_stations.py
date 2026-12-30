"""pose_stations.py : def pose(X). Agrandit les 3 stations de scenes/, en batit 3 neuves, enterre les 2 mini-stations de campagne/, puis pose le bitume et les marquages dans m2_voies (matieres des routes). Moteur : scenes/pose_scenes.py"""
import os,sys,json,math,gzip,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[ICI,ICI+'../scenes',ICI+'../routes',ICI+'..']
import pose_scenes as PS;from pose_scenes import R,rep,rad,DUR
sys.path.append(ICI+'../../rue29/pylib');import table_st;import shapely as sh
from scipy.spatial import Delaunay
js=lambda f:json.load(open(f,encoding='utf8'));N_=2561;ME='STATIONS'
MINI=[((868,-235),('ca_sol_station','ca_pompes','ca_gasoline','ca_huiles','ca_kiosque','tv_citadine','ca_banc')),((-204,663),('ca_sol_station','ca_pompes','ca_gasoline','ca_huiles','ca_kiosque','tv_depanneuse','ca_etabli','ca_tonneau'))]
ATL=dict(P=(0,512,256,768),fauteuil=(0,768,256,1024),pneu0=(256,640,768,768),pneu1=(256,768,768,896),peint=(300,925,724,1000),droit=(768,512,1024,1024),huile=(1536,512,2048,1024),**{'trou%d'%i:(i*512,0,i*512+512,512) for i in range(4)})      # comme routes/pose.py
def masque(p):
    from PIL import Image,ImageDraw
    i=Image.new('L',(N_,N_));ImageDraw.Draw(i).polygon([(x+1280,1280-y) for x,y in p],fill=1);return np.array(i)>0
def aplat(H,c):
    """comme voies/pose_neuf.py, mais le plan est celui de `appui` (la cour d'origine) quand il est donne"""
    m=masque(c['pts']);y,x=np.nonzero(masque(c.get('appui') or c['pts']));p=np.linalg.lstsq(np.c_[x,y,np.ones(len(x))],H[y,x],rcond=None)[0];y,x=np.nonzero(m);b=(slice(max(0,y.min()-6),y.max()+7),slice(max(0,x.min()-6),x.max()+7));Y,Z=np.mgrid[b];f=np.clip(1-PS.edt(~m[b])/5,0,1);H[b]=H[b]*(1-f)+(p[0]*Z+p[1]*Y+p[2])*f
def enterre(X):
    n=0
    for (cx,cy),L in MINI:
        for m in L:
            for I in(X.C['inst'],X.PL['inst']):
                for q in I.get(m,[]):
                    if math.hypot(q[0]-cx,q[1]-cy)<10 and q[2]>-100: q[2]=-500.;n+=1
    return n//2
def bitume(a,J,C):
    """une nappe par station : anneaux pres du bord (usure du bord des routes), 2 m au milieu"""
    V_=js(ICI+'../scenes/acces.json')+js(ICI+'acces.json');F=[]
    for s in J:
        ps=[sh.Polygon(c['pts']) for c in C if c['nom'].split(' : ')[0]==s['nom']]+([sh.Polygon(s['cour'])] if s.get('cour') else []);U=sh.union_all(ps).buffer(.3).buffer(-.3);G=sh.union_all([U]+[sh.LineString(v['pts']).buffer(v['l']/2,cap_style='flat') for v in V_ if s['nom'].replace(' ','_') in v['nom']]);E=U.buffer(.9);Q=[]
        for r in(.9,.32,0,-1.1,-2.75):
            g=U.buffer(r)
            for l in([q.exterior for q in sh.get_parts(g)]): Q+=[l.interpolate(t).coords[0] for t in np.arange(0,l.length,1.)]
        x0,y0,x1,y1=U.bounds;i=U.buffer(-3.4);g=np.stack(np.meshgrid(np.arange(x0,x1,2.),np.arange(y0,y1,2.)),-1).reshape(-1,2);p=np.unique(np.r_[np.array(Q),g[sh.contains_xy(i,g[:,0],g[:,1])]].round(2),axis=0);t=Delaunay(p).simplices;c=p[t].mean(1);t=t[sh.contains_xy(E.buffer(.02),c[:,0],c[:,1])];A=p[t];cw=(A[:,1,0]-A[:,0,0])*(A[:,2,1]-A[:,0,1])-(A[:,1,1]-A[:,0,1])*(A[:,2,0]-A[:,0,0]);t[cw<0]=t[cw<0][:,::-1];t=t[np.abs(cw)>1e-3]
        P=sh.points(p);d=np.where(sh.contains(G,P),1,-1)*sh.distance(G.boundary,P);d=np.clip(d,-.9,2.75);z=a.sols(p)+.05;b=np.stack([d*100,np.full(len(p),80.),np.full(len(p),9900.),p[:,0]*0+25],1)
        F.append(dict(n='chaussee route',m='sol_asphalte',P=np.c_[p[:,0],z,-p[:,1]],N=np.tile([0,1.,0],(len(p),1)),U=np.c_[p[:,0],-p[:,1]],B=b.astype('<i2'),X=t))
    return F
def marques(a,J):
    F={}
    for s in J:
        t=table_st.T[s['nom']];rn=np.random.default_rng(int(abs(s['x'])*7+abs(s['y'])));L=F.setdefault(s['nom'],[]);cp=s['cap']
        def m(im,u,v,h_,w,h,us=.5,fo=.95,so=1.):
            """h_ : cap (repere de la station) du haut de l'image"""
            x,y=rep(s['x'],s['y'],cp,u,v);e=np.array([math.cos(rad(cp+h_)),math.sin(rad(cp+h_))]);r=np.array([e[1],-e[0]]);q=np.array([np.array([x,y])+r*i*w/2+e*j*h/2 for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]);x0,y0,x1,y1=ATL[im];uv=np.array([[x0,y1],[x1,y1],[x1,y0],[x0,y0]])/[2048,1024];L.append((im,np.c_[q[:,0],a.sols(q)+.058,-q[:,1]],uv,[255*so,255*us,int(rn.integers(256)),255*fo]))
        for u,v,du,dv,n,f in t['cases']:
            tr=0 if dv else 90;k=lambda i:(u+du*i,v+dv*i)
            for i in range(n+1): m('peint',*k(i-.5),tr,.11,5.)
            m('fauteuil',*k(0),f,1.5,1.5);m('P',*k(n//2),f,1.35,1.9)
            for i in range(0,n,2): m('huile',*k(i+.02),f,1.5,1.5,0,.85,.6)
        for i,(u,v,r) in enumerate(t['trous']): m('trou%d'%((i+int(abs(s['x'])))%4),u,v,rn.uniform(0,360),r,r*rn.uniform(.8,1.1),0,1.,0)
        for h in t['huile']: r=h[2] if len(h)>2 else 1.9;m('huile',h[0],h[1],rn.uniform(0,360),r,r,0,.95,.6)
        for i,(u,v,f) in enumerate(t['fleches']):
            m('droit',u,v,f,1.9,3.8)
            for o in(-.75,.75): c=math.cos(rad(f)),math.sin(rad(f));m('pneu%d'%(i&1),u-c[0]*4.4-c[1]*o,v-c[1]*4.4+c[0]*o,f+90,6.,.26,0,.8,.95)
    return [dict(n='marquage',m='rt_marques',P=np.concatenate([q[1] for q in L]),N=np.tile([0,1.,0],(4*len(L),1)),U=np.concatenate([q[2] for q in L]),B=np.repeat(np.array([q[3] for q in L]),4,0).astype('u1'),X=np.concatenate([np.array([[0,1,2],[0,2,3]])+4*i for i in range(len(L))])) for L in([sorted(l,key=lambda q:(q[0].startswith('trou'),q[0]!='huile')) for l in F.values()])]
def ecrit(P,F):
    """ajoute nos nappes a m2_voies (relancable : les anciennes, toujours en fin de fichier, sont coupees)"""
    J=js(P+'m2_voies.json');O=bytearray(gzip.open(P+'m2_voies.bin.gz').read());v=[f for f in J if f.get('lieu')==ME]
    if v: k=min(f['p'] for f in v);J=[f for f in J if f.get('lieu')!=ME];assert all(f['x']<k for f in J);del O[k:]
    def met(b):
        while len(O)%4: O.append(0)
        r=len(O);O.extend(b);return r
    for f in F:
        V=f['P'];mn=np.round(V.min(0),3)-.001;sz=np.round(np.maximum(V.max(0)-mn,1e-3),4)+.003;c=V.mean(0);assert len(V)<65536
        J.append(dict(n=f['n'],m=f['m'],k=int((c[0]+1280)//128)*100+int((c[2]+1280)//128),nv=len(V),ni=int(f['X'].size),mn=[float(round(e,4)) for e in mn],sz=[float(round(e,4)) for e in sz],p=met(np.round((V-mn)/sz*65535).astype('<u2').tobytes()),q=met(np.c_[np.round(f['N']*127),np.zeros(len(V))].astype('i1').tobytes()),u=met(f['U'].astype('<f4').tobytes()),b=met(f['B'].tobytes()),x=met(f['X'].astype('<u2').tobytes()),lieu=ME))
    open(P+'m2_voies.bin.gz','wb').write(gzip.compress(bytes(O),9,mtime=0));json.dump(J,open(P+'m2_voies.json','w'),separators=(',',':'))
def glisse(a,s,t,o):
    """un petit objet laisse passer les bots : 1,2 m au plus de sa place ; les autos dans leurs cases, les batiments et les cuves ne bougent pas"""
    n,u,v,r,k=o
    if k.get('bat') or k.get('sur') or max(np.ptp(a.X.DI[n][:2],0)[:2] if n in a.X.DI else [9])>(9 if s['nom']=='PLEIN-PHARE' else 4.3): return o
    for d in(0,.6,1.2)+((2.,3.)if s['nom']=='PLEIN-PHARE' else ()):
        for e in range(0,360,45 if d else 360):
            U,V=u+d*math.cos(rad(e)),v+d*math.sin(rad(e))
            if a.ok(n,*rep(s['x'],s['y'],s['cap'],U,V),s['cap']+r,m=.15,non=DUR|R.ROUTE|R.PT) is not None: return n,U,V,r,k
    return o
def pose(X):
    f=ICI+'../modeles2/dims_nu.json'
    if os.path.exists(f) and any(n.startswith('nu_') for n in X.C['inst']) or os.environ.get('NU'): X.DI.update({k:v for k,v in js(f).items() if k not in X.DI})      # seulement si les modeles sont dans la map
    J=js(ICI+'sites_st.json');C=js(ICI+'cours.json');old={z['nom']:z for z in js(ICI+'../scenes/sites.json')};n0,r0=len(X.neufs),len(X.refus);ot=enterre(X)
    for s in J: s.update(cour=old[s['nom']]['cour'] if s.get('vieux') else None)
    i,vg=PS.ICI,PS.VEG;PS.ICI,PS.VEG=ICI,vg+('rocher_',);PS.defriche(X,[dict(main=1,cour=c['pts']) for c in C]+[dict(main=1,cour=[rep(s['x'],s['y'],s['cap'],u,v) for u,v in((-2,-16),(2,-16),(2,-14),(-2,-14))]) for s in J],{});PS.ICI,PS.VEG=i,vg
    for c in C: aplat(X.H,c)
    a=R.A(X)
    for v in js(ICI+'acces.json'): a.disques(np.array(v['pts']),v['l']/2+.8,R.ROUTE)
    for c in C:
        g=np.stack(np.meshgrid(np.arange(-34,34,.2),np.arange(-34,34,.2)),-1).reshape(-1,2)+np.mean(c['pts'],0);g=g[sh.contains_xy(sh.Polygon(c['pts']).buffer(3),g[:,0],g[:,1])];x,y=a.ij(g);a.G[y,x]&=~np.uint8(R.LIEU)      # la place des mini-stations est a nous
    tot=0;K=[]
    for s in J:
        t=dict(table_st.T[s['nom']]);O=[]
        for o in t['obj']:
            m=next((q for q in o[0].split('|') if q in X.DI),None)
            if not o[4].get('rien') or m and m.startswith('nu_'): O.append(glisse(a,s,t,(m or o[0],*o[1:])))
        t['obj']=O;tot+=len(O);PS.met(a,t,PS.place(a,t,s['x'],s['y'],s['cap'],0,False,1))
        for u,v,g in t['coffres']: x,y=rep(s['x'],s['y'],s['cap'],u,v);K.append([round(x,3),round(y,3),round(X.sol(x,y),3),round((s['cap']+g)%360,1)])
        if t['fumee']: u,v,h=t['fumee'];x,y=rep(s['x'],s['y'],s['cap'],u,v);math.hypot(x-119.82,y+214.65)>.5 and X.C['vie']['fumees'].append([round(x,2),round(y,2),round(X.sol(x,y)+h,2),2])
    json.dump(K,open(ICI+'coffres.json','w'));F=bitume(a,J,C)+marques(a,J)
    if os.path.exists(X.P+'m2_voies.bin.gz'): ecrit(X.P,F)
    print('STATIONS',len(J),'objets',len(X.neufs)-n0,'sur',tot,'; mini enterrees',ot,'objets ; chemins de bots touches',a.coupes,'; nappes',len(F),'triangles',sum(len(f['X']) for f in F));print('refuses',X.refus[r0:]);return a
