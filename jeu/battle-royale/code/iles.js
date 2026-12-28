// The two great maps of the Battle Royale: which one this page has built, and how one goes to the other (the page loads again).
// Each file of the island has a brother with _2. The one that is chosen takes the plain names, before anybody reads them.
import {M2,CHOIX,ICI,SOL2,prend} from './m2j_base.js';import {STYLE2} from './m2j_choix.js';
const F=window.FICHIERS,SET=['hauteur.bin','sol.webp','ombre.webp','carte.webp','placements.json','portes.json','butin.json'],two=n=>n.replace('.','_2.'),mem=(k,v)=>{try{if(v===undefined)return localStorage[k];localStorage[k]=v}catch{}};
/** One map only since the 1.8: the valley. Everything that offered the choice is asleep (true wakes it up again, with the files of the island). */
export const DEUX=false;
/** « Au hasard »: the map is drawn for each match; a page that has just been opened has already drawn its own. */
export const hasard=v=>{if(v!==undefined){mem('cz_hasard',v?'1':'0');if(v)deja=1}return DEUX&&mem('cz_hasard')==='1'};
if(hasard()&&!(()=>{try{return sessionStorage.cz_retour}catch{}})())mem('cz_ile',Math.random()<.5?'1':'2');
let deja=0;
/** Before a match: the other map if the dice say so, else 0. */
export const autre=()=>hasard()&&deja++&&Math.random()<.5?3-ILE:0;
/** 1: the island, 2: the valley. */
export const ILE=M2||F[two('hauteur.bin')]?2:1;
if(ILE===2)for(const n of SET)if(F[two(n)])[F[n],F[two(n)]]=[F[two(n)],F[n]];prend();
export const ILES={1:{t:'L’Île',s:'La mer tout autour, dix villages, un train',im:'ile_1.webp'},3:{t:'Montambre 2',s:'Quinze quartiers, un train, des tyroliennes',im:'m2_plan.webp'},2:{t:'Montambre',s:'Montagnes enneigées, lac, barrage et port',im:'ile_2.webp'}};
/** The name, in the files, of what belongs to an island. */
export const fichier=(n,i)=>i===ILE?n:two(n);
/** Heights kept in hauteur.bin, slope where feet slip, edge one does not pass, height of the plane, of the wall of the zone, where the training begins. */
export const SOL=M2?SOL2:ILE===2?{bas:-16,haut:144,pente:1.32,bord:434,ciel:196,mur:178,cime:140,depart:[147,-84,.6],biais:.16,ombre:{left:-462,right:462,top:452,bottom:-352}}:{bas:-9,haut:45,pente:4,bord:0,ciel:165,mur:95,cime:60,depart:[30,-61,3.1],biais:.09,ombre:{left:-462,right:462,top:345,bottom:-345}};
/** The air of the second map (the words of the table AIRS, air.js): a clear golden morning of October, some mist left on the water, the snow in the sun. */
export const AIR2={image:'jour',cap:[.66,.50,.56],soleil:[1,.77,.50],force:6.8,lum:1.75,teinte:[1.10,1.04,.94],eclat:1.28,brume:[.44,.54,.68],chaud:[.66,.46,.25],dens:.00088,base:1,fonte:.024,rase:.72,haut:[-.02,.12,.90],sous:[.15,.14,.10],rais:.5,plancher:[.070,.076,.088],film:{expo:1.30,ct:.20,sat:1.13,froid:[-.006,.001,.013],chaud:[1.04,1,.93]}};
/** Shared by the shaders: 1 on the ground of the second map, whose shadows also say (green, blue) where the dead leaves and the snow lie. */
export const uMonts={value:ILE===2?1:0};
/** The files of the other one are not needed any more. */
export function oublie(){for(const n of SET)if(n!=='carte.webp'){F[two(n)]?.remove?.();delete F[two(n)]}}
/** What the bots must know of the second map: posts and piers one by one (not the great box around them), steps nobody climbs, and what is cut off becomes a wall. */
export function sentiers(W,body,mur,bar,N,X,Z,ix){const q=body.clone(),f=new Float32Array(N*N),m=new Int32Array(N*N).fill(-1),L=new Int32Array(N*N);q.radius=.3;for(let i=0;i<N*N;i++)f[i]=W.floor(X(i),Z(i),200);
 for(const e of W.solids)if(/^(digue|barrage_m|viaduc|halle_peage|grue_quai|jetee|tuyaux_haut|pylone|mat_tyro)/.test(e.n))for(let x=e.x-e.r;x<=e.x+e.r;x+=1.9)for(let z=e.z-e.r;z<=e.z+e.r;z+=1.9){const i=ix(x,z);if(mur[i])continue;q.start.set(X(i),f[i]+.62,Z(i));q.end.set(X(i),f[i]+1.4,Z(i));if(W.touch(q))mur[i]=1}
 for(let i=0;i<N*N;i++){if(i%N<N-1&&Math.abs(f[i]-f[i+1])>2.4)bar[i]|=1;if(i+N<N*N&&Math.abs(f[i]-f[i+N])>2.4)bar[i]|=2}
 let best=-1,most=0;for(let i=0;i<N*N;i++){if(mur[i]||m[i]>=0)continue;let n=0,k=0;L[n++]=i;m[i]=i;while(k<n){const q=L[k++],c=q%N,go=(j,b)=>{if(!b&&!mur[j]&&m[j]<0){m[j]=i;L[n++]=j}};if(c<N-1)go(q+1,bar[q]&1);if(c)go(q-1,bar[q-1]&1);if(q+N<N*N)go(q+N,bar[q]&2);if(q>=N)go(q-N,bar[q-N]&2)}if(n>most){most=n;best=i}}
 for(let i=0;i<N*N;i++){m[i]=m[i]===best?1:0;if(!m[i])mur[i]=1}return m}
