"""coffres.py : chaque coffre (butin des lieux, coffres a la main) : au sol, hors des murs, et un corps y vient a pied depuis un chemin de bot (marche de 25 cm, marche d'escalier 45 cm au plus)"""
from mesure import *;from scipy.spatial import cKDTree
T,K,OB=complete(*fait());c,L=range_(T);B=PL['bots'];Q_=np.array([p[:3] for p in B['points']],float);E_=np.array(B['liens']);a,b=Q_[E_[:,0]],Q_[E_[:,1]];n_=np.maximum(1,np.ceil(np.linalg.norm(b-a,axis=1)/.4)).astype(int);i_=np.repeat(np.arange(len(n_)),n_+1);k_=np.concatenate([np.arange(m+1)/m for m in n_]);BO=cKDTree(a[i_]+(b-a)[i_]*k_[:,None])
def plancher(P,h=.5):      # le dessus le plus haut, pas plus haut que z+h
    q=P.copy();q[:,2]+=.02;hs=sol(q[:,0],q[:,1]);su,_=dessous(q,-1,T,K,c,L,h);return np.maximum(np.where(hs<q[:,2]+h,hs,-1e9),su)
def libre(P,r=.27): return gene(P,T,K,c,L,.5,1.65)[0]>r
def marche(x,y,z,R=16.,pas=.25,maxi=9000):
    """(atteint, distance) depuis les cases libres a moins de 1,3 m du coffre"""
    v={};m=np.arange(-5,6);g=np.array([(i,j) for i in m for j in m if i*i+j*j<=27]);P=np.c_[x+g[:,0]*pas,y+g[:,1]*pas,np.full(len(g),z)];f=plancher(P);ok=(abs(f-z)<.6);P[:,2]=f;ok&=libre(P);F_=[(int(i),int(j),float(h)) for (i,j),h,o in zip(g,f,ok) if o]
    if not F_: return 0,'aucune case libre autour'
    for i,j,h in F_: v[(i,j,round(h/1.5))]=h
    t=0
    while F_ and len(v)<maxi:
        P=np.array([[x+i*pas,y+j*pas,h] for i,j,h in F_]);d,_=BO.query(P)
        if d.min()<.75: return 1,t*pas
        N_=[(i+a,j+b,h) for i,j,h in F_ for a,b in((1,0),(-1,0),(0,1),(0,-1)) if abs(i+a)*pas<R and abs(j+b)*pas<R];N_=list({(i,j,round(h/1.5)):(i,j,h) for i,j,h in N_ if (i,j,round(h/1.5)) not in v}.values())
        if not N_: break
        P=np.array([[x+i*pas,y+j*pas,h] for i,j,h in N_]);f=plancher(P,.45);ok=f>P[:,2]-1.2;P[:,2]=f;ok&=libre(P);F_=[]
        for (i,j,_),h,o in zip(N_,f,ok):
            k=(i,j,round(float(h)/1.5))
            if k not in v: v[k]=h;o and F_.append((i,j,float(h)))
        t+=1
    return 0,'enferme (%d cases)'%len(v)
if __name__=='__main__':
    A=[('main',*q) for q in PL['coffres_fixes']]+[(n,*q[:5]) for n,v in PL['butin_m'].items() for q in v['coffres']];ko=[]
    for n,x,y,z,r,*_ in A:
        f=plancher(np.array([[x,y,z]]))[0];d=gene(np.array([[x,y,z]]),T,K,c,L,.3,.8)[0][0];p=[]
        if f<z-.12: p.append('flotte %.2f'%(z-f))
        h=float(sol(x,y)[0])
        if d<.1: p.append('dans un mur %.2f'%d)
        m,q=marche(x,y,z)
        if not m: p.append(q)
        if p: ko.append([n,x,y,z,'; '.join(p)])
    print(len(A),'coffres ; mauvais',len(ko));[print(' ',*o) for o in ko];json.dump(ko,open('coffres_ko.json','w'))
