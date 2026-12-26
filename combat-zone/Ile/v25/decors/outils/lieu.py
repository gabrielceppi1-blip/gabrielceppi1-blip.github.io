"""python lieu.py <name> <x> <y> <radius> 'views json' : the true place of Montambre with pose.json laid on it, for the bench. Views in the frame of the place: {name:[eye u, v, height above the ground, target u, v, height, field]}"""
import sys, json, subprocess; from carte import *
n, x, y, R, V = sys.argv[1], *map(float, sys.argv[2:5]), json.loads(sys.argv[5]); O = S + "/v25/decors/"; P = json.load(open(O + "essai/f/placements_2.json")); z0 = sol(x, y); PK = {}
import glob
for f in glob.glob(O + "sortie/plus_*.json"):
    for k in json.load(open(f))["assets"]: PK[k] = os.path.basename(f)[:-5]
for k, a in AS.items(): PK.setdefault(k, a[0][:-5])
J = json.load; L, ARB, ma = [], [], {}
for k, q in P["inst"].items():
    if k.startswith(("rocher", "buisson", "grillage")): continue
    for e in q:
        d = math.hypot(e[0] - x, e[1] - y)
        if k.startswith(("sapin", "arbre_")):
            if d < R + 45: ARB.append([round(e[0] - x, 2), round(e[1] - y, 2), round(e[2] - z0, 2), {"sapin": 0, "arbre_a": 1, "arbre_b": 2}[k], round(e[4], 2)])
            continue
        r = AS[k][3][0] if k in AS else 2
        if d < R + (18 if r > 5 else 0) and k in PK: L.append([PK[k], k, round(e[0] - x, 3), round(e[1] - y, 3), round(e[2] - z0, 3), e[3], d < 32])
for e in P.get("balancoires", []):
    if math.hypot(e[0] - x, e[1] - y) < R: L.append(["plus_aire", e[6], round(e[0] - x, 3), round(e[1] - y, 3), round(e[2] - z0, 3), e[3], True])
RT = []
for i, r in enumerate(P["routes"]):
    run = []
    for p in r + [[9e9, 0, 0]]:
        if math.hypot(p[0] - x, p[1] - y) < R + 40: run.append([round(p[0] - x, 2), round(p[1] - y, 2), round(p[2] - z0, 3)])
        elif len(run) > 1: RT.append(run); run = []
        else: run = []
