"""memoire.py <photo.heapsnapshot> : qui garde les gros tampons (etape memoire.cjs). Remonte de chaque JSArrayBufferData a l'ArrayBuffer, au tableau, puis au premier objet qui a un nom."""
import sys,json,re,collections,numpy as np
t=open(sys.argv[1],encoding='utf8',errors='replace').read();M=json.JSONDecoder().raw_decode(t[t.index('{',t.index('"meta"')):])[0]
def liste(k):
    a=t.index('"%s":['%k)+len(k)+4;return np.fromstring(t[a:t.index(']',a)].replace('\n',''),dtype=np.int64,sep=',')
S=json.JSONDecoder().raw_decode(t[t.index('"strings":')+10:].lstrip())[0]
nf,ef=M['node_fields'],M['edge_fields'];N=liste('nodes').reshape(-1,len(nf));A=liste('edges').reshape(-1,len(ef));del t
nom=N[:,nf.index('name')];taille=N[:,nf.index('self_size')];nb=N[:,nf.index('edge_count')];de=np.repeat(np.arange(len(N)),nb);vers=A[:,ef.index('to_node')]//len(nf);et=A[:,ef.index('type')];en=A[:,ef.index('name_or_index')];ET=M['edge_types'][0]
o=np.argsort(vers,kind='stable');vs=vers[o];deb=np.searchsorted(vs,np.arange(len(N)));fin=np.searchsorted(vs,np.arange(len(N)),side='right')
def parents(i): return [(de[e],ET[et[e]],(S[en[e]] if ET[et[e]] not in('element','hidden') else '#')) for e in o[deb[i]:fin[i]]]
B=[i for i in np.nonzero(taille>20000)[0] if S[nom[i]] in('system / JSArrayBufferData','ArrayBuffer') or 'ArrayBufferData' in S[nom[i]]];print(len(B),'tampons',round(taille[B].sum()/1e6),'Mo ; tas',round(taille.sum()/1e6))
C=collections.Counter();K=collections.Counter()
for i in B:
    x=i;ch=[]
    for _ in range(9):
        P=[q for q in parents(x) if q[1] in('property','context','element','internal') and q[2] not in('__proto__','buffer') and S[nom[q[0]]]!='system / Map' and q[0]!=x] or [q for q in parents(x) if q[1]!='weak' and q[0]!=x]
        if not P:break
        q=sorted(P,key=lambda q:({'property':0,'context':1,'element':2,'internal':3}.get(q[1],4)))[0];ch.append(q[2]+'<'+S[nom[q[0]]][:22]);x=q[0]
    c=' '.join(ch[:7]);C[re.sub(r'\d+','n',c)]+=taille[i];K[re.sub(r'\d+','n',c)]+=1
for c,v in C.most_common(26): print(round(v/1e6,1),'Mo x',K[c],c[:230])
