"""croise.py : boites des objets poses dans le metro qui se coupent (entre eux, avec la rame, avec les murs) ou qui bouchent une porte"""
import pose_metro as PM,plan_mt as P,json
D={};[D.update(json.load(open(P.S+f))) for f in('plein/dims.json','remplit/modeles/dims_rp.json','remplit/idees/dims_id.json','remplit/modeles2/dims_nu.json','remplit/metro/kit/dims_mt.json')]
L=[];K=PM.places()
for m,x,y,z,a in K[0]:
    u,v=P.monde((0,0),-P.AX,x-P.A[0],y-P.A[1]);assert m in D,m
    if m.startswith('mt_') and 'sieges' not in m and 'rame' not in m: continue
    d=D[m];c=[P.monde((u,v),a-P.AX,p,q) for p in(d[0][0],d[1][0]) for q in(d[0][1],d[1][1])];L.append((m,min(p[0] for p in c),max(p[0] for p in c),min(p[1] for p in c),max(p[1] for p in c),z-P.ZR+d[0][2],z-P.ZR+d[1][2]))
for x,y,z,_,_ in K[1]: u,v=P.monde((0,0),-P.AX,x-P.A[0],y-P.A[1]);L.append(('coffre',u-.45,u+.45,v-.35,v+.35,z-P.ZR,z-P.ZR+.6))
n=0
for i,a in enumerate(L):
    for b in L[:i]:
        if min(a[2],b[2])-max(a[1],b[1])>.02 and min(a[4],b[4])-max(a[3],b[3])>.02 and min(a[6],b[6])-max(a[5],b[5])>.03 and not('rame' in a[0]+b[0] and 'coffre' in a[0]+b[0]): n+=1;print('CROISE',a[0],b[0],round(a[1],1),round(a[3],1))
    for c in((0,15,1),(0,-10,-1),(160,-10,1),(160,-15,-1)):
        if a[1]<c[0]+c[1]+1.7 and a[2]>c[0]+c[1]-1.7 and a[4]*c[2]>3.6 and min(abs(a[3]),abs(a[4]))<7.4 and a[3]*c[2]>-9 and (a[3]+a[4])*c[2]>7 and 'rame' not in a[0]: n+=1;print('PORTE',a[0],round(a[1],1),c)
    if max(abs(a[3]),abs(a[4]))>7.31 and 0: print('MUR',a)
print(len(L),'objets,',n,'conflits')
