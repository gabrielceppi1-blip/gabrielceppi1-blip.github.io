#!/bin/bash
# envoie_seul.sh NOM VERSION "message" : la partie entiere NOM_br59 vient de passer sur CE programme (verifie : plus recente que m2.js, 0 erreur) ; met en ligne sans la rejouer
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io; O=jeu/sortie/$1.envoi_suite; : > $O; L=jeu/sortie/$1_br59.log
[ $L -nt jeu/sortie/m2.js ] && [ $L -nt fichiers.json ] && grep -q "bilan" $L && grep -q "ERREURS 0" $L && ! grep -q "PAGE MORTE\|avis m2\|CONTEXT_LOST" $L || { echo "PARTIE RATEE OU TROP VIEILLE : rien envoye" >> $O; exit 1; }
timeout 900 python3 jeu/outils/publier.py --normal --fichiers br_solo.webp br_duo.webp br_trio.webp contrat_prime.webp contrat_zone.webp contrat_cible.webp --retirer ../poids --liste fichiers.json --version $2 --en-ligne "$3" > jeu/sortie/$1.envoi 2>&1; tail -1 jeu/sortie/$1.envoi | cut -c1-200 >> $O
for i in $(seq 60); do curl -s --max-time 30 "https://gabrielceppi1-blip.github.io/combat/?x=$RANDOM" | grep -q "v${2//./\\.}<" && { echo "EN LIGNE $2 $(date -u +%H:%M)" >> $O; break; }; sleep 8; done
echo "programme en ligne $(curl -s https://gabrielceppi1-blip.github.io/combat/m2.js | md5sum | cut -c1-32) attendu $(md5sum jeu/sortie/m2.js | cut -c1-32)" >> $O; echo FINI >> $O
