# bash page.sh ouvre | run 'args' [s] | ferme : one blind page kept open for several measures
cd /tmp/claude-0/s/676820219990/scratchpad/v191/combats; . ./moi.sh
case $1 in ouvre) bash ../../v15/outils/refaire.sh $DOSSIER | tail -1 | cut -c1-200; bash $AT fermer >/dev/null; GENRE=aveugle bash $AT ouvrir >/dev/null; timeout 110 bash $AT neuf mode=rien ile=2 2>&1 | tail -1 | cut -c1-400;; run) timeout 175 bash $AT run essais/${4:-duels.js} s=${3:-100} "args=$2" 2>&1 | cut -c1-7000;; ferme) bash $AT fermer;; esac; date -u +%H:%M:%S
