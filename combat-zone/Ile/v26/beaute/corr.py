"""python3 corr.py : writes corr.json from the list below, each old text found once in Final25."""
import json
S='/tmp/claude-0/s/676820219990/scratchpad/';B=S+'v25/Final25/'
L=[]
def c(f,a,b): L.append([f,a,b])
exec(open(S+'v26/beaute/corr_liste.py',encoding='utf8').read())
T={}
for f,a,b in L:
    t=T.setdefault(f,open(B+f,encoding='utf8').read());o=open(B+f,encoding='utf8').read()
    assert o.count(a)==1,(f,o.count(a),a[:90]); assert t.count(a)==1,('recouvre',f,a[:90]); T[f]=t.replace(a,b)
json.dump(L,open(S+'v26/beaute/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),'textes')
