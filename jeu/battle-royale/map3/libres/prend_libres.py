"""prend_libres.py : telecharge les modeles choisis par le chef (Sketchfab, CC0 / CC Attribution) dans sk/<nom>/scene.gltf ; auteurs et licences dans pris.json (a recopier dans CREDITS)."""
import json,io,os,zipfile,urllib.request as U,concurrent.futures as F
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('sk',exist_ok=True)
CH=dict(vehicules=dict(bus=[0],car=[2],voiture=[1,2,3,4],camionnette=[0,1,2],depanneuse=[0],pickup=[4],chariot=[4],tracteur=[2],semi=[3]),
 rue=dict(bateau=[2],chalutier=[1,3],barque=[1,2,3],abribus=[1,2],banc=[0,1,2,5],poubelle=[1],pompe=[3,5],distributeur=[5],foodtruck=[0,2,4],lampadaire=[3]),
 dedans=dict(canape=[1,3,5],fauteuil=[0,5],tablechaises=[2,3],bureau=[0,1,3],chaisebureau=[3],biblio=[2,3,4],lithopital=[1,3,4,5],rayon=[0],frigo=[0,1],comptoir=[0,1,2,3],piano=[2,3]),
 dehors=dict(tablepique=[1,2,3],fontaine=[1,4],etal=[2,3],jardiniere=[0,2],epave=[0,1,3,4,5],conteneur=[0,1,4,5],palette=[0,1],generateur=[0,5]))
L=[]
for p,d in CH.items():
    J=json.load(open(f'choix_{p}.json'))
    for k,I in d.items(): L+=[(k+str(i+1),J[k][i]) for i in I if i<len(J[k])]
C=json.load(open('pris.json')) if os.path.exists('pris.json') else {}
def un(q):
    n,m=q
    if os.path.exists(f'sk/{n}/scene.gltf'): return n,'deja'
    try:
        i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+m['uid'],timeout=40));lic=i['license']['label']
        if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv')): return n,'LICENCE '+lic
        j=json.load(U.urlopen(f"https://api.sketchfab.com/v3/models/{m['uid']}/download",timeout=40))['gltf']
        if j['size']>95e6: return n,'TROP GROS %d Mo'%(j['size']/1e6)
        z=zipfile.ZipFile(io.BytesIO(U.urlopen(j['url'],timeout=300).read()));r=os.path.realpath(f'sk/{n}')
        for e in z.infolist():
            o=os.path.realpath(os.path.join(r,e.filename))
            if e.is_dir() or not o.startswith(r+os.sep) or not o.lower().endswith(('.gltf','.bin','.png','.jpg','.jpeg','.webp','.txt')): continue
            os.makedirs(os.path.dirname(o),exist_ok=True);open(o,'wb').write(z.read(e))
        C[n]=dict(nom=i['name'],auteur=i['user']['displayName'],licence=lic,lien=i['viewerUrl'],faces=i['faceCount'],tags=[t['name'] for t in i.get('tags',[])][:12],texte=(i.get('description') or '')[:400]);return n,'%.0f Mo'%(j['size']/1e6)
    except Exception as e: return n,'RATE '+str(e)[:120]
with F.ThreadPoolExecutor(4) as x:
    for n,r in x.map(un,L): print(n,r,flush=True);json.dump(C,open('pris.json','w'),ensure_ascii=False,indent=1)
print('FINI',len(C),'modeles')
