"""python3 vue.py out.jpg cols w h piece[@x,y,deg] … -- name=px,py,pz>vx,vy,vz[,fov] … : pictures of our pieces under the light of the game, on one sheet. Options: sol=…, solz=…, collis, max=…"""
import sys,json,subprocess,os
from PIL import Image,ImageDraw
M="/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/";a=sys.argv[1:];out,cols,w,h=a[0],int(a[1]),int(a[2]),int(a[3]);i=a.index("--");P=[];sp=dict(vues={},ombre=30)
for q in a[4:i]:
    if "=" in q:
        k,v=q.split("=");sp[k]=None if v=="0" and k=="sol" else float(v) if k in("solz","ombre") else [float(c) for c in v.split(",")] if k=="soleil" else v;continue
    if q=="collis":sp["collis"]=1;continue
    n,_,p=q.partition("@");p=[float(v) for v in p.split(",")] if p else [0,0,0];l=None
    if ":" in n:n,l=n.split(":");l=l.split("+")
    f,_,n2=n.partition("/");P.append([f,n2 or f,p[0],p[1],p[2],p[3] if len(p)>3 else 0,l]+([p[4:7]] if len(p)>6 else []))
sp["pieces"]=P
for q in a[i+1:]:
    n,v=q.split("=");p,t=v.split(">");t=[float(c) for c in t.split(",")];sp["vues"][n]=dict(p=[float(c) for c in p.split(",")],v=t[:3],f=t[3] if len(t)>3 else 60)
t=f"{M}banc/s{os.getpid()}.json";json.dump(sp,open(t,"w"));d=f"{M}vues/tmp{os.getpid()}_"
r=subprocess.run(["node",M+"banc/banc.cjs",t,d,f"w={w}",f"h={h}","max=200"],capture_output=True,text=True);print(r.stdout[-1500:],r.stderr[-500:]);os.remove(t)
L=[n for n in sp["vues"] if os.path.exists(d+n+".jpg")];s=Image.new("RGB",(cols*w,-(-len(L)//cols)*h));g=ImageDraw.Draw(s)
for k,n in enumerate(L):s.paste(Image.open(d+n+".jpg"),(k%cols*w,k//cols*h));os.remove(d+n+".jpg")
s.save(out,quality=88)
