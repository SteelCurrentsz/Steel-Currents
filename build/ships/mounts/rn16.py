"""16-inch/45 triple turret, Mark I, of the Nelson and the Rodney: off three photographs aboard the two ships in 1940 and 1941 (the turrets from above and from abeam, their round-headed ports with the guns standing bare in them) and the plan and heights of this game's own earlier one
(royalnavy.py turret16). Without the anti-aircraft guns that stood on some of their roofs. The outside only."""
from rnturret import *
GX = (-2.49, 0, 2.49); L = 12.65
SPEC = dict(name='16-inch/45 Mark I, triple (Nelson class)', category='Main battery', caliber_mm=406, bore_length_m=18.29, barrel_count=3, spacing=2.49, trunnion=(0, 4.10, 1.10), muzzle=L, recoil=1.13, elev=(-3, 40), traverse=(-150, 150),
            view=3.6, centre=(-.3, 4.6, 1.8), ortho=36, side=(0, 2.9, 1.4), hero=(-6.2, 6.4, 3.0), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.6), show=12, clear_r=0, gap=.02, mz=3.1)
W = Facets([(3.95, 5.75), (4.78, 5.30), (5.36, 4.55), (5.66, 3.62), (5.74, 2.55), (5.74, -5.70), (4.35, -7.05)], (1.20, .96, .74, .58, .46, -.30, -1.05), ((4.42, 2.46), (1.75, 2.66)), 2.74, H0=.12)
def build():
    r = [(.535, .3), (.542, .36), (.542, 3.55), (.535, 3.60), (.508, 3.66), (.490, 5.75), (.484, 5.80), (.450, 5.86), (.425, 8.1), (.362, 10.6), (.322, L-.85), (.318, L-.45), (.350, L-.27), (.354, L-.06), (.346, L)]
    return british(SPEC, W, GX, dict(ring=5.10, port=(.70, .98, 1.94), canvas=None, slide=(-.30, .40, .600), deep=1.0, seed=17, ears=((1, 4.70, 1.30, .24), (4, 1.75, 1.75, .26), (4, -4.1, 1.45, .24)), rf=(-5.90, 1.86, 6.45, .74, .62), straps=(1.95, -.90, -3.70, -6.55), long=((-1.9, -6.45, 1.85), (1.9, -6.45, 1.85)), rungs=(.75,), butts=(-.55, -3.0), lugs=(1.9, -5.0), grabs=((.1, -2.4, 1.55),),
        hatches=((3.9, -2.4),), vents=((4.3, .4, .22), (3.2, -5.3, .20)), domes=((1.245, 3.3, .22),), eyes=((4.3, 1.2), (4.4, -5.9)), ladders=(-1.245, 1.245), booth=-4.7, rows=(.12, .24), door=1.35, prof=r, bore=.2032, hoops=((3.63, .523, .05, .012), (5.83, .468, .05, .010)), band=(1.10, 2.30, .542)))
