"""The mountains beyond the edge of the second map, and the open sea in the south. python horizon.py <folder of terrain_2.py> <out folder> [picture.jpg] -> horizon_2.bin (read by horizon.js), placements_2.json (its trees outside)
The land rises slowly, rivers and rock falls carve it (the C below, built on the spot by cc): long ridges with their spurs, ravines, scree at the foot."""
import ctypes, json, math, os, random, struct, subprocess, sys, tempfile
import numpy as np
D, OUT = sys.argv[1:3]; H = np.load(D + "/hauteur_fin.npy").astype(float); HA = 448
SOLEIL = np.array((.66, -.56, .50)); SOLEIL = SOLEIL / np.linalg.norm(SOLEIL)      # east, north, up: the same as AIR2 in iles.js
S = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
PX = 4.; W = 3200.; M = int(W / PX) + 1; ax = np.linspace(-W / 2, W / 2, M); GX, GY = np.meshgrid(ax, ax[::-1])      # a picture of the heights, north up, 4 m a point
rnd = np.random.default_rng(29); T_ = rnd.random((256, 256))
def perlin(x, y, k):
    """Noise without a grid one can see, from -.7 to .7."""
    i, j = np.floor(x).astype(int), np.floor(y).astype(int); f, g = x - i, y - j; u, v = f * f * f * (f * (f * 6 - 15) + 10), g * g * g * (g * (g * 6 - 15) + 10)
    def p(a, b): t = T_[(i + a + k * 37) & 255, (j + b + k * 91) & 255] * 6.2832; return np.cos(t) * (f - a) + np.sin(t) * (g - b)
    return (p(0, 0) * (1 - u) + p(1, 0) * u) * (1 - v) + (p(0, 1) * (1 - u) + p(1, 1) * u) * v
def fbm(x, y, k, n=4): return sum(perlin(x * 2 ** i, y * 2 ** i, k + i) * .5 ** i for i in range(n))
def bord(x, y): c, r = np.clip(x + HA, 0, 895.99), np.clip(HA - y, 0, 895.99); i, j = r.astype(int), c.astype(int); a, b = r - i, c - j; return (H[i, j] * (1 - b) + H[i, j + 1] * b) * (1 - a) + (H[i + 1, j] * (1 - b) + H[i + 1, j + 1] * b) * a
def at(G, x, y): n = G.shape[0]; p = W / (n - 1); c, r = np.clip((x + W / 2) / p, 0, n - 1.01), np.clip((W / 2 - y) / p, 0, n - 1.01); i, j = r.astype(int), c.astype(int); a, b = r - i, c - j; return (G[i, j] * (1 - b) + G[i, j + 1] * b) * (1 - a) + (G[i + 1, j] * (1 - b) + G[i + 1, j + 1] * b) * a
def flou(z, m):
    """Soft mean over about m metres."""
    r = max(1, round(m / PX / 2))
    for _ in range(3):
        for ax_ in (0, 1): p = np.pad(z, [(r + 1, r) if a == ax_ else (0, 0) for a in (0, 1)], mode="edge"); c = np.cumsum(p, ax_); z = (np.take(c, range(2 * r + 1, c.shape[ax_]), ax_) - np.take(c, range(0, c.shape[ax_] - 2 * r - 1), ax_)) / (2 * r + 1)
    return z
