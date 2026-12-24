// The island: ground, water, plants, objects shown near or far, and what one bumps into.
import * as T from 'three';
import {Solid} from './solide.js';
import {squeezer} from './serre.js';
import {epaves} from './nage.js';
import {ILE,SOL,uMonts} from './iles.js';
import {lointain} from './horizon.js';
import {fusion,carreaux,portee} from './economie.js';
import {villages} from './villages.js';
import {plan} from './cartes.js';
import {nature} from './nature.js';
import {US,usure,worn,wear,fires,hard,boxed,paned,pane,FOOT} from './murs.js';
import {decorate} from './decor.js';
import {Capsule} from 'three/examples/jsm/math/Capsule.js';
import {garnir,soupe} from './dedans.js';
export const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
const F=window.FICHIERS;
/** The light copy (phones, web link): pictures already small, no relief except on the weapons. */
export const LEGER=!!window.CZ_LEGER;
/** Lighter after a crash of the page (see page.html). */
export const PRUDENT=window.CZ_PRUDENT|0;
/** Read for good: the memory goes back. */
const forget=n=>{F[n]?.remove?.();delete F[n]};
export const bytes=n=>{if(!F[n])throw Error('fichier '+n);if(F[n].nodeType){const s=atob(F[n].textContent),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);if(b.length>3e5&&/\.bin$/.test(n)&&!/^(perso|anim)/.test(n))forget(n);return b}if(typeof F[n]!=='string'){const b=F[n];if(b.length>3e5&&/\.bin$/.test(n)&&!/^(perso|anim)/.test(n))delete F[n];return b}const s=atob(F[n]),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);return b};
export const picture=(b,type='image/webp')=>new Promise((ok,no)=>{const i=new Image(),u=URL.createObjectURL(new Blob([b],{type}));i.onload=()=>{URL.revokeObjectURL(u);ok(i)};i.onerror=()=>no(Error('image'));i.src=u});
export const json=n=>JSON.parse(new TextDecoder().decode(bytes(n)));
const BOITES=[[.95,.42,.30],[.36,.52,.72],[1,.98,.94],[.98,.66,.26],[.42,.62,.44],[.62,.30,.24],[.30,.36,.42]];
const TINTS=[[1,1,1],[1,.93,.84],[.88,.95,1],[1,.86,.80],[.90,.97,.86]];
export const SUN=v3(-.696,.616,.37).normalize(),FOG=new T.Color(.50,.565,.64);

export async function world(gl,scene,phone,step,opt={}){
const temps={value:0},sizes=Math.min(LEGER?1:phone?.5:[.3,.55,1][opt.textures??2],LEGER?[1,.6,.4][PRUDENT]:[1,.55,.3][PRUDENT]);
// ---------- Heights ----------
const Hq=new Uint16Array(bytes('hauteur.bin').buffer),N=897;let H=new Float32Array(N*N);for(let i=0;i<H.length;i++)H[i]=Hq[i]/65535*(SOL.haut-SOL.bas)+SOL.bas;
/** Height of the ground at x, z (south is +z). */
const terrain=(x,z)=>{const c=Math.min(Math.max(x+448,0),895.99),r=Math.min(Math.max(z+448,0),895.99),i=r|0,j=c|0,a=r-i,b=c-j,k=i*N+j;return(H[k]*(1-b)+H[k+1]*b)*(1-a)+(H[k+N]*(1-b)+H[k+N+1]*b)*a};
const half=new Uint16Array(N*N);for(let i=0;i<half.length;i++)half[i]=T.DataUtils.toHalfFloat(H[i]);
const hauteur=new T.DataTexture(half,N,N,T.RedFormat,T.HalfFloatType);hauteur.minFilter=hauteur.magFilter=T.LinearFilter;hauteur.needsUpdate=true;
// ---------- Pictures ----------
const cache={},press=squeezer(gl);
// Only a few pictures open at the same time: opened all together they took gigabytes.
let freeHands=press?.hands??3;const waiting=[],myTurn=()=>freeHands>0?(freeHands--,Promise.resolve()):new Promise(r=>waiting.push(r)),yieldTurn=()=>{const r=waiting.shift();if(r)r();else freeHands++};
const tex=(n,color,o={})=>cache[n+(color?1:0)]??=(async()=>{await myTurn();try{const b=bytes(n);if(!/^(carte|menu)/.test(n))forget(n);const wrap=t=>{t.wrapS=t.wrapT=o.clamp?T.ClampToEdgeWrapping:T.RepeatWrapping;t.anisotropy=phone?2:8;if(color)t.colorSpace=T.SRGBColorSpace;gl.initTexture(t);return t};if(press&&(!o.full||press.etc&&color)){const t=await press.make(b,{scale:sizes<1&&b.length>9e3?sizes:1,kind:o.relief?'n':color?'c':'d',cover:/_feuilles/.test(n)?97:/_loin/.test(n)?89:0});if(t)return wrap(t)}
  let im=await picture(b);if(sizes<1&&!o.full&&im.width>512){const c=document.createElement('canvas');c.width=im.width*sizes;c.height=im.height*sizes;c.getContext('2d').drawImage(im,0,0,c.width,c.height);im=c}
  const t=new T.Texture(im);t.flipY=false;t.needsUpdate=true;return wrap(t)}finally{yieldTurn()}})();
const [sol,ombre,terre,roche]=await Promise.all([tex('sol.webp',0,{clamp:1,full:1}),tex('ombre.webp',0,{clamp:1,full:1}),tex('sol_terre.webp',1),tex('sol_roche.webp',1)]);
/** Shared by the grounds: a small map puts its own pictures in place of those of the island. */
const uSol={value:sol},uOmbre={value:ombre},uHaut={value:hauteur};
const NAT=nature({gl,scene,temps,phone,light:LEGER,N,uSol,uOmbre,uHaut,FOG,SUN,bytes,picture,tex,small:sizes});await NAT.load();
const VW=s=>s.replace('#include <common>','#include <common>\nvarying vec3 vW;varying vec3 vLoc;').replace('#include <project_vertex>',`#include <project_vertex>
    {vec4 w=vec4(transformed,1.);vLoc=transformed;
    #ifdef USE_INSTANCING
    w=instanceMatrix*w;
    #endif
    vW=(modelMatrix*w).xyz;}`);
const FR=(s,head,ao)=>s.replace('#include <common>','#include <common>\nvarying vec3 vW;varying vec3 vLoc;'+head).replace('#include <aomap_fragment>',ao);
// ---------- Ground: pieces of 64 m, three levels of detail ----------
await step('Relief de la carte…',10);
const ground=new T.MeshStandardMaterial({roughness:.96,metalness:0});
NAT.sol(ground);
let chunks=[];
function relief(from,to){for(let a=from;a<to;a++)for(let b=from;b<to;b++){let top=-9;for(let i=0;i<=64;i+=2)for(let j=0;j<=64;j+=2)top=Math.max(top,H[(a*64+i)*N+b*64+j]);if(top<-6&&ILE<2)continue;
  const lod=new T.LOD;for(const[st,d]of[[phone?2:1,0],[phone?4:2,phone?50:44],[phone?8:4,phone?110:170]]){const n=64/st,P=[],Q=[],X=[],at=(i,j,drop)=>{const r=a*64+i,c=b*64+j,k=r*N+c,h=H[k],hx=(H[Math.min(k+1,N*N-1)]-H[Math.max(k-1,0)])/2,hz=(H[Math.min(k+N,N*N-1)]-H[Math.max(k-N,0)])/2,l=Math.hypot(hx,1,hz);P.push(c-448,h-drop,r-448);Q.push(-hx/l*127,127/l,-hz/l*127)};
    for(let i=0;i<=n;i++)for(let j=0;j<=n;j++)at(i*st,j*st,0);
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){const k=i*(n+1)+j;X.push(k,k+n+1,k+1,k+1,k+n+1,k+n+2)}
    // Skirt: hides the gaps between levels.
    const ring=[];for(let i=0;i<n;i++)ring.push([0,i]);for(let i=0;i<n;i++)ring.push([i,n]);for(let i=n;i>0;i--)ring.push([n,i]);for(let i=n;i>0;i--)ring.push([i,0]);const base=P.length/3;ring.forEach(([i,j])=>at(i*st,j*st,1.6));ring.forEach(([i,j],q)=>{const p=ring[(q+1)%ring.length],k=i*(n+1)+j,l=p[0]*(n+1)+p[1],m=base+q,o=base+(q+1)%ring.length;X.push(k,l,m,l,o,m)});
    const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(new Int8Array(Q.map(Math.round)),3,true));g.setIndex(X);g.computeBoundingSphere();const o=new T.Mesh(g,ground);o.receiveShadow=true;o.castShadow=st===(phone?4:2);o.userData.lod=st;lod.addLevel(o,d)}
  lod.levels.forEach(l=>{l.object.position.set(0,0,0)});lod.autoUpdate=false;lod.userData.c=v3(b*64-416,0,a*64-416);scene.add(lod);chunks.push(lod)}}
relief(0,14);
// ---------- Sea, river and lake ----------
const waves=(()=>{const S=256,d=new Uint8Array(S*S*4),R=Array.from({length:26},()=>{const a=(Math.random()*9-4.5)|0,b=(Math.random()*9-4.5)|0,l=Math.hypot(a,b)||1;return[a||1,b,Math.random()*6.3,1/(l**.8)]});
  for(let i=0;i<S;i++)for(let j=0;j<S;j++){let x=0,y=0;for(const[a,b,p,w]of R){const c=Math.cos((a*j+b*i)/S*6.28318+p)*w;x+=c*a;y+=c*b}const k=(i*S+j)*4;d[k]=128+x*7;d[k+1]=128+y*7;d[k+2]=255;d[k+3]=255}
  const t=new T.DataTexture(d,S,S);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=phone?1:8;t.needsUpdate=true;return t})();
