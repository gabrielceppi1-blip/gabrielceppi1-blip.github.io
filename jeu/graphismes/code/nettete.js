// « Netteté et vitesse »: the world is drawn smaller than the screen, and the full picture is built again from it.
// 1. each picture is drawn a hair aside of the one before; what was already seen is found again where it now stands (depth and camera) and kept: edges, wires and leaves hold still and small details come back;
// 2. where nothing can be kept (somebody passes, a corner opens, the weapon in hand) the small picture is enlarged along the edges, never across them;
// 3. the result is sharpened without a halo, then takes its grain.
// Our own code. The ideas are public: enlarging along edges then sharpening (AMD FidelityFX Super Resolution 1, MIT), holding a picture over time (temporal antialiasing).
import * as T from 'three';
import {Pass,FullScreenQuad} from 'three/addons/postprocessing/Pass.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
/** The choices of the player (option « nets »). e: how much of each side is drawn; pts: points per pixel on the edges; piquant: sharpness added; ao: the corners are shaded (Coins). */
export const NETS=[{t:'Sans',e:1,sans:1},{t:'Vitesse',e:.67,pts:2,piquant:.52},{t:'Équilibré',e:.77,pts:2,piquant:.42,ao:1},{t:'Qualité',e:1,pts:2,piquant:.12,ao:1}];
/** How much finer the pictures of the surfaces are read, for a smaller drawing (read by every material: see finesse()). */
export const BIAIS=new Float32Array(1);
/** The surfaces are read as finely as if the picture was whole. Once, before any material is made. */
export function finesse(){const C=T.ShaderChunk;if(C.map_pars_fragment.includes('biais'))return;C.map_pars_fragment=C.map_pars_fragment.replace('#ifdef USE_MAP','uniform float biais[1];\n#ifdef USE_MAP');C.map_fragment=C.map_fragment.replace('texture2D( map, vMapUv )','texture2D( map, vMapUv, biais[0] )');for(const k in T.ShaderLib)if(T.ShaderLib[k].uniforms?.map)T.ShaderLib[k].uniforms.biais={value:BIAIS}}
const suite=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=i/b|0}return r},V='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';
const faire=(fragmentShader,uniforms,defines={})=>new T.ShaderMaterial({vertexShader:V,fragmentShader,uniforms,defines,depthTest:false,depthWrite:false}),v=x=>({value:x??null});
/* Enlarging along the edges. p: where, in points of the small picture. Twelve points around; the slope of the light says how the edge runs; the brush is drawn out along it and made thin across it. */
const BORD=`float lum(vec3 c){return dot(c,vec3(.30,.59,.11));}
vec3 T_(ivec2 q){return texelFetch(im,clamp(q,ivec2(0),ivec2(ti)-1),0).rgb;}
vec3 bord(vec2 p){p-=.5;vec2 f=fract(p);ivec2 b=ivec2(floor(p));
 vec3 b0=T_(b+ivec2(0,-1)),c0=T_(b+ivec2(1,-1)),e0=T_(b+ivec2(-1,0)),f0=T_(b),g0=T_(b+ivec2(1,0)),h0=T_(b+ivec2(2,0)),i0=T_(b+ivec2(-1,1)),j0=T_(b+ivec2(0,1)),k0=T_(b+ivec2(1,1)),l0=T_(b+ivec2(2,1)),n0=T_(b+ivec2(0,2)),o0=T_(b+ivec2(1,2));
 float B=lum(b0),C=lum(c0),E=lum(e0),F=lum(f0),G=lum(g0),H=lum(h0),I=lum(i0),J=lum(j0),K=lum(k0),L=lum(l0),N=lum(n0),O=lum(o0);
 vec2 s00=vec2(G-E,J-B),s10=vec2(H-F,K-C),s01=vec2(K-I,N-F),s11=vec2(L-J,O-G);/* squared before they are added: two slopes that face each other (a wire) do not cancel out */
 vec4 w=vec4((1.-f.x)*(1.-f.y),f.x*(1.-f.y),(1.-f.x)*f.y,f.x*f.y);vec3 q=vec3(0.);
 q+=w.x*vec3(s00.x*s00.x-s00.y*s00.y,2.*s00.x*s00.y,dot(s00,s00));q+=w.y*vec3(s10.x*s10.x-s10.y*s10.y,2.*s10.x*s10.y,dot(s10,s10));q+=w.z*vec3(s01.x*s01.x-s01.y*s01.y,2.*s01.x*s01.y,dot(s01,s01));q+=w.w*vec3(s11.x*s11.x-s11.y*s11.y,2.*s11.x*s11.y,dot(s11,s11));
 float net=length(q.xy)/max(q.z,1e-5),fort=smoothstep(.0008,.02,q.z)*net,a=.5*atan(q.y,q.x+1e-9);vec2 d=vec2(cos(a),sin(a));/* d: across the edge */
 float tr=mix(1.,1.18,fort),lo=mix(1.,.58,fort),W=0.;vec3 S=vec3(0.);
 #define PT(co,ax,ay) {vec2 r=vec2(ax,ay)-f;r=vec2(dot(r,d)*tr,dot(r,vec2(-d.y,d.x))*lo);float x2=min(dot(r,r),4.),z=1.-.25*x2;z*=z;float k=(1.-x2)*z*z;S+=co*k;W+=k;}
 PT(b0,0.,-1.)PT(c0,1.,-1.)PT(e0,-1.,0.)PT(f0,0.,0.)PT(g0,1.,0.)PT(h0,2.,0.)PT(i0,-1.,1.)PT(j0,0.,1.)PT(k0,1.,1.)PT(l0,2.,1.)PT(n0,0.,2.)PT(o0,1.,2.)
 return clamp(S/W,min(min(f0,g0),min(j0,k0)),max(max(f0,g0),max(j0,k0)));}`;
