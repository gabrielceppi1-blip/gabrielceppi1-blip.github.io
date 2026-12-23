# My own last joins on the assembled sources of version 1.6. python3 moi6.py <Ile/>
import sys,os,re,json; S='/tmp/claude-0/s/676820219990/scratchpad/'; sys.path.insert(0,S+'v15/outils')
from ed import ed
R=sys.argv[1]
# The number of the version, everywhere
for f in('page.html','jeu.js','menu.js','android/AndroidManifest.xml'):
    p=R+f
    if not os.path.exists(p): continue
    t=open(p,encoding='utf8').read();n=t.count('v1.5')+t.count('versionName="1.5"');t=t.replace('v1.5','v1.6').replace('versionName="1.5"','versionName="1.6"');open(p,'w',encoding='utf8').write(t);print(f,n,'numéros')
ed(R+'jeu.js',[(".join('.')+'-5'",".join('.')+'-6'")])
