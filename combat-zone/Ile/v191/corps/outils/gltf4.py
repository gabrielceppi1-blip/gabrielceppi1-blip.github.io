"""Reads a skinned glTF without Blender: points at the bind pose, corner data, bones, and the pose in which the author left the scene (fingers)."""
import json,struct,numpy as np,os
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class G:
    def __init__(s,f):
        if f.endswith('.glb'):
            b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; s.j=json.loads(b[20:20+n]); s.b=b[28+n:]
        else: s.j=json.load(open(f)); s.b=open(os.path.join(os.path.dirname(f),s.j['buffers'][0]['uri']),'rb').read()
        N=s.j['nodes']; s.par={c:i for i,n in enumerate(N) for c in n.get('children',[])}; s.nom=[n.get('name','') for n in N]; s.W={}
    def acc(s,i):
        a=s.j['accessors'][i]; v=s.j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); d=np.dtype(CT[a['componentType']]); n=NC[a['type']]; st=v.get('byteStride') or d.itemsize*n
        if st==d.itemsize*n: r=np.frombuffer(s.b,d,a['count']*n,o).reshape(-1,n)
        else: r=np.lib.stride_tricks.as_strided(np.frombuffer(s.b[o:o+st*(a['count']-1)+d.itemsize*n]+b'\0'*8,'u1'),(a['count'],d.itemsize*n),(st,1)).copy().view(d).reshape(-1,n)
        r=r.astype(float); return r/{'i1':127,'u1':255,'<i2':32767,'<u2':65535}[CT[a['componentType']]] if a.get('normalized') else r
    def loc(s,i):
        n=s.j['nodes'][i]
        if 'matrix' in n: return np.array(n['matrix'],float).reshape(4,4).T
        t,q,c=np.array(n.get('translation',[0,0,0]),float),n.get('rotation',[0,0,0,1]),np.array(n.get('scale',[1,1,1]),float); x,y,z,w=q; R=np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]]); M=np.eye(4); M[:3,:3]=R*c; M[:3,3]=t; return M
    def monde(s,i):
        if i not in s.W: s.W[i]=(s.monde(s.par[i]) if i in s.par else np.eye(4))@s.loc(i)
        return s.W[i]
    def peau(s,k=0):
        """Names of the joints, their matrices at the bind pose, and in the scene."""
        q=s.j['skins'][k]; ib=s.acc(q['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); return [s.nom[i] for i in q['joints']],np.linalg.inv(ib),np.array([s.monde(i) for i in q['joints']]),ib
    def prims(s):
        for m in s.j['meshes']:
            for p in m['primitives']: A=p['attributes']; yield s.j['materials'][p['material']]['name'],{k:s.acc(A[k]) for k in('POSITION','NORMAL','TEXCOORD_0','JOINTS_0','WEIGHTS_0') if k in A},s.acc(p['indices']).reshape(-1,3).astype(int)