/** The shade of the corners (ambient occlusion): under cars, at the foot of walls, between crates. From the depth alone, at half the size, twelve points on a spiral turned from one point to the next; then smoothed over 4 x 4 without crossing an edge, and multiplied over the picture. Nothing on the weapon, nothing beyond 90 m. (Idea: McGuire, Scalable Ambient Obscurance; our own code.) */
class Coins{constructor(){const Z=`varying vec2 u;uniform sampler2D zz;uniform vec2 nf,vf;float Z(vec2 p){float d=textureLod(zz,p,0.).r;return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}`,c={zz:v(),nf:v(new T.Vector2),vf:v(new T.Vector2)};this.t=new T.WebGLRenderTarget(4,4,{depthBuffer:false,minFilter:T.NearestFilter,magFilter:T.NearestFilter});
 this.voit=faire(Z+`vec3 P(vec2 p){float z=Z(p);return vec3((p*2.-1.)*vf*z,-z);}
void main(){vec3 p=P(u);float z=-p.z;if(z<1.2||z>90.){gl_FragColor=vec4(1.);return;}vec2 px=1./vec2(textureSize(zz,0));
 vec3 a=P(u+vec2(px.x,0.))-p,b=p-P(u-vec2(px.x,0.)),c=P(u+vec2(0.,px.y))-p,d=p-P(u-vec2(0.,px.y)),n=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(d.z)?c:d));
 const float R=1.1;ivec2 q=ivec2(gl_FragCoord.xy)&3;float t=float((q.x*5+q.y*3+(q.x^q.y)*7)&15)*.3927,k=min(R/(z*vf.y)*.5,.22),s=0.;/* k: the reach, in parts of the screen */
 for(int i=0;i<12;i++){float e=(float(i)+.5)/12.,w=t+float(i)*2.3999;vec3 o=P(u+vec2(cos(w)*vf.y/vf.x,sin(w))*k*e)-p;float l=dot(o,o),f=max(R*R-l,0.);s+=f*f*f*max((dot(o,n)-.012-.0016*z)/(l+.01),0.);}
 gl_FragColor=vec4(mix(clamp(1.-s*5.*.62/(pow(R,6.)*12.),0.,1.),1.,smoothstep(45.,90.,z)));}`,{...c});
 this.pose=faire(Z+`uniform sampler2D im;void main(){float z=Z(u),s=0.,w=0.;vec2 px=1./vec2(textureSize(im,0));for(int y=0;y<4;y++)for(int x=0;x<4;x++){vec2 q=u+(vec2(x,y)-1.5)*px;float k=1./(1e-3+abs(Z(q)-z)/z);k=min(k,60.);s+=textureLod(im,q,0.).r*k;w+=k;}gl_FragColor=vec4(vec3(s/w),1.);}`,{...c,im:v(this.t.texture)});this.pose.blending=T.MultiplyBlending;this.pose.premultipliedAlpha=true;this.pose.transparent=true}
 fais(gl,q,vers,z,near,far,vf){for(const m of[this.voit,this.pose]){m.uniforms.zz.value=z;m.uniforms.nf.value.set(near,far);m.uniforms.vf.value.copy(vf)}const w=z.image.width>>1,h=z.image.height>>1;if(this.t.width!==w||this.t.height!==h)this.t.setSize(w,h);q.material=this.voit;gl.setRenderTarget(this.t);q.render(gl);const a=gl.autoClear;gl.autoClear=false;q.material=this.pose;gl.setRenderTarget(vers);q.render(gl);gl.autoClear=a}
 jette(){this.t.dispose();this.voit.dispose();this.pose.dispose()}}
