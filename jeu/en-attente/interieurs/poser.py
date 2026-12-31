"""poser.py DOSSIER_DU_CODE : ajoute les 3 fichiers des intérieurs et passe retouches.json ([fichier, texte exact d'avant, texte d'après]) ; s'arrête si un texte n'est pas trouvé une seule fois. Appelé par construire.sh --attente --interieurs."""
import json,os,shutil,sys
I=os.path.dirname(os.path.abspath(__file__))+'/';D=sys.argv[1].rstrip('/')+'/';T={}
for f in os.listdir(I):
    if f.endswith('.js'): shutil.copyfile(I+f,D+f)
for f,a,b in json.load(open(I+'retouches.json',encoding='utf8')):
    t=T.setdefault(f,open(D+f,encoding='utf8').read());n=t.count(a)
    if n!=1:
        if b in t: continue
        sys.exit('retouche introuvable : %s %d %s'%(f,n,a[:90]))
    T[f]=t.replace(a,b)
for f,t in T.items(): open(D+f,'w',encoding='utf8').write(t)
print('intérieurs posés :',len(T),'fichiers retouchés')
