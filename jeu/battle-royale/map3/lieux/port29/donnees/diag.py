"""diag.py : jusqu'ou l'on monte dans chaque batiment (le point atteint le plus haut, et ce qui bouche autour)"""
import sys;sys.argv=['x','../essai/pret3']
from verifie_pr import *
import verifie_pr as M
H,S=ouvre_sol();M.ZL=ZL=LB.refait(H,S,G);aj=json.load(open(D+'donnees/ajouts_pr.json'));u,v,x,y,h,gz,V=etat(list(LB.I)+aj,H,G);VT=V|(np.arange(NZ)[None,None]<gz[...,None]);cor=VT.copy()
for a,b in((1,0),(-1,0),(0,1),(0,-1)): cor|=np.roll(VT,(a,b),(0,1))
cel=lambda a,b,c:(int((a-U0)/E),int((b-V0)/E),int(round((c-Z0)/E)));s=cel(-49.,-8.,0);vu=inonde(VT,cor,s[0],s[1],int(gz[s[0],s[1]]),3)
for n in('cargo','grue_a','grue_b','capi','filets','phare','chalutier','hangar','criee','douane'):
    b=PB.BAT[n];r=max(max(map(abs,p)) for p in b['P'])+3;i,j,_=cel(b['u'],b['v'],0);q=int(r/E);qi,qj=max(0,i-q),max(0,j-q);w=vu[qi:i+q,qj:j+q];k=np.nonzero(w.any((0,1)))[0].max();P=np.argwhere(w[:,:,k])[0];U_=(P[0]+qi)*E+U0+.12-b['u'];V_=(P[1]+qj)*E+V0+.12-b['v'];g=-math.radians(b['a']);X,Y=U_*math.cos(g)-V_*math.sin(g),U_*math.sin(g)+V_*math.cos(g)
    print('%-9s'%n,'plus haut %.1f en local (%.1f, %.1f)'%(k*E+Z0-LB.ZB[n],X,Y),' '.join('%+.1f:%d'%(z,w[:,:,cel(0,0,LB.ZB[n]+z)[2]-1:cel(0,0,LB.ZB[n]+z)[2]+2].any(2).sum()*E*E) for z in b['Z']))
    if k*E+Z0-LB.ZB[n]<b['Z'][-1]-.6: I_,J_=P[0]+qi,P[1]+qj;print('   libre au-dessus, autour (x de -1 a +1 m) :',[''.join('#' if VT[a_,J_,k+e] else 'o' if cor[a_,J_,k+e] else '.' for a_ in range(I_-4,I_+5)) for e in(0,2,4,6,8)],[''.join('#' if VT[I_,a_,k+e] else 'o' if cor[I_,a_,k+e] else '.' for a_ in range(J_-4,J_+5)) for e in(0,2,4,6,8)])
