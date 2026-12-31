// bitume30.js : la matiere des routes (ages du bitume, joints, rustines, tranchees, fissures, traces, caniveau, bords casses, lignes) et celle de ce qui est pose dessus (nids-de-poule en creux, peinture, traces de pneus). Une image de moins lue qu'avec « goudron ».
import * as T from 'three';
import {US} from './murs.js';
const BLOC=`{float ww=abs(wx.x)+abs(wx.y)+abs(wy.x)+abs(wy.y),fz=fwidth(vB.z),va=step(la,9.)*step(fz,2.2*ww),aw=max(.012,fz*va),pr=1.-smoothstep(30.,95.,lP);
 /* the road was laid in pieces of 12 to 36 m, one lane sometimes done again: each piece has its age */
 vec2 P=va>.5?vB.wz:vec2(.921*w.x+.389*w.y,-.389*w.x+.921*w.y)+vec2(700.,300.);float lig=va>.5?0.:floor(P.y/17.),Lg=va>.5?24.:29.,sx=P.x/Lg+lig*.37,ix=floor(sx),jx=.22+.56*fract(sin((ix+lig*5.)*91.7+3.1)*4375.5),px=(sx-ix-jx)*Lg,k0=ix+step(0.,px)+lig*7.;
 vec3 h=fract(sin(vec3(k0*12.99+1.7,k0*78.23+4.1,k0*37.72+9.4))*4375.85);if(h.z>.55)h.xy=fract(h.xy+va*step(0.,vB.z)*vec2(.37,.53));
 float neuf=step(h.y,.20),vieux=smoothstep(.45,.9,h.y),on=(m1.r-.5)*.10;
 c*=mix(.86,1.12,h.x)*(1.-.32*neuf)*mix(vec3(1.),vec3(1.05,1.005,.94),vieux);
 float jo=max(smoothstep(.040,.014,abs(px+on)),va*step(.55,h.z)*smoothstep(.034,.012,abs(vB.z+on*.6)))*pr;c=mix(c,vec3(.040,.039,.037),jo*.70);r=mix(r,.55,jo*.7);
 /* repairs: no two alike, dark or pale, their edge sealed with tar */
 {vec2 ce=floor(P/vec2(8.,6.)),j=fract(sin(vec2(dot(ce,vec2(127.1,311.7)),dot(ce,vec2(269.5,183.3))))*4375.85),l=P-(ce+.5)*vec2(8.,6.)-(j-.5)*vec2(4.6,3.2);float k=fract(j.x*7.3+j.y*3.1);vec2 e=abs(l)-vec2(.35+1.25*j.y,.28+.75*j.x);float b=max(e.x,e.y)+(m1.r-.5)*.05+(H-.5)*.02,o=step(.56,k)*(1.-neuf),te=smoothstep(0.,-.02-ww*.5,b)*o,g2=smoothstep(.05,.02,abs(b))*o*pr;
 c*=mix(1.,k>.86?1.13:.66+.5*(k-.56),te);c=mix(c,vec3(.033),g2*.72);r=mix(r,.46,g2*.7);neuf=max(neuf,te*.8);}
 /* a trench across, closed again */
 {float t=abs(px-4.5-h.x*3.)-.30+(m1.r-.5)*.05,o=step(.62,fract(h.z*5.3)),g2=o*smoothstep(.04,.015,abs(t))*pr;c*=1.-.24*o*smoothstep(.02,-.02,t);c=mix(c,vec3(.035),g2*.6);}
 /* cracks: a net where the road is tired, long ones, some filled with tar. Another part of the picture for each piece of road */
 if(lP<120.){vec4 cr=textureLod(roughnessMap,w/7.7+h.xy*5.,.5*log2(max(dot(wx,wx),1e-9)*max(dot(wy,wy),1e-9))*.5+7.05);float z=smoothstep(.44,.62,m3*.45+m2.r*.30+m1.b*.20+.18*vieux-.30*neuf+.07*roue+.12*smoothstep(1.4,.3,d)),lo=smoothstep(.55,.05,cr.b)*smoothstep(.40,.55,m2.b*.6+m3*.4+.15*vieux)*(1.-neuf),go=step(.58,h.z)*smoothstep(.62,.34,cr.b+(m1.r-.5)*.4)*(1.-neuf)*pr;
 float fs=max((1.-cr.r)*z,lo*.9*(1.-go));c*=1.-.66*fs;H-=.45*fs;r=mix(r,.95,fs*.5);c=mix(c,vec3(.034,.033,.032),go*.8);r=mix(r,.42,go*.8);niveau+=.10*z;}
 c*=1.-.15*va*exp(-(la-1.5)*(la-1.5)*3.)*m2.r;boue*=.55;niveau+=.10*roue;
 #ifdef RUE
 /* along the kerb: a gutter of concrete, its joints, the dirt the rain leaves */
 {float e=vB.y<.5?d:d-1.3,bo=max(step(vB.y,.04),step(.97,vB.y)),ca=bo*smoothstep(.34,.32,e),jt=va*smoothstep(.022,.010,abs(fract(vB.w)-.5))*pr;c=mix(c,vec3(.215,.205,.182)*(.68+.62*m1.r)*(1.+g*.4)*(1.-.55*jt),ca*.88);c*=1.-bo*(.42*smoothstep(.20,.0,e)+.35*smoothstep(.035,.015,abs(e-.335))*pr);r=mix(r,.88,ca);H=mix(H,.45,ca);niveau+=.34*bo*smoothstep(.60,.05,e);}
 #endif
 /* the edge of a country road: broken, eaten by gravel */
 float br=(m1.r-.5)*.80+(dt.a-.5)*.30*f1+(m2.b-.5)*.55,ta=smoothstep(.02,.10,d-.34+br*.70),gv=max(1.-ta,.9*smoothstep(.60,.80,m1.b+(dt.b-.5)*.9*f1)*smoothstep(1.3,.35,d))*smoothstep(.2,.6,vB.y);
 if(gv>.01){vec2 u=w*.5;vec3 o=textureGrad(grC,u,wx*.5,wy*.5).rgb;float l=dot(o,vec3(.33));o=mix(o,vec3(.30,.255,.19)*(.45+l*2.),.38)*(.72+.4*m2.r);float k=smoothstep(.35,.65,gv+(l-.22)*.9*gv*(1.-gv)*4.);c=mix(c,o,k);r=mix(r,.93,k);H=mix(H,clamp(l*2.2-.05,0.,1.),k);N=normalize(mix(N,normalize(vNormal)+mat3(viewMatrix)*vec3(nq.x,0.,nq.y)*1.2,k));q*=1.+1.5*k;}
 c*=1.-.45*smoothstep(.5,.0,abs(ta-.5))*step(.5,vB.y);
 #if defined(RUE)||defined(ROUTE)
 if(va>.5){float us=smoothstep(.50,.72,m1.b*.50+m2.r*.42+(H-.5)*.35+.14*roue+(dt.b-.5)*.25*f1),li=smoothstep(.068+aw*.5,.068-aw*.5,la)*step(fract(vB.w/7.5),.42);
 #ifdef ROUTE
 li=max(li,smoothstep(.058+aw*.5,.058-aw*.5,abs(d-.80))*(1.-gv));
 #endif
 li*=(1.-.88*us)*smoothstep(2.35,2.6,la+d);/* no lines on a way less than 5 m wide (la+d: half its width) */c=mix(c,vec3(.56,.545,.49)*(.82+.25*m1.r),li*.92);r=mix(r,.7,li);H=mix(H,.6,li*.5);}
 #endif
 mousse*=.35;}`;
