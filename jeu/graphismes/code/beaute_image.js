// The beauty of 2.6, for every place at once: an eye that opens in the shade, edges that are worn and hollows that keep the dirt, shade at two scales. Only pieces of shader and one small pass: no new variant of any program, no object touched.
import * as T from 'three';
/** How much of each. eye: stops given back to the shade; bord: worn edges; rebond: the colour that what is lit gives to what stands beside it; voile: air between the planes. A place may say its own in AIRS (oeil, voile). Everything is 0 on « Rapide ». */
export const BEAU={eye:.54,bord:.6,rebond:1};
/** The mean light of what is around each point, in stops: 96 x 54 points for the whole picture, then made very soft. */
export const VOISINS=`varying vec2 u;uniform sampler2D t;uniform vec2 px;uniform float expo;void main(){float s=0.;for(int i=0;i<16;i++){vec3 c=min(max(textureLod(t,u+px*(vec2(float(i&3),float(i>>2))-1.5)*.25,0.).rgb,vec3(0.)),vec3(8.));float l=dot(c,vec3(.25,.60,.15))*expo;if(!(l>=0.&&l<1e3))l=.18;s+=log2(clamp(l,.004,1.4));}gl_FragColor=vec4(s/16.,0.,0.,1.);}`;
export const FLOU=`varying vec2 u;uniform sampler2D t;uniform vec2 d;void main(){float s=0.,w=0.;for(int i=-4;i<5;i++){float k=exp(-float(i*i)*.11);s+=textureLod(t,u+d*float(i),0.).r*k;w+=k;}gl_FragColor=vec4(s/w,0.,0.,1.);}`;
/** Declarations for the print. */
export const TETE=`uniform sampler2D lo;uniform float kL,kU,kB,kH;uniform vec2 vf;uniform mat4 mC;uniform vec3 oeil;
/* a worn edge, a hollow full of dirt: what the depth does on both sides of the point, two centimetres away. Never across an outline. */
float arete(float z,vec2 u,vec2 px){float g=.020*clamp(z*.5,.22,1.);vec2 o=clamp(floor(vec2(g)/(2.*z*vf*px)+.5),1.,9.)*px;float s=0.;
 for(int i=0;i<2;i++){vec2 e=i==0?vec2(o.x,0.):vec2(0.,o.y);float w=2.*z*dot(e,vf),a=Z(u+e)-z,b=Z(u-e)-z,m=max(abs(a),abs(b));s+=(1.-smoothstep(w*2.2,w*3.4,m))*clamp((a+b)/w,-1.4,1.4);}return s;}`;
/** In the print, before the glow: the edges; k: 1 on the world, less on what one holds. */
export const BORDS=`if(kU>0.){float z=Z(u);if(z<11.){float e=arete(z,u,px);if(abs(e)>.22){vec3 w=oeil+mat3(mC)*vec3((u*2.-1.)*vf*z,-z);float n=.5+.5*sin(w.x*9.+sin(w.y*7.3+w.z*3.1)*2.1+w.z*11.7)*sin(w.y*13.1+sin(w.x*5.9)*1.7),f=kU*(1.-smoothstep(3.,11.,z))*(z<.95?.5:1.),h=smoothstep(.22,1.05,e)*(.25+.75*n),b=smoothstep(.22,1.1,-e);float l=dot(c,vec3(.3,.6,.1));c=mix(c,vec3(l)*vec3(1.42,1.36,1.27),h*f*.46);c*=1.+.30*h*f;c*=mix(vec3(1.),vec3(.52,.48,.42),b*f);}}}`;
/** In the pass of the shade: what is lit beside the point, on the same looks. The colour of the picture itself, held under a limit; red and blue are kept, green is between them. */
export const REND_TETE=`uniform sampler2D im;uniform float gi;vec3 lit(vec2 q){vec3 c=textureLod(im,q,0.).rgb;return c.r+c.g+c.b<1e4?clamp(c,vec3(0.),vec3(3.)):vec3(0.);}`;
export const rend=(h,d,e,m,q)=>`if(gi>0.&&${h}-${d}>.004)B+=lit(u${q})*(${h}-${d})*max(0.,dot(n,${e})/max(${m},1e-4));`;
/** In the print: that light, on the colour the surface seems to have. rb: red and blue of it. */
export const REBOND=`if(kB>0.&&kL>0.){float m=max(c.r,max(c.g,c.b)),y=dot(c,vec3(.25,.60,.15))*expo/exp2(textureLod(lo,u,0.).r);vec3 q=clamp(c/max(m,1e-4),0.,1.)*clamp(.34*y,.03,.6);c+=q*vec3(rb.x,mix(rb.y,rb.x,.52),rb.y)*kB;}`;
/** In the print, with the exposure: the dark parts come up, their own contrast stays. */
/* kH: the same eye closes a little where a whole piece of ground or wall lies in full sun (more than half a stop above grey): its grain comes back instead of a white sheet. 0: as before */
export const OEIL=`if(kL>0.){float e=textureLod(lo,u,0.).r;c*=exp2(clamp((-1.95-e)*kL,-.06,1.5)-kH*max(0.,e+1.15));}`;
/** Gives the pass of the print what it needs. f: mat() of image.js; t: () => a new target. */
export function voisins(mat,cible){const v=()=>({value:null}),a=mat(VOISINS,{t:v(),px:{value:new T.Vector2(1/96,1/54)},expo:{value:1}}),b=mat(FLOU,{t:v(),d:{value:new T.Vector2}}),r=[cible(),cible()];r.forEach(t=>t.setSize(96,54));
 return{a,b,r,/** run: draws a material in a target */fais(run,image,expo){a.uniforms.t.value=image;a.uniforms.expo.value=expo;run(a,r[0]);b.uniforms.t.value=r[0].texture;b.uniforms.d.value.set(1/96,0);run(b,r[1]);b.uniforms.t.value=r[1].texture;b.uniforms.d.value.set(0,1.5/54);run(b,r[0]);return r[0].texture},jette(){a.dispose();b.dispose();r.forEach(t=>t.dispose())}}}
