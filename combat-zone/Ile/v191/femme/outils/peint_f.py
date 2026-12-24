"""python peint_f.py <n> [carte] [relief] [couleur]: the pictures of the woman. Relief and roughness once; our own cloths, painted in space so that a pattern goes on across the seams; folds and wear are read in the relief."""
import sys,os,time,json; S='/tmp/claude-0/s/676820219990/scratchpad/v191/'; O=S+'femme/'
import numpy as np, scipy.ndimage as nd
from PIL import Image
Image.MAX_IMAGE_PIXELS=None; t0=time.time(); N=4096; A=sys.argv[2:]; NOM=sys.argv[1]; F_=O+'f/'
dis=lambda *a:print('%3.0f s'%(time.time()-t0),*a,flush=True)
T10=S+'bases/m_10/textures/Body.001_'; T18=S+'bases/m_18/textures/'; T1=S+'bases/m_1/textures/'
CASES={2:('b',2048,2048,2048),18:('b',2048,0,2048),'Head':('b',0,0,2048),'cheveux':('b',0,2048,1024),'Eye':('b',1024,2048,512),'cils':('b',1536,2048,64),'chignon':('b',1024,2560,512),22:('a',2040,1270,1200),5:('a',1720,2480,1000),6:('a',2730,2480,520),4:('a',2730,3010,520),7:('a',1720,3490,590),16:('a',2320,3490,590)}
MAT={2:'platecarrier',18:'Material.009',22:'Material.011',5:'magpouch2',4:'mag_pouch1',6:'Material.004',7:'Material.005',16:'Material.008'}
im=lambda f,q=None,m='RGB':(lambda i:i if q is None or i.size==(q,q) else i.resize((q,q),Image.LANCZOS))(Image.open(f).convert(m))
def carte(n=2048):
    d=np.load(O+'src/carte0.npz'); P,UV,PG,F,PT,AO=(d[k] for k in('P','UV','PG','F','PT','AO')); Id=np.full((2,n,n),-1,np.int8); Po=np.zeros((2,n,n,3),np.float32); Ao=np.ones((2,n,n),np.float32)
    for pg in(0,1):
        f=F[PG[F[:,0]]==bool(pg)]; U=UV[f]*n; lo=np.floor(U.min(1)-1).astype(int).clip(0,n-1); hi=np.ceil(U.max(1)+1).astype(int).clip(0,n-1); D=(U[:,1,0]-U[:,0,0])*(U[:,2,1]-U[:,0,1])-(U[:,2,0]-U[:,0,0])*(U[:,1,1]-U[:,0,1]); p=P[f]; a=AO[f]; pt=PT[f[:,0]]
        for t in np.where(abs(D)>1e-7)[0]:
            x0,y0=lo[t]; x1,y1=hi[t]; u=U[t]; gx=np.arange(x0,x1+1)+.5; gy=(np.arange(y0,y1+1)+.5)[:,None]; b1=((gx-u[0,0])*(u[2,1]-u[0,1])-(u[2,0]-u[0,0])*(gy-u[0,1]))/D[t]; b2=((u[1,0]-u[0,0])*(gy-u[0,1])-(gx-u[0,0])*(u[1,1]-u[0,1]))/D[t]; b0=1-b1-b2; e=-.6/max(1,abs(D[t])**.5); m=(b0>=e)&(b1>=e)&(b2>=e)
            if m.any(): s=(pg,slice(y0,y1+1),slice(x0,x1+1)); Id[s][m]=pt[t]; Po[s][m]=(b0[...,None]*p[t,0]+b1[...,None]*p[t,1]+b2[...,None]*p[t,2])[m]; Ao[s][m]=(b0*a[t,0]+b1*a[t,1]+b2*a[t,2])[m]
        ix=nd.distance_transform_edt(Id[pg]<0,return_distances=False,return_indices=True); Id[pg]=Id[pg][ix[0],ix[1]]; Po[pg]=Po[pg][ix[0],ix[1]]; Ao[pg]=nd.gaussian_filter(Ao[pg][ix[0],ix[1]],1.5); dis('carte',pg)
    for k,v in(('id',Id),('pos',Po),('ao',Ao)): np.save(O+f'src/carte_{k}.npy',v)
