import json,glob,os,sys
R0=json.load(open('../../nuit/collisions/retailles.json'))
for n in ['entrepot_fs_couloir_o','entrepot_ml_tunnel','gm_plat','pp_camion','id_sousmarin_echoue','entrepot_ml_manoir']:
    for d in ['base','essai','../../final/etat']:
        for f in glob.glob(d+'/pret/*.json'):
            j=json.load(open(f)) if os.path.getsize(f)<3e7 and 'm2_carte' not in f and 'm2_jeu' not in f else {}
            if isinstance(j,dict) and n in j.get('assets',{}):
                a=j['assets'][n];print(n,d[-5:],os.path.basename(f),'col',a.get('col'),'av',a.get('col_avant'),a.get('taille')==R0[n].get('taille') if n in R0 else None)
    print(' RT n0',R0.get(n,{}).get('n0'),json.load(open('base/pret/m2_paquets.json')).get(n))
