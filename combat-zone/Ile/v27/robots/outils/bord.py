"""bord.py : le bord du jeu fait le tour du phare et de l'ilot perdu (points ajoutes au bon endroit du contour) -> poses.json"""
import json,os
from math import *
S="/tmp/claude-0/s/676820219990/scratchpad/v27/"
P=json.load(open(S+"tout/data/m2_placements.json"));B=[tuple(p) for p in P['zone']['bord']]
def dans(x,y,B):
    k=False;j=len(B)-1
    for i in range(len(B)):
        a,b=B[i];c,d=B[j]
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a:k=not k
        j=i
    return k
def tour(B,c,r,w):
    best=None
    for i in range(len(B)):
        a=B[i];b=B[(i+1)%len(B)];u=(b[0]-a[0],b[1]-a[1]);L=hypot(*u) or 1e-6;t=max(0,min(1,((c[0]-a[0])*u[0]+(c[1]-a[1])*u[1])/L/L));f=(a[0]+u[0]*t,a[1]+u[1]*t);d=hypot(f[0]-c[0],f[1]-c[1])
        if best is None or d<best[0]:best=(d,i,f,(u[0]/L,u[1]/L))
    d,i,f,u=best;n=(c[0]-f[0],c[1]-f[1]);D=hypot(*n) or 1;n=(n[0]/D,n[1]/D);u=(-n[1],n[0]) if (-n[1]*u[0]+n[0]*u[1])>0 else (n[1],-n[0])
    m=asin(min(1,w/r));pts=[]
    for k in range(13):
        a=-pi+m+(2*pi-2*m)*k/12  # from the side of the coast on the left, round the far side
        x=c[0]+r*(cos(a)*n[0]+sin(a)*u[0]);y=c[1]+r*(cos(a)*n[1]+sin(a)*u[1]);pts.append((round(x),round(y)))
    pts=[(round(f[0]-u[0]*w),round(f[1]-u[1]*w))]+pts+[(round(f[0]+u[0]*w),round(f[1]+u[1]*w))]
    # the old corners eaten by the mouth go
    keep=[p for p in B[:i+1] if hypot(p[0]-f[0],p[1]-f[1])>w or not dans(*p,pts)];return keep+pts+B[i+1:]
B2=tour(B,(710,-330),46,34);B2=tour(B2,(-66,476),32,24)
C=json.load(open(S+"tout/data/m2_carte.json"))
for n,l in(('maisons',[(b['n'],b['x'],b['y']) for b in C['bat']]),('route phare',[('r',p[0],p[1]) for p in P['routes'][36]])):print(n,'dehors avant',sum(not dans(x,y,B) for _,x,y in l),'apres',[(q,x,y) for q,x,y in l if not dans(x,y,B2)][:5])
import random
print('dedans avant, dehors apres :',sum(dans(x,y,B) and not dans(x,y,B2) for x,y in((random.uniform(-768,768),random.uniform(-768,768)) for _ in range(20000))),'max',max(abs(v) for p in B2 for v in p),len(B),len(B2))
O=json.load(open(S+"robots/poses.json")) if os.path.exists(S+"robots/poses.json") else {}
O.setdefault("remplace",{})["zone/bord"]=[list(p) for p in B2];json.dump(O,open(S+"robots/poses.json","w"))
