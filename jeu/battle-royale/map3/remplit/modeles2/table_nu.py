"""table_nu.py : modele, taille vraie, sens (devant vers -y). h hauteur, L largeur (x), Y longueur (y), n triangles pres/milieu/loin, boite = morceau d'un paquet (metres du fichier)."""
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';K=Q+'remplit/modeles2/sk/';A=Q+'libres/sk/'
G=(8000,2300,400);V=(5500,1700,300);O=(2400,740,120);T=(1100,340,60)
def m(src,**k): d=dict(tour=0,n=O,cote=512);d.update(k);d['src']=(A+src[1:]) if src[0]=='@' else K+src;return d
def droit(A,K,mats):
    """objet pose de travers dans son paquet : son grand cote remis le long de x"""
    import numpy as np
    P=A[...,:2].reshape(-1,2);best=None
    for g in np.radians(np.arange(0,90,1.)):
        c,s=np.cos(g),np.sin(g);q=P@np.array([[c,-s],[s,c]]);d=np.ptp(q,0)
        if best is None or d[0]*d[1]<best[0]: best=(d[0]*d[1],g+(np.pi/2 if d[1]>d[0] else 0))
    c,s=np.cos(best[1]),np.sin(best[1]);R=np.array([[c,-s,0],[s,c,0],[0,0,1.]]);A=A.copy();A[...,:3]=A[...,:3]@R;A[...,3:6]=A[...,3:6]@R;return A,K
