"""28 cm/54.5 triple turret, Drh LC/34, of the Scharnhorst and the Gneisenau, traced off photographs: the Gneisenau's turret Anton from ahead (NH 97538) for the face, the canvases and the roof's fall; her turret Caesar as it stands at Austraatt in Norway, from its rear quarter and along
its flank; the Scharnhorst's from the forecastle (NH 101571). Three cameras and one house fitted together (trace/gsj.py). The flanks draw in from abreast the guns forward, the roof falls to the face from the same place. The outside only."""
from gerturret import *
GX = (-2.75, 0, 2.75); L = 11.78
SPEC = dict(name='28 cm/54.5 triple turret, Drh LC/34 (Scharnhorst class)', category='Main battery', caliber_mm=283, bore_length_m=14.5, barrel_count=3, spacing=2.75, trunnion=(0, 2.90, 1.90), muzzle=L, recoil=.90, elev=(-8, 40), traverse=(-150, 150),
            view=3.3, centre=(-.3, 2.6, 1.8), ortho=29, side=(0, 1.8, 1.2), hero=(-5.9, 7.2, 3.0), hero2=(5.6, 7.0, 3.4), rear=(-5.0, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=2.8)
A = Shell([(-7.07, .64, 4.99, 2.285, 2.95, 3.32), (-5.64, .64, 4.945, 2.31, 3.28, 3.79), (-.80, .64, 4.825, 2.36, 3.07, 3.99)], (4.77, .64, 3.95), (4.02, 2.305), (4.52, 2.495, 3.81), GX, .52, .90, 1.16)
def more(h, A, hi):
    apron(h, A, hi, -2.35, 3.93, 1.00, .80, .70, .625, .20, .62)
    for q in (-1, 1):
        # the bolts up the fore edge and the after one, along the foot of the sloping plates and up their joint, as the Austraatt pictures have them
        [plug(h, A.at(q, y, v)[0], A.at(q, y, v)[1], .045) for y, v in ((4.12, .93), (4.21, .76), (4.30, .60), (4.40, .43), (4.49, .26), (4.59, .10))]; [plug(h, A.at(q, -6.90, v)[0], A.at(q, -6.90, v)[1], .045) for v in (.93, .72, .50, .28, .08)]
        [hi and h.rivet(*A.at(q, y, v), .034) for v in (1.10, 1.22) for y in [lerp(-6.6, 4.0, (i+(v > 1.2)*.5)/17) for i in range(17)] if abs(y+4.1) > 1.35 and not (v > 1.2 and y > 2.6)]; [hi and h.rivet(*A.at(q, y, v), .030) for y in (-.95, -.65) for v in (1.34, 1.48, 1.62, 1.76, 1.9)]; [hi and h.rivet(*A.at(q, y, 1.93), .030) for y in [lerp(-5.3, 3.2, i/16) for i in range(17)] if abs(y+.8) > .3]
        [plug(h, A.at(q, y, v)[0], A.at(q, y, v)[1], .040) for y, v in ((-1.55, .955), (-1.05, .955), (-1.55, .13), (-1.05, .13))]; seam(h, A.at(q, -.80, .02)[0], A.at(q, -.80, .98)[0], A.at(q, -.9, .5)[1], .012); seam(h, A.at(q, -.80, 1.02)[0], A.at(q, -.80, 1.98)[0], A.at(q, -.9, 1.5)[1], .012)
        # the periscope: a coned foot with a plain drum on it, set where the front of the sloping plate begins
        p, n = A.at(q, .22, 1.46); peri(h, p, n, q, .215, .86, 1.0, .2); h.lathe([(.36, -.30), (.30, .02), (.235, .36), (.215, .44), (.0, .44)], p, Z, U.sg(28)); hi and h.tube([p+Z*.40+V((.225*math.cos(a), .225*math.sin(a), 0)) for a in [2*pi*i/24 for i in range(24)]], .010, 5, closed=True)
    # the row of bolts round each slot's head
    for x in A.GX: hi and [h.rivet(p+A.nr*.004, A.nr, .030) for p in resample([p for p in A.slot(x, A.w+.10) if p.y < A.topp[0]-.05], .30)]
def build():
    r = [(.300, .5), (.345, .7), (.345, 1.9), (.300, 4.55), (.279, 4.60), (.216, L-.50), (.207, L-.42), (.207, L-.26), (.218, L-.20), (.218, L-.04), (.208, L)]
    return german(SPEC, A, GX, r, .1415, ((4.57, .300, .035, .003),),
        dict(ring=(4.95, .53), lip=4.90, cuff=(.95, 2.0, .375), boot=(.372, 5.42, 1.98, .36, .56, .84), curtain='canvas', drum=(.90, -88, 84), boxes=((1.375, 2.00, 1.14, .46),), peris=(), rf=(-4.15, 3.29, 5.75, 1.05, .63, .42), rfback=False, ladder=-2.1, lockers=(), jacks=((-6.2, -5.3, 1.01), (-1.7, 3.6, 1.01)), knee=False, joints=[],
             hatches=((1.5, -2.6),), vents=(), eyes=((2.7, -5.0),), seams=(-5.6, -3.2), ribs=((3.0, -.7, 1.77, 1.71),), cross=((3.08, 3.42, .92),), door=(.70, 1.72, 1.10), more=more))
