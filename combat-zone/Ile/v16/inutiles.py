# Which files of the page nobody names: python3 -I inutiles.py page.html
import re,base64,sys,collections
h=open(sys.argv[1],encoding='utf8').read();R=re.compile(r'<script type="b" data-f="([^"]*)">([^<]*)</script>');F=[(m[1],m.start(2),m.end(2)) for m in R.finditer(h)]
fin=max(e for _,_,e in F);code=h[fin:]+h[:F[0][1]];txt=[code]
for n,a,b in F:
    if n.endswith('.json'): txt.append(base64.b64decode(h[a:b]).decode('utf8','replace'))
T='\n'.join(txt);L=[]
for n,a,b in F:
    if n.endswith('.json'): continue
    base=n.rsplit('.',1)[0]
    if n in T or ('"'+base+'"') in T or ("'"+base+"'") in T or base in T: continue
    L.append((b-a,n))
L.sort(reverse=True);print(len(F),'fichiers,',len(L),'jamais nommés,',round(sum(s for s,_ in L)/1e6,1),'Mo');print([(n,round(s/1e6,2)) for s,n in L[:60]])
