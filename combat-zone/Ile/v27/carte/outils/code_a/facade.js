// The menu before its 3D: what the player sees first is a light picture, his own soldier as he was the last time (or the one of the first visit), and the pictures of the weapons he had there.
// fantome() stands for the shop window (vitrine.js) until the true one is built behind the menu; then it is the true one.
import {bytes} from './monde.js';
const VIDE='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7',F=window.FICHIERS,NOM='combat-zone-moi',U=n=>new URL('moi/'+n,document.baseURI).href;
const vite=(p,ms)=>Promise.race([p,new Promise(r=>setTimeout(r,ms))]).catch(()=>{}),coffre=async()=>window.caches?caches.open(NOM):null;
/* read as soon as the program is there: the menu does not wait for more than a moment */
const avant_=vite((async()=>{const c=await coffre();if(!c)return{};const[a,b]=await Promise.all([c.match(U('vue')),c.match(U('vignettes'))]);return{vue:a&&await a.blob(),mots:b&&await b.json()}})(),500);
export function fantome(){let n0=0,t0=0,suite=0,vrai=null,mem={},fond=null,neufs={},timer=0;const E={view:'operateurs',side:undefined,more:{}},cle=a=>JSON.stringify(a);
 const garde=()=>{clearTimeout(timer);timer=setTimeout(async()=>{try{const c=await coffre(),L=Object.entries(neufs).slice(-60);if(c&&L.length)await c.put(U('vignettes'),new Response(JSON.stringify(Object.fromEntries(L))))}catch{}},4000)};
 const image=(k,a)=>{const q=k+cle(a);if(vrai){const u=vrai[k](...a);if(typeof u==='string'&&u.length<9e4&&!u.startsWith('data:image/gif')&&u.startsWith('data:')&&chez()){delete neufs[q];neufs[q]=u;garde()}return u}return mem[q]??VIDE};
 let chez=()=>true;const flou=()=>{if(fond)fond.style.filter=!/^(arme|musee|options|multi|ligne)$/.test(E.view)?'':'blur(calc(26*var(--u,1px))) brightness(.86)'};
 const S={pic:(...a)=>image('pic',a),bust:(...a)=>image('bust',a),pins:()=>({}),noms:()=>[],has:()=>true,wear:async()=>{},weapon:async()=>{},equipe:async()=>{},drag(){},drop(){},rest(){},draw(){},fantome:true};
 const V=new Proxy(E,{get(o,k){if(k==='pic'||k==='bust')return S[k];if(vrai)return vrai[k];return k in o?o[k]:S[k]},set(o,k,v){if(vrai)vrai[k]=v;else{o[k]=v;if(k==='view')flou()}return true},has:(o,k)=>vrai?k in vrai:k in o||k in S});
 return{V,/** The picture of the last time under the menu, and its small ones. */
 async pose(maison){if(maison)chez=maison;const m=await avant_??{};mem=m.mots??{};let u='';if(m.vue?.size>2000)u=URL.createObjectURL(m.vue);else if(F['menu_vite.webp']&&!F['menu_vite.webp'].attend)u=URL.createObjectURL(new Blob([bytes('menu_vite.webp')],{type:'image/webp'}));if(!u)return;fond=document.createElement('div');fond.id='vite';fond.style.cssText='position:fixed;inset:0;z-index:0;pointer-events:none;transition:opacity .7s;background:#1a1216 center/cover no-repeat;background-image:url('+u+')';$('vue').after(fond);flou();/* already opened when it is shown */const i=new Image;i.src=u;await vite(i.decode(),400)},
 /** The true window is there. */
 donne(v){for(const k in E.more)v.more[k]??=E.more[k];if(E.view!==undefined)v.view=E.view;if(E.side!==undefined)v.side=E.side;vrai=v},
 /** Its first picture is drawn: the light one melts away. */
 fond(){if(!fond)return;const f=fond;fond=null;f.style.opacity=0;setTimeout(()=>{const b=f.style.backgroundImage;f.remove();URL.revokeObjectURL(b.slice(5,-2))},800)},
 get la(){return!!vrai},
 /** Called right after each picture of the window: the one of the home page is kept for the next visit, once the camera has come to rest. */
 apres(c,now){n0++;t0||=now;if(now<suite||document.hidden||!chez()||!/^(jouer|operateurs)$/.test(vrai?.view)||n0<60&&(n0<8||now-t0<40000)||now-t0<3500)return;suite=now+60000;this.souvenir(c)},
 async souvenir(c){try{const L=Math.min(1280,c.width),k=document.createElement('canvas');k.width=L;k.height=Math.round(c.height*L/c.width);k.getContext('2d').drawImage(c,0,0,k.width,k.height);const b=await new Promise(r=>k.toBlob(r,'image/webp',.8)),t=await coffre();if(b?.size>2000&&t)await t.put(U('vue'),new Response(b))}catch{}}}}
const $=i=>document.getElementById(i);
