"""Steel Currents: Naval Battles. The destroyer Yūgumo, name ship of the last class of the Navy's fleet destroyers, as her class
was in 1944: six 12.7 cm in three twins, two shielded banks of four 61 cm tubes with their spares beside them, seven triple 25 mm
and ten singles, her surface set on her foremast.

She was a Kagerō half a metre longer with a new bridge that spreads as it rises against the wind, so her hull, her funnels, her
decks and what stands along them are read out of yukikaze.py, moved to where hers stood; her bridge, her tripod, her platforms
and her boats' cradles are her own (dd_fine.py), measured off pictures of a detailed model of her. Metres: x to port, z ahead of
her middle, y over her waterline."""
import os, types

import dd_fine as dd
from dd_fine import *
from ise import run_

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yukikaze.py'); _y = open(_p).read()
def _r(a, b, n=1):
    global _y; assert _y.count(a) == n, (_y.count(a), a); _y = _y.replace(a, b)
FWD, MID = -2.25, -2.0                                                                    # how far aft of the Yukikaze's her fore funnel and her after one stand
_r("Z1, Z3, T1, T2 = 41.4, -35.0, 7.5, -10.7", "Z1, Z3, T1, T2 = 40.1, -36.0, 5.35, -12.0")
_r("(2.3, 21.6), (2.05, ZB)]", f"(2.3, 21.6), (2.3, 23.3), (2.05, ZB+{-FWD})]"); _r("mirror(HA_[:-1]+[(2.05, ZB-.02)])", f"mirror(HA_[:-1]+[(2.05, ZB+{-FWD}-.02)])")
_r("HC = [(1.55, -31.6), (1.85, -31.2), (1.85, -17.2)", "HC = [(1.2, -32.25), (1.9, -31.4), (1.9, -17.2)"); _r("A.push(T(0, U(0, -31.6)+.1, -31.6) @ RY(pi)); A.door(-.7,", "A.push(T(0, U(0, -31.6)+.1, -32.27) @ RY(pi)); A.door(-.5,"); _r("A.port(.4, 1.3, 0, 'z+', .14); A.port(1.0, 1.3, 0, 'z+', .14); A.pop()\n    q = [(1.6, -30.4)", "A.port(.4, 1.3, 0, 'z+', .14); A.pop()\n    q = [(1.6, -30.4)")
_i = _y.index("    q = [(1.6, -30.4), (2.5, -30.2)"); _j = _y.index("        reload_locker(A, s*3.35, U(3.3, -20.7)"); _y = _y[:_i]+"    for s in (1, -1):\n"+_y[_j:]
_r("sight95(A, 0, H3T, -23.6, pi)", "v0 = H3T; A.lathe([(1.86, v0-.02), (1.86, v0+.26), (1.8, v0+.32), (0, v0+.32)], 0, 0, -30.3, 'y', 60, 'grey'); A.ring(1.88, .03, 0, v0+.04, -30.3, 'y', 60, 5, 'grey')"); _r("AG1[:3]", "AG1[:2]")
_r("(1.75, -22.3), (1.75, -17.3)", "(1.8, -27.6), (1.8, -17.3)"); _r("for z in (-26.4, -30.4): mushroom(A, s*2.9", "for z in (-26.0,): mushroom(A, s*2.9")
_r("AG1 = [(3.35, 36.1, .5), (3.75, 33.1, .8), (4.1, 28.6, 1.3), (4.4, -14.6, 1.6), (4.45, -28.6, 1.8), (4.05, -39.9, 2.0), (3.05, -48.0, 2.4)]", "AG1 = [(3.35, 35.4, .5), (3.75, 32.6, .8), (0, 0, 0), (4.4, -16.6, 1.6), (4.45, -29.6, 1.8), (4.05, -39.9, 2.0)]")
Y = types.ModuleType('yukikaze_for_yugumo'); Y.__file__ = _p; exec(compile(_y, _p, 'exec'), Y.__dict__)
globals().update({k: v for k, v in Y.__dict__.items() if not k.startswith('__')})
from dd_fine import tower, stage, tripod, bowtie, cutter, ready_box
KZ = 119.15/118.5                                                                         # her half metre, taken along the whole of her

