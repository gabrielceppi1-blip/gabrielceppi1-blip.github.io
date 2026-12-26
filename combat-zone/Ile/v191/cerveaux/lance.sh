# bash lance.sh <script.js> <args> : opens a blind page on Ile/ as it is, runs, closes
cd /tmp/claude-0/s/676820219990/scratchpad/v191/cerveaux; . ./moi.sh; GENRE=aveugle bash $AT ouvrir > /dev/null; bash $AT neuf mode=rien ile=2 2>&1 | tail -1 | cut -c1-400; timeout 178 bash $AT run essais/$1 s=172 "args=$2" 2>&1 | cut -c1-6000; bash $AT fermer; echo FINI $(date -u +%H:%M:%S)
