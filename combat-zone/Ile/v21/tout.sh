# bash tout.sh : everything that is left, side by side: the last assembling, the file and the link, then at the same time the true click on both, the two endings on both maps, two friends
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v21; (cd fin2; bash monte.sh | tail -2); bash ensemble/refais.sh 2>&1 | tail -6 | cut -c1-160; SEUL=1 bash fin21.sh v21 | tail -3
curl -s -o /dev/null http://127.0.0.1:8719/ || (cd $S/web; setsid nohup python3 -m http.server 8719 > /dev/null 2>&1 < /dev/null &); sleep 1
timeout 900 node clic.cjs $S/web/Ilev21.html 2 ligne 400 > clic_1.log 2>&1 & A=$!
timeout 900 node clic.cjs http://127.0.0.1:8719/legerv21/ 2 valbrune 400 > clic_2.log 2>&1 & B=$!
(cd ensemble; MINI=2600 bash lance.sh g1 'fins.js={"carte":"ligne","n":2}' 'fins.js={"carte":"valbrune","n":2,"suite":1}' 'fins.js={"carte":"valbrune","n":1}' 'fins.js={"carte":"ligne","n":2,"passe":1}' 'tour.js=[["mme",""],["rd",""],["inf",""],["esc","train"],["solo",""],["trio",""],["survie","ligne"]]' > g1.txt 2>&1) & C=$!
wait $A $B $C; for f in clic_1.log clic_2.log ensemble/g1.txt; do echo "=== $f"; cut -c1-900 $f; done; date -u +%H:%M:%S; echo FINI
