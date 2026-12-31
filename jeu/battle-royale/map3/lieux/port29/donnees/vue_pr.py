"""vue_pr.py <image.jpg> "bat@x,y,z>x,y,z,champ" | "u,v,z>u,v,z,champ" … : le port pose a plat, vraies matieres. OBJ=0 : sans les conteneurs ni les objets ; PRES=bat1,bat2 : seulement ceux-la de pres"""
import sys,json,math,os,subprocess
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'port29/';sys.path.insert(0,D+'donnees');A=sys.argv[:];sys.argv=['x'];import plan_pr as P
sys.path.insert(0,S+'final');import range_lieux
from PIL import Image
m=[];pr=[x for x in os.environ.get('PRES','').split(',') if x]
def w(b,x,y): t=math.radians(b['a']);return b['u']+x*math.cos(t)-y*math.sin(t),b['v']+x*math.sin(t)+y*math.cos(t)
for n,b in P.BAT.items():
    if n=='cargo': continue
    e='entrepot_pr_'+n;m.append('%s:%s:%s:%.3f,%.3f,%.2f,%.2f'%(e,e,'near' if not pr or n in pr else 'moyen',b['u'],b['v'],-2.8 if n=='chalutier' else 0,b['a']))
for n,u in dict(quai_a=-98.5,quai_b=-33.,quai_c=33.,quai_d=98.5).items(): m.append('entrepot_pr_%s:entrepot_pr_%s:near:%s,0,0,0'%(n,n,u))
if os.environ.get('OBJ','1')!='0':
    B=json.load(open(D+'donnees/bots_pr.json'));B,aj=range_lieux.fais('port',B,[],P);import filtre_pr;B,aj=filtre_pr.fais(B,aj,{n:0. for n in P.BAT});K={k:set(json.load(open(f))['assets']) for k,f in(('pr_kit',D+'pret/pr_kit.json'),('tf_kit',S+'temoin/pret/tf_kit.json'))}
    for n,u,v,z,a in B['garde']+aj:
        f=next((k for k in K if n in K[k]),None);f and m.append('%s:%s:moyen:%.2f,%.2f,%.2f,%.1f'%(f,n,u,v,z or 0,a))
def loc(v):
    if '@' not in v: return v
    n,c=v.split('@');b=P.BAT[n];p,q=[[float(x) for x in s.split(',')] for s in c.split('>')];f=lambda s:'%.2f,%.2f,%.2f'%(*w(b,s[0],s[1]),s[2]);return f(p)+'>'+f(q)+',%g'%(q[3] if len(q)>3 else 74)
V=[loc(v) for v in A[2:]];W,H=int(os.environ.get('L','960')),int(os.environ.get('H','580'));T=D+'essai/_w'
r=subprocess.run(['node',S+'batir/vue/photo.cjs',T+'.jpg',';'.join(m),';'.join(V),str(W),str(H),os.environ.get('SOLEIL','-0.6,-0.66,0.46')],env=dict(os.environ,DOS=','.join((D+'pret',S+'vertige/pret',S+'batir/pret'))),capture_output=True,text=True);print(len(m),'modeles',(r.stdout+r.stderr)[-300:])
I=[Image.open('%s_%d.jpg'%(T,k)) for k in range(len(V))];c=2 if len(V)>1 else 1;Q=Image.new('RGB',(W*c,H*-(-len(V)//c)))
for k,i in enumerate(I): Q.paste(i,(k%c*W,k//c*H))
Q.save(A[1],quality=88)