# ---------- Water and rock falls ----------
C_ = r"""
#include <math.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct{float z;int c;}E;static E*T;static int N;
static void met(float z,int c){int i=N++;while(i){int p=(i-1)/2;if(T[p].z<=z)break;T[i]=T[p];i=p;}T[i].z=z;T[i].c=c;}
static E ote(void){E r=T[0],e=T[--N];int i=0;for(;;){int k=2*i+1;if(k>=N)break;if(k+1<N&&T[k+1].z<T[k].z)k++;if(T[k].z>=e.z)break;T[i]=T[k];i=k;}T[i]=e;return r;}
/* h heights, U how fast the land rises, K how soft the rock is, fixe: what never moves (where the water leaves), tc: the steepest slope the rock can hold, bx by: the side where it holds best, A: the water that passes */
void erode(float*h,const float*U,const float*K,const uint8_t*fixe,const float*tc,const float*bx,const float*by,float*A,int n,float px,int pas,float Ac){
 int m=n*n,*O=malloc(m*4),*G=malloc(m*4),*Q=malloc(m*4);T=malloc((m+9)*sizeof(E));const int DX[16]={1,1,0,-1,-1,-1,0,1,2,1,-1,-2,-2,-1,1,2},DY[16]={0,1,1,1,0,-1,-1,-1,1,2,2,1,-1,-2,-2,-1};float DL[16];for(int d=0;d<16;d++)DL[d]=sqrtf(DX[d]*DX[d]+DY[d]*DY[d]);
 for(int s=0;s<pas;s++){int k=0;N=0;for(int i=0;i<m;i++){Q[i]=-1;G[i]=-1;if(fixe[i]){Q[i]=-2;met(h[i],i);}}
  while(N){E e=ote();int c=e.c,x=c%n,y=c/n;Q[c]=k;O[k++]=c;for(int d=0;d<8;d++){int X=x+DX[d],Y=y+DY[d],q=Y*n+X;if(X<0||Y<0||X>=n||Y>=n||Q[q]!=-1)continue;Q[q]=-2;G[q]=c;met(h[q]>e.z?h[q]:e.z+1e-4f,q);}}
  for(int i=0;i<m;i++)A[i]=px*px;
  for(int i=0;i<k;i++){int c=O[i];if(fixe[c])continue;int x=c%n,y=c/n;float b=0;for(int d=0;d<16;d++){int X=x+DX[d],Y=y+DY[d],q=Y*n+X;if(X<0||Y<0||X>=n||Y>=n||Q[q]>Q[c])continue;float p=(h[c]-h[q])/DL[d];if(p>b){b=p;G[c]=q;}}}
  for(int i=k-1;i>=0;i--){int c=O[i];if(!fixe[c])A[G[c]]+=A[c];}
  for(int i=0;i<k;i++){int c=O[i];if(fixe[c])continue;int g=G[c],dx=c%n-g%n,dy=c/n-g/n;float l=px*sqrtf(dx*dx+dy*dy),F=K[c]*sqrtf(A[c])*A[c]/(A[c]+Ac)/l,z=(h[c]+U[c]+F*h[g])/(1+F),t=tc[c]*(1+(dx*bx[c]-dy*by[c])*px/l);if(z>h[g]+l*t)z=h[g]+l*t;if(z<h[g]+.002f)z=h[g]+.002f;h[c]=z;}}
 free(O);free(G);free(Q);free(T);}
"""
def carve(h, U, K, fixe, tc, bx, by, pas, Ac, px):
    global _L
    if "_L" not in globals():
        t = tempfile.mkdtemp(); open(t + "/erosion.c", "w").write(C_); subprocess.run(["cc", "-O2", "-shared", "-fPIC", "-o", t + "/erosion.so", t + "/erosion.c", "-lm"], check=True); _L = ctypes.CDLL(t + "/erosion.so")
    f = lambda a: np.ascontiguousarray(a, np.float32); h = f(h).copy(); A = np.zeros_like(h); L = [f(a) for a in (U, K)]; F = np.ascontiguousarray(fixe, np.uint8); R = [f(a) for a in (tc, bx, by)]; p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
    _L.erode(p(h), p(L[0]), p(L[1]), p(F), p(R[0]), p(R[1]), p(R[2]), p(A), h.shape[0], ctypes.c_float(px), pas, ctypes.c_float(Ac)); return h.astype(float), A.astype(float)