const water=new T.MeshStandardMaterial({color:0xffffff,roughness:.09,metalness:0,transparent:true,envMapIntensity:1.15});
water.onBeforeCompile=s=>{Object.assign(s.uniforms,{sol:uHaut,on:{value:waves},temps,monts:uMonts});s.vertexShader=VW(s.vertexShader);
  s.fragmentShader=FR(s.fragmentShader,'uniform sampler2D sol,on;uniform float temps,monts;','').replace('#include <map_fragment>',`vec2 w=vW.xz;float fond=max(abs(w.x),abs(w.y))<447.5?-texture2D(sol,(w+448.5)/897.).r:9.,loin=length(vViewPosition);
    vec2 r1=texture2D(on,w*.115+vec2(temps*.030,temps*.018)).xy-.5,r2=texture2D(on,w*.047-vec2(temps*.013,temps*.021)).xy-.5,r3=texture2D(on,w*.011+vec2(temps*.004)).xy-.5,r4=texture2D(on,w*.37-vec2(temps*.047,-temps*.034)).xy-.5,r5=texture2D(on,w.yx*.91+vec2(temps*.071,temps*.052)).xy-.5;
    {float d=max(0.,fond);vec3 c=mix(vec3(.10,.17,.15),vec3(.018,.075,.095),smoothstep(.1,2.4,d));c=mix(c,vec3(.008,.036,.058),smoothstep(2.,8.5,d));if(monts>.5){c=mix(vec3(.105,.235,.190),vec3(.020,.150,.158),smoothstep(.1,2.8,d));c=mix(c,vec3(.007,.058,.082),smoothstep(2.6,10.,d));}float bord=smoothstep(.42,.05,d+r1.x*.5+.10*sin(temps*.9+w.x*.12+w.y*.09));c=mix(c,vec3(.62,.66,.66),bord*.55);diffuseColor=vec4(c,smoothstep(-.05,.22,fond)*mix(.72,.985,smoothstep(.1,2.6,d))+.02*smoothstep(3.,6.,d));}`)
   .replace('#include <normal_fragment_maps>',`{vec2 q=(monts>.5?r1*.20+r2*(.13+.2*smoothstep(40.,200.,loin))+r3*.07+(r4*.55*smoothstep(220.,60.,loin)+r5*.42*smoothstep(80.,22.,loin))*(.65+1.5*clamp(r3.x+r2.y+.3,0.,1.)):r1*.55+r2*.75+r3*.8)*mix(.62,.16,smoothstep(10.,220.,loin));normal=normalize((viewMatrix*vec4(q.x,1.,q.y,0.)).xyz);}`)};
const sea=new T.Mesh(new T.PlaneGeometry(3000,3000).rotateX(-Math.PI/2),water);sea.receiveShadow=!phone;sea.renderOrder=2;scene.add(sea);
// ---------- Materials ----------
await step('Murs et matières…',22);await usure({bytes,picture,F,phone,LEGER});if(F['murs_decals.webp'])tex('murs_decals.webp',true,{clamp:1}).catch(()=>0);
const files=['batiments','objets','lieux','village','rues0','rues1','rues2','rues3','train','armes','armes2','soins','machines',...Object.keys(F).filter(n=>/^plus_\w+\.json$/.test(n)).sort().map(n=>n.slice(0,-5))].map(n=>({D:json(n+'.json'),bin:bytes(n+'.bin').buffer})),PL=json('placements.json');
const base={},M={},HALLS={hall_acier:[[-19.7,-1,-11.7],[19.7,11.1,11.7],.55],poste_radar:[[-5,-.5,-5],[5,3.15,5],.5],hangar:[[-15.7,-1,-17.2],[15.7,8.6,17.2],.42],entrepot:[[-10.4,-1,-7.4],[10.4,5.7,7.4],.34],conteneur_ouvert:[[-3.0,-1,-1.19],[3.0,2.53,1.19],.3],usine:[[-21.8,-1,-12.8],[21.8,8.7,12.8],.40],prefa:[[-2.96,.1,-1.26],[2.96,2.7,1.26],.42],prefa_double:[[-2.96,.1,-2.06],[2.96,5.4,.46],.42],eglise:[[-5.98,.3,-3.95],[5.98,5.3,8.95],.60,[[-3.3,.3,-10],[3.3,11.7,8.6]],[[-9.1,.3,-9.9],[9.1,8.65,-4.1]],[[-3.8,.3,-14.6],[3.8,10.8,-9.9]],[[-2.7,.3,9.1],[2.7,6.8,14.9]]],shop:[[-3,.1,-1.8],[3,3.2,1.9],.9],station:[[-7.8,-1,-8.8],[5.8,3.6,-2.85],.62],centre:[[-19.7,-1,-12.7],[19.7,5.25,12.7],.62],depot:[[-12.85,-1,-8.35],[12.85,7.7,8.35],.46],garage:[[-7.3,-1,-4.8],[7.3,4.45,4.8],.5],commerce:[[-7.8,-1,-4.8],[7.8,3.85,4.8],.58],controle:[[-2.8,-1,-2.8],[2.8,13.2,2.8],.42],vieille_station:[[-3,-9,-3],[-2.9,-8,-2.9],1],tunnel:[[-3.4,-1,-18.4],[3.4,6.4,.2],.10],mirador:[[-1.9,5.4,-1.9],[1.9,8,1.9],.7],bus:[[-1.36,.9,-5.2],[1.36,3.3,5.2],.62],maison_sana:[[-18,0,-6.5],[18,3.4,6.5],.46,[[-18,3.4,-6.5],[8,6.8,6.5]]],maison_motel:[[-16,0,-3.2],[16,2.9,3.2],.5],halle_scierie:[[-13,-1,-6],[13,4.7,6],.62],halle_peage:[[-5,-1,-10],[5,5.85,10],.72]};
const LUM={};for(const n of new Set(['cabane','maison','baraque','etage','caserne','immeuble','residence',...files.flatMap(f=>Object.keys(f.D.assets).filter(k=>f.D.assets[k].parts.in))]))if(F[`lum_${n}.webp`])LUM[n]=tex(`lum_${n}.webp`,0,{clamp:1,full:1}).then(t=>{t.generateMipmaps=false;t.minFilter=T.LinearFilter;return t});
const RUES=new Set(files.slice(4).flatMap(f=>Object.keys(f.D.mats)));
/** Walls, roofs, wood, cardboard, trunks: their picture says « metal » everywhere, but they are not. The second list shines too much as well. */
const PAS_METAL=/^(maison_bois (?!tilesglass)|epicerie |manufacture building$|chateau_eau|auvent |vieille_ferme|pont_pierre|villa |mairie |maison_ruine|bricole |chalet |maison_brulee|bois_arbre|Ajour (bois_arbre|tas_)|Rayonnage Cardboard|cartons|botte|banc_bois Wood|Soin |auto_bleue (chair|panel|interior|steering|handle|wheel_panel|lamp$|Material)|bac_roulant|sacs_noirs|chariot_cafe chair|fourgon_noir|break_bleu Body|bulldozer Flashing|bateau_peche MainColor|chalutier_rouge aerations|Finale 4x4 interieur)/,MAT=/^(epicerie|villa (?!Whitello)|mairie main|bricole|chalet Material_00[13]|maison_brulee Material__51)/;
let done=0;const all=Object.assign({},...files.map(f=>f.D.mats)),names=Object.keys(all).filter(n=>!all['Feuilles n_sapin_n1']||!/^(Bois|Feuilles) (sapin|arbre_[ab])|^Loin arbre/.test(n));
await Promise.all(names.map(async n=>{const d=all[n],m=new T.MeshStandardMaterial({roughness:d.rugosite??.9,metalness:d.metal??0});m.name=n;
  const weapon=/^(Arme|Gants)/.test(n),glass=d.verre&&!/fence|shrub/.test(n);
  if(/^Vitrage/.test(n))Object.assign(m,{color:new T.Color(.10,.14,.15),roughness:.04,transparent:true,opacity:.34,depthWrite:false,envMapIntensity:2.2});else if(glass)Object.assign(m,{color:new T.Color(.016,.02,.023),roughness:.07,envMapIntensity:1.25});else if(/aircon.*02$/.test(n))m.color.setRGB(.03,.03,.03);
  else{if(d.couleur)m.map=await tex(d.couleur,true,{full:weapon});if(d.teinte)m.color.setRGB(...d.teinte)}
  if(d.relief&&!glass&&(!phone&&!LEGER||weapon)){m.normalMap=await tex(d.relief,0,{full:weapon,relief:1});m.normalScale.set(1,-1)}
  if(d.rugosite_metal&&!glass&&(!phone&&!LEGER||weapon)){m.roughnessMap=await tex(d.rugosite_metal);m.roughness=1;if(/_arm_/.test(d.rugosite_metal)){if(PAS_METAL.test(n)){m.metalness=0;if(MAT.test(n)){m.roughnessMap=null;m.roughness=.84}}else{m.metalnessMap=m.roughnessMap;m.metalness=1}}}else if(!d.couleur)m.metalness=d.metal??0;else m.metalness=Math.min(.3,m.metalness);
  if(/^CoffeeTable/.test(n)){m.map=null;m.color.setRGB(.13,.075,.04)}if(/^Conteneur|Tole|barrel/.test(n)&&phone)m.roughness=.7;
  if(/shrub|chainlink/.test(n))m.side=T.DoubleSide;if(/fence_wire/.test(n)){m.transparent=true;m.depthWrite=false;m.alphaTest=.06;m.metalness=.2}
  if(/^Feuilles|^Loin/.test(n)){m.side=T.DoubleSide;m.alphaTest=/^Loin/.test(n)?.35:.38;m.color.setRGB(...(/sapin/.test(n)?[1.45,1.65,1.25]:/arbre_b/.test(n)?[1.15,1.36,.86]:[1.35,1.5,1.0]));if(/^Loin/.test(n))m.color.multiply(new T.Color(.74,.8,.62));m.roughness=.85;m.envMapIntensity=.6}
  if(/shrub/.test(n))m.normalMap=null;const c0={'maison_bourg material_001':[2.1,2,1.88],'immeuble_pierre material_001':[1.45,1.4,1.3],'immeuble_angle material':[1.45,1.4,1.3],'Enduit ocre':[.52,.62,.78],Tuiles:[.62,.56,.54],'Conteneur tole':[.50,.42,.36],'Peinture rouge':[.40,.055,.04],'Peinture jaune':[.85,.45,.035],Dalle:[.62,.62,.60]}[n];if(c0)m.color.setRGB(...c0);if(n==='Arme KSR')m.color.setRGB(.36,.40,.33);if(n==='Peinture blanche'){m.map=null;m.color.setRGB(.60,.60,.57)}if(/shrub/.test(n))m.color.setRGB(1.25,1.25,1.05);if(/^rock/.test(n))m.color.setRGB(.86,.96,1.0);
  if(/^(Platelage|Boulons|Fer du rail)/.test(n))Object.assign(m,{polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});if(/^train_couvert (DESK|KARKAS|krisha)/.test(n))m.color.setRGB(.52,.34,.27);if(RUES.has(n)){m.side=T.DoubleSide;if(/^Ajour/.test(n))m.alphaTest=.4}
  if(/^Lumiere/.test(n)){m.emissive.setRGB(...d.teinte);m.color.setRGB(.02,.02,.02)}base[n]=m;if(++done%10===0)await step('Murs et matières…',22+38*done/names.length)}));
