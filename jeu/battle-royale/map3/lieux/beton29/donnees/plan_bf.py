"""Plan de BETON-FRAIS (29 dec. : l'hotel de ville en chantier), repere local (u, v) : centre (-15,8 ; 489), tour -31 deg, z local 0 = le plateau. TROIS COULEURS : brique, pierre creme, jaune de chantier. python3 plan_bf.py = controle."""
import json,math,os
S='/tmp/claude-0/s/676820219990/scratchpad/';P3=S+'equipes/terrain3/donnees/plan3.json'
O=(-15.8,489.);TOUR=-31.;ZL=24.;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c)
L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
PLAT=(-72.,62.,-66.,50.)                 # le plateau : un seul niveau, z = 0 (u0,u1,v0,v1)
CLOS=[(-70.6,-65.),(26.,-65.),(36.5,-54.),(36.5,-15.),(44.,-3.),(61.,-3.),(61.,49.),(-70.6,49.)]   # la cloture ; la route du tour (n 100) passe a l'est a u=43 et au sud a v=-78 : rester a plus de 6 m
PORTES=[(-70.6,-22.4),(-27.,-65.),(36.5,-21.)]   # trois entrees de camions, 10 m : ouest, sud, est
# batiments : nom, u, v, z, tour, emprise (demi-u, demi-v) dans leur repere
BAT=[('entrepot_bf_mairie',-34,15,0.,0,16,8.5),('entrepot_bf_chantier',-6,15,0.,0,12,8.5),('entrepot_bf_brique',-50,-44,0.,0,12,7),('grue_bf_tour',19,-5,0.,137.7,3.2,3.2),('entrepot_bf_base',42,17,0.,-90,15.2,3.),('entrepot_bf_centrale',4,-45,0.,0,11,6)]
BUTTES=[]
# les allees de gravier : (demi-largeur, axe)
ALLEES=[(4.2,[(-99.5,-22.4),(-66,-22.4),(39.5,-21)]),(4.2,[(-27,-74.5),(-27,-22)]),(3.4,[(-57.5,-22),(-57.5,33),(28,33),(28,-21)]),(3.2,[(-1.6,-22),(-1.6,-52)]),(3.2,[(28,-21),(28,-51.6),(-1.6,-51.6)])]
def bout(n,l,u,v,z,a): g=math.radians(a);return [[k,round(u+x*math.cos(g)-y*math.sin(g),3),round(v+x*math.sin(g)+y*math.cos(g),3),z_,t+a] for k,x,y,z_,t in l]
