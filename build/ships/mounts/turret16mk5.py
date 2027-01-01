"""16-inch/45 twin turret of the Maryland, Colorado and West Virginia, traced: one house fitted to two photographs of USS Maryland's forward turrets in 1922, from her stem and from her bridge, both cameras worked out (most marks land within
two pixels), its lengths and heights off the Bureau of Ordnance's catalogue sheet. The outside only."""
from usold import *
F0 = .12; H1 = F0+2.87; GX = (-1.03, 1.03); T0 = V((0, 2.82, F0+1.04)); L = 13.39
H = House3([(3.41, 4.72), (5.30, -.34), (3.05, -8.36)], [(2.675, 2.61), (4.01, -1.70), (2.24, -8.36)], .0, F0, H1, F0, -7.0, lip=.30, drop=.43, yb=-2.85)
SPEC = dict(name='16-inch/45 Mark 5, twin (Colorado class)', category='Main battery', caliber_mm=406, bore_length_m=18.29, barrel_count=2, spacing=2.06, trunnion=tuple(T0), muzzle=L, recoil=1.22, elev=(-2, 30), traverse=(-150, 150),
            view=3.3, centre=(-.3, 4.9, 1.9), ortho=30, side=(0, 2.4, 1.3), hero=(-6.2, 6.6, 2.8), hero2=(5.8, 6.4, 3.2), rear=(-5.0, -7.4, 3.2), show=10, clear_r=0, gap=.02, mz=3.0)
PROF = [(.47, .50), (.48, .55), (.48, 1.55), (.565, 1.80), (.570, 1.85), (.570, 3.30), (.565, 3.35), (.548, 3.38), (.530, 4.60), (.505, 5.35), (.500, 5.39), (.474, 5.42), (.418, 7.40), (.368, 9.60), (.328, 11.7), (.316, 12.72), (.335, 12.80), (.362, 12.95), (.366, 13.25), (.358, L)]
def build():
    return turret(SPEC, H, GX, PROF, (.76, .765, 1.67), L, .2032, hoops=((3.34, .568, .04, .008), (5.37, .502, .03, .007), (12.76, .322, .03, .006)), seams=(-.2, -1.65, -2.85, -4.9, -6.9), arms=(-5.95, F0+2.44, 5.75, .30, (.84, .80, .86)),
                  lugs=((3.45, -1.15), (2.9, -2.1), (1.9, -7.4)), vents=((1.2, -7.4, .20),), scopes=((1.45, -.9),), rungs=-4.6, mid=(-3.4,),
                  extra=lambda h, H, hi: lug(h, V((0, 2.15, H.rz(2.15))), Z, Y, hi))
