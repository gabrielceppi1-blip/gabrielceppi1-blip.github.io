# takes every file of the delivered page out (json, bin sizes...) into etude/page/ : names as they are
import re,os,sys,json
S='/tmp/claude-0/s/676820219990/scratchpad'; sys.path.insert(0,S+'/v2/Tout192')
from dense import lit; from html import unescape; from zlib import decompress
t=open(S+'/web/Ilev192.html','rb').read(); O=S+'/v2/menage/etude/page'; os.makedirs(O,exist_ok=True); T={}
for m in re.finditer(rb'<script type="b"( data-z)? data-n="(\d+)" data-f="([^"]+)">([^<]*)</script>',t):
    n=unescape(m[3].decode()); d=lit(m[4],int(m[2])); d=decompress(d) if m[1] else bytes(d)
    open(O+'/'+n,'wb').write(d); T[n]=[len(m[0]),len(d)]
json.dump(T,open(S+'/v2/menage/etude/tailles.json','w'))
i=t.index(b'window.CZ_JEU=()=>{'); j=t.index(b'};CZ_PLI.then(',i); print(len(T),'programme',(j-i)/1e6,'page html',(len(t)-sum(v[0] for v in T.values())-(j-i))/1e6)
