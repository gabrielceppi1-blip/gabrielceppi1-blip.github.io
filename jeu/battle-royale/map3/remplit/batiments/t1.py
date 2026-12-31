import sys;V=sys.argv[1:];sys.argv=['x'];from cuire import *
for n in V:
    q=C['inst'][n][0];B=Bat(n,q)
    for L,M,F in B.niveaux():
        if (F[M]>=20).mean()<.6 or M.sum()<3000: continue
        N=Niveau(B,L,M,F,None);z=M&(N.ob>1.75);print(n,round(L,2),'aire',z.sum()/100,'interdit %.2f'%N.X[z].mean(),'pas %.2f'%dilate(N.pas,1.)[z].mean(),'portes %.2f'%dilate(N.D,1.2)[z].mean(),len(N.portes),'bots %d'%len(TB.query_ball_point(q[:2],15)))
