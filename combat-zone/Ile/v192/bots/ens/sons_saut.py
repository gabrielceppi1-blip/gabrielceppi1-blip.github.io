"""Plane, jump, parachute and landing sounds, made from scratch. Run: python3 sons_saut.py <folder>"""
import subprocess, sys
import numpy as np
SR = 44100; R = np.random.default_rng(7); O = sys.argv[1]
def band(n, lo, hi, tilt=0.):
    """Noise between two frequencies; it loops without a seam."""
    w = np.fft.rfftfreq(n, 1 / SR); F = R.normal(size=len(w)) + 1j * R.normal(size=len(w)); w[0] = 1
    a = np.fft.irfft(F * (1 / (1 + (lo / w) ** 4)) * (1 / (1 + (w / hi) ** 4)) * w ** tilt, n); return a / np.abs(a).std() / 3
def slow(n, k, lo=0., hi=1.):
    """A slow random swing that loops: k is the number of swings."""
    t = np.arange(n) / n * 2 * np.pi; a = sum(np.sin(t * (i + 1) + R.uniform(0, 6.28)) / (1 + abs(i + 1 - k) * .5) for i in range(int(k * 2))); a -= a.min(); return lo + (hi - lo) * a / a.max()
def at(dst, a, s, g=1.):
    i = int(s * SR); m = min(len(a), len(dst) - i); dst[i:i + m] += a[:m] * g
def env(n, up, down, p=1.):
    t = np.arange(n) / SR; return np.minimum(1, t / up) * np.exp(-np.maximum(0, t - up) / down) ** p
def save(name, a, loop=False, rate="64k", gain=.9):
    if loop: a = np.concatenate([a[-SR // 5:], a, a[:SR // 5]])       # the game turns between .2 s and .2 s before the end
    a = np.tanh(a / np.percentile(np.abs(a), 99.7) * .9); a = a / np.abs(a).max() * gain
    if not loop: a[-800:] *= np.linspace(1, 0, 800)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "32000", "-b:a", rate, f"{O}/{name}.mp3"], input=a.astype(np.float32).tobytes(), check=True)

# --- In the hold of a four-engined cargo plane: propellers that drift in and out of step, turbine, the hull that shakes ---
P = 6; n = P * SR; t = np.arange(n) / SR; a = np.zeros(n)
for k, f in enumerate((408, 410, 413, 409)):                          # whole turns in 6 s: 68 Hz and its neighbours
    f0 = f / P; ph = R.uniform(0, 6.28)
    for h, g in enumerate((1, .62, .40, .27, .17, .12, .08), 1): a += g * np.sin(2 * np.pi * f0 * h * t + ph * h) * .30
a *= .8 + .2 * slow(n, 5); a += band(n, 30, 130) * .75 + band(n, 200, 1300, -.4) * .38 * slow(n, 7, .75, 1)
a += .022 * np.sin(2 * np.pi * (1530 + 1 / 3) * t) + .016 * np.sin(2 * np.pi * (2294 + 1 / 6) * t)
save("avion", a, True)

# --- Out of the door: the shoes leave the ramp, then the air hits ---
n = int(1.9 * SR); a = np.zeros(n); at(a, band(int(.12 * SR), 60, 420) * env(int(.12 * SR), .003, .03), 0, .9); m = int(1.8 * SR); u = np.arange(m) / m
w = band(m, 110, 700) * (1 - u) + band(m, 380, 2600) * u; at(a, w * np.minimum(1, u / .16) ** 2 * (1 - .55 * u) * (1 + .35 * np.sin(2 * np.pi * 9 * u * 1.8)), .06, .95); a[-SR // 2:] *= np.linspace(1, 0, SR // 2)
save("saut", a)

# --- Free fall: the wind roars and the clothes flutter ---
n = 5 * SR; fl = np.maximum(0, np.sin(2 * np.pi * (17 * np.arange(n) / SR) + 2.2 * slow(n, 9, -1, 1))) ** 2
save("chute", band(n, 90, 520) * slow(n, 6, .65, 1) + band(n, 500, 2300, -.3) * .5 * slow(n, 8, .5, 1) + band(n, 700, 3600) * fl * .28, True)

# --- The parachute opens: the bag tears, the lines run out, the cloth fills in one blow, then it flaps and settles ---
n = int(2.6 * SR); a = np.zeros(n); at(a, band(int(.16 * SR), 1800, 7000) * env(int(.16 * SR), .01, .05), 0, .4)
for i in range(16): at(a, band(700, 900, 5200) * env(700, .001, .003), .10 + i * .019, .28 + i * .012)
m = int(.75 * SR); q = np.arange(m) / SR; at(a, np.sin(2 * np.pi * (46 * q + 7 * (1 - np.exp(-q * 11)))) * env(m, .012, .16), .44, 1.25); at(a, band(m, 60, 620) * env(m, .008, .11), .44, 1.2); at(a, band(int(.2 * SR), 700, 6500) * env(int(.2 * SR), .002, .03), .45, .6)
s = .66
for i in range(9): m = int(.12 * SR); at(a, band(m, 160, 1500) * env(m, .010, .026), s, .52 * .82 ** i); s += .085 + i * .017
m = int(1.9 * SR); at(a, band(m, 200, 900) * env(m, .1, .8), .6, .16)
save("voile", a)

# --- Under the canopy: soft wind, the cloth that breathes, a strap that creaks ---
n = 6 * SR; a = band(n, 120, 620) * slow(n, 5, .55, 1) * .7; z = np.zeros(n)
for s in (.5, .72, 1.6, 2.35, 2.5, 3.4, 4.3, 4.47, 5.3): m = int(.2 * SR); at(z, band(m, 140, 1100) * env(m, .03, .045), s, R.uniform(.35, .8))
save("toile", a + z * .8, True, gain=.7)

# --- Landing: heel, toe, the bent knees, the kit that jumps, the breath, the cloth that falls behind ---
def land(name, soft):
    n = int(1.9 * SR); a = np.zeros(n)
    for s, g in ((0, 1.), (.075, .72)):
        m = int(.34 * SR); q = np.arange(m) / SR; at(a, np.sin(2 * np.pi * (52 * q + 3.2 * (1 - np.exp(-q * 30)))) * env(m, .004, .055), s, 1.05 * g)
        at(a, band(m, 70, 480 if soft else 900) * env(m, .002, .04), s, g); at(a, band(m, 700, 3200 if soft else 5200) * env(m, .002, .05 if soft else .018), s, (.34 if soft else .5) * g)
    for s, g in ((.05, .30), (.12, .22), (.19, .12)):                 # buckles and magazines
        m = int(.09 * SR); q = np.arange(m) / SR; at(a, sum(np.sin(2 * np.pi * f * q) * np.exp(-q * 70) for f in (2310, 3470, 5190)) * .22 + band(m, 1500, 6000) * env(m, .001, .012), s, g)
    m = int(.42 * SR); u = np.arange(m) / m; at(a, (band(m, 420, 900) + band(m, 1300, 2300) * .5) * np.sin(np.pi * u) ** 1.4, .17, .20)
    m = int(1.4 * SR); u = np.arange(m) / m; at(a, band(m, 260, 2600, -.2) * np.sin(np.pi * u ** .6) ** 2 * (.6 + .4 * np.sin(2 * np.pi * 7 * u * 1.4 + 3 * u * u)), .32, .20)
    save(name, a)
land("atterrit", False); land("atterrit_herbe", True)
