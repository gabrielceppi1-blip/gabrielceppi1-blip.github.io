"""ouvre_bouches.py <pret> [data] : decoupe TOUT ce que m2_voies dessine sur les bouches du metro (tremie + dallage de la bouche) ; triangles tailles au ras du dallage, le reste de la rue intact. A lancer apres remplit/pose.py, juste avant donnees3. Relancable (rien a couper = rien d'ecrit)."""
import sys,json,gzip,os,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI);import plan_mt as P
from mesure_bouches import lis,pts,local,touche
def taille(p,ax,s,v):
    """polygone p (n sommets : l,t puis donnees) -> (partie dehors, partie dedans) de la droite s*p[ax]<=s*v"""
    D,I=[],[]
    for a,b in zip(p,np.roll(p,-1,0)):
        x,y=s*(a[ax]-v),s*(b[ax]-v);(D if x>0 else I).append(a)
        if x*y<0: c=a+(b-a)*(x/(x-y));D.append(c);I.append(c)
    return D,I
def ouvre(J,O):
    """(formes, octets, bilan) ; ordre des formes garde : les nappes des autres equipes restent en fin de fichier"""
    B=[P.bouche(n) for n in P.BOU];R=[np.array(P.tour(b))+[.01,-.01,.01,-.01] for b in B];N={};bil=[]
    for i,f in enumerate(J):
        x0,x1,y0,y1=f['mn'][0],f['mn'][0]+f['sz'][0],-f['mn'][2]-f['sz'][2],-f['mn'][2]
        for n,b,r in zip(P.BOU,B,R):
            c=b['P']((r[0]+r[1])/2,0)
            if not(x0-7<c[0]<x1+7 and y0-7<c[1]<y1+7): continue
            if i not in N:
                e='<i2' if f['m'].startswith('sol_') else 'u1';V=[np.frombuffer(O,t,f['nv']*k,f[q]).reshape(-1,k).astype('f8') for q,t,k in(('p','<u2',3),('q','i1',4),('u','<f4',2),('b',e,4))]
            A=np.concatenate(N[i][0] if i in N else V,1);X=N[i][1] if i in N else np.frombuffer(O,'<u2',f['ni'],f['x']).reshape(-1,3);w=A[:,:3]/65535*f['sz']+f['mn'];L=local(b,np.c_[w[:,0],-w[:,2],w[:,1]]);k=touche(L[X],r)
            if not k.any(): continue
            neuf=[];nx=[];o=len(A)
            for t in X[k]:
                p=np.c_[L[t],A[t]]
                for ax,s,v in((0,-1,r[0]),(0,1,r[1]),(1,-1,r[2]),(1,1,r[3])):
                    D,p=taille(p,ax,s,v)
                    if len(D)>2: nx+=[(o,o+j,o+j+1) for j in range(1,len(D)-1)];neuf+=[q[2:] for q in D];o+=len(D)
                    if len(p)<3: break
                    p=np.array(p)
            A=np.concatenate([A,np.array(neuf).reshape(-1,A.shape[1])]);X=np.concatenate([X[~k],np.array(nx,int).reshape(-1,3)]);u,z=np.unique(X,return_inverse=True);A=A[u];X=z.reshape(-1,3)      # sommets devenus inutiles retires
            assert len(A)<65536;N[i]=(np.split(A,(3,7,9),1),X);bil.append((n,f['n'],f.get('lieu',''),int(k.sum()),len(nx)))
    if not N: return J,O,bil
    S=bytearray();F=[]
    def met(b):
        while len(S)%4: S.append(0)
        r=len(S);S.extend(b);return r
    for i,f in enumerate(J):
        f=dict(f);e=8 if f['m'].startswith('sol_') else 4
        if i in N:
            V,X=N[i]
            if not len(X): continue
            f.update(nv=len(V[0]),ni=int(X.size));D=[np.round(V[0]).astype('<u2'),np.round(V[1]).astype('i1'),V[2].astype('<f4'),np.round(V[3]).astype('<i2' if e==8 else 'u1'),X.astype('<u2')];f.update({q:met(d.tobytes()) for q,d in zip('pqubx',D)})
        else: f.update({q:met(O[f[q]:f[q]+n]) for q,n in(('p',6*f['nv']),('q',4*f['nv']),('u',8*f['nv']),('b',e*f['nv']),('x',2*f['ni']))})
        F.append(f)
    return F,bytes(S),bil
if __name__=='__main__':
    A=sys.argv[1].rstrip('/')+'/';J,O=lis(A);F,S,bil=ouvre(J,O)
    if bil:
        for f,d in((A+'m2_voies.bin.gz',gzip.compress(S,9,mtime=0)),(A+'m2_voies.json',json.dumps(F,separators=(',',':')).encode())): open(f+'.tmp','wb').write(d);os.replace(f+'.tmp',f)
    print('bouches ouvertes :',bil or 'deja propres, rien a couper');assert not ouvre(F,S)[2],'il reste des triangles sur une bouche'
