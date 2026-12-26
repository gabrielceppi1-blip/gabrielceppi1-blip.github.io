"""menu25.py <skin>… : the body of a skin for the menus, with all its fingers: jeu/data/heros_<n>.json, perso_heros_<n>.bin, heros_<n>_{a,b}_{c,n,r}.webp. Input: jeu/sortie/homme_<n>.npz, page_<n>.png, relief_<n>.png (chaine.sh makes them)."""
import json,os,sys,numpy as np
from PIL import Image
sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils','/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils'];import base6;from base6 import reduit;base6.NB=52
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/';I=C+'jeu/sortie/';O=C+'jeu/data/';REF=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/plus21/heros_soldat.json'))
# triangles kept, part by part (0 cloth, 1 vest, 2 gloves, 3 boots, 4 helmet, 5 goggles, 6 balaclava, 7 radio, 8 skin and hair, 9 eyes)
BUT={0:42000,1:34000,2:17000,3:9000,4:9000,5:4000,6:6000,7:5000,8:9000,9:2200};TON=np.array([1,.86,.55,.45,.62,.30,.55,.45,0,0])
def ecrit(p,b):
    if os.path.exists(p): os.remove(p)
    open(p,'wb').write(b)
def fait(n):
    r=json.load(open(C+f'skins/{n}.json'));d=np.load(I+f'homme_{n}.npz');P,N,T,W,pt,F,H=(d[k] for k in('P','N','T','W','part','F','tete'));pg=(T[:,0]>=.5).astype(int);pf=pt[F[:,0]];gf=pg[F[:,0]];blob=bytearray();G=[]
    for g in(0,1):
        VV=[];FF=[];base=0
        for k in np.unique(pf[gf==g]):
            f=F[(pf==k)&(gf==g)];tot=(pf==k).sum();but=int(BUT.get(int(k),4000)*len(f)/tot);u,inv=np.unique(f,return_inverse=True);inv=inv.reshape(-1,3)
            t=T[u].copy();t[:,0]=np.clip((t[:,0]-.5*g)*2,0,1);w4=W[u]
            # the seams of the pictures stay whole: same reduction as the bodies of the matches
            if len(f)>but*1.08: pos,nn,t,w4,e=reduit(P[u],inv,t[inv],w4,but,angle=1.05 if k in(0,6,8) else .85,soude=8e-4 if k==0 else 5e-5)
            else: pos,nn,e=P[u],N[u],inv
            oo=np.argsort(-w4,axis=1,kind='stable')[:,:4];ww=np.take_along_axis(w4,oo,1);ww=ww/ww.sum(1,keepdims=True)
            a=np.zeros(len(pos),dtype=[('p','<i2',3),('t','<u2',2),('n','i1',3),('o','u1'),('b','u1',4),('w','u1',4),('c','u1'),('q','u1')])
            a['p']=np.round(pos/2.5*32767);a['n']=np.round(nn*127);a['t']=np.round(np.clip(t,0,1)*65535);a['o']=255;a['b']=oo;z=np.floor(ww*255).astype(int);z[:,0]+=255-z.sum(1);a['w']=z;a['c']=np.round(TON[k]*255);a['q']=k
            VV.append(a);FF.append(e+base);base+=len(a)
        a=np.concatenate(VV);f=np.vstack(FF)
        while len(blob)%4: blob+=b'\0'
        q={'v':len(blob),'nv':len(a)};blob+=a.tobytes();big=len(a)>65535
        while len(blob)%4: blob+=b'\0'
        q.update(i=len(blob),ni=int(f.size),big=int(big));blob+=f.reshape(-1).astype('<u4' if big else '<u2').tobytes();G.append(q)
    y=1.36 if r.get('base','h')=='h' else 1.30
    ecrit(O+f'perso_heros_{n}.bin',bytes(blob));ecrit(O+f'heros_{n}.json',json.dumps({'pas':24,'g':G,'os':REF['os'],'par':REF['par'],'tete':[[round(float(c),5) for c in p] for p in H],'relief':{'a':n,'b':n},'poche':[-.066,y,.030],'eclat':r.get('eclat',[.5,.45] if r.get('base','h')!='h' else [.6,.6]),**({'base':'femme'} if r.get('base')=='f' else {})}).encode())
    c=Image.open(I+f'page_{n}.png').convert('RGB');m=np.asarray(Image.open(I+f'relief_{n}.png').convert('RGB'));t=len(blob)
    for g,p in enumerate('ab'):
        x=slice(2048*g,2048*(g+1));q=m[:,x];nx,ny=q[...,0]/127.5-1,q[...,1]/127.5-1;nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1));L=[(c.crop((2048*g,0,2048*(g+1),2048)),'c',90),(Image.fromarray(np.dstack([q[...,0],q[...,1],np.round(nz*127.5+127.5)]).astype('u1')),'n',88),(Image.fromarray(np.dstack([np.full(nz.shape,255),q[...,2],np.zeros(nz.shape)]).astype('u1')).resize((1024,1024),Image.LANCZOS),'r',86)]
        for im,k,ql in L:
            f=O+f'heros_{n}_{p}_{k}.webp'
            if os.path.exists(f): os.remove(f)
            im.save(f,quality=ql,method=5);t+=os.path.getsize(f)
    print(n,'triangles',[q['ni']//3 for q in G],'points',[q['nv'] for q in G],'%.1f Mo'%(t/1e6),flush=True)
for a in sys.argv[1:]: fait(a)
