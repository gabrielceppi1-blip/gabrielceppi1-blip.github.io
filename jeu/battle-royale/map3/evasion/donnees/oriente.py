"""oriente.py : matiere du sol sur la plage ; direction de la cabane (moins d arbres sous le plancher et sous la tyrolienne) ; plan du camp"""
from sol_ev import *
P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));H,K=lis_sol(P+'m2_sol.bin.gz',C);H=np.array(H,float)
q=lambda x,y:[int(K[c,R_-y,x+R_]) for c in range(len(K))]
print('sol plage',[(y,q(-528,y),round(H[R_-y,-528+R_],2)) for y in(-182,-176,-170,-164,-158,-152,-140)]);print('camp',q(-298,-284),'prairie',q(634,164),'foret',q(685,-273))
A=np.array([(o[0],o[1]) for n,L in C['inst'].items() if n.startswith(('arbre','sapin')) for o in L]);B=json.load(open(P+'m2_jeu.json'))['bots']['points'];B=np.array([p[:3] for p in B])
for X0,Y0 in((685,-273),(690,-268),(680,-278)):
    R=[];w=np.hypot(A[:,0]-X0,A[:,1]-Y0)<90;T=A[w]-[X0,Y0]
    for a in range(0,360,10):
        g=math.radians(a);u=T[:,0]*math.cos(g)+T[:,1]*math.sin(g);v=-T[:,0]*math.sin(g)+T[:,1]*math.cos(g);W=lambda u,v:(X0+u*math.cos(g)-v*math.sin(g),Y0+u*math.sin(g)+v*math.cos(g));z0=haut(H,X0,Y0)
        n1=int(((u>-6)&(u<19.5)&(abs(v)<6)).sum());autour=int(((u>-14)&(u<28)&(abs(v)<15)).sum())-n1;hs=[haut(H,*W(x,y))-z0 for x in(10.1,17.7) for y in(-3.5,3.5)]+[haut(H,*W(15.9,1.3))-z0]
        for L in(38,46,54):
          for th in(-30,-45,-60):
            t=math.radians(th);s=np.linspace(0,1,40);x=18+L*s*math.cos(t);y=-3.8+L*s*math.sin(t);h=np.array([haut(H,*W(i,j)) for i,j in zip(x,y)])-z0;za,zb=10.5,h[-1]+3.3;li=(za+(zb-za)*s-h)[:-1].min();d=np.min(np.hypot(u[:,None]-x[None],v[:,None]-y[None]),1);n2=int((d<2).sum())
            if max(map(abs,hs))<1.6 and li>3.0 and zb<8: R.append((n1*2+n2*3-autour*.6+max(map(abs,hs)),a,L,th,n1,n2,autour,round(float(li),1),round(float(zb),1),[round(float(k),1) for k in hs]))
    print((X0,Y0),sorted(R)[:4])
