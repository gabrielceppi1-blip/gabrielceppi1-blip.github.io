"""prend.py : telecharge les modeles choisis (Sketchfab, CC Attribution) et les 24 affiches (Bibliotheque du Congres), images reduites a 1024 tout de suite."""
import json,io,os,re,time,zipfile,urllib.request as U,urllib.error as E
from PIL import Image
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';os.chdir(D)
C=json.load(open('sk/pris.json')) if os.path.exists('sk/pris.json') else {}
M=[(a,b) for a,b in re.findall(r'^\| (\w+) \|.*?\| ([0-9a-f]{32}) \|',open('MISSION.md',encoding='utf8').read(),re.M)]
def un(n,u):
    if os.path.exists(f'sk/{n}/scene.gltf'): return 'deja'
    i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+u,timeout=40));lic=i['license']['label']
    if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv','ShareAlike')): return 'LICENCE '+lic
    j=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}/download',timeout=40))['gltf']
    if j['size']>150e6: return 'TROP GROS %d Mo'%(j['size']/1e6)
    z=zipfile.ZipFile(io.BytesIO(U.urlopen(j['url'],timeout=300).read()));r=os.path.realpath(f'sk/{n}')
    for e in z.infolist():
        o=os.path.realpath(os.path.join(r,e.filename))
        if e.is_dir() or not o.startswith(r+os.sep) or not o.lower().endswith(('.gltf','.bin','.png','.jpg','.jpeg','.webp','.txt')): continue
        os.makedirs(os.path.dirname(o),exist_ok=True);b=z.read(e)
        if o.lower().endswith(('.png','.jpg','.jpeg')):
            im=Image.open(io.BytesIO(b))
            if max(im.size)>1024: im.thumbnail((1024,1024));f=io.BytesIO();im.save(f,'PNG' if o.lower().endswith('.png') else 'JPEG',quality=92);b=f.getvalue()
        open(o,'wb').write(b)
    C[n]=dict(nom=i['name'],auteur=i['user']['displayName'],licence=lic,lien=i['viewerUrl'],faces=i['faceCount']);return '%.0f Mo'%(j['size']/1e6)
for n,u in M:
    for _ in range(5):
        try: r=un(n,u);break
        except E.HTTPError as e:
            r='RATE '+str(e)[:90]
            if e.code!=429: break
            time.sleep(min(600,int(e.headers.get('Retry-After') or 60)))
        except Exception as e: r='RATE '+str(e)[:90];time.sleep(5)
    print(n,r,flush=True);json.dump(C,open('sk/pris.json','w'),ensure_ascii=False,indent=1)
    if r!='deja': time.sleep(5)
for a in json.load(open('affiches/retenues.json')):
    o='affiches/brut/%02d.jpg'%a['n']
    if os.path.exists(o): continue
    try: b=U.urlopen(U.Request(a['image'],headers={'User-Agent':'Mozilla/5.0 (image fetch)'}),timeout=60).read();open(o,'wb').write(b);r=Image.open(o).size
    except Exception as e: r='RATE '+str(e)[:90]
    print('affiche',a['n'],r,flush=True);time.sleep(2.5)
print('FINI')
