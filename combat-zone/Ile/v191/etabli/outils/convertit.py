"""Models of the workbench: glTF (CC BY, CC0) -> f/etabli.json, f/etabli.bin, f/etabli_*.webp. Metres, y up, front towards +z, feet at y=0. blender/env/bin/python -I outils/convertit.py [names…]"""
import json,math,os,sys,struct,io
import numpy as np
from PIL import Image,ImageFilter
Image.MAX_IMAGE_PIXELS=None
D='/tmp/claude-0/s/676820219990/scratchpad/v191/etabli/';M=D+'modeles/m/';F=D+'f/'
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def rot(x=0,y=0,z=0):
    x,y,z=[math.radians(a) for a in(x,y,z)];cx,sx,cy,sy,cz,sz=math.cos(x),math.sin(x),math.cos(y),math.sin(y),math.cos(z),math.sin(z)
    return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
def lis(d):
    """Every primitive in the world of the file: (P,N,U,material name, node name)"""
    J=json.load(open(M+d+'/scene.gltf'));B=[open(M+d+'/'+b['uri'],'rb').read() for b in J['buffers']]
    def acc(i):
        a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];t=CT[a['componentType']];c=NC[a['type']];o=v.get('byteOffset',0)+a.get('byteOffset',0);s=v.get('byteStride',0);z=np.dtype(t).itemsize*c
        if s and s!=z:
            r=np.frombuffer(B[v['buffer']],np.uint8,count=s*(a['count']-1)+z,offset=o);r=np.stack([r[k:k+z] for k in range(0,s*a['count'],s)]);r=r.copy().view(t).reshape(-1,c)
        else:r=np.frombuffer(B[v['buffer']],t,count=a['count']*c,offset=o).reshape(-1,c)
        r=r.astype(np.float32 if t==np.float32 or a.get('normalized') else r.dtype)
        if a.get('normalized'):r=r/np.iinfo(t).max
        return r
    L=[]
    def va(i,W):
        n=J['nodes'][i]
        if 'matrix' in n:m=np.array(n['matrix']).reshape(4,4).T
        else:
            m=np.eye(4);q=n.get('rotation',[0,0,0,1]);x,y,z,w=q;R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]);m[:3,:3]=R*np.array(n.get('scale',[1,1,1]));m[:3,3]=n.get('translation',[0,0,0])
        W=W@m
        if 'mesh' in n:
            for p in J['meshes'][n['mesh']]['primitives']:
                at=p['attributes'];P=acc(at['POSITION']).astype(np.float64);N=acc(at['NORMAL']).astype(np.float64) if 'NORMAL' in at else np.zeros_like(P);U=acc(at['TEXCOORD_0']).astype(np.float64) if 'TEXCOORD_0' in at else np.zeros((len(P),2));I=acc(p['indices']).ravel().astype(np.int64)
                R=W[:3,:3];P=P@R.T+W[:3,3];N=N@np.linalg.inv(R);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
                if np.linalg.det(R)<0:I=I.reshape(-1,3)[:,::-1].ravel()
                L.append(dict(P=P,N=N,U=U,I=I,m=J['materials'][p['material']].get('name') if 'material' in p else '',k=n.get('name','')))
        for c in n.get('children',[]):va(c,W)
    for r in J['scenes'][J.get('scene',0)]['nodes']:va(r,np.eye(4))
    return J,L
def moins(o,want):
    n=len(o['I'])//3
    if n<=want:return o
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True);P,U,I=o['P'],o['U'],o['I'];me=bpy.data.meshes.new('x');me.from_pydata(P.tolist(),[],I.reshape(-1,3).tolist());uv=me.uv_layers.new();uv.data.foreach_set('uv',U[I].ravel().astype(np.float32))
    import bmesh
    b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=float(np.ptp(P,0).max())*2e-5);b.to_mesh(me);b.free()
    q=bpy.data.objects.new('x',me);bpy.context.scene.collection.objects.link(q);d=q.modifiers.new('d','DECIMATE');d.ratio=want/len(me.polygons);q=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    q.polygons.foreach_set('use_smooth',[True]*len(q.polygons));q.set_sharp_from_angle(angle=o.get('angle',.8));q.calc_loop_triangles();k=len(q.loop_triangles);li=np.empty(k*3,np.int32);q.loop_triangles.foreach_get('loops',li);vi=np.empty(len(q.loops),np.int32);q.loops.foreach_get('vertex_index',vi);co=np.empty(len(q.vertices)*3,np.float32);q.vertices.foreach_get('co',co);no=np.empty(len(q.loops)*3,np.float32);q.corner_normals.foreach_get('vector',no);u=np.empty(len(q.loops)*2,np.float32);q.uv_layers[0].data.foreach_get('uv',u)
    return {**o,'P':co.reshape(-1,3)[vi][li].astype(float),'N':no.reshape(-1,3)[li].astype(float),'U':u.reshape(-1,2)[li].astype(float),'I':np.arange(k*3)}
blob=bytearray()
def store(a):
    while len(blob)%4:blob.append(0)
    k=len(blob);blob.extend(a.tobytes());return k
