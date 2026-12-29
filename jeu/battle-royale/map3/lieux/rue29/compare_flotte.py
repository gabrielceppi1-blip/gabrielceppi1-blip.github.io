"""compare_flotte.py : what flotte.py says of our copy, against the town that is online (final/etat/pret), piece by piece"""
import re,collections
def l(f):
    c={}
    for x in open(f):
        m=re.match(r'(FLOTTE|VIDE|ENFONCE) (\d+) (\{.*\})',x)
        if m: c[m[1]]=(int(m[2]),collections.Counter(eval(m[3])))
    return c
a,b=l('../flotte_ligne.log'),l('../flotte.log')
for k in sorted(set(a)|set(b)): x,y=a.get(k,(0,collections.Counter())),b.get(k,(0,collections.Counter()));print(k,'en ligne',x[0],'copie',y[0],'en plus',dict(y[1]-x[1]),'en moins',dict(x[1]-y[1]))
