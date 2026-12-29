"""vue29.py SORTIE.jpg "u,v,z>u,v,z,champ;…" [moyen] [sans=a,b] : tout le lieu dans la visionneuse (vraies matieres, soleil du jeu), 40 s"""
import sys,subprocess,os,math
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';sys.path.insert(0,D+'donnees');import plan29 as PL
S=D+'../';out,vues=sys.argv[1:3];lv='moyen' if 'moyen' in sys.argv else 'near,in';M=['entrepot_vd_herbe:entrepot_vd_herbe:near:0,0,0,0','entrepot_vd_sol:entrepot_vd_sol:near:0,0,0,0']+['entrepot_vd_%s:entrepot_vd_%s:%s:%s,%s,0,%s'%(n,n,lv,b['u'],b['v'],b['a']) for n,b in PL.BAT.items()]
e=dict(os.environ,DOS=','.join([D+'pret',D+'essai',S+'batir/vue/img',S+'vertige/pret',S+'fort/pret',S+'vertige/essai/pret']));r=subprocess.run(['bash',S+'place.sh','node',S+'place_cm/essai/vue/photo.cjs',out,';'.join(M),vues,'1280','640','-0.29,-0.80,0.52'],env=e,capture_output=True,text=True);print(r.stdout[-500:],r.stderr[:1500])
