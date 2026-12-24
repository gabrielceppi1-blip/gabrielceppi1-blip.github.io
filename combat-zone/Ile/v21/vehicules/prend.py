"""Downloads models of the list files by their first letters, and makes a lighter copy (pictures 2048 at most)."""
import json,sys,urllib.request as U,os,struct,io
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
S={}
for f in os.listdir('.'):
    if f[0]=='l' and f.endswith('.json') and f[1].isdigit(): S.update(json.load(open(f)))
C=json.load(open('pris.json')) if os.path.exists('pris.json') else {}
def shrink(d,m):
    n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b=d[20+n+8:]; use={i['bufferView']:k for k,i in enumerate(j.get('images',[])) if 'bufferView' in i}; out=bytearray(); info=[]
    for k,v in enumerate(j['bufferViews']):
        x=b[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
        if k in use:
            i=Image.open(io.BytesIO(x)); s=i.size; 
            if i.mode=='P' or i.mode[0]=='I': i=i.convert('RGBA' if 'transparency' in i.info else 'RGB')
            if max(s)>m: i=i.resize((max(1,s[0]*m//max(s)),max(1,s[1]*m//max(s))),Image.LANCZOS)
            o=io.BytesIO(); a=i.mode=='RGBA' and i.getextrema()[3][0]<255
            if a: i.save(o,'PNG'); t='image/png'
            else: i.convert('RGB').save(o,'JPEG',quality=94); t='image/jpeg'
            x=o.getvalue(); j['images'][use[k]]['mimeType']=t; info.append((j['images'][use[k]].get('name','')[:26],s,a))
        while len(out)%4: out.append(0)
        v['byteOffset']=len(out); v['byteLength']=len(x); out+=x
    while len(out)%4: out.append(0)
    j['buffers']=[{'byteLength':len(out)}]; h=json.dumps(j).encode(); h+=b' '*(-len(h)%4)
    return struct.pack('<4sII',b'glTF',2,28+len(h)+len(out))+struct.pack('<I4s',len(h),b'JSON')+h+struct.pack('<I4s',len(out),b'BIN\0')+bytes(out),info,j
for a in sys.argv[1:]:
    p,m=(a.split(':')+['2048'])[:2]; u=next((u for u in S if u.startswith(p)),None)
    try:
        i=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}',timeout=40)); g=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}/download',timeout=40))['glb']['url']; d=U.urlopen(g,timeout=300).read(); d,inf,j=shrink(d,int(m)); open(f'dl/{u[:8]}.glb','wb').write(d)
        C[u]=dict(n=i['name'],by=i['user']['displayName'],un=i['user']['username'],lic=i['license']['label'],url=i['viewerUrl']); json.dump(C,open('pris.json','w'),indent=1)
        print('=',u[:8],i['name'],'|',i['license']['label'],round(len(d)/1e6,1),'Mo |',(i.get('description')or'')[:200].replace('\n',' ')); print('   mats',[x.get('name') for x in j.get('materials',[])][:14]); print('   img',inf[:12]); print('   mesh',len(j['meshes']),[x.get('name','')[:22] for x in j['nodes'] if 'mesh' in x][:40])
    except Exception as e: print('ERR',p,repr(e)[:200])
