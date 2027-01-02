"""12 cm/45 10th Year Type twin high-angle mounting, of the Akagi: two of the single guns in one pair of cheeks, as the photograph of her port battery in December 1941 shows them standing (jpha.py). The outside only."""
from jpha import *
L = 4.15; GX = (-.40, .40)
SPEC = dict(name='12 cm/45 10th Year Type twin (Akagi)', category='Dual-purpose', caliber_mm=120, bore_length_m=5.604, barrel_count=2, spacing=.40, trunnion=(0, 0, 1.92), muzzle=L, recoil=.32, elev=(-10, 75), traverse=(-180, 180),
            view=1.8, centre=(0, .6, 1.4), ortho=11.5, side=(0, .8, 1.3), hero=(-4.9, 5.4, 2.3), hero2=(4.9, 5.3, 2.5), rear=(-3.9, -5.2, 2.5), show=30, clear_r=0, gap=.006, mz=1.6)
def build(): return ha(SPEC, dict(big=1, prof=P12, bore=.060, ring=1.25, tr=0), GX, .80)
