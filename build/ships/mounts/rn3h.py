"""3-inch/45 20 cwt anti-aircraft gun on its HA Mark IV mounting, of the Iron Duke and her time: rnha.py's small size. The outside only."""
from rnha import *
L = 2.60
SPEC = dict(name='3-inch/45 20 cwt, HA Mark IV (Iron Duke)', category='Dual-purpose', caliber_mm=76, bore_length_m=3.43, barrel_count=1, spacing=0, trunnion=(0, -.02, 1.45), muzzle=L, recoil=.28, elev=(-10, 90), traverse=(-180, 180),
            view=1.0, centre=(0, .4, 1.1), ortho=6.6, side=(0, .5, 1.1), hero=(-4.7, 5.2, 2.0), hero2=(4.7, 5.1, 2.2), rear=(-3.7, -5.0, 2.3), show=30, clear_r=0, gap=.006, mz=1.1)
def build(): return ha(SPEC, 1.0, dict(zp=1.00, cradle=.155, prof=[(.10, .2), (.122, .22), (.120, .60), (.106, .95), (.090, 1.6), (.072, L-.05), (.070, L-.01), (.066, L)], bore=.038, breech=(.15, .16, -.99, -.71)))
