"""strict_gt.py <pret> : la meme marche que verifie_gt.py, mais avec des marches de 25 cm au plus (au lieu de 50) ; n ecrit rien"""
t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/donnees/verifie_gt.py',encoding='utf8').read();t=t[:t.index("json.dump(CM")];assert 'min(k+2,NZ-9)' in t
exec(t.replace('min(k+2,NZ-9)','min(k+1,NZ-9)').replace('@njit(cache=True)','@njit').replace("print('ATTEINT'","print('STRICT'"))
