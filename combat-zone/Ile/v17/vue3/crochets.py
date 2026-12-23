# The third person view (V1.7): vue3.js does the work, these are the places where the game calls it.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'jeu.js',[
 ("import {screens} from './ecrans.js';","import {screens} from './ecrans.js';\nimport {vue3} from './vue3.js';"),
 # Everything the body must know of the player.
 ("/** A setting has just changed. */","""/** The third person view: what it must know of the player at each picture. */
const V3=vue3({W,PP,scene,camera,body,opt,C,hands,lens,GUNS,ARMS,$,phone,get AI(){return AI},get BR(){return BR},get mode(){return mode},ride:()=>ride,dur:()=>DUR.on,etat(){const p=body.start,q=axis(),N=cz.NAGE?.on?cz.NAGE:null,armed=mode==='sol'&&!arm.none&&!BR.G.pin&&!N;return{mode,x:p.x,y:p.y-R,z:p.z,yaw,pitch,tall,aim,run,ground,climb,wet,vx:speed.x,vz:speed.z,vy:speed.y,armed,arm,reload,swap,eyeFix,veilT,f:q.f,s:q.s,fire:!!(keys.M0||pad.fire),aimIn:!!(keys.M2||pad.aim)&&reload<=0,recul:kick,geste:BR.G.on&&!!BR.G.busy||GE.on,occupe:BR.G.on&&BR.G.busy?.k,spin:arm.spin,film:CINE.on||!!BR.GF?.S.on||!!BR.FV?.S.on,pin:!!BR.G.pin,shop:!!BR.G.shop,corde:!!zip?.lift,monte:zip?.lift?zip.s:0,eau:N?N.etat||1:0,echelle:N?.k==='echelle',monteE:N?.ph??0}}});
/** A setting has just changed. */"""),
 # The keys: the view, the shoulder. While one throws or sticks something, the eye is that of the player.
 ("function press(c){if(BR.press(c))return;","function press(c){if(c==='KeyH'){V3.change();return}if(c==='KeyJ'){V3.cotes();return}V3.vise(1);const pris=BR.press(c);V3.vise(0);if(pris)return;"),
 ("if(a.none)return;if(a.ammo<=0){doReload();return}","if(a.none)return;if(a.ammo<=0){doReload();return}V3.vise(1);"),
 ("applyQuaternion(camera.quaternion);bullet(a,i,N)}}","applyQuaternion(camera.quaternion);bullet(a,i,N)}V3.vise(0)}"),
 ("g.buttons.forEach((b,i)=>{if(!b.pressed||padWas[i])return;const k=i===13","V3.manette(g.buttons,padWas,dt,press);g.buttons.forEach((b,i)=>{if(!b.pressed||padWas[i]||i===8)return;const k=i===13"),
 # The picture.
 ("  light+=((cz.roof??0)-light)*Math.min(1,dt*2.5);","  V3.oeil(dt);light+=((cz.roof??0)-light)*Math.min(1,dt*2.5);"),
 ("  for(const m of handMaterials)m.envMapIntensity=.95-.5*light;","  V3.corps(dt,now);for(const m of handMaterials)m.envMapIntensity=.95-.5*light;"),
 ("armed?(1-aim)*opt.viseurO:","armed?(1-aim*V3.croix)*opt.viseurO:"),
 ("const outside=()=>mode!=='voile'?0:","const outside=()=>mode!=='voile'||V3.on?0:"),
 ("veil.position.set(p.x,p.y-R+.2,p.z)","veil.position.set(p.x,p.y-R+(V3.vu?.02:.2),p.z)"),
 ("function shadowOf(dt){const yes=(mode==='sol'","function shadowOf(dt){const yes=!V3.vu&&(mode==='sol'"),
 ("scene.traverseVisible(o=>{if(o.material)L.push(o)});gl.setRenderTarget(phone?null:r);","scene.traverseVisible(o=>{if(o.material)L.push(o)});V3.matieres(L);gl.setRenderTarget(phone?null:r);"),
 ("if(all||k==='ombres'){const s=","if(all||k==='epaule')V3.regle();if(all||k==='ombres'){const s="),
 ("const cz=window.cz={SANG,","const cz=window.cz={V3,SANG,"),
])
ed(R+'compte.js',[("arme:1,secousse:1,","arme:1,vue3:0,epaule:1,secousse:1,")])
ed(R+'perso.js',[("for(const a of list){if(a.hidden)continue;","for(const a of list){if(a.hidden||a.gene)continue;"),("return{derive(nom,","return{/** The copies of one body, for a skeleton of its own. */corps:n=>kinds[n]??kinds.soldat,brut:()=>raw,images:D.images,derive(nom,")])
ed(R+'menu.js',[
 ("['KeyN','Faire sauter le C4 (zombies)'],['Autres'],","['KeyN','Faire sauter le C4 (zombies)'],['Autres'],['KeyH','Vue : première ou troisième personne'],['KeyJ','Changer d’épaule (troisième personne)'],"),
 ("if(page==='jeu')h+='<h4>Vue</h4>'+","if(page==='jeu')h+='<h4>Vue</h4>'+O.c('vue3','Vue',[[0,'Première personne'],[1,'Troisième personne']])+O.c('epaule','Épaule',[[-1,'Gauche'],[1,'Droite']])+"),
 ("const HELP={q:['Réglage rapide',","const HELP={vue3:['Vue','Troisième personne : tu vois ton soldat de dos. Ça marche dans tous les modes, et tu peux changer en pleine partie avec une touche (H au départ). Avec une lunette, la vue passe toute seule dans le viseur.'],epaule:['Épaule','À la troisième personne, la caméra se place derrière cette épaule. Tu peux changer en pleine partie avec une touche (J au départ).'],q:['Réglage rapide',"),
 ("const PAGES={jeu:['fov','arme',","const PAGES={jeu:['vue3','epaule','fov','arme',"),
 ("['Carte','Select'],","['Carte','Select'],['Changer de vue','Select, rester appuyé'],['Changer d’épaule','Clic stick gauche en visant'],"),
])
# The carrying handle of the MG-5 hangs in the air (its arm is missing in the model): one sees it now that one sees the whole weapon.
ed(R+'recharges.js',[
 ("['levier',-10.3,1.3,2.3,5.5,-5.8,-1.3]],long:.11}","['levier',-10.3,1.3,2.3,5.5,-5.8,-1.3],['perdu',14.5,27.5,10,17.5,-5.8,-2.4]],long:.11}"),
 ("for(const k in out){const p=a.pc[k]","for(const k in out){if(k==='perdu')continue;const p=a.pc[k]"),
])
# One word about it among the tips of the loading screen.
ed(R+'page.html',[("['','Les défis du jour','Trois par jour,","['','Vois ton soldat','Appuie sur H en pleine partie : la caméra passe derrière ton épaule. Appuie encore pour revenir dans ses yeux.'],['','Les défis du jour','Trois par jour,")])
# The camera asks what one sees (the fine walls), but only around it: « 2 » is the short way with the fine shapes.
ed(R+'monde.js',[("const r=((local?null:skinOf(e.n))??e.o)","const r=((local===true?null:skinOf(e.n))??e.o)")])
