#!/bin/bash
# Keeps the work of the 1.7.1 in the repository (sources of the corrections, tools, tests). bash range.sh "message"
S=/tmp/claude-0/s/676820219990/scratchpad; REPO=/home/user/gabrielceppi1-blip.github.io; V=$REPO/combat-zone/Ile/v171; mkdir -p $V/moi $V/outils $V/patrouille/essais $V/multi
cd $S; cp v171/moi/*.py v171/moi/corr_*.json v171/moi/src.sh v171/moi/plan.sh v171/moi/plans.mjs $V/moi/; cp v171/outils/*.sh $V/outils/; cp v171/patrouille/*.{sh,cjs,txt} $V/patrouille/; cp v171/patrouille/essais/*.js $V/patrouille/essais/; cp v17/multi/multi.cjs v17/multi/tout.sh $V/multi/
for k in vehicules arenes zombies verif; do mkdir -p $V/$k; for j in v171/$k/corr_*.json; do [ -s $j ] && python3 -c "import json,sys;json.load(open('$j'))" 2>/dev/null && cp $j $V/$k/; done; done; find $V -type d -empty -delete
cd $REPO; git add combat-zone; git diff --cached --quiet && { echo rien; exit; }; printf '%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01EBc86qQGF9on7F62rrVUPi\n' "$1" | git commit -q -F -; timeout 100 git push -q origin claude/nice-goldberg-sjvjoy 2>&1 | tail -1; git log --oneline | head -1
