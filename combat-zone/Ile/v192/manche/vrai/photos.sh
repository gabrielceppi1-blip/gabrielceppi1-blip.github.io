# bash photos.sh <mode> <map> state… : the true pictures of the moments of a round, in the open page
cd /tmp/claude-0/s/676820219990/scratchpad/v192/manche/vrai; . ./moi.sh; N=$1; M=$2; shift 2; D=1
for e in "$@"; do timeout 170 bash $AT run essais/etat_film.js s=160 "args={\"m\":\"$N\",\"k\":\"$M\",\"etat\":\"${e%%:*}\",\"debut\":$D$( [[ $e == *:* ]] && echo ",${e#*:}")}" 2>&1 | cut -c1-700; D=0; timeout 150 bash $AT photo vues/${M}_${e%%:*}.jpg q=88 2>&1 | tail -2 | cut -c1-300; done; date -u +%H:%M:%S
