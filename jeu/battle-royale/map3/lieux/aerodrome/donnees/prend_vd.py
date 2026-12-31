"""prend_vd.py : telecharge les modeles de VENT-DEBOUT (CC0 / CC Attribution seulement) -> ../libres/sk/<nom>, auteurs dans ../libres/pris.json"""
import json,io,os,time,zipfile,urllib.request as U,urllib.error as E
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/libres/';H=json.load(open(D+'../essai/helijah.json'));J={}
for p in('avions','avions2'):
    for l in json.load(open(D+'../essai/choix_%s.json'%p)).values():
        for o in l: J[o['nom']]=o['uid']
h=lambda n:next(u for u,r in H.items() if r[0].startswith(n))
L=dict(n262=h('Nord-Aviation N262'),stampe=h('Stampe S.V.4'),rapide=h('de Havilland DH.89'),pa28=h('Piper Pa 28'),pa18=h('Piper Pa 18'),alouette=h('SNCASE SE.3130 Alouette II'),zil=J['Zil 131 AC 40'],bagages=J['Airport Luggage Cart'],whirlwind=h('Westland Whirlwind'))
C=json.load(open(D+'pris.json')) if os.path.exists(D+'pris.json') else {}
for n,u in L.items():
    for t in range(5):
        if os.path.exists(D+f'sk/{n}/scene.gltf'): break
        try:
            i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+u,timeout=40));lic=i['license']['label']
            if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv','ShareAlike')): print(n,'LICENCE',lic);break
            j=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}/download',timeout=40))['gltf']
            z=zipfile.ZipFile(io.BytesIO(U.urlopen(j['url'],timeout=300).read()));r=os.path.realpath(D+'sk/'+n)
            for e in z.infolist():
                o=os.path.realpath(os.path.join(r,e.filename))
                if e.is_dir() or not o.startswith(r+os.sep) or not o.lower().endswith(('.gltf','.bin','.png','.jpg','.jpeg','.webp','.txt')): continue
                os.makedirs(os.path.dirname(o),exist_ok=True);open(o,'wb').write(z.read(e))
            C[n]=dict(nom=i['name'],auteur=i['user']['displayName'],licence=lic,lien=i['viewerUrl'],faces=i['faceCount'],texte=(i.get('description') or '')[:300]);json.dump(C,open(D+'pris.json','w'),ensure_ascii=False,indent=1);print(n,'%.0f Mo'%(j['size']/1e6),lic,flush=True);time.sleep(6);break
        except E.HTTPError as e: print(n,e.code,e.headers.get('Retry-After'),flush=True);time.sleep(int(e.headers.get('Retry-After') or 90) if e.code==429 else 5)
print('FINI')
