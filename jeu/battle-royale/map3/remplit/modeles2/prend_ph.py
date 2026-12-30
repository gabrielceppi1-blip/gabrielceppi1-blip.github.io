"""prend_ph.py nom=asset … : modele Poly Haven (CC0), gltf 1k + images -> sk/<nom>/scene.gltf ; auteurs dans sk/pris.json"""
import json,os,sys,urllib.request as U
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles2/';pj=D+'sk/pris.json';T=json.load(open(D+'essai/ph.json'))
lit=lambda u:U.urlopen(U.Request(u,headers={'User-Agent':'models-list'}),timeout=120).read()
for a in sys.argv[1:]:
    n,i=a.split('=');C=json.load(open(pj)) if os.path.exists(pj) else {}
    try:
        g=json.loads(lit('https://api.polyhaven.com/files/'+i))['gltf'];g=(g.get('1k') or g[min(g)])['gltf'];r=os.path.realpath(D+'sk/'+n);os.makedirs(r,exist_ok=True);open(r+'/scene.gltf','wb').write(lit(g['url']));t=0
        for f,q in g['include'].items():
            o=os.path.realpath(os.path.join(r,f));assert o.startswith(r+os.sep);os.makedirs(os.path.dirname(o),exist_ok=True);b=lit(q['url']);t+=len(b);open(o,'wb').write(b)
        C[n]=dict(nom=T[i]['name'],auteur=', '.join(T[i]['authors']),licence='CC0',lien='https://polyhaven.com/a/'+i,faces=T[i].get('polycount'));json.dump(C,open(pj,'w'),ensure_ascii=False,indent=1);print(n,round(t/1e6,1),'Mo',T[i].get('polycount'),[round(x/1000,2) for x in T[i].get('dimensions',[])],flush=True)
    except Exception as e: print('RATE',n,str(e)[:100],flush=True)
