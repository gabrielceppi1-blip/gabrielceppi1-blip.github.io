import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/donnees')
from planche import *
k=lambda n,x,y,a=0,z=0:'%s:gu_%s:near,in:%s,%s,%s,%s'%('gu_essai' if n=='bonhomme' else 'gu_kit',n,x,y,z,a);M=[];H=lambda x,y:M.append(k('bonhomme',x,y))
M+=[k('avion',0,0),k('avion_queue',-6.6,-1.2,12),k('avion_aile',-13,12,24)];H(-5.4,3.2);H(-1.2,4.4)
for i,n in enumerate(('auto_a','auto_b','auto_c','auto_d','auto_e')): M.append(k(n,i*6.4,60))
H(3.1,58);M+=[k('camion',0,100,20),k('outils',5.2,98.6),k('camion_b',11,101,0),k('helico',24,101,20)];H(6.6,98)
for x,n,a in((0,'tentemed',0),(6.5,'guerite',0),(10,'sacs_l',0),(13,'sacs_c',90),(17,'frise',0),(20.5,'levante',0),(25.5,'panneau',0),(28,'brasero',0)): M.append(k(n,x,140,a))
H(4,137.5);H(15.,138)
for x,n in((0,'baches'),(4,'caisses'),(7.2,'caisses_med'),(9.6,'groupe'),(11.5,'table_carte'),(14.6,'radio'),(20,'bache_toit'),(25,'bagages'),(27.5,'epars')): M.append(k(n,x,180))
H(13,178.6);M+=[k('monument',0,220),k('para_arbre',12,221),k('antenne',22,222),k('tranchee',36,220,0,1.85)];H(5.2,217);H(41,218.6,)
M+=[k('cave',0,260,0,3.1),k('appentis',-5,260,0,3.1),k('trappe',5,260,0,3.1),k('bunker',24,260,0,3.1),k('portail',19,260,0,3.1),k('passage',52,260,0,3.1),k('edicule',44,260,0,3.1),k('montee_grue',74,262)]
V=['-13,17,5.5>-2,0,1.2,66','-4.6,.2,1.9>6,0,1.4,80','7,52.5,3.>13,60,.6,66','4,91,2.4>8,101,1.2,72','20,91,2.4>21,101,1.6,60','4,131.5,2.2>5.5,140,1.4,74','20.5,133,2.>21.5,140,1.2,74','7,173,2.3>8,180,.7,76','19,172.5,2.2>21.5,180,1.1,72','7,208.5,2.6>8,221,2.8,72','43.5,220,1.4>36,220,.6,80','-15,249,7.2>-4,260,3.2,62','-1.9,259.4,1.8>3,260.6,1.,86','21.9,259.4,1.8>27,260.6,1.,86','46.6,259.4,1.8>58,260.4,1.,82']
if len(sys.argv)>1: V=[V[int(i)] for i in sys.argv[1].split(',')]
photos('objets',M,V,w=1000,h=600,col=4,ww=520)
