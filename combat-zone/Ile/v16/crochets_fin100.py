# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys,os; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
# The movements of the ending join those of everybody. Two versions of perso.js: the one of v16/commun, and the new one of v16/persos (same bones, same movements at rest).
CLIPS="for(const k in E.clips)D.clips[k]=[E.clips[k][0]+D.images,...E.clips[k].slice(1)];D.images+=E.images"
if 'D.images+=E.images}' in open(R+'perso.js',encoding='utf8').read():
    ed(R+'perso.js',[("D.images+=E.images}","D.images+=E.images}\n// The movements of the great ending: salute, work, seats, shields.\n{const E=json('anim_fin.json'),q=new Uint16Array(bytes('anim_fin.bin').slice().buffer),r=new Uint16Array(raw.length+q.length);r.set(raw);r.set(q,raw.length);raw=r;"+CLIPS+"}"),
     # Far figures of a film are light ones sooner.
     ("d<near*a.size?0:1","d<near*a.size*(a.lod??1)?0:1")])
else:
    ed(R+'perso.js',[("raw=new Uint16Array(bytes('anim.bin').slice().buffer);","raw=(()=>{const a=new Uint16Array(bytes('anim.bin').slice().buffer),/* the movements of the great ending: salute, work, seats, shields */E=json('anim_fin.json'),q=new Uint16Array(bytes('anim_fin.bin').slice().buffer),r=new Uint16Array(a.length+q.length);r.set(a);r.set(q,a.length);"+CLIPS+";return r})();")])
# The same body without some of its pieces: sans = squares of its picture [u0,v0,u1,v1], only what hangs on the head; pres: never the light copies. The shared geometry is not touched.
ed(R+'perso.js',[("return{hold,box,draw,play","return{derive(nom,de,sans,pres){const K=kinds[de];if(kinds[nom]||!K)return;const L=K.lod;kinds[nom]={...K,lod:L.map((_,i)=>{const l=L[pres?Math.min(i,L.length>2?1:0):i],s=l.o.geometry,x=s.index.array,A=s.attributes,u=A.uv?.array,z=u instanceof Uint16Array?65535:1,b=A.os.array;let g=s;if(u){const I=[];for(let j=0;j<x.length;j+=3){const q=[x[j],x[j+1],x[j+2]],a=(u[q[0]*2]+u[q[1]*2]+u[q[2]*2])/3/z,v=(u[q[0]*2+1]+u[q[1]*2+1]+u[q[2]*2+1])/3/z;if(!(q.every(p=>b[p*2]===5)&&sans.some(c=>a>c[0]&&v>c[1]&&a<c[2]&&v<c[3])))I.push(...q)}g=new T.BufferGeometry;for(const k in A)if(!/^i[A-E]$/.test(k))g.setAttribute(k,A[k]);g.setIndex(I)}const at=inst(),o=mesh(g,l.o.material,at);o.castShadow=l.o.castShadow;return{at,o,n:0,...(l.s?{s:ombre(l.s.geometry,at)}:{})}})}},hold,box,draw,play")])
# While a film with its own people plays (S.film), only they are drawn.
ed(R+'ia.js',[("PP.draw(me?[...actors,me]:actors,cam,zoom)","PP.draw(S.film??(me?[...actors,me]:actors),cam,zoom)")])
# A sound of a film, laid on its picture: no other pitch, cut with the film.
ed(R+'jeu.js',[("let musica=null;function musique(","const pistes=new Set;function piste(n,v=1){if(!n){for(const q of pistes)try{q.stop()}catch{}pistes.clear();return}if(!audio||!S[n])return;const s=audio.createBufferSource(),g=audio.createGain();s.buffer=S[n];g.gain.value=v;s.connect(g).connect(loops.sfx);s.start();pistes.add(s);s.onended=()=>pistes.delete(s)}\nlet musica=null;function musique("),
 ("BR=rules({musique:","BR=rules({piste,musique:")])
