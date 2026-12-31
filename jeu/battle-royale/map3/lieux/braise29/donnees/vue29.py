"""vue29.py <image.jpg> "u,v,z>u,v,z,champ" … : tout le lieu pose a plat (repere local u,v), vraies matieres ; « halle@x,y,z>x,y,z,champ » : repere d'un batiment"""
import sys,json,math,os,subprocess
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/braise29/';sys.path.insert(0,D+'donnees');A=sys.argv[:];sys.argv=['x'];import plan_br as P
from PIL import Image
B={n:(u,v,a) for n,u,v,a,_,_ in P.BAT};pr=[x for x in os.environ.get('PRES','').split(',') if x];m=['vue_sol:vue_sol:near:0,0,0,0']
for n,(u,v,a) in B.items():
    if 'dalle' in n or 'rails' in n: continue
    m.append('%s:%s:%s:%.3f,%.3f,0,%.2f'%(n,n,'near' if not pr or any(p in n for p in pr) else 'moyen',u,v,a))
def loc(v):
    if '@' not in v: return v
    n,c=v.split('@');u,w,a=next(B[k] for k in B if n in k);t=math.radians(a);p,q=[[float(x) for x in s.split(',')] for s in c.split('>')];f=lambda s:'%.2f,%.2f,%.2f'%(u+s[0]*math.cos(t)-s[1]*math.sin(t),w+s[0]*math.sin(t)+s[1]*math.cos(t),s[2]);return f(p)+'>'+f(q)+',%g'%(q[3] if len(q)>3 else 72)
V=[loc(v) for v in A[2:]];W,H=int(os.environ.get('L','960')),int(os.environ.get('H','600'));os.system('rm -f '+D+'essai/_w*')
r=subprocess.run(['node',D+'../batir/vue/photo.cjs',D+'essai/_w.jpg',';'.join(m),';'.join(V),str(W),str(H),os.environ.get('SOLEIL','-0.35,-0.75,0.5')],env=dict(os.environ,DOS=D+'pret,'+D+'../temoin/pret,'+D+'../vertige/pret,'+D+'../batir/pret'),capture_output=True,text=True);print('\n'.join(l for l in (r.stdout+r.stderr).split('\n') if 'triangles' not in l)[-600:])
I=[Image.open(D+'essai/_w_%d.jpg'%k) for k in range(len(V))];c=2 if len(V)>1 else 1;Q=Image.new('RGB',(W*c,H*-(-len(V)//c)))
for k,i in enumerate(I): Q.paste(i,(k%c*W,k//c*H))
Q.save(A[1],quality=88)
