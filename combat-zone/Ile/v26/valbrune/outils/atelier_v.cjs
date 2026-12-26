// The workshop: one browser that stays open on the game, fed by a folder of sources. See ../LISEZMOI.md
// node atelier.cjs <folder with Ile/ and maybe f/> <port>
const http=require('http'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const S='/tmp/claude-0/s/676820219990/scratchpad',DON=S+'/v15/donnees',ESB=S+'/web/npm/node_modules/.bin/esbuild';
const DIR=path.resolve(process.argv[2]),PORT=+process.argv[3];module.paths.push(S+'/net/node_modules');
const{chromium}=require('playwright');
// ---------- Files ----------
const bundle=()=>execFileSync(ESB,[DIR+'/Ile/jeu.js','--bundle','--format=iife','--charset=utf8','--log-level=warning'],{env:{...process.env,NODE_PATH:`${S}/view/node_modules:${S}/net/node_modules`},maxBuffer:1e8}).toString().replace(/Math\.max\(4, ?x \* ?scale\)/,m=>process.env.PLEIN?m:(console.log('petites images'),'Math.max(4,x*scale*'+(process.env.FIN||.05)+')')).replace(/(\w+)\.debug\.checkShaderErrors ?=/,(m,g)=>process.env.AVEUGLE?(console.log('aveugle'),`CZ_AVEUGLE(${g});${m}`):m);
const own=()=>fs.existsSync(DIR+'/f')?fs.readdirSync(DIR+'/f'):[];
const LOAD=`window.FICHIERS={};(async()=>{const B=/beau/.test(location.search)?'?beau':'',L=await(await fetch('/liste.json')).json();let i=0;await Promise.all(Array.from({length:12},async()=>{while(i<L.length){const n=L[i++];FICHIERS[n]=new Uint8Array(await(await fetch('/f/'+encodeURIComponent(n)+B)).arrayBuffer())}}));window.LUS=new Set;window.FICHIERS=new Proxy(window.FICHIERS,{get(o,k){if(typeof k==='string')LUS.add(k);return o[k]}});const s=document.createElement('script');s.src='/jeu.js';document.body.append(s)})()`;
const page0=()=>{const h=fs.readFileSync(DIR+'/Ile/page.html','utf8').replace('LANCEMENT','data:,'),[a,b]=h.split('/*FICHIERS*/'),[mid,tail]=b.split('/*JEU*/');return a.replace('window.FICHIERS={};',()=>LOAD)+mid.replace('</script><script>','</script>')+tail.replace('</script>','')};
let relais=0;
http.createServer(async(q,r)=>{const u=new URL(q.url,'http://x');try{
 if(q.method==='GET'&&u.pathname==='/')return r.setHeader('content-type','text/html;charset=utf-8'),r.end(page0().replace('<script>',(u.search?'':'<script>window.CZ_RAPIDE=1</script>')+(process.env.AVEUGLE?`<script>window.CZ_AVEUGLE=g=>{for(const k of['render','compile','initTexture','copyTextureToTexture','copyFramebufferToTexture','readRenderTargetPixels','clear','renderBufferDirect'])g[k]=()=>{};g.compileAsync=async()=>{}}</script>`:'')+(relais?`<script>window.CZ_RELAIS={host:'127.0.0.1',port:${relais},path:'/',secure:false}</script>`:'')+'<script>'));
 if(u.pathname==='/jeu.js')return r.setHeader('content-type','text/javascript;charset=utf-8'),r.end(bundle());
 if(u.pathname==='/liste.json')return r.end(JSON.stringify([...new Set([...fs.readdirSync(DON+'/petit'),...own()])]));
 if(u.pathname.startsWith('/f/')){const n=path.basename(decodeURIComponent(u.pathname.slice(3))),L=[DIR+'/f/'+n,DON+(u.search?'/beau/':'/petit/')+n];const f=L.find(f=>fs.existsSync(f));if(!f){r.statusCode=404;return r.end()}return fs.createReadStream(f).pipe(r)}
 if(q.method==='POST'){let b='';for await(const c of q)b+=c;const o=JSON.parse(b);r.setHeader('content-type','text/plain;charset=utf-8');return r.end(await faire(o))}
 r.statusCode=404;r.end()}catch(e){r.statusCode=500;r.end('ECHEC '+(e.stderr?.toString()||e.message||e).slice(0,3000))}}).listen(PORT,'127.0.0.1');
// ---------- The browser ----------
let nav=null;const P={},E={};
const HELP=()=>{cz.manual=true;cz.free=true;if(!cz.C.a.nom){cz.C.a.nom='Testeur';cz.C.save();cz.MENU.draw()}cz.setQuality(0);window.R_=cz.composer.render;window.Q_=cz.gl.render;window.N_=9000;
 /** calm(1): nothing is really drawn (fast). */
 window.calm=q=>{cz.composer.render=q?()=>{}:R_;cz.gl.render=q?()=>{}:Q_};calm(1);
 /** Advances the match by s seconds. dessin: the drawing part runs too (needed by what depends on the camera). */
 window.go=(s,f=30,dessin=true)=>{for(let i=0;i<s*f;i++){cz.tick(1/f);if(dessin&&i%6===0)cz.draw(1/60,N_+=33)}};
 window.R=(a,b)=>a+Math.random()*(b-a);
 window.sol=(x,z,y=40)=>cz.W.under(x,y,z,y+20);
 /** Nobody left, the round stopped. */
 window.vide=()=>{const A=cz.AI,V=cz.BR.SV.V;for(let i=A.actors.length;i--;)if(!A.actors[i].remote)A.actors.splice(i,1);Object.assign(V,{wait:9e9,left:0,boss:0,heli:0,dogs0:0})}};
async function ouvre(n,{beau,w=1280,h=720,ile=2,extra}={}){nav??=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio','--disable-features=WebRtcHideLocalIpsWithMdns']});
 if(P[n]){await P[n].context().close().catch(()=>{});delete P[n]}const x=await nav.newContext({viewport:{width:w,height:h}});await x.addInitScript(i=>{try{if(!sessionStorage.deja){sessionStorage.deja=1;localStorage.cz_ile=String(i)}}catch{}},ile);if(+process.env.REDUIT>1)await x.addInitScript(R=>{const G=WebGL2RenderingContext.prototype,st=G.texStorage2D,cs=G.compressedTexSubImage2D,b0=G.bindTexture,gm=G.generateMipmap,C=f=>f>=0x83F0&&f<=0x83F3||f>=0x8C4C&&f<=0x8C4F||f>=0x8E8C&&f<=0x8E8F||f>=0x9270&&f<=0x9279||f>=0x93B0&&f<=0x93DF,cour=new Map,petit=new WeakSet;window.REDUITES=0;G.bindTexture=function(t,x){cour.set(t,x);return b0.call(this,t,x)};
 G.texStorage2D=function(t,l,f,w,h){const x=cour.get(t);if(l>2&&w*h>65536&&t===3553&&C(f)){const W=Math.max(4,w/R|0),H=Math.max(4,h/R|0);petit.add(x);x.saut=Math.round(Math.log2(w/W));REDUITES++;return st.call(this,t,l-x.saut,f,W,H)}return st.call(this,t,l,f,w,h)};
 G.compressedTexSubImage2D=function(...a){const x=cour.get(a[0]);if(x&&petit.has(x)){if(a[1]<x.saut)return;a[1]-=x.saut}return cs.apply(this,a)};G.generateMipmap=function(t){if(petit.has(cour.get(t)))return;return gm.call(this,t)}},+process.env.REDUIT);const p=await x.newPage();E[n]=[];p.on('pageerror',e=>E[n].length<30&&E[n].push(e.message+' | '+(e.stack||'').split('\n').slice(1,6).map(s=>s.trim().replace(/http:\/\/[^)]*jeu\.js/,'jeu.js')).join(' < ')));p.on('console',m=>m.type()==='error'&&E[n].length<30&&E[n].push('CONSOLE '+m.text().slice(0,300)));
 await p.goto(`http://127.0.0.1:${PORT}/${beau?'?beau':''}#test`);await p.waitForFunction(()=>window.cz?.ready||/^Erreur/.test(document.getElementById('texte')?.textContent??''),null,{timeout:+(process.env.DELAI??240000)}).catch(async e=>{throw Error('PAS PRÊTE '+(await p.evaluate(()=>document.getElementById('texte')?.textContent).catch(()=>'?'))+' || '+E[n].slice(0,5).join(' || '))});{const e=await p.evaluate(()=>window.cz?.ready?'':document.getElementById('texte').textContent);if(e){await x.close();throw Error('NE DÉMARRE PAS : '+e+'  ||  '+E[n].slice(0,3).join(' || '))}}await p.evaluate(HELP);P[n]=p;p.beau=beau;return p}
