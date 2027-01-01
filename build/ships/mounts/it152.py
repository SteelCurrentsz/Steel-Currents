"""152 mm/55 triple turret, Ansaldo 1934 and OTO 1936, the Littorio class's secondary guns and the Abruzzi's and Garibaldi's main ones: off photographs of the Abruzzi firing (the plates of her flank, the boxes on the roof) and of her at speed; plan and heights off this game's own earlier turret (regia.py); the guns' pitch, length and lift are published figures, their recoil an estimate. The outside only."""
from itturret import *
GX = (-1.27, 0, 1.27); L = 7.05; DZ = .18
SPEC = dict(name='152 mm/55 triple turret, Ansaldo 1934 (Littorio, Garibaldi)', category='Main battery', caliber_mm=152, bore_length_m=8.36, barrel_count=3, spacing=1.27, trunnion=(0, 1.50, 1.38+DZ), muzzle=L, recoil=.45, elev=(-5, 45), traverse=(-120, 120),
            view=2.0, centre=(-.2, 1.5, 1.4), ortho=18, side=(0, .9, 1.0), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=10, check_elev=True, clear_r=0, gap=.008, mz=1.8)
A = Raked([(-4.78, .06+DZ, .95, 1.0+DZ, .75, 1.84+DZ, .55), (-4.50, .06+DZ, 1.82, 1.05+DZ, 1.45, 1.96+DZ, .55), (-3.0, .06+DZ, 2.80, 1.15+DZ, 2.20, 2.48+DZ, .40), (.20, .06+DZ, 2.84, 1.15+DZ, 2.22, 2.48+DZ, -.10)], (3.25, .06+DZ, 2.46), (2.38, 1.02+DZ), (2.10, 2.14+DZ, 2.00), GX, .30, .62+DZ, .98, kn=.25)
def build():
    r = [(.198, .30), (.212, .38), (.212, 2.05), (.203, 2.08), (.194, 3.25), (.176, 3.28), (.158, 4.55), (.146, 4.58), (.120, 6.3), (.111, L-.25), (.109, L-.17), (.120, L-.14), (.120, L-.03), (.114, L)]
    return italian(SPEC, A, GX, r, .076, ((2.06, .208, .022, .004), (3.26, .185, .020, .004), (4.56, .152, .018, .004)),
        dict(ring=(2.88, .18), lip=1.0, cuff=(.60, 1.50, .222), drum=(.70, -84, 92), band=.16, bandw=.13, pitch=.20, boxes=(), peris=(), rf=None, ladder=-2.55, lockers=(), jacks=((-2.3, -.2, 1.45), (.5, 2.1, 1.35)), skirt=(-2.8, 2.6), knee=False, joints=[.20], butts=(-1.3,),
             hatches=((1.15, -2.1), (1.15, -.65)), vents=((1.75, .15, .13), (1.7, -2.35, .13)), eyes=((1.9, .9), (1.3, -3.6)), seams=(-2.6, -.1), ribs=(), cross=(), roofrail=(), domes=((0, .55, .15, .24), (0, -2.0, .22, .30), (1.35, .45, .12, .20), (-1.35, .45, .12, .20)), door=(.62, .98+DZ, 1.15),
             ports=((2.0, .62, .34, .16), (.85, .60, .34, .16)), faceports=(), box=(-2.62, 1.62+DZ, 3.55, .52, .36, .16), coat=(-.55, .62, .24)))
