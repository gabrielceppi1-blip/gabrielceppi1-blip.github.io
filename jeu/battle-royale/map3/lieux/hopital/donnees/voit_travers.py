"""voit_travers.py <fichier sans .json> [noms…] : cherche ce qu'on voit A TRAVERS (faces absentes ou retournees). Des rayons partent d'autour de l'objet, et de dedans ; si la premiere face touchee tourne le dos a l'oeil, le jeu ne la dessine pas : trou. A lancer par py.sh."""
import json,sys,math,numpy as np
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
DEUX=('wire','verre','signes','flaque','lampe','feuille')
def tris(j,b,a,c):
    T,M=[],[]
    for p in a['parts'].get(c,[]):
        if any(k in p['m'] for k in DEUX): continue
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).reshape(-1,3);T.append(q[x]);M+=[p['m']]*len(x)
    return np.concatenate(T),M
def sonde(f,noms=(),n=60,ray=260,dit=True,couches=('near','moyen','far')):
    j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read();R={}
    for nom,a in j['assets'].items():
        if noms and not any(nom.startswith(k) for k in noms): continue
        for c in couches:
            if not a['parts'].get(c): continue
            T,M=tris(j,b,a,c);V=T.reshape(-1,3);bv=BVHTree.FromPolygons(V.tolist(),np.arange(len(V)).reshape(-1,3).tolist(),all_triangles=True,epsilon=0.);mn,mx=V.min(0),V.max(0);r=np.random.default_rng(4);ce=(mn+mx)/2;rr=np.linalg.norm(mx-mn)/2;tot=dos=0;ou={};ai=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);ca=np.cumsum(ai)/ai.sum()
            for k in range(n):
                g=k*2.39996;d=max(1.5,rr*r.uniform(.9,1.6)) if rr<9 else r.uniform(2,14);o=np.array([(mx[0] if math.cos(g)>0 else mn[0])*(.3+.7*abs(math.cos(g)))+math.cos(g)*d*.7,(mx[1] if math.sin(g)>0 else mn[1])*(.3+.7*abs(math.sin(g)))+math.sin(g)*d*.7,max(0,mn[2])+r.uniform(.6,2.4) if k%4 else mx[2]+r.uniform(1,4)])
                for _ in range(ray):
                    w_=r.dirichlet((1.,1.,1.));t=(T[np.searchsorted(ca,r.random())]*w_[:,None]).sum(0) if _%2 else mn+r.random(3)*(mx-mn);v=t-o;l=np.linalg.norm(v)
                    if l<.05: continue
                    v/=l;p,nn,i,e=bv.ray_cast(Vector(o),Vector(v),200.)
                    if p is None: continue
                    tot+=1
                    if nn.dot(Vector(v))>1e-3 and p.z>.03:
                        vu_=False;o2=Vector(p);k2=0
                        while k2<6:
                            k2+=1;p2,n2,_i,e2=bv.ray_cast(o2+Vector(v)*1e-4,Vector(v),.16)
                            if p2 is None: break
                            if n2.dot(Vector(v))<0: vu_=True;break
                            o2=Vector(p2)
                        if vu_: continue                 # juste derriere, une face tournee vers l'oeil : rien ne se voit
                        dos+=1;q=(M[i],*(round(x*(1 if rr<9 else .5),0)/(1 if rr<9 else .5) for x in p));ou[q]=ou.get(q,0)+1
            R[nom,c]=dos/max(1,tot)
            if dit and dos/max(1,tot)>.006: print('%-32s %-6s a travers %.1f %%'%(nom,c,100*dos/tot),sorted(ou.items(),key=lambda e:-e[1])[:3],flush=True)
    if dit: print(f.split('/')[-1],len(R),'formes essayees,',sum(v>.006 for v in R.values()),'avec un trou')
    return R
if __name__=='__main__': sonde(sys.argv[1],sys.argv[2:])