def pieds(L,z): return [(x-.2,x+.2,y-.2,y+.2,0.,z) for x,y in L]
def GR(pas,amin=.05,zmax=99.,nmax=40): return dict(pas=pas,amin=amin,zmax=zmax,nmax=nmax)
COL={}
M={
 'wc':m('wc',h=2.3,n=(2137,600,100)),'wc_vieux':m('wc_vieux',h=2.3,n=(2400,700,110)),
 'algeco':m('algeco',L=6.1,n=(1000,500,120),cote=1024),'algeco_b':m('algeco_b',L=6.1,n=(5197,1500,250),cote=1024,vu=0),
 'pelle':m('pelle',Y=7.4,n=(9000,2600,420),cote=1024),'rouleau':m('rouleau',Y=3.3,n=(6000,1800,300),cote=1024),'bull_vieux':m('bull_vieux',Y=4.7,tour=90,n=G,cote=1024),
 'telesc':m('telesc',Y=6.2,n=G,cote=1024),'nacelle_haute':m('nacelle_haute',h=8.,n=(6000,1900,340),vu=0),'nacelle':m('nacelle',garde='Object_8',h=2.4,n=(4579,1300,220)),
 'tour_lum':m('tour_lum',h=5.6,n=(4000,1300,240),vu=0),'echaf':m('echaf',h=10.7,n=(9000,2800,500),vu=0),
 'tuyaux_pile':m('tuyaux',garde='^pipe_stack',L=3.1,n=(4200,1300,220),vu=0),'tuyau_seul':m('tuyaux',garde='^Concrete_Pipe2',Y=2.4,n=(616,240,50),vu=0),'planches':m('tuyaux',garde='^Planks',Y=3.,n=(504,200,50)),
 'tubes':m('tubes',L=6.,n=(3400,1000,160),vu=0),'ibc':m('ibc',h=3.5,n=(6500,1900,320),cote=1024,vu=0),
 'parpaings':m('parpaings',L=1.25,n=(4000,1100,170)),'pave':m('pave',Y=1.25,n=(2600,760,120)),'briques':m('briques',L=1.2,n=(3000,850,130)),
 'gravats':m('gravats',L=4.6,n=(5000,1500,240),cote=1024),'terre':m('terre',Y=5.5,n=(3600,1100,170),cote=1024),
 'mur_casse':m('mur_casse',L=7.5,n=(8000,2400,400),cote=1024,vu=0),
}
M.update({ # rue, toits, balcons (1)
 'guerite':m('guerite',h=2.6,n=(1981,700,130),cote=1024,vu=0),'guerite_b':m('guerite_b',h=2.6,n=(954,400,80),vu=0),'bennes':m('bennes',L=9.,n=(1722,520,110)),'benne_vrac':m('benne_vrac',L=6.,n=(5000,1400,230),cote=1024),
 'chargeuse':m('chargeuse',Y=5.6,n=G,cote=1024),'mini_charg':m('mini_charg',Y=3.4,n=(6000,1800,300),cote=1024),'betonniere':m('betonniere',h=1.9,n=(3400,1000,160)),'betonniere_b':m('betonniere_b',h=1.5,n=(3000,900,150)),
 'boitiers':m('boitiers',L=3.,n=(2000,600,110)),'morris':m('morris',h=4.2,n=(5000,1500,240),cote=1024),'cabine':m('cabine',h=2.3,n=(3600,1000,160),cote=1024,vu=0),'atm':m('atm',h=1.65,n=(2200,640,100)),
 'parcm':m('parcm',h=1.45,n=(1800,520,80)),'lettres':m('lettres',h=1.5,n=(1600,460,80)),'rack_velo':m('rack_velo',L=2.4,n=(1500,460,80),vu=0),'arceau':m('arceau',L=1.8,n=(900,300,60),cote=256,vu=0),
 'vespa':m('vespa',Y=1.75,n=(2400,740,120)),'trott':m('trott',Y=1.15,n=(1500,460,80),vu=0),
 'clim':m('clim',garde='unit(?!.*rust)',L=.85,n=(1500,440,70)),'clim_rouille':m('clim',garde='rust',L=.85,n=(1500,440,70)),
 'armoire':m('armoire',h=1.15,n=(1100,340,60)),'armoire_b':m('armoire_b',h=1.15,n=(1200,360,60)),'coffret':m('coffret',garde='box',h=.5,n=(700,220,40),cote=256),
 'jard_a':m('jard_a',L=.95,n=(1100,340,60)),'jard_b':m('jard_b',L=1.3,n=(1300,380,60)),'jard_c':m('jard_c',L=.95,n=(1500,440,70)),
 'plante_a':m('plante_a',h=1.35,n=(2400,800,140),vu=0),'plante_b':m('plante_b',h=.85,n=(1800,560,90),vu=0),'plante_c':m('plante_c',h=.4,n=(800,260,50),cote=256,vu=0),
 'table_ext':m('table_ext',Y=1.8,n=(2200,660,110),vu=0),'chaise_plast':m('chaise_plast',h=.88,n=(1000,320,60),cote=256,vu=0),
})
def part(i,k):
    def f(A,K,mats):
        x=A[...,0].mean(1);a,b=x.min(),x.max();w=(x>=a+(b-a)*i/k-1e-9)&(x<=a+(b-a)*(i+1)/k+1e-9);return A[w],K[w]
    return f