# The rules: the film of round 100 comes before the call for the helicopters.
ed(R+'regles.js',[("import {exfil,","import {finale} from './finale.js';\nimport {exfil,"),
 ("finish('EXFILTRATION RÉUSSIE',true)}});","finish('EXFILTRATION RÉUSSIE',true)}}),GF=finale({...c,G,V:SV.V,SV,EX,say,log,get camera(){return c.camera},get mode(){return c.mode},get net(){return c.net},gagne(){c.net?.on||G.essai&&!SA.get(W.here?.id)?.essai||SA.drop(W.here?.id);finish('LA GUERRE EST FINIE',true)}});"),
 ("for(const[k,m]of[['armee',AR]","for(const[k,m]of[['grande',GF],['armee',AR]"),
 ("EX.tick(dt);if(!G.on)return;RC","GF.tick(dt);EX.tick(dt);if(!G.on)return;RC"),
 ("const o=EX.offer()??","const o=GF.offer()??EX.offer()??"),
 ("EX.stop();","EX.stop();GF.stop();"),
 ("return{nuke(){SR.give","return{GF,nuke(){SR.give")])
# Once the war is over the armoury no longer sells the way out.
ed(R+'exfil.js',[("no:()=>S.plan>=5?","no:()=>S.apres>1e6?'La guerre est finie.':S.plan>=5?"),("now:()=>'Départ manche '+due()","now:()=>S.apres>1e6?'La guerre est finie':'Départ manche '+due()")])
# The test menu: straight to the great ending.
ed(R+'triche.js',[("['Hélicos de la fin',()=>{aller(BR.EX.due()+1);ferme()}]","['Hélicos de la fin',()=>{aller(BR.EX.due()+1);ferme()}],['Grande fin',()=>{aller(101);ferme()}]")])
# Those who must be named.
ed(R+'credits.js',[("<b>Lettres</b>","<b>La grande fin</b> <br>Modèles (Sketchfab, CC BY 4.0, allégés et repeints) : « P6-ATAV », « Boeing CH-47 Chinook » : drcrazzie, « [Free] Armored Police Vehicle » : Roam_Man, « Muteki Taiga Pickup Rusty » : Scigh-on, « Browning M2 » : Amapsis, « Eurofighter Typhoon Game Prop » : robnewman76, « AIM-120C AMRAAM » : Pippa, « Guided Bomb Unit - 12 » : NA3dmodel, « ballistic shield » : sanyaork, « military backpack » : InReality Solutions, « Field Radio » : Ian Valeta, « Large militery tent » : challe3d, « Light Tower » : krambulini, « Low-Poly Radar Dish » : joe_carrot, « Cot » : zanella.3dartist<br>Sons (freesound.org, coupés et mélangés) : « Eurofighter Typhoon Flyby 005 » : TimoSchmied, « Canadian CF-18 Overhead » : lonemonk, « tarp flapping » : Huggy13ear, « Distant explosion » : juskiddink, « ExplosionBombBlastDistantMuffled » : zimbot (CC BY 4.0)<br>« Distant Bomb Raids » : Henrythetrain (CC BY 3.0)<br>« War Around Us », « Above The Sky » : MusicByMisterbates ; surrey_film, qubodup, kyles, GeorgeHopkins, IENBA, aerror, Julien_Matthey, craigsmith, Seidhepriest, TheBuilder15, Sandermotions, DanJFilms (CC0)<br><br><b>Lettres</b>")])
if os.environ.get('ESSAI'):
    # Only for my pictures and the recording: the quick page of the workshop with the true shadows and the true smoothing.
    ed(R+'jeu.js',[("phone||PRUDENT>1||QUICK?null:follower","phone||PRUDENT>1?null:follower"),("samples:QUICK?0:","samples:"),("s=Math.min(QUICK?1024:phone","s=Math.min(QUICK?4096:phone")])