/** The tar of the roads. m: skin made by sol2 (CHAUSSEE, gravier); nom: 'chaussee rue' | 'chaussee route' | another. */
export function bitume30(m,nom){const G=/rue/.test(nom)?'#define RUE\n':/route/.test(nom)?'#define ROUTE\n':'';m.color.setRGB(1,1,1);m.userData.sol.uS.value.z=1/2.9;const f=m.onBeforeCompile,k=m.customProgramCacheKey;
 m.onBeforeCompile=(s,g)=>{f.call(m,s,g);let F=s.fragmentShader;const un=(a,b)=>{if(F.includes(a))F=F.replace(a,()=>b);else console.warn('bitume30: '+a.slice(0,50))},bloc=(a,b)=>{const i=F.indexOf(a),j=F.indexOf('#endif',i);if(i<0||j<0)console.warn('bitume30: '+a.slice(0,50));else F=F.slice(0,i)+b+F.slice(j+6)};
  bloc('#ifdef CAMPAGNE\n {float br=',BLOC);bloc('#ifdef BITUME\n /* old repairs','');
  un('roue=exp(-(la-.80)*(la-.80)*11.)*step(la,8.)*(.55+.45*m2.r);','roue=(exp(-(la-.78)*(la-.78)*9.)+exp(-(la-2.25)*(la-2.25)*9.))*step(la,8.)*(.45+.55*m2.r);');un('oP=aP.r;','oP=1.;');/* the grain close by, read without the slant: a fast picture */un('dt=textureGrad(usB,w*2.1,wx*2.1,wy*2.1);','dt=textureLod(usB,w*2.1,.5*log2(max(length(wx)*length(wy),1e-9))+log2(2.1*float(textureSize(usB,0).x)));');s.fragmentShader=G+F};
 m.customProgramCacheKey=()=>(k?k.call(m):'')+'bitume30'+G;m.needsUpdate=true}
