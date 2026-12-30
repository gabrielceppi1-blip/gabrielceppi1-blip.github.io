"""pose_code.py <racine jeu/> : branche le metro (sol creux). Chaque remplacement doit exister UNE fois ; relancable."""
import sys
R=sys.argv[1].rstrip('/')+'/'
def f(p,L):
    s=open(R+p,encoding='utf8').read()
    for a,b in L:
        if b in s: continue
        assert s.count(a)==1,(p,s.count(a),a[:70]);s=s.replace(a,b)
    open(R+p,'w',encoding='utf8').write(s);print('ok',p)
f('battle-royale/code/planchers29.js',[("/** Heights of the drawn earth","""/** Under the ground (the metro): souterrains [x, y, cos, sin, u0, v0, u1, v1, floor, top]. Whoever is lower than `top` inside a box has the box for a ground, not the earth above; null elsewhere. */
let SOUS=[],SB=[1e9,1e9,-1e9,-1e9];export function creuse(I){SOUS=I.carte.souterrains??[];SB=[1e9,1e9,-1e9,-1e9];for(const p of SOUS){const r=Math.hypot(Math.max(-p[4],p[6]),Math.max(-p[5],p[7]));SB=[Math.min(SB[0],p[0]-r),Math.min(SB[1],p[1]-r),Math.max(SB[2],p[0]+r),Math.max(SB[3],p[1]+r)]}}
export function sous(x,z,y=1e9){if(x<SB[0]||x>SB[2]||-z<SB[1]||-z>SB[3])return null;let h=null;for(const p of SOUS){if(y>=p[9])continue;const[u,v]=uv(p,x,-z);if(u>p[4]&&u<p[6]&&v>p[5]&&v<p[7]&&(h===null||p[8]<h))h=p[8]}return h}
/** Heights of the drawn earth"""),("export function pose(I){","export function pose(I){creuse(I);")])
f('battle-royale/code/ile_m2.js',[("export function plancher(x,z,y){let h=","export function plancher(x,z,y){const s=PLA.sous(x,z,y);if(s!==null)return s;let h="),("dessous:PLA.dessous(I),tranchees:I.carte.tranchees}","dessous:PLA.dessous(I),trous:I.carte.trous,tranchees:I.carte.tranchees}")])
f('battle-royale/code/terrain27.js',[("export function terrain({H,mat,","""/** The list of triangles without the open squares (Set of i*64+j): close by only, from 85 m on the earth is whole again. */
export function perce(m,S){const X=indices(0,m),L=[],w=C+1;for(let t=0;t<X.length;t+=3){const a=X[t],b=X[t+1],c=X[t+2],i=Math.min(a/w|0,b/w|0,c/w|0),j=Math.min(a%w,b%w,c%w);if(!S.has(i*C+j))L.push(a,b,c)}return new Uint16Array(L)}
export function terrain({H,mat,trous=[],"""),(" const forme=(c,l)=>{"," for(const k of trous){const i=k/N|0,j=k%N,c=B[(i/C|0)*M+(j/C|0)];(c.t??=new Set).add(i%C*C+j%C)}const forme=(c,l)=>{"),("g.setIndex(buf(l,m));if(!c.o)","g.setIndex(l===0&&c.t?(c.ti??={})[m]??=new T.BufferAttribute(perce(m,c.t),1):buf(l,m));if(!c.o)")])
f('moteur/code/jeu.js',[("return y>W.terrain(X,Z)-.05&&!W.touch(c)};x/=l","return y>W.floor(X,Z,y)-.05&&!W.touch(c)};x/=l"),("const y=Math.max(b.y-R,W.terrain(X,Z))+.05","const y=Math.max(b.y-R,W.floor(X,Z,b.y-R))+.05"),("y=Math.max(b.y-R,W.terrain(px,pz));if","y=Math.max(b.y-R,W.floor(px,pz,b.y-R));if"),("e.y=Math.max(e.y,Math.max(0,W.terrain(e.x,e.z))+.35)","e.y=Math.max(e.y,Math.max(0,W.floor(e.x,e.z,e.y))+.35)")])
