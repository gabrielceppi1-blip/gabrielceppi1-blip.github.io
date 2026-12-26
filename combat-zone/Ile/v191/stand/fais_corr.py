"""Builds corr.json and checks each old text against Base with the earlier changes applied."""
import json
D='/tmp/claude-0/s/676820219990/scratchpad/v191/stand/';B='/tmp/claude-0/s/676820219990/scratchpad/v191/Base/'
L=[];T={}
def c(f,o,n):
    t=T.get(f) or open(B+f,encoding='utf8').read();k=t.count(o);assert k==1,(f,k,o[:120]);T[f]=t.replace(o,n);L.append([f,o,n])
# ---------- jeu.js ----------
c('jeu.js',"import {DUR} from './dur.js';","import {DUR} from './dur.js';\nimport {SD as GAL,stand as galerie} from './stand.js';")
c('jeu.js',"V3.vise(1);const pris=BR.press(c);","if(GAL.on&&GAL.press(c))return;V3.vise(1);const pris=BR.press(c);")
c('jeu.js',"else if(BR.G.on)BR.other();else take(","else if(BR.G.on)BR.other();else if(GAL.on)GAL.autre();else take(")
c('jeu.js',"else if(k==='wheel'){BR.G.on?BR.other():take(","else if(k==='wheel'){BR.G.on?BR.other():GAL.on?GAL.autre():take(")
c('jeu.js',"else if(k==='arme')BR.G.on?BR.other():take(","else if(k==='arme')BR.G.on?BR.other():GAL.on?GAL.autre():take(")
c('jeu.js',"if(m&&m!=='sol')MENU.mine();","if(m&&m!=='sol'){GAL.sort?.();MENU.mine()}")
c('jeu.js',"if(m&&(away||ENT.voyage)&&m!=='survie'","if(m&&(m!=='sol'||carte==='ile')&&(away||ENT.voyage)&&m!=='survie'")
c('jeu.js',"travelTo(null).then(()=>{if(started)begin(m,g)});return}","travelTo(null).then(()=>{if(started)begin(m,g,carte)});return}")
c('jeu.js',"if(m==='sol'){BR.stop();arm=ARMS[g];land()}","if(m==='sol'){BR.stop();if(carte==='ile'){/* a walk on the island, for the tests */arm=ARMS[g];land()}else GAL.entre(g)}")
c('jeu.js',"if(mode!=='sol')return null;const r=BR.offer()","if(mode!=='sol')return null;if(GAL.on)return GAL.offre();const r=BR.offer()")
c('jeu.js',"C.a.stats.tirs++;if(BR.G.survie)","if(GAL.on)GAL.tir(a);else C.a.stats.tirs++;if(BR.G.survie)")
c('jeu.js',"const who=AI.hit(ray,far);if(who){t1.copy(ray.origin)","if(GAL.on&&GAL.balle(ray,far,a,i,N,mark))return;const who=AI.hit(ray,far);if(who){t1.copy(ray.origin)")
c('jeu.js',"blood(t1,ray.direction);const sniper=","GAL.on?GAL.eclat(t1,ray.direction):blood(t1,ray.direction);const sniper=")
c('jeu.js',"if(!i)C.a.stats.touches++;","if(!i&&!GAL.on)C.a.stats.touches++;")
c('jeu.js',"fallen:(a,b,h)=>{SANG.mort(a);","fallen:(a,b,h)=>{if(GAL.on){GAL.tombe(a,h);return}SANG.mort(a);")
c('jeu.js',"dealt:(a,d,h)=>{","dealt:(a,d,h)=>{if(GAL.on){GAL.degats(a,d,h);return}")
c('jeu.js',"sauf('règles',()=>BR.tick(dt));","sauf('règles',()=>BR.tick(dt));if(GAL.on)sauf('stand',()=>GAL.tick(dt));")
c('jeu.js',"gl.info.reset();composer?composer.render()","if(GAL.on)sauf('stand',()=>GAL.image(dt,now));gl.info.reset();composer?composer.render()")
c('jeu.js',"else{NET.lache();mode='menu';leave();","else{NET.lache();GAL.sort?.();mode='menu';leave();")
c('jeu.js',"// Behind the menu: the plane's view of the island.","""// The shooting range (stand.js): a house of its own. What it needs of the game, and how the island is put aside for it.
galerie({main:()=>handMaterials,audio:()=>audio,effets:()=>loops.sfx,maitre:()=>master,W,scene,camera,gl,AI,PP,C,phone,$,body,play:(...a)=>play(...a),at:(...a)=>at(...a),tone:(...a)=>tone(...a),ping:()=>ping(),puff,lueur:()=>glow,touche:k=>MENU.keyName(k),arme:()=>arm,prend:i=>take(i),arm(a){arm=a;reload=0;bolt=0;swap=1},fit:(a,s)=>GUNS.fitOut(a,s),paint:(a,k)=>{dress(a.o,k);ready(a.o);EC.chaud(a)},mine:()=>MENU.mine(),classe:()=>MENU.classe,pic:(...a)=>V.pic(...a),dessine:()=>MENU.draw(),onglet:()=>MENU.onglet,libre:()=>!started&&!BR.G.on&&!ENT.voyage,reprend(){if(phone)begin('');else if(started)resume()},
 place(x,y,z,a){leave();mode='sol';climb=zip=null;tall=TALL;plane.o.visible=false;setBody(x,y+.02,z);speed.set(0,0,0);yaw=a;pitch=-.02;hits=0},air:a=>NIGHT.mood(a),voyage:()=>ENT.voyage>0,ensuite(f){voyage=voyage.then(f)},
 met(m){if(W.here===m)return;NIGHT.set(false);if(!away){toutes();away={cars:cars.splice(0),targets:targets.splice(0),movers:W.movers.splice(0)};for(const c of away.cars)scene.remove(c.o,c.blob);for(const t of away.targets)scene.remove(t.o);FLOTTE.debut();FLOTTE.fin();TR.hide(true)}const mer=W.sea.visible,q=m.sort;W.enter(m.id,m);W.sea.visible=CIEL.dome.visible=false;m.sort=()=>{m.sort=q;W.sea.visible=mer;CIEL.dome.visible=true;q()};AI.clear();LIFE.place({},true);DUSK.place(m);BR.BU.lumiere();bake()}});
// Behind the menu: the plane's view of the island.""")
# ---------- monde.js ----------
c('monde.js',"async function enter(id){if((here?.id??null)===(id??null))return here;if(here){","async function enter(id,maison){if((here?.id??null)===(id??null))return here;here?.sort?.();if(here){")
c('monde.js',"uMonts.value=0;const m=plan(id,A,json('portes.json'));","""uMonts.value=0;if(maison){/* a closed house of its own (stand.js): its floor and its walls, nothing to build */const p=()=>{const t=new T.DataTexture(new Uint8Array(4),1,1);t.needsUpdate=true;return t};H=maison.H;chunks=[];grid=new Map;solids=maison.solides.slice();kinds=[];doors=[];petite=true;cells=new Map;cranes.length=0;PL.inst={};PL.shops=[];uSol.value=p();uOmbre.value=p();uHaut.value=p();for(const e of[...maison.solides,...maison.gardes]){const m=e.r+2.6;for(let i=Math.floor((e.x-m)/CELL);i<=Math.floor((e.x+m)/CELL);i++)for(let j=Math.floor((e.z-m)/CELL);j<=Math.floor((e.z+m)/CELL);j++){const q=i*4096+j;(grid.get(q)??grid.set(q,[]).get(q)).push(e)}}scene.add(extra=maison.o);return here=maison}const m=plan(id,A,json('portes.json'));""")
# ---------- menu.js ----------
c('menu.js',"import {pages} from './pages.js';","import {pages} from './pages.js';\nimport {SD} from './stand.js';")
c('menu.js',"function hold(){const s=c.state();","function hold(){const s=c.state();if(SD.on&&tab!=='mort')return SD.page();")
c('menu.js',"c.tic();if(PG.clic(d))return;","c.tic();if(SD.on&&SD.clic(d))return;if(PG.clic(d))return;")
c('menu.js'," const k=e.key?.toLowerCase(),libre="," if(SD.on&&SD.touche(e)){e.preventDefault();e.stopImmediatePropagation();return}\n const k=e.key?.toLowerCase(),libre=")
c('menu.js',"function manette(b,was){const neuf=i=>b[i]?.pressed&&!was[i];","function manette(b,was){const neuf=i=>b[i]?.pressed&&!was[i];if(SD.on&&neuf(1)&&SD.retour())return;")
c('menu.js',"return{change,BQ,PZ,","return{get onglet(){return tab},change,BQ,PZ,")
json.dump(L,open(D+'corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),'corrections')
