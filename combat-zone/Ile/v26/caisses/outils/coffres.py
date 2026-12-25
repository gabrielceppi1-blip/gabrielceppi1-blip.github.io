"""python3 coffres.py [model…] : for every model that holds loot, the places where a chest stands with its back to a wall: [x, y, z, degrees] in the frame of the model (0: it looks towards -y, as the furniture does)."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from salle import *
T_=.702;LG=.89*T_/2;PR=.88*T_  # the chest once reduced by a tenth: half width, depth
def rayon(seg,o,d):
    """Metres from o to the first segment along d."""
    if not len(seg):return 9.
    a,b=seg[:,0]-o,seg[:,1]-o;e=b-a;den=d[0]*e[:,1]-d[1]*e[:,0];ok=np.abs(den)>1e-9;den=np.where(ok,den,1);t=(a[:,0]*e[:,1]-a[:,1]*e[:,0])/den;u=(a[:,0]*d[1]-a[:,1]*d[0])/den;k=ok&(t>1e-4)&(u>=-1e-3)&(u<=1.001);return float(t[k].min()) if k.any() else 9.
def places(s,lg=LG,pr=PR,most=8,haut=.9,bord=False):
    """Every good place of the floor, best first."""
    va=np.kron(s.va,np.ones((Q,Q),bool))[:s.ny,:s.nx];plat=np.kron(s.plat&s.pied,np.ones((Q,Q),bool))[:s.ny,:s.nx];n=lambda m:int(round(m/P_));C=[]
    bas=[h for h in s.H if h<=.7];O=s.O;corps=np.zeros_like(O[.4])
    for h in s.H:
        if h<=haut:corps=corps|O[h]
    if bord:  # a platform, a tower, a tent: a rail or the edge does for a wall
        vide=s.F<s.z-.3;O={h:O[h]|vide|(O[.55] if h>.7 else False) for h in s.H}
    for r in range(4):  # the wall lies at the left of the turned picture
        R=lambda M:np.rot90(M,r);idx=np.arange(R(va).shape[1])[None,:];der=lambda M:np.maximum.accumulate(np.where(R(M),idx,-9999),1)
        W=np.maximum.reduce([der(O[h]) for h in bas]);U=[der(O[h]) for h in(1.1,1.35)];V=R(va);k=n(pr+(.46 if not bord else .34));ok=V&(idx-W==k)
        J,I=np.nonzero(ok);w=W[J,I];ny,nx=V.shape;lar=n(lg)-1;m=(J>lar+8)&(J<ny-lar-9)&(w>0);J,I,w=J[m],I[m],w[m]
        for f in(-1,-.5,.5,1):
            a=J+int(round(f*lar));ww=W[a,I];g=np.abs(ww-w)<=1
            for u in (U if not bord else ()):g&=(u[a,I]>=w-5)&(u[a,I]<=w+1)
            g&=V[J+int(np.sign(f)*n(.12)),I];J,I,w=J[g],I[g],w[g]
        for u in (U if not bord else ()):g=(u[J,I]>=w-5)&(u[J,I]<=w+1);J,I,w=J[g],I[g],w[g]
        if not len(J):continue
        sat=lambda M:np.pad(np.cumsum(np.cumsum(R(M).astype(np.int32),0),1),((1,0),(1,0)));Sc,Sp=sat(corps),sat(~plat);som=lambda T,a,b,c,d:T[b,d]-T[a,d]-T[b,c]+T[a,c]
        a,b=J-lar-2,J+lar+3;c,d=w+2,w+2+n(pr);g=(som(Sc,a,b,c,d)==0)&(som(Sp,a,b,c,d)==0);J,I,w=J[g],I[g],w[g];a,b,c,d=a[g],b[g],c[g],d[g]
        cote=[som(Sc,np.maximum(0,a-6),a,c+4,d-4)>12,som(Sc,b,np.minimum(ny-1,b+6),c+4,d-4)>12]
        for q in range(len(J)):
            y,x=J[q],w[q];cx,cy=x+1.5+n(pr)/2,y
            # back to the frame of the floor
            H_,L_=s.ny,s.nx
            if r==0:px,py,ang=cx,cy,90
            elif r==1:px,py,ang=L_-1-cy,cx,180
            elif r==2:px,py,ang=L_-1-cx,H_-1-cy,270
            else:px,py,ang=cy,H_-1-cx,0
            C.append([s.x0+px*P_,s.y0+py*P_,ang,(2.2 if cote[0][q] else 0)+(2.2 if cote[1][q] else 0)])
    if not C:return []
    # angle: the chest looks away from its wall. r=0: wall at -x, it looks to +x, that is -y turned by 90
    te=s.seuils+s.esc;out=[]
    for x,y,g,no in C:
        ds=min([math.hypot(x-a,y-b) for a,b in s.seuils] or [9]);de=min([math.hypot(x-a,y-b) for a,b in s.esc] or [9])
        if ds<1.15 or de<(1.2 if not bord else .9):continue
        out.append([x,y,g,no+.25*min(ds,4)+.15*min(de,3)])
    out.sort(key=lambda q:-q[3]);pris=[];W0=s.liens(s.D,te) if len(te)>1 else None;libre=s.D.copy();vu=0
    piece=lambda x,y:(lambda j,i:int(s.pieces[max(0,j-12):j+13,max(0,i-12):i+13].max()))(*s.at(x,y));parp={}
    for tour in(0,1):  # one for each room first
        for q in out:
            if len(pris)>=most or vu>160:break
            if any(math.hypot(q[0]-p[0],q[1]-p[1])<1.6 for p in pris):continue
            a=math.radians(q[2]);f=(math.sin(a),-math.cos(a));p_=piece(q[0]+f[0]*.7,q[1]+f[1]*.7)
            if tour==0 and p_ in parp:continue
            vu+=1;z=affine(s,q,lg,pr) if not bord else [round(q[0],3),round(q[1],3),q[2],q[3]]
            if not z:continue
            if W0 is not None and not passe(s,z,lg,pr,te,W0):continue
            parp[p_]=1;pris.append(z)
    return pris
def coins(x,y,g,lg,pr,m=0):
    a=math.radians(g);c,s_=math.cos(a),math.sin(a);return [(x+u*c-v*s_,y+u*s_+v*c) for u,v in((-lg-m,-pr/2-m),(lg+m,-pr/2-m),(lg+m,pr/2+m),(-lg-m,pr/2+m))]
def affine(s,q,lg=LG,pr=PR,jeu=.012):
    """Pushes it against its wall, to the centimetre."""
    x,y,g=q[:3];a=math.radians(g);b=np.array([-math.sin(a),math.cos(a)]);u=np.array([math.cos(a),math.sin(a)]);o=np.array([x,y]);t=min(rayon(s.seg[h],o+u*l,b) for h in s.H if h<=.9 for l in(-lg+.01,-lg/2,0,lg/2,lg-.01));de=t-pr/2-jeu
    if abs(de)>.09:return None
    # and against the thing beside it, when it is close
    o=o+b*de;l=[min(rayon(s.seg[h],o+b*v,u*k) for h in s.H if h<=.9 for v in(-pr/2+.03,0,pr/2-.03)) for k in(1,-1)];i=int(l[1]<l[0]);e=l[i]-lg-.02
    if -.03<e<.16 and l[1-i]-lg+e>.015:o=o+u*(1,-1)[i]*e
    if min(l)<lg-.03:return None
    return [round(float(o[0]),3),round(float(o[1]),3),g,q[3] if len(q)>3 else 0]
def passe(s,z,lg,pr,te,W0,marge=0):
    """True when nobody loses a way: between two doorways the widest passage stays what it was, and never under one metre because of it."""
    m=s.poly(coins(*z[:3],lg,pr));o=s.obst|red(m)[:s.obst.shape[0],:s.obst.shape[1]];j,i=s.at(z[0],z[1]);r=int(1.7/PQ);D=s.D.copy();c=np.s_[max(0,j-r):j+r+1,max(0,i-r):i+r+1];jj,ii=np.nonzero(red(m));k=nd.distance_transform_edt(~red(m))*PQ if len(jj) else None
    if k is None:return False
    D=np.minimum(D,k);W=s.liens(D,te);return bool((W>=W0-1e-6).all())
def etages(k,L=None,bu=None):
    L=bu[k] if L is None else L;L=[q for q in L if len(q)<4 or not q[3]];zs=[]
    for z in sorted(q[2] for q in L):
        if not zs or z-zs[-1][-1]>.3:zs.append([z])
        else:zs[-1].append(z)
    return [(float(np.median(g)),[q for q in L if g[0]-.01<=q[2]<=g[-1]+.01]) for g in zs if len(g)>2]
if __name__=='__main__':
    import time;bu=json.load(open(D+'butin_2.json'));t0=time.time()
    for k in sys.argv[1:]:
        for z,pts in etages(k,bu=bu):
            t=time.time();s=Salle(k,z,pts);L=places(s);print(k,round(z,2),len(pts),'places de butin →',len(L),'places de coffre',round(time.time()-t,2),'s',[[*q[:3],round(q[3],1)] for q in L][:3])
            im=np.zeros((*s.obst.shape,3),np.uint8)+30;im[s.pied]=(90,90,90);im[s.va]=(130,130,130);im[s.va&(s.D>=.49)]=(170,190,170);im[s.obst]=(255,140,60);im[s.mur]=(255,255,255)
            for q in L:
                im[red(s.poly(coins(*q[:3],LG,PR)))]=(255,220,0);a=math.radians(q[2]);im[red(s.poly(coins(q[0]+math.sin(a)*PR*.4,q[1]-math.cos(a)*PR*.4,q[2],LG,PR*.2)))]=(220,0,0)
            Image.fromarray(im[::-1]).resize((im.shape[1]*2,im.shape[0]*2),0).save(f'{S}v26/caisses/tmp/c_{k}_{z:.1f}.png')
