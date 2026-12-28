#!/bin/bash
# essai_seul.sh NOM VERSION "LIEUX…" FICHIER_DE_VUES : comme envoi_net.sh mais n'envoie rien : pose, prepare, photos nettes. Attend que l'envoi precedent ($5.suite) ait fini.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=$1; O=jeu/sortie/$N.suite; export CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io
for i in $(seq 500); do [ -z "$5" ] && break; grep -q '^FINI' jeu/sortie/$5.suite && break; sleep 5; done
: > $O; mkdir -p jeu/sortie/$N; rm -f $S/equipes/rue/donnees/avant_vt.npz; python3 -u pose_lieux.py $3 > pose.out 2>&1; grep -q " fichiers " pose.out || { echo "POSE RATEE" >> $O; exit 1; }
python3 ../transport/outils/vues_objets.py etat/pret $4 > jeu/sortie/$N.vues; python3 jeu/outils/publier.py --normal --retirer ../place/donnees --liste fichiers.json --version $2 2>&1 | tail -1 >> $O
REDUIT=1 bash avant_envoi.sh $N vues >> $O 2>&1; echo FINI >> $O
