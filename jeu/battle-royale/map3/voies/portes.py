from bases import *
L=[];tot=0
def pres(p): return min(PL,key=lambda n:math.hypot(PL[n][0]-p[0],PL[n][1]-p[1]))
for w in W0:
    p=np.array(w['P'])*[1,-1];q=np.stack(TS.T(*p.T),1);d=at(DL,*q.T)<.5;r=np.hypot(*(q-[JX,JY]).T)
    a=None;k=np.flatnonzero(np.diff(d.astype(int)))
    b=[0,*(k+1),len(p)]
    for i,j in zip(b,b[1:]):
        if d[i]: continue
        g=[i>0,j<len(p)];m=q[(i+j)//2];L.append((w['nom'],w['genre'],w['l'],j-i,g,pres(q[i]) if g[0] else tuple(q[i].round().tolist()),pres(q[min(j,len(q)-1)]) if g[1] else tuple(q[j-1].round().tolist()),round(float(r[i:j].min()))))
L=[l for l in L if l[7]<JR+90]
print(len(L),'morceaux dehors');
for l in L: print(l[0],l[1][:2],l[2],'%dm'%l[3],l[5],'->',l[6])
