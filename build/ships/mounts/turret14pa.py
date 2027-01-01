"""14-inch/45 triple turret of the Pennsylvania and Arizona, and the Nevada's low ones: off photographs of the Arizona's after turrets about 1918, the Pennsylvania's forward ones
in the early thirties, and her roof from the bridge. The outside only."""
from oldturret import *
GX = (-1.50, 0, 1.50); L = 11.75
SPEC = dict(name='14-inch/45 triple (Pennsylvania and Nevada classes)', category='Main battery', caliber_mm=356, bore_length_m=16.0, barrel_count=3, spacing=1.50, trunnion=(0, 2.35, 1.12), muzzle=L, recoil=1.02, elev=(-5, 30), traverse=(-150, 150),
            view=3.2, centre=(-.3, 4.4, 1.7), ortho=28, side=(0, 2.2, 1.2), hero=(-6.0, 6.2, 2.7), hero2=(5.6, 6.0, 3.1), rear=(-4.8, -7.0, 3.1), show=10, clear_r=0, gap=.02, mz=2.9)
W = Hull((3.40, 4.35), (4.50, .55), (3.95, -3.30), (3.10, -7.30), (3.10, 2.00), (3.35, -1.30), (2.90, -7.35), 2.22, 2.32, .36, .30)
def build(): return turret(SPEC, W, GX, (.56, 1.11, 2.00), [(.440, .40), (.446, .45), (.446, 2.75), (.440, 2.80), (.425, 2.83), (.412, 4.30), (.400, 4.75), (.394, 4.79), (.380, 4.82), (.345, 6.80), (.310, 8.90), (.284, L-.95), (.281, L-.62), (.300, L-.50), (.308, L-.40), (.308, L-.08), (.300, L)],
    ((2.78, .443, .035, .007), (4.78, .394, .03, .006), (L-.66, .283, .03, .006)), (.95, 1.75, .446), None, arm_at=(-6.2, 1.72, 1.55), sights=((.30, .42),),
    roof=dict(seams=(.6, -1.3, -3.3, -5.4), hatches=((1.45, -2.3),), scopes=((.75, .6, .13, .36), (2.35, -.3, .14, .36)), vents=((1.2, -6.5, .20, .28), (2.1, -4.5, .17, .25)), eyes=((1.9, .9), (2.0, -6.6)), booth=-4.3))
