"""sec.py [noms] : construit chaque batiment a blanc (sans ombres) pour trouver les fautes et compter les triangles."""
import sys,traceback;A=sys.argv[1:];sys.argv=['x'];sys.dont_write_bytecode=True
from bat31 import *
print('VB',VB,PAL[VB].round(2))
for n,f in F.items():
    if A and n not in A: continue
    o=[]
    for lo,mo in((0,0),(0,1),(1,0)):
        try: B=Kit(3,bool(lo),bool(mo));f(B);o.append(sum(len(a) for v in B.T.values() for a in v));lo or mo or o.append('col%d'%len(B.col))
        except Exception: tb=traceback.extract_tb(sys.exc_info()[2]);o.append('RATE '+repr(sys.exc_info()[1])[:150]+' @ '+' < '.join('%s:%d'%(q.name,q.lineno) for q in tb[-4:]));break
    try:
        j=json.load(open(D+'../temoin/pret/%s.json'%n));o.append(('avant',{k:sum(p['i'] for p in v)//3 for k,v in j['assets'][n]['parts'].items()}))
    except FileNotFoundError: pass
    print(n,o,flush=True)
