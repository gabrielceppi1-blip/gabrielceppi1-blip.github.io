"""Changes asked of the sources for the shops: [file, text found once in v21/Final, new text]."""
import json
S = "/tmp/claude-0/s/676820219990/scratchpad"; O = S + "/v25/objets"; C = []
def c(f, a, b):
    n = open(f"{S}/v21/Final/{f}").read().count(a); print(f, n, a[:60].replace("\n", " ")); assert n == 1; C.append([f, a, b])
# sliding leaves: q.gl = metres along the wall; q.auto = opens by itself in front of anyone, shuts behind
c("portes.js", "Q.setFromAxisAngle(UP,d.yaw+d.q.s*d.q.o*Math.PI/180*ease(d.k));M.compose(P.set(d.x,d.y,d.z),Q,S.setScalar(d.s));", "{const g=(d.q.gl??0)*ease(d.k)*d.s;Q.setFromAxisAngle(UP,d.yaw+(d.q.gl?0:d.q.s*d.q.o*Math.PI/180*ease(d.k)));M.compose(P.set(d.x+g*Math.cos(d.yaw),d.y,d.z-g*Math.sin(d.yaw)),Q,S.setScalar(d.s));}")
c("portes.js", "if((wait-=dt)<0&&!W.here){wait=.12;", "if((wait-=dt)<0&&!W.here){wait=.12;{const p=body.start;for(const d of map){if(!d.q.auto||d.lock)continue;const h=q=>Math.hypot(q.x-d.cx,q.z-d.cz)<3&&Math.abs((q.y??d.y)-d.y)<2.2,l=h({x:p.x,y:p.y-.35,z:p.z})||L.some(h);if(l){d.seul=0;if(!d.open)toggle(d,1)}else if(d.open&&(d.seul=(d.seul??0)+.12)>2.5&&!blocked(d)){d.seul=0;toggle(d,0)}}}")
c("portes.js", "for(const d of near(p.x,p.z)){if(d.lock||", "for(const d of near(p.x,p.z)){if(d.lock||d.q.auto||")
# the skin of the shops, and the four numbers a point carries (the same line as the houses of V2.2: once is enough)
c("monde.js", "if(/ n_/.test(n))return M[key]=NAT.arbre(base[n],n,key);", "if(/ n_/.test(n))return M[key]=NAT.arbre(base[n],n,key);if(/^mag_/.test(n))return matiereMag(base[n],n,kind,a,{lum:lumT[a],asset:A[a],temps});")
c("monde.js", "import {garnir,soupe} from './dedans.js';", "import {garnir,soupe} from './dedans.js';\nimport {matiereMag} from './magasin2.js';")
json.dump(C, open(O + "/sortie/corr_magasins.json", "w"), ensure_ascii=False, indent=1)
