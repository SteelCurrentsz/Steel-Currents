"""What the Royal Navy's power-worked Bofors mountings of 1945 share: the gun with its visible run-out spring, its jacket and its flared mouth; panels; the racks of clips. The outside only, every casing a plain solid."""
from sovturret import *
from smallguns import *
L = 3.20
def gun(g, o, name, sg, hi, wet=True, block=True, sp=1.36, mz=2.60):
    B = lambda a, b, m='paint', c=.010: case(g, o+V(a), o+V(b), m, c)
    B((-.11, -.50, -.17), (.11, .62, .13)); B((-.085, -.58, -.13), (.085, -.50, .10), 'gun'); B((-.095, .10, .13), (.095, .58, .155)); block and B((-.12, -.42, .13), (.12, .06, .30)); g.lathe([(0, .62), (.108, .62), (.108, .76), (.095, .78), (.095, .84), (0, .84)], o, Y, sg(28)); g.lathe([(0, .50), (.045, .50), (.045, .98), (.03, 1.0), (0, 1.0)], o-Z*.17, Y, sg(16)); hi and bolts(g, o+Y*.84, Y, .080, 8, .007, .006)
    for q in (-1, 1): hi and [hexb(g, o+V((q*.11, y, z)), X*q, .009, .007, False) for y in (-.40, -.18, .05, .28, .52) for z in (-.135, .095)]; g.plate([o+V((q*.112, y, z)) for y, z in ((.12, -.09), (.44, -.09), (.44, .05), (.12, .05))], X*q, .008)
    b = Part(name, o); b.lathe([(.03, .84), (.060, .84), (.060, sp-.06), (.072, sp-.05), (.072, sp)], o, Y, sg(24), 'gun'); [b.lathe([(.058, y), (.074, y+.006), (.074, y+.016), (.058, y+.022)], o, Y, sg(22), 'gun') for y in ([.86+.032*i for i in range(int((sp-.9)/.032))] if hi else (.90, 1.05, 1.20))]
    b.lathe([(.072, sp), (.060, sp+.02), (.057, mz), (.064, mz+.01), (.064, mz+.10), (.050, mz+.12), (.040, mz+.14), (.036, 2.98), (.045, 3.0), (.068, L-.01), (.070, L), (.062, L), (.036, 3.01), (.020, 2.99), (.020, 2.8), (0, 2.8)] if wet else [(.072, 1.36), (.056, 1.38), (.050, 1.42), (.046, 2.30), (.050, 2.31), (.050, 2.36), (.042, 2.38), (.038, 2.98), (.045, 3.0), (.068, L-.01), (.070, L), (.062, L), (.036, 3.01), (.020, 2.99), (.020, 2.8), (0, 2.8)], o, Y, sg(24), 'gun'); return b
def skin(h, F, t=.012, mat='paint', c=None):
    """Plates given as loops, each turned to face away from c."""
    for P in F:
        P = [V(p) for p in P]; n = (P[1]-P[0]).cross(P[2]-P[1]).normalized(); m = sum(P, V())/len(P); n = n if n.dot(m-c) > 0 else -n; h.plate(P, n, t, mat)
def clip(h, o, d, hi, up=Z, n=4, l=.40):
    """A clip of four rounds lying along d, stacked along up."""
    d = V(d).normalized(); [h.lathe([(0, 0), (.029, 0), (.029, l*.48), (.0205, l*.60), (.0205, l*.72), (.006, l), (0, l)], V(o)+V(up)*.066*i, d, 7 if hi else 4, 'brass') for i in (range(n) if hi else (0, n-1))]
