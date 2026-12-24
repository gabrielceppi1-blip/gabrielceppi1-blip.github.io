# bash page.sh : one blind page of this workshop, kept open (bash ferme.sh closes it)
cd /tmp/claude-0/s/676820219990/scratchpad/v192/atouts; . ./moi.sh; bash $AT fermer; bash ../../v15/outils/refaire.sh $DOSSIER | tail -1; GENRE=${G:-aveugle} bash $AT ouvrir; bash $AT neuf mode=rien ile=2 w=${LW:-1280} h=${LH:-720} 2>&1 | tail -1 | cut -c1-700; date -u +%H:%M:%S
