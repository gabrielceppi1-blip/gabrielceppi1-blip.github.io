"""table_rp.py : modele, taille vraie, sens (devant vers -y). h hauteur, L largeur (x), Y longueur (y), n triangles pres/milieu/loin, boite = morceau d'un paquet (metres du fichier), ret = retouche de l'image."""
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';K=Q+'remplit/modeles/sk/';A=Q+'libres/sk/'
V=(6000,1900,360);G=(5000,1500,300);O=(2600,800,140);T=(1200,380,70)
def m(src,**k): d=dict(tour=0,n=O,cote=512);d.update(k);d['src']=(A+src[1:]) if src[0]=='@' else K+src;return d
def droit(A,K,mats):
    """objet pose de travers dans son paquet : son grand cote remis le long de x"""
    import numpy as np
    P=A[...,:2].reshape(-1,2);best=None
    for g in np.radians(np.arange(0,90,1.)):
        c,s=np.cos(g),np.sin(g);q=P@np.array([[c,-s],[s,c]]);d=np.ptp(q,0)
        if best is None or d[0]*d[1]<best[0]: best=(d[0]*d[1],g+(np.pi/2 if d[1]>d[0] else 0))
    c,s=np.cos(best[1]),np.sin(best[1]);R=np.array([[c,-s,0],[s,c,0],[0,0,1.]]);A=A.copy();A[...,:3]=A[...,:3]@R;A[...,3:6]=A[...,3:6]@R;return A,K
