"""pose.py <pret> [data] : LES DETAILS (murets, coins de vie, facades, sol, dedans). APRES tous les lieux, le transport, les routes et le mobilier. Ote d'abord ses objets (dt_* et ceux notes dans la carte sous « details31 ») : relancable."""
import sys,shutil,collections,time,zlib;from commun_dt import *;from coins import *;from numba import njit
D=Q+'details/';E=Etat(sys.argv[1]);PR=E.PR;DA=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 and not sys.argv[2].startswith('-') else None;C,G=E.C,E.G;SEUL=os.environ.get('SEUL','').split(',') if os.environ.get('SEUL') else None
for n,o in C.pop('details31',{}).items():
    k={tuple(q[:4]) for q in o};C['inst'][n]=[q for q in C['inst'].get(n,[]) if tuple(q[:4]) not in k]
    if not C['inst'][n]: del C['inst'][n]
LI=G['bots']['liens'];BPT=G['bots']['points']
for i_,a_,b_,pa,pb in sorted(C.pop('details31_liens',[])):
    if max(a_,b_)<len(BPT) and [round(v,2) for v in BPT[a_][:3]]==pa and [round(v,2) for v in BPT[b_][:3]]==pb: LI.insert(min(i_,len(LI)),[a_,b_])
AVANT=[tuple(q) for q in LI];OTE=set();VOIS=collections.defaultdict(set)
for a_,b_ in AVANT: VOIS[a_].add(b_);VOIS[b_].add(a_)
KD=json.load(open(D+'pret/dt_kit.json'))['assets'];INST=collections.defaultdict(list);PQ=json.load(open(PR+'m2_paquets.json'));CT=collections.defaultdict(collections.Counter)
CO_={q['nom']:sh.Polygon(q['contour']).buffer(0) for q in G['petits']+G['quartiers'] if q.get('contour')};VOIE=sh.LineString([p[:2] for p in G['rail']['voie']]).buffer(4.2);RIV=sh.LineString([p[:2] for p in C['riviere']]).buffer(13) if C.get('riviere') else sh.Polygon();INTERDIT=U_([VOIE,RIV,sh.Point(320,-130).buffer(60),sh.Point(290,330).buffer(110)])
hz=lambda n:zlib.crc32(n.encode())
def taille(n): A=E.asset(n);return A[1]['taille'] if A and A[1]['taille'] else (-.3,-.3,0,.3,.3,1)
def vers(x,y,a): g=math.radians(a);X=np.array([math.cos(g),math.sin(g)]);return X,np.array([X[1],-X[0]])      # along the wall, away from it
def ajoute(L,n,x,y,a,z=None,dz=0.,p=None,couche=True):
    t=taille(n);p=p or rect(x,y,a,t[3]-t[0],t[4]-t[1],(t[0]+t[3])/2,(t[1]+t[4])/2)
    if z is None: z=min([haut(E,L,x,y)]+[haut(E,L,*q) for q in list(p.exterior.coords)[:4]])
    INST[n].append([round(float(x),3),round(float(y),3),round(float(z+dz),3),round(float(a)%360,2),1,0]);CT[L.nom][n]+=1
    if couche: L.pose.append(dict(n=n,x=x,y=y,p=p))
def prepare(nom,r):
    L=E.lieu(nom,r);L.pave=L.nappes and any(f.get('lieu')==nom and f['m'] in('sol_trottoir','sol_paves_place','sol_paves') for f in E.V);c=L.c;L.ct=CO_.get(nom,sh.Point(c).buffer(30)).buffer(3)
    T=E.tri(lambda f:f['m'].startswith(('kit_','dec_')) and f['m'] not in('dec_lampe',),c,r);du=[]
    if len(T):
        h=np.array([E.terrain(*q) for q in T.mean(1)[:,:2]]);w=(T[...,2].max(1)>h+.25)&(T[...,2].min(1)<h+2.2);T=T[w];L.durs=[g for g in sh.convex_hull(sh.multipoints(T[...,:2])) if not g.is_empty] if len(T) else []
    else: L.durs=[]
    L.bt=[];L.bl=[];DA_=[];MU_=sh.STRtree(L.murs or [sh.Point(9e5,9e5)])
    for n,x,y,z,a in L.bat:
        t=taille(n);L.bt.append(dict(n=n,x=x,y=y,z=z,a=a,t=t,p=rect(x,y,a,t[3]-t[0],t[4]-t[1],(t[0]+t[3])/2,(t[1]+t[4])/2)));A=E.asset(n)
        if not A: continue
        j=A[1]['col'];M_=np.fromfile(A[0][:-5]+'.bin','<f4',j['n']*9,offset=j['p']).reshape(-1,3,3).astype(float) if j and j['n'] else np.zeros((0,3,3))
        if not len(M_): continue
        g=math.radians(a);Mw=M_@np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]])+np.array([x,y,z]);kk=np.cross(Mw[:,1]-Mw[:,0],Mw[:,2]-Mw[:,0]);ll=np.linalg.norm(kk,axis=1)+1e-9;pl=(abs(kk[:,2])/ll>.985)&(ll>.3)&(np.ptp(Mw[...,2],axis=1)<.12);Mw=Mw[pl];DA_+=[q for q in Mw if -.35<q[:,2].mean()-E.terrain(*q[:,:2].mean(0))<.45];M_=M_@np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]]);k=np.cross(M_[:,1]-M_[:,0],M_[:,2]-M_[:,0]);l=np.linalg.norm(k,axis=1);w=(M_[...,2].min(1)>2.1)&(abs(k[:,2])>.3*l)&(l>.1);H_=M_[w][...,:2]+np.array([x,y])
        if not len(H_): continue
        for g in sh.get_parts(U_([q.buffer(.25) for q in sh.convex_hull(sh.multipoints(H_)) if not q.is_empty])):      # what has a roof; its walls give the true corners
            if g.area<16: continue
            w=[L.murs[k] for k in MU_.query(g,predicate='intersects')]
            if len(w)<3: continue
            h=sh.convex_hull(U_(w).intersection(g.buffer(.3)));m=h.minimum_rotated_rectangle
            if m.area<14 or h.is_empty: continue
            L.bl.append(dict(n=n,x=x,y=y,z=z,a=a,rect=h.area/m.area>.86,p=m if h.area/m.area>.86 else g.buffer(-.4)))
    if DA_: L.T=np.concatenate([L.T,np.array(DA_)]) if len(L.T) else np.array(DA_);L.ta=sh.STRtree(sh.polygons(sh.linearrings(np.concatenate([L.T[...,:2],L.T[:,:1,:2]],1))))
    L.dalle=U_([q for q in sh.convex_hull(sh.multipoints(np.array(DA_)[...,:2])) if q.area>.02]) if DA_ else sh.Polygon()
    L.tm=sh.STRtree((L.murs+L.durs) or [sh.Point(9e5,9e5)]);vert=L.ct.difference(L.rue.buffer(.5)).difference(INTERDIT);L.toits=U_([b['p'] for b in L.bl]) if L.bl else sh.Polygon()
    # an enclosure (walls, fences) with the place inside: nothing goes on its other side
    clo=U_([sh.simplify(g,.2).buffer(3.2,quad_segs=2) for g in L.murs+L.durs]+[g.buffer(2.6,quad_segs=2) for g,n_ in L.obs if re.search('palis|grille|mur|clot|barr|haie',n_) and g.geom_type=='Polygon']);clo=max((sh.Polygon(g.exterior) for g in sh.get_parts(clo) if g.geom_type=='Polygon'),key=lambda g:g.area,default=sh.Polygon())
    pres_=L.toits.buffer(13.);L.dur=L.sol.intersection(L.ct).difference(INTERDIT) if L.pave else vert.intersection(pres_);z=(L.dur if nom=='COUP-FRANC' else U_([L.dur,vert.difference(L.rue.buffer(1.)).intersection(pres_)]) if L.pave else vert.intersection(pres_)).buffer(0);L.ferme=clo.area>.55*max(z.area,1) and clo.intersection(z).area>.6*z.area
    if L.ferme: z=z.intersection(clo.buffer(-3.))
    large=L.rue.buffer(-7).buffer(7).intersection(L.toits.buffer(5.)).intersection(L.ct).difference(INTERDIT)      # a yard of asphalt is no road: things may stand along its walls
    L.zone=U_([z,large]).buffer(0);L.propre=U_([L.dur,large,L.dalle]).buffer(.05) if L.pave else U_([L.dalle,L.zone]);sh.prepare(L.zone);sh.prepare(L.dur);L.murets=[];L.AN=[];L.vu=collections.Counter();L.tp=[sh.Point(q) for q in L.portes]
    w=[i for i,q in enumerate(BPT) if math.hypot(q[0]-c[0],q[1]-c[1])<r+12];L.tpo=sh.STRtree([sh.Point(BPT[i][:2]) for i in w] or [sh.Point(9e5,9e5)]);S_=set(w);L.li=[q for q in AVANT if q[0] in S_ and q[1] in S_ and BPT[q[0]][:2]!=BPT[q[1]][:2]];L.tli=sh.STRtree([sh.LineString([BPT[i][:2],BPT[j][:2]]) for i,j in L.li] or [sh.Point(9e5,9e5)]);L.refus=collections.Counter();return L
