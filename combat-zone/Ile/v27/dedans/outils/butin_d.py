"""butin_d.py [dossier] : le butin de chaque piece redevient mot pour mot celui de lieux2 / lieux (les places ont ete gardees libres)."""
import json,os,sys
D='/tmp/claude-0/s/676820219990/scratchpad/v27/';M=(sys.argv[1] if len(sys.argv)>1 else D+'dedans/modeles').rstrip('/')+'/';n=0
for f in sorted(os.listdir(M)):
    p=next((q for q in(D+'lieux2/modeles/'+f,D+'lieux/modeles/'+f) if os.path.exists(q)),None)
    if f.endswith('.json') and p and not os.path.islink(M+f):
        a=json.load(open(M+f));b=json.load(open(p))['butin']
        if a['butin']!=b: a['butin']=b;json.dump(a,open(M+f,'w'),separators=(',',':'));n+=1;print('butin rendu',f)
print(n)
