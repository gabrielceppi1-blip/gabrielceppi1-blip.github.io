# bash banc/fais_banc.sh : the screens alone, on a still picture, with false players
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v192/manche; cd $D/banc/src; cp $D/neuf/*.js . ; cp $D/Ile/affiche.js affiche.js
cat > menu.js <<'X'
export const EMB=__EMB__;
X
python3 - <<'P'
import re
t=open('/tmp/claude-0/s/676820219990/scratchpad/v192/manche/Ile/menu.js',encoding='utf8').read()
i=t.index('export const EMB={')+len('export const EMB=');k=0;j=i
q=None
while True:
    ch=t[j]
    if q:
        if ch=='\\': j+=1
        elif ch==q: q=None
    elif ch in "'`\"": q=ch
    elif ch=='{': k+=1
    elif ch=='}':
        k-=1
        if not k: break
    j+=1
p='menu.js';s=open(p,encoding='utf8').read().replace('__EMB__',t[i:j+1]);open(p,'w',encoding='utf8').write(s)
m=open('monde.js','w',encoding='utf8');m.write("import * as T from 'three';export const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);export const bytes=n=>window.FICHIERS[n];\n")
P
cp ../banc_ecrans.js .; NODE_PATH=$S/view/node_modules:$S/net/node_modules $S/web/npm/node_modules/.bin/esbuild banc_ecrans.js --bundle --format=iife --charset=utf8 --log-level=warning --outfile=$D/banc/banc.js && ls -la $D/banc/banc.js
