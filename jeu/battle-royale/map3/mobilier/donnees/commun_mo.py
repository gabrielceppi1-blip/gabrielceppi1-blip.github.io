"""commun_mo.py : lit la map posee (<pret>) : sols, bordures, murs, portes, objets, bots. Rien n'est suppose d'un lieu : tout vient de ce qui est pose a ce moment-la."""
import sys;sys.path.append('/tmp/claude-0/s/676820219990/scratchpad/equipes/rue/pylib')
import json,gzip,glob,math,os,re,numpy as np,shapely as sh
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';N,R_=2561,1280;U_=sh.union_all
MOB=re.compile(r'lanterne|lampadaire|_lampe$|banc$|_bloc$|poubelle|kiosque|abribus|vt_bac$|cm_bac$|reverbere|terrasse|velos|^mo_(?!egout|grille|fils|affiche)')
LAMPE=re.compile(r'lanterne|lampadaire|_lampe$|reverbere|mo_globes|mo_horloge|mo_poteau');PLAT=re.compile(r'^(vt_fils|vt_guirlande|mo_|vt_plaque|vt_grille|sf_places|pr_cable)')
def rect(x,y,a,w,d,cx=0.,cy=0.): g=math.radians(a);c,s=math.cos(g),math.sin(g);return sh.Polygon([(x+u*c-v*s,y+u*s+v*c) for u,v in((cx-w/2,cy-d/2),(cx+w/2,cy-d/2),(cx+w/2,cy+d/2),(cx-w/2,cy+d/2))])
def face(f): return math.degrees(math.atan2(f[1],f[0]))+90.      # turn that brings the front (-y) of an object to look along f
class Etat:
    def __init__(s,PR):
        s.PR=PR.rstrip('/')+'/';js=lambda n:json.load(open(s.PR+n));s.C,s.G,s.V=js('m2_carte.json'),js('m2_jeu.json'),js('m2_voies.json');[s.C['inst'].pop(n) for n in list(s.C['inst']) if n.startswith('mo_')];s.B=gzip.open(s.PR+'m2_voies.bin.gz').read()
        b=np.frombuffer(gzip.open(s.PR+'m2_sol.bin.gz').read(),'u1');n=N*N;h=(b[:n].astype('i8')|b[n:2*n].astype('i8')<<8).reshape(N,N);s.H=(np.cumsum(h,1)&65535)/65535*(s.C['haut']-s.C['bas'])+s.C['bas'];s.noms={q[0]:(q[1],q[2]) for q in s.G['noms']};s._k={};s._f=None;s._ass={}
    def terrain(s,x,y):
        i,j=R_-y,x+R_;a,b=int(math.floor(i)),int(math.floor(j));f,g=i-a,j-b;H=s.H;return float(H[a,b]*(1-f)*(1-g)+H[a+1,b]*f*(1-g)+H[a,b+1]*(1-f)*g+H[a+1,b+1]*f*g)
    def lit(s,f):
        nv,ni=f['nv'],f['ni'];p=np.frombuffer(s.B,'<u2',nv*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);x=np.frombuffer(s.B,'<u4' if nv>65535 else '<u2',ni,f['x']).reshape(-1,3).astype(int);return p,x
    def tri(s,ok,c=None,r=0.):
        O=[]
        for f in s.V:
            if not ok(f): continue
            a,z=f['mn'],f['sz']
            if c and (a[0]>c[0]+r or a[0]+z[0]<c[0]-r or a[2]>-c[1]+r or a[2]+z[2]<-c[1]-r): continue
            p,x=s.lit(f);T=p[x];O.append(np.stack([T[...,0],-T[...,2],T[...,1]],-1))
        T=np.concatenate(O) if O else np.zeros((0,3,3))
        if c is not None and len(T): m=T.mean(1);T=T[np.hypot(m[:,0]-c[0],m[:,1]-c[1])<r]
        return T
    def asset(s,n):
        """size, solid shape and doors of an object: from the posed files, else from the newest file of a team"""
        if n in s._ass: return s._ass[n]
        if s._f is None:
            s._f={}
            for f in sorted([f for f in glob.glob(Q+'*/pret/*.json')+glob.glob(s.PR+'*.json') if not os.path.basename(f).startswith(('entrepot_','m2_')) and '/final' not in f and '/mobilier/essai' not in f],key=lambda f:(f.startswith(s.PR),os.path.getmtime(f))):
                try: A=json.load(open(f));A=(A.get('assets') if isinstance(A,dict) else None) or {};A=A if isinstance(A,dict) else {}
                except Exception: continue
                for k,a in A.items(): s._f[k]=(f,dict(taille=a.get('taille'),col=a.get('col'),battants=a.get('battants')))
        r=s._f.get(n)
        if n.startswith('entrepot_'):
            L=[s.PR+n+'.json'] if os.path.exists(s.PR+n+'.json') else sorted((f for f in glob.glob(Q+'*/pret/'+n+'.json') if '/final' not in f),key=os.path.getmtime)
            if L: a=json.load(open(L[-1]))['assets'][n];r=(L[-1],dict(taille=a.get('taille'),col=a.get('col'),battants=a.get('battants')))
        s._ass[n]=r;return r
    def lieu(s,nom,r,marque=None):
        """everything within r metres of the place"""
        L=type('L',(),{})();L.nom=nom;L.c=s.noms[nom];L.r=r;c=L.c;po=lambda T:sh.buffer(sh.polygons(sh.linearrings(np.concatenate([T[...,:2],T[:,:1,:2]],1))),.012,quad_segs=1) if len(T) else np.array([])
        mk=[f for f in s.V if f.get('lieu')==nom];L.nappes=bool(mk);ok=(lambda f:f.get('lieu')==nom) if mk else (lambda f:True)
        Tr=s.tri(lambda f:ok(f) and f['m']=='sol_asphalte',c,r);Tt=s.tri(lambda f:ok(f) and f['m'] in('sol_trottoir','sol_paves_place','sol_paves'),c,r);Tp=s.tri(lambda f:ok(f) and f['m'] in('sol_paves_place',),c,r);L.rue=U_(po(Tr)).buffer(.03).buffer(-.03) if len(Tr) else sh.Polygon();L.place=U_(po(Tp)) if len(Tp) else sh.Polygon();dehors=U_(po(s.tri(lambda f:f['m'] in('sol_asphalte','sol_gravier'),c,r)))
        L.sol=U_(po(Tt)).buffer(.04).buffer(-.04) if len(Tt) else sh.Point(c).buffer(r).difference(L.rue.buffer(.25)).difference(dehors.buffer(.25))
        TT=np.concatenate([t for t in(Tr,Tt) if len(t)]) if len(Tr)+len(Tt) else np.zeros((0,3,3));L.T=TT;L.ta=sh.STRtree(sh.polygons(sh.linearrings(np.concatenate([TT[...,:2],TT[:,:1,:2]],1)))) if len(TT) else None
        # white stripes: kerb stone laid flat on the road
        Tz=s.tri(lambda f:ok(f) and f['m']=='sol_bordure',c,r);L.passages=[]
        if len(Tz) and len(Tr):
            m=Tz.mean(1);k=sh.contains_xy(L.rue.buffer(-.35),m[:,0],m[:,1])
            if k.any(): L.passages=[g.minimum_rotated_rectangle for g in sh.get_parts(U_(po(Tz[k])).buffer(.6)) if g.area>4]
        L.murs=[];L.obs=[];L.portes=[];L.bat=[]
        for n,q in s.C['inst'].items():
            if PLAT.match(n) and not n.startswith('mo_'): continue
            for o in q:
                if math.hypot(o[0]-c[0],o[1]-c[1])>r+14: continue
                x,y,z,a=o[:4];e=o[4] if len(o)>4 and o[4] else 1.
                if re.match('arbre|sapin|pin|bouleau|chene',n): L.obs.append((sh.Point(x,y).buffer(.55),n));continue
                A=s.asset(n)
                if n.startswith('entrepot_') and A:
                    j=A[1]['col'];T=np.fromfile(A[0][:-5]+'.bin','<f4',j['n']*9,offset=j['p']).reshape(-1,3,3).astype(float) if j and j['n'] else np.zeros((0,3,3));g=math.radians(a);T=T@np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]])*e;zb=max(-3.,s.terrain(x,y)-z);w=(T[...,2].max(1)>.35+min(0,zb))&(T[...,2].min(1)<1.9);T=T[w][...,:2]+np.array([x,y]);L.murs+=list(sh.convex_hull(sh.multipoints(T))) if len(T) else [];L.bat.append((n,x,y,z,a))
                    for b in A[1]['battants'] or []: u,v=b['x']+.5*math.cos(math.radians(b['a'])),b['y']+.5*math.sin(math.radians(b['a']));L.portes.append((x+u*math.cos(g)-v*math.sin(g),y+u*math.sin(g)+v*math.cos(g)))
                elif A and A[1]['taille']: t=A[1]['taille'];L.obs.append((rect(x,y,a,(t[3]-t[0])*e,(t[4]-t[1])*e,(t[0]+t[3])/2*e,(t[1]+t[4])/2*e),n))
                else: L.obs.append((sh.Point(x,y).buffer(.6),n))
        L.murs=[g for g in L.murs if not g.is_empty];L.tm=sh.STRtree(L.murs or [sh.Point(9e5,9e5)]);L.to=sh.STRtree([g for g,_ in L.obs] or [sh.Point(9e5,9e5)]);BP=s.G['bots']['points'];w={i for i,q in enumerate(BP) if math.hypot(q[0]-c[0],q[1]-c[1])<r+12}
        L.tb=sh.STRtree([sh.LineString([BP[i][:2],BP[j][:2]]) for i,j in s.G['bots']['liens'] if i in w and j in w and BP[i][:2]!=BP[j][:2]] or [sh.Point(9e5,9e5)]);L.co=[q[:2] for q in s.C['coffres']+[q for q in(s.G.get('coffres') or []) if isinstance(q,list)] if math.hypot(q[0]-c[0],q[1]-c[1])<r+5]
        for n,x,y,z,a in L.bat:      # most doorways are plain openings: where the paths of the bots go through the walls
            t=(s.asset(n) or (0,{}))[1].get('taille') if s.asset(n) else None
            if not t: continue
            f=rect(x,y,a,t[3]-t[0]-.5,t[4]-t[1]-.5,(t[0]+t[3])/2,(t[1]+t[4])/2)
            for k in L.tb.query(f,predicate='crosses'): 
                q=L.tb.geometries[k].intersection(f.boundary)
                for p in sh.get_parts(q)[:2]:
                    if p.geom_type=='Point' and all(math.hypot(p.x-u,p.y-v)>.8 for u,v in L.portes): L.portes.append((p.x,p.y))
        L.pose=[];L.fixe=[(n,o[0],o[1]) for n,q in s.C['inst'].items() if MOB.search(n) for o in q if math.hypot(o[0]-c[0],o[1]-c[1])<r+10];sh.prepare(L.sol);sh.prepare(L.rue);return L
