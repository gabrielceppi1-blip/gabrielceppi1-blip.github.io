D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/'
def R(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]);return s.replace(a,b)
a=open(D+'autres_ml.py',encoding='utf8').read()
a=R(a,"T2=(-3.4,1.4,2.9,4.05)","T2=(-3.4,1.4,2.58,4.05)");a=R(a,"marches" if 0 else "esc(B,(1.3,3.48,za),(-1,0),4.6,zb_-za,1.1,W_,W_);flanc(B,-3.4,1.3,2.92,4.1,","esc(B,(1.3,3.35,za),(-1,0),4.6,zb_-za,1.5,W_,W_);flanc(B,-3.4,1.3,2.58,4.1,")
a=R(a,"grille_f(B,(-3.4,2.85,zb_),(1.4,2.85,zb_),1.);grille_f(B,(1.45,2.9,zb_),(1.45,4.05,zb_),1.)","grille_f(B,(-3.4,2.53,zb_),(1.45,2.53,zb_),1.);grille_f(B,(1.45,2.53,zb_),(1.45,4.07,zb_),1.)")
a=R(a,"2.7 if -3.6<x<1.5","2.4 if -3.6<x<1.5")
a=R(a,"T=(-1.2,3.4,3.1,4.3)","T=(-1.2,3.4,2.88,4.32)");a=R(a,"esc(B,(3.4,3.7,za),(-1,0),4.6,zg-za,1.1,W_,W_);flanc(B,-1.2,3.4,3.13,4.4,","esc(B,(3.4,3.64,za),(-1,0),4.6,zg-za,1.5,W_,W_);flanc(B,-1.2,3.4,2.88,4.4,")
a=R(a,"grille_f(B,(-1.2,3.05,zg),(3.4,3.05,zg),1.)","grille_f(B,(-1.2,2.83,zg),(3.45,2.83,zg),1.);grille_f(B,(3.45,2.83,zg),(3.45,4.37,zg),1.)");a=R(a,"3. if -1.4<x<3.6","2.7 if -1.4<x<3.6")
a=R(a,"T=(-hx+1.35,-hx+5.05,hy-1.55,hy-.42)","T=(-hx+1.35,-hx+5.05,hy-1.85,hy-.42)");a=R(a,"esc(B,(T[1]-.02,hy-.98,za),(-1,0),3.7,zb_-za,1.05,W_,W_);flanc(B,T[0],T[1],hy-1.52,","esc(B,(T[1]-.02,hy-1.1,za),(-1,0),3.7,zb_-za,1.48,W_,W_);flanc(B,T[0],T[1],hy-1.85,")
a=R(a,"marches(B,(-4.2,3.12,z),(-1,0),7.2,","marches(B,(-5.4,3.12,z),(-1,0),6.,");a=R(a,"garde(B,[(-4.2,2.45,z),(-11.4,2.45,H)]","garde(B,[(-5.4,2.47,z),(-11.4,2.47,H)]")
a=R(a,"""def gloriette(B):""","""def gloriette(B):""")
i=a.index("def gloriette(B):");j=a.index("O=(0.,0.);",i);a=a[:j]+"B.loin and quad(B,[(2.9*C_(rd(45*i)),2.9*S__(rd(45*i)),3.36) for i in range(8)],(0,0,-1),PE,CREME);"+a[j:]
i=a.index("def lavoir(B):");j=a.index("X,Y=4.2,2.5;",i)+len("X,Y=4.2,2.5;");a=a[:j]+"B.loin and (quad(B,[(-X,Y-.4,.15),(X,Y-.4,.15),(X,Y-.4,2.9),(-X,Y-.4,2.9)],(0,-1,0),VI),quad(B,[(-X+.4,-Y,.15),(-X+.4,Y,.15),(-X+.4,Y,2.9),(-X+.4,-Y,2.9)],(1,0,0),VI));"+a[j:]
open(D+'autres_ml.py','w',encoding='utf8').write(a)
l=open(D+'lieu_ml.py',encoding='utf8').read();i=l.index("    tu=np.minimum(d1,99)");j=l.index("\n",i);x=l[i:j];assert x.count('-3.62')==3;l=l[:i]+x.replace('-3.62','-3.56')+l[j:]
open(D+'lieu_ml.py','w',encoding='utf8').write(l)
