"""un_sol.py : UN SEUL SOL par lieu (regle 11). Rue, trottoir, place et pelouse se partagent tout le terrain clos, sans trou ni recouvrement, jusqu'au pied des murs.
 zones(...) -> formes shapely (metres du monde) ; faces(...) -> nappes et bordures pour rues_vt.ecrire ; controle(...) -> seuils, pentes. Rien ici n'est propre a l'hopital : voir S/equipes/batir/UN_SOL.md"""
import math,numpy as np,shapely as sh
import rues_vt as RV
U_=sh.union_all;aire=lambda g,a:U_([q for q in sh.get_parts(g) if q.geom_type=='Polygon' and q.area>a])
def zones(rues,batis,clos,routes,place=None,baies=(),plus=(),marge=1.6,trot=2.1,pied=3.2,pelouse=70.):
    """rues: [(points, half width)]; batis: {name: Polygon}; clos: Polygon of the grounds; routes: the roads outside (lines); place: Polygon of cobbles; baies: parking bays (Polygons) that belong to the street; plus: other ground to pave (roof of a cellar…)"""
    b=U_(list(batis.values()));ro=U_([sh.LineString(p).buffer(.01) for p in routes]);ru=U_([sh.LineString(p).buffer(l,quad_segs=8) for p,l in rues]).buffer(2.4).buffer(-2.4)
    ru=U_([ru,*baies]).buffer(.6,join_style='mitre').buffer(-.6,join_style='mitre').difference(b.buffer(marge,join_style='mitre')).difference(ro.buffer(1.2));ru=aire(ru.buffer(-.5).buffer(.5),30.)
    pl=(place or sh.Polygon()).difference(ru.buffer(1.5)).difference(b.buffer(-.3));pl=aire(pl.buffer(-.7).buffer(.7),6.)
    dur=U_([ru.buffer(trot),b.buffer(pied,join_style='mitre'),pl.buffer(1.5),*plus]).buffer(2.5).buffer(-2.5)
    ve=clos.buffer(-.1).difference(dur);ve=aire(ve.buffer(-1.7).buffer(1.7),pelouse);ve=ve.buffer(1.2).buffer(-1.2).difference(ru.buffer(trot-.05))      # what is too narrow to be a lawn is paved
    tr=U_([clos.difference(ve),U_([ru.buffer(trot),pl.buffer(1.5)]).difference(clos.buffer(-.1))]).difference(ro.buffer(5.)).difference(ru).difference(pl).difference(b.buffer(-.3));tr=aire(tr.buffer(-.02).buffer(.02),.8)
    return dict(rue=ru,trot=tr,place=pl,vert=ve,routes=ro,bati=b.buffer(-.3),mur=b)
def passages(points,rues,rue,l=1.5):
    """white stripes across the road at the given points (same frame as the streets)"""
    O=[]
    for p in points:
        d,A,q,w=min((sh.LineString(P).distance(sh.Point(p)),P,sh.LineString(P).project(sh.Point(p)),w_) for P,w_ in rues);L=sh.LineString(A);a,b=L.interpolate(q-.3),L.interpolate(q+.3);e=np.array([b.x-a.x,b.y-a.y]);e/=np.hypot(*e);n=np.array([-e[1],e[0]]);c=L.interpolate(q);c=np.array([c.x,c.y])
        for s in np.arange(-math.floor(w)+.0,math.floor(w)+.01,1.): k=c+n*s;O.append(sh.Polygon([k+e*x+n*y for x,y in((-l,-.25),(l,-.25),(l,.25),(-l,.25))]))
    return sh.MultiPolygon([q for q in sh.get_parts(sh.intersection(U_(O),rue.buffer(-.2))) if q.geom_type=='Polygon' and q.area>.4])
def faces(FO,axes,h1,base,creux):
    """h1: the ground as the game reads it back; base: ground before the streets go down; creux: how much they do"""
    hq=lambda x,y:RV.lit(h1,x,y);nb=lambda x,y:RV.lit(base,x,y);zt=lambda x,y:np.maximum(nb(x,y),hq(x,y))+.012;zr=lambda x,y:np.maximum(nb(x,y)-RV.lit(creux,x,y),hq(x,y))+.012
    F=RV.nappe('chaussee rue','sol_asphalte',FO['rue'],zr,axes)+RV.nappe('dalle paves','sol_trottoir',FO['trot'],zt)+(RV.nappe('dalle paves_place','sol_paves_place',FO['place'],zt) if not FO['place'].is_empty else [])
    pav=U_([FO['trot'],FO['place']]).buffer(.04);sh.prepare(pav)
    def lignes(g):
        O=[]
        for q in sh.get_parts(sh.line_merge(sh.intersection(g.boundary,pav.buffer(.06)))):
            if q.geom_type!='LineString' or q.length<2.: continue
            v=[]
            for t in np.linspace(.15,.85,7): p,e=q.interpolate(q.length*t),q.interpolate(q.length*t+.1);d=np.array([e.x-p.x,e.y-p.y]);d/=np.hypot(*d)+1e-9;v.append(pav.contains(sh.Point(p.x-d[1]*.25,p.y+d[0]*.25)))
            O.append(q if sum(v)>3 else q.reverse())
        return O
    F+=RV.bordures(lignes(FO['rue']),zt,zr)
    if FO.get('raies') is not None:      # zebra crossings follow the road, cut at its edges
        for g in RV.nappe('bordure','sol_bordure',FO['raies'],lambda x,y:zr(x,y)+.014): g['b'][:]=[.3,.1,99.,1.];F.append(g)
    if not FO['vert'].is_empty: F+=RV.bordures(lignes(FO['vert']),zt,lambda x,y:hq(x,y)-.02,.14)
    if FO.get('dehors') is not None: F+=RV.bordures(lignes(FO['dehors']),zt,lambda x,y:hq(x,y)-.02,.14)      # the town ends on a low kerb, then the meadow
    return F
