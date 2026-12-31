"""uv.py <pret> <data> : images floues ou etirees, a brancher juste apres « collisions » (avant donnees3, qui recopie les paquets). Relancable : tout est mesure avant d'etre touche.
 uv.json : facteurs {matiere:[u,v]}      morceaux etires de plus de 2,5 fois seulement (apres : 1 pour 1, donc plus jamais touches)
           boite {matiere:repetitions/m}  triangles dont l'image est ecrasee en trait (plus de 20 pour 1) : reprojetee a plat
           teintes {modele:matiere}       modele deplie en aplats de couleur : chaque couleur devient une tole peinte qui se repete (matiere_t0, _t1…)"""
import sys,os,json,glob,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';P=sys.argv[1].rstrip('/')+'/';D=sys.argv[2].rstrip('/')+'/';R=json.load(open(ICI+'uv.json'))
TA={'p':('<u2',4),'r':('i1',4),'u':('<f4',2),'c':('u1',4),'l':('<f4',2),'k':('u1',4)}
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def ecris(f,b):
    with open(f+'.tmp','wb') as h: h.write(b)
    os.replace(f+'.tmp',f)      # jamais a travers un lien
def lire(B,k,c): t,l=TA[c];return np.frombuffer(B,t,k['n']*l,k[c]).reshape(-1,l)
def rangs(B,k): return np.frombuffer(B,'<u4' if k['w'] else '<u2',k['i'],k['x']).reshape(-1,3).astype(int)
def place(B,k): return lire(B,k,'p')[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn'])
def grad(t,w):      # |grad u|, |grad v| et les deux etirements, par metre
    e1,e2=t[:,1]-t[:,0],t[:,2]-t[:,0];l=np.maximum(np.linalg.norm(e1,axis=1),1e-9);a=(e2*e1).sum(1)/l;b=np.maximum(np.linalg.norm(np.cross(e1,e2),axis=1)/l,1e-9)
    gx=(w[:,1]-w[:,0])/l[:,None];gy=((w[:,2]-w[:,0])-gx*a[:,None])/b[:,None];return np.stack([gx,gy],-1),l*b/2
def boite(t,rep):      # image a plat selon la face la plus proche ; coordonnees ramenees pres de zero
    n=np.abs(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]));a=n.argmax(1);h=np.where(a==0,1,0);v=np.where(a==2,1,2);i=np.arange(len(t))
    return np.stack([t[i,:,h],t[i,:,v]],-1)*rep
def morceau(B,k,tri,uv,m):      # nouveau morceau (a la fin du .bin) avec ces triangles et ces coordonnees
    I=rangs(B,k)[tri].reshape(-1);q=np.concatenate([I[:,None],np.round(uv.reshape(-1,2)*4096)],1);_,g,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);o=dict(k,m=m,n=len(g),i=len(I),w=int(len(g)>65535))
    for c in TA:
        if k.get(c) is not None: a=uv.reshape(-1,2)[g].astype('<f4') if c=='u' else lire(B,k,c)[I[g]];B.extend(b'\0'*(-len(B)%4));o[c]=len(B);B.extend(a.tobytes())
    B.extend(b'\0'*(-len(B)%4));o['x']=len(B);B.extend(inv.reshape(-1).astype('<u4' if o['w'] else '<u2').tobytes());return o
def couleurs(B,k,I,Im):      # couleur moyenne de l'image sous chaque triangle (0 a 1)
    w=np.random.default_rng(1).dirichlet([1,1,1],16);q=np.einsum('sk,tkd->tsd',w,lire(B,k,'u')[I])%1;h,l=Im.shape[:2];return Im[(q[...,1]*h).astype(int)%h,(q[...,0]*l).astype(int)%l].mean(1)
def familles(c,a,n):      # n couleurs au plus, par moyennes successives pesees par la surface
    G=[c[a.argmax()]]
    while len(G)<n:
        d=np.min([np.linalg.norm(c-g,axis=1) for g in G],0)
        if (d>.10).dot(a)<.01*a.sum(): break
        G.append(c[(d*a**.5).argmax()])
    G=np.array(G)
    for _ in range(12): q=np.linalg.norm(c[:,None]-G,axis=2).argmin(1);G=np.array([np.average(c[q==i],axis=0,weights=a[q==i]) if a[q==i].sum()>0 else G[i] for i in range(len(G))])
    return G
