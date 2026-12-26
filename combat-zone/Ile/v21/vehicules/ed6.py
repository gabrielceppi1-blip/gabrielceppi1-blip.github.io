p='/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/neuf/plus_finale3.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b)
r('partage(W_, [coupe(joint(r), lambda x, y, z: np.hypot(y - c.y, z - c.z) > .262, M)], T(-c) @ M, m_, 1350, cous=True)','''jr = joint(r); vr = verts(jr, T(-c) @ M); rv = np.hypot(vr[:, 1], vr[:, 2]); PF = [(q / 100, float(vr[(rv > q / 100 - .025) & (rv < q / 100 + .025)][:, 0].max())) for q in (30, 36, 42, 48, 54, 58, 62)]; print("PROFIL", PF)
    partage(W_, [coupe(jr, lambda x, y, z: np.hypot(y - c.y, z - c.z) > .535, M)], T(-c) @ M, m_, 1250, cous=True); print("G1", [(k_[0], k_[1].name, sum(len(x[0]) // 3 for x in v)) for k_, v in W_.g.items()])
    for q in (-1, 1): lathe([(.60, .30), (.565, PF[4][1] + .004), (.50, PF[3][1] + .006), (.42, PF[2][1] + .004), (.36, PF[1][1]), (.305, .24)], flanc, Matrix.Rotation(math.radians(90 * q), 4, "Y"), 26 if q > 0 else 14, "near", W_)''')
r('moyeu = pbr(','flanc = pbr("Finale3 flanc", save(np.array([92, 89, 80]) * (.80 + .25 * bruit(256, 256, 40) + .20 * bruit(256, 256, 5))[..., None], "Finale3Flanc.png"), None, .93); moyeu = pbr(')
r('atlas("Finale3 insurge loin"','print("G2", [(k_[0], k_[1].name, sum(len(x[0]) // 3 for x in v)) for k_, v in W_.g.items()]); atlas("Finale3 insurge loin"')
open(p,'w').write(s)
