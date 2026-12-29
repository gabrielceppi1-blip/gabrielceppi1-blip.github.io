D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/'
def R(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
f=lambda n:open(D+n,encoding='utf8').read()
def met(n,s): open(D+n,'w',encoding='utf8').write(s)
t=f('toit_ml.py')
t=R(t,"V_.trottoir(B,P,2.4,-.02)","V_.trottoir(B,P,2.4,.03)")
t=R(t,"Q=[r.p(*k0,.45),r.p(*k1,.45),r.p(*k1,-1.4),r.p(*k0,-1.4)]","df=lambda k:-1.3*min(1.,(k[1]-z)/(Z3-Z2))-.04;Q=[r.p(*k0,.45),r.p(*k1,.45),r.p(*k1,df(k1)),r.p(*k0,df(k0))]")
t=R(t,"malle(B,xm,-9.6,Z2,4);","malle(B,xm,-9.6,Z2,4);B.lampes+=[(xm-s*.6,-7.,Z2+2.6,(1.8,1.6,1.2),9.,False),(s*22.9,-6.4,Z2+2.6,(1.3,1.15,.9),6.,False)];")
met('toit_ml.py',t)
l=f('lib_ml.py')
l=R(l,"hr=.62;zr=-D_*min(1.,(ht+hr)/H)-.1;","hr=.62;zr=lambda h_:-D_*min(1.,(h_-z0)/H)-.03;")
l=R(l,"r.p(x1,h1,zr),r.p(x0,h0,zr)]","r.p(x1,h1,zr(h1)),r.p(x0,h0,zr(h0))]")
i=l.index("def chemi_toit(")
l=l[:i]+'''def tete_feuilles(B,x,y,z,R0=.6,g=0):
    """a clipped round head of real leaves: a dark core and bunches of leaves turned outwards"""
    q=random.Random(g*31+7);k=.80 if B.pres else .92;P=[(R0*k*S__(math.pi*i/7),-R0*k*C_(math.pi*i/7)) for i in range(8)];n=12 if B.pres else 7 if B.moyen else 5;B.tour((x,y,z),[(max(a,.001),h) for a,h in P],HF,n)
    if B.loin: return
    N=58 if B.pres else 16
    for i in range(N):
        h=1-2*(i+.5)/N;a=i*2.39996+q.uniform(-.2,.2);c=math.sqrt(1-h*h);n_=V3(c*C_(a),c*S__(a),h);u=V3(-S__(a),C_(a),0);v=np.cross(n_,u);s=R0*(.86 if B.pres else 1.25)*q.uniform(.85,1.2);FS_.bouquet(B,R(tuple(V3(x,y,z)+n_*R0*.74),tuple(u),tuple(v)),0,0,s,s,int(q.random()<.3),q.uniform(.03,.1),q.uniform(.12,.22),q.uniform(-.05,.05),q.uniform(-.6,.6))
'''+l[i:]
met('lib_ml.py',l)
a=f('autres_ml.py')
import re
a=re.sub(r"(V_\.trottoir\(B,.{3,70}?,[\d.]+),-\.02\)",r"\1,.03)",a);a=R(a,"V_.trottoir(B,rc(x0,x1,y0,y1),2.,.0)","V_.trottoir(B,rc(x0,x1,y0,y1),2.,.03)")
a=R(a,"V_.touffe(B,x,y,z+1.25*s,.62*s,.62*s,1.25*s,g,0);q=random.Random(g);","tete_feuilles(B,x,y,z+1.95*s,.66*s,g);q=random.Random(g);")
a=R(a,"B.tour((x+.62*s*C_(a),y+.62*s*S__(a),z+1.45*s+h)","B.tour((x+.62*s*C_(a)*math.sqrt(max(.1,1-(h/s/.66-.6)**2)),y+.62*s*S__(a)*math.sqrt(max(.1,1-(h/s/.66-.6)**2)),z+1.52*s+h)")
a=R(a,"dalle_poly(B,rc(-15+G,15-G,-4.5+G,4.5-G),zb_,.28,[T2,(3.4,5.6,-1.4,.8)],W_,W_,2.6)","dalle_poly(B,rc(-15+G,15-G,-4.5+G,4.5-G),zb_,.28,[T2,(3.4,5.6,-1.4,.8)],W_,PLA,2.6);B.loin or [B.barre((x,-4.1,zb_-.4),(x,2.7 if -3.6<x<1.5 else 4.1,zb_-.4),(0,0,1),.18,.24,W_,0,False) for x in(-13.4,-10.6,-7.8,-5.,-2.2,.6,3.,6.,8.8,11.6,14.)]")
a=R(a,"H,H+3.,'x',.45,.4,SL,W_)","H,H+3.,'x',.45,.4,SL,PLA)");a=R(a,"zb_,zb_+2.6,'y',.4,.35,SL,W_)","zb_,zb_+2.6,'y',.4,.35,SL,PLA)")
a=R(a,"zg,.22,[T],W_,W_,2.4)","zg,.22,[T],W_,PLA,2.4);B.loin or [B.barre((x,.7,zg-.33),(x,3. if -1.4<x<3.6 else 4.4,zg-.33),(0,0,1),.16,.22,W_,0,False) for x in(-7.4,-5.6,-3.6,-1.6,0.,2.,3.8,5.6,7.4)]")
a=R(a,"H+.6,H+3.6,'x',.5,.45,TL,W_)","H+.6,H+3.6,'x',.5,.45,TL,PLA)");a=R(a,"H,H+hy*.72,'x',.45,.4,toit,W_)","H,H+hy*.72,'x',.45,.4,toit,PLA)")
a=R(a,"1.75,W_ if z<zt else DL,.24,W_)","1.75,W_ if z<zt else DL,.24,PLA)");a=R(a,"-1.2,zt,n,rot,ouv,me=BC,mi=BC","-1.2,zt,n,rot,ouv,me=CR['blanc'],mi=BC");a=R(a,"(),PV if fr else MR,VI,2.4)","(),PH if fr else MR,VI,2.4)")
a=R(a,"e=.9\n    for q in((x0,x1,y0,y0+e)","e=.9;B.sol_ext=-99.\n    for q in((x0,x1,y0,y0+e)")
met('autres_ml.py',a)
m=f('manoir_ml.py');m=R(m,"dl(R_,Z0,T,m,VI,.35)","dl(R_,Z0,T,m,PLA,.35)")
m=R(m,"nu='Z');cl(B,(x1+.2,-3.),","nu='Z');B.lampes+=[(0,-2.2,Z2+2.5,(1.5,1.35,1.),6.,False),(0,2.6,Z3-.5,(1.6,1.45,1.1),6.,False)];cl(B,(x1+.2,-3.),")
met('manoir_ml.py',m)
