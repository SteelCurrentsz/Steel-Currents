"""381 mm/50 triple turret, Ansaldo 1934, of the Littorio, the Vittorio Veneto and the Roma, traced off photographs: the Vittorio Veneto's Turret I from ahead in 1940, the Roma's Turrets I and II from her forecastle and Turret II from above her starboard quarter in 1943, held to the outline of the
maker's own plan. Four cameras and one house fitted together (trace/lito.py): the flanks that lean in all the way up, the roof that climbs to its crease and falls away aft, the great round-cornered boxes of the rangefinder, the bolted strip along the foot, the plates that close each port round its gun. The guns' pitch, length, lift and recoil are published figures. The outside only."""
from itturret import *
GX = (-2.64, 0, 2.64); L = 14.85; DZ = .30
SPEC = dict(name='381 mm/50 triple turret, Ansaldo 1934 (Littorio class)', category='Main battery', caliber_mm=381, bore_length_m=19.05, barrel_count=3, spacing=2.64, trunnion=(0, 3.35, 1.62+DZ), muzzle=L, recoil=1.0, elev=(-5, 35), traverse=(-150, 150),
            view=4.1, centre=(-.3, 4.0, 2.1), ortho=39, side=(0, 2.6, 1.5), hero=(-5.9, 7.4, 3.2), hero2=(5.6, 7.0, 3.5), rear=(-5.0, -7.2, 3.4), show=12, check_elev=True, clear_r=0, gap=.02, mz=3.4)
A = Raked([(-9.95, .33, 1.5, .85, 1.25, 2.90, .35), (-9.50, .33, 3.5, .85, 3.0, 2.95, .35), (-8.55, .33, 5.20, .85, 4.50, 3.10, .25), (-1.51, .31, 5.37, .85, 4.26, 4.15, -1.51)], (5.50, .31, 4.50), (4.42, .85), (4.40, 3.30, 3.74), GX, .74, .76, 1.45)
def build():
    r = [(.500, .60), (.535, .78), (.525, 3.42), (.490, 3.48), (.435, 6.83), (.400, 6.90), (.345, 10.6), (.306, L-.62), (.302, L-.46), (.330, L-.40), (.334, L-.06), (.322, L)]
    return italian(SPEC, A, GX, r, .1905, ((3.45, .513, .05, .010), (6.86, .425, .045, .009)),
        dict(ring=(6.72, .30), lip=2.4, cuff=(.92, 2.20, .585), drum=(1.40, -78, 60), ease=.045, curtain='paint', band=.45, bandw=.26, boxes=(), peris=(), rf=None, ladder=-3.9, lockers=(), jacks=(), skirt=(-4.1, 4.9), knee=False, joints=[-1.51], butts=(1.0,),
             hatches=((1.6, -7.2),), vents=((3.3, -7.9, .20),), eyes=((3.4, 3.6), (3.5, -6.9)), seams=(-3.02, 1.0), ribs=((3.9, -2.9, 1.32, 1.32), (3.9, -2.9, -1.32, -1.32), (-3.2, -9.0, 1.32, 1.32), (-3.2, -9.0, -1.32, -1.32)), cross=(), roofrail=(), domes=((0, -5.4, .36, .46),), door=(.80, 1.20+DZ, 1.35),
             ports=(), box=(-7.44, 2.24, 7.02, 1.80, 1.03, .30)))
