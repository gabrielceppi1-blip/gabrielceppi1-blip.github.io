"""relief3.py : les hauteurs 2049 x 2049 (ligne 0 = nord), avant les routes. -> travail/H0.npy, champs.npz"""
import numpy as np,json,sys,time
from plan3 import *
from scipy.interpolate import RBFInterpolator
from scipy import ndimage as nd
T=ICI+'../travail/'
s01=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
yy,xx=np.mgrid[0:N,0:N].astype('f4');X=xx-R;Y=R-yy;del yy,xx
def lit(H,x,y): o=nd.map_coordinates(H,[np.atleast_1d(R-np.asarray(y,float)),np.atleast_1d(np.asarray(x,float)+R)],order=1,mode="nearest");return o if np.ndim(x) else float(o[0])
def trait(P,ferme=False):
    """distance a une ligne et rang du point le plus pres"""
    P=np.array(P,float)[:,:2];P=np.r_[P,P[:1]] if ferme else P;s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(s[-1]*2);t=np.linspace(0,s[-1],n);x=np.interp(t,s,P[:,0]);y=np.interp(t,s,P[:,1]);m=np.full((N,N),-1.,'f4');i=np.round(R-y).astype(int);j=np.round(x+R).astype(int);k=(i>=0)&(i<N)&(j>=0)&(j<N);m[i[k],j[k]]=t[k]
    d,(a,b)=nd.distance_transform_edt(m<0,return_indices=True);return d.astype('f4'),m[a,b],s
def fract(l,g,o=3):
    h=0;a=1;t=0
    for q in range(o): h=h+(bruit(X/l+q*7.3,Y/l-q*3.1,g+q)-.5)*a;t+=a;a*=.5;l=l/2.1
    return (h/t*2).astype('f4')
