#!/bin/bash
# duo.sh [PROG] : la partie a deux fenetres ; s'arrete si la machine n'a plus 900 Mo de libres
cd "$(dirname "$0")"; rm -f jeu/sortie/t_duo.garde
(for i in $(seq 230); do a=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo); [ $a -lt 900 ] && { pkill -f "page.cjs.*t_duo.log"; echo "ARRET memoire $a" >> jeu/sortie/t_duo.garde; break; }; sleep 5; [ $i -gt 8 ] && grep -q "^FINI" jeu/sortie/t_duo.log 2>/dev/null && break; done) &
env ${1:+PROG=$1} PORT=8791 CHEF=1 VIDE=1 REDUIT=8 LARGE=320 HAUT=180 AVANT='window.CZ_VISITE=false' MAXS=1100 HASH= bash jeu/outils/essai.sh t_duo duo >/dev/null 2>&1; cat jeu/sortie/t_duo.garde 2>/dev/null; grep -v "##" jeu/sortie/t_duo.log | tail -45 | cut -c1-240
