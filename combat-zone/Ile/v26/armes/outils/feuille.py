import sys,os,pickle,colorsys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from armurier import *
from dix import U
from PIL import ImageDraw
C=Image.new('RGB',(2400,2400),(235,235,235));D=ImageDraw.Draw(C)
for n,(k,u) in enumerate(U.items()):
    L=ouvre(u);pickle.dump(L,open(f'{OUT}/{k}.pkl','wb'))
    T=np.concatenate([x[0] for x in L]).reshape(-1,3,3);I=np.concatenate([np.full(len(x[0])//3,i) for i,x in enumerate(L)])
    a=T.reshape(-1,3);lo,hi=a.min(0),a.max(0);d=hi-lo;o=np.argsort(-d);Lg,Up,Wd=o[0],o[1],o[2]
    if Up!=2 and d[2]>.6*d[Up]:Up,Wd=2,o[1]
    x0,y0=(n%2)*1200,(n//2)*480;s=min(1140/d[Lg],420/d[Up])
    for t in np.argsort(T.mean(1)[:,Wd]):
        c=colorsys.hsv_to_rgb((I[t]*.381966)%1,.5,.85);D.polygon([(x0+30+(p[Lg]-lo[Lg])*s,y0+30+(hi[Up]-p[Up])*s) for p in T[t]],fill=tuple(int(v*255) for v in c))
    info=[]
    for i,(P,N,Uv,m) in enumerate(L):
        l,h=P.min(0),P.max(0);info.append((i,len(P)//3,(l[Lg]-lo[Lg])/d[Lg],(h[Lg]-lo[Lg])/d[Lg],(l[Up]-lo[Up])/d[Up],(h[Up]-lo[Up])/d[Up],(h[Wd]-l[Wd])/d[Wd],m))
    big=sorted(info,key=lambda r:-(r[3]-r[2])*(r[5]-r[4]))[:22]
    for r in big:
        x=x0+30+(r[2]+r[3])/2*d[Lg]*s;y=y0+30+(1-(r[4]+r[5])/2)*d[Up]*s;D.text((x-5,y-5),str(r[0]),fill=(0,0,0))
    for g in range(11):x=x0+30+g/10*d[Lg]*s;D.line([(x,y0+22),(x,y0+28)],fill=(0,0,0));D.text((x-6,y0+10),str(g),fill=(0,0,0))
    D.text((x0+4,y0+2),f'{k} long={"xyz"[Lg]} up={"xyz"[Up]} L={d[Lg]:.3g} H={d[Up]:.3g}',fill=(160,0,0))
    print('##',k,'iles',len(L),'long',"xyz"[Lg],'up',"xyz"[Up],'ext',d.round(3).tolist())
    print(' | '.join(f'{r[0]}:{r[1]} s{r[2]*100:.0f}-{r[3]*100:.0f} h{r[4]*100:.0f}-{r[5]*100:.0f} w{r[6]*100:.0f}' for r in sorted(big,key=lambda r:r[0])))
C.save(D_+'/log/iles.jpg' if False else '/tmp/claude-0/s/676820219990/scratchpad/v26/armes/log/iles.jpg',quality=88)
