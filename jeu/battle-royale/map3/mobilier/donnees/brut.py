import bpy,sys,os,math,re
from mathutils import Vector
M='/tmp/claude-0/s/676820219990/scratchpad/equipes/mobilier/';LIB=M+'../libres/sk/'
L=[('stop1',r'poly_metal'),('stop1','006'),('stop1','007'),('stop1','001'),('stop1','002'),('stop1','005'),('stop1','011'),('stop1','012'),('stop1','008'),('borne1','red_bar'),('borne1','concrete'),('borne1','^Cone'),('borne1','^warning'),('borne1','^Bin'),('borne1','pole_1'),('reverbere3','.'),('reverbere6','.'),('horloge3','.'),('cabine2','.'),('lettres4','.'),('parcmetre2','.'),('velos1','.'),('potelet4','Object_4$'),('potelet4','Object_6$'),('potelet4','Object_(8|9)$'),('potelet4','Object_11$'),('potelet4','Object_13$'),('potelet4','Object_15$'),('potelet4','Object_17$'),('journaux5','.'),('banc6','.'),('poubelle2','Grey'),('tablepique2','.'),('velo_a','.'),('banc4','urna'),('banc4','.'),('poubelle4','.'),('jardiniere3','.'),('abribus3','.'),('lampadaire2','.')]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;NC=10
for i,(k,m) in enumerate(L):
    r=M+'sk/' if os.path.exists(M+'sk/%s/scene.gltf'%k) else LIB
    av=set(bpy.data.objects)
    try: bpy.ops.import_scene.gltf(filepath=r+k+'/scene.gltf')
    except Exception as e: print('RATE',k,e);continue
    bpy.context.view_layer.update();N=[o for o in bpy.data.objects if o not in av];G=[]
    for o in N:
        if o.type=='MESH' and re.search(m,(o.name.rsplit('.',1)[0] if re.search(r'\.\d\d\d$',o.name) and k!='stop1' else o.name)): G.append(o)
        elif o.type=='MESH': o.hide_render=True
    if not G: print('vide',k,m,[o.name for o in N][:6]);continue
    P=[o.matrix_world@v.co for o in G for v in o.data.vertices];a=Vector([min(p[j] for p in P) for j in range(3)]);b=Vector([max(p[j] for p in P) for j in range(3)]);d=b-a;e=1.65/max(d.z,math.hypot(d.x,d.y))
    from mathutils import Matrix
    X=Matrix.Translation(((i%NC)*2.05,0,-(i//NC)*2.15))@Matrix.Rotation(math.radians(20),4,'X')@Matrix.Rotation(math.radians(35),4,'Z')@Matrix.Scale(e,4)@Matrix.Translation(-(a+b)/2)
    for o in G: W=X@o.matrix_world;o.parent=None;o.matrix_world=W
    t=bpy.data.curves.new('t','FONT');t.body='%d %s %s'%(i,k,m[:9]);t.size=.2;q=bpy.data.objects.new('t',t);q.location=((i%NC)*2.05-.95,-1.2,-(i//NC)*2.15-1.0);q.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(q);print(i,k,m,[round(x,2) for x in d])
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
s=bpy.data.lights.new('s','SUN');s.energy=2.5;so=bpy.data.objects.new('s',s);so.rotation_euler=(math.radians(50),0,math.radians(-30));sc.collection.objects.link(so)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=20.6;co=bpy.data.objects.new('c',c);co.location=(9.2,-40,-3.25);co.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(co);sc.camera=co
sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=False;sc.render.resolution_x=1500;sc.render.resolution_y=640;sc.view_settings.view_transform='Standard';sc.render.image_settings.file_format='JPEG';sc.render.filepath=M+'essai/brut.jpg';bpy.ops.render.render(write_still=True)
