"""python3 fais_corr.py : writes corr.json (checked against Base)."""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); L=[
 # The skirt of the ground tiles: 1.6 m did not hide the cracks between two levels of detail on the crests (up to 8 m): one saw the water through the mountain.
 ("monde.js","ring.forEach(([i,j])=>at(i*st,j*st,1.6))","ring.forEach(([i,j])=>at(i*st,j*st,to-from>8?9:1.6))"),
]
T={}
for f,o,n in L:
    t=T.get(f) or open(D+'/../Base/'+f,encoding='utf8').read(); assert t.count(o)==1,(f,t.count(o),o[:80]); T[f]=t.replace(o,n)
json.dump([list(x) for x in L],open(D+'/corr.json.tmp','w'),ensure_ascii=False,indent=1); os.replace(D+'/corr.json.tmp',D+'/corr.json'); print(len(L),'corrections')
