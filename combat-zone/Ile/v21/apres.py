import json
from PIL import Image
S='/tmp/claude-0/s/676820219990/scratchpad/';im=Image.open(S+'v21/vues/planche_G.jpg');w,h=640,277;P=[(1,1),(1,2),(0,5),(2,5),(1,6),(2,1)]
s=Image.new('RGB',(w*2,h*3))
for i,(c,r) in enumerate(P):s.paste(im.crop((c*w,r*h,c*w+w,r*h+h)),((i%2)*w,(i//2)*h))
s.save(S+'v21/vues/bombe.jpg',quality=88)
P=S+'direct/etat.json';e=json.load(open(P));V=e['versions']
if not any(v['v']=='V2.1' for v in V):V.append({"v":"V2.1","etat":"envoyée","duree":"","fin":"2026-12-24T14:05:00Z","pct":100,"court":"Une deuxième grande fin, à côté de la première.","a":["Grande fin n° 2 : 2 min 28, une armée entière, trois Béhémoths, une bombe nucléaire","Jouer, Zombies : deux boutons pour voir la fin n° 1 ou la n° 2 sans jouer 100 manches","Le film s'allège tout seul si le PC rame"],"c":["Un point d'image cassé ne peut plus faire un carré noir à l'écran"]})
json.dump(e,open(P,'w'),ensure_ascii=False,indent=1);print('ok')
