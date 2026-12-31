import json,gzip,numpy as np,sys,collections
P=sys.argv[1]+'/';J=json.load(open(P+'m2_voies.json'));B=gzip.open(P+'m2_voies.bin.gz').read()
W=collections.defaultdict(list);Y=collections.defaultdict(collections.Counter)
for f in J:
    if not f['n'].startswith(('chaussee','dalle')) or not f['m'].startswith('sol_'): continue
    b=np.frombuffer(B,'<i2',f['nv']*4,f['b']).reshape(-1,4);la=b[:,2]/100.;d=b[:,0]/100.;k=abs(la)<.05;W[(f['n'],str(f.get('lieu')))]+=list(d[k]);Y[(f['n'],str(f.get('lieu')))].update(np.unique(b[:,1]).tolist())
for k in sorted(W):
    a=np.array(W[k]);print(k,len(a),np.percentile(a,[5,50,95]).round(2) if len(a) else '',dict(list(Y[k].items())[:5]))
C=json.load(open(P+'m2_carte.json'));I=C['inst'];M=json.load(open(P+'m2_paquets.json'))
print(type(M),str(M)[:200]);print([ (n,I[n][0]) for n in('tv_citadine','auto2_berline_epave') if n in I])
print(' '.join(sorted(n for n in I if not n.startswith(('entrepot','arbre','sapin','buisson','rocher'))))[:2600])
