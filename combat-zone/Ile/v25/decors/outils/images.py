"""The pictures of the places: rust, canvas, soft ground, sand, ballast, earth, the picture of the small objects (one for all), the leaves."""
import sys, os, glob, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
D = sys.argv[1]; O = D + "/tex/"; lin = lambda c: np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4); srg = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 1e-9, None) ** (1 / 2.4) - .055); u8 = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
def img(f, n, g=False):
    im = Image.open(f); a = np.asarray(im).astype(np.float32)
    if im.mode.startswith("I") or a.max() > 300: im = Image.fromarray(a / 65535.)
    else: im = Image.fromarray(a.mean(2) / 255. if g and a.ndim == 3 else a / 255.) if g else im.convert("RGB")
    if im.size != (n, n): im = im.resize((n, n), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32); return a if im.mode == "F" else a / 255.
def ph(i, n): d = f"{D}/dl/t_{i}/"; g = lambda k: glob.glob(d + k + ".*")[0]; return dict(c=lin(img(g("col"), n)), n=img(g("nor"), n) * 2 - 1, a=img(g("arm"), n), h=img(g("haut"), n, True))
def ton(m, vers=None, sat=1, gain=(1, 1, 1), contraste=1):
    c = m["c"] * np.array(gain, np.float32); l = c @ np.array([.2126, .7152, .0722], np.float32)
    if contraste != 1: k = (np.clip(l, 1e-4, None) / l.mean()) ** (contraste - 1); c = c * k[..., None]; l = l * k
    c = l[..., None] + (c - l[..., None]) * sat; m["c"] = c * vers / l.mean() if vers else c; return m
def sort(nom, m, rel=1, metal=None):
    n = m["n"].copy(); n[..., :2] *= rel; n[..., 2] = np.sqrt(np.clip(1 - n[..., 0] ** 2 - n[..., 1] ** 2, .02, 1)); n /= np.linalg.norm(n, axis=2, keepdims=True); h = m["h"]; a, b = np.percentile(h, [.4, 99.6]); h = np.clip((h - a) / max(b - a, 1e-5), 0, 1); arm = m["a"].copy()
    if metal is not None: arm[..., 2] = metal
    Image.fromarray(u8(srg(np.clip(m["c"], 0, 1)))).save(O + nom + "_col.webp", quality=88, method=5); Image.fromarray(u8(n * .5 + .5)).save(O + nom + "_nor.webp", quality=92, method=5); Image.fromarray(np.dstack([u8(arm), (64 + h * 191 + .5).astype(np.uint8)])).save(O + nom + "_arm.webp", quality=86, method=5, exact=True); print(nom, "lum %.3f" % (m["c"] @ np.array([.2126, .7152, .0722])).mean(), "rug %.2f" % arm[..., 1].mean())
q = set(sys.argv[2:]); ok = lambda n: not q or n in q
if ok("mat"):
    m = ph("rusty_metal_05", 1024); m = ton(m, .085, 1.0, (1.05, 1, .95), 1.1); m["a"][..., 1] = np.clip(m["a"][..., 1] * .5 + .5, 0, 1); sort("dec_rouille", m, 1.2, 0)
    sort("dec_toile", ton(ph("rough_linen", 1024), .32, .2), 1.0); sort("dec_souple", ton(ph("rubberized_track", 1024), .20, .1, contraste=1.15), 1.2); sort("dec_sable", ton(ph("playground_sand", 1024), .30, .75, (1.03, 1, .93)), 1.2); sort("dec_terre", ton(ph("farm_soil", 1024), .075, .85, contraste=.95), 1.2)
    m = ph("rocky_gravel", 1024); m2 = ph("gravel_stones", 1024); m2 = ton(m2, .15, .9, (1.12, 1, .86), .62); sort("dec_ballast", m2, 1.3)
