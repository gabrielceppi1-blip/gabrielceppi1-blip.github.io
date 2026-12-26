"""plan of the collisions of today: python3 plan_avant.py kind … -> vues/plan_<kind>.png : cuts at 0.5, 1.2, 1.9 m, and per level; floors shaded by height"""
import json,sys,numpy as np
from PIL import Image,ImageDraw
S="/tmp/claude-0/s/676820219990/scratchpad/";M=S+"v25/industrie/";A=json.load(open(M+"actifs.json"))
def tri(k):
    a,f=A[k];b=np.fromfile(S+"plus21/"+f[:-5]+".bin",np.uint8);c=a["col"];return b[c["p"]:c["p"]+c["n"]*36].view(np.float32).reshape(-1,3,3).astype(float)
def coupe(T,z):
    out=[]
    for t in T:
        p=[]
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            if (a[2]-z)*(b[2]-z)<0: s=(z-a[2])/(b[2]-a[2]);p.append(a+(b-a)*s)
        if len(p)==2:out.append((p[0][:2],p[1][:2]))
    return out
def plan(k,niv=(.6,1.2,2.2),e=None):
    T=tri(k);lo=T.reshape(-1,3).min(0);hi=T.reshape(-1,3).max(0);e=e or min(40,700/max(hi[0]-lo[0],hi[1]-lo[1]));W=int((hi[0]-lo[0]+2)*e);H=int((hi[1]-lo[1]+2)*e);im=Image.new("RGB",((W+10)*len(niv),H+30),(250,250,250));d=ImageDraw.Draw(im);N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    for i,z in enumerate(niv):
        ox=i*(W+10);q=lambda p:(ox+(p[0]-lo[0]+1)*e,20+(hi[1]+1-p[1])*e)
        fl=[(t[:,2].mean(),t) for t,n in zip(T,N) if abs(n[2])>.55 and t[:,2].min()<z and t[:,2].max()>z-3.2];fl.sort(key=lambda x:x[0])
        for h,t in fl:c=int(np.clip(235-(z-h)*30,130,245));d.polygon([q(p) for p in t],fill=(c,c,min(255,c+12)))
        for x in range(int(np.ceil(lo[0]-1)),int(hi[0]+1)+1):
            u=q((x,0))[0];d.line([(u,20),(u,20+H)],fill=(255,190,190) if x%5 else (240,110,110))
        for y in range(int(np.ceil(lo[1]-1)),int(hi[1]+1)+1):
            v=q((0,y))[1];d.line([(ox,v),(ox+W,v)],fill=(255,190,190) if y%5 else (240,110,110))
        for a,b in coupe(T,z):d.line([q(a),q(b)],fill=(0,0,0),width=2)
        d.text((ox+4,4),f"{k} z={z} box {np.round(lo,1)} {np.round(hi,1)}",fill=(0,0,0))
    im.save(M+f"vues/avant/plan_{k}.png")
if __name__=="__main__":
    for q in sys.argv[1:]:
        k,*n=q.split("@");plan(k,tuple(map(float,n[0].split(","))) if n else (.6,1.2,2.2))
