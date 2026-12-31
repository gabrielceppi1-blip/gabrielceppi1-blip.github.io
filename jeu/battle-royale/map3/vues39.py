"""vues39.py NOMS : photos a pied, V3.9 : ph phare, cu cuve, di distributeur, ci citerne, ma manoir, po poste, ba baraque, r0..r9 virages, t0..t2 talus. Ecrit jeu/sortie/v34.vues"""
import sys,json,math
P=json.load(open('etat/data/m2_placements.json'));I=json.load(open('etat/pret/m2_carte.json'))['inst'];O={}
def v(nom,x,y,vx,vy,dz=1.5): O[nom]=f'{nom}|11|clair|{x:.1f},{y:.1f}|{vx:.1f},{vy:.1f},{dz}'
def loc(q,u,w): a=math.radians(q[3]);return q[0]+u*math.cos(a)-w*math.sin(a),q[1]+u*math.sin(a)+w*math.cos(a)
def o(nom,m,i,u,w,dz=1.5): q=I[m][i];v(nom,*loc(q,u,w),q[0],q[1],dz)
o('ph0','id_phare',0,-13,-16,-14);o('ph1','id_phare',0,45,45,12);o('cu','rp_cuve_gaz',0,2,-6);o('cu1','rp_cuve_gaz',0,2,6);o('di','nu_distrib',0,.6,-3);o('di1','nu_distrib',1,.6,-3);o('ci','vd_citerne',0,9,-6);o('ci1','vd_citerne',0,-9,6)
o('ma','entrepot_ml_manoir',0,0,-26,3);o('po','entrepot_pu_poste',0,0,-14,2);o('ba','entrepot_pv_baraque',1,0,-12,2)
v('tr',-285,-321,-299,-312,1.2);v('ct',-349,-263,-362,-276,1.5);o('cr','rp_camion_citerne',2,8,-7,1.2);o('cr1','rp_camion_citerne',2,-8,7,1.2)
R=json.load(open('../remplit/virages/vues.json')) if len(sys.argv)>2 else {}
for k,(x,y,vx,vy) in R.items(): v(k,x,y,vx,vy,.3)
s=sys.argv[1].split(',');open('jeu/sortie/v34.vues','w').write(';'.join(O[k] for k in O if k in s));print([k for k in O if k in s])
