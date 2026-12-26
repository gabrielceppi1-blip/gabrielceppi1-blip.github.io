#!/bin/bash
# Records the film of victory as pictures, 1280x720, 24 a second, into film/ of this folder, one piece for each shot (the pieces start at the cuts).
#   bash tourne.sh              one page. Can be stopped and started again at any time: the pictures already there are kept.
#   PORT_FILM=8698 bash tourne.sh     a second one at the same time: each takes the next free piece.
# SEUL="0 5 9": only these pieces; LONG=2: only two pictures of each, for a test, and MILIEU=60: taken at 60 % of the shot (then empty film/); X=.. Z=..: where the zone ends; AMIS=1: with a friend.
# When everything is there it says TERMINE; then: bash monte.sh [out.mp4]
F=/tmp/claude-0/s/676820219990/scratchpad/v17/tournage; cd $F; . ./moi.sh; export PORT=${PORT_FILM:-8690}; X=${X:--129} Z=${Z:--299}; mkdir -p film/prises; W=$$
node --input-type=module -e "
const s=(await import('fs')).readFileSync('$F/neuf/sacre.js','utf8'),P=eval(/export const PLANS=(\[\[.*?\]\]);/.exec(s)[1]),L=+/const LENT=(\.\d+)/.exec(s)[1];let t=0;const D=[];for(const[n,d]of P){D.push(t);t+=n==='dernier'?d*L:d}D.push(t);const f0=D[1]/(L/24);console.log(D.map((x,i)=>i===0?0:Math.ceil(f0+(x-D[1])*24-1e-6)).join(' '))" > film/prises/bornes; BORNES=($(cat film/prises/bornes)); NB=$(( ${#BORNES[@]}-1 )); TOT=${BORNES[$NB]}
trap 'rm -f film/prises/*.$W essais/enreg_$W.js; bash $AT fermer >/dev/null 2>&1' EXIT; echo "$TOT images, $NB morceaux : ${BORNES[*]}"
ouvre(){ echo "$(date -u +%H:%M:%S) ouvre"; bash $AT fermer >/dev/null; bash $AT ouvrir >/dev/null; r=$(timeout 560 bash $AT neuf mode=solo w=1280 h=720 2>&1); echo "$r" | grep -q "prête" || { echo "   raté : $(echo $r | cut -c1-160)"; return 1; }
 A=$(pgrep -f "outils/atelier6.cjs $DOSSIER $PORT" | head -1); for p in $(ps -eo pid,ppid | awk -v a="$A" '{p[$1]=$2} END{for(i in p){q=i; while(q>1){ if(q==a){print i; break} q=p[q]}}}'); do echo 0 > /proc/$p/oom_score_adj 2>/dev/null; done
 bash $AT run essais/base.js s=150 "args={\"x\":$X,\"z\":$Z,\"nom\":\"TON PSEUDO\",\"kills\":10,\"degats\":2384,\"seul\":1${AMIS:+,\"amis\":1}}" 2>&1 | grep -q '"pret"' && OUVERT=1 || { echo "   film non lancé"; return 1; }; }
OUVERT=
for tour in 1 2 3; do reste=0
 for n in ${SEUL:-$(seq 0 $((NB-1)))}; do D=${BORNES[$n]}; E=${BORNES[$((n+1))]}; [ -n "$MILIEU" ] && D=$(( (D*(100-MILIEU)+E*MILIEU)/100 )); [ -n "$LONG" ] && E=$((D+LONG)); [ -f film/prises/$n.fini ] && continue
  # somebody else is on it, unless he has said nothing for ten minutes
  v=$(ls film/prises/$n.* 2>/dev/null | grep -v "\.$W$" | head -1); if [ -n "$v" ] && [ $(( $(date +%s) - $(stat -c %Y "$v") )) -lt 600 ]; then reste=1; continue; fi; rm -f film/prises/$n.*; touch film/prises/$n.$W; sleep .3; [ "$(ls film/prises/$n.* | wc -l)" -gt 1 ] && { rm -f film/prises/$n.$W; reste=1; continue; }
  sed "s/__DE__/$D/g;s/__A__/$E/g;s/__MS__/90000/" essais/enreg.js > essais/enreg_$W.js
  for essai in $(seq 1 60); do [ -n "$OUVERT" ] || ouvre || continue
   while true; do touch film/prises/$n.$W; r=$(bash $AT script essais/enreg_$W.js s=285 2>&1 | head -1); echo "$(date -u +%H:%M:%S) morceau $n/$((NB-1)) ($D à $((E-1))) : $(echo $r | cut -c1-110)"; case "$r" in FINI*) if [ -n "$LONG" ]; then rm -f film/prises/$n.$W; else mv film/prises/$n.$W film/prises/$n.fini; fi; break 2;; "EN COURS"*) ;; *) OUVERT=; break;; esac; done
  done; [ -n "$LONG" ] || [ -f film/prises/$n.fini ] || reste=1
 done; [ $reste = 0 ] && break; sleep 5; done
n=$(ls film/*.jpg 2>/dev/null | wc -l); echo "$n images sur $TOT"; [ "$n" -ge "$TOT" ] && echo TERMINE
