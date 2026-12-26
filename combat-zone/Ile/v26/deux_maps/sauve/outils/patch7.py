import sys
p=sys.path[0]+'/cartes.py';t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]);t=t.replace(a,b)
r("c.box('brique',-13.7,-12.9,5.4,6.2,5.6,8.2,f=2)","c.box('brique',-13.7,-12.9,5.4,6.2,6.24,8.2,f=2)")
r("c.wall('planches',11,-11,19,-11,2.4,t=.16);c.wall('planches',19,-11,19,4,2.4,t=.16,doors=[(3.0,5.0,0,2.4),(10.5,12.5,0,2.4)]);c.wall('planches',19,4,13,4,2.4,t=.16)","c.fence(11,-11,19,-11,2.4);c.fence(19,-11,19,-8,2.4);c.fence(19,-6,19,-.5,2.4);c.fence(19,1.5,19,4,2.4);c.fence(19,4,13,4,2.4)")
r("c.wall('planches',7,-11,11,-11,1.0,t=.16)","c.fence(7,-11,11,-11,1.0)")
r("for z in (.35,1.65): s.bx('bois_sombre'","for z in ((.35,1.65) if h>1.8 else (.6,)): s.bx('bois_sombre'")
r("c.bx('planches',-7.4,1.2,3.0,1.4,1.0,1.1,0);c.bx('toile',-12.5,6.4,3.0,1.2,.9,1.2,15);c.bx('planches',-10,-3.6,3.0,1.0,1.8,1.2,0)","c.crates(-7.4,1.2,1.4,1.0,1.1,0,3.0);c.sacks(-12.5,6.4,1.3,.95,1.2,15,3.0);c.crates(-10,-3.6,1.8,1.0,1.2,90,3.0)")
r("    def crates(s,x,y,l,w,t,yaw):","""    def sacks(s,x,y,l,w,t,yaw,z0=0):
        \"\"\"sacks of flour, two by two, each layer the other way\"\"\"
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);s.bx('toile',x,y,z0,l-.08,w-.08,t-.02,yaw,f=1);n=max(1,round(t/.24));h=t/n
        for j in range(n):
            for i in range(2):
                for m,k,q in ((0,1,0),(.03,.86,.0)):   # a body and a softer top
                    u=(i-.5)*l/2 if j%2 else 0;v=0 if j%2 else (i-.5)*w/2;L_,W_=(l/2-.03,w-.04) if j%2 else (l-.05,w/2-.03);s.bx('toile',x+u*ca-v*sa,y+u*sa+v*ca,z0+j*h+m*.6+.004,L_*(1 if not m else .93),W_*(1 if not m else .84),(h-.05) if not m else h-.03,yaw+((i*3+j*5)%5-2)*1.1,f=2)
    def crates(s,x,y,l,w,t,yaw,z0=0):""")
i=t.index("    def crates(s,x,y,l,w,t,yaw,z0=0)");j=t.index("    def straw(");b=t[i:j]
assert b.count("s.bx('planches',x,y,0,l,w,t,yaw,f=1)")==1 and b.count("j*h+")==5,b.count("j*h+")
b=b.replace("s.bx('planches',x,y,0,l,w,t,yaw,f=1)","s.bx('planches',x,y,z0,l,w,t,yaw,f=1)").replace("j*h+","z0+j*h+");t=t[:i]+b+t[j:]
# the sacks of the ground floor, the same way
a="        c.bx('toile',x,y,0,.8,.55,.62,20);c.bx('toile',x,y,.62,.66,.46,.28,35)\n"
r(a,"        c.sacks(x,y,.84,.6,.72,20);c.sacks(x,y,.66,.46,.24,35,.72)\n")
r("    for i in range(7): c.bx('toile',-7.2,-2.0,i*.3,2.0 if i<5 else 1.5,1.0,.31,32+i%2*5)","    c.sacks(-7.2,-2.0,2.0,1.0,1.5,32);c.sacks(-7.2,-2.0,1.5,.95,.6,37,1.5)")
open(p,'w',encoding='utf8').write(t)