def haut(E,L,x,y):
    b=None
    if L.ta is not None:
        for k in L.ta.query(sh.Point(x,y),predicate='intersects'):
            (x0,y0,z0),(x1,y1,z1),(x2,y2,z2)=L.T[k];d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
            if abs(d)<1e-9: continue
            u=((y1-y2)*(x-x2)+(x2-x1)*(y-y2))/d;v=((y2-y0)*(x-x2)+(x0-x2)*(y-y2))/d;z=u*z0+v*z1+(1-u-v)*z2;b=z if b is None else max(b,z)
    return b if b is not None else E.terrain(x,y)
def dmin(tree,g):
    k=tree.query_nearest(g);return float(sh.distance(tree.geometries[k[0]],g)) if len(k) else 1e9
def libre(E,L,p,mur=1.45,obs=.6,porte=1.9,seul=.9,sol=None,pente=.07,bots=.28):
    """may something stand here (p: its outline)?"""
    c=p.centroid
    if not (sol or L.sol).contains(p): return False
    if mur and dmin(L.tm,p)<mur: return False
    if dmin(L.to,p)<obs or (bots and dmin(L.tb,p)<bots): return False
    if any(math.hypot(c.x-a,c.y-b)<porte for a,b in L.portes) or any(math.hypot(c.x-a,c.y-b)<1.4 for a,b in L.co): return False
    if any(p.distance(q['p'])<seul for q in L.pose): return False
    z=[haut(E,L,*q) for q in list(p.exterior.coords)[:4]]+[haut(E,L,c.x,c.y)];return max(z)-min(z)<=pente+.03*math.sqrt(p.area)
