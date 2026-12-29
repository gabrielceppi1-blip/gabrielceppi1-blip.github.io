"""retouche8.py : une seule fois : laiton en image, encadrements de porte sans ombre noire, hall plus chaud, croisees et rideaux plus legers"""
exec(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/retouche6.py').read().split("F('lib_ml.py'")[0])
F('matieres_manoir.py',[("(124,112,95),1.05","(129,113,93),1.05",1),("(178,162,134),.7","(152,138,113),.7",1),("t=256;x=np.arange(t)","sort(np.random.default_rng(9).normal(1,.05,(64,64))[...,None]*np.array((150,108,52),'f4'),'ml_laiton_col.webp')\nt=256;x=np.arange(t)",1)])
F('lib_ml.py',[("MATM[LAI]=dict(teinte=[.50,.33,.13],rugosite=.35,metal=0.,verre=False)","MATM[LAI]=dict(couleur='ml_laiton_col.webp',rugosite=.35,metal=0.,verre=False);AJC='ind_im_enduit_acajou_c'",1),("(SM,VEL,LAI)","(SM,VEL,LAI,AJC);MATM[AJC]=MATM[AJ];COTE[AJC]=COTE[AJ];FIL[AJC]=FIL[AJ]",1),
("B.tour((x+c*rr*k,y+s*rr*k,z+.2),[(.012,0),(.016,.03),(0,.08)],LA_,4)","B.tour((x+c*rr*k,y+s*rr*k,z+.2),[(.016,0),(0,.08)],LA_,4)",1)])
F('meubles_ml.py',[('B.boite(r,*u,-ep-.04,.04,AJ,"xXyYzZ") for u in((a-.02','B.boite(r,*u,-ep-.04,.04,AJC,"xXyYzZ") for u in((a-.02',1),("(z0+1.02,z1-.36))","(z0+1.02,z0+2.7,z1-.36) if z1-z0>3.3 else (z0+1.02,z1-.36))",1)])
F('facade_ml.py',[("bo(o,u0,u0+c,h[0],h[3],-.022,.022,'xXzZ');bo(o,u1-c,u1,h[0],h[3],-.022,.022,'xXzZ')","bo(o,u0,u0+c,h[0],h[3],-.022,.022,'xXzZ' if ouv and s<0 else 'XzZ');bo(o,u1-c,u1,h[0],h[3],-.022,.022,'xXzZ' if ouv and s>0 else 'xzZ')",1),("else .014,'yYzZ')","else .014,'YzZ' if k==0 else 'yzZ' if k==3 else 'zZ')",1)])
F('manoir_ml.py',[("L_(0,-.6,Z1+1.5,ze,1.25,12,2.2)","L_(0,-.6,Z1+1.5,ze,1.25,12,2.6);B.lampes+=[(s*4.6,y,Z1+1.6,(.62,.52,.37),8.,False) for s in(-1,1) for y in(-3.2,2.4)]",1)])
print('retouche8 ok')
