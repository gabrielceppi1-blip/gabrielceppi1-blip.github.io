// The mountains one sees beyond the second map: four pieces of one mesh, from its edge to the haze. Nobody goes there.
import * as T from 'three';
/** File: rings (u16), points of a ring (u16), heights lo and hi (f32), then for each point x, y (i16, sixteenths of a metre), height (u16), what the sun sees of it, how much sky it has (bytes).
 * n: what nature.js lends (the matters of the ground, their relief), and the two pictures of the map, whose edge goes on outside: the same snow, the same dead leaves on both sides of the line. */
export function lointain(bytes,{uC,uR,sol,ombre,phone}){const b=bytes('horizon_2.bin'),d=new DataView(b.buffer,b.byteOffset,b.byteLength),R=d.getUint16(0,true),N=d.getUint16(2,true),lo=d.getFloat32(4,true),hi=d.getFloat32(8,true),P=new Float32Array(R*N*3),J=new Uint8Array(R*N*2),pas=phone?2:1,O=new T.Group;
 for(let i=0,o=12;i<R*N;i++,o+=8){P[i*3]=d.getInt16(o,true)/16;P[i*3+2]=-d.getInt16(o+2,true)/16;P[i*3+1]=lo+d.getUint16(o+4,true)/65535*(hi-lo);J[i*2]=b[o+6];J[i*2+1]=b[o+7]}
 const m=new T.MeshStandardMaterial({roughness:.96,metalness:0,envMapIntensity:.85});m.name='Lointain';
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,{mc:uC,mr:uR,sol,ombre});
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec2 jour;varying vec3 vW,vG;varying vec2 vJ;').replace('#include <begin_vertex>','#include <begin_vertex>\nvW=position;vG=normal;vJ=jour;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vW,vG;varying vec2 vJ;uniform sampler2DArray mc,mr;uniform sampler2D sol,ombre;vec3 nM;')
   .replace('#include <map_fragment>',`{vec2 w=vW.xz,u=(clamp(w,-446.5,446.5)+448.5)/897.;float y=vW.y,s=smoothstep(3.,110.,max(abs(w.x),abs(w.y))-448.),pr=smoothstep(420.,60.,length(vViewPosition));vec3 k=texture2D(sol,u).rgb,q=texture2D(ombre,u).rgb,G=normalize(vG);
   vec2 g=vec2(w.x*.8+w.y*.6,y*1.3);vec3 a=texture(mr,vec3(w*.0052,6.)).xyz,b=texture(mr,vec3(w.yx*.0171+.3,6.)).xyz,c=texture(mr,vec3(g*.031,6.)).xyz,e=texture(mr,vec3(w*.083,1.)).xyz;
   float n=a.z*.45+b.z*.33+c.z*.22;vec2 v=(a.xy*2.-1.)*.75+(b.xy*2.-1.)*.60+(c.xy*2.-1.)*.45;vec3 M=normalize(G+vec3(v.x,0.,v.y)*.95);
   float neige=smoothstep(108.,170.,y+(n-.5)*95.)*smoothstep(.40,.66,M.y+smoothstep(170.,330.,y)*.16);neige=mix(smoothstep(.34,.60,q.b+(b.z-.5)*.4)*smoothstep(.50,.74,M.y+(b.z-.5)*.3),neige,s);
   float pente=smoothstep(.80,.62,M.y+(b.z-.5)*.2),haie=138.+(n-.5)*80.,foret=smoothstep(haie+18.,haie-18.,y)*(1.-pente*.55);
   vec3 tn=pow(abs(G),vec3(4.));tn/=tn.x+tn.y+tn.z;vec3 roc=mix(texture(mc,vec3(w.y,y,0.).xyz*vec3(.024,.024,0.)+vec3(0.,0.,6.)).rgb*tn.x+texture(mc,vec3(w.x*.024,y*.024,6.)).rgb*tn.z+texture(mc,vec3(w*.024,6.)).rgb*tn.y,texture(mc,vec3(w.y*.12,y*.12,6.)).rgb*tn.x+texture(mc,vec3(w.x*.12,y*.12,6.)).rgb*tn.z+texture(mc,vec3(w*.12,6.)).rgb*tn.y,.30+.35*pr);roc=mix(roc,vec3(dot(roc,vec3(.34,.42,.24)))*vec3(1.04,1.06,1.10),.6)*(.50+1.05*n);
   vec3 pre=mix(vec3(.105,.092,.036),vec3(.060,.074,.026),smoothstep(.40,.62,a.z+(e.z-.5)*.3)),bois=mix(vec3(.018,.034,.019),vec3(.036,.052,.024),b.z);float or=smoothstep(.47,.60,textureLod(mr,vec3(w*.0027+.6,1.),5.).z+(e.z-.5)*.30)*smoothstep(118.,64.,y);bois=mix(bois,mix(vec3(.17,.092,.020),vec3(.115,.045,.016),c.z),or*.62);bois*=.42+1.15*e.z;
   vec3 terre=mix(texture(mc,vec3(w*.4,1.)).rgb,texture(mc,vec3(w*.4,0.)).rgb,.45)*(.75+.5*b.z);terre=mix(terre,texture(mc,vec3(w*.4,2.)).rgb*vec3(1.75,1.10,.55),smoothstep(.30,.80,q.g)*.7);terre=mix(terre,texture(mc,vec3(w*.4,5.)).rgb,smoothstep(.35,.65,k.r+(b.z-.5)*.6)*.7);
   vec3 C=mix(pre,roc,pente);C=mix(C,bois,foret);C=mix(mix(terre,roc,max(smoothstep(.35,.62,k.b*.6+(n-.5)*.5),smoothstep(.86,.62,M.y+(b.z-.5)*.2))),C,smoothstep(0.,.55,s));C=mix(C,vec3(.24,.215,.165),smoothstep(3.2,1.4,y+(e.z-.5)));
   C=mix(C,vec3(.385,.430,.505)*(.74+.46*b.z),neige);nM=normalize(mix(M,normalize(G+vec3(v.x,0.,v.y)*.42),neige));nM=normalize(mix(nM,G,.55*(1.-s)));diffuseColor.rgb=C*mix(.35,1.,smoothstep(-.4,.5,y));}`)
   .replace('#include <normal_fragment_maps>','normal=normalize((viewMatrix*vec4(nM,0.)).xyz);')
   .replace('#include <aomap_fragment>','reflectedLight.directDiffuse*=vJ.x;reflectedLight.directSpecular*=vJ.x*.4;reflectedLight.indirectDiffuse*=.25+.75*vJ.y;reflectedLight.indirectSpecular*=.3*vJ.y;')};m.customProgramCacheKey=()=>'lointain';
 const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('jour',new T.BufferAttribute(J,2,true));const face=(L,i0,i1)=>{for(let r=0;r<R-1;r+=pas)for(let i=i0;i<i1;i+=pas){const e=Math.min(R-1,r+pas),j=(i+pas)%N,a=r*N+i,c=r*N+j,f=e*N+i,h=e*N+j;L.push(a,f,c,c,f,h)}return L};
 g.setIndex(face([],0,N));g.computeVertexNormals();const n=g.attributes.normal;for(let i=0;i<n.count;i++)if(n.getY(i)<0)n.setXYZ(i,-n.getX(i),-n.getY(i),-n.getZ(i));
 m.side=T.DoubleSide;m.shadowSide=T.FrontSide;
 for(let k=0;k<8;k++){const h=new T.BufferGeometry;for(const a in g.attributes)h.setAttribute(a,g.attributes[a]);const X=face([],k*N/8,(k+1)*N/8);h.setIndex(X);const B=new T.Box3,t=new T.Vector3;for(const i of X)B.expandByPoint(t.fromArray(P,i*3));h.boundingBox=B;h.boundingSphere=B.getBoundingSphere(new T.Sphere);const o=new T.Mesh(h,m);o.name='lointain';o.castShadow=o.receiveShadow=false;O.add(o)}
 return O}
