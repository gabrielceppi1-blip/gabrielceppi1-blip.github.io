"""python3 credits192.py : adds what the eight maps of the 1.9.2 have taken to CREDITS.md (once)."""
import os
N='/tmp/claude-0/s/676820219990/scratchpad/v192/';P='/home/user/gabrielceppi1-blip.github.io/combat-zone/CREDITS.md'
t=open(P,encoding='utf8').read();a='## Programmes libres'
assert t.count(a)==1
if '## Version 1.9.2' in t: t=t[:t.index('## Version 1.9.2')]+t[t.index(a):]
s='## Version 1.9.2\n'
for d,n in(('cloitre','Le Cloître'),('rotonde','La Rotonde'),('serre','La Grande Serre'),('toits','Toits Blancs'),('chai','Le Chai'),('train','Le Rapide de 22 h 10'),('palace','Lendemain de Bal'),('theatre','Dernier Acte')):
    f=N+'cartes/'+d+'/credits.txt'
    if os.path.exists(f): s+=f'### {n}\n'+''.join('- '+l.strip().lstrip('- ')+'\n' for l in open(f,encoding='utf8') if l.strip())
t=t.replace(a,s+'\n'+a);open(P,'w',encoding='utf8').write(t);print(len(s),'signes')