def coupe(L,p):
    """the bot links that p cuts; None if a bot would lose its way (every cut link must have a short way round)"""
    k=[L.li[i] for i in L.tli.query(p.buffer(.30),predicate='intersects')] if L.li else [];k=[q for q in k if q not in OTE]
    if not k: return []
    K=set(k);non=lambda a,b:(a,b) in K or (b,a) in K or (a,b) in OTE or (b,a) in OTE
    for a,b in k:
        vu={a};F=[a];ok_=False
        for _ in range(14):
            F2=[]
            for q in F:
                for v in VOIS[q]:
                    if v not in vu and not non(q,v): vu.add(v);F2.append(v)
            if b in vu: ok_=True;break
            F=F2
        if not ok_: return None
    return k
def vides(L,pas=1.5):
    """how far each open spot is from anything: the yards and pavements of the place"""
    z=(L.dur.intersection(L.zone) if L.pave and L.dur.area>200 else L.zone).difference(L.toits);a,b,c,d=z.bounds;X,Y=np.meshgrid(np.arange(a,c,pas),np.arange(b,d,pas));X,Y=X.ravel(),Y.ravel();k=sh.contains_xy(z,X,Y);P=np.stack([X[k],Y[k]],1)
    if not len(P): return P,np.zeros(0)
    pt=sh.points(P);D_=np.full(len(P),60.)
    for t in(L.tm,L.to,sh.STRtree([q['p'] for q in L.pose] or [sh.Point(9e5,9e5)])): i,ds=t.query_nearest(pt,return_distance=True,all_matches=False);D_[i[0]]=np.minimum(D_[i[0]],ds)
    return P,D_
def ok(L,p,mur=.04,obs=.45,bots=.40,porte=1.9,seul=.8,zone=None,pente=.14):
    z=None;r='zone' if not (zone or L.zone).contains(p) else 'mur' if mur is not None and dmin(L.tm,p)<mur else 'objet' if dmin(L.to,p)<obs else 'point' if bots>0 and dmin(L.tpo,p)<bots else 'porte' if any(p.distance(q)<porte for q in L.tp) or any(p.distance(sh.Point(q))<1.3 for q in L.co) else 'nous' if any(p.distance(q['p'])<seul for q in L.pose) else ''
    if not r: z=[haut(E,L,*q) for q in list(p.exterior.coords)[:4]];r='pente' if max(z)-min(z)>pente*math.sqrt(p.area)+.05 else 'bord' if any(h-E.terrain(*q)>.07 and not L.dalle.contains(sh.Point(q)) for h,q in zip(z,list(p.exterior.coords)[:4])) else ''
    if not r and bots>0:
        k=coupe(L,p)
        if k is None: r='chemin'
        else: L.k=k
    L.refus[r]+=1;return not r
def jumeaux(L,items,x,y,dm=10.):
    noms={i[0] for i in items};return any(q['n'] in noms and math.hypot(q['x']-x,q['y']-y)<dm+2.5 for q in L.pose) or any(math.hypot(o[0]-x,o[1]-y)<dm+2 for n in noms if not n.startswith('dt_') for o in C['inst'].get(n,[]))
