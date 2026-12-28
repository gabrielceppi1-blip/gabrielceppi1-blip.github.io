"""fusion_br.py : apres donnees3.py + duel3.py, refait essai/fichiers.json comme equipes/final (images d'herbe et d'arbres, montagnes, horizon 0)."""
import json,os
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'braise/';A=json.load(open(D+'essai/data/fichiers.json'));B=json.load(open(S+'final/fichiers.json'));c=json.load(open(D+'essai/data/m2_carte.json'));c['horizon']=0;json.dump(c,open(D+'essai/data/m2_carte.json','w'),ensure_ascii=False,separators=(',',':'))
ex={n:p for n,p,_ in B if '/braise/' not in p and '/final/data3/' not in p and '/final/pret3/' not in p or n=='m2_monts.bin.gz'};o=[[n,p] for n,p,_ in A if n not in ex]+[[n,p] for n,p in ex.items()];n_={n for n,_ in o}
print('manquent par rapport au chantier :',[n for n,_,_ in B if n not in n_],'| manque sur le disque :',[p for _,p in o if not os.path.exists(p)]);print('neufs :',[n for n,_ in o if n not in {q[0] for q in B}])
json.dump([[n,p,os.path.getsize(p)] for n,p in o],open(D+'essai/fichiers.json','w'),indent=0)
