"""prend.py : les 12 modeles du chef (Sketchfab, CC Attribution) dans ../sk/<cle>/ ; auteurs dans ../sk/pris.json ; puis les affiches de la Bibliotheque du Congres dans ../affiches"""
import re,json,io,os,time,zipfile,sys,urllib.request as U,urllib.error as E
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';os.chdir(R)
W=[l.split() for l in open('donnees/voulus.txt') if l.strip()];J=json.load(open('essai/ch/choix_dt.json'));L={k:J[re.match('[a-z]+',v)[0]][int(re.search('[0-9]+',v)[0])-1]['uid'] for k,v in W}
C=json.load(open('sk/pris.json')) if os.path.exists('sk/pris.json') else {}
def un(n,uid):
    if os.path.exists(f'sk/{n}/scene.gltf'): return 'deja'
    try:
        i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+uid,timeout=40));lic=i['license']['label']
        if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv','ShareAlike')): return 'LICENCE '+lic
        j=json.load(U.urlopen(f"https://api.sketchfab.com/v3/models/{uid}/download",timeout=40))['gltf']
        if j['size']>90e6: return 'TROP GROS %d Mo'%(j['size']/1e6)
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
