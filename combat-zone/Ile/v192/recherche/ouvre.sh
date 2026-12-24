# bash ouvre.sh a [b] : the assembled game, blind, one or two pages with a local relay
cd /tmp/claude-0/s/676820219990/scratchpad/v192/recherche; . ./moi.sh; python3 base.py | tail -1; python3 fais_corr.py || exit 1; bash ../../v15/outils/refaire.sh $DOSSIER | grep -v "^\*\*\*" | cut -c1-300; bash $AT fermer > /dev/null; echo aveugle > .genre
(AVEUGLE=1 exec setsid nohup node $DOSSIER/outils/atelier6.cjs $DOSSIER $PORT > atelier.log 2>&1 </dev/null) & for i in $(seq 1 60); do curl -s -m 1 http://127.0.0.1:$PORT/liste.json > /dev/null && break; sleep .25; done
bash $AT relais; for p in "$@"; do bash $AT neuf page=$p mode=rien ile=2 w=${W:-1280} h=${H:-720} 2>&1 | tail -1 | cut -c1-500; done; date -u +%H:%M:%S; echo PRÊT
