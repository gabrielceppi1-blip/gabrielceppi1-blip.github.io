#!/bin/bash
# The data of version 1.7: those of 1.6 (v17/donnees), then what each piece has added or changed. Says when two pieces changed the same file.
S=/tmp/claude-0/s/676820219990/scratchpad; P=$S/plus17; T=$P.vu; rm -rf $P.n $T; mkdir -p $T; cp -r $S/v17/donnees $P.n
for n in ${@:-chasse tir carte2 film_br eau_quad vue3 packs montagnes}; do [ -d $S/v17/$n/f ] || continue; c=0; for f in $S/v17/$n/f/*; do b=$(basename "$f"); if [ ! -f "$S/v17/donnees/$b" ] || ! cmp -s "$f" "$S/v17/donnees/$b"; then [ -f "$T/$b" ] && ! cmp -s "$f" "$P.n/$b" && echo "  DEUX FOIS $b : $(cat "$T/$b") puis $n"; echo $n > "$T/$b"; cp "$f" "$P.n/"; c=$((c+1)); fi; done; echo "$n : $c fichiers, $(for f in $S/v17/$n/f/*; do b=$(basename "$f"); [ "$(cat "$T/$b" 2>/dev/null)" = $n ] && stat -c %s "$f"; done | awk '{s+=$1}END{printf "%.1f Mo",s/1e6}')"; done
rm -rf $T $P; mv $P.n $P; echo "total : $(ls $P | wc -l) fichiers, $(du -sm $P | cut -f1) Mo"
