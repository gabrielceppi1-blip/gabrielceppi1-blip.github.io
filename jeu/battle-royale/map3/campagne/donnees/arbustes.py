"""arbustes.py : arbustes CC0 de Poly Haven -> sk/<nom>/scene.gltf"""
import json,os,urllib.request as U
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/';g=lambda u:U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0 (asset fetch)'}),timeout=90).read()
A=json.loads(g('https://api.polyhaven.com/assets?t=models'));L=[k for k in A if any(q in k for q in('shrub','bush','rooibos','searsia','fern','hedge'))];print('disponibles',L)
C=json.load(open(D+'sk/pris.json'))
for n in[k for k in('shrub_01','shrub_02','shrub_03','shrub_04','searsia_lucida','wild_rooibos_bush') if k in A]:
    try:
        f=json.loads(g('https://api.polyhaven.com/files/'+n))['gltf']['1k']['gltf'];o=D+'sk/'+n+'/'
        for p,u in[('scene.gltf',f['url'])]+[(p,i['url']) for p,i in f['include'].items()]:
            q=os.path.realpath(o+p);assert q.startswith(os.path.realpath(o));os.makedirs(os.path.dirname(q),exist_ok=True);open(q,'wb').write(g(u))
        C[n]=dict(nom=A[n]['name'],auteur=', '.join(A[n]['authors']),licence='CC0 (Poly Haven)',lien='https://polyhaven.com/a/'+n);print(n,A[n].get('polycount'),sum(os.path.getsize(os.path.join(r,x)) for r,_,F in os.walk(o) for x in F)//1000,'Ko')
    except Exception as e: print('RATE',n,str(e)[:120])
json.dump(C,open(D+'sk/pris.json','w'),ensure_ascii=False,indent=1)
