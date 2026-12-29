import json,gzip,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/'
C=json.load(open(D+'pret/m2_carte.json'));N=C['N'];R=C['R'];n=N*N
b=np.frombuffer(gzip.open(D+'pret/m2_sol.bin.gz').read(),np.uint8);print('octets',len(b)/n)
d=(b[:n].astype(np.int64)|b[n:2*n].astype(np.int64)<<8).reshape(N,N);H=np.cumsum(d,1)&65535;H=H/65535*(C['haut']-C['bas'])+C['bas']
S=b[2*n:].reshape(-1,N,N)
X0,X1,Y0,Y1=205,365,-100,40
i=lambda y:int(round(R-y));j=lambda x:int(round(x+R))
print('hauteurs (lignes y, colonnes x pas 10)');print('      '+' '.join('%5d'%x for x in range(X0,X1,10)))
for y in range(Y1,Y0,-10): print('%5d '%y+' '.join('%5.1f'%H[i(y),j(x)] for x in range(X0,X1,10)))
z=S[:,i(Y1):i(Y0),j(X0):j(X1)];print('couches moyennes',[(k,round(float(z[k].mean()),1),int(z[k].min()),int(z[k].max())) for k in range(len(z))])
RS=json.load(open(D+'pret/m2_reseau.json'));print({k:len(v) if hasattr(v,'__len__') else v for k,v in RS.items()})
for w in RS['W']:
    L=[(round(p[0],0),round(-p[1],0)) for p in w['P'] if X0<p[0]<X1 and Y0<-p[1]<Y1]
    if L: print({k:(v if not isinstance(v,(list,dict)) else len(v)) for k,v in w.items() if k!='P'},len(w['P']),len(w['P'][0]),L[::max(1,len(L)//9)])
print('solides',[ [round(v,1) for v in s] for s in RS['solides'] if X0<s[0]<X1 and Y0<-s[1]<Y1][:8])
pr=lambda x,y:abs(x-283)<75 and abs(y+29)<62
print('BAT',[(b['n'],round(b['x'],1),round(b['y'],1),b['z'],b['tour']) for b in C['bat'] if pr(b['x'],b['y'])])
print({n:[tuple(round(v,1) for v in m[:4]) for m in L if pr(m[0],m[1])][:3]+[sum(pr(m[0],m[1]) for m in L)] for n,L in C['inst'].items() if any(pr(m[0],m[1]) for m in L) and not n.startswith(('arbre','sapin','buisson','rocher','souche'))})
print('nature',sum(pr(m[0],m[1]) for n,L in C['inst'].items() if n.startswith(('arbre','sapin','buisson','rocher','souche')) for m in L))
print('panneaux',[p for p in C['panneaux'] if pr(p[1],p[2])],'coffres',[c for c in C['coffres'] if pr(c[0],c[1])],'planchers',[p for p in C['planchers'] if pr(p[0],-p[1]) or pr(p[0],p[1])][:3])
P=json.load(open(D+'data/m2_placements.json'))
for k in('shops','vehicules','quads','helis','tyroliennes','snipers','noms','duel','or27'):
    print(k,json.dumps(P[k][0])[:200],'|',[json.dumps(v)[:120] for v in P[k] if isinstance(v,(list,dict)) and any(pr(q[a],s*q[c]) for q in [v if isinstance(v,list) else list(v.values())] for a,c,s in((0,1,1),(0,2,-1),(1,2,1)) if len(q)>c and all(isinstance(q[t],(int,float)) for t in(a,c)))][:5])
print('bots',{k:(len(v),json.dumps(v)[:200]) for k,v in P['bots'].items()})
print('ponts/routes',json.dumps(P['routes'][0])[:200])
