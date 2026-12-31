import json,glob,meubles_gm as MB
t={}
for f in glob.glob('../pret/entrepot_gm_*.json'):
    for n,v in json.load(open(f))['assets'].items():
        if n.startswith('entrepot'): t[n[12:]]=sum(q['i'] for q in v['parts']['near'])//3
T={}
for k,d in MB.KITS.items(): T.update({(k,n):sum(q['i'] for q in v['parts']['near'])//3 for n,v in json.load(open('../../%s/pret/%s.json'%(d,k)))['assets'].items()})
o=MB.objets();m=sum(T[(MB.kit(q[0]),q[0])] for q in o);b=sum(t.values())+t['travee']*4+t['pignon'];print('batiments',b,'meubles',len(o),m,'TOTAL',b+m,sorted(t.items(),key=lambda e:-e[1])[:9])
