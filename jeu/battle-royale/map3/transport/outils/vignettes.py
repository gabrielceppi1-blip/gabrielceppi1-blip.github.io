"""vignettes.py sortie.jpg nom… : planche des modeles, plein jour, vus de trois quarts a hauteur d'homme ou du dessus"""
import bpy,sys,math,numpy as np,os,time
from PIL import Image,ImageDraw
from mathutils import Vector
S='/tmp/claude-0/s/676820219990/scratchpad/';SK=S+'equipes/libres/sk/';T=[];W,H=400,280
for n in sys.argv[2:]:
    for _ in range(60):
        if os.path.exists(SK+n+'/scene.gltf'): break
        time.sleep(5)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try: bpy.ops.import_scene.gltf(filepath=SK+n+'/scene.gltf')
    except Exception as e: print(n,'RATE');continue
    for i in bpy.data.images:
        if i.size[0]>1024: i.scale(1024,max(1,1024*i.size[1]//i.size[0]))
    sc=bpy.context.scene;bpy.context.view_layer.update();O=[o for o in sc.objects if o.type=='MESH'];P=np.array([o.matrix_world@Vector(c) for o in O for c in o.bound_box]);a,b=P.min(0),P.max(0);c=(a+b)/2;d=np.linalg.norm(b-a)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
    l=bpy.data.lights.new('s','SUN');l.energy=3.6;l.angle=.02;l.color=(1,.95,.86);o=bpy.data.objects.new('s',l);o.rotation_euler=(math.radians(48),0,math.radians(-35));sc.collection.objects.link(o)
    cd=bpy.data.cameras.new('c');cd.lens=40;co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;v=Vector((.55,-1,.32)).normalized();co.location=Vector(c)+v*d*1.05;co.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler();cd.clip_end=d*10;cd.clip_start=d/1000
    r=sc.render;r.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=10;sc.cycles.use_denoising=True;sc.cycles.max_bounces=3;r.resolution_x,r.resolution_y=W,H;r.threads_mode='FIXED';r.threads=2;sc.view_settings.view_transform='AgX';r.filepath=S+'equipes/transport/sorties/v_%s.png'%n;r.image_settings.file_format='PNG'
    bpy.ops.render.render(write_still=True);print('VU',n,(b-a).round(1).tolist(),flush=True);T.append((n,r.filepath,(b-a).round(1).tolist()))
c=5;im=Image.new('RGB',(W*c,(H+18)*math.ceil(len(T)/c)));dr=ImageDraw.Draw(im)
for i,(n,f,s) in enumerate(T): x,y=i%c*W,i//c*(H+18);im.paste(Image.open(f).convert('RGB'),(x,y+18));dr.text((x+4,y+3),n+' '+str(s),fill=(255,220,90))
im.save(sys.argv[1],quality=85)
