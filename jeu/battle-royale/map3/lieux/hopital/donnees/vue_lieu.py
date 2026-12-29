"""vue_lieu.py <image.jpg> "u,v,z>u,v,z,champ" … : tout l'hopital pose a plat (repere local u,v), vraies matieres. MEUB=bat1,bat2 : avec leurs meubles ; PRES=bat1,bat2 : seulement ceux-la de pres"""
import sys,json,math,os,subprocess
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/hopital/';sys.path.insert(0,D+'donnees');A=sys.argv[:];sys.argv=['x'];import plan_sf as P
from PIL import Image
M=json.load(open(D+'donnees/meubles_pose.json'));mb=[x for x in os.environ.get('MEUB','').split(',') if x];pr=[x for x in os.environ.get('PRES','').split(',') if x];m=[]
def w(b,x,y): t=math.radians(b['a']);return b['u']+x*math.cos(t)-y*math.sin(t),b['v']+x*math.sin(t)+y*math.cos(t)
for n,b in P.BAT.items():
    e='entrepot_sf_'+n;m.append('%s:%s:%s:%.3f,%.3f,0,%.2f'%(e,e,'near' if not pr or n in pr else 'moyen',b['u'],b['v'],b['a']))
    if n in mb: m+=['sf_meubles:sf_m_%s:near:%.3f,%.3f,%.3f,%.1f'%(o,*w(b,x,y),z,t+b['a']) for o,x,y,z,t,_ in M[e]]
u=P.BAT['urgences'];m+=['sf_meubles:sf_ambulance:near:%.3f,%.3f,0,%.1f'%(*w(u,x,-10.4),90+u['a']) for x in(-1.4,1.4)]
V=A[2:];W,H=int(os.environ.get('L','960')),int(os.environ.get('H','600'))
r=subprocess.run(['node',D+'../batir/vue/photo.cjs',D+'essai/_w.jpg',';'.join(m),';'.join(V),str(W),str(H),os.environ.get('SOLEIL','-0.55,-0.7,0.5')],env=dict(os.environ,DOS=D+'pret,'+D+'../vertige/pret,'+D+'../batir/pret'),capture_output=True,text=True);print((r.stdout+r.stderr)[-500:])
I=[Image.open(D+('essai/_w_%d.jpg'%k if os.path.exists(D+'essai/_w_%d.jpg'%k) else 'essai/_w.jpg')) for k in range(len(V))];c=2 if len(V)>1 else 1;Q=Image.new('RGB',(W*c,H*-(-len(V)//c)))
for k,i in enumerate(I): Q.paste(i,(k%c*W,k//c*H))
Q.save(A[1],quality=88)
