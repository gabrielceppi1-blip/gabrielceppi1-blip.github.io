def taille(a):
    from sys import path
    s=0
    for P in a['parts'].values():
        for p in P:
            n=p.get('n',0)
            for k,l in(('p',8),('r',4),('u',8),('c',4),('k',4),('l',8)):
                if isinstance(p.get(k),int): s+=n*l
            if isinstance(p.get('x'),int): s+=p.get('i',0)*(4 if p.get('w') else 2)
    return s
