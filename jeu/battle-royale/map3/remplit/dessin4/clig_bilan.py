import json,sys,collections
for d in('m_av','m_ap'):
    R,_=json.load(open(d+'/clig.json'));c=collections.Counter()
    for a,n,n2,ma,mb,k,e,p in R:
        if e>=.002 or 'signes' in ma+mb or 'flaque' in ma+mb: continue
        g='route seule' if n=='ROUTE' and n2 in('=','ROUTE') else 'dans un modele' if n2=='=' else 'entre objets et route';c[g+(' (meme matiere)' if ma.split(':')[-1]==mb.split(':')[-1] else ' (deux matieres)')]+=a
    print(d,{k:round(v) for k,v in sorted(c.items())})
