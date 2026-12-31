"""index.py : refait FICHIERS.md dans chaque dossier de jeu/ (après avoir ajouté, enlevé ou déplacé un fichier de code)."""
import os,re
J=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
for d in sorted(os.listdir(J)):
    p=J+d+'/code/'
    if d in('sortie','en-attente') or not os.path.isdir(p): continue
    L=[]
    for f in sorted(os.listdir(p)):
        t=open(p+f,encoding='utf8').read();m=re.search(r'^\s*(?://|/\*+)\s*(.*)',t[:1500],re.M);c=(m.group(1) if m else '').strip();c=re.split(r'(?<=[a-z0-9)])[.:;] ',c)[0][:110]
        L.append('- `%s` (%d Ko) %s'%(f,max(1,round(len(t.encode())/1000)),c))
    open(J+d+'/FICHIERS.md','w',encoding='utf8').write('# Fichiers de « %s »\nRefait par `jeu/outils/index.py`. Les gros fichiers se lisent par morceaux (grep, sed -n).\n'%d+'\n'.join(L)+'\n')
