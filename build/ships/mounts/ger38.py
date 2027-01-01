"""38 cm/52 twin turret, Drh LC/34, of the Bismarck and the Tirpitz, traced off photographs taken on the Bismarck's deck in 1940: turret Anton from abaft the beam (Bundesarchiv 193-05-2-07A), turret Bruno from below (193-05-3-38, -39), her bow-on view for the face and the slots.
Cameras and one house fitted together (trace/bsj.py). The house is one long box: flanks that draw in toward the face, one plate across the rear with its upper corners cut, a narrow strip of roof falling to it, a steep roof plate falling to the face. The outside only."""
from gerturret import *
GX = (-1.875, 1.875); L = 12.50
SPEC = dict(name='38 cm/52 twin turret, Drh LC/34 (Bismarck class)', category='Main battery', caliber_mm=380, bore_length_m=18.4, barrel_count=2, spacing=1.875, trunnion=(0, 3.60, 2.08), muzzle=L, recoil=1.05, elev=(-5, 30), traverse=(-150, 150),
            view=3.5, centre=(-.3, 3.6, 2.0), ortho=34, side=(0, 2.2, 1.4), hero=(-6.4, 7.0, 2.9), hero2=(6.0, 6.8, 3.4), rear=(-5.2, -7.4, 3.3), show=12, check_elev=True, clear_r=0, gap=.01, mz=3.2)
