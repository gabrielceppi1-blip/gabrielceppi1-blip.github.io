export S=/tmp/claude-0/s/676820219990/scratchpad; export O=$S/v22/maisons/outils P=$S/blender/env/bin/python M=$S/v22/maisons; cd $S
finit() { timeout 600 $P $O/bati.py lum $1 >> $M/log/c_$1.txt 2>&1; W=$($P $O/marche.py $1 2>&1 | grep "MARCHE"); bash $O/livre.sh $1; echo "$(date -u +%H:%M) $(grep '^FAIT' $M/log/c_$1.txt | tail -1 | cut -c1-200) | $W" >> $M/log/chaine.txt; }
export -f finit
for L in "maison_min_01 maison_san_01 maison_val_13 maison_val_14" "maison_val_15 maison_val_18 maison_val_19 maison_val_20" "maison_val_21 maison_val_22 maison_val_23"; do
 [ $(date -u +%H%M) -gt 0158 ] && break
 flock $S/v16/blender.lock timeout 1200 bash -c "for n in $L; do $P $O/cuire.py \$n 24 2>&1 | grep 'LUMIERE\|Error' >> $M/log/c_\$n.txt; done"; printf "%s\n" $L | xargs -P 3 -I{} bash -c 'finit {}'
done; echo "$(date -u +%H:%M) FIN" >> $M/log/chaine.txt
