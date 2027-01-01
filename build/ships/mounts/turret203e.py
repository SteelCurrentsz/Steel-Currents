"""20.3 cm/50 twin turret, Model E, of the Takao class: higher than the older cruisers' so that its guns could reach 55 degrees, its face two flat plates, the upper laid well back. Off a photograph of the Takao's forward
turrets in March 1932 and the arrangement drawing in the Naval Technical Mission's report on the Navy's mounts. The outside only."""
from hoodturret import *
import turret203 as C
GX, L = C.GX, C.L
SPEC = dict(C.SPEC, name='20.3 cm/50 twin, Model E (Takao class)', trunnion=(0, 1.32, 1.50), elev=(-5, 55), centre=(-.2, 2.4, 1.7), view=2.35)
def build():
    H = Hood(2.62, (2.80, .10), (2.16, 1.98), (1.12, 2.78), (-1.38, (-4.10, 2.05)), -4.66, GX, .44, SPEC['trunnion'], SPEC['elev'], .30, soft=.16)
    return cruiser(SPEC, H, GX, C.PROF, .1016, ((2.32, .289, .03, .006), (3.05, .257, .03, .006)), (1.74, 2.26, .294), (.66, .46, 1.72, .345), 2.72, (-3.55, .05, 3.95, .32, .27, (-1.9, -.65, .65, 1.9)), ((2.02, 2.32),), (0,),
        (.90, -.45, -1.9, -3.1), ((.9, -.62, .34, 2.35), (-.66, -1.34, .34, 2.35)), dict(ladder=.15, door=-2.75, ears=((1.5, 1.45, .17, .34),), louvre=(-3.45, 2.0), hatches=((1.5, -1.2),), vents=((1.9, -2.5, .17), (.7, -.9, .15)), domes=((-1.95, .55), (1.95, .55)), booth=-2.05), 15)
