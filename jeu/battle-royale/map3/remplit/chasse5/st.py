import json
for f in ['../chasse4/marche_v37b.json','../chasse4/marche_finale.json']:
    d=json.load(open(f)); print(f,type(d).__name__)
    for k,v in d.items():
        s=json.dumps(v); print(' ',k,len(v) if hasattr(v,'__len__') else v, s[:350])
