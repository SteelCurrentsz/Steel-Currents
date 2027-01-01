"""152 mm/57 triple turret, MK-5bis, of the Chapayev and Sverdlov classes: off a photograph of a Sverdlov's from the beam (the house standing out past a round drum, its flat leaning face, the great oval drum of the rangefinder slanting out of her after flank, the dome on the roof) and one of the Chapayev's from above (the rounded plan, the bare roof inside its low rail, the pipes looped over each gun's sleeve, the stub periscopes in pairs); this game's own earlier turret (soviet.py) gives plan and pitch, gun length, lift and recoil are published figures. The outside only."""
from sovturret import *
GX = (-1.45, 0, 1.45); L = 7.10
SPEC = dict(name='152 mm/57 triple turret, MK-5 (Chapayev, Sverdlov classes)', category='Main battery', caliber_mm=152, bore_length_m=8.94, barrel_count=3, spacing=1.45, trunnion=(0, 1.55, 1.78), muzzle=L, recoil=.55, elev=(-5, 45), traverse=(-150, 150),
            view=2.3, centre=(-.2, 1.3, 1.6), ortho=20, side=(0, .9, 1.0), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=10, check_elev=True, clear_r=0, gap=.008, mz=2.0)
A = Shell([(-5.05, .42, 1.30, 2.60, 1.10, 2.72), (-4.55, .40, 2.55, 2.72, 2.30, 2.86), (-2.70, .38, 3.34, 2.80, 3.06, 2.96), (-.60, .38, 3.42, 2.80, 3.12, 2.98), (1.00, .38, 3.28, 2.76, 2.96, 2.96)], (3.15, .36, 2.66), (2.44, 2.60), (1.78, 2.88, 2.30), GX, .36, .92, 1.12)
def build():
    r = [(.200, .30), (.216, .38), (.216, 2.10), (.206, 2.13), (.198, 3.30), (.180, 3.33), (.164, 4.70), (.152, 4.73), (.124, 6.2), (.115, L-.24), (.113, L-.16), (.124, L-.13), (.124, L-.03), (.118, L)]; T0 = V(SPEC['trunnion'])
    W_ = german(SPEC, A, GX, r, .076, ((2.11, .211, .022, .004), (3.31, .189, .020, .004), (4.71, .158, .018, .004)),
        dict(ring=(2.95, .36), cuff=(.86, 1.66, .238), drum=(.84, -76, 92), band=.07, bandw=.12, pitch=.24, knee=False, boxes=(), peris=(), rf=None, ladder=-1.65, lockers=(), jacks=((-2.5, .6, .50),), skirt=(-2.6, .9), joints=[-2.70, -.60],
             hatches=((1.5, -1.4), (1.2, -3.2)), vents=((2.5, -.4, .13), (2.3, -2.9, .15)), eyes=((2.7, .5), (2.1, -3.8)), seams=(-2.7, -.6), ribs=(), cross=(), roofrail=(), domes=((.55, -1.7, .40, .58),), door=(.62, 1.40, 1.40)))
    W_, h, g = extras(W_, A, dict(fladders=((.72, .55, 2.76),), butts2=(-2.70, -.60, 1.00), edge=(-4.4, 2.2), facedge=(.5, 2.7, lambda z: lerp(2.66, 2.32, (z-.36)/2.5)), back=(.56, .50, 2.66))); hi = not U.LOD; kk = 7 if hi else 3
    h.box((1.15, .56, .30), F_(A.top(-.55, -1.7), A.rn(-1.7), Y), c=.03 if hi else 0); h.tube([A.top(-.55+a, -1.7+b)+Z*.38 for a, b in ((-.5, -.2), (.5, -.2), (.5, .2), (-.5, .2))], .016, kk, 'rail', closed=True)
    E = [A.top(x, y) for x, y in ((-2.05, 1.30), (-1.0, 1.58), (0, 1.62), (1.0, 1.58), (2.05, 1.30))]; E = [A.top(p.x, min(p.y, A.topp[0]-.95)) for p in E]; h.bar([p+Z*.001 for p in E], Z, .04, .14)
    for q in (-1, 1):
        [periscope(h, A.top(q*(2.2+.34*i), -.10), .13, .32) for i in (0, 1)]; hi and studs(h, [A.at(q, y, 1.72)[0] for y in [lerp(-4.3, .8, i/24) for i in range(25)]], lambda p: A.at(q, p.y, 1.72)[1], .22, .022)
        y, z = -3.55, 2.02; d = V((q*.92, .30, 0)).normalized(); o = V((q*2.15, y-.25, z)); s = Z.cross(d); k = 28 if hi else 12; ov = lambda t, f=1.0: [o+d*t+s*(.47*f*math.cos(a))+Z*(.58*f*math.sin(a)) for a in [2*pi*i/k for i in range(k)]]; loft(h, [ov(0), ov(2.05), ov(2.06, 1.05), ov(2.20, 1.05), ov(2.24, .97)]); hi and [hexb(h, p, d, .015, .013, False) for p in resample(ov(2.245, .84), .26, closed=True)]                                   # the rangefinder's oval drum, slanting forward
        c = o+d*1.72+s*(.47*(-1 if s.y < 0 else 1)); n = s if s.y > 0 else -s; F = F_(c-n*.03, n, Z); h.box((.50, .62, .09), F, c=.03 if hi else 0); h.box((.36, .46, .012), F @ Matrix.Translation(V((0, 0, .088))), 'glass', c=0); h.box((.60, .035, .24), F @ Matrix.Translation(V((0, .36, .0))), c=.006 if hi else 0); hi and h.tube([p for p in ov(.95, 1.03)], .020, 6, closed=True)
        h.tube([V((q*1.15, 2.95, .95)), V((q*1.35, 3.55, 1.10)), V((q*.95, 3.55, 1.10)), V((q*.75, 2.95, .95))], .022, kk, 'rail')
    for x in GX:
        for e in (-1, 1): P = [A.face(x+e*.50, 2.10), A.face(x+e*.50, 2.10)+A.nf*.26, A.top(x+e*.50, A.topp[0]-.10)+Z*.24+Y*.10, A.top(x+e*.50, A.topp[0]-.55)+Z*.20, A.top(x+e*.50, A.topp[0]-.62)]; h.tube(P, .020, kk, 'rail')
    return W_
