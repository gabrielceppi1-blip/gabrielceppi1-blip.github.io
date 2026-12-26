import re
D='/tmp/claude-0/s/676820219990/scratchpad/v192/manche/'
t=open(D+'Ile/page.html',encoding='utf8').read();css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',t,re.S))
open(D+'banc/banc.html','w',encoding='utf8').write('<!doctype html><meta charset=utf8><style>'+css+'</style><body><div id="ath" style="display:block"><div id="lunette"></div><div id="match"></div><div id="viseur"></div><div id="touche">+</div><canvas id="carte"></canvas></div><script>window.FICHIERS={}</script><script src="/banc.js"></script>')
