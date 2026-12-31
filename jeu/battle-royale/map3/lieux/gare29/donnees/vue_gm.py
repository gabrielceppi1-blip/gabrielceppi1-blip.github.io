"""vue_gm.py <image.jpg> "u,v,z>u,v,z,champ" … : toute la gare posee a plat, vraies matieres, avec quais, rails et trains gardes par range_lieux. OFF=1.2 : le parvis est au sol. SANS=noms : sans ces batiments"""
import sys,json,math,os,subprocess
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'gare29/';sys.path.insert(0,S+'final');sys.path.insert(0,D+'donnees');A=sys.argv[:];sys.argv=['x'];import plan_gm as P,range_lieux,meubles_gm as MB
from PIL import Image
B=json.load(open(D+'donnees/bots_gm.json'));aj=json.load(open(D+'donnees/ajouts_gm.json')) if os.path.exists(D+'donnees/ajouts_gm.json') else [];B,aj=range_lieux.fais('gare',B,aj,P);off=float(os.environ.get('OFF','0'));m=[]
def met(f,n,u,v,z,a,q='near'): m.append('%s:%s:%s:%.3f,%.3f,%.3f,%.2f'%(f,n,q,u,v,z-off,a))
sans=os.environ.get('SANS','').split(',')
for n,b in P.BAT.items():
    if n not in sans: met('entrepot_gm_'+n,'entrepot_gm_'+n,b['u'],b['v'],b['zf'],b['a'])
[met('entrepot_gm_travee','entrepot_gm_travee',u,P.HALLE_V,P.ZQ,0) for u in P.TRAVEES];[met('entrepot_gm_pignon','entrepot_gm_pignon',s*40.,P.HALLE_V,P.ZQ,0) for s in(-1,1)];met('entrepot_gm_passerelle','entrepot_gm_passerelle',P.PASS['u'],P.PASS['v'],0,0)
K=set(json.load(open(D+'pret/gm_kit.json'))['assets']);KV=set(json.load(open(S+'vertige/pret/vt_kit.json'))['assets'])
for q in [q for q in B['garde']+B['cloture']+aj if not MB.gene(q)]+MB.objets():
    n,u,v,z,a=q[:5];f=MB.kit(n) or 'gm_kit' if MB.kit(n) or n in K else 'vt_kit' if n in KV else None
    if f: met(f,n,u,v,(1.2 if v>1 and abs(u)<45 else 0) if z is None else z,a)
W,H=int(os.environ.get('L','960')),int(os.environ.get('H','600'));V=A[2:]
r=subprocess.run(['node',S+'batir/vue/photo.cjs',D+'essai/_w.jpg',';'.join(m),';'.join(V),str(W),str(H),os.environ.get('SOLEIL','0.55,0.62,0.5')],env=dict(os.environ,DOS=','.join([D+'pret',S+'vertige/pret',S+'batir/pret',S+'beton/pret',S+'temoin/pret']+[S+d+'/pret' for d in MB.KITS.values()])),capture_output=True,text=True);print(len(m),'objets',(r.stdout+r.stderr)[-400:])
I=[Image.open(D+('essai/_w_%d.jpg'%k if os.path.exists(D+'essai/_w_%d.jpg'%k) else 'essai/_w.jpg')) for k in range(len(V))];c=2 if len(V)>1 else 1;Q=Image.new('RGB',(W*c,H*-(-len(V)//c)))
for k,i in enumerate(I): Q.paste(i,(k%c*W,k//c*H))
Q.save(A[1],quality=88)
