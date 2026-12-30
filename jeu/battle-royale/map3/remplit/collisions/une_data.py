"""une_data.py <pret> <data> MODELE : comme une.py, mais dans les fichiers que le jeu lit (data/m2_modeles.json et data/p/*.bin), quand donnees3 est deja passe"""
import sys;n=sys.argv[3]
from oter import *
M=json.load(open(D+'m2_modeles.json'));k=next(k for k,v in M['paquets'].items() if n in v['assets']);a=M['paquets'][k]['assets'][n];f=D+'p/'+k+'.bin';B=bytearray(open(f,'rb').read());ba=json.load(open(ICI+'baies.json'))[n]
rabat(a,B,ba.get('rabat',[]));c=a['col'];T=np.frombuffer(bytes(B[c['p']:c['p']+c['n']*36]),'<f4').reshape(-1,3,3)
for b in ba['boites']: T=creuse(T,b)
while len(B)%8: B.append(0)
print(n,k,c['n'],'->',len(T));a['col']={'n':len(T),'p':len(B)};B+=np.asarray(T).astype('<f4').tobytes()
J=json.load(open(D+'fichiers.json'))
for q in J:
    if q[0]==k+'.bin': q[2]=len(B)
for x,o in((f,B),(D+'m2_modeles.json',json.dumps(M,ensure_ascii=False,separators=(',',':')).encode()),(D+'fichiers.json',json.dumps(J,ensure_ascii=False,separators=(',',':')).encode())): open(x+'.tmp','wb').write(o);os.replace(x+'.tmp',x)
