"""planche.py sortie.jpg : tous les objets cote a cote avec un personnage de 1,80 m (visionneuse, vraies matieres)"""
import subprocess,sys,os,json
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';m=['planche:mo_solp:near:0,0,0,0','planche:mo_perso:near:0,-1.6,0,0','planche:mo_perso:near:-60.6,-1.6,0,0','planche:mo_solp:near:-60,0,0,0']
def rang(L,y,x,X0=0,a=0):
    for n,w in L: x+=w/2;m.append('mo_kit:mo_%s:near:%.2f,%.2f,0,%g'%(n,X0+x,y,a));x+=w/2
rang([('poteau',1.6),('lampe',1.9),('reverbere',1.6),('globes',1.9),('horloge',2.6),('feu',1.4),('potence',4.4)],2.2,-7.6);rang([('cabine',1.6),('benne',2.6),('jardiniere',1.2),('terrasse',2.3),('velos',2.8),('stop',1.4),('colonne_a',2.0),('colonne_b',2.0)],-.2,-7.9);rang([('corbeille',1.),('bois',1.1),('poubelle',1.),('borne',.9),('borne_j',.9),('lettres',1.1),('journaux',1.),('parcmetre',.8),('cone',.7),('bloc',2.4),('egout',1.),('grille',1.1)],-2.6,-6.6)
rang([('s_'+k,.95) for k in('p','passage','interdit','enfants','priorite','rondpoint','bus','stat','vitesse','danger')]+[('s_hopital',1.4),('s_urgences_g',1.4),('rue_01',1.3),('rue_03',1.3)],1.4,-7.4,-60)
rang([('dir_00',3.4),('dir_03',3.4)],-1.6,-7.8,-60);[m.append('mo_kit:mo_affiche_%02d:near:%.2f,%.2f,1.3,0'%(i,-60-1.+i*1.42,-1.2)) for i in range(6)]
r=subprocess.run(['node',D+'../batir/vue/photo.cjs',D+'essai/_p.jpg',';'.join(m),'0,-10.5,3.4>0,1.2,1.7,68;-60,-10.5,3.0>-60,0,1.5,62','1400','700','-0.45,-0.75,0.55'],env=dict(os.environ,DOS=','.join([D+'pret',D+'essai',D+'../rue/neuf',D+'../batir/pret'])),capture_output=True,text=True)
print('\n'.join(l for l in(r.stdout+r.stderr).split('\n') if 'triangles' not in l)[-700:])
I=[Image.open(D+'essai/_p_%d.jpg'%i) for i in(0,1)];O=Image.new('RGB',(1400,1400));[O.paste(q,(0,700*i)) for i,q in enumerate(I)];O.save(sys.argv[1],quality=88);[os.remove(D+'essai/_p_%d.jpg'%i) for i in(0,1)]