A = Shell([(-6.92, .655, 4.60, 2.47, 2.60, 3.75), (-6.39, .655, 4.555, 2.466, 3.07, 3.93), (2.98, .655, 3.80, 2.40, 2.82, 3.976)], (5.28, .655, 3.61), (3.60, 2.385), (5.06, 2.86, 3.38), GX, .64, .98, .81)
def more(h, A, hi):
    # the apron along the foot, from the ladder forward: a plain strip, then a flange falling out to the barbette's edge, its fore end rounded off
    for q in (-1, 1):
        y0, y1 = -2.62, 3.78; n_ = 10 if hi else 4; out = lambda y, o, z: (lambda a: V((q*(a.x+o), y, z)))(pl(A.F, y)[0].lerp(pl(A.K, y)[0], (z-.655)/1.8)); S_ = []
        for i in range(n_+1):
            y = lerp(y0, y1, i/n_); S_.append([out(y, -.02, 1.13), out(y, .030, 1.13), out(y, .034, .88), out(y, .215, .70), out(y, .215, .635), out(y, -.02, .635)])
        loft(h, [s_[::q] for s_ in S_]); e = S_[-1]; k = 5 if hi else 2; a, c = out(y1, .0, 1.13), out(y1, .215, .70); h.plate([a+V((q*.03, 0, 0)), a, V((a.x, y1, .64)), V((c.x, y1, .64)), c]+[out(y1, lerp(.215, .03, math.sin(t)), lerp(.70, 1.13, 1-math.cos(t))) for t in [pi/2*i/k for i in range(1, k)]], Y, .035)
        for i in range(12): y = lerp(-2.15, 3.60, i/11); p = out(y, .030, 1.065); plug(h, p, V((q, .07, 0)), .045); hi and h.rivet(out(y+.1, .195, .722), V((q*.7, 0, .7)), .020)
        hi and h.tube([out(y0+.08, .06, .87)]+[out(lerp(y0+.1, y1-.25, i/8), .065, .87) for i in range(9)], .011, 5, 'rail')
        # the bolts up the plates' ends, the row along the foot of the sloping plate
        [plug(h, A.at(q, y, v)[0], A.at(q, y, v)[1]) for y, v in ((4.90, .42), (4.97, .25), (5.04, .08), (4.82, .60), (4.74, .78), (4.66, .94))]; [plug(h, A.at(q, -6.72, v)[0], A.at(q, -6.72, v)[1]) for v in (.95, .77, .60, .42, .24, .07)]
        for v in (1.16, 1.42, 1.66, 1.90): a, b = A.at(q, -6.74, v); plug(h, a+b*.022, b, .050); a, b = A.at(q, 3.35+(v-1)*-.42, v); plug(h, a, b, .050)
        for y in [lerp(-6.3, 4.1, i/25) for i in range(26)]:
            if not -5.6 < y < -2.1: a, b = A.at(q, y, 1.07); hi and h.rivet(a, b, .026)
        # the periscope, the low rod along the roof's edge
        p, n = A.at(q, 1.42, 1.72); peri(h, p, n, q, .25, .44, 1.28, .30)
        P = [A.top(q*(A.half(y)-.10), y, .11) for y in [lerp(-6.3, 1.6, i/6) for i in range(7)]]; h.tube([P[0]-Z*.11]+P+[P[-1]-Z*.11], .012, 5 if hi else 3, 'rail'); hi and [h.tube([a-Z*.11, a], .010, 5, 'rail', cap=False) for a in P[1:-1]]
    # the one hood on the rear plate, to starboard of the middle: half round, domed over, a flange of bolts beside it, a folding step by it
    yr = A.YR; w = .50; k = 26 if hi else 6; z0, z1 = .70, 3.22; c = 1.90; Q = [(w*math.cos(t), w*1.05*math.sin(t)) for t in [pi*i/k for i in range(k+1)]]; rows = [(z0, 1), (z1-.40, 1), (z1-.24, .955), (z1-.11, .84), (z1-.03, .62), (z1, .30)]
    loft(h, [[V((c+u*f, yr-v*f, z)) for u, v in Q]+[V((c-w*f, yr+.05, z)), V((c+w*f, yr+.05, z))] for z, f in rows]); hi and h.tube([V((c+u*1.004, yr-v*1.004, 1.98)) for u, v in Q], .009, 5)
    fl = [V((c+w+.09, yr-.012, z0)), V((c+w+.09, yr-.012, z1-.32))]+[V((c+(w+.09)*math.cos(t), yr-.012, z1-.32+(w*.66)*math.sin(t))) for t in [pi*i/k for i in range(1, k)]]+[V((c-w-.09, yr-.012, z1-.32)), V((c-w-.09, yr-.012, z0))]; h.plate(fl[::-1], -Y, .024); [hi and h.rivet(p+V(((c-p.x)*.06, -.012, 0)), -Y, .018) for p in resample(fl, .21)]
    G = F_((3.02, yr-.02, 2.10), -Y, Z); h.box((.62, .30, .03), G, c=.008 if hi else 0); h.box((.56, .05, .16), G @ Matrix.Translation(V((0, -.10, .08))), c=.01 if hi else 0); hi and [h.rivet(G @ V((a*.25, b*.10, .03)), -Y, .018) for a in (-1, 1) for b in (-1, 1)]
def build():
    r = [(.400, .5), (.430, .6), (.430, 3.20), (.416, 3.25), (.412, 4.95), (.390, 5.00), (.372, 6.60), (.356, 6.65), (.262, L-.95), (.250, L-.85), (.250, L-.52), (.264, L-.44), (.264, L-.05), (.254, L)]
    return german(SPEC, A, GX, r, .19, ((2.78, .431, .020, .004), (3.18, .431, .05, .008), (4.93, .413, .04, .006), (6.58, .373, .04, .006)),
        dict(ring=(5.36, .545), lip=5.32, cuff=(1.26, 2.28, .505), drum=(1.28, -84, 68), boxes=((3.16, 1.72, .40, .56),), peris=(), rf=(-4.30, 3.06, 5.72, 1.14, .75, .56), rfback=False, irons=1, ladder=-2.42, lockers=(), jacks=((-6.72, -5.75, 1.01), (-1.95, 4.55, 1.01)), knee=False, joints=[],
             hatches=((1.25, -1.0),), vents=(), eyes=(), seams=(-3.4, 1.0), door=None, more=more))
