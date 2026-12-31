"""piege.py : endroits « ferme » -> avec quel saut on en sort (3 m et plus : piece fermee ou fosse), a ciel ouvert ou non, sol sous la terre ?"""
import sys,os
exec(open('enferme.py').read().split("J=json.load(open(MES))")[0])
import glob
R=[r for f in sorted(glob.glob('enferme_*.json')) for r in json.load(open(f)) if r[1]!='sort']
@njit
def plafond(x,y,z,T,c,L):
    i,j=int((x-O0)/G),int((y-O0)/G);h=1e9
    for r in range(c[i*N+j],c[i*N+j+1]):
        t=T[L[r]];d=(t[1,1]-t[2,1])*(t[0,0]-t[2,0])+(t[2,0]-t[1,0])*(t[0,1]-t[2,1])
        if abs(d)<1e-7: continue
        a=((t[1,1]-t[2,1])*(x-t[2,0])+(t[2,0]-t[1,0])*(y-t[2,1]))/d;b=((t[2,1]-t[0,1])*(x-t[2,0])+(t[0,0]-t[2,0])*(y-t[2,1]))/d
        if a<0 or b<0 or a+b>1: continue
        v=a*t[0,2]+b*t[1,2]+(1-a-b)*t[2,2]
        if v>z+1.7: h=min(h,v)
    return h
for p,q,n,nv,c in R:
    if p[3]>1 and n<25: continue
    z=appui(p[0],p[1],p[2]+.5,A[0],A[2],A[3],A[4],MT);H_=A[4][int(1280-p[1]),int(1280+p[0])];s0=None
    for s in (1.4,1.8,2.4,3.2,4.5):
        a,s_,Q=fuite(p[0],p[1],z,*A[:5],MT,ro,s,9000)
        if s_ or a>max(900,3*n+50): s0=s;break
    a,s_,Q=fuite(p[0],p[1],z,*A[:5],MT,ro,1.1,9000);ciel=np.mean([plafond(*w,A[0],A[2],A[3])>1e8 for w in Q])
    x,y=p[:2];o=sorted((math.hypot(q_[0]-x,q_[1]-y)-min(rayon(m),18)*.7,m) for m,I in INST.items() if m in KIT and not NATUR.match(m) for q_ in I if math.hypot(q_[0]-x,q_[1]-y)<30)[:3]
    print(int(p[3]),[round(v,1) for v in p[:3]],'cases',n,'sol-terre',round(float(z-H_),1),'saut pour sortir',s0,'ciel %.2f'%ciel,np.ptp(Q[:,:2],0).round(1),[m for _,m in o])
