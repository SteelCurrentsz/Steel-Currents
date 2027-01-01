"""180 mm/57 triple turret, MK-3-180, of the Kirov and Maxim Gorky classes: off a photograph from right ahead of two of them one over the other (three guns in one broad opening under a curtain of pale canvas, their stepped sleeves on one lozenge of plate, a ladder either side, framed square ports standing out beyond the face, round hoods with a pair of windows on the roof's corners) and one of the Kalinin from the bow for the length of the house; gun length, lift and recoil are published figures, the guns' pitch is measured off the picture. The outside only."""
from sovturret import *
GX = (-.82, 0, .82); L = 8.15
SPEC = dict(name='180 mm/57 triple turret, MK-3-180 (Kirov class)', category='Main battery', caliber_mm=180, bore_length_m=10.26, barrel_count=3, spacing=.82, trunnion=(0, 1.05, 1.62), muzzle=L, recoil=.60, elev=(-4, 48), traverse=(-150, 150),
            view=2.2, centre=(-.2, 1.9, 1.5), ortho=20, side=(0, 1.2, 1.0), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=10, check_elev=True, clear_r=0, gap=.008, mz=2.1)
A = Broad([(-4.90, .24, 1.95, 1.90, 1.62, 2.50), (-4.10, .22, 2.62, 1.98, 2.12, 2.66), (-1.20, .20, 2.80, 2.06, 2.24, 2.86), (.70, .20, 2.72, 2.00, 2.16, 2.84)], (2.85, .18, 2.62), (2.36, 1.72), (1.52, 2.66, 2.06), (0,), 1.24, .86, 1.15, r=.34)
def build():
    r = [(.205, .30), (.228, .38), (.228, 2.30), (.214, 2.34), (.204, 4.10), (.186, 4.14), (.160, 6.2), (.136, L-.34), (.134, L-.18), (.146, L-.14), (.146, L-.03), (.140, L)]; T0 = V(SPEC['trunnion'])
    W_ = german(SPEC, A, (0,), r, .090, ((2.31, .222, .024, .005), (4.11, .195, .022, .004)),
        dict(guns=GX, curtain='canvas', ring=(2.70, .20), lip=.9, cuff=(1.20, 1.66, .232), drum=(1.02, -66, 80), band=.07, bandw=.12, pitch=.26, knee=False, boxes=(), peris=(), rf=(-3.55, 1.62, 3.72, .40, .40, .38), ladder=-2.35, lockers=(), jacks=((-2.0, .3, .60),), skirt=(-3.2, .5), joints=[-4.10, -2.75, -1.20],
             hatches=((1.15, -1.5), (1.05, -3.2)), vents=((1.75, -.35, .14), (1.70, -2.5, .14), (.50, -2.3, .14)), eyes=((1.85, .25), (1.55, -4.2)), seams=(-2.75, -.55), ribs=(), cross=(), roofrail=(-3.9, -.1), domes=((0, -.85, .24, .34),), door=(.62, 1.20, 1.35)))
    W_, h, g = extras(W_, A, dict(fladders=((1.58, .42, 2.58),), hoods2=((1.72, .62, .32, .38),), sponsons=((1.72, 1.98),), fstraps=((1.34, .60, 2.56),), butts2=(-2.75, -1.20, .30), edge=(-3.9, 1.6), facedge=(.35, 2.5, lambda z: lerp(2.62, 2.10, (z-.18)/2.48)), back=(.62, .30, 2.44))); hi = not U.LOD
    lozenge(g, T0, GX, 1.16, .385); sleeves(g, T0, GX, 1.19, 1.95, .372, .262)
    k = 12 if hi else 5                                                          # the folds of the curtain over the guns
    for i in range(9 if hi else 0): x = lerp(-1.08, 1.08, i/8); g.tube([T0+V((x+.03*math.sin(3*t+i), 1.026*math.cos(t), 1.026*math.sin(t))) for t in [lerp(.48, 1.34, j/k) for j in range(k+1)]], .016, 5, 'canvas')
    return W_
