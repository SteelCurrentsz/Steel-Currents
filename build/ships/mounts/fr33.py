"""330 mm/50 quadruple turret, Modele 1931, of the Dunkerque and the Strasbourg: off a photograph down on to the Strasbourg's forward pair (the covers over the slots, the roof's plates, the round arms of the rangefinder, the faceted rear) and two of the ships; the pitch of the guns, their length, lift and recoil are published figures. The outside only."""
from frturret import *
GX = (-2.96, -1.27, 1.27, 2.96); L = 12.55
SPEC = dict(name='330 mm/50 quadruple turret, Modele 1931 (Dunkerque class)', category='Main battery', caliber_mm=330, bore_length_m=16.5, barrel_count=4, spacing=1.69, trunnion=(0, 2.30, 2.15), muzzle=L, recoil=1.15, elev=(-5, 35), traverse=(-150, 150),
            view=3.55, centre=(-.3, 3.1, 2.0), ortho=33, side=(0, 2.2, 1.4), hero=(-5.6, 7.4, 3.4), hero2=(5.5, 7.0, 3.6), rear=(-5.0, -7.2, 3.5), show=12, check_elev=True, clear_r=0, gap=.02, mz=3.0)
A = Shell([(-7.70, .50, 1.9, 2.30, 1.6, 3.20), (-7.00, .46, 4.7, 2.30, 3.9, 3.42), (-5.2, .42, 5.60, 2.32, 4.35, 3.58), (.8, .42, 5.65, 2.30, 4.35, 3.60)], (4.45, .46, 4.70), (4.58, 2.20), (4.08, 2.98, 4.02), GX, .54, .95, 1.36)
def build():
    r = [(.410, .50), (.436, .62), (.436, 3.00), (.424, 3.06), (.408, 5.70), (.380, 5.76), (.352, 8.10), (.332, 8.16), (.290, 10.7), (.272, L-.46), (.267, L-.30), (.284, L-.24), (.286, L-.05), (.276, L)]
    return french(SPEC, A, GX, r, .165, ((3.03, .426, .045, .009), (5.73, .394, .04, .008), (8.13, .342, .035, .007)),
        dict(ring=(5.60, .50), cuff=(.85, 1.75, .455), drum=(.90, -84, 82), band=.10, boxes=(), peris=(), rf=(-4.75, 2.86, 6.95, .98, .58, .56), ladder=-2.2, lockers=((3.2, -7.35, .42, 1.75, .56),), jacks=((-3.9, .7, 1.02),), skirt=(-3.6, 1.0),
             hatches=((2.1, -3.2), (1.2, -6.2)), vents=((3.2, -.7, .21), (3.1, -5.3, .20)), eyes=((3.7, .4), (3.4, -5.6)), seams=(-4.5, -1.6, .9), ribs=((2.9, -5.6, 2.115, 2.115),), cross=(), roofrail=(), domes=((0, 3.2, .30, .36), (3.95, 1.5, .24, .34), (-3.95, 1.5, .24, .34)), door=(.74, 1.60, 1.35),
             covers=(2, .17), rungs=(-2.115, 0, 2.115), roofbars=((3.85, 2.7, 4.15, -4.6),), hoods=((4.18, 2.05),), mid=.26))
