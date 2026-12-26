// The skin of all the cars and lorries: one picture for their lamps, dashboards, tyres and undersides, everything else (paint, dust, rust, fire, dents, dirty panes) is made here. Each point carries four bytes: shade, what it is made of, how much it dents, colour of the seats.
// The colour of a vehicle and its state travel together in the colour of its copy: [r, g, b] + 4 x state (0 clean, 1 dusty, 2 wrecked, 3 burnt). A vehicle that is driven has its own numbers (uTeinte, uBosse, uLampes, uCasse).
import * as T from 'three';
export const PROPRE=0,SALE=1,EPAVE=2,BRULE=3;
/** The colours of the valley: worn paints, none black. */
export const PEINTURES={blanc:[.61,.60,.56],creme:[.60,.47,.25],rouge:[.44,.018,.016],bleu:[.020,.095,.34],ciel:[.10,.33,.52],vert:[.030,.130,.052],sauge:[.165,.27,.125],ocre:[.50,.235,.026],gris:[.23,.26,.29],brun:[.165,.062,.030],bordeaux:[.21,.010,.024],orange:[.72,.150,.008],jaune:[.66,.39,.028],armee:[.115,.150,.060]};
export const teinte=(c,etat=0)=>{const q=typeof c==='string'?PEINTURES[c]:c;return[q[0]+4*etat,q[1]+4*etat,q[2]+4*etat]};
let grain=null,rug=null,col=null,pret=null;const uC={value:null},uR={value:null},uG={value:null};
/** The three pictures, once for everybody. tex(name, colour, options) is the one of the world. */
export const imagesAutos=tex=>pret??=Promise.all([tex('autos2_col.webp',true),tex('autos2_rug.webp',0),tex('autos2_grain.webp',0,{full:1,libre:1})]).then(([a,b,c])=>{uC.value=a;uR.value=b;uG.value=c;return[a,b,c]});
const TETE_V=`attribute vec4 color;varying vec4 aC;varying vec3 aP,aT,aN;uniform vec3 uTeinte;uniform float uBosse;varying float aB;
float aCreux(vec3 p){vec3 q=p*vec3(1.55,1.15,1.7);float a=sin(q.x*2.1+1.7*sin(q.y*1.7+.6))*sin(q.y*2.3+q.z*1.9+1.1)*sin(q.z*2.9-q.x*1.3+.4);return smoothstep(.16,.62,abs(a));}`;
const CORPS_V=`{
#ifdef USE_INSTANCING_COLOR
 aT=instanceColor;
#else
 aT=uTeinte;
#endif
 aC=color;aP=transformed;aN=objectNormal;float e=floor(aT.r/4.+.01),f=max(uBosse,e>1.5?(e>2.5?.95:.8):0.)*color.b;aB=0.;if(f>.001){float k=aCreux(transformed+vec3(.7,.2,0.)*e);vec3 c=normalize(vec3(-transformed.x*1.6,-.35,-transformed.z*.35)+1e-4);transformed+=c*k*f*.105;aB=k*f;}}`;
