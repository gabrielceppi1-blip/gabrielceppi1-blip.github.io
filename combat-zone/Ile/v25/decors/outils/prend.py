import sys,os,json,subprocess,concurrent.futures as cf
D=sys.argv[1]
M='old_tyre fire_hydrant tool_cart portable_welding_cart metal_tool_chest drill_press_01 vintage_suitcase Barrel_01 bench_vice_01 watering_can_metal_01 wicker_basket_01 wooden_crate_01 plastic_crate_03 rubber_duck_toy dirty_football rusted_wheel_rim_01 garden_gnome hand_truck metal_toolbox propane_tank plastic_monobloc_chair_01 wooden_bucket_01 rusted_spade_01 trashbag food_pears_asian_01 yellow_onion sweet_potato planter_box_01 outdoor_table_chair_set_01 barrel_stove vintage_day_bed CashRegister_01 adjustable_wrench worn_metal_rack wooden_picnic_table nettle_plant weed_plant_02 fern_02 dandelion_01'.split()
X={'rusty_metal_04':'1k','rusty_metal_05':'1k','rubberized_track':'1k','playground_sand':'1k','rough_linen':'1k','gravel_stones':'1k','gravel_floor_03':'1k','rocky_gravel':'1k','farm_soil':'1k'}
def get(u,o):
    if os.path.exists(o) and os.path.getsize(o)>200:return 1
    os.makedirs(os.path.dirname(o),exist_ok=True)
    r=subprocess.run(['curl','-sL','--fail','-m','100','-o',o,u]).returncode
    if r:print('RATE',u)
    return r==0
def api(i):return json.loads(subprocess.run(['curl','-s','-m','40','https://api.polyhaven.com/files/'+i],capture_output=True).stdout)
def mod(i):
    j=api(i)['gltf']['1k']['gltf'];d=f'{D}/dl/m_{i}/';get(j['url'],d+'a.gltf')
    for k,v in j['include'].items():
        assert '..' not in k and k[0]!='/';get(v['url'],d+k)
    g=json.load(open(d+'a.gltf'));print(i,len(g.get('materials',[])),'mat',sum(g['accessors'][p['indices']]['count']//3 for m in g['meshes'] for p in m['primitives']),'tri',len(g['meshes']),'meshes',flush=True)
def te(i):
    j=api(i)
    for k,o in(('Diffuse','col'),('nor_gl','nor'),('arm','arm'),('Displacement','haut')):
        f=j[k][X[i]];e='jpg' if 'jpg' in f else 'png';get(f[e]['url'],f'{D}/dl/t_{i}/{o}.{e}')
def s(f,i):
    try:f(i)
    except Exception as e:print('RATE',i,repr(e)[:200])
with cf.ThreadPoolExecutor(8) as e:
    list(e.map(lambda i:s(mod,i),M));list(e.map(lambda i:s(te,i),X))
print('FINI')