M.pop('bennes',0)
for i,c in enumerate('abcd'): M['benne_'+c]=m('bennes',avant=part(i,4),h=1.35,n=(450,220,60))
M.update({ # port, station, guerre, interieurs, toits (2)
 'kiosque':m('kiosque',h=2.75,n=(5000,1500,240),cote=1024),'kiosque_vieux':m('kiosque_vieux',h=2.6,n=(900,340,70)),'grue_port':m('grue_port',sauf='^Decor',h=30.,n=(9000,2700,480),cote=1024,vu=0),
 'ventil':m('ventil',L=7.,n=(3480,1100,200),cote=1024),'eau_toit':m('eau_toit',h=1.7,n=(508,300,80)),'antenne':m('antenne',h=1.9,n=(446,260,80),cote=256,vu=0),'rateau':m('rateau',h=1.3,n=(1800,600,110),cote=256,vu=0),
 'parabole':m('parabole',h=1.1,n=(1500,460,80),vu=0),'clim_toit':m('clim_toit',h=1.6,n=(3600,1100,170)),'extracteur':m('extracteur',h=1.3,n=(2200,660,110)),'solaire':m('solaire',L=2.,n=(1000,340,60)),
 'linge':m('linge',L=4.,n=(3000,900,150),cote=1024,vu=0),'store_vieux':m('store_vieux',L=3.,n=(2200,660,110),vu=0),'store_tole':m('store_tole',L=3.,n=(500,220,50),cote=256,vu=0),'jard_balcon':m('jard_balcon',L=1.2,n=(2400,740,120),vu=0),
 'pot_fleurs':m('pot_fleurs',h=.85,n=(2200,680,110),vu=0),'vase':m('vase',h=1.4,n=(2200,680,110),vu=0),'plante_d':m('plante_d',h=1.1,n=(1100,360,70),vu=0),'plante_e':m('plante_e',h=.6,n=(1000,320,60),vu=0),'cheminee':m('cheminee',h=1.6,n=(600,240,60)),
 'plateau':m('plateau',Y=12.5,n=(4200,1300,220),cote=1024),'citerne':m('citerne',Y=11.5,n=(5000,1500,260),cote=1024),'tracteur_r':m('tracteur_r',h=3.6,n=G,cote=1024),'porteur':m('porteur',Y=6.4,n=V,cote=1024),'remorque':m('remorque',Y=12.5,n=(3400,1000,180),cote=1024),
 'benne_camion':m('benne_camion',Y=8.3,n=(6500,1900,320),cote=1024),'transpal':m('transpal',Y=1.6,n=(1200,360,60)),'touret':m('touret',h=1.5,n=(1600,480,80)),'cuve':m('cuve',h=6.5,n=(4200,1300,220),cote=1024,vu=0),'cuve_fuel':m('cuve_fuel',h=5.,n=(4500,1400,240),cote=1024,vu=0),
 'bitte':m('bitte',h=1.,n=(1500,460,80)),'crochet':m('crochet',h=1.7,n=(1800,560,90)),'pylone':m('pylone',h=9.,n=(774,400,110),vu=0),'treuil':m('treuil',h=1.3,n=(3000,900,150),vu=0),
 'gonfle_vieux':m('gonfle_vieux',h=1.6,n=(2200,660,110)),'rayon':m('rayon',L=2.35,n=(1800,560,90),vu=0),'blinde':m('btr',Y=7.6,n=(6500,1900,320),cote=1024),'sat':m('sat',h=11.,n=(5500,1700,300),cote=1024,vu=0),
 'caisse_sout':m('caisse_sout',L=1.3,n=(1500,460,80)),'caisse_mil':m('caisse_mil',L=1.24,n=(1300,400,70)),'radio_mil':m('radio_mil',h=1.3,n=(800,280,60),vu=0),'radio':m('radio',L=.62,n=(1600,460,70)),'compresseur':m('compresseur',Y=1.7,n=(3600,1100,170),cote=1024),'groupe_port':m('groupe_port',L=.82,n=(2000,600,100)),
 'distrib':m('distrib',h=1.9,n=(1400,420,70)),'distrib_b':m('distrib_b',h=1.8,n=(500,240,50)),'laveuse':m('laveuse',h=.88,n=(1200,360,60)),'bureau_pc':m('bureau_pc',h=1.25,n=(3000,900,150)),'bureau_pc2':m('bureau_pc2',h=1.25,n=(2000,640,110)),
 'canape':m('canape',L=2.4,n=(2200,660,110)),'canape_b':m('canape_b',L=1.8,n=(1400,420,70)),'tele':m('tele',L=.6,n=(900,300,50),cote=256),'lit_jour':m('lit_jour',L=1.97,n=(1800,560,90),vu=0),'bureau':m('bureau',L=1.8,n=(1400,420,70)),'cuisiniere':m('cuisiniere',h=.87,n=(1300,400,70)),
 'rack':m('rack',h=1.9,n=(1500,460,80),vu=0),'ardoise':m('ardoise',h=1.2,n=(700,260,50),vu=0),'diable':m('diable',h=1.35,n=(1300,400,70),vu=0),'auto_bachee':m('auto_bachee',Y=4.4,n=(3600,1100,180),cote=1024),
 'sable':m('sable',L=5.,n=(2000,600,100)),'bouee':m('bouee',h=2.66,n=(2000,600,100)),'volet':m('volet',garde='window_01$',L=2.1,n=(552,240,50)),'gaz_petit':m('gaz_petit',h=.64,n=(800,260,50),cote=256),'soudure':m('soudure',h=1.56,n=(2200,660,110),vu=0),
})
# refuses : scans dont les petits morceaux d'image se melangent en noir et blanc (gravats, parpaings), nacelle deformee, telesc (vraie marque + sol colle dessous)
for n in('gravats','parpaings','nacelle','telesc','mini_charg','boitiers','plante_a','cuve_fuel'): # + mini_charg (vraie marque), boitiers (eparpilles), plante_a (pot perdu), cuve_fuel (images melangees) ; tailles et sens finis par corrige_nu.py
    M.pop(n,None)
