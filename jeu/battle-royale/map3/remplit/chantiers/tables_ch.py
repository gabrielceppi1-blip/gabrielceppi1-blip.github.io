"""tables_ch.py : les cours et leurs objets. Repere d'une cour : u le long de cap, v a gauche. 'modele@angle' = son devant (rp_, nu_ : -y ; autres : +x) vers angle ; 'modele~angle' = son grand cote le long de angle ; | = remplacant si le modele manque ; puis u, v, {s:taille, pile:[...], dessus:1}."""
import random
# nom, x, y, cap, long, large, sol, [acces (u, bord v : +1 ou -1)]
COURS=[('chantier base de vie',18,405,5,54,18,'gravier',[(-1.5,1)]),('chantier depot',27,355,0,48,24,'terre',[(-9,1)]),
 ('stade parking en face',-475,-2,166,58,20,'asphalte',[(2,-1),(26,-1)]),('stade parking est',-387,71.7,75,56,24,'asphalte',[(-25,-1),(25,-1)]),
 ('port terminal',-425,-362,30,46,34,'asphalte',[(-17,-1)]),('tole parc a bobines',772,117,105,44,22,'asphalte',[(-10,1)]),
 ('ecole parking',127,-242.7,-43,30,5.6,'asphalte',[])]
# ecole : 30 x 5,6 m le long de la rue de l'ecole, sans acces neuf (la cour voulue au depart demandait 28 % de pente)
AUTO=['break_bleu','tv_citadine','vt_camionnette','pk_auto','fourgon','gm_taxi2','vt_camionnette2']
def rang(u0,u1,v,taux,g,pas=2.75):
    """une rangee de cases : (voitures, traits) ; jamais deux fois la meme cote a cote"""
    r=random.Random(g);k=int((u1-u0)/pas);V=[];p=q=''
    for i in range(k):
        n=r.choice([a for a in AUTO if a not in(p,q)]) if r.random()<taux else '';q,p=p,n
        if n: V.append((n+'~%d'%r.choice([90,270]),u0+(i+.5)*pas,v+r.uniform(-.25,.25)))
    return V,[(u0+i*pas,v) for i in range(k+1)]
def baies():
    r=random.Random(5);O=[]
    for v,us in [(v,(-20,-13.8,-7.6,1.9,8.1,14.3,20.5)) for v in(-8.4,-5.75,5.75,8.4)]+[(14.8,(-13.8,-7.6,14.6))]:
        p=''
        for u in us:
            c=[]
            for i in range(r.choice([1,2,2,3] if abs(v)>7 else [1,1,2,2])): c.append(r.choice([x for x in('bleu','creme','orange','vert') if x!=(c[-1] if c else p)]))
            p=c[0];f=['tf_conteneur_%s%s'%(x,'_b' if r.random()<.3 else '') for x in c]
            if v>14 and u<0: f[0]='tf_conteneur_%s_ouvert'%c[0]
            O.append((f[0]+'@%d'%r.choice([0,180]),u,v,dict(pile=f[1:])))
    return O
