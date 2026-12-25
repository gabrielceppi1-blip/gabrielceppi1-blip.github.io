# ---------- Soldiers ----------
TR = {}
_clip = clip
def clip(f, step=1):
    out = _clip(f, step); p = load(f'{D}mvt/m_{f}.max.fbx'); a, b = [int(x) for x in p.animation_data.action.frame_range]; sc = bpy.context.scene; z = []
    for t in (a, b): sc.frame_set(t); z.append((C @ p.matrix_world @ p.pose.bones['Bip01 Pelvis'].matrix).translation.z)
    TR[f] = abs(z[1] - z[0]) / max(1, b - a) * 30
    if TR[f] > .3: colle(f, out, TR[f])
    print('  ', f, len(out), 'images %.2f m/s' % TR[f]); return out
def jambe(m, s, to):
    """The ankle at another place, the knee on its side, the foot turned as before."""
    a, b, h = (m[I[f'{s} {n}']].copy() for n in ('Thigh', 'Calf', 'Foot')); A0, B0, H0 = a.translation, b.translation, h.translation; l1, l2 = (B0 - A0).length, (H0 - B0).length; v = Vector(to) - A0; L = min(v.length, (l1 + l2) * .999); v.normalize(); x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); w = (H0 - A0).normalized(); q = (B0 - A0) - w * (B0 - A0).dot(w); q = q.normalized() + Vector((0, 0, -.15)); q = (q - v * q.dot(v)).normalized(); E = A0 + v * x + q * math.sqrt(max(0, l1 * l1 - x * x))
    moved(m, f'{s} Thigh', Matrix.Translation(A0) @ (B0 - A0).rotation_difference(E - A0).to_matrix().to_4x4() @ Matrix.Translation(-A0) @ a); b = m[I[f'{s} Calf']].copy(); T = A0 + v * L; moved(m, f'{s} Calf', Matrix.Translation(E) @ (m[I[f'{s} Foot']].translation - E).rotation_difference(T - E).to_matrix().to_4x4() @ Matrix.Translation(-E) @ b)
    moved(m, f'{s} Foot', Matrix.Translation(m[I[f'{s} Foot']].translation) @ h.to_3x3().to_4x4())
def colle(nom, F, v):
    """What touches the ground goes back exactly as fast as the body goes forward: no sliding foot."""
    n = len(F); dz = v / 30; g0 = {k: REST[I[k]].translation.y for k in ('L Foot', 'R Foot', 'L Toe0', 'R Toe0')}; dit = []
    for s in 'LR':
        an = np.array([m[I[f'{s} Foot']].translation[:] for m in F]); to = np.array([m[I[f'{s} Toe0']].translation[:] for m in F]); ha, ht = an[:, 1] - g0[f'{s} Foot'], to[:, 1] - g0[f'{s} Toe0']; bas = np.minimum(ha, ht); con = bas < np.percentile(bas, 10) + (.030 if v < 2 else .022)
        k = 1 / (1 + np.exp(np.clip((ha - ht) / .012, -40, 40))); p = an * k[:, None] + to * (1 - k)[:, None]; va = np.roll(an, -1, 0) - an; vt = np.roll(to, -1, 0) - to; vp = va * k[:, None] + vt * (1 - k)[:, None]; vp[-1] = vp[-2]; con &= abs(vp[:, 2] - dz) < dz * .75 + .012
        if con.sum() < 2 or con.all(): dit.append('rien'); continue
        fix = np.zeros((n, 3)); deb = [i for i in range(n) if con[i] and not con[i - 1]]; av = np.abs(vp[con][:, 2] - dz).mean() * 30
        for i0 in deb:
            L = 0
            while con[(i0 + L) % n] and L < n: L += 1
            c = np.zeros((L, 3))
            for j in range(1, L): q = vp[(i0 + j - 1) % n]; c[j] = c[j - 1] - np.array([q[0], 0, q[2] - dz])
            c -= c.mean(0); fix[[(i0 + j) % n for j in range(L)]] = c
        for i0 in [i for i in range(n) if not con[i] and con[i - 1]]:
            L = 0
            while not con[(i0 + L) % n] and L < n: L += 1
            a0, b0 = fix[i0 - 1].copy(), fix[(i0 + L) % n].copy()
            for j in range(L): u = (j + 1) / (L + 1); u = u * u * (3 - 2 * u); fix[(i0 + j) % n] = a0 * (1 - u) + b0 * u
        w = [.25, .5, .25]; fix = sum(k_ * np.roll(fix, q, 0) for q, k_ in zip((-1, 0, 1), w))
        for i, m in enumerate(F): jambe(m, s, Vector(an[i] + fix[i]))
        an2 = np.array([m[I[f'{s} Foot']].translation[:] for m in F]); to2 = np.array([m[I[f'{s} Toe0']].translation[:] for m in F]); v2 = (np.roll(an2, -1, 0) - an2) * k[:, None] + (np.roll(to2, -1, 0) - to2) * (1 - k)[:, None]; v2[-1] = v2[-2]; dit.append('%.2f -> %.2f m/s' % (av, np.abs(v2[con][:, 2] - dz).mean() * 30))
    print('   pieds', nom, dit)
