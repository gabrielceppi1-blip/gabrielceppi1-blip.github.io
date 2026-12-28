"""prend_libres.py : telecharge les modeles choisis par le chef (Sketchfab, CC0 / CC Attribution) dans sk/<nom>/scene.gltf ; auteurs et licences dans pris.json (a recopier dans CREDITS)."""
import json,io,os,time,zipfile,urllib.request as U,urllib.error as E
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('sk',exist_ok=True)
T=json.load(open('choix_transport.json'));V=json.load(open('choix_navires.json'))
L=[('navire_c',V['porte'][3]),('navire_v',V['vraquier'][0]),('navire_l',V['porte'][1]),('station_e',T['station'][1]),('station_p',T['station'][0]),('loco_j',T['loco'][3]),('loco_r',T['loco'][1]),('wagon_c',T['wagon'][2]),('wagon_t',T['wagon'][3]),('wagon_b',T['wagon'][1]),('wagon_k',T['station'][2]),('rail_a',T['rails'][0]),('rail_b',V['voie'][4]),('portique_a',V['portiq'][0]),('portique_b',V['portiq'][1]),('vedette_p',T['vedette'][5]),('gonflable',T['vedette'][0]),('velo_a',T['velo'][0]),('conteneur_r',T['conteneurs'][2]),('helico_k',T['helico'][2])]
C=json.load(open('pris.json')) if os.path.exists('pris.json') else {}
def un(q):
    n,m=q
    if os.path.exists(f'sk/{n}/scene.gltf'): return n,'deja'
    try:
        i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+m['uid'],timeout=40));lic=i['license']['label']
        if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv','ShareAlike')): return n,'LICENCE '+lic
        j=json.load(U.urlopen(f"https://api.sketchfab.com/v3/models/{m['uid']}/download",timeout=40))['gltf']
        if j['size']>260e6: return n,'TROP GROS %d Mo'%(j['size']/1e6)
        z=zipfile.ZipFile(io.BytesIO(U.urlopen(j['url'],timeout=300).read()));r=os.path.realpath(f'sk/{n}')
        for e in z.infolist():
            o=os.path.realpath(os.path.join(r,e.filename))
            if e.is_dir() or not o.startswith(r+os.sep) or not o.lower().endswith(('.gltf','.bin','.png','.jpg','.jpeg','.webp','.txt')): continue
            os.makedirs(os.path.dirname(o),exist_ok=True);open(o,'wb').write(z.read(e))
        C[n]=dict(nom=i['name'],auteur=i['user']['displayName'],licence=lic,lien=i['viewerUrl'],faces=i['faceCount'],tags=[t['name'] for t in i.get('tags',[])][:12],texte=(i.get('description') or '')[:400]);return n,'%.0f Mo'%(j['size']/1e6)
    except E.HTTPError as e: return n,('ATTENDRE '+str(e.headers.get('Retry-After') or 0)) if e.code==429 else 'RATE '+str(e)[:120]
    except Exception as e: return n,'RATE '+str(e)[:120]
# un seul a la fois, 6 s entre deux ; quand le site dit d'attendre (429), on attend ce qu'il demande, sinon 2 puis 4, 8, 15 min
import sys
for essai in range(9):          # une demande toutes les 40 minutes tant que le site dit non, pas plus
    for q in L:
        n,r=un(q);print(time.strftime('%H:%M'),n,r,flush=True);json.dump(C,open('pris.json','w'),ensure_ascii=False,indent=1)
        if r.startswith('ATTENDRE'): break
        if r!='deja': time.sleep(8)
    else: print('FINI');break
    time.sleep(2400)
