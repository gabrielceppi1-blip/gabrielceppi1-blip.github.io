// The player's account: a unique number, and everything that must never be lost. Kept on this computer, in two places.
import {complete,range} from './classes.js';
import {clan} from './noms.js';
const K='cz_compte',K2='cz_compte_copie',ABC='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const sum=t=>{let h=2166136261;for(let i=0;i<t.length;i++)h=Math.imul(h^t.charCodeAt(i),16777619);return(h>>>0).toString(36)};
export const newId=()=>{const r=crypto.getRandomValues(new Uint8Array(8));return'CZ-'+[...r].map(v=>ABC[v%32]).join('').replace(/(.{4})/,'$1-')};
export const OPTIONS={sens:1,vise:1,x4:1,x8:1,invY:0,direct:0,basVise:0,tir:0,tirLong:0,basCourt:0,basAccroupi:0,glisse:0,sprint:0,sprintAuto:0,verrou:0,fov:105,arme:1,vue3:0,epaule:1,secousse:1,balance:1,q:-1,echelle:1,nets:2,nettete:.35,lisse:4,ombres:2,rendu:2,herbe:1,loin:1,textures:2,serre:1,lumiere:1,contraste:1,couleurs:1,grain:.5,ipsMax:120,auto:1,ips:1,viseur:'#ffffff',viseurT:1,viseurP:0,viseurO:1,marque:1,ralenti:1,degats:1,carteT:1,carteN:1,ath:1,son:.8,effets:1,ambiance:1,touche:1,menuson:.7,touches:{},manette:1,padSens:1,padMort:.12,padVibre:1,aides:1,aideVise:1};
/** The level where one waits for the prestige, and the points it takes. */
export const HAUT=55,TOUT=205200;
const blank=()=>({v:1,id:newId(),nom:'',clan:'',cree:Date.now(),xp:0,argent:1500,camos:['usine'],tenues:['ombre','sable','raid','louve'],tenue:'ombre',emblemes:['chevron'],embleme:'chevron',packs:[],montres:['service'],montre:'service',fonds:['base'],fond:'base',armes:{},classe:['M4A1','M9'],atouts:['leger','pillard','tenace'],spe:'medecin',passe:{xp:0,pris:[]},amis:[],jour:'',fait:{},pris:{},vitrine:[],prestige:0,gardees:[],attente:0,stats:{parties:0,victoires:0,kills:0,morts:0,temps:0,tirs:0,touches:0,tetes:0,vague:0,duels:0,top10:0},histoire:[],vu:{},rev:0,options:{...OPTIONS,touches:{}}});
const read=k=>{try{const t=localStorage.getItem(k);if(!t)return null;const i=t.indexOf('|'),d=t.slice(i+1);return sum(d)===t.slice(0,i)?JSON.parse(d):null}catch{return null}};
const NOMS={'CR-4': 'M4A1', 'VK-7': 'AK-47', 'SL-7': 'SCAR-L', 'AX-3': 'AUG A3', 'KP-9': 'MP5', 'UR-45': 'UMP45', 'VP-45': 'Vector', 'SG-12': 'M870', 'SA-12': 'M1014', 'MG-5': 'M249', 'P-9': 'M9', 'TK-50': 'Desert Eagle', 'RX-6': 'Magnum 357', 'BL-30': 'L96A1', 'LR-50': 'M2010', 'GT-7': 'Minigun', 'LG-6': 'MGL', 'RK-1': 'RPG'},VIEUX=new RegExp('"('+Object.keys(NOMS).join('|')+')"','g');
/** The weapons had other names before version 1.9: what was earned with them stays theirs. */
const noms=a=>JSON.parse(JSON.stringify(a).replace(VIEUX,(m,k)=>'"'+NOMS[k]+'"'));
/** Anything missing in an older account is filled in, nothing is thrown away. */
function whole(a){a=noms(a);const b=blank(),o={...b,...a};for(const k of['stats','passe','fait','pris','vu','armes'])o[k]={...b[k],...a[k]};o.options={...OPTIONS,...a.options,touches:{...a.options?.touches}};for(const k of['camos','tenues','emblemes','packs','montres','fonds'])o[k]=[...new Set([...b[k],...(a[k]??[])])];/* the clan is clean, the history keeps thirty matches */o.clan=clan(o.clan);o.histoire=(Array.isArray(o.histoire)?o.histoire:[]).slice(0,30);/* prestige: 0 to 10, absent before 1.9 */o.prestige=Math.min(10,Math.max(0,o.prestige|0));o.attente=Math.max(0,+o.attente||0);o.gardees=[...new Set((Array.isArray(o.gardees)?o.gardees:[]).filter(n=>typeof n==='string'))];return complete(o)}
export function account(){
let a=read(K)??read(K2),db=null,first=false,broken=false;
if(!a){a=blank();first=true;try{const p=JSON.parse(localStorage.getItem('cz_profil')??'null'),o=JSON.parse(localStorage.getItem('cz_options')??'null');if(p){a.xp=p.xp??0;a.jour=p.jour??'';a.fait=p.fait??{}}if(o)Object.assign(a.options,o);a.stats.vague=+(localStorage.getItem('cz_vague')??0)}catch{}}
a=whole(a);const listen=[];
// A third copy, in the browser's own database.
const store=(m,f)=>new Promise(ok=>{if(!db)return ok(null);try{const q=f(db.transaction('c',m).objectStore('c'));q.onsuccess=()=>ok(q.result);q.onerror=()=>ok(null)}catch{ok(null)}});
const ready=new Promise(ok=>{try{const q=indexedDB.open('combatzone',1);q.onupgradeneeded=()=>q.result.createObjectStore('c');q.onerror=()=>ok();q.onsuccess=async()=>{db=q.result;{/* browser storage full: the third copy may be the newest */const t=await store('readonly',s=>s.get('compte'));try{const b=t&&JSON.parse(t);if(b&&(first||b.id===a.id&&(b.rev??0)>(a.rev??0))){replace(b);first=false}}catch{}}ok()}}catch{ok()}setTimeout(ok,1500)});
let mirror=0;
/** Two pages open at once (an older version left open, for example): the one that played last wins, the other never writes over it. */
const other=()=>{const b=read(K);return b&&b.id===a.id&&(b.rev??0)>a.rev?b:null};
let dirty='';const look=()=>JSON.stringify({...a,rev:0});
addEventListener('storage',e=>{if(e.key!==K||!e.newValue)return;const b=other();if(b){replace(b);dirty=look();for(const f of listen)f(a)}else{const c=read(K);if(c&&c.id===a.id&&(c.rev??0)<a.rev)setTimeout(save,300)}});
try{navigator.storage?.persist?.()}catch{}
function save(leaving){if(leaving===true){if(other()||look()===dirty)return}range(a);a.rev=Math.max(a.rev,read(K)?.rev??0)+1;dirty=look();const d=JSON.stringify(a),t=sum(d)+'|'+d;try{const old=localStorage.getItem(K);if(old&&read(K))try{localStorage.setItem(K2,old)}catch{localStorage.removeItem(K2)}localStorage.setItem(K,t);broken=false}catch{broken=true}clearTimeout(mirror);mirror=setTimeout(()=>store('readwrite',s=>s.put(d,'compte')),300);for(const f of listen)f(a)}
/** Takes the place of the account, inside the same object: everybody keeps seeing it. */
function replace(b){/* saved by an older version, which knows nothing of the classes: they are kept */if(!b.classes&&a.classes&&b.id===a.id)b={...b,classes:a.classes,choix:a.choix};const w=whole(b),o=a.options;for(const k in a)delete a[k];Object.assign(a,w);a.options=Object.assign(o,w.options)}
dirty=look();addEventListener('pagehide',()=>save(true));addEventListener('visibilitychange',()=>{if(document.hidden)save(true)});
const code=()=>{range(a);const d=JSON.stringify(a);return'CZ1.'+sum(d)+'.'+btoa(unescape(encodeURIComponent(d)))};
function restore(t){try{const[p,h,b]=t.trim().split('.');if(p!=='CZ1')return false;const d=decodeURIComponent(escape(atob(b)));if(sum(d)!==h)return false;const o=JSON.parse(d);if(!/^CZ-/.test(o.id))return false;replace(o);save();return true}catch{return false}}
const need=n=>500+n*120,level=x=>{let n=1;while(x>=need(n)&&n<1000){x-=need(n);n++}return{n,x,m:need(n)}};
const wneed=n=>350+n*150,gun=n=>a.armes[n]??={xp:0,set:{},camo:'usine',kills:0},wlevel=n=>{let x=gun(n).xp,l=1;while(l<20&&x>=wneed(l)){x-=wneed(l);l++}return{n:l,x:l<20?x:1,m:l<20?wneed(l):1}};
const K3='cz_compte_prestige';/** Just before a prestige: the account as it is, put aside. avant(): takes it back. */
const copie=()=>{range(a);const d=JSON.stringify(a);for(let i=0;i<2;i++)try{localStorage.setItem(K3,sum(d)+'|'+d);return!!read(K3)}catch{try{localStorage.removeItem(K3)}catch{}}return false},avant=()=>{const b=read(K3);if(!b)return false;replace(b);save();return true};
return{copie,avant,/** All the levels ever won, those of the prestiges too. */carriere:()=>Math.max(a.plushaut??0,HAUT*a.prestige+level(a.xp).n),a,save,ready,code,restore,level:()=>{const l=level(a.xp);return l.n>=HAUT&&a.prestige<10?{n:HAUT,x:need(HAUT),m:need(HAUT)}:l},gun,wlevel,on:f=>listen.push(f),get broken(){return broken},get isNew(){return!a.nom}}}