def coin(L,k,x,y,a,tab=V,m='p'):
    """x, y: foot of the wall in the middle of the corner; a: turn whose front looks away from the wall"""
    X,f=vers(x,y,a)
    for it in tab[k][2]:
        n=it[0].format(m=m)
        if n not in KD and n not in PQ: continue
        px,py=np.array([x,y])+X*it[1]+f*it[2];dz=it[4] if len(it)>4 else 0;ajoute(L,n,px,py,a+it[3],dz=dz,couche=dz==0)
# ---- murets
def chaine(L,P0,u,n,avec,debut=.25):
    """n modules of 2 m from the point P0 along u; the ones that would stand in the way are left out (an opening)"""
    O=[];a=math.degrees(math.atan2(u[1],u[0]));N=np.array([-u[1],u[0]])
    for i in range(n):
        c=P0+u*(debut+1+2*i);p=rect(*c,a,2.,.52);zo=[haut(E,L,*(c+u*s)) for s in(-1,1)];zc=[haut(E,L,*(c+N*s)) for s in(-.3,.3)]
        bon=L.zone.contains(p) and dmin(L.to,p)>.45 and dmin(L.tpo,p)>.45 and not any(p.distance(q)<2. for q in L.tp) and not any(p.distance(sh.Point(q))<1.2 for q in L.co) and abs(zo[0]-zo[1])<.30 and abs(zc[0]-zc[1])<.22 and all(p.distance(q['p'])>(1.2 if q.get('ch')!=avec else -1) for q in L.pose)
        if bon: d=dmin(L.tm,p);bon=d>(2.4 if i else -.01 if debut<.3 else 2.4) or (i==0 and d>.0) or (i==1 and d>1.6)
        O.append((bon,c,a,min(zo),max(zo)))
    return O
def garde(L,CH,mini=2):
    """runs of at least two modules; None if too much is missing"""
    n=sum(len(c) for c in CH);bon=0;R=[]
    for c in CH:
        run=[]
        for q in c+[(False,)]:
            if q[0]: run.append(q)
            else:
                if len(run)>=mini: R.append(run);bon+=len(run)
                run=[]
    return R if bon>=max(3,.62*n) else None
def pose_muret(L,R,m,s):
    ident=len(L.murets);PI=[];k='dt_mur_'+m+('_'+s if s.strip() and 'dt_mur_%s_%s'%(m,s) in KD else '')
    for run in R:
        for i,(_,c,a,z0,z1) in enumerate(run):
            u=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]);ajoute(L,k,*c,a,z=(z0+z1)/2-.02);L.pose[-1]['ch']=ident;gz=L.dur if L.pave else None
            for b in(0,180):
                f=vers(0,0,a+b)[1];q=c+f*.35
                if (gz is None or not gz.contains(sh.Point(q))) and not L.dalle.contains(sh.Point(q)) and not L.rue.contains(sh.Point(q)): INST['dt_herbe'].append([round(float(c[0]),3),round(float(c[1]),3),round(min(haut(E,L,*q),(z0+z1)/2+.05),3),round((a+b)%360,2),1,0])
        for i in range(len(run)+1):
            if i in(0,len(run)) or (len(run)>=6 and i%3==0 and len(run)-i>=2): j=min(i,len(run)-1);_,c,a,*_z=run[j];u=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]);q=c+u*(-1 if i==j else 1)*(1. if i in(0,len(run)) else 1.);PI.append((q,a))
    F=[]
    for q,a in PI:
        if all(math.dist(q,w[0])>.75 for w in F): F.append((q,a))
    for q,a in F: ajoute(L,'dt_pil_'+m,*q,a,p=sh.Point(q).buffer(.3).envelope);L.pose[-1]['ch']=ident
    L.murets.append(U_([sh.Point(q[1]).buffer(1.) for r in R for q in r]))
