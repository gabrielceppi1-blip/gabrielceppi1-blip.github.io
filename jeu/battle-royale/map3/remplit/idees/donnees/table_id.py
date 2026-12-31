"""table_id.py : les modeles neufs des grands reperes. Meme sens que table_rp.py (devant vers -y, pied a z=0). INC = objets penches ou couches, fabriques avec l'image d'un autre."""
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';K=Q+'remplit/idees/sk/'
def m(src,**k): d=dict(tour=0,n=(6000,1900,360),cote=1024,vu=0);d.update(k);d['src']=K+src if src[0]!='@' else src[1:];return d
def GR(pas,amin=.05,zmax=99.,nmax=40): return dict(pas=pas,amin=amin,zmax=zmax,nmax=nmax)
def droit(A,K,mats):
    import numpy as np
    P=A[...,:2].reshape(-1,2);P=P[::max(1,len(P)//20000)];best=None
    for g in np.radians(np.arange(0,180,1.)):
        c,s=np.cos(g),np.sin(g);q=P@np.array([[c,-s],[s,c]]);d=np.ptp(q,0)
        if d[1]>=d[0] and (best is None or d[0]*d[1]<best[0]): best=(d[0]*d[1],g)
    c,s=np.cos(best[1]),np.sin(best[1]);R=np.array([[c,-s,0],[s,c,0],[0,0,1.]]);A=A.copy();A[...,:3]=A[...,:3]@R;A[...,3:6]=A[...,3:6]@R;return A,K
def sans_briques(A,K,mats):
    """la bombe est posee sur des briques : on ne garde que ce qui tient dans son fuseau"""
    import numpy as np
    c=A[...,:3].mean(1);x0=np.median(c[:,0]);z0=np.percentile(c[:,2],[5,97]).mean();r=np.hypot(c[:,0]-x0,c[:,2]-z0);g=np.zeros(len(A),bool);b=np.linspace(c[:,1].min(),c[:,1].max()+1e-6,41)
    for i in range(40):
        w=(c[:,1]>=b[i])&(c[:,1]<b[i+1]);h=w&(c[:,2]>z0)
        if h.any(): g|=w&(r<=np.percentile(r[h],96)*1.07)
    print('bombe garde',int(g.sum()),'sur',len(A));return A[g],K[g]
def mat_rouge(A,K,mats): return A,K
HA=26.3   # hauteur d'une moitie de l'antenne
M={
 'antenne_haut':m('antenne',sans='Floor|Base',h=33.45,n=(3000,1300,300),axe=1),'antenne_bas':m('antenne',boite=((-60,-60,8),(60,60,1010.6)),h=HA,n=(2200,900,200),axe=1),
 'phare':m('phare_b',h=31.,n=(9000,2800,520),axe=1),
 'canon':m('canon',Y=31.,n=(11000,3200,520)),
 'sousmarin':m('sousmarin',avant=droit,Y=52.,n=(11000,3400,620),cote=2048,bas=1),
 'chateau':m('chateau',h=17.,n=(11000,3400,640),cote=2048,bas=1),
 'tour_garde':m('tours',garde='Object_2$',h=15.,n=(6000,2000,380),bas=1),
 'ange':m('ange',h=9.,dz=5.2,n=(8000,2400,420),bas=1),
 'bombe':m('bombe',avant=sans_briques,Y=9.6,n=(6000,1900,360),bas=1),
 'wagon':m('wagon',Y=13.,n=(4330,1500,260)),'wagon_b':m('wagon_b',garde='Object_[34]$',Y=11.,n=(5000,1600,280)),
 'peniche':m('peniche',avant=droit,Y=42.,n=(11000,3200,560)),
}
# nom : (modele, [autour de y (roulis), autour de x (tangage, + = le bout -y descend)], enfonce de, collision)
INC={
 'wagon_couche':('wagon',90,0,.25,GR(1.3)),'wagon_pique':('wagon',6,25,.5,GR(1.1)),'wagon_b_couche':('wagon_b',-96,3,.3,GR(1.3)),'wagon_b_penche':('wagon_b',28,-5,.35,GR(1.2)),
 'bombe_plantee':('bombe',0,64,2.4,GR(.7)),'sousmarin_echoue':('sousmarin',7,3.5,1.,GR(1.8,.1,99,60)),'camion_pique':('camion_fret',12,38,.5,GR(.8)),
}
COL={'antenne_bas':[(-1.45,1.45,-1.45,1.45,0,26)],'antenne_haut':[(-1.45,1.45,-1.45,1.45,0,32)],'canon':GR(1.3,.05,99,50),'chateau':GR(1.,.06,99,90),'tour_garde':GR(1.,.06,99,40),'phare':GR(1.3,.06,99,50),'peniche':GR(1.5,.06,99,60),'ange':GR(.8)}
COL['antenne']=[(-1.45,1.45,-1.45,1.45,0,58)]+[(22*c-.8,22*c+.8,22*s-.8,22*s+.8,0,.7) for c,s in((0,1),(-.866,-.5),(.866,-.5))]
for n in M: M[n]['col']=COL.get(n)
for n in('antenne_haut','antenne_bas','bombe','sousmarin','wagon','wagon_b'): M[n]['seul']=0   # ne servent qu'assembles ou penches
VAR={}
ASS={'antenne':([('antenne_bas',0,0,0,0,None),('antenne_haut',0,0,HA,0,None)],COL['antenne'])}
