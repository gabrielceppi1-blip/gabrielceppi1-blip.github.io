# plan.py <out.jpg> <x,y,r[,title]>… : the island seen from above, drawn from pret/ (heights, ways, walls, things), to place things by hand
import sys,gzip,json,math,os,numpy as np
from PIL import Image,ImageDraw
C='/tmp/claude-0/s/676820219990/scratchpad/v27/carte/';D=C+os.environ.get('PRET','pret')+'/'
N=1537;R=768
b=np.frombuffer(gzip.open(D+'m2_sol.bin.gz').read(),np.uint8);n=N*N
d=b[:n].astype(np.uint16)+(b[n:2*n].astype(np.uint16)<<8);d=d.reshape(N,N);h=np.cumsum(d,1,dtype=np.uint16).astype(np.float32)/65535*166-16
sol=b[2*n:6*n].reshape(4,N,N);om=b[6*n:10*n].reshape(4,N,N)
gx=np.gradient(h,axis=1);gy=np.gradient(h,axis=0);sh=np.clip(.75-.35*gx-.35*gy,.2,1.2)
rgb=np.stack([90+40*(sol[2]>90),140-10*(sol[2]>90),70+50*(sol[2]>90)],-1)*sh[...,None]
rgb[om[3]>120]=np.stack([170*sh]*3,-1)[om[3]>120];rgb[h<.1]=(60,120,190)
im0=Image.fromarray(np.clip(rgb,0,255).astype(np.uint8))
J=json.load(open(D+'m2_carte.json'));F=json.load(open(C+'data/fiches.json'))['fiches']
P=[a.split(',') for a in sys.argv[2:]];k=700;co=2;out=Image.new('RGB',(co*k,(len(P)+co-1)//co*k))
for i,p in enumerate(P):
    x,y,r=map(float,p[:3]);a=im0.crop((int(x+R-r),int(R-y-r),int(x+R+r),int(R-y+r))).resize((k,k),Image.BICUBIC);g=ImageDraw.Draw(a);f=lambda X,Y:((X-x+r)*k/2/r,(y-Y+r)*k/2/r)
    lev=h[int(R-y-r):int(R-y+r):max(1,int(r/7)),int(x+R-r):int(x+R+r):max(1,int(r/7))]
    st=max(1,int(r/7))
    for u in range(lev.shape[0]):
        for v in range(lev.shape[1]):g.text((v*st*k/2/r,u*st*k/2/r),str(round(float(lev[u,v]))),fill=(20,20,60))
    for b_ in J['bat']:
        if math.hypot(b_['x']-x,b_['y']-y)<r*1.6:
            q=F[b_['n']]['pied'];c,s=math.cos(math.radians(b_['tour'])),math.sin(math.radians(b_['tour']));g.polygon([f(b_['x']+u*c-v*s,b_['y']+u*s+v*c) for u,v in((q[0],q[1]),(q[2],q[1]),(q[2],q[3]),(q[0],q[3]))],outline=(255,40,40));g.text(f(b_['x'],b_['y']),b_['n'][:14],fill=(255,255,255))
    noms={b_['n'] for b_ in J['bat']}
    for n_,L in J['inst'].items():
        if n_ in noms:continue
        c=(0,70,0) if n_[:3] in('sap','arb') else (40,120,0) if n_[:3]=='bui' else (90,90,90) if n_[:4]=='roch' else (255,220,0)
        for q in L:
            if abs(q[0]-x)<r and abs(q[1]-y)<r:
                X,Y=f(q[0],q[1]);e=3 if c!=(0,70,0) else 5;g.ellipse((X-e,Y-e,X+e,Y+e),fill=c)
                if c==(255,220,0):g.text((X+3,Y-5),n_[:7],fill=(255,255,150))
    g.text((8,k-16),' '.join(p),fill=(255,255,0));out.paste(a,(i%co*k,i//co*k))
out.save(sys.argv[1],quality=85)
