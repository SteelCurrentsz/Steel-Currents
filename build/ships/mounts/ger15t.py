"""15 cm/60 triple turret, Drh LC/25, of the light cruisers Konigsberg, Karlsruhe, Koln, Leipzig and Nurnberg: off photographs of the Konigsberg at Gdynia and off Spain and of the Koln from the air and from astern; the guns' spacing is the published 1.55 m and the rest is scaled from it. The outside only."""
from gerturret import *
GX = (-1.55, 0, 1.55); L = 6.90; DZ = .45
SPEC = dict(name='15 cm/60 triple turret, Drh LC/25 (light cruisers)', category='Main battery', caliber_mm=150, bore_length_m=8.57, barrel_count=3, spacing=1.55, trunnion=(0, 1.55, 1.47), muzzle=L, recoil=.37, elev=(-10, 40), traverse=(-150, 150),
            view=1.95, centre=(-.2, 1.6, 1.4), ortho=17, side=(0, 1.1, .9), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=10, check_elev=True, clear_r=0, gap=.008, mz=1.7)
A = Shell([(-4.15, .40+DZ, 1.55, 1.50+DZ, 1.25, 1.86+DZ), (-3.45, .30+DZ, 2.38, 1.66+DZ, 1.92, 2.18+DZ), (-1.5, .20+DZ, 2.62, 1.76+DZ, 2.12, 2.48+DZ), (1.2, .12+DZ, 2.64, 1.76+DZ, 2.14, 2.42+DZ)], (2.98, .08+DZ, 2.50), (2.50, 1.66+DZ), (2.46, 2.12+DZ, 2.10), GX, .265, .44+DZ, .42)
def build():
    r = [(.178, .25), (.196, .33), (.196, 2.25), (.186, 2.28), (.180, 3.30), (.164, 3.33), (.150, 4.60), (.140, 4.63), (.112, 6.1), (.104, L-.22), (.104, L-.14), (.114, L-.11), (.114, L-.03), (.108, L)]
    return german(SPEC, A, GX, r, .0745, ((2.22, .197, .022, .004), (3.27, .181, .020, .004), (4.57, .151, .018, .004)),
        dict(ring=(2.72, .45), cuff=(.80, 1.62, .222), drum=(.90, -62, 82), band=.12, bandw=.12, pitch=.20, chamfer=.05, boxes=((2.12, 1.22+DZ, .40, .40),), peris=((.35, 1.50, .13),), rf=(-3.0, 1.62+DZ, 3.02, .40, .31, .28), ladder=-1.1, lockers=((1.95, -3.82, .27, 1.10, .25+DZ),), jacks=((-3.3, 1.9, 1.02),), skirt=(-1.9, 2.1),
             hatches=((1.0, -1.0),), vents=((1.55, -2.6, .13), (1.55, .3, .13)), eyes=((1.85, 1.0), (1.6, -3.2)), seams=(-2.2, .2), cross=((1.95, 1.9, .05),), domes=((0, -2.7, .20, .30), (0, .75, .15, .42)), door=(.56, 1.05+DZ, .92)))
