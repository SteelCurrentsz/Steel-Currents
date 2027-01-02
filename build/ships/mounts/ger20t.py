"""2 cm/65 C/38 twin, Flakzwilling: off a photograph of the one that stands beside the U-505 at Chicago, from behind, and the U-889's pair from ahead; the scale from the gun's published 2.2525 m. Its right-hand gun lies a quarter turn over, as theirs do. The outside only."""
from ger20k import *
SPEC = dict(name='2 cm/65 C/38 twin, Flakzwilling', category='Light AA', caliber_mm=20, bore_length_m=1.3, barrel_count=2, spacing=.15, trunnion=(0, -.24, 1.66), muzzle=L, recoil=.04, elev=(-10, 78), traverse=(-180, 180),
            view=.97, centre=(0, .2, 1.02), ortho=5.4, side=(0, .3, .9), hero=(-3.4, 4.0, 1.9), hero2=(3.4, 4.0, 1.9), rear=(-3.4, -3.8, 2.1), show=12, check_elev=True, clear_r=0, gap=.002, mz=1.25)
def build(): return twin(SPEC)
