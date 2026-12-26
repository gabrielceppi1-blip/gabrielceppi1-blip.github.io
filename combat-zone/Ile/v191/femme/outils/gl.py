"""glTF in, glTF out, with numpy only. Everything in the axes of the game (x right of the body, y up, forward -z)."""
import json,os,struct,sys,math,time
import numpy as np
from PIL import Image
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
unit=lambda v:v/np.maximum(1e-12,np.linalg.norm(v,axis=-1,keepdims=True))
def quat(q):
    x,y,z,w=q; return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
class G:
    def __init__(s,f):
        s.d=os.path.dirname(f)+'/'; s.j=json.load(open(f)); s.b=[open(s.d+b['uri'],'rb').read() for b in s.j['buffers']]; N=s.j['nodes']; s.M=[None]*len(N); s.L=[None]*len(N); s.pa=[-1]*len(N)
        for i,n in enumerate(N):
            m=np.eye(4)
            if 'matrix' in n: m=np.array(n['matrix'],float).reshape(4,4).T
            else: m[:3,:3]=quat(n.get('rotation',[0,0,0,1]))*np.array(n.get('scale',[1,1,1]),float); m[:3,3]=n.get('translation',[0,0,0])
            s.L[i]=m
            for c in n.get('children',[]): s.pa[c]=i
        def go(i,p):
            s.M[i]=p@s.L[i]
            for c in N[i].get('children',[]): go(c,s.M[i])
        for r in s.j['scenes'][s.j.get('scene',0)]['nodes']: go(r,np.eye(4))
    def acc(s,k):
        a=s.j['accessors'][k]; v=s.j['bufferViews'][a['bufferView']]; t=np.dtype(CT[a['componentType']]); n=NC[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',0) or t.itemsize*n; b=s.b[v['buffer']]
        if st==t.itemsize*n: r=np.frombuffer(b,t,a['count']*n,o).reshape(-1,n)
        else: r=np.lib.stride_tricks.as_strided(np.frombuffer(b,'u1',(a['count']-1)*st+t.itemsize*n,o),(a['count'],t.itemsize*n),(st,1)).copy().view(t).reshape(-1,n)
        return r.astype(float)/{'i1':127,'u1':255,'<i2':32767,'<u2':65535}[CT[a['componentType']]] if a.get('normalized') else r
    def prims(s):
        """Each piece: name, material, node, P,N,UV,F (own axes), J,W."""
        R=[]
        for i,n in enumerate(s.j['nodes']):
            if 'mesh' not in n: continue
            for p in s.j['meshes'][n['mesh']]['primitives']:
                a=p['attributes']; g=lambda k:s.acc(a[k]).astype(float) if k in a else None; q=s.pa[i]; R.append(dict(nom=n.get('name'),pere=s.j['nodes'][q].get('name') if q>=0 else '',mat=s.j['materials'][p['material']]['name'],i=i,skin=n.get('skin'),P=g('POSITION'),N=g('NORMAL'),U=g('TEXCOORD_0'),F=s.acc(p['indices']).reshape(-1,3).astype(int),J=s.acc(a['JOINTS_0']).astype(int) if 'JOINTS_0' in a else None,W=g('WEIGHTS_0')))
        return R
    def monde(s,p):
        m=s.M[p['i']]; P=p['P']@m[:3,:3].T+m[:3,3]; N=unit(p['N']@np.linalg.inv(m[:3,:3])) if p['N'] is not None else None; return P,N
TOUR=np.array([-1.,1,-1])  # glTF looks towards +z: half a turn about y, forward becomes -z
def ecrit(f,morceaux,double=True):
    """morceaux: [{P,N,U,F,c: picture file or colour, n, r, alpha, col(per point)}] -> f (.gltf + .bin); a turn so that +z is the front, as the bench likes it."""
    d=os.path.dirname(f)+'/'; b=bytearray(); j=dict(asset={'version':'2.0'},scene=0,scenes=[{'nodes':[]}],nodes=[],meshes=[],materials=[],accessors=[],bufferViews=[],textures=[],images=[],samplers=[{'magFilter':9729,'minFilter':9987,'wrapS':10497,'wrapT':10497}]); im={}
    def tex(x):
        if x not in im: im[x]=len(j['images']); j['images'].append({'uri':os.path.relpath(x,d)}); j['textures'].append({'source':im[x],'sampler':0})
        return {'index':im[x]}
    def met(a,t,ct,mm=False):
        while len(b)%4: b.append(0)
        o=len(b); b.extend(a.tobytes()); j['bufferViews'].append({'buffer':0,'byteOffset':o,'byteLength':a.nbytes}); q={'bufferView':len(j['bufferViews'])-1,'componentType':ct,'count':len(a) if t!='SCALAR' else a.size,'type':t}
        if mm: q['min']=a.min(0).tolist(); q['max']=a.max(0).tolist()
        j['accessors'].append(q); return len(j['accessors'])-1
    for k,m in enumerate(morceaux):
        if len(m['F'])==0: continue
        at={'POSITION':met((m['P']*TOUR).astype('<f4'),'VEC3',5126,True),'NORMAL':met((unit(m['N'])*TOUR).astype('<f4'),'VEC3',5126)}
        if m.get('U') is not None: at['TEXCOORD_0']=met(m['U'].astype('<f4'),'VEC2',5126)
        if m.get('col') is not None: at['COLOR_0']=met(m['col'].astype('<f4'),'VEC4' if m['col'].shape[1]==4 else 'VEC3',5126)
        M={'name':m.get('nom','m%d'%k),'doubleSided':double,'pbrMetallicRoughness':{'metallicFactor':m.get('metal',0),'roughnessFactor':m.get('rug',1)}}; p=M['pbrMetallicRoughness']
        if isinstance(m.get('c'),str): p['baseColorTexture']=tex(m['c'])
        elif m.get('c') is not None: p['baseColorFactor']=[*m['c'],1][:4]
        if m.get('r'): p['metallicRoughnessTexture']=tex(m['r'])
        if m.get('n'): M['normalTexture']=tex(m['n'])
        if m.get('alpha'): M['alphaMode']=m['alpha']; 
        if m.get('alpha')=='MASK': M['alphaCutoff']=m.get('seuil',.5)
        j['materials'].append(M); j['meshes'].append({'primitives':[{'attributes':at,'indices':met(m['F'].reshape(-1).astype('<u4'),'SCALAR',5125),'material':len(j['materials'])-1}]}); j['nodes'].append({'name':M['name'],'mesh':len(j['meshes'])-1}); j['scenes'][0]['nodes'].append(len(j['nodes'])-1)
    open(f[:-5]+'.bin','wb').write(b); j['buffers']=[{'uri':os.path.basename(f)[:-5]+'.bin','byteLength':len(b)}]; json.dump(j,open(f,'w'))
def composantes(F,n,P=None):
    """Pieces that hold together (points at the same place count as one)."""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    inv=np.arange(n)
    if P is not None: inv=np.unique(np.round(P/1e-5).astype(np.int64),axis=0,return_inverse=True)[1].reshape(-1)
    f=inv[F]; m=inv.max()+1; a=np.r_[f[:,0],f[:,1]]; b=np.r_[f[:,1],f[:,2]]; k,l=connected_components(coo_matrix((np.ones(len(a)),(a,b)),(m,m)),directed=False); return k,l[inv]
