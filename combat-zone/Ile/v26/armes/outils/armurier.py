"""Tools of the gunsmith: islands of a file picked by number (outils/iles.py), put at true size, thinned, written like outils.write()."""
import bpy,bmesh,json,math,os,sys
import numpy as np
from mathutils import Matrix
from PIL import Image,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/v26/armes';OUT=D+'/sortie';os.makedirs(OUT+'/t',exist_ok=True)
T=Matrix.Translation;S=lambda k:Matrix.Scale(k,4)
def turn(a,ax='Z'):return Matrix.Rotation(math.radians(a),4,ax)
def ouvre(u):
    """Every island of the file: list of (triangles P, N, U in the world of the file, material name), same numbers as iles.py."""
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'{D}/dl/{u}/m.glb');bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();L=[]
    for o in [o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Icosphere') and len(o.data.materials) and len(o.data.uv_layers)]:
        b=bmesh.new();b.from_mesh(o.data);b.transform(o.matrix_world);b.faces.ensure_lookup_table();own=b.faces.layers.int.new('own')
        for f in b.faces:f[own]=f.index
        bmesh.ops.triangulate(b,faces=b.faces[:]);bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=max(o.dimensions)*1e-5);b.faces.ensure_lookup_table();seen=set();lab=np.full(len(o.data.polygons),-1);n=0;base=len(L)
        for q in b.faces:
            if q.index in seen:continue
            st=[q];seen.add(q.index)
            while st:
                x=st.pop();lab[x[own]]=n
                for v in x.verts:
                    for y in v.link_faces:
                        if y.index not in seen:seen.add(y.index);st.append(y)
            n+=1
        b.free();e=o.evaluated_get(dg);m=e.to_mesh();assert len(m.polygons)==len(lab),o.name
        m.calc_loop_triangles();k=len(m.loop_triangles);li=np.empty(k*3,np.int32);m.loop_triangles.foreach_get('loops',li);pi=np.empty(k,np.int32);m.loop_triangles.foreach_get('polygon_index',pi)
        vi=np.empty(len(m.loops),np.int32);m.loops.foreach_get('vertex_index',vi);co=np.empty(len(m.vertices)*3,np.float32);m.vertices.foreach_get('co',co);no=np.empty(len(m.loops)*3,np.float32);m.corner_normals.foreach_get('vector',no);uv=np.zeros(len(m.loops)*2,np.float32);m.uv_layers[0].data.foreach_get('uv',uv)
        W=np.array(o.matrix_world);P=co.reshape(-1,3)[vi][li]@W[:3,:3].T+W[:3,3];N=no.reshape(-1,3)[li]@np.linalg.inv(W[:3,:3]);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);U=uv.reshape(-1,2)[li]
        if np.linalg.det(W[:3,:3])<0:N=-N*0+N
        g=lab[pi];mt=o.data.materials[0].name
        for i in range(n):q=np.repeat(g==i,3);L.append((P[q],N[q],U[q],mt))
    return L
ASSETS={};MATS={}
def place(L,M,ids):
    m=np.array(M);R=m[:3,:3];I=np.linalg.inv(R);o=[]
    for i in ids:
        P,N,U,k=L[i];n=N@I;n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);o.append((P@R.T+m[:3,3],n,U,k))
    return o
