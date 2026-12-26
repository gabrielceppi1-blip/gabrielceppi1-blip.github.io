# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
lire=lambda n:open(R+n,encoding='utf8',newline='').read()
def bloc(s,a,b,fin=False):
    """The text between two marks, exactly as it is in the source (the second mark is left out, or taken in with fin)."""
    i=s.index(a);j=s.index(b,i+len(a));return s[i:j+(len(b) if fin else 0)]
# ---------- jeu.js: the sky, the haze and the picture ----------
s=lire('jeu.js')
ed(R+'jeu.js',[
 # The sky and its light come from air.js.
 (bloc(s,"{const t=new T.Texture(await picture(bytes('ciel.webp')))","scene.environmentIntensity=1.02;",True),"const CIEL=atmosphere({gl,scene,sun,phone});await CIEL.va(null);scene.add(CIEL.dome);scene.userData.dome=CIEL.dome;CIEL.dome.onBeforeRender=()=>CIEL.sync(W?.loin??1e9);"),
 ("import {Finish,follower} from './image.js';","import {Finish,follower,mou} from './image.js';\nimport {atmosphere,habille} from './air.js';"),
 ("import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js';\n",""),("import {ShaderPass} from 'three/examples/jsm/postprocessing/ShaderPass.js';\n",""),
 ("const DUSK=evening({gl,scene,sun,W,phone});","const DUSK=evening({scene,W,phone});"),
 ("const NIGHT=night({scene,sun,","const NIGHT=night({CIEL,scene,sun,"),
 ("!!m);DUSK.place(m);","!!m);await CIEL.va(id);NIGHT.clair();DUSK.place(m);"),
 ("if(m?.K.air)NIGHT.mood(m.K.air);","NIGHT.mood(m?.K.air??null);"),
 # Leaves: their edges are smoothed like those of the walls.
 ("const quick=[];scene.traverse(o=>{","const quick=[];scene.traverse(o=>{if(!phone)habille(o);"),
 ("const W=await world(gl,scene,phone,step,opt);","const W=await world(gl,scene,phone,step,opt);if(!phone)scene.traverse(habille);"),
 (bloc(s,"const finish=new ShaderPass({","const SD=SUN.clone()"),"const finish={uniforms:{px:{value:new T.Vector2(1/1280,1/720)},net:{value:.35},con:{value:1},sat:{value:1},gra:{value:.5}}};\n"),
 (bloc(s,"const SD=SUN.clone()","function setQuality(q){quality=q;",True),"""const SD=v3(),CR=new T.Color,levels=()=>{const N=NIGHT.on,a=CIEL.lieu();SD.copy(sun.position).sub(sun.target.position).normalize();CR.copy(sun.color).multiplyScalar(sun.intensity*.16);return{coins:quality>0?1:0,lueur:N?.34:.17,seuil:N?1.1:1.9,rayons:quality>0&&opt.rendu>1&&mode!=='menu'?(N?.25:a.rais??.4)*(1-.4*light):0,portee:a.portee??70,brume:scene.fog?.density**2||0,teinte:CR,soleil:SD,sun,film:CIEL.film,expo:gl.toneMappingExposure*.72}};
let ULTRA=false;function setQuality(q){quality=q;ULTRA=q>2&&!phone&&!PRUDENT;q=Math.min(q,2);"""),
 ("if(PRUDENT<2&&opt.rendu)composer.addPass(new Finish(camera,{levels}));composer.addPass(new OutputPass);composer.addPass(finish)}$('qualite').textContent=['Rapide','Normale','Belle'][q]}","composer.addPass(new Finish(camera,{levels:()=>PRUDENT<2&&opt.rendu?levels():{...levels(),coins:0,lueur:0,rayons:0},film:finish.uniforms,ultra:ULTRA}))}ultra();$('qualite').textContent=ULTRA?'Ultra':['Rapide','Normale','Belle'][q]}\n/** Ultra: everything near the eye is drawn again in the small shadow map, trees and walls too, twice as fine; more details, more grass. */\nfunction ultra(){if(!NEAR)return;const s=NEAR.l.shadow,n=ULTRA?4096:opt.ombres?2048:1024;if(s.mapSize.x!==n){s.mapSize.set(n,n);s.map?.dispose();s.map=null}for(const o of baked)o.castShadow=ULTRA}"),
 ("o.castShadow=false;baked.push(o)}});for(const o of quick)o.castShadow=true}","o.castShadow=false;baked.push(o)}});for(const o of quick)o.castShadow=true;ultra()}"),
 ("const f=Number.isFinite(opt.loin)&&opt.loin>0?opt.loin:1;","const f=(Number.isFinite(opt.loin)&&opt.loin>0?opt.loin:1)*(ULTRA?1.35:1);"),("W.grass(Math.round(n*opt.herbe),l)","W.grass(Math.round(n*opt.herbe*(ULTRA?1.5:1)),l)"),
 # A shot lights the walls around.
 ("new T.PointLight(0xffb060,0,9,2)","new T.PointLight(0xffb060,0,15,1.8)"),("&&!arm.quiet?14:0","&&!arm.quiet?34:0"),
 ("const o=new T.Sprite(new T.SpriteMaterial({map:puffT,color:0xb7a78c,transparent:true,depthWrite:false}))","const o=new T.Sprite(mou(new T.SpriteMaterial({map:puffT,color:0xb7a78c,transparent:true,depthWrite:false})))"),
])
# ---------- vie.js: the smoke of the chimneys melts too ----------
ed(R+'vie.js',[("import {v3} from './monde.js';","import {v3} from './monde.js';\nimport {mou} from './image.js';"),("new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,opacity:.5})","mou(new T.MeshBasicMaterial({map:new T.CanvasTexture(c),transparent:true,depthWrite:false,opacity:.5}))")])
# ---------- menu.js ----------
ed(R+'menu.js',[("['Rapide','Normale','Belle'].map","['Rapide','Normale','Belle','Ultra'].map"),
 ('<div class="rg"><span>Réglage rapide</span>','<div class="rg" data-aide="q"><span>Réglage rapide</span>'),
 ("const HELP={rendu:","const HELP={q:['Réglage rapide','« Normale » tourne bien sur presque tous les PC. « Ultra » dessine en plus les ombres fines de tout ce qui t’entoure, plus d’herbe et plus de détails au loin : seulement avec une vraie carte graphique.'],rendu:")])
