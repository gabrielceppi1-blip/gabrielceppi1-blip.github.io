"""un_sol_pu.py : regle 11. Pour chaque batiment, surfaces plates tournees vers le haut, entre -0,1 et 0,6 m, qui depassent du pied des murs ; et triangles de pres par lieu"""
import json,os,sys,numpy as np,importlib
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits2/';sys.path[:0]=[D+'donnees',D+'../aerodrome/pylib'];import shapely as sh
K={}
for f in(D+'pret/pu_kit',D+'../manoir/pret/ml_kit_meubles',D+'../transport/pret/tv_kit'): K.update({n:sum(p['i'] for l in('near','in') for p in a['parts'].get(l,[]))//3 for n,a in json.load(open(f+'.json'))['assets'].items()})
for q in('ci','an','tr'):
    os.environ['PU']=q;import plan_pu as PL;importlib.reload(PL);tot=0
    for n in[*PL.BAT,'sol_'+q]:
        j=json.load(open(D+'pret/entrepot_pu_%s.json'%n));b=open(D+'pret/entrepot_pu_%s.bin'%n,'rb').read();a=next(iter(j['assets'].values()));s=0.;ou=set();P=None if n[:3]=='sol' else sh.Polygon(PL.BAT[n]['P']).buffer(.06,join_style='mitre')
        for l in('near','in'):
            for p in a['parts'].get(l,[]):
                tot+=p['i']//3
                if P is None: continue
                v=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);t=v[np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3)];c=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);w=(c[:,2]>.98*np.linalg.norm(c,axis=1))&(t[...,2].min(1)>-.1)&(t[...,2].max(1)<.6)
                for k in t[w]:
                    x=sh.Polygon(k[:,:2]).difference(P).area
                    if x>.01: s+=x;ou.add((p['m'][-14:],round(float(k[0,2]),2)))
        P is not None and print(n,'surface plate dehors %.2f m2'%s,sorted(ou)[:5])
    print(PL.NOM,'triangles de pres',tot+sum(K.get(o[0],0) for o in PL.objets()))
