"""Force de chaque preuve : un nom entre guillemets ou pris par A.nom / inst.nom peut être demandé ; un nom dans une expression /^(a|b)/ ou une clé de tableau ne demande rien."""
import re
from graphe import SRC
FORT={}
def reg(t):  # vide les expressions régulières
    return re.sub(r'(?<=[=(,!&|?:;\[{])/(?![/*])(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\n\[])+/[gimsuy]*(?=[.,;)\]&|?: ])',' ',t)
for q,t in SRC.items():
    t=re.sub(r'/\*.*?\*/',' ',t,flags=re.S);t=re.sub(r'(?m)^\s*//.*$',' ',t);t=reg(t);F=FORT.setdefault(q,set())
    for m in re.finditer(r"'((?:\\.|[^'\\\n])*)'|\"((?:\\.|[^\"\\\n])*)\"|`((?:\\.|[^`\\])*)`",t):
        s=m[1] or m[2] or m[3] or ''
        if re.match(r'\s*:',t[m.end():m.end()+3]) and '?' not in t[max(0,m.start()-60):m.start()].split(',')[-1]: continue  # "nom": … clé de tableau
        F|=set(re.findall(r'[A-Za-z_][\w]*',s))
    F|=set(re.findall(r'(?:\bA|\binst|\bI|\bPL\.inst|\bbase|\bOB|\bW\.A)\??\.([A-Za-z_]\w+)',t))
def qui(n,sans=()): return sorted(q for q,F in FORT.items() if n in F and q not in sans)
