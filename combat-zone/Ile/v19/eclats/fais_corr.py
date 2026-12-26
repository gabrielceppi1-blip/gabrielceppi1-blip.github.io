"""Builds corr.json: each old text is found exactly once in BaseP with the earlier changes applied."""
import json,sys
S='/tmp/claude-0/s/676820219990/scratchpad/v19/';B=S+'BaseP/';L=[];M={}
def c(f,o,n):
    t=M.get(f) or open(B+f,encoding='utf8').read(); k=t.count(o)
    if k!=1: print('NON',f,k,o[:100]); sys.exit(1)
    M[f]=t.replace(o,n); L.append([f,o,n])
# ---- the paints are paintings like the others
c('camos.js',"import {acier} from './forge.js';","import {acier} from './forge.js';\nimport {VIFS,vif,image} from './eclats.js';")
c('camos.js',"// Seamless noise: the edges meet.","for(const k in VIFS){const v=VIFS[k];CAMOS[k]={t:v.t,r:v.r,c:v.c,d:v.d,v:1,m:.35,g:.24,f:n=>image(k,n)}}\n// Seamless noise: the edges meet.")
c('camos.js',"const C=CAMOS[id],n=m.clone()","const C=CAMOS[id];if(C.v&&!FIGE.on){const q=vif(m,id);copies.set(k,q);return q}const n=m.clone()")
c('camos.js',"const copies=new Map;","const copies=new Map;/* phones: the still picture */export const FIGE={on:false};")
c('camos.js',"export function dress(o,id){","export function dress(o,id){o.userData.peau=id;")
exec(open(S+'eclats/corr_jeu.py',encoding='utf8').read()) if len(sys.argv)<2 else None
json.dump(L,open(S+'eclats/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),'corrections')
