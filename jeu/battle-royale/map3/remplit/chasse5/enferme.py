"""enferme.py nom : chaque point sans sortie de marche_nom -> sort-on si les solides etaient exactement ce qui se VOIT (portes ouvertes, trous) ? oui = porte ou passage bouche par un solide ; dit ou. non = vraie piece fermee"""
import sys,os,json,math
W=os.path.dirname(os.path.abspath(__file__))+'/';N_=sys.argv[1];MES=sys.argv[2] if len(sys.argv)>2 else '../chasse4/marche_v37b.json';sys.argv=sys.argv[:1];sys.path[:0]=[W+'../chasse3'];os.environ.update(SORT=W+'tmp_'+N_,PRET=W+'essai/pret',CARTE=W+'essai/pret',DATA=W+'essai/data')
from marche import *
A=charge();OB=json.load(open(S_+'OB.json'));ro=len(OB)-1;NO=[o[0] for o in OB]
@njit
def fuite(x0,y0,z0,T,K,c,L,H,tr,route,saut,maxi):
    """inonde de 12 m de rayon ; rend le nombre de cases, la plus grande distance, et les cases (x,y,z)"""
    W=97;m=48;vu=np.zeros((W,W,5),np.bool_);q=np.zeros((maxi*5+9,3));ij=np.zeros((maxi*5+9,2),np.int32);ij[0,0]=ij[0,1]=m;q[0,0]=x0;q[0,1]=y0;q[0,2]=z0;a,b=0,1
    while a<b and a<maxi:
        i,j=ij[a];z=q[a,2];a+=1
        for u,v in((1,0),(-1,0),(0,1),(0,-1)):
            k,l=i+u,j+v
            if k<0 or l<0 or k>=W or l>=W: return a,1,q[:b]
            x,y=x0+(k-m)*.25,y0+(l-m)*.25;f=appui(x,y,z+saut,T,c,L,H,tr)
            if f<-1e8: continue
            e=min(4,max(0,int((f-z0)/2.5+2)))
            if vu[k,l,e]: continue
            vu[k,l,e]=True
            if touche(x,y,f+.5,f+1.65,.27,T,K,c,L,route,-1)[0]<.27: continue
            if b<len(q): q[b,0]=x;q[b,1]=y;q[b,2]=f;ij[b,0]=k;ij[b,1]=l;b+=1
    return a,0,q[:b]
def visible(x,y,r=14):
    """les solides, sauf que chaque objet a moins de 14 m est remplace par son dessin (sans tissu ni verre)"""
    O=[];K_=[]
    for m,I in INST.items():
        if m not in KIT or NATUR.match(m): continue
        R=rayon(m)
        for q in I:
            if math.hypot(q[0]-x,q[1]-y)<R*(q[4] if len(q)>4 and q[4] else 1)+r:
                v,M=vis(m)
                if not len(v): continue
                v=tourne(v[np.array([not MOL.search(s) for s in M],bool)],q);k=(v[...,0].min(1)<x+r)&(v[...,0].max(1)>x-r)&(v[...,1].min(1)<y+r)&(v[...,1].max(1)>y-r);O.append(v[k].astype(np.float32));K_.append(np.zeros(k.sum(),np.int32))
    T,K=A[0],A[1];b=(T[...,0].min(1)<x+r)&(T[...,0].max(1)>x-r)&(T[...,1].min(1)<y+r)&(T[...,1].max(1)>y-r)&np.isin(K,[ro,ro-1]);O.append(np.array(T[b]));K_.append(np.where(K[b]==ro,99999,1).astype(np.int32));T=np.concatenate(O);return T,np.concatenate(K_),*range_(T)
from functools import lru_cache;vis=lru_cache(400)(vis);rayon=lru_cache(None)(rayon);print('charge',round(time.process_time()));MT=np.zeros_like(A[5]);J=json.load(open(MES));P=[];
for p in J['sans_sortie']:
    if not any(math.dist(p[:3],q[:3])<2.2 for q in P): P.append(p)
I_,N2=map(int,os.environ.get('PART','0/1').split('/'));P=P[I_::N2];R=[]
for p in P:
    z=appui(p[0],p[1],p[2]+.5,A[0],A[2],A[3],A[4],MT);n,s,Q=fuite(p[0],p[1],z,*A[:5],MT,ro,1.1,9000)
    if s or n>900: R.append([p,'sort',n]);continue
    B=visible(p[0],p[1]);zv=appui(p[0],p[1],p[2]+.5,*[B[i] for i in(0,2,3)],A[4],MT);nv,sv,Qv=fuite(p[0],p[1],zv,B[0],B[1],B[2],B[3],A[4],MT,99999,1.1,9000)
    c=[]
    if sv or nv>n*1.6+8:      # premieres cases atteintes seulement avec le dessin : qui les bouche ?
        d=cKDTree(Q).query(Qv)[0];k=np.where(d>.24)[0][:400]
        for i in k:
            t=touche(Qv[i,0],Qv[i,1],Qv[i,2]+.5,Qv[i,2]+1.65,.27,A[0],A[1],A[2],A[3],ro,-1)
            if t[0]<.27: c.append((NO[int(t[5])],round(t[1],1),round(t[2],1),round(t[3],1),round(t[4],1)))
    R.append([p,'BOUCHE' if sv else 'plus grand' if c else 'ferme',n,nv,c[:3]])
import collections;print(collections.Counter(r[1] for r in R))
for r in sorted(R,key=lambda r:r[1]):
    if r[1]!='sort':
        x,y=r[0][:2];o=sorted((math.hypot(q[0]-x,q[1]-y)-min(rayon(m),18)*.7,m) for m,I in INST.items() if m in KIT and not NATUR.match(m) for q in I if math.hypot(q[0]-x,q[1]-y)<30)[:3];print(r[1],[round(v,1) for v in r[0][:4]],r[2:],[m for _,m in o])
json.dump(R,open(f'enferme_{I_}.json','w'))
