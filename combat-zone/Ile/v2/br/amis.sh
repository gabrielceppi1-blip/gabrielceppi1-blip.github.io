# bash amis.sh <journal> '{ARG}' … : two or three blind pages through the local relay; each ARG is one whole scenario on the same pages
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v2/br; . ./moi.sh; AT=$S/v2/br/outils/at.sh; export DOSSIER=$S/v2/br/amis PORT=9834; O=$S/v2/br/log/$1.log; shift; : > $O
libre(){ bash $S/v191/outils/qui.sh | tail -2 | head -1; }
[ -z "$SUITE" ] && bash refais.sh br/amis >> $O; NP=${NP:-3}; L="a b c"; [ $NP = 2 ] && L="a b"
[ -z "$SUITE" ] && { for i in $(seq 1 300); do [ "$(libre)" -gt ${MINI:-4300} ] && break; sleep 3; done; bash $AT fermer >/dev/null; GENRE=aveugle bash $AT ouvrir >> $O; bash $AT relais >> $O; }
for p in ${PAGES_:-$L}; do for i in $(seq 1 100); do [ "$(libre)" -gt 2600 ] && break; sleep 2; done; PRIO=1 bash $AT neuf page=$p mode=rien ile=2 w=900 h=520 2>&1 | tail -2 | tr '\n' ' ' | cut -c1-300 >> $O; echo >> $O; done
for g in "$@"; do echo "######## $g $(date -u +%H:%M:%S)" >> $O; { echo "const ARG=$g;"; cat $S/v2/br/essais/_mes.js $S/v2/br/essais/${SCR:-amis.js}; } > $S/v2/br/essais/_run_amis.js; : > log/journal_amis.log; timeout 295 bash $AT script $S/v2/br/essais/_run_amis.js s=290 2>&1 | cut -c1-3000 > log/.amis; cat log/journal_amis.log | cut -c1-1500 >> $O; cat log/.amis >> $O; done
bash $AT fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
