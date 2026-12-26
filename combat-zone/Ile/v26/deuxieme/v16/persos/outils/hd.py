import json,urllib.request as U,zipfile,io,sys
uid,out=sys.argv[1:3]; j=json.load(U.urlopen(U.Request(f'https://api.sketchfab.com/v3/models/{uid}/download',headers={'User-Agent':'Mozilla/5.0'}),timeout=40)); b=U.urlopen(U.Request(j['gltf']['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=280).read(); z=zipfile.ZipFile(io.BytesIO(b))
for n in z.namelist():
    if n.lower().endswith(('.png','.jpg','.jpeg')): d=z.read(n); open(out+'/'+n.split('/')[-1],'wb').write(d); print(n,len(d)//1000,'ko')
