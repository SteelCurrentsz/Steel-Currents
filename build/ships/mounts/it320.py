"""320 mm/44 triple turret, OTO 1934, of the rebuilt Andrea Doria, Caio Duilio, Conte di Cavour and Giulio Cesare: off a photograph down on to the Doria's after pair in dock in 1954 (the round plan, the roof falling to the face, the canvas at the slots, the flank's plates) and one of the ship in 1940; plan and heights off this game's own earlier turret (regia.py); the guns' pitch, length, lift and recoil are published figures. The outside only."""
from itturret import *
GX = (-2.286, 0, 2.286); L = 11.35; DZ = .28
def spec(n, name, gx, **k): return dict(dict(name=name, category='Main battery', caliber_mm=320, bore_length_m=14.1, barrel_count=n, spacing=2.286, trunnion=(0, 1.95, 1.33+DZ), muzzle=L, recoil=1.05, elev=(-5, 30), traverse=(-120, 120),
            view=3.05, centre=(-.3, 2.6, 1.7), ortho=29, side=(0, 1.7, 1.2), hero=(-5.9, 7.4, 3.3), hero2=(5.6, 7.0, 3.6), rear=(-5.0, -7.2, 3.6), show=12, check_elev=True, clear_r=0, gap=.015, mz=2.5), **k)
SPEC = spec(3, '320 mm/44 triple turret, OTO 1934 (Duilio and Cavour classes)', GX)
def shell(W, GX): return Raked([(y, .08+DZ, x*W, zk+DZ, xr*W, zr+DZ, d) for y, x, zk, xr, zr, d in ((-7.10, 2.55, 1.9, 2.42, 2.74, .10), (-6.92, 3.05, 1.9, 2.92, 2.76, .09), (-6.55, 3.48, 1.9, 3.34, 2.77, .07), (-6.05, 3.74, 1.9, 3.58, 2.78, .05), (-5.35, 3.84, 1.9, 3.68, 2.79, .0), (-2.2, 3.88, 1.9, 3.72, 2.76, .15), (.0, 3.87, 1.55, 3.68, 2.44, -.10), (1.5, 3.82, 1.25, 3.60, 2.24, -.55), (2.95, 3.60, 1.05, 3.46, 2.20, -1.53))], (4.15, .08+DZ, 3.06*W+.02), (3.02*W, .96+DZ), (3.05, 1.96+DZ, 2.98*W), GX, .58, .46+DZ, 1.55, kn=.35)
A = shell(1.0, GX)
def prof(): return [(.445, .50), (.475, .65), (.475, 3.10), (.460, 3.16), (.452, 5.30), (.420, 5.36), (.385, 7.10), (.355, 7.16), (.285, 9.7), (.268, L-.50), (.262, L-.36), (.290, L-.30), (.292, L-.05), (.282, L)]
HOOPS = ((3.13, .461, .045, .009), (5.33, .436, .04, .008), (7.13, .366, .035, .007))
def opts(W, mid): return dict(ring=(4.82, .28), lip=1.6, cuff=(.62, 2.15, .500), drum=(.70, -84, 92), band=.20, bandw=.16, boxes=(), peris=(), rf=None, ladder=-4.2, lockers=(), jacks=((-3.6, -.4, 1.02), (.2, 1.4, 1.35)), skirt=(-6.2, 2.4), knee=False, joints=[-5.35, 0.0], butts=(-2.2, 1.9), pitch=.30,
             hatches=((1.9, -4.9), (1.2, -2.9)), vents=((2.95*W, -3.6, .21), (2.9*W, -5.9, .20)), eyes=((3.1*W, 1.0), (3.0*W, -6.2)), seams=(-4.3, -2.05, -.1), ribs=((-2.3, -6.7, mid, mid),), cross=(), roofrail=(-5.9, -2.4), domes=((0, -1.55, .34, .46), (1.65*W, -1.3, .18, .28), (-1.65*W, -1.3, .18, .28)), door=(.76, 1.35+DZ, 1.35),
             ports=((2.25, .62, .42, .20), (.75, .66, .42, .20)), box=(-5.62, 1.72+DZ, 4.95, .92, .62, .24), coat=(-1.5, .62, .30))
def build(): return italian(SPEC, A, GX, prof(), .160, HOOPS, opts(1.0, 1.15))
