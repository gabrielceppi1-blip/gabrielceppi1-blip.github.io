# bash ouvre.sh <leger|plein> [w] [h] : one page with true pictures of the assembled game
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v191/vue; . ./moi.sh; bash ../../v15/outils/refaire.sh $DOSSIER | tail -1; bash $AT fermer > /dev/null; GENRE=$1 bash $AT ouvrir; bash $AT neuf mode=rien ile=2 w=${2:-1280} h=${3:-720} 2>&1 | tail -2 | cut -c1-500; echo "OUVERT $(date -u +%H:%M:%S)"
