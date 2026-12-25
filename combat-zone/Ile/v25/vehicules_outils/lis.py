"""Reads a gltf without Blender. Axes given back: those of our packs: x right, y towards the front of the vehicle, z up, metres."""
import json,os,numpy as np
T={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32};K={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def quat(q):
    x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def lis(d):
    g=json.load(open(d+'/scene.gltf'));B=[open(d+'/'+b['uri'],'rb').read() for b in g['buffers']]
    def acc(i):
        a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];t=T[a['componentType']];k=K[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride');z=np.dtype(t).itemsize*k;b=B[v['buffer']]
        if s and s!=z:r=np.stack([np.frombuffer(b,t,k,o+s*j) for j in range(a['count'])])
        else:r=np.frombuffer(b,t,a['count']*k,o).reshape(-1,k)
        r=r.astype(np.float64) if t==np.float32 else r
        if a.get('normalized'):r=r/np.iinfo(t).max
        return r
    R=[];N=g['nodes']
    def va(i,M):
        n=N[i];m=np.eye(4)
        if 'matrix' in n:m=np.array(n['matrix']).reshape(4,4).T
        else:
            if 'scale' in n:m[:3,:3]=np.diag(n['scale'])
            if 'rotation' in n:m[:3,:3]=quat(n['rotation'])@m[:3,:3]
            if 'translation' in n:m[:3,3]=n['translation']
        M=M@m
        if 'mesh' in n:
            for p in g['meshes'][n['mesh']]['primitives']:
                P=acc(p['attributes']['POSITION'])@M[:3,:3].T+M[:3,3];n3=np.linalg.inv(M[:3,:3]).T;Q=acc(p['attributes']['NORMAL'])@n3.T if 'NORMAL' in p['attributes'] else np.zeros_like(P);Q/=np.maximum(np.linalg.norm(Q,axis=1,keepdims=True),1e-9);U=acc(p['attributes']['TEXCOORD_0']) if 'TEXCOORD_0' in p['attributes'] else np.zeros((len(P),2));F=acc(p['indices']).reshape(-1,3).astype(np.int64) if 'indices' in p else np.arange(len(P)).reshape(-1,3)
                if np.linalg.det(M[:3,:3])<0:F=F[:,::-1]
                R.append(dict(n=n.get('name',''),m=g['materials'][p['material']]['name'] if 'material' in p else '',P=np.stack([P[:,0],-P[:,2],P[:,1]],1),N=np.stack([Q[:,0],-Q[:,2],Q[:,1]],1),U=U[:,:2].copy(),F=F))
        for c in n.get('children',[]):va(c,M)
    for i in g['scenes'][g.get('scene',0)]['nodes']:va(i,np.eye(4))
    return R
if __name__=='__main__':
    import sys
    for d in sys.argv[1:]:
        R=lis(d);P=np.concatenate([r['P'] for r in R]);print('==',d,len(R),sum(len(r['F']) for r in R),P.min(0).round(3),P.max(0).round(3))
        for r in R:print('  ',r['n'][:46],'|',r['m'][:20],len(r['F']),r['P'].min(0).round(2).tolist(),r['P'].max(0).round(2).tolist())
