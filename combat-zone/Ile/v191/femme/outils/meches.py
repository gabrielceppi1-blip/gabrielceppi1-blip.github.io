"""The hair that shows under the helmet: the cards of n_11, laid close to her head; what the helmet hides or would cut is left out. Writes src/meches.npz."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from femme import *
d=np.load(O+'src/n11.npz',allow_pickle=True); mat=d['mat']; H=tete(); hp,hn,hu,hf=H['Head']; cp,cn,cu,cf,_=casque(); tetem=Surface(hp,hf); cas=Surface(cp,cf); C=np.array([CX,1.715,0.0]); s_=.0102; R=[]
dirs=[]; 
for a in np.arange(0,360,30):
    for e in(-35,-8,18): dirs.append([np.cos(np.radians(e))*np.sin(np.radians(a)),np.sin(np.radians(e)),np.cos(np.radians(e))*np.cos(np.radians(a))])
dirs=np.array(dirs)
for k,m in enumerate(mat):
    if m!='Hairs': continue
    P,N,U,F=(d[f'{k}_{c}'] for c in 'PNUF'); Q=P.copy(); Q[:,0]=CX-(P[:,0]-.45)*s_; Q[:,1]=1.814+(P[:,1]-172.6)*s_; Q[:,2]=-(P[:,2]+13)*s_+.097; N=N*TOUR
    # close to the skin
    dd,nn=tetem.loin(Q); base=Q-nn*dd[:,None]; e=np.clip(dd,.0,None); new=.0012+.42*np.minimum(e,.014)+.10*np.maximum(e-.014,0); Q=base+nn*new[:,None]
    c=Q[F].mean(1); ok=(c[:,2]>-.036)&(c[:,1]<1.752)&(c[:,1]>1.618)&(P[F][:,:,1].min(1)>153.5)&(c[:,2]<.108)&(P[F][:,:,2].min(1)>-14.2)
    for i in np.where(ok)[0]:
        v=c[i]-C; l=np.linalg.norm(v); h=cas.t.ray_cast(Vector(C),Vector(v/l),l+.004)
        if h[0] is not None: ok[i]=False; continue
        n=0
        for q in dirs:
            if q@v<0.15*l: continue
            if cas.t.ray_cast(Vector(c[i]+q*.002),Vector(q),.3)[0] is None: n+=1
        ok[i]=n>=2
    f=F[ok]; 
    if len(f)==0: continue
    u,i=np.unique(f,return_inverse=True); R.append((Q[u],N[u],U[u],np.asarray(i).reshape(-1,3))); dis(k,len(F),'->',len(f))
at=0; A=[[],[],[],[]]
for p,n,u,f in R: [a.append(b) for a,b in zip(A,(p,n,u,f+at))]; at+=len(p)
P,N,U,F=(np.concatenate(a) for a in A); np.savez(O+'src/meches.npz',P=P,N=N,U=U,F=F); dis('meches',len(F),P.min(0).round(3),P.max(0).round(3))
T1=S+'bases/m_1/textures/'; T8=S+'bases/m_18/textures/Material.009_'; c=np.array([CX,0,0])
ecrit(O+'src/ch.gltf',[dict(nom='tete',P=hp-c,N=hn,U=hu,F=hf,c=T1+'Head_diffuse.jpeg',n=T1+'Head_normal.jpeg',r=O+'src/tete_r.png'),dict(nom='casque',P=cp-c,N=cn,U=cu,F=cf,c=T8+'baseColor.png',n=T8+'normal.png'),dict(nom='meches',P=P-c,N=N,U=U,F=F,c=S+'bases/n_11/textures/Hairs_baseColor.png',alpha='MASK',seuil=.35,rug=.5)])
