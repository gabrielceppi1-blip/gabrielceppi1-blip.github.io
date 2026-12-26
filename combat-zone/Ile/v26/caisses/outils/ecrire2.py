"""Writes neuf/rangement.js from tmp/range.json: which pieces of furniture move, and which triangles of the collision go with them; and puts the places of the chests of the tidied rooms in tmp/places.json."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from capture import *
R=json.load(open(S+'v26/caisses/tmp/range.json'));P=json.load(open(S+'v26/caisses/tmp/places.json'));O=[];n_=0;ote=0
for k in sorted(R):
    v=R[k]
    if 'err' in v:print('ERREUR',k);continue
    P[k]=dict(a=v['a'],L=v['L']) if v['L'] else P.get(k)
    if not v['change']:continue
    own,Q,T=capture(k);L=[]
    for n,i in sorted(v['change'].items(),key=lambda q:int(q[0])):
        o=modeles()[k][0]['garni']['l'][int(n)];t=np.nonzero(own==int(n))[0];run=[]
        for j in t:
            if run and run[-1][0]+run[-1][1]==j:run[-1][1]+=1
            else:run.append([int(j),1])
        n_+=1;ote+=i is None;num=lambda w:('%g'%round(w,3))
        p=['0'] if i is None else ['1',num(i[1]),num(i[2]),num(i[3]),num(i[4]),num(i[5]/o[5])]
        L.append('['+','.join([n,num(float(T[t[0],0,0])) if len(t) else '0',num(float(T[t[0],0,1])) if len(t) else '0','['+','.join(str(w) for q in run for w in q)+']',*p])+']')
    O.append(k+':['+','.join(L)+']')
t='''// The furniture of the houses, tidied (v26/caisses/outils/ranger.py measured every room): trunks and crates against the walls, one metre to walk between the doors. A piece is pushed, made a tenth smaller, or taken away; what one bumps into goes with it.
// model:[[piece, x and y of its first point, [first triangle, how many…], 0: taken away | 1, x, y, z, degrees, size]…]
const R={'''+',\n'.join(O)+'''};
/** The list of the pieces, once, when the file of the models is read. */
export function meubler(D){if(!D?.assets||D.range)return D;D.range=1;for(const n in D.assets){const L=R[n],a=D.assets[n];if(!L||!a.garni)continue;a.garni.av=a.garni.l.map(i=>i.slice());for(const[k,,,,on,x,y,z,d,e]of L){const i=a.garni.l[k];if(!on)i[3]-=60;/* far under the ground: the light of the pieces after it is read by counting this one */else{i[1]=x;i[2]=y;i[3]=z;i[4]=d;i[5]*=e;i[6]*=e;i[7]*=e}}}return D}
const faits=new WeakSet;
/** The shapes one bumps into, in the file itself, each time it is opened anew. */
export function ranger(D,b){if(!b||!D?.assets||faits.has(b))return b;faits.add(b);for(const n in D.assets){const L=R[n],a=D.assets[n],c=a.col;if(!L||!a.garni?.av||!c?.n)continue;const v=new Float32Array(b,c.p,c.n*9);for(const[k,x0,y0,T,on]of L){if(!T.length||Math.abs(v[T[0]*9]-x0)>.002||Math.abs(v[T[0]*9+1]-y0)>.002)continue;/* done already */const o=a.garni.av[k],w=a.garni.l[k];if(!on){for(let j=0;j<T.length;j+=2)for(let i=T[j]*9,f=i+T[j+1]*9;i<f;i+=3){v[i]=o[1];v[i+1]=o[2];v[i+2]=o[3]}continue}const A=-o[4]*Math.PI/180,B=w[4]*Math.PI/180,ca=Math.cos(A),sa=Math.sin(A),cb=Math.cos(B),sb=Math.sin(B);
  for(let j=0;j<T.length;j+=2)for(let i=T[j]*9,f=i+T[j+1]*9;i<f;i+=3){const x=v[i]-o[1],y=v[i+1]-o[2],p=(x*ca-y*sa)*w[5]/o[5],q=(x*sa+y*ca)*w[6]/o[6];v[i]=w[1]+p*cb-q*sb;v[i+1]=w[2]+p*sb+q*cb;v[i+2]=w[3]+(v[i+2]-o[3])*w[7]/o[7]}}}return b}
'''
open(S+'v26/caisses/neuf/rangement.js','w',encoding='utf8').write(t);json.dump(P,open(S+'v26/caisses/tmp/places.json','w'));print(len(O),'maisons',n_,'pièces dont',ote,'enlevées',len(t)//1024,'Ko')