idle, walk, run, slow, fast, crouch = clip('idle_breathe_01', 2), clip('walk_neutral'), clip('run_neutral'), clip('run_slow_01'), clip('run_fast_01'), clip('crouch_idle', 4)[:28]
S2 = lambda i, n, k=1, d=0: math.sin(i / n * 2 * math.pi * k + d)
add('vise', [armed(m, lean=.07, bob=.003 * S2(i, len(idle))) for i, m in enumerate(dup(idle))]); add('marche', [armed(m, k=.16, vers='court', bob=.006 * S2(i, len(walk), 2)) for i, m in enumerate(dup(walk))], 1.45); add('recule', [armed(m, lean=.03) for m in dup(walk)[::-1]], -1.45)
for n, a in (('gauche', .95), ('droite', -.95)): add(n, [armed(turned(m, a)) for m in dup(walk)], 1.45)
add('court', [armed(m, 'court', .18, .16, bob=.010 * S2(i, len(slow), 2)) for i, m in enumerate(dup(slow))], 2.9); add('sprint', [armed(m, 'marche', .27, .3, bob=.014 * S2(i, len(run), 2)) for i, m in enumerate(dup(run))], 3.6)
add('courtg', [armed(turned(m, .8), 'court', .10, .12) for m in dup(slow)], 2.9); add('courtd', [armed(turned(m, -.8), 'court', .10, .12) for m in dup(slow)], 2.9)
add('accroupi', [armed(m, lean=.14, bob=.003 * S2(i, len(crouch))) for i, m in enumerate(dup(crouch))])
add('repos', [armed(m, 'bas', .0, bob=.004 * S2(i, len(idle), 1, 1)) for i, m in enumerate(dup(idle))])
# Reload: the left hand takes the magazine out, brings another one, strikes it home.
L = []; W0 = Vector(WL); MAG = Vector((-.085, -.150, -.010)); POCHE = Vector((-.24, -.42, .10)); N_ = 30
def suit(P, t):
    for (a, p), (b, q) in zip(P, P[1:]):
        if t <= b: k = (t - a) / (b - a); return p.lerp(q, k * k * (3 - 2 * k))
    return P[-1][1]
for i in range(N_):
    t = i / (N_ - 1); m = armed([x.copy() for x in idle[i % len(idle)]], 'vise', .06, k=.30 * math.sin(t * math.pi), vers='court'); g = m.pop(); R3 = g.to_3x3(); p = suit([(0, W0), (.16, MAG), (.24, MAG), (.42, POCHE), (.52, POCHE), (.72, MAG), (.80, MAG + Vector((0, .02, 0))), (1, W0)], t)
    k = max(0, 1 - 2.4 * min(t, 1 - t)) ; q = 1 - k; reach(m, 'L', g @ p, R3 @ FG.lerp(Vector((.35, .70, -.55)), q).normalized(), R3 @ Vector((-.024, .99, .133)).lerp(Vector((.92, .10, .10)), q), (-.5, -1, .1)); about(m, 'Head', 'X', -.22 * math.sin(t * math.pi)); m.append(g); L.append(m)
add('recharge', L)
# In the air under the canopy; hands up on the straps.
L = []
for i in range(24):
    m = [x.copy() for x in REST]; w = math.sin(i / 24 * 2 * math.pi)
    for s, k in (('L', -1), ('R', 1)): about(m, s + ' Thigh', 'X', .30 + .10 * w * k); about(m, s + ' Calf', 'X', -.45 + .06 * w); reach(m, s, (k * .20, 1.92, -.10), (0, 1, 0), (-k, 0, 0), (k, -.3, -.2))
    L.append(m)
