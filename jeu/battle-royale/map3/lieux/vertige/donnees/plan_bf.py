"""Plan cote de BETON-FRAIS, repere local (u, v) du lieu : centre (-15,8 ; 489), tour -31 deg, z local 0 = altitude 24,0.  python3 plan_bf.py = controle (contour, route)."""
import json,math,os
S='/tmp/claude-0/s/676820219990/scratchpad/';P3=S+'equipes/terrain3/donnees/plan3.json'
O=(-15.8,489.);TOUR=-31.;ZL=24.;_c,_s=math.cos(math.radians(TOUR)),math.sin(math.radians(TOUR))
W=lambda u,v:(O[0]+u*_c-v*_s,O[1]+u*_s+v*_c)
L=lambda x,y:((x-O[0])*_c+(y-O[1])*_s,-(x-O[0])*_s+(y-O[1])*_c)
# niveaux du sol : le terrain a deja une marche naturelle. HAUT z=0 (ouest, nord) ; BAS z=-2,6 (sud-est) ; NORD-EST z=+1,4 (terrain garde)
ZONES=[('haut',-95,38,-14,62,0.),('haut ouest',-95,-42,-72,-14,0.),('bas',-41,38,-72,-14,-2.6),('bas est',2,38,-14,14,-2.6)]   # u0,u1,v0,v1,z ; bords en talus de 3 a 5 m, plus ondulation 20 a 40 cm
GARDE=['rue_8','entree_8_1','entree_8_2','entree_8_3']   # routes deja sur la map : sol intact a moins de 4,4 m de l'axe, fondu sur 3,4 m
# batiments : nom, u, v, z, tour, emprise (demi-u, demi-v) dans leur repere. AUCUN n'est encore modele, sauf la grue (engins/grue.npz)
BAT=[('entrepot_bf_ronde',-41,20,0.,0,13.6,13.6),('entrepot_bf_carre',-5,33,0.,14,10.8,8.8),('entrepot_bf_parking',-22,-28,0.,0,19,13),('grue_bf_tour',-14,8,0.,-50,3.2,3.2),('entrepot_bf_base',24,46,1.4,-8,10,5),('entrepot_bf_coque_a',62,36,1.4,21,5,4),('entrepot_bf_coque_b',92,62,1.4,-33,5,4)]
PONT=((-29.0,25.9,6.95),(-15.7,32.4,6.5))   # passerelle tour ronde niveau 2 -> immeuble niveau 2, 14,8 m, un peu en pente
BUTTES=[(-78,-8,11,8,4.2),(-74,38,9,12,3.6),(-62,-50,10,7,3.2),(29,14,8,7,4.6),(12,-54,8,6,3.),(48,62,10,8,3.8),(78,14,9,10,4.4),(104,30,8,10,3.4),(30,74,9,6,3.),(-84,-52,6,6,2.4)]   # u,v,rx,ry,h : dans le TERRAIN (grille 1 m), pas en modele
RONDE=dict(rayon=13.5,cotes=24,niveaux=[.35,3.65,6.95,10.25,13.55,16.85],ep=.28,poteaux=[(12.4,15+30*i) for i in range(12)]+[(6.6,30+60*i) for i in range(6)],
 cage=dict(murs=(-1.7,1.7,-3.25,3.25),trou=(-1.7,1.7,-1.55,3.25),voleeA=dict(x=(-1.4,-.05),y=(-1.55,1.45)),palier_nord=(1.45,3.0),voleeB=dict(x=(.05,1.4),y=(1.45,-1.55)),porte='sud, 1,4 m',edicule=19.3),
 escalier_dehors=210,entrees=[90,180,300,0],
 # travee i = de 15+30i a 45+30i degres. a argile+fenetre, A brique rouge+2 fenetres, d mur+porte 1,6 m, i mur inacheve, p parapet 1 m, r garde-corps, o ouvert, t bache bleue
 travees=['aodaio oapoad'.replace(' ',''),'raoAiporatoAr'[:12],'oAriapoatirA','ratpaiorAoia','rriorpotrirp'],toit='trois quarts coules : manque le quart x>4 et y>2, etais et panneaux dessous au niveau 4')
