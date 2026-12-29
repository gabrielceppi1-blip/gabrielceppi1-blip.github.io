"""sec.py : construit chaque piece a blanc (sans ombres ni Blender) pour trouver les fautes. python sec.py [noms]"""
import sys,traceback,time
A=sys.argv[1:];sys.argv=['x']
from lib_ht import *
import bat_ht,kit_ht
for n,f in list(bat_ht.F_.items())+[(k,v) for k,v in kit_ht.KHT.items()]:
    if A and n not in A: continue
    o=[]
    for lo,mo in((0,0),(0,1),(1,0)):
        try: B=Kit(3,bool(lo),bool(mo));t=time.time();f(B);o.append('%d'%sum(len(a) for v in B.T.values() for a in v));c=len(B.col) if not lo and not mo else c;lo or mo or np.save(D+'essai/col_%s.npy'%n,np.array(B.col,np.float32))
        except Exception: tb=traceback.extract_tb(sys.exc_info()[2]);o.append('RATE '+repr(sys.exc_info()[1])[:160]+' @ '+' < '.join('%s:%s:%d %s'%(q.filename.split('/')[-1],q.name,q.lineno,(q.line or '')[:0]) for q in tb[-4:]));break
    print(n,o,'mat',len(B.T),'col',c if 'c' in dir() else '')
