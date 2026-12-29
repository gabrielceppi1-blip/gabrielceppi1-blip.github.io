"""trouve_qt.py <pret> : une place pour le coffre-fort contre un mur du rez-de-chaussee de la banque -> donnees/coffre_qt.json [x, y, z, tour] (repere de la banque)"""
import sys;from plan_qt import *
PR=sys.argv[1].rstrip('/')+'/';C=json.load(open(PR+'m2_carte.json'));H,_=lis_sol(PR+'m2_sol.bin.gz',C);q=C['inst'][BANQUE][0];M=Monde(PR,C,H,q[0],q[1],q[2]-1,q[2]+5,11,sauf=('entrepot_qt_coffre',));V=M.marche(*W(q,-.7,1.3,.3));print('cases atteintes',len(V));B=[]
sol={};[sol.setdefault((a,c),k) for a,c,k in V if abs(k*M.p+M.o[2]-q[2]-.2)<.3]
occ=lambda x,y,z:(lambda i:M.O[i] if all(0<=v<n for v,n in zip(i,M.O.shape)) else True)(M.ou(*W(q,x,y,z)))
for t in(0,90,180,270):
    g=math.radians(t);c,s=math.cos(g),math.sin(g);f=lambda x,y,X,Y:(X+x*c-y*s,Y+x*s+y*c)
    for X in np.arange(-6.8,6.81,.1):
        for Y in np.arange(-5.8,5.81,.1):
            i=M.ou(*W(q,*f(0,-1.1,X,Y),0))[:2]
            if i not in sol: continue
            z=(sol[i]+1)*M.p+M.o[2]-q[2];vide=not any(occ(*f(x,y,X,Y),z+h) for x in np.arange(-.6,.61,.12) for y in np.arange(-.42,.40,.12) for h in(.25,.5,.8,1.1,1.4))
            if not vide: continue
            dos=np.mean([occ(*f(x,.42+e,X,Y),z+h) or occ(*f(x,.52+e,X,Y),z+h) for x in(-.45,-.15,.15,.45) for h in(.3,.7,1.1,1.35) for e in(0,.06)]);dev=np.mean([M.ou(*W(q,*f(x,y,X,Y),0))[:2] in sol for x in(-.6,-.3,0,.3,.6) for y in(-.95,-1.3,-1.6)])
            if dos>.95 and dev>.95: B.append((round(math.hypot(X+.7,Y-1.3),2),round(X,2),round(Y,2),round(z,2),t))
B.sort(reverse=True);print(len(B),'places',B[:4],B[-3:]);b=B[len(B)//3];json.dump([b[1],b[2],b[3],b[4]],open(D+'donnees/coffre_qt.json','w'));print('choisie',b)
