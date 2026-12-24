"""Builds corr.json: the small hooks in the files of the 1.9.1. Each old text is found exactly once in Tout with the earlier changes applied; then the changes of the workshop « manche » are tried after them."""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); L = [
# ---------- cartes.js: eight lines more ----------
["cartes.js", "import {PLUS,PEU,MULTI} from './decor_liste.js';", "import {PLUS,PEU,MULTI} from './decor_liste.js';\nimport {ESC} from './liste_esc.js';"],
["cartes.js", "BUS,VILLE];", "BUS,VILLE,...ESC];"],
["cartes.js", "e<(nat?2.500:w+3)", "e<(nat?K.recul??2.500:w+3)"],
["cartes.js", "for(const[k,m]of[...K.semis,...!A.valise?[]:", "for(const[k,m]of[...K.semis,...!A.valise||K.esc?[]:"],
# ---------- monde.js ----------
["monde.js", "import {plan} from './cartes.js';", "import {plan} from './cartes.js';\nimport {fiche,pose} from './lieux_esc.js';"],
["monde.js", "/^plus_\\w+\\.json$/", "/^plus_(?!esc_)\\w+\\.json$/"],
["monde.js", "export const bytes=n=>{", "export const bytes=n=>{/* a place of two against two is read each time one goes there */if(/^plus_esc_/.test(n)&&F[n]&&!F[n].attend&&typeof F[n]!=='string')return F[n].nodeType?window.CZ_B(F[n].textContent,+F[n].dataset.n):F[n];"],
["monde.js", "const tex=(n,color,o={})=>cache[n+(color?1:0)]??=(async()=>{", "/* o.libre: whoever asks gives it back himself, and the file stays */const tex=(n,color,o={})=>(o.libre?{}:cache)[n+(color?1:0)]??=(async()=>{"],
["monde.js", "if(!/^(carte|menu)/.test(n))forget(n);const wrap=", "if(!o.libre&&!/^(carte|menu)/.test(n))forget(n);const wrap="],
["monde.js", "if(e.o.rayIntersect(sr,L*m,true))return false", "if((e.v??e.o).rayIntersect(sr,L*m,true))return false"],
["monde.js", "const SLABS={beton:", "/** The floor under somebody in a place with several of them (the ground of the game lies far below). */\nconst etage=(x,z,y=(here.K.y0??5)+2)=>{dr.origin.set(x,y,z);const h=shot(dr,14,null,true),g=terrain(x,z);return h&&h.normal.y>.2?Math.max(g,y-h.distance):g};\nconst SLABS={beton:"],
["avant.js", "filter(n=>!/\\.(mp3|glb)$/.test(n))", "filter(n=>!/\\.(mp3|glb)$|^(plus_)?esc/.test(n))"],
["monde.js", "const m=plan(id,A,json('portes.json'));", "if(F[`plus_esc_${id}.json`])await la([`plus_esc_${id}.json`,`plus_esc_${id}.bin`]);fiche(id,json);const m=plan(id,A,json('portes.json'));"],
["monde.js", " await relief(3,11);{", " if(!m.K.nu)await relief(3,11);{"],
["monde.js", "here=m;return m}", "if(m.K.esc)await pose(m,{json,bytes,tex,souffle,extra,solids,grid,CELL,A,phone:phone||LEGER});here=m;return m}"],
["monde.js", "const h=shot(dr,max,skip,true);return h&&h.normal.y>.2?Math.max(g,y-h.distance):g}", "const h=shot(dr,max,skip,true);let r=h&&h.normal.y>.2?Math.max(g,y-h.distance):g;/* a crack between two slabs is not a hole */if(here?.K?.esc&&r<y-1.3)for(const[a,b]of FENTE){dr.origin.set(x+a,y,z+b);const q=shot(dr,max,skip,true);if(q&&q.normal.y>.2)r=Math.max(r,y-q.distance)}return r}\nconst FENTE=[[.13,.05],[-.13,-.05],[.05,-.13],[-.05,.13]];"],
["monde.js", "terrain,floor,under,", "terrain,floor:(x,z,y)=>here?.K?.esc?etage(x,z,y):floor(x,z,y),under,"],
# ---------- ia.js: several floors ----------
["ia.js", "import {cerveaux} from './cerveaux.js';", "import {cerveaux} from './cerveaux.js';\nimport {etages} from './nav_esc.js';"],
["ia.js", "let N=448,CS=2,O=448,isle=null,", "let ETG=null/* the places with several floors: nav_esc.js */,N=448,CS=2,O=448,isle=null,"],
["ia.js", "ix=(x,z)=>clamp(Math.floor((z+O)/CS),0,N-1)*N+clamp(Math.floor((x+O)/CS),0,N-1),X=i=>((i%N)+.5)*CS-O,Z=i=>((i/N|0)+.5)*CS-O;", "ix0=(x,z)=>clamp(Math.floor((z+O)/CS),0,N-1)*N+clamp(Math.floor((x+O)/CS),0,N-1),ix=(x,z,y)=>ETG?ETG.ix(x,z,y):ix0(x,z),/* for one who steps aside: only his own floor */ixl=(x,z)=>ETG?ETG.ixl(x,z):ix0(x,z),X=i=>((i%N)+.5)*CS-O,Z=i=>((i/N|0)%N+.5)*CS-O;"],
["ia.js", "const free=i=>i>=0&&i<N*N&&!wall[i];", "const free=i=>i>=0&&i<(ETG?ETG.T:N*N)&&!wall[i];"],
["ia.js", "function nearFree(x,z){const i=ix(x,z);", "function nearFree(x,z){if(ETG)return ETG.pres(x,z);const i=ix(x,z);"],
["ia.js", "function survey(m){pain.fill(0);bar.fill(0);", "function survey(m){ETG=null;pain.fill(0);bar.fill(0);if(m?.K.esc){isle??=wall.slice();CS=.35;N=160;O=28;main=null;ETG=etages({W,body,m,N,CS,O,wall,pain});return ETG.tous.length}"],
["ia.js", "const line=(a,b)=>{const x0=a%N", "const line=(a,b)=>{if(ETG)return ETG.line(a,b);const x0=a%N"],
["ia.js", "function way(x0,z0,x1,z1,most=14000,a){", "function way(x0,z0,x1,z1,most=14000,a){if(ETG)return ETG.way(x0,z0,x1,z1,most,a,()=>[player,...actors]);"],
["ia.js", "const a=asks.shift();a.asked=false;", "const a=asks.shift();a.asked=false;if(ETG)ETG.S.Y=a.y;"],
["ia.js", "if(!P||P.length<2||Math.abs(w)<.3)return;", "if(ETG||!P||P.length<2||Math.abs(w)<.3)return;"],
["ia.js", "line(ix(a.x,a.z),ix(n[0],n[1])))a.pi++}", "line(ix(a.x,a.z),ix(n[0],n[1],n[2])))a.pi++}"],
["ia.js", "a.pi===a.path.length-1?.6:1.3))return false;", "a.pi===a.path.length-1?.6:ETG?.5:1.3))return false;"],
["ia.js", "const j=ix(a.x+a.wx*.8,a.z+a.wz*.8);if(wall[j])", "const j=ixl(a.x+a.wx*.8,a.z+a.wz*.8);if(wall[j])"],
["ia.js", "wall[ix(a.x+px*.5,a.z+pz*.5)]", "wall[ixl(a.x+px*.5,a.z+pz*.5)]"],
["ia.js", "const a=actors[i];if(!a)continue;try{if(!a.alive&&a.remote)", "const a=actors[i];if(!a)continue;if(ETG)ETG.S.Y=a.y;try{if(!a.alive&&a.remote)"],
["ia.js", "}catch(e){faute(a,e)}}\n  near2()}", "}catch(e){faute(a,e)}}\n  if(ETG)ETG.S.Y=ETG.y0;near2()}"],
["ia.js", "humains({S,W,ST,wall,ix,X,Z,", "humains({S,W,ST,wall,ix:ixl,X,Z,"],
["ia.js", "const g=flotte(a,near?W.under(a.x,a.y+.95,a.z,2.6):W.floor(a.x,a.z,a.y+1));", "let g=flotte(a,near?W.under(a.x,a.y+.95,a.z,2.6):W.floor(a.x,a.z,a.y+1));/* nothing but the void there: one step back, for a bot never falls from a train or a roof */if(ETG){if(g<ETG.bas){if(a.e_x!==undefined){a.x=a.e_x;a.z=a.e_z;a.vx=a.vz=0;a.bumped=1;g=W.under(a.x,a.y+.95,a.z,3.6);const j=ETG.pres(a.x,a.z,a.y),u=X(j)-a.x,w=Z(j)-a.z,l=Math.hypot(u,w);if(j>=0&&l>.04)a.slip={x:u/l,z:w/l,t:.22}}}else{a.e_x=a.x;a.e_z=a.z}}"],
["ia.js", "return{C,vol:()=>", "return{get ETG(){return ETG},C,vol:()=>"],
# ---------- modes.js ----------
["modes.js", "function survey(){cells=[];", "function survey(){cells=[];if(AI.ETG){cells=AI.ETG.cases();return}"],
["modes.js", "y:W.floor(p.x,p.z,20)", "y:p.y??W.floor(p.x,p.z,20)"],
["modes.js", "const under=p=>W.under(", "const under=p=>AI.ETG?W.under(p.x,AI.ETG.haut(p.x,p.z,p.y)+.9,p.z,2):W.under("],
["modes.js", " // Nobody leaves the map.\n if(!G.dead", " if(K().K.esc){garde(dt);gouffre()}\n // Nobody leaves the map.\n if(!G.dead"],
["modes.js", "// ---------- Each moment ----------\n", "// ---------- Each moment ----------\n/** In these small places the limit must not push anybody through a thing that stands against it (he would be shut in), nor the corner of a slab throw him under the floor: he stays where he was. bon: the last place where he stood well. */\nconst SUR={x:0,y:0,z:0,v:0,h:0,ok:0,q:null,bon:null,k:null,c:0,ax:0,az:0};function garde(dt){const p=body.start,k=K();if(SUR.k!==k){SUR.k=k;SUR.bon=null;SUR.ok=0}if(c.mode!=='sol'||G.dead||!(dt>0)){SUR.ok=0;return}const va=(x,y,z)=>{const h=body.end.y-p.y;body.start.set(x,y,z);body.end.set(x,y+h,z)};if(SUR.ok&&Math.hypot(p.x-SUR.x,p.z-SUR.z)<1.5){const bas=SUR.y-p.y,loin=Math.hypot(p.x-SUR.x,p.z-SUR.z);if(bas>Math.max(0,-SUR.v)*dt+16*dt*dt+.45&&bas<4||/* through a thin wall in one picture */SUR.h>3&&loin>Math.min(SUR.h,11)*dt+.3){/* in the air he goes on falling, straight down */const n=SUR.n=(SUR.n??0)+1;va(SUR.x,Math.max(Math.min(SUR.y,W.under(SUR.x,SUR.y+.1,SUR.z,1.4)+.285),SUR.y-Math.max(-SUR.v*dt,Math.min(.3,16*dt*dt*n))),SUR.z);V.rat=(V.rat??0)+1}else{SUR.n=0;const f=k.edge,x=p.x,z=p.z,d=f(x,z)+.55;if(d>0){const gx=f(x+.2,z)-f(x-.2,z),gz=f(x,z+.2)-f(x,z-.2),l=Math.hypot(gx,gz)||1,q=SUR.q??=body.clone(),X=x-gx/l*d,Z=z-gz/l*d;q.radius=.24;q.start.set(X,p.y+.08,Z);q.end.set(X,body.end.y,Z);if(W.touch(q)){va(SUR.x,p.y,SUR.z);V.ret=(V.ret??0)+1}}}}else SUR.v=0;SUR.h=SUR.ok?Math.hypot(p.x-SUR.x,p.z-SUR.z)/dt:0;SUR.v=SUR.ok?(p.y-SUR.y)/dt:0;SUR.x=p.x;SUR.y=p.y;SUR.z=p.z;SUR.ok=1;const E=AI.ETG,y=AI.player.y;if(E){const j=E.ix(p.x,p.z,y);if(!AI.wall[j]&&Math.abs(E.H[j]-y)<.3){SUR.bon=[AI.X(j),E.H[j]+.04,AI.Z(j)];SUR.c=0;SUR.ax=p.x;SUR.az=p.z}else if(Math.hypot(p.x-SUR.ax,p.z-SUR.az)>9){SUR.c=0;SUR.ax=p.x;SUR.az=p.z}else if(SUR.h>1&&(SUR.c+=dt)>2.5){/* shut in a thing that is hollow: he walks and sees no floor of the place round him */SUR.c=0;const a=v3(p.x,p.y+1.1,p.z),b=v3(),L=E.tous.filter(i=>Math.abs(AI.X(i)-p.x)<5&&Math.abs(AI.Z(i)-p.z)<5);let vu=!L.length&&k.vide!==undefined;for(let i=0;i<70&&!vu&&L.length;i++){const q=L[Math.random()*L.length|0];vu=W.sight(a,b.set(AI.X(q),E.H[q]+1.3,AI.Z(q)))}if(!vu&&SUR.bon){V.sorti=(V.sorti??0)+1;c.stand(...SUR.bon,c.yaw);SUR.ok=0}}}}\n/** The void beside a train or between two roofs: whoever falls in it is out of the round. Elsewhere one who would have slipped through the floor is put back at the start. */\nfunction gouffre(){const k=K().K,y0=k.y0??5,v=k.vide,f=AI.player.y;if(v!==undefined){if(!G.dead&&f<y0+v)c.hurt(999,k.tombe,true);for(const a of AI.actors)if(a.alive&&!a.remote&&!a.puppet&&a.y<y0+v){AI.S.cause='chute';AI.kill(a,null);AI.S.cause='';V.chutes=(V.chutes??0)+1}}else{if(!G.dead&&f<y0-3.13&&c.mode==='sol'){V.trous=(V.trous??0)+1;c.stand(...(SUR.bon??[k.A[0],y0+.05,-k.A[1]]),c.yaw)}for(const a of AI.actors)if(a.alive&&!a.remote&&!a.puppet&&a.y<y0-3.13){const j=AI.ETG.pres(a.x,a.z,y0);V.trousB=(V.trousB??0)+1;if(j>=0){a.x=AI.X(j);a.z=AI.Z(j);a.y=a.sol=AI.ETG.H[j];a.vy=0;a.path=null}}}}\n"],
# ---------- modes_plus.js ----------
["modes_plus.js", "return L.filter(k=>q==='toutes'||!!k.mini===(q==='mini'))};", "if(m==='esc'||m==='tournoi'){const E=L.filter(k=>k.esc);if(E.length)return E}return L.filter(k=>!k.esc&&(q==='toutes'||!!k.mini===(q==='mini')))};"],
["modes_plus.js", "mini=!!W.here?.K.mini;", "mini=!!(W.here?.K.mini||W.here?.K.esc);"],
["modes_plus.js", "b:[k.B[0],-k.B[1]],r:[0,0]}}", "b:[k.B[0],-k.B[1]],r:k.drapeau?[k.drapeau[0],-k.drapeau[1]]:[0,0]}}"],
["modes_plus.js", "function viseDuel(a){const q=S.anneau;if(q){", "function viseDuel(a){const q=S.anneau;if(AI.ETG)AI.ETG.S.but=q;if(q){"],
# ---------- jeu.js ----------
["jeu.js", "import {cartesDe,CONSIGNES} from './modes_plus.js';", "import {cartesDe,CONSIGNES} from './modes_plus.js';\nimport {airDe} from './lieux_esc.js';"],
["jeu.js", "sac=CARTES.length===ALL.length?", "sac=CARTES[0].esc?'cz_sacE':CARTES.length===ALL.length?"],
["jeu.js", "const m=await W.enter(id);", "const m=await W.enter(id),lieu=m?.K.esc?m.K:null;if(lieu)NIGHT.AIRS[id]=airDe(lieu);W.sea.visible=!lieu;W.blades.visible=!lieu;flat.near=lieu?200-(lieu.y0??5)-2.9:FLAT0;"],
["jeu.js", ":id?{left:-88,right:88,top:72,bottom:-72}:SOL.ombre)", ":lieu?{left:-m.half*1.25,right:m.half*1.25,top:m.half*1.25,bottom:-m.half*1.25}:id?{left:-88,right:88,top:72,bottom:-72}:SOL.ombre)"],
["jeu.js", "flat.top=flat.right=m.half+14;flat.left=flat.bottom=-m.half-14}", "flat.top=flat.right=m.half+(lieu?3:14);flat.left=flat.bottom=-flat.right}"],
["jeu.js", "let voyage=Promise.resolve();", "const FLAT0=flat.near,/* what a place of two against two needs to move and to be heard (lieux_esc.js) */VIF={sun,scene,cap:()=>yaw,get audio(){return muet?null:audio},get sortie(){return loops.sfx},get bruit(){return noise}};\nlet voyage=Promise.resolve();"],
["jeu.js", "W.nat.marche(AI.actors,e);", "W.nat.marche(AI.actors,e);W.here?.vif?.(dt,e,innerHeight,VIF);"],
["jeu.js", "const id=CARTES.some(k=>k.id===carte)?carte:drawn(m);", "const id=CARTES.some(k=>k.id===carte&&(k.esc||!/^(esc|tournoi)$/.test(m)))?carte:drawn(m);"],
["jeu.js", "draw:m=>drawn(m),", "draw:m=>drawn(m),/* can this mode be played there? */permis:(m,k)=>!/^(esc|tournoi)$/.test(m)||CARTES.some(q=>q.id===k&&q.esc),"],
# ---------- reseau.js ----------
["reseau.js", "N.mode=m;N.dur=!!R.dur;", "N.mode=m;if(R.carte&&!g.permis(m,R.carte))R.carte='';N.dur=!!R.dur;"],
# ---------- the menus: the eight places belong to these two modes ----------
["menu.js", "big=()=>(c.maps??[]).filter(k=>!k.mini);", "big=()=>(c.maps??[]).filter(k=>!k.mini&&!k.esc),lieux2=k=>/^(esc|tournoi)$/.test(k)?(c.maps??[]).filter(q=>q.esc):big();"],
["menu.js", "nb(x.id==='h24'?mini().length:big().length)", "nb(x.id==='h24'?mini().length:lieux2(x.id).length)"],
["menu.js", "${big().map(k=>P?cs('pcarte',k):", "${lieux2(P?pmode:m.id).map(k=>P?cs('pcarte',k):"],
["jouer.js", "cartes=()=>c.maps??[],", "cartes=()=>(c.maps??[]).filter(k=>!k.esc),"],
["accueil.js", "cartes=()=>c.maps??[],", "cartes=()=>(c.maps??[]).filter(k=>!k.esc),"],
["accueil.js", "const pour=k=>{const m=mode(k),", "const pour=k=>{/* they have places of their own */if(/^(esc|tournoi)$/.test(k))return[];const m=mode(k),"],
]
B = '/tmp/claude-0/s/676820219990/scratchpad/v191/Tout/'
def joue(L, T, nom):
    ok = True
    for f, o, n in L:
        t = T.setdefault(f, open(B + f, encoding='utf8').read() if os.path.exists(B + f) else None)
        if t is None: print(nom, 'fichier absent', f); ok = False; continue
        k = t.count(o)
        if k != 1: print(nom, f, k, '|', o[:110]); ok = False; continue
        T[f] = t.replace(o, n)
    return ok
T = {}
if joue(L, T, 'POSE'): json.dump(L, open(D + '/corr.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0); print('corr.json', len(L))
else: sys.exit(1)
M = json.load(open(D + '/../manche/corr.json', encoding='utf8')); print('manche après pose :', len(M), 'changements,', 'tout passe' if joue(M, T, 'MANCHE') else 'NE PASSE PAS')
