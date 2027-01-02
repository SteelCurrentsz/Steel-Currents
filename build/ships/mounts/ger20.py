"""20.3 cm/60 twin turret, Drh LC/34, of the Admiral Hipper, the Blucher and the Prinz Eugen, with the 7 m rangefinder of the upper pair, traced off two photographs of the Prinz Eugen: her forward turrets in colour in 1940, from ahead, and abeam about 1944. Two cameras and one house
fitted together (trace/pej.py). The face is three plates, the middle one standing out with both guns in it, the outer two falling back to the flanks with the gun layers' ports. The outside only."""
from gerturret import *
GX = (-1.08, 1.08); L = 9.42
SPEC = dict(name='20.3 cm/60 twin turret, Drh LC/34 (Admiral Hipper class)', category='Main battery', caliber_mm=203, bore_length_m=11.5, barrel_count=2, spacing=1.08, trunnion=(0, 1.75, 1.53), muzzle=L, recoil=.62, elev=(-10, 37), traverse=(-150, 150),
            view=2.4, centre=(-.2, 2.1, 1.5), ortho=21.5, side=(0, 1.4, 1.0), hero=(-6.0, 7.0, 3.1), hero2=(5.8, 6.8, 3.5), rear=(-5.2, -7.2, 3.5), show=12, check_elev=True, clear_r=0, gap=.008, mz=2.1)
A = Shell([(-4.99, .50, 2.85, 2.225, 1.60, 2.76), (-3.75, .50, 2.83, 2.215, 1.86, 3.00), (.454, .50, 2.775, 2.17, 1.76, 3.011)], (2.52, .50, 2.738), (2.755, 2.144, 2.12), (2.15, 2.42, 2.514), GX, .39, .58, .62, nose=(1.53, 2.80, 2.195, 3.15))
def more(h, A, hi):
    apron(h, A, hi, -1.72, 1.95, .80, .68, .60, .505, .16, .40); a0, nw = A.wing(); wy = lambda x, z: a0.y-(nw.x*(x-a0.x)+nw.z*(z-a0.z))/nw.y
    for q in (-1, 1):
        m = Matrix(((q, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))); n = V((q*nw.x, nw.y, nw.z)); p = V((q*2.24, wy(2.24, 1.92), 1.92)); sightbox(h, F_(p, n, Z), .94, .44, shut=True)
        [plug(h, V((q*x, wy(x, z), z)), n, .036) for x, z in ((2.62, .66), (2.625, .96), (2.63, 1.26))]; [plug(h, A.at(q, y, v)[0], A.at(q, y, v)[1], .036) for y, v in ((2.36, .10), (2.29, .28), (2.22, .46), (2.15, .64), (2.08, .82), (2.02, .96))]; [plug(h, A.at(q, -4.85, v)[0], A.at(q, -4.85, v)[1], .036) for v in (.93, .72, .50, .28, .08)]
        for y in [lerp(-4.6, 1.8, i/20) for i in range(21)]:
            if not -4.1 < y < -1.3: hi and h.rivet(*A.at(q, y, 1.09), .020)
        p, n = A.at(q, -.42, 1.46); peri(h, p, n, q, .165, .50, 1.55, .55)
    # under each gun the slot is closed by a plate with a round post up the middle of it
    for x in GX:
        zs = (.60, 1.00); w = A.w; k = 10 if hi else 4; P = [V((x+w*.98*math.cos(a), 0, .97+w*.98*math.sin(a))) for a in [pi+pi*i/k for i in range(k+1)]]; P = [V((p.x, A.fy(p.z)-.035, p.z)) for p in P]; h.plate(P, A.nf, .03); a, b = V((x, A.fy(.64)+.02, .64)), V((x, A.fy(.99)+.02, .99)); h.tube([a, b], .045, 12 if hi else 5)
        L_ = [p+A.nf*.045 for p in P]; hi and h.tube(L_, .012, 5)
        hi and [h.rivet(p+(A.nf if i < 30 else A.nr)*.003, A.nf, .016) for i, p in enumerate(resample([p for p in A.slot(x, A.w+.06) if p.z < A.topp[1]-.03 and p.z > .62], .20))]
def build():
    r = [(.250, .3), (.266, .40), (.262, 2.18), (.238, 2.22), (.216, 4.82), (.200, 4.87), (.142, L-.30), (.138, L-.26), (.138, L-.17), (.148, L-.13), (.148, L-.03), (.140, L)]
    return german(SPEC, A, GX, r, .1015, ((2.18, .262, .028, .004), (4.83, .216, .026, .004)),
        dict(ring=(3.26, .42), lip=3.22, cuff=(.60, 1.02, .292), drum=(.62, -88, 82), boxes=(), peris=(), rf=(-3.02, 2.80, 4.02, .86, .52, .40), rfback=False, irons=1, ladder=-1.57, lockers=(), jacks=((-4.85, -4.15, 1.01), (-1.25, 1.95, 1.01)), knee=False, joints=[],
             hatches=((.95, -1.5),), vents=(), eyes=((1.5, .2), (1.5, -3.4)), seams=(-2.4, -.5), door=(.58, 1.30, .98), more=more))
