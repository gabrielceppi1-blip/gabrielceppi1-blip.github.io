import json,sys,re
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';C=json.load(open(E+'final/etat/pret/m2_carte.json'));PL=json.load(open(E+'final/etat/data/m2_placements.json'))
if __name__=='__main__':
    r=re.compile(sys.argv[1]);ex=int(sys.argv[2]) if len(sys.argv)>2 else 2
    for n in sorted(C['inst']):
        if r.search(n): L=[q for q in C['inst'][n] if q[2]>-100];print('I',n,len(L),[[round(v,1) for v in q[:5]] for q in L[:ex]])
    for q in C['bat']:
        if r.search(q['n']): print('B',{k:(round(v,1) if isinstance(v,float) else v) for k,v in q.items() if not isinstance(v,(list,dict))})