def monte(b,q=N): return np.asarray(Image.fromarray(b.astype(np.float32),'F').resize((q,q),Image.BICUBIC))
def bruit3(P,f,g,oct=1,amp=.5):
    r=np.random.default_rng(g); R=r.random((32,32,32),dtype=np.float32); s=0;t=0;k=1.
    for o in range(oct):
        Q=P*f*2**o+o*7.3; i=np.floor(Q).astype(np.int32); q=(Q-i).astype(np.float32); q=q*q*(3-2*q); i&=31; j=(i+1)&31; X,Y,Z=q.T; L_=lambda a,b,c:R[a,b,c]
        a=L_(i[:,0],i[:,1],i[:,2])*(1-X)+L_(j[:,0],i[:,1],i[:,2])*X; b=L_(i[:,0],j[:,1],i[:,2])*(1-X)+L_(j[:,0],j[:,1],i[:,2])*X; c=L_(i[:,0],i[:,1],j[:,2])*(1-X)+L_(j[:,0],i[:,1],j[:,2])*X; d=L_(i[:,0],j[:,1],j[:,2])*(1-X)+L_(j[:,0],j[:,1],j[:,2])*X
        s=s+k*((a*(1-Y)+b*Y)*(1-Z)+(c*(1-Y)+d*Y)*Z); t+=k; k*=amp
    return s/t
BRUN=np.array([.66,.50,.40],np.float32)
def meche(q):
    """A thick lock without holes, for the bun."""
    h=Image.open(S+'bases/n_11/textures/Hairs_baseColor.png').convert('RGBA').crop((800,60,948,930)).resize((q,q),Image.LANCZOS); h=np.asarray(h).astype(np.float32); a=h[...,3:]/255; return (h[...,:3]*a+26*(1-a)).astype(np.float32)
def relief():
    """Relief, roughness and metal of the two pages; the hollows and ridges read in them."""
    for page in'ab':
        n=Image.new('RGB',(N,N),(128,128,255)); r=Image.new('RGB',(N,N),(255,200,0))
        if page=='a': n.paste(im(T10+'normal.png'),(0,0)); a=np.asarray(im(T10+'metallicRoughness.png')).copy(); a[...,2]=0; r.paste(Image.fromarray(a),(0,0)); del a
        for k,(p,x,y,q) in CASES.items():
            if p!=page: continue
            if k in MAT:
                m=im(T18+MAT[k]+'_normal.png',q)
                if k==2:  # the large dents of the panel make blotches: only what is fine stays
                    v=np.asarray(m).astype(np.float32)-127.5; v=np.stack([v[...,j]-.82*nd.gaussian_filter(v[...,j],13) for j in(0,1)],-1); z=np.sqrt(np.clip(127.5**2-(v**2).sum(-1),900,None)); m=Image.fromarray(np.clip(np.dstack([v,z])+127.5,0,255).astype('u1')); del v,z
                n.paste(m,(x,y)); z=np.asarray(im(T18+MAT[k]+'_metallicRoughness.png',q)).copy(); z[...,2]=0; r.paste(Image.fromarray(z),(x,y))
            elif k=='Head':
                n.paste(im(T1+'Head_normal.jpeg',q),(x,y)); g=np.asarray(Image.open(T1+'Head_specularGlossiness.png').convert('RGBA').resize((q,q)))[...,3].astype(np.float32); g=np.clip(255-g*.50,100,235); r.paste(Image.fromarray(np.stack([0*g+255,g,0*g],-1).astype('u1')),(x,y))
            elif k=='cheveux':
                h=np.asarray(Image.open(S+'bases/n_11/textures/Hairs_baseColor.png').convert('RGBA').resize((q,q))).astype(np.float32); l=h[...,:3].mean(-1)*(h[...,3]/255)+20*(1-h[...,3]/255); l=nd.gaussian_filter(l,.7)/255; gy,gx=np.gradient(l); v=np.stack([-gx*5.5,gy*1.5,np.ones_like(l)],-1); v/=np.linalg.norm(v,axis=-1,keepdims=True); n.paste(Image.fromarray(((v*.5+.5)*255).astype('u1')),(x,y)); r.paste((255,150,0),(x,y,x+q,y+q))
            elif k=='chignon': l=meche(q)@LU/255; gy,gx=np.gradient(nd.gaussian_filter(l,.6)); v=np.stack([-gx*7,gy*1.5,np.ones_like(l)],-1); v/=np.linalg.norm(v,axis=-1,keepdims=True); n.paste(Image.fromarray(((v*.5+.5)*255).astype('u1')),(x,y)); r.paste((255,146,0),(x,y,x+q,y+q))
            elif k=='Eye': r.paste((255,26,0),(x,y,x+q,y+q))
            else: r.paste((255,200,0),(x,y,x+q,y+q))
        n.save(F_+f'{NOM}_{page}_n.x.webp',quality=77,method=4); r.resize((2048,2048),Image.LANCZOS).save(F_+f'{NOM}_{page}_r.x.webp',quality=80,method=3); [os.replace(F_+f'{NOM}_{page}_{c}.x.webp',F_+f'heros_{NOM}_{page}_{c}.webp') for c in'nr']; dis('relief',page,'%.1f Mo %.1f Mo'%tuple(os.path.getsize(F_+f'heros_{NOM}_{page}_{c}.webp')/1e6 for c in 'nr'))
        a=np.asarray(n.resize((2048,2048),Image.LANCZOS)).copy(); q=a.astype(np.float32); x=q[...,0]/127.5-1; y=q[...,1]/127.5-1; o=0
        for s,k in((.8,.30),(2.5,.45),(7,.65),(17,.5)): l=np.gradient(nd.gaussian_filter(x,s),axis=1)-np.gradient(nd.gaussian_filter(y,s),axis=0); o=o+k*np.tanh(l/(1.7*np.percentile(abs(l[::4,::4]),88)+1e-6))
        np.save(O+f'src/plis_{page}.npy',o.astype(np.float32)); a[...,2]=np.asarray(r.resize((2048,2048),Image.LANCZOS))[...,1]; Image.fromarray(a).save(O+f'src/rel_{page}.png',compress_level=1); dis('plis',page)
    Image.fromarray(np.hstack([np.asarray(Image.open(O+f'src/rel_{p}.png')) for p in'ab'])).save(F_+f'p_{NOM}_n.webp',quality=82,method=4); dis('p_%s_n %.1f Mo'%(NOM,os.path.getsize(F_+f'p_{NOM}_n.webp')/1e6))
