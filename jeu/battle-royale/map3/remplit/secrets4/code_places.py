"""code_places.py <quetes_places.js> : recopie places4.json dans l'export SECRETS du fichier. Relancable."""
import sys,os,re
f=sys.argv[1];t=open(f,encoding='utf8').read();t=re.sub(r'\nexport const SECRETS=.*','',t).rstrip('\n')
open(f,'w',encoding='utf8').write(t+'\nexport const SECRETS='+open(os.path.dirname(os.path.abspath(__file__))+'/places4.json',encoding='utf8').read()+';\n')
