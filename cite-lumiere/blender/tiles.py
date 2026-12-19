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

def masonry(name, col, tw, th, bw, rh, mort, bump, grime=.35, mortcol=.8, var=.94, mortrgb=None, offset=.5, rows=None):
    m, nt, bs, tc = base(name)
    sp = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    cb = N(nt, 'ShaderNodeCombineXYZ'); nt.links.new(sp.outputs[0], cb.inputs[0]); nt.links.new(sp.outputs[2], cb.inputs[1])
    br = N(nt, 'ShaderNodeTexBrick', offset=offset, offset_frequency=2, squash=1.0, squash_frequency=2)
    c = lin(col)
    br.inputs['Color1'].default_value = (*c, 1); br.inputs['Color2'].default_value = (*(x * var for x in c), 1)
    br.inputs['Mortar'].default_value = (*(lin(mortrgb) if mortrgb else (x * mortcol for x in c)), 1)
    br.inputs['Scale'].default_value = 1; br.inputs['Mortar Size'].default_value = mort; br.inputs['Mortar Smooth'].default_value = .25
    br.inputs['Brick Width'].default_value = bw; br.inputs['Row Height'].default_value = rh; br.inputs['Bias'].default_value = 0
    nt.links.new(cb.outputs[0], br.inputs['Vector'])
    n1 = torus_noise(nt, tc, tw, th, .9, 8); n2 = torus_noise(nt, tc, tw, th, 9, 5)
    c1 = mix(nt, br.outputs['Color'], n1.outputs['Fac'], grime, 'MULTIPLY')
    c2 = mix(nt, c1, n2.outputs['Fac'], .14, 'OVERLAY')
    nt.links.new(c2, bs.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
    h = N(nt, 'ShaderNodeMath', operation='ADD'); nt.links.new(br.outputs['Fac'], h.inputs[0]); nt.links.new(n2.outputs['Fac'], h.inputs[1])
    if rows:  # recouvrement des rangs (ardoises, tuiles) : rampe qui monte dans chaque rang
        wv = N(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='Z', wave_profile='SAW')
        wv.inputs['Scale'].default_value = (2 * math.pi / 20) / rows; wv.inputs['Distortion'].default_value = 0
        nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
        h2 = N(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); nt.links.new(wv.outputs['Fac'], h2.inputs[0]); h2.inputs[1].default_value = -1.4; nt.links.new(h.outputs[0], h2.inputs[2]); h = h2
        dk = N(nt, 'ShaderNodeMapRange'); dk.inputs['From Min'].default_value = .8; dk.inputs['From Max'].default_value = 1; dk.inputs['To Min'].default_value = 1; dk.inputs['To Max'].default_value = .5
        nt.links.new(wv.outputs['Fac'], dk.inputs['Value'])
        c3 = mix(nt, c2, dk.outputs[0], 1, 'MULTIPLY'); nt.links.new(c3, bs.inputs['Base Color'])
    nt.links.new(h.outputs[0] if hasattr(h, 'outputs') else h, bp.inputs['Height']); nt.links.new(bp.outputs[0], bs.inputs['Normal'])
    return m

def plaster(name, col, tw, th):
    """enduit presque blanc (teinté dans le jeu) : taches douces, grain fin, coulures légères"""
    m, nt, bs, tc = base(name)
    n1 = torus_noise(nt, tc, tw, th, 1.1, 6); n2 = torus_noise(nt, tc, tw, th, 22, 4, .7)
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mx.inputs[0].default_value = .22; mx.inputs[6].default_value = (*lin(col), 1)
    nt.links.new(n1.outputs['Fac'], mx.inputs[7])
    c2 = mix(nt, mx.outputs[2], n2.outputs['Fac'], .1, 'OVERLAY'); nt.links.new(c2, bs.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .01
    nt.links.new(n2.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs[0], bs.inputs['Normal'])
    return m

def canal(name, col, tw, th, cw, rh):
    """tuiles canal : ondulation en colonnes, rangs qui se recouvrent, chaque tuile un peu différente"""
    m, nt, bs, tc = base(name)
    sp = N(nt, 'ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    cb = N(nt, 'ShaderNodeCombineXYZ'); nt.links.new(sp.outputs[0], cb.inputs[0]); nt.links.new(sp.outputs[2], cb.inputs[1])
    br = N(nt, 'ShaderNodeTexBrick', offset=0, offset_frequency=2, squash=1.0, squash_frequency=2)
    c = lin(col)
    br.inputs['Color1'].default_value = (*c, 1); br.inputs['Color2'].default_value = (*(x * .78 for x in c), 1); br.inputs['Mortar'].default_value = (*(x * .5 for x in c), 1)
    br.inputs['Scale'].default_value = 1; br.inputs['Mortar Size'].default_value = .002; br.inputs['Bias'].default_value = 0
    br.inputs['Brick Width'].default_value = cw; br.inputs['Row Height'].default_value = rh
    nt.links.new(cb.outputs[0], br.inputs['Vector'])
    wx = N(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='X', wave_profile='SIN'); wx.inputs['Scale'].default_value = (2 * math.pi / 20) / cw; wx.inputs['Distortion'].default_value = 0
    wz = N(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='Z', wave_profile='SAW'); wz.inputs['Scale'].default_value = (2 * math.pi / 20) / rh; wz.inputs['Distortion'].default_value = 0
    for w_ in (wx, wz): nt.links.new(tc.outputs['Object'], w_.inputs['Vector'])
    n1 = torus_noise(nt, tc, tw, th, 1.0, 6); n2 = torus_noise(nt, tc, tw, th, 14, 4)
    c1 = mix(nt, br.outputs['Color'], n1.outputs['Fac'], .55, 'MULTIPLY')
    sh = N(nt, 'ShaderNodeMapRange'); sh.inputs['From Min'].default_value = 0; sh.inputs['From Max'].default_value = 1; sh.inputs['To Min'].default_value = .62; sh.inputs['To Max'].default_value = 1.08
    nt.links.new(wx.outputs['Fac'], sh.inputs['Value'])
    c2 = mix(nt, c1, sh.outputs[0], 1, 'MULTIPLY')
    dk = N(nt, 'ShaderNodeMapRange'); dk.inputs['From Min'].default_value = .78; dk.inputs['From Max'].default_value = 1; dk.inputs['To Min'].default_value = 1; dk.inputs['To Max'].default_value = .42
    nt.links.new(wz.outputs['Fac'], dk.inputs['Value'])
    c3 = mix(nt, c2, dk.outputs[0], 1, 'MULTIPLY'); c4 = mix(nt, c3, n2.outputs['Fac'], .12, 'OVERLAY'); nt.links.new(c4, bs.inputs['Base Color'])
    h = N(nt, 'ShaderNodeMath', operation='SUBTRACT'); nt.links.new(wx.outputs['Fac'], h.inputs[0]); nt.links.new(wz.outputs['Fac'], h.inputs[1])
    bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.0; bp.inputs['Distance'].default_value = .05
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

def ribbed(name, col, tw, th, per):
    """bardage en tôle nervurée : nervures trapézoïdales verticales, salissures douces, coulures sous les nervures"""
    m, nt, bs, tc = base(name)
    wv = N(nt, 'ShaderNodeTexWave', wave_type='BANDS', bands_direction='X', wave_profile='SIN')
    wv.inputs['Scale'].default_value = (2 * math.pi / 20) / per; wv.inputs['Distortion'].default_value = 0
    nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    tr = N(nt, 'ShaderNodeMapRange'); tr.inputs['From Min'].default_value = .3; tr.inputs['From Max'].default_value = .7; tr.clamp = True
    nt.links.new(wv.outputs['Fac'], tr.inputs['Value'])  # profil trapézoïdal : plats en haut et en bas, flancs raides
    n1 = torus_noise(nt, tc, tw, th, 1.0, 6); n2 = torus_noise(nt, tc, tw, th, 16, 4, .6)
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mx.inputs[0].default_value = .3; mx.inputs[6].default_value = (*lin(col), 1)
    nt.links.new(n1.outputs['Fac'], mx.inputs[7])
    sh = N(nt, 'ShaderNodeMapRange'); sh.inputs['To Min'].default_value = .8; sh.inputs['To Max'].default_value = 1.0
    nt.links.new(tr.outputs[0], sh.inputs['Value'])
    c2 = mix(nt, mx.outputs[2], sh.outputs[0], 1, 'MULTIPLY'); c3 = mix(nt, c2, n2.outputs['Fac'], .1, 'OVERLAY')
    nt.links.new(c3, bs.inputs['Base Color'])
    bp = N(nt, 'ShaderNodeBump'); bp.inputs['Strength'].default_value = 1.0; bp.inputs['Distance'].default_value = .04
    nt.links.new(tr.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], bs.inputs['Normal'])
    return m

TILES = {
    # nom : (matériau, largeur, hauteur en mètres)
    'stone': (lambda: masonry('stone', '#dccfb5', 2.7, 2.08, 1.35, .52, .006, .35), 2.7, 2.08),
    'rustic': (lambda: masonry('rustic', '#d5c7ac', 2.7, 2.0, 1.35, .5, .03, 1.0, mortcol=.62), 2.7, 2.0),
    'chim': (lambda: masonry('chim', '#cfbba0', 1.8, 1.6, .9, .4, .01, .4, grime=.45), 1.8, 1.6),
    'zinc': (lambda: zinc('zinc', '#7b8188', 2.2, 2.0, .55), 2.2, 2.0),
    'plaster': (lambda: plaster('plaster', '#f2efe9', 3.0, 3.0), 3.0, 3.0),
    'brick': (lambda: masonry('brick', '#9c4f35', 2.3, 1.5, .23, .075, .012, .6, grime=.3, var=.72, mortrgb='#b9ab98'), 2.3, 1.5),
    'tuile': (lambda: canal('tuile', '#a65c42', 2.1, 2.04, .21, .34), 2.1, 2.04),
    'beton': (lambda: masonry('beton', '#d2cfc8', 3.0, 3.0, 1.5, .75, .004, .3, grime=.4, var=.96, mortrgb='#aaa79f', offset=0), 3.0, 3.0),
    'tole': (lambda: ribbed('tole', '#e6e8ea', 2.0, 2.0, .25), 2.0, 2.0),
    'ardoise': (lambda: masonry('ardoise', '#4a525c', 2.4, 1.8, .3, .2, .004, .5, grime=.25, var=.86, mortrgb='#2c3036', rows=.2), 2.4, 1.8),
}
ONLY = sys.argv[2:]
w = bpy.data.worlds.new('W'); sc.world = w
for name, (mk, tw, th) in TILES.items():
    if ONLY and name not in ONLY: continue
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
