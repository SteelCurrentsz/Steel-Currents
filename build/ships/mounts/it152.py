"""152 mm/55 triple turret, Ansaldo 1934 and OTO 1936, the Littorio class's secondary guns and the Abruzzi's and Garibaldi's main ones, traced off photographs: the Littorio's forward port turret from above at Taranto in 1941, and the Roma's turrets from behind and above, from alongside and from ahead. Four cameras and one house fitted together
(trace/i152.py): the house that widens from its face to its crease and ends in a round back, hung over the ring fore and aft, the roof that climbs to the crease and falls away aft, the square boxes of the rangefinder with a little hooded sight on each, the canvas hung over the guns. Their length and lift are published figures, their pitch comes off the photographs, their recoil is an estimate. The outside only."""
from frturret import dressed
from itturret import *
GX = (-1.22, 0, 1.22); L = 7.06
SPEC = dict(name='152 mm/55 triple turret, Ansaldo 1934 (Littorio, Garibaldi)', category='Main battery', caliber_mm=152, bore_length_m=8.36, barrel_count=3, spacing=1.22, trunnion=(0, 1.48, 1.68), muzzle=L, recoil=.45, elev=(-5, 45), traverse=(-120, 120),
            view=2.3, centre=(-.2, .9, 1.4), ortho=21, side=(0, .3, 1.0), hero=(-6.6, 7.6, 3.5), hero2=(6.2, 7.2, 3.7), rear=(-5.8, -7.8, 4.0), show=10, check_elev=True, clear_r=0, gap=.008, mz=1.9)
Z0 = .25; zr = lambda y: 2.47+.065*(y+1.30)
def secs():
    S = []
    for y, x in ((-5.42, .40), (-5.37, .92), (-5.24, 1.42), (-5.04, 1.90), (-4.76, 2.30), (-4.40, 2.58), (-3.95, 2.74)): S.append((y-.18, Z0, x*1.05+.04, 1.0, x, zr(y), .18))
    for y, x, d in ((-2.40, 2.74, -.15), (-1.30, 2.53, -.30)): S.append((y-d, Z0, x+.14, 1.0, x, zr(y), d))
    return S
t0 = (1.0-Z0)/(2.15-Z0); A = Raked(secs(), (3.37, Z0, 2.07), (lerp(2.07, 2.06, t0), 1.0), (2.53, 2.15, 2.06), GX, .40, .66, 1.68, kn=1.0)
def more(h, A, hi):
    for q in (-1, 1):
        o = V((q*3.72, -3.98, 2.22)); h.lathe([(.27, 0), (.27, .12)], o, Z, U.sg(28)); h.box((.74, .80, .40), F_(o+Z*.10, Z, Y), c=.10 if hi else .05); w = o+Z*.34; h.box((.46, .15, .012), F_(w+Y*.402, Y, Z), 'bore', c=0); h.box((.46, .15, .012), F_(w+X*q*.372, X*q, Z), 'bore', c=0)  # the hooded sight on each box, a slit ahead and one outboard
        p = V((q*1.98, 3.31, Z0+.02)); h.plate([p, p+Y*.34+Z*.02, p+Y*.28+Z*.16, p+V((0, -.16, .36))], X*q, .035)                                      # the lug at each front corner
def tent(c, x, hi):
    """The after part of the canvas over a gun's slot: it lies on the roof, over the roller, and is pinned down aft and along its sides."""
    T0 = V(SPEC['trunnion']); R = .80; n, m = (14, 12) if hi else (5, 4)
    for o, f in ((0, 1), (.018, -1)):
        vs = []
        for j in range(n+1):
            a = math.radians(lerp(62, 134, j/n)); y, z = T0.y+(R-o)*math.cos(a), T0.z+(R-o)*math.sin(a)+.010*math.sin(j*1.9+x*3)*(hi and o == 0); zb = A.top(0, y).z-.03; z = max(z, zb+.045)
            vs += [V((x+e*(.445-o), y, zb)) for e in (-1,)]+[V((x+(.440-o)*(-1+2*i/m), y, lerp(zb, z, min(1, (1-abs(-1+2*i/m)**7)+.25))+(.008*math.sin(i*2.3+j*.9) if hi and o == 0 else 0))) for i in range(m+1)]+[V((x+.445-o, y, zb))]
        k = m+3; F = [(j*k+i, j*k+i+1, j*k+k+i+1, j*k+k+i) for j in range(n) for i in range(k-1)]; c.add(vs, [q if f > 0 else q[::-1] for q in F], 'cover')
def build():
    r = [(.198, .30), (.212, .38), (.212, 2.05), (.203, 2.08), (.194, 3.25), (.176, 3.28), (.158, 4.55), (.146, 4.58), (.120, 6.3), (.111, L-.25), (.109, L-.17), (.120, L-.14), (.120, L-.03), (.114, L)]
    W_ = italian(SPEC, A, GX, r, .076, ((2.06, .208, .022, .004), (3.26, .185, .020, .004), (4.56, .152, .018, .004)),
        dict(ring=(3.64, .24), lip=1.6, cuff=(.60, 1.45, .222), drum=(.76, -84, 70), curtain='cover', band=.05, bandw=.10, pitch=.20, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=None, knee=False, joints=[], butts=(-1.05,), more=more,
             hatches=((1.5, -2.9),), vents=((0, -4.4, .15),), eyes=((1.8, 1.6), (2.2, -4.2)), seams=(-1.30,), ribs=(), cross=(), roofrail=(), domes=(), door=(.62, 1.22, 1.35),
             ports=(), faceports=(), box=(-3.28, 1.41, 4.14, 1.19, .82, .08, (.50, .34), False)))
    part = lambda n: next(p for p in W_['parts'] if p.name == n); c, g = part('BlastBag'), part('Elev_Group')
    for i, x in enumerate(GX): dressed(c, g, A, V(SPEC['trunnion']), x, (.42, .58, 1.95, 1.90, .30, 1.60, .29, 2.15, .225), i+2, 'cover')
    for x in GX: tent(c, x, not U.LOD)
    return W_
