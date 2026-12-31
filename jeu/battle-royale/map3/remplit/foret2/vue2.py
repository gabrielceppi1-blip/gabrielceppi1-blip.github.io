"""vue2.py : bois.jpg = les deux bois vus du ciel (3 px par metre), avec l'outil d'image de foret/vue.py"""
import os;D=os.path.dirname(os.path.abspath(__file__));s=open(D+'/../foret/vue.py').read().split("A=ciel(pl['Z'],3)")[0];P=[__import__('json').load(open(D+'/plan_%s/bon/plan.json'%n)) for n in('douce','monts')]
import json as _j;_j.dump(dict(sentiers=P[0]['sentiers']+P[1]['sentiers'],ruisseau=P[0]['ruisseau']),open(D+'/essai/plan.json','w'));exec(s.replace("D=os.path.dirname(os.path.abspath(__file__))","D=D").replace("/plan.json'","/essai/plan.json'"))
a=ciel((-650,-490,245,425),5);b=ciel((700,870,-245,-85),5);O=Image.new('RGB',(a.width+b.width+10,max(a.height,b.height)),(30,30,30));O.paste(a,(0,0));O.paste(b,(a.width+10,0));O.save(D+'/bois.jpg',quality=82);print(O.size)
