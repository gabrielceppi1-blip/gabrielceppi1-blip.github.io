# The edits of montres.js: checks them, writes corr_poignet.json and the working copy Ile/montres.js.
import json
S='/tmp/claude-0/s/676820219990/scratchpad/v17/';F='montres.js'
E=[
# the pieces of a strap carry a mark
("g.setIndex(I);g.computeVertexNormals();return g}\n/** A turned piece","g.setIndex(I);g.computeVertexNormals();g.lien=1;return g}\n/** A turned piece"),
("const k=add(g.clone(),m,0,y,z);k.rotation.x=nx}}","const k=add(g.clone(),m,0,y,z);k.rotation.x=nx;k.geometry.lien=1;if(tend.length)k.scale.z=Math.hypot(Math.sin(a)*RY,Math.cos(a)*RZ)*TAU/n/.0080}}"),
("if(Math.abs(Math.sin(a/2))<.20)continue;","if(Math.abs(Math.sin(a/2))<(tend.length?.15:.20))continue;"),
# the watch of the wrist: one strap for each placement
("vitre: with its glass, for the stand of the shop. */\nexport function montre(id='service',vitre=false){","vitre: with its glass, for the stand of the shop. tend: on a wrist, what lays the strap on the sleeve, for each placement. */\nexport function montre(id='service',vitre=false,tend=[]){"),
(" fond(o,new Set([H,Mi,S,...petites]));"," // On a wrist: one strap for each placement, its faces turned outwards (sangle() turns them inwards).\n const liens=o.children.filter(m=>m.geometry.lien),poses=tend.map(f=>{const G=new T.Group;for(const m of liens){m.updateMatrix();const g=m.geometry.clone().applyMatrix4(m.matrix);f(g.attributes.position);g.index?.array.reverse();g.computeVertexNormals();G.add(new T.Mesh(g,m.material))}fond(G,new Set);return G});if(poses.length)o.remove(...liens);\n fond(o,new Set([H,Mi,S,...petites]));if(poses.length)o.add(...poses);"),
("tick(0);last=-1;return{o,tick,id,modele:M.m}}","tick(0);last=-1;return{o,tick,id,modele:M.m,pose(k){poses.forEach((g,i)=>g.visible=i===k)}}}"),
# the outline of the wrist
("// ---------- On the wrist of the player ----------\n","""// ---------- On the wrist of the player ----------
/** The strap lies on the sleeve. For a dial turned to (a, b), the hand g is cut across at five places of the forearm; each outline is stretched like a band, alone (0) and round the two ends of the case (1). Gives what moves the points of a strap from its ellipse to these bands: its inner side a little inside the sleeve, so that no light passes, its outer side on the second one. */
function tendu(g,{position:O,scale:{x:e}},a,b){const N=120,L=[.0100,.0058,.0016,-.0026,-.0068],P=g.attributes.position,I=g.index.array,C=seq(N).map(i=>[Math.cos(i/N*TAU),Math.sin(i/N*TAU)]);
 const H=L.map(x=>{const H=C.map(_=>0),z=O.z-x*e;for(let i=0;i<I.length;i++){const u=I[i],v=I[i%3<2?i+1:i-2],d=P.getZ(u)-z,t=d/(P.getZ(u)-P.getZ(v));if(!(t>0&&t<1))continue;const X=(P.getX(u)+(P.getX(v)-P.getX(u))*t-O.x)/e,Y=(P.getY(u)+(P.getY(v)-P.getY(u))*t-O.y)/e;C.forEach(([c,s],k)=>{H[k]=Math.max(H[k],(X*a+Y*b)*c+(X*b-Y*a)*s+.0004)})}return H});
 const [B0,B1]=[0,1].map(n=>{const R=H.map(H=>{const D=C.map((_,k)=>seq(7).reduce((m,j)=>{const i=(k+j+N-3)%N,[c,s]=C[i];return m+Math.max(H[i],n*(c*.0292+Math.abs(s)*.0190+.008))/7},0));return C.map(([c,s])=>C.reduce((r,[p,q],k)=>{const w=c*p+s*q;return w>.3?Math.min(r,D[k]/w):r},1))});return C.map((_,k)=>{const S=(R[0][k]-R[4][k])/(L[0]-L[4]);return[Math.max(...L.map((x,j)=>R[j][k]-S*x)),S]})});
 return p=>{for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),r=Math.hypot(y,z),t=Math.atan2(z,y),f=(t/TAU+1)%1*N,k=Math.floor(f)%N,u=f%1,E=1/Math.hypot(Math.cos(t)/RY,Math.sin(t)/RZ),bas=r-E<.0005,B=bas?B0:B1,[m,s]=B[k],[n,q]=B[(k+1)%N];let h=m+(n-m)*u+(s+(q-s)*u)*x-E;if(bas)h-=.0016;else if(Math.abs(t)<.5534)h=Math.max(0,h);p.setXYZ(i,x,y*(1+h/r),z*(1+h/r))}}}
"""),
("let cote=-1;const place=k=>{if(k===cote)return;cote=k;k?tourne(-.50,.86):tourne(.765,-.644)};place(0);","let cote=-1;const DOS=[[.765,-.644],[-.5026,.8645]],place=k=>{if(k===cote)return;cote=k;tourne(...DOS[k]);cur?.pose(k)};place(0);const tend=DOS.map(d=>tendu(h.o.geometry,nid,...d));"),
("const m=montre(id);nid.add(m.o);ready?.(m.o);return m})();m.o.visible=true;cur=m}","const m=montre(id,false,tend);nid.add(m.o);ready?.(m.o);return m})();m.o.visible=true;m.pose(cote);cur=m}"),
]
T=open(S+'final/Tout/'+F,encoding='utf8').read();n0=len(T);U=T
for a,b in E:
    assert T.count(a)==1,(T.count(a),a[:80]);assert U.count(a)==1,('after',a[:80]);U=U.replace(a,b)
open(S+'poignet/Ile/'+F,'w',encoding='utf8').write(U);json.dump([[F,a,b]for a,b in E],open(S+'poignet/corr_poignet.json','w',encoding='utf8'),ensure_ascii=False,indent=1);print('ok',n0,'->',len(U))
