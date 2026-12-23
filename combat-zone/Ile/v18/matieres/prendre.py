import json,subprocess,os,concurrent.futures as cf
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))+'/';T='herringbone_parquet wood_floor wood_floor_worn old_wood_floor dark_wooden_planks raw_wooden_floor_01 interior_tiles worn_tile_floor brown_floor_tiles wood_plank_wall brown_planks_03 white_planks_clean wood_trunk_wall worn_plaster_wall white_stucco_02 patterned_plaster_wall yellow_plaster_02 plaster_stone_wall_01 painted_brick rough_linen'.split()
def one(n):
    f=json.loads(subprocess.run(['curl','-s','-m','30','https://api.polyhaven.com/files/'+n],capture_output=True).stdout);r=[n]
    for k,s,q in(('Diffuse','d',80),('nor_gl','n',78)):
        if k not in f: r.append('sans '+k);continue
        p=D+f'brut/{n}_{s}.jpg'
        if not os.path.exists(p): subprocess.run(['curl','-sL','-m','90',f[k]['1k']['jpg']['url'],'-o',p])
        i=Image.open(p).convert('RGB');i=i if s=='d' else i.resize((512,512),Image.LANCZOS);o=D+f'plus_dedans_{n}_{s}.webp';i.save(o,quality=q);r.append(os.path.getsize(o)//1000)
    return r
with cf.ThreadPoolExecutor(8) as p: print(*p.map(one,T))
