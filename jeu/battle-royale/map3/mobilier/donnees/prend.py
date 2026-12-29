"""prend.py : les 12 modeles du chef (Sketchfab, CC Attribution) dans ../sk/<cle>/ ; auteurs dans ../sk/pris.json ; puis les affiches de la Bibliotheque du Congres dans ../affiches"""
import json,io,os,time,zipfile,sys,urllib.request as U,urllib.error as E
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';os.chdir(R)
L=dict(stop1='27a6775c51e44bfda8e1ac8725eb3e9e',panneau3='5d6e2672d73c44b3b0f7bf62e43fad55',borne1='f3eb47d02e2e4ab290e66752fa354b48',reverbere3='56f6dcb3865144cd84e049ca6a736fae',reverbere6='adeab5f156bf4f77b3732065e7abfe8e',horloge3='043dfbe13d8041289e277e175df2f279',cabine2='94fca8c5ac9f4974bd4a02e8f571f493',lettres4='d3efdb58cce44aa78446f8c620e49738',parcmetre2='d039718acc6842cc9ae40de0740716b4',velos1='597656d383f94bca8fa098905a126ee1',potelet4='286fbd6933c0411a9808db6cf815bbd3',journaux5='e4dd34bb4e384dee82d80889fa3742b9')
C=json.load(open('sk/pris.json')) if os.path.exists('sk/pris.json') else {}
def un(n,uid):
    if os.path.exists(f'sk/{n}/scene.gltf'): return 'deja'
    try:
        i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+uid,timeout=40));lic=i['license']['label']
        if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv','ShareAlike')): return 'LICENCE '+lic
        j=json.load(U.urlopen(f"https://api.sketchfab.com/v3/models/{uid}/download",timeout=40))['gltf']
        if j['size']>260e6: return 'TROP GROS %d Mo'%(j['size']/1e6)
        z=zipfile.ZipFile(io.BytesIO(U.urlopen(j['url'],timeout=300).read()));r=os.path.realpath(f'sk/{n}')
        for e in z.infolist():
            o=os.path.realpath(os.path.join(r,e.filename))
            if e.is_dir() or not o.startswith(r+os.sep) or not o.lower().endswith(('.gltf','.bin','.png','.jpg','.jpeg','.webp','.txt')): continue
            os.makedirs(os.path.dirname(o),exist_ok=True);open(o,'wb').write(z.read(e))
        C[n]=dict(nom=i['name'],auteur=i['user']['displayName'],licence=lic,lien=i['viewerUrl'],faces=i['faceCount'],texte=(i.get('description') or '')[:200]);return '%.0f Mo'%(j['size']/1e6)
    except E.HTTPError as e: return ('ATTENDRE '+str(e.headers.get('Retry-After') or 0)) if e.code==429 else 'RATE '+str(e)[:120]
    except Exception as e: return 'RATE '+str(e)[:120]
att=60
for n,u in L.items():
    for _ in range(8):
        r=un(n,u)
        if not r.startswith('ATTENDRE'): break
        d=max(int(r.split()[1]) if r.split()[1].isdigit() else 0,att);att=min(att*2,600);print(n,'attend',d,flush=True);time.sleep(d)
    print(n,r,flush=True);json.dump(C,open('sk/pris.json','w'),ensure_ascii=False,indent=1)
    if r!='deja': time.sleep(5)
for a in json.load(open('../campagne/affiches/retenues.json')):
    o='affiches/%02d.jpg'%a['n']
    if os.path.exists(o): continue
    try: open(o,'wb').write(U.urlopen(U.Request(a['image'],headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
    except Exception as e: print('affiche',a['n'],str(e)[:80],flush=True)
    time.sleep(1.5)
print('FINI',len(os.listdir('affiches')),'affiches')
