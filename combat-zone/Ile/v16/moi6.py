# My own last joins on the assembled sources of version 1.6. python3 moi6.py <Ile/>
import sys,os,re,json; S='/tmp/claude-0/s/676820219990/scratchpad/'; sys.path.insert(0,S+'v15/outils')
from ed import ed
R=sys.argv[1]
# The number of the version, everywhere
for f in('page.html','jeu.js','menu.js','android/AndroidManifest.xml'):
    p=R+f
    if not os.path.exists(p): continue
    t=open(p,encoding='utf8').read();n=t.count('v1.5')+t.count('versionName="1.5"');t=t.replace('v1.5','v1.6').replace('versionName="1.5"','versionName="1.6"');open(p,'w',encoding='utf8').write(t);print(f,n,'numéros')
ed(R+'jeu.js',[(".join('.')+'-5'",".join('.')+'-6'")])

# Music: a piece that turns (the giant), another behind the loading of a match
ed(R+'jeu.js',[
("function musique(n,v=.55){","function musique(n,v=.55,boucle){"),
("s.buffer=S[n];g.gain.value=v;s.connect(g).connect(loops.sfx);s.start();musica={s,g}}","s.buffer=S[n];s.loop=!!boucle;/* behind the menus the other sounds are hushed, not this one */const seule=n==='musique_charge';g.gain.value=seule?v*opt.effets:v;s.connect(g).connect(seule?master:loops.sfx);s.start();musica={s,g,n}}\nlet charge_=0;/** While a match gets ready. */function musiqueCharge(){const on=started&&(SC.hold||$('charge').style.display==='flex')&&!CINE.on?1:0;if(on===charge_)return;charge_=on;if(on)musique('musique_charge',.34);else if(musica?.n==='musique_charge')musique(null)}"),
("musique:(n,v)=>musique(n,v),","musique:(n,v,b)=>musique(n,v,b),"),
("shown=now;if($('menu').style.display!=='none'){","shown=now;musiqueCharge();if($('menu').style.display!=='none'){"),
])
