"""bases.py : ce qui est commun. Masques des lieux dans la map serree, portes (la ou une rue sort d'un lieu), eau, groupes."""
import sys,json,math,os,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'serre')
import tisse as TS
from scipy.ndimage import distance_transform_edt as edt
N,R_=2561,1280;JX,JY,JR=165.,70.,822.
W0=json.load(open(S+'serre/etat_31/pret/m2_reseau.json'))['W'];Q=json.load(open(S+'serre/blocs.json'))
# masque des lieux [ligne nord][colonne], dans la map serree
bl=np.repeat(np.repeat(TS.BLOC>=0,8,0),8,1)[:N,:N];bn=np.zeros((N,N),bool);I=np.argwhere(bl);u=TS.U[I[:,0],I[:,1]].round().astype(int);k=I+u;k=k[((k>=0)&(k<N)).all(1)];bn[k[:,0],k[:,1]]=1
from scipy.ndimage import binary_closing
LIEU=binary_closing(bn,iterations=2).T[::-1].copy();DL=edt(~LIEU).astype('f4')
at=lambda F,x,y:F[np.clip(np.round(R_-np.asarray(y)).astype(int),0,N-1),np.clip(np.round(np.asarray(x)+R_).astype(int),0,N-1)]
noms=[b['nom'] for b in Q['lieux']];CT=[np.array(b['contour'])+b['d'] for b in Q['lieux']]
P=S+'serre/etat_31/pret/';_C=json.load(open(P+'m2_carte.json'));C={'riviere':[[*map(float,TS.T(a[0],a[1])),a[2]] for a in _C['riviere']],'lacs':[dict(l,contour=[[*map(float,TS.T(*q))] for q in l['contour']]) for l in _C['lacs']]}
PL={q[0]:[float(v) for v in TS.T(q[1],q[2])] for q in json.load(open(P+'m2_jeu.json'))['noms']}
