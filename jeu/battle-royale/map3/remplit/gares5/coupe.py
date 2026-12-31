import sys;sys.path[:0]=['.'];from terrasses4 import *
A=np.load(S+'serre/sol_neuf.npz')['H'];B=np.load('essai/H.npy',mmap_mode='r');W=json.load(open('essai/pret/m2_reseau.json'))['W'];TR,l=routes(W);nm=np.concatenate([[w['nom']]*len(w['P']) for w in W if w['nom']!='RAIL'])
at=lambda H,x,y:float(H[int(round(1280-y)),int(round(x+1280))])
for m in(3350,3365,3379,3395,3410):
    r=[]
    for v in range(4,40,3): x,y,z,_=pt(m,-v);d,k=TR.query((x,y));r.append((v,round(at(A,x,y),1),round(at(B,x,y),1),round(d-l[k],1)))
    print(m,'(ecart, sol, sol apres terrasse, distance bord de route',nm[k],')',r)