add('voile', L)
m = dup(idle)[0]; m = armed(m, k=.3, vers='court')
for s, k in (('L', .75), ('R', .35)): about(m, s + ' Thigh', 'X', k); about(m, s + ' Calf', 'X', -k * 1.3)
add('saut', [m])
# ---------- The dead: each one walks in its own way ----------
def bosse(m, b=.25, cote=0., tete=.0, roule=0., cou=0.):
    """Bent back, leaning to a side, head up or down, on the shoulder."""
    for n, k in (('Spine', .35), ('Spine1', .35), ('Spine2', .30)): about(m, n, 'X', -b * k); about(m, n, 'Z', cote * k)
    about(m, 'Neck', 'X', b * .55 + cou); about(m, 'Head', 'X', b * .35 + tete); about(m, 'Neck', 'Z', roule * .5); about(m, 'Head', 'Z', roule * .5); return m
def bras(m, s, x, y, z, i, n, amp=.05, k=1, d=0., doigts=(-.1, -.4, -1), paume=(0, -1, -.2)):
    """A hand held at x (outside), y, z of the chest, that trembles and reaches."""
    q = -1 if s == 'L' else 1; c = m[I['Spine2']].translation; w = Vector((q * (x + amp * .4 * S2(i, n, k, d + 1)), y + amp * S2(i, n, k, d), z + amp * .8 * S2(i, n, k * 2, d + 2))); reach(m, s, c + w, (q * doigts[0], doigts[1], doigts[2]), (q * paume[0], paume[1], paume[2]), (q * .75, -.75, .15))
wd, wb, ri = clip('walk_drunk'), clip('walk_bruised'), clip('run_injured'); w1, w2, wf, ws = clip('walk_slow_01'), clip('walk_slow_02'), clip('walk_funny_01'), clip('walk_stroll_01'); f2, rn, rs = clip('run_fast_02'), clip('run_funny_02'), slow
def fait(src, f): return [f(m, i, len(src)) for i, m in enumerate(dup(src))]
def a1(m, i, n): bosse(m, .22, .06 * S2(i, n), -.10, .16 * S2(i, n, 1, 1)); bras(m, 'L', .16, .05, -.48, i, n, .06); bras(m, 'R', .20, -.02, -.50, i, n, .07, 1, 2); return m
def a2(m, i, n): bosse(m, .36, -.12, .10, .38, .05); bras(m, 'R', .14, .10, -.46, i, n, .05); bras(m, 'L', .30, -.52, -.10, i, n, .04, 1, 1, (.1, -1, -.25), (-.6, 0, -.6)); return m
def a3(m, i, n): bosse(m, .44, .10, -.30, -.20); bras(m, 'L', .26, -.42, -.26, i, n, .06, 1, 0, (.0, -.9, -.6), (-.5, -.2, .6)); bras(m, 'R', .28, -.38, -.28, i, n, .06, 1, 3, (.0, -.9, -.6), (-.5, -.2, .6)); return m
def a4(m, i, n): bosse(m, .14, .16, .06, -.42); bras(m, 'L', .18, .16, -.44, i, n, .05, 1, 1, (-.2, .3, -1), (0, -1, -.4)); return m
add('z_marche', fait(wd, a1), TR['walk_drunk']); add('z_marche2', fait(w1, a2), TR['walk_slow_01']); add('z_marche3', fait(ws, a3), TR['walk_stroll_01']); add('z_marche4', fait(wf, a4), TR['walk_funny_01'])
def b1(m, i, n): bosse(m, .20, .10 * S2(i, n), -.06, -.24); return m
def b2(m, i, n): bosse(m, .34, -.18, -.12, .30); bras(m, 'L', .15, .02, -.46, i, n, .06); return m
add('z_boite', fait(wb, b1), TR['walk_bruised']); add('z_boite2', fait(wb, b2), TR['walk_bruised'])
def c1(m, i, n): bosse(m, .24, .05 * S2(i, n), -.16, .14 * S2(i, n, 1, 1)); bras(m, 'L', .17, .05, -.45, i, n, .07); bras(m, 'R', .17, .08, -.44, i, n, .07, 1, 3); return m
def c2(m, i, n): bosse(m, .40, .08, -.36, .12); bras(m, 'L', .28, -.24, -.34, i, n, .10, 1, 0, (.0, -.5, -.9), (-.5, -.6, .2)); bras(m, 'R', .24, .02, -.44, i, n, .08, 1, 3); return m
def c3(m, i, n): bosse(m, .30, -.10, -.22, -.24); return m
add('z_court', fait(ri, c1), TR['run_injured']); add('z_court2', fait(rs, c2), TR['run_slow_01']); add('z_court3', fait(rn, c3), TR['run_funny_02'])
def d1(m, i, n): bosse(m, .30, .05 * S2(i, n), -.30, .10 * S2(i, n)); bras(m, 'L', .17, .10, -.47, i, n, .09); bras(m, 'R', .17, .12, -.46, i, n, .09, 1, 3); return m
def d2(m, i, n): bosse(m, .46, .06 * S2(i, n), -.46, .18); return m
def d3(m, i, n): bosse(m, .36, -.06, -.34, -.16); bras(m, 'R', .20, .16, -.42, i, n, .10, 1, 1); bras(m, 'L', .34, -.16, .10, i, n, .14, 1, 2, (.3, -.8, .3), (-.6, -.3, -.6)); return m
add('z_sprint', fait(fast, d1), TR['run_fast_01']); add('z_sprint2', fait(f2, d2), TR['run_fast_02']); add('z_sprint3', fait(fast, d3), TR['run_fast_01'])
def frappe(main='R', n=24):
    L = []; o = 'L' if main == 'R' else 'R'; q = 1 if main == 'R' else -1
    for i in range(n):
        t = i / (n - 1); m = [x.copy() for x in idle[i % len(idle)]]; k = math.sin(min(1, t * 1.6) * math.pi); h = t / .62
        for a in ('Spine', 'Spine1'): about(m, a, 'X', -.34 * math.sin(min(1, t * 1.25) * math.pi))
        about(m, 'Spine', 'Y', q * .60 * math.cos(min(1, h) * math.pi) * (1 - max(0, h - 1) * 1.6)); c = m[I['Spine2']].translation; e = min(1, h)
        reach(m, main, c + Vector((q * (.42 - .55 * e), .42 - .55 * e, -.30 - .28 * math.sin(e * math.pi))), (-q * .5, -.4, -1), (-q * .6, -.8, 0), (q * .8, -.4, .2)); reach(m, o, c + Vector((-q * .24, -.05, -.42 - .1 * k)), (0, -.3, -1), (0, -1, 0), (-q * .7, -.7, .1)); about(m, 'Head', 'X', .22 * math.sin(t * math.pi)); L.append(m)
    return L
