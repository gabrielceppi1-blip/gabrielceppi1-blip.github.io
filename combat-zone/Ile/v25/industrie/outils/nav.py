"""python nav.py [piece of the dam] : the squares of 2 m of the bots (ia.js, iles.js) round the dam, and the way from one bank to the other. Options: +pont (joints flagged as bridge), +barrage (roadblock moved)"""
import sys,json,math,numpy as np,heapq
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/outils')
import plan_avant as pa,marche,bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
S='/tmp/claude-0/s/676820219990/scratchpad/';P=json.load(open(S+'plus21/placements_2.json'));HT=np.fromfile(S+'plus21/hauteur_2.bin',np.uint16).reshape(897,897)/65535.*(P['haut']-P['bas'])+P['bas'];N=448;O=448
def terrain(x,z):
    c,r=min(max(x+448,0),895.99),min(max(z+448,0),895.99);i,j=int(r),int(c);a,b=r-i,c-j;return (HT[i,j]*(1-b)+HT[i,j+1]*b)*(1-a)+(HT[i+1,j]*(1-b)+HT[i+1,j+1]*b)*a
DX,DY,DZ,DD=P['inst']['digue'][0][:4];cc,ss=math.cos(math.radians(DD)),math.sin(math.radians(DD));loc=lambda x,z:((x-DX)*cc+(-z-DY)*ss,-(x-DX)*ss+(-z-DY)*cc)
def simule(piece=None,ponts=(),deplace={},verbose=True,pas=()):
    f=[list(q) for q in P['ponts']]
    for i,j in ponts:f[i][j]=True
    seg=[]
    for i,r in enumerate(P['routes']):
        for j in range(len(r)-1):
            p,q=r[j],r[j+1]
            if min(abs(p[0]-DX),abs(p[1]-DY))<130 and math.hypot(p[0]-DX,p[1]-DY)<140:b=f[i][j] or f[i][j+1];seg.append((p[0],-p[1],q[0]-p[0],-(q[1]-p[1]),p[2],q[2],3.75 if b else 3.25,b))
    A=np.array([s[:7] for s in seg]);bb=np.array([s[7] for s in seg])
    def road(x,z):
        t=np.clip(((x-A[:,0])*A[:,2]+(z-A[:,1])*A[:,3])/(A[:,2]**2+A[:,3]**2),0,1);d=np.hypot(x-A[:,0]-A[:,2]*t,z-A[:,1]-A[:,3]*t);k=np.where(d<A[:,6],d,1e9);i=int(k.argmin());return None if k[i]>1e8 else (A[i,4]+(A[i,5]-A[i,4])*t[i]+.03,bb[i])
    def floor(x,z,y):
        h=terrain(x,z);r=road(x,z);return max(h,r[0]) if r and y>r[0]-.9 and (r[1] or abs(r[0]-h)<.4) else h
    X=lambda i:(i%N+.5)*2-O;Z=lambda i:(i//N+.5)*2-O;ix=lambda x,z:int((z+O)//2)*N+int((x+O)//2);R=90;cells=[i for i in range(N*N) if abs(X(i)-DX)<R and abs(Z(i)+DY)<R];C=set(cells);wall={};fl={i:floor(X(i),Z(i),200) for i in cells};why={}
    for i in cells:
        x,z=X(i),Z(i);w=0
        if terrain(x,z)<-.7 and fl[i]<.5:w=1
        elif math.hypot(terrain(x+1,z)-terrain(x-1,z),terrain(x,z+1)-terrain(x,z-1))>2.5 and fl[i]<terrain(x,z)+.3:w=1
        wall[i]=w
        if w:why[i]='cliff'
    LEGER=('viaduc','halle_peage','grue_quai','jetee','tuyaux_haut','pylone','mat_tyro','quai','heliport','perron','pile','cargo','navire','cone','chalutier','balise','buisson','carton','sac','jerrican','pneu','digue')
    boxes={}
    for k,L in P['inst'].items():
        if k.startswith(LEGER) or k not in pa.A or not pa.A[k][0].get('col',{}).get('n'):continue
        for q in deplace.get(k,L):
            if math.hypot(q[0]-DX,q[1]-DY)>R:continue
            if k not in boxes:T=pa.tri(k);boxes[k]=(T.reshape(-1,3).min(0),T.reshape(-1,3).max(0),float(np.hypot(T[...,0],T[...,1]).max()))
            lo,hi,r=boxes[k];e=q[4];c,s=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));m=.5 if k.startswith(('parapet','sapin','arbre','poteau','lampadaire')) else .75;rr=r*e+1.5;ex,ez=q[0],-q[1]
            for x in np.arange(ex-rr,ex+rr+.01):
                for z in np.arange(ez-rr,ez+rr+.01):
                    a,b=x-ex,-(z-ez);u,v=(a*c+b*s)/e,(-a*s+b*c)/e
                    if not(lo[0]-m<=u<=hi[0]+m and lo[1]-m<=v<=hi[1]+m):continue
                    g=floor(x,z,q[2]+1);H=q[2]+hi[2]*e;Lz=q[2]+lo[2]*e
                    if floor(x,z,200)>g+1 and floor(x,z,200)>H-.35:continue
                    if H>g+.55 and Lz<g+1.5:
                        if k.startswith(('mat_route','lampadaire')) and math.hypot(a,b)>1.3:continue
                        i=ix(x,z)
                        if i in C:wall[i]=1;why[i]=k
    T=marche.lit(piece)[2] if piece else pa.tri('digue');W=np.stack([DX+T[...,0]*cc-T[...,1]*ss,DZ+T[...,2],-(DY+T[...,0]*ss+T[...,1]*cc)],-1);bv=BVHTree.FromPolygons(W.reshape(-1,3).tolist(),np.arange(len(W)*3).reshape(-1,3).tolist(),all_triangles=True)
    for i in cells:
        if wall[i]:continue
        if any(bv.find_nearest(Vector((X(i),fl[i]+h,Z(i))),.3)[0] is not None for h in (.62,.85,1.1,1.4)):wall[i]=1;why[i]='touch dam'
    blk={}
    def vue(i,j):
        for h in (.75,1.35):
            a=Vector((X(i),fl[i]+h,Z(i)));b=Vector((X(j),fl[j]+h,Z(j)));d=b-a
            if bv.ray_cast(a,d.normalized(),d.length)[0] is None and not any(terrain(a.x+d.x*t,a.z+d.z*t)>a.y+d.y*t+.15 for t in(.33,.66)):return True
        return False
    def go(i,o):
        j=i+o
        if j not in C or wall[i] or wall[j] or abs(fl[i]-fl[j])>2.4:return False
        k=(min(i,j),max(i,j))
        if k not in blk:blk[k]=abs(fl[i]-fl[j])<1.2 and not vue(i,j)
        return not blk[k]
    def pres(x,z):
        i=ix(x,z)
        if not wall.get(i,1):return i
        for r in range(1,24):
            for a in range(-r,r+1):
                for b in (range(-r,r+1) if abs(a)==r else (-r,r)):
                    j=i+a*N+b
                    if j in C and not wall[j]:return j
    a=pres(-191.3,-264.8);b=pres(-274.9,-201.2);print('from',[round(v,1) for v in loc(X(a),Z(a))],'to',[round(v,1) for v in loc(X(b),Z(b))])
    D={a:0};Q=[(0,a)];prev={}
    while Q:
        d,i=heapq.heappop(Q)
        if i==b:break
        if d>D[i]:continue
        for p in (-1,0,1):
            for q in (-N,0,N):
                if not p and not q:continue
                ok=go(i,p+q) if not(p and q) else (go(i,p) and go(i,q) and go(i+p,q) and go(i+q,p))
                if ok:
                    j=i+p+q;n=d+math.hypot(p,q/N)*2
                    if n<D.get(j,1e9):D[j]=n;prev[j]=i;heapq.heappush(Q,(n,j))
    path=set();i=b
    while i in prev:path.add(i);i=prev[i]
    print('way from bank to bank:',round(D[b],1) if b in D else 'NONE','m, straight %.0f'%math.hypot(X(a)-X(b),Z(a)-Z(b)),'crosses the dam' if any(abs(loc(X(i),Z(i))[0])<30 and abs(loc(X(i),Z(i))[1])<5 for i in path) else 'goes round')
    if verbose:
        print('barred joints on the deck',[(tuple(round(v) for v in loc(X(i),Z(i))),tuple(round(v) for v in loc(X(j),Z(j)))) for (i,j),v in blk.items() if v and abs(loc(X(i),Z(i))[1])<4 and abs(loc(X(j),Z(j))[1])<4][:20]);print('path',[tuple(round(v) for v in loc(X(i),Z(i))) for i in reversed(sorted(path,key=lambda i:D[i]))][::4])
        for side in(-1,1):
            out={}
            for i in cells:
                u,v=loc(X(i),Z(i))
                if abs(v)<7 and 38<u*side<64:out[(round(u),round(v))]=('#' if wall[i] else '+' if i in path else '.',why.get(i,''))
            print('side',side,' '.join('(%d,%d)%s%s'%(*k,v[0],v[1][:9]) for k,v in sorted(out.items(),key=lambda q:q[0][0]*side)))
if __name__=='__main__':simule(*[a for a in sys.argv[1:] if not a.startswith('+')])
