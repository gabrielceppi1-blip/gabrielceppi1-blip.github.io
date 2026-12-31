"""terrain_rp.py <pret> : notre terrain (RP=…) -> essai/terrain_<sc>.npz, et mesures"""
import sys,json,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/reperes/';sys.path.insert(0,D+'donnees');P=sys.argv[1].rstrip('/')+'/'
import lieu_rp as LB,plan_rp as P0,plan_rp29 as PB
from scipy import ndimage as nd
C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C)
import os
AV=D+'donnees/avant_rp_%s.npz'%P0.SC
if os.path.exists(AV):
    z=np.load(AV);b=(slice(LB.I0,LB.I1),slice(LB.J0,LB.J1))
    if np.abs(H[b]-z['H1']).max()<.02: H[b]=z['H0'];S[(slice(None),)+b]=z['S0']
LB.refait(H,S,G);N=LB.NIV;c=N['change'];m=c>.05;h1=H[LB.I0:LB.I1,LB.J0:LB.J1];pe=np.hypot(*np.gradient(h1));d=h1-N['h0']
print(P0.NOM,'change',int(m.sum()),'m2, creuse',round(-d.min(),1),'monte',round(d.max(),1),'| route touchee de',round(N['route'],3),'| autres lieux',N['autres'],'| pente max sur les chemins',round(float(pe[LB.dPA<.8].max()),2),'pente > 1 :',int((pe[m]>1).sum()),'m2')
z=lambda A,u,v:nd.map_coordinates(A.astype(float),[LB.R_-P0.W(u,v)[1],P0.W(u,v)[0]+LB.R_],order=1);u,v=np.meshgrid(np.arange(-108,108.1,1.5),np.arange(-108,108.1,1.5),indexing='ij');np.savez_compressed(D+'essai/terrain_%s.npz'%P0.SC,u=u,v=v,z=z(H,u,v)-P0.ZL,t=z(S[0],u,v),g=z(S[11],u,v),r=np.minimum(9,z(np.pad(LB.NIV['dr'],((LB.I0,2561-LB.I1),(LB.J0,2561-LB.J1)),constant_values=99.),u,v)))
