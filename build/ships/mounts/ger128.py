"""12.8 cm/45 twin turret, SK C/41 in the Dopp LC/41, of the destroyers and large ships that were never finished: traced off the Type 41 destroyer's own plans, whose side view and deck plan both show it (her length the scale), its gun's length the published 5.8 m.
A house as wide as it is high, its front plate almost upright, a steep plate over the guns, a flat roof that falls away behind, flanks that draw in aft. The outside only."""
from gerturret import *
GX = (-.64, .64); L = 4.55; DZ = .25
SPEC = dict(name='12.8 cm/45 twin turret, SK C/41', category='Dual purpose', caliber_mm=128, bore_length_m=5.4, barrel_count=2, spacing=.64, trunnion=(0, .85, DZ+1.42), muzzle=L, recoil=.38, elev=(-10, 60), traverse=(-170, 170),
            view=1.6, centre=(-.1, .9, 1.5), ortho=12, side=(0, .9, .9), hero=(-6.2, 7.0, 3.0), hero2=(6.0, 6.8, 3.4), rear=(-5.4, -7.0, 3.6), show=14, check_elev=True, clear_r=0, gap=.008, mz=1.7)
A = Shell([(-3.13, DZ, 1.62, DZ+1.70, 1.42, DZ+1.96), (-1.14, DZ, 1.85, DZ+2.22, 1.55, DZ+2.58), (1.04, DZ, 1.85, DZ+2.22, 1.55, DZ+2.60)], (2.05, DZ, 1.80), (1.80, DZ+1.44), (1.95, DZ+1.58, 1.62), GX, .25, DZ+.92, 1.30)
def more(h, A, hi):
    n = A.nf
    for q in (-1, 1):
        p, m = A.at(q, .35, 1.5); peri(h, p, m, q, .11, .46, .8, .3); [hi and h.rivet(*A.at(q, y, v), .016) for v in (.06, .94) for y in [lerp(-3.0, 1.9, i/26) for i in range(27)]]; [hi and h.rivet(*A.at(q, y, v), .016) for y in (-3.02, -1.24, -1.04, 1.90) for v in [lerp(.08, .92, i/9) for i in range(10)]]
        a, m = A.at(q, -.45, .52); F = F_(a+m*.004, m, Z); h.box((.72, 1.45, .035), F, c=.012 if hi else 0); h.box((.60, 1.32, .055), F, c=.012 if hi else 0); [h.lathe([(0, -.08), (.020, -.08), (.020, .08), (0, .08)], F @ V((-.37, e*.48, .04)), Z, 10 if hi else 5) for e in (-1, 1)]; grab(h, F @ Matrix.Translation(V((.22, 0, .055))) @ Matrix.Rotation(pi/2, 4, 'Z'), .22, .06, .011)
        a, m = A.at(q, -2.15, .60); louvres(h, a+m*.004, m, .8, .6); a, m = A.at(q, 1.35, .40); grab(h, F_(a, m, Z), .5, .07, .012)
    louvres(h, V((0, A.YR-.005, DZ+1.35)), (0, -1, 0), 1.5, .5)
def build():
    r = [(.120, .2), (.158, .30), (.158, 2.60), (.150, 2.63), (.128, 2.66), (.100, L-.24), (.093, L-.20), (.093, L-.03), (.088, L)]
    return german(SPEC, A, GX, r, .064, ((2.62, .153, .018, .004),),
        dict(ring=(1.78, .25), cuff=(.62, 1.20, .185), drum=(.62, -62, 118), well=.62, pitch=.30, chamfer=.022, boxes=((1.24, DZ+.95, .42, .30),), peris=(), rf=None, ladder=-1.75, lockers=(), jacks=((-3.0, -1.3, .30),), knee=False, joints=[], hatches=((.72, -.35),), vents=((.85, -2.3, .10),), eyes=((1.25, .75), (1.1, -2.8)), seams=(-1.14,), door=None, more=more))
