#!/bin/bash
# all the data files of the v1.5 in one folder; the bodies of the soldier last, they win over older copies
S=/tmp/claude-0/s/676820219990/scratchpad; mkdir -p $S/plus15; cp -u $S/plus/* $S/plus15/ 2>/dev/null; for a in bus ville grenade ile voix piste recharge heros; do [ -d $S/v15/$a/f ] && cp -rL $S/v15/$a/f/* $S/plus15/ 2>/dev/null; done; cp $S/v15/menus/f/police_*.woff2 $S/plus15/; cp $S/v15/musique/musique_depart.mp3 $S/plus15/
du -shL $S/plus15 | cut -f1; ls $S/plus15 | wc -l