def moins(parts,want):
    """Fewer triangles for pieces of one material: welded, collapsed, edges marked again by angle."""
    P=np.concatenate([p[0] for p in parts]);U=np.concatenate([p[2] for p in parts]);N0=np.concatenate([p[1] for p in parts]);n=len(P)//3
    if n<=want:return P,N0,U
    me=bpy.data.meshes.new('x');me.from_pydata(P.tolist(),[],[(i*3,i*3+1,i*3+2) for i in range(n)]);uv=me.uv_layers.new();uv.data.foreach_set('uv',U.ravel().astype(np.float32))
    b=bmesh.new();b.from_mesh(me);bmesh.ops.remove_doubles(b,verts=b.verts[:],dist=2e-5);b.to_mesh(me);b.free()
    o=bpy.data.objects.new('x',me);bpy.context.scene.collection.objects.link(o);d=o.modifiers.new('d','DECIMATE');d.ratio=want/len(me.polygons);q=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    q.polygons.foreach_set('use_smooth',[True]*len(q.polygons));q.set_sharp_from_angle(angle=.75);q.calc_loop_triangles();k=len(q.loop_triangles);li=np.empty(k*3,np.int32);q.loop_triangles.foreach_get('loops',li);vi=np.empty(len(q.loops),np.int32);q.loops.foreach_get('vertex_index',vi);co=np.empty(len(q.vertices)*3,np.float32);q.vertices.foreach_get('co',co);no=np.empty(len(q.loops)*3,np.float32);q.corner_normals.foreach_get('vector',no);u=np.empty(len(q.loops)*2,np.float32);q.uv_layers[0].data.foreach_get('uv',u)
    return co.reshape(-1,3)[vi][li],no.reshape(-1,3)[li],u.reshape(-1,2)[li]
