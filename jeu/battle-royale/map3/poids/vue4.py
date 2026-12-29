import pickle;from base import *;import collections,os,subprocess,re
from graphe import SRC
A,DE,M,dbl,U,JS=pickle.load(open(D+'g.pkl','rb'))
js={n:json.loads(lire(n)) for n in E if re.match(r'^plus_esc_\w+\.json$',n)};js['portes_2.json']=json.loads(lire('portes_2.json'))
json.dump({'J':js,'A':A,'F':list(E)},open(D+'a.in','w'));subprocess.run(['node',D+'autos.cjs',D+'a.in',D+'a.out'],check=True);r=json.load(open(D+'a.out'))
c=collections.defaultdict(set)
for k,v in r['R'].items():
    for n in v.get('inst',{}):
        if n.startswith('auto2'): c[n].add(k)
print('auto2 posées sur les petites maps',{n:len(v) for n,v in c.items()});print('jamais',[n for n in A if n.startswith('auto2') and n not in c])
inst=set(json.loads(lire('m2_placements.json'))['inst']);C=['maison_','supermarche','station','hangar_ind','eglise','navire_quai','chantier_','caserne_ind','barrage','mat_radio','quai_ind']
for b in ['plus_maison_val_19','plus_maison_pet_01','plus_supermarche','plus_stations','plus_hangar_ind_1','plus_zz_eglise','plus_navire_quai','plus_chantier_2','plus_caserne_ind_1','plus_barrage_malrive','plus_mat_radio','plus_quai_ind_1','plus_aire']:
    L=[n for n in A if DE[n]==b]
    for n in L[:1] if b!='plus_aire' else L:
        o=collections.Counter()
        for q,t in SRC.items():
            for m in re.finditer(r'(?<![\w$])'+re.escape(n)+r'(?![\w$])',t): o[q]+=1
        print(b,n,'M2' if n in inst else '',dict(o),sorted(x for x in U.get(n,()) if x[:4] in('cart','json')))
vides=[k for k,v in r['R'].items()];print(vides)
