"""15 cm/60 triple turret, Drh LC/25, of the light cruisers Konigsberg, Karlsruhe, Koln, Leipzig and Nurnberg, traced off two photographs of the Konigsberg's own after turrets, about 1930-31: No. 3 from a little ahead of the beam (NH 80996) and No. 2 from ahead and above (NH 81762). Two cameras and one
house fitted together (trace/kbj.py), the guns' published spacing of 1.55 m the scale; the roof off the view down from her foretop (NH 80995), the back off her gunnery drill (NH 81764). The outside only."""
from gerturret import *
GX = (-1.55, 0, 1.55); L = 6.54; DZ = .55
SPEC = dict(name='15 cm/60 triple turret, Drh LC/25 (light cruisers)', category='Main battery', caliber_mm=150, bore_length_m=8.57, barrel_count=3, spacing=1.55, trunnion=(0, 1.45, DZ+1.58), muzzle=L, recoil=.37, elev=(-10, 40), traverse=(-150, 150),
            view=2.05, centre=(-.2, 1.5, 1.7), ortho=17, side=(0, 1.1, .9), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=10, check_elev=True, clear_r=0, gap=.008, mz=1.9)
A = Shell([(-3.60, DZ, 2.44, DZ+1.74, 2.13, DZ+2.17), (-.85, DZ, 3.28, DZ+1.84, 2.43, DZ+2.74)], (3.10, DZ, 2.92), (2.94, DZ+1.84), (2.235, DZ+2.20, 2.73), GX, .275, DZ+1.07, .50)
def more(h, A, hi):
    for q in (-1, 1):
        p, n = A.at(q, -1.42, 1.60); peri(h, p, n, q, .165, 1.02, 1.35, .9)
        for y in (-3.12, -2.55): p, n = A.at(q, y, .90); t = (A.at(q, y+.1, .9)[0]-p).normalized(); h.box((.36, .045, .05), frame(p+n*.01, n, n.cross(t)), c=.008 if hi else 0)   # the two short ledges under the knee
        n = A.at(q, -2.2, 1.9)[1]; [hi and h.rivet(A.at(q, y, v)[0]+A.at(q, y, v)[1]*.003, A.at(q, y, v)[1], .020) for v in (1.88,) for y in [lerp(-3.45, 1.95, i/26) for i in range(27)] if not -1.75 < y < -1.1]
        p = A.top(q*.60, 1.35); n = A.rn(1.35); hi and h.tube([p+X*-.10, p+X*-.10+n*.11, p+X*.10+n*.11, p+X*.10], .013, 6, 'rail')
    # on the face: the name board between two guns, steps and lugs, a lug or two up by the slots
    n = A.nf; B = lambda x, z: V((x, A.fy(z), z)); F = F_(B(-.12, DZ+.78), n, Z); h.box((1.0, .40, .035), F, 'dark', c=.01 if hi else 0); h.box((.88, .28, .010), F @ Matrix.Translation(V((0, 0, .033))), c=0)
    for x in (-.78,): [h.tube([B(x-.14, z), B(x-.14, z)+n*.08, B(x+.14, z)+n*.08, B(x+.14, z)], .013, 6, 'rail') for z in (DZ+.35, DZ+.70, DZ+1.05, DZ+1.40)]
    for x in (-.78, .78): [plug(h, B(x+e, DZ+1.72), n, .034) for e in (-.2, .2)]
    # the back: a low box standing out of it, short ledges high up, a door to one side; on the roof one small square plate
    yb = A.secs[0][0]; h.box((1.70, .80, .50), frame(V((0, yb-.24, DZ+.72)), -Y, Z) @ Matrix.Translation(V((0, 0, -.24))), c=.03 if hi else 0); [h.box((.34, .045, .05), frame(V((x, yb-.01, DZ+1.45)), -Y, Z), c=.008 if hi else 0) for x in (-1.75, -1.25, 1.25, 1.75)]; n = A.rn(.6); h.box((.44, .44, .03), frame(A.top(-.35, .55), n, Y), c=.01 if hi else 0)
def build():
    r = [(.190, .25), (.204, .33), (.204, 1.50), (.176, 3.82), (.158, 3.87), (.122, L-.24), (.114, L-.20), (.114, L-.13), (.122, L-.10), (.122, L-.03), (.116, L)]
    return german(SPEC, A, GX, r, .0745, ((3.80, .177, .012, .004),),
        dict(ring=(2.52, .50), cuff=(.60, 1.10, .222), drum=(.60, -80, 80), pitch=.34, chamfer=.03, boxes=((2.42, DZ+1.27, .42, .56),), peris=(), rf=None, ladder=None, lockers=(), jacks=(), knee=False, joints=[], hatches=(), vents=(), eyes=((1.9, 1.3), (1.5, -3.1)), seams=(-.85,), door=(1.55, DZ+.86, .80), more=more))