US.c.value=base['Brique rouge']?.map??US.c.value;for(const n of['Brique','Brique brune'])for(const k of['map','normalMap'])base[n]?.[k]?.repeat.set(1.8,1.8);const WORN=(n,k)=>worn(n,k,!!all[n]?.verre);
/** The same house in other clothes: walls, shutters and roof change with the number drawn for each house. */
const SKIN=(w,v,t)=>({'Crepi creme':w,Volets:v,Tuiles:t}),VILLE=[{},SKIN('Pierre de mur','Volets bruns','Ardoises'),SKIN('Brique rouge','Volets blancs','Vieilles tuiles'),SKIN('Crepi ocre','Volets verts','Tuiles'),SKIN('Crepi clair','Volets gris','Ardoises'),SKIN('Crepi rose','Volets bruns','Vieilles tuiles'),SKIN('Crepi bleu','Volets blancs','Ardoises'),SKIN('Brique brune','Volets verts','Ardoises')];
const VARIED={maison:VILLE,etage:[VILLE[2],VILLE[0],VILLE[4],VILLE[5],VILLE[1],VILLE[3],VILLE[7]],residence:[VILLE[4],VILLE[2],VILLE[3],VILLE[1],VILLE[5]],immeuble:[SKIN('Crepi clair','Volets gris','Tuiles'),SKIN('Brique brune','Volets','Tuiles'),SKIN('Crepi ocre','Volets bruns','Tuiles'),SKIN('Crepi gris','Volets rouges','Tuiles')],baraque:[{},{'Tole verte':'Tole grise'}],depot:[{},{'Tole depot':'Tole depot bleue'},{'Tole depot':'Tole depot jaune'}],commerce:VILLE,garage:[{},{'Brique brune':'Crepi clair'},{'Brique brune':'Brique rouge'},{'Brique brune':'Crepi ocre'}],cabane:[{},{'Planches grises':'Tole verte'}]};
/** One kind of material per use: open air, baked rooms, furniture, halls, leaves. */
function material(n,kind,a){const key=n+'|'+kind+(kind==='in'||kind==='hall'?a:'');if(M[key])return M[key];if(/ n_/.test(n))return M[key]=NAT.arbre(base[n],n,key);const m=M[key]=base[n].clone(),leaf=/^Feuilles|^Loin|shrub|searsia/.test(n),hall=HALLS[a];m.name=key;if(leaf)m.normalMap=null;
  m.onBeforeCompile=s=>{s.uniforms.temps=temps;s.vertexShader=VW(s.vertexShader);let head='',ao='';if(WORN(n,kind))wear(s,n,phone||LEGER);else if(paned(n)&&!phone&&!LEGER)pane(s,n);
    if(kind==='in'){s.uniforms.lum={value:lumT[a]};s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec2 lumiere;varying vec2 vL;').replace('#include <project_vertex>','vL=lumiere;\n#include <project_vertex>');head='varying vec2 vL;uniform sampler2D lum;';
      ao='{vec3 l=texture2D(lum,vL).rgb;l=l*l*9.;reflectedLight.directDiffuse=vec3(0.);reflectedLight.indirectDiffuse=diffuseColor.rgb*(l*1.25+.02);reflectedLight.directSpecular=vec3(0.);reflectedLight.indirectSpecular*=.16;}'}
    else if(kind==='eclat'){/* furniture: the light of the room, laid on each of its points */s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 eclat;varying vec3 vE;').replace('#include <project_vertex>','vE=eclat.rgb;\n#include <project_vertex>');head='varying vec3 vE;';ao='{reflectedLight.directDiffuse=vec3(0.);reflectedLight.directSpecular=vec3(0.);reflectedLight.indirectDiffuse=diffuseColor.rgb*(vE*vE*11.25+.02);reflectedLight.indirectSpecular*=.16;}'}
    else if(kind==='meuble')ao='{vec3 up=inverseTransformDirection(normal,viewMatrix);reflectedLight.directDiffuse=vec3(0.);reflectedLight.directSpecular=vec3(0.);reflectedLight.indirectDiffuse=diffuseColor.rgb*vec3(.60,.53,.44)*(.72+.34*up.y);reflectedLight.indirectSpecular*=.2;}';
    else if(kind==='hall'){const f=p=>`vec3(${p.map(c=>c.toFixed(3))})`;const B=[[hall[0],hall[1]],...hall.slice(3)];ao=`{vec3 a;float hin=0.;${B.map(b=>`a=step(${f(b[0])},vLoc)*step(vLoc,${f(b[1])});hin=max(hin,a.x*a.y*a.z);`).join('')}if(hin>.5){float d=min(min(vLoc.x-(${hall[0][0].toFixed(2)}),${hall[1][0].toFixed(2)}-vLoc.x)*.10,1.);reflectedLight.indirectDiffuse*=${hall[2].toFixed(2)}*(1.35-.6*max(d,0.));reflectedLight.indirectSpecular*=.2;}}`}
    else if(leaf){s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float temps;').replace('#include <begin_vertex>',`#include <begin_vertex>
      #ifdef USE_INSTANCING
      {vec3 o=instanceMatrix[3].xyz;float k=smoothstep(1.,6.,position.y)*.10;transformed.x+=k*sin(temps*1.3+o.x+position.y*.7+position.z);transformed.z+=k*.8*cos(temps*1.1+o.z+position.x*.8);}
      #endif`);
      s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;');
      // A picture seen from the side would be a dark stripe: it fades out, the other ones show the tree.
      if(/^Feuilles|^Loin/.test(n))s.fragmentShader=s.fragmentShader.replace('#include <alphatest_fragment>',`{float c=abs(dot(normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition))),normalize(vViewPosition)));diffuseColor.a*=smoothstep(${/^Loin/.test(n)?'.18,.52':'.05,.34'},c);}\n#include <alphatest_fragment>`);
      ao=(/shrub|searsia/.test(n)?'reflectedLight.directSpecular*=.12;reflectedLight.indirectSpecular*=.12;reflectedLight.indirectDiffuse*=vec3(.95,1.05,.80);reflectedLight.directDiffuse*=vec3(.92,1.02,.78);':'reflectedLight.directDiffuse*=vec3(.37,.58,.33);reflectedLight.indirectDiffuse*=vec3(1.34,1.42,1.22);')+'{vec3 L=directionalLights[0].direction;float k=pow(max(0.,dot(-L,normalize(vViewPosition)*-1.)),3.);reflectedLight.indirectDiffuse*=.95;reflectedLight.directDiffuse*=1.05+.6*k;}'+(/^Loin/.test(n)?'reflectedLight.directDiffuse*=.62;':'')}
    if(WORN(n,kind)&&kind!=='in'&&/^(Crepi|Brique|Pierre|Enduit|Beton)|^(maison|immeuble)/.test(n))ao+=FOOT;else if(!WORN(n,kind)&&kind==='air'&&/^(Crepi|Brique|Pierre|Enduit|Beton)/.test(n))ao+=`{float n1=sin(vLoc.x*2.1+vLoc.z*1.7+sin(vW.x*.9)*2.)*.5+.5,n2=sin(vLoc.x*7.3+sin(vLoc.z*5.1+vW.z)*1.6)*.5+.5,h=vLoc.y;float d=mix(.55,1.,smoothstep(-.1,1.0+.5*n1,h+.22*n2));d*=1.-.13*smoothstep(.55,1.,n2)*smoothstep(1.,2.6,h);vec3 g=mix(vec3(.80,.84,.66),vec3(1.),smoothstep(.0,.9,h+.3*n1));reflectedLight.directDiffuse*=d*g;reflectedLight.indirectDiffuse*=d*g;}`;
    // Close to a rock: its grain, laid from three sides.
    if(/^rock/.test(n)){s.uniforms.grain={value:roche};head+='uniform sampler2D grain;';ao+=`{vec3 w=pow(abs(inverseTransformDirection(normal,viewMatrix)),vec3(4.));w/=w.x+w.y+w.z;vec3 q=texture2D(grain,vW.zy*.42).rgb*w.x+texture2D(grain,vW.xz*.42).rgb*w.y+texture2D(grain,vW.xy*.42).rgb*w.z;vec3 q2=texture2D(grain,vW.zy*1.7+.3).rgb*w.x+texture2D(grain,vW.xz*1.7+.3).rgb*w.y+texture2D(grain,vW.xy*1.7+.3).rgb*w.z;float d=clamp(dot(q,vec3(.333))/0.155,.35,1.9)*mix(1.,clamp(dot(q2,vec3(.333))/0.155,.4,1.7),.6);reflectedLight.directDiffuse*=mix(1.,d,.8);reflectedLight.indirectDiffuse*=mix(1.,d,.8);reflectedLight.directSpecular*=.3;reflectedLight.indirectSpecular*=.4;}`}
    if(ILE===2&&kind!=='in'&&kind!=='meuble'&&kind!=='eclat'){s.uniforms.blanc=uOmbre;s.uniforms.monts=uMonts;head+='uniform sampler2D blanc;uniform float monts;';ao+=`{float q=monts*smoothstep(.40,.75,texture2D(blanc,(vW.xz+448.5)/897.).b)*smoothstep(${leaf?'.05,.75':'.42,.72'},inverseTransformDirection(normal,viewMatrix).y)*smoothstep(${kind==='hall'?hall[1][1].toFixed(1)+','+(hall[1][1]+.3).toFixed(1):/^rock/.test(n)?'-9.,-8.':leaf?'.6,2.6':'2.2,2.5'},vLoc.y);vec3 u=vec3(.37,.415,.49)/max(diffuseColor.rgb,vec3(.004));reflectedLight.directDiffuse*=mix(vec3(1.),u,q);reflectedLight.indirectDiffuse*=mix(vec3(1.),u,q);}`+(n==='Beton'?`{float q=smoothstep(-1.,-3.,vLoc.y),x=vLoc.x,y=-vLoc.y,a=sin(x*1.9+sin(x*.61)*2.6+sin(x*.23)*4.1),c=sin(x*.47+1.7+sin(x*.11)*3.),d=smoothstep(.15,1.,a)*(.45+.55*smoothstep(-.4,.8,c))*smoothstep(0.,5.,y)*(.55+.45*sin(y*.17+x*.31)),e=smoothstep(.03,.0,abs(fract(y/2.5)-.5)-.0)+smoothstep(.012,.0,abs(fract(x/7.)-.5)),w=smoothstep(22.,31.,y+1.6*sin(x*.8));vec3 u=mix(vec3(.30,.285,.255)/max(diffuseColor.rgb,vec3(.04)),vec3(1.),.42)*(1.-.46*d)*(1.-.22*min(e,1.))*mix(vec3(1.),vec3(.50,.56,.42),w)*(.90+.14*sin(x*.13)*sin(y*.21));reflectedLight.directDiffuse*=mix(vec3(1.),u,q);reflectedLight.indirectDiffuse*=mix(vec3(1.),u,q);}`:'')}
    if(/chainlink.*wire/.test(n))ao+='reflectedLight.indirectSpecular*=.4;';
    s.fragmentShader=FR(s.fragmentShader,head,ao);if(/^(rock|Mousse)/.test(n))NAT.mousse(s)};m.customProgramCacheKey=()=>(WORN(n,kind)?/^(maison|immeuble)/.test(n)?'U':'u':paned(n)?/^Vitrage/.test(n)?'v':'V':'')+kind+(kind==='hall'?a:'')+(/^rock/.test(n)?'r':/^Mousse/.test(n)?'m':'')+(leaf?/^Loin/.test(n)?'L':/^Feuilles/.test(n)?'F':'l':'')+(/shrub|searsia/.test(n)?'b':'')+(/^(Crepi|Brique|Pierre|Enduit|Beton)/.test(n)?'p':'')+(/chainlink.*wire/.test(n)?'w':'')+(ILE===2&&n==='Beton'?'D':'');return m}
const lumT={};for(const n in LUM)lumT[n]=await LUM[n];
// ---------- Objects ----------
await step('Bâtiments, port et base…',64);
function geometry(p,bin,baked){if(p.geo)return p.geo;const g=new T.BufferGeometry(),q=new Uint16Array(bin,p.p,p.n*4),r=new Int8Array(bin,p.r,p.n*4),a=new Float32Array(p.n*3),b=new Int8Array(p.n*3);
  for(let i=0;i<p.n;i++){const x=q[i*4]/65535*p.sz[0]+p.mn[0],y=q[i*4+1]/65535*p.sz[1]+p.mn[1],z=q[i*4+2]/65535*p.sz[2]+p.mn[2];a[i*3]=x;a[i*3+1]=z;a[i*3+2]=-y;b[i*3]=r[i*4];b[i*3+1]=r[i*4+2];b[i*3+2]=-r[i*4+1]}
  g.setAttribute('position',new T.BufferAttribute(a,3));g.setAttribute('normal',new T.BufferAttribute(b,3,true));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(bin,p.u,p.n*2),2));if(baked)g.setAttribute('lumiere',new T.BufferAttribute(new Float32Array(bin,p.l,p.n*2),2));if(p.k!==undefined)g.setAttribute('eclat',new T.BufferAttribute(new Uint8Array(bin,p.k,p.n*4),4,true));
  if(/ n_/.test(p.m)){const w=new Float32Array(p.n*2);for(let i=0;i<p.n;i++){w[i*2]=Math.max(0,r[i*4+3])/127;w[i*2+1]=q[i*4+3]/65535}g.setAttribute('nat',new T.BufferAttribute(w,2))}
  g.setIndex(new T.BufferAttribute(p.w?new Uint32Array(bin,p.x,p.i):new Uint16Array(bin,p.x,p.i),1));g.computeBoundingSphere();return g}
