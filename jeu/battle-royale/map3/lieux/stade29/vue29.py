"""vue29.py <image.jpg> "u,v,z>u,v,z,champ" … : tout le lieu pose a plat (repere local u,v), vraies matieres. PRES=nom,nom : dessines de pres (tous sinon) ; SOLEIL ; L, H"""
import sys,os,subprocess,math
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/stade29/';sys.path.insert(0,D+'donnees');import lieu_cf as LB,plan_cf as PB,json
from PIL import Image
Q_='../../'
KF={'cf_kit':'cf_kit','tv_kit':'../../transport/pret/tv_kit','vt_kit':'../../vertige/pret/vt_kit'};K={}
for k in('vt_kit','tv_kit','cf_kit'): K.update({n:k for n in json.load(open(D+'pret/'+KF[k]+'.json'))['assets']})
G=PB.donnees();C=json.load(open(D+'../final/pret3/m2_carte.json'));H_,S_=LB.lis_sol(D+'../final/pret3/m2_sol.bin.gz',C);LB.refait(H_,S_,G);print('RATE',LB.RATE,'arbres',len(LB.ARB));pr=[x for x in os.environ.get('PRES','').split(',') if x];m=['vuesol:vuesol:near:0,0,-0.02,0']
for n,u,v,z,a in LB.BATS+LB.I: m.append('%s:%s:%s:%.3f,%.3f,%.3f,%.2f'%(K.get(n,n),n,'near' if not pr or any(p in n for p in pr) else 'moyen',u,v,(0 if n.startswith('entrepot') else z or 0),a))
V=sys.argv[2:];W,H=int(os.environ.get('L','960')),int(os.environ.get('H','600'));os.system('rm -f '+D+'essai/_w*')
r=subprocess.run(['node',D+'../batir/vue/photo.cjs',D+'essai/_w.jpg',';'.join(m),';'.join(V),str(W),str(H),os.environ.get('SOLEIL','-0.45,-0.7,0.5')],env=dict(os.environ,DOS=','.join(D+'../'+x+'/pret' for x in('stade29','transport','vertige','batir','temoin'))+','+D+'essai'),capture_output=True,text=True);print('\n'.join((r.stdout+r.stderr).split('\n'))[-500:])
I=[Image.open(D+'essai/_w_%d.jpg'%k) for k in range(len(V))];c=2 if len(V)>1 else 1;Q=Image.new('RGB',(W*c,H*-(-len(V)//c)))
for k,i in enumerate(I): Q.paste(i,(k%c*W,k//c*H))
Q.save(sys.argv[1],quality=86)
