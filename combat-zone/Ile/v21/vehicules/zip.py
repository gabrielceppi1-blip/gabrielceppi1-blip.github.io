"""The full pictures (gltf archive) of some models, each in its own new folder: zip.py prefix…"""
import json,sys,urllib.request as U,os,zipfile,io
P=json.load(open('pris.json'))
for p in sys.argv[1:]:
    u=next(u for u in P if u.startswith(p)); d='full/'+p; os.makedirs(d,exist_ok=False)
    j=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}/download',timeout=40)); print(p,{k:v['size'] for k,v in j.items()},flush=True)
    b=U.urlopen(j['gltf']['url'],timeout=600).read(); z=zipfile.ZipFile(io.BytesIO(b))
    for i in z.infolist():
        n=i.filename
        if n.endswith('/') or '..' in n or n.startswith('/'): continue
        q=os.path.join(d,n); os.makedirs(os.path.dirname(q),exist_ok=True); open(q,'wb').write(z.read(i)); print('  ',n,i.file_size,flush=True)
