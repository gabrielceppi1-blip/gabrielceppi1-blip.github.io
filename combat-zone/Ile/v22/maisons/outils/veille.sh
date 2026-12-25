# waits for the end of fin.sh (it delivers each house by rename itself), then says so in PRET.md
M=/tmp/claude-0/s/676820219990/scratchpad/v22
while pgrep -f "v22/maisons/outils/fin.sh" > /dev/null; do sleep 20; done
L=$(for n in 15 18 19 20 21 22 23; do grep -q "^01:[3-5].*maison_val_$n \|^0[2-9]:.*maison_val_$n " $M/maisons/log/chaine.txt || echo -n "maison_val_$n "; done)
echo "
## M2, lumières finies ($(date -u +%H:%M) UTC) : tout est dans pret/. Gardent leur première lumière : ${L:-aucune}" >> $M/PRET.md
