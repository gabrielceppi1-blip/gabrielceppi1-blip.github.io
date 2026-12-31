"""prend_gu.py : telecharge les modeles choisis (Sketchfab, CC0 / CC Attribution), chacun dans son dossier vide sk/<nom>, images reduites a 1024. python3 -I prend_gu.py"""
import json,io,os,time,zipfile,urllib.request as U,urllib.error as E
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/';ch=lambda p:json.load(open(D+'essai/choix_%s.json'%p));A,B=ch('gu'),ch('gb')
M=dict(avion=B['avion4'][2],avion_b=A['avion'][0],tentemed=B['medic'][2],guerite=A['guerite'][0],sacs_l=B['sacs'][4],sacs_c=B['sacs'][2],caisse_m=A['munition'][1],caisse_v=A['caisse'][2],caisse_f=A['caisse'][1],baches=A['caisse'][0],para=A['para'][0],largage=B['parac'][5],radio=A['radio'][4],antenne=A['antenne'][0],helico=A['helico'][5],char=B['tank4'][0],valise_a=A['valise'][5],valise_b=A['valise'][1],valise_c=A['valise'][2],jerry=A['jerry'][3],groupe=B['genera'][2],secours=B['aide'][3])
C=json.load(open(D+'sk/pris.json')) if os.path.exists(D+'sk/pris.json') else {}
def un(n,u):
    r=os.path.realpath(D+'sk/'+n)
    if os.path.exists(r+'/scene.gltf'): return 'deja'
    i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+u,timeout=40));lic=i['license']['label']
    if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv','ShareAlike')): return 'LICENCE '+lic
    j=json.load(U.urlopen(f'https://api.sketchfab.com/v3/models/{u}/download',timeout=40))['gltf']
    if j['size']>260e6: return 'TROP GROS %d Mo'%(j['size']/1e6)
    z=zipfile.ZipFile(io.BytesIO(U.urlopen(j['url'],timeout=300).read()));os.makedirs(r,exist_ok=True)
    for e in z.infolist():
        o=os.path.realpath(os.path.join(r,e.filename))
        if e.is_dir() or not o.startswith(r+os.sep) or not o.lower().endswith(('.gltf','.bin','.png','.jpg','.jpeg','.webp','.txt')): continue
        os.makedirs(os.path.dirname(o),exist_ok=True);b=z.read(e)
        if o.lower().endswith(('.png','.jpg','.jpeg')):
            im=Image.open(io.BytesIO(b))
            if max(im.size)>1024: im.thumbnail((1024,1024));f=io.BytesIO();im.save(f,'PNG' if o.lower().endswith('.png') else 'JPEG',quality=92);b=f.getvalue()
        open(o,'wb').write(b)
    C[n]=dict(nom=i['name'],auteur=i['user']['displayName'],licence=lic,lien=i['viewerUrl'],faces=i['faceCount'],tags=[t['name'] for t in i.get('tags',[])][:9],texte=(i.get('description') or '')[:260]);return '%.0f Mo'%(j['size']/1e6)
for n,m in M.items():
    for _ in range(5):
        try: r=un(n,m['uid']);break
        except E.HTTPError as e:
            r='RATE '+str(e)[:90]
            if e.code!=429: break
            time.sleep(min(600,int(e.headers.get('Retry-After') or 60)))
        except Exception as e: r='RATE '+str(e)[:90];time.sleep(5)
    print(n,r,flush=True);json.dump(C,open(D+'sk/pris.json','w'),ensure_ascii=False,indent=1)
    if r!='deja': time.sleep(4)
print('FINI')
