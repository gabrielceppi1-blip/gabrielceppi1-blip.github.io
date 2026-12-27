"""poids.py <dossier> : poids en ligne (zlib 7, comme lien.py) des pieces d'ici moins celles deja en ligne (lieux2, lieux), images neuves comprises."""
import os,sys,zlib,json
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v27/dedans/';M=sys.argv[1].rstrip('/')+'/';z=lambda p:len(zlib.compress(open(p,'rb').read(),7));n=o=0;L=[]
for f in sorted(os.listdir(M)):
    if os.path.islink(M+f) or not f.endswith(('.bin','.json')): continue
    a=z(M+f);p=next((q for q in(S+'v27/lieux2/modeles/'+f,S+'v27/lieux/modeles/'+f) if os.path.exists(q)),None);b=z(p) if p else 0;n+=a;o+=b;L.append((a-b,f))
im=sum(os.path.getsize(D+'images/'+f) for f in os.listdir(D+'images') if f.startswith(('dd_','sapin27_')));js=sum(os.path.getsize(D+'neuf/'+f) for f in os.listdir(D+'neuf'))
print('pieces %.1f Mo, avant %.1f, ecart %+.1f ; images %.1f ; programme %.2f ; TOTAL %+.1f Mo'%(n/1e6,o/1e6,(n-o)/1e6,im/1e6,js/1e6,(n-o+im+js)/1e6));print([(f,round(a/1e6,2)) for a,f in sorted(L,reverse=True)[:8]])
