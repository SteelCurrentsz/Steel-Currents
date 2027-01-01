"""15-inch/42 twin turret, Mark I/N, of the Queen Elizabeth, the Valiant, the Warspite and the Renown as rebuilt for 30 degrees of lift, with the armoured caps over its heightened ports: off a photograph down on the Renown's forward turrets in the war, two of such turrets open and shut in the
makers' shops, and the plan and heights of this game's own earlier one (royalnavy.py). The outside only."""
from rnturret import *
GX = (-1.245, 1.245); L = 11.90
SPEC = dict(name='15-inch/42 Mark I/N, twin (Queen Elizabeth class as rebuilt, Renown)', category='Main battery', caliber_mm=381, bore_length_m=16.0, barrel_count=2, spacing=1.245, trunnion=(0, 2.25, 1.14), muzzle=L, recoil=1.17, elev=(-4, 30), traverse=(-150, 150),
            view=3.1, centre=(-.3, 4.0, 1.8), ortho=31, side=(0, 2.2, 1.4), hero=(-6.2, 6.4, 3.2), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.0, 3.6), show=12, clear_r=0, gap=.02, mz=2.9)
W = Facets([(2.05, 4.42), (3.62, 3.30), (4.56, 1.72), (4.86, .20), (4.86, -4.40), (3.75, -6.75), (3.05, -7.56)], (1.18, .88, .60, .42, .42, .46, .50), ((3.02, 2.50), (-.15, 2.80)), 2.68, H0=.12)
def build():
    r = [(.515, .4), (.522, .46), (.522, 4.30), (.515, 4.36), (.478, 4.42), (.468, 6.60), (.462, 6.66), (.428, 6.72), (.410, 8.75), (.404, 8.80), (.375, 8.86), (.318, L-.75), (.312, L-.42), (.338, L-.24), (.342, L-.06), (.334, L)]
    return british(SPEC, W, GX, dict(ring=4.60, port=(.64, .92, 2.02), canvas=(.78, .96, 1.92, .78, .26, .62, .80, 2.55, .590), caps=.80, seed=11, ears=((0, 3.22, 1.30, .22), (1, 1.95, 1.55, .25)), rf=(-5.15, 2.52, 5.30, .62, .50), straps=(1.25, -1.35, -3.9, -6.2), long=((0, -3.8, 1.2),), rungs=(-.6,), butts=(-2.1, -4.15), lugs=(-.1, -5.6), grabs=((-2.5, -3.9, 1.5),),
        hatches=((2.45, -2.6),), vents=((3.3, -.4, .20), (1.1, -3.1, .18)), domes=((0, 2.15, .22), (2.75, 1.15, .22)), eyes=((3.3, .7), (3.9, -4.1)), ladders=(0,), booth=-4.95, prof=r, bore=.1905, hoops=((4.39, .498, .05, .012), (6.69, .447, .05, .010), (8.83, .391, .045, .008)), band=(2.66, 3.70, .522)))
