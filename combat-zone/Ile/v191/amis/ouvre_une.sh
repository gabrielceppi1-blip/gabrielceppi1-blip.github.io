# bash ouvre_une.sh <page> : one page more, in the common queue
cd /tmp/claude-0/s/676820219990/scratchpad/v191/amis; . ./moi.sh; for k in 1 2 3; do bash $AT neuf page=$1 mode=rien ile=2 w=900 h=520 2>&1 | cut -c1-300; bash $AT pages | grep -q $1 && break; done; echo OUVERT $(date -u +%H:%M:%S)
