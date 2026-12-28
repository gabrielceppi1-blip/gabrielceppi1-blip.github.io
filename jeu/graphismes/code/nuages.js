// True clouds: a layer of air one to four kilometres up, crossed step by step by the graphics card, lit by the sun or the moon through its own thickness. Drawn in a picture of the whole sky, a small piece at each image, so that it costs almost nothing; two pictures melt one into the other while the wind and the sun move on. Our own code; the ideas are public (Schneider and Vos 2015, Hillaire 2016).
import * as T from 'three';
import {FullScreenQuad} from 'three/addons/postprocessing/Pass.js';
const V='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
/** A cube of noise that repeats: r billows, g b a cells of three sizes. */
export const CUBE=`varying vec2 u;uniform float z;uvec3 h3(uvec3 v){v=v*1664525u+1013904223u;v.x+=v.y*v.z;v.y+=v.z*v.x;v.z+=v.x*v.y;v^=v>>16u;v.x+=v.y*v.z;v.y+=v.z*v.x;v.z+=v.x*v.y;return v;}
vec3 r3(vec3 p){return vec3(h3(uvec3(p)))/4294967295.;}
float grad(vec3 x,float f){vec3 p=floor(x),w=fract(x),q=w*w*w*(w*(w*6.-15.)+10.);
#define G(a) dot(r3(mod(p+a,f))*2.-1.,w-a)
return mix(mix(mix(G(vec3(0,0,0)),G(vec3(1,0,0)),q.x),mix(G(vec3(0,1,0)),G(vec3(1,1,0)),q.x),q.y),mix(mix(G(vec3(0,0,1)),G(vec3(1,0,1)),q.x),mix(G(vec3(0,1,1)),G(vec3(1,1,1)),q.x),q.y),q.z);}
float cel(vec3 x,float f){x*=f;vec3 i=floor(x),p=fract(x);float m=1e4;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int c=-1;c<2;c++){vec3 o=vec3(a,b,c),d=p-o-(r3(mod(i+o,f))*.94+.03);m=min(m,dot(d,d));}/* the points stand anywhere in their cell: kept near its middle they drew a lattice in the sky */return (1.-m)*.823+.1556;}
float cels(vec3 p,float f){return cel(p,f)*.625+cel(p,f*2.)*.25+cel(p,f*4.)*.125;}
void main(){vec3 p=vec3(u,z);float s=0.,a=1.,w=0.,f=4.;for(int i=0;i<3;i++){s+=grad(p*f,f)*a;w+=a;a*=.56;f*=2.;}s=mix(1.,s/w*1.7*.5+.5,.5);s=abs(s*2.-1.);/* nothing finer than eight points a cell: the cube showed as a lattice in the high clouds; what is finer is read at another scale */vec3 c=vec3(cels(p,4.),cel(p,8.)*.68+cel(p,16.)*.32,cel(p,16.)*.8+cel(p,8.)*.2);s=c.r+s*(1.-c.r);gl_FragColor=clamp(vec4(s,c),0.,1.);}`;
const MARCHE=`varying vec2 u;uniform highp sampler3D N;uniform vec3 cap;uniform vec2 vent;uniform float couv,plein,graine;
const float RT=6.36e6,B0=1350.,B1=3700.;
float re(float x,float a,float b){return clamp((x-a)/(b-a),0.,1.);}
/* p: metres, y above the ground; h: 0 at the foot of the layer, 1 at its top */
float dens(vec3 p,float h,bool fin){vec3 q=vec3(p.x+vent.x,p.y,p.z+vent.y);float g=(textureLod(N,vec3(q.xz/41000.+graine,.31),0.).g*.55+textureLod(N,vec3(q.zx/17000.+.37,.72+graine),0.).b*.45-.74)*6.5;
 float c=clamp(couv+g*mix(.30,.10,plein),0.,1.);if(c<.03)return 0.;float to=mix(.30+.95*c,.85,plein),k=h/to;if(k>1.)return 0.;
 vec4 n=textureLod(N,q/vec3(9400.,8200.,9400.),0.);float s=re(re(n.r,dot(n.gba,vec3(.625,.25,.125))-1.,1.),.815,.965)-mix(.55,.35,plein)*k*k;float d=re(s,1.-c,1.02-.45*c)*smoothstep(0.,mix(.05,.10,plein),h);if(d<=0.)return 0.;
 if(fin){vec3 e=textureLod(N,q/2500.+vec3(0.,vent.x/9200.,0.),0.).gba,e2=textureLod(N,q/760.,0.).gba;float f=clamp((dot(e,vec3(.50,.32,.18))*.56+dot(e2,vec3(.45,.30,.25))*.44-.74)*3.9+.5,0.,1.);f=mix(f,1.-f,clamp(h*6.,0.,1.));d=re(d,f*mix(1.02,.50,plein)*(1.-.35*d),1.);}else d=re(d,.20,1.);
 return d*mix(1.,.45,plein);}
float haut(vec3 p){return length(vec3(p.x,p.y+RT,p.z))-RT;}
float coque(vec3 v,float r){float b=RT*v.y;return sqrt(max(b*b+(RT+r)*(RT+r)-RT*RT,0.))-b;}
void main(){float y=pow(max(u.y,1e-4),1.333333),a=u.x*6.28318531,c=sqrt(max(0.,1.-y*y));vec3 v=vec3(cos(a)*c,y,sin(a)*c);float t0=coque(v,B0),t1=min(coque(v,B1),t0+34000.);
 float g=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715)))),n=float(PAS),ds=(t1-t0)/n,t=t0+ds*g,Tr=1.;vec3 S=vec3(0.);float dist=0.,W=0.;int rien=0;
 /* long steps in the empty air, short ones as soon as something is there */bool vide=true;for(int i=0;i<PAS*2;i++){if(t>=t1)break;vec3 p=v*t;float y_=haut(p),h=(y_-B0)/(B1-B0);float d=vide?dens(vec3(p.x,y_,p.z),h,false):dens(vec3(p.x,y_,p.z),h,true);if(vide){if(d<=0.){t+=ds*2.;continue;}vide=false;t=max(t0,t-ds*1.7);rien=0;continue;}if(d<=.002){if(++rien>4)vide=true;}else rien=0;
  if(d>.002){float to=0.,l=45.;vec3 q=vec3(p.x,y_,p.z);for(int j=0;j<6;j++){q+=cap*l*.5;float k=(q.y-B0)/(B1-B0);if(k>0.&&k<1.)to+=dens(q,k,j<2)*l;q+=cap*l*.5;l*=1.85;}
   float x=min(d*.030*ds,9.),e=exp(-x),al=Tr*(1.-e);to*=.0135;S+=al*vec3(exp(-to)*mix(1.,1.-exp(-d*9.),.35),exp(-to*.17)*.75+exp(-to*.05)*.25,.30+.70*smoothstep(0.,.55,h));Tr*=e;dist+=t*al;W+=al;if(Tr<.012){Tr=0.;break;}}
  t+=ds;}
 /* very high: ice drawn out by the wind */{float tc=coque(v,8200.);vec2 q=(v*tc).xz+vent*.6;q=mat2(.8,.6,-.6,.8)*q;float w1=(textureLod(N,vec3(q/170000.,.13),0.).g-.6)*3.6,w0=(textureLod(N,vec3(q.yx/90000.,.43),0.).b-.6)*3.6;q+=vec2(w0,w1)*4200.;float w2=(textureLod(N,vec3(q.x/160000.,q.y/27000.,.55),0.).r-.8)*7.7,w3=(textureLod(N,vec3(q.x/70000.+w1*.2,q.y/14000.,.81),0.).g-.6)*3.6;float k=smoothstep(.55,1.45,w1*.80+w2*.42+(w3-.5)*.10)*.17*(1.-plein)*smoothstep(.04,.30,y);S+=Tr*k*vec3(.85,.9,.9);Tr*=1.-k;}
 /* far away the air is between them and us */float al=1.-Tr,lo=W>0.?dist/W:0.,loin=exp(-max(0.,lo-6000.)/26000.);vec4 o=vec4(sqrt(clamp(S*loin,0.,1.)),al*loin);gl_FragColor=o+(g-.5)/255.;}`;
