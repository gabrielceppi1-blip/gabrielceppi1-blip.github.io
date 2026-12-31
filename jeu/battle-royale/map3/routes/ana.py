import json,collections,re,gzip,numpy as np,sys
P=sys.argv[1]+'/'
J=json.load(open(P+'m2_voies.json'));c=collections.Counter();v=collections.Counter()
for f in J: k=(f['n'],f['m'],str(f.get('lieu')));c[k]+=1;v[k]+=f['ni']//3
for k in sorted(c):
    if re.match('chaussee|dalle|bordure|marq|pass|peint',k[0]): print(*k,c[k],v[k])
print(set(f['n'] for f in J));print(J[0])
C=json.load(open(P+'m2_carte.json'));print({k:(len(x) if hasattr(x,'__len__') else x) for k,x in C.items()});print(C['bat'][0])
I=C['inst'];V=[(n,len(I[n])) for n in I if re.search('voit|cita|berl|bus|car|camion|fourg|4x4|pick|taxi|ambul|police|auto|van|suv|tv_|truck|depan|moto|remorq|jeep|break|coupe|epave',n)];print(V)
print([ (k,C['lieux'][k] if isinstance(C['lieux'],dict) else k) for k in list(C['lieux'])[:3]] if 'lieux' in C else '')