def hauteur(F,X,Y):
    """height of the visible ground (the highest sheet) at some points, nan where there is none"""
    from scipy.spatial import cKDTree
    X,Y=np.asarray(X,float),np.asarray(Y,float);Z=np.full(len(X),np.nan)
    for f in F:
        if f['n']=='bordure': continue
        T=f['p'][f['x']];x,y,z=T[...,0],-T[...,2],T[...,1];t=cKDTree(np.stack([x.mean(1),y.mean(1)],1))
        for i,(a,b) in enumerate(zip(X,Y)):
            for k in t.query_ball_point((a,b),1.3):
                (x0,x1,x2),(y0,y1,y2)=x[k],y[k];d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
                if abs(d)<1e-9: continue
                u=((y1-y2)*(a-x2)+(x2-x1)*(b-y2))/d;v=((y2-y0)*(a-x2)+(x0-x2)*(b-y2))/d
                if u>-1e-3 and v>-1e-3 and u+v<1.001: Z[i]=np.nanmax([Z[i],u*z[k][0]+v*z[k][1]+(1-u-v)*z[k][2]])
    return Z
def modele(F,chemin,nom,x0,y0,H=None,R_=1280,bord=95,vert=None,zz=0.):
    """the same sheets as a model for the viewer (batir/vue/photo.cjs): local = world - (x0, y0, zz); H: the bare ground, drawn as grass under the rest"""
    import json
    MA={'sol_asphalte':'sol_asphalte','sol_trottoir':'sol_trottoir','sol_paves_place':'sol_paves_place','sol_bordure':'sol_bordure'};BU=bytearray();P=[];mats={}
    def met(a):
        while len(BU)%4: BU.append(0)
        o=len(BU);BU.extend(a.tobytes());return o
    def part(m,p,q,uv,x,te=None):
        p=np.stack([p[:,0]-x0,-p[:,2]-y0,p[:,1]-zz],1);q=np.stack([q[:,0],-q[:,2],q[:,1]],1);mn=p.min(0);sz=np.maximum(p.max(0)-mn,1e-3);k=len(p);c=np.zeros((k,4),'u1');w=int(k>65535)
        P.append(dict(m='ind_v_'+m,n=k,i=int(x.size),w=w,p=met(np.concatenate([np.round((p-mn)/sz*65535),np.zeros((k,1))],1).astype('<u2')),r=met(np.concatenate([np.round(np.clip(q,-1,1)*127),np.zeros((k,1))],1).astype('i1')),u=met(uv.astype('<f4')),x=met(x.astype('<u4' if w else '<u2')),mn=[float(v) for v in mn],sz=[float(v) for v in sz],c=met(c)))
        mats['ind_v_'+m]=dict(couleur=m+'_col.webp',rugosite=.95,metal=0.,verre=False,**({'teinte':te} if te else {}))
    for f in F: part(MA[f['m']],f['p'],f['q'],f['u'],f['x'])
    if H is not None:
        i0,j0=int(R_-y0)-bord,int(R_+x0)-bord;i,j=np.mgrid[0:2*bord+1,0:2*bord+1];x,y=j+j0-R_,R_-(i+i0);z=H[i0:i0+2*bord+1,j0:j0+2*bord+1].astype(float)
        if vert is not None: k=sh.contains_xy(vert,x.ravel().astype(float),y.ravel().astype(float)).reshape(x.shape);z=z-.12*k      # the bare ground hides under the sheets
        g=np.gradient(z);q=np.stack([-g[1],np.ones_like(z),-g[0]],-1).reshape(-1,3);q/=np.linalg.norm(q,axis=1)[:,None];n=2*bord+1;a=(i[:-1,:-1]*n+j[:-1,:-1]).ravel();X=np.concatenate([np.stack([a,a+n,a+1],1),np.stack([a+1,a+n,a+n+1],1)]);part('herbe',np.stack([x.ravel(),z.ravel(),-y.ravel()],1),q,np.stack([x.ravel(),y.ravel()],1)/3.,X)
    json.dump(dict(assets={nom:dict(parts=dict(near=P),lamps=[],col=dict(n=0,p=0))},mats=mats),open(chemin+'.json','w'));open(chemin+'.bin','wb').write(bytes(BU))
