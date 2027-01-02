"""3.7 cm Flak M42 twin, the mounting DLM 42; see ger37k.py for its parts and where they were traced from. The outside only."""
from ger37k import *
SPEC = dict(name='3.7 cm Flak M42 twin', category='Medium AA', caliber_mm=37, bore_length_m=2.56, barrel_count=2, spacing=.16, trunnion=(0, YT, ZT), muzzle=L, recoil=.15, elev=(-10, 90), traverse=(-180, 180),
            view=.9, centre=(0, .5, 1.0), ortho=6.4, side=(0, .6, .9), hero=(-3.9, 4.9, 2.2), hero2=(3.9, 4.9, 2.2), rear=(-3.9, -4.6, 2.4), show=14, check_elev=True, clear_r=0, gap=.004, mz=1.3)
def build(): return mount(SPEC, (-.16, .16), .795, True)
