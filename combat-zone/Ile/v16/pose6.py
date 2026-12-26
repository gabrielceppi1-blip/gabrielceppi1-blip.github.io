import sys
# python3 pose_corrigee.py <dossier des sources> : the corrections of the graphics card, checked by the second reader. Every old text is there exactly once.
R=sys.argv[1].rstrip('/')+'/'
def ed(f,L):
    s=open(R+f,encoding='utf8').read()
    for a,b in L:
        n=s.count(a);assert n==1,(f,n,a[:90]);s=s.replace(a,b)
    open(R+f,'w',encoding='utf8').write(s);print(f,len(L),'ok')
# 1. the headlight of the bus waits in the scene, dark, from the moment one enters the map: the number of lights never changes afterwards
ed('bus.js',[
 ("const lit=new T.SpotLight(0xffe6bc,0,34,.52,.7,1.2);lit.position.set(0,1.7,-6.6);lit.target.position.set(0,-.4,-20);o.add(lit,lit.target);o.lit=lit;","o.lit=phare;"),
 ("function stop(){B.on=false;if(!o)return;","/** Its headlight waits in the scene, dark: a light that comes or goes makes every material be built again. */\nconst phare=new T.SpotLight(0xffe6bc,0,34,.52,.7,1.2);phare.visible=false;scene.add(phare,phare.target);\nfunction lumiere(){phare.visible=!!(W.here?.K.arrets&&W.A.bus);phare.intensity=0}\nfunction stop(){B.on=false;if(!o)return;"),
 ("o.lit.intensity=d<70?70:0;","o.updateMatrixWorld();phare.position.set(0,1.7,-6.6).applyMatrix4(o.matrixWorld);phare.target.position.set(0,-.4,-20).applyMatrix4(o.matrixWorld);phare.target.updateMatrixWorld();phare.intensity=d<70?70:0;"),
 ("return{B,begin,stop,tick,move,","return{lumiere,B,begin,stop,tick,move,")])
ed('monde.js',[
 ("/** The shadow of the whole island is drawn once. */","/** All that this place can show: near, far, rooms, furniture. */\nfunction matieres(){const L=[];for(const k of kinds)if(k.count)for(const l of k.layers)L.push(...l.ms);return L}\n/** The shadow of the whole island is drawn once. */"),
 ("set finesse(q){US.fin.value=q}","matieres,set finesse(q){US.fin.value=q}")])
ed('jeu.js',[
 ("const DUSK=evening({scene,W,phone});","/** Builds what the place one enters needs, several pieces at a time, before anything is drawn. */\nlet gel=0;async function chauffe(){if(QUICK)return;const L=W.matieres(),r=new T.WebGLRenderTarget(8,8);gel++;try{scene.traverseVisible(o=>{if(o.material)L.push(o)});gl.setRenderTarget(phone?null:r);const p=gl.compileAsync({traverse:f=>L.forEach(f),traverseVisible(){}},camera,scene);gl.setRenderTarget(null);await Promise.race([p,new Promise(q=>setTimeout(q,45000))])}catch(e){gl.setRenderTarget(null);console.warn(e)}finally{gel--;r.dispose()}}\nconst DUSK=evening({scene,W,phone});"),
 ("NIGHT.clair();DUSK.place(m);\n","NIGHT.clair();DUSK.place(m);BR.BU.lumiere();await chauffe();\n"),
 ("x*.35,-y*.35]})),bake();e.style.display='none'}","x*.35,-y*.35]})),await chauffe(),bake();e.style.display='none'}\n/** The match has put its own things in place: they are built too, then a first picture is drawn, all behind the loading screen. */\nasync function pret(){const e=$('charge');gel++;e.style.display='flex';try{hands.visible=true;BR.BU.draw(0);await chauffe();draw(0,performance.now())}finally{gel--;e.style.display='none'}}"),
 ("started=true;travelTo(id).then(()=>{if(!started)return;mode='sol';BR.begin(false,false,m);then?.();opening(m)});return}","started=true;travelTo(id).then(async()=>{if(!started)return;mode='sol';BR.begin(false,false,m);then?.();await pret();if(!started)return;opening(m)});return}"),
 ("started=true;travelTo(id).then(()=>{if(!started)return;arm=ARMS[0]","started=true;travelTo(id).then(async()=>{if(!started)return;arm=ARMS[0]"),
 ("BR.begin(false,true);then?.();opening(m)});return}","BR.begin(false,true);then?.();await pret();if(!started)return;opening(m)});return}"),
 ("if(!SC.hold||NET.on)tick(NET.on?real:real*SC.pace);draw(real,now)};","if(gel)return;if(!SC.hold||NET.on)tick(NET.on?real:real*SC.pace);draw(real,now)};"),
# 2. the picture of the map is drawn with the materials of the game, then printed
 ("import {atmosphere,habille} from './air.js';","import {atmosphere,habille,AIR} from './air.js';\nimport {FullScreenQuad} from 'three/examples/jsm/postprocessing/Pass.js';"),
 ("v=hands.visible,fog=scene.fog;flat.position.set(0,200,0)","v=hands.visible,fog=scene.fog,d0=fog.density,w0=AIR[11],t=new T.WebGLRenderTarget(n,n,{type:T.HalfFloatType,samples:4}),q=new FullScreenQuad(new T.MeshBasicMaterial({map:t.texture,depthTest:false,depthWrite:false,fog:false}));flat.position.set(0,200,0)"),
 ("scene.fog=null;scene.userData.dome.position.set(0,0,0);gl.setViewport(0,0,n/pr,n/pr);gl.render(scene,flat);","fog.density=0;AIR[11]=0;scene.userData.dome.position.set(0,0,0);gl.setRenderTarget(t);gl.render(scene,flat);gl.setRenderTarget(null);gl.setViewport(0,0,n/pr,n/pr);q.render(gl);t.dispose();q.material.dispose();"),
 ("hands.visible=v;scene.fog=fog;return c}","hands.visible=v;fog.density=d0;AIR[11]=w0;return c}"),
# 4. the pictures of the finish are given back when the size changes
 ("  composer?.dispose();composer=null;if(!phone){","  composer?.passes.forEach(p=>{for(const k of['rt','gl','ray'])p[k]?.forEach(t=>t.dispose())});composer?.dispose();composer=null;if(!phone){")])
# 3 and 4. a new size of the window does not throw the grass programs away
ed('nature.js',[("t.geometry.dispose();t.material.dispose()}tufts=[]","t.geometry.dispose()}tufts=[]")])
# 5. no root of a negative number at the edge of a beam or at the top of a column of light
ed('finale_scene.js',[('pow(u.y,2.)*pow(f,1.5)','u.y*u.y*pow(max(f,0.),1.5)')])
ed('convoi.js',[('pow(u.y,2.2)*pow(f,1.6)','pow(max(u.y,0.),2.2)*pow(max(f,0.),1.6)')])
for f in('butinz.js','loot.js','quetes.js','regles.js','specialites.js'):ed(f,[('pow(1.-u.y,','pow(max(1.-u.y,0.),')])
