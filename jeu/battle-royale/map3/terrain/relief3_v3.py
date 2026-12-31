"""relief3.py : les hauteurs 2049 x 2049 (ligne 0 = nord), avant les routes. -> travail/H0.npy, champs.npz"""
import numpy as np,json,sys,time
from plan3 import *
from scipy.interpolate import RBFInterpolator
from scipy import ndimage as nd
T=ICI+'../travail/';HAUT=260.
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
    CAPS=[(-1100,170,190),(-950,-880,140),(560,-1050,160),(-600,1020,180),(1130,-740,130)];cap_=lambda x,y:np.max([s01(q,q*.5,np.hypot(x-a,y-b)) for a,b,q in CAPS],0)
    q=COTEP[::15];g_=np.array([[rivage(x+9,y)-rivage(x-9,y),rivage(x,y+9)-rivage(x,y-9)] for x,y in q]);g_/=np.hypot(*g_.T)[:,None]+1e-6
    for (x,y),(u,v) in zip(q,g_): 
        if abs(x)<1300 and abs(y)<1300: pt(x+u*34,y+v*34,3.+13*float(cap_(x,y)))
    for x,y in ARCP[::16]: pt(x,y,74+22*math.sin(x*.011)+16*math.sin(y*.017)-(40 if y<-250 else 0))
    for x,y in((1200,1200),(1250,300),(700,1250),(1250,800),(300,1260)): pt(x,y,120)
    for x,y,z in[(-250,1010,48),(-860,430,34),(-640,-10,17),(-80,640,60),(560,-120,30),(300,-560,34),(620,-640,40),(-420,300,42),(480,470,50),(840,-300,42),(-560,690,58),(250,-880,8)]: pt(x,y,z)
    c=np.arange(0,N,16);gx_,gy_=np.meshgrid(c-R,R-c);f=RBFInterpolator(np.array(P),np.array(Z),neighbors=60,smoothing=3,kernel='linear')(np.c_[gx_.ravel(),gy_.ravel()]).reshape(len(c),-1);f=nd.gaussian_filter(f,1.1);H=nd.zoom(f,(N/len(c),)*2,order=3) if False else nd.map_coordinates(f,[(R-Y)/16,(X+R)/16],order=3,mode='nearest').astype('f4')
    # distances
    DL=np.full((N,N),400.,'f4');Q=np.full((N,N),-1,'i2');MOU=np.full((N,N),400.,'f4')
    for k,l in enumerate(LIEUX):
        m=int(max(l.a,l.b)*1.2+130);i0,i1,j0,j1=[int(np.clip(v,0,N)) for v in(R-l.y-m,R-l.y+m,l.x+R-m,l.x+R+m)];x,y=X[i0:i1,j0:j1],Y[i0:i1,j0:j1];d=l.d(x,y).astype('f4');w=d<MOU[i0:i1,j0:j1];MOU[i0:i1,j0:j1][w]=d[w];Q[i0:i1,j0:j1][w]=k;DL[i0:i1,j0:j1]=np.minimum(DL[i0:i1,j0:j1],l.net(x,y))
    dr,sr,_=trait(RIVIERE);nivr=np.interp(sr,np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(RIVIERE)[:,:2],axis=0).T))],[p[2] for p in RIVIERE]).astype('f4')
    K=[r for r in ROUTES];dv=np.full((N,N),400.,'f4')
    for r in K: dv=np.minimum(dv,trait(r['pts'])[0]-r['largeur']/2)
    da,_,_=trait(RAIL,True);from PIL import Image,ImageDraw
    im=Image.new('L',(N+240,N+240));[ImageDraw.Draw(im).polygon([(x+R+120,R-y+120) for x,y in P_],fill=1) for P_ in(COTEP,ILOTP)];te=np.asarray(im)>0;co=(nd.distance_transform_edt(te)-nd.distance_transform_edt(~te))[120:-120,120:-120].astype('f4');del te;mo=mont(X,Y).astype('f4');co=nd.gaussian_filter(co,1.5)
    print('champs',round(time.time()-t0),'s',flush=True)
    # collines du tour, buttes entre les lieux
    loin=s01(12,62,MOU)*s01(20,120,co);H+=loin*(fract(230,11)*34+(1-np.abs(fract(150,17,2)))*10-5+fract(74,23,2)*8);H+=s01(5,24,MOU)*(fract(46,31,2)*3.2)*s01(10,50,co)
    # rochers en marches : seulement dans les collines, avec des trous par ou l'on passe
    fa=s01(.56,.7,bruit(X/190+3,Y/190+8,41))*loin*s01(8,24,dv)*s01(60,110,co)*s01(16,40,MOU);p=9.;q=(H+fract(70,43,2)*4)/p;c=q-np.floor(q);H+=fa*(s01(.34,.62,c)-c)*p*.95
    # montagnes en arc : pieds, vallons, cretes decoupees, jamais un mur ni un sommet plat
    cr=((1-np.abs(2*bruit(X/330+2,Y/330,61)-1))**1.6*.55+(1-np.abs(2*bruit(X/138,Y/138+5,62)-1))**1.5*.29+(1-np.abs(2*bruit(X/52,Y/52+5,64)-1))*.10+bruit(X/21,Y/21,63)*.06).astype('f4');ond=((bruit(X/210,Y/210,53)-.5)*110+(bruit(X/70,Y/70,54)-.5)*34).astype('f4');k=s01(8,46,MOU);sud=s01(0,150,co)
    H+=s01(190,20,mo+ond)*(4+24*bruit(X/130,Y/130,55))*k*sud;H+=(np.clip((52-mo-ond*.7)/330,0,1)**1.12*(34+178*cr)*(.25+.75*k)+s01(60,-60,mo)*fract(46,67,3)*9)*s01(-20,130,co)
    # lieux : plateau doux, bord mange, talus ; dedans deux ou trois niveaux decales de 1 a 3 m
    zl=np.array([l.z for l in LIEUX],'f4')[np.maximum(Q,0)];NIV=np.zeros((N,N),'f4')
    for q,l in enumerate(GRANDS):
        m=int(max(l.a,l.b)*1.3+40);a_=slice(max(0,int(R-l.y)-m),int(R-l.y)+m);b_=slice(max(0,int(l.x+R)-m),int(l.x+R)+m);u,v=l.loc(X[a_,b_],Y[a_,b_]);g_=np.random.default_rng(l.k+5);f1=g_.uniform(0,6.28);w1=u*math.cos(f1)+v*math.sin(f1)+(bruit(u/52+l.k,v/52)-.5)*62;d1,d2=g_.uniform(1.3,2.7),g_.uniform(1.2,2.8);la=2.3+5.5*s01(.55,.8,bruit(u/24,v/24+l.k));c1,c2=-l.b*g_.uniform(.18,.5),l.b*g_.uniform(.22,.5);n_=-d1*s01(la,-la,w1-c1)+d2*s01(-la,la,w1-c2)
        if l.nom=='FORT-SILENCE': rr=np.hypot(u,v);n_=2.6*s01(74,66,rr+(bruit(u/20,v/20)-.5)*7)-1.6*s01(96,103,rr)
        if l.nom=='COUP-FRANC': n_=n_*s01(.72,.95,np.hypot(u/l.a,v/l.b))
        if l.nom=='GARE-MINUIT': n_=n_*s01(20,30,np.abs(v+28))*(v>0)
        if l.nom=='VENT-DEBOUT': n_=np.where(v<-2,n_*0,n_*s01(-2,10,v))
        if l.nom=='TÔLE-FROIDE': n_=n_*s01(0,14,np.maximum(np.abs(u)-60,np.abs(v)-56))
        if l.nom=='PORT-ROUILLE': n_=2.4*s01(4,10,v-6+(bruit(u/40,3.)-.5)*34)
        if l.nom=='CENT-MARCHES': n_=n_*.6
        NIV[a_,b_]=np.where(Q[a_,b_]==q,n_,NIV[a_,b_])
    w=1-s01(-3,17,MOU+(bruit(X/19,Y/19,71)-.5)*9);H=H*(1-w)+(zl+NIV+fract(44,73,2)*.55)*w
    # talus de 1 a 4 m au bord des routes et des lieux, par morceaux
    tr=s01(.50,.68,bruit(X/34,Y/34,81));H+=tr*s01(3.5,8.5,dv)*s01(19,11.5,dv)*(1.2+2.6*bruit(X/60,Y/60,83))*s01(9,16,MOU)*s01(12,40,co)*s01(16,30,dr)
    t2=s01(.48,.66,bruit(X/30+5,Y/30,87));H+=t2*s01(5,12,MOU)*s01(25,15,MOU)*(.9+2.2*bruit(X/52,Y/52,89))*s01(4,9,dv)*s01(12,40,co)*s01(16,30,dr)
    # buttes de terre de 2 a 5 m
    r=np.random.default_rng(31);n=0;pose=[]
    for _ in range(15000):
        x,y=r.uniform(-1200,1200),r.uniform(-1080,1200);i,j=int(R-y),int(x+R)
        if not(13<MOU[i,j]<230) or dv[i,j]<13 or da[i,j]<13 or dr[i,j]<26 or co[i,j]<34 or mo[i,j]<10 or any((x-a)**2+(y-c)**2<46**2 for a,c in pose): continue
        pose.append((x,y));h=r.uniform(1.8,4.6);A,B=r.uniform(5,9.5),r.uniform(6,14);t=r.uniform(0,3.14);m=34;a=slice(i-m,i+m);b_=slice(j-m,j+m);u=(X[a,b_]-x)*math.cos(t)+(Y[a,b_]-y)*math.sin(t);v=-(X[a,b_]-x)*math.sin(t)+(Y[a,b_]-y)*math.cos(t);e=np.hypot(u/A,v/B)*(1+.35*(bruit(u/6+n,v/6)-.5));H[a,b_]+=h*(1-s01(.25,1.75,e));n+=1
    print('buttes',n)
    # le couloir du rail : la terre s'ouvre en vallon pour que le train roule a l'air libre, sauf deux courts tunnels
    RA=np.array(RAIL);da2,sa,_s=trait(RAIL,True);ex=nd.gaussian_filter1d(np.maximum(nd.gaussian_filter1d(lit(H,RA[:,0],RA[:,1]),6,mode='wrap')-RA[:,2]+3.2,0),7,mode='wrap');s_=np.r_[0,np.cumsum(np.hypot(*np.diff(RA[:,:2],axis=0).T))]
    for q_ in(entre('FORT-SILENCE','MORTE-LUNE',.55),(948,250)): ex*=s01(55,105,np.hypot(RA[:,0]-q_[0],RA[:,1]-q_[1]))
    H-=(np.interp(sa,s_,ex)*(1-s01(9,105,da2+(bruit(X/40,Y/40,99)-.5)*30))*s01(-4,30,MOU)).astype('f4');print('couloir du rail : terre baissee de %.0f m au plus'%ex.max())
    # riviere
    la=7.4+2.6*(bruit(sr/70,3.3,91)-.5)*2+s01(sr.max()-330,sr.max()-90,sr)*8;e=dr-la;lit_=nivr-1.15*s01(0,-5,e)-.25;rai=.75+.7*bruit(X/40,Y/40,93);go=s01(40,-60,mo);berge=nivr+.35+np.maximum(e,0)*.10+np.maximum(e-3,0)*.42*rai+np.maximum(e-11,0)*(.35+.6*go)*rai+np.maximum(e-36,0)*1.1;ou=(dr<260);H=np.where(ou,np.where(e<0,np.minimum(H,lit_),np.minimum(H,np.maximum(berge,lit_))),H);H=np.where((dr<30)&(e>=0),np.maximum(H,nivr+.35*s01(0,2.5,e)-.2),H)
    # la mer, la plage, le port (quai droit) et le cap (falaise)
    po=NOM['PORT-ROUILLE'];quai=s01(12,-4,np.abs(po.loc(X,Y)[0])-po.a);cap=cap_(X,Y);plage=np.where(co<0,np.maximum(co*.085,-10-1.5*bruit(X/60,Y/60,95)),.05+co*.055+np.maximum(co-22,0)*.12);H=np.where(co<130,np.minimum(H,plage*(1-cap)+np.where(co<-2,-6.,np.minimum(H,1.2+np.maximum(co+2,0)*2.6))*cap),H)
    u,v=po.loc(X,Y);dq=v+po.b+6;qz=np.where(dq<1.5,np.maximum(-7.,po.z+(dq-1.5)*2.1),po.z);w_=quai*s01(-75,-55,dq)*s01(40,20,dq);H=H*(1-w_)+qz*w_
    # la voie qui passe trop bas ou trop haut sous le rail : la terre s'ajuste
    # petites bosses de 20 a 60 cm sur 5 a 15 m, partout sauf dalles et eau
    mi=((bruit(X/13,Y/13,101)-.5)*.62+(bruit(X/7.1,Y/7.1,103)-.5)*.34+(bruit(X/3.4,Y/3.4,105)-.5)*.09)*(.45+.55*s01(-14,6,MOU))*s01(0,14,co)*s01(-1,5,e);H+=mi
    lignes=conforme(H,nivr,e,MOU)
    H=np.clip(H,-14.5,HAUT-4).astype('f4');np.save(T+'H0.npy',H);H.tofile(T+'H0.f32');np.where(e<1,nivr,0).astype('f4').tofile(T+'eau.f32');json.dump(lignes,open(T+'voies.json','w'));np.save(T+'dv.npy',dv);np.savez(T+'champs.npz',NIV=NIV,mo=mo,MOU=MOU,Q=Q,dr=dr,nivr=nivr,e=e.astype('f4'),dv=dv,da=da,co=co,DL=DL,fa=fa.astype('f4'));g=np.hypot(*np.gradient(nd.gaussian_filter(H,1)));k=(co>4)&(mo>-30)&(e>0);print('terre jouable %.2f km2, hauteurs %d a %d m, pentes : plus de 45 deg %.1f %%, plus de 20 deg %.1f %%, plus de 5 deg %.0f %%'%(k.sum()/1e6,H[k].min(),H[k].max(),*(100*(g[k]>v).mean() for v in(1,.36,.09))),'bord du cadre nord',[int(v) for v in H[2,900::240]],'est',[int(v) for v in H[::240,-3]]);print('relief',H.min(),H.max(),round(time.time()-t0),'s');return H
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
            _p=entre('VERTIGE','BONNE-AFFAIRE');a,b=sorted((int(np.hypot(p[:,0]-_p[0],p[:,1]-_p[1]).argmin()),int(np.hypot(p[:,0]+455,p[:,1]+88).argmin())));k=(q[a:b+1]-q[a])/(q[b]-q[a]);z[a:b+1]=z[a]*(1-k)+z[b]*k+8.*np.sin(np.pi*k)**1.3;z=nd.gaussian_filter1d(z,8,mode='nearest');pont[a+4:b-3]=True
        d=np.hypot(p[:,None,0]-RA[None,:,0],p[:,None,1]-RA[None,:,1]);k=d.min(1)
        for i in range(1,n-1):
            if k[i]<4 and k[i]<=k[i-1] and k[i]<k[i+1]:
                zr=RA[d[i].argmin(),2];dz=zr-z[i]
                i_,j_=int(R-p[i,1]),int(p[i,0]+R);dg=zr-float(H[i_-26:i_+27:4,j_-26:j_+27:4].mean())
                if dz>2.6 or (dg>1.4 and dz>-4): h=zr-6.6;z=sous(z,i,h,ds,pm*1.25);m='dessous'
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
