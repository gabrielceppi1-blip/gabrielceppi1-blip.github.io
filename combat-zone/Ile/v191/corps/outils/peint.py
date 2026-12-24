"""The pictures of the three outfits of the man, from the 4096 pictures of the base: python peint.py soldat|soldat2|raid|relief
Our own cloths (camouflage made of noise in space: it goes on across the seams), folds and wear read in the relief of the base."""
import sys,os; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
import numpy as np, scipy.ndimage as nd, time
from PIL import Image
from parts import *
Image.MAX_IMAGE_PIXELS=None; T='/tmp/claude-0/s/676820219990/scratchpad/v191/bases/m_10/textures/'; O='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/sortie/'; F_='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/f/'; t0=time.time(); N=4096
def dis(*a): print('%3.0f s'%(time.time()-t0),*a,flush=True)
def L(n): return np.asarray(Image.open(T+n+'.png').convert('RGB')).astype(np.float32)
def carte(n=2048):
    """For each dot of the two pages: the part, the place in space (metres, the rest of the base), how hidden it is."""
    f=O+'carte_homme.npz'
    if os.path.exists(f): d=np.load(f); return d['id'],d['pos'],d['ao']
    V,F0,F1,NM,PAR,H,part,_=lit(); Id=np.full((2,n,n),-1,np.int8); Po=np.zeros((2,n,n,3),np.float32); Ao=np.ones((2,n,n),np.float32)
    for pg,F in((0,F0),(1,F1)):
        U=V[F][:,:,6:8]*n; lo=np.floor(U.min(1)-1).astype(int).clip(0,n-1); hi=np.ceil(U.max(1)+1).astype(int).clip(0,n-1); D=(U[:,1,0]-U[:,0,0])*(U[:,2,1]-U[:,0,1])-(U[:,2,0]-U[:,0,0])*(U[:,1,1]-U[:,0,1]); P=V[F][:,:,:3]; A=V[F][:,:,17]; pt=part[F[:,0]]
        for t in np.where(abs(D)>1e-7)[0]:
            x0,y0=lo[t]; x1,y1=hi[t]; u=U[t]; gx=np.arange(x0,x1+1)+.5; gy=(np.arange(y0,y1+1)+.5)[:,None]; b1=((gx-u[0,0])*(u[2,1]-u[0,1])-(u[2,0]-u[0,0])*(gy-u[0,1]))/D[t]; b2=((u[1,0]-u[0,0])*(gy-u[0,1])-(gx-u[0,0])*(u[1,1]-u[0,1]))/D[t]; b0=1-b1-b2; e=-.6/max(1,abs(D[t])**.5); m=(b0>=e)&(b1>=e)&(b2>=e)
            if m.any(): s=(pg,slice(y0,y1+1),slice(x0,x1+1)); Id[s][m]=pt[t]; Po[s][m]=(b0[...,None]*P[t,0]+b1[...,None]*P[t,1]+b2[...,None]*P[t,2])[m]; Ao[s][m]=(b0*A[t,0]+b1*A[t,1]+b2*A[t,2])[m]
        ix=nd.distance_transform_edt(Id[pg]<0,return_distances=False,return_indices=True); Id[pg]=Id[pg][ix[0],ix[1]]; Po[pg]=Po[pg][ix[0],ix[1]]; Ao[pg]=nd.gaussian_filter(Ao[pg][ix[0],ix[1]],1.5); dis('carte',pg)
    np.savez(f,id=Id,pos=Po,ao=Ao); return Id,Po,Ao
def grand(a): return np.asarray(Image.fromarray(a).resize((N,N),Image.BICUBIC if a.dtype!=np.int8 else Image.NEAREST))
def bruit3(P,f,g,oct=1,amp=.5):
    """Soft noise in space, 0..1. P: n x 3."""
    r=np.random.default_rng(g); R=r.random((32,32,32),dtype=np.float32); s=0;t=0;k=1.
    for o in range(oct):
        Q=P*f*2**o+o*7.3; i=np.floor(Q).astype(np.int32); q=Q-i; q=q*q*(3-2*q); i&=31; j=(i+1)&31; X,Y,Z=q.T; L_=lambda a,b,c:R[a,b,c]
        a=L_(i[:,0],i[:,1],i[:,2])*(1-X)+L_(j[:,0],i[:,1],i[:,2])*X; b=L_(i[:,0],j[:,1],i[:,2])*(1-X)+L_(j[:,0],j[:,1],i[:,2])*X; c=L_(i[:,0],i[:,1],j[:,2])*(1-X)+L_(j[:,0],i[:,1],j[:,2])*X; d=L_(i[:,0],j[:,1],j[:,2])*(1-X)+L_(j[:,0],j[:,1],j[:,2])*X
        s=s+k*((a*(1-Y)+b*Y)*(1-Z)+(c*(1-Y)+d*Y)*Z); t+=k; k*=amp
    return s/t