# ---------- The land: where it rises, how hard it is ----------
def champ(GX, GY, px, z0, pas, Ac):
    q = np.maximum(abs(GX), abs(GY)); s = np.maximum(0, q - 448.); k = 447 / np.maximum(q, 447); B = bord(GX * k, GY * k); r = np.hypot(GX, GY); az = np.degrees(np.arctan2(GX, GY)) % 360
    fj = np.maximum(np.maximum(-150 - .32 * s - GX, GX - 330 - .30 * s), GY + 470.); mer = fj < 20      # the arm of the sea opens towards the south
    ec = lambda a: abs((az - a + 180) % 360 - 180)
    # the great massifs: bearing, distance, width of the bearing, length, strength ; between them the passes
    som = sum(f * np.exp(-(ec(a) / da) ** 2 - ((r - d) / dr) ** 2) for a, d, da, dr, f in MASSIFS); lent = fbm(GX / 620, GY / 620, 40, 3)
    U = (.30 + .75 * som + .55 * lent) * S(s, 0, 330) * S(1590 - r, 0, 420) * S(fj, 30, 330); U = np.maximum(U, .035) * 3.95
    dur = fbm(GX / 210, GY / 210, 50, 3); K = .058 * np.exp(-.9 * dur - .50 * som); alt = S(z0, 90, 210)
    tc = (.58 + .50 * alt) * np.exp(1.25 * fbm(GX / 110, GY / 110, 55, 4)); t = 2.4 * fbm(GX / 700, GY / 700, 60, 2) * 3.14 + .7; bx, by = .30 * np.cos(t), .30 * np.sin(t)
    fixe = (q <= 448) | mer | (r > 1592); z = np.where(q <= 448, bord(np.clip(GX, -447, 447), np.clip(GY, -447, 447)), z0); z = np.where(mer, -9., z); z = np.where(r > 1592, 4 + 56 * S(fj, 100, 700), z)
    return carve(z, U, K, fixe, np.clip(tc, .42, 1.45), bx, by, pas, Ac, px) + (B, s, fj, mer, q)
