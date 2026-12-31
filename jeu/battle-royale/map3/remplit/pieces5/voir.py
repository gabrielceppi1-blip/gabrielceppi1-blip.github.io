"""voir.py i n [poses.json] : pieces de poses.json vues a 1,6 m et en maison de poupee (coupe a 2,1 m) -> img/p_NNN.jpg ; liste : choix.json [[batiment, rang de piece]...]"""
import sys,os,json,math,re,time,collections;A_=sys.argv[:];I5=os.path.dirname(os.path.abspath(__file__))+'/';VI=I5+'../vie4/';sys.path[:0]=[VI];os.chdir(VI);sys.argv=['x','0','1']
from pieces import *
from PIL import Image,ImageDraw
src=open('../metro/voir.py').read();exec(src[src.index('@njit'):src.index('A=[(m,*P.A)')]);W,H=640,430
POS=A_[3] if len(A_)>3 else VI+'poses.json';PJ=json.load(open(POS));MA=json.load(open(S+'final/etat/data/m2_modeles.json'))['mats'];PQ=json.load(open(PR+'m2_paquets.json'));K={};IM={};BI={}
def paquet(n):
    f=PR+PQ[n][0] if n in PQ else KIT[n][0][:-4]
    if f not in K: K[f]=(json.load(open(f+'.json')),np.memmap(f+'.bin',np.uint8,'r'))
    return K[f]
def img(d):
    c=d.get('couleur')
    if c not in IM: f=PR+str(c);IM[c]=(np.asarray(Image.open(f).convert('RGB').resize((256,256)),'f8')/255)**1.6 if c and os.path.exists(f) else np.full((8,8,3),.45)
    return IM[c]
def tris(n):
    if n in BI: return BI[n]
    j,b=paquet(n);O=[];P=j['assets'][n]['parts'];L=(P.get('near') or P.get('pres') or next(iter(P.values())))+P.get('in',[]);lit=lambda o,t,c:np.frombuffer(b[o:o+c*np.dtype(t).itemsize].tobytes(),t)
    for k in L:
        N=k['n'];pas=(k['r']-k['p'])//N if 'r' in k else 8
        v=lit(k['p'],'<f4',N*3).reshape(-1,3).astype('f8') if pas==12 else lit(k['p'],'<u2',N*4).reshape(-1,4)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn'])
        u=lit(k['u'],'<f4',N*2).reshape(-1,2) if 'u' in k else np.zeros((N,2));X=lit(k['x'],'<u4' if k.get('w') else '<u2',k['i']).reshape(-1,3).astype(int) if 'x' in k else np.arange(N).reshape(-1,3)
        d=j['mats'].get(k['m']) or MA.get(k['m']) or {};O.append((d,np.c_[v,u][X]))
    BI[n]=O;return O
def scene(q,R):
    """instances autour du batiment : [(materiau, triangles monde)] deja ombres par leur normale"""
    O=[]
    for n,p in R:
        try: T=tris(n)
        except Exception as e: print('illisible',n,repr(e)[:80]);continue
        for d,t in T:
            v=tourne(t[...,:3],p);no=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);no/=np.maximum(np.linalg.norm(no,axis=1,keepdims=True),1e-9);s=.62+.22*np.abs(no@np.array([.5,.3,.0]))+.3*np.abs(no[:,2]);te=np.array((d.get('teinte') or [1,1,1])[:3])
            O.append((d,np.concatenate([v,t[...,3:5],np.broadcast_to((s[:,None]*te)[:,None],(len(v),3,3))],-1)))
    return O
def rendu(SC,o,c,ch,haut=None):
    o,c=np.array(o,float),np.array(c,float);d=(c-o)/np.linalg.norm(c-o);r=np.cross(d,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,d);Z=np.full((H,W),1e9);O=np.full((H,W,3),.75);f=W/2/math.tan(math.radians(ch/2))
    for m,T in SC:
        if haut: T=T[T[...,2].min(1)<haut]
        if not len(T): continue
        T=T.copy();p=T[...,:3]-o;T[...,:3]=np.stack([p@r,p@u,p@d],-1);T=T[(T[...,2]>.15).any(1)]
        if len(T): X=coupe(T);trace(np.ascontiguousarray(X).astype('f8'),img(m),Z,O,f,W,H,False)
    return np.clip(O,0,1)**(1/1.5)