/** gl; {w, h}: size of the picture of the sky; pas: steps; cube: points a side of the noise; morceaux: pieces of one picture. */
export function nuages({gl,w=5120,h=896,pas=72,cube=128,morceaux=240}){const q=new FullScreenQuad,faire=(f,U,d={})=>new T.ShaderMaterial({vertexShader:V,fragmentShader:f,uniforms:U,defines:d,depthTest:false,depthWrite:false});
 const N=new T.WebGL3DRenderTarget(cube,cube,cube,{type:T.UnsignedByteType,format:T.RGBAFormat,depthBuffer:false});N.texture.minFilter=N.texture.magFilter=T.LinearFilter;N.texture.wrapS=N.texture.wrapT=N.texture.wrapR=T.RepeatWrapping;const mc=faire(CUBE,{z:{value:0}}),garde=f=>{const o=gl.getRenderTarget(),a=gl.autoClear,t=gl.toneMapping;gl.toneMapping=T.NoToneMapping;gl.autoClear=false;f();gl.autoClear=a;gl.toneMapping=t;gl.setRenderTarget(o)};
 garde(()=>{for(let k=0;k<cube;k++){mc.uniforms.z.value=(k+.5)/cube;gl.setRenderTarget(N,k);q.material=mc;q.render(gl)}});mc.dispose();
 const im=()=>{const t=new T.WebGLRenderTarget(w,h,{type:T.UnsignedByteType,depthBuffer:false});t.texture.wrapS=T.RepeatWrapping;t.texture.generateMipmaps=false;return t},L=[im(),im(),im()],m=faire(MARCHE,{N:{value:N.texture},cap:{value:new T.Vector3(0,1,0)},vent:{value:new T.Vector2},couv:{value:.4},plein:{value:0},graine:{value:0}},{PAS:pas});
 const U={cA:{value:L[0].texture},cB:{value:L[1].texture},cK:{value:0},dA:{value:new T.Vector2},dB:{value:new T.Vector2},N:{value:N.texture},vt:{value:new T.Vector2}},col=Math.ceil(Math.sqrt(morceaux*w/h/4)),li=Math.ceil(morceaux/col);const souffle=t=>[t*11,t*4.2];let i=-1,v=[[0,0],[0,0],[0,0]],E=null,dep=0;
 const regle=(E_,t)=>{const u=m.uniforms;u.cap.value.set(...E_.cap);const n=E_.nuages;u.plein.value=Math.min(1,Math.max(0,(n-.62)/.33));u.couv.value=n<.62?.115+n*.60:.487+(n-.62)*1.1;u.graine.value=(E_.graine??0)%1;v[2]=souffle(t);u.vent.value.set(...v[2])},morceau=k=>{const t=L[2],x=k%col,y=k/col|0,a=Math.floor(w*x/col),b=Math.floor(h*y/li);t.scissorTest=true;t.scissor.set(a,b,Math.floor(w*(x+1)/col)-a,Math.floor(h*(y+1)/li)-b);gl.setRenderTarget(t);q.material=m;q.render(gl);t.scissorTest=false};
 const tourne=()=>{L.push(L.shift());v.push(v.shift());/* now: 0 seen, 1 coming, 2 to be drawn */U.cA.value=L[0].texture;U.cB.value=L[1].texture;U.dA.value.set(...v[0]);U.dB.value.set(...v[1])};
 return{U,N,/** Everything at once (the beginning of a match, a picture to look at). */tout(E_,t=0){regle(E_,t);U.vt.value.set(...v[2]);garde(()=>{for(let k=0;k<col*li;k++)morceau(k)});tourne();tourne();U.cA.value=U.cB.value=L[0].texture;U.dA.value.set(...v[0]);U.dB.value.set(...v[0]);U.cK.value=1;i=-1},
  /** At each image: one piece; t: seconds of the match, the same for all. */avance(E_,t,n=1){U.vt.value.set(...souffle(t));if(i<0){regle(E_,t);i=0;dep=t}garde(()=>{for(let k=0;k<n&&i<col*li;k++)morceau(i++)});if(i>=col*li&&U.cK.value>=1){tourne();U.cK.value=0;i=-1}else U.cK.value=Math.min(1,U.cK.value+1/(col*li)*n)},
  jette(){N.dispose();L.forEach(t=>t.dispose());m.dispose();q.dispose()}}}
