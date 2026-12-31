import sys;sys.path[:0]=['..','.'];import json,math,numpy as np;from terrasses4 import *
J=json.load(open(S+'final/etat/pret/m2_carte.json'))['inst'];K=json.load(open('essai/pret/m2_carte.json'))['inst'];D=set(json.load(open('essai/deja.json')))
ce={g:pt(c[3],c[0]*9) for g,c in GARES.items()}
for n,l in J.items():
    if n.startswith('g4_'): continue
    b={(round(q[0],2),round(q[1],2)) for q in K.get(n,[]) if q[2]>-100}
    for q in l:
        if q[2]>-100 and (round(q[0],2),round(q[1],2)) not in b and '%s %.1f %.1f'%(n,q[0],q[1]) not in D and not n.startswith(('buisson','br_wagon','gm_buttoir')):
            g=min(ce,key=lambda g:math.dist(ce[g][:2],q[:2]));m,v=mv(q[:2]);print(n,g,'m',round(float(m[0])),'v',round(float(v[0]*GARES[g][0]),1),end=' ; ')
