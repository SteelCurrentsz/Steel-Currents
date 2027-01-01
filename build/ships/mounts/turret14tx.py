"""14-inch/45 twin turret of the Texas and New York, and the Nevada's high ones: its outline off the Navy's painting plan of the class, its plates and straps off a photograph of the
Texas at La Porte in 2018. The outside only."""
from oldturret import *
GX = (-1.108, 1.108); L = 11.25
SPEC = dict(name='14-inch/45 twin (New York and Nevada classes)', category='Main battery', caliber_mm=356, bore_length_m=16.0, barrel_count=2, spacing=2.216, trunnion=(0, 2.50, 1.24), muzzle=L, recoil=1.02, elev=(-5, 15), traverse=(-150, 150),
            view=3.1, centre=(-.3, 4.3, 1.7), ortho=27, side=(0, 2.2, 1.2), hero=(-5.9, 6.0, 2.7), hero2=(5.5, 5.8, 3.1), rear=(-4.7, -6.8, 3.1), show=10, clear_r=0, gap=.02, mz=2.9)
W = Hull((2.98, 4.15), (4.45, .35), (3.62, -2.95), (2.95, -6.45), (2.88, 2.40), (2.90, -.75), (2.86, -6.50), 2.34, 2.42, .30, .28)
def build(): return turret(SPEC, W, GX, (.60, 1.25, 1.66), [(.450, .40), (.456, .45), (.456, 2.95), (.450, 3.00), (.432, 3.03), (.415, 4.20), (.402, 4.60), (.396, 4.64), (.380, 4.67), (.345, 6.60), (.310, 8.60), (.286, L-.95), (.283, L-.62), (.302, L-.50), (.312, L-.40), (.312, L-.08), (.303, L)],
    ((2.98, .453, .035, .007), (4.63, .396, .03, .006), (L-.66, .285, .03, .006)), (1.98, 2.75, .456), (.78, 1.22, 1.72, .60, .26, .50, .66, 1.72, .500), arm_at=(-5.6, 1.86, 1.50), sights=((.34, .45),), rafts=((.72, .50),),
    roof=dict(seams=(1.0, -.9, -2.9, -4.9), hatches=((1.45, -1.9),), scopes=((.7, 1.1, .13, .36), (2.2, .1, .14, .36)), vents=((1.15, -5.7, .20, .28), (2.0, -4.0, .17, .25)), eyes=((1.75, 1.2), (1.9, -5.8)), booth=-3.7))
