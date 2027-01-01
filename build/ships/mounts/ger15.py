"""15 cm/55 twin turret, Drh LC/34, of the Bismarck, the Tirpitz, the Scharnhorst and the Gneisenau, traced off the Gneisenau's own turret as it stands at Stevnsfort in Denmark: the camera and the house were worked out together from eighteen marks on one sharp photograph (trace/stj.py), the guns'
published spacing of 1.75 m the scale; the sight rails and the face's upper corner checked on the Bismarck's at Hamburg. The outside only."""
from gerturret import *
GX = (-.875, .875); L = 6.13; DZ = .48
SPEC = dict(name='15 cm/55 twin turret, Drh LC/34 (Bismarck and Scharnhorst classes)', category='Secondary battery', caliber_mm=150, bore_length_m=7.816, barrel_count=2, spacing=.875, trunnion=(0, 1.32, DZ+1.47), muzzle=L, recoil=.43, elev=(-10, 40), traverse=(-135, 135),
            view=1.8, centre=(-.1, 1.5, 1.5), ortho=15.5, side=(0, 1.1, .9), hero=(-6.2, 7.0, 3.0), hero2=(6.0, 6.8, 3.4), rear=(-5.4, -7.0, 3.6), show=12, check_elev=True, clear_r=0, gap=.008, mz=1.6)
A = Shell([(-3.31, DZ, 2.09, DZ+1.75, 1.92, DZ+2.13), (-.92, DZ, 2.19, DZ+1.79, 1.70, DZ+2.64)], (2.91, DZ, 2.47), (2.50, DZ+1.72), (2.47, DZ+2.04, 1.91), GX, .315, DZ+.76, .70)
def more(h, A, hi):
    n = A.nf; B = lambda x, z, o=0: V((x, A.fy(z), z))+n*o
    for q in (-1, 1):
        # the sliding sight shutter's rails right across the cheek, and the short pair under it
        for z, x1 in ((DZ+1.70, 2.44), (DZ+1.36, 2.45), (DZ+1.28, 2.34)):
            x0 = 1.27 if z > DZ+1.3 else 1.33; h.bar([B(q*x0, z), B(q*x1, z)], n, .055, .045); hi and [h.rivet(B(q*lerp(x0+.06, x1-.06, i/6), z, .046), n, .012) for i in range(7)]
        for x in (1.30, 1.54): h.bar([B(q*x, DZ+1.27), B(q*x, DZ+.92)], n, .055, .04)
        h.bar([B(q*1.30, DZ+.91), B(q*1.56, DZ+.91)], n, .03, .03); F = F_(B(q*2.05, DZ+1.53), n, Z); h.box((.70, .27, .030), F, c=.008 if hi else 0)
    # lugs round each slot's frame that the canvas laces to, and along the roof's front edge
    for x in GX:
        L_ = A.slot(x, A.w+.045); P = resample(L_, .24); hi and [hexb(h, p+(A.nf if p.z < A.topp[1]-.02 else A.nr)*.010, A.nf if p.z < A.topp[1]-.02 else A.nr, .022, .030, False) for p in P]
    hi and [hexb(h, A.top(x, 2.36), A.rn(2.3), .020, .045, False) for x in (-1.75, -1.55, -1.38, -.30, -.10, .10, .30, 1.38, 1.55, 1.75)]
    # on the roof: a squat drum, a rounded hood with a short rod beside it
    p = A.top(.40, -.74); k = U.sg(28); h.lathe([(0, .27), (.155, .27), (.165, .255), (.165, -.05)], p, Z, k); p = A.top(.42, -.34); h.lathe([(0, .19), (.09, .18), (.155, .14), (.185, .07), (.19, -.05)], p, Z, k); p = A.top(.50, -.02); h.tube([p, p+Z*.34], .024, 8 if hi else 4); h.lathe([(0, .0), (.05, .0), (.05, .07), (0, .07)], p, Z, 12)
def build():
    r = [(.178, .2), (.192, .30), (.192, 2.96), (.184, 3.02), (.160, 3.06), (.130, L-.24), (.124, L-.20), (.124, L-.13), (.134, L-.10), (.134, L-.03), (.126, L)]
    return german(SPEC, A, GX, r, .0745, ((2.98, .191, .020, .004),),
        dict(ring=(2.30, .46), boot=(.205, 1.32+2.30, DZ+2.02, DZ+.74, .345, .56), curtain='canvas', cuff=(.62, 1.10, .215), drum=(.66, -82, 82), band=.10, pitch=.30, chamfer=.03, boxes=((1.54, DZ+1.53, .40, .30),), peris=(), rf=None, ladder=None, lockers=(), jacks=(), knee=False, joints=[], hatches=((.85, -1.9),), vents=(), eyes=((1.35, 1.3), (1.5, -2.9)), seams=(-.92,), door=(1.0, DZ+.95, .70), more=more))
