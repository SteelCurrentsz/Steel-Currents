"""16-inch/50 four-gun turret of the Maine, a ship that was never built: the Iowa's three-gun turret (turret16mk7.py, traced) drawn out for a fourth gun, a ladder up the face between every two. The Tillman's 24-inch (us24q.py) is this file's build with its own figures. The outside only."""
from usturret import *
import turret16mk7 as I7
def house(k=1.0, f=(5.85, 6.95, 5.85), y=(5.67, -.15, -9.05), ht=3.005, lip=.70, slope=1.95): F0 = .12; return House3([(f[0], y[0]), (f[1], y[1]), (f[2], y[2])], [(f[0]+.06, y[0]-slope), (f[1]-.39, y[1]), (f[2]-.12, y[2])], .95, F0, F0+ht, F0+.57*k, y[2]+2.15*k, lip=.27*k)
H = house(); GX = (-4.05, -1.35, 1.35, 4.05); T0 = I7.T0; L = I7.L; PROF = I7.PROF
SPEC = dict(I7.SPEC, name='16-inch/50 Mark 7, four guns (Maine, never built)', barrel_count=4, spacing=2.70, view=4.6, ortho=35, hero=(-6.8, 7.2, 3.2), hero2=(6.6, 6.9, 3.5), rear=(-5.6, -7.8, 3.5), mz=4.3)
def build(): return build3(SPEC, H, T0, GX, PROF, (.80, .96, 2.50), (.92, 1.02, 2.46), .86, ((5.47, .522, .05, .008), (8.66, .407, .05, .007)), (3.66, .600), L, (-5.38, -2.70, 0, 2.70, 5.38), ((1.35, 2.02, 1), (-1.05, 1.42, .95)), (-8.35, -5.97, .16, 1.50, 2.25), cr=1.9, ring_=6.05, kx=1.16)
