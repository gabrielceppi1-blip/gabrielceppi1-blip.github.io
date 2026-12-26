"""The bare head (Devgru_1, britdawgmasterfunk) on the man: same eyes, same size of skull. ajoute(V,F1,part,NM): what is added to the page of the head. Its picture takes the place of the goggles in that page (u 0..0.5, v 0.5..1)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
import numpy as np, scipy.ndimage as nd, os
from PIL import Image
from gltf4 import *
from parts import *
SRC='/tmp/claude-0/s/676820219990/scratchpad/v191/bases/m_243/'
def tete():
    g=G(SRC+'scene.gltf'); who={n['mesh']:g.monde(i) for i,n in enumerate(g.j['nodes']) if 'mesh' in n}; R={}
    for k,(m,d,f) in enumerate(g.prims()):
        if m in('characterface1','blue_eye'): W=who[k]; N=d['NORMAL']@np.linalg.inv(W[:3,:3]); R[m]=(d['POSITION']@W[:3,:3].T+W[:3,3],N/np.linalg.norm(N,axis=1)[:,None],d['TEXCOORD_0'],f)
    return R
E_=1.14; C0=np.array([.0255,1.6885,-.0725])  # between the eyes of the man
def place(P,e0):
    """From the head as it comes to the man (it looks the other way)."""
    return (P-e0)*[-1,1,-1]*E_+C0
def ajoute(V,F1,part):
    R=tete(); P,N,U,f=R['characterface1']; e=R['blue_eye'][0]; ce=np.array([0,(e[:,1].min()+e[:,1].max())/2,(e[:,2].min()+e[:,2].max())/2]); r=(e[:,1].max()-e[:,1].min())/2*E_; ex=(e[:,0].max()-(e[:,1].max()-e[:,1].min())/2)*E_
    # the mouth is shut: what is inside stays out of sight
    Q=place(P,ce); M=N*[-1,1,-1]; n=len(Q); X=np.zeros((n,V.shape[1])); X[:,:3]=Q; X[:,3:6]=M; u=U%1.0000001; X[:,6]=u[:,0]*.5; X[:,7]=.5+u[:,1]*.5; X[:,16]=1
    from scipy.spatial import cKDTree
    q=np.where(part==6)[0]; i=cKDTree(V[q,:3]).query(Q)[1]; X[:,8:16]=V[q[i],8:16]
    # shade of the hollows, by the cloth and the helmet around
    import bpy; from mathutils.bvhtree import BVHTree; from mathutils import Vector
    F0=np.load(SO+'brut_raid.npz')['F0']; G_=np.vstack([F0,F1[np.isin(part[F1[:,0]],[4,7])]]); A=np.vstack([V[:,:3],Q]); T=BVHTree.FromPolygons(A.tolist(),np.vstack([G_,f+len(V)]).tolist()); d=np.random.default_rng(3).normal(size=(30,3)); d/=np.linalg.norm(d,axis=1)[:,None]; ao=np.ones(n)
    for k in range(n):
        w=d+M[k]*1.02; w/=np.linalg.norm(w,axis=1)[:,None]; s=Vector(Q[k]+M[k]*.003); h=0
        for z in w:
            t=T.ray_cast(s,Vector(z),.12)[3]
            if t is not None: h+=1-t/.12*.8
        ao[k]=1-h/len(w)
    X[:,17]=np.clip(ao*1.2,.25,1)
    # the eyes of the man, at the size of these lids
    V=V.copy(); oe=[]
    for s in(-1,1):
        q=np.where((part==9)&((V[:,0]-C0[0])*s>0))[0]; r0=(V[q,1].max()-V[q,1].min())/2; c=np.array([V[q,0].mean(),(V[q,1].max()+V[q,1].min())/2,V[q,2].min()+r0]); V[q,:3]=(V[q,:3]-c)*(r*1.0/r0)+[C0[0]+s*ex,C0[1],C0[2]]; V[q,17]=np.maximum(V[q,17],.8); oe.append((c.round(3),round(float(r0),4)))
    print('  tête',Q.min(0).round(3),Q.max(0).round(3),'oeil',round(float(r),4),round(float(ex),4),oe)
    # the neck goes straight down into the collar: no shoulders of its own
    k=(Q[:,1]>1.548)&(Q[:,1]<1.572); cx,cz=(np.percentile(Q[k,0],2)+np.percentile(Q[k,0],98))/2,(np.percentile(Q[k,2],2)+np.percentile(Q[k,2],98))/2; an=lambda q:((np.arctan2(q[:,2]-cz,q[:,0]-cx)/(2*np.pi)+1)%1*24).astype(int)%24; ra=np.hypot(Q[:,0]-cx,Q[:,2]-cz); r0=np.array([np.median(ra[k][an(Q[k])==j]) if (an(Q[k])==j).any() else np.nan for j in range(24)]); r0=np.where(np.isnan(r0),np.nanmedian(r0),r0); r0=nd.gaussian_filter1d(np.minimum(r0,np.median(r0)*1.25),1,mode='wrap'); l=Q[:,1]<1.552; g=np.where(l,np.minimum(1,r0[an(Q)]/np.maximum(ra,1e-6)),1); X[:,0]=cx+(Q[:,0]-cx)*g; X[:,2]=cz+(Q[:,2]-cz)*g; f=f[~(Q[f][:,:,1]<1.452).any(1)]; print('  cou',round(float(cx),3),round(float(cz),3),r0.round(3).tolist()[::4])
    return np.vstack([V,X]),np.vstack([F1,f+len(V)]),np.concatenate([part,np.full(n,8)])
def image(n=2048):
    """Colour, relief and roughness of the head: brows, stubble, cropped hair, lips, pores. n: size in the page of 4096."""
    R=tete(); P,N,U,f=R['characterface1']; e=R['blue_eye'][0]; ce=np.array([0,(e[:,1].min()+e[:,1].max())/2,(e[:,2].min()+e[:,2].max())/2]); Q=(place(P,ce)-C0); m=1024; u=(U%1.0000001)*m; pos=np.full((m,m,3),np.nan,np.float32)
    for t in f:
        x=u[t,0];y=u[t,1]; x0,x1=int(max(0,x.min()-1)),int(min(m-1,x.max()+1)); y0,y1=int(max(0,y.min()-1)),int(min(m-1,y.max()+1)); D=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
        if abs(D)<1e-9: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); b1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/D; b2=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/D; b0=1-b1-b2; k=(b0>=-.02)&(b1>=-.02)&(b2>=-.02); pos[y0:y1+1,x0:x1+1][k]=(b0[...,None]*Q[t[0]]+b1[...,None]*Q[t[1]]+b2[...,None]*Q[t[2]])[k]
    vide=np.isnan(pos[...,0]); ix=nd.distance_transform_edt(vide,return_distances=False,return_indices=True); pos=pos[ix[0],ix[1]]; X,Y,Z=(np.asarray(Image.fromarray(pos[...,k],'F').resize((n,n),Image.BICUBIC)) for k in range(3))
    c=np.asarray(Image.open(SRC+'textures/characterface1_baseColor.png').convert('RGB'))[ix[0],ix[1]]; c=np.asarray(Image.fromarray(c).resize((n,n),Image.BICUBIC)).astype(np.float32); no=np.asarray(Image.open(SRC+'textures/characterface1_normal.png').convert('RGB'))[ix[0],ix[1]]; no=np.asarray(Image.fromarray(no).resize((n,n),Image.BICUBIC)).astype(np.float32)
    r=np.random.default_rng(8); gr=r.normal(size=(n,n)).astype(np.float32); poil=nd.gaussian_filter(gr,(.55,.55)); poil=np.clip((poil/poil.std()-.55)*1.1,0,1); fil=nd.gaussian_filter1d(nd.gaussian_filter(r.normal(size=(n,n)).astype(np.float32),.6),3.2,axis=1); fil=np.clip(fil/fil.std()*.9+.35,0,1); sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); tache=nd.gaussian_filter(r.normal(size=(n,n)).astype(np.float32),26); tache/=tache.std()
    c*=(1+.030*tache)[...,None]; c*=np.array([.93,.885,.86],np.float32)  # less pink, weathered
    devant=sm(-Z,-.045,-.005); ax=abs(X)
    # cheeks, nose and brow touched by the sun; under the eyes a little darker
    joue=np.exp(-((ax-.043)/.020)**2-((Y+.034)/.020)**2)*devant+np.exp(-(X/.013)**2-((Y+.030)/.014)**2)*devant*.9; c+=joue[...,None]*np.array([10,-6,-7]); cerne=np.exp(-((ax-.033)/.017)**2-((Y+.017)/.007)**2)*devant; c*=1-cerne[...,None]*np.array([.13,.17,.13])
    # brows: an arch above each eye, hair by hair
    ys=.0225+.0055*np.sin(np.clip((ax-.012)/.044,0,1)*np.pi*.72)-.004*np.clip((ax-.040)/.016,0,1); ep=.0050*(1-.62*sm(ax,.032,.058)); s=np.clip(1-abs(Y-ys)/ep,0,1)**.7*sm(ax,.0095,.0145)*(1-sm(ax,.052,.060))*devant; k=np.clip(s*(.35+1.0*fil),0,1)[...,None]*.86; c=c*(1-k)+np.array([50,36,28],np.float32)*k
    # stubble: jaw, chin, over the lip; cropped hair on the sides
    bouche=np.exp(-(X/.027)**2-((Y+.0745)/.0085)**2); bas=(1-sm(Y,-.062,-.047))*sm(Y,-.150,-.118); cote=(1-sm(Y,-.050,-.022))*sm(ax,.052,.066)*sm(Y,-.150,-.118); b=np.clip(np.maximum(bas,cote)*(1-.9*bouche)*sm(-Z,-.075,-.03),0,1); c=c*(1-b[...,None]*np.array([.19,.155,.12]))-(b*poil)[...,None]*np.array([44,40,34])
    # lips
    lev=np.exp(-(X/.024)**4-((Y+.0745)/.0062)**2)*devant; c=c*(1-lev[...,None]*np.array([.10,.24,.22])); fente=np.exp(-(X/.026)**4-((Y+.0745)/.0013)**2)*devant; c*=1-.55*fente[...,None]
    c+=gr[...,None]*2.2
    # pores and hair in the relief
    h=nd.gaussian_filter(r.normal(size=(n,n)).astype(np.float32),1.1); h=h/h.std()*.35+b*poil*1.1+s*fil*1.6; gy,gx=np.gradient(h); no[...,0]=np.clip((no[...,0]-128)*1.5+128-gx*13,0,255); no[...,1]=np.clip((no[...,1]-128)*1.5+128+gy*13,0,255); no[...,2]=255*np.sqrt(np.clip(1-((no[...,0]/127.5-1)**2+(no[...,1]/127.5-1)**2),.05,1))*.5+127.5
    ru=np.clip(128+14*tache*.4+26*b-22*np.exp(-(X/.016)**2-((Y+.02)/.05)**2)*devant-30*lev,70,190)
    return np.clip(c,0,255).astype('u1'),np.clip(no,0,255).astype('u1'),ru.astype('u1')
if __name__=='__main__':
    c,n_,ru=image(); Image.fromarray(np.hstack([c,n_])).resize((2000,1000)).save('/tmp/claude-0/s/676820219990/scratchpad/v191/corps/vues/face.jpg',quality=88)
