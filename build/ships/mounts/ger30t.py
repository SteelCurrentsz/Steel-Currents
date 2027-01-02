"""30.5 cm/56 triple turret of the O and P class cruisers that were never built, as the game's own large cruiser carries it: the Scharnhorst's 28 cm house carried up a sixteenth for the heavier gun, its length the published one, 17 m. The outside only."""
from gerbig import *
SPEC = dict(name='30.5 cm/56 triple turret, SK C/39 (never built)', category='Main battery', caliber_mm=305, bore_length_m=16.2, barrel_count=3, spacing=2.915, trunnion=(0, 2.90*1.06, 1.90*1.06), muzzle=13.2, recoil=.92, elev=(-8, 40), traverse=(-150, 150),
            view=3.6, centre=(-.3, 2.9, 1.9), ortho=32, side=(0, 1.8, 1.2), hero=(-6.4, 7.0, 2.9), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=3.0)
def build(): return scharnhorst(SPEC, 1.06, 0, (-2.75, 0, 2.75), 13.2/1.06, .350, .1439, ((1.375, 2.00, 1.14, .46),))
