S=/tmp/claude-0/s/676820219990/scratchpad; for i in $(seq 1 200); do grep -q FINI $S/v2/temps_menu.log && break; sleep 3; done; grep "==\|menu visible\|prête" $S/v2/temps_menu.log
bash $S/v2/brf/amis.sh f3 '{"pages":["a","b","c"],"m":"trio","fin":"victoire","relance":1,"joue":10}' '{"pages":["a","b","c"],"m":"trio","fin":"part_a","joue":6,"ferme":1}' >/dev/null 2>&1; NP=2 bash $S/v2/brf/amis.sh f2 '{"pages":["a","b"],"m":"duo","fin":"part_b","joue":8}' >/dev/null 2>&1
P=9891 NP=2 bash $S/v2/zomf/coop.sh z2 coop.js '{"carte":"ligne","de":5,"manches":10,"ms":90000,"im":1,"k":10,"lent":1,"mem":1,"part":"b"}' >/dev/null 2>&1
for f in brf/log/f3 brf/log/f2 zomf/log/z2; do echo "=== $f"; cut -c1-420 $S/v2/$f.log | tail -26; done; date -u +%H:%M; echo FINI
