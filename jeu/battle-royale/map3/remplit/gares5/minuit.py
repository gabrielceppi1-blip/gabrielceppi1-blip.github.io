import sys;sys.path[:0]=['..','.'];from terrasses4 import *
C=json.load(open(S+'final/etat/pret/m2_carte.json'));K=C['inst'];DI=json.load(open(S+'plein/dims.json'));H=np.load(S+'serre/sol_neuf.npz')['H'];at=lambda x,y:float(H[int(round(1280-y)),int(round(x+1280))])
for n in K:
    if n.startswith(('gm_quai','gm_couvert','g4_nom_4','g4_horloge','gm_rampe','gm_voie','gm_train','gm_voiture','gm_loco')):
        r=[]
        for q in K[n]:
            m,v=mv(q[:2]);m,v=float(m[0]),float(v[0])
            if 1600<m<1800 and abs(v)<9 and q[2]>-100: z=pt(m)[2];r.append((round(m),round(v,1),'dessus/rail',round(q[2]+(DI[n][1][2] if n in DI else 0)-z,2),'base',round(q[2]-z,2),'cap',round((q[3]-pt(m)[3])%180)))
        r and print(n,DI.get(n),len(r),sorted(r)[:12])
print([ (m,round(at(*pt(m,v)[:2])-pt(m)[2],1)) for m in range(1640,1770,15) for v in(4.8,-4.8)])
