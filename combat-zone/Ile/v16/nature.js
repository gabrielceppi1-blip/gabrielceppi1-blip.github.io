// Nature: the matters of the ground, the undergrowth, the kinds of trees and their wind, moss on the stones, the mountains far away.
import * as T from 'three';
const f3=(a,n=3)=>a.map(v=>v.toFixed(n)).join(','),so=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
/** Always the same number for the same place, on every computer. */
const dice=(x,y,k=0)=>{let h=Math.imul(Math.round(x*64),374761393)+Math.imul(Math.round(y*64),668265263)+Math.imul(k*997+13,1274126177)|0;h=Math.imul(h^h>>>13,1103515245);h^=h>>>16;h=Math.imul(h,1540483477);h^=h>>>15;return(h>>>0)/4294967296};
const patch=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),f=x-i,g=y-j,u=f*f*(3-2*f),v=g*g*(3-2*g);return(dice(i,j)*(1-u)+dice(i+1,j)*u)*(1-v)+(dice(i,j+1)*(1-u)+dice(i+1,j+1)*u)*v};
const LAYERS=8,TILE=.40;   // the eight matters: grass, wood floor, dead leaves, mud, gravel, trodden earth, rock, sand
export function nature({gl,scene,temps,phone,light,N,uSol,uOmbre,uHaut,FOG,SUN,bytes,picture,tex,small}){
const uMasque={value:null},uC={value:null},uR={value:null},humide={value:.5},pas={value:Array.from({length:8},()=>new T.Vector4(0,-99,0,0))};
// ---------- The pictures of the matters, piled up in one texture ----------
async function pile(name,size,color){const D=new Uint8Array(size*size*4*LAYERS),c=document.createElement('canvas');c.width=c.height=size;const x=c.getContext('2d',{willReadFrequently:true});
 const I=await Promise.all(Array.from({length:LAYERS},(_,i)=>picture(bytes(name+i+'.webp'))));I.forEach((im,i)=>{x.drawImage(im,0,0,size,size);D.set(x.getImageData(0,0,size,size).data,i*size*size*4)});
 const t=new T.DataArrayTexture(D,size,size,LAYERS);t.format=T.RGBAFormat;t.type=T.UnsignedByteType;if(color)t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=phone?1:6;t.needsUpdate=true;gl.initTexture(t);t.image.data=null;return t}
// ---------- What the place is like, one point per metre: where grass may grow, hollows, under the trees, near a road ----------
function masque(H,inst,A,routes,HOUSE,K){const M=new Uint8Array(N*N*4),a0=K?190:0,a1=K?707:N,at=(x,z)=>[x+448.5|0,z+448.5|0];
 for(let i=a0;i<a1;i++)for(let j=a0;j<a1;j++)M[(i*N+j)*4]=255;
 {const r=6,S=new Float32Array(N*N),B=new Float32Array(N*N);for(let i=a0;i<a1;i++){let s=0;const o=i*N;for(let j=a0;j<a1;j++){s+=H[o+j];if(j-a0>2*r)s-=H[o+j-2*r-1];const c=j-r;if(c>=a0)S[o+c]=s/Math.min(j-a0+1,2*r+1)}}for(let j=a0;j<a1;j++){let s=0;for(let i=a0;i<a1;i++){s+=S[i*N+j];if(i-a0>2*r)s-=S[(i-2*r-1)*N+j];const c=i-r;if(c>=a0)B[c*N+j]=s/Math.min(i-a0+1,2*r+1)}}
  for(let i=a0+r;i<a1-r;i++)for(let j=a0+r;j<a1-r;j++){const k=i*N+j;M[k*4+1]=255*Math.min(1,Math.max(0,(B[k]-H[k])*2.6))}}
 const disc=(x,z,r,f)=>{for(let i=Math.max(0,z-r+448.5|0);i<=Math.min(N-1,z+r+448.5|0);i++)for(let j=Math.max(0,x-r+448.5|0);j<=Math.min(N-1,x+r+448.5|0);j++){const d=Math.hypot(j-448-x,i-448-z);if(d<r)f((i*N+j)*4,d)}};
 for(const n in inst){const a=A[n];if(!a||!inst[n].length)continue;
  if(/^(sapin|arbre)/.test(n)){for(const[x,y,,,s=1]of inst[n]){const r=/sapin/.test(n)?5:6.5*s;disc(x,-y,r,(k,d)=>{M[k+2]=Math.min(255,M[k+2]+150*(1-d/r))})}continue}
  if(/^(rocher|buisson|terre_|bois|botte|auto|break|camion|fourgon|voiture|caisse|ballon)/.test(n))continue;const P=a.parts.near??a.parts.far;if(!P)continue;
  if(/^(voie|pont_|passage|train_)/.test(n)){const bin=a.bin;for(const[x,y,,d=0,s=1]of inst[n]){const c=Math.cos(d*Math.PI/180)*s,e=Math.sin(d*Math.PI/180)*s;for(const p of P){const q=new Uint16Array(bin,p.p,p.n*4),st=Math.max(1,p.n/2600|0);for(let i=0;i<p.n;i+=st){const u=q[i*4]/65535*p.sz[0]+p.mn[0],v=q[i*4+1]/65535*p.sz[1]+p.mn[1],[J,I]=at(x+u*c-v*e,-(y+u*e+v*c));for(const[di,dj]of[[0,0],[1,0],[-1,0],[0,1],[0,-1]]){const k=((I+di)*N+J+dj)*4;if(k>=0&&k<M.length)M[k]=0}}}}continue}
  const m=[1e9,1e9],X=[-1e9,-1e9];for(const p of P)for(const i of[0,1]){m[i]=Math.min(m[i],p.mn[i]);X[i]=Math.max(X[i],p.mn[i]+p.sz[i])}const w=X[0]-m[0],h=X[1]-m[1];if(!((HOUSE.test(n)||/^(abri|auvent|tente|kiosque|etal)/.test(n))&&Math.min(w,h)>1.5||Math.min(w,h)>3.4))continue;
  for(const[x,y,,d=0,s=1]of inst[n]){const c=Math.cos(d*Math.PI/180),e=Math.sin(d*Math.PI/180),R=Math.hypot(Math.max(-m[0],X[0]),Math.max(-m[1],X[1]))*s+1;disc(x,-y,R,k=>{const i=(k/4/N|0)-448,j=(k/4%N)-448,u=((j-x)*c+(-i-y)*e)/s,v=(-(j-x)*e+(-i-y)*c)/s;if(u>m[0]-.55&&u<X[0]+.55&&v>m[1]-.55&&v<X[1]+.55)M[k]=0})}}
 for(const r of routes??[])for(let q=1;q<r.length;q++){const[x,y]=r[q-1],[X,Y]=r[q],dx=X-x,dy=Y-y,l=dx*dx+dy*dy||1;for(let i=Math.max(0,-Math.max(y,Y)-8+448.5|0);i<=Math.min(N-1,-Math.min(y,Y)+8+448.5|0);i++)for(let j=Math.max(0,Math.min(x,X)-8+448.5|0);j<=Math.min(N-1,Math.max(x,X)+8+448.5|0);j++){const u=j-448,v=448-i,t=Math.min(1,Math.max(0,((u-x)*dx+(v-y)*dy)/l)),d=Math.hypot(u-x-dx*t,v-y-dy*t);if(d>7.5)continue;const k=(i*N+j)*4;M[k]=Math.min(M[k],255*so(2.75,3.9,d+.5*(patch(u*.5,v*.5)-.5)));M[k+3]=Math.max(M[k+3],255*so(7.2,3.2,d))}}
 for(const[,x,y,w,h,d=0]of K?.dalles??[]){const c=Math.cos(d*Math.PI/180),e=Math.sin(d*Math.PI/180);disc(x,-y,Math.hypot(w,h)/2+1,k=>{const i=(k/4/N|0)-448,j=(k/4%N)-448,u=(j-x)*c+(-i-y)*e,v=-(j-x)*e+(-i-y)*c;if(Math.abs(u)<w/2-.2&&Math.abs(v)<h/2-.2)M[k]=0})}
 const t=new T.DataTexture(M,N,N);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;if(uMasque.value&&uMasque.value!==home)uMasque.value.dispose();if(!K)home=t;uMasque.value=t;humide.value=K?.humide??(K?.zom?.62:.42);return t}
let home=null;const ile=()=>{if(uMasque.value!==home)uMasque.value?.dispose();uMasque.value=home;humide.value=.42};
/** In the mist what shines on the water is the mist, not the blue sky. */
const GRIS='{float K=0.;\n#ifdef FOG_EXP2\nK=smoothstep(.005,.022,fogDensity);vec3 sp=reflectedLight.indirectSpecular;float fl=dot(fogColor,vec3(.3,.6,.1));reflectedLight.indirectSpecular=mix(sp,fogColor/max(fl,.001)*dot(sp,vec3(.3,.6,.1))*.8,K);\n#endif\n}';
// ---------- The ground ----------
/** Bare earth where the map wants it, but grass comes back by patches far from the roads. */
const NU='k.r-=.50*smoothstep(.46,.72,n2+(n-.5)*.45)*(1.-.9*q.a)*step(k.r,.88);';
const HEAD='uniform sampler2D sol,ombre,masque;uniform sampler2DArray mc,mr;uniform float humide;float gR;vec2 gN;float gP;';
function sol(m){m.name='Sol';m.onBeforeCompile=s=>{Object.assign(s.uniforms,{sol:uSol,ombre:uOmbre,masque:uMasque,mc:uC,mr:uR,humide});
 s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;').replace('#include <project_vertex>','#include <project_vertex>\nvW=(modelMatrix*vec4(transformed,1.)).xyz;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vW;'+HEAD)
 .replace('#include <map_fragment>',`{vec2 w=vW.xz,u=(w+448.5)/897.,uv=w*${TILE.toFixed(2)};float D=length(vViewPosition),far=smoothstep(7.,46.,D);vec3 k=texture2D(sol,u).rgb;vec4 q=texture2D(masque,u);
  float n=texture(mr,vec3(w*.0173,1.)).z,n2=texture(mr,vec3(w.yx*.0061+.37,5.)).z,n3=texture(mr,vec3(w*.071+.11,3.)).z;n=clamp((n-.5)*1.7+.5,0.,1.);${NU}
  float dirt=smoothstep(.30,.60,k.r+(n-.5)*.26+(n3-.5)*.20),wood=smoothstep(.16,.62,q.b+(n-.5)*.35),wet=clamp(q.g*1.15+dirt*.30+(n2-.45)*.7+humide-.5,0.,1.),road=q.a,rut=max(smoothstep(.13,.02,abs(road-.80)),smoothstep(.13,.02,abs(road-.42)))*smoothstep(.45,.70,n2+(n3-.5)*.5);
  float W[8];W[0]=(1.-dirt)*(1.-.92*wood);W[1]=(1.-dirt)*wood*(.55+.75*(1.-n));W[2]=wood*(1.-.55*dirt)*(.05+1.35*smoothstep(.42,.78,n+(n3-.5)*.4));W[3]=dirt*(.12+.95*smoothstep(.40,.85,wet))+rut*.7;W[4]=dirt*(.10+.55*road+.75*smoothstep(.55,.8,n3))+road*.42*(1.-dirt);W[5]=dirt*(.78-.45*wet);W[6]=0.;W[7]=smoothstep(.3,.6,k.g+(n3-.5)*.2)*1.8;
  int a=0,b=1,c=2;float A=-1.,B=-1.,C=-1.;for(int i=0;i<8;i++){float v=W[i];if(v>A){C=B;c=b;B=A;b=a;A=v;a=i;}else if(v>B){C=B;c=b;B=v;b=i;}else if(v>C){C=v;c=i;}}
  vec3 ra=texture(mr,vec3(uv,float(a))).xyz,rb=texture(mr,vec3(uv,float(b))).xyz,rc=texture(mr,vec3(uv,float(c))).xyz;
  float ha=A+ra.z*.55,hb=B+rb.z*.55,hc=C+rc.z*.55,top=max(ha,max(hb,hc))-.22;ha=max(0.,ha-top)*step(.01,A);hb=max(0.,hb-top)*step(.03,B);hc=max(0.,hc-top)*step(.03,C);float t=ha+hb+hc;ha/=t;hb/=t;hc/=t;
  vec3 ca=texture(mc,vec3(uv,float(a))).rgb;ca=mix(ca,texture(mc,vec3(w.yx*.093+.2,float(a))).rgb,.30+.45*far);vec3 col=ca*ha+texture(mc,vec3(uv,float(b))).rgb*hb+texture(mc,vec3(uv,float(c))).rgb*hc;
  float hh=ra.z*ha+rb.z*hb+rc.z*hc;gN=(ra.xy*ha+rb.xy*hb+rc.xy*hc)*2.-1.;
  float gs=(a==0?ha:0.)+(b==0?hb:0.)+(c==0?hc:0.);col=mix(col,col*mix(vec3(.80,.98,.72),vec3(1.36,1.13,.80),smoothstep(.30,.80,n2+(n-.5)*.5)),gs);
  float mu=(a==3?ha:0.)+(b==3?hb:0.)+(c==3?hc:0.),ro=smoothstep(.35,.62,k.b+(hh-.5)*.3);
  if(ro>.01){vec2 g=vec2(w.x*.8+w.y*.6,vW.y*1.25)*.17;vec3 r1=mix(texture(mc,vec3(g,6.)).rgb,texture(mc,vec3(w*.13,6.)).rgb,.35);vec3 r2=texture(mr,vec3(g,6.)).xyz;r1*=.55+.9*r2.z;r1=mix(r1,vec3(.055,.068,.022),smoothstep(.52,.80,n3+(n-.5)*.6)*.7);col=mix(col,r1,ro);gN=mix(gN,r2.xy*2.-1.,ro);}
  col*=(.70+.62*n2)*(.86+.28*n)*(1.-.20*rut);col*=mix(1.,.72+.56*hh,.75*(1.-.6*far));
  float dw=wet*(dirt*.75+.25);gP=smoothstep(.60,.80,wet*dirt+(.42-hh)*.55+(n-.5)*.18)*(1.-smoothstep(.02,.2,rut)*.9)*(1.-ro)*smoothstep(.55,.95,humide+wet*.6);col*=1.-.42*dw;col=mix(col,col*.42,gP);
  gR=mix(.95,.60,dw*(.4+.6*mu));gR=mix(gR,.07,gP);gN*=(1.-gP*.97)*mix(1.,.25,far);
  col*=mix(.50,1.,smoothstep(-.05,.45,vW.y));col=mix(col,col*vec3(.35,.55,.55),smoothstep(0.,-3.,vW.y));diffuseColor.rgb=col;}`)
 .replace('#include <roughnessmap_fragment>','float roughnessFactor=gR;')
 .replace('#include <normal_fragment_maps>',phone?'':`{vec3 up=normal,X=(viewMatrix*vec4(1.,0.,0.,0.)).xyz,sx=normalize(X-up*dot(up,X)),sz=cross(sx,up);vec2 g=gN*(1.05*(1.-smoothstep(14.,70.,length(vViewPosition))));normal=normalize(up*sqrt(max(.05,1.-dot(g,g)))+sx*g.x-sz*g.y);}`)
 .replace('#include <aomap_fragment>',`{float o=texture2D(ombre,(vW.xz+448.5)/897.).r;reflectedLight.indirectDiffuse*=mix(.40,1.,o);reflectedLight.directDiffuse*=mix(.72,1.,o);}`+GRIS)};m.customProgramCacheKey=()=>'sol16';return m}
// ---------- The undergrowth: three kinds of tufts that follow the player ----------
let tufts=[];const group=new T.Group;group.frustumCulled=false;let sheet=null;
const V=`uniform sampler2D sol,haut,masque,ombre;uniform sampler2DArray mr;uniform vec3 oeil;uniform float temps;uniform vec4 pas[8];attribute vec4 place;varying vec3 vC,vG;varying float vH;vec2 gw;float gy,gs,gd;`;
/** kind 0: short grass, 1: tall plants, 2: what lies on the ground. */
function tuft(kind,count,L,eye){const P=[],U=[],X=[],quad=(p,u)=>{const k=P.length/3;for(const v of p)P.push(...v);for(const v of u)U.push(...v);X.push(k,k+1,k+2,k,k+2,k+3)};
 if(kind===2)quad([[-.5,0,-.5],[.5,0,-.5],[.5,0,.5],[-.5,0,.5]].reverse(),[[0,0],[1,0],[1,1],[0,1]]);
 else{const n=kind?2:3,lean=kind?.10:.24;for(let i=0;i<n;i++){const a=i*Math.PI/n+(kind?.3:0),c=Math.cos(a),s=Math.sin(a),o=kind?0:.10,p=(x,y)=>[x*c-s*(o*(i%2?1:-1)+y*lean*(i%2?1:-1)),y,x*s+c*(o*(i%2?1:-1)+y*lean*(i%2?1:-1))];quad([p(-.5,0),p(.5,0),p(.5,1),p(-.5,1)],[[0,0],[1,0],[1,1],[0,1]])}}
 const g=new T.InstancedBufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setAttribute('normal',new T.Float32BufferAttribute(P.map((_,i)=>i%3===1?1:0),3));g.setIndex(X);const o=new Float32Array(count*4);for(let i=0;i<count;i++)o.set([Math.random()*L,Math.random()*L,Math.random()*6.2832,Math.random()],i*4);g.setAttribute('place',new T.InstancedBufferAttribute(o,4));g.instanceCount=count;
 const m=new T.MeshStandardMaterial({map:sheet,roughness:.92,side:T.DoubleSide,alphaTest:kind===2?.5:.36,envMapIntensity:.55,alphaToCoverage:kind!==2&&!phone});
 const WHAT=[`float dry=n2+(n-.5)*.5+(h1-.5)*.35;cell=dry>.66?2.:dry>.44?1.:0.;size=vec2(.62,.42)*(.58+.70*h2);k0=g*(1.-.62*wood)*(.55+.75*n);`,
  `float p=smoothstep(.35,.75,n+(n2-.5)*.6);if(wood>.38){cell=h1<.32?5.:h1<.80?6.:h1<.93?7.:10.;size=vec2(.80,cell>8.?.95:.64)*(.55+.60*h2);k0=g*step(h3,.36);}else{cell=h1<.30?3.:h1<.66?4.:h1<.80?11.:h1<.90?7.:8.;size=vec2(.84,.80)*(.55+.50*h2)*(cell==8.?.60:cell==7.?.9:1.);k0=g*step(h3,.05+.50*p);}`,
  `cell=h1<.40?12.:h1<.74?13.:h1<.90?14.:15.;if(q.a>.35&&h2>.45)cell=15.;size=vec2(.62*(.6+.7*h2));k0=max(q.r,step(.55,q.a)*step(k.r,.93)*.9)*step(h3,.10+.90*wood+(cell==15.?.35*q.a+.25*dirt:0.));`][kind];
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,{temps,sol:uSol,haut:uHaut,oeil:eye,ombre:uOmbre,masque:uMasque,mr:uR,pas});
  s.vertexShader='precision highp sampler2DArray;\n'+V+'\n'+s.vertexShader.replace('#include <uv_vertex>',`#include <uv_vertex>
   {float L=${L.toFixed(1)};gw=mod(place.xy-oeil.xz+L*.5,L)-L*.5+oeil.xz;vec2 u=(gw+448.5)/897.;vec3 k=texture2D(sol,u).rgb;vec4 q=texture2D(masque,u);gy=texture2D(haut,u).r;gd=length(gw-oeil.xz);
    float n=clamp((textureLod(mr,vec3(gw*.0173,1.),0.).z-.5)*1.7+.5,0.,1.),n2=textureLod(mr,vec3(gw.yx*.0061+.37,5.),0.).z,h1=fract(place.w*7.313),h2=fract(place.w*31.71),h3=fract(place.w*113.13);${NU}float wood=smoothstep(.16,.62,q.b+(n-.5)*.35),dirt=smoothstep(.30,.60,k.r+(n-.5)*.26),cell,k0;vec2 size;
    float g=q.r*smoothstep(.62,.30,k.r+(n-.5)*.2)*smoothstep(.4,.15,k.g)*smoothstep(.5,.2,k.b)*smoothstep(.25,.6,gy);${WHAT}
    gs=k0*smoothstep(L*.5,L*.32,gd);if(gs<.12)gs=0.;gG=size*vec2(mix(.7,1.,gs),gs);
    vMapUv=(vec2(mod(cell,4.),floor(cell*.25))+clamp(vec2(uv.x,1.-uv.y),.008,.992))*.25;vH=uv.y;
    float o=texture2D(ombre,u).r;vC=mix(vec3(.80,.90,.58),vec3(1.05,.98,.60),smoothstep(.3,.75,n2+(h2-.5)*.4))*mix(1.,.80,wood)*(.80+.35*h1)*mix(.55,1.,o);vG=mix(vec3(.070,.078,.028),vec3(.080,.062,.028),wood)*mix(.55,1.,o);}`)
   .replace('#include <beginnormal_vertex>',kind===2?'vec3 objectNormal=vec3(0.,1.,0.);':'vec3 objectNormal=normalize(vec3(sin(place.z)*.30,1.,cos(place.z)*.30));')
   .replace('#include <begin_vertex>',kind===2?`float c0=cos(place.z),s1=sin(place.z);vec2 r=vec2(position.x*c0-position.z*s1,position.x*s1+position.z*c0)*gG.x*step(.01,gs);vec2 wv=gw+r;vec3 transformed=gs>0.?vec3(wv.x,texture2D(haut,(wv+448.5)/897.).r+.028+.022*fract(place.w*51.),wv.y):vec3(0.,-60.,0.);`
   :`float c0=cos(place.z),s1=sin(place.z);vec3 transformed=vec3((position.x*c0-position.z*s1)*gG.x,position.y*gG.y,(position.x*s1+position.z*c0)*gG.x);float hq=position.y*position.y*gG.y,gu=.55+.45*sin(temps*.43+gw.x*.045+gw.y*.03);
    transformed.x+=hq*(.20*gu*sin(temps*1.9+gw.x*.55+gw.y*.35)+.16*gu);transformed.z+=hq*.17*gu*cos(temps*1.5+gw.y*.6+gw.x*.2);
    for(int i=0;i<8;i++){vec2 r=gw-pas[i].xz;float f=smoothstep(.95,.12,length(r))*step(abs(gy-pas[i].y),1.2)*pas[i].w;transformed.xz+=normalize(r+vec2(1e-3))*f*position.y*gG.y*.75;transformed.y*=1.-.62*f;}
    if(gs<=0.)transformed=vec3(0.,-60.,0.);else transformed+=vec3(gw.x,gy-.035,gw.y);`).replace('vec2 gw;','vec2 gw,gG;');
  s.vertexShader=s.vertexShader.replace('float gy,gs,gd;','float gy,gs,gd;vec2 gG;');
  s.fragmentShader='varying vec3 vC,vG;varying float vH;\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>\n${kind===2?'diffuseColor.rgb*=vC*.62;':'diffuseColor.rgb=mix(vG,diffuseColor.rgb*vC,smoothstep(-.04,.42,vH));'}`).replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')
   .replace('#include <aomap_fragment>',kind===2?'':`{vec3 V=normalize(vViewPosition);float t=pow(max(0.,dot(V,-directionalLights[0].direction)),3.);reflectedLight.directDiffuse*=1.+1.1*t*vH;}`)};m.customProgramCacheKey=()=>'pousse'+kind+'|'+L;
 m.name='Pousses '+kind;const M=new T.Mesh(g,m);M.frustumCulled=false;M.receiveShadow=true;M.renderOrder=kind===2?1:0;return M}
