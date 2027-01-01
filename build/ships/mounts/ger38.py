"""38 cm/52 twin turret, Drh LC/34, of the Bismarck and the Tirpitz, with its 10.5 m rangefinder: off four photographs taken on the Bismarck's deck at Hamburg and Kiel in 1940 (her face, both flanks, the rear of Dora) and two of the Tirpitz at sea; the plan and heights
off this game's own earlier turret (kriegsmarine.py). The outside only."""
from gerturret import *
GX = (-1.95, 1.95); L = 14.70
SPEC = dict(name='38 cm/52 twin turret, Drh LC/34 (Bismarck class)', category='Main battery', caliber_mm=380, bore_length_m=18.4, barrel_count=2, spacing=1.95, trunnion=(0, 3.60, 2.06), muzzle=L, recoil=1.05, elev=(-5, 30), traverse=(-150, 150),
            view=3.5, centre=(-.3, 3.6, 2.0), ortho=34, side=(0, 2.2, 1.4), hero=(-6.4, 7.0, 2.9), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=3.2)
DZ = .56; A = Shell([(-8.95, .50+DZ, 1.95, 2.0+DZ, 1.65, 3.16+DZ), (-7.65, .40+DZ, 4.15, 2.05+DZ, 2.95, 3.46+DZ), (-5.2, .30+DZ, 4.55, 2.06+DZ, 3.1, 3.52+DZ), (.6, .16+DZ, 4.60, 2.02+DZ, 3.10, 3.52+DZ), (2.3, .12+DZ, 4.48, 1.97+DZ, 2.98, 3.5+DZ)], (5.62, .10+DZ, 3.72), (3.92, 1.80+DZ), (4.95, 2.56+DZ, 2.78), GX, .58, .58+DZ, .66)
def build():
    r = [(.440, .5), (.470, .6), (.470, 5.36), (.452, 5.42), (.440, 7.14), (.412, 7.20), (.376, 10.15), (.360, 10.21), (.318, 13.2), (.300, L-.45), (.300, L-.30), (.318, L-.24), (.318, L-.06), (.306, L)]
    return german(SPEC, A, GX, r, .19, ((2.90, .471, .020, .004), (5.30, .471, .05, .010), (7.08, .442, .04, .008), (8.7, .395, .018, .004), (10.12, .378, .04, .008), (11.7, .340, .018, .004), (12.9, .324, .018, .004)),
        dict(ring=(5.0, .56), cuff=(1.26, 2.45, .505), drum=(1.30, -84, 68), band=.12, boxes=((2.90, 1.02+DZ, .46, .52), (2.84, 1.76+DZ, .46, .52)), peris=((.10, 1.42, .21),), rf=(-5.45, 2.62+DZ, 5.88, 1.12, .74, .42), ladder=-3.65, lockers=((3.25, -8.25, .50, 2.25, .30+DZ),), jacks=((-4.9, 3.9, 1.02),), skirt=(-4.2, 4.1),
             hatches=((1.75, -2.5),), vents=((2.45, -6.7, .20), (2.45, -.5, .20)), eyes=((2.6, 1.9), (2.5, -7.3)), seams=(-6.1, -4.2, -.8), roofrail=(-7.2, 1.0), domes=((0, -6.5, .30, .36),), door=(.72, 1.72+DZ, 1.15)))