MASSIFS = [(338, 830, 14, 230, 1.45), (15, 1010, 20, 260, .85), (52, 960, 17, 240, 1.05), (92, 980, 15, 240, .80), (128, 1000, 14, 260, .85), (223, 1090, 11, 260, 1.55), (240, 1010, 10, 240, 1.45), (264, 1090, 11, 260, 1.05), (289, 980, 12, 240, .85), (313, 1080, 11, 260, 1.05)]
g8 = np.linspace(-W / 2, W / 2, M // 2 + 1); X8, Y8 = np.meshgrid(g8, g8[::-1]); q8 = np.maximum(abs(X8), abs(Y8)); k8 = 447 / np.maximum(q8, 447); z = bord(X8 * k8, Y8 * k8) * .8 + 10 + 18 * fbm(X8 / 120, Y8 / 120, 30, 4)
for i in range(5): z = champ(X8, Y8, PX * 2, z, 70, 3000.)[0]
z = at(z, GX, GY) + 1.5 * fbm(GX / 40, GY / 40, 33, 3); z, eau, B, s, fj, mer, q = champ(GX, GY, PX, z, 50, 3000.)
w_ = [14 * perlin(GX / 95, GY / 95, k) + 5 * perlin(GX / 31, GY / 31, k + 2) for k in (90, 94)]; z = np.where(q > 456, at(z, GX + w_[0] * S(s, 8, 90), GY + w_[1] * S(s, 8, 90)), z)
z = z + S(z, 130, 270) * np.maximum(z - 130, 0) * np.minimum(.10 + .60 * fbm(GX / 210, GY / 210, 77, 2), .24) * S(s, 60, 260)      # some summits stand out, some passes are lower
# the joint with the map: the land leaves its edge at its height and its slope ; then snow and scree fill the hollows, the crests stay sharp
z = np.maximum(z, B - .34 * s * (fj > 60)); k_ = S(s, 2, 120); z = np.where(q > 447, B * (1 - k_) + z * k_, B)
v_ = S(s, 50, 200); z = z + (flou(z, 14) - flou(z, 120)) * .75 * v_; doux = flou(z, 20); z = z + np.clip(doux - z, 0, 6) * .5 * v_      # spurs and ravines a little stronger than the river makes them
terre = S(fj, 0, 200 + .3 * s); z = np.where(q > 449, 7 + 7 * np.logaddexp(0, (z - 9) / 7) - .7 + 5 * fbm(GX / 90, GY / 90, 98, 3) * S(s, 5, 60), z); cote = fj - 34 + (190 * fbm(GX / 330, GY / 330, 96, 2) + 42 * perlin(GX / 85, GY / 85, 97)) * S(s, 0, 160); z = np.where(q > 447, np.minimum(z, -9 + .20 * np.maximum(cote + 40, 0) ** 1.10), z)      # no pond under the level of the sea, a coast with coves
PICS = []; t = np.where((q > 560) & (np.hypot(GX, GY) < 1300), flou(z, 9), 0)      # a point of the mesh stands on every summit, a little sharper than the rain left it
while True:
    i, j = np.unravel_index(np.argmax(t), t.shape)
    if t[i, j] < 185: break
    x, y = GX[i, j], GY[i, j]; d = np.hypot(GX - x, GY - y); t[d < 75] = 0; PICS.append((x, y)); k = float(S(z[i, j], 255, 330)); e = 4 * rnd.random() ** 2 + 5 * k; z = z + e * np.clip(1 - d / 62, 0, 1) ** 1.7 - (e * .3 + 11 * k) * np.clip(d / 44, 0, 1) * np.clip((150 - d) / 80, 0, 1)
print("sommets", len(PICS)); print("hauteurs", z.max().round(), np.percentile(z[q > 700], (50, 90, 99)).round(), "octets erosion", eau.max().round())
# ---------- The light: what the sun sees, and how much sky ----------
gy, gx = np.gradient(z, PX); gy = -gy
def soleil(x, y, h):
    o = np.full(x.shape, 9.); t = 7.
    while t < 1100: o = np.minimum(o, (h + 1 + SOLEIL[2] * t - at(z, x + SOLEIL[0] * t, y + SOLEIL[1] * t)) / t); t *= 1.16
    return S(o, -.035, .05)
def ciel(x, y, h):
    a = 0
    for g in range(8):
        c, e = math.cos(g * math.pi / 4), math.sin(g * math.pi / 4); m_ = np.zeros(x.shape)
        for t in (9, 22, 50, 110, 230): m_ = np.maximum(m_, (at(z, x + c * t, y + e * t) - h) / t)
        a = a + 1 / np.sqrt(1 + m_ * m_)
    return a / 8
# ---------- The mesh: rings from the edge of the map (a square) to a circle far away ; from ring DEMI on horizon.js takes one point out of two ----------
K = 200; DEMI = 16; RING = [445., 448.5]; pas = 4.4
while RING[-1] < 1480: r = RING[-1]; RING.append(r + pas); pas = min(pas * 1.05, 13.) if r < 1130 else min(pas * 1.10, 42)
u = np.linspace(-1, 1, K, endpoint=False); C = np.concatenate([np.c_[u, -np.ones(K)], np.c_[np.ones(K), u], np.c_[-u, np.ones(K)], np.c_[-np.ones(K), -u]]); L_ = np.hypot(*C.T); X, Y = [np.zeros((len(RING), 4 * K)) for _ in range(2)]      # anticlockwise from the south-west corner
for k_, r in enumerate(RING): t = S(r, 448, 1000) * .6; P = C * r; P = P * (1 - t) + P / L_[:, None] * 1.08 * t; X[k_], Y[k_] = P.T
# each point slides to the crest or to the bottom of the ravine that is near it: sharp ridges with few triangles
cr = flou(z, 10) - flou(z, 60); cr = np.where(cr > 0, cr, -.7 * cr); X0, Y0 = X.copy(), Y.copy(); best = np.full(X.shape, -1e9); pt = np.where(np.arange(len(RING)) < DEMI, 1, 2)[:, None]
ex, ey = [np.where(pt == 1, np.roll(a, -1, 1) - np.roll(a, 1, 1), np.roll(a, -2, 1) - np.roll(a, 2, 1)) / 2 for a in (X0, Y0)]; rx, ry = [np.gradient(a, axis=0) for a in (X0, Y0)]; force = S(np.array(RING), 470, 560)[:, None]
for a in np.linspace(-.44, .44, 7):
    for b in np.linspace(-.44, .44, 7):
        x, y = X0 + (ex * a + rx * b) * force, Y0 + (ey * a + ry * b) * force; v = at(cr, x, y) - (a * a + b * b) * 5.; m = v > best; best[m] = v[m]; X[m] = x[m]; Y[m] = y[m]
for x, y in PICS:
    d = np.hypot(X - x, Y - y) + 1e6 * ((np.arange(len(RING)) >= DEMI)[:, None] & (np.arange(4 * K) % 2 == 1)[None]); i, j = np.unravel_index(np.argmin(d), d.shape); X[i, j], Y[i, j] = x, y
def plies():
    """The points of the squares that are folded or hollow."""
    m = np.zeros(X.shape, bool)
    for r0, r1, p in ((0, DEMI - 1, 1), (DEMI - 1, len(RING) - 1, 2)):
        q = [np.stack([np.roll(G, -e * p, 1)[r0 + g:r1 + g, ::p] for G in (X, Y)], -1) for g, e in ((0, 0), (1, 0), (1, 1), (0, 1))]; k = np.stack([(lambda u, v: u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0])(q[(i + 1) % 4] - q[i], q[i - 1] - q[i]) for i in range(4)]); r, i = np.where((k * np.sign(np.median(k))).min(0) < .5)
        for g, e in ((0, 0), (1, 0), (1, 1), (0, 1)): m[r + r0 + g, (i * p + e * p) % (4 * K)] = True
    return m
