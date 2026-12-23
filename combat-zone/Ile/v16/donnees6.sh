#!/bin/bash
# The data of version 1.6 : those of 1.5, then what each builder has added or changed.
S=/tmp/claude-0/s/676820219990/scratchpad; P=$S/plus16; rm -rf $P.n; cp -r $S/plus15 $P.n
for n in ${@:-murs nature image persos boss50 fin100}; do [ -d $S/v16/$n/f ] || continue; c=0; for f in $S/v16/$n/f/*; do b=$(basename "$f"); if [ ! -f "$S/plus15/$b" ] || ! cmp -s "$f" "$S/plus15/$b"; then cp "$f" "$P.n/"; c=$((c+1)); fi; done; echo "$n : $c fichiers"; done
rm -rf $P; mv $P.n $P; du -sm $P | cut -f1
