import sys
exec(open('enferme.py').read().split("J=json.load(open(MES))")[0])
import collections
for x0,y0,z0 in((-77.1,-434.9,11.6),(360,-264,14.9),(361.7,-270.8,15.3),(-125.4,-461.1,19.0),(388.,-32.2,85.7),(78.3,794.,56.2),(80.9,796.1,57.2),(117.1,817.9,56.2),(179.6,789.,56.2)):
    z=appui(x0,y0,z0+.5,A[0],A[2],A[3],A[4],MT);a,s,Q=fuite(x0,y0,z,*A[:5],MT,ro,2.0,9000);k=collections.Counter();bas=[]
    for w in Q:
        for u,v in((.25,0),(-.25,0),(0,.25),(0,-.25)):
            f=appui(w[0]+u,w[1]+v,w[2]+2.,A[0],A[2],A[3],A[4],MT);t=touche(w[0]+u,w[1]+v,f+.5,f+1.65,.27,*A[:4],ro,-1)
            if t[0]<.27: k[NO[int(t[5])]]+=1
    print((x0,y0,z0),'cases',a,'sorti',s,'x',Q[:,0].min().round(1),Q[:,0].max().round(1),'y',Q[:,1].min().round(1),Q[:,1].max().round(1),'z',Q[:,2].min().round(1),Q[:,2].max().round(1),k.most_common(4))