def monte(b): return np.asarray(Image.fromarray(b.astype(np.float32),'F').resize((N,N),Image.BICUBIC))
def camo(P,cols,seuils,g,f=(8.5,17),etire=(1,1.55,1)):
    """Shapes over shapes, each colour its own noise; small breaks at the edges, as printed cloth has. P: 1024 x 1024 x 3; the soft noises are made small, the edges are cut large."""
    n=P.shape[0]; P=P.reshape(-1,3)*np.array(etire,np.float32); P=P+(np.stack([bruit3(P,30,g+50+k,1) for k in range(3)],1)-.5)*.030; o=np.zeros((N,N,3),np.float32); o[:]=cols[0]
    for i,(c,s) in enumerate(zip(cols[1:],seuils)): m=np.clip((monte(bruit3(P+i*3.1,f[i%len(f)],g+i,3,.55).reshape(n,n))-s)*70,0,1)[...,None]; o=o*(1-m)+np.array(c,np.float32)*m
    return o
def plis(pg,src):
    """Hollows and ridges read in the relief: + on a ridge, - in a fold. Once for the three outfits."""
    f=O+f'plis_{pg}.npy'
    if not os.path.exists(f):
        n=np.asarray(Image.open(T+src+'_normal.png').convert('RGB').resize((2048,2048),Image.BOX)).astype(np.float32); x=n[...,0]/127.5-1; y=n[...,1]/127.5-1; o=0
        for s,k in((.8,.30),(2.5,.45),(7,.65),(17,.5)): l=np.gradient(nd.gaussian_filter(x,s),axis=1)-np.gradient(nd.gaussian_filter(y,s),axis=0); o=o+k*np.tanh(l/(1.7*np.percentile(abs(l[::4,::4]),88)+1e-6))
        np.save(f,o.astype(np.float32))
    return monte(np.load(f))
