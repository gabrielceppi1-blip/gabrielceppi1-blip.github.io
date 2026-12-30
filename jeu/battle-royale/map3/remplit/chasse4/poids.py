from marche import *;import glob
L={}
for f in glob.glob('lods_[0-9].json'): L.update(json.load(open(f)))
cb={}
for f in glob.glob('base/pret/*.json'):
    if os.path.islink(f): continue
    j=json.load(open(f))
    if 'assets' in j: cb.update({(n):a['col']['n'] for n,a in j['assets'].items() if n in L and a.get('col')})
r=sorted([(cb.get(n,0)*len(INST[n])-len(col(n))*len(INST[n]),cb.get(n,0),len(col(n)),len(INST[n]),n) for n in L],reverse=True)
print('modele tris',sum(x[1] for x in r),'avant',sum(x[2] for x in r),'; en place, en plus',sum(x[0] for x in r));print(r[:14])
