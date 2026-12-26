# bash tout.sh : waits for its turn, opens one blind page, runs every test, closes it. Results in log/tout.log
cd /tmp/claude-0/s/676820219990/scratchpad/v191/mouvement; . ./moi.sh; export TMPDIR=/dev/shm/mvt
L=('v3.js={}' 'robot_g.js={"m":"mme","carte":"hameau","sec":140,"ms":20000}' 'robot_g.js={"m":"survie","carte":"valbrune","sec":110,"ms":20000}' 'robot_g.js={"m":"solo","sec":160,"ms":32000}' 'glisse.js={"n":30,"chiffres":1}' 'glisse.js={"n":55,"carte":"hameau"}' 'glisse.js={"n":55,"carte":"quai7","bas":2}' 'glisse.js={"n":55,"carte":"bourg"}' 'glisse.js={"n":55,"carte":"depot9"}' 'glisse.js={"n":55,"carte":"usine","bas":2}' 'glisse.js={"n":55,"carte":"lilas"}' 'glisse.js={"n":55,"carte":"valbrune"}' 'mesure.js={"cas":1}')
for e in 1 2 3 4 5 6; do bash ../../v15/outils/refaire.sh $DOSSIER | grep refait; bash $AT fermer > /dev/null; GENRE=aveugle bash $AT ouvrir > /dev/null; r=$(bash $AT neuf mode=rien ile=2 2>&1 | tail -1 | cut -c1-300); echo "$(date -u +%T) $r"
 case "$r" in *prête*|*"ERREURS 0"*) ;; *) sleep 2; continue;; esac; m=0
 while [ ${#L[@]} -gt 0 ]; do a="${L[0]}"; o=$(timeout 175 bash $AT run essais/${a%%=*} s=160 "args=${a#*=}" 2>&1 | cut -c1-7000); echo "=== $a $(date -u +%T)"; echo "$o"; case "$o" in *"pas de page"*|*"crashed"*|*"Target closed"*) m=1; break;; esac; L=("${L[@]:1}"); done
 [ $m = 0 ] && break; done; bash $AT fermer; echo "FINI $(date -u +%T)"