def emballe(m,o):
    P,N,U=[o[k][o['I']].astype(np.float32) for k in 'PNU'];q=np.concatenate([np.round(P,5),np.round(N,2),np.round(U,5)],1);_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
    # order of the triangles kept, points renumbered in the order they are met (better for the graphics card)
    first=np.full(len(f),1<<60);np.minimum.at(first,inv,np.arange(len(inv)));od=np.argsort(first);rk=np.empty(len(f),np.int64);rk[od]=np.arange(len(f));f=f[od];inv=rk[inv]
    P,N,U=P[f],N[f],U[f];mn,sz=P.min(0),np.maximum(np.ptp(P,0),1e-6);um,us=U.min(0),np.maximum(np.ptp(U,0),1e-6)
    nn=np.zeros((len(P),4),np.int8);nn[:,:3]=np.round(np.clip(N,-1,1)*127);pp=np.zeros((len(P),4),np.uint16);pp[:,:3]=np.round((P-mn)/sz*65535);ix=inv.astype(np.uint32 if len(P)>65535 else np.uint16)
    return dict(m=m,n=len(P),i=len(ix),w=int(ix.dtype==np.uint32),p=store(pp),r=store(nn),u=store(np.round((U-um)/us*65535).astype(np.uint16)),x=store(ix),mn=[round(float(v),6) for v in mn],sz=[round(float(v),6) for v in sz],um=[round(float(v),6) for v in um],us=[round(float(v),6) for v in us])
OBJ={};MAT={}
def image(p,s,mode='RGB'):
    i=Image.open(p).convert(mode);return i if max(i.size)<=s else i.resize((s,round(s*i.size[1]/i.size[0])),Image.LANCZOS)
def matiere(name,d,J=None,mat=None,sc=2048,sn=2048,sa=1024,q=(82,80,76),fait=None,**k):
    """sc sn sa: sizes of colour, relief and shade-roughness-metal; fait: a last touch on (colour, arm) in 0..1"""
    if isinstance(d,dict):T=d
    else:
        g=next(m for m in J['materials'] if m.get('name')==mat) if mat else J['materials'][0];im=lambda t:M+d+'/'+__import__('urllib.parse').parse.unquote(J['images'][J['textures'][t['index']]['source']]['uri']) if t else None;b=g.get('pbrMetallicRoughness',{});T=dict(col=im(b.get('baseColorTexture')),nor=im(g.get('normalTexture')),arm=im(b.get('metallicRoughnessTexture')),occ=im(g.get('occlusionTexture')))
    c=np.asarray(image(T['col'],sc)).astype(np.float32)/255;a=np.asarray(image(T['arm'],sa)).astype(np.float32)/255 if T.get('arm') else None
    if a is not None and T.get('occ') and T['occ']!=T['arm']:a=a.copy();a[...,0]=np.asarray(image(T['occ'],sa).resize(a.shape[1::-1]))[...,0]/255
    elif a is not None and not T.get('occ') and not T.get('plein'):a=a.copy();a[...,0]=1
    if fait:c,a=fait(c,a)
    o=dict(k);n='etabli_'+name
    def w(x,s,ql):Image.fromarray(np.clip(np.round(x*255),0,255).astype(np.uint8)).save(F+n+'_'+s+'.w',format='WEBP',quality=ql,method=5);os.replace(F+n+'_'+s+'.w',F+n+'_'+s+'.webp');return n+'_'+s+'.webp'
    o['c']=w(c,'col',q[0])
    if T.get('nor'):o['n']=w(np.asarray(image(T['nor'],sn)).astype(np.float32)/255,'nor',q[1])
    if a is not None:o['a']=w(a,'arm',q[2])
    MAT[name]=o;print('MAT',name,{s:os.path.getsize(F+o[s])//1024 for s in 'cna' if s in o},flush=True)
def objet(name,L,mat,R=(0,0,0),dim=None,axe=0,want=1e9,pose='sol',angle=.8):
    """L: primitives; mat: name or {name in the file: name here}; R turned first (degrees); dim: length in metres along axis axe after the turn."""
    r=rot(*R);g=lambda m:mat if isinstance(mat,str) else mat[m];Q=[]
    for m in dict.fromkeys(g(o['m']) for o in L):
        S=[o for o in L if g(o['m'])==m];n=0;I=[]
        for o in S:I.append(o['I']+n);n+=len(o['P'])
        Q.append(dict(P=np.concatenate([o['P'] for o in S])@r.T,N=np.concatenate([o['N'] for o in S])@r.T,U=np.concatenate([o['U'] for o in S]),I=np.concatenate(I),m=m,angle=angle))
    A=np.concatenate([o['P'][o['I']] for o in Q]);mn,mx=A.min(0),A.max(0);k=(dim/(mx-mn)[axe]) if dim else 1;c=(mn+mx)/2
    if pose=='sol':c[1]=mn[1]
    T=sum(len(o['I']) for o in Q)//3
    for o in Q:o['P']=(o['P']-c)*k
    Q=[moins(o,want*len(o['I'])/3/T) for o in Q];OBJ[name]=[emballe(o['m'],o) for o in Q];print('OBJ',name,'taille',((mx-mn)*k).round(3).tolist(),'tri',sum(len(o['I']) for o in Q)//3,flush=True)
def ecrit(nom='etabli'):
    json.dump(dict(o=OBJ,m=MAT),open(F+nom+'.j','w'),separators=(',',':'));os.replace(F+nom+'.j',F+nom+'.json');open(F+nom+'.b','wb').write(blob);os.replace(F+nom+'.b',F+nom+'.bin');t=len(blob)+sum(os.path.getsize(F+v) for m in MAT.values() for k,v in m.items() if k in 'cna' and isinstance(v,str));print('TOTAL',len(blob)//1024,'Ko de points,',t//1024,'Ko en tout')
