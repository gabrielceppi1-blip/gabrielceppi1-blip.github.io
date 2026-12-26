"""python3 force.py <name> <light wanted on the floor> : the strength of the baked light, without baking again; also in the pack already written"""
import sys, json, numpy as np
from PIL import Image
O = "/tmp/claude-0/s/676820219990/scratchpad/v25/objets"
FR = [.92, .99, 1.06]
ZONES = dict(supermarche=[((-4.68, 8.74, .30), (-1.12, 9.44, 2.13), 2.5, FR), ((.70, 8.74, .30), (6.08, 9.44, 2.13), 2.5, FR), ((-1.12, 8.74, .30), (.70, 9.44, 2.13), 1.3, FR), ((-11.62, 9.02, .65), (-6.98, 9.46, 2.3), 2.6, [1.06, 1., .88]), ((-11.02, 5.5, .70), (-6.98, 6.3, 1.44), 1.7, [1.05, 1., .9]), ((-12, 9.72, 0), (12, 16, 3.5), 1.7, [1, 1, 1])])
FACES = dict(supermarche=[(4, 1.7), (5, 1.7), (6, 1.7), (7, 1.7), (9, 1.7), (11, 1.7)])
def force(nom, cible):
    D = np.load(f"{O}/cuisson/{nom}_hdr.npz"); J = json.load(open(f"{O}/cuisson/{nom}.json")); r = J["rects"][J.get("sol", 8)]; z = D["a"][r[1]:r[1] + r[3], r[0]:r[0] + r[2]].astype(np.float32).mean(-1); med = float(np.median(z[z > .02])); print("sol", round(med, 3)); G = cible / med; v = lambda q: (np.clip(q.astype(np.float32) * G / 9, 0, 1) ** .5 * 255)
    # the brightest places are bent, never burnt
    dou = lambda q: np.where(q > 2.2, 2.2 + 1.6 * np.tanh((q - 2.2) / 3.2), q); w = lambda q: np.sqrt(np.clip(dou(q.astype(np.float32) * G) / 9, 0, 1)) * 255
    A, K = D["a"].astype(np.float32), D["k"].astype(np.float32); P = np.load(f"{O}/cuisson/{nom}.npz")["P"]
    # places lifted by hand: [low corner, high corner, strength, tint]; and whole faces of the light picture
    for lo, hi, f, t in ZONES.get(nom, []): m = ((P > lo) & (P < hi)).all(1); K[m] *= np.array(t) * f
    for i, f in FACES.get(nom, []): x, y, l, h = J["rects"][i]; A[y:y + h, x:x + l] *= f
    D = dict(a=A, k=K)
    Image.fromarray(w(D["a"]).round().astype(np.uint8)).save(f"{O}/sortie/lum_{nom}.webp", quality=95); np.save(f"{O}/cuisson/{nom}_e.npy", w(D["k"]).round().astype(np.uint8)); print("force", round(G, 2))
if __name__ == "__main__": force(sys.argv[1], float(sys.argv[2]))
