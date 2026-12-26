# fiches.py: what the builder must know of every model it may place -> data/fiches.json (footprint, size, floor of the walls, triangles, doors, loot, file). Newest pack first: a model finished by lieux2 replaces its stand-in at the next build.
import json,os,re
S='/tmp/claude-0/s/676820219990/scratchpad'
p=json.load(open(S+'/v27/plan/plan27.json'))
D=['v27/lieux2/modeles','v27/lieux/modeles','v26/maisons/pret','v26/lieux/modeles']
A={}
for d in D:
    if not os.path.isdir(S+'/'+d): continue
    for f in sorted(os.listdir(S+'/'+d)):
        if not f.endswith('.json') or not os.path.exists(S+'/'+d+'/'+f[:-4]+'bin'): continue
        try: j=json.load(open(S+'/'+d+'/'+f))
        except Exception: continue
        for n in j.get('assets') or {}: A.setdefault(n,(d+'/'+f[:-5],j))
for f in sorted(os.listdir(S+'/plus26')):
    if f.endswith('.json') and not f.startswith('Arme'):
        try: j=json.load(open(S+'/plus26/'+f))
        except Exception: continue
        if isinstance(j,dict):
            for n in j.get('assets') or {}: A.setdefault(n,('plus26/'+f[:-5],j))
AUTRE={'eglise_val_01':['eglise_val_01','eglise_creuse','eglise'],'chapelle_val_01':['chapelle_val_01','chapelle_lierre','chapelle']}
noms=set(b['n'] for q in p['quartiers']+p['petits_lieux'] for b in q['batiments'])
PO=json.load(open(S+'/v27/lieux2/poses27.json'))['poses'];noms|=set(q['n'] for q in PO)
R={}
def sain(n):
    j=A[n][1];return all(q['m'] in j['mats'] for v in j['assets'][n]['parts'].values() for q in v)
def choix(n):
    if n in A: return n
    for c in AUTRE.get(n,[]):
        if c in A and sain(c): return c
    e=p['modeles_a_faire'].get(n,{}).get('en_attendant')
    return e if e in A else None
for n in noms: R[n]=choix(n)
props=json.load(open('data/objets.json')) if os.path.exists('data/objets.json') else []
F={}
for n in set(v for v in R.values() if v)|set(x for x in props if x in A):
    f,j=A[n];a=j['assets'][n];P=a['parts'];t=a.get('taille')
    if not t:
        L=P.get('near') or P.get('far') or []
        t=[min(q['mn'][i] for q in L) for i in (0,1,2)]+[max(q['mn'][i]+q['sz'][i] for q in L) for i in (0,1,2)]
    def de(k):
        v=j.get(k); 
        return v.get(n,[]) if isinstance(v,dict) else []
    F[n]={'f':f,'pied':a.get('pied') or [t[0],t[1],t[3],t[4]],'taille':[round(x,2) for x in t],'tri':{k:sum(q['i'] for q in v)//3 for k,v in P.items()},'portes':de('portes'),'butin':de('butin'),'lampes':len(a.get('lamps') or []),'vieux':a.get('vieux'),'etages':a.get('etages'),'tyrolienne':a.get('tyrolienne'),'battants':[[b.get('x'),b.get('y')] for b in a.get('battants') or [] if isinstance(b,dict)],'passages':a.get('passages') or [],'a_poser':a.get('a_poser') or [],'col':(a.get('col') or {}).get('n',0)}
for v,s in(('controle_ind_p','controle_ind'),('halle_peage_ind_p','halle_peage_ind'),('entrepot_ind_3_f','entrepot_ind_3')): F[v]={**F[s],'de':s} # the same with another sign (extrait.py)
json.dump({'pour':R,'fiches':F},open('data/fiches.json','w'))
print(len(F),'provisoires',{k:v for k,v in R.items() if k!=v})
