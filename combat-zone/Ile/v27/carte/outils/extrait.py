# extrait.py: the few models the island takes from the large common packs of the game, alone in one pack: pret/m2_objets.bin/.json (same format). m2_paquets.json is changed to match.
import json,os,collections,struct
S='/tmp/claude-0/s/676820219990/scratchpad';C=S+'/v27/carte'
F=json.load(open(C+'/data/fiches.json'))['fiches'];J=json.load(open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_carte.json'));PQ=json.load(open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_paquets.json'));used=set(J['inst'])|set(b['n'] for b in J['etages'])
G=collections.defaultdict(list)
# the same model with another sign: {name: (model, [((u, v) of the line in ind_signes, (u, v) of the new one)])}
VAR={'controle_ind_p':('controle_ind',[((.5,.28),(.5,0)),((.5,.375),(.5,.1875))]),'halle_peage_ind_p':('halle_peage_ind',[((0,.375),(.5,.1875))]),'entrepot_ind_3_f':('entrepot_ind_3',[((.5,.28),(0,.09375))])}
for n in used:
    if n in F: G[F[n]['f']].append(n)
GL={}
for f in sorted(os.listdir(S+'/plus26')):
    if f.endswith('.json') and f.startswith(('plus_','objets')):
        try: x=json.load(open(S+'/plus26/'+f)).get('mats') or {}
        except Exception: continue
        for m in x: GL.setdefault(m,x[m])
NAT=lambda n:n.startswith(('sapin','arbre','buisson','souche','rocher'))
def fait(nom):
    OUT=bytearray();A={};M={};BU={};PO={};av=0
    for f,L0 in sorted(G.items()):
        L=[n for n in L0 if NAT(n)==(nom=='m2_nature')]
        j=json.load(open(f'{S}/{f}.json'));t=os.path.getsize(f'{S}/{f}.bin')
        if not any(n in VAR for n in L) and(not L or len(j['assets'])<=len(L0)+1 or t<4e5): continue
        L=[n for n in L if n in VAR] if len(j['assets'])<=len(L0)+1 or t<4e5 else L
        b=open(f'{S}/{f}.bin','rb').read();av+=len(b);tous=sorted({v for a in j['assets'].values() for P in a['parts'].values() for p in P for k,v in p.items() if k in 'pruxclk' and isinstance(v,int)}|{a['col']['p'] for a in j['assets'].values() if isinstance(a.get('col'),dict) and 'p' in a['col']}|{len(b)})
        import bisect
        def copie(o,n=None):
            if o>=len(b): return 0
            e=tous[bisect.bisect_right(tous,o)] if n is None else o+n
            if o>=len(b): return 0
            while len(OUT)%4: OUT.append(0)
            r=len(OUT);OUT.extend(b[o:e]);return r
        for n in L:
            a=json.loads(json.dumps(j['assets'][VAR[n][0] if n in VAR else n]))
            for P in a['parts'].values():
                for p in P:
                    T=dict(p=p['n']*8,r=p['n']*4,u=p['n']*8,x=p['i']*(4 if p['w'] else 2),c=p['n']*4,l=p['n']*8,k=p['n']*4)
                    for k,s in T.items():
                        if k in p and isinstance(p[k],int): p[k]=copie(p[k],s)
                    if n in VAR and p['m']=='ind_signes':
                        U=struct.unpack_from(f"<{p['n']*2}f",OUT,p['u']);U=list(U);X=struct.unpack_from(f"<{p['i']}{'I' if p['w'] else 'H'}",OUT,p['x']);nb=0;vu={}
                        for t3 in range(0,len(X),3):
                            q=X[t3:t3+3];cu=sum(U[i*2] for i in q)/3;cv=sum(U[i*2+1] for i in q)/3
                            for(a0,b0),(a1,b1)in VAR[n][1]:
                                if a0<=cu<a0+.5 and b0-.01<=cv<b0+.095:
                                    for i in q: vu[i]=(a1-a0,b1-round(b0/.09375)*.09375)
                        for i,(du,dv) in vu.items(): U[i*2]+=du;U[i*2+1]+=dv
                        struct.pack_into(f"<{p['n']*2}f",OUT,p['u'],*U);print('enseigne',n,len(vu),'points')
                    m=p['m'];M[m]=j['mats'].get(m) or GL.get(m) or M.get(m)
                    if not M[m]: print('matiere absente',n,m);M.pop(m)
            if isinstance(a.get('col'),dict) and 'p' in a['col']: a['col']['p']=copie(a['col']['p'])
            A[n]=a;PQ[n]=[nom]
            for k,D in(('butin',BU),('portes',PO)):
                v=j.get(k);n0=VAR[n][0] if n in VAR else n
                if isinstance(v,dict) and n0 in v: D[n]=v[n0]
    json.dump({'assets':A,'mats':M,'butin':BU,'portes':PO},open(C+'/'+__import__('os').environ.get('PRET','pret')+'/'+nom+'.json','w'),ensure_ascii=False,separators=(',',':'));open(C+'/'+__import__('os').environ.get('PRET','pret')+'/'+nom+'.bin','wb').write(OUT)
    print(len(A),'modeles pris dans de grands paquets :',round(av/1e6,1),'Mo ->',round(len(OUT)/1e6,1),'Mo, matieres',len(M))
fait('m2_nature');fait('m2_objets')
json.dump(PQ,open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_paquets.json','w'))
