"""What comes out of the pack, drawn by a small renderer: regarde.py -- out.jpg name… (levels side by side; or with a pose)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
import numpy as np,json,os
from PIL import Image,ImageDraw
D='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/'
def lit(n):
    j=json.load(open(D+f'sortie/{n}.json')); b=open(D+f'sortie/{n}.bin','rb').read(); L=[]
    for r in j['lod']:
        a=np.frombuffer(b,dtype=[('p','<i2',3),('u','u1'),('o','u1'),('n','i1',4),('t','u1',4),('b','u1',2),('w','u1',2)],count=r['nv'],offset=r['v']); f=np.frombuffer(b,dtype='<u4' if r.get('big') else '<u2',count=r['ni'],offset=r['i']).reshape(-1,3).astype(int); L.append((a['p']/32767*2.5,a['n'][:,:3]/127.,a['t'],a['o']/255.,a['n'][:,3]/127.,f,r.get('teint',0),a['b'],a['w'][:,0]/255.))
    return j,L
def peint(P,N,T,O,F,teint,img,w,h,cx,cy,zoom,yaw,nor=None):
    c,s=np.cos(yaw),np.sin(yaw); X=P[:,0]*c+P[:,2]*s; Z=-P[:,0]*s+P[:,2]*c; NX=N[:,0]*c+N[:,2]*s; NZ=-N[:,0]*s+N[:,2]*c; sx=w/2-(X-cx)*zoom; sy=h/2-(P[:,1]-cy)*zoom; zb=np.full((h,w),1e9); out=np.zeros((h,w,3)); out[:]=(196,202,206); L=np.array([.45,.62,-.64]); L/=np.linalg.norm(L)
    sh=np.clip(-NX*L[0]*1+N[:,1]*L[1]+NZ*L[2],0,1)*1.05+.34+.16*np.clip(N[:,1],0,1); sh=sh*(.45+.55*O)
    im=np.asarray(img.convert('RGBA')).astype(float) if img is not None else None; uv=(T.copy().view('<u2').reshape(-1,2)/65535.) if not teint else None
    for t in F:
        x=sx[t];y=sy[t]; x0,x1=int(max(0,np.floor(x.min()))),int(min(w-1,np.ceil(x.max()))); y0,y1=int(max(0,np.floor(y.min()))),int(min(h-1,np.ceil(y.max())))
        if x1<x0 or y1<y0: continue
        d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
        if abs(d)<1e-9: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); b1=((gx-x[0])*(y[2]-y[0])-(x[2]-x[0])*(gy-y[0]))/d; b2=((x[1]-x[0])*(gy-y[0])-(gx-x[0])*(y[1]-y[0]))/d; b0=1-b1-b2; m=(b0>=-.001)&(b1>=-.001)&(b2>=-.001)
        if not m.any(): continue
        z=b0*Z[t[0]]+b1*Z[t[1]]+b2*Z[t[2]]; zz=zb[y0:y1+1,x0:x1+1]; m&=z<zz
        if not m.any(): continue
        g=(b0*sh[t[0]]+b1*sh[t[1]]+b2*sh[t[2]])[m]
        if teint: c3=(b0[...,None]*T[t[0],:3]+b1[...,None]*T[t[1],:3]+b2[...,None]*T[t[2],:3])[m]
        else:
            u=(b0*uv[t[0],0]+b1*uv[t[1],0]+b2*uv[t[2],0])[m]; v=(b0*uv[t[0],1]+b1*uv[t[1],1]+b2*uv[t[2],1])[m]; q=im[np.clip((v*im.shape[0]).astype(int),0,im.shape[0]-1),np.clip((u*im.shape[1]).astype(int),0,im.shape[1]-1)]; k=q[:,3]>115; mm=np.zeros_like(m); mm[m]=k; m=mm; g=g[k]; c3=q[k,:3]
        zz[m]=z[m]; out[y0:y1+1,x0:x1+1][m]=np.clip(c3*g[:,None]*1.25,0,255)
    return Image.fromarray(out.astype('u1'))
if __name__=='__main__':
    A=sys.argv[sys.argv.index('--')+1:]; R=[]
    for n in A[1:]:
        j,L=lit(n); f=next((x for x in (D+f'f/p_{n}.webp',) if os.path.exists(x)),None); img=Image.open(f); I_=[]
        P,N,T,O,m,F,te,*_=L[0]; top=P[:,1].max(); I_.append(peint(P,N,T,O,F,te,img,330,460,0,top/2,240,0)); I_.append(peint(P,N,T,O,F,te,img,300,460,0,top*.93,900,.35)); I_.append(peint(P,N,T,O,F,te,img,260,460,0,top/2,240,2.6))
        for P,N,T,O,m,F,te,*_ in L[1:]: I_.append(peint(P,N,T,O,F,te,img,250,460,0,top/2,240,.35))
        r=Image.new('RGB',(sum(i.width for i in I_),460)); x=0
        for i in I_: r.paste(i,(x,0)); x+=i.width
        ImageDraw.Draw(r).text((5,5),n+' '+str([len(l[5]) for l in L]),fill='red'); R.append(r)
    S=Image.new('RGB',(max(r.width for r in R),460*len(R))); [S.paste(r,(0,460*i)) for i,r in enumerate(R)]; S.save(A[0],quality=84)
