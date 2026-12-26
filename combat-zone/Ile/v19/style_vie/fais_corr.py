"""python3 fais_corr.py writes corr.json, each old text checked against BaseS + prestige + common ground."""
import json, os, glob
D = os.path.dirname(os.path.abspath(__file__)) + '/'; S = '/tmp/claude-0/s/676820219990/scratchpad/v19/'; L = []; T = {}
def lit(f): return T.setdefault(f, open(S + 'BaseS/' + f, encoding='utf8').read())
for P in ('prestige/corr.json', 'style_commun/corr_socle.json'):
    for f, o, n in json.load(open(S + P, encoding='utf8')):
        if lit(f).count(o) == 1: T[f] = T[f].replace(o, n)
def c(f, o, n):
    assert open(S + 'BaseS/' + f, encoding='utf8').read().count(o) == 1, ('BaseS', o[:80])
    k = lit(f).count(o); assert k == 1, (f, k, o[:100]); T[f] = T[f].replace(o, n); L.append([f, o, n])
M = 'menu.js'
c(M, "import {LOTS,EMBLEMES} from './packs.js';", "import {LOTS,EMBLEMES} from './packs.js';\nimport {vie} from './vie.js';")
c(M, "function defis(){const L=exp()", "function defis(){return VIE.defis();const L=exp()")
c(M, "function caserne(){const s=me.stats", "function caserne(){return VIE.collection();const s=me.stats")
c(M, "function passe(){saison();const n=passN()", "function passe(){saison();return VIE.passe();const n=passN()")
c(M, "me.passe.v=2}saison();", """me.passe.v=2}saison();
/** Pass, collection and challenges on the poster (vie.js). */
const VIE=vie({me,C,V,fr,esc,root:$('menu'),things,PASS,STEP,passN,ready,exp,today,DAILY,left,tile,gpic,GUNS,EMB,emb,euro,COLS,hm,champClan,url,zmaps:()=>c.zmaps,BQ:()=>BQ,bas:()=>bas(NAV),PZ:()=>typeof PZ==='undefined'?null:PZ,get colp(){return colp}});""")
c(M, "??(tab==='arsenal'?'options':tab);const n=", "??(tab==='arsenal'?'options':tab==='caserne'&&/^(carte|tenues)$/.test(colp)?'jouer':tab);const n=")
c(M, "V.wear(tab==='operateurs'?pick:me.tenue,", "V.wear(tab==='operateurs'?pick:tab==='caserne'?VIE.tenue:me.tenue,")
json.dump(L, open(D + 'corr.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0); print(len(L), 'corrections')
