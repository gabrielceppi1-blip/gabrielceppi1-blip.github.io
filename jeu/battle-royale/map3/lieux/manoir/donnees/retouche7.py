"""retouche7.py : une seule fois : couleurs, lustres qui ne font plus d'ombre, rideaux decolles du mur, vrais rayonnages, moins de triangles"""
exec(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/retouche6.py').read().split("F('lib_ml.py'")[0])
F('matieres_manoir.py',[("(222,207,174)","(200,178,138)",1),("(62,62,58)","(66,60,50)",1),("(226,212,182),.75","(224,208,174),.75",1),("(134,115,91),1.05","(124,112,95),1.05",1),("(214,200,172),.7","(178,162,134),.7",1),("(116,70,45)","(92,58,40)",1),("(150,36,32)","(120,32,28)",1),("(.78,.62,.40)","(1.05,.86,.60)",1)])
t=open(D+'lib_ml.py',encoding='utf8').read();i=t.index('def lustre2(');j=t.index('\ndef piano',i);s=t[i:j].replace('PE,4,OCRE','LAI,4').replace('PE,8,OCRE','LAI,8').replace('PE,3,OCRE','LAI,3');t=t[:i]+s+t[j:]
t=t.replace("(SM,VEL)","(SM,VEL,LAI)").replace("TP,PLAN_,VEL='ind_im_enduit_taille'","LAI='ind_im_enduit_laiton';MATM[LAI]=dict(teinte=[.50,.33,.13],rugosite=.35,metal=0.,verre=False);TP,PLAN_,VEL='ind_im_enduit_taille'",1)
a="p,q_=f.p(u0,0,0),f.p(u1,0,0)";assert a in t;t=t.replace(a,"p,q_=f.p(u0,0,.12),f.p(u1,0,.12)").replace("VEL,False,.09,.05,0)","VEL,False,.06,.04,0)").replace("b1+.12,.1),f.p(-a0+.3,b1+.12,.1)","b1+.12,.12),f.p(-a0+.3,b1+.12,.12)")
open(D+'lib_ml.py','w',encoding='utf8').write(t)
F('facade_ml.py',[("pierre=TP,bois=FA.T_CREME)","pierre=TP,bois=FA.T_VERT)",1),("c=coin,pas=.95)","c=coin,pas=1.35)",1),
("((a0,a0+e,b0,b1),(a1-e,a1,b0,b1),(a0+e,a1-e,b1-e,b1),(a0+e,a1-e,b0,b0+.04)): bo(r,x0,x1,y0,y1,z-.04,z+.05)","((a0,a0+e,b0,b1,'XZz'),(a1-e,a1,b0,b1,'xZz'),(a0+e,a1-e,b1-e,b1,'yZz'),(a0+e,a1-e,b0,b0+.04,'YZz')): bo(r,x0,x1,y0,y1,z-.04,z+.05,f_)",1),("for x0,x1,y0,y1 in((a0,a0+e","for x0,x1,y0,y1,f_ in((a0,a0+e",1),
("    try: r=fac_kit(B,p,q,z0,z1,O,me,mi,ep,g,t,volet,","    try: r=fac_kit(B,p,q,z0,z1,O,me,mi,ep,g,t,None if volet is None else FA.T_VERT,",1)])
t=open(D+'facade_ml.py',encoding='utf8').read();t+='''
if os.environ.get('COMPTE'):
    CPT={};nt=lambda B:sum(len(a) for L in B.T.values() for a in L)
    def compte(o,n):
        f=getattr(o,n) if not isinstance(o,dict) else o[n]
        def g(B,*a,**k):
            d=nt(B);r=f(B,*a,**k)
            if B.pres: CPT[n]=CPT.get(n,0)+nt(B)-d
            return r
        o.__setitem__(n,g) if isinstance(o,dict) else setattr(o,n,g)
    [compte(FA,n) for n in('corniche','bandeau','chaine','linteau','applique','vitre')];[compte(globals(),n) for n in('croisee','soubass','clos','lambris')];_m=vars(manoir_ml);[compte(_m,n) for n in('coque','meuble','combles','dehors','balus','brisis','marches','volees','cl','cage','lustre2','vase_j')];lib_ml.rideaux and compte(globals(),'rideaux')
    import atexit;atexit.register(lambda:print('COMPTE',sorted(CPT.items(),key=lambda q:-q[1])))
''';open(D+'facade_ml.py','w',encoding='utf8').write(t)
F('manoir_ml.py',[("(-11.6,2.15,Z0,180,2.4,2.2,1),(-11.6,1.73,Z0,0,2.4,2.2,3)","(-11.6,2.15,Z0,180,2.4,2.7,1),(-11.6,1.73,Z0,0,2.4,2.7,3)",1),("(-15.27,5.32,Z0,0,.9,3.5,1),(-11.5,5.32,Z0,0,1.9,3.5,3),(-7.98,5.32,Z0,0,.9,3.5,2),","",1),("(-7.45,2.4,Z0,-90,2.,3.5,2)","(-7.45,2.27,Z0,-90,2.4,3.5,2)",1),
("(21.6,1.07,0,Z0+2.3,'tapis',2.2)","(21.6,1.07,0,Z0+2.3,'grand',1.9)",1),("(1.7,1.45,1.05),9.,False),(0,-3.5,Z0+3.4,(1.7,1.45,1.05)","(.8,.68,.5),9.,False),(0,-3.5,Z0+3.4,(.8,.68,.5)",1)])
print('retouche7 ok')
