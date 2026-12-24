"""python3 fais_corr.py : writes corr.json, each old text checked against Base."""
import json
B='/tmp/claude-0/s/676820219990/scratchpad/v19/Base/';C=[
# a cocking handle that is a piece of its own (recharge:{objet:'…_levier'})
['recharges.js',"if(a.n==='MP5')levierKP(a);","if(a.n==='MP5')levierKP(a);if(F?.objet){const o=single(F.objet);a.pc={levier:o};a.o.add(o)}"],
# droit:1 = the bolt comes straight back, it does not turn
['recharges.js',"if(o.t){const k=V(...K.F.knob)","if(o.t&&!a.droit){const k=V(...K.F.knob)"],
['recharges.js',"else if(k==='tourne')a.bo.rotation.z=v;","else if(k==='tourne')a.bo.rotation.z=a.droit?0:v;"],
# calme:1 = its silencer is part of it: quiet from the start, nothing more on the muzzle
['fusils.js',"const e={quiet:0,range:1","const e={quiet:a.calme??0,range:1"],
['fusils.js',"if(a.spin||a.obus)return false;if(k==='akimbo')","if(a.spin||a.obus||a.calme&&(d.p==='museau'||d.p==='canon'))return false;if(k==='akimbo')"],
# loin:1 = the SVD keeps its force as far as the bolt rifles
['jeu.js',"a.hand2?200:38","a.hand2||a.loin?200:38"],
]
F={}
for f,o,n in C:
    t=F.setdefault(f,open(B+f,encoding='utf8').read());assert t.count(o)==1,(f,t.count(o),o);F[f]=t.replace(o,n)
json.dump(C,open('corr.json','w',encoding='utf8'),ensure_ascii=False,indent=1);print(len(C),'corrections')
