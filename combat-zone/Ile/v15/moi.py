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
