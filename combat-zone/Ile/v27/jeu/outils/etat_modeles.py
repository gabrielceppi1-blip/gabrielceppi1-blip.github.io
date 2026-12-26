import json,os,re
S='/tmp/claude-0/s/676820219990/scratchpad/'
C=json.load(open(S+'v27/carte/pret/m2_carte.json'));inst=C['inst'];bat={b['n'] for b in C['bat']}
P=json.load(open(S+'plus26/portes_2.json'));A=set()
for f in os.listdir(S+'plus26'):
    if f.endswith('.json') and not f.startswith(('placements','portes','butin')):
        try:
            d=json.load(open(S+'plus26/'+f))
            if isinstance(d,dict) and 'assets' in d: A|=set(d['assets'])
        except Exception: pass
t=open(S+'v26/Final26/coffres_places.js',encoding='utf8').read();M=set(re.findall(r'[{,]\s*"?([a-z][a-z0-9_]+)"?:\[',t))
nb=lambda L:sum(len(inst[n]) for n in L)
print('kinds',len(inst),'known',len([n for n in inst if n in A]),'unknown',[ (n,len(inst[n])) for n in inst if n not in A][:60])
print('buildings kinds',len(bat),'nb',len(C['bat']))
print('bat without doors',sorted({b['n'] for b in C['bat']} - set(P)))
print('bat without chest places',sorted({b['n'] for b in C['bat']} - M))
print('with doors',sum(b['n'] in P for b in C['bat']),'with chests',sum(b['n'] in M for b in C['bat']))
