"""The three big ones are sculptures of two million faces: gros.py -- <name>: one lighter copy and a sheet with a grid to read the joints."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
from base6 import *
from PIL import ImageDraw
import time; t0=time.time(); NOM=sys.argv[sys.argv.index('--')+1]; F0={'behemoth':'d6abe131','colosse':'e3f98103','gonfle':'8135e102'}[NOM]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=D+f'dl/{F0}/m.glb'); L=[o for o in bpy.data.objects if o.type=='MESH' and 'Icosphere' not in o.name]
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; print('joint',len(o.data.polygons),'%.0f s'%(time.time()-t0))
bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6); bm.to_mesh(o.data); bm.free(); print('soude',len(o.data.vertices),'%.0f s'%(time.time()-t0))
if o.data.has_custom_normals:
    with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o]): bpy.ops.mesh.customdata_custom_splitnormals_clear()
def sort(ob):
    me=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.shade_smooth(); me.calc_loop_triangles(); W=np.array(ob.matrix_world); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=G2(co.reshape(-1,3)@W[:3,:3].T+W[:3,3]); n=len(me.loop_triangles); t=np.empty(n*3,int); me.loop_triangles.foreach_get('vertices',t); l=np.empty(n*3,int); me.loop_triangles.foreach_get('loops',l); nn=np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal',nn); nn=unit(G2(nn.reshape(-1,3)@np.linalg.inv(W[:3,:3]))); uv=np.empty(len(me.loops)*2); me.uv_layers.active.data.foreach_get('uv',uv); return co.astype('f4'),nn.astype('f4'),uv.reshape(-1,2)[l].reshape(-1,3,2).astype('f4'),t.reshape(-1,3)
P,N,U,F=sort(o); fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); 
if (fn*N[F[:,0]]).sum()<0: F=F[:,::-1]; U=U[:,::-1]
np.savez(D+f'tmp/{NOM}_haut.npz',P=P,N=N,F=F.astype('i4'))
m=o.modifiers.new('d','DECIMATE'); m.ratio=130000/len(o.data.polygons); P,N,U,F=sort(o); fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
if (fn*N[F[:,0]]).sum()<0: F=F[:,::-1]; U=U[:,::-1]
np.savez(D+f'tmp/{NOM}_moyen.npz',P=P,N=N,U=U,F=F); print('moyen',len(F),'%.0f s'%(time.time()-t0),P.min(0),P.max(0))
from regarde import peint
img=glb(D+f'dl/{F0}/m.glb'); img=list(img.values())[0]['c'].convert('RGB'); idx=np.arange(len(F)*3).reshape(-1,3); T=np.round(np.clip(np.stack([U[...,0],1-U[...,1]],-1).reshape(-1,2),0,1)*65535).astype('<u2').view('u1').reshape(-1,4); S=[]
for yaw in(0,-math.pi/2,math.pi):
    im=peint(P[F].reshape(-1,3),N[F].reshape(-1,3),T,np.ones(len(F)*3),idx,0,img,760,900,0,.5,820,yaw); dr=ImageDraw.Draw(im)
    for i in range(-5,6): x=380-i*.1*820; dr.line([(x,0),(x,900)],fill=(255,0,0) if i==0 else (90,130,255)); dr.text((x+2,2),'%.1f'%(i*.1),fill='red')
    for i in range(0,11): y=450-(i*.1-.5)*820; dr.line([(0,y),(760,y)],fill=(90,130,255)); dr.text((2,y-11),'%.1f'%(i*.1),fill='red')
    S.append(im)
R=Image.new('RGB',(2280,900)); [R.paste(i,(760*k,0)) for k,i in enumerate(S)]; R.save(D+f'pl/g_{NOM}.jpg',quality=84); print('FINI %.0f s'%(time.time()-t0))
