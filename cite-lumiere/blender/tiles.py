# Cité Lumière : textures qui se répètent sans couture (pierre de taille, refends, zinc, enduit), cuites dans Blender
# usage : python tiles.py OUTDIR
import bpy, math, os, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 4
TS = 512

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92) if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)

def N(nt, t, **kw):
    n = nt.nodes.new(t)
    for k, v in kw.items(): setattr(n, k, v)
    return n

def torus_noise(nt, tc, tw, th, scale, detail, rough=.55):
    """bruit 4D enroulé sur un tore : il se raccorde parfaitement sur les bords de la tuile"""
    sp = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    def ang(src, per):
        m = N(nt, 'ShaderNodeMath', operation='MULTIPLY'); nt.links.new(src, m.inputs[0]); m.inputs[1].default_value = 2 * math.pi / per; return m.outputs[0]
    def trig(a, op, R):
        t = N(nt, 'ShaderNodeMath', operation=op); nt.links.new(a, t.inputs[0])
        m = N(nt, 'ShaderNodeMath', operation='MULTIPLY'); nt.links.new(t.outputs[0], m.inputs[0]); m.inputs[1].default_value = R; return m.outputs[0]
    ax, az = ang(sp.outputs[0], tw), ang(sp.outputs[2], th); Rx, Rz = tw / (2 * math.pi), th / (2 * math.pi)
    cb = N(nt, 'ShaderNodeCombineXYZ'); nt.links.new(trig(ax, 'COSINE', Rx), cb.inputs[0]); nt.links.new(trig(ax, 'SINE', Rx), cb.inputs[1]); nt.links.new(trig(az, 'COSINE', Rz), cb.inputs[2])
    no = N(nt, 'ShaderNodeTexNoise', noise_dimensions='4D'); nt.links.new(cb.outputs[0], no.inputs['Vector']); nt.links.new(trig(az, 'SINE', Rz), no.inputs['W'])
    no.inputs['Scale'].default_value = scale; no.inputs['Detail'].default_value = detail; no.inputs['Roughness'].default_value = rough
    return no

def base(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = N(nt, 'ShaderNodeOutputMaterial'); bs = N(nt, 'ShaderNodeBsdfPrincipled'); nt.links.new(bs.outputs[0], out.inputs[0])
    tc = N(nt, 'ShaderNodeTexCoord'); return m, nt, bs, tc

def mix(nt, a, b, fac, mode):
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type=mode); mx.inputs[0].default_value = fac
    nt.links.new(a, mx.inputs[6]); nt.links.new(b, mx.inputs[7]); return mx.outputs[2]

def masonry(name, col, tw, th, bw, rh, mort, bump, grime=.35, mortcol=.8, var=.94):
    m, nt, bs, tc = base(name)
    sp = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    cb = N(nt, 'ShaderNodeCombineXYZ'); nt.links.new(sp.outputs[0], cb.inputs[0]); nt.links.new(sp.outputs[2], cb.inputs[1])
    br = N(nt, 'ShaderNodeTexBrick', offset=.5, offset_frequency=2, squash=1.0, squash_frequency=2)
    c = lin(col)
    br.inputs['Color1'].default_value = (*c, 1); br.inputs['Color2'].default_value = (*(x * var for x in c), 1); br.inputs['Mortar'].default_value = (*(x * mortcol for x in c), 1)
    br.inputs['Scale'].default_value = 1; br.inputs['Mortar Size'].default_value = mort; br.inputs['Mortar Smooth'].default_value = .25
    br.inputs['Brick Width'].default_value = bw; br.inputs['Row Height'].default_value = rh; br.inputs['Bias'].default_value = 0
    nt.links.new(cb.outputs[0], br.inputs['Vector'])
    n1 = torus_noise(nt, tc, tw, th, .9, 8); n2 = torus_noise(nt, tc, tw, th, 9, 5)
    c1 = mix(nt, br.outputs['Color'], n1.outputs['Fac'], grime, 'MULTIPLY')
    c2 = mix(nt, c1, n2.outputs['Fac'], .14, 'OVERLAY')
    nt.links.new(c2, bs.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
    h = N(nt, 'ShaderNodeMath', operation='ADD'); nt.links.new(br.outputs['Fac'], h.inputs[0]); nt.links.new(n2.outputs['Fac'], h.inputs[1])
    nt.links.new(h.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], bs.inputs['Normal'])
    return m

def zinc(name, col, tw, th, per):
    m, nt, bs, tc = base(name)
    n1 = torus_noise(nt, tc, tw, th, 1.2, 6)
    c = mix(nt, n1.outputs['Color'], n1.outputs['Color'], 0, 'MIX')
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mx.inputs[0].default_value = .28; mx.inputs[6].default_value = (*lin(col), 1)
    nt.links.new(n1.outputs['Fac'], mx.inputs[7]); nt.links.new(mx.outputs[2], bs.inputs['Base Color'])
    wv = N(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='X', wave_profile='SAW')
    wv.inputs['Scale'].default_value = (2 * math.pi / 20) / per; wv.inputs['Distortion'].default_value = 0
    nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    mr = N(nt, 'ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .88; mr.inputs['From Max'].default_value = 1.0
    nt.links.new(wv.outputs['Fac'], mr.inputs['Value'])
    bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.0; bp.inputs['Distance'].default_value = .03
    nt.links.new(mr.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], bs.inputs['Normal'])
    # légère trace sombre le long des joints
    dk = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); nt.links.new(mx.outputs[2], dk.inputs[6]); dk.inputs[7].default_value = (.7, .72, .75, 1)
    nt.links.new(mr.outputs[0], dk.inputs[0]); nt.links.new(dk.outputs[2], bs.inputs['Base Color'])
    return m

TILES = {
    # nom : (matériau, largeur, hauteur en mètres)
    'stone': (lambda: masonry('stone', '#dccfb5', 2.7, 2.08, 1.35, .52, .006, .35), 2.7, 2.08),
    'rustic': (lambda: masonry('rustic', '#d5c7ac', 2.7, 2.0, 1.35, .5, .03, 1.0, mortcol=.62), 2.7, 2.0),
    'chim': (lambda: masonry('chim', '#cfbba0', 1.8, 1.6, .9, .4, .01, .4, grime=.45), 1.8, 1.6),
    'zinc': (lambda: zinc('zinc', '#7b8188', 2.2, 2.0, .55), 2.2, 2.0),
}
w = bpy.data.worlds.new('W'); sc.world = w
for name, (mk, tw, th) in TILES.items():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object
    p.rotation_euler = (math.pi / 2, 0, 0); p.scale = (tw, th, 1); p.location = (tw / 2, 0, th / 2)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    mat = mk(); p.data.materials.append(mat); nt = mat.node_tree
    res = {}
    for kind, typ in (('c', 'DIFFUSE'), ('n', 'NORMAL')):
        im = bpy.data.images.new(name + kind, TS, TS, alpha=False, float_buffer=(kind == 'n'))
        if kind == 'n': im.colorspace_settings.name = 'Non-Color'
        tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = im
        for x in nt.nodes: x.select = False
        tn.select = True; nt.nodes.active = tn
        bpy.ops.object.select_all(action='DESELECT'); p.select_set(True); bpy.context.view_layer.objects.active = p
        if typ == 'DIFFUSE': bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, margin=0)
        else: bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT', margin=0)
        im.filepath_raw = os.path.join(OUT, f'{name}_{kind}.jpg'); im.file_format = 'JPEG'; sc.render.image_settings.quality = 88
        im.save(); print('TILE', name, kind)
