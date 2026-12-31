"""apres_fab.py : feuillage de la cabane plus clair (image a nous ev_feuille_col.webp, matiere ind_grille_ev_feuille). A relancer apres fab_ev.py."""
import json,numpy as np
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/';a=np.asarray(Image.open(D+'campagne/pret/ca_buisson_col.webp').convert('RGBA'),float);b=a.copy();b[...,:3]=(a[...,:3]*np.array([1.55,1.6,1.35])+np.array([8,14,4])).clip(0,235);Image.fromarray(b.astype('u1'),'RGBA').save(D+'evasion/pret/ev_feuille_col.webp',quality=84)
j=json.load(open(D+'evasion/pret/ev_kit.json'));R={'ind_grille_ca_buisson':'ind_grille_ev_feuille','ind_im_enduit_pv_pl':'ind_im_enduit_ev_pl','ind_im_enduit_pv_pou':'ind_im_enduit_ev_pou','ind_im_enduit_pv_taille':'ind_im_enduit_ev_taille'}
for o,n in R.items():
    if o in j['mats']: j['mats'][n]=j['mats'].pop(o)
j['mats']['ind_grille_ev_feuille']['couleur']='ev_feuille_col.webp';[p.update(m=R.get(p['m'],p['m'])) for q in j['assets'].values() for L in q['parts'].values() for p in L];json.dump(j,open(D+'evasion/pret/ev_kit.json','w'),ensure_ascii=False,separators=(',',':'))
