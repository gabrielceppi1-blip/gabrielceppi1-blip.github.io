#!/bin/bash
# tour.sh <GB of free memory needed> <command…> : two places for the pages of all the teams. The one who has waited the longest and whose memory is there goes first; one place at most for each team (folder) at a time. The place is given back when the command ends.
G=$1; shift; D=${TOUR_D:-/tmp/claude-0/s/676820219990/scratchpad/v25}; F=$D/file_tours; mkdir -p "$F"
E=$(echo "$PWD $*" | grep -oE 'v2[56]/[a-z0-9_]+' | head -1 | cut -d/ -f2); E=${E:-autre}; N=$(date +%s%N).$$.$G.$E; T=$F/$N; : > "$T"; trap 'unlink "$T" 2>/dev/null' EXIT
libre(){ free -m | awk 'NR==2{print $7}'; }
moi(){ local m=$(libre) t p g e; [ $(( $(date +%s) - $(stat -c %Y "$F/.dernier" 2>/dev/null || echo 0) )) -ge ${TOUR_P:-25} ] || return 1
 # the island goes first (order of 26 Dec): nobody else starts while its team waits
 if [ "$E" != tout27 ]; then for t in $(ls "$F" | grep "\.tout27$"); do IFS=. read -r _ p g e <<<"$t"; kill -0 $p 2>/dev/null && return 1; done; fi
 for t in $(ls "$F" | sort -n); do IFS=. read -r _ p g e <<<"$t"; kill -0 $p 2>/dev/null || { unlink "${F:?}/${t:?}" 2>/dev/null; continue; }; [ "$E" = tout27 ] && [ "$t" != "$N" ] && continue; [ -e "$F/.en.$e" ] && kill -0 $(cat "$F/.en.$e") 2>/dev/null && continue; [ $m -gt $((g*1000)) ] || continue; [ "$t" = "$N" ]; return; done; return 1; }
while :; do if moi; then for L in lourd lourd2; do exec 8>>"$D/$L.lock"
   if flock -n 8; then touch "$F/.dernier"; echo $$ > "$F/.en.$E"; unlink "$T"; "$@" 8>&-; r=$?; unlink "$F/.en.$E"; exec 8>&-; exit $r; fi; exec 8>&-; done; fi; sleep $((2+RANDOM%2)); done
