import json,glob,os,re
P='/tmp/claude-0/s/676820219990/scratchpad/v191/stand/f/';D0='/tmp/claude-0/s/676820219990/scratchpad/v15/donnees/petit/'
def find(n): 
    for d in (P,D0):
        if os.path.exists(d+n): return d+n
L=['batiments','objets','lieux','village','rues0','rues1','rues2','rues3','train','armes','armes2','soins','machines']+sorted({os.path.basename(f)[:-5] for f in glob.glob(P+'plus_*.json')+glob.glob(D0+'plus_*.json')})
M={}
for n in L:
    D=json.load(open(find(n+'.json')))
    print('##',n,' '.join(D['assets']))
    for k,m in D['mats'].items(): M[k]=(n,m)
print()
for k,(n,m) in sorted(M.items()):
    if re.search(r'(?i)beton|dalle|planche|tole|crepi|brique|enduit|carrel|sac|sable|peint|sol |concrete|wood|plank|floor|tile|rust|pneu|tire|cardboard|carton|Paves|platelage|caisse|fut|munit|bache|corde|toile|cuir|grille|treillis',k): print(k,'|',n,json.dumps(m)[:170])