/** What lies on the tar. colour of a point: r 0 a hole, 1 paint; g wear; b chance; a strength. The holes are seen in depth close by; water in them after the rain (uP: moved by horloge.js with the puddles). */
export async function marques30(tex){const[a,b]=await Promise.all([tex('rt_marques_col.webp',true),tex('rt_marques_nor.webp',0)]),m=new T.MeshStandardMaterial({map:a,normalMap:b,roughness:1,metalness:0,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-6,polygonOffsetUnits:-70});m.name='marquage';m.normalScale.set(1,-1);const uP={value:new T.Vector4(.02,0,0,0)};m.userData.sol={uP};
 m.onBeforeCompile=s=>{s.uniforms.uP=uP;s.uniforms.uMa=US.a;s.vertexShader='attribute vec4 color;varying vec4 vK;varying vec3 vWm;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvK=color;vWm=(modelMatrix*vec4(transformed,1.)).xyz;');
  s.fragmentShader='varying vec4 vK;varying vec3 vWm;uniform vec4 uP;uniform sampler2D uMa;\n'+s.fragmentShader.replace('#include <map_fragment>',`vec2 mU=vMapUv,mX=dFdx(vMapUv),mY=dFdy(vMapUv),mW=vWm.xz;float mT=step(vK.x,.5),mL=length(vViewPosition),mH=1.,mF=0.;
if(mT>.5){if(mL<16.){vec2 a=dFdx(mW),b=dFdy(mW);float e=a.x*b.y-a.y*b.x;vec3 V=normalize(cameraPosition-vWm);if(abs(e)>1e-9){vec2 v=mat2(mX,mY)*mat2(b.y,-a.y,-b.x,a.x)*V.xz/(e*max(V.y,.24))*.08*smoothstep(16.,11.,mL)/9.;float z=1.;for(int i=0;i<9;i++){mH=(textureGrad(normalMap,mU,mX,mY).a-.25)*1.3333;if(mH>=z)break;mU-=v;z-=.1111;}}}
 mH=(textureGrad(normalMap,mU,mX,mY).a-.25)*1.3333;float ea=.52*smoothstep(.05,.34,uP.x);mF=smoothstep(ea,ea-.05,mH)*step(.02,ea);}
vec4 mC=textureGrad(map,mU,mX,mY);mC.a*=vK.w;
if(mT<.5){vec4 n1=texture2D(uMa,mW*.31),n2=texture2D(uMa,mW*1.9);float us=smoothstep(.47,.64,n1.b*.45+n1.r*.25+n2.r*.34);mC.a*=1.-us*(.35+.6*vK.y);mC.rgb*=.80+.30*n2.b;}else mC.rgb*=mix(1.,.42,mF);
diffuseColor*=mC;if(diffuseColor.a<.01)discard;`).replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(mix(.72,.93,mT),.04,mF);').replace('#include <normal_fragment_maps>','{vec3 n_=textureGrad(normalMap,mU,mX,mY).xyz*2.-1.;n_.xy*=normalScale;normal=normalize(mix(normalize(tbn*n_),normalize(vNormal),mF));}')};
 m.customProgramCacheKey=()=>'marques30';return m}
