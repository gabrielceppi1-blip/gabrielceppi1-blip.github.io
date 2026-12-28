// The menu first: what one sees and may ask for while the rest of the game is still being read and built behind it.
import {WebGLRenderTarget,Group,Mesh,PlaneGeometry} from 'three';
import {film} from './film.js';import {LIGNE} from './ligne.js'; import {PERTE,digere,poidsImage} from './carte3d.js';
const F=window.FICHIERS,$=i=>document.getElementById(i);
/** Once these files are there. In a page that has read everything already (the workshop) it is at once. */
export const la=L=>Promise.all([].concat(L).map(n=>F[n]?.attend));
/** All that has not come yet, but for the sounds: they are opened as they come. */
export const toutLa=()=>la(Object.keys(F).filter(n=>!F[n]?.tard&&!F[n]?.fond&&!/\.(mp3|glb)$|^(plus_)?esc/.test(n)));
/** Small slices of work: the menu draws in between. Behind a loading screen, or in a window nobody sees, the slices are longer. */
/* where a picture takes long (a weak card), the slices grow with it: the world must not get 8 ms between two pictures of half a second */let lent=16;{let p=0;const f=t=>{if(p)lent+=(Math.min(1000,t-p)-lent)*.3;p=t;if(window.cz?.ready)lent=16;else requestAnimationFrame(f)};requestAnimationFrame(f)}
let t0=0,lisse=0,court=true;const file=[],canal=new MessageChannel;canal.port1.onmessage=()=>{t0=performance.now();if(t0-lisse>70){lisse=t0;window.CZ_LISSE?.pas()}file.shift()?.()};
export const souffle=(n=court&&!document.hidden?Math.min(150,Math.max(8,lent*.5)):Math.max(45,Math.min(250,lent*.6)))=>performance.now()-t0<n?undefined:(window.CZ_LENT?.push([performance.now()-t0|0,Error().stack.split('\n').slice(2,5).join('|')]),0)||new Promise(r=>{file.push(r);canal.port2.postMessage(0)});
let A=null;
/** When the player asked for a match, before the game was there: the time of the loading counts. */
export let demande=0;
/** For step() of jeu.js: true when the menu is already there, and only the small line must move. */
export const etape=(t,p)=>{if(!A)return false;A.etape(p);return true};
/** Every object of the files that these lists speak of (weapons, their pieces, what can be fitted). */
export const noms=(...L)=>{const S=new Set,va=(o,k)=>{if(typeof o==='string')S.add(o);else if(o&&typeof o==='object'&&!o.isObject3D&&k<5)for(const c in o){S.add(c);va(o[c],k+1)}};for(const o of L)va(o,0);return S};
/** The rest of the shaders and pictures of a scene, one matter at a time. */
const faits=new WeakSet;
/** How many programs the card may be building at a time. Seen on 28 Dec on an RTX 4070 under Windows: thirty at a time while the match was drawn, and the card let go, three times out of three. Behind a loading screen: 8; while one plays: 2; half of it once a card has let go (CZ_PRUDENT). */
export const places=()=>{const joue=window.cz?.ready&&$('charge')?.style.display==='none',n=joue?2:court?3:8;return window.CZ_PRUDENT>0?Math.max(1,n>>1):n};
export async function tiede(gl,S,cam,cible,objets){const x=gl.getContext(),seuls=!!x.getExtension('KHR_parallel_shader_compile'),vus=new Set,P=new Set,L=[];(objets??S).traverse(o=>{if(!o.material||!o.isMesh&&!o.isPoints&&!o.isLine&&!o.isSprite)return;for(const m of[].concat(o.material)){const G=o.geometry,a_=G?.attributes??{},k=m.uuid+!!o.isInstancedMesh+!!o.instanceColor+!!o.isSkinnedMesh+!!o.receiveShadow+(a_.color?.itemSize??0)+!!a_.tangent+!!a_.uv1+(G?.morphAttributes?.position?.length??0);if(vus.has(k))continue;vus.add(k);L.push(o);for(const k in m)if(m[k]?.isTexture&&!m[k].isRenderTargetTexture&&(m[k].image||m[k].mipmaps?.length))P.add(m[k])}});
 const W=new Set,fin=performance.now()+45000,tot=ms=>new Promise(q=>setTimeout(q,ms));let n_=0;for(const o of L){window.CZ_ETAPE='préparation '+ ++n_+'/'+L.length;/* a few shaders at a time, the menu would wait behind three hundred of them */while(W.size>=places()&&performance.now()<fin)await Promise.race([...W,tot(2000)]);const r=gl.getRenderTarget();gl.setRenderTarget(cible);/* its place in the scene does not matter, the lamps do */try{const p=gl.compileAsync({traverse:f=>f(o),traverseVisible(){}},cam,S).catch(()=>0).then(()=>W.delete(p));W.add(p);/* a browser that cannot build them beside the page: one is waited for at a time, or the first picture would wait for all of them at once */if(!seuls)for(const m of[].concat(o.material)){const q=gl.properties.get(m).currentProgram?.program;if(q&&!faits.has(q)){faits.add(q);x.getProgramParameter(q,x.LINK_STATUS)}}}catch{}gl.setRenderTarget(r);await souffle()}
 {let b=0;for(const t of P){if(gl.properties.get(t).__version!==t.version)b+=poidsImage(t);gl.initTexture(t);if(b>24e6){b=0;await digere(gl)}else await souffle(3)}}await Promise.race([Promise.all(W),tot(Math.max(0,fin-performance.now()))])}
