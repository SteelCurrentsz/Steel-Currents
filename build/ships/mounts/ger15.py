"""15 cm/55 twin turret, Drh LC/34, of the Bismarck, the Tirpitz, the Scharnhorst and the Gneisenau, with the 6.5 m rangefinder of the middle pair: off the Gneisenau's own turret that stands at Stevnsfort, two photographs of the Bismarck's at Hamburg, one of their flank from abeam and the gun with
its curved shutter on show in the open; the plan and heights off this game's own earlier turret (kriegsmarine.py). The outside only."""
from gerturret import *
GX = (-.875, .875); L = 6.30; DZ = .45
SPEC = dict(name='15 cm/55 twin turret, Drh LC/34 (Bismarck and Scharnhorst classes)', category='Secondary battery', caliber_mm=150, bore_length_m=7.816, barrel_count=2, spacing=.875, trunnion=(0, 1.35, 1.95), muzzle=L, recoil=.43, elev=(-10, 40), traverse=(-135, 135),
            view=1.75, centre=(-.1, 1.5, 1.5), ortho=15.5, side=(0, 1.1, .9), hero=(-6.2, 7.0, 3.0), hero2=(6.0, 6.8, 3.4), rear=(-5.4, -7.0, 3.6), show=12, check_elev=True, clear_r=0, gap=.008, mz=1.6)
A = Shell([(-3.10, .22+DZ, 2.10, 1.84+DZ, 1.52, 2.10+DZ), (-1.75, .14+DZ, 2.36, 1.92+DZ, 1.14, 2.84+DZ), (-1.05, .12+DZ, 2.40, 1.93+DZ, 1.14, 2.88+DZ), (1.25, .08+DZ, 2.38, 1.90+DZ, 1.60, 2.46+DZ)], (2.90, .06+DZ, 2.28), (2.30, 1.84+DZ), (2.36, 2.26+DZ, 1.90), GX, .30, .92+DZ, .66)
def build():
    r = [(.180, .2), (.198, .30), (.198, 2.05), (.186, 2.09), (.180, 2.75), (.184, 2.80), (.184, 2.90), (.160, 2.94), (.146, 4.3), (.118, 5.7), (.110, L-.20), (.110, L-.13), (.120, L-.10), (.120, L-.03), (.114, L)]
    return german(SPEC, A, GX, r, .0745, ((2.02, .199, .022, .004), (4.28, .147, .016, .004)),
        dict(ring=(2.30, .45), cuff=(.62, 1.45, .228), drum=(.725, -86, 84), band=.10, bandw=.14, pitch=.18, chamfer=.022, boxes=((1.63, 1.80+DZ, .68, .32),), peris=(), rf=(-1.95, 1.86+DZ, 3.27, .56, .42, .24), ladder=-.45, lockers=(), jacks=((.0, 1.9, .80),), skirt=(-1.5, 1.9), butts=(.35,),
             hatches=((.62, -.30),), vents=(), eyes=((1.25, 1.3), (1.15, -2.3)), seams=(-.9,), cross=((1.9, 1.70, .0),), domes=((-.34, -1.42, .20, .40), (.36, -1.42, .24, .20)), door=(1.0, 1.02+DZ, .62)))
