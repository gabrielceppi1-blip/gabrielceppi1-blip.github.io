"""Furniture of the houses: every free model brought to metres, front towards -y, feet at zero, lighter, all their pictures in two big ones.
$S/blender/env/bin/python emballer.py   -> sortie/meubles.json + .bin (pieces by name) and f/plus_dedans_meubles_{a,b}.webp (+ _n)"""
import sys, os, json, math, logging
logging.disable(logging.INFO)
S = "/tmp/claude-0/s/676820219990/scratchpad"; D = S + "/v18/meubles"
sys.argv = ["emballer.py", S + "/libre/mod", S + "/libre/tex", D + "/sortie", D + "/sk"]; sys.path.insert(0, S + "/v18/Base")
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): from importer import *
def ph(n): s = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f"{D}/ph/{n}/{n}.gltf"); bpy.context.view_layer.update(); return [o for o in bpy.data.objects if o not in s and o.type == "MESH"]
def part(L, keep):
    """The loose pieces of the meshes whose middle is wanted."""
    out = []
    for o in L:
        b = bmesh.new(); b.from_mesh(o.data); b.transform(o.matrix_world); b.verts.ensure_lookup_table(); seen = set(); kill = []
        near = {}; 
        for v in b.verts: near.setdefault((round(v.co.x, 4), round(v.co.y, 4), round(v.co.z, 4)), []).append(v)
        for v in b.verts:
            if v in seen: continue
            st, isl = [v], []; seen.add(v)
            while st:
                u = st.pop(); isl.append(u)
                for w in [e.other_vert(u) for e in u.link_edges] + near[(round(u.co.x, 4), round(u.co.y, 4), round(u.co.z, 4))]:
                    if w not in seen: seen.add(w); st.append(w)
            c = sum((q.co for q in isl), Vector()) / len(isl)
            if not keep(c): kill += isl
        bmesh.ops.delete(b, geom=kill, context="VERTS"); m = bpy.data.meshes.new("p"); b.to_mesh(m); b.free(); [m.materials.append(x) for x in o.data.materials]; p = bpy.data.objects.new("p", m); scene.collection.objects.link(p)
        if len(m.polygons): out.append(p)
    bpy.context.view_layer.update(); return out
