"""code.py : vivant30_avant.js -> vivant30.js (ce qui bouge en plus : eoliennes et extracteurs qui tournent, etincelles, papiers, feuilles, eau, artillerie au loin). Chaque remplacement doit se trouver une fois, sinon arret."""
s=open('vivant30_avant.js',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
# --- ce qui tourne dans le programme de la carte : aucun calcul ici, a toute distance
r("/** The skins of the game that live:","""/** Wheels turned by the card, at any distance: h the height of the axle, c which points turn, v radians a second. */
const TRN4={nu_extracteur:{h:'.65',c:'position.z<.16',v:'5.2'},rp_eolienne:{h:'27.7',c:'position.z>0.',v:'.9'}};
function tournant(m,a){const w=TRN4[a];return ajoute(m,'tourne'+a,s=>{tete(s,'vertexShader','uniform float vT;');met(s,'vertexShader','#include <beginnormal_vertex>',`#include <beginnormal_vertex>
mat2 vR4=mat2(1.);if(${w.c}){mat4 mI4=modelMatrix;
#ifdef USE_BATCHING
mI4=modelMatrix*batchingMatrix;
#endif
#ifdef USE_INSTANCING
mI4=modelMatrix*instanceMatrix;
#endif
float a4=vT*${w.v}*(.8+.4*fract(mI4[3].x*.37))+mI4[3].z,c4=cos(a4),s4=sin(a4);vR4=mat2(c4,s4,-s4,c4);objectNormal.xy=vR4*objectNormal.xy;}`);met(s,'vertexShader','#include <begin_vertex>',`#include <begin_vertex>
if(${w.c})transformed.xy=vR4*(transformed.xy-vec2(0.,${w.h}))+vec2(0.,${w.h});`)})}
/** The skins of the game that live:""")
r(" if(VUS.has(m))return m;\n"," if(VUS.has(m))return m;\n if(TRN4[a]){VUS.add(m);return tournant(m,a)}\n")
# --- petites choses en l'air : une seule liste, un seul dessin
r("// ---------- birds: on the ground","""// ---------- small things in the air, one drawing for all: 0 sparks, 1 papers, 2 leaves, 3 water. D.brins: [x,y,z,kind,way,z at the end of the run]
const BRI={L:[],o:null,cle:'',n:300,K:[[20,90],[5,75],[9,75],[24,65]]};
function monteBrins(){const g=new T.InstancedBufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute([-.5,-.5,0,.5,-.5,0,.5,.5,0,-.5,.5,0],3));g.setAttribute('uv',new T.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));g.setIndex([0,1,2,0,2,3]);for(const n of['ou4','br4'])g.setAttribute(n,new T.InstancedBufferAttribute(new Float32Array(BRI.n*4),4));g.instanceCount=0;
 const m=ajoute(new T.MeshBasicMaterial({side:T.DoubleSide}),'brins30',s=>{tete(s,'vertexShader','uniform float vT,vV;attribute vec4 ou4,br4;varying vec4 vB4;');met(s,'vertexShader','#include <project_vertex>',`/* ou4: where, seed; br4: kind, way, height at the end, seed of the place */
float K4=br4.x,h1=fract(ou4.w*7.13),h2=fract(ou4.w*17.7),h3=fract(ou4.w*41.3);vec3 c4=ou4.xyz,d4=vec3(cos(br4.y),0.,-sin(br4.y));vec4 mvPosition;vB4=vec4(K4,h1,uv);
if(K4<.5||K4>2.5){bool eau4=K4>2.5;float l4=eau4?.95:.75,k4=fract(vT/l4+ou4.w),a4=k4*l4,f4=6.283*h1;vec3 v4=eau4?d4*(1.5+.35*h2)+vec3(cos(f4)*.16,1.5+.3*h3,sin(f4)*.16):vec3(cos(f4)*(.4+1.5*h2),1.+1.9*h3,sin(f4)*(.4+1.5*h2));
float vif4=eau4?1.:step(.45,fract(sin(floor(vT*.8+br4.w*9.)*12.99+br4.w*78.2)*437.5))*step(.3,fract(sin(floor(vT*9.)+br4.w*31.)*91.7));/* sparks come by fits */
c4+=v4*a4+vec3(0.,-4.9*a4*a4,0.);if(c4.y<br4.z+.02){c4.y=br4.z+.02;vif4*=eau4?0.:.8;}vec3 w4=(viewMatrix*vec4(v4+vec3(0.,-9.8*a4,0.),0.)).xyz;vec2 u4=length(w4.xy)>1e-3?normalize(w4.xy):vec2(0.,1.);mvPosition=viewMatrix*vec4(c4,1.);float t4=vif4*(1.-k4*(eau4?.3:.8));mvPosition.xy+=(u4*position.y*(eau4?.085:.11)+vec2(-u4.y,u4.x)*position.x*(eau4?.022:.013))*t4;}
else{float l4=7.+5.*h1,k4=fract(vT*(.75+.25*vV)/l4+ou4.w),b4=vT*(2.+3.*h2)+ou4.w*50.,e4=K4<1.5?.26:.11;/* a run of 8 m along the ground, by hops */
c4+=d4*(8.*k4)+vec3(-d4.z,0.,d4.x)*((h3-.5)*3.+.5*sin(b4*.4));c4.y=mix(ou4.y,br4.z,k4)+.05+(.12+.75*h2)*abs(sin(k4*(9.+6.*h1)))*(K4<1.5?1.:.6);float t4=smoothstep(0.,.05,k4)*(1.-smoothstep(.93,1.,k4))*e4*(.8+.5*h1);
vec3 q4=vec3(position.x*(K4<1.5?.72:1.),0.,position.y)*t4;float A4=b4*.7,B4=b4;q4=vec3(cos(A4)*q4.x+sin(A4)*q4.z,0.,-sin(A4)*q4.x+cos(A4)*q4.z);q4=vec3(q4.x,sin(B4)*q4.z,cos(B4)*q4.z);mvPosition=viewMatrix*vec4(c4+q4,1.);}
gl_Position=projectionMatrix*mvPosition;`);tete(s,'fragmentShader','varying vec4 vB4;');met(s,'fragmentShader','#include <color_fragment>',`#include <color_fragment>
{vec2 q=vB4.zw-.5;if(vB4.x<.5)diffuseColor.rgb=vec3(2.6,1.55,.55);else if(vB4.x<1.5)diffuseColor.rgb*=mix(vec3(.86,.84,.78),vec3(.62,.60,.55),step(.5,fract(vB4.w*7.))*step(abs(q.x),.36)*step(.3,vB4.y));else if(vB4.x<2.5){if(abs(q.x)>.32*(1.-4.*q.y*q.y))discard;diffuseColor.rgb*=mix(vec3(.46,.27,.10),vec3(.50,.40,.13),vB4.y);}else diffuseColor.rgb*=vec3(.70,.78,.82);}`)});
 BRI.o=Object.assign(new T.Mesh(g,m),{name:'vie brins',frustumCulled:false,visible:false,matrixAutoUpdate:false});G.add(BRI.o);BRI.L=(D.brins??[]).map(q=>({x:q[0],y:q[2],z:-q[1],k:q[3],a:q[4],f:q[5],d:BRI.K[q[3]][1]}))}
function brins(e){BRI.o.material.color.setScalar(O.clair());const L=BRI.L.map((f,i)=>({f,i,d:hyp(f.x-e.x,f.z-e.z)})).filter(q=>q.d<q.f.d).sort((a,b)=>a.d-b.d),cle=L.map(q=>q.i).sort().join();if(cle===BRI.cle)return;BRI.cle=cle;const{ou4,br4}=BRI.o.geometry.attributes;let n=0;for(const{f,i}of L)for(let j=0,N=BRI.K[f.k][0];j<N&&n<BRI.n;j++,n++){ou4.setXYZW(n,f.x,f.y,f.z,(j+.37*(i%3)+.1)/N);br4.setXYZW(n,f.k,f.a,f.f,(i*.618)%1)}BRI.o.geometry.instanceCount=n;ou4.needsUpdate=br4.needsUpdate=true;BRI.o.visible=n>0}
// ---------- the guns, very far: a glow behind the hills, the rumble a few seconds later, every 40 to 90 s
const ART={o:null,t:25,coup:0,x:0,z:0};
function monteCanons(){ART.o=Object.assign(new T.Mesh(new T.PlaneGeometry(2,1),new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{f:{value:0}},vertexShader:'varying vec2 q;void main(){q=vec2(position.x,position.y+.5);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 q;uniform float f;void main(){float r=length(q);if(r>1.)discard;float k=1.-r;gl_FragColor=vec4(vec3(1.,.66,.36)*k*k*f,1.);}'})),{name:'vie canons',visible:false,frustumCulled:false,renderOrder:1});G.add(ART.o)}
function canons(t,e){const o=ART.o;if(t>ART.t){const a=Math.random()*TAU;ART.x=Math.cos(a);ART.z=Math.sin(a);ART.d=t;ART.coup=t+2.6+Math.random();ART.t=t+40+Math.random()*50;const X=e.x+ART.x*720,Z=e.z+ART.z*720;o.position.set(X,Math.max(0,O.sol(Math.max(-1200,Math.min(1200,X)),Math.max(-1200,Math.min(1200,Z))))+55,Z);o.scale.set(150,120,1);o.rotation.y=Math.atan2(e.x-X,e.z-Z);o.updateMatrixWorld(true)}
 const k=t-(ART.d??-99);o.visible=k<1.9;if(o.visible)o.material.uniforms.f.value=(.30+.55*U.nuit.value)*Math.max(0,1-k/1.9)*(Math.sin(k*23)+Math.sin(k*37+1)>.1?1:.15);if(ART.coup&&t>ART.coup){ART.coup=0;SON.coup('canon',e.x+ART.x*40,e.y,e.z+ART.z*40,.34,160)}}
// ---------- birds: on the ground""")
# --- le son, la mise en place, le tour de garde
r("ailes:1,mouette:1.3,corbeau:1.2}","ailes:1,mouette:1.3,corbeau:1.2,canon:5}")
r(" else if(n==='ailes'){"," else if(n==='canon'){souf('lowpass',110,.5,[[.06,.9],[.45,.25],[.8,.75],[1.3,.22],[1.7,.55],[3.,.14],[4.9,0]]);souf('lowpass',45,.7,[[.08,.8],[1.,.3],[1.75,.6],[4.9,0]])}\n else if(n==='ailes'){")
r("for(const n of['ailes','mouette','corbeau','cloche'])","for(const n of['ailes','mouette','corbeau','cloche','canon'])")
r("monteFumee();monteOiseaux();monteTissus();monteLampes()}","monteFumee();monteOiseaux();monteTissus();monteLampes();monteBrins();monteCanons()}")
r("switch(qui++%5){","switch(qui++%6){case 5:brins(e);break;")
r("peur(t,e,q?.acteurs);","peur(t,e,q?.acteurs);canons(t,e);")
open('vivant30.js','w',encoding='utf8').write(s);print(len(s))