const A={};for(const f of files)for(const n in f.D.assets)A[n]={...f.D.assets[n],bin:f.bin,name:n};
/** A single object that moves: vehicle, weapon. */
function single(n,layer='near',kind='air'){const o=new T.Group;for(const p of A[n].parts[layer]??A[n].parts.near)o.add(new T.Mesh(geometry(p,A[n].bin),material(p.m,kind,n)));return o}
/** What stops a bullet: exactly what one sees, from both sides. Made the first time a bullet comes near. */
const CLEAR=/^(Vitrage|Feuilles|Loin)|shrub|searsia|wire/;
function skinOf(n,only){const a=A[n];if(!only&&a.vue!==undefined)return a.vue;const L=(only??['near','abri','in','meuble']).flatMap(l=>a.parts[l]??[]).filter(p=>!p.geo&&!CLEAR.test(p.m)),G=only?[]:(a.parts.meuble??[]).filter(p=>p.geo).map(p=>soupe(p.geo));if(!L.length&&!G.length)return only?null:a.vue=null;let N=0;for(const p of L)N+=p.i;for(const g of G)N+=g.length/3;const f=new Float32Array(N*3);let k=0;for(const g of G){f.set(g,k);k+=g.length}
  for(const p of L){const q=new Uint16Array(a.bin,p.p,p.n*4),X=p.w?new Uint32Array(a.bin,p.x,p.i):new Uint16Array(a.bin,p.x,p.i);for(let i=0;i<p.i;i++){const j=X[i]*4;f[k++]=q[j]/65535*p.sz[0]+p.mn[0];f[k++]=q[j+2]/65535*p.sz[2]+p.mn[2];f[k++]=-(q[j+1]/65535*p.sz[1]+p.mn[1])}}
  return only?new Solid(f,true):a.vue=new Solid(f,true)}
const solid={};
/** Things whose rough box did not follow the picture: one bumps into exactly what one sees. */
const EXACT=/^(halle|minoterie|manufacture|antenne|eolienne|chateau_eau|car_brule|bulldozer|camion|camion_armee|chariot|chariot_cafe|tente|tracteur|tracteur_rouge|rayonnage|benne|benne_usee|benne_noire|benne_verte|benne_pleine|barrage|feu_passage|barriere_ville|betonniere|voiture|auto_\w+|break_\w+|fourgon|fourgon_noir|camionnette|ambulance|bateau_peche|tonneaux|fontaine|monument|barriere|barriere_\w+|bac_\w+|machine_cafe|cartons|telephone|cabine_tel|distributeur|vieille_station|tuyaux)$/;
const both=(f,i,out)=>{for(const o of[0,3,6,0,6,3])out.push(f[i+o],f[i+o+1],f[i+o+2])};
/** The triangles of an object: those made to bump into, and those one sees but that nobody had thought of (beds, desks, rails). */
function octree(a){const c=a.col;if(!c.n)return null;if(solid[a.name])return solid[a.name];const v=a.plein===1?null:skinOf(a.name,a.plein?['near','abri']:undefined),exact=v&&EXACT.test(a.name),f=new Float32Array(a.bin,c.p,c.n*9),g=new Float32Array(c.n*9);let n=0;const t=new T.Triangle;if(!exact)for(let i=0;i<c.n*9;i+=9){[t.a,t.b,t.c].forEach((q,k)=>{q.set(f[i+k*3],f[i+k*3+2],-f[i+k*3+1]);q.toArray(g,n+k*3)});if(t.getArea()>1e-6)n+=9}
  let o=exact?null:new Solid(g.slice(0,n));if(v){const more=[];if(exact)for(let i=0;i<v.f.length;i+=9)both(v.f,i,more);else if(!/^(guet|souche_|arbre_|sapin_)/.test(a.name))missing(o,v.f,more,a);if(more.length){const old=o?.f??[],m=new Float32Array(old.length+more.length);m.set(old);m.set(more,old.length);o=new Solid(m)}}
  let r=0;const lo=v3(1e9,1e9,1e9),hi=v3(-1e9,-1e9,-1e9),q=v3();for(let i=0;i<o.f.length;i+=3){q.fromArray(o.f,i);r=Math.max(r,Math.hypot(q.x,q.z));lo.min(q);hi.max(q)}return solid[a.name]={o,r,lo:lo.y,hi:hi.y,box:new T.Box3(lo,hi)}}
