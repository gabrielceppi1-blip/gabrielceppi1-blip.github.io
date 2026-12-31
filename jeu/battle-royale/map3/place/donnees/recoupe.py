"""recoupe(nom, D, b, morts, garde) : ôte des modèles d'un fichier partagé. Leur place dans le .bin est mise à zéro (rien ne bouge, et zlib n'en fait plus rien) ; leurs matières qui ne servent à personne partent du .json."""
def bouts(a):
    for P in a['parts'].values():
        for p in P:
            n=p.get('n',0)
            for k,l in(('p',8),('r',4),('u',8),('c',4),('k',4),('l',8)):
                if isinstance(p.get(k),int): yield p[k],p[k]+n*l
            if isinstance(p.get('x'),int): yield p['x'],p['x']+p.get('i',0)*(4 if p.get('w') else 2)
def recoupe(D,b,morts,garde_mats):
    v=bytearray(len(b));N={k:a for k,a in D['assets'].items() if k not in morts};M=bytearray(len(b))
    for k in morts:
        if k in D['assets']:
            for i,j in bouts(D['assets'][k]): M[i:j]=b'\1'*(j-i)
    for a in N.values():
        for i,j in bouts(a): M[i:j]=bytes(j-i)
    r=bytes(0 if m else x for x,m in zip(b,M))
    sert={p['m'] for a in N.values() for P in a['parts'].values() for p in P}|{p['m'] for k in morts if 0 for p in()}
    seuls={p['m'] for k in morts if k in D['assets'] for P in D['assets'][k]['parts'].values() for p in P}-sert
    return {**D,'assets':N,'mats':{m:x for m,x in D['mats'].items() if m not in seuls or m in garde_mats}},r