LU=np.array([.3,.59,.11],np.float32)
TENUE={'femme':dict(tissu=[(77,80,66),(58,63,50),(97,94,76),(40,41,35)],s=(.50,.585,.615),g=61,gilet=(92,89,70),sangle=(112,106,82),gants=(58,58,52),bottes=(74,61,49),micro=(74,75,64),casque=(84,86,68)),
 'banquise':dict(tissu=[(186,189,189),(143,148,150),(112,116,118),(217,219,218)],s=(.50,.60,.55),g=83,gilet=(121,121,113),sangle=(141,140,129),gants=(88,90,91),bottes=(92,86,78),micro=(98,101,100),casque=(150,153,152),brun=(1.75,1.38,.95),crane=(1.75,1.5,1.2)),
 'eclipse':dict(tissu=[(45,48,54),(33,35,40),(58,61,66),(24,25,29)],s=(.52,.60,.62),g=29,gilet=(43,45,49),sangle=(57,59,63),gants=(37,38,41),bottes=(41,39,38),micro=(48,50,53),casque=(48,51,56),brun=(.60,.50,.46),crane=(.62,.62,.66))}
def camo(P,cols,seuils,g,f=(10,19,24),etire=(1,1.7,1)):
    """P: h x w x 3 at half the size of what comes out."""
    h,w=P.shape[:2]; P=P.reshape(-1,3)*np.array(etire,np.float32); P=P+(np.stack([bruit3(P,30,g+50+k,1) for k in range(3)],1)-.5)*.028; o=np.zeros((h*2,w*2,3),np.float32); o[:]=cols[0]; up=lambda b:np.asarray(Image.fromarray(b.reshape(h,w).astype(np.float32),'F').resize((w*2,h*2),Image.BICUBIC))
    for i,(c,s) in enumerate(zip(cols[1:],seuils)): m=np.clip((up(bruit3(P+i*3.1,f[i%len(f)],g+i,3,.55))-s)*60,0,1)[...,None]; o=o*(1-m)+np.array(c,np.float32)*m
    return o
