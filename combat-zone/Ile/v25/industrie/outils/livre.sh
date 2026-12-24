# bash livre.sh <pieces…> : puts them in S/v25/pret/industrie by rename
S=/tmp/claude-0/s/676820219990/scratchpad/v25; D=$S/pret/industrie; mkdir -p $D
p(){ cp "$1" "$D/.$(basename $1).tmp" && mv "$D/.$(basename $1).tmp" "$D/$(basename $1)"; }
for n in "$@"; do for e in bin json; do p $S/industrie/sortie/$n.$e; done; done
for f in $S/industrie/sortie/ind_*.webp $S/industrie/neuf/industrie.js $S/industrie/corr_industrie.json $S/industrie/remplace.json $S/industrie/ajouts.json $S/industrie/credits.txt; do [ -f $f ] && p $f; done; du -sh $D; ls $D | wc -l
