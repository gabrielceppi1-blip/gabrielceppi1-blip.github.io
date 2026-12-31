"""diag_ht.py nom… : un batiment seul sur un sol plat ; surface atteinte a pied, metre par metre (apres sec.py)"""
import sys,numpy as np
N_=sys.argv[1:];sys.argv=['x','/tmp/claude-0/s/676820219990/scratchpad/equipes/final/pret3'];import verifie_ht as Q
for n in N_:
    V=np.zeros((240,240,132),bool);Q.U0=Q.V0=-30.;Q.NU=Q.NV=240;V[:,:,:27]=True;Q.met(V,'entrepot_ht_'+n,0.,0.,0.,0);cor=V.copy()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)): cor|=np.roll(V,(a,b),(0,1))
    vu=Q.inonde(V,cor,8,8,27,3);r=np.hypot(*np.meshgrid(np.arange(240)*.25-30,np.arange(240)*.25-30,indexing='ij'))<19;print(n,{round(k*.25-7,1):round(float(vu[:,:,k:k+4][r].any(1).sum()/16)) for k in range(28,130,4) if vu[:,:,k:k+4][r].any()})
