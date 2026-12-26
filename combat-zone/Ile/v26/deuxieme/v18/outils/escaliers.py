"""Stone steps for the doors that stand too high above the ground: marches_1 … marches_8, 34 cm of height each more. The door is at the origin, the way down towards -y."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
for c in range(1, 9):
    M = Maison.__new__(Maison); M.kind = f"marches_{c}"; M.garder = False; M.mats = {}; M.L = {}; M.quads = []; M.rooms = []; M.open = []; M.portes = []; M.hulls = []; M.lamps = []; M.assets = {}; M.sweep = []; M.trap = []; M.note = []; M.items = []; M.extra = []; M.src = {}; M.col = np.zeros((0, 3, 8)); H, n, w = c * .34, c * 2, .95
    M.box((-w, -.55, -H - 1.), (w, .02, 0), "Pierre de taille", "swet")                 # the landing
    for i in range(1, n): M.box((-w, -.55 - i * .30, -H - 1.), (w, -.55 - (i - 1) * .30, -i * H / n), "Pierre de taille", "swet", col=False)
    y = -.55 - (n - 1) * .30; q = [(-w, y - .34, -H), (w, y - .34, -H), (w, -.50, .005), (-w, -.50, .005)]; M.poly(q, "Pierre de taille", "", True)
    for s in (-1, 1): a = [(s * w, -.55, 0), (s * w, y - .3, -H), (s * w, y - .3, -H - 1.), (s * w, -.55, -H - 1.)]; M.poly(a if s < 0 else a[::-1], "Pierre de taille", "", True)
    if c >= 3:
        for s in (-1, 1): M.garde_corps((s * (w - .06), -.05, 0), (s * (w - .06), -.55, 0), 1., "Fer", "near"); M.garde_corps((s * (w - .06), -.55, 0), (s * (w - .06), y - .15, -H + .02), 1., "Fer", "near")
    M.fini()
