"""vues_br.py [noms] : ecrit la liste VUES de vues_br.sh, en coordonnees locales. z : au-dessus de la base du batiment nomme, ou du sol si None."""
import json,sys,math
import plan_br as PB,lieu_br as LB
C=json.load(open(LB.PB.S+'equipes/braise29/essai/pret/m2_carte.json'));ZB={b['n'][12:] if b['n'].startswith('entrepot_br_') else b['n']:b['z'] for b in C['bat']}
def loc(n,x,y): b=next(b for b in PB.BAT if b[0].endswith('br_'+n));g=math.radians(b[3]);return b[1]+x*math.cos(g)-y*math.sin(g),b[2]+x*math.sin(g)+y*math.cos(g)
V=dict(halle=((-84,-2),(-55,28),4,None),dedans=(loc('halle',19,-8),loc('halle',-14,4),1.5,('halle',.15)),bacs=((56,-9),(70,16),4,None),train=((-90,-1),(-97,32),2.2,None),ferraille=((13,78),(33,86),1.,None),tour=(loc('tour',4.4,-4.6),(20,20),0,('tour',25.4)),ciel=((-10,-125),(0,8),0,('tour',52)),bureaux=(loc('bureaux',3.2,-.6),loc('bureaux',-2.,-3.2),7.9,('bureaux',7.05)),reunion=(loc('bureaux',4.6,-1.),loc('bureaux',9.,-4.),1.,('bureaux',.25)),facade=((-70,6),(-52,28),3.4,None),gare=((-92.8,38.4),(-97.4,20),2.,None),toit=(loc('chaufferie',-4.6,4),loc('halle',0,0),0,('chaufferie',8.75)),rue=((-70,-47),(-40,-44),1.6,None),tuyau=((-27,3),(-18,10),1.4,None))
f=lambda p:'%.1f,%.1f'%PB.W(*p);o=[]
for n in (sys.argv[1:] or V):
    a,b,dz,z=V[n];o.append('%s|11|clair|%s|%s,%s'%(n,f(a),f(b),dz)+('' if z is None else '|%.2f'%(ZB[z[0]]+z[1])))
print(';'.join(o))