def visage(q=2048,crane=None):
    """Her face: no paint on the lids, lips of every day, a little sun and dust."""
    c=np.asarray(im(T1+'Head_diffuse.jpeg',q)).astype(np.float32); g=c@LU; y,x=np.mgrid[0:q,0:q]/q
    boite=((abs(x-.376)<.075)|(abs(x-.626)<.075))&(y>.585)&(y<.685); d=np.clip((118-g)/40,0,1)*boite; d=nd.gaussian_filter(nd.maximum_filter(d,9),5)*boite; d=np.clip(d,0,1)
    # the brows are not to be touched: they are brown and higher (y>.672)
    d*=np.clip((.668-y)/.010,0,1); bon=(d<.05)&(g>120); w=nd.gaussian_filter(bon.astype(np.float32),26); fond=np.stack([nd.gaussian_filter(c[...,k]*bon,26)/np.maximum(w,1e-3) for k in range(3)],-1)
    r=np.clip(g/40,.0,1)[...,None]; neuf=fond*np.array([.80,.74,.72],np.float32)*(.90+.10*r); c=c*(1-d[...,None])+neuf*d[...,None]
    l=np.exp(-((x-.5)/.10)**2-((y-.42)/.045)**2); m=(np.clip((c[...,0]-c[...,1]*1.32)/14,0,1)*l)[...,None]; c=c*(1-m*.55)+(c@LU)[...,None]*np.array([1.20,.95,.88],np.float32)*m*.55
    r=np.random.default_rng(4); f=lambda k:np.asarray(Image.fromarray((r.random((k,k))*255).astype('u1')).resize((q,q),Image.BICUBIC)).astype(np.float32)/255; sal=np.clip((f(9)*.5+f(27)*.3+f(80)*.2-.52)*4,0,1)[...,None]*np.clip((y-.25)/.1,0,1)[...,None]; peau=np.clip((g-95)/40,0,1)[...,None]
    if crane: h=np.clip((78-g)/30,0,1)*np.clip(((abs(x-.5)/.36)**2+((y-.47)/.33)**2-1)*6,0,1); h=nd.gaussian_filter(h,2)[...,None]; c=c*(1-h)+c*np.array(crane,np.float32)*h
    c=c*np.array([.895,.845,.81],np.float32); c=c*(1-.13*sal*peau); joue=np.exp(-((abs(x-.5)-.17)/.09)**2-((y-.55)/.07)**2)+.8*np.exp(-((x-.5)/.05)**2-((y-.53)/.05)**2); c=c*(1+joue[...,None]*np.array([.035,-.035,-.045],np.float32)); return np.clip(c,0,255)
