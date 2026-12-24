# bash livre.sh <house…> : puts them in pret/ by rename
S=/tmp/claude-0/s/676820219990/scratchpad/v22
for n in "$@"; do for e in bin json; do cp $S/maisons/sortie/$n.$e $S/pret/.$n.$e.tmp && mv $S/pret/.$n.$e.tmp $S/pret/$n.$e; done; [ -f $S/maisons/sortie/lum_$n.webp ] && cp $S/maisons/sortie/lum_$n.webp $S/pret/.lum_$n.tmp && mv $S/pret/.lum_$n.tmp $S/pret/lum_$n.webp; done; true
