"""28 cm/54.5 triple turret, Drh LC/34, of the Scharnhorst and the Gneisenau: off four photographs (the Gneisenau's forward pair from ahead, the Scharnhorst's from the forecastle, Caesar's face under the catapult, the arm of its rangefinder in the winter of 1939); the plan and
heights off this game's own earlier turret (kriegsmarine.py). The outside only."""
from gerturret import *
GX = (-2.75, 0, 2.75); L = 11.05; DZ = .50
SPEC = dict(name='28 cm/54.5 triple turret, Drh LC/34 (Scharnhorst class)', category='Main battery', caliber_mm=283, bore_length_m=14.5, barrel_count=3, spacing=2.75, trunnion=(0, 2.90, 1.90), muzzle=L, recoil=.90, elev=(-8, 40), traverse=(-150, 150),
            view=3.3, centre=(-.3, 2.6, 1.8), ortho=29, side=(0, 1.8, 1.2), hero=(-5.9, 7.2, 3.0), hero2=(5.6, 7.0, 3.4), rear=(-5.0, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=2.8)
A = Shell([(-7.75, .30+DZ, 2.3, 1.92+DZ, 1.6, 2.62+DZ), (-7.35, .22+DZ, 4.0, 1.95+DZ, 2.85, 2.84+DZ), (-6.75, .18+DZ, 4.98, 1.96+DZ, 3.35, 2.98+DZ), (-5.8, .14+DZ, 5.15, 1.96+DZ, 3.3, 3.3+DZ), (-.8, .12+DZ, 5.15, 1.94+DZ, 3.25, 3.3+DZ), (2.3, .12+DZ, 4.72, 1.90+DZ, 3.57, 2.50+DZ)], (4.67, .10+DZ, 3.98), (3.94, 1.86+DZ), (3.96, 2.06+DZ, 3.76), GX, .50, .50+DZ, .84)
def build():
    r = [(.345, .45), (.372, .55), (.372, 3.90), (.356, 3.95), (.342, 5.45), (.318, 5.51), (.290, 7.45), (.276, 7.51), (.238, 9.7), (.222, L-.36), (.222, L-.24), (.238, L-.19), (.238, L-.05), (.228, L)]
    return german(SPEC, A, GX, r, .1415, ((3.86, .373, .04, .008), (5.40, .343, .035, .007), (7.40, .291, .03, .006), (8.7, .258, .016, .004)),
        dict(ring=(4.78, .50), cuff=(.70, 1.72, .408), drum=(.81, -88, 84), band=.13, boxes=((1.375, 1.40+DZ, 1.16, .46),), peris=((.50, 1.50, .23),), rf=(-4.1, 2.54+DZ, 5.70, 1.05, .60, .30), ladder=-2.1, lockers=((3.25, -7.45, .46, 1.80, .34+DZ),), jacks=((-6.2, 1.9, 1.02),), skirt=(-3.4, 2.9),
             hatches=((1.75, -2.6),), vents=((2.72, -5.0, .19), (2.72, -1.3, .19)), eyes=((3.0, .2), (2.7, -5.5)), seams=(-4.0, -1.0), ribs=((3.7, -.7, 1.38, 1.18),), cross=((2.2, 3.3, .55),), roofrail=(-5.6, -1.0), domes=((0, -5.0, .28, .34),), door=(.70, 1.52+DZ, 1.10)))
