import bpy,sys,os,json,glob
import numpy as np
D=sys.argv[sys.argv.index('--')+1]
N={'old_tyre':900,'fire_hydrant':2400,'tool_cart':3000,'portable_welding_cart':3400,'metal_tool_chest':2200,'drill_press_01':3600,'vintage_suitcase':1300,'Barrel_01':900,'bench_vice_01':1200,'watering_can_metal_01':1100,'wicker_basket_01':1600,'wooden_crate_01':1300,'plastic_crate_03':1700,'rubber_duck_toy':600,'dirty_football':500,'rusted_wheel_rim_01':1200,'garden_gnome':1500,'hand_truck':1500,'metal_toolbox':1500,'propane_tank':1000,'plastic_monobloc_chair_01':1300,'wooden_bucket_01':1000,'rusted_spade_01':500,'trashbag':900,'food_pears_asian_01':900,'yellow_onion':260,'sweet_potato':220,'planter_box_01':900,'outdoor_table_chair_set_01':3200,'barrel_stove':1100,'vintage_day_bed':1900,'CashRegister_01':2400,'adjustable_wrench':350,'worn_metal_rack':1500,'wooden_picnic_table':1500}
os.makedirs(D+'/log/obj',exist_ok=True)
for n,t in N.items():
    out=f'{D}/log/obj/{n}.npz'
    if os.path.exists(out):continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try:bpy.ops.import_scene.gltf(filepath=f'{D}/dl/m_{n}/a.gltf')
    except Exception as e:print('RATE',n,e);continue
    L=[o for o in bpy.context.scene.objects if o.type=='MESH' and len(o.data.materials)]
    print(n,[(o.name,len(o.data.polygons),[m.name for m in o.data.materials],[round(v,2) for v in o.matrix_world.translation]) for o in L],flush=True)
    if n=='fire_hydrant':
        m=L[0].data.materials[0].name;L=[o for o in L if o.data.materials[0].name==m and 'broken' not in o.name.lower()]
    if n=='vintage_suitcase':
        m=L[0].data.materials[0].name;L=[o for o in L if o.data.materials[0].name==m]
    if n=='food_pears_asian_01':L=L[:3]
    tot=sum(len(o.data.polygons) for o in L);D_={}
    for lod,cible in(('p',t),('l',max(24,int(t*.10)))):
        A=[];M=[]
        for o in L:
            c=o.copy();c.data=o.data.copy();bpy.context.collection.objects.link(c)
            r=min(1,cible/tot)
            if r<1:
                k=c.modifiers.new('d','DECIMATE');k.ratio=r;k.use_collapse_triangulate=True
            dg=bpy.context.evaluated_depsgraph_get();e=c.evaluated_get(dg);me=e.to_mesh();me.calc_loop_triangles();nl=len(me.loops)
            if hasattr(me,'corner_normals'):
                nr=np.zeros(nl*3,np.float32);me.corner_normals.foreach_get('vector',nr)
            vi=np.zeros(nl,np.int32);me.loops.foreach_get('vertex_index',vi);co=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);uv=np.zeros(nl*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv);tl=np.zeros(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('loops',tl);pi=np.zeros(len(me.loop_triangles),np.int32);me.loop_triangles.foreach_get('polygon_index',pi);mp=np.zeros(len(me.polygons),np.int32);me.polygons.foreach_get('material_index',mp);mi=np.clip(mp[pi],0,len(o.data.materials)-1)
            W=np.array(o.matrix_world);P=co.reshape(-1,3)[vi]@W[:3,:3].T+W[:3,3];Q=nr.reshape(-1,3)@np.linalg.inv(W[:3,:3]);Q/=np.maximum(np.linalg.norm(Q,axis=1,keepdims=True),1e-9)
            nom=[m.name for m in o.data.materials];B=np.concatenate([P,Q,uv.reshape(-1,2)],1)[tl].reshape(-1,3,8);A.append(B);M+= [nom[i] for i in mi];e.to_mesh_clear();bpy.data.objects.remove(c)
        A=np.concatenate(A).astype(np.float32);D_[lod]=A;D_[lod+'m']=np.array(M)
    A=D_['p'];print('  ->',len(A),len(D_['l']),A[...,:3].reshape(-1,3).min(0).round(2),A[...,:3].reshape(-1,3).max(0).round(2),'uv',A[...,6:].min().round(2),A[...,6:].max().round(2),set(D_['pm'].tolist()),flush=True)
    np.savez_compressed(out,**D_)
