"""16-inch/45 triple turret of the North Carolina and South Dakota classes, traced: the camera was worked out for the colour photograph of USS North Carolina's forward turrets on trials in 1941 (her No. 1 turret; the marks land
within a pixel), lengths off the Bureau of Ordnance's catalogue sheet, the rest off photographs aboard USS Alabama and USS Massachusetts. The outside only."""
from usturret import *
F0 = .12; H1 = F0+2.77; GX = (-2.97, 0, 2.97); T0 = V((0, 3.25, F0+1.17)); L = 13.61
H = House3([(4.635, 5.68), (5.97, .05), (4.85, -8.15)], [(4.625, 3.52), (5.64, .05), (4.75, -8.15)], .69, F0, H1, F0+.50, -6.75, lip=.28)
SPEC = dict(name='16-inch/45 Mark 6, triple (North Carolina and South Dakota classes)', category='Main battery', caliber_mm=406, bore_length_m=18.29, barrel_count=3, spacing=2.97, trunnion=tuple(T0), muzzle=L, recoil=1.22, elev=(-2, 45), traverse=(-150, 150),
            view=4.0, centre=(-.2, 3.2, 1.8), ortho=33, side=(0, 2.6, 1.6), hero=(-6.4, 7.0, 3.0), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.6, 3.4), show=6, clear_r=0, gap=.02, mz=3.4)
PROF = [(.42, .90), (.43, .95), (.43, 3.20), (.585, 3.36), (.590, 3.40), (.590, 4.30), (.575, 4.36), (.545, 4.42), (.525, 5.45), (.500, 5.52), (.476, 6.60), (.406, 9.0), (.345, 11.8), (.316, 13.0), (.306, 13.2), (.306, L-.16), (.318, L-.12), (.318, L)]
def build():
    return build3(SPEC, H, T0, GX, PROF, (.78, .84, 2.38), (.90, .94, 2.40), .98, ((4.33, .588, .05, .008), (5.48, .526, .05, .007)), (3.36, .575), L, (-1.56, 1.56), ((1.75, 1.95, .95), (-.95, 1.35, .9)), (-7.85, -5.60, .14, 1.48, 2.15), mats=("white", "bloomer", "white"), neck_=(1.95, .56))
