"""vue_sol.py image.jpg "u,v,+h>u,v,+h,champ" … : le lieu a ses VRAIES hauteurs : nappes du sol (fais_sol.py vue), batiments, mur d'enceinte et objets a leur place, vraies matieres. Coordonnees locales ; « +1.7 » = au-dessus du sol visible.
 Reglages : MEUB=pharmacie (avec ses meubles), L, H (taille), LOIN=40 (au-dela : modeles du milieu), SOLEIL. Rien n'est ecrit hors de essai/. Se lance par : bash ../../place.sh python3 vue_sol.py …"""
import sys,json,math,os,subprocess,glob
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';A=sys.argv[:];sys.argv=['x'];sys.path.insert(0,D+'donnees');Q=D+'../'
import plan_vt as P
from PIL import Image
J=json.load(open(D+'essai/vue/place.json'));Z=30.;W,H=int(os.environ.get('L','960')),int(os.environ.get('H','600'));lo=float(os.environ.get('LOIN','55'));mb=[x for x in os.environ.get('MEUB','').split(',') if x]
import numpy as np,struct
j=json.load(open(D+'essai/vue/sol_vue.json'));b=open(D+'essai/vue/sol_vue.bin','rb').read();SX=[]
for p in j['assets']['sol_vue']['parts']['near']: SX.append(np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']))
SX=np.concatenate(SX);w=lambda u,v:tuple(float(a-c) for a,c in zip(P.W(u,v),P.O))
def sol(u,v): x,y=w(u,v);d=np.hypot(SX[:,0]-x,SX[:,1]-y);k=d<max(1.,d.min()+.1);return float(SX[k][:,2].max())
def lit(s): u,v,z=s.split(',')[:3];return (*w(float(u),float(v)),(sol(float(u),float(v))+float(z[1:]) if z[0]=='+' else float(z))+Z)
V=[]
for a in A[2:]: p,q=a.split('>');c=q.split(',');V.append((lit(p),lit(q),float(c[3]) if len(c)>3 else 70,[float(x) for x in p.split(',')[:2]]))
KIT={}
for f in(D+'pret/vt_v29',D+'pret/vt_ru_kit',Q+'transport/pret/tv_kit',D+'pret/vt_kit',Q+'manoir/pret/ml_kit_meubles',Q+'beton/pret/bf_kit',Q+'temoin/pret/tf_kit'):
    for n in json.load(open(f+'.json'))['assets']: KIT.setdefault(n,os.path.basename(f))
m=['sol_vue:sol_vue:near:0,0,%g,0'%Z];pres=lambda u,v:min(math.hypot(u-c[3][0],v-c[3][1]) for c in V)
for n,u,v,z,a in J['bats']:
    e=n.replace('entrepot_vt_','');
    if not os.path.exists(D+'pret/'+n+'.json'): print('manque',n);continue
    m.append('%s:%s:%s:%.3f,%.3f,%.3f,%.2f'%(n,n,'near' if pres(u,v)<lo or 'mur' in n else 'moyen',*w(u,v),z+Z,a+P.TOUR))
    if e in mb: m+=['sf_meubles:sf_m_%s:near:%.3f,%.3f,%.3f,%.1f'%(o,*w(*P.tourne([(x,y)],u,v,a)[0]),z+h+Z,a+t+P.TOUR) for o,x,y,h,t,_ in json.load(open(D+'donnees/meubles_pose.json')).get(n,[])]
for n,u,v,z,a in J['objets']:
    n=dict(fourgon='vt_camionnette',break_bleu='tv_citadine').get(n,n)      # these two live in the game's own kit: a look-alike stands there
    if pres(u,v)>70 and n.startswith('ml_'): continue
    if n in KIT: m.append('%s:%s:near:%.3f,%.3f,%.3f,%.2f'%(KIT[n],n,*w(u,v),z+Z,a+P.TOUR))
    elif n=='sf_ambulance' or n in('fourgon',): m.append('sf_meubles:sf_ambulance:near:%.3f,%.3f,%.3f,%.2f'%(*w(u,v),z+Z,a+P.TOUR))
r=subprocess.run(['node',Q+'batir/vue/photo.cjs',D+'essai/_v.jpg',';'.join(m),';'.join('%.2f,%.2f,%.2f>%.2f,%.2f,%.2f,%g'%(*p,*q,c) for p,q,c,_ in V),str(W),str(H),os.environ.get('SOLEIL','-0.55,-0.7,0.5')],env=dict(os.environ,DOS=','.join([D+'essai/vue',D+'pret',Q+'transport/pret',Q+'manoir/pret',Q+'vertige/pret',Q+'rue/neuf',Q+'batir/vue/img',Q+'final/etat/pret',Q+'batir/pret',Q+'beton/pret',Q+'temoin/pret',Q+'temoin29/essai'])),capture_output=True,text=True);print('\n'.join(l for l in (r.stdout+r.stderr).split('\n') if 'triangles' not in l or ' 0 tri' in l)[:1500])
if not glob.glob(D+'essai/_v*.jpg'): print('RATE',r.returncode,(r.stdout+r.stderr)[-1200:]);sys.exit(1)
I=[Image.open(D+'essai/_v_%d.jpg'%k if os.path.exists(D+'essai/_v_%d.jpg'%k) else D+'essai/_v.jpg') for k in range(len(V))];c=2 if len(V)>1 else 1;O=Image.new('RGB',(W*c,H*-(-len(V)//c)));[O.paste(i,(k%c*W,k//c*H)) for k,i in enumerate(I)];O.save(A[1],quality=88);[os.remove(f) for f in glob.glob(D+'essai/_v*.jpg')]
