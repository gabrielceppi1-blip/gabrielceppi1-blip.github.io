import bpy,json,math,sys,os,numpy as np
from mathutils import Vector,Matrix
bpy.ops.wm.open_mainfile(filepath='rue/rue.blend');sc=bpy.context.scene
man=json.load(open('rue/unity/materiaux.json'))
O=[o for o in sc.objects if o.type=='MESH']
# ---- light of the interior ----
INT=[o for o in O if o.name.startswith('INT_') and not o.name.startswith('INT_Rampe')]
P,UV,MI,N=[],[],[],[];mats=[]
for o in INT:
    m=o.data;M=o.matrix_world;mn=m.materials[0].name
    if mn not in mats:mats.append(mn)
    u=m.uv_layers[0].data
    for p in m.polygons:
        P.append([M@m.vertices[i].co for i in p.vertices]);UV.append([tuple(u[l].uv) for l in p.loop_indices]);MI.append(mats.index(mn));N.append((M.to_3x3()@p.normal).normalized())
SIZE=2048
dims=[((q[1]-q[0]).length,(q[3]-q[0]).length) for q in P]
def pack(d):
    r=[(max(1,math.ceil(a*d)),max(1,math.ceil(b*d))) for a,b in dims];order=sorted(range(len(r)),key=lambda i:-min(r[i]) if 0 else -r[i][1]);out=[None]*len(r);x=y=h=0
    for i in order:
        w,k=r[i][0]+4,r[i][1]+4
        if x+w>SIZE:x=0;y+=h;h=0
        if w>SIZE or y+k>SIZE:return None
        out[i]=(x+2,y+2,r[i][0],r[i][1]);x+=w;h=max(h,k)
    return out
lo,hi=4,60
while hi-lo>.4:
    m=(lo+hi)/2
    if pack(m):lo=m
    else:hi=m
rect=pack(lo);print('LUMIERE faces',len(P),'points par metre',round(lo,1))
me=bpy.data.meshes.new('interieur');me.from_pydata([v for q in P for v in q],[],[tuple(range(4*i,4*i+4)) for i in range(len(P))])
L2=[c for (x,y,w,h) in rect for c in ((x+.0)/SIZE,(y)/SIZE,(x+w)/SIZE,(y)/SIZE,(x+w)/SIZE,(y+h)/SIZE,(x)/SIZE,(y+h)/SIZE)]
me.uv_layers.new(name='L').data.foreach_set('uv',L2)
bm=bpy.data.materials.new('blanc');bm.use_nodes=True;im=bpy.data.images.new('lum',SIZE,SIZE,float_buffer=True,alpha=False);t=bm.node_tree.nodes.new('ShaderNodeTexImage');t.image=im;bm.node_tree.nodes.active=t
bm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.45,.42,.37,1)
me.materials.append(bm);bo=bpy.data.objects.new('interieur',me);sc.collection.objects.link(bo)
if 'lum' in sys.argv:
    for o in INT:o.hide_render=True
    sc.render.engine='CYCLES';sc.cycles.samples=int(sys.argv[1]);sc.cycles.max_bounces=4;sc.render.bake.margin=3;sc.render.bake.use_clear=True
    sc.cycles.sample_clamp_indirect=4
    bpy.context.view_layer.objects.active=bo;bo.select_set(True)
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'})
    a=np.empty(SIZE*SIZE*4,np.float32);im.pixels.foreach_get(a);np.save('web/lum.npy',a.reshape(SIZE,SIZE,4)[:,:,:3].astype(np.float16));json.dump(rect,open('web/rect.json','w'));print('LUMIERE ok',a.mean());sys.exit()
# ---- geometry ----
blob=bytearray();geo={};inst=[];col=[];col2=[]
def add(a):
    while len(blob)%4:blob.append(0)
    k=len(blob);blob.extend(a.tobytes());return k
