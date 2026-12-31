"""diag.py : jusqu'ou l'on monte dans chaque batiment (le point atteint le plus haut, et ce qui bouche autour)"""
import sys;sys.argv=['x','../essai/pret3']
from verifie_pr import *
import verifie_pr as M
H,S=ouvre_sol();M.ZL=ZL=LB.refait(H,S,G);aj=json.load(open(D+'donnees/ajouts_pr.json'));u,v,x,y,h,gz,V=etat(list(LB.I)+aj,H,G);VT=V|(np.arange(NZ)[None,None]<gz[...,None]);cor=VT.copy()
for a,b in((1,0),(-1,0),(0,1),(0,-1)): cor|=np.roll(VT,(a,b),(0,1))
cel=lambda a,b,c:(int((a-U0)/E),int((b-V0)/E),int(round((c-Z0)/E)));s=cel(-49.,-8.,0);vu=inonde(VT,cor,s[0],s[1],int(gz[s[0],s[1]]),3)

b=PB.BAT['phare'];i,j,_=cel(b['u'],b['v'],0)
for z in(.3,.9,1.5,2.1):
    k=cel(0,0,z)[2];print('z',z)
    for J in range(j+13,j-14,-1): print(''.join('O' if vu[I,J,k-1:k+2].any() else '#' if VT[I,J,k+2] else '.' for I in range(i-17,i+17)))
