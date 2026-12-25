"""Part 2: « Netteté et vitesse » on « Équilibré » for whoever never chose, on a computer. Writes corr_nets.json."""
import json
B='/tmp/claude-0/s/676820219990/scratchpad/v26/fluide/'
C=[
["jeu.js","/* « Netteté et vitesse » stays black on a real card: off for everybody until it is repaired, one may still choose it */if(!phone&&!opt.netsV){opt.nets=0;opt.netsV=1}const IMG=","const IMG="],
["jeu.js","NET_=IMG.niveau?0:opt.nets??2;plusTard=quality}});let NET_=","NET_=IMG.niveau?0:opt.nets??2;plusTard=quality}});/* « Netteté et vitesse » : on, « Équilibré », for whoever never chose. The 2.5 had put « Sans » for everybody (netsV 1): that was nobody's choice. Once only, then the option is the player's. Where the picture had to be made simpler (IMG) it stays off until he asks for it himself */if(IMG){if(opt.netsV===1&&!opt.nets)opt.nets=2;opt.netsV=2;if(IMG.niveau)opt.nets=0}let NET_="],
["jeu.js","if(k==='nets')IMG.remet();NET_=IMG.niveau?0:opt.nets}","if(k==='nets')IMG.remet();else if(IMG.niveau)o.nets=0;NET_=IMG.niveau?0:opt.nets}"],
["jeu.js","IMG?.regarde(now,BR.G.on&&!CINE.on","IMG?.regarde(now,(BR.G.on||ECH?.on)&&!CINE.on"],
]
json.dump(C,open(B+'corr_nets.json','w'),ensure_ascii=False,indent=0)
