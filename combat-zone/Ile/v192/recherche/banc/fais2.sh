S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v192/recherche; [ -f Ile/_banc_entree.js ] || cp banc/_banc_entree.js Ile/; NODE_PATH=$S/view/node_modules:$S/net/node_modules $S/web/npm/node_modules/.bin/esbuild Ile/_banc_entree.js --bundle --format=iife --charset=utf8 --log-level=warning --loader:.html=text --outfile=banc/banc2.js 2>&1 | head -20
python3 - <<'P'
import re
D='/tmp/claude-0/s/676820219990/scratchpad/v192/recherche/'
t=open(D+'Ile/page.html',encoding='utf8').read();css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',t,re.S));body=t[t.index('<body'):];body=re.sub(r'<script.*?</script>','',body,flags=re.S)
open(D+'banc/page2.html','w',encoding='utf8').write('<!doctype html><meta charset=utf8><script>window.FICHIERS={}</script><style>'+css+'</style>'+body+'<script src="/banc2.js"></script>')
P
ls -la banc/banc2.js | cut -c20-90