def pieces_de(l):
    P=[]
    for g,o in l:
        if g=='p0' or not P: P.append([])
        P[-1]+=o
    return P
def voit(W15,a,b):
    n=max(2,int(max(abs(b-a))));t=np.linspace(0,1,n)[:,None];i=(a+(b-a)*t).astype(int);return not W15[np.clip(i[:,0],0,W15.shape[0]-1),np.clip(i[:,1],0,W15.shape[1]-1)].any()
def planche(k,m,q0,rang):
    l=next(v for b,v in PJ if b[0]==m and abs(b[1]-q0[0])<.1 and abs(b[2]-q0[1])<.1);ob=pieces_de(l)[rang];q=next(p for p in C['inst'][m] if abs(p[0]-q0[0])<.1 and abs(p[1]-q0[1])<.1);B=Bat(m,q)
    U=loc(np.array([a[1:4] for a in ob]),q);sol_=[u[2] for u,a in zip(U,ob) if not a[0].startswith(('nu_cadre','nu_horloge'))];L=min(sol_) if sol_ else U[:,2].min()-1.4;at=atteint(B,L,'%s|%.2f|%.2f'%(m,q[0],q[1]))&(B.obstacle(L)>1.75);W15=B.mur(L,1.5);G=(U[:,:2]-B.o[:2])/CEL;cc=G.mean(0)
    c=np.argwhere(at);dd=np.hypot(*(c-cc).T)*CEL;c=c[(dd<9)&(dd>1.2)];c=c[np.random.default_rng(1).permutation(len(c))[:250]];best=(-1,None,None)
    for p in c:
        v=[i for i in range(len(G)) if np.hypot(*(G[i]-p))*CEL>1.3 and voit(W15,p.astype(float),G[i]+(p-G[i])/max(np.hypot(*(p-G[i])),1)*4)]
        if not v: continue
        a=np.arctan2(*(G[v]-p).T);e=np.ptp(np.unwrap(np.sort(a)));s=len(v)-max(0,e-1.3)*3+.12*min(np.hypot(*(cc-p))*CEL,5)
        if s>best[0]: best=(s,p,G[v].mean(0))
    M=monde(*(cc*CEL+B.o[:2]),q);R=[(m,q)]+[(n,p) for n,p,_ in INST if p is not q and math.hypot(p[0]-M[0],p[1]-M[1])<(8 if not n.startswith('entrepot') else 0) and -1.5<p[2]-q[2]-L<3];con={(n,round(p[0],1),round(p[1],1)) for n,p in R}
    R+=[(a[0],a[1:]) for a in ob if (a[0],round(a[1],1),round(a[2],1)) not in con];SC=scene(q,R);z=L+q[2];V=[]
    if best[1] is not None: e=monde(*(best[1]*CEL+B.o[:2]),q);t=monde(*(best[2]*CEL+B.o[:2]),q);V.append(rendu(SC,(*e,z+1.62),(*t,z+.75),82))
    else: V.append(np.full((H,W,3),.2))
    r=max(np.hypot(*(G-cc).T).max()*CEL+1.6,2.6);g=math.radians(q[3]+(30 if best[1] is None else 0));w=np.array(e)-np.array(M) if best[1] is not None else np.array([math.cos(g),math.sin(g)]);w=w/np.linalg.norm(w)*r*2.2
    V.append(rendu(SC,(M[0]+w[0],M[1]+w[1],z+r*5.),(*M,z+.3),2*math.degrees(math.atan(r/(r*5.4)))*1.1,z+2.1))
    I=Image.fromarray((np.hstack(V)*255).astype('u1'));ImageDraw.Draw(I).text((6,4),'%d %s r%d  '%(k,m,rang)+' '.join(a[0] for a in ob)[:190],fill=(255,0,0));I.save(I5+'img/%s_%03d.jpg'%(os.environ.get('NOM','p'),k),quality=82)
if __name__=='__main__':
    os.makedirs(I5+'img',exist_ok=True);L=json.load(open(I5+os.environ.get('CHOIX','choix.json')))
    for k in range(int(A_[1]),len(L),int(A_[2])):
        t=time.time() if 'time' in globals() else 0
        try: planche(k,*L[k])
        except Exception as e: import traceback;traceback.print_exc(limit=2);print(k,L[k],repr(e)[:150])