def pieces(m):
    m.calc_loop_triangles();n=len(m.loop_triangles);nl=len(m.loops)
    if not n:return []
    li=np.empty(n*3,np.int32);m.loop_triangles.foreach_get('loops',li);mi=np.empty(n,np.int32);m.loop_triangles.foreach_get('material_index',mi)
    vi=np.empty(nl,np.int32);m.loops.foreach_get('vertex_index',vi);co=np.empty(len(m.vertices)*3,np.float32);m.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi]
    no=np.empty(nl*3,np.float32);m.corner_normals.foreach_get('vector',no);no=no.reshape(-1,3);uv=np.zeros(nl*2,np.float32)
    if m.uv_layers:(m.uv_layers.active or m.uv_layers[0]).data.foreach_get('uv',uv)
    uv=uv.reshape(-1,2);out=[]
    for k in np.unique(mi):
        l=li.reshape(-1,3)[mi==k].ravel();q=np.concatenate([np.round(co[l],4),np.round(no[l],1),np.round(uv[l],4)],1);_,first,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);s=l[first];inv=inv.ravel()
        c=co[s];uvs=uv[s].copy();uvs[:,1]=1-uvs[:,1]
        mn,mx=c.min(0),c.max(0);sz=np.maximum(mx-mn,1e-5);ps=np.zeros((len(s),4),np.uint16);ps[:,:3]=np.round((c-mn)/sz*65535)
        nn=np.zeros((len(s),4),np.int8);nn[:,:3]=np.round(no[s]*127)
        ix=inv.astype(np.uint32 if len(s)>65535 else np.uint16)
        mat=m.materials[k].name if m.materials else 'Cable'
        out.append(dict(m=mat,n=len(s),i=len(ix),w=int(ix.dtype==np.uint32),p=add(ps),r=add(nn),u=add(uvs.astype(np.float32)),x=add(ix),mn=[float(v) for v in mn],sz=[float(v) for v in sz]))
    return out
def tri(v,f,to=None):
    to=col if to is None else to
    for q in f:
        for i in range(1,len(q)-1):to.append([v[q[0]],v[q[i]],v[q[i+1]]])
