p='/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/neuf/plus_finale3.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b)
r('in ("Circle.1101", "Circle.1102", "Circle.1129")]','in ("Circle.1101", "Circle.1102", "Circle.1129", "Circle.1256", "Circle.1128", "Circle.1104", "Circle.1307")]')
r('def est_t(o): lo, hi = bo[o.name]; return','def est_t(o):\n        lo, hi = bo[o.name]\n        if o.data.materials[0].name == "Material.004" and lo[2] > 1.6 and -1.5 < lo[1] < -.9: return True\n        return')
r('cr = M @ Vector((1.445, -1.12, 1.85))','cr = M @ Vector((1.445, -.98, 1.85))')
r('partage(C, canon_, T(-cr) @ M, m_, 420); into(C, canon_, T(-cr) @ M, m_, 0, 36, 0, True); gl, gh = bounds(canon_, M)','''partage(C, canon_, T(-cr) @ M, m_, 800); gl, gh = bounds(canon_, M); C.bar((0, .3, 0), (0, gh.y - cr.y, 0), .035, noir_, "far"); C.box((-.33, .1, -.26), (.33, .5, .22), mt["Material.004"], 9, layers="far", col=False)''')
r('signe(B, b3, (s * 4, -.35, .30)','signe(B, b3, (s * 4, -.98, .36)');r('(0, 0, 1), .15, n=4, eps=.012)\n    ground(B)','(0, 0, 1), .17, n=4, eps=.012)\n    ground(B)')
r('m_, 0, 470, .3, True); ground(A); A.hull((-1.35','m_, 0, 400, .3, True); ground(A); A.hull((-1.35')
r('T(-piv) @ M, m_, 0, 150, 0, True)','T(-piv) @ M, m_, 0, 110, 0, True)')
r('into(A, [cab], M, mc, 0, 560, 0, True)','partage(A, [cab], M, mc, 520, "far", cous=True)')
r('robe(src["Wheels_and_Bottom"], "Finale3 insurge roues", 1024, lambda a: peinture(a, clair=1.2, sale=.7), metal=.2)','robe(src["Wheels_and_Bottom"], "Finale3 insurge roues", 1024, lambda a: np.clip(peinture(a, sale=.7) * .86 + np.array([46, 44, 37]), 0, 235), metal=.15)')
r('bouche=g3((0, gh.y - cr.y, 0)), recul=.18','bouche=g3((0, gh.y - cr.y, 0)), tireur=[.26, 1.52, .21], recul=.18')
open(p,'w').write(s)
