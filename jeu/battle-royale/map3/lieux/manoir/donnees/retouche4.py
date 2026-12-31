D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/'
def R(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
a=open(D+'autres_ml.py',encoding='utf8').read()
a=R(a,"for x0,x1,t in((-X+G,-8.6,[T]),(8.6,X-G,[])): dalle_poly(B,rc(x0,x1,-Y+G,Y-G),H,.3,t,DL,PF,2.6)","for q in((-X+G,-11.4,-Y+G,Y-G),(-11.4,-8.6,-Y+G,2.45),(-11.4,-8.6,3.78,Y-G),(8.6,X-G,-Y+G,Y-G)): dalle_poly(B,rc(*q),H,.3,[],DL,PF,2.6)")
a=R(a,"[(a*.36,'d')]","[(a*.335,'d')]")
open(D+'autres_ml.py','w',encoding='utf8').write(a)
m=open(D+'meubles_ml.py',encoding='utf8').read()
m=R(m,"z0,z1,h=2.32):","z0,z1,h=2.42):");m=R(m,"cl(B,(x1+.1,y),(x0-.2,y)","cl(B,(x1+.4,y),(x0-.2,y)");m=R(m,"cadre_x(B,x1+.02,y,yb,z0,z1)","cadre_x(B,x1+.3,y,yb,z0,z1)")
open(D+'meubles_ml.py','w',encoding='utf8').write(m)
