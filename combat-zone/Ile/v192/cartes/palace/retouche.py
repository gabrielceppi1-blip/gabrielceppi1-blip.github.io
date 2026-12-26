"""retouche.py <id> [lift=g,s,f]: colours, air, film and camera places taken again from the plan, without cooking the light. lift: the dark places of the light raised (light x (1 + g exp(-light / s)) + f). Reads and writes sortie/."""
import sys, os; sys.path.insert(0, '/tmp/claude-0/s/676820219990/scratchpad/v192/outils')
from atelier import *
import atelier
ID = sys.argv[1]; D = f'{S}/v192/cartes/{ID}'; SO = D + '/sortie'; J = json.load(open(f'{SO}/plus_esc_{ID}.json')); inf = J['carte']
bpy.ops.wm.read_factory_settings(use_empty=True); C = Carte(ID); ns = dict(vars(atelier)); ns.update(C=C, ICI=D); exec(compile(open(D + '/plan.py').read(), D + '/plan.py', 'exec'), ns); ns['plan'](C)
J['mats'] = {n: fiche(n) if n in MAT else J['mats'][n] for n in J['mats']}
air = dict(C.infos.get('air', {}))
if C.soleil_: (a, b, c), q, f = C.soleil_; air.update(cap=[a, c, -b], soleil=list(q), force=f)
else: air.setdefault('cap', [.3, .9, .2]); air.update(force=0., soleil=[1, 1, 1])
inf['air'] = air; inf['cam'] = C.cam; l = next((x[5:] for x in sys.argv if x.startswith('lift=')), None)
if l:
    g_, s_, f_ = [float(v) for v in l.split(',')]; LM = inf['lum']['max']; b = bytearray(open(f'{SO}/plus_esc_{ID}.bin', 'rb').read()); tf = np.array(C.releve[3] if len(getattr(C, 'releve', ())) > 3 else (1, 1, 1), np.float32)
    def monte(v): L = (v.astype(np.float32) / 255) ** 2 * LM; L = L * (1 + g_ * np.exp(-L.mean(-1, keepdims=True) / s_)) + f_ * tf; return np.clip(np.sqrt(np.clip(L / LM, 0, 1)) * 255 + .5, 0, 255).astype(np.uint8)
    f = f'{SO}/{inf["lum"]["f"]}'; im = np.asarray(Image.open(f).convert('RGBA')).copy(); co = im[:6, :6].copy(); im[..., :3] = monte(im[..., :3]); im[:6, :6] = co; Image.fromarray(im, 'RGBA').save(f, 'WEBP', quality=84, method=5, alpha_quality=72, exact=True)
    for p in J['parts']:
        if 'k' in p: v = np.frombuffer(bytes(b[p['k']:p['k'] + p['n'] * 4]), np.uint8).reshape(-1, 4).copy(); v[:, :3] = monte(v[:, :3]); b[p['k']:p['k'] + p['n'] * 4] = v.tobytes()
    open(f'{SO}/plus_esc_{ID}.bin', 'wb').write(b)
json.dump(J, open(f'{SO}/plus_esc_{ID}.json', 'w'), separators=(',', ':'), ensure_ascii=False); print('retouché', ID)
