# Which big things go into each other on the small maps (seen from above, exact rectangles)? python3 croise.py plans.json
import json,sys,math
J=json.load(open(sys.argv[1]));tot=0
SKIP=('arbre','sapin','rocher','botte','voie','train','muret','grillage','cloture','palissade','heliport','grue','helico','tuyaux_haut','fontaine','pylone')
def R(o):
    K,x,y,z,a,s,x0,y0,x1,y1,h=o;a=math.radians(a);c,q=math.cos(a),math.sin(a);return [(x+(u*c-v*q)*s,y+(u*q+v*c)*s) for u,v in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],(c,q)
def sep(A,B):
    P,(c,q)=A;Q,(d,e)=B;m=1e9
    for ax in((c,q),(-q,c),(d,e),(-e,d)):
        p=[u*ax[0]+v*ax[1] for u,v in P];r=[u*ax[0]+v*ax[1] for u,v in Q];g=min(max(p),max(r))-max(min(p),min(r))
        if g<=0: return 0
        m=min(m,g)
    return m
for i,m in J.items():
    L=[o for o in m['L'] if o[8]-o[6]>4 and o[9]-o[7]>4 and not o[0].startswith(SKIP)];B=[R(o) for o in L];out=[]
    for a in range(len(L)):
        for b in range(a+1,len(L)):
            if abs(L[a][1]-L[b][1])>45 or abs(L[a][2]-L[b][2])>45: continue
            g=sep(B[a],B[b])
            if g>.5: out.append(f"{L[a][0]}({L[a][1]:.0f},{L[a][2]:.0f})×{L[b][0]}({L[b][1]:.0f},{L[b][2]:.0f}) {g:.1f}")
    tot+=len(out);print(i,len(out),' | '.join(out)[:420])
print('total',tot)
