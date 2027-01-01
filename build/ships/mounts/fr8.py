"""203 mm/50 twin turret, Modele 1924, of the cruisers Duquesne, Tourville, Suffren, Colbert, Foch and Dupleix: off a photograph of the Foch's forward pair from her forecastle (the face with its canted cheeks, big sight ports, ladders and rungs, the guns run up) and of the Dupleix in 1940; the pitch of the guns, their length, lift and recoil are published figures. The outside only."""
from frturret import *
GX = (-.94, .94); L = 8.05
SPEC = dict(name='203 mm/50 twin turret, Modele 1924 (Suffren class)', category='Main battery', caliber_mm=203, bore_length_m=10.15, barrel_count=2, spacing=1.88, trunnion=(0, 1.25, 1.62), muzzle=L, recoil=.70, elev=(-5, 45), traverse=(-150, 150),
            view=2.2, centre=(-.2, 1.8, 1.5), ortho=20, side=(0, 1.1, 1.0), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=12, check_elev=True, clear_r=0, gap=.01, mz=1.9)
A = Shell([(-4.30, .30, 1.75, .95, 1.45, 2.38), (-3.70, .26, 2.62, .95, 1.80, 2.52), (-1.2, .22, 2.98, .92, 2.00, 2.66), (1.10, .20, 2.94, .90, 1.96, 2.62)], (2.75, .18, 2.02), (1.99, .88), (1.90, 2.42, 1.72), GX, .49, .75, 1.04)
def build():
    r = [(.300, .35), (.318, .45), (.318, 2.35), (.306, 2.39), (.290, 3.70), (.262, 3.74), (.240, 5.20), (.222, 5.24), (.182, 7.1), (.168, L-.32), (.165, L-.22), (.178, L-.18), (.178, L-.04), (.172, L)]
    return french(SPEC, A, GX, r, .1016, ((2.36, .311, .03, .006), (3.71, .276, .03, .006), (5.21, .231, .025, .005)),
        dict(ring=(2.95, .30), cuff=(.80, 1.62, .335), drum=(.85, -84, 84), band=.20, bandw=.12, pitch=.22, knee=False, boxes=((1.655, 1.62, .32, .46),), peris=(), rf=(-3.05, 1.98, 2.95, .42, .30, .26), ladder=-1.9, lockers=((2.05, -4.05, .28, 1.30, .34),), jacks=((-1.0, .6, 1.35),), skirt=(-1.1, 1.0),
             hatches=((1.0, -1.4),), vents=((1.45, .2, .14), (1.40, -2.8, .14)), eyes=((1.7, .9), (1.5, -3.5)), seams=(-2.5, -.3), ribs=(), cross=(), roofrail=(-3.4, -.4), domes=((0, .95, .17, .24), (0, -2.9, .20, .30)), door=(.60, 1.35, 1.25),
             covers=(1, .09), rungs=(0,), roofbars=((.30, 1.3, .30, -.2),), hoods=(), mid=None))
