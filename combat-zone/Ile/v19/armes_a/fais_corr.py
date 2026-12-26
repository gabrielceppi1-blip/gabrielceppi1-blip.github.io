import json
C=[['recharges.js',"if(a.n==='M4A1')K.tirage=grab(-1,V(-.024,.034,.098),","if(F.arm==='loquet')K.tirage=grab(-1,V(...(F.tirage??[-.024,.034,.098])),"]]
t={}
for f,o,n in C:
    t.setdefault(f,open('/tmp/claude-0/s/676820219990/scratchpad/v19/Base/'+f,encoding='utf8').read());assert t[f].count(o)==1,(f,o);t[f]=t[f].replace(o,n)
json.dump(C,open('/tmp/claude-0/s/676820219990/scratchpad/v19/armes_a/corr.json','w',encoding='utf8'),ensure_ascii=False)