/** la suite: opt, lance(f): starts the match one had asked for, nom(carte): the title and the kind of a place. */
export function avant({opt,phone,gl,lance,nom,FA}){
 let natif=0,pret=false,plein=false,veut=null,part=0,vu=-1,x0=0,ligne=null,V=null,MENU=null,titres=null,quoi='',reseau=null;const dus=[];
 const rend=()=>{const e=$('charge');if(titres){e.querySelector('h1').textContent=titres[0];$('sous').textContent=titres[1];e.classList.remove('lieu')}e.style.display='none'};
 /* one may change one's mind while it gets ready */addEventListener('keydown',e=>{if(!veut||e.code!=='Escape')return;e.preventDefault();e.stopImmediatePropagation();veut=null;court=true;rend()},true);
 /* a held mouse: the browser keeps Escape for itself and lets the mouse go. Another window in front is no refusal. */{let tenue=false;document.addEventListener('pointerlockchange',()=>{if(document.pointerLockElement){tenue=true;if(!veut&&!plein)document.exitPointerLock();return}if(tenue&&veut&&document.hasFocus()){veut=null;court=true;rend()}tenue=false})}
 /* « J’ai un code » is answered by jeu.js, which is not there yet */document.addEventListener('click',e=>{if(!plein&&ligne&&e.target.closest?.('[data-salon]'))attend(()=>reseau.ui.open(),'')});
 const x=()=>.45*(window.CZ_FILES?.part??1)+.55*part,montre=()=>{const n=Math.min(99,Math.max(0,Math.round(100*(x()-x0)/(1-x0))));if(n===vu)return;vu=n;if(ligne)ligne.lastChild.textContent=`Le jeu se prépare… ${n} %`;if(veut){$('barre').style.width=n+'%';$('texte').textContent=attente_(n)}};const attente_=n=>(/^(solo|duo|trio)$/.test(quoi)?LIGNE.mot(`la map se charge… ${n} %`):`Le jeu se prépare… ${n} %`)+(phone?'':' · Échap pour annuler');
 const ecoute=setInterval(montre,200);
 window.CZ_COUPE=()=>{if(ligne&&!pret){vu=-1;ligne.lastChild.textContent='Connexion coupée : le jeu réessaie tout seul…'}};window.CZ_CASSE=()=>{if(ligne&&!pret)ligne.lastChild.textContent='Un fichier du jeu manque : recharge la page.'};
 /** The loading screen, until what was asked for can be given. */
 function attend(f,k,souris,mode=''){if(veut)return;veut=f;demande=performance.now();quoi=mode;court=false;const e=$('charge'),q=nom(k);titres??=[e.querySelector('h1').textContent,$('sous').textContent];e.classList.remove('fini');e.classList.toggle('lieu',!!q);if(q){e.querySelector('h1').textContent=q[0];$('sous').textContent=q[1]}$('texte').textContent=attente_(0);if(/^(solo|duo|trio)$/.test(mode))LIGNE.mesure();vu=-1;e.style.background='';e.style.display='flex';montre();try{film({phone}).marche(e,5.02)}catch{}if(!phone&&souris)try{gl.domElement.requestPointerLock()?.catch?.(()=>{})}catch{}}
 /** What the menu may ask for before the game is there. */
 const DOUX={started:()=>false,state:()=>({}),tirage:()=>false,quality:q=>q??(opt.q>=0?opt.q:phone?1:2),begin:(f,a)=>a[0]&&attend(()=>f(...a),a[2]??a[0],1,a[0]),cherche:(f,a,o)=>a[0]&&attend(()=>/^(solo|duo|trio)$/.test(a[0])?f(...a):o.begin(...a),a[2]??a[0],1,a[0]),zombies:(f,a)=>attend(()=>f(...a),'survie',0,'survie'),invite:(f,a)=>attend(()=>f(...a),'')},DIRECT=/^(begin|cherche|zombies|invite)$/;
 const salle={on:false,room:null,others:[],ui:{},onRoom:f=>{dus.push(N=>N.onRoom?.(f))}};
 /* the rest speaks of things that do not exist yet: nothing happens */const tente=(f,a)=>{try{return f(...a)}catch(e){if(!(e instanceof ReferenceError||e instanceof TypeError))throw e}};
 async function passes(b){try{const G=new Group,g=new PlaneGeometry(2,2),M=new Set,va=(o,k)=>{if(!o||typeof o!=='object'||k>3)return;if(o.isMaterial){M.add(o);return}if(o.isTexture||o.isObject3D||o.isRenderTarget||o.isBufferGeometry||ArrayBuffer.isView(o))return;for(const c in o)va(o[c],k+1);if(o._mesh)va(o._mesh.material,0)};for(const p of V.passes)va(p,0);for(const m of M)G.add(new Mesh(g,m));for(const c of[b,null])await tiede(gl,G,V.cam,c);g.dispose()}catch(e){console.warn(e)}}
 A={etape(p){part=Math.max(part,Math.min(1,(p-10)/90));montre()},
 /** The hands given to the menu: before the game is there they answer something harmless. */
 mains(o){const R={};for(const k of Object.keys(o)){const d=Object.getOwnPropertyDescriptor(o,k),f=d.value;if(d.get||typeof f!=='function'||k==='$'||k==='mapPic'){Object.defineProperty(R,k,d);continue}R[k]=(...a)=>(DIRECT.test(k)?plein:pret)?f(...a):DOUX[k]?DIRECT.test(k)?DOUX[k](f,a,o):DOUX[k](...a):tente(f,a)}return R},
 salle:N=>pret?N():salle,
 /** The menu is there: it is shown at once, over the light picture. */
 async ouvre(m){MENU=m;LIGNE.mesure(2);MENU.draw();$('menu').style.display='block';window.cz={menu:true};
  ligne=document.createElement('div');ligne.style.cssText='position:fixed;left:50%;bottom:calc(4*var(--u,1px));transform:translateX(-50%);white-space:nowrap;z-index:6;color:#c6b3c1;font:500 clamp(10px,calc(18*var(--u,1px)),24px)/1.2 Affiche,"Segoe UI",Roboto,Arial,sans-serif;text-shadow:0 0 8px rgba(15,14,18,.9),0 1px 3px rgba(15,14,18,.6);pointer-events:none;transition:opacity .8s';ligne.append(document.createElement('span'));document.body.append(ligne);vu=-1;x0=x();montre();
  /* what the game listens to while it is being built speaks of things that are not all there: it hears nothing before the end */for(const o of[window,document])o.addEventListener=function(k,f,q){return natif?EventTarget.prototype.addEventListener.call(o,k,f,q):EventTarget.prototype.addEventListener.call(o,k,function(e){if(plein)return f.call(this,e)},q)};
  /* the graphics card can let go here too */PERTE.avant.push(()=>{plein=true});
  const e=$('charge');if(/#(test|verif)/.test(location.hash)){e.style.display='none';return}window.CZ_LISSE?window.CZ_LISSE.fini():$('barre').style.width='100%';$('texte').textContent='Prêt';/* the picture stays a moment, then melts into the menu */setTimeout(()=>{if(veut)return;e.classList.add('fini');setTimeout(()=>{e.classList.remove('fini');if(!veut&&!window.cz?.occupe)e.style.display='none'},720)},Math.max(420,900-performance.now()))},
 /** What the shop window listens to is heard at once. */
 async vraie(f){natif=1;try{return await f()}finally{natif=0}},
 /** Its 3D is there: it takes the place of the light picture, and is drawn until the game takes over. */
 async montre(v){V=v;const r=gl.getRenderTarget(),p=phone?Math.min(devicePixelRatio,2.6)*[.42,.56,.72][Math.min(2,DOUX.quality())]:Math.min(devicePixelRatio,1.5)*[.65,.85,1][Math.min(2,DOUX.quality())]*opt.echelle;let w=0,h=0;const taille=()=>{if(w===innerWidth&&h===innerHeight)return;w=innerWidth;h=innerHeight;gl.setPixelRatio(p);gl.setSize(w,h,false)};taille();
  if(!window.CZ_RAPIDE){const b=new WebGLRenderTarget(8,8);await tiede(gl,V.scene,V.cam,phone?null:b);if(!phone){const m=V.cam.clone();m.layers.set(1);await tiede(gl,V.scene,m,b);/* the passes of the picture too, then a first picture behind the loading one: the menu never freezes when it comes */await passes(b)}b.dispose();gl.setRenderTarget(r);taille();try{V.draw(.016,performance.now())}catch(e){console.warn(e)}await souffle(0)}
  court=true;FA.donne(V);MENU.draw();V.droit();let dessine=0;let last=performance.now(),apres=0,c1=0;const l=now=>{if(plein)return;requestAnimationFrame(l);/* what the card itself takes is only seen at the next turn: under eleven pictures a second the building goes first */if(c1){const q=performance.now()-c1;c1=0;if(q>90)apres=Math.max(apres,performance.now()+Math.min(2500,q*3))}/* a slow machine: two thirds of the time go to the building */if(now<apres)return;const c0=performance.now(),dt=Math.min(.05,(now-last)/1000);last=now;if(veut||window.cz?.manual)return;taille();if(!MENU.plein){V.draw(dt,now);c1=c0;if(++dessine===2)FA.fond();FA.apres(gl.domElement,now)}if(MENU.where)MENU.wires();apres=now+Math.min(120,(performance.now()-c0)*3-4)};requestAnimationFrame(l);},
 /** A map of its own is waited for: the pictures and the shaders of the big one can come later. */
 get petit(){return !!veut&&!/^(|solo|duo|trio|sol)$/.test(quoi)},
 /** The game is built: the menu may speak to it. */
 libre(N){pret=true;reseau=N;for(const f of dus.splice(0))f(N)},
 /** A match can start. */
 fini(){plein=true;delete window.addEventListener;delete document.addEventListener;court=false;clearInterval(ecoute);A=null;if(ligne){const l=ligne;l.style.opacity=0;setTimeout(()=>l.remove(),900)}if(veut){const f=veut;veut=null;rend();lance(f)}}};
 return A}
