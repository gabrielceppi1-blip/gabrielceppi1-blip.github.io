# lointain.py: the far shape of every building of the map, each point wearing the mean colour of its picture: pret/m2_loin.bin.gz + .json. One draw per square of 256 m instead of ten per house.
import json,os,gzip,numpy as np
from PIL import Image
S='/tmp/claude-0/s/676820219990/scratchpad';C=S+'/v27/carte'
J=json.load(open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_carte.json'));F=json.load(open(C+'/data/fiches.json'))['fiches']
DI=['v27/lieux2/images','v27/lieux2/modeles','plus26','plus25','v26/maisons/pret','v15/donnees/beau','v15/donnees/petit','v22/pret','v25/pret/industrie','plus21']
import re
_i=open(S+'/v26/Final26/industrie.js').read()
for _a,_b in json.load(open(C+'/outils/corr27.json'))['industrie.js']: _i=_i.replace(_a,_b)
PAL=np.array([[1,1,1]]+[[float(v) for v in x.split(',')] for x in re.findall(r'\[([\d.,]+)\]',[l for l in _i.split('\n') if 'const PALETTE' in l][0])][1:]);moy={}
def lin(c): return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def couleur(d):
    if not d: return np.array([.35,.33,.30])
    t=d.get('couleur');k=t or str(d.get('teinte'))
    if k not in moy:
        v=np.ones(3)*.4
        for q in DI:
            if t and os.path.exists(f'{S}/{q}/{t}'):
                a=np.asarray(Image.open(f'{S}/{q}/{t}').convert('RGBA').resize((48,48)),float)/255;w=a[...,3:]+1e-3;v=(lin(a[...,:3])*w).sum((0,1))/w.sum();break
        moy[k]=v
    v=moy[k]*np.array((d.get('teinte') or [1,1,1])[:3])
    return v
mur={};out={};bu=[];o=0
def met(a):
    global o
    b=a.tobytes();b+=b'\0'*(-len(b)%4);bu.append(b);r=o;o+=len(b);return r
tri=0
for n in sorted(set(b['n'] for b in J['bat'])):
    f=F[n]['f'];j=json.load(open(f'{S}/{f}.json'));a=j['assets'][F[n].get('de',n)];b=open(f'{S}/{f}.bin','rb').read();P=a['parts'].get('far') or a['parts'].get('moyen') or a['parts']['near'];pos=[];nor=[];col=[];drap=[];idx=[];v0=0
    for p in P:
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);r=np.frombuffer(b,'i1',p['n']*4,p['r']).reshape(-1,4)
        x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(np.int64)
        m=p['m'];c=couleur(j['mats'].get(m) or j['mats'].get(m.replace('_wire','')))
        if 'itr' in m.lower() or 'verre' in m: c=np.array([.30,.36,.34]) if 'serre' in n or 'verriere' in n else np.array([.035,.045,.055])
        if 'enduit' in m or 'crepi' in m or 'peint' in m:
            # painted walls: the colour of the point itself, when it has one
            c=c*1.0
        c=np.tile(c,(p['n'],1))
        if m.startswith('ind_') and p.get('c') is not None:
            a=np.frombuffer(b,'u1',p['n']*4,p['c']).reshape(-1,4)[:,3];c=c*PAL[np.where(a<len(PAL),a,0)]
        en='enduit' in m or 'crepi' in m or 'platre' in m;L_=c.mean(0)
        if en and p['i']>20: mur.setdefault(n,[]).append((p['i'],float(L_.mean()),float((L_.max()-L_.min())/max(L_.max(),1e-3))))
        drap.append(np.full(p['n'],128 if en else 255));pos.append(q);nor.append(r);col.append(c);idx.append(x+v0);v0+=p['n']
    q=np.concatenate(pos);mn=q.min(0);sz=np.maximum(q.max(0)-mn,1e-3);x=np.concatenate(idx)
    if v0>65535: print('gros',n,v0);continue
    c=np.concatenate(col);g=np.clip(c*1.0,0,1);cc=np.zeros((v0,4),'u1');cc[:,:3]=np.round(g*255);cc[:,3]=np.concatenate(drap)
    out[n]=dict(nv=v0,ni=len(x),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz],p=met(np.round((q-mn)/sz*65535).astype('<u2')),q=met(np.concatenate(nor).astype('i1')),c=met(cc),x=met(x.astype('<u2')));tri+=len(x)//3
json.dump(out,open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_loin.json','w'));z=gzip.compress(b''.join(bu),9);open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_loin.bin.gz','wb').write(z)
# white walls: every house whose render is pale and without colour gets one of the colours of its quarter
GAI=[[.96,.62,.40],[.98,.74,.42],[.88,.50,.42],[.62,.74,.86],[.70,.80,.62],[.97,.84,.58],[.90,.66,.60],[.72,.64,.80],[.94,.55,.34]];SAGE=[[.86,.74,.58],[.80,.66,.52],[.72,.76,.72],[.88,.70,.55],[.70,.74,.82]]
nb=0;blancs=set()
for b in J['bat']:
    w=mur.get(b['n']);b.pop('mur',None)
    if not w or re.match(r'chateau|cimetiere|barrage|mat_radio|controle|immeuble_garage|parc_|cour_',b['n']): continue
    t=sum(x[0] for x in w);l=sum(x[0]*x[1] for x in w)/t;s=sum(x[0]*x[2] for x in w)/t
    if l>.30 and s<.34:
        P=SAGE if b['lieu'] in('FORT-SILENCE','PORT-ROUILLE','BRAISE-NOIRE','TÔLE-FROIDE','NOIR-CORBEAU') else GAI;b['mur']=P[int(abs(b['x']*3+b['y']*7))%len(P)];nb+=1;blancs.add(b['n'])
json.dump(J,open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_carte.json','w'),ensure_ascii=False,separators=(',',':'));print('murs pales repeints',nb,'poses,',len(blancs),'modeles :',' '.join(sorted(blancs))[:700])
# which pack holds what
json.dump({n:[f['f'].split('/')[-1]] for n,f in F.items()},open(C+'/'+__import__('os').environ.get('PRET','pret')+'/m2_paquets.json','w'))
N=sum(out[b['n']]['ni']//3 for b in J['bat'] if b['n'] in out);print(len(out),'modeles',tri,'triangles,',N,'sur la carte, Mo',round(len(z)/1e6,2))
