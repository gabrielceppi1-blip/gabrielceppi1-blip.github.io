import json
S='/tmp/claude-0/s/676820219990/scratchpad/v27/';D=S+'tout/code/'
SN=json.load(open('/dev/stdin')) if 0 else 40
C=[
 ["industrie.js","import {mur2} from './murs2.js';","import {mur2} from './murs2.js';import {interieur} from './dedans27.js';"],
 ["industrie.js"," if(/^ind_lampe/.test(n)){m.color"," if(/^ind_d_/.test(n))return interieur(m,n,uP);if(/^ind_lampe/.test(n)){m.color"],
 ["monde.js","import {peau,surBrique} from './peaux25.js';","import {peau,surBrique} from './peaux25.js';import {clair as clair27} from './dedans27.js';"],
 ["monde.js","teinte:[3.2,3.7,3.5]};const names=","teinte:[3.2,3.7,3.5]};clair27(all);const names="],
 ["nature.js","const TEINTES={sapin:[[.86,.80,.64],[1.06,.94,.66]]","const TEINTES={sapin:[[.86,.92,.84],[1.08,1.04,.84]]"],
 ["nature.js","sat=/sapin_n/.test(n)?.50:","sat=/sapin_n/.test(n)?.90:"],
 ["ile_m2.js","t&&NAT.teinte?NAT.teinte(n,x,y)??[1,1,1]:null;","t&&/^sapin_n/.test(n)&&z>%d+((x*7.13+y*3.77)%%9)?[2.12,2.12,2.12]:t&&NAT.teinte?NAT.teinte(n,x,y)??[1,1,1]:null;"%SN]]
for f,a,b in C:
    n=open(D+f,encoding='utf8').read().count(a);print(f,n) if n!=1 else None
json.dump(C,open(S+'dedans/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
