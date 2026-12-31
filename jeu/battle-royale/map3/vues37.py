"""vues37.py j1,j2,… : photos A PIED de ce qui est neuf dans la V3.7 (rues3, geantes3, lieux3), 2 vues par lot. Format de vues.cjs : nom|heure|temps|x,y|vers x,y,dz"""
import sys,json,math
P=json.load(open('etat/data/m2_placements.json'));I=P['inst'];O=[]
def v(nom,x,y,vx,vy,dz=1.5): O.append(f'{nom}|11|clair|{x:.1f},{y:.1f}|{vx:.1f},{vy:.1f},{dz}')
def devant(nom,m,k,d,dz=1.5,cote=0):      # l'oeil a d metres du devant (-y) du modele
    q=I[m][k];a=math.radians(q[3]-90+cote);v(nom,q[0]+d*math.cos(a),q[1]+d*math.sin(a),q[0],q[1],dz)
devant('j1_pub','r3_pub_a0',-1,24,5,25);devant('j2_pub_toit','r3_pub_b0',-1,22,5,-30)
v('j3_tours_entree',352,-84,392,-52,6);v('j4_parc',376,-58,362,-44,.8);v('j5_derriere',414,-46,426,-62,1.2);v('j6_parking',372,-108,392,-80,1.5)
devant('j7_metro','g3_totem',0,14,3,20);devant('j8_metro2','g3_totem',2,17,3,12)
f=[q for q in I['mo_feu'] if q[2]>-100][-6:];v('j9_feux',f[0][0]+16,f[0][1]-10,f[0][0],f[0][1],2.5)
N={q['nom']:q['centre'] for q in P['quartiers']+P['petits']}
for i,(n,dx,dy) in enumerate((("LA CASSE",-28,-20),("BOTTE-D'OR",-26,-24),("LE TERRAIN VAGUE",-24,-22),("LES TUYAUX",-26,-18),("LE POTAGER",-24,20),("TÔLE-FROIDE",-30,-26),("L'OBSERVATOIRE",22,-22),("LE TRANSFO",-22,22),("SANG-FROID",-20,-40),("GARE-MINUIT",-46,-30),("DERNIER-RANG",-40,-20),("CLAIR-ALLÉE",-30,-34))): v('j%d_%s'%(10+i,''.join(c for c in n if c.isascii() and c.isalpha())),N[n][0]+dx,N[n][1]+dy,*N[n][:2],1.5)
k=sys.argv[1].split(',') if len(sys.argv)>1 else None;L=[o for o in O if not k or o.split('_')[0] in k];open('jeu/sortie/v34.vues','w').write(';'.join(L));print([o.split('|')[0] for o in L])
