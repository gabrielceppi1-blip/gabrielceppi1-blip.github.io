"""planche.py SORTIE LARGEUR_COLONNES "vues" [mods…] : photos avec les vraies matieres (batir/vue/photo.cjs) reunies sur une planche. mods : fichier:modele:niveaux:x,y,z,a ; vues : px,py,pz>tx,ty,tz,champ"""
import sys,subprocess,os,glob,json
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/evasion/';S=D+'../'
DOS=','.join([S+'port/pret',S+'campagne/pret',S+'guerre/pret',S+'lac/pret',S+'mobilier/pret',D+'pret',D+'essai',S+'petits3/pret',S+'phare/pret',S+'batir/pret',S+'batir/vue/img',S+'place_cm/pret',S+'ferme/pret',S+'transport/pret',S+'vertige/pret',S+'fort/pret',S+'manoir/pret',S+'ecole/pret',S+'ecole/essai/img',S+'hopital/pret',S+'temoin/pret',S+'beton/pret',S+'final/etat/pret',S+'gare/pret',D+'essai/img'])
def photos(nom,mods,vues,w=960,h=560,col=2,sol='-0.55,-0.72,0.60',photo=S+'batir/vue/photo.cjs',titres=None,ww=None):
    [os.remove(o) for o in glob.glob(D+'essai/%s_*.jpg'%nom)]
    r=subprocess.run(['node',photo,D+'essai/'+nom+'.jpg',';'.join(mods),';'.join(vues),str(w),str(h),sol],env=dict(os.environ,DOS=DOS),capture_output=True,text=True)
    L=[l for l in (r.stdout+r.stderr).split('\n') if l and 'GPU stall' not in l and 'triangles' not in l and 'favicon' not in l];print('\n'.join(l[:200] for l in L[:8]))
    F=sorted(glob.glob(D+'essai/%s_*.jpg'%nom),key=lambda s:int(s.split('_')[-1][:-4])) or glob.glob(D+'essai/%s.jpg'%nom);print(len(F),'vues');ww=ww or w;hh=h*ww//w
    if not F: return
    o=Image.new('RGB',(col*(ww+6)-6,((len(F)+col-1)//col)*(hh+6)-6),(255,255,255));[o.paste(Image.open(q).resize((ww,hh),Image.LANCZOS),(i%col*(ww+6),i//col*(hh+6))) for i,q in enumerate(F)];o.save(D+'essai/'+nom+'.jpg',quality=86);[os.remove(q) for q in F if q!=D+'essai/'+nom+'.jpg']
