# bash banc/fais.sh : the screens alone (no game), one light page
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v192/recherche; cd $D; . ./moi.sh; python3 fais_corr.py || exit 1; bash ../../v15/outils/refaire.sh $DOSSIER 2>&1 | grep -v "^\*\*\*" | head -5; rm -rf banc/src; mkdir -p banc/src; cp Ile/{affiche,autour,attente,presence,insignes,feuilles}.js banc/src/; grep '^export const \(niveauDe\|chiffre\)' Ile/manche.js > banc/src/manche.js; echo "export const bytes=n=>window.FICHIERS[n];export const v3=()=>0;" > banc/src/monde.js; cp banc/ecrans.js banc/src/
python3 - <<'P'
import re
D='/tmp/claude-0/s/676820219990/scratchpad/v192/recherche/'
t=open(D+'Ile/page.html',encoding='utf8').read();css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',t,re.S));fe=open(D+'Ile/feuilles.js',encoding='utf8').read();sa=open(D+'Ile/salon.js',encoding='utf8').read();m=re.search(r'const CSS=`(.*?)`',sa,re.S).group(1)
u=lambda s:re.sub(r'(-?\d*\.?\d+)u\b',r'calc(\1*var(--u))',s)
en=re.search(r'const CSS=`(.*?)`\.replace',open(D+'Ile/entree.js',encoding='utf8').read(),re.S).group(1)
g=[l for l in fe.split('\n') if l.startswith('#cherche')]
open(D+'banc/page.html','w',encoding='utf8').write('<!doctype html><meta charset=utf8><script>window.CZ_RAPIDE=1;window.FICHIERS={}</script><style>'+css+u(en)+u('\n'.join(g))+m+'</style><body><script src="/banc.js"></script>')
P
NODE_PATH=$S/view/node_modules:$S/net/node_modules $S/web/npm/node_modules/.bin/esbuild banc/src/ecrans.js --bundle --format=iife --charset=utf8 --log-level=warning --outfile=banc/banc.js && ls -la banc/banc.js | cut -c20-80
