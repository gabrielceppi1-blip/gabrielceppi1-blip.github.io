import re
from graphe import SRC
R=[]
for q,t in SRC.items():
    for m in re.finditer(r'`([^`\n]{1,90})`',t):
        s=m[1]
        if '${' not in s: continue
        fix=re.sub(r'\$\{[^{}]*(\{[^{}]*\}[^{}]*)*\}','\0',s)
        if not re.fullmatch(r'[\w. \0-]+',fix) or len(re.sub(r'\W','',fix))<2: continue
        R.append((re.compile('^'+''.join('.+' if c=='\0' else re.escape(c) for c in fix)+'$'),q,s))
    for m in re.finditer(r"""(['"])([\w. -]{2,40})\1\s*\+""",t): R.append((re.compile('^'+re.escape(m[2])+'.+'),q,m[2]+'+'))
    for m in re.finditer(r"""\+\s*(['"])([\w. -]{2,40})\1""",t): R.append((re.compile('.+'+re.escape(m[2])+'$'),q,'+'+m[2]))
def par(n): return [(q,s) for r,q,s in R if r.match(n) and not re.fullmatch(r'\+?\.?(webp|bin|json|mp3)|\$\{[^}]*\}\.(webp|bin|json|mp3)',s)]