const TETE_F=`varying vec4 aC;varying vec3 aP,aT,aN;varying float aB;float aVe=0.;uniform sampler2D aCol,aRug,aGrain;uniform vec4 uLampes;uniform float uCasse,uSale,uBosse;float aR=.5,aM=0.,aId=0.,aLu=0.;vec3 aEm=vec3(0.);
vec4 aTri(vec3 p,vec3 n,float s){vec3 w=pow(abs(n),vec3(3.));w/=w.x+w.y+w.z;return texture2D(aGrain,p.zy*s)*w.x+texture2D(aGrain,p.xz*s)*w.y+texture2D(aGrain,p.xy*s)*w.z;}`;
const COULEUR=`{
 aId=floor(aC.g*255.+.5);float et=floor(aT.r/4.+.01);vec3 ti=max(aT-4.*et,0.);vec3 n=normalize(aN),up=vec3(0.);
 vec4 g=aTri(aP,n,.62),h=aTri(aP+7.3,n,2.9);vec3 t=texture2D(aCol,vUv0).rgb;float r=texture2D(aRug,vUv0).g,loin_=smoothstep(26.,9.,length(vViewPosition));vec3 c=t;aR=r;aLu=dot(t,vec3(.333));
 bool peint=aId>.5&&aId<2.5||aId>10.5&&aId<11.5;
 if(aId<.5||aId>13.5){if(r<.11){aM=1.;aR=.10;c=max(c,vec3(.55));}}
 else if(aId<1.5){c=ti;aR=.30;aVe=1.;}
 else if(aId<2.5){c=vec3(.60,.585,.53);aR=.32;aVe=1.;}
 else if(aId<3.5){c=vec3(.80,.81,.82);aR=.07;aM=1.;}
 else if(aId<4.5){c=vec3(.050,.051,.049);aR=.60;}
 else if(aId<5.5){float k=floor(aC.a*255.+.5);c*=k<.5?vec3(1.):k<1.5?vec3(1.75,1.45,1.05):k<2.5?vec3(1.55,1.05,.72):k<3.5?vec3(.85,1.05,1.45):vec3(1.7,.72,.60);aR=max(r,.5);}
 else if(aId<10.){if(aId>8.5)c=mix(c*vec3(.25,.5,1.6),vec3(.03,.10,.46),.7);if(aId>7.5&&aId<8.5)c=vec3(1.7,.62,.09)*(t.r*.75+.02);aR=.10;float q=aId<6.5?uLampes.x:aId<7.5?uLampes.y:aId<8.5?uLampes.z:uLampes.w;float b=uCasse>0.?step(aTri(aP,n,1.7).a,.35+.5*step(uCasse,fract(sin(dot(floor(aP.xz*1.6),vec2(12.9,78.2)))*437.5))):1.;aEm=(aId<6.5?vec3(1.,.90,.72)*(.25+t*1.6):aId<8.5?t*t*4.5+t*.7:vec3(.10,.30,1.)*(.4+t))*q*b;c*=mix(.35,1.,b);}
 else if(aId<10.5){c=vec3(.020,.026,.029);aR=.07;}
 else if(aId<11.5){aR=max(r,.28);aVe=1.;}
 else if(aId<12.5){c=mix(vec3(.23,.17,.11),vec3(.34,.27,.18),g.r)*(.75+.5*h.g);aR=.9;}
 else if(aId<13.5){c=vec3(.15,.075,.038)*(.6+.9*h.b);aR=.95;}
 if(aId>16.5){/* an old painted sheet: its picture keeps the chips, the colour is ours */float k=smoothstep(1.25,1.7,t.r/max(t.g,.004));c=mix(t,ti*clamp(aLu*7.,.25,1.6),k);aR=mix(r,.45,k);}
 else if(aId>15.5)aR=.12;
 bool verre=aId>5.5&&aId<10.5||aId>15.5&&aId<16.5;
 if(peint){/* paint: its small grain, scratches near the eye, sun on the roof */c*=.94+.12*g.r;c=mix(c,c*.7+vec3(.05),h.g*.16*loin_);aR+=h.g*.12;aVe*=1.-h.g*.30*loin_;}
 float bas=1.-smoothstep(.10,.78,aP.y+g.r*.26),pl=clamp(n.y,0.,1.);
 float sale=max(uSale,et<.5?.16:et<1.5?.72:et<2.5?.85:.5);
 float po=sale*(pl*(.06+.62*g.b*g.b)+bas*1.15*(1.-pl*.5)+.05+.24*(1.-aC.r)*(1.-aC.r));po*=.62+.72*h.r;if(verre)po*=.8;if(aId>13.5&&aId<14.5)po=max(po*.62,sale*.36);
 if(aId>4.5&&aId<5.5){po*=.55;c=c*1.30+vec3(.034,.031,.028);/* the inside of a car is never black in daylight */}
 if(et>1.5&&et<2.5||uBosse>.05){/* rust: where the paint is hit, at the feet, in the corners */float f=et>1.5?1.:uBosse*.55,q=smoothstep(.50,.72,g.b*.72+h.b*.34+bas*.20+(1.-aC.r)*.16+aB*.16-(1.-f)*.30);if(peint||aId>2.5&&aId<4.5&&aId<3.5||aId>14.5&&aId<15.5||aId<.5||aId>16.5){vec3 u=mix(vec3(.23,.085,.026),vec3(.085,.036,.018),h.b)*(.7+.7*h.r);float b=smoothstep(.0,.35,q)*(1.-smoothstep(.35,.7,q));if(peint)c=mix(c,vec3(.32,.31,.28),b*.5);c=mix(c,u,q);aR=mix(aR,.94,q);aM*=1.-q;aVe*=1.-q;}}
 if(et>2.5){/* burnt: no paint any more, orange rust, blue-grey steel, white ash on top, soot; never black */float m=smoothstep(.36,.62,g.b+h.b*.22-.08),s=smoothstep(.45,.85,h.r*.6+g.r*.5);vec3 u=mix(vec3(.205,.080,.030),vec3(.075,.066,.062),m);u=mix(u,vec3(.225,.205,.185),s*.45+pl*.22*g.b*2.);u*=.40+.92*h.b;if(aId>4.5&&aId<5.5||aId>13.5&&aId<14.5)u=mix(vec3(.058,.052,.047),vec3(.18,.165,.15),pl*.5+s*.35);if(aId>14.5)u*=.8;c=max(u,vec3(.035));aR=.96;aM=0.;aVe=0.;aEm=vec3(0.);po*=.18;}
 vec3 pou=mix(vec3(.30,.245,.175),vec3(.235,.20,.155),g.b);po=clamp(po,0.,.93);c=mix(c,pou*(.8+.35*h.r),po);aR=mix(aR,.95,min(1.,po*1.5));aM*=1.-po;aVe*=clamp(1.-po*1.7,0.,1.)*(1.-min(.6,aB));aEm*=1.-po*.6;
 diffuseColor.rgb=c;aLu+=po*.02;}`;
