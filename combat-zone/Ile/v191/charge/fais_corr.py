"""python3 fais_corr.py : writes corr.json, checks that each old text is found exactly once."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); B = H + "/../Base/"; C, T = [], {}
def c(f, o, n):
    t = T.setdefault(f, open(B + f, encoding="utf8").read()); k = t.count(o); assert k == 1, (f, k, o[:110]); T[f] = t.replace(o, n); C.append([f, o, n])
def ligne(f, debut):
    t = T.setdefault(f, open(B + f, encoding="utf8").read()); L = [l for l in t.split("\n") if l.startswith(debut)]; assert len(L) == 1, (f, len(L), debut); return L[0]
M = "monde.js"
c(M, "import {garnir,soupe} from './dedans.js';", "import {garnir,soupe} from './dedans.js';\nimport {la,toutLa,souffle} from './avant.js';")
c(M, "if(!F[n])throw Error('fichier '+n);if(F[n].nodeType)", "if(!F[n]||F[n].attend)throw Error('fichier '+n+(F[n]?' : pas encore là':''));if(F[n].nodeType)")
c(M, "phone,step,opt={}){", "phone,step,opt={},menu=null){")
c(M, "(async()=>{await myTurn();", "(async()=>{await la(n);await myTurn();")
c(M, "const [sol,ombre,terre,roche]=await Promise.all([", "let sol,ombre,terre,roche;const quatre=async()=>{[sol,ombre,terre,roche]=await Promise.all([")
c(M, "tex('sol_roche.webp',1)]);", "tex('sol_roche.webp',1)]);uSol.value=sol;uOmbre.value=ombre};")
c(M, "const uSol={value:sol},uOmbre={value:ombre}", "const uSol={value:null},uOmbre={value:null}")
c(M, "small:sizes});await NAT.load();", "small:sizes});")
c(M, "await step('Relief de la carte…',10);\n", "")
c(M, "function relief(from,to){for(let a=from;a<to;a++)for(let b=from;b<to;b++){let top=-9;", "async function relief(from,to){for(let a=from;a<to;a++)for(let b=from;b<to;b++){await souffle();let top=-9;")
c(M, "\nrelief(0,14);\n", "\n")
c(M, "await step('Murs et matières…',22);await usure({bytes,picture,F,phone,LEGER});if(F['murs_decals.webp'])tex('murs_decals.webp',true,{clamp:1}).catch(()=>0);\n", "")
c(M, ".map(n=>({D:json(n+'.json'),bin:bytes(n+'.bin').buffer}))", ".map(n=>{let b;return{n,D:json(n+'.json'),/* read when it is first needed */get bin(){return b??=bytes(n+'.bin').buffer}}})")
c(M, "const LUM={};for(const n of new Set(['cabane'", "const LUM={},lampes=()=>{for(const n of new Set(['cabane'")
l = ligne(M, "const LUM={},lampes="); c(M, l[-60:] + "\nconst RUES=", l[-60:] + "};\nconst RUES=")
c(M, "await Promise.all(names.map(async n=>{const d=all[n],m=new", "const faite=async n=>{const d=all[n],m=new")
c(M, "await step('Murs et matières…',22+38*done/names.length)}));\nUS.c.value=base['Brique rouge']?.map??US.c.value;for(const n of['Brique','Brique brune'])for(const k of['map','normalMap'])base[n]?.[k]?.repeat.set(1.8,1.8);const WORN", "await step('Murs et matières…',22+38*done/names.length)};const WORN")
c(M, "const lumT={};for(const n in LUM)lumT[n]=await LUM[n];\n", "const lumT={};\n")
c(M, "await step('Bâtiments, port et base…',64);\n", "")
c(M, "A[n]={...f.D.assets[n],bin:f.bin,name:n};", "A[n]={...f.D.assets[n],get bin(){return f.bin},name:n};")
c(M, "/** What stops a bullet: exactly what one sees, from both sides.", """// ---------- The menu first: the weapons and nothing else; it opens, and the world is built behind it ----------
const APRES=[];{const pack={};for(const f of files)for(const n in f.D.assets)pack[n]=f;const tard=n=>!!F[pack[n]?.n+'.bin']?.attend||Object.values(A[n]?.parts??{}).flat().some(p=>!base[p.m]);
 if(menu){const L=[...menu.noms,'lampe'].filter(n=>A[n]&&pack[n]);await la([...new Set(L.map(n=>pack[n].n+'.bin'))]);await Promise.all([...new Set(L.flatMap(n=>Object.values(A[n].parts).flat().map(p=>p.m)))].map(faite));await menu({A,tex,single,terrain,temps,base,material,tard,apres:f=>APRES.push(f)})}
 await step('Relief de la carte…',12);const Q=quatre(),bati=toutLa();bati.catch(()=>0);await relief(0,14);await Q;await NAT.load();await step('Murs et matières…',22);await la(['usure_a.webp','usure_b.webp']);await usure({bytes,picture,F,phone,LEGER});if(F['murs_decals.webp'])tex('murs_decals.webp',true,{clamp:1}).catch(()=>0);lampes();
 await Promise.all(names.filter(n=>!base[n]).map(faite));US.c.value=base['Brique rouge']?.map??US.c.value;for(const n of['Brique','Brique brune'])for(const k of['map','normalMap'])base[n]?.[k]?.repeat.set(1.8,1.8);for(const n in LUM)lumT[n]=await LUM[n];
 await step('Bâtiments, port et base…',64);await bati;for(const f of APRES.splice(0)){try{f()}catch(e){console.warn(e)}await souffle()}}