def mord(n=24):
    """Both hands on the prey, then the teeth."""
    L = []
    for i in range(n):
        t = i / (n - 1); m = [x.copy() for x in idle[i % len(idle)]]; e = math.sin(min(1, t * 1.3) * math.pi); 
        for a in ('Spine', 'Spine1', 'Spine2'): about(m, a, 'X', -.20 * e)
        c = m[I['Spine2']].translation
        for s, q in (('L', -1), ('R', 1)): reach(m, s, c + Vector((q * (.26 - .12 * e), .12 + .10 * e - .05 * q * e, -.36 - .20 * e)), (-q * .35, -.1, -1), (-q * .7, -.6, 0), (q * .8, -.6, .1))
        about(m, 'Neck', 'X', -.35 * max(0, math.sin((t - .3) * 1.5 * math.pi))); about(m, 'Head', 'X', .30 * e); about(m, 'Head', 'Z', .25 * math.sin(t * 9) * e); L.append(m)
    return L
add('z_frappe', frappe('R')); add('z_frappe2', frappe('L')); add('z_frappe3', mord())
iv, iv2 = clip('idle_drunk_01', 6)[:44], clip('idle_drunk_02', 6)[:44]
def boucle(L, n=8):
    """The two ends meet."""
    q = len(L) - n; out = L[:q]
    for i in range(n):
        k = 1 - (i + 1) / (n + 1); a, b = L[i], L[q + i]; out[i] = [Matrix.LocRotScale(x.translation.lerp(y.translation, k), x.to_quaternion().slerp(y.to_quaternion() if x.to_quaternion().dot(y.to_quaternion()) > 0 else -y.to_quaternion(), k), None) for x, y in zip(a, b)]
    return out
def r1(m, i, n): bosse(m, .30, .08, -.05, .30 + .06 * S2(i, n)); bras(m, 'L', .24, -.36, -.26, i, n, .03); bras(m, 'R', .22, -.30, -.30, i, n, .03, 1, 2); return m
def r2(m, i, n): bosse(m, .40, -.10, -.10, -.34 + .05 * S2(i, n)); return m
iv, iv2 = boucle(iv), boucle(iv2); add('z_repos', fait(iv, r1)); add('z_repos2', fait(iv2, r2))
# Shot in a shield or beaten back: used by the giants.
