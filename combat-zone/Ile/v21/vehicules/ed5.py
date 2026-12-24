p='/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/neuf/plus_finale3.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b)
r('partage(W_, [joint(r)], T(-c) @ M, m_, 1750, cous=True)','''partage(W_, [coupe(joint(r), lambda x, y, z: np.hypot(y - c.y, z - c.z) > .262, M)], T(-c) @ M, m_, 1350, cous=True)
    # Its hub, made again clean: rim, dish, cap, eight bolts.
    MR = Matrix.Rotation(math.radians(90), 4, "Y"); lathe([(.31, .20), (.292, .262), (.268, .262), (.252, .175)], tole3, MR, 20, "near", W_); lathe([(.252, .175), (.150, .165), (.140, .235), (.112, .262), (0, .266)], olive, MR, 16, "near", W_)
    for i in range(8): a = i * math.tau / 8; W_.bar((.165, .200 * math.cos(a), .200 * math.sin(a)), (.195, .200 * math.cos(a), .200 * math.sin(a)), .013, tole3, "near")''')
i=s.index('    into(A, [o for o in cai if any(o.name.startswith(x) for x in ("Plane_Main"');k=s.index('\n',i)
s=s[:i]+'''    loin3 = [o for o in cai if any(o.name.startswith(x) for x in ("Plane_Main", "Cube.003", "korobkaBack", "BackPart.006", "Plane.004", "Plane.013", "Cube.002"))]; partage(A, [joint(loin3)], M, mt["MainBody"], 400, "far", cous=True); partage(A, [joint(n("Vert.005", "Plane.026", "Cube.010_B")[:2])], M, mt["BodyParts"], 50, "far", cous=True)'''+s[k:]
r('partage(A, cai, M, m_, 5200)','partage(A, cai, M, m_, 4700)')
r('signe(A, bv, (s * 4, -1.25, 1.72), (-s, 0, 0), (0, 0, 1), .22, n=4, eps=.012)','signe(A, bv, (s * 4, -1.62 if s > 0 else -1.35, 1.80), (-s, 0, 0), (0, 0, 1), .17, n=4, eps=.012)')
open(p,'w').write(s)