for n,k in dict(echaf=(5200,1700,300),nacelle_haute=(4200,1400,260),bull_vieux=(6000,1800,300),pelle=(7000,2000,340),mur_casse=(5500,1600,280),ibc=(4200,1300,240),chargeuse=(6500,1900,320)).items(): M[n]['n']=k
for n,k in dict(tracteur_r=(5500,1700,300),grue_port=(6000,1900,360),blinde=(4500,1350,240),pelle=(5500,1650,300),citerne=(3200,1000,180),morris=(3200,960,160),kiosque=(3200,960,160),mur_casse=(4000,1200,220)).items(): M[n]['n']=k
# otes pour le poids (convertibles de nouveau) : doublons ou peu utiles
for n in 'sat compresseur soudure betonniere_b canape_b bureau_pc2 radio cuve bouee diable coffret vase arceau gaz_petit bull_vieux'.split(): M.pop(n,None)
M['pelle']['tour']=180;M['chargeuse'].update(tour=90)
def etale(f):
    """tapis : epaisseur du bord multipliee, pour qu'il ne clignote pas avec le sol"""
    def g(A,K,mats): A=A.copy();z=A[...,2];z0=z.min();A[...,2]=z0+(z-z0)*f;return A,K
    return g
def sans(r):
    """ote les triangles dont la matiere s'appelle r (vitre grise, cable)"""
    def g(A,K,mats):
        import re,numpy as np
        w=np.array([not(q and re.search(r,q.name)) for q in mats])[K];return A[w],K[w]
    return g
