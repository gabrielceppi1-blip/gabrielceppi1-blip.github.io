"""pose_bords.py : pose(X), apres toutes les autres. Objets de PLEIN-PHARE et de la station de VERTIGE (point 4), garde-corps des murs neufs (garde.json, ecrit par voies/bords.py).
Les refus d'avant venaient de X.libre : la station elle-meme et son sol comptent comme un disque de 12 m, donc rien ne passait sur sa cour. Ici la place se juge sur les vrais triangles, entre 12 cm et 2,2 m du sol."""
import os,sys,json,math,numpy as np
from numba import njit
S0='/tmp/claude-0/s/676820219990/scratchpad/equipes/';ICI=S0+'nuit/bords/';PAS=.25;Q=34.
@njit(cache=True)
def _plein(T,x0,y0,z0,O,k_):
    n=O.shape[0]
    for q in range(len(T)):
        A=T[q,0];u=T[q,1]-A;v=T[q,2]-A;l=max(math.hypot(u[0],u[1]),math.hypot(v[0],v[1]),math.hypot(u[0]-v[0],u[1]-v[1]),abs(u[2]),abs(v[2]));k=min(300,int(l/.2)+1)
        for a in range(k+1):
            for b in range(k+1-a):
                x=A[0]+(u[0]*a+v[0]*b)/k;y=A[1]+(u[1]*a+v[1]*b)/k;z=A[2]+(u[2]*a+v[2]*b)/k-z0;i=int((y0-y)/.25);j=int((x-x0)/.25)
                if 0<=i<n and 0<=j<n and .12<z<2.2: O[i,j]=k_
def plan(X,x,y):
    """trame 25 cm autour de (x,y) : ce qui est deja plein (vrais triangles ; le rectangle du modele s'il n'en a pas)"""
    if not hasattr(X,'_kit'):
        F=S0+'final/flotte.py';av=sys.argv;sys.argv=['flotte',X.P,'%s,%s'%(x,y),'45'];g={'__name__':'x'};exec(compile(open(F).read().split("\nNAT=")[0],F,'exec'),g);sys.argv=av;g['oct_']=lambda f:np.memmap(f[:-5]+'.bin',np.uint8,'r');X._kit=g
    g=X._kit;n=int(2*Q/PAS);O=np.zeros((n,n),'u1');z0=X.sol(x,y)
    for m,l in X.C['inst'].items():
        l=[q for q in l if abs(q[0]-x)<Q+12 and abs(q[1]-y)<Q+12 and q[2]>-100]
        if not l or m.startswith(('herbe','fleur','gu_trace','rt_')): continue
        try: c=g['col'](m) if m in g['KIT'] else np.zeros((0,3,3))
        except ValueError: c=np.zeros((0,3,3));print('fichier de formes trop court :',m,g['KIT'][m][0][-60:])
        if not len(c) and m in X.DI: a,b=X.DI[m][:2];z=max(b[2],.5);c=np.array([[[a[0],a[1],.2],[b[0],a[1],z],[b[0],b[1],.2]],[[a[0],a[1],z],[b[0],b[1],z],[a[0],b[1],.2]]]) if b[2]>.15 else c
        for q in l:
            if len(c): _plein(np.asarray(g['tourne'](c*(q[4] if len(q)>4 and q[4] else 1),q),'f8'),x-Q,y+Q,z0 if abs(q[2]-z0)>2 else X.sol(q[0],q[1]) if not m.startswith('entrepot') else z0,O,1)
    return O
def place(X,O,cx,cy,n,x,y,a,marge=.35,loin=3.):
    """le plus pres de (x,y) ou le rectangle du modele (+ marge) est libre, a plus de 1 m d'une chaussee"""
    n=next((k for k in n.split('|') if k in X.DI),None)
    if not n: return None
    A,B=X.DI[n][:2];c,s=math.cos(math.radians(a)),math.sin(math.radians(a));U,V=np.meshgrid(np.arange(A[0]-marge,B[0]+marge+.12,.2),np.arange(A[1]-marge,B[1]+marge+.12,.2));U,V=U.ravel(),V.ravel()
    for r in np.arange(0,loin+.01,.5):
        for t in range(max(1,int(r*8))):
            w=2*math.pi*t/max(1,int(r*8));px,py=x+r*math.cos(w),y+r*math.sin(w);i=((cy+Q-(py+U*s+V*c))/PAS).astype(int);j=((px+U*c-V*s-cx+Q)/PAS).astype(int)
            if i.min()<0 or j.min()<0 or max(i.max(),j.max())>=len(O) or O[i,j].any() or X.route(px,py)[0]<1.+max(B[0]-A[0],B[1]-A[1])/2: continue
            z=[X.sol(px+u*c-v*s,py+u*s+v*c) for u,v in((A[0],A[1]),(B[0],A[1]),(B[0],B[1]),(A[0],B[1]))]
            if max(z)-min(z)>.22 or not X.met(n,px,py,a,0,1.,True): continue
            O[i,j]=2;return n,round(px,2),round(py,2),round(float(r),1)
def table():
    sys.path.insert(0,S0+'remplit/stations');import table_st
    v=[('rp_futs',-9.5,3.4,0),('rp_igloo',-9.6,5.2,90),('mo_corbeille',-8.8,-4.6,0),('pk_pneus',-9.4,8.,0),('rp_incendie',8.6,-9.4,0),('gu_sacs_l',10.4,8.6,75),('rp_tri_rang',-10.6,-8.6,90)]
    return [('PLEIN-PHARE',-217.14,159.94,218,[o[:4] for o in table_st.T['PLEIN-PHARE']['obj']]),('VERTIGE',281.1,-16.1,225,v)]
def pose(X):
    bon=[]
    for nom,x,y,cap,L in table():
        O=plan(X,x,y);c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap));k=0
        if os.environ.get('PLAN'):
            print(nom)
            for v in np.arange(18,-20,-1.5): print('%5.1f '%v+''.join('%s'%('#' if 0<=i<len(O) and 0<=j<len(O) and O[max(0,i-2):i+3,max(0,j-2):j+3].any() else 'r' if X.route(x+u*c-v*s,y+u*s+v*c)[0]<0 else '.') for u in np.arange(-24,24,1.) for i,j in[(int((Q-(u*s+v*c))/PAS),int((u*c-v*s+Q)/PAS))]))
        for n,u,v,a in L:
            r=place(X,O,x,y,n,x+u*c-v*s,y+u*s+v*c,a+cap)
            if r: k+=1;bon.append((nom,*r))
            else: X.refus.append((nom,n))
        print('BORDS',nom,k,'objets sur',len(L))
    f=ICI+'garde.json';G=json.load(open(f)) if os.path.exists(f) else [];g=sum(X.met(n,x,y,a,0,1.,True,z) for n,x,y,z,a in G);print('BORDS garde-corps',g);json.dump(bon,open(ICI+'poses.json','w'));return bon
if __name__=='__main__':
    sys.path.insert(0,S0+'remplit');import outil;d=sys.argv[1] if len(sys.argv)>1 else S0+'final/etat/';X=outil.Map(d+'pret',d+'data');print(*pose(X),sep='\n');print([r for r in X.refus][-12:])
    import resource;print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'Mo')
