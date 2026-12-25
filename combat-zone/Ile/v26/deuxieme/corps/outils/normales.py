"""normales.py <x.json> <x.bin> : a point without a normal (0,0,0) makes a triangle that is not a number: a white flash in the picture. Gives it the normal of its triangles (or of its nearest point). Writes a new file, put in place by rename (the data are shared links). Run after paquet.py; `voir` as a third word only counts."""
import json,sys,os,numpy as np
j=json.load(open(sys.argv[1]));b=bytearray(open(sys.argv[2],'rb').read());tot=0
for n,g in j['gens'].items():
    for l,r in enumerate(g['lod']):
        S,nv=r.get('S',20),r['nv'];a=np.frombuffer(b,np.uint8,nv*S,r['v']).reshape(nv,S);P=a[:,:6].copy().view('<i2').astype(float);N=a[:,8:11].copy().view(np.int8).astype(float);mal=np.where((N**2).sum(1)<900)[0]
        if not len(mal): continue
        F=np.frombuffer(b,'<u4' if r.get('big') else '<u2',r['ni'],r['i']).reshape(-1,3);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);A=np.zeros((nv,3))
        for k in range(3): np.add.at(A,F[:,k],f)
        bon=np.setdiff1d(np.arange(nv),mal)
        for i in mal:
            v=A[i];q=np.linalg.norm(v)
            if q<1e-6: v=N[bon[((P[bon]-P[i])**2).sum(1).argmin()]];q=np.linalg.norm(v)
            b[r['v']+i*S+8:r['v']+i*S+11]=np.clip(np.round(v/q*127),-127,127).astype(np.int8).tobytes()
        tot+=len(mal);print(n,'niveau',l,':',len(mal),'sur',nv)
print('normales refaites',tot)
if tot and 'voir' not in sys.argv: open(sys.argv[2]+'.t','wb').write(b);os.replace(sys.argv[2]+'.t',sys.argv[2])
