"""terrain_libre.py : ou la foret peut aller (1 m par case, zone Z) -> libre.npz. Lit la map posee (essai/), ne pose rien."""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
from outil import *
from scipy.ndimage import distance_transform_edt as edt
def fenetre(X,x0,x1,y0,y1):
    """masques nord en haut, 1 m : D = dictionnaire de distances (m) : voie, dur (batiment ou objet), bot (lien), eau, pente, lieu"""
    xs=np.arange(x0,x1+1);ys=np.arange(y1,y0-1,-1);G=np.stack(np.meshgrid(xs,ys),-1).reshape(-1,2).astype(float);sh=(len(ys),len(xs))
    d,k=X.TV.query(G);o={'xs':xs,'ys':ys,'voie':(d-X.V[k,2]).reshape(sh)}
    sy=slice(R_-y1,R_-y0+1);sx=slice(x0+R_,x1+R_+1);H=X.H[sy,sx];E=X.E[sy,sx];o['H']=H;gy,gx=np.gradient(H);o['pente']=np.hypot(gx,gy);o['eau']=edt(~((E>H+.02)|(H<.5)))
    nat=('buisson','herbe','fleur','souche','rocher_0');m=np.full(sh,99.)
    for a in X.O:
        n=a[3];x,y=a[0],a[1]
        if not(x0-30<x<x1+30 and y0-30<y<y1+30) or n.startswith(nat): continue
        b=X.DI.get(n)
        if n.startswith(('arbre','sapin')): continue
        r=min(a[2],30.);i0,i1=max(0,int(y1-y-r-12)),min(sh[0],int(y1-y+r+13));j0,j1=max(0,int(x-x0-r-12)),min(sh[1],int(x-x0+r+13))
        if i0<i1 and j0<j1: q=np.hypot(xs[None,j0:j1]-x,ys[i0:i1,None]-y)-r;m[i0:i1,j0:j1]=np.minimum(m[i0:i1,j0:j1],q)
    o['dur']=m;bp=np.array([p[:2] for p in X.PL['bots']['points']]);li=np.array(X.PL['bots']['liens']);a,b=bp[li[:,0]],bp[li[:,1]];ok=((np.minimum(a,b)<[x1+5,y1+5])&(np.maximum(a,b)>[x0-5,y0-5])).all(1);B=np.ones(sh,bool)
    for p,q in zip(a[ok],b[ok]):
        n=int(np.hypot(*(q-p))/.5)+2;t=np.linspace(0,1,n)[:,None];c=p*(1-t)+q*t;i=np.round(y1-c[:,1]).astype(int);j=np.round(c[:,0]-x0).astype(int);g=(i>=0)&(i<sh[0])&(j>=0)&(j<sh[1]);B[i[g],j[g]]=0
    o['bot']=edt(B);xx,yy=np.meshgrid(xs,ys);o['cercle']=JR-np.hypot(xx-JX,yy-JY);return o
if __name__=='__main__':
    X=Map(D+'/essai/pret',D+'/essai/data')
    for nom,b in(('foret',(420,800,385,790)),('v1v6',(-260,20,640,810))):
        o=fenetre(X,*b);np.savez_compressed(D+'/libre_%s.npz'%nom,**o)
        ok=(o['voie']>3)&(o['dur']>3)&(o['eau']>2)&(o['cercle']>4)&(o['pente']<.75);T=[(q[0],q[1]) for n,l in X.C['inst'].items() if n.startswith(('arbre','sapin')) for q in l if q[2]>-100 and b[0]<q[0]<b[1] and b[2]<q[1]<b[3]]
        print(nom,ok.shape,'libre m2',ok.sum(),'dont loin des bots 2 m',(ok&(o['bot']>2)).sum(),'arbres deja',len(T))
        s=8;A=ok[:ok.shape[0]//s*s,:ok.shape[1]//s*s].reshape(ok.shape[0]//s,s,-1,s).mean((1,3));V=(o['voie']<=0)[:A.shape[0]*s,:A.shape[1]*s].reshape(A.shape[0],s,-1,s).max((1,3));HH=o['H'][:A.shape[0]*s:s,:A.shape[1]*s:s]
        N_=np.zeros(A.shape,int)
        for x,y in T:
            i,j=int((b[3]-y)//s),int((x-b[0])//s)
            if i<A.shape[0] and j<A.shape[1]: N_[i,j]+=1
        for i in range(A.shape[0]): print('%4d '%(b[3]-i*s)+''.join('=' if V[i,j] else '#' if A[i,j]<.15 else 'o' if A[i,j]<.6 else str(min(9,N_[i,j])) if N_[i,j] else '.' for j in range(A.shape[1])),int(HH[i].min()),int(HH[i].max()))
    P=np.array([[q['x'],q['y']] for q in X.C['bat']]);print([(q['n'],round(q['x']),round(q['y'])) for q in X.C['bat'] if 420<q['x']<800 and 385<q['y']<790][:40])