P0,M0=rang(-27,-1.3,-7.2,.62,1);P1,M1=rang(5.3,22,-7.2,.62,6);P2,M2=rang(-27,8.5,7.3,.85,8);P3,M3=rang(-20.5,20.5,-9.2,.7,3);P4,M4=rang(-26.5,20,2.2,.62,4);P5,M5=rang(-18.5,6.5,-5.6,.55,5)
CASES={'stade parking en face':M0+M1+M2,'stade parking est':M3+M4,'ecole parking':[(u,-1.55,2.3) for u in(-14.9,-9.3,-3.7,1.9)]}
PIECES={
'chantier base de vie':[('nu_algeco@90|tf_conteneur_creme_ouvert~0',-21,-6.6),('nu_algeco_b@90|tf_conteneur_bleu~0',-14.4,-6.6,dict(pile=['nu_algeco_b@90|tf_conteneur_creme~0'])),('nu_algeco@90|tf_conteneur_creme~0',-7.9,-6.6,dict(pile=['nu_algeco@90|tf_conteneur_vert~0'])),('tf_escalier@180',-1.8,-6.6),('nu_algeco_b@90|tf_conteneur_vert_ouvert~0',5.2,-6.6),
 ('nu_wc@0|bf_wc~90',-25.2,-2.2),('nu_wc@0|bf_wc~90',-25.2,1.2),('nu_wc_vieux@0|bf_wc~90',-25.2,4.4),('rp_generateur~0',10.5,-7.2),('nu_ibc@90|rp_cuve_rouille@90',13.8,-6.4),('tf_benne~0',19.3,-6.6),('bf_benne_jaune~90',24.6,-3),
 ('rp_table_parasol@0',-15,-1.2),('rp_table_parasol@40',-11.2,-.8),('rp_barbecue@90',-18.2,-1.6),('mo_poubelle@0',-8.9,-2.6),('rp_sacs_poubelle@20',22.4,-7.7),('vt_banc@270',-20.8,1.4),('bf_panneau~0',-9.5,6.8),('gu_guerite@0',4,5),('bf_projecteur@0',-22,6.4),
 ('vt_camionnette2~90',8.6,5),('break_bleu~90',11.5,5.2),('fourgon~90',14.4,5),('tv_citadine~270',17.3,5.2),('vt_camionnette~90',20.2,5),('bf_parpaings~0',12.2,-2.6),('nu_planches~0|bf_bois~0',16.8,-2.4)]+[('bf_palis_c@0',u,9.4) for u in(-24.4,-19.6,-14.8,8.6,13.4,18.2,23)]+[('rp_cone_grand@0',-4.8,8.4),('rp_cone_grand@0',2,8.4)],
'chantier depot':[('bf_buses_pile~90',-21,-8),('nu_tuyaux_pile~90|bf_buse~90',-17,-8.4),('pu_tuyaux~90',-13.2,-8.6),('ht_tuyaux~0',-7,-8.4),('br_tubes~0',.6,-8.6),('nu_tubes~0|br_tubes~0',7.6,-8.6),('br_ferraille_b~0',17.8,-7.4),
 ('bf_bois~0',-20.6,-1.6),('nu_briques@0|bf_briques29~0',-16.2,-1.6),('bf_parpaings~0',-12.6,-1.6),('bf_pierre~0',-8.8,-1.6),('pu_bobine~0',2.6,-2),('tf_bobine~0',5.4,-2),('bf_treillis~0',9,-2),('bf_dalles~0',14,-2),('bf_gros_sacs~0',18.6,-1.2),('nu_pave@0|bf_gros_sacs~90',21.6,-1.2),
 ('nu_bull_vieux~90|bf_bull~90',-20.8,7),('nu_telesc~90|rp_pelle~90',-16.4,6.6),('nu_rouleau~90|rp_tracteur~90',-12.4,7.4),('bf_bull~90',5.6,6.8),('bf_pelle~90',10,6.4),('rp_camion_fret~90',14.6,7),('br_camion_b~90',19,6.8),('nu_terre~90|gu_tertre@0',22.4,3),
 ('rp_futs~0',-3,6.4),('bf_projecteur@0',2.2,9),('dt_diable@0',-10.6,-4)]+[('bf_palis_c@180',-21+4.8*i,-12.4) for i in range(10)],
'stade parking en face':P0+P1+P2+[('cf_car~0',15.4,8),('cf_car2~0',15.8,4),('gf_snack_c@270|rp_hotdog@270',25.6,7.6),('rp_table_parasol@0',23,4.6),('gf_billetterie@270',26.4,3.4),('ht_lampe@90',-28,.4),('ht_lampe@270',28,-.6),('ht_lampe@90',9.8,9.4),('mo_s_p@270',4.9,-9.4),('mo_s_p@270',22.8,-9),('mo_poubelle@0',23.4,9),('rp_scooter@90',9.6,6.2),('rp_moto@90',10.8,2)]+[('gf_barriere~0',u,-10.4) for u in(-22,-14,-6,10,18)],
'stade parking est':P3+P4+[('gf_billetterie@90',24.4,7.6),('gf_billetterie@90',27,7.6),('gf_barriere~90',22,5.6),('ht_lampe@90',-27.2,-5),('ht_lampe@270',27.2,-5.6),('ht_lampe@90',-27.2,8.6),('mo_s_p@270',-22,-11.2),('mo_s_p@270',22,-11.2),('mo_poubelle@0',19.4,10.4),('vt_velos~0',-13,10.4),('mo_velos~0',-9.2,10.4),('rp_moto@90',-5.6,10.2),('rp_scooter@90',-4.4,10.2),('rp_hotdog@90',12.6,10)],
'port terminal':baies()+[('grue_tf_portique~90',4.9,0,dict(dessus=1)),('rp_camion_fret~0',12.4,.4),('pr_fenwick~90',-14,-.6),('tf_chariot~0',-9.4,1.6),('pr_remorque~0',-1,-14.9),('pr_remorque2~0',13,-14.9),('tf_bobine~0',-20.4,14.6),('tf_bobine~0',-18,14.9),('pr_bobines~0',3,14.9),('tf_caisse_g@0',-2.6,14.8),('tf_caisse_p@20',-1,14.6),('pr_lampe@90',-21.6,12),('tf_palette@0',-3,8.2),('rp_palette_bache@0',-20.6,.8),('gu_guerite@0',-21,-13.6)],
'tole parc a bobines':[('ht_bobines~0',-16.4,-8.2),('pr_bobines~0',-8.6,-8.2),('pu_bobine~0',-4.2,-8.2),('tf_bobine~0',-1.6,-8.2),('pu_bobine~0',.9,-8.2),('nu_tubes~0|br_tubes~0',6.8,-8.2),('ht_bobines~0',16,-8.2),('tf_conteneur_vert~0',9.2,-.8,dict(pile=['tf_conteneur_orange_b~0'])),('tf_conteneur_bleu~0',15.5,-.8,dict(pile=['tf_conteneur_creme~0'])),('pr_remorque2~0',4.4,7.6),('pr_remorque~0',16,4),('br_camion~0',-1,2.6),('pr_fenwick~90',-7.6,-3.6),('tf_chariot~0',-12.8,-4.4),('br_palettes~0',-19,-3),('tf_benne~90',-20,3.2),('gu_guerite@270',-15,7.4),('tf_caisse_g@0',-15.6,-2.6)],
'ecole parking':[('vt_bus2~0',8.9,-.9),('vt_abribus@270',8.4,2.),('break_bleu~0',-.9,-1.6),('tv_citadine~0',-6.5,-1.6),('vt_camionnette~0',-12.1,-1.5),('vt_velos~0',-2.6,1.8),('mo_velos~0',-6.4,1.7),('gm_banc@270',2.6,2.1),('mo_corbeille@0',4.4,2.2),('ht_lampe@270',-13.6,2.3),('mo_s_enfants@180',14.6,-2.2),('mo_s_p@180',-14.7,2.4)]}
