"""maj.py V2.8.1 "nouvelle" [LIEU:etat[:photo.jpg,photo2.jpg] …] : met la page de suivi à jour en une commande (état 0 à venir, 1 en construction, 2 bâti, 3 en ligne). Affiche les fichiers à renvoyer : un seul envoi, avec la mise en ligne du jeu."""
import json,sys,os
from datetime import datetime,timezone,timedelta
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/';v,n,*Q=sys.argv[1:];h=datetime.now(timezone(timedelta(hours=1)));H=f"{h.hour} h {h.minute:02d}"
I=json.load(open(D+'infos.json'));I.update(version=v,maj=H);I['news']=([[H,n]]+I['news'])[:8];L=json.load(open(D+'lieux.json'));F=['infos.json','lieux.json']
T={0:'Pas encore commencé.',1:'L’équipe y travaille.',2:'Bâti, on le vérifie dans le jeu.',3:'Posé sur la map, tu peux y aller.'}
for q in Q:
    a=q.split(':');l=next(x for x in L if x['n']==a[0]);l['e']=int(a[1]);l['t']=T[l['e']]
    if len(a)>2:
        l['p']=[]
        for i,s in enumerate(a[2].split(',')):
            k=a[0].lower().replace("'",'').replace(' ','-').encode('ascii','ignore').decode()+f'_{v}_{i+1}'.replace('.','-');im=Image.open(s).convert('RGB');im.thumbnail((1280,800));im.save(D+f'img/{k}.jpg',quality=82);l['p'].append(k);F.append(f'img/{k}.jpg')
I['news']=I['news'][:8]
json.dump(I,open(D+'infos.json','w'),ensure_ascii=False,indent=0);json.dump(L,open(D+'lieux.json','w'),ensure_ascii=False,indent=0);print(F)