const $=i=>document.getElementById(i);
/** Loads the page again on the other map, behind the film, and comes back to the same place: ou = a page of the menu, code = a room of friends, lance = the match that must start by itself. */
export function va(i,{ou='br',code='',hote='',lance=''}={}){if(!DEUX&&!CHOIX&&i!==3)return;mem('cz_ile',String(i));if(i===3)try{sessionStorage.cz_m2='1'}catch{}try{sessionStorage.cz_retour=JSON.stringify({ou,hote,code,lance})}catch{}const e=$('charge');if(e){$('texte').textContent=ILES[i].t+' : on charge la carte…';$('barre').style.width='4%';e.style.background='';e.style.display='flex'}
 // The mark of a crash: this time the page goes away on purpose.
 try{delete localStorage.cz_ouvert}catch{}setTimeout(()=>{if(window.cz)window.cz.free=true;if(code)location.hash='ami='+code;else if(/ami=/.test(location.hash))history.replaceState(null,'',location.pathname+location.search);location.reload()},420)}
/** What the page had promised before it loaded again: {ou, hote, code, lance}, once. */
export function retour(){try{const r=JSON.parse(sessionStorage.cz_retour??'null');delete sessionStorage.cz_retour;if(r?.lance)deja=1;return r}catch{return null}}
/** The two big pictures of the page « Battle Royale », and the die. */
export const choix=(url,salle)=>{if(!DEUX)return'';const h=hasard();return`<div class="iles${h?' de':''}"><h4>${salle?'La map de l’hôte compte pour tous':h?'Tirée au sort à chaque partie':'Choisis ta map'}</h4><button class="sort${h?' ici':''}" data-ile="0"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="4" fill="none" stroke="currentColor" stroke-width="2"/>${[[8,8],[16,8],[12,12],[8,16],[16,16]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="1.7" fill="currentColor"/>`).join('')}</svg>Au hasard</button>${[1,2].map(i=>`<button data-ile="${i}" class="${i===ILE&&!h?'ici':''}" style="background-image:url(${url(F[ILES[i].im]?ILES[i].im:fichier('carte.webp',i))})"><span><b>${ILES[i].t}</b><small>${ILES[i].s}</small></span>${i===ILE&&!h?'<em>EN PLACE</em>':''}</button>`).join('')}</div>`};
export const STYLE=STYLE2+`#menu .iles{position:absolute;left:var(--m);bottom:262u;display:flex;flex-wrap:wrap;gap:10u;width:800u}#menu .iles h4{width:100%;margin:0 0 2u}#menu .iles button{position:relative;width:390u;height:212u;border:1px solid var(--li);background:center/cover}#menu .iles button:after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(6,8,9,.92),rgba(6,8,9,0) 62%)}#menu .iles button:hover{border-color:#fff}#menu .iles .ici{box-shadow:0 6u var(--ac)}#menu .iles span{position:absolute;z-index:1;left:18u;right:14u;bottom:12u;text-align:left}#menu .iles b{display:block;font-weight:700;font-size:42u;line-height:1;text-transform:uppercase}#menu .iles .sort{position:absolute;right:10u;top:-9u;display:flex;align-items:center;gap:8u;width:auto;height:33u;padding:0 14u;background:rgba(10,13,15,.72);font:700 18u/1 var(--titre,inherit);text-transform:uppercase;letter-spacing:.03em;color:#e8ecec}#menu .iles .sort:after{display:none}#menu .iles .sort svg{width:21u;height:21u}#menu .iles .sort.ici{background:var(--ac);color:var(--acn);box-shadow:none;border-color:var(--ac)}#menu .iles small{display:block;margin-top:5u;font:500 17u/1.25 var(--texte);color:#d3d9d9}#menu .iles em{position:absolute;z-index:1;right:0;top:0;padding:4u 12u;background:var(--ac);color:var(--acn);font-style:normal;font-weight:700;font-size:16u;letter-spacing:.05em}
@media(max-height:480px){#menu .iles{bottom:136u;width:520u}#menu .iles h4{display:none}#menu .iles .sort{top:-38u;right:auto;left:0}#menu .iles button{width:252u;height:112u}#menu .iles b{font-size:29u}#menu .iles small{display:none}}`;
