# bash page.sh : one page (small pictures) for all the tests; waits its turn, several times if needed
cd /tmp/claude-0/s/676820219990/scratchpad/v191/mouvement; . ./moi.sh; export TMPDIR=/dev/shm/mvt; bash ../../v15/outils/refaire.sh $DOSSIER | grep refait; bash $AT fermer > /dev/null; GENRE=leger bash $AT ouvrir
for i in 1 2 3 4 5 6; do r=$(bash $AT neuf mode=rien ile=2 w=960 h=540 2>&1 | tail -1 | cut -c1-300); echo "$(date -u +%T) $r"; case "$r" in *"PAS ASSEZ"*) GENRE=leger bash $AT ouvrir > /dev/null; sleep 3;; *) echo PRETE; break;; esac; done
