"""Lit et ecrit les paquets du jeu (positions u16x4, normales i8x4, uv f32x2, index u16/u32)."""
import json,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/'
def lit(p,B):
    Q=B[p['p']:p['p']+p['n']*8].view(np.uint16).reshape(-1,4)/65535.;R=B[p['r']:p['r']+p['n']*4].view(np.int8).reshape(-1,4)/127.
    U=B[p['u']:p['u']+p['n']*8].view(np.float32).reshape(-1,2);I=B[p['x']:p['x']+p['i']*(4 if p['w'] else 2)].view(np.uint32 if p['w'] else np.uint16).astype(int).reshape(-1,3)
    return Q[:,:3]*np.array(p['sz'])+np.array(p['mn']),R[:,:3],U,I,R[:,3],Q[:,3]
class Paquet:
    def __init__(s): s.o=bytearray();s.a={};s.m={}
    def met(s,a):
        while len(s.o)%4: s.o.append(0)
        r=len(s.o);s.o.extend(np.ascontiguousarray(a).tobytes());return r
    def part(s,m,V,N,U,I,sway,ao):
        V=np.asarray(V,float);mn=V.min(0);sz=np.maximum(V.max(0)-mn,1e-5);Q=np.zeros((len(V),4),np.uint16);Q[:,:3]=np.round((V-mn)/sz*65535);Q[:,3]=np.round(np.clip(ao,0,1)*65535)
        R=np.zeros((len(V),4),np.int8);N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);R[:,:3]=np.round(N*127);R[:,3]=np.round(np.clip(sway,0,1)*127);w=int(len(V)>65535)
        return dict(m=m,n=len(V),i=int(np.size(I)),w=w,p=s.met(Q),r=s.met(R),u=s.met(np.asarray(U,np.float32)),x=s.met(np.asarray(I).ravel().astype(np.uint32 if w else np.uint16)),mn=[float(v) for v in mn],sz=[float(v) for v in sz])
