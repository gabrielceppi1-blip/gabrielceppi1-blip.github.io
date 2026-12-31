"""Photos, modèles 3D, sons (dossier fichiers/).
fichiers.py ou MOT            où sont les fichiers dont le nom contient MOT
fichiers.py prendre DOSSIER   descend un dossier de GitHub (photos/armes, modeles-3d/multi, sons, atelier…)
fichiers.py ranger CHEMIN DOSSIER   met une photo, un modèle ou un son (nouveau ou refait) à sa place ; ensuite : publier.py --fichiers NOM
fichiers.py index             refait fichiers/INDEX.md
fichiers.py lire NOM [SORTIE] ouvre un fichier (décompresse les modèles .bin.z), défaut jeu/sortie/lus/NOM"""
import json,os,re,subprocess,sys,zlib
O=os.path.dirname(os.path.abspath(__file__))+'/';R=os.path.dirname(os.path.dirname(O[:-1]))+'/';G=json.load(open(O+'ranges.json',encoding='utf8'));OU={n:d for d,L in G.items() for n in L}
def prendre(d):
    d=d.strip('/').removeprefix('fichiers/')
    if subprocess.run(['git','-C',R,'config','core.sparseCheckout'],capture_output=True,text=True).stdout.strip()=='true': subprocess.run(['git','-C',R,'sparse-checkout','add','fichiers/'+d],check=True)
    print('fichiers/'+d,sum(len(f) for _,_,f in os.walk(R+'fichiers/'+d)),'fichiers')
def octets(n):
    p=R+'fichiers/'+OU[n]+'/'+n
    if not os.path.exists(p) and not os.path.exists(p+'.z'): prendre(OU[n])
    return open(p,'rb').read() if os.path.exists(p) else zlib.decompress(open(p+'.z','rb').read())
def ranger(p,d):
    n=os.path.basename(p);d=d.strip('/').removeprefix('fichiers/');assert OU.get(n,d)==d,n+' existe déjà dans '+OU.get(n,'');b=open(p,'rb').read();q=R+'fichiers/'+d+'/'+n
    if n.endswith('.bin'): b=zlib.compress(b,7);q+='.z'
    os.makedirs(os.path.dirname(q),exist_ok=True);open(q+'.neuf','wb').write(b);os.replace(q+'.neuf',q)  # jamais écrire dans le fichier d'avant : il peut être partagé
    G[d]=sorted(set(G.get(d,[]))|{n});OU[n]=d;json.dump({k:G[k] for k in sorted(G)},open(O+'ranges.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(q,len(b))
def index():
    L=["# Où est quoi : photos, modèles 3D, sons","Refait par `jeu/outils/fichiers.py index`. Un nom de fichier est unique dans tout le jeu. `.bin.z` = modèle 3D compressé ; le `.json` du même nom dit ce qu'il contient. `atelier/` = de quoi refaire Montambre 2 (voir `jeu/outils/MEMO.md`).","","| Dossier | Fichiers | Exemples |","|---|---|---|"]
    for k in sorted(G): L.append('| `%s` | %d | %s |'%(k,len(G[k]),', '.join(sorted({re.sub(r'^plus_','',n).split('_')[0].split('.')[0] for n in G[k]})[:14])))
    open(R+'fichiers/INDEX.md','w',encoding='utf8').write('\n'.join(L)+'\n')
if __name__=='__main__':
    c,*a=sys.argv[1:] or ['']
    if c=='ou': L=[(d,n) for n,d in OU.items() if a[0].lower() in n.lower()];print(len(L),'trouvés');[print('fichiers/%s/%s'%x) for x in sorted(L)[:60]]
    elif c=='prendre': prendre(a[0])
    elif c=='ranger': ranger(*a)
    elif c=='index': index()
    elif c=='lire': q=a[1] if len(a)>1 else O+'../sortie/lus/'+a[0];os.makedirs(os.path.dirname(os.path.abspath(q)),exist_ok=True);b=octets(a[0]);open(q,'wb').write(b);print(os.path.normpath(q),len(b),'octets')
    else: print(__doc__)