/** Leaves let go by the trees, that turn slowly down to the ground. */
function chute(count,L,eye){const g=new T.InstancedBufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute([-.5,-.5,0,.5,-.5,0,.5,.5,0,-.5,.5,0],3));g.setAttribute('uv',new T.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));g.setAttribute('normal',new T.Float32BufferAttribute([0,1,0,0,1,0,0,1,0,0,1,0],3));g.setIndex([0,1,2,0,2,3]);const o=new Float32Array(count*4);for(let i=0;i<count;i++)o.set([Math.random()*L,Math.random()*L,Math.random()*6.2832,Math.random()],i*4);g.setAttribute('place',new T.InstancedBufferAttribute(o,4));g.instanceCount=count;
 const m=new T.MeshStandardMaterial({roughness:.8,side:T.DoubleSide,envMapIntensity:.7});m.onBeforeCompile=s=>{Object.assign(s.uniforms,{temps,haut:uHaut,masque:uMasque,oeil:eye});
  s.vertexShader='uniform sampler2D haut,masque;uniform vec3 oeil;uniform float temps;attribute vec4 place;varying vec2 vQ;varying vec3 vC;\n'+s.vertexShader.replace('#include <begin_vertex>',`float L=${L.toFixed(1)},h1=fract(place.w*7.313),h2=fract(place.w*31.71),h3=fract(place.w*113.13),f=fract(place.w+temps*(.040+.035*h2)),a=temps*(.8+1.7*h1)+place.z,b=temps*(.6+1.3*h2)+place.z*2.;
   vec2 w=mod(place.xy+vec2(.42,.23)*temps-oeil.xz+L*.5,L)-L*.5+oeil.xz+.55*vec2(sin(a*.8),cos(b*.9)),u=(w+448.5)/897.;vec4 q=texture2D(masque,u);float k=step(h3,q.b*1.3-.12)*step(.15,q.r+q.a)*smoothstep(0.,.04,f)*smoothstep(1.,.985,f)*(.055+.045*h1);
   vec3 p=position*k;p=vec3(p.x*cos(a)-p.y*sin(a),p.x*sin(a)+p.y*cos(a),0.);p=vec3(p.x,p.y*cos(b),p.y*sin(b));vec3 transformed=k>0.?p+vec3(w.x,texture2D(haut,u).r+(1.-f)*(6.+3.*h2)+.03,w.y):vec3(0.,-60.,0.);vQ=uv-.5;vC=h1<.4?vec3(.52,.33,.045):h1<.75?vec3(.40,.17,.035):vec3(.25,.12,.045);`);
  s.fragmentShader='varying vec2 vQ;varying vec3 vC;\n'+s.fragmentShader.replace('#include <map_fragment>','{float e=abs(vQ.x)/max(.02,.27*(1.-pow(abs(vQ.y+.04)*2.,1.8)));if(e>1.||abs(vQ.y)>.49)discard;diffuseColor.rgb=vC*(.75+.35*step(.1,abs(vQ.x)*6.));}').replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')};m.customProgramCacheKey=()=>'chute';m.name='Feuilles qui tombent';
 const M=new T.Mesh(g,m);M.frustumCulled=false;return M}