def moved(out, f, makers):
    """What `makers` make, every point of it put through f."""
    A = []; back = lambda V: [f(*v) for v in V] if V and isinstance(V[0], (tuple, list)) else f(*V) if V and len(V) == 3 and isinstance(V, tuple) else V
    for m in makers: m(A)
    for p in A: p.V = [f(*v) for v in p.V]; p.stack = [Matrix.Identity(4)]; p.rec = [(r[0], *[back(q) if isinstance(q, (list, tuple)) else q for q in r[1:]]) for r in p.rec]
    out += A

ZT, FL, RF = 26.1, 9.2, 11.15                                                             # the middle of her bridge, its floor, its roof
SPEC = dict(foot=[(1.5, -3.0), (1.85, -2.6), (1.92, 0), (1.85, 1.9), (1.3, 3.05), (0, 3.4)], head=[(1.7, -3.0), (2.05, -2.6), (2.12, 0), (2.08, 2.0), (1.5, 3.2), (0, 3.6)], glass=[(2.16, .3), (2.2, 1.7), (1.95, 2.75), (1.25, 3.5), (.45, 3.78)],
            wing=[(1.5, -6.1), (2.72, -5.7), (2.78, .3), (2.5, 1.0), (2.18, 1.3)], FL=FL, RF=RF, SILL=10.28, h=.7, roof=[(0, -2.9), (1.3, -2.8), (2.2, -1.4), (2.28, 1.8), (1.98, 2.85), (1.28, 3.62), (0, 3.9)], DZ=-1.6, DY=12.35, stair=True)
SY = 7.42                                                                                # the stage before her bridge
P1 = (10.3, 7.35, 2.9)                                                                    # the platform abaft her fore funnel: where along her, how high, how far out its guns
A3 = [(0, SY+.03, 31.85, 0), (P1[2], P1[1]+.03, P1[0], 1.6), (2.8, PL+.03, 3.45+MID, 1.4), (2.35, None, -48.5, 2.5)]
SEATS = [('t127c', 'Turret_1', 0, U(0, Z1)+.26, Z1, 0), ('t127c', 'Turret_2', 0, H3T+.32, -30.3, pi), ('t127c', 'Turret_3', 0, U(0, Z3)+.3, Z3, pi), ('tt4j', 'Tubes_1', 0, U(0, T1)+.24, T1, 0), ('tt4j', 'Tubes_2', 0, U(0, T2)+.24, T2, pi), ('aa25t', 'Triple25_F', 0, A3[0][1], A3[0][2], 0)]
AG = [a for a in AG1 if a[0]]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A3[1:]): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, v if v else U(x, z)+.08, z, sg*a))
    for i, (x, z, a) in enumerate(AG): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, U(x, z)+.02, z, sg*a))
