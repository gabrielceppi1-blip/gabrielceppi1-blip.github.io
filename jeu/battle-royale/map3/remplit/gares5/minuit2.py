import sys;sys.path[:0]=['..','.'];from terrasses4 import *
def voir(f):
    K=json.load(open(f))['inst'];r=[]
    for n in K:
        for q in K[n]:
            if len(q)<4 or q[2]<-100 or abs(q[0]-V[1669,0])>12 or abs(q[1]-V[1669,1])>12: continue
            m,v=mv(q[:2]);m,v=float(m[0]),float(v[0])
            if 1658<m<1680 and 1<v<11: r.append((n,round(m,1),round(v,1),round(q[2]-V[1669,2],2)))
    print(f.split('equipes/')[1],[x for x in sorted(r,key=lambda x:x[3])][:40])
voir(S+'final/etat/pret/m2_carte.json');voir(S+'serre/etat_31/pret/m2_carte.json')
K=json.load(open(S+'final/etat/pret/m2_carte.json'));print([ (q['n'],round(q['z']-V[1669,2],2)) for q in K['bat'] if math.dist((q['x'],q['y']),V[1669,:2])<20])
for f in('final/etat/pret/m2_carte.json','serre/etat_31/pret/m2_carte.json','final/avant_lieux/pret3/m2_carte.json'):
    I=json.load(open(S+f))['inst'];print(f,[(n,[round(w,2) for w in q[:4]]) for n in('gm_quai','gm_quai_esc','gm_quai_esc4') for q in I.get(n,[])][:14])
