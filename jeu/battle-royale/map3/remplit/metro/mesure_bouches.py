"""mesure_bouches.py <pret> : tout triangle de m2_voies dessine au-dessus des tremies (par bouche et par forme). Lecture seule."""
import sys,json,gzip,numpy as np,plan_mt as P
def lis(A):
    J=json.load(open(A+'/m2_voies.json'));return J,gzip.open(A+'/m2_voies.bin.gz').read()
def pts(f,O): q=np.frombuffer(O,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*f['sz']+f['mn'];return np.c_[q[:,0],-q[:,2],q[:,1]]
def local(b,V):
    """repere de la sortie : l le long de l'escalier (vers le haut), t de cote"""
    o=np.array(b['P'](0,0));e=np.array(b['P'](1,0))-o;f=np.array(b['P'](0,1))-o;d=V[...,:2]-o;return np.stack([d@e,d@f],-1)
def rect(b,m=0.): return b['lo']-m,b['L']+0.,-b['lg']-m,b['lg']+m
def touche(L,r):
    """triangles (n,3,2) qui coupent le rectangle : axes separateurs"""
    a,b_,c,d=r;Q=np.array([[a,c],[b_,c],[b_,d],[a,d]]);ok=np.ones(len(L),bool)
    for ax in [np.array([1.,0]),np.array([0,1.])]: p=L@ax;q=Q@ax;ok&=(p.min(1)<q.max()-1e-3)&(p.max(1)>q.min()+1e-3)
    for i in range(3):
        e=L[:,(i+1)%3]-L[:,i];n=np.stack([-e[:,1],e[:,0]],1);p=np.einsum('nij,nj->ni',L,n);q=n@Q.T;ok&=(p.min(1)<q.max(1)-1e-6)&(p.max(1)>q.min(1)+1e-6)|(np.abs(n).sum(1)<1e-6)          # arete verticale : pas d'axe
    return ok
if __name__=='__main__':
    J,O=lis(sys.argv[1]);tot=0
    for n in P.BOU:
        b=P.bouche(n);zt=P.ZR+b['ztop'];print('==',n,'haut de rue %.2f'%zt)
        for i,f in enumerate(J):
            x0,x1,y0,y1=f['mn'][0],f['mn'][0]+f['sz'][0],-f['mn'][2]-f['sz'][2],-f['mn'][2];c=b['P'](b['lo']+2,0)
            if not(x0-6<c[0]<x1+6 and y0-6<c[1]<y1+6): continue
            V=pts(f,O);X=np.frombuffer(O,'<u2',f['ni'],f['x']).reshape(-1,3);T=V[X];k=touche(local(b,T),rect(b));z=T[k][...,2]
            if k.any(): tot+=k.sum();print('  %4d %-16s %-15s %-10s %3d tri z %.2f a %.2f'%(i,f['n'],f['m'],f.get('lieu',''),k.sum(),z.min()-zt,z.max()-zt))
    print('total',tot)
