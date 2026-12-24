import json,os,re,numpy as np,zlib
V='/tmp/claude-0/s/676820219990/scratchpad/v192/';S='/tmp/claude-0/s/676820219990/scratchpad/';IM=V+'outils/images/';JEU=[S+'plus191/',S+'v15/donnees/petit/'];src=open(V+'pose/prends.sh').read();i=src.index('def serre(');j=src.index('for x in os.listdir(F)');exec(src[i:j]);vu=set();tot=0
for m in 'cloitre rotonde serre toits chai train palace theatre'.split():
    a=V+f'juge/avant/{m}/plus_esc_{m}';o=V+f'cartes/{m}/sortie/plus_esc_{m}';A,B=json.load(open(a+'.json')),json.load(open(o+'.json'));ab,bb=open(a+'.bin','rb').read(),open(o+'.bin','rb').read()
    na,nb=A['carte']['nav'],B['carte']['nav'];ha,hb=[np.frombuffer(x,np.int16,n['n']**2,n['p']) for x,n in((ab,na),(bb,nb))];ca,cb=[np.frombuffer(x,np.uint16,J['col']['n']*9,J['col']['p']) for x,J in((ab,A),(bb,B))]
    fin=max([p['x']+p['i']*(4 if p['w'] else 2) for p in B['parts']]+[B['col']['p']+B['col']['n']*18]);manque=[f[k] for f in B['mats'].values() for k in 'dna' if f.get(k) and not any(os.path.exists(q+f[k]) for q in JEU+[IM])];sans=[p['m'] for p in B['parts'] if p['m'] not in B['mats']]
    z=len(serre(o+'.json',o+'.bin'));l=os.path.getsize(V+f'cartes/{m}/sortie/'+B['carte']['lum']['f']);im={f[k] for f in B['mats'].values() for k in 'dna' if f.get(k)};im={x for x in im if not any(os.path.exists(q+x) for q in JEU)};pi=sum(os.path.getsize(IM+x) for x in im);neuf=sum(os.path.getsize(IM+x) for x in im-vu);vu|=im;t=z+l+os.path.getsize(o+'.json')//4;tot+=t+neuf
    K=lambda J:{k:v for k,v in J['carte'].items() if k!='air'}
    print(f"{m:8s} grille pareille {bool((ha==hb).all())}, chocs pareils {ca.shape==cb.shape and bool((ca==cb).all())}, fiche pareille {K(A)==K(B)}, fin {fin<=len(bb)}, manque {manque} {sans}, triangles {sum(p['i'] for p in B['parts'])//3}, poids {(t+pi)/1e6:.2f} Mo dont images {pi/1e6:.2f}")
print('total, images communes comptées une fois : %.1f Mo'%(tot/1e6))
