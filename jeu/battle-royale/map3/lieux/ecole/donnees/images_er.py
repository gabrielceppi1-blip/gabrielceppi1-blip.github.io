"""images.py modele… : sort du depot les images dont les modeles ont besoin -> vue/img"""
import json,subprocess,sys,os
R='/home/user/gabrielceppi1-blip.github.io';E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';O=E+'ecole/essai/img/';T={l.split('/')[-1]:l for l in subprocess.run(['git','-C',R,'ls-tree','-r','HEAD','--name-only','fichiers/photos'],capture_output=True,text=True).stdout.split('\n')}
N={'usure_a.webp','usure_b.webp','sol_trottoir_col.webp'}
for f in sys.argv[1:]:
    for d in json.load(open(f))['mats'].values(): N|={v for k,v in d.items() if isinstance(v,str)}
D=[E+d for d in('ecole/pret/','batir/vue/img/','batir/pret/','rue/pret/','transport/pret/','beton/pret/','temoin/pret/')]
for n in sorted(N):
    if any(os.path.exists(d+n) for d in D+[O]): continue
    if n in T: open(O+n,'wb').write(subprocess.run(['git','-C',R,'show','HEAD:'+T[n]],capture_output=True).stdout)
    else: print('absente',n)
print(len(os.listdir(O)),'images')
