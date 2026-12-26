"""python3 juge.py <log> <size> : judges the chests that a match has put down (lines POS of tirage.js), one by one, on the true walls."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from coffres import *
import collections
bu=json.load(open(D+'butin_2.json'))
def juge(P,t):
    lg,pr=.89*t/2,.88*t;c=collections.Counter();ma={};S_={}
    for k,x,y,z,g in P:
        if k=='?' or k not in bu or k not in modeles():c['hors d’un bâtiment connu']+=1;continue
        lv=[q for q in etages(k,bu=bu) if abs(q[0]-z)<.35]
        if not lv:c['hors d’un étage']+=1;continue
        z0=lv[0][0]
        if (k,z0) not in S_:S_[k,z0]=Salle(k,*lv[0])
        s=S_[k,z0];c['jugés']+=1;a=math.radians(g);b=np.array([-math.sin(a),math.cos(a)]);u=np.array([math.cos(a),math.sin(a)]);o=np.array([x,y]);m=[]
        de=min(rayon(s.seg[h],o+u*l,b) for h in(.25,.4,.55) for l in(-lg*.8,0,lg*.8))-pr/2;f=rayon(s.seg[.55],o,-b)-pr/2
        if de>.035:m.append('dos loin du mur')
        if de<-.03 or f<-.02:m.append('dans un mur ou un meuble')
        if f<.6:m.append('tourné vers un mur')
        if min([math.hypot(x-a_,y-b_) for a_,b_ in s.seuils] or [9])<1.0:m.append('devant une porte')
        if min([math.hypot(x-a_,y-b_) for a_,b_ in s.esc] or [9])<.9:m.append('devant un escalier')
        te=s.seuils+s.esc
        if len(te)>1 and not passe(s,[x,y,g],lg,pr,te,s.liens(s.D,te)):m.append('rétrécit un passage')
        for q in m:c[q]+=1
        c['bien posés' if not m else 'mal posés']+=1
        if m:ma.setdefault(k,[]).append((x,y,z,g,m))
    return c,ma
if __name__=='__main__':
    p=[l for l in open(sys.argv[1]) if l.startswith('POS')][0][3:];P=json.loads(p[:p.rfind('],[')]+']]');c,ma=juge(P,float(sys.argv[2]));print(len(P),'coffres');print('\n'.join(f'  {k} : {v} ({100*v/c["jugés"]:.0f} %)' for k,v in c.most_common()))
    if len(sys.argv)>3:
        for k in sorted(ma)[:25]:print(k,ma[k][:2])
