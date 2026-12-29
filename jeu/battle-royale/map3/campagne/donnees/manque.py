"""manque.py : images employees par ca_kit (et objets du jeu sur les scenes) absentes des dossiers de la visionneuse -> essai/img"""
import json,os,re,subprocess
from planche import D,S,DOS
R='/home/user/gabrielceppi1-blip.github.io';T={l.split('/')[-1]:l for l in subprocess.run(['git','-C',R,'ls-tree','-r','HEAD','--name-only','fichiers/photos'],capture_output=True,text=True).stdout.split('\n')}
PQ=json.load(open(S+'final/etat/pret/m2_paquets.json'));IDX={n:f for n,f,*_ in json.load(open(S+'final/fichiers.json'))}
EX='bo_tracteur bo_remorque bo_ballots bo_botte botte_ronde er_velo stere cm_puits banc_bois table_pique mur_pierre souche_1 rocher_1 bd_troncs buisson_0 arbre_hetre arbre_bouleau arbre_chene tv_citadine tv_depanneuse pr_casiers ml_mb_table pv_tonneau'.split()
F={'ca_kit','ca_essai','tv_kit','tv_kit2'}|{PQ[n][0] for n in EX if n in PQ};dd=[d if d.startswith('/') else S+d for d in DOS.split(',')]+[D+'essai/img'];N=set()
for f in F:
    p=next((d+'/'+f+'.json' for d in dd if os.path.exists(d+'/'+f+'.json')),None)
    if not p: print('modele absent',f);continue
    j=json.load(open(p));A={PQ.get(n,[0])[0]:n for n in EX};ut={q['m'] for a,o in j['assets'].items() if a in EX or f.startswith('ca_') for L in o['parts'].values() for q in L}
    for m in ut: N|={v for v in j['mats'].get(m,{}).values() if isinstance(v,str) and v.endswith(('.webp','.jpg','.png'))}
N|={'usure_a.webp','usure_b.webp','sol_trottoir_col.webp'};ko=[]
for n in sorted(N):
    if any(os.path.exists(d+'/'+n) for d in dd) or (n in IDX and os.path.exists(IDX[n])): continue
    if n in T: open(D+'essai/img/'+n,'wb').write(subprocess.run(['git','-C',R,'show','HEAD:'+T[n]],capture_output=True).stdout)
    else: ko.append(n)
print(len(N),'images, sorties du depot :',len(os.listdir(D+'essai/img')),'introuvables :',ko)
