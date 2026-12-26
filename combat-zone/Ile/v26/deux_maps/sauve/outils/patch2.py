import sys
p=sys.path[0]+'/../neuf/deux_pose.js';t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
r(" fonte_vive:[null,"," bronze:['Acier galvanise',[1.05,.74,.36],.8,.42,.75],bronze_vif:['Acier galvanise',[1.5,1.05,.5],1,.3,.8],cuivre:['Acier galvanise',[1.05,.58,.36],1,.45,.7],jaune:['Beton',[1.35,.86,.10],.5],suie:['Beton',[.20,.18,.17],.4],sable_sol:['Terreau',[.78,.60,.45],.6],vert_machine:['Acier galvanise',[.42,.62,.48],1,.6,.3],\n volet:['Planches',[.42,.66,.58],.8],mousse:['Pierre de mur',[.62,.74,.42],.5],\n fonte_vive:[null,")
r("/** A soup of triangles for each matter","""/** A painted board: its text on a small canvas, drawn once. */
function panneau([texte,x,y,z,w,h,yaw,bg,fg],dans){const c=document.createElement('canvas'),H=128,W=Math.round(H*w/h);c.width=W;c.height=H;const p=c.getContext('2d');p.fillStyle=bg;p.fillRect(0,0,W,H);p.strokeStyle=fg;p.lineWidth=3;p.strokeRect(8,8,W-16,H-16);let s=78;do p.font=`700 ${s--}px Oswald,"Arial Narrow",sans-serif`;while(s>18&&p.measureText(texte).width>W-44);p.fillStyle=fg;p.textAlign='center';p.textBaseline='middle';p.fillText(texte,W/2,H/2+4);
 /* worn: small chips of paint gone */let k=7;const r=()=>(k=k*16807%2147483647)/2147483647;p.fillStyle='rgba(30,24,20,.35)';for(let i=0;i<W*.5;i++)p.fillRect(r()*W,r()*H,1+r()*3,1+r()*2);
 const m=new T.CanvasTexture(c);m.colorSpace=T.SRGBColorSpace;m.anisotropy=4;const q=new T.MeshStandardMaterial({map:m,roughness:.8}),o=new T.Mesh(new T.BoxGeometry(w,h,.05),[0,1,2,3,4,5].map(i=>i===4?q:new T.MeshStandardMaterial({color:bg,roughness:.9})));o.position.set(x,Y0+z,-y);o.rotation.y=yaw*D2R;o.name='deux panneau';o.receiveShadow=true;dans.add(o)}
/** Sparks over the melt, drops under the wheel: points whose place comes from the clock alone. */
function points([sorte,x,y,z,n,l],dans){const g=new T.BufferGeometry,P=new Float32Array(n*3),R=[];let k=x*97+y*31+n|0;k=Math.abs(k)+5;const r=()=>(k=k*16807%2147483647)/2147483647;for(let i=0;i<n;i++)R.push([r(),r()*2-1,r()*2-1,.5+r()]);g.setAttribute('position',new T.BufferAttribute(P,3));g.boundingSphere=new T.Sphere(new T.Vector3(x,Y0+z,-y),4);
 const feu=sorte==='etincelles',o=new T.Points(g,new T.PointsMaterial({size:feu?.035:.05,color:feu?new T.Color(6,2.2,.5):new T.Color(.85,.95,1),transparent:true,opacity:feu?.9:.55,depthWrite:false}));o.name='deux '+sorte;dans.add(o);
 return t=>{for(let i=0;i<n;i++){const[a,b,c,v]=R[i],u=((t*v*(feu?.55:.9)+a)%1+1)%1;if(feu){P[i*3]=x+b*.35+Math.sin(u*7+a*9)*.12;P[i*3+1]=Y0+z+u*u*.4+u*1.5*v;P[i*3+2]=-y+c*.35+Math.cos(u*6+a*7)*.12}else{P[i*3]=x+b*.55;P[i*3+1]=Y0+z-u*u*1.7;P[i*3+2]=-y+c*l}}g.attributes.position.needsUpdate=true}}
/** A soup of triangles for each matter""")
r(" const bouge=[];let tris=S.col.length/9;"," const bouge=[];let tris=S.col.length/9;for(const a of D.textes??[])panneau(a,H);for(const a of D.points??[])bouge.push(points(a,H));")
open(p,'w',encoding='utf8').write(t)
p=sys.path[0]+'/cartes.py';t=open(p,encoding='utf8').read()
r("textes=c.k.get('_t',[])","textes=c.k.get('_t',[]),points=getattr(c,'points',[])")
r("q=r-(i*7%3)*.05;h=.54","q=r-(i%2)*.15;h=.54")
r("    c.glow=[[-7.9,4.5,.8,5.5]","    c.points=[['etincelles',-2.5,4.5,.05,36,0],['etincelles',2.5,-4.5,.05,36,0],['etincelles',-2.4,-9.4,1.66,30,0],['etincelles',2.4,9.4,1.66,30,0]]\n    c.glow=[[-5,4.5,0,2.4],[5,-4.5,0,2.4],[-2.5,4.5,0,2.6],[2.5,-4.5,0,2.6],[-7.9,4.5,.8,5.5]")
r("        # the switchboard, with its lamps\n","        # the switchboard, with its lamps\n")
open(p,'w',encoding='utf8').write(t)