let eye={value:new T.Vector3};
function grass(count,size,e){eye=e;for(const t of tufts){group.remove(t);t.geometry.dispose();t.material.dispose()}tufts=[];if(!group.parent)scene.add(group);if(!count||!sheet)return group;const d=phone?.6:1;
 tufts=[tuft(0,Math.round(count*1.30*d),size*.68,e),tuft(1,Math.round(count*.36*d),size*1.45,e),tuft(2,Math.round(count*.40*d),size*.62,e),chute(phone?60:170,28,e)];group.add(...tufts);return group}
/** Those who walk bend the grass: the seven nearest, and the player. */
function marche(L,e){const o=pas.value,p=[];for(const a of L){if(a.dead||a.hidden)continue;const d=(a.x-e.x)**2+(a.z-e.z)**2;if(d<500)p.push([d,a])}p.sort((a,b)=>a[0]-b[0]);o[0].set(e.x,e.y-1.6,e.z,.8);for(let i=1;i<8;i++){const a=p[i-1]?.[1];a?o[i].set(a.x,a.y,a.z,1):o[i].set(0,-99,0,0)}}
// ---------- Trees ----------
/** The old names of the maps become kinds of trees, by groves: same places, better things. */
function especes(inst,A){if(!A.sapin_n1||!A.arbre_bouleau)return inst;const out={...inst},put=(n,q,k=1)=>{const s=q[4]*k*(.90+.24*dice(q[0],q[1],3));(out[n]??=[]).push([q[0],q[1],q[2],q[3],s,q[5]])};
 for(const n of['sapin','arbre_a','arbre_b']){const L=inst[n];if(!L)continue;delete out[n];for(const q of L){const[x,y]=q,g=patch(x/46+3.1,y/46+7.7),h=dice(x,y,1),r=dice(x,y,2);
  if(n==='sapin'){if(r<.045)put('arbre_mort',q);else if(g<.46)put(h<.46?'sapin_n1':h<.76?'sapin_n2':h<.94?'sapin_n3':'arbre_bouleau',q);else if(g<.57)put(h<.52?'sapin_pin':h<.80?'sapin_n1':'arbre_bouleau',q);else put(h<.46?'arbre_bouleau':h<.62?'arbre_hetre':h<.74?'arbre_erable':h<.90?'sapin_n3':'sapin_n1',q)}
  else if(n==='arbre_a')put(r<.05?'arbre_mort':h<.36?'arbre_bouleau':h<.62?'arbre_erable':h<.82?'arbre_hetre':'arbre_peuplier',q);else put(r<.04?'arbre_mort':h<.46?'arbre_chene':h<.74?'arbre_hetre':'arbre_erable',q)}}
 for(const n of['buisson_0','buisson_1','buisson_2','buisson_3','bois_mort']){const L=inst[n];if(!L)continue;delete out[n];for(const q of L){const h=dice(q[0],q[1],1),k=n==='bois_mort'?(h<.42?h<.2?'souche_1':'souche_2':n):h<.36?'buisson_or':h<.68?'buisson_roux':h<.84?'buisson_nu':n;(out[k]??=[]).push(q)}}return out}
