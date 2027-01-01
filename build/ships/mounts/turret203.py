"""20.3 cm/50 twin turrets of the heavy cruisers. Here the Aoba's Model C, which the rebuilt Furutaka and the Myoko class shared in all but small things: the outline off the arrangement drawing in the Naval Technical
Mission's report on the Navy's mounts, its plates off a photograph of the Aoba where she lay at Kure in 1945. The outside only."""
from hoodturret import *
GX = (-.95, .95); L = 8.04
SPEC = dict(name='20.3 cm/50 twin, Model C (Aoba class)', category='Main battery', caliber_mm=203, bore_length_m=10.0, barrel_count=2, spacing=.95, trunnion=(0, 1.20, 1.22), muzzle=L, recoil=.70, elev=(-5, 40), traverse=(-150, 150),
            view=2.25, centre=(-.2, 2.4, 1.5), ortho=20, side=(0, 1.2, 1.0), hero=(-6.1, 6.2, 2.9), hero2=(5.7, 6.0, 3.2), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.01, mz=2.0)
PROF = [(.290, .5), (.294, .54), (.294, 2.30), (.288, 2.34), (.262, 3.02), (.258, 3.06), (.222, 3.09), (.200, 4.6), (.160, 6.6), (.146, L-.30), (.146, L-.22), (.160, L-.14), (.162, L-.04), (.157, L)]
def build():
    H = Hood(2.55, (2.66, .10), (2.42, 1.28), (1.30, 2.42), (-1.38, (-4.03, 1.98)), -4.56, GX, .44, SPEC['trunnion'], SPEC['elev'], .30)
    return cruiser(SPEC, H, GX, PROF, .1016, ((2.32, .289, .03, .006), (3.05, .257, .03, .006)), (1.74, 2.26, .294), (.70, .46, 1.72, .345), 2.68, (-3.65, .12, 3.10, .30, .25, (-1.7, -.6, .6, 1.7)), ((1.98, 1.42),), (0,),
        (1.15, -.35, -1.9, -3.1), ((1.0, -.62, .32, 2.05), (-.66, -1.34, .32, 2.05)), dict(ladder=.2, door=-2.75, ears=((1.62, 1.30, .17, .34),), louvre=(-3.45, 1.75), hatches=((1.5, -1.1),), vents=((1.9, -2.5, .17), (.7, -.9, .15)), domes=((-1.9, .75), (0, .75), (1.9, .75)), booth=-2.05), 5)
