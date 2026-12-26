"""voir.py out.jpg nom… : the soldier of the menus, front, face, three quarters, back."""
import sys,json; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
import numpy as np
from PIL import Image
from regarde import peint
F='/tmp/claude-0/s/676820219990/scratchpad/v19/persos/f/'
DT=np.dtype([('p','<i2',3),('t','<u2',2),('n','i1',3),('o','u1'),('b','u1',4),('w','u1',4),('c','u1'),('_','u1')])
def lit(n):
    d=json.load(open(F+f'heros_{n}.json')); b=open(F+f'perso_heros_{n}.bin','rb').read(); P=[];N=[];T=[];O=[];Fa=[];at=0
    for k,g in enumerate(d['g']):
        a=np.frombuffer(b,DT,g['nv'],g['v']); f=np.frombuffer(b,'<u4' if g['big'] else '<u2',g['ni'],g['i']).reshape(-1,3).astype(int); t=a['t'].astype(float); t[:,0]=(t[:,0]+65535*k)/2; P.append(a['p']/32767*2.5);N.append(a['n']/127.);T.append(np.round(t).astype('<u2'));O.append(a['o']/255.);Fa.append(f+at);at+=len(a)
    im=Image.new('RGBA',(4096,2048)); im.paste(Image.open(F+f'heros_{n}_a_c.webp').convert('RGBA'),(0,0)); im.paste(Image.open(F+f'heros_{n}_b_c.webp').convert('RGBA'),(2048,0)); return np.vstack(P),np.vstack(N),np.vstack(T),np.concatenate(O),np.vstack(Fa),im
R=[]
for n in sys.argv[2:]:
    P,N,T,O,Fa,im=lit(n); h=720; top=P[:,1].max(); I=[peint(P,N,T,O,Fa,0,im,460,h,0,top/2,h*.96/top,0),peint(P,N,T,O,Fa,0,im,430,h,0,top/2,h*.96/top,.9),peint(P,N,T,O,Fa,0,im,460,h,0,top/2,h*.96/top,3.14159),peint(P,N,T,O,Fa,0,im,560,h,0,top-.24,h*1.5,.35)]
    r=Image.new('RGB',(sum(i.width for i in I),h)); x=0
    for i in I: r.paste(i,(x,0)); x+=i.width
    R.append(r)
S=Image.new('RGB',(R[0].width,sum(r.height for r in R))); [S.paste(r,(0,r.height*i)) for i,r in enumerate(R)]; S.save(sys.argv[1],quality=86)
