"""triangles des voies posees (m2_voies.bin.gz) : routes, trottoirs, ponts, rails"""
import gzip,json,numpy as np
def voies(PR,mots=None):
    B=gzip.open(PR+'m2_voies.bin.gz').read();O=[];M=[]
    for v in json.load(open(PR+'m2_voies.json')):
        k=v['n'].split()[0]
        if not v['nv'] or (mots and k not in mots): continue
        w=4 if v.get('w') else 2
        q=np.frombuffer(B[v['p']:v['p']+v['nv']*6],'<u2').reshape(-1,3)/65535.*np.array(v['sz'])+np.array(v['mn']);i=np.frombuffer(B[v['x']:v['x']+v['ni']*w],'<u4' if w==4 else '<u2').reshape(-1,3);T=np.stack([q[:,0],-q[:,2],q[:,1]],-1)[i];O.append(T.astype(np.float32));M+=[k]*len(T)
    return np.concatenate(O),np.array(M)
