"""Plans of the buildings of today, cut at the height of a man: grey = seen, red = what stops, blue = doors."""
import json, sys, numpy as np; from PIL import Image, ImageDraw
S = "/tmp/claude-0/s/676820219990/scratchpad/"; I = json.load(open(S + "v22/maisons/inventaire.json")); K = sys.argv[2:]; C = 7; T = 270; im = Image.new("RGB", (C * T, -(-len(K) // C) * T), "white"); d = ImageDraw.Draw(im); cache = {}
for i, kk in enumerate(K):
    k, _, zc = kk.partition('@'); v = I[k]; f = S + "plus21/" + v["f"]; j, b = cache.setdefault(f, (json.load(open(f)), np.fromfile(f[:-5] + ".bin", np.uint8))); a = j["assets"][k]; m = max(abs(q) for n, q in enumerate(v["box"]) if n % 3 < 2) + .3; s = T / 2 / m; ox, oy = (i % C) * T + T / 2, (i // C) * T + T / 2; z0 = (min(q[4] for q in v["sols"]) if v["sols"] else .1) + 1.25; z0 = float(zc) if zc else z0
    for g in np.arange(-int(m), int(m) + 1): d.line((ox + g * s, oy - T / 2, ox + g * s, oy + T / 2), fill=(235, 235, 235) if g % 5 else (170, 200, 170)); d.line((ox - T / 2, oy + g * s, ox + T / 2, oy + g * s), fill=(235, 235, 235) if g % 5 else (170, 200, 170))
    def cut(P, col):
        h = P[..., 2] - z0; up = h > 0; n = up.sum(1); 
        for t, u, c in zip(P[(n > 0) & (n < 3)], up[(n > 0) & (n < 3)], h[(n > 0) & (n < 3)]):
            q = [t[x] + (t[y] - t[x]) * (c[x] / (c[x] - c[y])) for x, y in ((0, 1), (1, 2), (2, 0)) if u[x] != u[y]]; d.line((ox + q[0][0] * s, oy - q[0][1] * s, ox + q[1][0] * s, oy - q[1][1] * s), fill=col)
    for p in [*a["parts"].get("near", []), *a["parts"].get("in", [])]:
        if "Vitrage" in p["m"]: continue
        Q = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); X = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).reshape(-1, 3); cut(Q[X], (110, 110, 110))
    c = a["col"]; c.get("n") and cut(b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3), (230, 90, 80))
    for q in v["battants"]: x, y = q[0]; d.ellipse((ox + x * s - 4, oy - y * s - 4, ox + x * s + 4, oy - y * s + 4), fill=(40, 80, 230)); d.text((ox + x * s + 5, oy - y * s), q[1], fill=(40, 80, 230))
    d.rectangle(((i % C) * T, (i // C) * T, (i % C) * T + T - 1, (i // C) * T + T - 1), outline=(0, 0, 0)); d.text(((i % C) * T + 4, (i // C) * T + 3), f"{kk} z{z0:.2f} h{v['box'][5]:.1f} m{m:.1f} x{v['n']}", fill=(0, 0, 0))
im.save(sys.argv[1])
