"""pieds5.py : ajoute a chasse4/murs_fantomes.json (lu par reseau.py, etape « murs fantomes ») les restes d'ouvrages demolis : loin.json + pieds de pylone (croix de 5,5 m) sans pylone a moins de 2 m"""
import sys,os,json,math
W=os.getcwd()+'/';sys.path[:0]=[W+'../chasse3'];F=W+'../../final/etat/';os.environ.update(SORT=W+'tmp_f',PRET=F+'pret',CARTE=F+'pret',DATA=F+'data')
from marche import *;from voies_t import voies
S=json.load(open(PR+'m2_reseau.json'))['solides'];TR=cKDTree(seme(voies(PR,('pylone','socle'))[0].astype(float),.3)[0]);O=set(json.load(open('loin.json')));vus=[]
for k,s in enumerate(S):
    if abs(s[5]-s[4]-5.5)<.03 and math.hypot(s[2]-s[0],s[3]-s[1])<1.4:
        x,y=(s[0]+s[2])/2,-(s[1]+s[3])/2;d=min(TR.query([x,y,z])[0] for z in np.arange(s[4],s[5]+.1,.5));vus.append(d)
        if d>2: O.add(k)
print('pieds',len(vus),'distances > 0,6 et < 5 :',[round(float(d),1) for d in vus if .6<d<5]);O=sorted(O);print(len(O),O)
f=W+'../chasse4/murs_fantomes.json';M=json.load(open(f));cle=lambda s:tuple(round(v,1) for v in s);deja={cle(s) for s in M};n=[S[k] for k in O if cle(S[k]) not in deja]
os.path.exists(W+'murs_fantomes_avant.json') or json.dump(M,open(W+'murs_fantomes_avant.json','w'),separators=(',',':'))
json.dump(M+n,open(f+'.tmp','w'),separators=(',',':'));os.replace(f+'.tmp',f);print('ajoutes',len(n),'total',len(M)+len(n))