const BOSSE=`{
#ifndef FLAT_SHADED
 if(aB>.02){vec3 f=normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition)));if(dot(f,normal)<0.)f=-f;normal=normalize(mix(normal,f,min(.85,aB*1.6)));}
#endif
 float d=length(vViewPosition);if(d<14.&&(aId<.5||aId>4.5&&aId<5.5||aId>13.5)){/* the picture gives a little relief close by */vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),R1=cross(Y,normal),R2=cross(normal,X);float D=dot(X,R1);vec2 H=vec2(dFdx(aLu),dFdy(aLu))*.016*smoothstep(14.,3.,d);normal=normalize(abs(D)*normal-sign(D)*(H.x*R1+H.y*R2));}}`;
const LUMIERE=`{float o=aC.r;/* the sky lights from above, the ground sends little back: a horizon in what shines, a dark belly */float up_=inverseTransformDirection(normal,viewMatrix).y,ho=smoothstep(-.16,.10,inverseTransformDirection(reflect(-normalize(vViewPosition),normal),viewMatrix).y);reflectedLight.indirectDiffuse*=mix(.40,.96,smoothstep(-.7,.95,up_))*(.60+.40*smoothstep(.05,.85,aP.y));/* what the ground sends back up */reflectedLight.indirectDiffuse+=diffuseColor.rgb*vec3(.115,.105,.085)*smoothstep(.1,-.8,up_)*smoothstep(.45,1.2,aP.y);reflectedLight.indirectSpecular*=mix(vec3(.34,.30,.25),vec3(1.),ho);
#if defined(USE_ENVMAP)&&NUM_DIR_LIGHTS>0
 if(aVe>.01){/* the clear coat: the sky and the sun, sharp, on top of the paint; the sun only where it reaches */vec3 V_=normalize(vViewPosition);float F_=.045+.955*pow(1.-clamp(dot(normal,V_),0.,1.),5.);vec3 ci=getIBLRadiance(V_,normal,.05)*mix(vec3(.20,.18,.15),vec3(1.),ho);vec3 L_=directionalLights[0].direction,H_=normalize(L_+V_);float nl=max(dot(normal,L_),0.),nh=max(dot(normal,H_),0.),lum=dot(reflectedLight.directDiffuse,vec3(1.)),pl_=dot(directionalLights[0].color*diffuseColor.rgb,vec3(.3183))*nl,om=clamp(lum/max(pl_,1e-4),0.,1.),d_=nh*nh*(.0016-1.)+1.;reflectedLight.directDiffuse*=1.-F_*aVe*.6;reflectedLight.indirectDiffuse*=1.-F_*aVe*.6;reflectedLight.indirectSpecular+=ci*F_*aVe*1.35;reflectedLight.directSpecular+=directionalLights[0].color*min(.0016/(3.1416*d_*d_),40.)*F_*nl*om*aVe*.30;}
#endif
 reflectedLight.indirectDiffuse*=.17+.83*(o*o*.55+o*.45);reflectedLight.directDiffuse*=mix(.45,1.,smoothstep(.05,.6,o));reflectedLight.indirectSpecular*=smoothstep(.12,.85,o);}`;
