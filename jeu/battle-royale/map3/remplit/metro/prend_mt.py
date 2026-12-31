"""prend_nu.py "cle=feuille:familleN" … : telecharge le choix de essai/f_<feuille>.json dans sk/<cle>/ ; auteurs dans sk/pris.json. Relancable."""
import json,io,os,time,zipfile,sys,urllib.request as U,urllib.error as E,re
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles2/';S='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/metro/essai/sk/';pj=S+'pris.json';C=json.load(open(pj)) if os.path.exists(pj) else {}
def un(n,uid):
    if os.path.exists(S+n+'/scene.gltf'): return 'deja'
    try:
        i=json.load(U.urlopen('https://api.sketchfab.com/v3/models/'+uid,timeout=40));lic=i['license']['label']
        if not any(k in lic for k in('CC Attribution','CC0')) or any(k in lic for k in('NonCommercial','NoDeriv','ShareAlike')): return 'LICENCE '+lic
        j=json.load(U.urlopen(f"https://api.sketchfab.com/v3/models/{uid}/download",timeout=40))['gltf']
        if j['size']>200e6: return 'TROP GROS %d Mo'%(j['size']/1e6)
        z=zipfile.ZipFile(io.BytesIO(U.urlopen(j['url'],timeout=300).read()));r=os.path.realpath(S+n)
        for e in z.infolist():
            o=os.path.realpath(os.path.join(r,e.filename))
            if e.is_dir() or not o.startswith(r+os.sep) or not o.lower().endswith(('.gltf','.bin','.png','.jpg','.jpeg','.webp','.txt')): continue
            os.makedirs(os.path.dirname(o),exist_ok=True);open(o,'wb').write(z.read(e))
        C[n]=dict(nom=i['name'],auteur=i['user']['displayName'],licence=lic,lien=i['viewerUrl'],faces=i['faceCount'],texte=re.sub(r'\s+',' ',(i.get('description') or ''))[:260],tags=[t['name'] for t in i.get('tags',[])][:12]);return '%.0f Mo'%(j['size']/1e6)
    except E.HTTPError as e: return ('ATTENDRE '+str(e.headers.get('Retry-After') or 0)) if e.code==429 else 'RATE '+str(e)[:120]
    except Exception as e: return 'RATE '+str(e)[:120]
att=60
for a in sys.argv[1:]:
    n,q=a.split('=');f,k=q.split(':');m=re.match(r'(.*?)(\d+)$',k);uid=json.load(open(D+f'essai/f_{f}.json'))[m[1]][int(m[2])-1]['uid']
    for _ in range(8):
        r=un(n,uid)
        if not r.startswith('ATTENDRE'): break
        d=max(int(r.split()[1]) if r.split()[1].isdigit() else 0,att);att=min(att*2,600);print(n,'attend',d,flush=True);time.sleep(d)
    print(n,r,flush=True);json.dump(C,open(pj,'w'),ensure_ascii=False,indent=1)
    if r!='deja': time.sleep(3)
print('FINI',len(C))
