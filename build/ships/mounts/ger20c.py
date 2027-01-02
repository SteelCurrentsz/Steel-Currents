"""2 cm/65 C/38, the quicker firing gun, on the same naval pedestal: off photographs of the Admiral Graf Spee's own mounting (the cone, the bell-shaped head, the big raising wheel, the rack of spare magazines), one in action on the quarterdeck of a cruiser (the gun, its magazine, the shoulder pieces) and the U-889's; the scale from the gun's published 2.2525 m. The outside only."""
from ger20k import *
SPEC = dict(name='2 cm/65 C/38 single', category='Light AA', caliber_mm=20, bore_length_m=1.3, barrel_count=1, spacing=0, trunnion=(0, -.24, 1.58), muzzle=L, recoil=.04, elev=(-11, 85), traverse=(-180, 180),
            view=.97, centre=(0, .2, 1.02), ortho=5.4, side=(0, .3, .9), hero=(-3.4, 4.0, 1.9), hero2=(3.4, 4.0, 1.9), rear=(-3.4, -3.8, 2.1), show=12, check_elev=True, clear_r=0, gap=.003, mz=1.25)
def build(): return single(SPEC, "c38")