BOX=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def obox(M,a,b,to=None):tri([M@Vector(c) for c in((a[0],a[1],a[2]),(b[0],a[1],a[2]),(b[0],b[1],a[2]),(a[0],b[1],a[2]),(a[0],a[1],b[2]),(b[0],a[1],b[2]),(b[0],b[1],b[2]),(a[0],b[1],b[2]))],BOX,to)
I=Matrix.Identity(4);ids=set(o.name for o in INT);stat={}
esc=[]
for o in O:
    n=o.name;M=o.matrix_world;c=[Vector(x) for x in o.bound_box];a,b=[min(x[i] for x in c) for i in range(3)],[max(x[i] for x in c) for i in range(3)];W=M.translation
    ctr=M@((Vector(a)+Vector(b))/2)
    if n in ids:
        if not n.startswith(('INT_Marche','INT_Chamb','INT_Soub','INT_Plin')):tri([M@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
        continue
    if o.data.name not in geo:geo[o.data.name]=pieces(o.data)
    inst.append([o.data.name,[round(M[r][k],5) for r in range(3) for k in range(4)]])
    opened=0<ctr.x<18 and ctr.y>7.5
    if n.startswith('Murs'):
        if not opened:obox(M,(a[0],0,-1),b)
    elif n.startswith('wall_') and opened:tri([M@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
    elif n.startswith('window_') and opened:obox(M,(a[0],.0,a[2]),(b[0],.12,b[2]),col2)
    elif n.startswith('covered_car') and 'wheel' not in n:print('VOITURE',n,round(b[2]-a[2],2));tri([M@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
    elif n.startswith('platform'):tri([M@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons])
    elif n.startswith('railing'):
        w=[M@x for x in c];x0,x1=min(v.x for v in w),max(v.x for v in w);y0,y1=min(v.y for v in w),max(v.y for v in w);z0=min(v.z for v in w)
        front=y0 if ctr.y>0 else y1
        for p,q in(((x0,front),(x1,front)),((x0,y0),(x0,y1)),((x1,y0),(x1,y1))):obox(I,(min(p[0],q[0])-.02,min(p[1],q[1])-.02,z0),(max(p[0],q[0])+.02,max(p[1],q[1])+.02,z0+1.0),col2)
    elif n.startswith('stairs'):
        v=[M@x.co for x in o.data.vertices];zl=min(x.z for x in v);low=[x for x in v if x.z<zl+.35];hx=[x for x in v if x.z>max(x.z for x in v)-.3];y0,y1=min(x.y for x in low),max(x.y for x in low);xl=sum(x.x for x in low)/len(low);xh=sum(x.x for x in hx)/len(hx);print('ESCALIER',[round(q,2) for q in(xl,xh,y0,y1,zl,max(x.z for x in v))]);d=1 if xh>xl else -1
        tri([Vector((xl-d*.25,y0,zl)),Vector((xl-d*.25,y1,zl)),Vector((xh+d*.1,y1,zl+3)),Vector((xh+d*.1,y0,zl+3))],[(0,1,2,3),(3,2,1,0)])
    elif n.startswith(('covered_car','concrete','utility','wooden_crate','metal_trash_can_rust','Sofa','ArmChair','WoodenTable','CoffeeTable','drawer_cab','wooden_book','stovetop','vintage_cabinet_01_body','painted_wooden_cabinet','old_bed','steel_frame','fire_hydrant')) and not 'wheel' in n and not 'door' in n and not 'handle' in n and not 'chain' in n and not 'cap_' in n:obox(M,a,b)
    elif n.startswith('street_lamp_01'):obox(M,(-.09,-.09,0),(.09,.09,3))
    elif '_pole' in n and n.startswith('preset'):obox(M,a,b)
b=Matrix.Translation((18,8,.15));s0=-6
for f in range(4):
    z=3*f
    for xa,y0,z0,y1,z1 in((s0+.1,6.5,z,9.4,z+1.5),(s0+1.5,9.4,z+1.5,6.74,z+3.005)):
        v=[b@Vector(c) for c in((xa,y0,z0),(xa+1.4,y0,z0),(xa+1.4,y1,z1),(xa,y1,z1))];tri(v,[(0,1,2,3),(3,2,1,0)])
    obox(b,(s0+1.44,6.75,z),(s0+1.56,9.36,z+2.4))
obox(I,(-36,-4.5,-1),(108,4.5,0))
for s in(4.5,-20):obox(I,(-36,s,-1),(108,s+15.5,.15))
for q in(((-21,-21,0),(-19.8,21,30)),((75.8,-21,0),(77,21,30)),((-21,19.7,0),(77,21,30)),((-21,-21,0),(77,-19.7,30))):obox(I,*q,col2)
# interior, by material
rect=json.load(open('web/rect.json')) if os.path.exists('web/rect.json') else rect
MI=np.array(MI);inside=[]
for k,mn in enumerate(mats):
    f=[i for i in range(len(P)) if MI[i]==k];ps=np.array([[*v] for i in f for v in P[i]],np.float32);nn=np.array([[*N[i]] for i in f for _ in range(4)],np.float32);uv=np.array([u for i in f for u in UV[i]],np.float32);uv[:,1]=1-uv[:,1]
    l=np.array([c for i in f for (x,y,w,h) in [rect[i]] for c in((x+.5,y+.5),(x+w-.5,y+.5),(x+w-.5,y+h-.5),(x+.5,y+h-.5))],np.float32)/SIZE
    ix=np.array([4*j+e for j in range(len(f)) for e in(0,1,2,0,2,3)],np.uint32);inside.append(dict(m=mn,n=len(ps),i=len(ix),p=add(ps),r=add(nn),u=add(uv),l=add(l),x=add(ix)))
C=np.array([[[*v] for v in t] for t in col],np.float32);c=dict(n=len(C),p=add(C));C2=np.array([[[*v] for v in t] for t in col2],np.float32);c2=dict(n=len(C2),p=add(C2))
json.dump(dict(geo=geo,inst=inst,inside=inside,col=c,col2=c2,mats=man,lamps=json.load(open('rue/unity/lampes.json'))),open('web/rue.json','w'));open('web/rue.bin','wb').write(blob)
print('EXPORT',len(geo),len(inst),'octets',len(blob),'collisions',len(C))
