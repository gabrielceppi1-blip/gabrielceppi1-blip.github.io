# bash chaine.sh <samples> <house…> : shell, light of the rooms, walk, delivery ; two houses at a time, the light one by one. Log: log/chaine.txt
S=/tmp/claude-0/s/676820219990/scratchpad; O=$S/v22/maisons/outils; export S O SPP=$1; shift; cd $S
un() { P=$S/blender/env/bin/python; L=$S/v22/maisons/log/c_$1.txt; timeout 900 $P $O/bati.py $1 > $L 2>&1; if grep -q "^RATE" $L; then echo "RATE $1" >> $S/v22/maisons/log/chaine.txt; return; fi
 if [ -f $S/v22/maisons/cuisson/lum_$1.json ] && ! grep -q "floors 0" $L; then flock $S/v16/blender.lock timeout 900 $P $O/cuire.py $1 $SPP 2>&1 | grep "LUMIERE\|Error" >> $L; timeout 600 $P $O/bati.py lum $1 >> $L 2>&1; fi
 W=$($P $O/marche.py $1 2>&1 | grep "MARCHE\|FERMEE"); bash $O/livre.sh $1; echo "$(date -u +%H:%M) $(grep '^FAIT' $L | tail -1 | cut -c1-200) | $W" >> $S/v22/maisons/log/chaine.txt; }
export -f un; printf "%s\n" "$@" | xargs -P 2 -I{} bash -c 'un {}'