def fais():
    t0=time.time();P=[];Z=[]
    def pt(x,y,z): P.append((x,y));Z.append(z)
    for l in LIEUX:
        pt(l.x,l.y,l.z)
        for x,y in l.tour_de(10): pt(x,y,l.z)
    for x,y,z in RIVIERE[::14]:
        if y<900: pt(x,y,z+3.2)
    for x in range(-1000,1001,90): pt(x,float(cote(x))+34,3.)
    for x,y,z in[(-900,150,33),(-900,-100,24),(-890,-350,19),(-850,-600,24),(-900,450,48),(-760,640,60),(-560,760,64),(-300,760,64),(-60,760,66),(-10,755,62),(60,820,42),(140,700,36),(150,900,48),(330,760,56),(550,720,60),(800,560,62),(900,300,46),(900,0,31),(870,-200,22),(850,-420,17),(640,-430,7),(790,-480,16),(-78,418,47),(-470,560,50),(-160,690,60),(-960,900,75),(960,900,75),(0,960,70),(-740,-420,12)]: pt(x,y,z)
    c=np.arange(0,N,16);gx_,gy_=np.meshgrid(c-R,R-c);f=RBFInterpolator(np.array(P),np.array(Z),neighbors=60,smoothing=3,kernel='linear')(np.c_[gx_.ravel(),gy_.ravel()]).reshape(len(c),-1);f=nd.gaussian_filter(f,1.1);H=nd.zoom(f,(N/len(c),)*2,order=3) if False else nd.map_coordinates(f,[(R-Y)/16,(X+R)/16],order=3,mode='nearest').astype('f4')
    # distances
    DL=np.full((N,N),400.,'f4');Q=np.full((N,N),-1,'i2');MOU=np.full((N,N),400.,'f4')
    for k,l in enumerate(LIEUX):
        m=int(max(l.a,l.b)*1.2+130);i0,i1,j0,j1=[int(np.clip(v,0,N)) for v in(R-l.y-m,R-l.y+m,l.x+R-m,l.x+R+m)];x,y=X[i0:i1,j0:j1],Y[i0:i1,j0:j1];d=l.d(x,y).astype('f4');w=d<MOU[i0:i1,j0:j1];MOU[i0:i1,j0:j1][w]=d[w];Q[i0:i1,j0:j1][w]=k;DL[i0:i1,j0:j1]=np.minimum(DL[i0:i1,j0:j1],l.net(x,y))
    dr,sr,_=trait(RIVIERE);nivr=np.interp(sr,np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(RIVIERE)[:,:2],axis=0).T))],[p[2] for p in RIVIERE]).astype('f4')
    K=[r for r in ROUTES];dv=np.full((N,N),400.,'f4')
    for r in K: dv=np.minimum(dv,trait(r['pts'])[0]-r['largeur']/2)
    da,_,_=trait(RAIL,True);te=np.pad(Y-cote(X[0])[None,:]>0,((0,0),(200,200)),mode='edge');te=np.pad(te,((0,200),(0,0)));co=(nd.distance_transform_edt(te)-nd.distance_transform_edt(~te))[:N,200:-200].astype('f4');co=nd.gaussian_filter(co,1.5)
    print('champs',round(time.time()-t0),'s',flush=True)
    # collines du tour, buttes entre les lieux
    loin=s01(35,170,MOU)*s01(20,120,co);H+=loin*(fract(230,11)*21+fract(84,23,2)*7);H+=s01(6,30,MOU)*(1-loin)*(fract(58,31,2)*3.4)*s01(10,50,co)
    # rochers en marches : seulement dans les collines, avec des trous par ou l'on passe
    fa=s01(.56,.7,bruit(X/190+3,Y/190+8,41))*loin*s01(8,24,dv)*s01(60,110,co);p=9.;q=(H+fract(70,43,2)*4)/p;c=q-np.floor(q);H+=fa*(s01(.34,.62,c)-c)*p*.95
    # pieds des montagnes, sur trois cotes
    b=np.minimum(np.minimum(X+R,R-X),R-Y);b=b+fract(120,53)*34;sud=s01(-140,130,Y-cote(X[0])[None,:]-60);H+=(s01(250,110,b)*17+s01(125,0,b)**1.25*92*(.72+.56*bruit(X/85,Y/85,61))+s01(110,20,b)*fract(46,67,3)*13)*sud
    # lieux : plateau doux, bord mange, talus
    zl=np.array([l.z for l in LIEUX],'f4')[np.maximum(Q,0)];w=1-s01(-3,15,MOU+(bruit(X/19,Y/19,71)-.5)*9);H=H*(1-w)+(zl+fract(48,73,2)*.32)*w
    # talus de 1 a 4 m au bord des routes et des lieux, par morceaux
    tr=s01(.50,.68,bruit(X/34,Y/34,81));H+=tr*s01(3.5,8.5,dv)*s01(19,11.5,dv)*(1.2+2.6*bruit(X/60,Y/60,83))*s01(9,16,MOU)*s01(12,40,co)*s01(16,30,dr)
    t2=s01(.48,.66,bruit(X/30+5,Y/30,87));H+=t2*s01(5,12,MOU)*s01(25,15,MOU)*(.9+2.2*bruit(X/52,Y/52,89))*s01(4,9,dv)*s01(12,40,co)*s01(16,30,dr)
    # buttes de terre de 2 a 5 m
    r=np.random.default_rng(31);n=0;pose=[]
    for _ in range(9000):
        x,y=r.uniform(-900,900),r.uniform(-640,900);i,j=int(R-y),int(x+R)
        if not(13<MOU[i,j]<230) or dv[i,j]<13 or da[i,j]<13 or dr[i,j]<26 or co[i,j]<34 or any((x-a)**2+(y-c)**2<46**2 for a,c in pose): continue
        pose.append((x,y));h=r.uniform(1.8,4.6);A,B=r.uniform(5,9.5),r.uniform(6,14);t=r.uniform(0,3.14);m=34;a=slice(i-m,i+m);b_=slice(j-m,j+m);u=(X[a,b_]-x)*math.cos(t)+(Y[a,b_]-y)*math.sin(t);v=-(X[a,b_]-x)*math.sin(t)+(Y[a,b_]-y)*math.cos(t);e=np.hypot(u/A,v/B)*(1+.35*(bruit(u/6+n,v/6)-.5));H[a,b_]+=h*(1-s01(.25,1.75,e));n+=1
    print('buttes',n)
    # riviere
    la=7.2+2.6*(bruit(sr/70,3.3,91)-.5)*2;e=dr-la;lit_=nivr-1.15*s01(0,-5,e)-.25;berge=nivr+.35+np.maximum(e,0)*.10+np.maximum(e-3,0)*.42+np.maximum(e-11,0)*.35;ou=(dr<70);H=np.where(ou,np.where(e<0,np.minimum(H,lit_),np.minimum(H,np.maximum(berge,lit_))),H);H=np.where((dr<30)&(e>=0),np.maximum(H,nivr+.35*s01(0,2.5,e)-.2),H)
    # la mer, la plage, le port (quai droit) et le cap (falaise)
    po=NOM['PORT-ROUILLE'];quai=s01(12,-4,np.abs(po.loc(X,Y)[0])-po.a);cap=s01(120,60,np.hypot(X+852,(Y+640)));plage=np.where(co<0,np.maximum(co*.085,-10-1.5*bruit(X/60,Y/60,95)),.05+co*.055+np.maximum(co-22,0)*.12);H=np.where(co<130,np.minimum(H,plage*(1-cap)+np.where(co<-2,-6.,np.minimum(H,1.2+np.maximum(co+2,0)*2.6))*cap),H)
    u,v=po.loc(X,Y);dq=v+po.b+6;H=np.where((quai>0)&(np.abs(dq)<60)&(v<0),H*(1-quai)+np.where(dq<0,np.maximum(-7.,dq*3),np.minimum(po.z,np.maximum(H,po.z)))*quai,H)
    # la voie qui passe trop bas ou trop haut sous le rail : la terre s'ajuste
    # petites bosses de 20 a 60 cm sur 5 a 15 m, partout sauf dalles et eau
    mi=((bruit(X/13,Y/13,101)-.5)*.62+(bruit(X/7.1,Y/7.1,103)-.5)*.34+(bruit(X/3.4,Y/3.4,105)-.5)*.09)*s01(-14,6,MOU)*s01(0,14,co)*s01(-1,5,e);H+=mi
    lignes=conforme(H,nivr,e,MOU)
    H=np.clip(H,-14.5,148).astype('f4');np.save(T+'H0.npy',H);H.tofile(T+'H0.f32');np.where(e<1,nivr,0).astype('f4').tofile(T+'eau.f32');json.dump(lignes,open(T+'voies.json','w'));np.savez(T+'champs.npz',MOU=MOU,Q=Q,dr=dr,nivr=nivr,e=e.astype('f4'),dv=dv,da=da,co=co,DL=DL,fa=fa.astype('f4'));print('relief',H.min(),H.max(),round(time.time()-t0),'s');return H
