"""380 mm/45 quadruple turret, Modele 1935, of the Richelieu and the Jean Bart: off photographs of the Richelieu coming into New York in 1943 (both turrets from above and ahead), of her Turret I being taken apart in 1968 (the face, slots and rungs) and of the Jean Bart's being armed in 1948; the pitch of the guns, their length, lift and recoil are published figures. The outside only."""
from frturret import *
GX = (-3.425, -1.475, 1.475, 3.425); L = 13.30
SPEC = dict(name='380 mm/45 quadruple turret, Modele 1935 (Richelieu class)', category='Main battery', caliber_mm=380, bore_length_m=17.25, barrel_count=4, spacing=1.95, trunnion=(0, 2.60, 2.35), muzzle=L, recoil=1.325, elev=(-5, 35), traverse=(-150, 150),
            view=3.9, centre=(-.3, 3.4, 2.2), ortho=36, side=(0, 2.4, 1.5), hero=(-5.6, 7.4, 3.4), hero2=(5.5, 7.0, 3.6), rear=(-5.0, -7.2, 3.5), show=12, check_elev=True, clear_r=0, gap=.02, mz=3.2)
A = Shell([(-8.70, .55, 2.7, 2.45, 2.2, 3.45), (-8.05, .50, 5.1, 2.50, 4.1, 3.72), (-6.6, .46, 6.25, 2.55, 4.95, 3.95), (-4.2, .44, 6.50, 2.60, 5.1, 4.02), (1.2, .44, 6.30, 2.55, 4.95, 3.98)], (5.05, .50, 5.35), (5.20, 2.45), (4.62, 3.32, 4.55), GX, .62, 1.02, 1.50)
def build():
    r = [(.470, .55), (.500, .70), (.500, 3.30), (.488, 3.36), (.470, 6.10), (.440, 6.16), (.415, 8.50), (.392, 8.56), (.340, 11.2), (.318, L-.50), (.312, L-.34), (.330, L-.27), (.332, L-.05), (.322, L)]
    return french(SPEC, A, GX, r, .190, ((3.33, .490, .05, .010), (6.13, .455, .045, .009), (8.53, .403, .04, .008)),
        dict(ring=(6.35, .55), cuff=(.95, 1.95, .520), drum=(1.02, -84, 82), band=.10, boxes=(), peris=(), rf=(-5.55, 3.18, 7.75, 1.10, .66, .30), ladder=-2.6, lockers=((4.0, -8.35, .46, 1.9, .62),), jacks=((-4.1, 1.0, 1.02),), skirt=(-4.0, 1.4),
             hatches=((2.4, -3.6), (1.3, -7.3)), vents=((3.7, -.6, .24), (3.6, -6.0, .22)), eyes=((4.3, .6), (4.0, -6.7)), seams=(-5.4, -2.3, .6), ribs=((3.2, -6.8, 2.45, 2.45),), cross=(), roofrail=(-6.3, -.6), domes=((0, 3.55, .34, .42), (2.45, 3.3, .22, .28), (-2.45, 3.3, .22, .28)), door=(.80, 1.75, 1.45),
             covers=(3, .15), rungs=(-2.45, 0, 2.45), roofbars=((4.35, 2.9, 4.75, -5.6),), hoods=((4.72, 2.30),), mid=.30))
