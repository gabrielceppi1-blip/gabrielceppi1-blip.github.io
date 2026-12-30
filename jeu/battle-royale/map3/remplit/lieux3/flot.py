"""flot.py [de] [a] : flotte.py sur nos lieux, et seulement ce qui touche NOS objets."""
import sys,json,subprocess,os,math;sys.path.insert(0,'.')
from plan_lieux3 import LX
A=json.load(open('avant/pret/m2_carte.json'))['inst'];B=json.load(open('essai/pret/m2_carte.json'))['inst'];N={(n,round(q[0],2),round(q[1],2)) for n,l in B.items() for q in l[len(A.get(n,[])):]};t=0
for nom,(x,y,c,R) in list(LX.items())[int(sys.argv[1]):int(sys.argv[2])]:
    f='essai/flotte_%s.json'%x;os.path.exists(f) and os.remove(f);r=subprocess.run([sys.executable,'../../final/flotte.py','essai/pret','%s,%s'%(x,y),str(R*1.2)],capture_output=True,text=True)
    if not os.path.exists(f): print(nom,'ECHEC',r.stderr[-300:]);continue
    o=[o for o in json.load(open(f)) if (o[1],round(o[2][0],2),round(o[2][1],2)) in N];t+=len(o);print(nom,len(o),[(a[0],a[1],[round(v,2) for v in a[3:5]]) for a in o[:9]])
print('signales',t)
