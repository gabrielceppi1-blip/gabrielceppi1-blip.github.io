"""sortie/<vehicle>/ → sortie/f and pret of materiel (with « livre »): one pack in the format of the game; the pictures already in the game keep their names."""
import json,os,sys,subprocess,shutil
S='/tmp/claude-0/s/676820219990/scratchpad';V=S+'/v21/vehicules';D=S+'/v21/materiel/pret/';F=V+'/sortie/f';shutil.rmtree(F,ignore_errors=True);os.makedirs(F)
J=dict(assets={},mats={});B=bytearray();P={}
for n in('insurge','camion','blinde'):
    d=f'{V}/sortie/{n}'
    if not os.path.exists(d+'/plus_finale3.json'):continue
    j=json.load(open(d+'/plus_finale3.json'));P.update(json.load(open(d+'/places.json')))
    while len(B)%4:B.append(0)
    o=len(B);B+=open(d+'/plus_finale3.bin','rb').read()
    for a in j['assets'].values():
        a['col']['p']+=o
        for L in a['parts'].values():
            for p in L:
                for k in('p','r','u','x'):p[k]+=o
    J['assets'].update(j['assets']);J['mats'].update(j['mats'])
json.dump(J,open(V+'/sortie/plus_finale3.json','w'));open(V+'/sortie/plus_finale3.bin','wb').write(B);json.dump(P,open(V+'/sortie/places.json','w'),ensure_ascii=False,indent=1)
r=subprocess.run(['python3',S+'/v15/outils/paquet.py',V+'/sortie','plus_finale3',F,'big'],capture_output=True,text=True);print(r.stdout.strip(),r.stderr[-300:])
j=json.load(open(F+'/plus_finale3.json'));own=set(os.listdir(S+'/plusfin'))
for n,m in j['mats'].items():
    for k in('couleur','relief','rugosite_metal'):
        f=m.get(k)
        if not f:continue
        b=f[len('plus_finale3_'):];c=[x for x in own if x.replace('-','_').replace('+','')==b or x=='plus_finale_'+b or x=='plus_grenade_'+b]
        if c:m[k]=c[0]
use={m[k] for m in j['mats'].values() for k in('couleur','relief','rugosite_metal') if k in m}
for f in os.listdir(F):
    if f.endswith('.webp') and f not in use:os.remove(F+'/'+f)
json.dump(j,open(F+'/plus_finale3.json','w'),separators=(',',':'))
print('total',sum(os.path.getsize(F+'/'+f) for f in os.listdir(F))//1024,'Ko',{f[13:]:os.path.getsize(F+'/'+f)//1024 for f in sorted(os.listdir(F)) if os.path.getsize(F+'/'+f)>150000})
for n,a in J['assets'].items():print(n,{l:sum(p['i']//3 for p in v) for l,v in a['parts'].items()},end=' ; ')
print()
if 'livre' in sys.argv:
    for f in sorted(os.listdir(F),key=lambda f:f.endswith('.json')):shutil.copy(F+'/'+f,D+f+'.tmp');os.replace(D+f+'.tmp',D+f)
    for f in os.listdir(D):
        if f.startswith('plus_finale3') and f not in os.listdir(F):os.remove(D+f)