/** What stops a bullet: exactly what one sees, from both sides.""")
c(M, "k.has=Object.fromEntries(k.layers.map(l=>[l.l,l]));kinds.push(k);await 0}}", "k.has=Object.fromEntries(k.layers.map(l=>[l.l,l]));kinds.push(k);await souffle()}}")
c(M, "\n relief(3,11);{const r={}", "\n await relief(3,11);{const r={}")
# the shapes one bumps into: the longest ones of all are cut in pieces of a few hundred triangles
c(M, "function octree(a){const c=a.col;", "function octree(a){const g=formes(a);for(;;){const r=g.next();if(r.done)return r.value}}\nasync function octreeDoux(a){const g=formes(a);for(;;){const r=g.next();if(r.done)return r.value;await souffle()}}\nfunction*formes(a){const c=a.col;")
c(M, "let o=exact?null:new Solid(g.slice(0,n));if(v)", "yield;let o=exact?null:new Solid(g.slice(0,n));yield;if(v)")
c(M, "test(a.name))missing(o,v.f,more,a);", "test(a.name))yield*missing(o,v.f,more,a);yield;")
c(M, "function missing(o,f,out,a){", "function*missing(o,f,out,a){")
c(M, "for(let i=0;i<f.length;i+=9){A.fromArray(f,i);B", "for(let i=0;i<f.length;i+=9){if(i%2700===0)yield;A.fromArray(f,i);B")
c(M, "const col=cols[n]??=octree(a),", "const col=cols[n]??=await octreeDoux(a),")
# ---- piste.js: what the airfield borrows from the maps comes a little later
P = "piste.js"
c(P, "const emprunt=(n,layer,L,k={})=>{if(!W?.A?.[n])return null;", "const tardif=[];const emprunt=(n,layer,L,k={})=>{if(!W?.A?.[n])return null;if(W.tard?.(n)){W.apres(()=>{const g=emprunt(n,layer,L,k);if(!g)return;g.visible=false;/* seen once its shaders are ready, for the eye and for the puddles */const c=new T.WebGLRenderTarget(1,1),r=gl.getRenderTarget(),L=[0,1].map(i=>{const e=new T.PerspectiveCamera;e.layers.set(i);gl.setRenderTarget(phone?null:c);return gl.compileAsync({traverse:f=>g.traverse(f),traverseVisible(){}},e,S)});gl.setRenderTarget(r);Promise.race([Promise.all(L),new Promise(r=>setTimeout(r,20000))]).catch(()=>0).then(()=>{g.visible=true})});return null}")
c(P, "const tardif=[];", "")
c("vitrine.js", "if(pics[key])return pics[key];let m;P.add(stock);", "if(pics[key])return pics[key];if(o.n&&[].concat(o.n).some(n=>!more[n]&&(!W.A[n]||W.tard?.(n))))return VIDE;/* not there yet */let m;P.add(stock);")
c("vitrine.js", "const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),D=Math.PI/180;", "const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),D=Math.PI/180,VIDE='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7';")
c("vitrine.js", "if(dt<.4){peine+=", "if(dt<.4&&window.cz?.ready!==undefined){/* not while the game is being built behind */peine+=")
c("vitrine.js", "return{affiche,ratio:()=>turn.userData.r,", "return{affiche,get passes(){fit();return composer?.passes??[]},ratio:()=>turn.userData.r,")
# ---- the files are written in the page in another way (dense.py): CZ_B reads them
c(M, "const s=atob(F[n].textContent),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);if(b.length>3e5", "const b=window.CZ_B(F[n].textContent,+F[n].dataset.n);if(b.length>3e5")
for f in ("film.js", "page.html"): c(f, "const s=atob(e.textContent),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);return b}return e instanceof", "return window.CZ_B(e.textContent,+e.dataset.n)}return e instanceof")
c("page.html", "t=e.textContent.trim();if(!t)continue}", "if(!e.textContent)continue;b=window.CZ_B(e.textContent,+e.dataset.n)}")
c("page.html", "else{b??=Uint8Array.from(atob(t),x=>x.charCodeAt(0));new FontFace", "else{new FontFace")
# the picture of the search is an element of the page in the delivered file: it was never shown there
c("autour.js", "f=F[n];return f instanceof Uint8Array?im[k]", "f=F[n]?.nodeType?window.CZ_B(F[n].textContent,+F[n].dataset.n):F[n];return f instanceof Uint8Array?im[k]")
# ---- menu.js
c("menu.js", "const urls={},url=n=>urls[n]??=(()=>{", "const urls={},url=n=>F[n]?.attend?'':urls[n]??=(()=>{")
c("air.js", "const load=n=>cache[n]??=(async()=>{const t=", "const load=n=>cache[n]??=(async()=>{await F_[n]?.attend;const t=")
c("air.js", "import {bytes,picture} from './monde.js';", "import {bytes,picture} from './monde.js';\nconst F_=window.FICHIERS;")
# ---- jeu.js
J = "jeu.js"
c(J, "import {flotte} from './economie.js';", "import {flotte} from './economie.js';\nimport {avant,etape,souffle,tiede,la as venu,noms} from './avant.js';")
c(J, "const step=async(t,p)=>{$('texte')", "const step=async(t,p)=>{if(etape(t,p))return souffle();$('texte')")
c(J, "const scene=new T.Scene,camera=", "const shots2={},shotOf=id=>{const n='carte_'+id+'.webp';return F[n]&&!F[n].attend?shots2[id]??=URL.createObjectURL(new Blob([bytes(n)],{type:'image/webp'})):''};\nconst scene=new T.Scene,camera=")
c(J, "const shots2={},shotOf=id=>{const n='carte_'+id+'.webp';return F[n]?shots2[id]??=URL.createObjectURL(new Blob([bytes(n)],{type:'image/webp'})):''};\n", "")
c(J, "const W=await world(gl,scene,phone,step,opt);", """// The menu first: its airfield and its soldier, then the world is built behind it, in small slices.
let V,MENU,froid=false;const AV=avant({opt,phone,gl,nom:k=>{const q=CARTES.find(x=>x.id===k),br=k==='solo'||k==='duo';return q?[q.t,(q.zom?'ZOMBIES · ':'MULTIJOUEUR · ')+(q.s??'').toUpperCase()]:br?[ILES[ILE].t,'BATTLE ROYALE · 60 JOUEURS']:k==='survie'?['Zombies','PRÉPARE-TOI']:(m=>m&&[k==='rd'?'Destruction':m.t.replace(/ (par|d’).*/,''),'MULTIJOUEUR'])(MODES.find(m=>m.id===k))},lance(f){f();if(!phone&&started){if(on()){MENU.wait(false);show(true)}else resume()}}});
const W=await world(gl,scene,phone,step,opt,Object.assign(async w=>{V=await showcase({gl,W:w,scene,phone,opt});MENU=faisMenu();await AV.montre(V,MENU)},{noms:noms(ARMS,PARTS)}));""")
c(J, "const V=await showcase({gl,W,scene,phone,opt});\n", "")
c(J, "\nconst MENU=menus({ile(i)", "\nfunction faisMenu(){return menus(AV.mains({ile(i)")
c(J, "net:NET,version:'v1.9'});", "get net(){return AV.salle(()=>NET)},version:'v1.9'}))}")
c(J, "if(n.endsWith('.mp3'))audio.decodeAudioData(bytes(n).buffer).then(", "if(n.endsWith('.mp3'))venu(n).then(()=>audio.decodeAudioData(bytes(n).buffer)).then(")
for q in ("const MO=bracelet(",): pass
for q in ("const FLOTTE=flotte(", "const SC=screens(", "const AI=brains(", "const SANG=sang(", "const TR=railway(", "const LIFE=life(", "const DUSK=evening(", "const V3=vue3(", "const NAGE=nage(", "const place=v3(),BR=rules(", "const HUD=ecranDeMatch(", "BR.X.photos(V.more)", "const TEST=triche(", "const brass={};", "const holeT=soft(", "const steel=new T.", "const cars=[...W.PL", "const plane={o:new", "const canopyG=("): c(J, "\n" + q, "\nawait souffle();" + q)
c(J, "let busyHands=false;const GE=", "await souffle();let busyHands=false;const GE=")
c(J, "let map;{map=await picture(bytes('carte.webp'))}", "let map;{map=await picture(bytes('carte.webp'));await souffle()}")
c(J, "const cz=window.cz={PT,", "const cz=window.cz={menu:true,/** One promise for all: the files and the world of a map (its id, or null) are there. */pret:()=>PRET,PT,")
c(J, "\nasync function start(){\n", "\nlet dedans;const PRET=new Promise(r=>dedans=r);\nasync function start(){\n")
c(J, "import {ARMS,arsenal,gap}", "import {ARMS,PARTS,arsenal,gap}")
l = ligne(J, "MENU.apply();MENU.mine();if(MENU.set.q>=0)")
c(J, l, """AV.libre(NET);MENU.apply();MENU.mine();if(MENU.set.q>=0)quality=MENU.set.q;setQuality(quality);if(!QUICK&&!(froid=AV.petit))await chaud();
/** All that the island needs in the graphics card: shaders and pictures one by one, then its shapes by handfuls (a layer of their own), then the great shadow in one picture. */
async function chaud(){const r=new T.WebGLRenderTarget(8,8);W.everything();await tiede(gl,scene,camera,r);await step('Ombres…',97);const c=new T.PerspectiveCamera(75,1,.05,camera.far);c.position.set(0,900,0);c.rotation.set(1.5,0,0);c.updateMatrixWorld();c.layers.set(31);const L=[];scene.traverse(o=>{if(o.isLight)o.layers.enable(31);else if((o.isMesh||o.isPoints||o.isLine)&&o.visible&&o.count!==0)L.push(o)});
 for(let i=0;i<L.length;i+=5){const l=L.slice(i,i+5);for(const o of l)o.layers.enable(31);sun.shadow.needsUpdate=true;const t=gl.getRenderTarget();gl.setRenderTarget(r);gl.render(scene,c);gl.setRenderTarget(t);for(const o of l)o.layers.disable(31);await souffle(4)}
 W.everything();c.layers.set(0);sun.shadow.needsUpdate=true;gl.setRenderTarget(r);gl.render(scene,c);gl.setRenderTarget(null);r.dispose()}""")
