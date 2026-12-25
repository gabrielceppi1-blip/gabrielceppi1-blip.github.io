"""Where a box [x0,y0,x1,y1] fits on the big map: 2 m grid, 12 directions. Prints the best places apart from each other."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/fermes/outils')
from monde import *
from scipy import ndimage as nd
pl,H,A=lire();I=pl['inst'];N=897
FERME=re.compile(r'maison_(cha_1[12]|ron_11|mai_11|eta_11|fer_11|bou_11|pla_11|ter_1[12]|cab_1[123])$')
VIEUX=re.compile(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2] else None
R=np.zeros((N,N),bool)  # roads, rail
def seg(M,L,r):
    for a,b in zip(L,L[1:]):
        n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/.7))
        for t in range(n+1):
            x=a[0]+(b[0]-a[0])*t/n;y=a[1]+(b[1]-a[1])*t/n;i,j=int(round(448-y)),int(round(x+448))
            if 0<=i<N and 0<=j<N:M[i,j]=1
    return M
rt=np.zeros((N,N),bool)
for r in pl['routes']:seg(rt,r,0)
ra=seg(np.zeros((N,N),bool),pl['rail']['voie'],0)
dr=nd.distance_transform_edt(~rt);da=nd.distance_transform_edt(~ra)
dur=np.zeros((N,N),bool);vi=np.zeros((N,N),np.int16);noms={}
ii,jj=np.mgrid[0:N,0:N];X=jj-448.;Y=448.-ii
SAUTE=re.compile(r'^(sapin|arbre|buisson|rocher|bois_mort|souche|voie|dir_|caisse|botte|muret|cloture|palissade|epouvantail|tonneau|jerrican|carton|pneu|sac|bac_|poubelle|parpaing|tas_|stere|banc|table|linge|outils|fut|bidon|touret|velo|tricycle|cone|grumes|rang_|pan_|mat_route|lampadaire|parapet|cartons|tricycle|chariot|brouette|terre_|tracteur|auto|groupe|marches)')
n=0
for k,L in I.items():
    if SAUTE.match(k):continue
    a=A.get(k);b=boite(a) if a else None
    b=b or [-1,-1,1,1]
    for v in L:
        g=math.radians(v[3]);e=v[4];c,s=math.cos(g),math.sin(g);R_=math.hypot(max(-b[0],b[2]),max(-b[1],b[3]))*e+2;i0,j0=int(448-v[1]),int(v[0]+448);q=np.s_[max(0,int(i0-R_)):int(i0+R_)+2,max(0,int(j0-R_)):int(j0+R_)+2]
        dx,dy=X[q]-v[0],Y[q]-v[1];u,w=dx*c+dy*s,-dx*s+dy*c;m=(u>b[0]*e-.7)&(u<b[2]*e+.7)&(w>b[1]*e-.7)&(w<b[3]*e+.7)
        if FERME.match(k) or VIEUX and VIEUX.search(f'{k}@{v[0]:.0f},{v[1]:.0f}'):n+=1;noms[n]=f'{k}@{v[0]:.0f},{v[1]:.0f}';vi[q][m]=n
        else:dur[q]|=m
dd=nd.distance_transform_edt(~dur)
if __name__=='__main__':
    b=[float(v) for v in sys.argv[1].split(',')];us=np.arange(b[0],b[2]+.1,1.5);ws=np.arange(b[1],b[3]+.1,1.5);U,W=np.meshgrid(us,ws);U,W=U.ravel(),W.ravel();res=[]
    base=(dr>7)&(da>8)&(dd>2.5)&(H>.6)
    for t in range(0,360,15):
        g=math.radians(t);DX=np.round(U*math.cos(g)-W*math.sin(g)).astype(int);DY=np.round(U*math.sin(g)+W*math.cos(g)).astype(int)
        gate=np.array([(b[0]+b[2])/2*math.cos(g)-(b[1]-1)*-math.sin(g)*-1,0])  # not used
        xs,ys=np.meshgrid(np.arange(-420,421,3),np.arange(-420,421,3));xs,ys=xs.ravel(),ys.ravel()
        ok=np.ones(len(xs),bool);lo=np.full(len(xs),1e9);hi=np.full(len(xs),-1e9);so=np.zeros(len(xs));
        for dx,dy in zip(DX,DY):
            i,j=448-(ys+dy),xs+dx+448;f=(i>=0)&(i<N)&(j>=0)&(j<N);i=np.clip(i,0,N-1);j=np.clip(j,0,N-1);h=H[i,j];ok&=f&base[i,j];lo=np.minimum(lo,h);hi=np.maximum(hi,h);so+=h
        px,py=xs+0*math.cos(g)-(b[1]-2)*math.sin(g)*1,ys+0*math.sin(g)+(b[1]-2)*math.cos(g)
        i,j=np.clip(448-py.round().astype(int),0,N-1),np.clip(px.round().astype(int)+448,0,N-1);porte=dr[i,j]
        for q in np.nonzero(ok&(hi-lo<float(sys.argv[3]) if len(sys.argv)>3 else ok)) [0]:res.append((hi[q]-lo[q]+.03*max(0,porte[q]-12),xs[q],ys[q],t,round(hi[q]-lo[q],2),round(so[q]/len(DX),2),round(porte[q])))
    res.sort();pris=[]
    for r in res:
        if all(math.hypot(r[1]-p[1],r[2]-p[2])>22 for p in pris):
            pris.append(r);g=math.radians(r[3]);S_=set()
            for u,w in zip(U,W):
                x=r[1]+u*math.cos(g)-w*math.sin(g);y=r[2]+u*math.sin(g)+w*math.cos(g);k=vi[int(448-y),int(x+448)]
                if k:S_.add(noms[k])
            print(f'x {r[1]} y {r[2]} tour {r[3]} : dénivelé {r[4]}, moyenne {r[5]}, portail à {r[6]} m de la route',*S_)
            if len(pris)>=int(sys.argv[4] if len(sys.argv)>4 else 25):break
