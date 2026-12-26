import sys,os,pickle,json,struct;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,numpy as np
from dix import U
S='/tmp/claude-0/s/676820219990/scratchpad/v26/armes'
for k,u in U.items():
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'{S}/dl/{u}/m.glb')
    O=[o for o in bpy.data.objects if o.type=='MESH' and len(o.data.materials)]
    multi=[(o.name[:20],[m.name for m in o.data.materials],np.bincount([p.material_index for p in o.data.polygons]).tolist()) for o in O if len(o.data.materials)>1]
    print('##',k,len(O),'objets, plusieurs matières :',multi[:6],'uv',max(len(o.data.uv_layers) for o in O))
    if k=='mq':
        for o in O:
            uv=np.zeros(len(o.data.loops)*2,np.float32);o.data.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);print(o.name[:24],o.data.materials[0].name,len(o.data.polygons),uv.min(0).round(2),uv.max(0).round(2),[l.name for l in o.data.uv_layers])
b=open(f'{S}/dl/{U["mq"]}/m.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);print(json.dumps(J['materials'])[:900]);print([ (p['attributes'].keys(),p.get('material')) for m in J['meshes'] for p in m['primitives']][:4])
L=pickle.load(open(S+'/sortie/mg.pkl','rb'))
for i in(49,):
    P=L[i][0];c=P-P.mean(0);w,v=np.linalg.eigh(np.cov(c.T));print('canon mg',P.min(0),P.max(0),'axe',v[:,2].round(4),w)
