# finale.sh : the last four bodies, what the game loads, the whole V2.5 page and all the modes
S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C
[ -n "$SANS" ] || bash outils/niveaux.sh rouille sentinelle braise_h braise_f 2>&1 | grep -E "LOIN|rror" | cut -c1-120
$PY outils/paquet.py garde_vert rouille sentinelle braise_h braise_f </dev/null | tail -1; python3 outils/fais_corr.py || exit 1
bash essai/monte.sh 2>&1 | grep -vE "corrections" | tail -8 | cut -c1-300
cd essai; MINI=${MINI:-4600} bash lance.sh finale 'index25.js={}' 'menus25.js={}' 'corps.js=[["mme",""],["rd",""],["inf",""]]' 'tour.js=[["mme",""],["rd",""],["inf",""],["esc","train"],["solo",""],["trio",""],["duo",""],["survie","ligne"]]' 2>&1 | cut -c1-900
