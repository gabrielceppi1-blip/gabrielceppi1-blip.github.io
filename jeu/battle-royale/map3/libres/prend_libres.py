"""prend_libres.py : telecharge les modeles choisis par le chef (Sketchfab, CC0 / CC Attribution) dans sk/<nom>/scene.gltf ; auteurs et licences dans pris.json (a recopier dans CREDITS)."""
import json,io,os,time,zipfile,urllib.request as U,urllib.error as E
os.chdir(os.path.dirname(os.path.abspath(__file__)));os.makedirs('sk',exist_ok=True)
CH=dict(vehicules=dict(bus=[0],car=[2],voiture=[1,2,3,4],camionnette=[0,1,2],depanneuse=[0],pickup=[4],chariot=[4],tracteur=[2],semi=[3]),
 rue=dict(bateau=[2],chalutier=[1,3],barque=[1,2,3],abribus=[1,2],banc=[0,1,2,5],poubelle=[1],pompe=[3,5],distributeur=[5],foodtruck=[0,2,4],lampadaire=[3]),
 dedans=dict(canape=[1,3,5],fauteuil=[0,5],tablechaises=[2,3],bureau=[0,1,3],chaisebureau=[3],biblio=[2,3,4],lithopital=[1,3,4,5],rayon=[0],frigo=[0,1],comptoir=[0,1,2,3],piano=[2,3]),
 dehors=dict(tablepique=[1,2,3],fontaine=[1,4],etal=[2,3],jardiniere=[0,2],epave=[0,1,3,4,5],conteneur=[0,1,4,5],palette=[0,1],generateur=[0,5]))
# 28 dec., 13 h 45, ordre du joueur « ecarte rien du tout » : tout le reste d'utilisable, vraies marques comprises (logos a effacer). Ne restent dehors que les copies sorties d'un autre jeu ou d'un film et ce qui n'est pas l'objet cherche.
C2=dict(vehicules=dict(bus=[1,2,3,4,5],car=[0,1,4],voiture=[0,5],camionnette=[3,4,5],pickup=[0,1,2,3,5],camion=[0,1],semi=[0,2,4,5],citerne=[0,1,2,3,4],ambulance=[0,1,3,4,5],depanneuse=[1],chariot=[0,1,2,3,5],tracteur=[0,1,3,4,5]),
 rue=dict(bateau=[1,3,4,5],chalutier=[0,4],barque=[0,4,5],abribus=[0,3,4,5],banc=[3,4],poubelle=[0,3,4,5],kiosque=[0],lampadaire=[1,2,4,5],pompe=[0,1,2,4],distributeur=[0,1,2,3,4],foodtruck=[1,3,5]),
 dedans=dict(canape=[0,2,4],fauteuil=[1,3,4],tablechaises=[0,1,4,5],bureau=[4,5],chaisebureau=[0,1,2,4,5],biblio=[1,5],lithopital=[0,2],rayon=[1,2],frigo=[4],comptoir=[4],piano=[1],cuisine=[0,1,2,3]),
 dehors=dict(tablepique=[0,4,5],fontaine=[0,2,3],statue=[0,2,4],etal=[1,4,5],jardiniere=[3,4],buisson=[0,1,3,4,5],epave=[2],conteneur=[2,3],generateur=[1,2,3,4]))
# 28 dec., 14 h : vrais immeubles, ruines et decors de guerre, en premier (ordre du joueur : nos immeubles font petit et pas guerre). ruine6 = vraie ecole bombardee en Ukraine : on ne la met pas dans un jeu.
C3=dict(immeubles=dict(immeuble=[3,4],eu=[0,1,2,3,5],sov=[3,4,5],facade=[0,1,2,3],abime=[0,4,5],ruine=[0,1,2,3,4],ville=[4,5],usine=[0,1,4,5],maison=[1,2,4,5],modul=[1,3,5],guerre=[0,1],barrage=[0,1]))
L=[]
for p,d in list(C3.items())+list(CH.items())+list(C2.items()):
    J=json.load(open(f'choix_{p}.json'))
    for k,I in d.items(): L+=[(k+str(i+1),J[k][i]) for i in I if i<len(J[k])]
C=json.load(open('pris.json')) if os.path.exists('pris.json') else {}
def un(q):
    n,m=q
    if os.path.exists(f'sk/{n}/scene.gltf'): return n,'deja'
    try:
        i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+m['uid'],timeout=40));lic=i['license']['label']
        if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv','ShareAlike')): return n,'LICENCE '+lic
        j=json.load(U.urlopen(f"https://api.sketchfab.com/v3/models/{m['uid']}/download",timeout=40))['gltf']
        if j['size']>260e6: return n,'TROP GROS %d Mo'%(j['size']/1e6)
        z=zipfile.ZipFile(io.BytesIO(U.urlopen(j['url'],timeout=300).read()));r=os.path.realpath(f'sk/{n}')
        for e in z.infolist():
            o=os.path.realpath(os.path.join(r,e.filename))
            if e.is_dir() or not o.startswith(r+os.sep) or not o.lower().endswith(('.gltf','.bin','.png','.jpg','.jpeg','.webp','.txt')): continue
            os.makedirs(os.path.dirname(o),exist_ok=True);open(o,'wb').write(z.read(e))
        C[n]=dict(nom=i['name'],auteur=i['user']['displayName'],licence=lic,lien=i['viewerUrl'],faces=i['faceCount'],tags=[t['name'] for t in i.get('tags',[])][:12],texte=(i.get('description') or '')[:400]);return n,'%.0f Mo'%(j['size']/1e6)
    except E.HTTPError as e: return n,('ATTENDRE '+str(e.headers.get('Retry-After') or 0)) if e.code==429 else 'RATE '+str(e)[:120]
    except Exception as e: return n,'RATE '+str(e)[:120]
# un seul a la fois, 6 s entre deux ; quand le site dit d'attendre (429), on attend ce qu'il demande, sinon 2 puis 4, 8, 15 min
att=120
for q in L:
    for _ in range(8):
        n,r=un(q)
        if not r.startswith('ATTENDRE'): break
        d=int(r.split()[1]) if r.split()[1].isdigit() else 0;d=max(d,att);att=min(att*2,900);print(n,'attend',d,'s',flush=True);time.sleep(d)
    else: r='RATE limite'
    if r.endswith(' Mo') and not r.startswith('TROP'): att=120
    print(n,r,flush=True);json.dump(C,open('pris.json','w'),ensure_ascii=False,indent=1)
    if r!='deja': time.sleep(6)
print('FINI',len(C),'modeles sur',len(L))