const errs=n=>{const L=E[n]??[];E[n]=[];return L.length?`\nERREURS ${L.length}\n`+[...new Set(L)].slice(0,8).join('\n'):'\nERREURS 0'};
async function joue(p,mode,carte){if(!mode||mode==='rien')return;await p.evaluate(([m,k])=>{calm(0);cz.begin(m,undefined,k||undefined)},[mode,carte]);await p.waitForFunction(()=>(cz.BR.G.on||cz.mode==='sol')&&document.getElementById('charge').style.display==='none',null,{timeout:120000});await p.evaluate(()=>{calm(1);cz.show(true)})}
const limite=(p,s)=>Promise.race([p,new Promise((_,n)=>setTimeout(()=>n(Error(`TROP LONG (${s} s) : la page est peut-être bloquée, relance avec « neuf »`)),s*1000))]);
async function photo(p,f,o={}){await p.evaluate(o=>{if(cz.BR.G.on&&!o.menu)cz.show(true);for(let i=0;i<8;i++)cz.draw(1/60,N_+=33);if(o.vue){const[x,y,z,a,b,c,fov=60]=o.vue,k=cz.camera,fg=cz.scene.fog,d0=fg.density,l0=cz.W.loin;if(o.clair){fg.density=.0006;cz.W.loin=1e9}k.position.set(x,y,z);k.fov=fov;k.updateProjectionMatrix();k.lookAt(a,b,c);k.updateMatrixWorld();cz.lens.visible=false;cz.scene.userData.dome.position.copy(k.position);cz.W.eye.value.copy(k.position);cz.W.choose(k);cz.AI.draw(k,null,1);calm(0);cz.composer.render();calm(1);cz.lens.visible=true;fg.density=d0;cz.W.loin=l0}else{calm(0);cz.draw(1/60,N_+=33);calm(1)}document.body.style.setProperty('--x','0');document.getElementById('ath').style.visibility=o.sansath||o.vue?'hidden':''},o);await p.screenshot({path:f,type:'jpeg',quality:o.q??86,timeout:120000});await p.evaluate(()=>{document.getElementById('ath').style.visibility=''})}
async function faire(o){const n=o.page??'a';
 if(o.a==='neuf'){const t=Date.now(),p=await ouvre(n,o);await joue(p,o.mode,o.carte);return`page ${n} prête en ${((Date.now()-t)/1000).toFixed(0)} s`+errs(n)}
 if(o.a==='jouer'){await joue(P[n],o.mode,o.carte);return'joue'+errs(n)}
 if(o.a==='relais'){if(!relais){relais=PORT+1;const{PeerServer}=require('peer');PeerServer({port:relais,path:'/',host:'127.0.0.1'})}return'relais '+relais+' : les pages ouvertes APRÈS l’utilisent'}
 if(o.a==='ferme'){await P[n]?.context().close();delete P[n];return'fermée'}
 if(o.a==='pages')return Object.keys(P).join(' ')||'aucune';
 if(!P[n])throw Error('pas de page « '+n+' » : commence par « neuf »');
 if(o.a==='run'){let r;try{r=await limite(P[n].evaluate(([t,a])=>new(Object.getPrototypeOf(async()=>{}).constructor)('A',t)(a),[o.code,o.args??null]),o.s??170)}catch(e){r='RATE '+e.message.slice(0,1800)}if(o.photo)await photo(P[n],o.photo,o);return(typeof r==='string'?r:JSON.stringify(r,null,1)??'rien').slice(0,16000)+errs(n)}
 if(o.a==='photo'){await photo(P[n],o.photo,o);return'photo '+o.photo+errs(n)}
 if(o.a==='plan'){const u=await P[n].evaluate(()=>cz.small?.toDataURL('image/jpeg',.88)??'');if(!u)return'pas de petite map';fs.writeFileSync(o.photo,Buffer.from(u.split(',')[1],'base64'));return'plan '+o.photo}
 if(o.a==='ecran'){await P[n].screenshot({path:o.photo,type:'jpeg',quality:86,timeout:120000});return'écran '+o.photo}
 if(o.a==='script'){/* node side: several pages at once */const f=new(Object.getPrototypeOf(async()=>{}).constructor)('P','photo','ouvre','joue','errs','HELP','nav',o.code);const r=await limite(f(P,photo,ouvre,joue,errs,HELP,nav),o.s??280);return(typeof r==='string'?r:JSON.stringify(r,null,1)??'rien').slice(0,16000)+Object.keys(P).map(k=>'\n['+k+']'+errs(k)).join('')}
 throw Error('commande inconnue')}
process.on('SIGTERM',async()=>{await nav?.close();process.exit(0)});process.on('unhandledRejection',e=>console.log('REJET',e?.message));console.log('atelier',DIR,PORT);