c(J, "MENU.draw();$('menu').style.display='block';cz.ready=true;", "if(!$('menu').querySelector('input:focus'))MENU.draw();cz.ready=true;dedans();")
a = "const e=$('charge');if(/#(test|verif)/.test(location.hash)){e.style.display='none';return}$('barre')"
l = ligne(J, "/* the link of a friend"); c(J, l[l.index(a):], "AV.fini()}")
c(J, "async function travel(id,doux){", "async function travel(id,doux){await PRET;")
c(J, "\n const s=sun.shadow.camera;Object.assign(s,m?.K.zom?", "\n if(!id&&froid){/* the big map was left cold for a small one that was wanted at once */froid=false;gel++;try{await chaud()}catch(e){console.warn(e)}finally{gel--}}\n const s=sun.shadow.camera;Object.assign(s,m?.K.zom?")
# ---- the long pieces that were left: the trees of triangles, the clouds of the explosions, the shapes of the vehicles
O = "solide.js"
c(O, "  constructor(f,two=false){this.two=two;const n=f.length/9,", "  constructor(f,two=false){if(f)for(const _ of this.faire(f,two));}\n  /** The same, by small steps: const s=yield*Solid.doux(f). */\n  static*doux(f,two=false){const s=new Solid;yield*s.faire(f,two);return s}\n  *faire(f,two){this.two=two;let q0=0;const n=f.length/9,")
c(O, "const make=(from,to)=>{const me=", "const make=function*(from,to){if((q0+=to-from)>5000){q0=0;yield}const me=")
c(O, "make(from,mid);node[me*2]=make(mid,to);", "yield*make(from,mid);node[me*2]=yield*make(mid,to);")
c(O, "make(0,n);this.box=", "yield*make(0,n);yield;this.box=")
c(M, "yield;let o=exact?null:new Solid(g.slice(0,n));yield;", "yield;let o=exact?null:yield*Solid.doux(g.slice(0,n));yield;")
c(M, "m.set(old);m.set(more,old.length);o=new Solid(m)}}", "m.set(old);m.set(more,old.length);yield;o=yield*Solid.doux(m)}}")
c(M, "sight,get blades(){return blades},", "sight,/** The shapes of these objects, made without hurry: octree() has them at once afterwards. */async formes(...L){for(const n of L)if(A[n])await octreeDoux(A[n])},get blades(){return blades},")
c(J, "import {fires} from './feu.js';", "import {fires,cloud} from './feu.js';")
c(J, "const FEU=fires({scene,phone,", "const NUEES=[];for(let i=1;i<8;i++){NUEES.push(cloud(i,i>4));await souffle()}const FEU=fires({nuees:NUEES,scene,phone,")
c("feu.js", "export function fires({scene,phone,floor}){\n  const smokeT=[1,2,3,4].map(s=>cloud(s,false)),fireT=[5,6,7].map(s=>cloud(s,true)),", "export function fires({scene,phone,floor,nuees}){\n  const smokeT=nuees?.slice(0,4)??[1,2,3,4].map(s=>cloud(s,false)),fireT=nuees?.slice(4)??[5,6,7].map(s=>cloud(s,true)),")
c(J, "\nconst oct={quad:W.octree(", "\nawait W.formes('quad','pickup','helico','train_loco','train_citerne','train_couvert','train_caisses','train_plat','train_auto','caisse_armee');\nconst oct={quad:W.octree(")
json.dump(C, open(H + "/corr.json", "w", encoding="utf8"), ensure_ascii=False, indent=0); print(len(C), "corrections")
