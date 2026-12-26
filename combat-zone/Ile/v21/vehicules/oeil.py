"""Pictures of a file from chosen places: python oeil.py out.jpg file only|- hide|- x,y,z,tx,ty,tz,fov …"""
import bpy,sys,math,re
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; out,f,only,hide=A[:4]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f); sc=bpy.context.scene
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere') or o.type=='MESH' and (only!='-' and not re.search(only,o.name) or hide!='-' and re.search(hide,o.name)): bpy.data.objects.remove(o)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.6
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.clip_end=500; cam.data.clip_start=.02
sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.device='CPU'; sc.render.threads_mode='FIXED'; sc.render.threads=3; sc.render.resolution_x=960; sc.render.resolution_y=620; sc.render.image_settings.file_format='JPEG'; I=[]
for k,v in enumerate(A[4:]):
    v=[float(t) for t in v.split(',')]; cam.location=v[:3]; cam.data.angle=math.radians(v[6]); cam.rotation_euler=(Vector(v[3:6])-cam.location).to_track_quat('-Z','Y').to_euler(); q=f'/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/vues/o_{k}.jpg'; sc.render.filepath=q; bpy.ops.render.render(write_still=True); I.append(q)
from PIL import Image
n=2; W=Image.new('RGB',(960*n,620*((len(I)+1)//n)))
for i,q in enumerate(I): W.paste(Image.open(q),(i%n*960,i//n*620))
W.save(out,quality=88)
