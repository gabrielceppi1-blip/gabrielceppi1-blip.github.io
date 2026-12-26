"""Full files (gltf archive) of models, each in its own new folder: zip.py list.json prefix…"""
import json,sys,urllib.request as U,os,zipfile,io
P=json.load(open(sys.argv[1]));C=json.load(open('pris.json')) if os.path.exists('pris.json') else {}
for p in sys.argv[2:]:
    u=next(u for u in P if u.startswith(p)); d='full/'+p
    if os.path.exists(d): continue
    i=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}',timeout=40)); j=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}/download',timeout=40)); os.makedirs(d)
    b=U.urlopen(j['gltf']['url'],timeout=300).read(); z=zipfile.ZipFile(io.BytesIO(b)); C[u]=dict(n=i['name'],by=i['user']['displayName'],un=i['user']['username'],lic=i['license']['label'],url=i['viewerUrl']); json.dump(C,open('pris.json','w'),indent=1)
    for q in z.infolist():
        n=q.filename
        if n.endswith('/') or '..' in n or n.startswith('/'): continue
        o=os.path.join(d,n); os.makedirs(os.path.dirname(o),exist_ok=True); open(o,'wb').write(z.read(q))
    g=json.load(open(d+'/scene.gltf')); from PIL import Image
    print('=',p,i['name'],round(len(b)/1e6,1),'Mo |',[m.get('name') for m in g['materials']],'|',[(os.path.basename(x['uri']),Image.open(d+'/'+x['uri']).size) for x in g.get('images',[])],'| nodes',[n.get('name','')[:30] for n in g['nodes'] if 'mesh' in n][:40],flush=True)
