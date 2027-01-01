"""381 mm/50 triple turret, Ansaldo 1934, of the Littorio, the Vittorio Veneto and the Roma: off the maker's own outline plan of the gun house (its flanks, curved rear, the rangefinder's boxes, where the guns stand) and photographs of the Roma's forward pair fitting out in 1943 and of the Vittorio Veneto's from ahead in 1940, its heights off this game's own earlier turret (regia.py). The outside only."""
from itturret import *
GX = (-2.64, 0, 2.64); L = 14.85; DZ = .30
SPEC = dict(name='381 mm/50 triple turret, Ansaldo 1934 (Littorio class)', category='Main battery', caliber_mm=381, bore_length_m=19.05, barrel_count=3, spacing=2.64, trunnion=(0, 3.35, 1.62+DZ), muzzle=L, recoil=1.0, elev=(-5, 35), traverse=(-150, 150),
            view=4.1, centre=(-.3, 4.0, 2.1), ortho=39, side=(0, 2.6, 1.5), hero=(-5.9, 7.4, 3.2), hero2=(5.6, 7.0, 3.5), rear=(-5.0, -7.2, 3.4), show=12, check_elev=True, clear_r=0, gap=.02, mz=3.4)
A = Raked([(-9.92, .16+DZ, 1.5, .55+DZ, 1.25, 2.34+DZ, .42), (-9.52, .15+DZ, 3.3, .55+DZ, 2.75, 2.42+DZ, .40), (-8.55, .14+DZ, 5.05, .55+DZ, 3.95, 2.62+DZ, .30), (-5.0, .12+DZ, 5.34, .55+DZ, 4.22, 3.08+DZ, .15), (-.10, .12+DZ, 5.08, .55+DZ, 4.34, 3.36+DZ, -2.15)], (5.86, .10+DZ, 4.55), (4.42, .54+DZ), (4.80, 2.52+DZ, 3.78), GX, .74, .66+DZ, 1.56)
def build():
    r = [(.560, .60), (.600, .78), (.600, 3.90), (.585, 3.96), (.560, 6.90), (.520, 6.97), (.480, 9.0), (.440, 9.06), (.350, 12.6), (.322, L-.62), (.316, L-.46), (.345, L-.40), (.348, L-.06), (.336, L)]
    return italian(SPEC, A, GX, r, .1905, ((3.93, .586, .05, .010), (6.93, .538, .045, .009), (9.03, .455, .04, .008)),
        dict(ring=(6.72, .30), lip=2.4, cuff=(.92, 2.25, .622), drum=(1.00, -84, 88), band=.45, bandw=.26, boxes=(), peris=(), rf=None, ladder=-3.3, lockers=(), jacks=((1.2, 4.2, 1.30), (-4.6, -1.9, 1.62)), skirt=(-7.8, 5.2), knee=False, joints=[], butts=(2.1,),
             hatches=((2.2, -6.2), (2.9, -3.9)), vents=((3.5, -4.6, .22), (3.2, -7.6, .20)), eyes=((3.6, 3.6), (3.5, -7.9)), seams=(-5.0, 1.0), ribs=((3.0, -1.8, 1.32, 1.32), (-2.9, -8.0, 1.32, 1.32)), cross=(), roofrail=(), domes=((0, -2.9, .40, .52), (2.3, -2.3, .20, .30), (-2.3, -2.3, .20, .30)), door=(.80, 1.20+DZ, 1.35),
             ports=((3.9, 1.42, .50, .22), (-.9, 1.45, .50, .22)), box=(-6.62, 1.72+DZ, 6.66, 1.10, .92, .28)))
