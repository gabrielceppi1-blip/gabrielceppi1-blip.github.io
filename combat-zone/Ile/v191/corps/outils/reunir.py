"""python3 reunir.py name… : perso.bin and perso.json again, with the new bodies (sortie/corps_*) in the place of the old ones of the same name."""
import json,os,sys
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; O='/tmp/claude-0/s/676820219990/scratchpad/v191/moi/'
import glob
src=D+'sortie/perso0'
if not os.path.exists(src+'.bin'):
    for e in('.json','.bin'): open(src+e,'wb').write(open(D+'f/perso'+e,'rb').read())
J=json.load(open(src+'.json')); b=open(src+'.bin','rb').read(); N=bytearray(); G={}; av=len(b)
def met(n,g,buf):
    L=[]
    for r in g['lod']:
        q=dict(r); S=r.get('S',20)
        while len(N)%4: N.append(0)
        q['v']=len(N); N.extend(buf[r['v']:r['v']+r['nv']*S])
        while len(N)%4: N.append(0)
        q['i']=len(N); N.extend(buf[r['i']:r['i']+r['ni']*(4 if r.get('big') else 2)]); L.append(q)
    G[n]={**{k:v for k,v in g.items() if k!='lod'},'lod':L}
new=sys.argv[1:]
for n,g in J['gens'].items():
    if n in new: continue
    met(n,g,b)
R={}
for n in new:
    g=json.load(open(D+f'sortie/corps_{n}.json')); de=g.pop('de',None); met(n,g,open(D+f'sortie/corps_{n}.bin','rb').read())
    if de: G[n]['comme']=de; G[n]['lod']=G[de]['lod'][:2]+G[n]['lod']  # near, the same shapes as the other outfit
order=[*[n for n in J['gens']],*[n for n in new if n not in J['gens']]]; J['gens']={n:G[n] for n in order}
for e,c in(('.bin',bytes(N)),('.json',json.dumps(J,separators=(',',':')).encode())): open(D+'f/perso.x','wb').write(c); os.replace(D+'f/perso.x',D+'f/perso'+e)
print('perso.bin %d ko, avant %d ko'%(len(N)/1000,av/1000),{n:[r['ni']//3 for r in G[n]['lod']] for n in new})
