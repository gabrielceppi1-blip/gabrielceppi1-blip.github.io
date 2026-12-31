"""vue_pv.py SORTIE "u,v,z>u,v,z,champ;…" [moyen] : toute l'ecole dans la visionneuse (vraies matieres, soleil du jeu), puis une planche SORTIE.jpg de toutes les vues"""
import sys,subprocess,os,glob
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits3/';S=D+'../';sys.path.insert(0,D+'donnees');import plan_pv as PL
nom,vues=sys.argv[1:3];lv='moyen' if 'moyen' in sys.argv else 'near,in';f=lambda n,l,p:'entrepot_pv_%s:entrepot_pv_%s:%s:%s'%(n,n,l,p)
M=[f('herbe_'+PL.QUI,'near','0,0,.05,0'),f('sol_'+PL.QUI,'near','0,0,.08,0')]+[f(n,lv,'%s,%s,.08,%s'%(b['u'],b['v'],b['a'])) for n,b in PL.BAT.items()]
import plan_pv29 as PB
M+=['%s:%s:%s:%s,%s,%s,%s'%(PB.BOX[q[0]][2],q[0],lv,q[1],q[2],round((q[3] or 0)+.08,3),q[4]) for q in PB.OBJ]
for o in glob.glob(D+'essai/%s_*.jpg'%nom): os.remove(o)
e=dict(os.environ,DOS=','.join([D+'pret',D+'essai',D+'essai/img',S+'batir/pret',S+'place_cm/pret',S+'ferme/pret',S+'transport/pret',S+'batir/vue/img',S+'vertige/pret',S+'fort/pret',S+'manoir/pret',S+'ecole/essai/img',S+'hopital/pret',S+'temoin/pret',S+'beton/pret']));r=subprocess.run(['node',D+'essai/photo.cjs',D+'essai/'+nom+'.jpg',';'.join(M),vues,'1280','760','%s,%s,.52'%PL.SOLEIL],env=e,capture_output=True,text=True)
print('\n'.join(l for l in (r.stdout+r.stderr).split('\n') if l and 'GPU stall' not in l and 'triangles' not in l)[-900:])
from PIL import Image
L=sorted(glob.glob(D+'essai/%s_*.jpg'%nom),key=lambda s:int(s.split('_')[-1][:-4]));print(len(L),'vues');w,h=900,534
if L:
    o=Image.new('RGB',(2*w+8,((len(L)+1)//2)*(h+8)-8),(255,255,255));[o.paste(Image.open(q).resize((w,h),Image.LANCZOS),(i%2*(w+8),i//2*(h+8))) for i,q in enumerate(L)];o.save(D+'essai/'+nom+'.jpg',quality=88)
