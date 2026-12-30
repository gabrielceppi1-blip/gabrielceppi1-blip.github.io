"""une.py <pret> <data> MODELE : applique baies.json (efface, rabat, boites) a un seul modele d'une map deja posee"""
import sys;n=sys.argv[3]
from oter import *
f=json.load(open(P+'m2_paquets.json'))[n][0];j=json.load(open(P+f+'.json'));a=j['assets'][n];ba=json.load(open(ICI+'baies.json'))[n];assert ba['taille']==a['taille'];B=bytearray(open(P+f+'.bin','rb').read())
rabat(a,B,ba.get('rabat',[]));c=a['col'];T=np.frombuffer(bytes(B[c['p']:c['p']+c['n']*36]),'<f4').reshape(-1,3,3)
for b in ba['boites']: T=creuse(T,b)
while len(B)%8: B.append(0)
print(n,c['n'],'->',len(T));a['col']={'n':len(T),'p':len(B)};B+=np.asarray(T).astype('<f4').tobytes()
for x,o in((P+f+'.bin',B),(P+f+'.json',json.dumps(j,ensure_ascii=False,separators=(',',':')).encode())): open(x+'.tmp','wb').write(o);os.replace(x+'.tmp',x)
