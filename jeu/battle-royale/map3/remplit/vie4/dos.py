"""dos.py : de quel cote est le dos de chaque meuble (0=+x 90=+y 180=-x 270=-y) : vote des exemplaires deja poses contre un mur, et forme (cote le plus haut). -> dos.json"""
from grille import *
import re
def vis(n):
    f,a=KIT[n];P=a['parts'];P=P.get('near') or P.get('pres') or next(iter(P.values()));O=[]
    with open(f,'rb') as h:
        for k in P:
            LG=(k['r']-k['p'])//k['n'];h.seek(k['p']);B=h.read(k['n']*LG);q=np.frombuffer(B,'<u2').reshape(-1,LG//2)[:,:3] if LG!=12 else None
            O.append(q/65535.*np.array(k['sz'])+np.array(k['mn']) if LG!=12 else np.frombuffer(B,'<f4').reshape(-1,3))
    return np.concatenate(O)
if __name__=='__main__':
    L=sys.argv[1].split(',');V={n:[] for n in L};bat=[(n,q) for n,q,_ in INST if n.startswith('entrepot_') and not re.search('sol|dalle|mur|marches|cour|rails',n)]
    for n in L:
        for q in C['inst'].get(n,[])[:40]:
            if q[2]<-100: continue
            a,b=np.array(DI[n][:2]);h=min(.45,(b[2]-a[2])*.6);T=[]
            for k in voisins(q[0],q[1],3.):
                m,p,_=INST[k]
                if p is not q and m.startswith(('entrepot','maison')) and len(col(m)): T.append(loc(tourne(col(m),p),q))
            if not T: continue
            T=np.concatenate(T);e=np.array([3,3,2.]);T=T[((T.max(1)>-e)&(T.min(1)<e)).all(1)]
            if not len(T): continue
            A=np.zeros((60,60,20),'u1');Z=np.full(A.shape,-1e9,'f4');remplit(T,A,Z,np.array([-3,-3,-2.]),.1,.2,.98);M=A[:,:,int((h+a[2]+2)/.2)]>0;s=ec(q);r=[]
            x0,y0,x1,y1=[int((v*s+3)/.1) for v in(a[0],a[1],b[0],b[1])]
            for w in(M[max(x1,0):x1+4,y0+1:y1].any(0),M[x0+1:x1,max(y1,0):y1+4].any(1),M[max(x0-3,0):x0+1,y0+1:y1].any(0),M[x0+1:x1,max(y0-3,0):y0+1].any(1)): r.append(w.mean() if w.size else 0)
            r=np.array(r)
            if r.max()>.7: V[n]+=[int(i)*90 for i in np.nonzero(r>.7)[0]]
    J=json.load(open('dos.json')) if os.path.exists('dos.json') else {}
    for n in L:
        if n not in KIT: print(n,'INCONNU');continue
        v=vis(n);a,b=v.min(0),v.max(0);t=.18*(b-a);f=[v[v[:,0]>b[0]-t[0]],v[v[:,1]>b[1]-t[1]],v[v[:,0]<a[0]+t[0]],v[v[:,1]<a[1]+t[1]]];f=[round(float(np.quantile(k[:,2],.8)-a[2]),2) for k in f]
        c={k:V[n].count(k) for k in(0,90,180,270)};print('%-20s'%n,'z0 %.2f'%DI[n][0][2],'taille',[round(x,2) for x in (b-a)],'milieu',[round(x,2) for x in (a+b)[:2]/2],'votes',list(c.values()),'hauteurs',f)