LU=np.array([.3,.59,.11],np.float32); VISAGE={'raid','brique','ocre'}; CLE={'sable':'soldat2'}; PLUS={'foret','nuit','neige','brique','acier','ocre'}  # the bare face stands where the goggles were
# The three outfits: cloth (colours, from the ground up), then the tone of each part: colour, how much of the drawing of the base stays (0..1), wear on the ridges.
TENUE={
 'soldat':dict(tissu=dict(cols=[(60,63,69),(48,51,57),(75,78,83),(38,40,45)],s=(.52,.60,.62),g=11),gilet=((52,53,56),.55,.30),gants=((50,51,54),.5,.35),bottes=((52,50,48),.55,.35),casque=((60,63,67),.55,.35),jumelles=((58,59,62),.6,.45),cagoule=((42,43,46),.6,.2),micro=((55,56,59),.55,.3)),
 'soldat2':dict(tissu=dict(cols=[(118,112,84),(84,88,58),(96,76,54),(146,136,103),(52,50,38)],s=(.50,.575,.60,.635),g=23),gilet=((92,88,66),.55,.30),gants=((92,82,62),.55,.3),bottes=((128,104,76),.75,.3),casque=((88,88,66),.6,.35),jumelles=((62,61,56),.6,.45),cagoule=((62,60,50),.6,.2),micro=((84,78,60),.6,.3)),
 'sable':dict(tissu=dict(cols=[(138,124,92),(100,98,68),(112,88,62),(160,146,112),(66,58,42)],s=(.50,.575,.60,.635),g=23),gilet=((108,98,72),.55,.30),gants=((100,86,62),.55,.3),bottes=((128,104,76),.75,.3),casque=((112,102,78),.6,.35),jumelles=((62,61,56),.6,.45),cagoule=((78,70,54),.6,.2),micro=((94,84,64),.6,.3)),
 'foret':dict(tissu=dict(cols=[(74,80,52),(48,56,34),(72,54,38),(104,104,72),(28,28,20)],s=(.48,.56,.60,.62),g=61),gilet=((62,66,46),.55,.30),gants=((54,52,42),.55,.3),bottes=((66,53,40),.7,.3),casque=((62,68,48),.6,.35),jumelles=((50,50,44),.6,.45),cagoule=((44,46,36),.6,.2),micro=((56,56,44),.6,.3)),
 'nuit':dict(tissu=dict(cols=[(38,46,64),(28,34,50),(50,58,76),(20,24,34)],s=(.52,.60,.62),g=71),gilet=((36,40,50),.55,.30),gants=((32,34,40),.5,.35),bottes=((32,32,34),.55,.35),casque=((40,46,60),.55,.35),jumelles=((42,44,48),.6,.45),cagoule=((28,32,42),.6,.2),micro=((40,44,52),.55,.3)),
 'neige':dict(tissu=dict(cols=[(206,208,206),(168,174,176),(226,228,226),(128,134,136),(92,96,96)],s=(.52,.56,.63,.665),g=83),gilet=((172,172,164),.5,.22),gants=((96,96,94),.55,.3),bottes=((124,116,102),.7,.3),casque=((196,198,194),.45,.2),jumelles=((74,76,76),.6,.45),cagoule=((186,188,186),.5,.15),micro=((146,146,140),.5,.25)),
 'brique':dict(tissu=dict(cols=[(108,64,48),(90,51,40),(126,80,60)],s=(.56,.63),g=37,uni=.55),gilet=((56,50,46),.55,.35),gants=((50,44,40),.55,.3),bottes=((82,62,46),.7,.3),casque=((76,62,52),.6,.4),jumelles=((52,50,48),.6,.45),cagoule=((44,40,38),.6,.2),micro=((60,54,48),.6,.3)),
 'acier':dict(tissu=dict(cols=[(112,114,116),(84,86,90),(138,140,140),(54,56,60)],s=(.50,.58,.62),g=97),gilet=((74,76,80),.55,.30),gants=((54,56,58),.5,.35),bottes=((58,56,54),.55,.35),casque=((104,106,108),.5,.35),jumelles=((50,52,54),.6,.45),cagoule=((62,64,66),.6,.2),micro=((80,82,84),.55,.3)),
 'ocre':dict(tissu=dict(cols=[(152,128,90),(132,108,74),(168,146,108)],s=(.56,.63),g=43,uni=.45),gilet=((112,95,68),.55,.35),gants=((94,78,56),.55,.3),bottes=((120,94,64),.7,.3),casque=((128,111,82),.6,.4),jumelles=((58,56,52),.6,.45),cagoule=((70,62,50),.6,.2),micro=((92,80,60),.6,.3)),
 'raid':dict(tissu=dict(cols=[(86,90,74),(74,78,64),(98,100,84)],s=(.56,.63),g=37,uni=.55),gilet=((58,60,50),.55,.35),gants=((52,52,46),.55,.3),bottes=((92,76,58),.7,.3),casque=((76,80,64),.65,.4),jumelles=((56,56,52),.6,.45),cagoule=((44,45,42),.6,.2),micro=((62,62,54),.6,.3))}