X = lambda a, b: (lambda c: a < c.x < b)
# name: (loader, triangles, side of the picture, {rot, h (height wanted) or l (width wanted) or s, sol: hangs from the ceiling, mur})
I = {}
def P(name, src, tri, px, **k): I[name] = (src, tri, px, k)
for l in """canape_a Sofa_01 1500 512;canape_b sofa_02 1500 512;canape_c sofa_03 1500 512;fauteuil_a ArmChair_01 1200 512;fauteuil_b modern_arm_chair_01 1000 256;fauteuil_c mid_century_lounge_chair 1200 512;bascule Rockingchair_01 900 256;pouf Ottoman_01 500 256
table_basse_a CoffeeTable_01 700 256;table_basse_b modern_coffee_table_01 500 256;table_basse_c coffee_table_round_01 600 256;gueridon side_table_01 400 256;console ClassicConsole_01 800 256;meuble_tv modern_wooden_cabinet 700 512;vitrine vintage_cabinet_01 1000 512;tele_a Television_01 700 256;tele_b television_02 600 256
biblio_a wooden_bookshelf_worn 900 512;etagere_a Shelf_01 180 512;etagere_b wooden_display_shelves_01 700 512;horloge vintage_grandfather_clock_01 900 512;pendule mantel_clock_01 400 128;poele_masse scandinavian_masonry_heater 800 512;poele barrel_stove 700 256;radio boombox 500 256;miroir ornate_mirror_01 500 256
cadre_a fancy_picture_frame_01 220 256;cadre_b fancy_picture_frame_02 220 256;cadre_c hanging_picture_frame_01 120 256;cadre_d hanging_picture_frame_02 120 256;cadre_e hanging_picture_frame_03 120 256;plante_a potted_plant_01 1400 512;plante_b potted_plant_02 1400 512;plante_c potted_plant_04 1400 512;vase_a ceramic_vase_01 260 128;vase_b ceramic_vase_03 260 128;coussins throw_pillows_01 500 256;livres_a book_encyclopedia_set_01 700 256
lustre_a Chandelier_01 2200 256;lustre_b Chandelier_03 2200 256;plafonnier modern_ceiling_lamp_01 500 256;lustre_c lantern_chandelier_01 1200 256;lampe_bureau desk_lamp_arm_01 500 128;lampe_tuyau industrial_pipe_lamp 500 128;lampe_cage caged_hanging_light 260 256;lampe_indus hanging_industrial_lamp 500 128
table_a dining_table 600 512;chaise_a dining_chair_02 700 256;table_b round_wooden_table_01 700 512;table_c WoodenTable_01 400 256;table_d WoodenTable_03 500 256;table_e painted_wooden_table 500 256;table_f wooden_table_02 500 256;chaise_b painted_wooden_chair_01 700 256;chaise_c painted_wooden_chair_02 700 256;banc painted_wooden_bench 500 256
buffet_a painted_wooden_cabinet 700 512;buffet_b painted_wooden_cabinet_02 700 512;etagere_c painted_wooden_shelves 700 256;tabouret_a painted_wooden_stool 300 128;tabouret_b wooden_stool_01 300 128;tabouret_c bar_chair_round_01 500 128;gaziniere electric_stove 700 512;micro_ondes vintage_microwave 300 256;bouilloire vintage_electric_kettle 400 128;marmite pot_enamel_01 300 128;poele_cuivre brass_pan_01 250 128
vin wine_bottles_01 400 128;cruche jug_01 250 128;bol wooden_bowl_01 200 128;panier wicker_basket_01 500 256;service_the tea_set_01 800 256;lit_gothique GothicBed_01 1500 512;lit_fer old_bed_frame 800 256;divan vintage_day_bed 1000 512;chevet_a ClassicNightstand_01 400 256;chevet_b painted_wooden_nightstand 400 256;armoire_b GothicCabinet_01 1200 512;commode_a GothicCommode_01 900 512
commode_b vintage_wooden_drawer_01 700 256;commode_c drawer_cabinet 500 256;reveil alarm_clock_01 220 128;valise vintage_suitcase 400 256;bureau metal_office_desk 700 512;pupitre SchoolDesk_01 500 256;chaise_ecole SchoolChair_01 500 256;tableau_noir standing_chalkboard_01 400 256;portable classic_laptop 300 128;poste_radio vintage_radio_transceiver 600 256;servante tool_cart 700 256;coffre_outils metal_tool_chest 600 256
boite_outils metal_toolbox 300 128;perceuse drill_press_01 700 256;tonneaux wooden_barrels_01 900 512;tonneau wine_barrel_01 500 256;seau wooden_bucket_01 300 128;rayon_a steel_frame_shelves_01 400 256;rayon_b steel_frame_shelves_02 500 256;rayon_c steel_frame_shelves_03 500 256;rack worn_metal_rack 600 256;casier_a plastic_crate_01 300 128;casier_b plastic_crate_02 300 128;carton cardboard_box_01 200 256
caisse_a wooden_crate_01 200 256;caisse_b wooden_crate_02 200 256;caisse_mil old_military_crate 400 256;lanterne Lantern_01 500 128;chariot industrial_storage_cart 700 256;bidon plastic_jerrycan 200 128;conserves russian_food_cans_01 300 128;vivres long_life_food 300 128;groupe portable_generator 700 256;fut barrel_03 300 256;poubelle metal_trash_can 300 128;bougeoir wooden_candlestick 300 128
buste marble_bust_01 800 256;flechettes dartboard 200 256;horloge_mur wall_clock 220 128;ventilo ceiling_fan 600 128;tabouret_d metal_stool_01 400 128;table_g small_wooden_table_01 400 256;table_h gallinera_table 500 256;chaise_d gallinera_chair 600 256;malle treasure_chest 700 256;bac_fleurs planter_box_01 400 256""".replace("\n", ";").split(";"):
    n, f, t, p = l.split(); P(n, (lambda f: lambda: ph(f))(f), int(t), int(p))