def enceinte(lignes,ouvertures,haut,dedans,long_=55.,pas=2.,h=1.0):
    """a wall that follows the ground without steps. lignes: [[(u,v)…]…] local; ouvertures: [(u, v, half width, kind)]; haut(u, v): ground, local; dedans: (u, v) of the middle of the place. -> pieces dict(u, v, murs=[dict(p, e, n, N=[[s, foot, top]…])], pil=[[u, v, foot, top, big]], por=[…])"""
    from scipy.ndimage import gaussian_filter1d
    M=[]
    for L_ in lignes:
        L_=[np.array(q,float) for q in L_];c=np.r_[0,np.cumsum([np.hypot(*(b-a)) for a,b in zip(L_,L_[1:])])];at=lambda s:np.array([np.interp(s,c,[q[k] for q in L_]) for k in(0,1)]);ss=np.arange(0,c[-1]+.01,.5);G=np.array([haut(*at(s)) for s in ss]);g2=lambda s:np.interp(s,ss,G);T=gaussian_filter1d(np.maximum(G,gaussian_filter1d(G,6,mode='nearest')),5,mode='nearest')+h;T=np.maximum(T,G+.8);t2=lambda s:float(np.interp(s,ss,T))
        for i,(a,b) in enumerate(zip(L_,L_[1:])):
            D_=c[i+1]-c[i];e=(b-a)/D_;n=np.array([e[1],-e[0]]);n=n if n@(np.array(dedans)-a)>0 else -n;tr=[]
            for u,v,w,k in ouvertures:
                q=np.array([u,v])-a;s=float(q@e)
                if abs(q@n)<.7 and -.1<s<D_+.1: tr.append((s-w,s+w,k))
            x=0.
            for t0,t1,k in sorted(tr)+[(D_,D_,None)]:
                if t0-x>.7:
                    m=max(1,math.ceil((t0-x)/long_))
                    for j in range(m):
                        s0,s1=x+(t0-x)*j/m,x+(t0-x)*(j+1)/m;K=max(1,round((s1-s0)/pas));N=[[float(s-s0),float(min(g2(c[i]+s),g2(c[i]+s)))-1.,t2(c[i]+s)] for s in np.linspace(s0,s1,K+1)];np_=max(1,round((s1-s0)/7.));PI=[]
                        for z in range(np_+1):
                            s=s0+(s1-s0)*z/np_
                            if z<np_ or j==m-1: PI.append([float(s-s0),g2(c[i]+s)-1.,t2(c[i]+s)+.26])
                        M.append(dict(p=[float(q) for q in a+e*s0],e=[float(q) for q in e],n=[float(q) for q in n],N=N,pil=[[float(q) for q in p_] for p_ in PI],por=[]))
                if k: M.append(dict(p=[float(q) for q in a+e*t0],e=[float(q) for q in e],n=[float(q) for q in n],N=[],pil=[],por=[[float(t1-t0),k,*[float(g2(c[i]+q)) for q in(t0-4.2,t0-2.1,t0,t1,t1+2.1,t1+4.2)]]]))
                x=max(x,t1)
    # neighbours together: pieces of about 60 m, so that each is drawn near or far by itself
    P=[];
    for m in M:
        l=m['N'][-1][0] if m['N'] else m['por'][0][0]
        if P and P[-1]['l']+l<62 and math.dist(P[-1]['m'][-1]['p'],m['p'])<62: P[-1]['m'].append(m);P[-1]['l']+=l
        else: P.append(dict(m=[m],l=l))
    O=[]
    for q in P:
        A=[np.array(m['p']) for m in q['m']]+[np.array(m['p'])+np.array(m['e'])*(m['N'][-1][0] if m['N'] else m['por'][0][0]) for m in q['m']];c=(np.min(A,0)+np.max(A,0))/2
        for m in q['m']: m['p']=[m['p'][0]-float(c[0]),m['p'][1]-float(c[1])]
        O.append(dict(u=round(float(c[0]),3),v=round(float(c[1]),3),murs=q['m']))
    return O
def barrieres(pieces):
    """solid lines of the wall, local, for whoever must not walk through it"""
    return [((q['u']+m['p'][0],q['v']+m['p'][1]),(q['u']+m['p'][0]+m['e'][0]*m['N'][-1][0],q['v']+m['p'][1]+m['e'][1]*m['N'][-1][0])) for q in pieces for m in q['murs'] if m['N']]
