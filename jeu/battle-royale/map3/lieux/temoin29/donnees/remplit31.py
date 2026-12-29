"""Remplit les trous : vehicules, mats d'eclairage, arbres et buissons, au plus pres de la place voulue, sans rien boucher."""
import os,sys
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/';SORTIE_=D+'donnees/remplit31.json'
if os.path.exists(SORTIE_): os.unlink(SORTIE_)
exec(open(D+'donnees/verifie31.py').read().split('# abris')[0])
UU,VV=np.meshgrid(uu,vv,indexing='ij');DR=TE.droute(UU,VV);ii=np.arange(NU)[:,None];jj=np.arange(NV)[None];pl=np.zeros((NU,NV),bool)
for q in range(1,8): pl|=V[ii,jj,np.clip(gz+q,0,NZ-1)]
OUT=[]
VOEUX=[('camionnette',-12,-36,90,.9),('fourgon',-30,-33.4,4,.8),('auto2_berline_epave',26,41,8,.8),('auto2_citadine_epave',-45,-9,95,.8),('camionnette',-28,10,80,.9),('break_bleu',42,37,100,.8),('auto2_citadine_epave',30,-42,170,.8),('camion_armee',44,-36,90,.9),
 ('tf_mat',-14,30,0,.7),('tf_mat',32,14,0,.7),('tf_mat',-26,-34.6,0,.6),('tf_mat',12,-43.6,0,.6),('tf_mat',41,-19,0,.6),('tf_mat',-49,20,0,.6),
 ('tf_sacs',-10,24,90,.8),('tf_sacs',30,29,0,.8),('tf_sacs',-24,-31,0,.8),('tf_sacs',-29,12,90,.8),('tf_sacs',12,-28,90,.8),('tf_sacs',38,-34,0,.8),('tf_sacs',-48,33,0,.8),('tf_sacs',4,40,0,.8),('tf_caisse_g',18,37,10,.8),('tf_caisse_g',-34,26,80,.8),('tf_bobine',30,-22,20,.8),('tf_bidons_bleus',12,38,0,.8),('tf_bidons_uses',-40,27,0,.8),('tf_bidons_bleus',38,-41,0,.8),
 ('arbre_bouleau',-50,24,10,.5),('arbre_bouleau',45,41,60,.5),('sapin_n1',-15,42,0,.5),('sapin_n2',-30,35,0,.5),('arbre_erable',-49,-34,0,.5),('arbre_bouleau',42,-43,0,.5),('sapin_n1',46,12,0,.5),('arbre_bouleau',-14,-43,0,.5),('sapin_n3',-51,12,0,.5),('arbre_erable',22,42.6,0,.5)]
r=np.random.default_rng(7);VOEUX+=[(n,*q,int(r.integers(360)),.1) for n,q in zip(['buisson_1','buisson_or','buisson_0','buisson_1']*9,[(-52,v) for v in(10,15,22,28,33)]+[(u,36.6) for u in(-48,-42,-36,-24,-20)]+[(46.6,v) for v in(10,16,24,31,38)]+[(u,-45.4) for u in(-10,-3,6,14,22,30,38)]+[(u,-35.8) for u in(-48,-40,-30,-22)]+[(-50.6,v) for v in(-30,-22,-14)]+[(42.6,v) for v in(-40,-32,-26,-18)])]
for n,u,v,t,mg in VOEUX:
    l,w,h=PL.emprise(n) if n.startswith('tf_') else next(PL.DIM[k] for k in PL.DIM if n.startswith(k));c,s=abs(math.cos(math.radians(t))),abs(math.sin(math.radians(t)));a,b=int((l*c+w*s)/E)+1,int((l*s+w*c)/E)+1;m=int(mg/E);A_,B_=a+2*m,b+2*m
    O=np.pad(np.cumsum(np.cumsum((pl|(DR<4.6)|((~dq)&(mg>.2))).astype(int),0),1),((1,0),(1,0)));L_=O[A_:,B_:]-O[:-A_,B_:]-O[A_:,:-B_]+O[:-A_,:-B_];x=np.arange(L_.shape[0])[:,None]*E+U0+A_*E/2;y=np.arange(L_.shape[1])[None]*E+V0+B_*E/2;d=np.hypot(x-u,y-v)+(L_>0)*1e3;k=np.unravel_index(np.argmin(d),d.shape)
    if d[k]>11: print('pas de place',n,u,v);continue
    cu,cv=float(U0+(k[0]+A_/2)*E),float(V0+(k[1]+B_/2)*E);i,j=int((cu-U0)/E),int((cv-V0)/E);OUT.append((n,round(cu,2),round(cv,2),round(float(G[i,j]),2),t))
    if not n.startswith('buisson'): pl[k[0]+m:k[0]+m+a,k[1]+m:k[1]+m+b]=True
json.dump(OUT,open(SORTIE_,'w'));print(len(OUT),'poses')
