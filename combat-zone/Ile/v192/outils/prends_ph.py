"""python3 prends_ph.py nom [nom…] [modele:nom…] [cherche:mot]: Poly Haven, all CC0. Pictures go to outils/tex as <nom>_d/_n/_a.jpg (2048); models to outils/modeles/<nom>/<nom>.gltf. The names: ph_textures.json, ph_modeles.json."""
import sys,json,os,urllib.request
from concurrent.futures import ThreadPoolExecutor
O=os.path.dirname(os.path.abspath(__file__))
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
def ecrit(f,b): os.makedirs(os.path.dirname(f),exist_ok=True);t=f+'.tmp';open(t,'wb').write(b);os.replace(t,f)
def tex(n):
    if all(os.path.exists(f'{O}/tex/{n}{s}.jpg') for s in('_d','_n')): return n+' déjà là'
    F=json.loads(g(f'https://api.polyhaven.com/files/{n}'));r=[]
    for s,K in(('_d',('Diffuse','diffuse','col','Color','coll1','col_1','col_01')),('_n',('nor_gl',)),('_a',('arm','AO','Rough'))):
        k=next((k for k in K if k in F),None)
        if not k: r.append('sans '+s);continue
        q=F[k].get('2k') or F[k].get('1k');f=q.get('jpg') or q.get('png');ecrit(f'{O}/tex/{n}{s}.jpg',g(f['url']));r.append(s)
    return n+' '+' '.join(r)
def mod(n):
    F=json.loads(g(f'https://api.polyhaven.com/files/{n}'));q=(F['gltf'].get('1k') or F['gltf']['2k'])['gltf'];D=f'{O}/modeles/{n}/';ecrit(D+n+'.gltf',g(q['url']))
    for p,i in q['include'].items(): ecrit(D+os.path.normpath(p).lstrip('./'),g(i['url']))
    return 'modèle '+n+' '+D+n+'.gltf'
def f(a):
    try:
        if a.startswith('cherche:'):
            w=a[8:];return a+' textures : '+' '.join(k for k in json.load(open(O+'/ph_textures.json')) if w in k)+' | modèles : '+' '.join(k for k in json.load(open(O+'/ph_modeles.json')) if w in k)
        return mod(a[7:]) if a.startswith('modele:') else tex(a)
    except Exception as e: return a+' raté '+str(e)
if __name__=='__main__':
    with ThreadPoolExecutor(5) as p:
        for r in p.map(f,sys.argv[1:]): print(r)
