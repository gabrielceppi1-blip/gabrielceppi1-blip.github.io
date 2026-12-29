"""plat.py : ou sont les places presque plates au bord des routes ? pour des cours de L x P metres"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit');sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/routes')
from outil import *
import pose_routes as R
B='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/scenes/essai/'
X=Map(B+'pret',B+'data');a=R.A(X);print('A pret',round(R.time.time()-a.t,1))
K=a.bords(6);print(len(K),'ancres')
def essai(L,P,d,pente):
    o=[]
    u,v=np.meshgrid(np.arange(-L/2,L/2+.1,1.),np.arange(0,P+.1,1.))
    for w,i,c in K:
        x,y,cap=a.ancre(w,i,c,w['h']+d);cc,t=math.cos(R.rad(cap)),math.sin(R.rad(cap));p=np.c_[(x+u*cc-v*t).ravel(),(y+u*t+v*cc).ravel()]
        if np.hypot(p[:,0]-JX,p[:,1]-JY).max()>JR-8: continue
        ii,jj=a.ij(p);g=a.G[jj,ii]
        if (g&(R.OBJ|R.ROUTE|R.EAU|R.LIEU)).mean()>.0: continue
        h=a.sols(p);M=np.c_[p-p.mean(0),np.ones(len(p))];s,*_=np.linalg.lstsq(M,h,rcond=None);pe=math.hypot(s[0],s[1]);res=float(np.abs(h-M@s).max())
        if pe<pente and res<.6: o.append((round(pe*100,1),round(res,2),round(x),round(y),w['n'],round(cap),c,round(a.vlieu(x,y)),round(float((g&R.LIEN>0).mean()),2)))
    o.sort();k=[]
    for q in o:
        if all(math.hypot(q[2]-r[2],q[3]-r[3])>40 for r in k): k.append(q)
    return len(o),k
for L,P,d,pe in((34,24,2,.05),(26,18,2,.05),(20,14,1.5,.05),(14,10,1.5,.06)):
    n,k=essai(L,P,d,pe);print(L,P,n,len(k));[print('  ',*q) for q in k[:26 if L>30 else 8]]
