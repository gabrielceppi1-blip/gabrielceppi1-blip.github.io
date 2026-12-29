#!/bin/bash
# prepare_version.sh NOM [lieux du test de butin] : attend l'essai en cours, prépare l'envoi à blanc (avec le ménage), puis butin et partie entière sur la version exacte
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final
CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io python3 jeu/outils/publier.py --normal --retirer ../place/donnees --liste fichiers.json 2>&1 | grep -v "^GARD" | tail -c 700 > jeu/sortie/$1.prep
pkill -f "final/jeu/outils/serveur.py 8791"; rm -f jeu/sortie/refus.txt
exec flock $S/v25/lourd.lock flock $S/v25/lourd2.lock bash -c "CHEF=1 HASH= VIDE=1 PORT=8791 LIEUX='$2' bash jeu/outils/essai.sh $1b butin; CHEF=1 HASH= VIDE=1 PORT=8791 bash jeu/outils/essai.sh $1 br59,evo"
