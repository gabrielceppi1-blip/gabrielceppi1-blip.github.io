"""vue_gt.py SORTIE "u,v,z>u,v,z,champ;…" [moyen] : tout le marche dans la visionneuse (vraies matieres, soleil du jeu), puis une planche SORTIE.jpg de toutes les vues"""
import sys,subprocess,os,glob
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/';S=D+'../../';sys.path.insert(0,D+'donnees');import plan_gt as PL
nom,vues=sys.argv[1:3];lv='moyen' if 'moyen' in sys.argv else 'near,in';f=lambda n,l,p:'entrepot_gt_%s:entrepot_gt_%s:%s:%s'%(n,n,l,p)
import plan_gt29 as PB
M=[f('herbe','near','0,0,0,0'),f('sol','near','0,0,0,0')]+[f(n,lv,'%s,%s,%s,%s'%(b['u'],b['v'],b['z'],b['a'])) for n,b in PL.BAT.items()]
M+=['%s:%s:%s:%s,%s,%s,%s'%(PB.BOX[q[0]][2],q[0],lv,q[1],q[2],round(q[3],3),q[4]) for q in PB.OBJ]
DZ=11.;up=lambda s,k:','.join(str(round(float(q)+DZ,3)) if i==k else q for i,q in enumerate(s.split(',')));M=[':'.join(m.split(':')[:3]+[up(m.split(':')[3],2)]) for m in M];vues=';'.join('>'.join(up(p,2) for p in w.split('>')) for w in vues.split(';'))      # tout est leve de 11 m : le sol gris de la visionneuse reste dessous
for o in glob.glob(D+'essai/%s_*.jpg'%nom): os.remove(o)
e=dict(os.environ,DOS=','.join([D+'pret',D+'essai',D+'essai/img',S+'batir/pret',S+'ferme/pret',S+'place_cm/pret',S+'fete/pret',S+'beton/pret',S+'transport/pret',S+'batir/vue/img',S+'vertige/pret',S+'fort/pret',S+'manoir/pret',S+'ecole/essai/img',S+'hopital/pret',S+'temoin/pret',S+'mobilier/pret',S+'campagne/pret',S+'plage/pret',S+'final/etat/pret']));r=subprocess.run(['node',S+'batir/vue/photo.cjs',D+'essai/'+nom+'.jpg',';'.join(M),vues,'1280','760','-0.80,0.31,0.52'],env=e,capture_output=True,text=True)
print('\n'.join(l for l in (r.stdout+r.stderr).split('\n') if l and 'GPU stall' not in l and 'triangles' not in l)[-900:])
from PIL import Image
L=sorted(glob.glob(D+'essai/%s_*.jpg'%nom),key=lambda s:int(s.split('_')[-1][:-4]));print(len(L),'vues');w,h=900,534
if L:
    o=Image.new('RGB',(2*w+8,((len(L)+1)//2)*(h+8)-8),(255,255,255));[o.paste(Image.open(q).resize((w,h),Image.LANCZOS),(i%2*(w+8),i//2*(h+8))) for i,q in enumerate(L)];o.save(D+'essai/'+nom+'.jpg',quality=88)