/** What is seen more than a hand away from all that stops. */
/** In front of a door and through it: the steps one sees there are climbed on gentle slopes, their upright faces stop nobody. */
function devant(a,...P){const D={s:[0,1],n:[0,-1],e:[1,0],w:[-1,0]};return a.battants.some(q=>{const[u,v]=D[q.v],w=(a.battants.some(o=>o!==q&&o.s!==q.s&&o.v===q.v&&o.z===q.z&&o.d[0]===q.d[0]&&o.d[1]===q.d[1])?q.w:Math.max(q.w,.9)/2)+.16,t=P.map(p=>(p.x-q.d[0])*u+(p.z+q.d[1])*v),s=P.map(p=>(p.z+q.d[1])*u-(p.x-q.d[0])*v),y=P.map(p=>p.y-q.z);return Math.max(...t)>.04&&Math.min(...t)<(q.av??0)+.8&&Math.max(...s)>-w&&Math.min(...s)<w&&Math.max(...y)>-1.1&&Math.min(...y)<2})}
function missing(o,f,out,a){const A=v3(),B=v3(),C=v3(),P=v3(),N=v3(),ab=v3(),ac=v3();
  for(let i=0;i<f.length;i+=9){A.fromArray(f,i);B.fromArray(f,i+3);C.fromArray(f,i+6);N.crossVectors(ab.subVectors(B,A),ac.subVectors(C,A));if(N.length()<8e-4||a.battants&&Math.abs(N.y)<.6*N.length()&&devant(a,A,B,C))continue;
    let k=0;for(const[x,y]of SPOTS){P.copy(A).addScaledVector(ab,x).addScaledVector(ac,y);if(!o.near(P,.13)&&++k>2)break}if(k>2)both(f,i,out)}}
const SPOTS=[[1/3,1/3],[.1,.1],[.8,.1],[.1,.8]];
const HOUSE=/^(digue|viaduc|hall_acier|poste_radar|citerne|gare_[hb]|pylone|pont_rail|tunnel|chalet|isba|manoir|villa|ferme_|longere|mairie|grange|auvent|bricole|chapelle|phare|eolienne|serre|bunker|kiosque|navire|place|fontaine|kiosque_musique|shop|centre|depot|garage|commerce|controle|cabanon|epicerie|guet|chateau|antenne|manufacture|halle|minoterie|vieille|immeuble|residence|prefa|chantier|station|eglise|usine|cheminee|silo|chalutier|cabane|maison|etage|baraque|caserne|entrepot|hangar|cargo|grue|mirador|quai|heliport)/,TREE=/^(sapin|arbre)/,CELL=16;let grid=new Map,solids=[],kinds=[];const m4=new T.Matrix4,q4=new T.Quaternion,UP=v3(0,1,0);
const shapes={},shape=(p,a,b)=>p.geo??(shapes[a.name+p.p]??=boxed(geometry(p,a.bin,b),p,a.name)),cols={};
/** How much the deck of a bridge climbs along a parapet: it leans with the road, no steps. */
const leans=(x,y,a)=>{let b=0,D=36;(PL.routes??[]).forEach((r,i)=>{const f=PL.ponts?.[i]??[];for(let j=0;j<r.length-1;j++){if(!f[j]&&!f[j+1])continue;const p=r[j],q=r[j+1],u=q[0]-p[0],v=q[1]-p[1],l=Math.hypot(u,v)||1,d=(x-(p[0]+q[0])/2)**2+(y-(p[1]+q[1])/2)**2;if(d<D){D=d;b=(q[2]-p[2])/l*(u*Math.cos(a)+v*Math.sin(a))/l}}});return b};
/** The leaf of a door: its hinge in the world, and the plank that stops people, bullets and eyes while it is shut. */
let doors=[],petite=false;const leaves=[],plank={};
function leaf(q,m,n){const[x,y,z,d,s]=m,g=d*Math.PI/180,C=Math.cos(g),S=Math.sin(g),yaw=(d+q.a)*Math.PI/180,X=x+(q.x*C-q.y*S)*s,Y=z+q.z*s,Z=-(y+(q.x*S+q.y*C)*s),b=new T.BoxGeometry(q.w,q.h,.1).translate(q.s*q.w/2,q.h/2,0).toNonIndexed(),e={o:plank[q.m]??=new Solid(new Float32Array(b.attributes.position.array)),x:X,y:Y,z:Z,c:Math.cos(yaw),s:Math.sin(yaw),k:s,r:q.w*s+.12,lo:Y,hi:Y+q.h*s,n:q.m,b:null,leaf:1};e.R=Math.hypot(e.r,(e.hi-e.lo)/2);
 const D={id:doors.length,q,e,inst:m,house:n,x:X,y:Y,z:Z,yaw,s,cx:x+(q.d[0]*C-q.d[1]*S)*s,cz:-(y+(q.d[0]*S+q.d[1]*C)*s),open:0,k:0,lock:0};/* on a small map: shut for everybody, or open, as the house was before */if(petite){D.lock=e.lock=A[n].ferme?1:0;D.open=D.k=D.lock?0:1}nail(e,!D.open);doors.push(D);return D}
/** Puts a plank in the way, or takes it off. */
function nail(e,on){if(!!e.up===!!on)return;e.up=!!on;const m=e.r+2.6;if(on)solids.push(e);else{const i=solids.indexOf(e);if(i>=0)solids.splice(i,1)}for(let i=Math.floor((e.x-m)/CELL);i<=Math.floor((e.x+m)/CELL);i++)for(let j=Math.floor((e.z-m)/CELL);j<=Math.floor((e.z+m)/CELL);j++){const q=i*4096+j,L=grid.get(q)??grid.set(q,[]).get(q);if(on)L.push(e);else{const i=L.indexOf(e);if(i>=0)L.splice(i,1)}}}
/** Puts the objects of a map in the world. */
async function build(inst){inst=NAT.especes(inst,A);const groups=[];for(const n in inst){if(!A[n]){console.warn('absent',n);continue}const V=VARIED[n];if(!V){groups.push([n,inst[n],null]);continue}V.forEach((v,i)=>{const L=inst[n].filter((_,j)=>(j*5+(j/V.length|0))%V.length===i);if(L.length)groups.push([n,L,v])})}
for(const[n,L,skin]of groups){const a=A[n];if(a.garni&&!a.garnie){a.garnie=1;a.parts={...a.parts,meuble:[...(a.parts.meuble??[]),...garnir(a,k=>A[k])]}}const col=cols[n]??=octree(a),k={n,count:L.length,mats:new Float32Array(L.length*16),tint:new Float32Array(L.length*3),x:new Float32Array(L.length),y:new Float32Array(L.length),z:new Float32Array(L.length),s:new Float32Array(L.length),layers:[]};
  let R=0,cy=0;{const b=new T.Box3;for(const p of a.parts.near??a.parts.far){b.expandByPoint(v3(p.mn[0],p.mn[2],-p.mn[1]));b.expandByPoint(v3(p.mn[0]+p.sz[0],p.mn[2]+p.sz[2],-p.mn[1]-p.sz[1]))}cy=(b.min.y+b.max.y)/2;R=Math.hypot(Math.max(-b.min.x,b.max.x),(b.max.y-b.min.y)/2,Math.max(-b.min.z,b.max.z))}
  k.r=R;k.cy=cy;k.house=HOUSE.test(n);if(a.battants?.length)k.P=L.map(m=>a.battants.map(q=>leaf(q,m,n)));k.tree=TREE.test(n);
  // Rocks on a slope are sunk to their widest part: nobody gets caught under an overhang.
  if(col&&/^rocher/.test(n))for(const q of L){const[x,y,z,,s]=q,r=Math.max(.6,col.r*s*.75);let lo=1e9,hi=-1e9;for(let k=0;k<8;k++){const g=terrain(x+Math.cos(k*.785)*r,-y+Math.sin(k*.785)*r);lo=Math.min(lo,g);hi=Math.max(hi,g)}if(hi-lo>r*.55&&lo>.5){const w=r>1.3&&hi-lo>r*.9?.5:1;q[4]=s*w;q[2]=Math.min(z,(lo*.7+hi*.3)-(col.lo+(col.hi-col.lo)*.45)*s*w)}}
  L.forEach(([x,y,z,d,s,t],i)=>{const ang=d*Math.PI/180;m4.compose(v3(x,z,-y),q4.setFromAxisAngle(UP,ang),v3(s,s,s)).toArray(k.mats,i*16);if(n==='parapet')k.mats[i*16+1]+=s*leans(x,y,ang);const c=(uMonts.value&&PL.teintes?.[n]?.[t])||(k.tree||/buisson/.test(n))?(uMonts.value&&PL.teintes?.[n]?.[t])||[.86+t*.07,.90+t*.045,.86+(t*3%5)*.05]:/^conteneur/.test(n)?BOITES[Math.abs(Math.round(x*7+y*13+z*3))%7]:TINTS[/^(caserne|prefa|voiture|conteneur)/.test(n)?t:0];k.tint.set((k.tree?t>7&&uMonts.value?[2.7+.4*Math.sin(x*3.),2.8,3.5]:NAT.teinte(n,x,y):0)||c,i*3);k.x[i]=x;k.y[i]=z+cy*s;k.z[i]=-y;k.s[i]=s;
    if(col){const e={o:col.o,x,y:z,z:-y,c:Math.cos(ang),s:Math.sin(ang),k:s,r:col.r*s,lo:z+col.lo*s,hi:z+col.hi*s,n,b:col.box};e.R=Math.hypot(e.r,(e.hi-e.lo)/2);solids.push(e);const m=e.r+2.6;for(let i=Math.floor((x-m)/CELL);i<=Math.floor((x+m)/CELL);i++)for(let j=Math.floor((-y-m)/CELL);j<=Math.floor((-y+m)/CELL);j++){const q=i*4096+j;(grid.get(q)??grid.set(q,[]).get(q)).push(e)}}});
  for(const l in a.parts){const im=new T.InstancedBufferAttribute(new Float32Array(L.length*16),16),ic=new T.InstancedBufferAttribute(new Float32Array(L.length*3),3);im.setUsage(T.DynamicDrawUsage);ic.setUsage(T.DynamicDrawUsage);
    const kind=l==='in'?'in':l==='meuble'?'meuble':HALLS[n]?'hall':'air';
    const ms=a.parts[l].map(p=>{const o=new T.InstancedMesh(shape(p,a,l==='in'),material(skin?.[p.m]??p.m,p.k!==undefined||p.geo?.attributes.eclat?'eclat':kind,n),0);o.instanceMatrix=im;if(ILE===2&&k.tree?/^Feuilles|^Loin/.test(p.m):!/^Feuilles|^Loin|glass/.test(p.m)||k.tree)o.instanceColor=ic;if(ILE===2&&/^(far|loin)$/.test(l))o.userData.vu=portee(p,a.bin);o.frustumCulled=false;o.receiveShadow=l!=='in'&&l!=='meuble'&&!(l==='far'&&k.tree&&phone);o.castShadow=l===(k.tree&&a.parts.far?'far':'near')&&!/chainlink.*wire|glass/.test(p.m);o.count=0;scene.add(o);return o});
    k.layers.push({l,im,ic,ms,n:0})}
  k.has=Object.fromEntries(k.layers.map(l=>[l.l,l]));kinds.push(k);await 0}}