M.update({ # interieurs (equipe 2, 30 dec.) ; refuses : helico_crash et radar_camion (images aux noms de jeu, provenance douteuse), caisse_ravit (auteur « NoAI »), cuisine (dessin anime)
 'vitrine':m('vitrine',L=2.2,n=(1700,540,90)),'caisses_vertes':m('caisses_vertes',L=1.15,n=(1700,520,90)),'canape_use':m('canape_use',L=2.15,n=(936,340,60)),'tele_plate':m('tele_plate',tour=-90,L=1.16,n=(700,240,40),cote=256),
 'lit_defait':m('lit_defait',L=2.3,n=(2300,700,110)),'lit_simple':m('lit_simple',Y=2.0,n=(1700,520,90)),'frigo':m('frigo',h=1.45,n=(900,320,60)),'cuisine_b':m('cuisine_b',tour=90,L=2.,n=(1200,400,70)),'cuisine_c':m('cuisine_c',L=1.7,n=(1700,520,90)),
 'poste':m('poste',garde='^Object_(68|107|16|14|70|71|4|8|20|18|10|12|115|119|113|109|111|117|105|58)$',tour=-90,L=1.96,n=(3000,900,150),cote=1024),'vieux_pc':m('vieux_pc',L=.68,n=(1100,360,60)),
 'monstera':m('monstera',h=1.35,n=(1700,560,100),vu=0),'pilea':m('pilea',h=.46,n=(800,260,50),cote=256,vu=0),'rayon_chips':m('rayon_chips',L=2.4,n=(2300,700,110)),'boissons':m('boissons',L=1.8,n=(2300,700,110)),
 'cont_bleu':m('cont_bleu',Y=6.06,n=(444,240,60)),'cont_rouge':m('cont_rouge',Y=6.06,n=(484,260,60)),'chariot_outil':m('chariot_outil',L=1.1,n=(1500,480,80)),'caisse_enr':m('caisse_enr',h=.46,n=(1100,360,60)),
 'tapis_a':m('tapis_a',avant=etale(1.6),L=2.5,n=(60,24,12),vu=0),'tapis_b':m('tapis_b',avant=etale(2.5),L=2.1,n=(60,24,12),vu=0),'lampe':m('lampe',boite=((-1.4,-1.4,-20),(1.4,1.4,20)),avant=sans('kable|utlet|lug'),h=1.6,n=(420,170,50),cote=256),
 'lavabo_m':m('lavabo_m',L=1.2,n=(1200,400,70)),'lavabo_c':m('lavabo_c',h=1.9,n=(1200,400,70)),'baignoire':m('baignoire',L=1.75,n=(1300,420,70)),
 'livres':m('livres',boite=((-.52,-.6,-1),(.52,.6,3)),L=1.05,n=(1600,500,90)),'livres_b':m('livres',garde='Small',avant=droit,tour=180,L=1.,n=(1300,420,70)),'patere':m('patere',garde='004',h=1.77,n=(700,240,50),cote=256,vu=0),'vestiaire':m('vestiaire',h=1.9,n=(1200,400,70)),'tour_met':m('tour_met',L=1.35,n=(1500,460,80)),
 'basse_a':m('basse_a',tour=90,L=1.2,n=(700,240,50),cote=256),'table_r':m('table_r',h=.77,n=(1000,340,60)),'etag_fer':m('etag_fer',h=2.05,n=(1000,340,60),vu=0),'coffre_out':m('coffre_out',L=.69,n=(1100,360,60)),'chevet':m('chevet',h=.62,n=(600,220,40),cote=256),
 'fauteuil':m('fauteuil',h=1.02,n=(1300,420,70)),'cadre_a':m('cadre_a',L=.95,n=(260,90,20),cote=256),'cadre_d':m('cadre_d',L=.8,n=(260,90,20),cote=256),'horloge':m('horloge',avant=sans('gla'),L=.4,n=(420,140,30),cote=256),
 'pupitre':m('pupitre',h=.74,n=(800,280,50),cote=256),'chaise_ec':m('chaise_ec',h=.82,n=(700,240,50),cote=256),
 'console':m('console',L=1.55,n=(900,300,60)),'chaise_a':m('chaise_a',h=.96,n=(700,240,50),cote=256),
})
NEUFS2=list(M)[-43:]
COL.update({'algeco':[(-3.,1.27,-1.27,-1.1,0,2.4),(2.27,3.,-1.27,-1.1,0,2.4),(-3.,3.,1.1,1.27,0,2.4),(-3.,-2.85,-1.1,1.1,0,2.4),(2.85,3.,-1.1,1.1,0,2.4),(-3.05,3.05,-1.4,1.4,2.3,2.42)],
 'algeco_b':[(-3.05,3.05,-.95,1.26,0,.29),(-3.05,-.45,-.97,-.8,.29,2.4),(.46,3.05,-.97,-.8,.29,2.4),(-3.05,3.05,1.1,1.26,.29,2.4),(-3.05,-2.9,-.8,1.1,.29,2.4),(2.9,3.05,-.8,1.1,.29,2.4),(-3.05,3.05,-1.,1.26,2.35,2.49)],'guerite_b':GR(.3,.04),'echaf':GR(.6,.05),'pylone':GR(.5),'linge':GR(.4),'mur_casse':GR(.5),'grue_port':GR(1.2,.2),'sat':GR(.9,.1),'cuve':GR(.7),'ibc':GR(.4)})
M['algeco']['vu']=0
for n in M: M[n]['col']=COL.get(n)
VAR={'blinde_brule':('blinde',(.13,.115,.10),None),'algeco_bleu':('algeco_b',(.22,.36,.50),None)}
ASS={}
