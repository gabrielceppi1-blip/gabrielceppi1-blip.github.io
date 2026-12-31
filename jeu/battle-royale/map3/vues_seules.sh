#!/bin/bash
# vues_seules.sh NOM FICHIER_DE_VUES [ATTENDRE] : photos nettes de l'etat deja pose et prepare, sans rien refaire
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; for i in $(seq 400); do [ -z "$3" ] && break; grep -q '^FINI' jeu/sortie/$3.suite && break; sleep 3; done; mkdir -p jeu/sortie/$1; cp "$2" jeu/sortie/$1.vues; REDUIT=1 bash avant_envoi.sh $1 vues > jeu/sortie/$1.suite 2>&1; echo FINI >> jeu/sortie/$1.suite