class Tenue extends Pass{
constructor(camera,o,fini){super();this.cam=camera;this.o=o;this.film=fini;this.print=new T.WebGLRenderTarget(4,4,{type:T.HalfFloatType,depthBuffer:false});this.needsSwap=false;const t=f=>new T.WebGLRenderTarget(4,4,{type:f,depthBuffer:false});this.h=[t(T.HalfFloatType),t(T.HalfFloatType)];this.q=new FullScreenQuad;this.n=0;this.neuf=true;this.dec=new T.Vector2;this.av=new T.Matrix4;this.vp=new T.Matrix4;this.pos=new T.Vector3;this.dir=new T.Vector3;
 this.lie=faire(`varying vec2 u;uniform sampler2D im,zz,av;uniform vec2 ti,ts,dec,nf;uniform mat4 pav,rc;uniform vec3 oeil;uniform vec2 vf;uniform float ok,arme;
float Z(ivec2 q){float d=texelFetch(zz,clamp(q,ivec2(0),ivec2(ti)-1),0).r;return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}
vec3 Y(vec3 c){return vec3(dot(c,vec3(.25,.5,.25)),c.r*.5-c.b*.5,-c.r*.25+c.g*.5-c.b*.25);}vec3 iY(vec3 c){float t=c.x-c.z;return vec3(t+c.y,c.x+c.z,t-c.y);}
${BORD}
/* the kept picture, read without wearing it out */
vec4 garde(vec2 p){vec2 s=p*ts,c=floor(s-.5)+.5,f=s-c,w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w12=w1+w2,t0=(c-1.)/ts,t3=(c+2.)/ts,t12=(c+w2/w12)/ts;vec4 r=textureLod(av,vec2(t12.x,t12.y),0.)*(w12.x*w12.y);float w=w12.x*w12.y;
 r+=textureLod(av,vec2(t12.x,t0.y),0.)*(w12.x*w0.y);w+=w12.x*w0.y;r+=textureLod(av,vec2(t0.x,t12.y),0.)*(w0.x*w12.y);w+=w0.x*w12.y;r+=textureLod(av,vec2(t3.x,t12.y),0.)*(w3.x*w12.y);w+=w3.x*w12.y;r+=textureLod(av,vec2(t12.x,t3.y),0.)*(w12.x*w3.y);w+=w12.x*w3.y;return r/w;}
void main(){vec2 p=u*ti+dec;ivec2 c=ivec2(floor(p));
 /* z: the nearest thing here, whose movement is followed; zf: what fills the place, one far point set aside: a wire is not somebody who passes */
 float z=1e9,l1=0.,zf=0.;for(int i=0;i<5;i++){float d=Z(c+ivec2(i==1?1:i==2?-1:0,i==3?1:i==4?-1:0));z=min(z,d);if(d>l1){zf=l1;l1=d;}else zf=max(zf,d);}
 {float d=Z(c);if(d-z<.12*d)z=d;}/* a slanted wall is followed where it is; only something that stands before it takes its neighbours along */
 /* the colours around: how far a kept point may be from them */
 vec3 G=vec3(0.),m1=vec3(0.),m2=vec3(0.),mi=vec3(9.),ma=vec3(-9.);float W=0.,pres=0.,k2=ts.x/ti.x*ts.x/ti.x*1.9;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec3 q=T_(c+ivec2(x,y));vec2 r=vec2(c+ivec2(x,y))+.5-p;float g=exp(-dot(r,r)*k2);G+=q*g;W+=g;pres=max(pres,g);q=Y(q);m1+=q;m2+=q*q;mi=min(mi,q);ma=max(ma,q);}
 m1/=9.;vec3 ec=sqrt(max(m2/9.-m1*m1,vec3(0.)));
 bool main_=zf<arme;vec2 pu=u;float za=z;
 if(!main_){
  vec3 ray=mat3(rc)*vec3((u*2.-1.)*vf,-1.),P=oeil+ray*z;vec4 h=pav*vec4(P,1.);pu=h.xy/h.w*.5+.5;za=h.w;}
 vec2 mv=(pu-u)*ts;float bouge=length(mv);bool bon=ok>.5&&pu.x>0.&&pu.y>0.&&pu.x<1.&&pu.y<1.;vec4 a=vec4(0.);
 if(bon){a=garde(pu);float zh=textureLod(av,pu,0.).a;float zp=zf+za-z;if(!main_&&abs(zh-zp)>.05*zp+.12||main_&&zh>arme*1.4)bon=false;}
 vec3 r;if(bon){/* still: what was seen between the points (a wire, a leaf) is trusted; moving: strict */vec2 e1=.9/ti;vec3 hm=.25*(textureLod(av,pu+e1,0.).rgb+textureLod(av,pu-e1,0.).rgb+textureLod(av,pu+vec2(e1.x,-e1.y),0.).rgb+textureLod(av,pu+vec2(-e1.x,e1.y),0.).rgb);/* the light around has changed: something moves here (an arm, a sheet in the wind) */vec3 dm=abs(Y(hm)-m1);float vit=smoothstep(.032,.085,max(dm.x,max(dm.y,dm.z)*1.5)),calme=main_?0.:(1.-smoothstep(.03,.4,bouge))*(1.-vit),g=main_?.9:mix(1.05,2.6,calme);vec3 lo=mix(max(mi,m1-ec*g),m1-ec*g,calme)-.004,hi=mix(min(ma,m1+ec*g),m1+ec*g,calme)+.004,y=Y(a.rgb),d=y-m1,e=max(hi-m1,m1-lo);/* pulled back towards the colours that are there now */vec3 k=abs(d)/max(e,vec3(1e-4));float kk=max(k.x,max(k.y,k.z));if(kk>1.)y=m1+d/kk;
   /* how much of the new picture: little when still, most of it when moving, where the brush along the edges takes over from the memory */float va=main_?1.:max(smoothstep(.04,1.6,bouge),vit*.85),al=main_?.40:mix(.05*mix(.25,1.,pres),.55,va);vec3 neuf_=G/max(W,1e-4);if(va>.02)neuf_=mix(neuf_,bord(p),va);al=mix(al,.5,smoothstep(1.6,5.,kk)*.6);r=mix(iY(y),neuf_,al);}
 else r=bord(p);
 gl_FragColor=vec4(max(r,vec3(0.)),zf);}`,{im:v(),zz:v(),av:v(),ti:v(new T.Vector2),ts:v(new T.Vector2),dec:v(this.dec),nf:v(new T.Vector2),pav:v(new T.Matrix4),rc:v(new T.Matrix4),oeil:v(new T.Vector3),vf:v(new T.Vector2),ok:v(0),arme:v(1.15)});
 /* the last touch: sharp where there is matter, nothing where there is already an edge at its limits; then the grain of the film */
 this.fini=faire(`varying vec2 u;uniform sampler2D im;uniform vec2 px;uniform float net,gra,tps;void main(){vec3 c=textureLod(im,u,0.).rgb;if(net>.005){vec3 a=textureLod(im,u+vec2(px.x,0.),0.).rgb,b=textureLod(im,u-vec2(px.x,0.),0.).rgb,d=textureLod(im,u+vec2(0.,px.y),0.).rgb,e=textureLod(im,u-vec2(0.,px.y),0.).rgb,lo=min(min(a,b),min(d,e)),hi=max(max(a,b),max(d,e));
 vec3 m=min(lo,c),M=max(hi,c),t=min(m/max(4.*M,vec3(1e-3)),(1.-M)/max(4.*(1.-m),vec3(1e-3)));float w=-min(.19,max(min(t.r,min(t.g,t.b)),0.))*net;vec3 s=(c+(a+b+d+e)*w)/(1.+4.*w);c=clamp(s,m-(M-m)*.06,M+(M-m)*.06);}
 float l=dot(c,vec3(.25,.60,.15)),n=fract(sin(dot(gl_FragCoord.xy+fract(tps)*97.,vec2(12.9898,78.233)))*43758.5453);c+=(n-.5)*(.004+.022*gra)*(1.-.5*l);gl_FragColor=vec4(c,1.);}`,{im:v(),px:v(new T.Vector2),net:v(.4),gra:v(.5),tps:v(0)})}
setSize(w,h){this.film.setSize(w,h);this.print.setSize(w,h)}/* the small one; the size of the screen is told by chaine() */
taille(w,h){this.w=w;this.h_=h;this.h.forEach(t=>t.setSize(w,h));this.neuf=true}
/** Before the drawing: where this picture stands beside the others, in points. */
decale(w,h){const n=Math.max(8,Math.round(8/(this.o.e*this.o.e)));this.n=(this.n+1)%n;this.dec.set(suite(this.n+1,2)-.5,suite(this.n+1,3)-.5);this.wi=w;this.hi=h}
render(gl,ecrit,lu){this.film.renderToScreen=false;this.film.render(gl,this.print,lu);const c=this.cam,U=this.lie.uniforms,z=lu.depthTexture,[a,b]=this.h,q=this.q;c.updateMatrixWorld();const vp=M1.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse),t=Math.tan(c.fov*Math.PI/360);c.getWorldDirection(D1);if(this.pos.distanceToSquared(P1.setFromMatrixPosition(c.matrixWorld))>9||D1.dot(this.dir)<.80||Math.abs((this.fov??c.fov)-c.fov)>18)this.neuf=true;
 U.im.value=this.print.texture;U.zz.value=z;U.av.value=a.texture;U.ti.value.set(this.wi,this.hi);U.ts.value.set(this.w,this.h_);U.nf.value.set(c.near,c.far);U.pav.value.copy(this.av);U.rc.value.copy(c.matrixWorld);U.oeil.value.copy(P1);U.vf.value.set(t*c.aspect,t);U.ok.value=this.neuf?0:1;
 if(this.o.ao&&!window.CZ_TEL&&!window.CZ_SANSAO)(this.coins??=new Coins).fais(gl,q,this.print,z,c.near,c.far,U.vf.value);q.material=this.lie;gl.setRenderTarget(b);q.render(gl);this.h.reverse();this.av.copy(vp);this.pos.copy(P1);this.dir.copy(D1);this.fov=c.fov;this.neuf=false;
 const F=this.fini.uniforms,f=this.o.film;F.im.value=b.texture;F.px.value.set(1/this.w,1/this.h_);F.net.value=Math.min(1,f.net.value+this.o.piquant);F.gra.value=f.gra.value;F.tps.value=(this.tps=(this.tps??0)+.137)%1;q.material=this.fini;gl.setRenderTarget(this.renderToScreen?null:ecrit);q.render(gl)}
