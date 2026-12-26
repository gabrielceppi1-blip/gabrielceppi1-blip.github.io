p='/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/neuf/plus_finale3.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b)
r('def compte(*L):','''def loger(A, m, patchs, autres, base):
    """The plain materials of A (patchs: {material: picture h x w x 3}) move into free places of the picture of m: one draw less for each. autres: [(P, N, U)] of everything that uses m."""
    n = 512; g = Image.new("L", (n, n), 0); d = ImageDraw.Draw(g)
    for U in autres:
        for t in (np.asarray(U).reshape(-1, 3, 2) % 1.0001): d.polygon([(x * n, (1 - y) * n) for x, y in t], fill=255, outline=255)
    g = np.asarray(g.filter(__import__("PIL.ImageFilter", fromlist=["x"]).MaxFilter(5))).astype(np.float32) / 255; I = np.pad(g.cumsum(0).cumsum(1), ((1, 0), (1, 0))); pris = []
    P_ = {k: Image.open(f"{base}_{k}.png").convert("RGB") for k in ("col", "nor", "arm_")}
    for mt_, img in patchs.items():
        for c in (120, 96, 72, 56, 44, 32, 24, 16):
            q = [(x, y) for y in range(0, n - c, 4) for x in range(0, n - c, 4) if I[y + c, x + c] - I[y, x + c] - I[y + c, x] + I[y, x] < .5 and all(x + c <= a or a + e <= x or y + c <= b or b + e <= y for a, b, e in pris)]
            if q: break
        x, y = q[0]; pris.append((x, y, c)); print("LOGE", mt_.name, x, y, c)
        for k, im in P_.items():
            f = im.width / n; w = int(c * f); im.paste(img.resize((w, w), Image.LANCZOS) if k == "col" else Image.new("RGB", (w, w), (128, 128, 255) if k == "nor" else (255, 225, 20)), (int(x * f), int(y * f)))
        for l in ("near",):
            v = A.g.pop((l, mt_), None)
            if not v: continue
            U = np.concatenate([e[2] for e in v]); lo, hi = U.min(0), U.max(0); e_ = 5 / n
            for P, N, U in v:
                w = (U - lo) / np.maximum(hi - lo, 1e-6); A.g.setdefault((l, m), []).append((P, N, np.stack([x / n + e_ + w[:, 0] * (c / n - 2 * e_), 1 - (y / n + e_ + w[:, 1] * (c / n - 2 * e_))], 1).astype(np.float32)))
    for k, im in P_.items(): im.save(f"{base}_{k}.png")
def compte(*L):''')
r('print("G2", [(k_[0], k_[1].name, sum(len(x[0]) // 3 for x in v)) for k_, v in W_.g.items()]); ','''mr_ = mt["Wheels_and_Bottom"]; tx = lambda c, a: Image.fromarray(np.clip(np.array(c) * (1 - a / 2 + a * bruit(256, 256, 50) + a * .5 * bruit(256, 256, 5))[..., None], 0, 255).astype(np.uint8))
    loger(W_, mr_, {flanc: tx((90, 87, 78), .30), olive: tx(PEINT, .16), tole3: tx((112, 112, 102), .25)}, [e[2] for Q in (A, B, C, W_) for (l, m), v in Q.g.items() if l == "near" and m is mr_ for e in v], f"{GEN}/Finale3insurgeroues")
    ''')
r('olive, MR, 16, "near", W_)','olive, MR, 20, "near", W_)')
# calmer scratches: bare metal takes half of the paint
r('    return np.clip((v * j + rouille * (1 - j)) * clair, 0, 255)','''    nu = np.clip((l - 92) / 30, 0, 1) * np.clip(1 - (a.max(2, keepdims=True) - a.min(2, keepdims=True)) / 40, 0, 1) * .62; rouille = rouille * (1 - nu) + np.array(rgb) * np.clip(l / 165, .6, 1.1) * nu
    return np.clip((v * j + rouille * (1 - j)) * clair, 0, 255)''')
r('np.clip(peinture(a, sale=.85) * 1.30 + np.array([16, 18, 11]), 0, 255), metal=.3)','np.clip((lambda q: 78 * np.array([1.0, 1.03, .86]) + (q - q.mean(2, keepdims=True)) + (q.mean(2, keepdims=True) - 62) * .85)(peinture(a, sale=.85)), 22, 200), metal=.3)')
r('tl = pbr("Finale3 toile claire", (.40, .39, .30), rough=.95)','tl = pbr("Finale3 toile claire", (.50, .455, .315), rough=.95)')
open(p,'w').write(s)
