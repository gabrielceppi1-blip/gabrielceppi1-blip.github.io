"""trouve_pv.py : images dont nos modeles et les kits employes ont besoin, cherchees dans les dossiers des equipes (sans git) -> liste de ce qui manque dans la visionneuse"""
import json,glob,os,shutil,sys
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'petits3/';V=[D+'pret',D+'essai/img']+[S+k for k in('batir/pret','place_cm/pret','ferme/pret','transport/pret','batir/vue/img','vertige/pret','fort/pret','manoir/pret','ecole/essai/img','hopital/pret','temoin/pret','beton/pret')];N={}
for f in glob.glob(D+'pret/*.json'):
    j=json.load(open(f));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L}
    for m in u:
        for k,v in j['mats'].get(m,{}).items():
            if isinstance(v,str) and v.endswith('.webp'): N[v]=m
        if m not in j['mats']: print('sans matiere',f[-20:],m)
for n in sorted(N):
    if any(os.path.exists(d+'/'+n) for d in V): continue
    c=[q for q in glob.glob(S+'*/pret*/'+n)+glob.glob(S+'*/essai/img/'+n)+glob.glob(S+'final/*/'+n)+glob.glob(S+'*/*/pret/'+n) if os.path.getsize(q)]
    if c: shutil.copyfile(c[0],D+'essai/img/'+n);print('pris',n,c[0][len(S):])
    else: print('ABSENT',n,N[n])
