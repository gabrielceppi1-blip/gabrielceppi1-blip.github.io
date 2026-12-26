"""essai_ordre.py: do our corrections (bodies and finishers) still fit in the order of assemble.py? Writes nothing in its folders; the code goes to corps/log/ordre/."""
import re,os,json,glob,shutil
S='/tmp/claude-0/s/676820219990/scratchpad/';V=S+'v25/';P=V+'pret/';K=S+'v22/pret/';src=open(V+'assemble.py',encoding='utf8').read()
g={'S':S,'V':V,'P':P,'K':K,'os':os};i=src.index('ORDRE=');exec(src[i:src.index('\n',i)],g)
m=re.search(r"^(TARD=|SANS=|REPRIS=).*$",src,re.M);REPRIS=[];j=src.find('REPRIS=')
if j>=0: exec(src[j:src.index('\n',j)],g);REPRIS=g['REPRIS']
O=V+'corps/log/ordre/';shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
for f in glob.glob(S+'v21/Final/*.js'): shutil.copy(f,O)
nous=('P2 corps','X exécutions','X après corps');mal=0
def pose(nom,p):
    global mal
    if not os.path.exists(p): print(nom,'absent');return
    n=0;L=json.load(open(p,encoding='utf8'))
    for f,a,b,*_ in L:
        if any(nom==x and f==y and a.startswith(z) for x,y,z in REPRIS): n+=1;continue
        if not os.path.exists(O+f): continue
        t=open(O+f,encoding='utf8').read();k=t.count(a)
        if k==1: open(O+f,'w',encoding='utf8').write(t.replace(a,b));n+=1
        elif k==0 and b in t: n+=1
        else: mal+=1;print('!!',nom,f,k,a[:90].replace('\n','/'))
    if nom.startswith(('P2','X')): print(nom,n,'/',len(L))
for n,p in g['ORDRE']:
    if n!='X après corps': pose(n,p)
for f in glob.glob(V+'corps/neuf/*.js')+glob.glob(P+'executions/neuf/*.js')+glob.glob(V+'neuf/*.js')+glob.glob(P+'vehicules/neuf/*.js'): shutil.copy(f,O)
for n,p in g['ORDRE']:
    if n=='X après corps': pose(n,p)
print('fautes',mal)
