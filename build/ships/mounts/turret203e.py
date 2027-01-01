"""20.3 cm/50 twin turret, Model E, of the Takao class: higher than the older cruisers' so that its guns could reach 55 degrees, its face two flat plates, the upper laid well back. Off a photograph of the Takao's forward
turrets in March 1932 and the arrangement drawing in the Naval Technical Mission's report on the Navy's mounts. The outside only."""
from jcruiser import *
import turret203 as C
GX, L = C.GX, C.L
SPEC = dict(C.SPEC, name='20.3 cm/50 twin, Model E (Takao class)', trunnion=(0, 1.32, 1.50), elev=(-5, 55), centre=(-.2, 2.4, 1.7), view=2.35)
def build():
    H = Hood(2.62, (2.80, .10), (2.16, 1.98), (1.12, 2.78), (-1.38, (-4.10, 2.05)), -4.66, GX, .44, SPEC['trunnion'], SPEC['elev'], .375, soft=.16)
    return cruiser2(SPEC, H, GX, C.PROF, .1016, ((3.05, .257, .03, .006),), (.74, .340, 2.60, .316), 2.72, ('bar', -3.40, .05, 3.95, .37, .31, 1.05), ((2.05, 1.98, .46, .36),), dict(rungs=(0,), cuts=(-.45, -1.9), cuts_side=(1.15, -.3), mid=True,
        ladder=.35, door=-2.65, ears=((1.62, 1.48, .145, .46),), louvre=(-3.55, 2.05), hatches=((1.5, -1.2),), vents=((1.9, -2.5, .17), (.75, -.95, .15)), boxes=((1.9, .52),), booth=-2.15, panels=((2.05, 1.40, .62, .42), (2.05, 2.56, .62, .34)), aerial=(2.0, (.75, -.6, -2.3), 1.9)), 15)
