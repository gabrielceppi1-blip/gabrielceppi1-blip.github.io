// Behind the weapon of the ARSENAL: the picture of the poster and its immense word, drawn in the scene itself, so that the true weapon stands in front of the letters. Both come out on the screen in the colours they were painted with: what the last pass of the picture (vitrine.js) does to light is undone here first.
import * as T from 'three';
const VS='uniform vec4 ou;varying vec2 u,s;void main(){u=uv;s=vec2(ou.x+uv.x*ou.z,1.-ou.y-ou.w+uv.y*ou.w);gl_Position=vec4(s*2.-1.,.99,1.);}';
const INV=`uniform float brut,expo;const mat3 AI=inverse(mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)),BI=inverse(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602));
vec3 defait(vec3 c,vec2 s){if(brut>.5)return c;c=mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c));float l=dot(c,vec3(.25,.60,.15));c/=mix(vec3(1.),vec3(1.025,1.,.965),smoothstep(.35,.9,l));vec3 x=c;for(int i=0;i<3;i++)x=clamp(x-(mix(x,x*x*(3.-2.*x),.22)-c)/(.78+1.32*x*(1.-x)),0.,1.);
 x=clamp(BI*x,0.,.955);vec3 a=1.-.983729*x,b=.0245786-.432951*x,d=.000090537+.238081*x;c=max(vec3(0.),AI*((-b+sqrt(b*b+4.*a*d))/(2.*a)));vec2 q=(s-.5)*vec2(1.,.82);return c/(expo*mix(1.,smoothstep(.98,.18,length(q)*1.18),.62));}`;
/** On each page the eye is a little elsewhere in the picture: how near, and where. */
const PLACE={'':[1.02,0,0],arme:[1.07,.012,.004],acc:[1.15,-.010,.012],camo:[1.11,.016,.016],atouts:[1.05,-.016,0],spe:[1.09,-.018,-.004]};
export function decor({booth,table,toile}){const pl=new T.PlaneGeometry(1,1),mat=(fs,x)=>new T.ShaderMaterial({depthTest:false,depthWrite:false,fog:false,toneMapped:false,transparent:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:{ou:{value:new T.Vector4(0,0,1,1)},t:{value:null},k:{value:0},brut:{value:0},expo:{value:1.15},...x},vertexShader:VS,fragmentShader:'varying vec2 u,s;uniform sampler2D t;uniform float k;'+INV+fs});
const F=new T.Mesh(pl,mat('uniform vec4 vue;void main(){vec2 q=(u-.5)*vue.xy+.5+vue.zw;gl_FragColor=vec4(defait(texture2D(t,q).rgb*k,s),1.);}',{vue:{value:new T.Vector4(1,1,0,0)}})),M=new T.Mesh(pl,mat('void main(){vec4 q=texture2D(t,u);if(q.a<.004)discard;float a=q.a*k;gl_FragColor=vec4(defait(q.rgb/q.a,s)*a,a);}'));
F.renderOrder=-9;M.renderOrder=-8;for(const m of[F,M]){m.frustumCulled=false;m.visible=false;booth.add(m)}
let on=null,src='',pret=false,cur=[1.02,0,0],y=0,la=false;
return{get on(){return!!on},
/** null: the page is left. {mot, ou}: the word, and where it is on the screen. */
dit(o){if(!o){on=null;la=false;F.visible=M.visible=false;toile.visible=table.visible=true;return}
 if(o.mot){const m=M.material.uniforms;m.t.value?.dispose();const t=new T.CanvasTexture(o.mot);t.premultiplyAlpha=true;t.colorSpace=T.NoColorSpace;t.generateMipmaps=false;t.minFilter=T.LinearFilter;m.t.value=t;m.ou.value.set(...o.ou);m.k.value=0;return}if(o.garde)return;
 on=o;if(o.fond&&o.fond!==src){src=o.fond;const i=new Image;i.onload=()=>{const t=new T.Texture(i);t.colorSpace=T.NoColorSpace;t.generateMipmaps=false;t.minFilter=T.LinearFilter;t.needsUpdate=true;F.material.uniforms.t.value=t;pret=true};i.src=o.fond}},
/** Each picture; plat: no last pass (phone). Gives how far down the weapon stands, in parts of the screen. */
pas(dt,now,plat){if(!on)return 0;const m=M.material.uniforms,f=F.material.uniforms,e=1-Math.exp(-dt*5),P=PLACE[on.sous]??PLACE[''];if(!la){la=true;cur=[...P];y=on.dy}for(let i=0;i<3;i++)cur[i]+=(P[i]-cur[i])*e;y+=(on.dy-y)*(1-Math.exp(-dt*6));toile.visible=false;table.visible=!on.seul;F.visible=pret;M.visible=!!m.t.value;m.k.value=Math.min(1,m.k.value+dt/.35);f.k.value=1;f.brut.value=m.brut.value=plat?1:0;
 const z=cur[0]+.018*Math.sin(now/9000),a=innerWidth/innerHeight/(16/9),x=a>1?1:a,h=a>1?1/a:1;f.vue.value.set(x/z,h/z,cur[1]+Math.sin(now/7300)*.004,cur[2]+Math.sin(now/5900)*.003);return y}}}
