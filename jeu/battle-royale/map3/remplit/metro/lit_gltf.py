"""lit_gltf.py : lit un scene.gltf en numpy (triangles monde z en haut, matiere, uv)"""
import json,numpy as np
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'};NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
def lit(d):
    j=json.load(open(d+'/scene.gltf'));B=[open(d+'/'+b['uri'],'rb').read() for b in j['buffers']]
    def acc(i):
        a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];t=np.dtype(CT[a['componentType']]);n=NC[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride') or t.itemsize*n
        r=np.lib.stride_tricks.as_strided(np.frombuffer(B[v['buffer']],'u1',offset=o,count=s*(a['count']-1)+t.itemsize*n),(a['count'],t.itemsize*n),(s,1));return np.frombuffer(r.tobytes(),t).reshape(-1,n)
    O=[]
    def va(k,M):
        n=j['nodes'][k]
        if 'matrix' in n: m=np.array(n['matrix']).reshape(4,4).T
        else:
            x,y,z,w=n.get('rotation',[0,0,0,1]);m=np.eye(4);m[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])*np.array(n.get('scale',[1,1,1]));m[:3,3]=n.get('translation',[0,0,0])
        M=M@m
        if 'mesh' in n:
            for p in j['meshes'][n['mesh']]['primitives']:
                A=p['attributes'];V=acc(A['POSITION'])@M[:3,:3].T+M[:3,3];N=acc(A['NORMAL'])@np.linalg.inv(M[:3,:3]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;U=acc(A['TEXCOORD_0']) if 'TEXCOORD_0' in A else np.zeros((len(V),2));I=acc(p['indices'])[:,0].reshape(-1,3) if 'indices' in p else np.arange(len(V)).reshape(-1,3)
                Y=np.array([[1,0,0],[0,0,-1],[0,1,0.]]);T=np.concatenate([V@Y.T,N@Y.T,U],1)[I];O.append((n.get('name') or j['meshes'][n['mesh']].get('name',''),j['materials'][p['material']]['name'],T if np.linalg.det(M[:3,:3])>0 else T[:,::-1]))
        for c in n.get('children',[]): va(c,M)
    for k in j['scenes'][j.get('scene',0)]['nodes']: va(k,np.eye(4))
    return j,O
