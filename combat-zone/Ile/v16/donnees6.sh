#!/bin/bash
# The data of version 1.6 : those of 1.5, then what each builder has added or changed, then mine (final/f). Says when two builders changed the same file.
S=/tmp/claude-0/s/676820219990/scratchpad; P=$S/plus16; T=$P.vu; rm -rf $P.n $T; mkdir -p $T; cp -r $S/plus15 $P.n
for n in ${@:-murs nature image persos boss50 fin100 final}; do [ -d $S/v16/$n/f ] || continue; c=0; for f in $S/v16/$n/f/*; do b=$(basename "$f"); if [ ! -f "$S/plus15/$b" ] || ! cmp -s "$f" "$S/plus15/$b"; then [ -f "$T/$b" ] && ! cmp -s "$f" "$P.n/$b" && echo "  DEUX FOIS $b : $(cat "$T/$b") puis $n"; echo $n > "$T/$b"; cp "$f" "$P.n/"; c=$((c+1)); fi; done; echo "$n : $c fichiers, $(for f in $S/v16/$n/f/*; do b=$(basename "$f"); [ "$(cat "$T/$b" 2>/dev/null)" = $n ] && stat -c %s "$f"; done | awk '{s+=$1}END{printf "%.1f Mo",s/1e6}')"; done
rm -rf $T $P; mv $P.n $P; echo "total : $(ls $P | wc -l) fichiers, $(du -sm $P | cut -f1) Mo"
