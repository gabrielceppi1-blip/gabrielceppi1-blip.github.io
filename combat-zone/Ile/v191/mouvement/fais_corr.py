"""python3 fais_corr.py : builds corr.json, each old text checked (found exactly once) against Base with the earlier changes applied."""
import json, os
P = os.path.dirname(os.path.abspath(__file__)); B = P + '/../Base/'
C = []
def r(f, o, n): C.append([f, o, n])
J = 'jeu.js'
r(J, "import {nage} from './nage.js';", "import {nage} from './nage.js';import {mouvement,glisseur} from './mouvement.js';")
# ---------- creation ----------
r(J, "Object.assign(beds,{quad_lent:1.976", """/** The slide, the sprint, the air, the walls: mouvement.js. */
const MV=mouvement({W,body,speed,keys,pad,opt,phone,axis,puff,AI,loops,play:(...a)=>play(...a),at:(...a)=>at(...a),ledge:()=>findLedge(),geste(){if(!arm.none&&!arm.two&&!BR.G.busy&&reload<=0)GE.start('mur')},/* held by a dog, or the match has not begun */tenu:()=>!!BR.G.pin||!!BR.G.arene&&BR.AM.V.phase==='pret',attends(s){wait=Math.max(wait,s)},bruit(v){AI.player.noise=Math.max(AI.player.noise,v)},shake(k){shake=Math.max(shake,k)},vibre:(...a)=>buzz(...a),dit(){BR.log((phone?'Bouton pour te baisser':'Touche '+MENU.keyName('KeyC'))+' en courant : tu glisses')},get audio(){return audio},get noise(){return noise},get mode(){return mode},get ride(){return ride},get film(){return CINE.on},get yaw(){return yaw},get tall(){return tall},get sol(){return ground},get mouille(){return wet},get arme(){return arm},get recharge(){return reload},get run(){return run},get train(){return!!stand},get feu(){return!!(keys.M0||pad.fire)},get oeil(){return camera.position}});
Object.assign(beds,{quad_lent:1.976""")
# ---------- the legs ----------
r(J, "if(climb){climb.t+=dt/.34;", "if(climb){climb.t+=dt/(climb.T??.34);")
r(J, "if(k>=1){climb=null;ground=true}return}", "if(k>=1){const l=climb;climb=null;ground=true;MV.sorti(l)}return}")
r(J, "if(NAGE.pas(dt))return;const low=keys.KeyC||pad.low,want=low?1.15:", "if(NAGE.pas(dt)){MV.coupe();return}const low=MV.bas(dt),tall0=tall,want=MV.on?MV.BAS:low?1.15:")
r(J, "if(want<tall)tall=Math.max(want,tall-dt*5);", "if(want<tall)tall=Math.max(want,tall-dt*(MV.on?9:6.5));")
r(J, "if(!W.touch(ledge))tall=Math.min(want,tall+dt*5)}", "if(!W.touch(ledge))tall=Math.min(want,tall+dt*6.5)}MV.oeil(tall-tall0);")
r(J, "pad.run)&&f>.3&&!low&&aim<.3", "pad.run)&&f>.3&&!low&&tall>1.1&&aim<.3")
r(J, "low?3.1:fast?8.4:5.7-2*aim)", "low||tall<1.1?3.5:fast?8.4*elan:5.7-2*aim)")
r(J, "run+=((fast?reload>0&&!arm.obus?.18:1:0)-run)*Math.min(1,dt*9);", "run+=((fast?reload>0&&!arm.obus?.18:1:0)-run)*Math.min(1,dt*9);const elan=MV.elan(fast,dt);")
r(J, "let wx=(-n*f+c*s)*v,wz=(-c*f-n*s)*v;const ax=wx,az=wz", "let wx=(-n*f+c*s)*v,wz=(-c*f-n*s)*v;if(MV.on||!ground&&!wet){const q=MV.va(dt,wx,wz);wx=q.x;wz=q.z}const ax=wx,az=wz")
r(J, "&&want_>1&&!jump){wx=skirt.x", "&&want_>1&&!jump&&!MV.on){wx=skirt.x")
r(J, "speed.x+=(wx-speed.x)*k;speed.z+=(wz-speed.z)*k;\n  if((ground||wet)&&jump&&f>.2&&(climb=findLedge())){", "{const q=MV.on?1:k;speed.x+=(wx-speed.x)*q;speed.z+=(wz-speed.z)*q}\n  if(jump&&f>.2&&(climb=MV.prise(ground||wet))){")
r(J, "if(ground&&jump&&!wet){speed.y=5.4;ground=false;play('pas1',.3)}", "if(ground&&jump&&!wet){speed.y=5.4;ground=false;play('pas1',.3);MV.saute()}")
r(J, "eyeFix+=(p.y-b0)*(was&&ground?1:0);", "MV.apres(dt,p.x-X0,p.z-Z0,p.y-b0,was,drop);eyeFix+=(p.y-b0)*(was&&ground?1:0);")
r(J, "if(ground&&go>1){foot+=go*dt;", "if(ground&&go>1&&!MV.on){foot+=go*dt;")
r(J, "h<(hill?1.25:.62)", "h<(hill&&!MV.on?1.25:.62)")
# ---------- keys and gamepad ----------
r(J, "function press(c){if(c==='KeyH')", "function press(c){if(/^Shift/.test(c))MV.course();if(c==='KeyH')")
r(J, "if(g.buttons[10].pressed)pad.run=1;", "if(g.buttons[10].pressed){if(!padWas[10])MV.course(pad.run);pad.run=1}")
# ---------- the eye, the weapon, the shadow ----------
r(J, "  shake*=Math.exp(-dt*7);\n", "  shake*=Math.exp(-dt*7);MV.image(dt);\n")
r(J, "p.y-R+tall-.12-eyeFix+NAGE.dy", "p.y-R+tall-.12-eyeFix+NAGE.dy+MV.dy")
r(J, "+NAGE.roulis+(BR.G.pin?", "+NAGE.roulis+MV.roulis+(BR.G.pin?")
r(J, "Math.min(wide0*.86,75-arm.zoom)-wide0)*aim;", "Math.min(wide0*.86,75-arm.zoom)-wide0)*aim;fov+=MV.fov*(1-aim);")
r(J, "BR.X.tenir(hands,a,aim,rr,kick);", "BR.X.tenir(hands,a,aim,rr,kick);MV.arme(hands,a,aim);")
r(J, "S.low=!NAGE.on&&!!(keys.KeyC||pad.low);", "S.low=!NAGE.on&&tall<1.45;")
r(J, "S.pitch=0}AI.legs(S);", "S.pitch=0}if(!MV.on||!glisseur(S,PP))AI.legs(S);")
# ---------- what the others know of it ----------
r(J, "climb,wet,vx:speed.x,", "climb,wet,glisse:MV.on,vx:speed.x,")
r(J, "low:tall<1.4&&!NAGE.on,", "low:tall<1.4&&!NAGE.on,glisse:MV.on,")
r(J, "const AI=brains({propre:", "const AI=brains({glisse:(...a)=>MV.bot(...a),propre:")
r(J, "NAGE,QUAD,NET,NIGHT,travelTo", "NAGE,MV,QUAD,NET,NIGHT,travelTo")
r('reseau.js', "|(s.siege?64:0)", "|(s.siege?64:0)|(s.glisse?128:0)")
r('reseau.js', "a.siege=fl>>6&1;", "a.siege=fl>>6&1;a.glisse=fl>>7&1;")
r('reseau.js', "g.AI.legs(a)", "(a.glisse&&!a.nage&&glisseur(a,g.PP)||g.AI.legs(a))")
r('ia.js', "slipping(a);if(a.nage)nager(W,a,", "slipping(a);c.glisse?.(a,q,near);if(a.nage)nager(W,a,")
r('ia.js', "a.eye=a.low?1.05:1.55;legs(a);PP.step(a,near?q:dt)", "a.eye=a.low?1.05:1.55;if(!(a.glisse>0)||!glisseur(a,PP))legs(a);PP.step(a,near?q:dt)")
r('nage.js', "if(!F['anim_eau.bin'])return r;", "if(!F['anim_eau.bin'])return glissade(r,D);")
r('nage.js', "D.images+=E.images;return o}", "D.images+=E.images;return glissade(o,D)}")
# ---------- the body of the player seen from behind ----------
r('vue3.js', "assied(F);tout();LK.forEach((L,i)=>jambe(L,F[i]));arme=", "if(st.gl)glisse_(F);assied(F);tout();LK.forEach((L,i)=>jambe(L,F[i]));arme=")
r('vue3.js', "st.pen+=(pen-st.pen)*(1-Math.exp(-dt*9));", "st.gl=(st.gl??0)+((s.glisse?1:0)-(st.gl??0))*(1-Math.exp(-dt*(s.glisse?17:10)));if(st.gl<.01)st.gl=0;st.pen+=(pen*(1-st.gl)-.50*st.gl-st.pen)*(1-Math.exp(-dt*(st.gl?16:9)));")
r('vue3.js', "// ---------- Whole poses ----------", """/** The slide: on the hip, a leg stretched ahead, the other knee up. The feet go where he goes, not where he looks. */
function glisse_(F){const k=ease(st.gl),th=st.th??0;X[0].lerp(a1.set(.02,.27,.10).applyAxisAngle(AY,-th),k);R[0].premultiply(tour(a2.set(1,0,0).applyAxisAngle(AY,-th),.50*k));F[0].lerp(a1.set(-.09,.13,-.66).applyAxisAngle(AY,-th),k);F[1].lerp(a1.set(.19,.10,-.13).applyAxisAngle(AY,-th),k);R[K.L.F].premultiply(tour(a2.set(1,0,0).applyAxisAngle(AY,-th),.95*k))}
// ---------- Whole poses ----------""")
# ---------- options and words ----------
r('compte.js', "basAccroupi:0,fov:105", "basAccroupi:0,glisse:0,sprintAuto:0,fov:105")
r('menu.js', "['KeyC','Se baisser, descendre en hélico'],", "['KeyC','Se baisser, glisser en courant, descendre en hélico'],['KeyQ','Glisser'],")
r('menu.js', "for(const a of['KeyH','KeyJ'])if(!T[a])", "for(const a of['KeyH','KeyJ','KeyQ'])if(!T[a])")
r('menu.js', "O.c('basAccroupi','Se baisser',[[0,'Maintenir'],[1,'Basculer']])+", "O.c('basAccroupi','Se baisser',[[0,'Maintenir'],[1,'Basculer']])+O.c('glisse','Glissade',[[0,'Un appui suffit'],[1,'Maintenir']])+O.c('sprintAuto','Sprint automatique',YN)+")
r('menu.js', "'basCourt','basAccroupi','marque'", "'basCourt','basAccroupi','glisse','sprintAuto','marque'")
r('menu.js', "['Se baisser','B / Rond']", "['Se baisser, glisser en courant','B / Rond']")
r('menu.js', "['Courir','Clic stick gauche']", "['Courir (deux fois : sprinter)','Clic stick gauche']")
r('page.html', "A=[['z','Le générateur d’abord'", "A=[['','Glisse','En pleine course, baisse-toi : tu glisses, tu vises et tu tires en même temps. Saute pour garder ton élan.'],['','Sprinte','Appuie deux fois vite sur la touche pour courir : quatre secondes à fond, puis tu reprends ton souffle.'],['z','Le générateur d’abord'")
# imports
r('reseau.js', None, "import {glisseur} from './mouvement.js';")
r('ia.js', None, "import {glisseur} from './mouvement.js';")
r('nage.js', None, "import {glissade} from './mouvement.js';")
T = {}; out = []
for f, o, n in C:
    t = T.get(f) or open(B + f, encoding='utf8').read()
    if o is None:  # one more import, before the first one
        i = t.index('import '); o = t[i:t.index('\n', i)]; n = n + o
    k = t.count(o); assert k == 1, (f, k, o[:90]); T[f] = t.replace(o, n); out.append([f, o, n])
json.dump(out, open(P + '/corr.json.n', 'w', encoding='utf8'), ensure_ascii=False, indent=0); os.replace(P + '/corr.json.n', P + '/corr.json'); print(len(out), 'corrections')
