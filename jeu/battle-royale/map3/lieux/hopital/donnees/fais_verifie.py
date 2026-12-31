"""fais_verifie.py : ecrit verifie_sf.py a partir de celui de VERTIGE (memes calculs, grille plus petite, nos objets)"""
import noms,re
t=noms.lire('verifie_vt.py')
def r(a,b,n=1):
    global t
    assert a in t,a[:60];t=t.replace(a,b,n)
r("U0,V0,Z0=-128.,-104.,-6.;NU,NV,NZ=1024,832,166","U0,V0,Z0=-92.,-74.,-7.5;NU,NV,NZ=768,608,138")
r("D+'pret/vt_kit'","D+'../vertige/pret/vt_kit',D+'pret/sf_kit'");r("(*PB.BAT,'pont')","(*PB.BAT,'pont','tunnel')")
r("cel(-36,0,0)[0],cel(-14,0,0)[0]","cel(-10,0,0)[0],cel(6,0,0)[0]");r("cel(0,-6,0)[1],cel(0,16,0)[1]","cel(0,-22,0)[1],cel(0,-7,0)[1]");r("cel(-28,0,0)[0]","cel(-3,0,0)[0]");r("cel(0,10,0)[1]","cel(0,-16,0)[1]")
t=re.sub(r"ESC=dict\(proue.*?\)\);v0","ESC=dict(coeur=(-5.6,2.4),aile_a=(-1,0));v0".replace(",aile_a=(-1,0)","")+"",t) if 0 else re.sub(r"ESC=dict\(proue=.*?parking=\(-17\.,-9\.9\)\)","ESC=dict(coeur=(-5.6,2.4))",t)
t=re.sub(r"PETIT=\[.*?\]","PETIT=['vt_bac','vt_banc','sf_totem','vt_poubelles','vt_velos','vt_bac','sf_colonne2','vt_terrasse','vt_banc','sf_haut','vt_bac','sf_colonne','vt_poubelles','sf_totem']",t,count=1)
t=re.sub(r"HAUT=\[.*?\]","HAUT=['sf_haut','sf_claustra','vt_haie2','sf_chantier','sf_colonne','sf_mur2b','sf_claustra2','sf_chantier2','sf_totem','sf_mur2']",t,count=1)
t=t.replace("dict(proue=2,barre=2,gradins=2,angle=2,hotel=2)","dict(coeur=2,aile_b=2,aile_c=2,ecole=2,maternite=2)")
r('<24**2','<19**2')
t=re.sub(r'(proche\(vu,\*X\[a\],)(\d+)',lambda m:m.group(1)+'260',t)
r('for c in X[a]),80)','for c in X[a]),260)')
r('dr_(q[1],q[2])>4.8]','(dr_(q[1],q[2])>4.8 or q[0].startswith(("sf_clos","sf_portail")))]')
# RIEN DE SEME (ordre du joueur, 28 dec.) : ni ecrans, ni abris, ni fourres poses par calcul
r('for passe in range(13):','for passe in range(0):');r('for k in range(160):','for k in range(0):');r('for passe in range(30,36):','for passe in range(0):')
t=t.rstrip('\n')+"""
    zo=[q[3] if q[3] is not None else sol(q[1],q[2],H) for q in garde+clo+aj];json.dump([round(float(z),3) for z in zo],open(D+'donnees/zo.json','w'))
"""
open('verifie_sf.py','w').write(t);compile(t,'v','exec');print('ok',len(t))