def bords(L,pas=.75,recul=.6):
    """the kerbs: points on the edge of the road that have a pavement behind them: x, y, nx, ny (away from the road)"""
    O=[]
    for g in sh.get_parts(L.rue.boundary):
        if g.length<4: continue
        for s in np.arange(0,g.length,pas):
            a,b,c=g.interpolate(max(0,s-.6)),g.interpolate(s),g.interpolate(min(g.length,s+.6));t=np.array([c.x-a.x,c.y-a.y]);l=np.hypot(*t)
            if l<.9: continue
            t/=l;n=np.array([-t[1],t[0]])
            if L.rue.contains(sh.Point(b.x+n[0]*.35,b.y+n[1]*.35)): n=-n
            if L.sol.contains(sh.Point(b.x+n[0]*recul,b.y+n[1]*recul)) and not L.rue.contains(sh.Point(b.x+n[0]*recul,b.y+n[1]*recul)): O.append((b.x,b.y,n[0],n[1]))
    return np.array(O).reshape(-1,4)
def plan(dos,mod):
    """axes of the streets of a place, in metres of the world, if its team's plan can be read: [(line, half width)]"""
    try:
        sys.dont_write_bytecode=True;sys.path.insert(0,Q+dos+'/donnees');m=__import__(mod);sys.path.pop(0);return [(sh.LineString([m.W(*p) for p in r[0]]),float(r[1])) for r in m.RUES]
    except Exception as e: print('  pas de plan pour',dos,str(e)[:60]);return []
def carrefours(AX,bras=9.):
    J=[]
    for i,(a,_) in enumerate(AX):
        for b,_ in AX[i+1:]:
            if a.distance(b)<3.6:
                g=a.intersection(b);P=[q.centroid for q in sh.get_parts(g)] if not g.is_empty else [sh.shortest_line(a,b).centroid]
                J+=[(q.x,q.y) for q in P]
    K=[]
    for q in J:
        k=next((k for k in K if math.hypot(k[0]-q[0],k[1]-q[1])<9),None)
        if k is None: K.append(q)
    O=[]
    for x,y in K:
        B=[]
        for i,(a,w) in enumerate(AX):
            if a.distance(sh.Point(x,y))>5.: continue
            s=a.project(sh.Point(x,y))
            for g in(-1,1):
                e=s+g*bras
                if e<0 or e>a.length: continue
                q=a.interpolate(e);u=np.array([q.x-x,q.y-y]);u/=np.hypot(*u)
                if all(u@b[0]<.9 for b in B): B.append((u,w,i))
        if len(B)>=3: O.append(((x,y),B))
    return O
