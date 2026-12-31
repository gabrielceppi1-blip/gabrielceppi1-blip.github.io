D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/'
def R(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
import random,math
from PIL import Image,ImageDraw
q=random.Random(4);T=1024;I=Image.new('RGB',(T,T),(206,168,92));d=ImageDraw.Draw(I)
for i in range(9000):
    x,y=q.random()*T,q.random()*T;a=q.gauss(0,.35);l=q.uniform(40,150);c=q.choice([(232,200,122),(222,186,104),(196,154,78),(240,214,146),(176,134,66),(214,176,96)]);k=q.uniform(.9,1.06);c=tuple(min(255,int(v*k)) for v in c);w=q.randint(3,6)
    for ox in(-T,0,T):
        for oy in(-T,0,T):
            if -160<x+ox<T+160 and -160<y+oy<T+160: d.line([(x+ox,y+oy),(x+ox+l*math.cos(a),y+oy+l*math.sin(a))],fill=c,width=w)
I.resize((512,512),Image.LANCZOS).save(D+'../pret/ml_paille_col.webp',quality=78,method=5)
l=open(D+'lib_ml.py',encoding='utf8').read()
l=R(l,"PLA='ind_ml_platre';_n(PLA,'platre',3.)","PLA='ind_ml_platre';_n(PLA,'platre',3.);PAI='ind_ml_paille';_n(PAI,'paille',.8)")
i=l.index("def chemi_toit(")
l=l[:i]+'''def foin(B,x,y,z,a,n=1):
    """golden straw bales, one to three, tied with two strings, loose straw on the floor"""
    r=sols(x,y,z,a);P=((0,0,0),(.12,.06,.44))[:n] if n<3 else ((-.52,0,0),(.5,.03,0),(.02,.04,.44))
    for i,(u,v,h) in enumerate(P):
        k=r.a(u,v,h);cous(B,k,-.49,.49,-.25,.25,-.01,.44,PAI,0,5,9.);B.loin and B.boite(k,-.49,.49,-.25,.25,0,.44,PAI,"xXyYZ");B.bloc(k,-.48,.48,-.24,.24,0,.44,"xXyYZ")
        B.pres and [B.tube([k.p(e,-.255,.02),k.p(e,-.255,.42),k.p(e,-.23,.445),k.p(e,.23,.445),k.p(e,.255,.42),k.p(e,.255,.02)],.008,PE,4,ORANGE) for e in(-.2,.2)]
    if B.pres:
        q=random.Random(int(x*7+y*5))
        for j in range(3): X,Y=r.p(q.uniform(-.8,.8),-.42+q.uniform(-.2,.2),0)[:2];w,g=q.uniform(.14,.3),q.uniform(0,6);quad(B,[(X+w*C_(g+t),Y+w*S__(g+t),z+.006+.002*j) for t in(0,1.2,2.6,4.1,5.2)],(0,0,1),PAI)
'''+l[i:]
a_="for c in LU:\n        pan(c-w,c+w,ht,H);"
l=R(l,a_,"for c in LU:\n        if not B.loin:      # la tranche des pans, de chaque cote de la lucarne et au-dessus\n            e_=nr*.17;[quad(B,[P(c+s*w,0),P(c+s*w,ht),tuple(V3(*P(c+s*w,ht))-e_),tuple(V3(*P(c+s*w,0))-e_)],r.x*-s,mi) for s in(-1,1)];quad(B,[P(c-w,ht),P(c+w,ht),tuple(V3(*P(c+w,ht))-e_),tuple(V3(*P(c-w,ht))-e_)],r.y*-1,mi)\n        pan(c-w,c+w,ht,H);")
open(D+'lib_ml.py','w',encoding='utf8').write(l)
m=open(D+'meubles_ml.py',encoding='utf8').read()
m=R(m,"for d,f in(((0,.12),\"Z\"),((-ep-.12,-ep),\"z\"))];return r","for d,f in(((0,.12),\"Z\"),((-ep-.12,-ep),\"z\")) if ma!=VI];return r")
open(D+'meubles_ml.py','w',encoding='utf8').write(m)
a=open(D+'autres_ml.py',encoding='utf8').read()
a=R(a,"za,.3,[T0],PV,VI,2.6)","za,.3,[T0],PV,PLA,2.6)")
a=R(a,"[(11.,8.6,zb_-.4,(1.5,1.3,.9),8.,False)]","[(11.,8.6,zb_-.4,(1.5,1.3,.9),8.,False)]+[(x,0.,zb_+2.,(1.8,1.6,1.2),10.,False) for x in(-11.,-4.,3.,10.)]")
a=R(a,"noyau=(Z[0],zt+1.05));","noyau=(Z[0],zt+1.05));[garde(B,[(1.66*C_(rd(g)),1.66*S__(rd(g)),z0_+(z1_-z0_)*g/315.+.05) for g in np.linspace(14,306,11)],.95,SOMBRE,plinthe=False) for z0_,z1_ in zip(Z,Z[1:])];")
open(D+'autres_ml.py','w',encoding='utf8').write(a)