DA = [[m, round(a - x, 2), round(c - y, 2), w, h, g[0] if g else 0] for m, a, c, w, h, *g in P["dalles"] if math.hypot(a - x, c - y) < R + 60]
N = 121; c = 2 * R + 90; p = c / (N - 1); json.dump(dict(x0=-c / 2, y0=-c / 2, pas=p, n=N, mats={}, h=[round(sol(x - c / 2 + i * p, y - c / 2 + k * p) - z0, 3) for k in range(N) for i in range(N)]), open(O + f"sortie/essai_{n}.json", "w"))
packs = sorted({q[0] for q in L}); VU = {k: dict(p=[v[0], v[1], round(sol(x + v[0], y + v[1]) - z0 + v[2], 2)], v=[v[3], v[4], round(sol(x + v[3], y + v[4]) - z0 + v[5], 2)], f=v[6]) for k, v in V.items()}
open(O + f"banc/lieu_{n}.js", "w").write("async({poser,pre,T,scene,releve,mat,tex,Q})=>{ // " + " ".join(f"'{q}'" for q in packs) + f" 'essai_{n}' 'arbre_erable_loin.webp' 'sol_asphalte' 'sol_paves_place' 'sol_trottoir'\nconst H=releve('essai_{n}'),L={json.dumps(L)},A={json.dumps(ARB)},RT={json.dumps(RT)},DA={json.dumps(DA)};" + """
for(const q of L){try{await poser(...q.slice(0,6));for(const l of['abri','meuble'])if(q[6])await poser(...q.slice(0,6),l,1)}catch(e){console.warn(q[1],e.message)}}
const cote=""" + str(c) + """,dal=(x,y)=>DA.some(([m,a,c,w,h,g])=>{const t=-g*Math.PI/180,u=x-a,v=y-c;return Math.abs(u*Math.cos(t)-v*Math.sin(t))<w/2&&Math.abs(u*Math.sin(t)+v*Math.cos(t))<h/2}),loinR=(x,y)=>{let d=99;for(const r of RT)for(const p of r)d=Math.min(d,Math.hypot(p[0]-x,p[1]-y));return d};
await pre(900,(x,y)=>dal(x,y)||loinR(x,y)<3.6,12000,16,(x,y)=>H(x,y)-.02,cote);
const bande=async(n,k)=>{const m=new T.MeshStandardMaterial({map:await tex(n+'_col.webp',true),normalMap:await tex(n+'_nor.webp',0,{relief:1}),roughness:.9,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});m.normalScale.set(1,-1);return m};
{const m=await bande('sol_asphalte');for(const r of RT){const P=[],U=[],X=[];let d=0;r.forEach((p,i)=>{const a=r[Math.max(0,i-1)],b=r[Math.min(r.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/l*3.3,ny=(b[0]-a[0])/l*3.3;if(i)d+=Math.hypot(p[0]-r[i-1][0],p[1]-r[i-1][1]);for(const s of[-1,0,1]){const x=p[0]+nx*s,y=p[1]+ny*s;P.push(x,Math.max(p[2]-.03,H(x,y))+.03,-y);U.push(s*.82,d/4)}if(i<r.length-1)for(let k=0;k<2;k++){const o=i*3+k;X.push(o,o+3,o+1,o+1,o+3,o+4)}});const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(X);g.computeVertexNormals();const o=new T.Mesh(g,m);m.side=T.DoubleSide;o.receiveShadow=true;scene.add(o)}}
for(const[m,a,c,w,h,g0]of DA){const n=m==='pave'?'sol_paves_place':m==='beton'?'sol_trottoir':'sol_asphalte',M=await bande(n),g=new T.PlaneGeometry(w,h,Math.ceil(w/2),Math.ceil(h/2)),p=g.attributes.position,u=g.attributes.uv,t=g0*Math.PI/180;for(let i=0;i<p.count;i++){const x=a+p.getX(i)*Math.cos(t)-p.getY(i)*Math.sin(t),y=c+p.getX(i)*Math.sin(t)+p.getY(i)*Math.cos(t);u.setXY(i,p.getX(i)/3,p.getY(i)/3);p.setXYZ(i,x,H(x,y)+.035,-y)}g.computeVertexNormals();const o=new T.Mesh(g,M);M.side=T.DoubleSide;o.receiveShadow=true;scene.add(o)}
const F=[['arbre_erable_loin.webp',9],['arbre_erable_loin.webp',8.5],['arbre_hetre_loin.webp',9.5]];const S0=new T.MeshStandardMaterial({color:0x2c3a20,roughness:.95});for(const[x,y,z,k,s]of A){if(k===0){for(let i=0;i<5;i++){const o=new T.Mesh(new T.ConeGeometry((2.1-i*.38)*s,3.2*s,9,1),S0);o.position.set(x,z+(2.2+i*1.7)*s,-y);o.rotation.y=i+x;o.castShadow=true;scene.add(o)}continue}const[n,h]=F[k],t=await tex(n,true),m=new T.MeshStandardMaterial({map:t,alphaTest:.4,side:T.DoubleSide,roughness:.9,color:new T.Color(.9,1,.75)});for(const b of[0,1.57]){const p=new T.PlaneGeometry(h*s*.8,h*s).translate(0,h*s/2-.3,0),u=p.attributes.uv;for(let j=0;j<4;j++)u.setXY(j,u.getX(j)*.5,(1-u.getY(j))*.5);const o=new T.Mesh(p,m);o.position.set(x,z,-y);o.rotation.y=x+b;o.castShadow=true;scene.add(o)}}
window.VUES=""" + json.dumps(VU) + "}\n"); print(len(L), "objets", len(ARB), "arbres", len(RT), "routes", packs)
