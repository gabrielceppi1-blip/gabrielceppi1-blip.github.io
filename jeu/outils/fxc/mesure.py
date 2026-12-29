"""mesure.py <carte.json> <dossier> [filtre] : chaque programme demandé par la page, traduit en HLSL et fabriqué par le vrai compilateur de Windows (d3dcompiler_47) sous Wine. Écrit <dossier>/table.json."""
import json,sys,os,subprocess,re,time
from concurrent.futures import ThreadPoolExecutor
ICI=os.path.dirname(os.path.abspath(__file__));J=json.load(open(sys.argv[1]));O=sys.argv[2];FI=re.compile(sys.argv[3]) if len(sys.argv)>3 else None;os.makedirs(O,exist_ok=True)
ENV={'PATH':'/usr/bin:/bin','HOME':'/root','LANG':'C','WINEDEBUG':'-all','WINEPREFIX':ICI+'/pfx','WINEDLLOVERRIDES':'d3dcompiler_47=n;mscoree,mshtml=d'}
noms={}
for p in J['prog']:
    for i,k in enumerate(p['k']):
        if k:noms.setdefault(k,(p['n'],'vf'[i]))
def trad(k):
    s=J['src'][k];n,t=noms.get(k,('?','f'));e='vert' if t=='v' else 'frag';b=f'{O}/{k}';open(b+'.'+e,'w').write(re.sub(r'\baverage\b','average_',re.sub(r'#extension GL_ANGLE_multi_draw.*','',s.replace('#version 300 es','#version 310 es',1))).replace('gl_DrawID','gl_InstanceID').replace('const mat3','mat3').replace('const highp mat3','highp mat3'))
    r=subprocess.run(['glslangValidator','-G','--auto-map-locations','--auto-map-bindings','-o',b+'.spv',b+'.'+e],capture_output=True,text=True)
    if r.returncode:return k,'glsl '+' '.join(r.stdout.split('\n')[1:4])[:240]
    r=subprocess.run(['spirv-cross','--hlsl','--shader-model','50',b+'.spv','--output',b+'.hlsl'],capture_output=True,text=True)
    if r.returncode:return k,'hlsl '+r.stderr[:200]
    h=open(b+'.hlsl').read();open(b+'.hlsl','w').write(re.sub(r' : register\([stb]\d+\)','',h))
    # comme ANGLE : aucun conseil de boucle, fxc decide ; les boucles a derivees recoivent [loop]
    return k,None
K=[k for k in J['src'] if FI is None or FI.search(noms.get(k,('?',''))[0]) or FI.search(J['src'][k])]
T={}
with ThreadPoolExecutor(3) as x:
    for k,e in x.map(trad,K):T[k]={'nom':noms.get(k,('?','f'))[0],'t':noms.get(k,('?','f'))[1],'o':len(J['src'][k]),'e':e}
L=[k for k in K if not T[k]['e']]
def lot(i):
    q=L[i::2];f=f'{O}/l{i}.txt';open(f,'w').write('\n'.join(f"{O}/{k}.hlsl {'vs_5_0' if T[k]['t']=='v' else 'ps_5_0'}" for k in q)+'\n')
    return subprocess.run(['/usr/lib/wine/wine64',ICI+'/fx.exe',f,'0x4000'],capture_output=True,text=True,env=ENV,cwd=ICI).stdout
with ThreadPoolExecutor(2) as x:out=''.join(x.map(lot,[0,1]))
for l in out.split('\n'):
    m=re.match(r'\S*/(\w+)\.hlsl (ok|ERREUR) (\d+)(.*)',l)
    if m:
        q=T[m[1]];q['ms']=int(m[3]);d=re.search(r'(\d+) instructions (\d+) lectures (\d+) boucles',m[4])
        if d:q['ins'],q['tex'],q['bou']=map(int,d.groups())
        else:q['e']='fxc '+(re.search(r'error.{0,140}',m[4]) or [m[4][:120]])[0]
json.dump(T,open(O+'/table.json','w'));A=[q for q in T.values() if 'ms' in q]
print(len(T),'sources,',len(A),'fabriquées,',sum(1 for q in T.values() if q['e']),'en erreur, total',round(sum(q['ms'] for q in A)/1000,1),'s')
import collections
for e,n in collections.Counter(re.sub(r'\S*/\S+|\d+','#',q['e'])[:110] for q in T.values() if q['e']).most_common(6):print('  erreur x',n,e)
print('  instructions',sum(q.get('ins') or 0 for q in A),'plus longs que 300 ms :',sum(q['ms']>300 for q in A))
for k,q in sorted(T.items(),key=lambda a:-a[1].get('ms',0))[:int(os.environ.get('N',25))]:print(q['nom'][:26].ljust(26),q['t'],q.get('ms'),'ms',q.get('ins'),'ins',q.get('tex'),'lect',q.get('bou'),'boucles',(q['e'] or '')[:160],k)
