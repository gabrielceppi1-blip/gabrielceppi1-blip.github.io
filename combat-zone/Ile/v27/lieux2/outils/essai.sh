#!/bin/bash
# essai.sh "<pieces>" "<places to control>" "<pieces for colour>" out cols w h "<rendered things>" views… : quick turn, everything in essai/
O=$(cd "$(dirname "$0")" && pwd); cd $O; export SORTIE27=${SORTIE27:-$O/../essai}; E=$O/../essai; P=$1; K=$2; C=$3; out=$4; c=$5; w=$6; h=$7; R=$8; shift 8
[ -n "$P" ] && ./py.sh batir27.py $P ${FIN:-vite} 2>&1 | grep -v "^DOORS.*steepest 0$" | cut -c1-700
[ -n "$K" ] && ./py.sh controle27.py $K > $E/c.txt 2>&1; [ -n "$K" ] && grep -vE "^   |^RAYS.*zz" $E/c.txt | cut -c1-${CUT:-330}
[ -n "$C" ] && ./py.sh couleur272.py $C 2>&1 | sed 's/near.*| //'
[ -n "$R" ] && ./py.sh rendu27.py $E/$out $c $w $h $R -- "$@" 2>&1 | grep -E "Error|NO PIC" | sort -u | head -5
