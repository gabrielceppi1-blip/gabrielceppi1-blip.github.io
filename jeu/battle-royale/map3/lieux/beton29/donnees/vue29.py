"""vue29.py <image.jpg> "u,v,z>u,v,z,champ" … : tout le lieu pose a plat (repere local u,v), vraies matieres. PRES=nom,nom : dessines de pres (tous sinon) ; SOLEIL ; L, H"""
import sys,os,subprocess,math
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/';sys.path.insert(0,D+'donnees');import lieu_bf as LB,json
from PIL import Image
K={n:f for f in('bf_kit','bf_kit2') for n in json.load(open(D+'pret/'+f+'.json'))['assets']};pr=[x for x in os.environ.get('PRES','').split(',') if x];m=['vue_sol:vue_sol:near:0,0,0,0']
for n,u,v,z,a in LB.BATS+LB.I+LB.clotures(None,None,[],K): m.append('%s:%s:%s:%.3f,%.3f,%.3f,%.2f'%(K.get(n,n),n,'near' if not pr or any(p in n for p in pr) else 'moyen',u,v,z or 0,a))
V=sys.argv[2:];W,H=int(os.environ.get('L','960')),int(os.environ.get('H','600'));os.system('rm -f '+D+'essai/_w*')
r=subprocess.run(['node',D+'../batir/vue/photo.cjs',D+'essai/_w.jpg',';'.join(m),';'.join(V),str(W),str(H),os.environ.get('SOLEIL','-0.45,-0.7,0.5')],env=dict(os.environ,DOS=','.join(D+'../'+x+'/pret' for x in('beton29','temoin','vertige','batir'))),capture_output=True,text=True);print('\n'.join((r.stdout+r.stderr).split('\n'))[-500:])
I=[Image.open(D+'essai/_w_%d.jpg'%k) for k in range(len(V))];c=2 if len(V)>1 else 1;Q=Image.new('RGB',(W*c,H*-(-len(V)//c)))
for k,i in enumerate(I): Q.paste(i,(k%c*W,k//c*H))
Q.save(sys.argv[1],quality=86)