epaves(PL,terrain,PL.ile??1);await build(PL.inst);NAT.masque(H,PL.inst,A,PL.routes,HOUSE,null);
/** Beyond it the mist hides everything: nothing is drawn. */
let loin=1e9,C4=null;
let D={near:70,big:95,inner:36,tree:52,prop:46,cull:1};
const frustum=new T.Frustum,pm=new T.Matrix4;
function add(L,k,i){const n=L.n++;for(let j=0;j<16;j++)L.im.array[n*16+j]=k.mats[i*16+j];for(let j=0;j<3;j++)L.ic.array[n*3+j]=k.tint[i*3+j]}
function flush(k,dm=0){for(const L of k.layers){for(const m of L.ms){m.count=L.n;m.visible=L.n>0&&!(m.userData.vu<dm)}if(L.n){L.im.clearUpdateRanges();L.im.addUpdateRange(0,L.n*16);L.im.needsUpdate=true;L.ic.clearUpdateRanges();L.ic.addUpdateRange(0,L.n*3);L.ic.needsUpdate=true}}}
/** Chooses what to draw: nothing behind, simple far away, furniture only close. */
function choose(cam){leaves.length=0;NAT.suit(cam);frustum.setFromProjectionMatrix(pm.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse));const P=frustum.planes,cx=cam.position.x,cy=cam.position.y,cz=cam.position.z,zoom=Math.tan(37.5*Math.PI/180)/Math.tan(cam.fov*Math.PI/360);
  for(const c of chunks){const q=c.userData.c,d=Math.max(0,Math.hypot(q.x-cx,q.z-cz,cy*.7)-45)/Math.max(1,zoom*.7);let s=0;for(let i=1;i<c.levels.length;i++)if(d>=c.levels[i].distance)s=i;c.levels.forEach((l,i)=>l.object.visible=i===s)}if(!here)C4?.();
  for(const k of kinds){let dm=1e9;for(const L of k.layers)L.n=0;const near=(k.house?D.big:k.tree?D.tree:k.n==='bois_arbre'?14:k.r>2.4?D.near:D.prop)*zoom,cull=k.house||k.n==='pile'?2000:k.tree?620*D.cull:Math.min(900,(40+k.r*95)*D.cull)*zoom,{near:N,far:F,meuble:B,in:I,loin:G,abri:O}=k.has,far2=near+(k.house?D.big*.55:k.tree?near*1.4:0);
    for(let i=0;i<k.count;i++){const x=k.x[i],y=k.y[i],z=k.z[i],r=k.r*k.s[i],d=Math.hypot(x-cx,y-cy,z-cz);if(d-r>cull||d-r>loin)continue;let out=false;for(let p=0;p<6;p++){const n=P[p].normal;if(n.x*x+n.y*y+n.z*z+P[p].constant<-r){out=true;break}}if(out)continue;
      if(d-(k.house?r:0)<near||!F){if(N)add(N,k,i);if(O)add(O,k,i);if(k.P)leaves.push(...k.P[i])}else{add(G&&d-r>far2?G:F,k,i);if(d-r<dm)dm=d-r}if((B||I)&&d-r<D.inner*(I?zoom:1)){if(I)add(I,k,i);if(B&&d-r<D.inner*.7)add(B,k,i)}
      else if(I&&d-(k.house?r:0)<near)add(I,k,i)}
    flush(k,dm/zoom)}}