/** The woods of a small map get thicker: outside its edge, and inside far from the roads, the paths and all that serves. */
function bois(m,terrain,solids){const K=m.K,n={montagne:[70,430],foret:[24,420],champs:[0,170],village:[0,260],ville:[0,40],industrie:[0,60],port:[0,30]}[K.autour];if(!n||!m.inst.sapin&&!m.inst.arbre_a)return m.inst;const out={...m.inst},P=[],G=new Map,key=(x,y)=>Math.floor(x/8)*4096+Math.floor(y/8);let seed=77;const r=()=>dice(seed++,m.id.length,9);
 const free=(x,y,d)=>{const i=Math.floor(x/8),j=Math.floor(y/8);for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(const q of G.get((i+a)*4096+j+b)??[])if((q[0]-x)**2+(q[1]-y)**2<d*d)return false;return true},keep=(x,y)=>{(G.get(key(x,y))??G.set(key(x,y),[]).get(key(x,y))).push([x,y])};
 for(const n of['sapin','arbre_a','arbre_b'])for(const q of m.inst[n]??[])keep(q[0],q[1]);
 const S=[],road=(x,y,w)=>(m.routes??[]).some(R=>R.some((p,i)=>i%3===0&&Math.hypot(p[0]-x,p[1]-y)<w)),posts=[...K.depart??[],...K.libre??[],...K.machines??[],...K.tels??[],K.gen,K.avion,K.grenade,K.forge,K.A,K.B,...K.sites??[]].filter(Boolean);
 for(const k in m.inst){if(/^(sapin|arbre|buisson|rocher_0)/.test(k)||!solids[k])continue;for(const q of m.inst[k])S.push([q[0],q[1],solids[k]*(q[4]??1)])}
 const put=(x,y)=>{const h=r(),k=K.autour==='montagne'||K.autour==='foret'?h<.72?'sapin':h<.88?'arbre_a':'arbre_b':h<.40?'sapin':h<.72?'arbre_a':'arbre_b';(out[k]===m.inst[k]?out[k]=[...m.inst[k]??[]]:out[k]).push([+x.toFixed(2),+y.toFixed(2),terrain(x,-y)-.08,r()*360,.82+r()*.45,(r()*4)|0]);keep(x,y)};
 for(let i=0,t=0;K.zom&&i<n[0]&&t<n[0]*40;t++){const x=(r()-.5)*2*m.half,y=(r()-.5)*2*m.half;if(m.edge(x,-y)>-5||patch(x/34+9,y/34+2)<.46||!free(x,y,4.2)||road(x,y,8.5)||posts.some(p=>Math.hypot(p[0]-x,p[1]-y)<6)||S.some(s=>Math.hypot(s[0]-x,s[1]-y)<s[2]+3.2))continue;put(x,y);i++}
 for(let i=0,t=0;i<n[1]&&t<n[1]*30;t++){const w=r(),x=(r()-.5)*2*(m.half+105),y=(r()-.5)*2*(m.half+105),e=m.edge(x,-y);if(e<3||e>18+w*w*95||Math.max(Math.abs(x),Math.abs(y))>250||terrain(x,-y)<2.5||!free(x,y,e<30?3.4:5)||road(x,y,6.5)||S.some(s=>Math.hypot(s[0]-x,s[1]-y)<s[2]+2.2))continue;put(x,y);i++}
 return out}
