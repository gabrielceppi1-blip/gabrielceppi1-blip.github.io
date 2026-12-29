#!/bin/bash
# joue_puis_envoie.sh NOM VERSION "message" : partie entiere sur l'etat deja pose et prepare ; sans erreur, mise en ligne
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; O=jeu/sortie/$1.envoi_suite; : > $O
exec 9>>$S/v16/calcul1.lock; flock 9  # les 3 places : la machine a manque de memoire le 29 dec. a 7 h 52
bash avant_envoi.sh $1 br59 >> $O 2>&1 9>&-; exec 9>&-; L=jeu/sortie/$1_br59.log
grep -q "bilan" $L && grep -q "ERREURS 0" $L && ! grep -q "PAGE MORTE" $L && ! grep -q "avis m2" $L && ! grep -q "CONTEXT_LOST" $L || { echo "PARTIE RATEE : rien envoye" >> $O; exit 1; }
timeout 900 python3 jeu/outils/publier.py --normal --retirer ../place/donnees --liste fichiers.json --version $2 --en-ligne "$3" > jeu/sortie/$1.envoi 2>&1; tail -1 jeu/sortie/$1.envoi | cut -c1-100 >> $O
for i in $(seq 60); do curl -s --max-time 30 "https://gabrielceppi1-blip.github.io/combat/?x=$RANDOM" | grep -q "v${2//./\\.}<" && { echo "EN LIGNE $2 $(date -u +%H:%M)" >> $O; break; }; sleep 8; done
echo "programme en ligne $(curl -s https://gabrielceppi1-blip.github.io/combat/m2.js | md5sum | cut -c1-32) attendu $(md5sum jeu/sortie/m2.js | cut -c1-32)" >> $O
