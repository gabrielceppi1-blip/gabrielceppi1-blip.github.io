"""teintes_gu.py : bois moins clair et beton moins bleu (a relancer apres fab_gu.py) : copies recolorees gu_t_*.webp, et gu_kit.json qui s'en sert."""
import json,glob,os,numpy as np
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=D+'guerre/pret/'
R={'pv_bh':((.60,.56,.52),.35),'pv_bv':((.62,.58,.54),.35),'pv_tav':((.66,.62,.58),.3),'pv_bet':((.92,.89,.80),.55)}
j=json.load(open(P+'gu_kit.json'))
for n,(k,g) in R.items():
    f=next(d+n+'_col.webp' for d in(D+'petits3/pret/',D+'final/vite/tout32/pret/') if os.path.exists(d+n+'_col.webp'));a=np.asarray(Image.open(f).convert('RGB'),float);l=a.mean(-1,keepdims=True);a=(a*(1-g)+l*g)*np.array(k);Image.fromarray(a.clip(0,255).astype('u1')).save(P+'gu_t_%s_col.webp'%n,quality=82);print(n,np.asarray(Image.open(f).convert('RGB'),float).mean((0,1)).round(),a.mean((0,1)).round())
s=0
for m,v in j['mats'].items():
    for n in R:
        if v.get('couleur')==n+'_col.webp': v['couleur']='gu_t_%s_col.webp'%n;s+=1
json.dump(j,open(P+'gu_kit.json','w'),separators=(',',':'),ensure_ascii=False);print(s,'matieres')
# les matieres du jeu sont communes a tous les paquets : un nom = une image. Noms a nous, sinon les autres lieux changent de couleur (ou nous).
R2={'ind_im_enduit_pv_bet':'ind_im_enduit_gu_tbet','ind_im_enduit_pv_bh':'ind_im_enduit_gu_tbh','ind_im_enduit_pv_bv':'ind_im_enduit_gu_tbv','ind_im_enduit_pv_tav':'ind_im_enduit_gu_ttav'};j=json.load(open(P+'gu_kit.json'))
for a,b in R2.items():
    if a in j['mats']: j['mats'][b]=j['mats'].pop(a)
[q.update(m=R2.get(q['m'],q['m'])) for o in j['assets'].values() for L in o['parts'].values() for q in L];json.dump(j,open(P+'gu_kit.json','w'),separators=(',',':'),ensure_ascii=False)