M={
 'police':m('police',Y=4.9,tour=-90,n=(7000,2200,400),cote=1024,sans='umberplate|adges'),
 'cuves_rondes':m('cuves',boite=((-15,12,-1),(6,25,11)),h=8.6,n=G,cote=1024),'cuve_grande':m('cuves',boite=((-24,-9,-1),(-5,10,15)),h=9.5,n=(2400,800,200),cote=1024),'cuve_gaz':m('cuves',boite=((-4.5,-2,-1),(5.2,2.5,5)),h=3.5,n=(1144,600,140)),
 'chateau_eau':m('chateau_eau',h=24,n=(7000,2200,500),cote=1024,vu=0),
 'tri':m('tri',h=1.75,n=(1984,500,60)),
 'bac_vert':m('bacs',garde='compost',h=1.1,n=T,cote=512),'bac_gris':m('bacs',garde='garbage',h=1.3,n=(1800,500,80)),'bac_bleu':m('bacs',garde='recycle',h=1.1,n=T),
 'jeep':m('jeep',Y=3.7,tour=-90,n=V,cote=1024),
 'tente_a':m('tente_a',L=9.,n=G,cote=1024,vu=0),'tente_b':m('tente_b',Y=9.,n=(4200,1300,260),cote=1024,vu=0),
 'lit_camp':m('lit',Y=2.,n=T,vu=0),'caisses':m('caisses',Y=4.2,n=(4500,1300,200),cote=1024),
 'pompier':m('pompier',Y=7.2,tour=-90,n=V,cote=1024),
 'camion_citerne':m('@citerne4',boite=((1.7,-3,-1),(4.2,4,4)),Y=6.9,n=V),'camion_bache':m('@citerne4',boite=((-4.2,-3,-1),(-1.8,4,4)),Y=6.7,n=V),'camion_fret':m('@citerne4',boite=((-7,-3,-1),(-4.7,4,4)),Y=6.9,n=V),
 'moissonneuse':m('@tracteur6',Y=8.6,tour=180,n=(8000,2400,460),cote=1024),'tracteur':m('@tracteur3',h=2.7,n=V,cote=1024),
 'hotdog':m('@foodtruck1',h=2.35,n=(4500,1400,220),cote=1024,vu=0),
 'balancoire':m('@epave2',boite=((-1,-1,-1),(2.2,3.5,3)),h=2.3,n=(1684,700,150),vu=0),'arche_jeux':m('@epave2',boite=((-3.2,-1.5,-1),(-1.1,1.5,3)),h=1.3,n=(656,400,90),vu=0),
 'generateur':m('@generateur1',h=1.15,n=(3600,1100,160),cote=1024),
 # ecartes : distributeur5 (vraie marque de soda), kiosque1 (dessin anime, sol violet)
}
# 2e serie : telechargee, tailles ecrites d'apres les boites du fichier, PAS ENCORE CONVERTIE (bash donnees/tout.sh)
M.update({
 'cuve_huile':m('cuve_huile',h=6.,n=(6500,2000,380),cote=1024,vu=0),'cuve_rouille':m('cuve_rouille',h=4.4,n=(4000,1200,200),cote=1024,vu=0),'reservoir':m('reservoir',h=9.,n=(756,400,120),vu=0),
 'moto':m('moto',Y=2.05,tour=-90,n=(6500,1900,320),cote=1024),'scooter':m('scooter',Y=1.8,sans='Socle',n=(2600,900,160)),'caravane':m('caravane',Y=6.4,n=V,cote=1024),
 'jersey':m('barr',garde='Object_6$',L=1.9,n=(684,240,40)),'jersey_raye':m('barr',garde='Object_7$',L=1.9,n=(684,240,40)),'jersey_grille':m('barr',garde='Object_[89]$',L=2.7,n=(898,340,60),vu=0),
 'cone':m('barr',garde='Object_5$',h=.5,n=(282,120,40),cote=256,vu=0),'balise':m('barr',garde='Object_10$',h=.75,n=(264,120,40),cote=256,vu=0),
 'barriere_police':m('rue_a',garde='^metal_barrier1',avant=droit,h=1.1,n=(1692,500,90),vu=0),'barriere_tordue':m('rue_a',garde='^metal_barrier_damaged1',avant=droit,h=1.1,n=(2200,600,90),vu=0),'barriere_rouge':m('rue_a',garde='^red_barrier',avant=droit,h=1.,n=(1172,360,60),vu=0),
 'cone_grand':m('rue_a',garde='^Cone',h=.75,n=(900,260,50),cote=256),'fut_route':m('rue_a',garde='^Barrel_',h=1.05,n=(1500,420,70),cote=256),'incendie':m('rue_a',garde='^Hydrant',h=.85,n=(3000,800,110)),'sacs_poubelle':m('rue_a',garde='^trashbag',h=.75,n=(1900,560,90)),
 'panneau_pub':m('panneau',h=8.6,tour=90,n=(1665,700,160),cote=1024,vu=0),'char':m('char',Y=9.3,n=(8000,2400,420),cote=1024),'phare':m('phare',h=.8,n=(2600,800,110)),
 'basket':m('basket',h=3.95,axe=1,n=(2400,800,130),vu=0),'ping':m('ping',L=2.75,n=(2400,700,100),vu=0),'toboggan':m('tobog',Y=5.2,n=(992,500,110),vu=0),
 'aire_jeux':m('jeux_b',sans='lamp_em|^metal$',L=8.4,n=(8000,2400,420),cote=1024,vu=0),'portique':m('jeux_b',garde='child.swing_swing',h=2.5,n=(2200,700,120),vu=0),'tourniquet':m('jeux_b',garde='child.swing2',h=.85,n=(3000,900,130),vu=0),
 'barbecue':m('bbq',h=1.2,n=(3600,1000,150)),'transats':m('transat',h=2.4,n=(4200,1300,220),vu=0),'table_parasol':m('table_bois',h=2.5,n=(3000,900,150),vu=0),
 'pneus':m('pneus',L=4.6,n=(6000,1700,260),cote=1024,vu=0),'groupe':m('gene',h=.62,n=(3000,900,130)),'puits':m('puits',h=2.9,n=(4200,1200,200),cote=1024,vu=0),'statue':m('statue',h=4.2,n=(6000,1800,280),cote=1024,vu=0),
 'ruine':m('ruine',Y=7.,n=(1924,900,200),cote=1024,vu=0),'ruine_mur':m('ruine_b',L=27.,n=(8000,2600,600),cote=1024,vu=0),'melons':m('melon',Y=3.1,n=(5000,1500,240),cote=1024,vu=0),
 'epave_a':m('epaves',garde='^Object004',avant=droit,Y=4.9,tour=90,n=(6000,1900,350),cote=1024),'epave_b':m('epaves',garde='^Object005',avant=droit,Y=4.9,tour=90,n=(6000,1900,350),cote=1024),
})
for i,c in enumerate(('bleu','jaune','rouge','noir')):
    x=-2.83*i;M['fut_'+c]=m('futs',boite=((x-1,-6.6 if i%2 else -1,-1),(x+1,-4.5 if i%2 else 1,3)),h=.9,n=(1000,320,50),cote=256)
VAR={'tri_vert':('tri',(.16,.42,.22),None),'tri_jaune':('tri',(.86,.66,.10),None),'tri_bleu':('tri',(.14,.32,.60),None),'bac_jaune':('bac_vert',(.84,.64,.10),None)}
ASS={
 'tri_rang':([('tri',-2.4,0,0,0,'tri_vert'),('tri',-.8,0,0,0,'tri_jaune'),('tri',.8,0,0,0,'tri_bleu'),('tri',2.4,0,0,0,None)],None),
 'bacs_rang':([('bac_vert',-1.2,0,0,3,None),('bac_vert',-.4,.05,0,-4,'bac_jaune'),('bac_bleu',.4,0,0,2,None),('bac_gris',1.2,.03,0,-2,None)],None),
 'futs':([('fut_bleu',0,0,0,0,None),('fut_rouge',.66,.05,0,40,None),('fut_bleu',.33,.62,0,80,None),('fut_jaune',-.4,.58,0,10,None),('fut_noir',1.02,.66,0,200,None)],None),
}
