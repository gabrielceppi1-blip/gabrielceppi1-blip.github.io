"""controle.py <pret> : marche a pied (cases de 12,5 cm, marches de 25 cm au plus) du bord de la route jusque dans chaque cabanon, la bergerie et les stations, et devant les coffres"""
import sys;from sol_ev import *;import os;from numba import njit
P=sys.argv[1].rstrip('/')+'/';C=json.load(open(P+'m2_carte.json'));PQ=json.load(open(P+'m2_paquets.json'));H,_=lis_sol(P+'m2_sol.bin.gz',C);E=.125;NU=240;NZ=112;J={}
def lis_col(f,a):
    try: return np.frombuffer(open(f,'rb').read(),'<f4',a['col']['n']*9,a['col']['p']).reshape(-1,3,3).astype(float)
    except Exception: return None
def col(n):
    if n not in J:
        f=next((k for k in PQ.get(n,[]) if os.path.exists(P+k+'.json')),None);J[n]=None
        if f: j=json.load(open(P+f+'.json'));a=j['assets'].get(n);J[n]=lis_col(P+f+'.bin',a)#open(P+f+'.bin','rb').read(),'<f4',a['col']['n']*9,a['col']['p']).reshape(-1,3,3).astype(float) if a and a.get('col') and a['col']['n'] else None
    return J[n]
@njit
def flot(V,cor,i0,j0,k0):
    n,_,m=V.shape;vu=np.zeros(V.shape,np.bool_);F=[(i0,j0,k0)];vu[i0,j0,k0]=True;a=0
    while a<len(F):
        i,j,k=F[a];a+=1
        for d in range(4):
            x=i+(1,-1,0,0)[d];y=j+(0,0,1,-1)[d]
            if x<3 or y<3 or x>n-4 or y>n-4: continue
            q=min(k+2,m-16)
            while q>max(1,k-6):
                if V[x,y,q-1] and not V[x,y,q]:
                    ok=True
                    for h in range(3,14):
                        if cor[x,y,q+h]: ok=False;break
                    if ok and not vu[x,y,q]: vu[x,y,q]=True;F.append((x,y,q))
                    break
                q-=1
    return vu
pts_=[None]
for c in json.load(open(D+'donnees/controle.json')):
    if 'pts' in c:
        k=[i for i,p in enumerate(PTS_) if 0] if 0 else None;ko=[(i,[round(v,1) for v in p]) for i,p in enumerate(c['pts']) if not (np.abs(pts_[-1]-np.array(p))<[.35,.35,.5]).all(1).any()];print(c['nom'].ljust(27),len(c['pts']),'points de bots, hors de la marche',ko);continue
    x0,y0,z0=c['porte'];X,Y,Z=x0-15,y0-15,z0-2.5;gx=X+(np.arange(NU)+.5)*E;gy=Y+(np.arange(NU)+.5)*E;xx,yy=np.meshgrid(gx,gy,indexing='ij');V=(np.arange(NZ)[None,None]*E+Z+E/2)<haut(H,xx.ravel(),yy.ravel()).reshape(NU,NU)[:,:,None]
    for n,L in C['inst'].items():
        for q in L:
            if max(abs(q[0]-x0),abs(q[1]-y0))>(90 if n.startswith('entrepot') else 19): continue
            T=col(n)
            if T is None: continue
            g=math.radians(q[3]);R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]]);T=T*(q[4] if len(q)>4 else 1)@R+np.array(q[:3])
            T=T[(T[:,:,0].max(1)>X)&(T[:,:,0].min(1)<X+NU*E)&(T[:,:,1].max(1)>Y)&(T[:,:,1].min(1)<Y+NU*E)&(T[:,:,2].max(1)>Z)&(T[:,:,2].min(1)<Z+NZ*E)]
            for t in T:
                l=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));m=int(l/.09)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;I=np.floor((t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0])-[X,Y,Z])/E).astype(int);w=((I>=0)&(I<[NU,NU,NZ])).all(1);V[tuple(I[w].T)]=True
    cor=V.copy()
    for a in range(-2,3):
        for b in range(-2,3):
            if a*a+b*b<=5: cor|=np.roll(np.roll(V,a,0),b,1)
    ix=lambda x,y:(int((x-X)/E),int((y-Y)/E));i,j=ix(*c['avant']);k=next((k for k in range(NZ-17,1,-1) if V[i,j,k-1] and not V[i,j,k]),2);vu=flot(V,cor,i,j,k);pts=np.argwhere(vu)*E+[X+E/2,Y+E/2,Z];pts_[:]=[pts]
    f=lambda x,y,z,r:bool((np.hypot(pts[:,0]-x,pts[:,1]-y)<r)[abs(pts[:,2]-z)<.45].any());q=c['coffre'];o=c.get('sortie');print(c['nom'][:26].ljust(27),'dedans','OK' if f(*c['dedans'],.45) else 'BOUCHE','| sortie','-' if not o else 'OK' if f(*o,.6) else 'BOUCHEE','| coffre','-' if not q else 'OK' if f(q[0],q[1],q[2],1.25) else 'HORS DE PORTEE','| cases',len(pts),flush=True)
