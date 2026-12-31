import json,sys,os
D={}
for f in('../../plein/dims.json','../modeles/dims_rp.json','../idees/dims_id.json','../modeles2/dims_nu.json'):
    if os.path.exists(f): D.update(json.load(open(f)))
C=json.load(open('avant/pret/m2_carte.json'))
def l(p): return ' '.join(f"{n}:{v[1][0]-v[0][0]:.1f}x{v[1][1]-v[0][1]:.1f}x{v[1][2]-v[0][2]:.1f}({len(C['inst'].get(n,[]))})" for n,v in sorted(D.items()) if n.startswith(tuple(p)))
if __name__=='__main__': print(l(sys.argv[1:]))
