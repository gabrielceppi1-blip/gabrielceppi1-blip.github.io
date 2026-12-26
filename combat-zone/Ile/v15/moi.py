# My own last joins on the assembled sources. python3 moi.py <Ile/>
import sys,os,shutil,subprocess; S='/tmp/claude-0/s/676820219990/scratchpad/'; sys.path.insert(0,S+'v15/outils')
from ed import ed
R=sys.argv[1]; me=os.path.dirname(os.path.abspath(__file__))+'/'
subprocess.run([sys.executable,me+'moi_triche.py',R],check=True)
# The zone of the Battle Royale: 120 ends
shutil.copy(S+'v16/zone/neuf/fins.js',R); subprocess.run([sys.executable,S+'v16/zone/crochets.py',R],check=True)
# What the bug hunters found, checked by a sceptic
import json
for o in json.load(open(me+'corrections.json')):
    for c in o['c']: ed(R+c['fichier'],[(c['ancien'],c['nouveau'])])
subprocess.run([sys.executable,me+'film_exfil.py',R],check=True)
subprocess.run([sys.executable,me+'equilibre.py',R],check=True)
subprocess.run([sys.executable,me+'ambiance.py',R],check=True)
# The nuclear bomb after 25 in a row, Battle Royale included
ed(R+'series.js',[
("if(!S.arena)return;const s=STREAKS.find(s=>goal(s)===S.n);if(s){","const s=S.arena?STREAKS.find(s=>goal(s)===S.n):!G.survie&&S.n===25?def('nuke'):null;if(s){"),
("L=S.arena?STREAKS:STREAKS.filter(s=>S.stock.includes(s.id)),h=","L=S.arena?STREAKS:STREAKS.filter(s=>S.stock.includes(s.id)||s.id==='nuke'&&!G.survie&&S.n>9),h="),
("${S.arena&&!r?`<i>${goal(s)}</i>`:''}","${!r&&(S.arena||s.id==='nuke')?`<i>${S.arena?goal(s):S.n+'/25'}</i>`:''}"),
("function atom(t){S.echo=!!t;","function atom(t){S.echo=!!t;if(!t&&!S.arena)G.safe=Math.max(G.safe??0,10);"),
("if(!S.echo)for(const a of foes())AI.damage(a,1e5,AI.player);","if(!S.echo){const by=S.arena?AI.player:{name:'Bombe nucléaire'};for(const a of foes())AI.damage(a,1e5,by)}"),
])
ed(R+'regles.js',[
("G.deaths++;store();const x=c.leave()","SR.lost(by);G.deaths++;store();const x=c.leave()"),
("if(by?.player&&!a.ally){G.kills++;c.event('kills');pay(100);say('ÉLIMINÉ · '+a.name,2)}","if(by?.player&&!a.ally){G.kills++;c.event('kills');pay(100);say('ÉLIMINÉ · '+a.name,2);SR.kill(a,head)}"),
("return}if(a.puppet)return;\n","return}if(a.puppet||SR.S.after>0)return;\n"),
("if(G.on&&G.t>5&&!AI.alive()&&!G.duel&&","if(G.on&&G.t>5&&!AI.alive()&&!G.duel&&!(SR.S.nuke>0||SR.S.after>0)&&"),
("atom:n=>SR.atom(n)","atom:(n,ami)=>{if(!G.arene&&!ami)G.duelDone=true;SR.atom(n)}"),
])
ed(R+'reseau.js',[("case'atome':if(G.on&&G.arene)g.BR.atom(a.name);","case'atome':if(G.on&&!G.survie)g.BR.atom(a.name,a.ally);")])
# The number of the version, everywhere
import re
for f in('page.html','jeu.js','android/AndroidManifest.xml'):
    p=R+f;t=open(p,encoding='utf8').read();n=t.count('1.4.2');t=t.replace('1.4.2','1.5');open(p,'w',encoding='utf8').write(t)
