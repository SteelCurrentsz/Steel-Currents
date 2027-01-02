"""50.8 cm twin turret of the last H class studies. Only its calibre was ever settled: the Bismarck's house, which the 40.6 cm turret repeated, carried up a fifth. The outside only."""
from gerbig import *
SPEC = dict(name='50.8 cm twin turret (never built)', category='Main battery', caliber_mm=508, bore_length_m=24.1, barrel_count=2, spacing=2.52, trunnion=(0, 3.60*1.2, 2.08*1.2), muzzle=16.4, recoil=1.25, elev=(-5, 30), traverse=(-150, 150),
            view=4.3, centre=(-.3, 4.4, 2.2), ortho=42, side=(0, 2.4, 1.6), hero=(-6.4, 7.0, 2.9), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=3.8)
def build(): return bismarck(SPEC, 1.2, .20, (-2.10, 2.10), 16.4/1.2, .475, .2117, w=.68, cuff=.545)
