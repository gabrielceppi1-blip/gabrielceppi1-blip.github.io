# bash banc_c.sh script.js [json] : the same bench with the new bodies of « corps » and their changes under mine
cd /tmp/claude-0/s/676820219990/scratchpad/v191/pose; python3 fais_corr.py corps || exit 1; rm -rf IleC; mkdir IleC; cp ../Base/*.js ../Base/page.html IleC/; cp ../corps/neuf/*.js neuf/*.js IleC/; python3 - <<'P'
import json
for p in ('../corps/corr.json','corr_avec_corps.json'):
    for f,o,n in json.load(open(p,encoding='utf8')):
        t=open('IleC/'+f,encoding='utf8').read();k=t.count(o);assert k==1,(p,f,k,o[:90]);open('IleC/'+f,'w',encoding='utf8').write(t.replace(o,n))
P
for f in IleC/perso.js IleC/vue3.js; do node --input-type=module --check < $f 2>&1 | head -5; done
DF=$(realpath ../corps/f) SRC=IleC NODE_PATH=/opt/node22/lib/node_modules timeout 115 node banc/corps.cjs essais/$1 "${2:-null}" 2>&1 | grep -v "GPU stall\|three ombres" | cut -c1-1500; date -u +%H:%M:%S
