"""15.5 cm/60 triple turret, which the Mogami class carried first and the Yamatos took over: the outline off the arrangement drawing in the Naval Technical Mission's report on the Navy's mounts and a drawing that sets the
cruisers' house beside the battleships'. The outside only."""
from jcruiser import *
GX = (-1.55, 0, 1.55); L = 7.55
SPEC = dict(name='15.5 cm/60 triple (Mogami class)', category='Main battery', caliber_mm=155, bore_length_m=9.3, barrel_count=3, spacing=1.55, trunnion=(0, 1.95, 1.58), muzzle=L, recoil=.60, elev=(-7, 55), traverse=(-150, 150),
            view=2.55, centre=(-.2, 1.9, 1.9), ortho=21, side=(0, 1.0, 1.3), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=12, clear_r=0, gap=.01, mz=2.0)
PROF = [(.235, .5), (.239, .54), (.239, 2.26), (.233, 2.30), (.214, 3.00), (.210, 3.04), (.180, 3.07), (.160, 4.6), (.128, 6.3), (.116, L-.28), (.116, L-.20), (.129, L-.13), (.131, L-.04), (.126, L)]
def build():
    H = Hood(3.12, (3.52, .10), (3.26, 1.50), (1.75, 2.88), (-.85, (-5.05, 2.55)), -5.62, GX, .38, SPEC['trunnion'], SPEC['elev'], .320)
    return cruiser2(SPEC, H, GX, PROF, .0775, ((3.02, .209, .028, .006),), (.95, .285, 2.62, .262), 2.90, ('arms', -4.20, 2.20, 4.55, .46, .44), ((2.66, 1.72, .46, .34),), dict(rungs=(-.775, .775), cuts=(-.1, -1.75), cuts_side=(1.55, -.1), mid=True,
        ladder=.75, door=-2.3, ears=((2.42, 1.66, .15, .48),), louvre=(-1.45, 2.3), hatches=((1.9, -1.0),), vents=((2.4, -2.7, .18), (.95, -2.1, .16)), boxes=((2.4, 1.05), (0, 1.15)), booth=-3.3, panels=((2.66, 1.02, .60, .50),), mast=(-.75, 2.5)), 9, guards=[(s*(x+.40+.25), 1.9, H.D[-1]-.05) for x in (1.55,) for s in (-1, 1)]+[(s*.775, 2.55, H.D[-1]-.05) for s in (-1, 1)])
