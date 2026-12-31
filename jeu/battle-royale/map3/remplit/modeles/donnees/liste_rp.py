"""liste.py cle… : noeuds d'un modele : nom, triangles, boite (metres du fichier), matiere"""
import sys,json,numpy as np,struct
R='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles/sk/'
def noeuds(k,R=R):
    g=json.load(open(R+k+'/scene.gltf'));B=[open(R+k+'/'+b['uri'],'rb').read() for b in g['buffers']];O=[]
    def acc(i):
        a=g['accessors'][i];v=g['bufferViews'][a['bufferView']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];t={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=np.dtype(t).itemsize*n;st=v.get('byteStride',s)
        if st==s: return np.frombuffer(B[v['buffer']],t,a['count']*n,o).reshape(-1,n)
        return np.stack([np.frombuffer(B[v['buffer']],t,n,o+j*st) for j in range(a['count'])])
    def m(n):
        if 'matrix' in n: return np.array(n['matrix']).reshape(4,4).T
        M=np.eye(4);x,y,z,w=n.get('rotation',(0,0,0,1));M[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])*np.array(n.get('scale',(1,1,1)));M[:3,3]=n.get('translation',(0,0,0));return M
    def va(i,M,nom):
        n=g['nodes'][i];M=M@m(n);nom=n.get('name',nom) or nom
        if 'mesh' in n:
            for p in g['meshes'][n['mesh']]['primitives']:
                if p.get('mode',4)!=4: continue
                q=acc(p['attributes']['POSITION']).astype(float);q=q@M[:3,:3].T+M[:3,3];x=acc(p['indices']).ravel().astype(int) if 'indices' in p else np.arange(len(q));x=x[:len(x)//3*3].reshape(-1,3)
                nn=acc(p['attributes']['NORMAL']).astype(float)@np.linalg.inv(M[:3,:3]) if 'NORMAL' in p['attributes'] else np.zeros_like(q);uv=acc(p['attributes']['TEXCOORD_0']).astype(float) if 'TEXCOORD_0' in p['attributes'] else np.zeros((len(q),2))
                f=lambda a:np.stack([a[:,0],-a[:,2],a[:,1]],1);A=np.concatenate([f(q),f(nn),uv],1)[x];ma=p.get('material',-1)
                if np.linalg.det(M[:3,:3])<0: A=A[:,::-1]
                O.append(dict(nom=nom,A=A,m=ma,mat=g['materials'][ma].get('name','') if ma>=0 else ''))
        for c in n.get('children',[]): va(c,M,nom)
    for r in g['scenes'][g.get('scene',0)]['nodes']: va(r,np.eye(4),'')
    return g,O
if __name__=='__main__':
    for k in sys.argv[1:]:
        g,O=noeuds(k);print('##',k,sum(len(o['A']) for o in O),'tri',len(O),'pieces',[(i,m.get('name'),(m.get('pbrMetallicRoughness',{}).get('baseColorTexture') or {}).get('index'),[round(c,2) for c in m.get('pbrMetallicRoughness',{}).get('baseColorFactor',[])][:3]) for i,m in enumerate(g['materials'])][:14])
        for o in O[:44]:
            P=o['A'][...,:3].reshape(-1,3);print('  ',o['nom'][:34],len(o['A']),'m%d'%o['m'],P.min(0).round(2).tolist(),P.max(0).round(2).tolist())
