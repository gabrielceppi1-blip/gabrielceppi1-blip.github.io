"""vue_rp.py SORTIE "u,v,z>u,v,z,champ;…" : le lac dans la visionneuse (vraies matieres, soleil du jeu), avec les arbres et rochers de la map posee (essai/etat), puis une planche essai/SORTIE.jpg"""
import sys,subprocess,os,glob,json,math
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/reperes/';S=D+'../';sys.path.insert(0,D+'donnees');import plan_rp as PL,plan_rp29 as PB
nom,vues=sys.argv[1:3];DZ={'aq':22.,'ob':34.,'ci':20.}[PL.SC];V=D+'essai/vn/';os.makedirs(V,exist_ok=True);IX={n:f for n,f,_ in json.load(open(S+'final/fichiers.json'))};M=[];f=lambda n,l,p:'entrepot_rp_%s:entrepot_rp_%s:%s:%s,%s,%s,%s'%(n,n,l,p[0],p[1],round(p[2]+DZ,3),p[3])
M+=['entrepot_rp_herbe_%s:entrepot_rp_herbe_%s:near:0,0,%s,0'%(PL.SC,PL.SC,DZ)]+[f(n,'near,in',(b['u'],b['v'],b['z'],b['a'])) for n,b in PL.BAT.items()]
C=json.load(open(D+'essai/etat/pret/m2_carte.json'));A={}
for q in('m2_nature','cm_kit','rp_kit','tv_kit','ml_kit_meubles','ca_kit'):
    p=next(k+q for k in(D+'pret/',S+'final/avant_lieux/pret3/',S+'place_cm/pret/',S+'transport/pret/',S+'manoir/pret/',S+'campagne/pret/') if os.path.exists(k+q+'.json'));j=json.load(open(p+'.json'));A.update({n:(q,a,j['mats'],p+'.bin') for n,a in j['assets'].items()})
mj=IX.get('m2_modeles.json') or next(iter(glob.glob(S+'final/etat/data/m2_modeles.json')),None)
if mj:
    J=json.load(open(mj))
    for q,d in J['paquets'].items():
        if q+'.bin' in IX: A.update({n:(q,a,J['mats'],IX[q+'.bin']) for n,a in d['assets'].items() if n not in A and n.startswith(('arbre','sapin','souche'))})
O={};nb=0
if '--brut' in sys.argv:          # pas encore pose : nos objets, a la hauteur de notre terrain
    import numpy as np
    z=np.load(D+'essai/terrain_%s.npz'%PL.SC)['z'];zs=lambda u,v:float(z[int(round((u+108)/1.5)),int(round((v+108)/1.5))]);cl=PB.clos
    for n in C['inst']: C['inst'][n]=[q for q in C['inst'][n] if n.startswith(('arbre','sapin','rocher','buisson','souche')) and not cl(*PL.L(q[0],q[1]))]
    for n,u,w_,zz,a in PB.OBJ: C['inst'].setdefault(n,[]).append([*PL.W(u,w_),PL.ZL+(zs(u,w_) if zz is None else zz),a])
for n,L in C['inst'].items():
    if n not in A or n.startswith('entrepot'): continue
    for q in L:
        u,v=PL.L(q[0],q[1]);d=math.hypot(u,v)
        if d>120: continue
        s=q[4] if len(q)>4 else 1;pk,a,mt,bi=A[n];mine=d<50 or n.startswith(('rp_','cm_'));l='near' if mine or 'far' not in a['parts'] else 'far';k='%s_%d'%(n,round(s*100));o=O.setdefault(pk,dict(assets={},mats=mt,bin=bi))
        if k not in o['assets']: b=json.loads(json.dumps(a));[p.update(mn=[c*s for c in p['mn']],sz=[c*s for c in p['sz']]) for L_ in b['parts'].values() for p in L_];o['assets'][k]=b
        M.append('vn_%s:%s:%s:%s,%s,%s,%s'%(pk,k,l,round(u,2),round(v,2),round(q[2]-PL.ZL+DZ,3),round(q[3]-PL.TOUR if '--brut' not in sys.argv or n.startswith(('arbre','sapin','rocher','buisson','souche')) else q[3],2)));nb+=1
for pk,o in O.items():
    b=o.pop('bin');json.dump(o,open(V+'vn_%s.json'%pk,'w'))
    if os.path.lexists(V+'vn_%s.bin'%pk): os.remove(V+'vn_%s.bin'%pk)
    os.symlink(os.path.abspath(b),V+'vn_%s.bin'%pk)
print('nature et objets',nb,list(O));up=lambda s:','.join(str(round(float(q)+DZ,3)) if i==2 else q for i,q in enumerate(s.split(',')));vues=';'.join('>'.join(up(p) for p in w.split('>')) for w in vues.split(';'))
for o in glob.glob(D+'essai/%s_*.jpg'%nom): os.remove(o)
e=dict(os.environ,DOS=','.join([D+'pret',D+'essai',V,D+'essai/img',S+'batir/pret',S+'ferme/pret',S+'place_cm/pret',S+'beton/pret',S+'transport/pret',S+'batir/vue/img',S+'vertige/pret',S+'temoin/pret',S+'ecole/essai/img',S+'fort/pret',S+'manoir/pret',S+'hopital/pret',S+'final/avant_lieux/pret3',S+'lac/pret',S+'campagne/pret',S+'final/vite/tout32/pret',S+'arbres3/donnees/photos',S+'final/etat/data']))
MANQ=set();DS=e['DOS'].split(',')+[S+k for k in('rue/neuf','batir/pret','batir/vue/img','rue/pret','transport/pret','beton/pret','temoin/pret','final/etat/pret','final/etat/data')];ou=lambda n:any(os.path.exists(d+'/'+n) for d in DS) or n in IX and os.path.exists(IX[n])
for m in M:
    q,n,l=m.split(':')[:3];p=next((d+'/'+q+'.json' for d in DS if os.path.exists(d+'/'+q+'.json')),None)
    if not p or not ou(q+'.bin'): MANQ.add('fichier '+q);continue
    j=json.load(open(p)) if p not in O else O[p];O[p]=j
    for L_ in l.split(','):
        for z in j['assets'][n]['parts'].get(L_,[]):
            for v in (j['mats'].get(z['m']) or {'x':'MATIERE '+z['m']+'.webp'}).values():
                if isinstance(v,str) and '.' in v and not ou(v): MANQ.add(v)
print('MANQUE',sorted(MANQ)[:12])
r=subprocess.run(['bash',S+'place.sh','node',S+'batir/vue/photo.cjs',D+'essai/'+nom+'.jpg',';'.join(M),vues,'1280','760','%.3f,%.3f,0.52'%(-.8*PL._c-.29*PL._s,.8*PL._s-.29*PL._c)],env=e,capture_output=True,text=True)
print('\n'.join(dict.fromkeys(l[:150] for l in (r.stdout+r.stderr).split('\n') if l and 'GPU stall' not in l and 'triangles' not in l))[-900:])
from PIL import Image
L=sorted(glob.glob(D+'essai/%s_*.jpg'%nom),key=lambda s:int(s.split('_')[-1][:-4]));print(len(L),'vues');w,h=900,534
if L: o=Image.new('RGB',(2*w+8,((len(L)+1)//2)*(h+8)-8),(255,255,255));[o.paste(Image.open(q).resize((w,h),Image.LANCZOS),(i%2*(w+8),i//2*(h+8))) for i,q in enumerate(L)];o.save(D+'essai/'+nom+'.jpg',quality=88)
