"""30.5 cm/56 four-gun turret of a large cruiser that was never built: the Scharnhorst's 28 cm house made wide enough for four guns abreast and carried up for the heavier gun, its length the published one, 17 m. The outside only."""
from gerbig import *
SPEC = dict(name='30.5 cm/56 four-gun turret, SK C/39 (never built)', category='Main battery', caliber_mm=305, bore_length_m=16.2, barrel_count=4, spacing=2.80, trunnion=(0, 2.90*1.06, 1.90*1.06), muzzle=13.2, recoil=.92, elev=(-8, 40), traverse=(-150, 150),
            view=4.0, centre=(-.3, 2.9, 1.9), ortho=34, side=(0, 1.8, 1.2), hero=(-6.4, 7.0, 2.9), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=3.0)
def build(): return scharnhorst(SPEC, 1.06, 1.30, (-3.96, -1.32, 1.32, 3.96), 13.2/1.06, .350, .1439, ((2.64, 2.00, 1.06, .46),))