def raccord(z,ds,g,fixe=None):
    """jamais plus raide que g : a mi-chemin entre la ligne du dessous et celle du dessus"""
    a=z.copy();b=z.copy()
    for i in range(1,len(z)): a[i]=min(a[i],a[i-1]+g*ds);b[i]=max(b[i],b[i-1]-g*ds)
    for i in range(len(z)-2,-1,-1): a[i]=min(a[i],a[i+1]+g*ds);b[i]=max(b[i],b[i+1]-g*ds)
    return (a+b)/2
def sous(z,i,h,ds,g): return np.minimum(z,h+np.abs(np.arange(len(z))-i)*ds*g)
def sur(z,i,h,ds,g): return np.maximum(z,h-np.abs(np.arange(len(z))-i)*ds*g)
def conforme(H,nivr,e,MOU):
    """chaque route recoit une ligne douce, et la terre vient a elle (sauf sur la riviere et sous l'autoroute sur pont)"""
    V=[dict(genre='rail',nom='RAIL',pts=RAIL+[RAIL[0]],pente=.03)];RA=np.array(RAIL);fait=[]
    PM=dict(route=.085,rue=.095,chemin=.16);t=NOM['TÔLE-FROIDE'];xr=[]
    for r in ROUTES:
        p=np.array(r['pts']);s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];n=max(3,int(s[-1]/3));q=np.linspace(0,s[-1],n);ds=q[1];p=np.c_[np.interp(q,s,p[:,0]),np.interp(q,s,p[:,1])];auto=r['nom']=='autoroute';ent=r['nom'][:3]=='ent';pm=.055 if auto else .13 if ent else PM[r['genre']]
        g=lit(H,p[:,0],p[:,1]);z=nd.gaussian_filter1d(g,(26 if auto else 3 if ent else 9),mode='nearest');bouts=[]
        for i in(0,-1):
            on=fait and min(dseg(p[i:i+1 or None,0],p[i:i+1 or None,1],f)[0] for f in fait)<4
            if on or ent: bouts.append((i%n,g[i]))
        for i,h in bouts: w=np.exp(-((np.arange(n)-i)*ds/(14 if ent else 30))**2);z=z+(h-z[i])*w
        z=raccord(z,ds,pm)
        for i,h in bouts: z=sur(sous(z,i,h,ds,pm*1.3),i,h,ds,pm*1.3)
        pont=np.zeros(n,bool);ee=lit(e.astype('f4'),p[:,0],p[:,1]);nv=lit(nivr,p[:,0],p[:,1])
        if auto:
            a=np.argmin(np.abs(p[:,0]+205));b=np.argmin(np.abs(p[:,0]-262));k=(q[a:b+1]-q[a])/(q[b]-q[a]);z[a:b+1]=z[a]*(1-k)+z[b]*k+3.*np.sin(np.pi*k);z=nd.gaussian_filter1d(z,8,mode='nearest');pont[a+4:b-3]=True
        d=np.hypot(p[:,None,0]-RA[None,:,0],p[:,None,1]-RA[None,:,1]);k=d.min(1)
        for i in range(1,n-1):
            if k[i]<4 and k[i]<=k[i-1] and k[i]<k[i+1]:
                zr=RA[d[i].argmin(),2];dz=zr-z[i]
                if dz>2.6: h=zr-6.6;z=sous(z,i,h,ds,pm*1.25);m='dessous'
                elif dz>-5: z=sur(sous(z,i,zr+.1,ds,pm*1.25),i,zr+.1,ds,pm*1.25);m='a niveau'
                else: m='dessus'
                xr.append((r['nom'],int(p[i,0]),int(p[i,1]),round(float(zr-z[i]),1),m))
        eau_=np.nonzero(ee<3)[0]
        for i in eau_[::2]: z=sur(z,i,nv[i]+(3.4 if r['genre']!='chemin' else 2.4),ds,pm*1.1)
        z=nd.gaussian_filter1d(z,2.5,mode='nearest');pont|=ee<7
        if r['nom']=='tole':
            u,w=t.loc(p[:,0],p[:,1]);k=(np.abs(u)<51)&(np.abs(w)<9);hq=np.interp(u,[a[0] for a in VOIES_TOLE],np.array(H_TOLE)+t.z-7.2);j=np.nonzero(k)[0];de=np.where(np.arange(n)<j[0],(j[0]-np.arange(n)),np.arange(n)-j[-1]).clip(0)*ds;w_=s01(100,0,de);z=np.where(k,hq,z*(1-w_)+np.where(np.arange(n)<j[0],hq[j[0]],hq[j[-1]])*w_)
        # la terre
        M=46;x0,x1,y0,y1=int(p[:,0].min())-M,int(p[:,0].max())+M,int(p[:,1].min())-M,int(p[:,1].max())+M;a=slice(max(0,R-y1),min(N,R-y0));b=slice(max(0,x0+R),min(N,x1+R));m=np.full((a.stop-a.start,b.stop-b.start),-1,'i4');f=np.linspace(0,n-1,n*8);ix=np.round(np.interp(f,np.arange(n),p[:,0])).astype(int)+R-b.start;iy=R-np.round(np.interp(f,np.arange(n),p[:,1])).astype(int)-a.start;ok=(ix>=0)&(ix<m.shape[1])&(iy>=0)&(iy<m.shape[0]);m[iy[ok],ix[ok]]=np.round(f[ok]).astype(int)
        D_,(A,B)=nd.distance_transform_edt(m<0,return_indices=True);I=m[A,B];g=nd.gaussian_filter1d(lit(H,p[:,0],p[:,1]),2,mode='nearest');dz=(z-g);l=r['largeur']/2;large=l+10+np.minimum(26,np.abs(dz)*3.2);w=1-s01(0,1,(D_-l-2.5)/(large[I]-l-2.5));w=w*(1-nd.gaussian_filter1d(pont.astype(float),1.5)[I])*np.where(D_<l+4,1,s01(-26,-4,MOU[a,b])*.75+.25);H[a,b]+=(dz[I]*w).astype('f4')
        fait.append(p);v=dict(genre=r['genre'],nom=r['nom'],l=r['largeur'],pts=[[round(float(x),2),round(float(y),2),round(float(h),2)] for (x,y),h in zip(p[::2] if n%2 else np.r_[p[::2],p[-1:]],z[::2] if n%2 else np.r_[z[::2],z[-1:]])],pente=pm*1.3)
        if auto: v['vide']=3.4
        V.append(v)
        if auto or np.abs(np.gradient(z,ds)).max()>.15: print(r['nom'],'pente max %.0f %%'%(100*np.abs(np.gradient(z,ds)).max()),end=' ; ')
    print('\ncroisements du rail',xr);return V
if __name__=='__main__': fais()
