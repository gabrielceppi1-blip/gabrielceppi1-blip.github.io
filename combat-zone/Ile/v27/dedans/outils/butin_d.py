"""Le butin de chaque piece redevient mot pour mot celui de lieux2 (les places ont ete gardees libres)."""
import json,os
D='/tmp/claude-0/s/676820219990/scratchpad/v27/';n=0
for f in sorted(os.listdir(D+'dedans/modeles')):
    p=D+'lieux2/modeles/'+f
    if f.endswith('.json') and os.path.exists(p):
        a=json.load(open(D+'dedans/modeles/'+f));b=json.load(open(p))['butin']
        if a['butin']!=b: a['butin']=b;json.dump(a,open(D+'dedans/modeles/'+f,'w'),separators=(',',':'));n+=1;print('butin rendu',f)
print(n)
