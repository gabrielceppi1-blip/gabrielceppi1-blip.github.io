#!/bin/bash
# tout_sf.sh mat|kit|signes|bat [noms]|tout : fabrique par le verrou commun
S=/tmp/claude-0/s/676820219990/scratchpad;cd $S/equipes/hopital29/donnees;PY="bash $S/v27/lieux2/outils/py.sh"
case $1 in mat) $PY matieres_sf.py;; signes) $PY signes_sf.py;; kit) $PY kit_sf.py;; bat) shift;$PY bat_sf.py "$@"|grep -v sf_porte|cut -c1-160;; tout) $PY matieres_sf.py;$PY signes_sf.py;$PY kit_sf.py|grep -v FAIT;$PY bat_sf.py|grep -v sf_porte|cut -c1-160;; esac; echo FINI
