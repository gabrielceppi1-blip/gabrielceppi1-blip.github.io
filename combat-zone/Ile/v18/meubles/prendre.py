import json,subprocess,os,sys,concurrent.futures as cf
D=os.path.dirname(os.path.abspath(__file__))+'/ph/'
def get(u):
    for _ in range(3):
        try: return json.loads(subprocess.run(['curl','-s','-m','25',u],capture_output=True).stdout)
        except ValueError: pass
    return {}
def dl(u,p):
    os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p) or os.path.getsize(p)==0: subprocess.run(['curl','-sL','-m','90',u,'-o',p])
M='''sofa_02 sofa_03 Sofa_01 ArmChair_01 modern_arm_chair_01 mid_century_lounge_chair Rockingchair_01 Ottoman_01 CoffeeTable_01 modern_coffee_table_01 coffee_table_round_01 side_table_01 ClassicConsole_01 modern_wooden_cabinet vintage_cabinet_01 Television_01 television_02 wooden_bookshelf_worn Shelf_01 wooden_display_shelves_01 vintage_grandfather_clock_01 mantel_clock_01 scandinavian_masonry_heater barrel_stove boombox ornate_mirror_01 fancy_picture_frame_01 fancy_picture_frame_02 hanging_picture_frame_01 hanging_picture_frame_02 hanging_picture_frame_03 potted_plant_01 potted_plant_02 potted_plant_04 ceramic_vase_01 ceramic_vase_03 throw_pillows_01 book_encyclopedia_set_01 decorative_book_set_01 Chandelier_01 Chandelier_03 modern_ceiling_lamp_01 lantern_chandelier_01 desk_lamp_arm_01 industrial_pipe_lamp caged_hanging_light hanging_industrial_lamp dining_table dining_chair_02 round_wooden_table_01 WoodenTable_01 WoodenTable_02 WoodenTable_03 WoodenChair_01 painted_wooden_table painted_wooden_chair_01 painted_wooden_chair_02 painted_wooden_bench painted_wooden_cabinet painted_wooden_cabinet_02 painted_wooden_shelves painted_wooden_nightstand painted_wooden_stool electric_stove vintage_microwave vintage_electric_kettle pot_enamel_01 brass_pan_01 wine_bottles_01 jug_01 wooden_bowl_01 wicker_basket_01 tea_set_01 GothicBed_01 old_bed_frame vintage_day_bed ClassicNightstand_01 GothicCabinet_01 GothicCommode_01 vintage_wooden_drawer_01 drawer_cabinet alarm_clock_01 vintage_suitcase metal_office_desk SchoolDesk_01 SchoolChair_01 standing_chalkboard_01 tool_cart metal_tool_chest metal_toolbox drill_press_01 wooden_barrels_01 wine_barrel_01 wooden_bucket_01 steel_frame_shelves_01 steel_frame_shelves_02 steel_frame_shelves_03 worn_metal_rack plastic_crate_01 plastic_crate_02 cardboard_box_01 wooden_crate_01 wooden_crate_02 old_military_crate Lantern_01 wooden_candlestick marble_bust_01 wooden_stool_01 bar_chair_round_01 wall_clock classic_laptop dartboard metal_stool_01 wooden_table_02 small_wooden_table_01 industrial_storage_cart plastic_jerrycan long_life_food russian_food_cans_01 planter_box_01 katana_stand_01 chess_set gallinera_table gallinera_chair vintage_radio_transceiver metal_trash_can barrel_03 portable_generator ceiling_fan treasure_chest'''.split()
def mod(n):
    if os.path.exists(D+n+'/ok'): return n
    f=get('https://api.polyhaven.com/files/'+n)
    if 'gltf' not in f: return n+' ABSENT'
    g=f['gltf']['1k']['gltf'];dl(g['url'],D+f'{n}/{n}.gltf')
    for k,v in g.get('include',{}).items(): dl(v['url'],D+f'{n}/{k}')
    open(D+n+'/ok','w').write('1');return n
with cf.ThreadPoolExecutor(12) as p: r=list(p.map(mod,M))
print(len(r),[x for x in r if 'ABSENT' in x])