def objet(name,parts,mats,near,far=0,small=.022):
    """parts: from place(); mats: name of the file's material -> name in the game (or one name)."""
    g=lambda k:mats if isinstance(mats,str) else mats[k];A=ASSETS[name]={};n=sum(len(p[0])//3 for p in parts)
    for layer,want in(('near',near),('far',far)):
        if not want:continue
        Q=parts if layer=='near' else [p for p in parts if np.ptp(p[0],0).max()>small] or parts;n=sum(len(p[0])//3 for p in Q)
        for k in dict.fromkeys(g(p[3]) for p in Q):
            q=[p for p in Q if g(p[3])==k];c=sum(len(p[0])//3 for p in q);A.setdefault(layer,[]).append((k,*moins(q,c if n<=want else max(16,int(want*c/n)))))
    P=np.concatenate([x[1] for x in A['near']]);print('PIECE',name,(P.min(0)*100).round(2).tolist(),(P.max(0)*100).round(2).tolist(),{l:sum(len(x[1])//3 for x in v) for l,v in A.items()},flush=True)
def tour(prof,m,y0=0,z0=0,k=20):
    """A turned part along the barrel: prof = [(y, radius)…]; painted with one spot u,v of the picture of m."""
    name,(u,v)=m;P=[];N=[]
    for (a,r),(b,s) in zip(prof,prof[1:]):
        for i in range(k):
            t=[2*math.pi*(i+j)/k for j in(0,1)];q=[(math.cos(t[0])*r,a,math.sin(t[0])*r),(math.cos(t[1])*r,a,math.sin(t[1])*r),(math.cos(t[1])*s,b,math.sin(t[1])*s),(math.cos(t[0])*s,b,math.sin(t[0])*s)];sl=(r-s)/max(1e-6,math.hypot(b-a,r-s));c=(b-a)/max(1e-6,math.hypot(b-a,r-s)) if b!=a else 0
            nn=[(math.cos(x)*c,sl,math.sin(x)*c) for x in(t[0],t[1],t[1],t[0])]
            for j in(0,1,2,0,2,3):P.append((q[j][0],q[j][1]+y0,q[j][2]+z0));N.append(nn[j])
    P=np.array(P,np.float32);N=np.array(N,np.float32);U=np.stack([u+np.arctan2(P[:,2]-z0,P[:,0])*.004,v+(P[:,1]-y0)*.10],1).astype(np.float32);return P,N,U,name
def matiere(name,col,nor=None,arm=None,gain=1.,tint=(1,1,1),size=2048,mots=None,arme=None,fait=None,lisse=None):
    """mots: boxes in 0..1 of the picture where writings or drawings are wiped; arme: makes shade/roughness/metal from the colour when the file has none; fait: any last touch on the arrays."""
    p=f'{OUT}/t/{name.replace(" ","")}';rd=lambda f,s:np.asarray(Image.open(f).convert('RGB').resize((s,s),Image.LANCZOS)).astype(np.float32);s=min(size,Image.open(col).size[0]);c=rd(col,s);r=rd(arm,s) if arm else None
    if arme:r=arme(c)
    if fait:c,r=fait(c,r)
    for x0,y0,x1,y1 in mots or []:
        a,b,d,e=[int(v*s) for v in(x0,y0,x1,y1)];q=c[b:e,a:d];sm=np.asarray(Image.fromarray(q.astype(np.uint8)).filter(ImageFilter.MedianFilter(31))).astype(np.float32);w=np.abs(q-sm).max(2)>14;w=np.asarray(Image.fromarray((w*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1))).astype(np.float32)[...,None]/255;c[b:e,a:d]=q*(1-w)+sm*w
    c=np.clip(c*gain*np.array(tint),0,255);Image.fromarray(c.astype(np.uint8)).save(p+'_col.png');MATS[name]=dict(couleur=p+'_col.png',rugosite=.5,metal=1.,verre=False)
    def uni(a,plat=None):
        for x0,y0,x1,y1 in lisse or []:
            n=a.shape[0];b0,b1,d0,d1=[int(v*n) for v in(y0,y1,x0,x1)];q=Image.fromarray(np.clip(a[b0:b1,d0:d1],0,255).astype(np.uint8));m=np.asarray(q.filter(ImageFilter.MedianFilter(41)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32);e=np.minimum(np.minimum(np.arange(b1-b0),np.arange(b1-b0)[::-1])[:,None],np.minimum(np.arange(d1-d0),np.arange(d1-d0)[::-1])[None])/4.;e=np.clip(e,0,1)[...,None];a[b0:b1,d0:d1]=a[b0:b1,d0:d1]*(1-e)+m*e
        return a
    if r is not None:r=uni(r)
    if nor:Image.fromarray(uni(rd(nor,min(1024,s))).astype(np.uint8)).save(p+'_nor.png');MATS[name]['relief']=p+'_nor.png'
    if r is not None:Image.fromarray(np.clip(r,0,255).astype(np.uint8)).save(p+'_arm.png');MATS[name]['rugosite_metal']=p+'_arm.png'
    return name
blob=bytearray()
def store(a):
    while len(blob)%4:blob.append(0)
    k=len(blob);blob.extend(a.tobytes());return k
def emballe(m,P,N,U):
    P,N,U=[np.asarray(x,np.float32) for x in(P,N,U)];q=np.concatenate([np.round(P,4),np.round(N,1),np.round(U,4)],1);_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();c=P[f];u=U[f].copy();u[:,1]=1-u[:,1];mn,mx=c.min(0),c.max(0);sz=np.maximum(mx-mn,1e-5);ps=np.zeros((len(c),4),np.uint16);ps[:,:3]=np.round((c-mn)/sz*65535);nn=np.zeros((len(c),4),np.int8);nn[:,:3]=np.round(np.clip(N[f],-1,1)*127);ix=inv.astype(np.uint32 if len(c)>65535 else np.uint16)
    return dict(m=m,n=len(c),i=len(ix),w=int(ix.dtype==np.uint32),p=store(ps),r=store(nn),u=store(u),x=store(ix),mn=[float(v) for v in mn],sz=[float(v) for v in sz])
def ecrit(name):
    out={k:dict(parts={l:[emballe(*x) for x in v] for l,v in a.items()},col=dict(n=0,p=store(np.zeros((0,9),np.float32))),lamps=[]) for k,a in ASSETS.items()}
    json.dump(dict(assets=out,mats=MATS),open(f'{OUT}/{name}.json','w'),separators=(',',':'));open(f'{OUT}/{name}.bin','wb').write(blob);print('octets',len(blob))
