"""elargit.py : apres courbes.py ; chaque route, le rail et la riviere retrouvent leur vraie largeur (la coupe les avait serres) ; ce qui est au bord se pousse. champ_c.npy -> champ_fin.npy"""
import numpy as np,json,time,os,sys
import tisse as TS
from tisse import N,R_,lit
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,gaussian_filter1d,distance_transform_edt
t0=time.time();U=np.load('champ_c.npy');W=json.load(open('etat_31/pret/m2_reseau.json'))['W'];RV=np.array(json.load(open('etat_31/pret/m2_carte.json'))['riviere'])[:,:2]
d=np.r_[0,np.cumsum(np.hypot(*np.diff(RV,axis=0).T))];s=np.arange(0,d[-1]);RV=np.stack([np.interp(s,d,RV[:,c]) for c in(0,1)],1)
VO=[(np.array(w['P'])*[1,-1],w['l']/2+(2.2 if w['rail'] else 1.6),w['nom']) for w in W if len(w['P'])>7]+[(RV,13.,'riviere')]
bl=np.repeat(np.repeat(TS.BLOC>=0,8,0),8,1)[:N,:N];DS=distance_transform_edt(~bl);gi,gj=np.meshgrid(np.arange(N)-R_,np.arange(N)-R_,indexing='ij')
def mesure():
    T=[];F=(1+np.diff(U[...,0],axis=0)[:,:-1])*(1+np.diff(U[...,1],axis=1)[:-1])-np.diff(U[...,0],axis=1)[:-1]*np.diff(U[...,1],axis=0)[:,:-1]
    for p,l,n in VO:
        if n=='riviere': continue
        t=np.gradient(p,axis=0);t/=np.hypot(*t.T)[:,None];m=np.stack([-t[:,1],t[:,0]],1)*(l-1.6);a,b,q=p+m,p-m,p;a=a+lit(U,*a.T);b=b+lit(U,*b.T);q=q+lit(U,*q.T);k=np.hypot(*(q-[165,70]).T)<822;T.append((np.hypot(*(a-b).T)/(2*l-3.2))[k])
    T=np.concatenate(T);print(round(time.time()-t0,1),'s sous 80 %',round(float((T<.8).mean()),3),'sous 60 %',round(float((T<.6).mean()),3),'sous 40 %',round(float((T<.4).mean()),3),'plis',int((F<=0).sum()),flush=True)
PR=[]
for p,l,n in VO:
    fin=l+(24 if n=='riviere' else 17);a=np.clip(np.floor(p.min(0)-fin).astype(int)+R_,0,N-1);b=np.clip(np.ceil(p.max(0)+fin).astype(int)+R_,1,N);o=(slice(a[0],b[0]),slice(a[1],b[1]));P_=np.stack([gi[o].ravel(),gj[o].ravel()],1);e,k=cKDTree(p).query(P_,distance_upper_bound=fin,workers=3);z=np.flatnonzero(np.isfinite(e));i,j=np.unravel_index(z,(b[0]-a[0],b[1]-a[1]));i,j=i+a[0],j+a[1];v=DS[i,j]>0;z,i,j=z[v],i[v],j[v];kk=k[z]
    t=np.gradient(p,axis=0);t=np.stack([gaussian_filter1d(t[:,c],2) for c in(0,1)],1);t/=np.hypot(*t.T)[:,None]+1e-9;r=P_[z]-p[kk];cr=-r[:,0]*t[kk,1]+r[:,1]*t[kk,0];al=(r*t[kk]).sum(1);bout=((kk==0)|(kk==len(p)-1))&(np.abs(al)>1.5);y=np.clip((fin-e[z])/(fin-l),0,1);c=y*y*(3-2*y)*np.clip(DS[i,j]/3,0,1);c[bout]=0;PR.append((p,i,j,kk,cr,al,c.astype('f4'),.02 if n=='riviere' else 30. if n=='RAIL' else 4. if l>4.6 else 1.))
print('pret',round(time.time()-t0,1),'s');mesure()
for tour in range(int(sys.argv[1]) if len(sys.argv)>1 else 3):
    S=np.zeros((N,N),'f4');V=np.zeros((N,N,2),'f4')
    for p,i,j,kk,cr,al,c,pr in PR:
        q=p+lit(U,*p.T);t=np.gradient(q,axis=0);t=np.stack([gaussian_filter1d(t[:,k],3) for k in(0,1)],1);v=np.hypot(*t.T);t/=v[:,None]+1e-9;n=np.stack([-t[:,1],t[:,0]],1);cb=q[kk]+n[kk]*cr[:,None]+t[kk]*(al*np.minimum(v[kk],1))[:,None];x=np.stack([gi[i,j],gj[i,j]],1);dd=cb-(x+U[i,j]);w=c**3*pr;S[i,j]+=w;V[i,j]+=(w*c)[:,None]*dd
    D=V/np.maximum(S,1e-5)[...,None];D[S<1e-5]=0
    for c in(0,1): D[...,c]=gaussian_filter(D[...,c],1.)
    U=(U+D*np.clip(DS/2,0,1)[...,None]).astype('f4')
    li=np.clip(DS/4,0,1).astype('f4')
    for g in range(5):
        a=(1+np.diff(U[...,0],axis=0)[:,:-1])*(1+np.diff(U[...,1],axis=1)[:-1])-np.diff(U[...,0],axis=1)[:-1]*np.diff(U[...,1],axis=0)[:,:-1];m=np.zeros((N,N),'f4');m[:-1,:-1]=a<.05
        if not m.any(): break
        w=np.clip(gaussian_filter(m,3)*6,0,1)*li;o=np.argwhere(w>.02);x0,y0=np.maximum(o.min(0)-12,0);x1,y1=o.max(0)+13;s=(slice(x0,x1),slice(y0,y1))
        for c in(0,1): U[s+(c,)]=U[s+(c,)]*(1-w[s])+gaussian_filter(U[s+(c,)],3)*w[s]
    mesure()
M=np.zeros((N,N),bool)
for p,l,n in VO:
    a=np.round(p).astype(int)+R_;q=int(l+1.5)
    for u in range(-q,q+1):
        for v in range(-q,q+1):
            if u*u+v*v<=q*q: M[np.clip(a[:,0]+u,0,N-1),np.clip(a[:,1]+v,0,N-1)]=1
np.save('voies_masque.npy',M);np.save('champ_fin.npy',U);print('OK')
