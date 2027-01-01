"""152 mm/55 triple turret, Modele 1930, of the Emile Bertin and the La Galissonniere class: off a photograph over the Emile Bertin's forecastle in 1936 (the slab sides under a narrow sloping strip, the face laid back, the dark boots at the guns, the round trunk of the rangefinder across the rear, the ladders); the guns' length, lift and recoil are published figures, their pitch is an estimate. The outside only."""
from frturret import *
GX = (-1.70, 0, 1.70); L = 6.95
SPEC = dict(name='152 mm/55 triple turret, Modele 1930 (La Galissonniere class)', category='Main battery', caliber_mm=152, bore_length_m=8.39, barrel_count=3, spacing=1.70, trunnion=(0, 1.30, 1.62), muzzle=L, recoil=.75, elev=(-10, 45), traverse=(-150, 150),
            view=2.1, centre=(-.2, 1.5, 1.5), ortho=18, side=(0, .9, 1.0), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=10, check_elev=True, clear_r=0, gap=.008, mz=1.9)
A = Shell([(-4.55, .24, 2.55, 2.32, 2.30, 2.52), (-4.00, .22, 3.02, 2.44, 2.72, 2.68), (-1.1, .20, 3.10, 2.66, 2.76, 2.98), (.9, .20, 3.06, 2.52, 2.70, 2.84)], (2.95, .18, 2.60), (2.58, 2.06), (1.92, 2.56, 2.44), GX, .37, .72, 1.02)
def build():
    r = [(.205, .30), (.222, .38), (.222, 2.10), (.212, 2.13), (.204, 3.20), (.186, 3.23), (.168, 4.60), (.156, 4.63), (.126, 6.2), (.117, L-.24), (.115, L-.16), (.126, L-.13), (.126, L-.03), (.120, L)]
    return french(SPEC, A, GX, r, .076, ((2.11, .217, .022, .004), (3.21, .195, .020, .004), (4.61, .162, .018, .004)),
        dict(ring=(2.95, .26), cuff=(.80, 1.72, .245), drum=(.86, -80, 86), band=.07, bandw=.12, pitch=.22, knee=False, boxes=(), peris=(), rf=(-3.55, 2.16, 4.05, .38, .38, .37), ladder=-2.75, lockers=(), jacks=((-2.4, .5, .93),), skirt=(-1.0, .8),
             hatches=((1.3, -1.2), (1.1, -3.3)), vents=((2.3, .3, .14), (2.2, -2.5, .14)), eyes=((2.45, 1.3), (2.3, -3.9)), seams=(-2.5, -.1), ribs=(), cross=(), roofrail=(), domes=((0, .95, .16, .24), (1.9, -.7, .17, .26)), door=(.62, 1.35, 1.35),
             covers=(1, .10), rungs=(-.85, .85), roofbars=((2.35, 1.0, 2.35, -3.0),), hoods=((2.28, 1.35),), mid=None))