if ok("objets"):
    os.makedirs(D + "/log/objp", exist_ok=True); GR = "old_tyre fire_hydrant tool_cart portable_welding_cart metal_tool_chest drill_press_01 vintage_suitcase Barrel_01".split(); N = 2048; at = {k: np.zeros((N, N, 3), np.float32) + v for k, v in dict(diff=.3, nor=np.array([.5, .5, 1]), arm=np.array([1, .7, 0])).items()}; cel = {}; pris = []
    for f in sorted(glob.glob(D + "/log/obj/*.npz")):
        n = os.path.basename(f)[:-4]
        if n == "dirty_football": continue
        Z = np.load(f); P = {}; mats = sorted(set(Z["pm"].tolist()))
        for m in mats:
            if "glass" in m: continue
            c = None; T = [x for x in glob.glob(f"{D}/dl/m_{n}/textures/*")]; pre = os.path.basename([x for x in T if "diff" in x][0]).split("_diff")[0] if len([x for x in T if "diff" in x]) == 1 else None
            if pre is None:
                k = {"wooden_picnic_table_table": "wooden_picnic_table_top"}.get(m, m); d = [os.path.basename(x).split("_diff")[0] for x in T if "diff" in x]; pre = k if k in d else (n if n in d else sorted(d)[0])
            g = n in GR; c = 512 if g else 256; i = sum(1 for p in pris if p[0] == c); pris.append((c, n, m)); x, y = (i % 4 * 512, i // 4 * 512) if g else (i % 8 * 256, 1024 + i // 8 * 256)
            if (g and i > 7) or i > 31: print("PLUS DE PLACE", n); continue
            for k in at:
                q_ = [t for t in T if os.path.basename(t).startswith(pre + "_" + ("nor_gl" if k == "nor" else k))]
                if not q_: print("sans", k, n, pre); continue
                a = np.asarray(Image.open(q_[0]).convert("RGB").resize((c - 8, c - 8), Image.LANCZOS)).astype(np.float32) / 255; at[k][y:y + c, x:x + c] = np.pad(a, ((4, 4), (4, 4), (0, 0)), mode="edge")
            cel[m] = (x, y, c)
        for l in ("p", "l"):
            A = Z[l].copy(); M = Z[l + "m"]; keep = np.array([mm in cel for mm in M])
            for m in mats:
                if m in cel: x, y, c = cel[m]; i = M == m; u, v = np.clip(A[i][..., 6], 0, 1), np.clip(1 - A[i][..., 7], 0, 1); B = A[i]; B[..., 6] = (x + 4 + u * (c - 8)) / N; B[..., 7] = (y + 4 + v * (c - 8)) / N; A[i] = B
            P[l] = A[keep]
        np.savez_compressed(f"{D}/log/objp/{n}.npz", **P)
    Image.fromarray(u8(at["diff"])).save(O + "dec_objets_col.webp", quality=90, method=5); Image.fromarray(u8(at["nor"])).resize((1024, 1024), Image.LANCZOS).save(O + "dec_objets_nor.webp", quality=92, method=5); Image.fromarray(u8(at["arm"])).resize((1024, 1024), Image.LANCZOS).save(O + "dec_objets_arm.webp", quality=88, method=5); print(len(pris), "cases", [p[2] for p in pris])
if ok("feuilles"):
    im = lambda n: np.asarray(Image.open(glob.glob(f"{D}/dl/m_{n}/textures/*diff*")[0]).convert("RGB")).astype(np.float32) / 255
    def coupe(n, x0, y0, x1, y1, tour=0, seuil=.10):
        a = im(n)[y0 * 2:y1 * 2, x0 * 2:x1 * 2]; m = a.max(2) > seuil; m = nd.binary_opening(m, iterations=1); L, k = nd.label(m); s = nd.sum(m, L, range(1, k + 1)); m = L == 1 + int(np.argmax(s)); m = nd.binary_fill_holes(m) if n != "weed_plant_02" else m; al = nd.gaussian_filter(m.astype(np.float32), .8); j = nd.distance_transform_edt(~nd.binary_erosion(m, iterations=2), return_distances=False, return_indices=True); c = a[j[0], j[1]]; r = np.dstack([c, al]); r = np.rot90(r, tour); y, x = np.where(r[..., 3] > .4); return r[y.min():y.max() + 1, x.min():x.max() + 1]
    LV = dict(dock=coupe("weed_plant_02", 75, 248, 350, 400, 3), jaune=coupe("weed_plant_02", 3, 62, 130, 300, 2), pissenlit=coupe("dandelion_01", 6, 112, 86, 478), ortie=coupe("nettle_plant", 186, 318, 302, 440), fleur=coupe("dandelion_01", 296, 8, 398, 128), ortie2=coupe("nettle_plant", 14, 28, 92, 128, 1))
    N = 1024; at = np.zeros((N, N, 4), np.float32); at[..., :3] = (.20, .26, .10); J = {}; rng = np.random.default_rng(3)
    def pose(nom, x, y, w, h):
        a = LV[nom]; A = np.asarray(Image.fromarray(u8(a), "RGBA").resize((w - 6, h - 6), Image.LANCZOS)).astype(np.float32) / 255; at[y + 3:y + h - 3, x + 3:x + w - 3] = A; J[nom] = [x / N, y / N, (x + w) / N, (y + h) / N]
    pose("dock", 0, 512, 224, 512); pose("jaune", 224, 512, 224, 512); pose("pissenlit", 448, 512, 160, 512); pose("ortie", 608, 512, 256, 288); pose("ortie2", 608, 800, 224, 224); pose("fleur", 864, 512, 160, 160)
    # a bunch of leaves: from the bottom, dark ones behind
    def touffe(x0, y0, w, h, noms, n, tmin, tmax, dedans):
        C = np.zeros((h, w, 4), np.float32); C[..., :3] = (.10, .15, .06)
        for i in range(n):
            k = i / n; a = LV[noms[rng.integers(len(noms))]]; t = int(rng.uniform(tmin, tmax)); r = Image.fromarray(u8(a), "RGBA"); r = r.resize((max(6, int(t * r.width / r.height)), t), Image.LANCZOS).rotate(rng.uniform(-75, 75), expand=True, resample=Image.BICUBIC); R = np.asarray(r).astype(np.float32) / 255; hh, ww = R.shape[:2]
            for _ in range(30):
                cx, cy = rng.uniform(ww / 2 + 2, w - ww / 2 - 2), rng.uniform(hh / 2 + 2, h - hh / 2 - 2)
                if dedans((cx / w) * 2 - 1, 1 - cy / h): break
            else: continue
            x, y = int(cx - ww / 2), int(cy - hh / 2); f = (.42 + .75 * k) * rng.uniform(.85, 1.12); al = R[..., 3:]; z = C[y:y + hh, x:x + ww]; z[..., :3] = z[..., :3] * (1 - al) + R[..., :3] * f * al; z[..., 3:] = np.maximum(z[..., 3:], al)
        at[y0:y0 + h, x0:x0 + w] = C
    touffe(0, 0, 512, 512, ["ortie", "ortie2"], 150, 70, 130, lambda x, y: x * x / .92 + (y - .48) ** 2 / .25 < 1); J["touffe"] = [0, 0, .5, .5]
    # a tuft of grass
    H = 1024; G = Image.new("RGBA", (H, H), (0, 0, 0, 0)); from PIL import ImageDraw; d = ImageDraw.Draw(G)
    for i in range(130):
        k = i / 130; x = H / 2 + rng.normal() * H * .13; a = rng.normal() * .55 + (x - H / 2) / H * 1.6; l = H * rng.uniform(.42, .95); p = []; e = rng.uniform(5, 11)
        for t in np.linspace(0, 1, 14): p.append((x + a * l * t * t * .62, H - 2 - l * t * (1 - .28 * abs(a) * t)))
        c = np.array([.34, .42, .13]) * rng.uniform(.75, 1.2) if rng.random() < .72 else np.array([.60, .52, .28]) * rng.uniform(.8, 1.15); c = c * (.45 + .65 * k); g = [(x_ + e * (1 - t) ** .7, y_) for (x_, y_), t in zip(p, np.linspace(0, 1, 14))] + [(x_ - e * (1 - t) ** .7, y_) for (x_, y_), t in list(zip(p, np.linspace(0, 1, 14)))[::-1]]; d.polygon(g, fill=(*[int(min(1, v) * 255) for v in c], 255)); d.line(p, fill=(*[int(min(1, v * 1.25) * 255) for v in c], 255), width=2)
    g = np.asarray(G.resize((512, 512), Image.LANCZOS)).astype(np.float32) / 255; g[..., :3] = np.where(g[..., 3:] > .02, g[..., :3] / np.maximum(g[..., 3:], .02) if False else g[..., :3], (.30, .34, .12)); at[0:512, 512:] = g; J["herbe"] = [.5, 0, 1, .5]
    al = at[..., 3]; j = nd.distance_transform_edt(al < .5, return_distances=False, return_indices=True); at[..., :3] = np.where(al[..., None] < .5, at[..., :3][j[0], j[1]], at[..., :3]); Image.fromarray(u8(at), "RGBA").save(O + "dec_feuilles_col.webp", quality=88, method=5, exact=True); json.dump(J, open(D + "/outils/feuilles.json", "w")); Image.fromarray(u8(at[..., :3] * at[..., 3:] + .5 * (1 - at[..., 3:]))).save(D + "/log/feuilles.jpg")