/** The panes: what they reflect stays bright although they are clear. */
const LUM_V=`if(aC.g*255.>17.5)reflectedLight=ReflectedLight(vec3(0.),vec3(0.),vec3(0.),vec3(0.));else{float q_=dot(reflectedLight.indirectSpecular+reflectedLight.directSpecular,vec3(.3333)),a_=diffuseColor.a;diffuseColor.a=clamp(a_+q_*.55,0.,.97);reflectedLight.directDiffuse*=a_/diffuseColor.a;reflectedLight.indirectDiffuse*=a_/diffuseColor.a;reflectedLight.indirectSpecular/=diffuseColor.a;reflectedLight.directSpecular/=diffuseColor.a;}`;
/** m: the plain material of the game, name « Auto2 … ». own: numbers of one vehicle alone ({uTeinte,uBosse,uLampes,uCasse,uSale} as uniforms). */
export function peauAuto(m,{VW=s=>s,FR=(s,h,a)=>s.replace('#include <aomap_fragment>',a),u=null,extra=null}={}){
 const vitre=/vitre/.test(m.name),U=u??nombres();m.userData.auto=U;m.map=null;
 if(vitre)Object.assign(m,{transparent:true,depthWrite:false,roughness:.05,metalness:0,side:T.DoubleSide,envMapIntensity:1.7});else Object.assign(m,{roughness:.5,metalness:0,envMapIntensity:1});
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,U,{aCol:uC,aRug:uR,aGrain:uG});extra?.(s);
  s.vertexShader=VW(s.vertexShader).replace('#include <common>','#include <common>\nvarying vec2 vUv0;'+TETE_V).replace('#include <begin_vertex>','#include <begin_vertex>\nvUv0=uv;'+CORPS_V).replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>');
  let f=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec2 vUv0;'+TETE_F).replace('#include <map_fragment>',vitre?VERRE:COULEUR).replace('#include <color_fragment>','').replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(aR,.05,1.);').replace('#include <metalnessmap_fragment>','float metalnessFactor=aM;').replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=aEm;');
  if(!vitre)f=f.replace('#include <normal_fragment_maps>',BOSSE);s.fragmentShader=FR(f,'',vitre?LUM_V:LUMIERE)};
 m.customProgramCacheKey=()=>'auto2'+(globalThis.AUTO_CLE??'')+(vitre?'v':'c')+(extra?'x':'');return m}
/** Panes: clear, dusty (the arcs of the wipers stay clean), cracked. */
const VERRE=`if(aC.g*255.>17.5){/* the soft shade on the ground under a car */vec2 q=abs(vUv0-.5)*2.;float e=(1.-smoothstep(.50,1.,q.x))*(1.-smoothstep(.74,1.,q.y));diffuseColor=vec4(0.,0.,0.,e*.74);aR=1.;}else{float et=floor(aT.r/4.+.01);vec3 n=normalize(aN);vec4 g=aTri(aP,n,.8),h=aTri(aP,n,2.6);float sale=max(uSale,et<.5?.10:et<1.5?.62:.80),po=sale*(.30+.55*g.b+.35*h.r*(1.-smoothstep(.3,1.6,fract(aP.y))));if(aC.b>.5){/* the windscreen: two arcs */vec2 q=vec2(abs(aP.x)-.10,aP.y-aC.a*2.55);float a=length(q);po*=1.-.75*smoothstep(.02,.06,a-.10)*smoothstep(.05,.0,a-.52);}
 float cr=max(uCasse,et>1.5&&et<2.5?.8:0.),fe=0.;if(cr>.05){vec3 w=abs(n);vec2 q=w.x>w.y&&w.x>w.z?aP.zy:w.z>w.y?aP.xy:aP.xz;for(int i=0;i<3;i++){if(float(i)*.33>cr)break;vec2 o=floor(q/.62+float(i)*.37),k=(o+.25+.5*fract(sin(vec2(dot(o,vec2(12.9,78.2))+float(i),dot(o,vec2(39.3,11.1))+float(i)*2.))*43758.5)-float(i)*.37)*.62,d=q-k;float r=length(d),a=atan(d.y,d.x),A=a*(7.+3.*float(i))+sin(r*21.+a*3.)*.9,L=abs(sin(A*.5))*r*.32,C=abs(fract(r*9.+.35*sin(a*5.+1.)+.2*sin(a*11.))-.5)*.11;float e=max(fwidth(r)*.9,.0011),R=.42*(.55+.45*cr)*(.7+.3*sin(a*4.+float(i)));fe=max(fe,(1.-smoothstep(e*.6,e*1.7,L)+.75*(1.-smoothstep(e*.6,e*1.6,C))*step(.03,r)*step(r,R*.62)+(1.-smoothstep(.006,.024,r)))*(1.-smoothstep(R*.55,R,r)));}fe=clamp(fe,0.,1.)*.62;}vec3 v=normalize(vViewPosition);float fr=pow(1.-abs(dot(normalize(vNormal),v)),3.);
 diffuseColor=vec4(mix(vec3(.030,.040,.040),vec3(.30,.26,.20),clamp(po,0.,1.)),clamp(.16+.34*fr+po*.72,0.,.94));if(fe>0.){diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.62,.68,.68),fe);diffuseColor.a=max(diffuseColor.a,fe*.85);}aR=mix(.05,.9,clamp(po*1.2,0.,1.));aR=max(aR,fe*.6);}`;
export const nombres=()=>({uTeinte:{value:new T.Vector3(.5,.5,.48)},uBosse:{value:0},uLampes:{value:new T.Vector4(0,0,0,0)},uCasse:{value:0},uSale:{value:0}});