def kit(f):
    j=json.load(open(f));MA=j.get('mats') or {};b=open(f[:-5]+'.bin','rb').read();B=bytearray(b);vus={};N=[0,0,0]
    for n,a in j['assets'].items():
        te=R['teintes'].get(n);G=None
        for co,L in a['parts'].items():
            O=[]
            for k in L:
                m=k['m'];O.append(k)
                if k.get('u') is None or not k.get('i') or k['x']-k['u']!=k['n']*8: continue
                if m==te and co!='far':      # de loin la vieille image suffit, et un seul morceau
                    I=rangs(B,k);t=place(B,k)[I];ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2;c=couleurs(B,k,I,image(MA[m]['couleur']))
                    if G is None: G=familles(c,ar+1e-9,R['tole']['couleurs']);[MA.__setitem__(m+'_t%d'%i,dict(R['tole']['matiere'],teinte=[round(float(x),4) for x in lin(g)/lin(np.array(R['tole']['moyenne'])/255)])) for i,g in enumerate(G)]
                    q=np.linalg.norm(c[:,None]-G,axis=2).argmin(1);uv=boite(t,R['tole']['rep']);O.pop();O+=[morceau(B,k,q==i,uv[q==i],m+'_t%d'%i) for i in range(len(G)) if (q==i).any()];N[2]+=1;continue
                if m in R['facteurs']:
                    fa=np.array(R['facteurs'][m])
                    if (k['u'],k['n']) in vus: continue      # deux versions du modele sur les memes octets
                    I=rangs(B,k);J,ar=grad(place(B,k)[I],lire(B,k,'u')[I]*image(MA[m]['couleur']).shape[1::-1]);g=np.linalg.norm(J,axis=2);r=np.median((g[:,0]/np.maximum(g[:,1],1e-6))[ar>1e-4]) if (ar>1e-4).any() else 0
                    if 2.5<r<6.5: B[k['u']:k['u']+k['n']*8]=(lire(B,k,'u')*fa).astype('<f4').tobytes();N[0]+=1;vus[k['u'],k['n']]=1
                if m in R['boite']:
                    I=rangs(B,k);u=lire(B,k,'u')[I];t=place(B,k)[I];J,ar=grad(t,u);s=np.linalg.svd(J,compute_uv=False);w=(ar>R['boite_mini'])&(s[:,1]*20<np.maximum(s[:,0],1e-3))
                    if ar[w].sum()>1: O.pop();O.append(morceau(B,k,np.ones(len(I),bool),np.where(w[:,None,None],boite(t,R['boite'][m]),u),m));N[1]+=1
            a['parts'][co]=O
    if any(N): ecris(f[:-5]+'.bin',bytes(B));ecris(f,json.dumps(j,ensure_ascii=False,separators=(',',':')).encode())
    return np.array(N+[len(B)-len(b)])
_I={}
def image(q):
    from PIL import Image
    if q not in _I: _I[q]=np.asarray(Image.open(P+q if os.path.exists(P+q) else '/home/user/gabrielceppi1-blip.github.io/fichiers/photos/batiments/'+q).convert('RGB'))/255.
    return _I[q]
if __name__=='__main__':
    T=np.zeros(4,int);F=0;cherche=[('"%s"'%m).encode() for m in [*R['facteurs'],*R['boite'],*R['teintes'].values()]]
    for f in sorted(glob.glob(P+'*.json')):
        if not os.path.exists(f[:-5]+'.bin'): continue
        b=open(f,'rb').read()
        if b'"assets"' in b[:4000000] and any(c in b for c in cherche): n=kit(f);T+=n;F+=bool(n[:3].any())
    print('images : %d morceaux remis a l\'echelle, %d reprojetes, %d changes en tole peinte ; %d paquets ecrits, %+d Ko'%(*T[:3],F,T[3]//1024))
