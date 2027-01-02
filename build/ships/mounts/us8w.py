"""8-inch/55 triple turret of USS Wichita, the first of the new pattern that the Baltimores took over: the same house as theirs (turret8b.py) by the Bureau of Ordnance's sheet for CA 45, which gives every length and height alike; the big oval life rafts lashed on the roof, the tall periscopes, the guard rails and the bare sides off the photograph from her pilothouse in the winter of 1942 and the one from the air in May 1940. The outside only."""
import turret8b as B
from turret8b import *
from scaled import lent
SPEC = dict(B.SPEC, name='8-inch/55 triple (Wichita)')
def raft(h, c, a, b, r, hi):
    """Two Carley floats one in the other, the net across the middle, the lashings."""
    n = 30 if hi else 12; E = lambda a, b, z: [c+V((max(-(a-b), min(a-b, 0))+(a-b if math.cos(t) > 0 else -(a-b))*1+b*math.cos(t), b*math.sin(t), z)) for t in [2*pi*(i+.5)/n for i in range(n)]]
    h.tube(E(a, b, r), r, 10 if hi else 6, 'canvas', closed=True); h.tube(E(a-.40, b-.36, r*.95), r*.72, 8 if hi else 5, 'canvas', closed=True); h.plate([p-Z*.0 for p in E(a-.55, b-.50, .05)], Z, .03, 'dark')
    if hi:
        for x in (-.45, .45): h.tube([c+V((x*a, -b-r*1.02, .0)), c+V((x*a, -b-r*.9, r*1.5)), c+V((x*a, -b*.9, r*2.05)), c+V((x*a, 0, r*1.9)), c+V((x*a, b*.9, r*2.05)), c+V((x*a, b+r*.9, r*1.5)), c+V((x*a, b+r*1.02, 0))], .014, 5, 'dark')
def roof(h, W, hi):
    for x, y, a, b in ((-1.58, -3.55, 1.25, .86), (1.58, -3.55, 1.25, .86), (0, -1.55, 1.35, .72)): raft(h, W.top(x, y)+Z*.01, a, b, .145, hi)
    for q in (-1, 1): rails_(h, [W.top(q*3.12, y) for y in (1.0, .2, -1.1, -2.4, -3.7, -5.0, -5.9)], .62, hi); h.lathe([(.19, 0), (.19, .05), (.145, .06), (.145, .98), (.17, .99), (.17, 1.04), (0, 1.05)], W.top(q*2.86, -2.55), Z, U.sg(22)); h.lathe([(.30, 0), (.30, .04), (.215, .06), (.215, .60), (.235, .61), (.235, .65), (0, .66)], W.top(q*2.35, -.95), Z, U.sg(26))
def rails_(h, P, ht, hi):
    for p in P: h.tube([p, p+Z*ht], .014, 5 if hi else 3, 'rail')
    for z in (ht, ht*.55): h.tube([p+Z*z for p in P], .010, 5 if hi else 3, 'rail')
def build(): return lent(B, B.build, SPEC=SPEC, RACK=False, ROOF=roof)
