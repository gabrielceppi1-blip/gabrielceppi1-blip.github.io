import json,lieu_pr as LB,plan_pr as PB,collections,numpy as np
P=PB.D+'essai/pret3/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=LB.lis_sol(P+'m2_sol.bin.gz',C);ZL=LB.refait(H,S,G)
print('ZL',ZL,'ZB',LB.ZB);print(len(LB.I),dict(collections.Counter(q[0] for q in LB.I)));print('arbres',len(LB.ARB))
f=lambda u,v:round(LB._HL(u,v),1);print('cale u',[f(38+x,-50) for x in(-12,-10,-9,-8,-7,0,7,8,9,10,12)],'v',[f(38,v) for v in(-90,-88,-86,-85,-84,-80,-60,-43,-38,-33,-31,-30,-28)])
