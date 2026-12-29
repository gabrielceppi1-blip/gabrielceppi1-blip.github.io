"""plat2.py : toutes les places presque plates et libres du cercle, meme loin des routes -> plats.json"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit');sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/routes')
from outil import *
from scipy.ndimage import distance_transform_edt as edt
import pose_routes as R
B='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/scenes/essai/'
X=Map(B+'pret',B+'data');a=R.A(X)
bad=(a.G&(R.OBJ|R.ROUTE|R.EAU|R.LIEU))!=0;D=edt(~bad)*R.RES;H=X.H;gy,gx=np.gradient(H)
def essai(L,P,pente,res,sep):
    u,v=np.meshgrid(np.arange(-L/2,L/2+.1,1.5),np.arange(-P/2,P/2+.1,1.5));u=u.ravel();v=v.ravel();o=[]
    for x in np.arange(JX-JR+20,JX+JR-19,5.):
        for y in np.arange(JY-JR+20,JY+JR-19,5.):
            if math.hypot(x-JX,y-JY)>JR-25: continue
            i,j=int((x-R.X0)/R.RES),int((y-R.Y0)/R.RES)
            if D[j,i]<P/2: continue
            iy,ix=int(1280-y),int(x+1280)
            if math.hypot(gx[iy-6:iy+7,ix-6:ix+7].mean(),gy[iy-6:iy+7,ix-6:ix+7].mean())>pente*1.15: continue
            d,c0,n,_=X.route(x,y);best=None
            for dc in(0,90,45,135):
                c=R.rad(c0+dc);p=np.c_[x+u*math.cos(c)-v*math.sin(c),y+u*math.sin(c)+v*math.cos(c)];jj=((p-[R.X0,R.Y0])/R.RES).astype(int)
                if bad[jj[:,1],jj[:,0]].any(): continue
                h=a.sols(p);M=np.c_[p-p.mean(0),np.ones(len(p))];s,*_=np.linalg.lstsq(M,h,rcond=None);pe=math.hypot(s[0],s[1]);r=float(np.abs(h-M@s).max())
                if pe<pente and r<res: best=min(best or(9,),(round(pe*100,1),round(r,2),round(x),round(y),n,round(d),round(c0+dc)%360,round(float((a.G[jj[:,1],jj[:,0]]&R.LIEN>0).mean()),2)))
            if best: o.append(best)
    o.sort(key=lambda q:q[0]+8*q[1]+.06*q[5]);k=[]
    for q in o:
        if all(math.hypot(q[2]-r[2],q[3]-r[3])>sep for r in k): k.append(q)
    return o,k
out={}
for L,P,pe,res,sep in((36,26,.055,.7,45),(26,18,.055,.6,40),(18,12,.055,.45,35)):
    o,k=essai(L,P,pe,res,sep);out['%dx%d'%(L,P)]=k;print(L,P,len(o),len(k));[print('  ',*q) for q in k[:24]]
json.dump(out,open('/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/scenes/plats.json','w'))
