"""programme.py <dossier jeu> : le programme suit la map serree : cercle de jeu, lieux des quetes, carte qui montre toute l'ile. Relancable (part de l'original garde a cote)."""
import sys,os,re,json,shutil,math
D=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,D);import tisse as TS,numpy as np
J=sys.argv[1].rstrip('/')+'/battle-royale/code/';O=D+'avant_quetes_places.js'
if not os.path.exists(O): shutil.copy(J+'quetes_places.js',O)
_z=np.load(D+'sol_neuf.npz');HF,H0=_z['H'],_z['H0']
def p(q): x,y=TS.T(q[0],q[1]);x,y=float(x),float(y);return[round(x,2),round(y,2)]+[round(q[2]+float(TS.lit(HF[::-1].T,x,y))-float(TS.lit(H0[::-1].T,q[0],q[1])),2)]+q[3:]
t=open(O,encoding='utf8').read();i=t.index('={')+1;P=json.loads(t[i:].rstrip().rstrip(';'))
for c in P['cartes']+P['cles']: c['p']=p(c['p'])
for k in('cave','abri','coffre'):
    o=P[k];a=o.get('milieu') or o['porte'];r=math.degrees(float(TS.tour(a[0],a[1])))
    print(k,'glisse de',[round(float(v)-w,1) for v,w in zip(TS.T(a[0],a[1]),a)],'tourne de',round(r,2),'deg')
    for c,v in o.items():
        if c=='tour': o[c]=round((v+r)%360,2)
        elif isinstance(v[0],list): o[c]=[p(q) for q in v]
        else: o[c]=p(v)
open(J+'quetes_places.js','w',encoding='utf8').write(t[:i]+json.dumps(P,ensure_ascii=False,separators=(',',':'))+';\n')
f=J+'m2j_base.js';t=open(f,encoding='utf8').read()
t=re.sub(r"export const JEU=\{x:[-\d.]+,z:[-\d.]+,r:[\d.]+,cadre:\d+,","export const JEU={x:165,z:-70,r:822,cadre:2300,",t)
t=re.sub(r"GX=GRANDE\?JEU\.x-JEU\.cadre/2:","GX=GRANDE?Math.min(DEMI-JEU.cadre,JEU.x-JEU.cadre/2):",t)
open(f,'w',encoding='utf8').write(t);print(re.search(r"export const JEU=.*",t)[0]);print(re.search(r"export const KG.*",t)[0])
