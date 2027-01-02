"""16-inch/50 triple turret of the Iowa class, traced: the house, guns and hoops off a photograph of USS Iowa's own forward turret, with the camera worked out for it; ladders, canvas, sights and rangefinder boxes off
photographs aboard USS Wisconsin (1945 and 1952) and USS Missouri (Pearl Harbor). The outside only."""
from usturret import *
F0 = .12; H1 = F0+3.005; GX = (-3.10, 0, 3.10); T0 = V((0, 3.355, F0+1.295)); L = 15.29
H = House3([(4.86, 5.67), (6.12, -.15), (5.02, -9.05)], [(4.92, 3.72), (5.73, -.15), (4.90, -9.05)], .70, F0, H1, F0+.57, -6.9)
SPEC = dict(name='16-inch/50 Mark 7, triple (Iowa class)', category='Main battery', caliber_mm=406, bore_length_m=20.32, barrel_count=3, spacing=3.10, trunnion=tuple(T0), muzzle=L, recoil=1.22, elev=(-2, 45), traverse=(-150, 150),
            view=4.2, centre=(-.2, 3.6, 1.9), ortho=33, side=(0, 2.6, 1.6), hero=(-6.4, 7.0, 3.0), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.6, 3.4), show=6, clear_r=0, gap=.02, mz=3.4)
PROF = [(.42, .90), (.43, .95), (.43, 3.50), (.60, 3.66), (.616, 3.70), (.616, 3.90), (.606, 3.96), (.575, 4.25), (.545, 4.80), (.526, 5.42), (.520, 5.52), (.470, 7.05), (.412, 8.62), (.404, 8.70), (.362, 11.0), (.318, 13.8), (.300, 14.6), (.300, L-.12), (.304, L-.10), (.304, L)]
def build():
    return build3(SPEC, H, T0, GX, PROF, (.80, .96, 2.50), (.92, 1.02, 2.46), .86, ((5.47, .522, .05, .008), (8.66, .407, .05, .007)), (3.66, .600), L, (-4.45, -1.55, 1.55, 4.45), ((1.35, 2.02, 1), (-1.05, 1.42, .95)), (-8.35, -5.97, .16, 1.50, 2.25), cr=1.9)
