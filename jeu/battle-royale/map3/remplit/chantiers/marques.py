"""marques.py : les traits des cases des parkings neufs (marques.json), poses sur le SOL aplani des cours (pas de route dessous, donc forme() de routes/pose.py n'y peut rien). A brancher dans routes/pose.py, voir MEMO.md point 4."""
import json,math,os,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
def pose(F_,ATL,H=None):
    H=np.load(S+'serre/sol_neuf.npz')['H'].astype('f8') if H is None else H
    def sol(x,y): u,v=x+1280,1280-y;i,j=int(v),int(u);f,g=v-i,u-j;return (H[i,j]*(1-g)+H[i,j+1]*g)*(1-f)+(H[i+1,j]*(1-g)+H[i+1,j+1]*g)*f
    I=os.path.dirname(os.path.abspath(__file__))+'/';M=json.load(open(I+'marques.json'))+json.load(open(I+'trous.json'))      # trous : nids-de-poule des routes en travaux, avec la hauteur de la route aux 4 coins
    for im,x,y,ex,ey,w,h,*Z in M:
        x0,y0,x1,y1=ATL[im];K=[(x+ey*a*w/2+ex*b*h/2,y-ex*a*w/2+ey*b*h/2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
        V=np.array([[p,(Z[0][i] if Z else sol(p,q))+.02,-q] for i,(p,q) in enumerate(K)]);n=np.cross(V[1]-V[0],V[3]-V[0]);n=n/np.linalg.norm(n)*(1 if n[1]>0 else -1)
        F_.append((V,np.tile(n,(4,1)),np.array([[x0/2048,y1/1024],[x1/2048,y1/1024],[x1/2048,y0/1024],[x0/2048,y0/1024]]),np.array([(0,1,2),(0,2,3)]),[255,128,128,242],im))
    return len(M)
if __name__=='__main__': F=[];print(pose(F,{'peint':(300,925,724,1000),**{'trou%d'%i:(i*512,0,i*512+512,512) for i in range(4)}}),'traits',F[0][0].round(2).tolist())
