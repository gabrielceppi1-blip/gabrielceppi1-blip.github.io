#!/bin/bash
# Records the great ending as pictures, 1280x720, 24 a second, into film/ of this folder, by pieces of 96 pictures (4 seconds).
#   bash filme.sh <folder of the game to film: Ile/ + f/> [beau]        (without a folder: this one, made with ESSAI=1 for the true shadows)
# Can be stopped and started again at any time; two at once: PORT_FILM=8552 bash filme.sh … (each takes the next free piece). A page that dies is opened again and loses one picture.
# SEUL="0 5 12": only these pieces; LONG=7: only seven pictures of each, for a test (film/ to be emptied afterwards); GARDE=1: the page stays open. When everything is there it says TERMINE ; then: bash monte.sh
F=/tmp/claude-0/s/676820219990/scratchpad/v16/fin100; O=/tmp/claude-0/s/676820219990/scratchpad/v15/outils; . $F/moi.sh; export DOSSIER=${1:-$F} PORT=${PORT_FILM:-8551}; BEAU=$2; cd $F; . essais/libre.sh; MIN=${MIN:-3400}; [ -n "$BEAU" ] && MIN=7200
TOT=$(node --input-type=module -e "import {DEBUT} from '$F/neuf/finale_plans.js';console.log(Math.round(DEBUT.total*24))"); PAS=96; # one piece for each shot: the smoke may differ from one page to the other, nobody sees it at a cut
BORNES=($(node --input-type=module -e "import {DEBUT,PLANS} from '$F/neuf/finale_plans.js';console.log(PLANS.map(p=>Math.round(DEBUT[p[0]]*24)).join(' ')+' '+Math.round(DEBUT.total*24))")); NB=$(( ${#BORNES[@]}-1 )); mkdir -p film/prises; W=$$; trap 'rm -f film/prises/*.$W; [ -n "$GARDE" ] || bash $O/at.sh fermer >/dev/null 2>&1' EXIT
ouvre(){ for i in $(seq 1 80); do m=$(libre); [ $m -gt $MIN ] && break; sleep 3; done; echo "$(date -u +%H:%M:%S) ouvre ($m Mo)"; bash $O/at.sh fermer >/dev/null; bash $O/at.sh ouvrir >/dev/null; r=$(PRIO=1 timeout 500 bash $O/at.sh neuf mode=survie carte=ligne w=1280 h=720 $BEAU 2>&1); echo "$r" | grep -q "prête" || { echo "   raté : $(echo $r | cut -c1-160)"; return 1; }
 A=$(pgrep -f "outils/atelier.cjs $DOSSIER $PORT" | head -1); for p in $(ps -eo pid,ppid | awk -v a="$A" '{p[$1]=$2} END{for(i in p){q=i; while(q>1){ if(q==a){print i; break} q=p[q]}}}'); do echo 0 > /proc/$p/oom_score_adj 2>/dev/null; done; part; }
part(){ bash $O/at.sh run $F/essais/part.js s=200 2>&1 | grep -q '"gens"' && OUVERT=1 || { echo "   film non lancé"; return 1; }; }
OUVERT=${DEJA:-}
for tour in 1 2 3; do reste=0
 for n in ${SEUL:-$(seq 0 $((NB-1)))}; do D=${BORNES[$n]}; E=${BORNES[$((n+1))]}; [ -n "$LONG" ] && E=$((D+LONG)); [ -f film/prises/$n.fini ] && continue
  # somebody else is on it, unless he has said nothing for ten minutes
  v=$(ls film/prises/$n.* 2>/dev/null | grep -v "$W$" | head -1); if [ -n "$v" ] && [ $(( $(date +%s) - $(stat -c %Y "$v") )) -lt 600 ]; then reste=1; continue; fi; rm -f film/prises/$n.*; touch film/prises/$n.$W; sleep .3; [ "$(ls film/prises/$n.* | wc -l)" -gt 1 ] && { rm -f film/prises/$n.$W; reste=1; continue; }
  sed "s/__DE__/$D/g;s/__A__/$E/g;s/__MS__/90000/;s|__DOSSIER__|$F|" essais/enreg.js > essais/enreg_$W.js
  for essai in $(seq 1 12); do [ -n "$OUVERT" ] || ouvre || continue
   while true; do touch film/prises/$n.$W; r=$(bash $O/at.sh script $F/essais/enreg_$W.js s=285 2>&1 | head -1); echo "$(date -u +%H:%M:%S) morceau $n/$((NB-1)) ($D à $((E-1))) : $(echo $r | cut -c1-110)"; case "$r" in FINI*) mv film/prises/$n.$W film/prises/$n.fini; [ -n "$LONG" ] && rm -f film/prises/$n.fini; break 2;; "EN COURS"*) ;; "PLUS LOIN"*) part || OUVERT=; break;; *) OUVERT=; break;; esac; done
  done; [ -n "$LONG" ] || [ -f film/prises/$n.fini ] || reste=1
 done; [ $reste = 0 ] && break; done
rm -f essais/enreg_$W.js; n=$(ls film/*.jpg 2>/dev/null | wc -l); echo "$n images sur $TOT"; [ "$n" -ge "$TOT" ] && echo TERMINE
