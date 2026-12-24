"""python3 -I ph.py <dir> <res> model…  |  python3 -I ph.py <dir> <res> tex:<name>… : Poly Haven (CC0), each in its own new folder"""
import sys, os, json, urllib.request, concurrent.futures as cf
D, RES, L = sys.argv[1], sys.argv[2], sys.argv[3:]
def get(u, f=None):
    for k in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "asset-fetch/1.0"}), timeout=60).read()
            if f: os.makedirs(os.path.dirname(f), exist_ok=True); open(f, "wb").write(r)
            return r
        except Exception as e: err = e
    print("rate", u, err); return None
def one(n):
    t = n.startswith("tex:"); n = n[4:] if t else n; j = json.loads(get("https://api.polyhaven.com/files/" + n)); d = f"{D}/{n}"; os.makedirs(d, exist_ok=True)
    if t:
        for k, s in (("Diffuse", "col"), ("nor_gl", "nor"), ("arm", "arm"), ("Rough", "rug")):
            if k in j and RES in j[k]: get(j[k][RES]["jpg"]["url"], f"{d}/{s}.jpg")
        return n
    if "gltf" not in j: return "SANS:" + n
    g = j["gltf"][RES]["gltf"]; get(g["url"], f"{d}/m.gltf")
    for p, q in g["include"].items():
        q_ = os.path.normpath(p)
        if q_.startswith("..") or os.path.isabs(q_): continue
        if "nor_" in p or "_arm" in p or "rough" in p or "metal" in p.split("/")[-1].split("_")[-2:]: pass
        get(q["url"], f"{d}/{q_}")
    return n
with cf.ThreadPoolExecutor(6) as E:
    for n in E.map(one, L): print(n, end=" ", flush=True)
