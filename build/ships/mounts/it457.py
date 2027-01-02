"""457 mm/45 twin turret of the Francesco Morosini, a design never built: the Littorios' 381 mm turret (it381.py) drawn for two guns and a size up, with the same flanks, roof, rangefinder's boxes and closing plates. The outside only."""
import it381 as T
from itturret import *
from scaled import *
K = 1.2; L = 13.3; GX = (-1.36, 1.36); N = 1.28
S0 = dict(T.SPEC, barrel_count=2, spacing=2.72, muzzle=L); SPEC = respec(S0, K, name='457 mm/45 twin turret (Francesco Morosini, never built)', caliber_mm=457, bore_length_m=20.57, barrel_count=2, recoil=1.2, view=4.6, gap=.02)
A = Raked([(-9.95, .33, 1.2, .85, 1.0, 2.90, .35), (-9.50, .33, 2.75, .85, 2.3, 2.95, .35), (-8.55, .33, 5.20-N, .85, 4.50-N, 3.10, .25), (-1.51, .31, 5.37-N, .85, 4.26-N, 4.15, -1.51)], (5.50, .31, 4.50-N), (4.42-N, .85), (4.40, 3.30, 3.74-N), GX, .74, .76, 1.45)
def build():
    r = [(.500, .60), (.535, .78), (.525, 3.42), (.490, 3.48), (.435, 6.4), (.400, 6.46), (.345, 9.8), (.306, L-.62), (.302, L-.46), (.330, L-.40), (.334, L-.06), (.322, L)]; DZ = T.DZ
    return scaled(italian(S0, A, GX, r, .1905, ((3.45, .513, .05, .010), (6.43, .425, .045, .009)),
        dict(ring=(5.95, .30), lip=2.4, cuff=(.92, 2.20, .585), drum=(1.40, -78, 60), ease=.045, curtain='paint', band=.45, bandw=.26, boxes=(), peris=(), rf=None, ladder=-3.9, lockers=(), jacks=(), skirt=(-4.1, 4.9), knee=False, joints=[-1.51], butts=(1.0,),
             hatches=((1.2, -7.2),), vents=((2.2, -7.9, .20),), eyes=((2.3, 3.6), (2.5, -6.9)), seams=(-3.02, 1.0), ribs=((3.9, -2.9, 0, 0), (-3.2, -9.0, 0, 0)), cross=(), roofrail=(), domes=((0, -5.4, .36, .46),), door=(.80, 1.20+DZ, 1.35),
             ports=(), box=(-7.44, 2.24, 7.02-N, 1.80, 1.03, .30))), K, SPEC)
