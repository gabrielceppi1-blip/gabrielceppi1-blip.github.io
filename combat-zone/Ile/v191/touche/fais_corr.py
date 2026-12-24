"""python3 fais_corr.py : writes corr.json (checked against Base, one edit after the other)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__)); B = D + '/../Base/'; L = []; T = {}
def r(f, o, n):
    t = T.get(f) or open(B + f, encoding='utf8').read(); k = t.count(o); assert k == 1, (f, k, o[:90]); T[f] = t.replace(o, n); L.append([f, o, n])
r('perso.js', "import {bytes,json,v3,LEGER} from './monde.js';", "import {bytes,json,v3,LEGER} from './monde.js';\nimport {charpente} from './touche.js';")
r('perso.js', "return{/** The copies of one body, for a skeleton of its own. */corps:", "const CP=charpente({raw,NB,kinds});\nreturn{/** Where a bone is drawn: osLoin(a, bone, matrix), from the baked movement; the shapes one hits, by kind of body (touche.js). */osLoin:CP.os,formes:CP.mesure,/** The copies of one body, for a skeleton of its own. */corps:")
r('ia.js', "import {humains} from './humains.js';", "import {humains} from './humains.js';\nimport {cible} from './touche.js';")
s = open(B + 'ia.js', encoding='utf8').read(); a = s.index('/** What a bullet of the player meets first: {a, d, head}. */'); b = s.index('const m4=new T.Matrix4,qq=new T.Quaternion,up=v3(0,1,0)')
r('ia.js', s[a:b], "/** What a bullet of the player meets first: {a, d, head, part…}, on the shapes of the bones (touche.js). */\nconst{hit}=cible({PP,actors,S,phone});\n")
r('jeu.js', "high=who.a.touche=(t1.y-who.a.y)/(1.8*who.a.size),chest=high>.56&&aim>.75,", "high=who.a.touche=who.haut,chest=high>.56&&aim>.75,")
r('jeu.js', "(who.head?a.shot?1.3:2:1)", "(who.head?a.shot?1.3:2:who.poids)")
json.dump(L, open(D + '/corr.json.n', 'w', encoding='utf8'), ensure_ascii=False, indent=0); os.replace(D + '/corr.json.n', D + '/corr.json'); print(len(L), 'corrections')
