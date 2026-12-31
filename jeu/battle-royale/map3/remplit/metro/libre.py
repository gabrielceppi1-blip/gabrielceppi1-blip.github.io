import json,sys,numpy as np,plan_mt as P
sys.path.insert(0,P.S+'remplit');import outil
O=np.load('raster.npz')['O'];M=outil.Map('essai/pret','essai/data')
for n in P.BOU:
    b=P.bouche(n);k=0;v=9
    for l in np.arange(b['lo']-2,b['L']+2.6,.5):
        for t in np.arange(-3.3,3.4,.5): x,y=b['P'](l,t);k+=int(O[int((x+685)*2),int((y+780)*2)]);v=min(v,M.route(x,y)[0])
    print(n,'obstacles',k,'bord de voie',round(v,1),end=' | ')
j=json.load(open('kit/pret/mt_kit.json'));b=open('kit/pret/mt_kit.bin','rb').read()
for n in('mt_bouche_a1','mt_hall_a1'):
    for k in j['assets'][n]['parts']['near'][:3]: print(n[3:],k['m'][-7:],np.frombuffer(b,'u1',k['n']*4,k['c']).reshape(-1,4).mean(0).round().tolist(),'k' in k,end=' | ')
Q=json.load(open(P.S+'final/etat/pret/entrepot_qt_cave.json'));print('ind_peint cave',Q['mats'].get('ind_peint',{}).get('couleur'),'| nous',j['mats']['ind_peint'].get('couleur'))

sys.exit()
for u in(76,78,80,82,84,100,102,104,105,106,107):
    P.BOU['sec']=((P.A[0]+u*P.C_,P.A[1]+u*P.S_),0.,-1,'+y');b=P.bouche('sec');c=0;v=99
    for l in np.arange(b['lo']-1.9,b['L']+2.6,.5):
        for t in np.arange(-3.,3.1,.5): x,y=b['P'](l,t);c+=int(O[int((x+685)*2),int((y+780)*2)]);v=min(v,M.route(x,y)[0])
    print(u,c,round(v,1),end=' ; ')