dispose(){this.coins?.jette();this.film.dispose();this.print.dispose();this.h.forEach(t=>t.dispose());this.lie.dispose();this.fini.dispose();this.q.dispose()}}
const M1=new T.Matrix4,P1=new T.Vector3,D1=new T.Vector3;
/** The drawing of the world, a hair aside. */
class Dessin extends RenderPass{constructor(s,c,t){super(s,c);this.t=t}render(gl,e,l,...x){const c=this.camera,E=c.projectionMatrix.elements,t=this.t;if(!t)return super.render(gl,e,l,...x);const w=l.width,h=l.height;t.decale(w,h);const x8=E[8],x9=E[9];E[8]-=2*t.dec.x/w;E[9]-=2*t.dec.y/h;c.projectionMatrixInverse.copy(c.projectionMatrix).invert();super.render(gl,e,l,...x);E[8]=x8;E[9]=x9;c.projectionMatrixInverse.copy(c.projectionMatrix).invert()}}
/** The whole chain. w, h: size of the screen in points of the page; p: points of the screen for one of them; m: one of NETS; film: the settings of the player; fini: ({film}) => the pass of image.js; ombre: samples asked in « Sans ». Gives the composer; .petite: what is really drawn. */
export function chaine({gl,scene,camera,w,h,p,m=NETS[0],film,fini,lisse=4,profondeur=true,partage}){const s=m.sans?1:m.e,W=Math.round(w*p),H=Math.round(h*p),wi=Math.round(W*s),hi=Math.round(H*s),pts=m.sans?lisse:Math.min(lisse,m.pts);BIAIS[0]=m.sans?0:Math.log2(s)-.45;
 const t=new T.WebGLRenderTarget(wi,hi,{type:T.HalfFloatType,samples:pts});if(profondeur)t.depthTexture=new T.DepthTexture(wi,hi,T.UnsignedIntType);const c=new EffectComposer(gl,t);c.setPixelRatio(1);c.setSize(wi,hi);if(m.sans)partage?.(gl,c);
 if(m.sans){c.addPass(new Dessin(scene,camera));c.addPass(fini(film))}else{const T_=new Tenue(camera,{...m,film},fini({...film,net:{value:0},gra:{value:0}}));T_.taille(W,H);c.addPass(new Dessin(scene,camera,T_));c.addPass(T_);c.tenue=T_;c.renderTarget1.setSize(1,1)/* the composer draws in its second one, and nothing is swapped */}
 c.petite=[wi,hi];c.jette=()=>{c.passes.forEach(p=>p.dispose?.());c.dispose()};return c}
/** Under this many pictures a second for some seconds, one step down (Qualité → Équilibré → Vitesse); ips: the limit the player set. Gives the new choice, or null. */
export function palier(ips0,seuil=48){let bas=0;return(fps,choix,limite=0)=>{const s=limite>0?Math.min(seuil,limite*.8):seuil;if(choix<2||fps>=s){bas=Math.max(0,bas-2);return null}if(++bas<10)return null;bas=0;return choix-1}}