g = lambda f: lambda: ready(f)
P("lit_a", lambda: part(ready("c30a07d2"), lambda c: c.x < .55 and c.z > -.01), 3200, 512, l=1.72); P("bureau_bois", lambda: part(ready("c30a07d2"), lambda c: c.x > .55), 900, 256, h=.78 * 1.2)
P("lit_b", g("a8f00773"), 2600, 512, s=.0088); P("lit_c", g("aebc9bae"), 2800, 512, s=.0036)
P("cuisine_vaisselier", lambda: part(ready("4b765920"), X(2., 3.5)), 1400, 512); P("cuisine_armoire", lambda: part(ready("4b765920"), X(3.5, 5.)), 1300, 512); P("cuisine_evier", lambda: part(ready("4b765920"), X(5., 7.58)), 1800, 512); P("cuisine_plan", lambda: part(ready("4b765920"), X(7.58, 9.6)), 2200, 512)
P("cuisine_blanche", g("e783d6d6"), 2600, 512); P("frigo_a", g("fe9bd661"), 700, 128, h=1.82); P("frigo_b", g("6b2862c2"), 800, 512, h=1.42); P("buffet_c", g("9e194868"), 1700, 512, rot=-90, h=2.05); P("baignoire", g("3350f810"), 1500, 256, s=.0091)
P("toilettes", g("132a8ee2"), 1200, 256, h=.78); P("lave_linge", g("6043c995"), 500, 256, h=.88); P("bain_set", lambda: [o for o in ready("0aabe78d") if "3_0" not in o.name], 2600, 512, h=2.15); P("lavabo", lambda: [o for o in ready("8e13a866") if o.name in ("Object_4", "Object_10", "Object_12", "Object_16", "Object_18", "Object_20", "Object_22", "Object_24")], 1700, 256, rot=90, sol=.42)
P("lampadaire", lambda: [o for o in ready("92b36099") if o.name.startswith("lamp")], 800, 256, h=1.72); P("bar", lambda: [o for o in ready("92b36099") if o.name.startswith("bar_")], 1900, 512, s=.72); P("armoire_c", lambda: [o for o in ready("92b36099") if o.name.startswith("wardrobe")], 1300, 512, h=2.2)
P("armoire_a", g("a3c221e5"), 900, 512, h=2.1); P("banc_eglise", g("9b8ceb6b"), 1400, 512, l=2.1); P("autel", g("d488e4e4"), 1000, 512, l=1.9); P("cheminee_a", g("d1473f5f"), 368, 512, l=1.6); P("cheminee_b", g("7154a82d"), 1500, 512, l=1.5); P("cheminee_c", g("36b73510"), 1500, 512, h=2.6); P("etabli", g("9fbc30ba"), 3400, 512, l=2.2)
P("portemanteau", g("f7125e65"), 700, 256, l=1.1); P("rideaux", g("e5b01c71"), 1500, 512, l=1.9)
# Real sizes, sides and pieces, seen on the first sheet.
for n, k in dict(table_b=dict(s=.78), table_e=dict(s=.8), table_a=dict(s=.86), chaise_c=dict(s=.78), buffet_b=dict(s=.8), commode_b=dict(s=.75), rayon_a=dict(s=.1), micro_ondes=dict(s=.5), portable=dict(s=.55), etagere_b=dict(rot=90), table_basse_b=dict(rot=90), bureau_bois=dict(rot=90, h=.94), etabli=dict(rot=90, l=2.3), portemanteau=dict(rot=-90, l=1.1), rideaux=dict(rx=90, l=1.9), frigo_a=dict(rot=180, h=1.82), caisse_b=dict(rot=90)).items(): I[n] = (*I[n][:3], k)
P("poubelle", lambda: part(ph("metal_trash_can"), lambda c: c.x > 0), 300, 128); P("lit_a", lambda: part([o for o in ready("c30a07d2") if "Bed" in o.name], lambda c: c.x < .1), 3200, 512, l=1.72); P("bureau_bois", lambda: part([o for o in ready("c30a07d2") if "Bed" in o.name], lambda c: c.x > .1), 1000, 256, rot=90, h=.94)
for n in ("tonneaux", "vin", "cadre_c", "cadre_d", "cadre_e"): I.pop(n)
P("cheminee_b", g("7154a82d"), 1500, 512, l=1.5)
if __name__ == "__main__":
    only = [a for a in os.environ.get("SEUL", "").split(",") if a]; TILES, OUTP, sizes = {}, {}, {}
    def clear(m):
        """Glass in front of a dial or a flame: it would hide it."""
        b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if m and m.use_nodes else None
        return bool(b) and (re.search("glass|verre|crystal", m.name, re.I) and not re.search("bottle|tiles", m.name, re.I) or b.inputs["Transmission Weight"].default_value > .5 and "brass" not in m.name or not b.inputs["Alpha"].links and b.inputs["Alpha"].default_value < .5)
    def picture(m, k):
        """The picture (colour or relief) of a material, or its plain colour."""
        b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if m and m.use_nodes else None
        if b is None:
            t = next((n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"), None) if m and m.use_nodes else None; todo = [t] if t and k == "Base Color" else []
        else: todo = [l.from_node for l in b.inputs[k].links]
        while todo:
            n = todo.pop(0)
            if n.type == "TEX_IMAGE" and n.image: w, h = n.image.size; a = np.empty(w * h * 4, np.float32); n.image.pixels.foreach_get(a); return (np.clip(a.reshape(h, w, 4)[::-1], 0, 1) * 255).round().astype(np.uint8)
            todo += [l.from_node for i in n.inputs for l in i.links]
        if k == "Normal": return None
        c = tuple(b.inputs["Base Color"].default_value[:3]) if b else (.5, .5, .5); c = [x * 12.92 if x < .0031 else 1.055 * x ** (1 / 2.4) - .055 for x in c]; return np.tile(np.array([*[int(max(0, min(1, x)) * 255) for x in c], 255], np.uint8), (32, 32, 1))
    import pickle
    def piece(name, src, tri, px, k):
        f = f"{D}/cache/{name}.pkl"
        if not os.path.exists(f):
            before = set(TILES); fresh(name, src, tri, px, k); pickle.dump((OUTP[name], {a[0]: TILES[a[0]] for a in OUTP[name]}, sizes[name]), open(f, "wb"))
        else: OUTP[name], t_, sizes[name] = pickle.load(open(f, "rb")); TILES.update(t_)
    def fresh(name, src, tri, px, k):
        L = src(); assert L, name
        M = Matrix.Rotation(math.radians(k.get("rot", 0)), 4, "Z") @ Matrix.Rotation(math.radians(k.get("rx", 0)), 4, "X"); P_ = np.concatenate([np.array([(M @ o.matrix_world @ v.co)[:] for v in o.data.vertices]) for o in L]); lo, hi = P_.min(0), P_.max(0); d = hi - lo; s = k.get("s") or (k["h"] / d[2] if "h" in k else k["l"] / d[0] if "l" in k else 1)
        W = T((-(lo[0] + hi[0]) / 2 * s, -(lo[1] + hi[1]) / 2 * s, -lo[2] * s + k.get("sol", 0))) @ Matrix.Scale(s, 4) @ M; tot = sum(len(o.data.polygons) for o in L); G = {}
        for o in L:
            q = o.data.copy(); q.transform(W @ o.matrix_world); n = sum(len(p.vertices) - 2 for p in q.polygons); N0 = sum(sum(len(p.vertices) - 2 for p in x.data.polygons) for x in L)
            if N0 > tri: light(q, max(8, int(n * tri / N0)))
            for m, P1, N1, U1 in triangles(q):
                if clear(m): continue
                e = G.setdefault(m.name if m else "?", [m, [], [], []]); e[1].append(P1); e[2].append(N1); e[3].append(U1)
        out = []
        for mn, (m, a, b, c) in G.items():
            a, b, c = np.concatenate(a), np.concatenate(b), np.concatenate(c); im = picture(m, "Base Color"); nm = picture(m, "Normal"); u0 = np.floor(c.min(0) + 1e-4); r = c.max(0) - u0; rep = np.maximum(1, np.ceil(r - 1e-3)).astype(int)
            if rep.max() > 4:                                   # each face back in the first square
                t = c.reshape(-1, 3, 2); t = t - np.floor(t.min(1, keepdims=True) + 1e-4); c = np.clip(t, 0, 1).reshape(-1, 2); u0, rep = np.zeros(2), np.array([1, 1])
            c = (c - u0) / rep
            if rep.max() > 1: im = np.tile(im, (rep[1], rep[0], 1)); nm = None if nm is None else np.tile(nm, (rep[1], rep[0], 1))
            used = (c.max(0) - c.min(0)); z = min(px, 32 if im.shape[0] <= 32 else px); key = f"{name}|{mn}"
            if used.max() < .56 and im.shape[0] > 64:            # only a corner of the picture is used: keep that corner
                f = c.min(0); w = max(used.max(), .05); f = np.minimum(f, 1 - w).clip(0); H_, W_ = im.shape[:2]; y1 = 1 - f[1]; y0 = y1 - w; im = im[int(y0 * H_):max(int(y0 * H_) + 4, int(y1 * H_)), int(f[0] * W_):max(int(f[0] * W_) + 4, int((f[0] + w) * W_))]; nm = None if nm is None else nm[int(y0 * nm.shape[0]):max(int(y0 * nm.shape[0]) + 4, int(y1 * nm.shape[0])), int(f[0] * nm.shape[1]):max(int(f[0] * nm.shape[1]) + 4, int((f[0] + w) * nm.shape[1]))]; c = (c - f) / w
            TILES[key] = (im, nm, z, float((im[..., 3] < 128).mean())); out.append((key, a.astype(np.float32), b.astype(np.float32), np.clip(c, 0, 1).astype(np.float32)))
        A = np.concatenate([x[1] for x in out]); sizes[name] = [round(float(v), 2) for v in (*A.min(0), *A.max(0))]; OUTP[name] = out; print(name, "taille", [round(float(v), 2) for v in A.max(0) - A.min(0)], "tri", len(A) // 3, "images", len(out), "vide", [round(TILES[x[0]][3], 2) for x in out if TILES[x[0]][3] > .02], flush=True)
        for o in L: bpy.data.objects.remove(o, do_unlink=True)
    for n, (src, tri, px, k) in I.items():
        if only and n not in only: continue
        try: piece(n, src, tri, px, k)
        except Exception as e: print("RATE", n, repr(e)[:160], flush=True)
    # Rugs: every one of the pack, a picture each.
    if not only or "tapis" in only:
        try:
            for i, o in enumerate([o for o in ready("90e86519")]):
                q = part([o], lambda c: True)
                piece(f"tapis_{i}", (lambda q: lambda: q)(q), 60, 256, dict(l=1.9 if i % 3 else 2.5))
        except Exception as e: print("RATE tapis", repr(e)[:160])
    if os.environ.get('PIECES'): sys.exit()
    # ---------- Two big pictures ----------
    SZ, PAD = 4096, 6; order = sorted(TILES, key=lambda k: -TILES[k][2]); pages = [[]]; cur = []; x = y = 0; rows = {}
    pos = {}; page = 0; free = [(0, 0, SZ)]                        # squares cut in four
    def place(z):
        global page, free
        while True:
            c = [f for f in free if f[2] >= z]
            if not c: page += 1; free = [(0, 0, SZ)]; continue
            f = min(c, key=lambda f: (f[2], f[1], f[0])); free.remove(f); X0, Y0, s = f
            while s > z: s //= 2; free += [(X0 + s, Y0, s), (X0, Y0 + s, s), (X0 + s, Y0 + s, s)]
            return page, X0, Y0
    for k in order: pos[k] = place(TILES[k][2])
    n = page + 1; C = [np.full((SZ, SZ, 3), 90, np.uint8) for _ in range(n)]; N = [np.full((SZ // 2, SZ // 2, 3), (128, 128, 255), np.uint8) for _ in range(n)]
    for k in order:
        im, nm, z, v = TILES[k]; p, X0, Y0 = pos[k]; pad = PAD if z > 64 else 2; w = z - 2 * pad
        if v > .02: rgb = im[..., :3].astype(np.float32); al = (im[..., 3:] / 255.).astype(np.float32); mean = (rgb * al).sum((0, 1)) / max(1, al.sum()); im = np.concatenate([(rgb * al + mean * (1 - al)), im[..., 3:]], 2).astype(np.uint8)
        a = np.asarray(Image.fromarray(im[..., :3]).resize((w, w), Image.LANCZOS)); lm = float((a.astype(np.float32) @ np.array([.3, .59, .11], np.float32)).mean()); a = np.clip(a.astype(np.float32) * (1 + .75 * max(0, 78 - lm) / 78) + max(0, 78 - lm) * .10, 0, 255).astype(np.uint8); C[p][Y0:Y0 + z, X0:X0 + z] = np.pad(a, ((pad, pad), (pad, pad), (0, 0)), "edge")
        if nm is not None: z2, q2 = z // 2, max(1, pad // 2); w2 = z2 - 2 * q2; a = np.asarray(Image.fromarray(nm[..., :3]).resize((w2, w2), Image.LANCZOS)); N[p][Y0 // 2:Y0 // 2 + z2, X0 // 2:X0 // 2 + z2] = np.pad(a, ((q2, q2), (q2, q2), (0, 0)), "edge")
    os.makedirs(D + "/f", exist_ok=True)
    for i in range(n): Image.fromarray(C[i]).save(f"{D}/f/plus_dedans_meubles_{'abcd'[i]}.webp", quality=84); Image.fromarray(N[i]).save(f"{D}/f/plus_dedans_meubles_{'abcd'[i]}_n.webp", quality=80)
    J, buf = {}, bytearray()
    for name, out in OUTP.items():
        by = {}
        for key, a, b, c in out:
            p, X0, Y0 = pos[key]; z = TILES[key][2]; pad = PAD if z > 64 else 2; w = z - 2 * pad; u = np.stack([(X0 + pad + c[:, 0] * w) / SZ, 1 - (Y0 + pad + (1 - c[:, 1]) * w) / SZ], 1); e = by.setdefault("Meubles " + "abcd"[p], [[], [], []]); e[0].append(a); e[1].append(b); e[2].append(u)
        L = []
        for m, (a, b, c) in by.items():
            a, b, c = [np.concatenate(q).astype(np.float32) for q in (a, b, c)]; L.append(dict(m=m, n=len(a), p=len(buf), nr=len(buf) + a.nbytes, u=len(buf) + 2 * a.nbytes)); buf += a.tobytes() + b.tobytes() + c.tobytes()
        J[name] = dict(parts=L, box=sizes[name])
    json.dump(J, open(D + "/sortie/meubles.json", "w")); open(D + "/sortie/meubles.bin", "wb").write(buf); print("PAGES", n, "pieces", len(J), "Mo", round(len(buf) / 1e6, 1), [round(os.path.getsize(f"{D}/f/plus_dedans_meubles_{'abcd'[i]}.webp") / 1e6, 1) for i in range(n)])
