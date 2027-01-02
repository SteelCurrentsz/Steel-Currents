"""12 cm/45 10th Year Type single high-angle gun, of the Aoba, the Furutaka and the battleships' earlier batteries (jpha.py). The outside only."""
from jpha import *
L = 4.15
SPEC = dict(name='12 cm/45 10th Year Type single (Aoba, Furutaka)', category='Dual-purpose', caliber_mm=120, bore_length_m=5.604, barrel_count=1, spacing=0, trunnion=(0, 0, 1.88), muzzle=L, recoil=.32, elev=(-10, 75), traverse=(-180, 180),
            view=1.55, centre=(0, .6, 1.4), ortho=10.5, side=(0, .8, 1.3), hero=(-4.9, 5.4, 2.3), hero2=(4.9, 5.3, 2.5), rear=(-3.9, -5.2, 2.5), show=30, clear_r=0, gap=.006, mz=1.5)
def build(): return ha(SPEC, dict(big=1, prof=P12, bore=.060))
