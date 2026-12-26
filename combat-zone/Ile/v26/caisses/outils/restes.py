"""The ways still under one metre once the rooms are tidied: how wide, where, what is beside."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from ranger import *
def un(k):
    R=json.load(open(S+'v26/caisses/tmp/range.json'))[k];M=Maison(k)
    for n,i in R.get('change',{}).items():
        if i is None:M.ote.add(int(n))
        else:M.L[int(n)]=i
    O=[]
    for z,pts in M.lv:
        s,D,E,te=note(M,z,pts,M.T())
        for r,i,j,l in E:
            if r<HAUT:O.append((k,round(z,2),round(2*r,2),te[i][0],[round(float(v),1) for v in te[i][1:]],te[j][0],[round(float(v),1) for v in te[j][1:]]))
    return O
if __name__=='__main__':
    R=json.load(open(S+'v26/caisses/tmp/range.json'))
    with Pool(3) as p:L=[q for o in p.map(un,[k for k,v in R.items() if v.get('log',{}).get('passages étroits après')]) for q in o]
    L.sort(key=lambda q:q[2]);print(len(L));[print(*q) for q in L]
    def nu(k):pass