const TEINTES={sapin:[[.86,.80,.64],[1.06,.94,.66]],sapin_pin:[[.80,.86,.72],[1.02,.96,.72]],arbre_bouleau:[[.86,.74,.52],[.66,.78,.46]],arbre_erable:[[1.0,.58,.38],[.92,.86,.50]],arbre_hetre:[[.92,.62,.42],[.90,.84,.52]],arbre_chene:[[.86,.64,.44],[.70,.78,.48]],arbre_peuplier:[[.84,.76,.48],[.62,.74,.42]],arbre_mort:[[.9,.88,.84],[.7,.68,.66]]};
function teinte(n,x,y){const t=TEINTES[n]??(/^sapin_n/.test(n)?TEINTES.sapin:null);if(!t)return null;const h=dice(x,y,5),v=.86+.28*dice(x,y,6);return t[0].map((a,i)=>(a+(t[1][i]-a)*h*h)*v)}
const VENT=`{vec3 o=instanceMatrix[3].xyz;float f=nat.x,gu=.55+.45*sin(temps*.37+o.x*.021+o.z*.017);transformed.xz+=f*f*.30*gu*vec2(sin(temps*1.15+o.x*.9+o.z),cos(temps*.93+o.x*.7));`;
const DECL='#include <common>\nattribute vec2 nat;uniform float temps;varying float vA;';
const LUEUR=`{vec3 V=normalize(vViewPosition),L=directionalLights[0].direction;float t=pow(max(0.,dot(V,-L)),2.5);reflectedLight.directDiffuse*=vec3(1.)+t*vec3(1.35,1.15,.45);reflectedLight.directSpecular*=.25;reflectedLight.indirectSpecular*=.35;}`;
/** Wood, leaves near, picture far away: the same light on the three. */
function arbre(b,n,key){const m=b.clone(),leaf=/^Feuilles/.test(n),far=/^Loin/.test(n);m.name=key;m.normalMap=null;m.color.setRGB(1,1,1);m.side=leaf||far?T.DoubleSide:T.FrontSide;m.roughness=leaf||far?.82:.95;m.envMapIntensity=leaf||far?.7:.8;m.alphaTest=/mort|_nu/.test(n)?far||leaf?.24:0:far?.40:leaf?.42:0;m.alphaToCoverage=(leaf||far)&&!phone;const sat=/sapin_n/.test(n)?.50:/sapin/.test(n)?.72:/buisson/.test(n)?.62:.80;if(/buisson/.test(n)&&leaf)m.color.setRGB(...(/_or/.test(n)?[.98,.80,.42]:[.80,.66,.50]));if(/mort|_nu/.test(n))m.color.setRGB(1.9,1.75,1.6);
 m.onBeforeCompile=s=>{s.uniforms.temps=temps;s.vertexShader=s.vertexShader.replace('#include <common>',DECL+(far?'mat3 gM;vec3 gV,gX;':''));
  if(far)s.vertexShader=s.vertexShader.replace('#include <uv_vertex>',`#include <uv_vertex>
    {mat3 M=mat3(instanceMatrix);float s2=dot(M[1],M[1]);gM=transpose(M)/sqrt(s2);vec3 v=cameraPosition-instanceMatrix[3].xyz;v.y=0.;v=normalize(v);gV=v;gX=vec3(v.z,0.,-v.x);vec3 l=gM*v;float a=floor(mod(atan(-l.z,l.x)/6.2831853*8.+.5,8.));vMapUv=(vec2(mod(a,4.),floor(a*.25))+vec2(uv.x,uv.y))*vec2(.25,.5);}`)
   .replace('#include <beginnormal_vertex>','vec3 objectNormal=gM*normalize(gX*normal.x+vec3(0.,normal.y,0.)+gV*.55);')
   .replace('#include <begin_vertex>','vA=mix(.94,.62,uv.y);vec3 transformed=gM*(gX*position.x)+vec3(0.,position.y,0.);');
  else s.vertexShader=s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvA=nat.y;\n#ifdef USE_INSTANCING\n'+VENT+(leaf?'float p=position.x*4.3+position.y*2.9+position.z*3.7+o.x;transformed+=f*.034*gu*vec3(sin(temps*4.1+p),sin(temps*5.3+p*1.7),cos(temps*3.7+p*1.3));':'')+'}\n#endif');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vA;').replace('#include <map_fragment>',`#include <map_fragment>\n${leaf||far?`{float g=dot(diffuseColor.rgb,vec3(.3,.6,.1));diffuseColor.rgb=mix(vec3(g),diffuseColor.rgb,${sat.toFixed(2)});}`:''}diffuseColor.rgb*=vA;`);
  if(leaf||far){s.fragmentShader=s.fragmentShader.replace('#include <color_fragment>',leaf?'#ifdef USE_COLOR\nif(vMapUv.x<.944)diffuseColor.rgb*=vColor;\n#endif':'#include <color_fragment>').replace('#include <normal_fragment_begin>','vec3 normal=normalize(normalize(vNormal)+directionalLights[0].direction*.38);vec3 nonPerturbedNormal=normal;').replace('#include <aomap_fragment>',LUEUR);
   if(leaf)s.fragmentShader=s.fragmentShader.replace('#include <alphatest_fragment>',`{float c=abs(dot(normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition))),normalize(vViewPosition)));if(vMapUv.x<.944)diffuseColor.a*=smoothstep(.04,.26,c);}\n#include <alphatest_fragment>`)}
  else s.fragmentShader=s.fragmentShader.replace('#include <color_fragment>','')};
 m.customProgramCacheKey=()=>'arbre'+(leaf?'F':far?'L':'B')+sat;return m}
