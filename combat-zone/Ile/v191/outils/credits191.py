"""python3 credits191.py : adds what the workshops of the 1.9.1 have taken to CREDITS.md (once)."""
import os
N='/tmp/claude-0/s/676820219990/scratchpad/v191/';P='/home/user/gabrielceppi1-blip.github.io/combat-zone/CREDITS.md'
t=open(P,encoding='utf8').read();a='## Programmes libres'
assert t.count(a)==1
if '## Version 1.9.1' in t: t=t[:t.index('## Version 1.9.1')]+t[t.index(a):]
s='## Version 1.9.1\n'
for d,n in(('corps','Les soldats'),('femme','La femme'),('etabli','L’établi des classes'),('stand','Le stand de tir'),('classes','La page des classes'),('eau','L’eau et les côtes')):
    f=N+d+'/credits.txt'
    if os.path.exists(f):
        s+=f'### {n}\n';s+=''.join('- '+l.strip().lstrip('- ')+'\n' for l in open(f,encoding='utf8') if l.strip())
t=t.replace(a,s+'\n'+a);open(P,'w',encoding='utf8').write(t);print(len(s),'signes')
