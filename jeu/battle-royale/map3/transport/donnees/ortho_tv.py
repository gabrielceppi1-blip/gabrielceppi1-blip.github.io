"""ortho_tv.py : regarde un vehicule bien de face, image plate sans lumiere, et garde pour chaque point ou il tombe sur l'image de peinture. Sert a trouver puis effacer un logo (efface_camions.py)."""
import json,os,numpy as np
from PIL import Image,ImageDraw
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';T=S+'transport/pret/';J=json.load(open(T+'tv_kit.json'));BI=open(T+'tv_kit.bin','rb').read();_I={}
def img(f):
    if f not in _I: _I[f]=np.asarray(Image.open(f if f[0]=='/' else T+f).convert('RGB'))
    return _I[f]
def ortho(n,vue,a0,a1,z0,z1,k=200,autre=None):
    """vue: 'x+' seen from +x, 'x-', 'y+', 'y-'. returns colour, depth, texture number, u, v (pixels)"""
    ax=0 if vue[0]=='x' else 1;s=1 if vue[1]=='+' else -1;sg=(1 if s>0 else -1) if ax==0 else (-1 if s>0 else 1);W,H=int((a1-a0)*k),int((z1-z0)*k);Z=np.full((H,W),-1e9);M=np.full((H,W),-1);UU=np.zeros((H,W));VV=np.zeros((H,W));F=[]
    for l in('near','in'):
        for p in J['assets'][n]['parts'].get(l,[]):
            c=J['mats'].get(p['m'],{}).get('couleur')
            if not c or not os.path.exists(T+c): continue
            c in F or F.append(c);h,w=img(c).shape[:2];P=np.frombuffer(BI,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);uv=np.frombuffer(BI,'<f4',p['n']*2,p['u']).reshape(-1,2);t=np.frombuffer(BI,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3)
            X=((P[:,1-ax]*sg-(a0 if sg>0 else -a1))*k) if False else ((sg*P[:,1-ax]-a0)*k);Y=(z1-P[:,2])*k;D=s*P[:,ax]
            for q in t:
                x,y,d=X[q],Y[q],D[q];i0,i1,j0,j1=max(0,int(x.min())),min(W,int(x.max())+2),max(0,int(y.min())),min(H,int(y.max())+2)
                if i0>=i1 or j0>=j1: continue
                e=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
                if abs(e)<1e-9: continue
                gx,gy=np.meshgrid(np.arange(i0,i1)+.5,np.arange(j0,j1)+.5);a=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/e;b=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/e;c_=1-a-b;m=(a>=-1e-4)&(b>=-1e-4)&(c_>=-1e-4);dd=a*d[0]+b*d[1]+c_*d[2];z=Z[j0:j1,i0:i1];m&=dd>z
                if m.any(): z[m]=dd[m];M[j0:j1,i0:i1][m]=F.index(c);u=a*uv[q[0],0]+b*uv[q[1],0]+c_*uv[q[2],0];v=a*uv[q[0],1]+b*uv[q[1],1]+c_*uv[q[2],1];UU[j0:j1,i0:i1][m]=(u[m]%1)*w;VV[j0:j1,i0:i1][m]=(v[m]%1)*h
    C=np.full((H,W,3),210,'u1')
    for i,f in enumerate(F): m=M==i;g=img((autre or {}).get(f,f));C[m]=g[np.clip(VV[m].astype(int),0,g.shape[0]-1),np.clip(UU[m].astype(int),0,g.shape[1]-1)]
    return C,Z,M,UU,VV,F
def tuile(n,vue,a0,a1,z0,z1,k=200,autre=None):
    C=ortho(n,vue,a0,a1,z0,z1,k,autre)[0];im=Image.fromarray(C);d=ImageDraw.Draw(im)
    for q in np.arange(np.ceil(a0/.5)*.5,a1,.5): x=(q-a0)*k;d.line((x,im.height-8,x,im.height),fill=(255,0,255));d.text((x+2,im.height-12),'%.1f'%q,fill=(255,0,255))
    for q in np.arange(np.ceil(z0/.5)*.5,z1,.5): y=(z1-q)*k;d.line((0,y,8,y),fill=(255,0,255));d.text((10,y-6),'%.1f'%q,fill=(255,0,255))
    d.text((4,2),n+' '+vue,fill=(255,0,255));return im
def planche(L,out,large=2400):
    I=[tuile(*q) for q in L];x=y=h=0;pos=[]
    for im in I:
        if x+im.width>large: x=0;y+=h+4;h=0
        pos.append((x,y));x+=im.width+4;h=max(h,im.height)
    o=Image.new('RGB',(large,y+h),(255,255,255));[o.paste(im,p) for im,p in zip(I,pos)];o.save(out,quality=92);print(o.size)