/** Moss on what looks at the sky. */
function mousse(s,k=1){s.uniforms.mc=uC;s.uniforms.mr=uR;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2DArray mc,mr;').replace('#include <map_fragment>',`#include <map_fragment>
  {vec3 up=inverseTransformDirection(normalize(vNormal),viewMatrix);float n=texture(mr,vec3(vW.xz*.31,3.)).z,h=texture(mr,vec3((vW.xz+vW.yy)*.9,1.)).z,k=smoothstep(.34,.74,up.y*.78+(n-.5)*.85+(h-.5)*.35+.06)*${k.toFixed(2)};diffuseColor.rgb*=vec3(.80,.86,.88);diffuseColor.rgb=mix(diffuseColor.rgb,texture(mc,vec3((vW.xz+vW.yy*.5)*.8,1.)).rgb*vec3(.62,.86,.40)*(.55+.9*h),k);}`)}
/** Worn tar: the tracks of the wheels, holes where the gravel shows, damp places. e: how far from the middle (0..1), in the words of the shader. */
function usure(s,e){Object.assign(s.uniforms,{mc:uC,mr:uR,humide});s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2DArray mc,mr;uniform float humide;float gU;').replace('#include <color_fragment>',`#include <color_fragment>
  {float e=${e};vec2 w=vW.xz;float n=texture(mr,vec3(w*.0173,1.)).z,n3=texture(mr,vec3(w*.083+.11,3.)).z,n5=texture(mr,vec3(w*.23,4.)).z,tr=e>0.?smoothstep(.21,.02,abs(e-.47)):0.;
   diffuseColor.rgb*=(1.-.14*tr)*(.86+.30*n);float hole=smoothstep(.66,.74,n3*.58+n5*.34+(n-.5)*.30+smoothstep(.50,1.,e)*.15)*step(e,1.3);vec3 g=texture(mc,vec3(w*.42,4.)).rgb;diffuseColor.rgb=mix(diffuseColor.rgb,g*(.55+.6*n5),hole*.92);
   float dp=smoothstep(.42,.74,n+humide*.55-.24+tr*.12+hole*.22);diffuseColor.rgb*=1.-.36*dp;gU=mix(.93,.44,dp*(.45+.55*tr));float pool=smoothstep(.66,.72,dp*.5+hole*.22+(n-.5)*.35+(n3-.5)*.26)*smoothstep(.45,.65,humide);diffuseColor.rgb*=1.-.45*pool;gU=mix(gU,.07,pool);}`).replace('#include <roughnessmap_fragment>','float roughnessFactor=min(roughness,gU);').replace('#include <lights_fragment_end>','#include <lights_fragment_end>\n'+GRIS)}
// ---------- The mountains: one long picture drawn where nothing else is ----------
let monts=null;async function horizon(){const[a,b]=await Promise.all([tex('nat_monts_a.webp',0,{clamp:1,full:1}),tex('nat_monts_b.webp',0,{clamp:1,full:1})]);for(const t of[a,b]){t.wrapS=T.RepeatWrapping;t.needsUpdate=true}
 const P=[],U=[],X=[],n=72,R=[-2,0,1.5,3.5,6,9,12.5];R.forEach((e,j)=>{for(let i=0;i<=n;i++){const t=i/n*Math.PI*2,y=Math.tan(e*Math.PI/180)*900;P.push(Math.cos(t)*900,y,-Math.sin(t)*900);U.push(i/n,(12.5-e)/14.5);if(j&&i<n){const k=j*(n+1)+i,l=k-n-1;X.push(l,l+1,k+1,l,k+1,k)}}});
 const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(X);
 const Z=T.ShaderLib.standard.uniforms.airZ,m=new T.ShaderMaterial({side:T.DoubleSide,transparent:true,depthWrite:false,uniforms:{...Z?{airZ:Z}:{},a:{value:a},b:{value:b},f:{value:FOG},L:{value:SUN.clone()},cs:{value:new T.Color},ciel:{value:new T.Color},brume:{value:0},dens:{value:.001},nuit:{value:0}},
  vertexShader:'varying vec2 u;varying float e;varying vec3 d;void main(){u=uv;d=position;e=position.y/900.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);gl_Position.z=gl_Position.w*.999999;}',
  fragmentShader:`uniform sampler2D a,b;uniform vec3 f,L,cs,ciel;uniform float brume,dens,nuit;varying vec2 u;varying float e;varying vec3 d;${Z?'uniform vec4 airZ[4];vec3 lueur(vec3 v){float s=max(dot(v,airZ[0].xyz),0.),a=s*s,b=a*a*a*a;return airZ[1].rgb*(a*.20+b*.36+b*b*b*.60);}':'vec3 lueur(vec3 v){return vec3(0.);}'}void main(){vec4 q=texture2D(a,u);if(q.a<.03)discard;vec3 k=texture2D(b,u).rgb,n=normalize(q.rgb*2.-1.);float l=max(0.,dot(n,L)),r=smoothstep(.30,.72,k.b);
   vec3 wood=mix(vec3(.020,.038,.021),mix(vec3(.085,.052,.016),vec3(.058,.060,.022),r),smoothstep(.55,.9,fract(k.b*5.+u.x*17.))*.42*(1.-k.g)),c=k.r<.5?mix(wood,vec3(.105,.122,.140),smoothstep(.15,1.,k.r*2.)):mix(vec3(.105,.122,.140),vec3(.80,.84,.90),k.r*2.-1.);
   c*=(cs*l*.318+ciel*(.62+.38*n.y))*mix(.66,1.08,k.b);float h=1.-exp(-(k.g*1.55+.10)*(1.+dens*160.));h*=mix(1.,.80,smoothstep(.02,.17,e));c=mix(c,f*1.04+lueur(normalize(vec3(d.x,max(d.y,0.),d.z))),clamp(h,0.,1.));
   float v=mix(1.,.30,brume)*smoothstep(mix(-.012,.02,brume),mix(.006,.15,brume),e);gl_FragColor=vec4(c,q.a*v);
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
  }`});m.name='Monts';monts=new T.Mesh(g,m);monts.frustumCulled=false;monts.renderOrder=-1;scene.add(monts)}
let sun=null;const d3=new T.Vector3;
/** Before each picture: the mountains take the light of the moment. */
function suit(cam){if(!monts)return;sun??=scene.children.find(o=>o.isDirectionalLight&&o.castShadow&&o.intensity>0);const u=monts.material.uniforms,D=scene.userData.dome?.material.uniforms;monts.position.copy(cam.position);monts.position.y-=Math.max(0,cam.position.y-8)*.16;monts.visible=!!scene.fog;if(sun){u.L.value.copy(d3.copy(sun.position).sub(sun.target.position).normalize());u.cs.value.copy(sun.color).multiplyScalar(sun.intensity)}const e=scene.environmentIntensity??1;u.ciel.value.setRGB(.42,.50,.62).multiplyScalar(e*(D?.nuit.value>.5?.35:1));if(D){u.brume.value=D.brume.value;const t=D.teinte.value;u.ciel.value.r*=t.x;u.ciel.value.g*=t.y;u.ciel.value.b*=t.z}u.dens.value=scene.fog?.density??.001;if(scene.fog)u.f.value=scene.fog.color}
async function load(){const s=light||phone||small<.5?512:1024;[uC.value,uR.value,sheet]=await Promise.all([pile('nat_sol',s,true),pile('nat_rel',Math.min(512,s),false),tex('nat_herbes_feuilles.webp',1,{clamp:1})]);await horizon()}
const reprise=o=>{uC.value=o.uC.value;uR.value=o.uR.value;uMasque.value=o.uMasque.value;home=o.uMasque.value;humide.value=o.humide.value;sheet=o.sheet};
return{load,reprise,get sheet(){return sheet},ile,masque,sol,grass,marche,especes,bois,teinte,arbre,mousse,usure,horizon,suit,group,uC,uR,uMasque,humide}}
