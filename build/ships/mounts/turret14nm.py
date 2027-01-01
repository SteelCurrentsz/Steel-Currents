"""14-inch/50 triple turret of the New Mexico, Mississippi and Idaho: lower than the Tennessee's, its roof falling all the way to the face, its back coming to a point.
Off a photograph of the Idaho's two forward turrets from ahead about 1920 and the outline in the Navy's gunnery book. The outside only."""
from turret14mk4 import *
import turret14mk4 as T
SPEC = dict(T.SPEC, name='14-inch/50 Mark 4, triple (New Mexico class)', trunnion=(0, 2.75, 1.02), muzzle=13.20, elev=(-5, 15))
W = Walls((3.35, 4.90), (5.15, -.75), (3.20, -7.90), 1.30, .55, ((2.26, 2.12), (-5.2, 2.68)), tip=.70)
def build(): return shape(SPEC, W, (.62, .93, 2.10), (.77, 1.00, 2.10, .62, .28, .75, .70, 2.05, .545), (-6.15, 2.02, 1.45), (), (('fs', 1.9, .95), ('rs', -2.2, 1.35)),
    dict(seams=(.9, -1.2, -3.2, -5.2), hatches=((2.3, -2.3),), scopes=((1.0, 1.5, .13, .36), (2.9, -.6, .15, .36)), vents=((1.3, -6.2, .20, .28), (2.35, -4.6, .18, .26)), eyes=((2.2, 1.6), (2.3, -6.9)), booth=-6.3), -3.9, seed=41, rail=False)
