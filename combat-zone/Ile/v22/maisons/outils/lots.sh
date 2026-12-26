# bash lots.sh <house…> : 1) shells, three at a time, without the lock ; 2) the light, five houses for each turn of the lock ; 3) join, walk, delivery. Log: log/chaine.txt
export S=/tmp/claude-0/s/676820219990/scratchpad; export O=$S/v22/maisons/outils P=$S/blender/env/bin/python M=$S/v22/maisons; cd $S
coque() { [ $M/cuisson/coque_$1.pkl -nt $O/libre.py ] && grep -q "^FAIT" $M/log/c_$1.txt 2>/dev/null && return; timeout 900 $P $O/bati.py $1 > $M/log/c_$1.txt 2>&1; grep -q "^RATE" $M/log/c_$1.txt && echo "RATE $1" >> $M/log/chaine.txt; }
finit() { timeout 600 $P $O/bati.py lum $1 >> $M/log/c_$1.txt 2>&1; W=$($P $O/marche.py $1 2>&1 | grep "MARCHE\|FERMEE"); bash $O/livre.sh $1; echo "$(date -u +%H:%M) $(grep '^FAIT' $M/log/c_$1.txt | tail -1 | cut -c1-200) | $W" >> $M/log/chaine.txt; }
export -f coque finit
( printf "%s\n" "$@" | xargs -P 3 -I{} bash -c 'coque {}'; touch $M/log/coques_finies ) &
set -- "$@"; while [ $# -gt 0 ]; do
  L=""; for n in "$@"; do [ $M/cuisson/coque_$n.pkl -nt $M/log/depart ] || { [ $M/cuisson/coque_$n.pkl -nt $O/libre.py ] && grep -q "^FAIT" $M/log/c_$n.txt; } && L="$L $n"; [ $(echo $L | wc -w) -ge 8 ] && break; done
  if [ -z "$L" ]; then [ -f $M/log/coques_finies ] && break; sleep 5; continue; fi
  flock $S/v16/blender.lock timeout 1500 bash -c "for n in $L; do $P $O/cuire.py \$n 48 2>&1 | grep 'LUMIERE\|Error' >> $M/log/c_\$n.txt; done"
  printf "%s\n" $L | xargs -P 3 -I{} bash -c 'finit {}'
  R=""; for n in "$@"; do echo " $L " | grep -q " $n " || R="$R $n"; done; set -- $R
done; echo "$(date -u +%H:%M) LOTS FINIS" >> $M/log/chaine.txt
