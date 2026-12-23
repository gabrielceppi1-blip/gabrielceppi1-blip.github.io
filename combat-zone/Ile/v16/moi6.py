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

# Files that nothing reads any more stay out of the page (list measured by playing every mode: final/oter.txt)
ed(R+'fabriquer.py',[("# One element for each file:","if os.environ.get('OTER') and os.path.exists(os.environ['OTER']):\n    for n in open(os.environ['OTER'], encoding='utf8').read().split('\\n'): files.pop(n.strip(), None)\n# One element for each file:")])

# Those who must be thanked for the nature, the skies, the walls and the music of this version
ed(R+'credits.js',[("<b>Lettres</b>","<b>Nature, ciels, murs et objets (CC0)</b><br>Poly Haven (polyhaven.com) : Charlotte Baglioni, Rob Tuytel, Dario Barresi, Dimitrios Savva, Rico Cilliers, Greg Zaal, Jarod Guest, Sergej Majboroda<br>ambientCG (ambientcg.com) : Lennart Demes<br>Musique du chargement et du géant de la manche 50 : « Suspense Orchestral Soundtrack - Hurricane » : MusicByMisterbates (freesound.org)<br><br><b>Lettres</b>")])

# About a hundred materials of the free models say « metal » everywhere in their picture (walls, roofs, wood, cardboard, trunks): they were dark mirrors of the sky.
ed(R+'monde.js',[
("let done=0;const all=Object.assign({},","""/** Walls, roofs, wood, cardboard, trunks: their picture says « metal » everywhere, but they are not. The second list shines too much as well. */
const PAS_METAL=/^(maison_bois (?!tilesglass)|epicerie |manufacture building$|chateau_eau|auvent |vieille_ferme|pont_pierre|villa |mairie |maison_ruine|bricole |chalet |maison_brulee|bois_arbre|Ajour (bois_arbre|tas_)|Rayonnage Cardboard|cartons|botte|banc_bois Wood|Soin |auto_bleue (chair|panel|interior|steering|handle|wheel_panel|lamp$|Material)|bac_roulant|sacs_noirs|chariot_cafe chair|fourgon_noir|break_bleu Body|bulldozer Flashing|bateau_peche MainColor|chalutier_rouge aerations|Finale 4x4 interieur)/,MAT=/^(epicerie|villa (?!Whitello)|mairie main|bricole|chalet Material_00[13]|maison_brulee Material__51)/;
let done=0;const all=Object.assign({},"""),
("{m.metalnessMap=m.roughnessMap;m.metalness=1}}","{if(PAS_METAL.test(n)){m.metalness=0;if(MAT.test(n)){m.roughnessMap=null;m.roughness=.84}}else{m.metalnessMap=m.roughnessMap;m.metalness=1}}}"),
])

# The ship of the duels: a crate floated above the one below it.
ed(R+'cartes.js',[("caisse_b 3.4 -9.6 12 .9","caisse_b 3.4 -9.6 12 .57")])

# On the island too, a thin wall between two squares stops the bots (the small maps already did it): they pushed against the open containers of the port.
ed(R+'ia.js',[
("/** From one place to its neighbour (o: ±1, ±N, or both for a corner): nothing in between. */",
"""const barIle=(()=>{const L=new Uint8Array(N*N),y=(x,z)=>W.floor(x,z,W.terrain(x,z)+1.5),v=(x,z,h)=>({x,y:y(x,z)+h,z});for(let i=0;i<N*N-N;i++){if(wall[i])continue;const x=X(i),z=Z(i);for(const[o,b]of[[1,1],[N,2]]){const j=i+o;if(wall[j])continue;const p=X(j),q=Z(j);if(Math.abs(y(x,z)-y(p,q))<1.2&&!W.sight(v(x,z,.75),v(p,q,.75))&&!W.sight(v(x,z,1.35),v(p,q,1.35)))L[i]|=b}}return L})();bar.set(barIle);
/** From one place to its neighbour (o: ±1, ±N, or both for a corner): nothing in between. */"""),
("if(isle){N=448;CS=2;O=448;wall.set(isle);main=null}return}","if(isle){N=448;CS=2;O=448;wall.set(isle);main=null}bar.set(barIle);return}"),
])

# From the reading of 11:20 (screen and assembly)
ed(R+'regles.js',[("const SV=survival({...c,get bus(){return BU},","const SV=survival({...c,cadeau:a=>PZ.leave(a),get bus(){return BU},")])
ed(R+'jeu.js',[
("pad.f=-y;pad.s=x;if(BR.G.shop)","if(BR.GF.S.on){if(g.buttons[9]?.pressed&&!padWas[9])document.exitPointerLock();else BR.GF.manette(g.buttons,padWas);pad.f=pad.s=pad.fire=pad.aim=pad.jump=0;padWas=g.buttons.map(b=>b.pressed);return}pad.f=-y;pad.s=x;if(BR.G.shop)"),
("setQuality((quality+1)%3)","setQuality((quality+1)%(phone?3:4))"),
])

# From the reading of 11:21 (world and bodies)
ed(R+'survie.js',[
("if(!h){if(sky.length>(V.wave===50?4:2))return;","if(!h){if(!quiet&&sky.length>(V.wave===50?4:2))return;"),
("if(w>old){V.wave=w;","if(w>old){V.wave=w;if(w>47&&w<51)PP.charge('behemoth');"),
])
ed(R+'ia.js',[("a.y-=dt*.4;a.sol=undefined;","a.y-=dt*(a.size>1.3||a.kind==='gonfle'?a.size*.5:.4);a.sol=undefined;")])
ed(R+'betes.js',[("put(5,'casque_lourd',1.495,-.035,1.06,1.08,1.06,","put(5,'casque_lourd',1.50,-.05,1.14,1.32,1.34,")])

# What the readings found, one exact replacement each: final/corr_*.json, lists of [file, old, new]
import glob
for j in sorted(glob.glob(S+'v16/final/corr_*.json')):
    par={}
    for f,o,n in json.load(open(j,encoding='utf8')): par.setdefault(f,[]).append((o,n))
    for f in par: ed(R+f,par[f])

# The panel of the duel never stays after the match
ed(R+'regles.js',[("document.body.classList.remove('enbr');$('sang').style.opacity=0;","document.body.classList.remove('enbr');$('duel').style.display='none';$('sang').style.opacity=0;")])
