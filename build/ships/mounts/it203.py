"""203 mm/53 twin turret, Ansaldo 1927, of the Zara, Fiume, Gorizia and Pola (the Bolzano's was its near twin): off three photographs, two of after pairs (the Zara's with the eagle on her face plate and the boxes at the corners, the Bolzano's with her arms at the edges) and one of the Zara's forward guns; plan and heights off this game's own earlier turret (regia.py); the guns' length, lift and recoil are published figures. The outside only."""
from itturret import *
GX = (-.50, .50); L = 8.75; DZ = .20
SPEC = dict(name='203 mm/53 twin turret, Ansaldo 1927 (Zara class)', category='Main battery', caliber_mm=203, bore_length_m=10.76, barrel_count=2, spacing=1.0, trunnion=(0, .95, 1.20+DZ), muzzle=L, recoil=.55, elev=(-5, 45), traverse=(-150, 150),
            view=2.1, centre=(-.2, 1.9, 1.4), ortho=20, side=(0, 1.1, 1.0), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=12, check_elev=True, clear_r=0, gap=.008, mz=1.9)
A = Raked([(-3.72, .06+DZ, 1.30, .50+DZ, 1.12, 2.16+DZ, .15), (-3.42, .06+DZ, 1.72, .50+DZ, 1.48, 2.22+DZ, .20), (-2.45, .06+DZ, 2.52, .50+DZ, 2.10, 2.44+DZ, .78), (1.70, .06+DZ, 2.47, .50+DZ, 2.00, 2.02+DZ, -.60)], (2.95, .06+DZ, 1.95), (1.94, .48+DZ), (2.02, 1.74+DZ, 1.52), GX, .40, .50+DZ, 1.02)
def build():
    r = [(.290, .35), (.305, .45), (.305, 2.30), (.294, 2.34), (.280, 3.75), (.254, 3.79), (.228, 5.30), (.210, 5.34), (.172, 7.5), (.158, L-.34), (.155, L-.24), (.172, L-.20), (.172, L-.03), (.165, L)]
    return italian(SPEC, A, GX, r, .1015, ((2.32, .300, .03, .006), (3.77, .267, .03, .006), (5.32, .219, .025, .005)),
        dict(ring=(2.72, .20), lip=1.0, cuff=(.55, 1.55, .315), drum=(.62, -84, 92), band=.40, bandw=.16, pitch=.20, boxes=(), peris=(), rf=None, ladder=-.95, lockers=(), jacks=((-.9, 1.0, 1.78),), skirt=(-2.3, 1.6), knee=False, joints=[], butts=(.25,),
             hatches=((1.25, -2.25), (1.25, -.55)), vents=((1.75, -.2, .13), (1.5, -2.7, .13)), eyes=((1.8, .5), (1.3, -3.0)), seams=(-1.2, .25), ribs=(), cross=(), roofrail=(), domes=((0, -.95, .18, .30), (0, .35, .12, .22)), door=(.62, 1.15+DZ, 1.15),
             ports=((2.25, 1.62, .30, .16),), faceports=((1.28, 1.42+DZ, .24, .14),), box=(-2.55, 1.66+DZ, 3.20, .66, .42, .16), coat=(.95, 1.45, .26)))
