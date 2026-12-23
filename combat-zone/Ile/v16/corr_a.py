# Corrections of the reading « ecran_et_assemblage » in the files of their makers (once). python3 corr_a.py
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
S='/tmp/claude-0/s/676820219990/scratchpad/v16/'
ed(S+'fin100/neuf/finale.js',[
("if(S.phase==='bilan'){if(e.type!=='keydown')return;","if(S.phase==='bilan'){if(e.type!=='keydown'||e.repeat)return;"),
("pas.style.opacity=window.CZ_FILM?0:bas||t<10.5?.85:0;","pas.style.opacity=window.CZ_TOURNAGE?0:bas||t<10.5?.85:0;"),
("return{S,O,SHOTS,joue,tick,offer,net,stop,extra,choix,","return{S,O,SHOTS,joue,tick,offer,net,stop,extra,choix,manette(b,w){if(S.phase==='bilan'){if(b[0].pressed&&!w[0])choix('suite');else if(b[1].pressed&&!w[1])choix('rentre')}else bas=b[0].pressed?'manette':bas==='manette'?null:bas},"),
("#victoire{display:none;position:fixed;inset:0;z-index:8;","#victoire{display:none;position:fixed;inset:0;z-index:4;"),
])
ed(S+'hud/hud.js',[
("#journal{left:40u;bottom:212u;","body.enbr:not(.tel) #journal{bottom:228u}#niveaux{left:40u;bottom:194u;gap:6u;font:700 17u Cz,Arial;zoom:var(--ath,1)}#journal{left:40u;bottom:228u;"),
("#arme{right:48u;bottom:36u;","#pouvoir{left:524u;bottom:92u;zoom:var(--ath,1)}#arme{right:48u;bottom:36u;"),
("#cap{position:absolute;left:50%;top:26u;","#char{top:auto;bottom:calc(11% + 72u)}#ligne13{top:calc(82u*var(--ath,1))}#cap{position:absolute;left:50%;top:26u;"),
("body.film #cap,body.film #cap_i,","body:has(#duel[style*=\"block\"]) #cap,body:has(#duel[style*=\"block\"]) #cap_i,body:has(#exfil[style*=\"block\"]) #cap,body:has(#exfil[style*=\"block\"]) #cap_i,body.film #cap,body.film #cap_i,"),
("#zone{left:40u;top:300u;width:252u;min-width:0;","#zone{left:40u;top:300u;width:auto;min-width:252u;"),
("#places{right:48u;bottom:178u;","#series{right:48u;bottom:calc(238u*var(--ath,1))}#places{right:48u;bottom:178u;"),
("body.dur #cap,body.dur #cap_i,","body.achat #cap,body.achat #cap_i,body.spec #cap,body.dur #cap,body.dur #cap_i,"),
])
ed(S+'boss50/neuf/behemoth.js',[
("if(!on){if(e.style.display!=='none')e.style.display='none';return}e.style.display='block'","if(!on){if(e.style.display!=='none')e.style.display='none';if(e.className)e.className='';return}e.style.display='block'"),
("body:has(#roi.la) #annonce{margin-top:7vh}","body:has(#roi.la) #annonce{margin-top:7vh}body:has(#roi.la) #ligne13{top:13.5vh}"),
])
print('fait')
