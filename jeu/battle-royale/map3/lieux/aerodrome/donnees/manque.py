"""manque.py : images demandees par les modeles et absentes des dossiers de la visionneuse ; les copie dans essai/ si on les trouve"""
import json,glob,os,shutil,subprocess
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';S=D+'../';F=[D+'pret',D+'essai',S+'batir/vue/img',S+'vertige/pret',S+'fort/pret',S+'vertige/essai/pret',S+'rue/neuf',S+'batir/pret',S+'place_cm/essai/vue/img',S+'rue/pret',S+'../v26/armes/essai/f',S+'transport/pret',S+'beton/pret',S+'temoin/pret',S+'final/etat/pret',S+'final/etat/data']
I={q[0]:q[1] for q in json.load(open(S+'final/fichiers.json'))};N={'usure_a.webp','usure_b.webp','sol_trottoir_col.webp'}
for f in glob.glob(D+'pret/*.json')+glob.glob(D+'essai/entrepot_vd_herbe.json'):
    for d in json.load(open(f))['mats'].values(): N|={v for v in d.values() if isinstance(v,str)}
for n in sorted(N):
    if any(os.path.exists(d+'/'+n) for d in F): continue
    if n in I and os.path.exists(I[n]): continue
    r=subprocess.run(['find',S,S+'../v25',S+'../v27','-name',n,'-not','-path','*/node_modules/*'],capture_output=True,text=True).stdout.split('\n')[0]
    r and shutil.copy(r,D+'essai/'+n);print('manque',n,'->',r[-70:] or 'INTROUVABLE',I.get(n))
