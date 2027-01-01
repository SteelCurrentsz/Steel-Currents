"""36 cm/45 twin turret of the Ise, Fuso and Kongo classes: its many-sided house off photographs of the Ise and the Hyuga where they lay at Kure in 1945, its canvas off one aboard the Yamashiro in the 1930s. The outside only."""
from turret41 import *
GX = (-1.145, 1.145); L = 12.75
SPEC = dict(name='36 cm/45 41st Year Type, twin (Ise and Fuso classes)', category='Main battery', caliber_mm=356, bore_length_m=16.0, barrel_count=2, spacing=1.145, trunnion=(0, 2.45, 1.42), muzzle=L, recoil=1.0, elev=(-5, 43), traverse=(-150, 150),
            view=3.0, centre=(-.3, 4.2, 1.9), ortho=30, side=(0, 2.6, 1.3), hero=(-6.2, 6.4, 2.9), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.0, 3.4), show=12, clear_r=0, gap=.02, mz=2.8)
W = Facets([(2.80, 4.55), (4.45, 1.75), (4.92, -.40), (4.80, -2.60), (4.10, -4.45), (3.30, -5.15)], (.85, .72, .68, .62, .50, .30), ((2.35, 2.37), (-1.5, 2.70)), 2.58)
def build():
    r = [(.540, .3), (.546, .36), (.546, 2.65), (.540, 2.70), (.520, 2.74), (.505, 4.80), (.500, 4.85), (.445, 4.89), (.435, 6.80), (.385, 6.86), (.325, 10.2), (.276, L-.85), (.276, L-.55), (.310, L-.34), (.314, L-.07), (.306, L)]
    return shape(SPEC, W, GX, (.62, 1.32, 2.41), (.71, 1.38, 2.24, .62, .24, .36, .74, 1.45, .590), 4.62, (-4.15, .30, 4.55, .44, .38), ((2.8, 1.32, .24, .42), (.7, 1.45, .22, .38)),
        dict(rungs=-1.6, seams=(1.2, -.2, -1.5, -3.1), domes=((2.75, 1.25), (0, 1.5)), hatches=((2.1, -2.3),), vents=((3.3, -.7, .22), (1.2, -.8, .18)), eyes=((3.1, .5), (2.7, -4.5)), booth=-2.55), r, .178, ((2.69, .541, .04, .008), (4.83, .501, .04, .007), (6.83, .437, .035, .006)), (1.45, 2.60, .546), 61)