for _ in range(12):
    m = plies()
    if not m.any(): break
    print("points remis en place", m.sum()); X[m] = X[m] * .5 + X0[m] * .5; Y[m] = Y[m] * .5 + Y0[m] * .5
zm = z * .8 + flou(z, 9) * .2; loin = S(np.array(RING), 1480, 1260)[:, None]; Z = at(zm, X, Y) * loin - 14 * (1 - loin);      # behind the crests the land goes down into the sea: its end is never a cliff
bx_, by_ = np.clip(X[:2], -447, 447), np.clip(Y[:2], -447, 447); Z[:2] = bord(bx_, by_) - np.array([[2.2], [.35]])
V, O = soleil(X, Y, Z), ciel(X, Y, Z); lo, hi = float(Z.min()), float(Z.max())
A = np.zeros(Z.shape, dtype=[("x", "<i2"), ("y", "<i2"), ("z", "<u2"), ("v", "u1"), ("o", "u1")]); A["x"] = np.round(X * 16).clip(-32767, 32767); A["y"] = np.round(Y * 16).clip(-32767, 32767); A["z"] = np.round((Z - lo) / (hi - lo) * 65535); A["v"] = V * 255; A["o"] = O * 255
open(OUT + "/horizon_2.bin", "wb").write(struct.pack("<HHff", *Z.shape, lo, hi) + A.tobytes()); print("horizon", Z.shape, round(lo), round(hi), 12 + A.nbytes, "octets", DEMI * 1600 + (len(RING) - 1 - DEMI) * 800, "triangles")
# ---------- The forest goes on outside: nobody sees where the map ends ----------
def faces(r0, r1):
    """The triangles as horizon.js makes them: the short way across each square, one point out of two from ring DEMI on."""
    I = np.arange(Z.size).reshape(Z.shape); h_ = Z.reshape(-1); F = []; R_ = []
    for r in range(r0, r1):
        p = 1 if r < DEMI else 2; a, m, c = I[r, ::2 if r >= DEMI - 1 else 1], np.roll(I[r], -1)[::2], np.roll(I[r], -(2 if r >= DEMI - 1 else 1))[::2 if r >= DEMI - 1 else 1]; f, h = I[r + 1, ::2 if r >= DEMI - 1 else 1], np.roll(I[r + 1], -(2 if r >= DEMI - 1 else 1))[::2 if r >= DEMI - 1 else 1]
        t = np.stack([a, f, m, m, f, h, m, h, c], 1) if r == DEMI - 1 else np.where((abs(h_[a] - h_[h]) < abs(h_[c] - h_[f]))[:, None], np.stack([a, f, h, a, h, c], 1), np.stack([a, f, c, c, f, h], 1)); t = t.reshape(-1, 3); F.append(t); R_ += [r] * len(t)
    return np.concatenate(F), np.array(R_)
