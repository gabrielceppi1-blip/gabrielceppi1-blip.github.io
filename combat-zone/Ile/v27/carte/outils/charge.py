# charge.py: what must be read, in which order -> pret/m2_charge.json. First what is needed to jump from the plane, then the packs of each quarter, nearest first. Sizes as sent (gzip for shapes).
import json,os,gzip,collections
S='/tmp/claude-0/s/676820219990/scratchpad';C=S+'/v27/carte'
F=json.load(open(C+'/data/fiches.json'))['fiches'];J=json.load(open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_carte.json'));cache=C+'/data/tailles.json';T=json.load(open(cache)) if os.path.exists(cache) else {}
DI=['v27/lieux2/images','v27/lieux2/modeles','plus26','plus25','v26/maisons/pret','v15/donnees/beau','v15/donnees/petit','v22/pret','v25/pret/industrie','plus21']
def poids(f):
    k=f+str(os.path.getmtime(S+'/'+f+'.bin'))
    if k not in T: T[k]=sum(len(gzip.compress(open(S+'/'+f+e,'rb').read(),6)) for e in('.bin','.json'))
    return T[k]
bat=set(b['n'] for b in J['bat'])|set(b['n'] for b in J['etages']);obj=[n for n in J['inst'] if n not in bat and n in F]
PQ=json.load(open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_paquets.json'))
for n in F:
    if PQ.get(n) in(['m2_objets'],['m2_nature']): F[n]['f']='v27/carte/pret/'+PQ[n][0]
def paquets(N): return sorted(set(F[n]['f'] for n in N if n in F))
im={}
def images(L):
    o=set()
    for f in L:
        for v in json.load(open(S+'/'+f+'.json')).get('mats',{}).values():
            for t in v.values():
                if isinstance(t,str) and t.endswith('.webp'):
                    for d in DI:
                        if os.path.exists(f'{S}/{d}/{t}'): im[t]=os.path.getsize(f'{S}/{d}/{t}');o.add(t);break
    return o
sol=['m2_sol.bin.gz','m2_carte.json','m2_reseau.json','m2_voies.json','m2_voies.bin.gz','m2_loin.json','m2_loin.bin.gz','m2_jeu.json','m2_marche.bin.gz','m2_paquets.json']
def pz(f): b=open(C+'/'+__import__('os').environ.get('PRET','pret')+'/'+f,'rb').read();return len(b) if f.endswith('.gz') else len(gzip.compress(b,6))
nature=paquets([n for n in obj if n.startswith(('sapin','arbre','buisson','souche','rocher'))]);reste=paquets(obj);saut=sum(pz(f) for f in sol)+sum(poids(f) for f in nature);Q=collections.defaultdict(set)
for b in J['bat']+J['etages']: Q[b.get('lieu') or next((q['lieu'] for q in J['bat'] if q['n']==b['de'] and abs(q['x']-b['x'])<1),'')].add(F[b['n']]['f'])
tout=set(paquets(bat))|set(reste);ti=images(tout);mb=lambda v:round(v/1e6,1)
R={'saut':{'fichiers':sol,'paquets':[f.split('/')[-1] for f in nature]},'objets':[f.split('/')[-1] for f in reste if f not in nature],'quartiers':{q:sorted(f.split('/')[-1] for f in v) for q,v in Q.items()}}
json.dump(R,open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_charge.json','w'),ensure_ascii=False);json.dump(T,open(cache,'w'))
print('pour sauter',mb(saut),'Mo | formes de toute la map',mb(sum(pz(f) for f in sol)+sum(poids(f) for f in tout)),'Mo en',len(tout),'paquets | images portees',len(ti),mb(sum(im[t] for t in ti)),'Mo, dont neuves pour le jeu :',[t for t in ti if not any(os.path.exists(f'{S}/{d}/{t}') for d in('plus26','plus25','v15/donnees/beau','v15/donnees/petit','v22/pret','plus21'))]);print({q:mb(sum(poids(f) for f in v)) for q,v in Q.items()})
