#!/bin/bash
# fin272.sh <group> "<pieces>" "<places>" [no colour] : full shade into modeles/, controls and colours into essai/<group>.*, witness essai/<group>.fini (en cours, then ok)
O=$(cd "$(dirname "$0")" && pwd); cd $O; export SORTIE27=$O/../modeles; E=$O/../essai; g=$1; echo "en cours" > $E/$g.fini
for q in $2; do ./py.sh batir27.py $q; done > $E/$g.bat 2>&1
for q in $3; do ./py.sh controle27.py $q; done > $E/$g.ctl 2>&1
[ -z "$4" ] && ./py.sh couleur272.py $2 > $E/$g.coul 2>&1; echo ok > $E/$g.fini