def couleur():
    D=TENUE[NOM]; BRUN=np.array(D.get('brun',(1.02,.74,.56)),np.float32); Id,Po,Ao=(np.load(O+f'src/carte_{k}.npy',mmap_mode='r') for k in('id','pos','ao'))
    for pg,page in enumerate('ab'):
        o=np.zeros((N,N,3),'u1'); o[:]=(60,60,52)
        def bloc(x,y,q,fait):
            """One square, worked out alone: small in memory."""
            s2=(slice(y//2,(y+q)//2),slice(x//2,(x+q)//2)); h=q//2*2; up=lambda a,m=Image.BICUBIC:np.asarray(Image.fromarray(np.asarray(a)).resize((h,h),m)); Pm=np.asarray(Po[pg][s2]); pl=up(np.load(O+f'src/plis_{page}.npy',mmap_mode='r')[s2]); ao=up(Ao[pg][s2]); idd=up(Id[pg][s2],Image.NEAREST); v=fait(Pm,pl,ao,idd,h); o[y:y+h,x:x+h]=np.where(v[1][...,None],np.clip(v[0],0,255).astype('u1'),o[y:y+h,x:x+h])
        def ombre(c,pl,ao,k=.24,a=.40): return c*(1+k*np.clip(pl,-1.3,1.2))[...,None]*(1-a+a*ao)[...,None]
        def usure(P,h,g=5): return np.asarray(Image.fromarray(bruit3(P.reshape(-1,3),5,g,3).reshape(P.shape[:2]).astype(np.float32),'F').resize((h,h),Image.BICUBIC))
        if page=='a':
            src=im(T10+'baseColor.png')
            for x in(0,1024,2048,3072):
                for y in(0,1024,2048,3072):
                    def f(P,pl,ao,idd,h):
                        c=np.asarray(src.crop((x,y,x+h,y+h))).astype(np.float32); g=c@LU; r=c*0; m=idd==0
                        if m.any(): b=camo(P,D['tissu'],D['s'],D['g']); yy,xx=np.mgrid[0:h,0:h]; arm=1+.045*np.sin((xx+yy)*np.pi/2)*((yy//2)%2*2-1); b=ombre(b*((.86+.28*usure(P,h))*arm)[...,None],pl,ao); r[m]=b[m]
                        for k,n,md in((2,'gants',34.),(3,'bottes',86.)):
                            m=idd==k
                            if m.any(): z=np.clip((g+3)/(md+3),.3,2.6)**.60; b=ombre(np.array(D[n],np.float32)*z[...,None],pl,ao,.20)+np.clip(np.clip(pl,-1,1.4)-.6,0,1)[...,None]*8; r[m]=b[m]
                        return r,np.isin(idd,[0,2,3])
                    bloc(x,y,1024,f)
            dis('tissu, gants, bottes')
        for k,(p,x,y,q) in CASES.items():
            if p!=page: continue
            if k=='Head': o[y:y+q,x:x+q]=visage(q,D.get('crane')).astype('u1'); dis('visage'); continue
            if k=='Eye': e=np.asarray(im(T1+'material_diffuse.jpeg',q)).astype(np.float32); o[y:y+q,x:x+q]=np.clip(e*[.97,.97,.95],0,255).astype('u1'); continue
            if k=='cils': o[y:y+q,x:x+q]=(20,15,12); continue
            if k=='cheveux':
                h=np.asarray(Image.open(S+'bases/n_11/textures/Hairs_baseColor.png').convert('RGBA').resize((q,q))).astype(np.float32); a=h[...,3:]/255; l=(h[...,:3]@LU)[...,None]; o[y:y+q,x:x+q]=np.clip((l*BRUN*a+np.array([30,21,16])*(1-a)),0,255).astype('u1'); alpha=(x,y,q,(a[...,0]*255).astype('u1')); continue
            if k=='chignon': o[y:y+q,x:x+q]=np.clip((meche(q)@LU)[...,None]*BRUN*1.05+4,0,255).astype('u1'); continue
            src=np.asarray(im(T18+MAT[k]+'_baseColor.png',q//2*2)).astype(np.float32)
            def f(P,pl,ao,idd,h):
                c=src; g=c@LU; mx=c.max(-1); mn=c.min(-1); noir=np.clip((62-mx)/14,0,1); teinte=(c[...,0]-c[...,1])/np.maximum(mx,1); sat=(mx-mn)/np.maximum(mx,1); sangle=((sat>.30)&(abs(teinte)<.05)&(g>70)&(c[...,2]<c[...,1]*.78)).astype(np.float32); sangle=nd.gaussian_filter(nd.median_filter(sangle[::2,::2],5).repeat(2,0).repeat(2,1),.8)[...,None]
                if k==18: b=camo(P,D['tissu'],D['s'],D['g']); m7=(idd==7)[...,None]; b=np.where(m7,np.array(D['micro'],np.float32),b); b=b*(1-sangle)+np.where(m7,np.array(D['sangle'],np.float32),np.array(D['casque'],np.float32))*sangle
                else: b=np.array(D['gilet'],np.float32)*(1-sangle)+np.array(D['sangle'],np.float32)*sangle
                yy,xx=np.mgrid[0:h,0:h]; toile=1+.05*np.sin(xx*np.pi/2)*np.sin(yy*np.pi/2); b=ombre(b*((.84+.32*usure(P,h,9))*toile)[...,None],pl,ao,.17,.10)+np.clip(np.clip(pl,-1,1.4)-.7,0,1)[...,None]*8; n=ombre(np.zeros_like(b)+np.array([38,39,40]),pl,ao,.3)+np.clip(pl-.5,0,1)[...,None]*16; return b*(1-noir[...,None])+n*noir[...,None],np.ones((h,h),bool)
            bloc(x,y,q,f); dis('case',k)
        i=Image.fromarray(o)
        if page=='b': al=np.full((N,N),255,'u1'); x,y,q,v=alpha; al[y:y+q,x:x+q]=v; Image.fromarray(np.dstack([o,al])).save(F_+f'heros_{NOM}_{page}_c.x.webp',quality=88 if NOM=='femme' else 82,method=3,exact=True); del al
        else: i.save(F_+f'heros_{NOM}_{page}_c.x.webp',quality=88 if NOM=='femme' else 82,method=3); os.replace(F_+f'heros_{NOM}_{page}_c.x.webp',F_+f'heros_{NOM}_{page}_c.webp'); i.resize((2048,2048),Image.LANCZOS).save(O+f'sortie/match_{NOM}_{page}.png',compress_level=1); dis(page,'%.1f Mo'%(os.path.getsize(F_+f'heros_{NOM}_{page}_c.webp')/1e6))
for a in A: {'carte':carte,'relief':relief,'couleur':couleur}[a]()
