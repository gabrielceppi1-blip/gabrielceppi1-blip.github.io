"""pose_idees.py : les grands reperes. Une table (R), un petit moteur (pose). u vers l'est et v vers le nord quand cap=0. Un repere dont une grosse piece ne tient pas n'est pas pose du tout ; un petit objet qui gene est saute."""
import json,math,os
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
def anneau(n,k,r,t0=0,tg=90): return [(n,round(r*math.cos(math.radians(t0+i*360/k)),2),round(r*math.sin(math.radians(t0+i*360/k)),2),t0+i*360/k+tg) for i in range(k)]
G='vd_grille'
# nom, x, y, cap, grosses pieces (modele,u,v,tour,rayon a verifier,demi-longueur,z : None = sol le plus bas, nombre = hauteur vraie), petits objets (modele,u,v,tour), coffres (u,v,tour)
R=[
('LA GRANDE ANTENNE',333,-521,0,[('id_antenne',0,0,0,5,0,None)],
 [(G,u,8,0) for u in(-6,-2,2,6)]+[(G,u,-8,0) for u in(-6,-2,6)]+[(G,s*8,v,90) for s in(-1.045,1.045) for v in(-6,-2,2,6)]+[('pu_transfo',-5,4.6,0),('ht_armoires',4.4,6,0),('gu_edicule',4.6,-4.4,90),('rp_groupe',-5.8,-3,0),('gu_radio',-5.6,-.6,90),('rp_jeep',7,-13,60),('gu_sacs_c',-4,-12,90),('gu_sacs_l',-12,-3,0),('rp_caisses',12.6,4,20),('bf_projecteur',-12.6,10,-40),('gu_table_carte',-3.4,-6,0),('rp_palette_bache',12,-6,10)],[(-1.4,6.4,0)]),
('LE PHARE DE L ILOT',-541,-180,0,[('id_phare',0,0,0,7,0,None)],
 [('ca_cabanon_bleu',-15,7,20),('ca_barque',-30,-19,35),('ca_muret_3',-4,12.5,0),('ca_muret_3',-.8,12.7,4),('ca_muret_3',6,11.6,-20),('rocher_3',15,-13,30),('rocher_3',-19,-17,110),('rocher_2',21,7,70),('pr_casiers',-12.6,0,90),('ev_ancre',11,8,30),('gu_sacs_l',10,-7,40),('pr_caisses',-15.5,1,90),('rocher_1',9,-15,0)],[(-9,9.5,90)]),
('LES TROIS EOLIENNES',51,764,0,[('rp_eolienne',-58,55,200,4,0,None),('rp_eolienne',0,0,200,4,0,None),('rp_eolienne',39,-64,200,4,0,None)],
 [('ht_armoires',-53,58,0),('ht_armoires',5,3,0),('ht_armoires',44,-61,0),('rp_jeep',-7,-5,30),('gu_sacs_c',7,-5,70),('rp_palette_bache',-5,5,20),('rocher_2',-65,50,40),('gu_sacs_l',-52,49,0),('rocher_2',32,-59,10),('rp_generateur',44,-68,0),('gu_sacs_c',36,-72,100)],[(5,5.2,0)]),
('LE TRAIN TOMBE DU PONT',282,462,0,[('id_wagon_pique',5,-.5,270,2,5,18.4),('id_wagon_couche',-14,4,35,2,5,None),('id_wagon_b_couche',30,6,100,2,4,None),('id_wagon_b_penche',20,17,60,2,4,None)],
 [('tf_caisse_g',17,4,20),('tf_caisse_g',18.6,5.2,65),('tf_caisse_g',13,9,40),('tf_caisse_p',15,6.4,10),('tf_caisse_p',21,3,75),('tf_caisse_p',10,13,30),('pr_caisses',25,12,60),('rp_futs',23,1.6,15),('bd_planches',12,19,40),('gu_sacs_c',36,14,20),('tf_caisse_g',30,20,5)],[(24.6,6,90)]),
('LE CANON GEANT',600,-45,176,[('gm_voie',-16,0,0,2.6,6,'voie'),('gm_voie',0,0,0,2.6,6,'voie'),('gm_voie',16,0,0,2.6,6,'voie'),('id_canon',0,0,90,2,13,'canon')],
 [(n,u,s*v,t) for s in(-1,1) for n,u,v,t in(('rp_caisses',-10,6,90),('gu_caisse_m',-4,5.4,0),('gu_caisse_m',-2.4,5.4,0),('gu_caisse_m',-.8,5.4,0),('gu_sacs_c',5,7,90),('gu_sacs_l',14,7,0),('gu_tentemed',-17,9,90),('rp_camion_bache',10,11,80),('gu_table_carte',1.6,8,0),('bf_projecteur',20,7,30))],[(-6.6,5.4,0),(-6.6,-5.4,180)]),
('LE SOUS-MARIN ECHOUE',262,-716,0,[('id_sousmarin_echoue',0,0,0,5,20,-.1)],
 [('gu_sacs_c',-13,17,0),('pr_caisses',12,19,10),('ca_barque',18,15,30),('rp_futs',-10,24,15),('rocher_3',15,5,20),('rocher_2',-14,6,70),('gu_brasero',9,26,0),('bd_planches',7,29,15),('gu_sacs_l',14,28,0),('rp_caisses',-6,31,80)],[(11,23,30)]),
('LA TOUR EN RUINE',714,219,0,[('id_tour_garde',0,0,0,5.5,0,None)],      # le chateau scanne etait laid : la tour, dans son enceinte de pierre a moitie tombee
 [(('ca_muret_3','ca_muret_2')[k%2],c*(-9+3.1*k)-t*10.6,t*(-9+3.1*k)+c*10.6,a) for a,c,t,trous in((0,1,0,(2,)),(90,0,1,(4,5)),(180,-1,0,(3,)),(270,0,-1,(0,3))) for k in range(7) if k not in trous]
 +[('rocher_2',-14,-7,20),('rocher_1',-13,9,0),('gu_sacs_l',13.5,3,90),('gu_brasero',7,-5,0),('gu_caisses',7.5,5,30),('rocher_2',8,14,80),('gu_sacs_c',-14,0,0)],[(-7,5,90)]),
('L ANGE DE PIERRE',-128,190,0,[('id_ange',0,0,0,6.6,0,None)],
 [('ml_parterre',s*9.5,t*9.5,s*t*-45) for s in(-1,1) for t in(-1,1)]+[('ml_lampe',8,0,0),('ml_lampe',-8,0,0),('ml_lampe',0,8,0),('ml_lampe',0,-8,0),('cf_drapeaux',0,15,0),('gu_sacs_c',-5,-13,90),('gu_sacs_l',5,-13,0),('mo_banc',12,3,90),('mo_banc',12,-3,90),('mo_banc',-12,3,-90),('mo_banc',-12,-3,-90)],[(2.4,-6,180)]),
('LA BOMBE GEANTE',55,11,0,[('id_bombe_plantee',0,0,0,5,0,None)],
 anneau('gu_tertre',9,3.4)+anneau('gu_sacs_c',4,7.4,45,0)+anneau('rp_barriere_police',8,10.6,22)+anneau('rp_cone',8,12,0)+[('gu_tentemed',-17,5,0),('rp_jeep',16,8,120),('bf_projecteur',10,-14,30),('gu_table_carte',-14.6,-4,0),('gu_radio',-14.4,-7,90),('rp_palette_bache',13,-9,0)],[(-13.4,1,90)]),
('LA PENICHE EN TRAVERS',-130,-185,0,[('id_peniche',0,0,62,2,18,-.65)],
 [('gu_sacs_c',25,-17,60),('rp_futs',23,-20,10),('pr_caisses',28,-19,20),('rocher_2',-24,13,30),('gu_sacs_l',-14,-19,10),('tf_caisse_g',-10,-20,30)],[(26,-22,0)]),
('LE CAMION DANS LA RIVIERE',338,727.5,0,[('id_camion_pique',0,0,150,2,2,25.2)],
 [('tf_caisse_g',-12,12,20),('tf_caisse_g',-9,16,60),('tf_caisse_p',-10.6,13.6,0),('rp_cone',-22,13,0),('rp_cone',-25,14.6,0),('rp_cone',-28,16.2,0),('rp_barriere_police',-19.6,14.5,-30),('rocher_2',-4,17,30)],[(-7,14,40)]),
]
ESSAIS={'LA PENICHE EN TRAVERS':[(0,0),(-5,0),(5,0),(-10,0),(10,0),(-15,0),(-20,0)],'LE CAMION DANS LA RIVIERE':[(.5*k,.87*k) for k in range(5)]}   # places essayees dans l'ordre
SPIRALE=[(0,0)]+[(k*math.cos(a*math.pi/6),k*math.sin(a*math.pi/6)) for k in range(4,45,4) for a in range(12)]
def pose(X):
    X.DI.update(json.load(open(ICI+'dims_id.json')));avant=list(X.neufs);CO=[];bilan={}
    def pris(x,y,r,nous=()):
        """nom de ce qui gene a moins de r (buissons et herbes a part)"""
        for k in X.TO.query_ball_point((x,y),r+12):
            o=X.O[k]
            if not o[3].startswith(('buisson','herbe')) and math.hypot(o[0]-x,o[1]-y)<min(o[2],12)+r: return o[3]
        return next((o[3] for o in avant if not o[3].startswith(('buisson','herbe')) and math.hypot(o[0]-x,o[1]-y)<min(o[2],12)+r),None)
    def coins(n,x,y,t):
        a,b=X.DI[n][:2];c,s=math.cos(math.radians(t)),math.sin(math.radians(t));return [(x+u*c-v*s,y+u*s+v*c) for u in(a[0],0,b[0]) for v in(a[1],0,b[1])]
    def dans(p,q):
        n,x,y,t=q;a,b=X.DI[n][:2];c,s=math.cos(math.radians(t)),math.sin(math.radians(t));u=(p[0]-x)*c+(p[1]-y)*s;v=-(p[0]-x)*s+(p[1]-y)*c;return a[0]+.12<u<b[0]-.12 and a[1]+.12<v<b[1]-.12
    def tient(x,y,cap,gros):
        c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap))
        for n,u,v,t,r,l,z in gros:
            if n not in X.DI: return 'modele absent '+n
            T=math.radians(t+cap+(0 if n=='gm_voie' else 90))
            for k in((-1,-.5,0,.5,1) if l else (0,)):
                q=(x+u*c-v*s+k*l*math.cos(T),y+u*s+v*c+k*l*math.sin(T));d=X.route(*q);m=pris(*q,r)
                if m and not m.startswith(('rocher_0','rocher_1')): return m
                if d[0]<r*.6: return 'voie '+d[2]
                if z is None and r>3 and X.pente(*q,r)>.22: return 'pente'
    for nom,x,y,cap,gros,petits,coffres in R:
        non=None
        for a,b in ESSAIS.get(nom,SPIRALE if all(g[6] is None for g in gros) and not nom.startswith('LE TRAIN') else [(0,0)]):
            m=tient(x+a,y+b,cap,gros);non=non or m
            if not m: x+=a;y+=b;non=None;break
        c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap));W=lambda u,v:(x+u*c-v*s,y+u*s+v*c);L=[];rond=[]
        if non: X.refus.append((nom,non));bilan[nom]='PAS POSE : %s'%non;continue
        zv=max(X.sol(*W(u,v)) for u in range(-24,25,3) for v in(-2.6,0,2.6))-.55
        for n,u,v,t,r,l,z in gros:
            p=W(u,v);T=math.radians(t+cap+(0 if n=='gm_voie' else 90));Q=[(p[0]+k*l*math.cos(T),p[1]+k*l*math.sin(T)) for k in((-1,-.5,0,.5,1) if l else (0,))]
            z=zv if z=='voie' else zv+.31 if z=='canon' else z if z is not None else min(X.sol(p[0]+min(r,9)*a,p[1]+min(r,9)*b) for a in(-.7,0,.7) for b in(-.7,0,.7))-(.1 if r<4 else .15);L.append((n,*p,t+cap,z));rond+=[(*q,r) for q in Q]
        for n,a,b,t,z in L: X.met(n,a,b,t,0,1,True,z)
        F=[];k=0
        for n,u,v,t in petits:
            if n not in X.DI: X.refus.append((n,'modele inconnu'));continue
            p=W(u,v);T=t+cap;K=coins(n,*p,T);h=[X.sol(*q) for q in K];r=min(X.rayon(n),2.)
            if pris(*p,r) or X.eau(*p) or X.route(*p)[0]<r+.3 or max(h)-min(h)>1.6 or any(math.hypot(q[0]-a,q[1]-b)<e-.6 for q in K for a,b,e in rond) or any(dans(q,f) for q in K for f in F) or any(dans(q,(n,*p,T)) for f in F for q in coins(*f)): X.refus.append((nom,n,round(p[0]),round(p[1])));k+=1;continue
            X.met(n,*p,T,0,1,True,max(min(h),X.sol(*p)-.35));F.append((n,*p,T))
        for u,v,t in coffres:
            p=W(u,v)
            if not any(dans((p[0]+a,p[1]+b),f) for f in F for a in(-.5,.5) for b in(-.4,.4)) and X.route(*p)[0]>1 and not X.eau(*p) and not pris(*p,.6): CO.append([round(p[0],2),round(p[1],2),round(X.sol(*p),2),(t+cap)%360,nom]);break
        if nom.startswith('LE PHARE'): X.C['vie']['phares'].append([x,y,round(L[0][4]+25.4,2)])     # sa lumiere tourne comme celle des deux autres
        bilan[nom]='en %d,%d : %d grosses pieces, %d objets, %d sautes'%(x,y,len(L),len(F),k)
    json.dump(CO,open(ICI+'coffres.json','w'));[print('  ',n,':',b) for n,b in bilan.items()];print('   coffres',len(CO))
