"""photos CC0 de Poly Haven (mat/) et modeles CC Attribution de Sketchfab (sk/) du chantier"""
import json,os,subprocess,zipfile,io,urllib.request as U
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/';os.chdir(D+'mat')
L=dict(bfply='plywood',bfbloc='concrete_block_wall',bfargile='clay_block_wall',bfterre='excavated_soil_wall',bfsable='gravelly_sand',bfgravier='gravel_floor_02',bfboue='brown_mud_dry')
for k,a in L.items():
    try:
        J=json.loads(subprocess.run(['curl','-s','-m','40','https://api.polyhaven.com/files/'+a],capture_output=True).stdout);kk={q.lower():q for q in J};d=next(kk[q] for q in('diffuse','diff','col_1','col','col_01') if q in kk)
        W=dict(col=J[d],nor=J.get('nor_gl') or J.get('Nor_gl') or J.get('nor_dx'),arm=J.get('arm') or J.get('ARM'),disp=J.get('Displacement'))
        for s,v in W.items():
            if not v: print(k,'sans',s);continue
            f=v['2k'].get('jpg') or v['2k'].get('png');fn=f'{k}_{s}.jpg'
            if not os.path.exists(fn): subprocess.run(['curl','-s','-m','90','-o',fn,f['url']])
        print(k,a,Image.open(f'{k}_col.jpg').size,Image.open(f'{k}_col.jpg').resize((1,1)).getpixel((0,0)),flush=True)
    except Exception as e: print(k,a,'RATE',e,flush=True)
M=dict(pelle='84cd8adb9d104010b10f3fa89e5f6a70',pelle_roues='3ed31d7a62204f758d7c8bbf519ac4e5',bull='a4e3c92df5a6433e91f50d9e73d4d784',chargeuse='3ee4f4ffb57e4a66a968dd3491e48711',benne_jaune='48c77f54fa4d4b8c97749532a9d0fb52',benne_verte='bdd68dcc73be430dbffff61017c95fb8',toupie='8d1d88a5955f4e7da13562bb7bec146f',grue_mobile='8c343b1ce4724631b4623e9ef7778163',betonniere='feb675a8779a45bba90071334e25d9e5',grue='49851dc7a51b43bda6aea06856c26a85',rouleau='744cd75cc35444c6bd7015b6a9db3e6f')
os.chdir(D+'sk');C=json.load(open('pris.json')) if os.path.exists('pris.json') else {}
for p,u in M.items():
    if os.path.exists(p+'/scene.gltf'): continue
    try:
        i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+u,timeout=40));j=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}/download',timeout=40));os.makedirs(p,exist_ok=True)
        b=U.urlopen(j['gltf']['url'],timeout=300).read();z=zipfile.ZipFile(io.BytesIO(b));C[p]=dict(n=i['name'],by=i['user']['displayName'],lic=i['license']['label'],url=i['viewerUrl']);json.dump(C,open('pris.json','w'),indent=1)
        for q in z.infolist():
            n=q.filename
            if n.endswith('/') or '..' in n or n.startswith('/'): continue
            o=os.path.join(p,n);os.makedirs(os.path.dirname(o),exist_ok=True);open(o,'wb').write(z.read(q))
        g=json.load(open(p+'/scene.gltf'));print('=',p,i['name'],round(len(b)/1e6,1),'Mo',len(g['materials']),'mat',len(g.get('images',[])),'im',[n.get('name','')[:18] for n in g['nodes'] if 'mesh' in n][:14],flush=True)
    except Exception as e: print(p,'RATE',str(e)[:200],flush=True)
print('FINI')