SEATS = [(k, n, x, y, z*KZ, a) for k, n, x, y, z, a in SEATS]
SHEET = {'main': ['t127c'], 'names': ['No.1', 'No.2', 'No.3'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Seven 25 mm triples: one on the stage before her bridge, a pair on the platform abaft her fore', 'funnel, a pair ahead of her after one and a pair on her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And ten singles, five a side along her weather decks.'])]}
FIT = dict(seed=78, dense=1.25, bridges=('Bridge',))
VIEWS = {**Y.VIEWS, 'bridge': ((-16, 16, 46), (0, 8.6, 26), 38), 'bridgeaft': ((13, 15, 9), (0, 9.4, 22), 46), 'front': ((2, 9, 56), (0, 9, 27), 26), 'waistp': ((22, 15, 20), (0, 5, 6), 46), 'mid': ((-24, 14, 2), (0, 5, -4), 50), 'ahouse': ((17, 11, -42), (0, 5, -28), 44)}
LAMPS = []


def bridge_(out): dd.LAMPS.clear(); tower(out, U, ZT, SPEC); LAMPS.extend(dd.LAMPS); stage(out, U, A3[0][2], SY, 1.75)
def mast_(out): tripod(out, U, 20.05, 17.4, (1.35, 2.35), FL-.02, 22.6, ((14.2, 1.15), (17.5, .8)), ((16.4, 3.7), (20.9, 1.7)), dy=FL)
def post(out):
    """What carries the after end of her wings and the foot of her foremast: two posts and a girder from the house over her boiler room's fans."""
    A = P('Mast_Foot'); out.append(A)
    for s in (1, -1): x, z = 1.25, 20.15; v = H1T; A.tube([(s*x, v, z), (s*x, FL-.1, z)], .12, 12, 'grey'); A.lathe([(.28, 0), (.28, .05), (.15, .16)], s*x, v, z, 'y', 14, 'grey'); A.rod((s*x, v+.2, z), (s*1.3, FL-.2, 22.7), .05, 7, 'grey'); A.rod((s*x, v+.2, z), (-s*x, FL-.3, z), .035, 6, 'grey')
    A.beam((-1.3, FL-.2, 20.15), (1.3, FL-.2, 20.15), .1, .24, 'grey'); A.tube([(0, H1T, 20.05), (0, FL, 20.05)], .15, 14, 'grey')
    us.paravane(A, 2.6, U(2.6, 34.4)+.32, 35.6, 0) if False else None
def boats_(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1): cutter(out, A, s, 4.05, 27.0, 6.9, U, 1.35); cutter(out, A, s, 4.35, -4.6, 7.0, U, 1.5, power=s > 0)
def platforms(out): bowtie(out, U, P1[0], P1[1], P1[2], 'Platform_1', 1.95, (1.3, .95))
def quarter_tubs(out):
    A = P('Quarter_Seats'); out.append(A)
    for s in (1, -1): x, _, z, _ = A3[3]; v = U(x, z); A.lathe([(1.05, -.12), (1.05, .06), (.96, .09), (0, .09)], s*x, v, z, 'y', 32, 'grey'); ready_box(A, s*(x-1.4), v, z-1.3, .7, .5, .4, s*pi/2)
def rigging_(out):
    w = P('Rigging'); out.append(w); pz = 19.7
    def aerial(A, B, sag=.5, n=12, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .009, 4, 'rail')
        for t in ins:
            for d in (-.012, 0, .012): c = pt(t+d); w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*3.4, 16.4, pz+.15), (s*2.3, 12.9, -19.5)); aerial((s*1.5, 20.9, pz), (s*1.1, 12.95, -19.5), .7); [w.rod((s*3.7*t, 16.3, pz+.15), (s*(1.6+.9*t), FL+1.08, 20.4+1.2*t), .008, 3, 'rail') for t in (.45, .6, .75, .9)]
        w.rod((s*.08, 19.4, pz), (s*4.4, U(4.4, 16)+.05, 14.6), .011, 4, 'rail'); w.rod((s*.05, 15.6, -19.55), (s*4.2, U(4.2, -25.4), -25.4), .011, 4, 'rail'); w.rod((s*.05, 15.6, -19.55), (s*4.4, U(4.3, -15.2), -14.4), .011, 4, 'rail')
        for (fz, fl, fw, yt, rk), dz in ((FA, FWD), (FB, MID)):
            for d, e in ((1, 3.4), (-1, 4.0)): v = yt-2.0; w.rod((s*fw*.9, v, fz+dz-(v-H1T)*rk+d*fl*.5), (s*4.4, U(4.4, fz)+.02, fz+dz+d*e), .011, 4, 'rail')
    a, b = (0, 22.4, pz-.1), (.24, FC(58)+4.0, 58.6); w.tube([(.24*t, lerp(a[1], b[1], t)-2.0*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail'); aerial((0, 22.2, pz-.1), (0, 16.2, -19.6), .6); a, b = (0, 16.2, -19.6), (.24, U(0, -58)+4.0, -59.6); w.tube([(.24*t, lerp(a[1], b[1], t)-1.6*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail')

def by(dz, *m): return lambda out: moved(out, lambda x, y, z: (x, y, z+dz), m)
PARTS = [Y.underwater, Y.on_side, Y.break_, Y.forecastle, bridge_, mast_, post, by(FWD, Y.fore_house), by(MID, Y.funnels, Y.lamp_tower), Y.waist, platforms, Y.after_house, Y.mainmast, boats_, Y.quarterdeck, quarter_tubs, rigging_]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'lino' if ZB < z < 44.6 else 'grey', 12); dk(low, lambda z: 'lino' if -42.6 < z < ZB else 'grey'); LAMPS.clear(); Y.LAMPS.clear()
    for f in PARTS: f(out)
    LAMPS.extend((k, x, y, z+MID, *r) for k, x, y, z, *r in Y.LAMPS); LAMPS[:] = [(k, x, y, z*KZ, *r) for k, x, y, z, *r in LAMPS]; A = out[:]; out.clear(); f = lambda x, y, z: (x, y, z*KZ); moved(out, f, [lambda o: o.extend(A)])
    return out, stand(out, SEATS, KINDS, crease_by={'t127c': 34, 'tt4j': 34})
