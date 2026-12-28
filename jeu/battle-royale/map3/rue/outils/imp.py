"""imp.py : charge un modele gratuit (sk/<nom>) -> {matiere: triangles [n,3,8] (place, normale, image)} a la vraie taille, facade vers -y, centre en x et y, pose sur z=0"""
import bpy,re,numpy as np,math
SK='/tmp/claude-0/s/676820219990/scratchpad/equipes/libres/sk/'
def ouvre(src): bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=SK+src+'/scene.gltf');bpy.context.view_layer.update()
def vmonde(o): W=np.array(o.matrix_world);V=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',V);return V.reshape(-1,3)@W[:3,:3].T+W[:3,3]
def choisis(garde=None,sauf=None,boite=None):
    L=[]
    for o in bpy.context.scene.objects:
        if o.type!='MESH' or not len(o.data.vertices): continue
        if garde and not re.search(garde,o.name): continue
        if sauf and re.search(sauf,o.name): continue
        if boite:
            V=vmonde(o);c=(V.min(0)+V.max(0))/2
            if not(boite[0]<=c[0]<=boite[2] and boite[1]<=c[1]<=boite[3]): continue
        L.append(o)
    return L
def lit(o):
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();n=len(m.loop_triangles);W=np.array(o.matrix_world);V=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',V);V=V.reshape(-1,3)@W[:3,:3].T+W[:3,3]
    L=np.empty(n*3,int);m.loop_triangles.foreach_get('loops',L);Vi=np.empty(n*3,int);m.loop_triangles.foreach_get('vertices',Vi);N=np.empty(len(m.loops)*3);m.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)@np.linalg.inv(W[:3,:3]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    U=np.zeros((len(m.loops),2))
    if m.uv_layers.active: q=np.empty(len(m.loops)*2);m.uv_layers.active.data.foreach_get('uv',q);U=q.reshape(-1,2).copy();U[:,1]=1-U[:,1]
    I=np.empty(n,int);m.loop_triangles.foreach_get('material_index',I);A=np.concatenate([V[Vi],N[L],U[L]],1).reshape(-1,3,8);e.to_mesh_clear()
    if np.linalg.det(W[:3,:3])<0: A=A[:,::-1]
    return A,[(o.material_slots[i].material.name if i<len(o.material_slots) and o.material_slots[i].material else '-') for i in I]
def tout(O,cible=None):
    T={};tot=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in O)
    for o in O:
        [o.modifiers.remove(m) for m in list(o.modifiers) if m.type=='DECIMATE']
        nt=sum(len(p.vertices)-2 for p in o.data.polygons)
        if cible and cible/tot<.98 and nt>16: d=o.modifiers.new('d','DECIMATE');d.ratio=max(cible/tot,6/nt)
        A,K=lit(o);K=np.array(K)
        for k in set(K): T.setdefault(k,[]).append(A[K==k])
    return {k:np.concatenate(v) for k,v in T.items()}
def repere(T,tour,ech):
    g=math.radians(tour);c,s=math.cos(g),math.sin(g);R=np.array([[c,s,0],[-s,c,0],[0,0,1.]]);P=np.concatenate([a[...,:3].reshape(-1,3) for a in T.values()])@R;return R,ech,P.min(0),P.max(0)
def applique(T,F):
    R,e,a,b=F;O=np.array([(a[0]+b[0])/2,(a[1]+b[1])/2,a[2]]);o={}
    for k,A in T.items(): A=A.copy();A[...,:3]=(A[...,:3]@R-O)*e;A[...,3:6]=A[...,3:6]@R;o[k]=A
    return o
