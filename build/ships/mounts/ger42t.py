"""42 cm triple turret of the battleships that were never built (the guns of the H class, 40.6 cm Drh LC/34, bored out): the 40.6 cm turret as Krupp drew it, which repeated the Bismarck's house plate for plate, made wide enough for three guns. No drawing of a triple is known. The outside only."""
from gerbig import *
SPEC = dict(name='42 cm/48 triple turret (never built)', category='Main battery', caliber_mm=420, bore_length_m=19.8, barrel_count=3, spacing=3.55, trunnion=(0, 3.60*1.07, 2.08*1.07), muzzle=14.3, recoil=1.10, elev=(-5, 30), traverse=(-150, 150),
            view=4.1, centre=(-.3, 3.9, 2.0), ortho=40, side=(0, 2.2, 1.4), hero=(-6.4, 7.0, 2.9), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=3.4)
def build(): return bismarck(SPEC, 1.07, 1.44, (-3.315, 0, 3.315), 14.3/1.07, .445, .196)
