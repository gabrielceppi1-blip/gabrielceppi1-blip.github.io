// The wear of everything that is built: dirt that climbs, streaks, fallen plaster, rust, moss, dust, soot, small relief. All of it follows the place in the world, so two equal houses never look the same.
import * as T from 'three';
/** Shared by all the materials. fin: 0 quick, 1 normal, 2 fine. */
const none=new T.DataTexture(new Uint8Array([128,40,40,255]),1,1);none.needsUpdate=true;
export const US={eau:{value:.15},age:{value:.75},soir:{value:0},a:{value:none},b:{value:none},c:{value:none},fin:{value:1},/** the light that sunny ground and walls send back into the shade of a street; black everywhere but on the island (rendu.js) */rebond:{value:new T.Vector3},feux:{value:Array.from({length:8},()=>new T.Vector4(0,-99,0,0))}};
let ready=false;
/** Four grey squares of a picture become the four numbers of a texture. */
async function four(im,k,aniso){const n=Math.max(64,im.width/2*k|0),c=document.createElement('canvas');c.width=c.height=2*n;const p=c.getContext('2d',{willReadFrequently:true});p.drawImage(im,0,0,2*n,2*n);const d=p.getImageData(0,0,2*n,2*n).data,o=new Uint8Array(n*n*4);for(let i=0;i<n;i++)for(let j=0;j<n;j++){const q=(i*n+j)*4,a=(i*2*n+j)*4,b=a+n*8*n;o[q]=d[a];o[q+1]=d[a+n*4];o[q+2]=d[b];o[q+3]=d[b+n*4]}
 const t=new T.DataTexture(o,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.anisotropy=aniso;t.needsUpdate=true;return t}
export async function usure({bytes,picture,F,phone,LEGER}){if(!F['usure_a.webp'])return;const k=phone||LEGER?.25:1;US.a.value=await four(await picture(bytes('usure_a.webp')),k,phone?1:4);if(!phone&&!LEGER&&F['usure_b.webp'])US.b.value=await four(await picture(bytes('usure_b.webp')),1,4);ready=true}
// ---------- What wears how: [dirt, streaks, fallen plaster, moss], [rust, dust, relief, cracks] ----------
const SKIP=/^(Arme|LG6|Accessoire|Gants|Feuilles|Loin|Herbe|Lumiere|Neon|Vitrail|Eau|Phare|Lampe|Dore|Velours|Heli|Avion|Produit|Laiton|Cuivre|Orange|Etiquette (?!toile)|Television|Noir du tunnel|Ballast|Traverses|Bois (arbre|sapin))|shrub|searsia|rock|grass|tree|leaves|twigs|wire|drapeau|Lampe tunnel|heros|sign|SWAT/i;
const LIST=[
 [/^Crepi ruine/,[1,.8,.30,.6],[0,.2,1,.8]],[/^(Crepi|Enduit)/,[1,1,.62,.55],[0,.2,1,.9]],[/^Mur /,[.8,.55,.42,.1],[0,.1,.8,1]],
 [/^Beton|barrier|^Dalle|^Pierre de taille|^Pierre eglise/,[1,.95,0,.75],[.0,.3,1,.9]],[/^(Brique|Pierre|Paves)/,[1,.7,0,.85],[0,.2,.7,.25]],
 [/^(Tuiles|Vieilles tuiles|Ardoises|Toit)|roof|Shifer|tuile/i,[1,.5,0,1.15],[0,.45,.6,.0]],
 [/^(Tole|Conteneur|Zinc|Galva|Fer|Acier|Metal|Peinture|Caillebotis|Coffret|Bronze|Alu)|container|metal|Dumpster|barrel|fut|rust/i,[.75,.75,0,.12],[.85,.5,.35,0]],
 [/^(Planche|Bois|Boiserie|Volets|Porte|Plancher|Platelage|Escalier|Ruine (boiserie|volets|poutre|plancher))|wood|plank|crate|board/i,[.8,.55,0,.35],[0,.35,.6,0]],
 [/^(maison|immeuble|mairie|manoir|villa|chalet|isba|longere|ferme|chapelle|eglise|bunker|phare|epicerie|cabanon|grange|bricole|cabane|baraque|halle|minoterie|manufacture|vieille|auvent|kiosque|guet|chateau|antenne|silo|serre)/,[.95,.75,0,.45],[.12,.25,.75,.45]],
 [/^(Ruine|Gabion|terre|Carrelage|Sol|Plafond|Carreaux)/,[.6,.3,0,.3],[0,.3,.6,.3]],
 [/^(auto|break|camion|fourgon|ambulance|tracteur|bulldozer|car_|chariot|betonniere|Bus|bus|Caisse du train|train_|velo|bateau|barque|chalutier)/,[.7,.4,0,.06],[.34,.9,.25,0]]];
const REST=[[.7,.4,0,.2],[.12,.5,.35,.15]];
const kindOf=n=>LIST.find(([r])=>r.test(n))?.slice(1)??REST;
/** Is this material worn by the shader? kind: see material() of monde.js. */
export const worn=(n,kind,glass)=>ready&&!glass&&!SKIP.test(n);
const HEADV='varying vec4 vPk,vBo;varying vec3 vN0;\n#ifdef USE_INSTANCING\nattribute vec3 boxA,boxB;\n#endif\n',HEADF=`varying vec4 vPk,vBo;varying vec3 vN0;uniform sampler2D usA,usB,usC;uniform vec4 uA,uB;uniform vec3 uT;uniform float uF,uR,uL,uAge,uC;uniform vec4 feux[8];uniform mat3 normalMatrix;\n`;
const VERT=`#include <project_vertex>
 #ifdef USE_INSTANCING
 vPk=vec4((instanceMatrix*vec4(transformed,1.)).xyz,boxB.y-transformed.y);vN0=mat3(instanceMatrix)*objectNormal;vBo=vec4(transformed.xz-boxA.xz,boxB.xz-transformed.xz);
 #else
 vPk=vec4(transformed,-1.);vN0=objectNormal;vBo=vec4(0.);
 #endif`;
/** Tells the shader the box of a piece of building, once for all its corners. */
export function boxed(g,p,n){if(/^(maison|etage|residence|immeuble|commerce|garage|mairie|eglise|entrepot|prefa|halle|muret|mur_pierre|pilier|depot|usine|caserne|centre|shop|cabane|conteneur|chapelle|grange|barriere|tombe|monument|kiosque|fontaine|station|baraque|hangar)/.test(n)){const[a,b,c]=p.mn,[u,v,w]=p.sz,q=(k,x)=>g.setAttribute(k,new T.InstancedBufferAttribute(new Float32Array(x),3,false,1e9));q('boxA',[a,c,-b-v]);q('boxB',[a+u,c+w,-b])}return g}
/** Where one is on the surface: w in metres along it, mur 1 on a wall, haut 1 on what looks at the sky. */
export const PLACE=`vec3 vP=vPk.xyz;vec3 n0=normalize(vN0)*faceDirection,a0=abs(n0);vec2 w;vec3 t0,b0;if(a0.y>.62){w=vP.xz;t0=vec3(1.,0.,0.);b0=vec3(0.,0.,1.);}else if(a0.x>a0.z){w=vP.zy;t0=vec3(0.,0.,1.);b0=vec3(0.,1.,0.);}else{w=vP.xy;t0=vec3(1.,0.,0.);b0=vec3(0.,1.,0.);}
 float mur=1.-smoothstep(.35,.75,a0.y),haut=smoothstep(.35,.9,n0.y),h=max(0.,vLoc.y),loin=length(vViewPosition);vec2 wx=dFdx(w),wy=dFdy(w);`;
const WEAR=`#include <normal_fragment_maps>
{${PLACE}
 vec4 qA=uA*uAge,qB=uB*vec4(uAge,1.,1.,uAge);
 vec4 m2=texture2D(usA,w*.041+vec2(.37,.11));vec3 c=diffuseColor.rgb*uT;float r=roughnessFactor,g=m2.r;
 #ifdef LEGERE
 c*=(.80+.36*g)*mix(1.,.55,qA.x*mur*(1.-smoothstep(0.,.3+1.1*g,h)))*mix(1.,.72,qA.y*mur*m2.g);
 #else
 vec4 m1=texture2D(usA,w*.25);
 #ifdef USE_MAP
 if(uR>0.){vec3 o=texture2D(map,vMapUv*.39+.31).rgb*diffuse;c=mix(c,o*c/max(vec3(.02),c)*.98,smoothstep(.40,.62,m2.b*.6+m1.r*.4)*uR);}
 #endif
 #ifdef USE_MAP
 if(uL!=0.){float k=fract(sin(floor((uL>0.?vMapUv.y:vMapUv.x)*abs(uL))*12.9898+floor((uL>0.?vMapUv.x:vMapUv.y)*.9)*78.233)*43758.5);c=mix(vec3(dot(c,vec3(.333))),c,.45+.4*k)*(.66+.62*k);}
 #endif
 float fl=0.;
 #ifdef USE_MAP
 /* a picture stretched over a whole house (few points for each metre) has nothing left to show from close by: its stains get edges, and the plaster its grain and its chips. Measured in points for each metre: a wall that has a fine picture is left alone */
 if(uF>.5){vec2 tm=vec2(textureSize(map,0));fl=max(length(dFdx(vMapUv)*tm),length(dFdy(vMapUv)*tm))/max(max(length(wx),length(wy)),1e-5);fl=1.-smoothstep(110.,300.,fl);if(uC>0.){/* a plain plastered wall loses its plaster by places and cracks; a wall of bricks does not */vec3 lo=textureLod(map,vMapUv,4.5).rgb;float hi=max(lo.r,max(lo.g,lo.b)),pla=fl*(1.-smoothstep(.44,.60,(hi-min(lo.r,min(lo.g,lo.b)))/max(hi,.02)));qA.z=max(qA.z,.58*pla);qB.w=max(qB.w,.80*pla);}fl*=1.-smoothstep(18.,34.,loin);
  if(fl>.02){vec4 d3=textureGrad(usB,w*.47+.13,wx*.47,wy*.47),m4=textureGrad(usA,w*1.05+.6,wx*1.05,wy*1.05);float lc=dot(c,vec3(.333)),lb=dot(textureLod(map,vMapUv,4.5).rgb*diffuse*uT,vec3(.333)),e=clamp((lc-lb)/max(lb,.02),-.6,.6),s=smoothstep(-.11,.11,e*1.5+(m4.r-.5)*.62+(d3.b-.5)*.85)-.5,ec=smoothstep(.60,.66,m4.b*.62+d3.b*.38);
   c*=1.+fl*(s*.30+(m4.r-.5)*.26+(d3.b-.5)*.42);c=mix(c,c*vec3(1.30,1.24,1.14)+.02,fl*ec*.55);c*=1.-fl*.30*smoothstep(.55,.60,m4.b*.62+d3.b*.38)*(1.-ec);/* and never a black wall: plaster shows where the picture is only a dark smear */c=mix(c,max(c,vec3(.285,.245,.200)*(.70+.60*m4.r)*(.82+.36*m2.r)*(1.+.5*(d3.b-.5))),fl*.88*smoothstep(.13,.045,lb));}}
 #endif
 float k=0.,coin=9.,ha=9.;if(vBo.x+vBo.z>.2){vec2 q=min(vBo.xy,vBo.zw);if(min(q.x,q.y)<.05)coin=max(q.x,q.y);ha=max(0.,vPk.w);}
 float ar=exp(-coin/.034)*mur,bas=1.-smoothstep(.02,.55+1.55*g+.9*(m1.r-.5),h);
 if(qA.z>0.&&uF>.5&&mur>0.){float e=m1.b*.60+m2.b*.40,t=1.-qA.z*(.12+.42*g*g+.20*(1.-smoothstep(.1,1.7,h))+.85*exp(-coin/.075)+.30*exp(-ha/.16));k=smoothstep(t-.008,t+.008,e)*mur;
  if(e>t-.10){float e2=textureGrad(usA,w*.25+vec2(-.0025,.0065),wx*.25,wy*.25).b*.60+m2.b*.40;vec3 q=textureGrad(usC,w*.42,wx*.42,wy*.42).rgb;q*=(.50+.55*m1.r)*vec3(.95,.92,.90)*(1.-.62*(1.-smoothstep(t-.012,t+.012,e2)));c=mix(c,c*1.16+.035,smoothstep(t-.07,t-.008,e)*(1.-k)*.75*mur);q=mix(vec3(dot(q,vec3(.33))),q,.62);c=mix(c,q,k);r=mix(r,.96,k);}}
 c*=mix(1.,(.80+.40*m1.r)*(.84+.30*g),qA.x*.9);
 float co=qA.y*mur*clamp(m1.g*(.45+1.25*g)+.75*m2.g*(.35+.65*m1.r)+exp(-ha/.85)*(.18+.75*m1.g),0.,1.);c*=mix(vec3(1.),mix(vec3(.50,.47,.42),vec3(.30,.29,.27),m2.g),co*.92);
 c*=mix(vec3(1.),mix(vec3(.55,.47,.37),vec3(.27,.235,.18),m1.r),clamp(qA.x*mur*bas*(.75+.5*m1.r),0.,.97));
 float fi=(1.-m1.a)*qB.w*step(.5,uF);c*=1.-.62*fi*(1.-k);
 float ru=0.;if(qB.x>0.){{float e=m1.b*.46+m2.b*.30+.20*m1.g+.17*(1.-smoothstep(0.,.45,h));ru=qB.x*smoothstep(.585,.70,e);c*=1.-.35*qB.x*smoothstep(.50,.60,e)*(1.-ru);}vec3 rc=mix(vec3(.085,.032,.016),vec3(.27,.105,.038),m1.r*.75+m1.g*.35);c=mix(c,c*vec3(.74,.50,.34),qB.x*mur*m1.g*(.35+.6*g));c=mix(c,rc,ru);r=mix(r,.93,ru);metalnessFactor*=1.-ru;}
 if(qA.z<=0.){float us=ar*smoothstep(.22,.55,m1.b*.6+m1.r*.4)*(1.-qB.x);c=mix(c,c*1.45+.035,us*.8);if(qB.x>0.)ru=max(ru,qB.x*ar*smoothstep(.35,.6,m1.b));c=mix(c,vec3(.24,.095,.035),qB.x*ar*smoothstep(.35,.6,m1.b)*.8);}
 float du=qB.y*haut*(.35+.65*m1.r);c=mix(c,vec3(.255,.225,.180)*(.75+.5*m1.r),du*.72);c=mix(c,vec3(.165,.140,.105),qB.y*(1.-haut)*(1.-smoothstep(.05,.85,h+.6*(m1.r-.5)))*.50);r=mix(r,.96,du);metalnessFactor*=1.-du;
 float mo=.45*m1.r+.30*m2.b+.34*haut+.28*mur*(1.-smoothstep(0.,.75,h))-.10*n0.z*mur;float gr=0.;vec2 q=vec2(0.);
 if(uF>.5&&loin<36.){vec4 d1=textureGrad(usB,w*.91,wx*.91,wy*.91);float f1=1.-smoothstep(16.,36.,loin);q=(d1.xy*2.-1.)*f1;gr=(d1.b-.5)*f1;mo+=(d1.a-.5)*.55*f1;if(loin<10.){vec4 d2=textureGrad(usB,w*4.3+.21,wx*4.3,wy*4.3);float f2=1.-smoothstep(4.,10.,loin);q+=(d2.xy*2.-1.)*.75*f2;gr+=(d2.b-.5)*.8*f2;}}
 mo=qA.w*smoothstep(.70,.98,mo);c=mix(c,vec3(.070,.088,.030)*(.65+1.1*(gr+.5)),mo*.88);r=mix(r,.97,mo);
 float hum=qA.x*mur*(1.-smoothstep(.02,.10+.30*m2.g+.20*m1.r,h));c*=1.-.42*hum;r=mix(r,.40,hum*.75);
 float su=0.;if(uF>.5&&feux[0].w>0.)for(int i=0;i<8;i++){vec3 d=vW-feux[i].xyz;d.y*=d.y>0.?.42:1.;su+=exp(-dot(d,d)/(feux[i].w*feux[i].w+.001))*step(.01,feux[i].w);}su=clamp(su*(.55+.75*m1.r),0.,.94);c=mix(c,vec3(.018,.016,.015),su);r=mix(r,.98,su);
 c*=1.+gr*(.75*qB.z+.35*ru);r=clamp(r-gr*.22+(m1.r-.5)*.22,.06,1.);
 normal=normalize(normal+normalMatrix*(t0*q.x+b0*q.y)*(qB.z*(.85+.95*fl)+.5*ru+.6*mo));
 #endif
 /* old pictures of walls lean to violet in the shade: plaster never does */if(uC>0.){float vi=max(0.,min(c.r,c.b)-c.g);c.g+=vi*.85;c.b-=vi*.55;c.b=min(c.b,max(c.r,c.g)*1.02+.004);}
 /* never a black house: under a floor of light the stains keep their grain and turn to the brown of old plaster; soot, moss and rust stay what they are */if(uC>0.){float lu=dot(c,vec3(.2126,.7152,.0722)),pl=uC*(1.-su)*(1.-ru)*(1.-.75*mo)*(.70+.62*m1.r)*(.84+.32*m2.r)*(1.+.55*gr)*(1.-.45*fi)*mix(1.,.72,bas*mur),l2=.5*(lu+pl+sqrt((lu-pl)*(lu-pl)+.0016));vec3 q=c*min(2.4,l2/max(lu,.004));c=q+max(0.,l2-dot(q,vec3(.2126,.7152,.0722)))*vec3(1.10,.99,.80);}
 /*SOL*/diffuseColor.rgb=c;roughnessFactor=r;}`;
/** What must never be black, and how light it is at least: the walls of the houses, not their doors nor their iron. */
const CLAIR=n=>/volet|door|porte|window|fenetr|vitr|glass|fer\b|metal|balcon|roof|toit|tuile|ardoise|bois|wood|poutre|planch|gutter|pipe|cable|bache|cheminee/i.test(n)?0:/^Brique brune/.test(n)?.075:/^Brique/.test(n)?.090:/^(Crepi|Enduit|Mur |Pierre|Beton)/.test(n)?.150:/^(maison|immeuble|residence|mairie|manoir|villa|chalet|longere|ferme|chapelle|eglise|bunker|grange|halle|minoterie|manufacture|vieille|usine|depot|commerce|garage|entrepot|caserne|hangar|batiment)/.test(n)?.155:0;
/** Puts the wear in a shader (before the FR of monde.js). */
export function wear(s,n,light){const[A,B]=kindOf(n);Object.assign(s.uniforms,{uC:{value:CLAIR(n)},usA:US.a,usB:US.b,usC:US.c,uF:US.fin,uAge:US.age,feux:US.feux,uL:{value:n==='Planches'?12:/^(Planches grises|Ruine poutre)$/.test(n)?-9:0},uR:{value:/^(Crepi|Beton|Pierre ruine|Brique ruine|Dalle|Enduit)/.test(n)?.9:0},uT:{value:new T.Vector3(...(/^Crepi ruine gris/.test(n)?[1.13,1.0,.86]:/^Crepi ruine rose/.test(n)?[.92,.95,.98]:/^Pierre ruine/.test(n)?[1.08,1.0,.90]:/^Bois peint/.test(n)?[.70,.68,.62]:/^(Tuiles|Vieilles tuiles)$/.test(n)?[.76,.72,.70]:[1,1,1]))},uA:{value:new T.Vector4(...A)},uB:{value:new T.Vector4(...B)}});
 s.vertexShader=HEADV+s.vertexShader.replace('#include <project_vertex>',VERT);s.fragmentShader=(light?'#define LEGERE\n':'')+HEADF+s.fragmentShader.replace('#include <normal_fragment_maps>',WEAR)}
/** Shade at the foot of the walls, in the light of the sky only. */
export const FOOT='{float h=max(0.,vLoc.y);reflectedLight.indirectDiffuse*=mix(.58,1.,smoothstep(0.,.95,h+.15*vLoc.y));}';
/** The fires of a map blacken what is near. L: [[x, y, size…]…] in the axes of the maps. */
export function fires(L,ground){US.feux.value.forEach((v,i)=>{const f=L?.[i];if(f)v.set(f[0],ground(f[0],-f[1])+.6,-f[1],1.6+1.9*f[2]);else v.set(0,-99,0,0)})}

// ---------- Roads and slabs ----------
const GROUND=`varying vec3 vN0;uniform sampler2D usA,usB;uniform float uF,uEau;uniform vec4 uD;\n`;
/** Water in the hollows: a flat dark mirror with a wet edge. e: how high the water stands here. */
const POOL=`{float ea=smoothstep(0.,.035,e),mo=smoothstep(-.16,.0,e);c*=mix(1.,.62,mo);r=mix(r,.42,mo);c*=mix(1.,.45,ea);r=mix(r,.045,ea);normal=normalize(mix(normal,normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),ea*.985));}`;
const GRAIN=`if(uF>.5&&loin<30.){vec4 d=textureGrad(usB,w*1.7,wx*1.7,wy*1.7);float f=1.-smoothstep(12.,30.,loin);vec2 q=(d.xy*2.-1.)*f;float g=(d.b-.5)*f;if(loin<8.){vec4 d2=textureGrad(usB,w*6.3+.4,wx*6.3,wy*6.3);float f2=1.-smoothstep(3.,8.,loin);q+=(d2.xy*2.-1.)*.8*f2;g+=(d2.b-.5)*.9*f2;}c*=1.+g*.85;r-=g*.2;normal=normalize(normal+(viewMatrix*vec4(q.x,0.,q.y,0.)).xyz*.75);}`;
const ROAD=`#include <normal_fragment_maps>
{vec2 w=vW.xz,wx=dFdx(w),wy=dFdy(w);float loin=length(vViewPosition),r=roughnessFactor;vec3 c=diffuseColor.rgb;vec4 m2=texture2D(usA,w*.031+.2),m1=texture2D(usA,w*.19+.4);
 float x=(vMapUv.x-.5)/.48,v=vMapUv.y*13.,tr=exp(-pow((abs(abs(x)-.5)-.23)/.085,2.));c=mix(c,vec3(dot(c,vec3(.333))),.35);
 vec2 id=vec2(step(0.,x),floor(v/5.5));float ra=fract(sin(dot(id,vec2(12.9,78.2))+vW.y*0.+7.)*43758.5),rb=fract(ra*57.3),rc=fract(ra*91.7);vec2 pl=vec2(abs(x)*3.3,fract(v/5.5)*5.5);vec4 bo=vec4(.25+rb*.9,.6+rc*1.4,2.+rc*1.05,2.7+rb*2.2);vec2 dd=min(pl-bo.xy,bo.zw-pl);
 float dp=min(dd.x,dd.y)+(m1.r-.5)*.08,ps=step(.62,ra),pi_=ps*smoothstep(-.012,.012,dp),jo=ps*(1.-smoothstep(.015,.05,abs(dp)));
 c*=(.80+.40*m1.r)*(.82+.36*m2.r);c=mix(c,vec3(.050,.050,.053)*(.75+.6*m1.r),pi_*.85);c*=1.-.6*jo;r=mix(r,.80,pi_);
 c*=1.-.20*tr*(.4+.8*m1.b)*(.4+.6*TROU);r-=.14*tr;c*=1.-.30*exp(-pow((abs(x)-.5)/.10,2.))*smoothstep(.35,.9,m1.r);
 float fi=1.-m1.a;if(uF>.5)fi=max(fi,(1.-textureGrad(usA,w*.47,wx*.47,wy*.47).a)*smoothstep(.35,.7,m2.r+.25*tr));c*=1.-.68*fi*(1.-.7*pi_);
 float ni=smoothstep(.80,.835,m1.b*.55+m2.b*.45+.05*abs(x))*(1.-pi_)*(1.-smoothstep(.93,.99,abs(vB)));vec3 te=texture2D(d1,w*.55).rgb;te=mix(vec3(dot(te,vec3(.36))),te,.30);c=mix(c,te*(.55+.5*m1.r),ni*TROU);r=mix(r,.96,ni*TROU);
 ${GRAIN}
 float e=m2.r*.50+m2.g*.20+m1.b*.14+m1.r*.10+.09*tr+.16*ni-.09*smoothstep(.0,.25,.25-abs(x))-(.995-.40*uEau);if(uEau>.01)${POOL}
 diffuseColor.rgb=c;roughnessFactor=clamp(r,.04,1.);}`;
// uD: 1 asphalt, joints every so many metres, moss in the joints, how cracked
const SLAB=`#include <normal_fragment_maps>
{vec2 w=vW.xz,wx=dFdx(w),wy=dFdy(w);float loin=length(vViewPosition),r=roughnessFactor;vec3 c=diffuseColor.rgb;vec4 m2=texture2D(usA,w*.037+.6),m1=texture2D(usA,w*.21+.15);float jo=0.;
 if(uD.y>0.){vec2 j=abs(fract(vB/uD.y+.5)-.5)*uD.y;jo=1.-smoothstep(.008,.028+.02*m1.r,min(j.x,j.y));vec2 q=floor(vB/uD.y+.5);c*=.86+.26*fract(sin(dot(q,vec2(41.3,289.1)))*4375.5);}
 c*=(.76+.48*m1.r)*(.84+.32*m2.r);float fi=1.-m1.a;c*=1.-.62*fi*uD.w;c*=1.-.62*jo;c=mix(c,vec3(.075,.092,.034)*(.6+.8*m1.r),uD.z*clamp(jo*1.2+fi*.6+smoothstep(.62,.9,m1.b*.5+m2.b*.5)*.8,0.,1.)*smoothstep(.30,.62,m2.r));
 if(uD.x>.5){c=mix(c,vec3(.082,.081,.080)*(.62+.62*m1.r)*(.80+.40*m2.g)*(1.-.55*fi)*(1.-.4*jo),.80);
  {vec2 b=taille.x>taille.y?vB:vB.yx,t=taille.x>taille.y?taille:taille.yx;float l=t.y-abs(b.y),u=abs(fract(b.x/2.7)-.5)*2.7,p=(1.-smoothstep(.045,.06,u))*step(.7,l)*step(l,5.4)*step(abs(b.x),t.x-1.2);c=mix(c,vec3(.42,.41,.38)*(.6+.6*m1.r),p*smoothstep(.66,.38,m1.b*.6+m2.r*.4)*.8);}
  vec2 id=floor(vB/vec2(4.1,6.3));float ra=fract(sin(dot(id,vec2(12.9,78.2))+3.)*43758.5),rb=fract(ra*57.3);vec2 pl=fract(vB/vec2(4.1,6.3))*vec2(4.1,6.3);vec4 bo=vec4(.4+rb,.5+ra*1.5,2.6+rb*1.2,3.+rb*2.8);vec2 dd=min(pl-bo.xy,bo.zw-pl);float dp=min(dd.x,dd.y)+(m1.r-.5)*.1,ps=step(.60,ra),pi_=ps*smoothstep(-.012,.012,dp);c=mix(c,vec3(.047,.047,.050)*(.75+.6*m1.r),pi_*.8);c*=1.-.55*ps*(1.-smoothstep(.015,.05,abs(dp)));c*=1.-.45*smoothstep(.72,.92,m1.r*.6+m2.g*.5);
  float ni=smoothstep(.79,.83,m1.b*.55+m2.b*.45)*(1.-pi_);vec3 te=texture2D(d1,w*.5).rgb;te=mix(vec3(dot(te,vec3(.36))),te,.30);c=mix(c,te*(.5+.5*m1.r),ni*TROU);r=mix(r,.96,ni*TROU);}
 ${GRAIN}
 float e=m2.r*.52+m2.g*.18+m1.b*.16+m1.r*.10+.05*jo-(.965-.40*uEau);if(uEau>.01)${POOL}
 diffuseColor.rgb=c;roughnessFactor=clamp(r,.04,1.);}`;
/** The material of the roads or of a slab gets its cracks, patches, tracks and water. kind: null for a road. */
export function hard(m,kind,light){if(!ready||light)return m;const f=m.onBeforeCompile,D=new T.Vector4(...({bitume:[1,0,.35,1],beton:[0,3,.9,1],trottoir:[0,1.4,.9,1],pave:[0,0,.8,0],carreaux:[0,0,.35,.5],planches:[0,0,.3,0]}[kind]??[0,0,0,1]));m.onBeforeCompile=(s,g)=>{f.call(m,s,g);Object.assign(s.uniforms,{usA:US.a,usB:US.b,uF:US.fin,uEau:US.eau,uD:{value:D}});
  /* The wear of nature.js (it knows humide) keeps its holes and its tracks; the water is ours, and air.js puts its mirror on it. */
  const other=/float humide/.test(s.fragmentShader);if(other)s.uniforms.humide={value:0};s.fragmentShader=(other?'#define TROU 0.\n':'#define TROU 1.\nconst float humide=0.;\n')+GROUND.replace('varying vec3 vN0;','')+s.fragmentShader.replace('#include <normal_fragment_maps>',kind?SLAB:ROAD)};return m}

// ---------- Panes: dust, a few broken ones, the sky in the others ----------
/** One window in fifteen or so is lit when the evening falls. */
const LAMP=`vec2 ce=floor(w/vec2(3.4,2.9));float li=uSoir*step(.935,fract(sin(dot(ce,vec2(269.5,183.3)))*43758.5))*1.5;`;
const PANE=`#include <normal_fragment_maps>
{${PLACE}
 vec4 m1=texture2D(usA,w*.31+.2);float cr=uAge*smoothstep(.38,.92,m1.r*.65+m1.g*.55),r=roughnessFactor;vec2 cel=floor(w/vec2(1.15,1.45)),f=fract(w/vec2(1.15,1.45))-.5;float ha=fract(sin(dot(cel,vec2(127.1,311.7)))*43758.5),hb=fract(ha*61.7);
 vec3 c=mix(diffuseColor.rgb,vec3(.20,.185,.155),cr*.85);float al=mix(diffuseColor.a,.80,cr);r=mix(r,.55,cr);
 if(ha>1.05-.45*uAge&&uF>.5&&mur>.5){vec2 q=(f-(vec2(hb,fract(hb*37.))-.5)*.45)*vec2(1.15,1.45);float an=atan(q.y,q.x)*1.9098593+ha*9.,s=fract(sin(floor(an)*91.7+ha*50.)*4375.5),s2=fract(sin((floor(an)+1.)*91.7+ha*50.)*4375.5),rd=mix(s,s2,fract(an)),ray_=(.16+.42*rd*rd)*(.7+.7*hb),d=length(q);if(d<ray_)discard;
  float bo=1.-smoothstep(0.,.012,d-ray_),fe=(1.-smoothstep(.0,.018/max(.15,d),abs(fract(an+.5)-.5)))*(1.-smoothstep(ray_,ray_*3.2,d));c=mix(c,vec3(.55,.60,.60),max(bo,fe*.6));al=max(al,max(bo*.9,fe*.55));r=mix(r,.35,max(bo,fe));}
 ${LAMP}if(li>0.){al=max(al,.93);totalEmissiveRadiance+=vec3(1.,.50,.17)*li*(.35+.65*m1.r)*(.55+.45*cos(f.y*3.));}
 diffuseColor=vec4(c,al);roughnessFactor=r;}`;
/** The panes one cannot see through (far houses): a room behind the glass, drawn from the way one looks. */
const ROOM=`#include <normal_fragment_maps>
{${PLACE}
 ${LAMP}vec3 V=normalize(inverse(normalMatrix)*-vViewPosition);vec3 d=vec3(dot(V,t0),dot(V,b0),max(.08,-dot(V,n0)));vec2 q=fract(w/vec2(3.4,2.9))*vec2(3.4,2.9);vec3 e=vec3((d.x>0.?3.4-q.x:-q.x)/(abs(d.x)<1e-3?1e-3:d.x),(d.y>0.?2.9-q.y:-q.y)/(abs(d.y)<1e-3?1e-3:d.y),3.6/d.z);float k=min(e.x,min(e.y,e.z)),z=k*d.z/3.6,hx=fract(sin(dot(ce,vec2(12.9,78.2)))*43758.5);
 vec3 c=(k==e.y?(d.y>0.?vec3(.42,.41,.38):vec3(.16,.10,.06)):k==e.z?mix(vec3(.34,.30,.22),vec3(.22,.29,.31),hx):vec3(.30,.27,.22))*(1.-.55*z);vec2 cu=abs(q/vec2(3.4,2.9)-.5);float rid=step(.45,hx)*step(.24+.1*hx,cu.x);c=mix(c,vec3(.36,.33,.28)*(.75+.25*sin(q.x*42.)),rid);vec4 m1=texture2D(usA,w*.31+.2);
 diffuseColor.rgb=mix(c*.16,vec3(.17,.16,.135),uAge*smoothstep(.45,.95,m1.r*.65+m1.g*.55)*.8);roughnessFactor=mix(.07,.5,uAge*smoothstep(.45,.95,m1.r)*.6);totalEmissiveRadiance+=vec3(1.,.50,.17)*li*(.35+.75*c.r*2.);}`;
export const paned=n=>ready&&/^Vit(rage|re) glass/.test(n);
export function pane(s,n){const old=/^Vitrage/.test(n);Object.assign(s.uniforms,{usA:US.a,uF:US.fin,uAge:US.age,uSoir:US.soir});s.vertexShader=HEADV+s.vertexShader.replace('#include <project_vertex>',VERT);s.fragmentShader='varying vec4 vPk,vBo;varying vec3 vN0;uniform sampler2D usA;uniform float uF,uAge,uSoir;uniform mat3 normalMatrix;\n'+s.fragmentShader.replace('#include <normal_fragment_maps>',old?PANE:ROOM)}