p_ = OUT + "/placements_2.json"
if os.path.exists(p_):
    PL = json.load(open(p_)); I = PL["inst"]; Q = random.Random(41); n0 = np.load(D + "/champs.npz")["neige"]; busy = {}; add = 0
    for k in ("sapin", "arbre_a", "arbre_b"): I[k] = [q for q in I[k] if max(abs(q[0]), abs(q[1])) < 446]
    for k in ("sapin", "arbre_a", "arbre_b"):
        for q in I[k]: busy.setdefault((int(q[0] // 5), int(q[1] // 5)), []).append(q[:2])
    F, R_ = faces(1, next(i for i, r in enumerate(RING) if r > 700)); P3 = np.stack([X, Y, Z], 2).reshape(-1, 3); a_, b_, c_ = [P3[F[:, i]] for i in range(3)]; nn = np.cross(b_ - a_, c_ - a_); ln = np.linalg.norm(nn, axis=1) + 1e-9; pent = abs(nn[:, 2]) / ln
    pd = ln * np.interp(np.array(RING)[R_], [448, 480, 540, 700], [1, .8, .42, .16]) * (pent > .74); pd = list(np.cumsum(pd))
    for _ in range(40000):
        if add >= 2300: break
        t = Q.choices(range(len(F)), cum_weights=pd)[0]; u, v = Q.random(), Q.random(); u, v = (u, v) if u + v < 1 else (1 - u, 1 - v); p = a_[t] + (b_[t] - a_[t]) * u + (c_[t] - a_[t]) * v
        if p[2] < 5 or p[2] > 112 + 46 * Q.random() or max(abs(p[0]), abs(p[1])) < 447: continue
        g = (int(p[0] // 5), int(p[1] // 5))
        if any((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 < 20 for d in range(-1, 2) for e in range(-1, 2) for q in busy.get((g[0] + d, g[1] + e), [])): continue
        far = float(S(max(abs(p[0]), abs(p[1])) - 448, 3, 110)); w = float(n0[int(np.clip(448 - p[1], 0, 896)), int(np.clip(p[0] + 448, 0, 896))]) * (1 - far) + far * float(S(p[2], 108, 160)); k = "sapin" if p[2] > 80 or w > .4 or Q.random() < .80 else Q.choice(("arbre_a", "arbre_b"))
        I[k].append([round(float(p[0]), 2), round(float(p[1]), 2), round(float(p[2]) - .25, 2), round(Q.random() * 360, 1), round(Q.uniform(.95, 1.5), 2), 8 if k == "sapin" and w > .4 else Q.randrange(4)]); busy.setdefault(g, []).append((p[0], p[1])); add += 1
    if os.path.islink(p_): os.remove(p_)
    json.dump(PL, open(p_, "w"), separators=(",", ":")); print("arbres dehors", add)
if len(sys.argv) > 3:
    from PIL import Image
    gy, gx = np.gradient(z, PX); n = np.dstack([-gx, gy, np.ones_like(z)]); n /= np.linalg.norm(n, axis=2)[..., None]; g = np.clip((n * SOLEIL).sum(2), 0, 1); Image.fromarray((np.clip(g, 0, 1) ** .7 * 255).astype(np.uint8)).save(sys.argv[3]); Image.fromarray(np.clip(z / 360 * 255, 0, 255).astype(np.uint8)).save(sys.argv[3].replace(".", "_h."))
