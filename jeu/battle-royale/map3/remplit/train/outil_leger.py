"""sol et eau de la map posee, sans rien d'autre (outil.Map prend 10 s)"""
import numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';H=np.load(S+'serre/sol_neuf.npz')['H']
def _i(F,x,y):
    v,u=1280-np.asarray(y,float),np.asarray(x,float)+1280;i,j=np.floor(v).astype(int),np.floor(u).astype(int);f,g=v-i,u-j;return(F[i,j]*(1-g)+F[i,j+1]*g)*(1-f)+(F[i+1,j]*(1-g)+F[i+1,j+1]*g)*f
sol=lambda x,y:_i(H,x,y)
_b=np.load(S+'train/base_train.npz')['eau']
def eau(x,y):
    """hauteur de l'eau (la mer = 0 ; riviere : le sol + 1.2 environ), -99 a sec"""
    k=_b[np.round((np.asarray(x)+1280)/2).astype(int),np.round((np.asarray(y)+1280)/2).astype(int)];return np.where(k,np.maximum(0,sol(x,y)+1.2),-99.)
