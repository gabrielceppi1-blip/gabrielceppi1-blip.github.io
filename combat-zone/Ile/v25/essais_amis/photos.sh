#!/bin/bash
# photos.sh : true pictures of the 25 small maps, in one page, under the lock of the heavy pages
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v25; mkdir -p e1/photos
exec 7>$S/v25/lourd.lock; flock 7; for i in $(seq 1 300); do [ "$(free -m | awk 'NR==2{print $7}')" -gt 9000 ] && break; sleep 5; done
LISTE=${LISTE:-mme:quai7,mme:bourg,mme:depot9,mme:gare,mme:scierie,mme:hameau,mme:usine,mme:marche,mme:chantier,mme:base,mme:port,mme:cite,mme:ferme,mme:ruines,mme:casse,h24:cale,h24:lilas,esc:cloitre,esc:rotonde,esc:serre,esc:toits,esc:chai,esc:train,esc:palace,esc:theatre} PHOTO=$S/v25/e1/photos REDUIT=${REDUIT:-4} PLAN=cartes MAXS=5000 TOUS=600000 nice -n 10 node page25.cjs http://127.0.0.1:8741/lien25e1/ $S/v25/e1/photos.log 480 270 > e1/photos.err 2>&1
flock -u 7; echo FINI >> e1/photos.err