def murets(L,nb,m,sortes):
    CD=[];P,vd=vides(L,2.);tv=sh.STRtree(sh.points(P)) if len(P) else None
    for ib,b in enumerate(L.bl):
        if not b['rect']: continue
        K=np.array(b['p'].exterior.coords)[:4];ce=K.mean(0)
        if b['p'].area<24: continue
        for i in range(4):
            A,B_=K[i],K[(i+1)%4];l=math.dist(A,B_);u=(B_-A)/l;f=(A+B_)/2-ce;N=np.array([-u[1],u[0]]);N=N if N@f>0 else -N
            # A : the facade goes on past its corner, then a return: a side yard
            for P0,w,au in((B_,u,A),(A,-u,B_)):
                for n1 in(3,4,5):
                    for n2 in(0,3,4):
                        for sens in((-1,) if n2 else (0,)):
                            ch=[(P0-N*.17,w,n1,.25)]
                            if n2: fin=P0-N*.17+w*(.25+2*n1);ch.append((fin,-N,n2,.0))
                            CD.append(('A',ib,ch))
            # B : a front garden, parallel to the facade, one return that comes back to the corner
            if l>7 and (L.pave or any(sh.LineString([A,B_]).distance(q)<1.6 for q in L.tp)):
                for d in(4.2,5.6):
                    nn=int((l-.5)//2);k=int((d-.25)//2);
                    if nn<4: continue
                    dd=.25+2*k
                    for P0,w in((A,u),(B_,-u)): CD.append(('B',ib,[(P0+w*.17,N,k,.25),(P0+w*.17+N*dd,w,min(nn,9),.0)]))
    # C : the straight edge of a pavement or a yard, on the grass side
    if L.pave and L.dur.area>50:
        for g in sh.get_parts(L.sol.simplify(.18).boundary):
            q=np.array(g.coords)
            for a,b in zip(q[:-1],q[1:]):
                l=math.dist(a,b)
                if l<8.5: continue
                u=(b-a)/l;N=np.array([-u[1],u[0]]);mi=(a+b)/2;N=N if not L.sol.contains(sh.Point(mi+N*.5)) else -N
                if L.rue.distance(sh.Point(mi))<1.6 or L.sol.contains(sh.Point(mi+N*.5)): continue
                CD.append(('C',-1,[(a+u*.6+N*.34,u,min(8,int((l-1.2)//2)),.0)]))
    S_=[]
    for typ,ib,ch in CD:
        c=[chaine(L,p,w,n,len(L.murets),db) for p,w,n,db in ch];R=garde(L,c)
        if not R or (len(ch)>1 and (not c[0][0][0] or not c[1][-1][0])): continue
        M_=np.array([q[1] for r in R for q in r]);e=0
        if tv is not None: i,ds=tv.query_nearest(sh.points(M_),return_distance=True,all_matches=False);e=float(np.mean(np.minimum(vd[i[1]],8)*(ds<4)))
        S_.append((e+.35*len(M_)+(2.2 if len(ch)>1 else 0)+(.6 if typ=='B' else 0)+(hz('%s%d'%(L.nom,len(S_)))%100)/160,typ,ib,ch))
    S_.sort(key=lambda q:-q[0]);n=0;pris=collections.Counter();vus=collections.Counter()
    for sc,typ,ib,ch in S_:
        if n>=nb: break
        if ib>=0 and pris[ib]>=1 or vus[typ]>=(nb+1)//2+1: continue
        c=[chaine(L,p,w,nn,len(L.murets),db) for p,w,nn,db in ch];R=garde(L,c)
        if not R: continue
        U=U_([sh.Point(q[1]).buffer(1.) for r in R for q in r])
        if any(U.distance(w)<7.5 for w in L.murets): continue
        ks=coupe(L,U_([rect(*q[1],q[2],2.02,.5) for r in R for q in r]))
        if ks is None: L.refus['muret chemin']+=1;continue
        OTE.update(ks);s=sortes[n%len(sortes)];pose_muret(L,R,m,s);n+=1;pris[ib]+=1;vus[typ]+=1
    return n,dict(vus)
# ---- coins de vie
def places_mur(L):
    """feet of walls (buildings, our low walls) in the open: x, y, turn, how empty around, 1 if low wall"""
    P=[];z=L.zone.difference(L.toits.buffer(-.1));a,b,c,d=z.bounds;X,Y=np.meshgrid(np.arange(a,c,.9),np.arange(b,d,.9));X,Y=X.ravel(),Y.ravel();k=sh.contains_xy(z,X,Y);pt=sh.points(np.stack([X[k],Y[k]],1));MR=[q['p'] for q in L.pose if q['n'].startswith('dt_mur')];O=[]
    for t,bas in((sh.STRtree(L.murs or [sh.Point(9e5,9e5)]),0),(sh.STRtree(MR or [sh.Point(9e5,9e5)]),1)):
        i,ds=t.query_nearest(pt,return_distance=True,all_matches=False,max_distance=2.4)
        for j,g,h in zip(i[0],i[1],ds):
            if h<.7: continue
            q=pt[j];s=sh.get_coordinates(sh.shortest_line(t.geometries[g],q));f=(s[1]-s[0])/(np.hypot(*(s[1]-s[0]))+1e-9);O.append((*s[0],face(f),bas))
    return O
def appui(L,x,y,a,W,bas):
    """the wall is there, straight, over the whole width"""
    X,f=vers(x,y,a);t=L.tm if not bas else sh.STRtree([q['p'] for q in L.pose if q['n'].startswith('dt_mur')])
    return all(dmin(t,sh.Point(np.array([x,y])+X*s+f*.10))<.17 for s in np.linspace(-W/2-(0 if bas else .45),W/2+(0 if bas else .45),max(9,int(W/.25))))      # every 25 cm, and a little further: no opening beside it
def coins(L,nb,noms,dm,propre=True):
    n=0;vu=L.vu;O=places_mur(L);random=np.random.default_rng(hz(L.nom)%9999)
    if not O: return 0,{}
    A=np.array([q[:2] for q in O]);AN=L.AN
    t=sh.STRtree(list(L.to.geometries)+[q['p'] for q in L.pose if not q['n'].startswith(('dt_mur','dt_pil'))]);i,ds=t.query_nearest(sh.points(A),return_distance=True,all_matches=False);vd=np.zeros(len(A));vd[i[0]]=np.minimum(ds,14);c=np.array(L.c);ord_=np.argsort(-(vd-.03*np.hypot(*(A-c).T)+random.random(len(A))*.6-.8*np.array([q[3] for q in O])),kind='stable')
    for j in ord_:
        if n>=nb: break
        x,y,a,bas=O[j]
        if vd[j]<2.2 or any(math.dist((x,y),q)<dm for q in AN): continue
        if bas:      # behind a low wall: only on the side of the houses
            f=vers(x,y,a)[1];bp=min((b['p'] for b in L.bl),key=lambda g:g.distance(sh.Point(x,y)),default=None)
            if bp is None or bp.distance(sh.Point(x+f[0]*2,y+f[1]*2))>bp.distance(sh.Point(x,y))-.6 or bp.distance(sh.Point(x,y))>14: continue
        for k in sorted(noms,key=lambda k:(vu[k],noms.index(k))):
            W,D_,items=V[k]
            if vu[k]>=(2 if nb>5 else 1) or jumeaux(L,items,x,y) or not appui(L,x,y,a,W,bas): continue
            f=vers(x,y,a)[1];p=rect(x+f[0]*(D_/2+.05),y+f[1]*(D_/2+.05),a,W,D_);dev=rect(x+f[0]*(D_+1.3),y+f[1]*(D_+1.3),a,W-.6,2.4)
            if not ok(L,p,mur=.03 if not bas else .5,seul=.8 if not bas else -1) or dmin(L.tm,dev)<.05 or dmin(L.to,dev)<.02: continue
            if propre and L.propre.intersection(p).area<.75*p.area: continue
            if bas and any(p.distance(q['p'])<.6 for q in L.pose if not q['n'].startswith(('dt_mur','dt_pil'))): continue
            OTE.update(L.k);coin(L,k,x,y,a);AN.append((x,y));vu[k]+=1;n+=1;break
    return n,dict(vu)
def ilots(L,nb,k,m,seuil=6.4):
    if not k: return 0
    n=0;W,D_,items=ILOT[k];m=m if 'dt_mur_%s_h'%m in KD else 'b' if m=='p' else 'w'
    for _ in range(nb):
        P,vd=vides(L,1.5);fait=False
        for j in np.argsort(-vd,kind='stable')[:260]:
            if vd[j]<seuil: break
            x,y=P[j]
            if (not L.dur.contains(sh.Point(x,y)) if L.pave else L.toits.distance(sh.Point(x,y))>8.) or jumeaux(L,items,x,y): continue
            a=min(L.bl,key=lambda b:b['p'].distance(sh.Point(x,y)))['a'] if L.bl else 0
            for g in(a,a+90):
                p=rect(x,y,g,W,D_)
                if ok(L,p,mur=2.6,obs=2.2,bots=.45,porte=3.,seul=2.6,pente=.05): OTE.update(L.k);coin(L,k,x,y,g,ILOT,m);n+=1;fait=True;break
            if fait: break
        if not fait: break
    return n
# ---- sol
def sol_a_plat(L,nb):
    n=0
    if L.nom=='DERNIER-RANG':
        P,vd=vides(L,1.5)
        for j in np.argsort(-vd)[:400]:
            x,y=P[j];a=min(L.bl,key=lambda b:b['p'].distance(sh.Point(x,y)))['a'];p=rect(x,y,a,4.4,1.3)
            if ok(L,p,mur=1.5,obs=.6,bots=-1,porte=1.5,pente=.03): ajoute(L,'dt_marelle',x,y,a,z=max(haut(E,L,*q) for q in [(x,y)]+list(p.exterior.coords)[:4]));n+=1;break
    AR=[(g.centroid.x,g.centroid.y) for g,q in L.obs if re.match('arbre|bouleau|chene',q)];d=0;F=[]
    for x,y in sorted(AR,key=lambda q:hz('%.1f'%q[0])):
        p=sh.Point(x,y)
        if d>=nb or not L.zone.contains(p) or any(math.dist((x,y),q)<10 for q in F): continue
        for g in(40,130,220,310):
            u,v=x+1.0*math.cos(math.radians(g)),y+1.0*math.sin(math.radians(g));Zs=[haut(E,L,u+a,v+b) for a in(-.8,0,.8) for b in(-.8,0,.8)]
            if max(Zs)-min(Zs)<.07 and L.zone.contains(sh.Point(u,v).buffer(1.)) and dmin(L.tm,sh.Point(u,v))>1.1: ajoute(L,'dt_feuilles',u,v,g,z=max(Zs)-.005,couche=False);F.append((x,y));d+=1;break
    return n,d
# ---- facades : profondeur du mur nu, vue de face, au pas de 8 cm
@njit(cache=False)
def carte_(T,DM,u0,z0,pas):
    H,W=DM.shape
    for t in range(len(T)):
        a,b,c=T[t,0],T[t,1],T[t,2];d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(d)<1e-7: continue
        i0=max(0,int((min(a[0],b[0],c[0])-u0)/pas));i1=min(W-1,int((max(a[0],b[0],c[0])-u0)/pas)+1);j0=max(0,int((min(a[1],b[1],c[1])-z0)/pas));j1=min(H-1,int((max(a[1],b[1],c[1])-z0)/pas)+1)
        for j in range(j0,j1+1):
            z=z0+(j+.5)*pas
            for i in range(i0,i1+1):
                u=u0+(i+.5)*pas;p=((b[0]-u)*(c[1]-z)-(b[1]-z)*(c[0]-u))/d;q=((c[0]-u)*(a[1]-z)-(c[1]-z)*(a[0]-u))/d;r=1-p-q
                if p>=-1e-4 and q>=-1e-4 and r>=-1e-4:
                    v=p*a[2]+q*b[2]+r*c[2]
                    if v<DM[j,i]: DM[j,i]=v
_M={}
def maille(n):
    if n not in _M:
        A=E.asset(n);O=[]
        if A:
            B=open(A[0][:-5]+'.bin','rb').read()
            for f in json.load(open(A[0]))['assets'][n]['parts'].get('near',[]):
                p=np.frombuffer(B,'<u2',f['n']*4,f['p']).reshape(-1,4)[:,:3]/65535*np.array(f['sz'])+np.array(f['mn']);x=np.frombuffer(B,'<u4' if f['w'] else '<u2',f['i'],f['x']).reshape(-1,3).astype(int);O.append(p[x])
        _M[n]=np.concatenate(O) if O else np.zeros((0,3,3))
    return _M[n]
PAS=.08
def facades(L,nb,m):
    CD=[];F=collections.Counter();pierre=m=='p' or L.nom in('SANG-FROID','CENT-MARCHES','DERNIER-RANG','CLAIR-ALLÉE')
    for b in L.bt:
        if b['p'].area<14 or not L.ct.intersects(b['p']): continue
        T=maille(b['n']);t=b['t']
        if not len(T): continue
        T=T[(T[...,2].min(1)<4.4)&(T[...,2].max(1)>-1.2)]
        for s in range(4):
            g=math.radians(90*s);X=np.array([math.cos(g),math.sin(g)]);f=np.array([X[1],-X[0]]);R=np.stack([T[...,:2]@X,T[...,2],-(T[...,:2]@f)],-1);u0,u1=R[...,0].min(),R[...,0].max()
            if u1-u0<3 or not len(R): continue
            DM=np.full((int(5.6/PAS),int((u1-u0)/PAS)+1),1e9);carte_(R,DM,u0,-1.2,PAS);wa=b['a']+90*s;Xw,fw=vers(0,0,wa);o=np.array([b['x'],b['y']]);seen={}
            def monde(u,v): return o+Xw*u-fw*v     # v: depth
            def nu(u,w,za,zb):
                i0,i1=int((u-w/2-u0)/PAS),int((u+w/2-u0)/PAS)+1;j0,j1=int((za+1.2)/PAS),int((zb+1.2)/PAS)+1
                if i0<1 or i1>=DM.shape[1]-1 or j0<0 or j1>DM.shape[0]: return None
                q=DM[j0:j1,i0:i1];a,c=q.min(),q.max();return a if c-a<.035 else None
            ux=np.arange(u0+.5,u1-.4,.16);W_=[]
            for u in ux:
                v=nu(u,.3,1.2,1.5)
                if v is None: continue
                q=monde(u,v);e=q+fw*.45;pe=sh.Point(e)
                if not L.zone.contains(pe) or dmin(L.tm,sh.Point(q+fw*.35))<.12 or dmin(L.to,pe)<.7 or any(pe.distance(r)<.9 for r in L.tp) or any(pe.distance(r['p'])<.35 for r in L.pose): continue
                W_.append((u,v,haut(E,L,*e)-b['z']))
            for u,v,zg in W_:
                h=hz('%s%.2f%d'%(b['n'],u,s))%100/100
                for n,w,za,zb,dz in(('dt_descente',.42,.05,3.22,0.),('dt_boitier',1.0,.75,2.8,0.),('dt_clim',.95,2.25,3.0,2.3),('dt_lierre',2.5,.25,2.8,0.)):
                    if n=='dt_lierre' and (not pierre or L.pave and L.dur.contains(sh.Point(monde(u,v)+fw*.4))): continue
                    if zg+zb>4.3 or zg<-1.1 or nu(u,w,zg+za,zg+zb) is None: continue
                    bord=1 if n!='dt_descente' else .6+.8*(nu(u-.55,.4,zg+.4,zg+3) is None or nu(u+.55,.4,zg+.4,zg+3) is None);CD.append((bord+h*.5,n,*monde(u,v),wa,b['z']+zg+dz,(b['n'],b['x'])))
                # a window: a hole at breast height, bare wall right under it
            for u in np.arange(u0+.7,u1-.6,.16):
                for zs in np.arange(.7,1.5,PAS):
                    v=nu(u,1.0,zs-.34,zs-.08)
                    if v is None: continue
                    i=int((u-u0)/PAS);j=int((zs+1.2)/PAS);tr=DM[j+2:j+9,i-4:i+5];co=[DM[j+3:j+8,max(0,i-14):max(1,i-9)],DM[j+3:j+8,i+9:i+14]]
                    if tr.size and tr.min()>v+.05 and DM[j:j+3,i-5:i+6].min()>v-.16:
                        q=monde(u,v);e=q+fw*.4
                        if L.zone.contains(sh.Point(e)) and dmin(L.to,sh.Point(e))>.45 and dmin(L.tm,sh.Point(q+fw*.36))>.1 and all(sh.Point(e).distance(r)>1. for r in L.tp): CD.append((1.1+hz('%s%.1f'%(b['n'],u))%100/200,'dt_bac',*q,wa,b['z']+zs-.24,(b['n'],b['x'])))
                        break
    P=[];nn=collections.Counter()
    if L.nom in('BÉTON-FRAIS','PORT-ROUILLE','BRAISE-NOIRE','HAUTE-TENSION','TÔLE-FROIDE','LE TRANSFO',"L'ANTENNE",'LA CASSE','LA CITERNE','LE TERRAIN VAGUE','PIERRE-FENDUE','VENT-DEBOUT','LES TUYAUX','FORT-SILENCE'): CD=[c for c in CD if c[1]!='dt_bac']
    if L.nom in('FORT-SILENCE','MORTE-LUNE','LE VIEUX MOULIN','LA BERGERIE','LE KIOSQUE'): CD=[c for c in CD if c[1]!='dt_clim']
    TY=sorted({c[1] for c in CD});G_={t:sorted([c for c in CD if c[1]==t],key=lambda c:-c[0]) for t in TY};k=0
    while sum(nn.values())<nb and TY:
        t=TY[k%len(TY)];q=next((c for c in G_[t] if all(math.dist(c[2:4],p[2:4])>(10. if p[1]==t else 2.2) for p in P) and F[c[6]]<5),None)
        if q is None or nn[t]>=max(2,nb//3): TY.remove(t);continue
        P.append(q);nn[t]+=1;F[q[6]]+=1;INST[t].append([round(float(q[2]),3),round(float(q[3]),3),round(float(q[5]),3),round(q[4]%360,2),1,0]);CT[L.nom][t]+=1;k+=1
        if t in('dt_descente','dt_lierre'): L.pose.append(dict(n=t,x=q[2],y=q[3],p=sh.Point(q[2:4]).buffer(.35)))
        if t=='dt_clim': f=vers(0,0,q[4])[1];INST[t][-1][0]=round(float(q[2]+f[0]*.27),3);INST[t][-1][1]=round(float(q[3]+f[1]*.27),3)
    return dict(nn)
# ---- dedans
def dedans(L):
    tot=0
    for bn,niv,obj,mil in DEDANS:
        b=next((b for b in L.bt if b['n']==bn),None)
        if not b: continue
        A=E.asset(bn);aa=json.load(open(A[0]))['assets'][bn]
        if '_dd' not in b: b['_dd']=aa['dedans'];j=aa['col'];b['_T']=np.fromfile(A[0][:-5]+'.bin','<f4',j['n']*9,offset=j['p']).reshape(-1,3,3).astype(float)
        T=b['_T'];T2=T[...,:2];posed=[];r=math.radians(b['a']);ca,sa=math.cos(r),math.sin(r);W=lambda x,y:(b['x']+x*ca-y*sa,b['y']+x*sa+y*ca);LO=lambda x,y:((x-b['x'])*ca+(y-b['y'])*sa,-(x-b['x'])*sa+(y-b['y'])*ca)
        nrm=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);nl=np.linalg.norm(nrm,axis=1)+1e-9;pl=abs(nrm[:,2])/nl>.9;SO=[(T[i,:,2].mean(),sh.Polygon(T2[i])) for i in np.where(pl)[0] if nl[i]>.02]
        for x0,y0,x1,y1,z0,z1 in b['_dd'][:2]:
            zs=sorted({round(z,2) for z,p in SO if z0-.3<z<z1 and p.area>.6 and x0-.5<p.centroid.x<x1+.5 and y0-.5<p.centroid.y<y1+.5});nivs=[]
            for z in zs:
                ar=U_([p for w,p in SO if abs(w-z)<.03]).intersection(sh.box(x0,y0,x1,y1)).area
                if ar>.3*(x1-x0)*(y1-y0) and (not nivs or z-nivs[-1]>1.9): nivs.append(z)
            if niv>=len(nivs): print('   pas de niveau',niv,'dans',bn,nivs);continue
            z=nivs[niv];pla=U_([p for w,p in SO if abs(w-z)<.03]).buffer(.02);w=(T[...,2].max(1)>z+.12)&(T[...,2].min(1)<z+1.7)&(np.ptp(T[...,2],axis=1)>.05);DU=[g for g in sh.convex_hull(sh.multipoints(T2[w])) if not g.is_empty];tm=sh.STRtree(DU or [sh.Point(9e5,9e5)])
            autres=[sh.Polygon([LO(*q) for q in g.exterior.coords]) for g,_ in L.obs if g.geom_type=='Polygon' and g.distance(b['p'])<1];tr=[sh.LineString([LO(*q) for q in g.coords]) for g in L.tb.geometries if g.geom_type=='LineString' and g.distance(b['p'])<.5];tb=sh.STRtree(tr or [sh.Point(9e5,9e5)]);to=sh.STRtree(autres or [sh.Point(9e5,9e5)]);po=[LO(*q) for q in L.portes];coff=[LO(*q) for q in L.co]
            def bon(p,mur=.01,pos=.25): return sh.box(x0,y0,x1,y1).buffer(.35).contains(p) and pla.contains(p) and dmin(tm,p)>mur and dmin(to,p)>.15 and dmin(tb,p)>.18 and all(p.distance(sh.Point(q))>1.0 for q in po) and all(p.distance(sh.Point(q))>.8 for q in coff) and all(p.distance(q)>pos for q in posed)
            MV=maille(bn)
            def vu_(x,y):      # the floor one sees may lie a little above the one that carries
                a_,b_,c_=MV[:,0],MV[:,1],MV[:,2];d_=(b_[:,1]-c_[:,1])*(a_[:,0]-c_[:,0])+(c_[:,0]-b_[:,0])*(a_[:,1]-c_[:,1]);k_=abs(d_)>1e-6;A_,B2,C2,d_=a_[k_],b_[k_],c_[k_],d_[k_];p_=((B2[:,1]-C2[:,1])*(x-C2[:,0])+(C2[:,0]-B2[:,0])*(y-C2[:,1]))/d_;q_=((C2[:,1]-A_[:,1])*(x-C2[:,0])+(A_[:,0]-C2[:,0])*(y-C2[:,1]))/d_;w_=(p_>-1e-3)&(q_>-1e-3)&(p_+q_<1.001);h_=(p_*A_[:,2]+q_*B2[:,2]+(1-p_-q_)*C2[:,2])[w_];h_=h_[(h_>z-.08)&(h_<z+.14)];return float(h_.max()) if len(h_) else z
            def met_(n,x,y,a,dz=0.):
                X_,Y_=W(x,y);zv=vu_(x,y);zv!=z and n.startswith('dt_tapis') and print('   sol vu',bn,round(zv-z,3),'m plus haut');dz+=zv-z;INST[n].append([round(X_,3),round(Y_,3),round(b['z']+z+dz,3),round((a+b['a'])%360,2),1,0]);CT[L.nom][n]+=1
            gx,gy=np.meshgrid(np.arange(x0-.2,x1+.2,.2),np.arange(y0-.2,y1+.2,.2));GP=np.stack([gx.ravel(),gy.ravel()],1)
            if mil:
                t=taille(mil);w_,d_=t[3]-t[0],t[4]-t[1]
                for q in GP[np.argsort(np.hypot(*(GP-[(x0+x1)/2,(y0+y1)/2]).T))]:
                    p=next((rect(*q,g,w_,d_) for g in(0,90) if pla.contains(rect(*q,g,w_,d_)) and dmin(tm,rect(*q,g,w_,d_))>.05),None)
                    if p is not None: g=0 if abs(np.ptp(np.array(p.exterior.coords)[:,0])-w_)<.01 else 90;met_(mil,*q,g,.012);tot+=1;break
            pt=sh.points(GP);i,ds=tm.query_nearest(pt,return_distance=True,all_matches=False);CDD=[(GP[j],sh.get_coordinates(sh.shortest_line(tm.geometries[g],pt[j]))) for j,g,h in zip(i[0],i[1],ds) if .25<h<.9]
            for n in obj.split():
                if n not in KD and n not in PQ: print('   inconnu',n);continue
                t=taille(n);w_,d_=t[3]-t[0],t[4]-t[1];best=None
                for q,s_ in CDD:
                    f=(s_[1]-s_[0])/(np.hypot(*(s_[1]-s_[0]))+1e-9)
                    if max(abs(f))<.995: continue
                    X=np.array([-f[1],f[0]]);a=face(f);c=s_[0]+f*(d_/2+.03)-0*X;p=rect(*c,a,w_,d_)
                    if not all(dmin(tm,sh.Point(s_[0]+X*e*w_*.45+f*.05))<.09 for e in(-1,1)): continue
                    if n=='dt_cadre':
                        if any(sh.Point(c).distance(q_)<.5 for q_ in posed) or not all(dmin(sh.STRtree([g for g in sh.convex_hull(sh.multipoints(T2[(T[...,2].max(1)>z+1.9)&(T[...,2].min(1)<z+1.35)])) if not g.is_empty] or [sh.Point(9e5,9e5)]),sh.Point(s_[0]+X*e*.3+f*.05))<.09 for e in(-1,1)): continue
                    elif not bon(p): continue
                    sc=min([5.]+[p.distance(q_) for q_ in posed])+hz('%s%.1f%.1f'%(n,*c))%100/200
                    if best is None or sc>best[0]: best=(sc,c,a,p)
                    if n=='dt_cadre': break
                if best: x,y=best[1]-np.array([math.cos(math.radians(best[2])),math.sin(math.radians(best[2]))])*(t[0]+t[3])/2;met_(n,x,y,best[2],1.35 if n=='dt_cadre' else 0.);posed.append(best[3]);tot+=1
            if bn!='entrepot_pp_motel': break
    return tot
# ---- tout poser
RAP=[];PLANS={};t0=time.time();MES=[]
for nom,(m,sortes,noms,il) in LIEUX.items():
    if SEUL and nom not in SEUL: continue
    if nom not in E.noms or not any(b.get('lieu')==nom for b in C['bat']): print(nom,': pas pose, rien fait');continue
    gd=nom in GRANDS;ct=CO_.get(nom);r=min(150,max(math.dist(E.noms[nom],q) for q in ct.exterior.coords)+6) if ct else 60
    try:
        L=prepare(nom,r);P,v0=vides(L);nm=murets(L,5 if gd else 2,m,sortes);ni=ilots(L,3 if gd else 1,il,m);no_=noms.split();dm_=13. if gd else 9.;nc=coins(L,11 if gd else 4,no_,dm_);nc=(nc[0]+(coins(L,min(3 if gd else 2,(11 if gd else 4)-nc[0]),no_,dm_,False)[0] if L.pave and nc[0]<(11 if gd else 4) else 0),0);ni+=ilots(L,1 if gd else 1,'bancs' if il=='haie' else il,m,6.8) if il else 0;ns=sol_a_plat(L,5 if gd else 3);nf=facades(L,14 if gd else 6,m);nd=dedans(L);P1,v1=vides(L)
    except Exception as e: import traceback;traceback.print_exc(limit=4);print(nom,'SAUTE',str(e)[:140]);continue
    nb_=sum(v for k,v in CT[nom].items() if not k.startswith(('dt_mur','dt_pil','dt_herbe')))+nm[0];q=lambda v:'%.0f %%, %.1f m'%(100*np.mean(v>7) if len(v) else 0,v.max() if len(v) else 0);H_=[q_ for q_ in L.pose if q_['n'] not in('dt_marelle','dt_lierre','dt_descente')]
    l='%s : %d objets ; murets %d %s, ilots %d, coins %d, sol %s, facades %s, dedans %d ; vide a plus de 7 m avant %s, apres %s ; refus %s ; bots %.2f m, portes %.1f m ; %.0f s'%(nom,nb_,nm[0],nm[1],ni,nc[0],ns,nf,nd,q(v0),q(v1),dict(L.refus.most_common(5)),min([dmin(L.tpo,q_['p']) for q_ in H_] or [9]),min([q_['p'].distance(a) for q_ in H_ for a in L.tp] or [9]),time.time()-t0);print(l,flush=True);RAP.append(l);PLANS[nom]=L;MES.append((nom,P,v0,P1,v1))
# ---- ecrire
fr=D+'donnees/refus.json'      # objects that flotte.py found in the air: left out
for n_,x_,y_ in(json.load(open(fr)) if os.path.exists(fr) else []): INST[n_]=[q for q in INST.get(n_,[]) if math.hypot(q[0]-x_,q[1]-y_)>.06]
for n_ in [n for n in INST if not INST[n]]: del INST[n_]
JD={n:o for n,o in INST.items() if n in KD};AU={n:o for n,o in INST.items() if n not in KD};manque=[n for n in AU if n not in PQ];assert not manque,manque
for n in sorted(JD): C['inst'][n]=JD[n]
for n in sorted(AU): C['inst'][n]=C['inst'].get(n,[])+AU[n]
C['details31']={n:AU[n] for n in sorted(AU)};C['details31_liens']=[[i,a,b,[round(v,2) for v in BPT[a][:3]],[round(v,2) for v in BPT[b][:3]]] for i,(a,b) in enumerate(AVANT) if (a,b) in OTE];G['bots']['liens']=[[a,b] for a,b in AVANT if (a,b) not in OTE]
def groupes(LL_):
    P_=list(range(len(BPT)))
    def f(i):
        while P_[i]!=i: P_[i]=P_[P_[i]];i=P_[i]
        return i
    for a,b in LL_: P_[f(a)]=f(b)
    return len({f(i) for i in range(len(BPT))})
print('BOTS : groupes avant %d, apres %d ; liens %d, otes %d'%(groupes(AVANT),groupes(G['bots']['liens']),len(AVANT),len(OTE)));json.dump(G,open(PR+'m2_jeu.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));json.dump(C,open(PR+'m2_carte.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));PQ={k:v for k,v in PQ.items() if not k.startswith('dt_')};PQ.update({n:['dt_kit'] for n in KD});json.dump(PQ,open(PR+'m2_paquets.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));ME=sorted(f for f in os.listdir(D+'pret') if f.startswith('dt_'));[shutil.copyfile(D+'pret/'+f,PR+f) for f in ME]
fj=DA+'fichiers.json' if DA else ''
if fj and os.path.exists(fj): Lf=[q for q in json.load(open(fj)) if not q[0].startswith('dt_')]+[[f,os.path.abspath(PR+f),os.path.getsize(PR+f)] for f in ME if f.endswith('.webp')];json.dump(Lf,open(fj,'w'),ensure_ascii=False,separators=(',',':'))
print('DETAILS :',sum(map(len,INST.values())),'poses,',len(INST),'sortes, dont',len(AU),'deja dans la map');open(D+'compte.txt','w').write('\n'.join(RAP)+'\n' if not SEUL else open(D+'compte.txt').read() if os.path.exists(D+'compte.txt') else '')
if os.environ.get('PLAN'):
    from PIL import Image,ImageDraw;s=430;NO=list(PLANS);im=Image.new('RGB',(s*4,s*-(-len(NO)//4)),(236,236,230))
    for i,n in enumerate(NO):
        L=PLANS[n];a,b,c,d=L.ct.bounds;e=(s-16)/max(c-a,d-b);t=Image.new('RGB',(s-4,s-4),(214,222,200));dr=ImageDraw.Draw(t);w=lambda g:[((x-a)*e+6,(d-y)*e+6) for x,y in g.exterior.coords];pg=lambda G_,col:[dr.polygon(w(g),fill=col) for g in sh.get_parts(G_) if g.geom_type=='Polygon' and len(g.exterior.coords)>2]
        pg(L.sol if L.pave else L.ct,(226,220,206));pg(L.rue,(120,120,124));[dr.polygon(w(g),fill=(170,170,170)) for g in L.durs if g.geom_type=='Polygon'];[pg(g,(176,160,140)) for g,_ in L.obs if g.geom_type=='Polygon'];pg(L.toits,(200,186,178));[dr.polygon(w(g),fill=(60,60,64)) for g in L.murs if g.geom_type=='Polygon'];[dr.line([((x-a)*e+6,(d-y)*e+6) for x,y in g.coords],fill=(120,170,220)) for g in L.tb.geometries if g.geom_type=='LineString']
        for q in L.pose: pg(q['p'].buffer(.12),(214,30,30) if q['n'].startswith(('dt_mur','dt_pil')) else (20,120,40));
        [dr.ellipse([(o[0]-a)*e+3,(d-o[1])*e+3,(o[0]-a)*e+9,(d-o[1])*e+9],fill=(150,40,190)) for k in('dt_descente','dt_boitier','dt_clim','dt_bac','dt_lierre') for o in INST[k] if a<o[0]<c and b<o[1]<d];dr.text((8,4),n,fill=(0,0,0));im.paste(t,(i%4*s,i//4*s))
    im.save(os.environ['PLAN'],quality=85)
