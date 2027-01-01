"""20.3 cm/60 twin turret, Drh LC/34, of the Admiral Hipper, the Blucher and the Prinz Eugen, with the 7 m rangefinder of the upper pair: off photographs of the Prinz Eugen's forward turrets in 1940 (in colour) and 1944, the Admiral Hipper's from ahead and her after pair; the plan is the 38 cm turret's at two
thirds, as this game's own earlier one had it (kriegsmarine.py). The outside only."""
from gerturret import *
GX = (-1.08, 1.08); L = 8.55; DZ = .55
SPEC = dict(name='20.3 cm/60 twin turret, Drh LC/34 (Admiral Hipper class)', category='Main battery', caliber_mm=203, bore_length_m=11.5, barrel_count=2, spacing=1.08, trunnion=(0, 2.55, 1.57), muzzle=L, recoil=.62, elev=(-10, 37), traverse=(-150, 150),
            view=2.4, centre=(-.2, 2.1, 1.5), ortho=21.5, side=(0, 1.4, 1.0), hero=(-6.0, 7.0, 3.1), hero2=(5.8, 6.8, 3.5), rear=(-5.2, -7.2, 3.5), show=12, check_elev=True, clear_r=0, gap=.008, mz=2.1)
A = Shell([(-6.09, .30+DZ, 1.34, 1.36+DZ, 1.12, 2.13+DZ), (-5.20, .24+DZ, 2.82, 1.40+DZ, 2.0, 2.35+DZ), (-3.54, .18+DZ, 3.09, 1.42+DZ, 2.10, 2.39+DZ), (.45, .12+DZ, 3.12, 1.40+DZ, 2.10, 2.39+DZ), (1.56, .10+DZ, 3.03, 1.38+DZ, 2.06, 2.36+DZ)], (3.84, .08+DZ, 2.62), (2.66, 1.42+DZ), (3.38, 1.74+DZ, 2.34), GX, .335, .34+DZ, .56)
def build():
    r = [(.236, .3), (.258, .40), (.258, 2.95), (.248, 2.99), (.240, 4.15), (.222, 4.19), (.204, 5.80), (.192, 5.84), (.160, 7.6), (.148, L-.27), (.148, L-.18), (.160, L-.14), (.160, L-.04), (.153, L)]
    return german(SPEC, A, GX, r, .1015, ((2.92, .259, .028, .005), (4.11, .241, .026, .005), (5.76, .205, .022, .005), (6.8, .178, .012, .003)),
        dict(ring=(3.28, .55), cuff=(.66, 1.42, .286), drum=(.745, -88, 82), band=.13, bandw=.15, pitch=.26, boxes=((1.99, 1.18+DZ, .86, .40),), peris=((.62, 1.36, .17),), rf=(-3.85, 1.80+DZ, 4.02, .76, .48, .30), ladder=-1.55, lockers=((2.22, -5.66, .34, 1.45, .22+DZ),), jacks=((-3.2, 2.5, 1.02),), skirt=(-2.4, 2.6),
             hatches=((1.15, -1.75),), vents=((1.68, -4.6, .15), (1.68, -.35, .15)), eyes=((1.85, 1.25), (1.7, -5.0)), seams=(-2.9, -.6), cross=((2.5, 1.5, .12),), roofrail=(-4.9, .5), domes=((0, -4.4, .22, .28),), door=(.58, 1.22+DZ, .98)))
