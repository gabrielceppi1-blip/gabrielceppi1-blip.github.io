"""relief.py : pose les trois montagnes. monte(HF,K,bs,W) change le sol (metres) et ses 12 couches, sur place. Le relief et les sentiers viennent de relief.npz (fabrique.py)."""
import os,json,numpy as np
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,map_coordinates as mc,gaussian_filter1d as g1
ICI=os.path.dirname(os.path.abspath(__file__))+'/';LARGE,PMAX=1.25,.23
def bruit(sh,l,seed): f=gf(np.random.default_rng(seed).standard_normal(sh),l);return f/f.std()
def hauteurs(Z,a,d,P,hs):
    """le profil du sentier : le terrain lisse, jamais plus de 24,5 %"""
    h=g1(mc(gf(Z,1.5),[d-P[:,1],P[:,0]-a],order=1,mode='nearest'),5,mode='nearest');h[-6:]=hs;ds=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];D=abs(ds[:,None]-ds[None])*PMAX;h=.5*((h[None]+D).min(1)+(h[None]-D).max(1));return g1(h,2,mode='nearest'),ds
def taille(Z,a,d,P,h,fort):
    """creuse et remblaie le sentier : plat sur 2,5 m, talus nets de chaque cote"""
    n,k=Z.shape;up=np.full((n,k),1e9);lo=np.full((n,k),-1e9);pr=np.full((n,k),1e9);hp=np.zeros((n,k))
    for (x,y),z in zip(P,h):
        i,j=d-y,x-a;i0,i1,j0,j1=max(0,int(i)-14),min(n,int(i)+15),max(0,int(j)-14),min(k,int(j)+15)
        if i1<=i0 or j1<=j0: continue
        g=np.hypot(*np.mgrid[i0-i:i1-i-.001,j0-j:j1-j-.001]);s=np.s_[i0:i1,j0:j1];e=(g-LARGE).clip(0);up[s]=np.minimum(up[s],z+e*fort+(g>12)*99);lo[s]=np.maximum(lo[s],z-e*.95-(g>12)*99);m=g<pr[s];pr[s]=np.where(m,g,pr[s]);hp[s]=np.where(m,z,hp[s])
    Z2=np.minimum(np.maximum(Z,lo),up);t=((pr-LARGE)/.9).clip(0,1);return Z2*t+hp*(1-t),pr
def loin(m,s,g=70):
    y0,x0=max(0,s[0].start-g),max(0,s[1].start-g);return edt(~m[y0:s[0].stop+g,x0:s[1].stop+g])[s[0].start-y0:s[0].stop-y0,s[1].start-x0:s[1].stop-x0]
def voies(W,sh):
    m=np.zeros(sh,bool)
    for w in W:
        p=np.array(w['P']);i,j=np.round(p[:,1]+1280).astype(int),np.round(p[:,0]+1280).astype(int);r=int(np.ceil(w['l']/2))
        for u in range(-r,r+1):
            for v in range(-r,r+1):
                if u*u+v*v<=(w['l']/2)**2: m[(i+u).clip(0,sh[0]-1),(j+v).clip(0,sh[1]-1)]=1
    return m
def monte(HF,K,bs,W):
    z=np.load(ICI+'relief.npz');RT=voies(W,HF.shape);inf={}
    for q,n in enumerate(('grande','douce','chalet')):
        a,b,c,d=[int(v) for v in z[n+'_c']];s=np.s_[1280-d:1280-c+1,a+1280:b+1281];H0=HF[s].copy();R=z[n+'_R'].astype('f8');dv,dl=loin(RT,s),loin(bs,s);g=np.minimum((dv-13.5)/3,(dl-9.5)/3).clip(0,1);R*=g;Z=H0+R;x,y,hs=z[n+'_s'];P=z[n+'_P'].astype('f8')
        h,ds=hauteurs(Z,a,d,P,hs);Z2,pr=taille(Z,a,d,P,h,1.9);e=np.minimum((dv-12)/3,(dl-1)/3).clip(0,1);Z=Z*(1-e)+Z2*e;HF[s]=Z;inf[n]=dict(P=P,h=mc(Z,[d-P[:,1],P[:,0]-a],order=1),s=(float(x),float(y),float(hs)),cadre=(a,b,c,d))
        # couches : roche sur les parois, eboulis dessous, herbe sur les replats, sous-bois a mi-pente, terre et gravier sur le sentier
        f=(R/2.5).clip(0,1)*g;f=np.maximum(f,(pr<5)*e);sl=np.hypot(*np.gradient(gf(Z,1.1)));n1,n2,n3=[(.5+.28*bruit(Z.shape,l,51+q*7+i)).clip(0,1) for i,l in enumerate((2.2,6,13))];A=z[n+'_A'];k=[K[i][s].astype('f8') for i in range(12)]
        ro=((sl-.66+.16*(n2-.5))/.26).clip(0,1);eb=((sl-.42)/.14).clip(0,1)*(1-ro)*(gf(ro,5)*2.2).clip(0,1);cr=((Z-gf(Z,7))/2.2).clip(0,1);hb=(1-ro)*(1-.75*eb)*(1-.35*cr*n1);ra=((A-5.2)/1.6).clip(0,1)*(sl>.25)
        N={2:235*ro+130*eb*n1+70*cr*(n1>.55),8:hb*(150+70*n3)*(1-.35*ra),0:(60+130*n1)*(.55*ro+.8*eb+.5*ra+.35*cr).clip(0,1),11:190*eb*(.45+.55*n1)+60*ra*n2,5:(110*(n3>.45)*(1-ro)*(sl>.18)*n2),9:k[9]*(1-ro*.4),10:k[10]*(1-f)}
        for i,v in N.items(): k[i]=k[i]*(1-f)+v*f
        t=((LARGE+.55-pr+.5*(n1-.5))/.8).clip(0,1)*(dv>.6)*(dl>-1);u=((LARGE+2.2-pr)/1.8).clip(0,1)*e
        k[8]=k[8]*(1-t*.92)*(1-.3*u);k[0]=np.maximum(k[0]*(1-t),t*(120+80*n1));k[11]=np.maximum(k[11]*(1-t),t*(70+110*n2));k[2]*=1-t;k[5]*=1-t;k[9]*=1-.8*t
        for i in (0,2,5,8,9,10,11): K[i][s]=k[i].clip(0,255).astype('u1')
    return inf
