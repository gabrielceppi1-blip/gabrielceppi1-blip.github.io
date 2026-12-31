"""pose_code.py <dossier jeu> : met les quetes secretes dans le programme (quetes_secretes.js, quetes_places.js + accroches dans regles, jeu, eclats, forge, triche). Relancable ; s'arrete sans rien ecrire si le texte attendu a change.
A passer apres routes/pose_code.py et vie/donnees/pose_code.py, et apres quetes/donnees/pose.py (il ecrit les places)."""
import sys,os,shutil,json,glob
D=os.path.dirname(os.path.abspath(__file__))+'/';Q=sys.argv[1].rstrip('/')+'/'
def ou(n):
    F=[Q+'en-attente/code/'+n,Q+n]+[f for f in sorted(glob.glob(Q+'*/code/'+n)) if '/sortie/' not in f];F=[f for f in F if os.path.exists(f)]
    if not F: sys.exit('ARRET, rien ecrit : '+n+' introuvable dans '+Q)
    return F[0]
if not os.path.exists(D+'donnees/places.json'): sys.exit('ARRET, rien ecrit : donnees/places.json absent, lancer donnees/pose.py avant')
P=json.load(open(D+'donnees/places.json',encoding='utf8'))
CT="const CT=contracts({W,G,$,AI,body,"
C={ou('regles.js'):[
("import {contracts} from './contrats.js';","import {contracts} from './contrats.js';import {quetes as secretes} from './quetes_secretes.js';"),
(CT,"/** The three secret quests (29 Dec): the cellar of number 6, the rusty key, the phone that rings. */\nconst QT=secretes({W,G,$,AI,body,ARMS,tone,say,log,scene:c.scene,phone,get PT(){return c.PT},get son(){return c.son},agit:()=>c.agit?.(),get net(){return c.net},keyName:k=>c.keyName(k),shake:k=>c.shake(k),sound:(...a)=>c.sound(...a),gun:(...a)=>gun(...a),get camera(){return c.camera},mode:()=>c.mode,drop:(...a)=>drop(...a)});\n"+CT),
("if(G.shop)return{t:'Fermer',f:()=>shop(null)};const p=body.start,y=feet();","if(G.shop)return{t:'Fermer',f:()=>shop(null)};if(!G.survie&&!G.arene&&!G.duel){const o=QT.offer();if(o)return o}const p=body.start,y=feet();"),
("CT.begin();Q.begin();","CT.begin();QT.begin();Q.begin();"),
("CH.stop();LA.stop();CT.stop();","CH.stop();LA.stop();QT.stop();CT.stop();"),
("if(G.on)CT.tick(dt);","if(G.on)CT.tick(dt);if(G.on)QT.tick(dt);"),
("CT.draw(dt,FV.S.on);","CT.draw(dt,FV.S.on);QT.draw(dt,FV.S.on);"),
("CT.hud();LA.hud();","CT.hud();QT.hud();LA.hud();"),
("CT.chart(mp,u,big,c.yaw);","CT.chart(mp,u,big,c.yaw);QT.chart(mp,u,big,c.yaw);"),
("mission:(a,dt)=>CT.mission(a,dt)","mission:(a,dt)=>QT.mission(a,dt)||CT.mission(a,dt)"),
("if(!G.survie&&!G.arene)CT.mort(by);","if(!G.survie&&!G.arene){CT.mort(by);QT.mort()}"),
("fo:o.fo,ca:o.ca,ars:o.ars}","fo:o.fo,ca:o.ca,ars:o.ars,tr:o.tr}"),
("ars:s.ars,ca:s.ca||peau","ars:s.ars,tr:s.tr,ca:s.ca||peau"),
("a.lv=s.lv;a.fo=s.fo??0;","a.lv=s.lv;a.tr=s.tr??0;a.fo=s.fo??0;"),
("{a.lv=0;a.ammo=a.size}","{a.lv=0;a.tr=0;a.ammo=a.size}"),
("return{tiedes,T3,","return{tiedes,QT,T3,")],
ou('jeu.js'):[
("rules({get EXE(){return EXE},","rules({get PT(){return PT},get son(){return{audio,sortie:loops.sfx}},agit:()=>!!(keys.KeyE||keys.KeyF),get EXE(){return EXE},"),
("(arm.none?1.04:.90+.12*arm.mob)","(arm.none?1.04:BR.QT.lent(arm)?.62:.90+.12*arm.mob)")],
ou('eclats.js'):[
("/** The colour of the next bullet; vu: only looked at. */","/* golden tracers of the weapons found behind the steel door (quetes_secretes.js) */C['#or']=[[1,.62,.10],[1,.78,.30]].map(b=>{const c=new T.Color(...b);return{k:'#or',c,r:new T.Color(c.r*6/BASE.r,c.g*6/BASE.g,c.b*6/BASE.b),h:c.getHex()}});\n/** The colour of the next bullet; vu: only looked at. */"),
("const k=typeof a==='string'?a:peau(a),L=C[k];","const k=typeof a==='string'?a:a?.tr?'#or':peau(a),L=C[k];")],
ou('forge.js'):[("dmg=a=>FORCE[a.fo??0]","dmg=a=>FORCE[a.fo??0]*(a.tr?1.06:1)")],
ou('triche.js'):[("L.push(bool('perce','Ennemis à travers les murs'));","L.push(bool('perce','Ennemis à travers les murs'));\n {const q=BR.QT;if(q?.V.on)L.push(['Quêtes',q.V.montre?'VISIBLES':'CACHÉES',[[q.V.montre?'Cacher sur la carte':'Montrer sur la carte',()=>{q.V.montre=!q.V.montre},q.V.montre],...q.places().map(p=>[p.nom,()=>{vole(false);c.va(p.x,p.y+.15,p.z);ferme()}]),['Tout remettre à zéro',()=>{q.begin();c.say('QUÊTES REMISES À ZÉRO',3)}],['Faire sonner la cabine',()=>q.appelle()]]])}")]}
E={};fait=0
for f,L in C.items():
    s=open(f,encoding='utf8').read()
    for a,b in L:
        if b in s: fait+=1;continue
        if s.count(a)!=1: sys.exit('ARRET, rien ecrit : texte attendu %d fois dans %s : %s'%(s.count(a),f,a[:80]))
        s=s.replace(a,b)
    E[f]=s
R=os.path.dirname(ou('regles.js'))+'/'
for f,s in E.items(): open(f,'w',encoding='utf8').write(s)
shutil.copyfile(D+'quetes_secretes.js',R+'quetes_secretes.js');open(R+'quetes_places.js','w',encoding='utf8').write('// Written by quetes/donnees/pose.py: where the secret quests are, in metres of the map (x, y to the north, height).\nexport const PLACES='+json.dumps(P,ensure_ascii=False,separators=(',',':'))+';\n')
print('quetes : programme pose (%d changements, %d deja la)'%(sum(map(len,C.values()))-fait,fait))