CARRE=dict(niveaux=[.3,3.4,6.5,9.6,12.7],poteaux=((-9.3,-3.1,3.1,9.3),(-7.3,0.,7.3)),ep=.28,trou=(-7.9,-4.7,2.3,7.0),
 dalles={0:[(-10.8,10.8,-8.8,8.8)],1:[(-11.6,10.5,-8.5,8.5)],2:[(-10.5,3.5,-8.5,9.6),(3.5,11.8,-8.5,.4)],3:[(-11.2,3.5,-8.5,8.5),(3.5,10.5,-8.5,.4)],4:[(-10.5,3.5,-8.5,8.5),(3.5,8.2,-8.5,.4)]},   # bords sud tous a -8,5 : l'echafaudage s'y colle
 dalle_tombee=dict(haut=(3.5,6.5),bas=(10.,3.45),y=(1.2,7.6)),poteau_casse=(9.3,7.3,4.6),echafaudage=(-10.4,10.4,-10.1,-8.75),escalier_sud=(6.2,-10.1,180))
PARKING=dict(dalle=(-19,19,-13,13),z=.3,sol=-2.58,ep=.3,rampe=dict(trou=(-17.2,-3.6,6.4,11.2),de=(-17.2,.3),a=(-3.6,-2.6)),puits=[(4,8.4,-4.4,-.6)],escalier=(12.6,15.,4.,9.6),poteaux=((-17.6,-11.7,-5.8,.1,6.,11.9,17.6),(-11.7,-5.6,.6,5.6,12.2)),murs='nord et ouest pleins (terre derriere), sud et est ouverts entre poteaux')
REPERES=dict(silo=(18,-30),toupie=(23,-36),buses_geantes=[(-70,14),(-66,22),(6,-58),(98,8)],grue_mobile=(70,-2),cabines=[(-84,-34),(46,20)],panneau=(94,-6))
if __name__=='__main__':
    D=json.load(open(P3));l=[q for q in D['lieux'] if q['nom']=='BÉTON-FRAIS'][0];C=[L(*p) for p in l['contour']];R=[[L(p[0],p[1]) for p in r['pts']] for r in D['routes'] if r['nom'] in GARDE]
    def dans(u,v): return sum((a[1]>v)!=(b[1]>v) and u<(b[0]-a[0])*(v-a[1])/(b[1]-a[1])+a[0] for a,b in zip(C,C[1:]+C[:1]))%2==1
    def dr(u,v):
        m=1e9
        for r in R:
            for a,b in zip(r,r[1:]): d=(b[0]-a[0],b[1]-a[1]);t=max(0,min(1,((u-a[0])*d[0]+(v-a[1])*d[1])/(d[0]**2+d[1]**2+1e-9)));m=min(m,math.hypot(u-a[0]-t*d[0],v-a[1]-t*d[1]))
        return m
    for n,u,v,z,a,hu,hv in BAT:
        g=math.radians(a);Q=[(u+x*math.cos(g)-y*math.sin(g),v+x*math.sin(g)+y*math.cos(g)) for x in(-hu,0,hu) for y in(-hv,0,hv)];print(n,'dedans' if all(dans(*q) for q in Q) else 'DEHORS','route a %.0f m'%min(dr(*q) for q in Q))
    for u,v,rx,ry,h in BUTTES: Q=[(u+rx*math.cos(k),v+ry*math.sin(k)) for k in(0,.8,1.6,2.4,3.1,3.9,4.7,5.5)];print('butte',(u,v,h),'dedans' if all(dans(*q) for q in Q) else 'DEHORS','route a %.0f m'%min(dr(*q) for q in Q))
    for k,q in REPERES.items(): print(k,[('ok' if dans(*p) else 'DEHORS',round(dr(*p))) for p in (q if isinstance(q,list) else [q])])