def tenue(nom):
    Id,Po,Ao=carte(); D=TENUE[nom]; vis=nom in VISAGE; plus=nom in PLUS; nom=CLE.get(nom,nom)
    for pg,(page,src) in enumerate((('a','Body.001'),('b','HeadGear.001'))):
        c=L(src+'_baseColor'); pl=plis(pg,src); i4=grand(Id[pg]); P1=Po[pg][::2,::2]; ao=grand(Ao[pg]); g=c@LU; o=c.copy(); dis(nom,page,'lu')
        for p,k in enumerate(NOMS):
            m=i4==p
            if not m.any() or k in('peau','yeux'): continue
            if k=='tissu':
                d=D['tissu']; b=camo(P1,d['cols'],d['s'],d['g'])[m]
                if d.get('uni'): b=b*(1-d['uni'])+np.array(d['cols'][0],np.float32)*d['uni']
                usure=.86+.28*monte(bruit3(P1.reshape(-1,3),5,g=5,oct=3).reshape(1024,1024))[m]; y,x=np.nonzero(m); arm=1+.045*np.sin((x+y)*np.pi/2.0)*((y//2)%2*2-1); q=b*(usure*arm*(1+.24*np.clip(pl[m],-1.3,1.2)))[:,None]
            else:
                col,garde,us=D[k]; md=np.median(g[m]); r=np.clip((g[m]+3)/(md+3),.25,3.2)**(garde if md<60 else garde*.9); w=np.clip(pl[m],-1.3,1.4); q=np.array(col,np.float32)*(r*(1+.20*w))[:,None]; q=q+np.clip(w-.55,0,1)[:,None]*us*26
            o[m]=q*(.62+.38*ao[m])[:,None]
        # No word, no sign of the maker.
        if page=='b':
            for x0,y0,x1,y1 in((.540,.460,.569,.494),(.664,.688,.712,.748)): s=(slice(int(y0*N),int(y1*N)),slice(int(x0*N),int(x1*N))); o[s]=np.median(o[s].reshape(-1,3),0)
            m=i4==NOMS.index('jumelles'); viol=m&(c[...,2]>c[...,0]*1.25)&(c[...,2]>60); o[viol]=np.array([26,30,44])+(g[viol]/255*40)[:,None]
        if page=='b' and vis: from tete import image; o[2048:,:2048]=image()[0]
        o=np.clip(o,0,255); im=Image.fromarray(o.astype('u1')); (im.resize((2048,2048),Image.LANCZOS) if plus and page=='b' else im).save(F_+f'heros_{nom}_{page}_c.x.webp',quality=84 if plus else 88,method=3); del o,c; os.replace(F_+f'heros_{nom}_{page}_c.x.webp',F_+f'heros_{nom}_{page}_c.webp'); im.resize((2048,2048),Image.LANCZOS).save(O+f'match_{nom}_{page}.png',compress_level=1); dis(nom,page,'ecrit %.1f Mo'%(os.path.getsize(F_+f'heros_{nom}_{page}_c.webp')/1e6))
def relief_nu(nom):
    """The page of the head for a bare face; the one of the body is the common one."""
    from tete import image; _,no,ru=image(); n=np.asarray(Image.open(F_+'heros_homme_b_n.webp').convert('RGB')).copy(); r=np.asarray(Image.open(F_+'heros_homme_b_r.webp').convert('RGB')).copy(); n[2048:,:2048]=no; e=np.asarray(Image.fromarray(ru).resize((1024,1024),Image.LANCZOS)); r[1024:,:1024]=np.dstack([np.full_like(e,255),e,np.zeros_like(e)]); n=Image.fromarray(n); n.save(F_+f'heros_{nom}_b_n.x.webp',quality=86,method=3); os.replace(F_+f'heros_{nom}_b_n.x.webp',F_+f'heros_{nom}_b_n.webp'); Image.fromarray(r).save(F_+f'heros_{nom}_b_r.x.webp',quality=82,method=3); os.replace(F_+f'heros_{nom}_b_r.x.webp',F_+f'heros_{nom}_b_r.webp')
    m=np.asarray(Image.open(F_+'p_homme_n.webp').convert('RGB')).copy(); a=np.asarray(n.resize((2048,2048),Image.LANCZOS)).copy(); a[...,2]=r[...,1]; m[:,2048:]=a; Image.fromarray(m).save(F_+f'p_{nom}_n.x.webp',quality=84,method=4); os.replace(F_+f'p_{nom}_n.x.webp',F_+f'p_{nom}_n.webp'); dis('relief nu',nom)
def relief():
    """The same for everybody: relief, roughness and metal; for the match, both in one picture."""
    M=[]
    for page,src in(('a','Body.001'),('b','HeadGear.001')):
        n=Image.open(T+src+'_normal.png').convert('RGB'); r=np.asarray(Image.open(T+src+'_metallicRoughness.png').convert('RGB')).copy()
        if page=='a': r[...,2]=0
        r[...,0]=255
        if page=='b':
            for x0,y0,x1,y1 in((.540,.460,.569,.494),(.664,.688,.712,.748)): s=(slice(int(y0*N),int(y1*N)),slice(int(x0*N),int(x1*N))); a=np.asarray(n).copy(); a[s]=(128,128,255); n=Image.fromarray(a)
        n.save(F_+f'heros_homme_{page}_n.webp',quality=86,method=3); Image.fromarray(r).resize((2048,2048),Image.LANCZOS).save(F_+f'heros_homme_{page}_r.webp',quality=82,method=3); a=np.asarray(n.resize((2048,2048),Image.LANCZOS)).copy(); a[...,2]=np.asarray(Image.fromarray(r[...,1]).resize((2048,2048),Image.LANCZOS)); M.append(a); dis('relief',page,'%.1f Mo'%(os.path.getsize(F_+f'heros_homme_{page}_n.webp')/1e6),'%.1f Mo'%(os.path.getsize(F_+f'heros_homme_{page}_r.webp')/1e6))
    Image.fromarray(np.hstack(M)).save(F_+'p_homme_n.webp',quality=84,method=4); dis('p_homme_n %.1f Mo'%(os.path.getsize(F_+'p_homme_n.webp')/1e6))
if __name__=='__main__':
    for a in sys.argv[1:]: relief() if a=='relief' else relief_nu(a[3:]) if a.startswith('nu:') else tenue(a)
