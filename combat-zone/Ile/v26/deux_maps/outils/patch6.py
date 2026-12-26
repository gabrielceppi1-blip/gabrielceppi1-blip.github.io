import sys
D=sys.path[0]
class F:
    def __init__(s,p):s.p=D+'/'+p;s.t=open(s.p,encoding='utf8').read()
    def r(s,a,b,n=1):
        assert s.t.count(a)==n,(s.p,s.t.count(a),a[:90]);s.t=s.t.replace(a,b);return s
    def w(s):open(s.p,'w',encoding='utf8').write(s.t)
C=F('cartes.py')
C.r("c.group(type='slide',a=[x0+1.0,y],b=[x1-1.0,y],v=.45,phase=i*.5+(0 if sx>0 else .25)","# the two covers go together, always the same gap: they never meet and nobody is squeezed between them\n            c.group(type='slide',a=[x0+1.0+i*2.7,y],b=[x1-1.0-(1-i)*2.7,y],v=.4,phase=0 if sx>0 else .5")
C.r("span=[x1-x0-2.0,1.2])","span=[x1-x0-4.7,1.2])")
C.r("for p in g['P']: yield p,((g['a'][0]+g['b'][0])/2,g['a'][1],0)","for p in g['P']: yield p,(g['a'][0]+(g['b'][0]-g['a'][0])*OU[0],g['a'][1],0)")
C.r("def prims(c):","OU=[.5]   # where the covers are when one looks\ndef prims(c):")
C.r("        c.sight=sight(c);b,n=starts(c)","""        V=[]
        for OU[0] in ((0,.33,.67,1) if c.k['id']=='fonderie' else (.5,)): V.append(sight(c))
        OU[0]=.5;c.sight=max(V,key=lambda q:q[0]);b,n=starts(c)""")
C.w()
B=F('dm_bouge.js')
B.r("n++;if(pris())caught++}","n++;if(pris()){caught++;const p=P();console.log('pris',dx);T.push(`pris ${e.n} dx ${dx} en ${[p.x,p.y-5,-p.z].map(v=>v.toFixed(2))} couvercles ${C().map(q=>q.x.toFixed(2))}`)}}")
B.w()
V=F('dm_vues.sh')
V.r("['f_passerelle',0,9.65,4.6,-7,6.2,-5,76]","['f_coulee',-1.2,6.65,-1.2,-9,5.9,-5.5,74]")
V.r("['m_roue',5.5,6.8,10.5,-1.5,6.8,-1,72]","['m_roue',-4,6.65,9.8,-1,7.2,-1,76]").r("['m_carte',4.5,10.4,14.5,-6,6,-2,66]","['m_carte',4.5,10.4,14.5,-6,6,-2,66],['m_est',1.4,6.65,-8,-7,7.3,1,76]")
V.w()
