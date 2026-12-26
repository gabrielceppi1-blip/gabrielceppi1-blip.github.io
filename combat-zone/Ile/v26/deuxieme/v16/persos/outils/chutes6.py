_f = fall
def fall(start, push, twist, drop, frames=48, tete=None, genou=0.):
    """As before, with a blow of its own on the head, and knees that give way first."""
    global np_fall
    p0 = [x.copy() for x in start]
    if genou:
        for s in 'LR': about(p0, s + ' Thigh', 'X', .10 * genou); about(p0, s + ' Calf', 'X', -.24 * genou)
    if tete: about(p0, 'Neck', 'X', tete * .45); about(p0, 'Head', 'X', tete * .45)
    return _f(p0, push, twist, drop, frames)
s0 = armed([x.copy() for x in idle[3]])[:GUN]; s1 = armed([x.copy() for x in slow[6]], 'court')[:GUN]; s2 = armed([x.copy() for x in walk[10]])[:GUN]
add('mort1', fall(s0, (.25, 0, 1.5), .4, 14), 0, 0); add('mort2', fall(s1, (-.3, 0, -1.9), -.5, 10), 0, 0); add('mort3', fall(s0, (.95, 0, .3), .9, 20), 0, 0); add('mort4', fall(s2, (-1.0, 0, .2), -.8, 16), 0, 0); add('mort5', fall(s0, (.05, 0, .35), .2, 30, genou=1), 0, 0); add('mort6', fall(s0, (.3, 3.4, 2.6), 1.6, 0), 0, 0)
def z(src, k, f): return f([x.copy() for x in src[k]], k, len(src))
za, zb, zc, zd = z(wd, 10, a1), z(fast, 6, d1), z(w1, 8, a2), z(rs, 9, c2)
add('z_mort1', fall(za, (-.35, .2, 2.4), .5, 8), 0, 0); add('z_mort2', fall(zb, (.3, 0, -2.2), .3, 8), 0, 0)      # on its back ; on its face
add('z_mort3', fall(zc, (-1.9, 0, .4), -.7, 8), 0, 0); add('z_mort4', fall(zd, (1.9, 0, .4), .7, 8), 0, 0)        # on its left ; on its right
add('z_mort5', fall(za, (.05, .1, .9), .2, 3, tete=.9), 0, 0)                                                     # the head thrown back, the body follows
add('z_mort6', fall(zc, (.1, 0, -.75), .15, 26, genou=1), 0, 0)                                                   # on its knees, then on its face
add('z_mort7', fall(zb, (.5, 4.0, 2.9), 2.2, 0), 0, 0)                                                            # thrown by an explosion