ed(R+'jeu.js',[(".join('.')+'-4'",".join('.')+'-5'")])
ed(R+'fabriquer.py',[('P = D + "/../plus"; files','P = os.environ.get("PLUS") or D + "/../plus"; files')])
if os.path.exists(R+'exploits.js'):
    ed(R+'menu.js',[("${rang()}${maSpe()}${mesArmes()}</div><div class=\"droit\">${bilan()}","${rang()}${maSpe()}${mesArmes()}<p class=\"inf\">La zone finit à <b>120 endroits</b> différents.<br><b>25 éliminations</b> sans mourir : la <b>nuke</b>.</p></div><div class=\"droit\">${bilan()}")])
    ed(R+'style.js',[("#menu .grade{padding:16u 18u 18u;","#menu .inf{margin:0;padding:11u 15u;background:rgba(9,11,13,.62);border-left:3px solid var(--ac);font-size:15u;line-height:1.4}@media(max-height:480px){#menu .inf{display:none}}#menu .grade{padding:16u 18u 18u;")])

# The second hunt: the menus, the lobby, the reloads, the last additions
if os.path.exists(R+'exploits.js') and os.path.exists(me+'corrections2.json'):
    for o in json.load(open(me+'corrections2.json')):
        for c in o['c']:
            s=open(R+c['fichier'],encoding='utf8').read()
            if s.count(c['ancien'])!=1: print('À REVOIR',o['i'],o['t'][:70],'|',c['fichier'],s.count(c['ancien']),'fois'); continue
            ed(R+c['fichier'],[(c['ancien'],c['nouveau'])])

# The sounds of the arrival of the army (v1.4.8) come back
if os.path.exists(R+'armee.js'):
    s=open(R+'armee.js',encoding='utf8').read()
    if 'pickup_arrive' not in s:
        ed(R+'armee.js',[("CV.depart(K.route,3);const y=","CV.depart(K.route,3);c.sound('pickup_arrive',{x:P.x,y:W.terrain(P.x,P.z)+1,z:P.z},2.6);const y="),
        ("function debarque(){if(!TR.L.length)return;","function debarque(){CV.L.forEach((q,i)=>setTimeout(()=>c.sound('portiere_ouvre',q.p,1.3),i*260+120));setTimeout(()=>CV.L[0]&&c.sound('bottes',CV.L[0].p,.9),700);if(!TR.L.length)return;")])

# Found by playing the assembled game
if 'end(q){q.key.visible=false;' in open(R+'quetes.js',encoding='utf8').read():
    ed(R+'quetes.js',[("end(q){q.key.visible=false;","end(q){if(q.key)q.key.visible=false;")])

ed(R+'jeu.js',[("window.cz={TEST,","window.cz={TEST,DUR,")])
subprocess.run([sys.executable,me+'accueil.py',R],check=True)

# The lobby on a machine that struggles: lighter by itself, in two steps
ed(R+'vitrine.js',[
("const bas=()=>phone||window.CZ_PRUDENT>0||","let lourd=0,peine=.016,vus_=0;const bas=()=>phone||lourd>0||window.CZ_PRUDENT>0||"),
("function draw(dt,now){arret=false;fit();dt=Math.min(dt,.1);","function draw(dt,now){arret=false;/* a machine that struggles gets a lighter scene: first no reflections and no blur, then fewer points */if(dt<.4){peine+=(dt-peine)*.06;if(++vus_>50&&peine>.040&&lourd<2){lourd++;vus_=0;peine=.02;PI.sec()}}fit();dt=Math.min(dt,.1);"),
("function fit(){const w=innerWidth,h=innerHeight,p=gl.getPixelRatio(),b=bas()","function fit(){const w=innerWidth,h=innerHeight,p=gl.getPixelRatio()*(lourd>1?.66:1),b=bas()"),
])
ed(R+'piste.js',[("return{pieds,R,S,avion,","return{/** No more reflections. */sec(){mir.k.value=0},pieds,R,S,avion,")])
ed(R+'salon.js',[("#zs .tete p{margin:.8vh 0 0;color:#cdd5d8;font-size:1.05em;max-width:52ch}","#zs .tete p{margin:.8vh 0 0;color:#cdd5d8;font-size:1.05em;max-width:90ch}")])
