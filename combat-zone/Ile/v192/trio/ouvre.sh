# bash ouvre.sh : rebuilt, a blind page, in the background (log/ouvre.log)
cd /tmp/claude-0/s/676820219990/scratchpad/v192/trio; . ./moi.sh; python3 fais_corr.py; bash $AT fermer; bash ../../v15/outils/refaire.sh $DOSSIER; GENRE=${G:-aveugle} bash $AT ouvrir; bash $AT neuf mode=rien ile=2 w=${W:-1920} h=${H:-1080}; date -u; echo PRET