/** All that this place can show: near, far, rooms, furniture. */
function matieres(){const L=[];for(const k of kinds)if(k.count)for(const l of k.layers)L.push(...l.ms);return L}
/** The shadow of the whole island is drawn once. */
function everything(){for(const c of chunks)c.levels.forEach((l,i)=>l.object.visible=l.object.castShadow);for(const k of kinds){for(const L of k.layers){L.n=0;if(L.l===(k.tree&&k.has.far?'far':'near'))for(let i=0;i<k.count;i++)add(L,k,i)}flush(k)}}
// ---------- Roads and bridges ----------
await step('Routes et ponts…',74);
let cells=new Map;const fixed=new T.Group;scene.add(fixed);let tarmac;
{const asphalt=new T.MeshStandardMaterial({map:await tex('route.webp',true),roughness:.93,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});if(!phone&&!LEGER){asphalt.normalMap=await tex('route_relief.webp',0);asphalt.normalScale.set(1,-1)}
 asphalt.onBeforeCompile=s=>{s.uniforms.ombre=uOmbre;s.uniforms.d1={value:terre};s.vertexShader=VW(s.vertexShader).replace('varying vec3 vW;','varying vec3 vW;attribute float bord;varying float vB;').replace('#include <project_vertex>','vB=bord;\n#include <project_vertex>');s.fragmentShader=FR(s.fragmentShader,'uniform sampler2D ombre,d1;varying float vB;','').replace('#include <map_fragment>',`#include <map_fragment>
   {vec3 d=texture2D(d1,vW.xz*.27).rgb;float n=dot(d,vec3(1.3));float e=abs(vB);diffuseColor.rgb*=1.25;if(e<1.5)diffuseColor.a=smoothstep(1.,.88,e+(n-.3)*.26+max(0.,texture2D(d1,vW.xz*.061).g*2.6-.62)*.55);diffuseColor.rgb=mix(diffuseColor.rgb,d*1.1,smoothstep(.72,.98,e+(n-.3)*.3)*.6);}`);NAT.usure(s,'abs(vB)')};
 hard(asphalt,null,phone||LEGER);const edge=(L,k,x,y)=>{let d=9;L.forEach((r,i)=>{if(i!==k)for(let j=1;j<r.length;j++){const a=r[j-1],b=r[j];if(Math.abs(x-a[0])+Math.abs(y-a[1])>14)continue;const u=b[0]-a[0],v=b[1]-a[1],t=Math.min(1,Math.max(0,((x-a[0])*u+(y-a[1])*v)/(u*u+v*v||1)));d=Math.min(d,Math.hypot(x-a[0]-u*t,y-a[1]-v*t))}});return Math.min(1,Math.max(.4,d-2.1))};
 tarmac=(routes,ponts,to)=>routes.forEach((r,ri)=>{const P=[],Q=[],U=[],B=[],X=[],S=[];let dist=0;const f=ponts[ri]??[];
  r.forEach((p,i)=>{const a=r[Math.max(0,i-1)],b=r[Math.min(r.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1]),dx=(b[0]-a[0])/l,dy=(b[1]-a[1])/l;if(i)dist+=Math.hypot(p[0]-r[i-1][0],p[1]-r[i-1][1]);const br=f[i]||f[i-1]||f[i+1];
   for(const s of[-1,-.33,.33,1]){const X0=p[0]-dy*s*3.3,Y0=p[1]+dx*s*3.3,h=br?p[2]:Math.max(p[2]-.03,terrain(X0,-Y0));P.push(X0,h+.035+ri*.004,-Y0);Q.push(0,1,0);U.push(.5-s*.48,dist/13);B.push(br?0:s*edge(routes,ri,X0,Y0))}
   if(i<r.length-1)for(let k=0;k<3;k++){const o=i*4+k;X.push(o,o+4,o+1,o+1,o+4,o+5)}
   if(i<r.length-1){const q=r[i+1],s={x:p[0],z:-p[1],dx:q[0]-p[0],dz:-(q[1]-p[1]),y0:p[2],y1:q[2],w:f[i]||f[i+1]?3.75:3.25,b:f[i]||f[i+1]};s.l2=s.dx**2+s.dz**2;for(let a=Math.floor((Math.min(p[0],q[0])-4)/8);a<=Math.floor((Math.max(p[0],q[0])+4)/8);a++)for(let b=Math.floor((Math.min(-p[1],-q[1])-4)/8);b<=Math.floor((Math.max(-p[1],-q[1])+4)/8);b++){const c=a*4096+b;(cells.get(c)??cells.set(c,[]).get(c)).push(s)}
     if(s.b)S.push([p,q])}});
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('normal',new T.Float32BufferAttribute(Q,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setAttribute('bord',new T.Float32BufferAttribute(B,1));g.setIndex(X);const o=new T.Mesh(g,asphalt);o.receiveShadow=true;o.renderOrder=1;to.add(o);
  // The slab of the bridges.
  const V=[],W=[];for(const[p,q]of S){const l=Math.hypot(q[0]-p[0],q[1]-p[1])||1,nx=-(q[1]-p[1])/l*3.72,ny=(q[0]-p[0])/l*3.72,c=(a,s,y)=>[a[0]+nx*s,a[2]+y,-(a[1]+ny*s)],quad=(a,b,c,d)=>{V.push(...a,...b,...c,...a,...c,...d);const h=l/3;W.push(0,0,h,0,h,1,0,0,h,1,0,1)};
   quad(c(p,-1,.0),c(q,-1,.0),c(q,1,.0),c(p,1,.0));quad(c(p,1,-.55),c(q,1,-.55),c(q,-1,-.55),c(p,-1,-.55));quad(c(p,-1,-.55),c(q,-1,-.55),c(q,-1,0),c(p,-1,0));quad(c(q,1,-.55),c(p,1,-.55),c(p,1,0),c(q,1,0))}
  if(V.length){const h=new T.BufferGeometry();h.setAttribute('position',new T.Float32BufferAttribute(V,3));h.setAttribute('uv',new T.Float32BufferAttribute(W,2));h.computeVertexNormals();const m=material('Beton','air','x').clone();m.onBeforeCompile=material('Beton','air','x').onBeforeCompile;const o=new T.Mesh(h,m);o.castShadow=o.receiveShadow=true;o.userData.pont=1;to.add(o)}})}
tarmac(PL.routes,PL.ponts,fixed);
/** The road under a point: height, or null. */
function road(x,z){const c=cells.get(Math.floor(x/8)*4096+Math.floor(z/8));if(!c)return null;let best=null,bd=1e9;for(const s of c){const t=Math.min(1,Math.max(0,((x-s.x)*s.dx+(z-s.z)*s.dz)/s.l2)),d=Math.hypot(x-s.x-s.dx*t,z-s.z-s.dz*t);if(d<s.w&&d<bd){bd=d;best=s;best.h=s.y0+(s.y1-s.y0)*t+.03}}return best}
/** The ground for somebody whose feet are at y: the deck of a bridge, or what is below. */
function floor(x,z,y){const h=terrain(x,z),r=road(x,z);return r&&y>r.h-.9&&(r.b||Math.abs(r.h-h)<.4)?Math.max(h,r.h):h}
// Electric wires, and the cable of the zip line.
{const P=[];for(const[a,b,k=1.1]of PL.fils)for(const s of[-.46,0,.46]){const f=(p,t)=>{const r=p[3]*Math.PI/180;return v3(p[0]-Math.sin(r)*s,p[2]+5.75,-(p[1]+Math.cos(r)*s))},p=f(a),q=f(b);for(let i=0;i<10;i++)for(const j of[i,i+1]){const t=j/10,w=p.clone().lerp(q,t);w.y-=k*4*t*(1-t);P.push(w.x,w.y,w.z)}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));const m=new T.LineBasicMaterial({color:0x1a1a1a,transparent:true,depthWrite:false});m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <fog_fragment>','#include <fog_fragment>\ngl_FragColor.a*=smoothstep(130.,35.,vFogDepth);')};fixed.add(new T.LineSegments(g,m))}
const cranes=PL.grues.map(g=>{if(g.croc){const p=([x,y,z])=>v3(x,z,-y),s=p(g.sol),n=v3(0,-999,0);return{hook:p(g.croc),stand:s,foot:n,lift:n.clone(),up:n.clone(),h:0,mid:s.clone(),yaw:g.cap*Math.PI/180+Math.PI}}const[x,y,z,a,h]=g;const r=a*Math.PI/180,p=(lx,ly,lz)=>v3(x+lx*Math.cos(r)-ly*Math.sin(r),z+lz,-(y+lx*Math.sin(r)+ly*Math.cos(r)));return{hook:p(0,-4.35,h+2.62),stand:p(0,-3.2,h+.05),foot:p(3.9,-1,0),lift:p(3.95,0,0),up:p(3.3,2.6,h+.05),h,mid:v3(x,z,-y),yaw:r+Math.PI}});
for(let i=0;i<cranes.length;i+=2){const[a,b]=[cranes[i].hook,cranes[i+1].hook],c=new T.QuadraticBezierCurve3(a,a.clone().lerp(b,.5).add(v3(0,-1.6,0)),b),o=new T.Mesh(new T.TubeGeometry(c,40,.03,5),new T.MeshStandardMaterial({color:0x15161a,roughness:.5,metalness:.6}));fixed.add(o);cranes[i].line=c;cranes[i+1].line=c;cranes[i].to=i+1;cranes[i+1].to=i}
// A rope on the side of each crane: up in a few seconds.
for(const c of cranes){const o=new T.Mesh(new T.CylinderGeometry(.022,.022,c.h+1.6,6).translate(0,(c.h+1.6)/2,0),new T.MeshStandardMaterial({color:0xd8a020,roughness:.7}));o.position.copy(c.lift);fixed.add(o);const w=new T.Mesh(new T.CylinderGeometry(.5,.55,.12,16),new T.MeshStandardMaterial({color:0xc98a1a,roughness:.6,metalness:.3}));w.position.copy(c.lift).add(v3(0,.40,0));fixed.add(w)}
// ---------- Grass: blades follow the player, all in the graphics card ----------
let blades;const grass=(n,l)=>{blades=NAT.grass(n,l,eye)};
const eye={value:v3()};
// ---------- Bumping ----------
await step('Collisions…',84);
const movers=[],cap=new Capsule(v3(),v3(),1),lr=new T.Ray,none=[],nn=v3();
const near=(x,z)=>grid.get(Math.floor(x/CELL)*4096+Math.floor(z/CELL))??none;
/** Calls hit(normal, depth, object) for all that touches a capsule; the caller moves the capsule. */
function touch(c,hit,skip){const x=(c.start.x+c.end.x)/2,y=(c.start.y+c.end.y)/2,z=(c.start.z+c.end.z)/2,h=c.start.distanceTo(c.end)/2+c.radius;let any=false;
  const test=e=>{if(e.leaf&&!c.leafs&&!e.lock)return;const X=x-e.x,Z=z-e.z;if(X*X+Z*Z>(e.r+h)**2||y-h>e.hi||y+h<e.lo)return;const k=1/e.k,f=(p,o)=>{const a=p.x-e.x,b=p.z-e.z;o.set((a*e.c-b*e.s)*k,(p.y-e.y)*k,(a*e.s+b*e.c)*k)};f(c.start,cap.start);f(c.end,cap.end);cap.radius=c.radius*k;const r=e.o.capsuleIntersect(cap);if(!r)return;nn.set(r.normal.x*e.c+r.normal.z*e.s,r.normal.y,-r.normal.x*e.s+r.normal.z*e.c);any=true;hit?.(nn,r.depth*e.k,e)};
  for(const e of near(x,z))test(e);for(const e of movers)if(e!==skip)test(e);return any}
/** Nearest thing on a line: {distance, normal, e}. */
function shot(ray,max=900,skip,local){let best=null,far=max;const test=e=>{if(e.leaf&&local===true)return;const X=e.x-ray.origin.x,Y=(e.lo+e.hi)/2-ray.origin.y,Z=e.z-ray.origin.z,t=X*ray.direction.x+Y*ray.direction.y+Z*ray.direction.z;if(t<-e.R||t-e.R>far||X*X+Y*Y+Z*Z-t*t>e.R*e.R)return;
    const k=1/e.k,o=ray.origin,d=ray.direction,a=o.x-e.x,b=o.z-e.z;lr.origin.set((a*e.c-b*e.s)*k,(o.y-e.y)*k,(a*e.s+b*e.c)*k);lr.direction.set(d.x*e.c-d.z*e.s,d.y,d.x*e.s+d.z*e.c);const r=((local===true?null:skinOf(e.n))??e.o).rayIntersect(lr,far*k);if(!r||r.distance*e.k>=far)return;far=r.distance*e.k;const n=r.triangle.getNormal(v3());if(!local&&n.dot(lr.direction)>0)n.negate();best={distance:far,normal:v3(n.x*e.c+n.z*e.s,n.y,-n.x*e.s+n.z*e.c),e}};
  for(const e of local?near(ray.origin.x,ray.origin.z):solids)test(e);for(const e of movers)if(e!==skip)test(e);
  if(!local){const o=ray.origin,d=ray.direction;let t=0,p=0;for(let i=0;i<500&&t<far;i++){const x=o.x+d.x*t,y=o.y+d.y*t,z=o.z+d.z*t;if(y>SOL.cime&&d.y>=0)break;const g=Math.max(floor(x,z,y),0),h=y-g;if(h<0){for(let j=0;j<8;j++){const m=(p+t)/2,X=o.x+d.x*m,Y=o.y+d.y*m,Z=o.z+d.z*m;if(Y<Math.max(floor(X,Z,Y),0))t=m;else p=m}const X=o.x+d.x*p,Z=o.z+d.z*p,wet=terrain(X,Z)<0&&!road(X,Z);best={distance:p,normal:wet?v3(0,1,0):v3(terrain(X-.5,Z)-terrain(X+.5,Z),1,terrain(X,Z-.5)-terrain(X,Z+.5)).normalize(),wet,ground:true};break}p=t;t+=Math.max(.25,h*.6)}}
  return best}
/** Is there nothing between two points? Only the squares on the way are looked at. */
const sr=new T.Ray(v3(),v3()),dd=v3();let stamp=0;
function sight(a,b){dd.subVectors(b,a);const L=dd.length();if(L<.3)return true;dd.divideScalar(L);stamp++;const n=Math.ceil(L/3);for(let i=1;i<n;i++){const t=L*i/n,x=a.x+dd.x*t,z=a.z+dd.z*t;if(terrain(x,z)>a.y+dd.y*t+.15)return false}
  let q=1e9;for(let t=0;;t+=5){const s=Math.min(t,L),x=a.x+dd.x*s,z=a.z+dd.z*s,k=Math.floor(x/CELL)*4096+Math.floor(z/CELL);if(k!==q){q=k;for(const e of grid.get(k)??none){if(e.stamp===stamp)continue;e.stamp=stamp;const X=e.x-a.x,Y=(e.lo+e.hi)/2-a.y,Z=e.z-a.z,c=X*dd.x+Y*dd.y+Z*dd.z;if(c<-e.R||c-e.R>L||X*X+Y*Y+Z*Z-c*c>e.R*e.R||Math.max(a.y,b.y)<e.lo||Math.min(a.y,b.y)>e.hi||/^(grillage|buisson)/.test(e.n))continue;const m=1/e.k,u=-X,v=-Z;sr.origin.set((u*e.c-v*e.s)*m,(a.y-e.y)*m,(u*e.s+v*e.c)*m);sr.direction.set(dd.x*e.c-dd.z*e.s,dd.y,dd.x*e.s+dd.z*e.c);if(e.o.rayIntersect(sr,L*m,true))return false}}if(t>=L)break}
  return true}
const dr=new T.Ray(v3(),v3(0,-1,0));
/** Height of the first floor under a point, objects included. */
function under(x,y,z,max=3,skip){const g=floor(x,z,y);dr.origin.set(x,y,z);const h=shot(dr,max,skip,true);return h&&h.normal.y>.2?Math.max(g,y-h.distance):g}
// ---------- Small maps: another ground and other objects in place of the island ----------
const SLABS={beton:['Dalle',.16],pave:['Paves',.42],carreaux:['Sol galerie',.25],planches:['Planches grises',.33],bitume:['Dalle',.21]};
/** A slab: follows the ground, its edges are worn and dusty. */
async function slab([kind,x,y,w,h,d=0],to,i){const[n,k]=SLABS[kind],a=d*Math.PI/180,c=Math.cos(a),s=Math.sin(a),nx=Math.ceil(w/1.5),ny=Math.ceil(h/1.5),P=[],U=[],B=[],X=[];for(let j=0;j<=ny;j++)for(let q=0;q<=nx;q++){const u=(q/nx-.5)*w,v=(j/ny-.5)*h,px=x+u*c-v*s,py=y+u*s+v*c;P.push(px,terrain(px,-py)+.03+i*.004,-py);U.push(px*k,py*k);B.push(u,v)}for(let j=0;j<ny;j++)for(let q=0;q<nx;q++){const o=j*(nx+1)+q;X.push(o,o+1,o+nx+1,o+1,o+nx+2,o+nx+1)}
 const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setAttribute('bord',new T.Float32BufferAttribute(B,2));g.setIndex(X);g.computeVertexNormals();
 const b=base[n],m=new T.MeshStandardMaterial({map:b.map,normalMap:b.normalMap,roughness:.93,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});m.normalScale.set(1,-1);if(kind==='bitume')m.color.setRGB(.30,.30,.315);else if(n==='Dalle')m.color.setRGB(.70,.69,.66);else if(n==='Pierre de mur')m.color.setRGB(.62,.60,.56);
 m.onBeforeCompile=q=>{Object.assign(q.uniforms,{ombre:uOmbre,d1:{value:terre},taille:{value:new T.Vector2(w/2,h/2)}});q.vertexShader=VW(q.vertexShader).replace('varying vec3 vW;','varying vec3 vW;attribute vec2 bord;varying vec2 vB;').replace('#include <project_vertex>','vB=bord;\n#include <project_vertex>');q.fragmentShader=FR(q.fragmentShader,'uniform sampler2D ombre,d1;uniform vec2 taille;varying vec2 vB;','{float o=texture2D(ombre,(vW.xz+448.5)/897.).r;reflectedLight.indirectDiffuse*=mix(.40,1.,o);reflectedLight.directDiffuse*=mix(.75,1.,o);}').replace('#include <map_fragment>',`#include <map_fragment>
   {vec3 d=texture2D(d1,vW.xz*.27).rgb;float n=dot(d,vec3(1.3)),e=min(taille.x-abs(vB.x),taille.y-abs(vB.y)),t=texture2D(d1,vW.xz*.043).g*2.4,q=texture2D(d1,vW.xz*.011).g*2.6;diffuseColor.rgb*=.78+.30*t;diffuseColor.rgb=mix(diffuseColor.rgb,d,smoothstep(.80,1.15,q+(n-.4)*.5)*.40);diffuseColor.a=smoothstep(0.,.55,e+(n-.45)*1.4);diffuseColor.rgb=mix(diffuseColor.rgb,d*1.05,smoothstep(1.4,.1,e+(n-.4)*1.5)*.7);}`);NAT.usure(q,'0.')};m.customProgramCacheKey=()=>'dalle';hard(m,kind==='beton'&&Math.min(w,h)<3.2?'trottoir':kind,phone||LEGER);const o=new T.Mesh(g,m);o.receiveShadow=true;o.renderOrder=1;to.add(o)}
for(const[i,d]of(PL.dalles??[]).entries()){await slab(d,fixed,i);fixed.children.at(-1).renderOrder=.5}
if(ILE===2){await villages({A,skinOf,terrain,road,build,tex,material,extra:fixed,shot},PL,phone);fusion(fixed);C4=carreaux(chunks,fixed)}if(ILE===2)fixed.add(lointain(bytes,{uC:NAT.uC,uR:NAT.uR,sol:uSol,ombre:uOmbre,phone}));
const ISLE={H,chunks,grid,solids,kinds,cells,doors,cranes,inst:PL.inst,shops:PL.shops,sol,ombre,hauteur};let here=null,extra=null;
const visible=v=>{for(const c of ISLE.chunks)c.visible=v;for(const k of ISLE.kinds)for(const L of k.layers)for(const m of L.ms)m.visible=v&&m.count>0;fixed.visible=v};
/** Leaves the island for a small map, or comes back (null). */
async function enter(id){if((here?.id??null)===(id??null))return here;if(here){for(const c of chunks){scene.remove(c);c.levels.forEach(l=>l.object.geometry.dispose())}for(const k of kinds)for(const L of k.layers)for(const m of L.ms){scene.remove(m);m.dispose()}scene.remove(extra);extra.traverse(o=>o.geometry?.dispose());uSol.value.dispose();uOmbre.value.dispose();uHaut.value.dispose();here=null}
 if(!id){US.eau.value=.12;US.age.value=.75;US.soir.value=0;fires();({H,chunks,grid,solids,kinds,cells,doors}=ISLE);petite=false;cranes.splice(0,9,...ISLE.keep);PL.inst=ISLE.inst;PL.shops=ISLE.shops;uSol.value=sol;uOmbre.value=ombre;uHaut.value=hauteur;uMonts.value=ILE===2?1:0;NAT.ile();visible(true);return null}
 ISLE.keep??=cranes.slice();visible(false);uMonts.value=0;const m=plan(id,A,json('portes.json'));H=m.H;US.eau.value=m.K.eau??(m.K.zom?.7:.3);US.age.value=m.K.zom?1:.75;US.soir.value=m.K.soir?1:0;chunks=[];grid=new Map;solids=[];kinds=[];doors=[];petite=true;cells=new Map;cranes.length=0;PL.inst=m.inst;PL.shops=m.shops;extra=new T.Group;scene.add(extra);
 const t=c=>{const x=new T.CanvasTexture(c);x.flipY=false;x.generateMipmaps=false;x.minFilter=T.LinearFilter;return x};uSol.value=t(m.sol);uOmbre.value=t(m.ombre);const f=new Uint16Array(N*N);for(let i=0;i<f.length;i++)f[i]=T.DataUtils.toHalfFloat(H[i]);const h=new T.DataTexture(f,N,N,T.RedFormat,T.HalfFloatType);h.minFilter=h.magFilter=T.LinearFilter;h.needsUpdate=true;uHaut.value=h;
 relief(3,11);{const r={};for(const n in m.inst)if(A[n]?.col?.n)r[n]=octree(A[n]).r;const I=NAT.bois(m,terrain,r);await build(I);NAT.masque(H,I,A,m.routes,HOUSE,m.K)}tarmac(m.routes,m.routes.map(()=>[]),extra);for(const[i,d]of m.dalles.entries())await slab(d,extra,i);fires(m.K.feux,terrain);await decorate({m,A,skinOf,terrain,road,build,tex,material,extra,shot});here=m;return m}
/** How much smaller the signs are on the small round map (1: the island). */
let ic=1;
return{nat:NAT,get doors(){return doors},leaves,nail,get ic(){return ic},set ic(v){ic=v},set loin(v){loin=v},get loin(){return loin},skinOf,enter,get here(){return here},get solids(){return solids},sight,get blades(){return blades},A,PL,terrain,floor,under,touch,shot,choose,everything,single,octree,movers,cranes,cranesMid:c=>c.mid,grass,eye,temps,tex,base,material,get detail(){return D},set detail(d){D=d},matieres,set finesse(q){US.fin.value=q},sea,H}}
