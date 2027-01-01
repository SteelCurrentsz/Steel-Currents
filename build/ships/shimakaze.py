"""Steel Currents: Naval Battles. The destroyer Shimakaze, one ship of her class, as she was at Leyte in October 1944: six
12.7 cm in three twins, three shielded banks of five 61 cm tubes on her centreline, three triple 25 mm and ten singles, thirty-nine
knots.

She was the Yūgumo's elder by a few months and a tenth larger every way, off the same drawing office's boards, so her hull, what
is fitted along her decks and her funnels are the Yukikaze's (yukikaze.py) drawn up to her size and moved to where hers stood.
Her bridge with the comb of vanes under its windows, her forecastle deck carried aft over openings in her side, her long after
house, her lamp tower between the after banks, her platforms and her masts are her own (dd_fine.py), measured off pictures of a
detailed model of her. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, types

import dd_fine as dd
from dd_fine import *
from ise import run_

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yukikaze.py'); _y = open(_p).read()
def _r(a, b, n=1):
    global _y; assert _y.count(a) == n, (_y.count(a), a); _y = _y.replace(a, b)
KX, KY, KZ = 11.2/10.8, 4.14/3.76, 129.5/118.5                                            # what a place on the Yukikaze is multiplied by to stand on her
FWD = -1.5                                                                               # her fore funnel, against the Yukikaze's (in the Yukikaze's metres)
TZ = (6.3, -9.9, -22.9); ZT1, ZT2, ZT3 = 40.5, -34.9, -43.4
_r("Z1, Z3, T1, T2 = 41.4, -35.0, 7.5, -10.7", f"Z1, Z3, T1, T2, T3 = {ZT1/KZ:.3f}, {ZT3/KZ:.3f}, {TZ[0]/KZ:.3f}, {TZ[1]/KZ:.3f}, {TZ[2]/KZ:.3f}"); _r("for z in (T1, T2): v = U(0, z)", "for z in (T1, T2, T3): v = U(0, z)")
_r("(2.3, 21.6), (2.05, ZB)]", f"(2.3, 21.6), (2.3, 23.0), (2.05, ZB+{-FWD})]"); _r("mirror(HA_[:-1]+[(2.05, ZB-.02)])", f"mirror(HA_[:-1]+[(2.05, ZB+{-FWD}-.02)])")
_r("reload_locker(A, s*3.45, U(3.4, 17.3)-.02, 17.35, 8.9, s); torpedo_gantry(A, s, 1.35, 4.35, U(4.3, 12.2)-.02, 7.0, 12.15, 6.6); A.beam((s*1.3, 6.55, 12.2), (s*1.15, 6.3, 14.9), .3, .06, 'grey')", "pass")
_i = _y.index("    # the platform for the pair of triples, on posts"); _j = _y.index("    sight95(A, 0, PL, 4.4, 0)"); _y = _y[:_i]+_y[_j+len("    sight95(A, 0, PL, 4.4, 0)"):]
_r("AG1 = [(3.35, 36.1, .5), (3.75, 33.1, .8), (4.1, 28.6, 1.3), (4.4, -14.6, 1.6), (4.45, -28.6, 1.8), (4.05, -39.9, 2.0), (3.05, -48.0, 2.4)]", "AG1 = [(3.75, 31.3, .6), (3.95, 29.2, .9), (0, 0, 0), (4.45, -28.4, 1.6), (4.3, -32.6, 1.8), (2.85, -48.0, 2.4)]"); _r("AG1[:3]", "AG1[:2]")
_r("(36.2, 2.0, .28, .85)", "(41.9, 2.7, .28, .8)"); _r("U(1.3, 34.2), 38.0-.4", "U(1.3, 42.4), 42.4"); _r("(39.2, 3.4, .22, .7)", "(39.6, 3.7, .22, .7)"); _r("hatch(F, sg*3.5, U(3.5, 35.0), 35.0, .72, 1.0)", "hatch(F, sg*3.5, U(3.5, 34.6), 34.6, .72, 1.0)")
_r("for z, w, l in ((-39.6, .75, 1.0), (-42.6, .75, 1.0)", "for z, w, l in ((-44.0, .7, .9),"[:-1]); _r("(2.6, -39.0, .24, .75), (1.4, -41.4, .22, .7), (3.6, -37.0, .22, .7)", "(3.6, -41.6, .22, .6)"); _i = _y.index("        F.tube([(s*1.4, U(1.4, -43.6), -43.4)"); _j = _y.index("\n", _i); _y = _y[:_i]+_y[_j+1:]
_r("us.paravane(F, s*3.0, U(3, -43.4)+.32, -42.6, pi)", "pass"); _r("hosereel(F, s*2.3, U(2.3, -40.6), -40.5, s*pi/2, .3, .46)", "hosereel(F, s*3.3, U(3.3, -36.2), -36.2, s*pi/2, .3, .46)"); _r("charge_rack(F, s*2.0, U(2.0, -45.2)-.01, -45.2, 5, pi/2); ", "")
_r("((16.2, 7.5, True), (-4.2, 7.0, False))", "((13.9, 6.9, False),)"); _r("K_.lines(F, fr(-31.0), fr(-56.0), 1.35, h=.95)", "K_.lines(F, fr(-26.0), fr(-56.0), 1.35, h=.95)")
_r("for z in (30.6, 39, 47, 15, 4, -6, -18, -29, -38, -47):", "for z in (30.6, 39, 47, 15, 4, -6, -18, -29, -38, -47):")
Y = types.ModuleType('yukikaze_for_shimakaze'); Y.__file__ = _p; exec(compile(_y, _p, 'exec'), Y.__dict__)
globals().update({k: v for k, v in Y.__dict__.items() if not k.startswith('__')})
from dd_fine import tower, stage, tripod, bowtie, cutter, ready_box, walled, vent, tubes5
from matsu import raft
from kriegsmarine import valve
UY, MYY, FCY, MEY, LY = Y.U, Y.MY, Y.FC, Y.ME, Y.L
U = lambda x, z: UY(x/KX, z/KZ)*KY; ME = lambda z: MEY(z/KZ)*KX; MY = lambda z: MYY(z/KZ)*KY; FC = lambda z: FCY(z/KZ)*KY; ZB = Y.ZB*KZ; half = lambda z, v: LY.half(z/KZ, v/KY)*KX

def moved(out, f, makers):
    """What `makers` make, every point of it put through f."""
    A = []; back = lambda V: [f(*v) for v in V] if V and isinstance(V[0], (tuple, list)) else f(*V) if V and len(V) == 3 and isinstance(V, tuple) else V
    for m in makers: m(A)
    for p in A: p.V = [f(*v) for v in p.V]; p.stack = [Matrix.Identity(4)]; p.rec = [(r[0], *[back(q) if isinstance(q, (list, tuple)) else q for q in r[1:]]) for r in p.rec]
    out += A
def by(dz, *m, dy=0): return lambda out: moved(out, lambda x, y, z: (x*KX, y*KY+dy, (z+dz)*KZ), m)

KINDS = dict(Y.KINDS); KINDS['tt5j'] = (tubes5, 5)
ZT, FL, RF = 27.0, 9.75, 11.8                                                             # the middle of her bridge, its floor, its roof
SPEC = dict(foot=[(1.7, -3.5), (2.02, -3.1), (2.1, 0), (2.02, 1.9), (1.45, 3.15), (0, 3.5)], head=[(1.75, -3.5), (2.1, -3.1), (2.18, 0), (2.12, 1.95), (1.55, 3.05), (0, 3.4)], glass=[(2.22, -.1), (2.26, 1.45), (2.02, 2.4), (1.32, 3.12), (.5, 3.38)],
            wing=[(1.5, -7.9), (2.5, -7.6), (2.86, -4.6), (2.92, -.1), (2.6, .6), (2.24, .9)], FL=FL, RF=RF, SILL=10.9, h=.7, comb=1.35, roof=[(0, -2.6), (1.4, -2.5), (2.28, -1.4), (2.34, 1.5), (2.08, 2.5), (1.36, 3.25), (0, 3.5)], DZ=-2.3, DY=13.25, stair=True)
SY = 7.85                                                                                # the stage before her bridge
P1 = (-3.75, 7.2, 3.1)                                                                    # the platform abaft her after funnel
HR = 5.6                                                                                 # her after house's roof
A3 = [(0, SY+.03, 32.95, 0), (P1[2], P1[1]+.03, P1[0], 1.6)]
SEATS = [('t127c', 'Turret_1', 0, U(0, ZT1)+.29, ZT1, 0), ('t127c', 'Turret_2', 0, HR+.32, ZT2, pi), ('t127c', 'Turret_3', 0, U(0, ZT3)+.33, ZT3, pi)]+[('tt5j', f'Tubes_{i+1}', 0, U(0, z)+.24*KY, z, 0) for i, z in enumerate(TZ)]+[('aa25t', 'Triple25_F', 0, A3[0][1], A3[0][2], 0)]
AG = [(x*KX, z*KZ, a) for x, z, a in AG1 if x]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A3[1:]): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, z, a) in enumerate(AG): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, U(x, z)+.02, z, sg*a))
SHEET = {'main': ['t127c'], 'names': ['No.1', 'No.2', 'No.3'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Three 25 mm triples: one on the stage before her bridge and a pair on the platform abaft', 'her after funnel.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And ten singles, five a side along her weather decks.'])]}
FIT = dict(seed=79, dense=1.25, bridges=('Bridge',))
VIEWS = {**Y.VIEWS, 'brk': ((13, 9.5, 14), (3.5, 5, 22.5), 40), 'port': ((165, 9, 0), (0, 7, 0), 46), 'top': ((0, 175, 0), (0, 0, .01), 43), 'bridge': ((-17, 17, 48), (0, 9.0, 27), 38), 'bridgeaft': ((14, 16, 9), (0, 9.6, 22), 46), 'front': ((3, 9.5, 58), (0, 9.4, 28), 26), 'waistp': ((22, 15, 16), (0, 5, 2), 46), 'mid': ((-24, 14, -10), (0, 5, -14), 50), 'ahouse': ((17, 12, -50), (0, 5, -34), 44), 'stern': ((-13, 13, -75), (0, 3, -52), 44), 'side': ((30, 8, 30), (0, 6, 25), 34), 'under': ((-24, -9, -80), (0, -2, -54), 34)}
LAMPS = []


def bridge_(out): dd.LAMPS.clear(); tower(out, U, ZT, SPEC); LAMPS.extend(dd.LAMPS); stage(out, U, A3[0][2], SY, 1.95, (2.15, 1.75))
def mast_(out): tripod(out, U, 19.6, 18.2, (1.4, 2.4), FL-.02, 24.0, ((15.0, 1.2), (18.3, .85)), ((17.2, 3.9), (22.0, 1.8)), dy=FL)
def post(out):
    """The posts under the after end of her wings and the foot of her foremast."""
    A = P('Mast_Foot'); out.append(A); v = H1T*KY
    for s in (1, -1): x, z = 1.35, 19.75; A.tube([(s*x, v, z), (s*x, FL-.1, z)], .12, 12, 'grey'); A.lathe([(.28, 0), (.28, .05), (.15, .16)], s*x, v, z, 'y', 14, 'grey'); A.rod((s*x, v+.2, z), (s*1.5, FL-.2, 23.0), .05, 7, 'grey'); A.rod((s*x, v+.2, z), (-s*x, FL-.3, z), .035, 6, 'grey'); A.box(.9, .7, .8, s*1.4, v+.75, 21.3, .04, 'grey'); [A.rod((s*1.4+a, v, 21.3+b), (s*1.4+a, v+.42, 21.3+b), .025, 5, 'grey') for a in (-.35, .35) for b in (-.3, .3)]
    A.beam((-1.4, FL-.2, 19.75), (1.4, FL-.2, 19.75), .1, .24, 'grey'); A.tube([(0, v, 19.6), (0, FL, 19.6)], .15, 14, 'grey')


def break2(out):
    """Where her forecastle ends: her sides and her deck go on aft of the bulkhead over the walk below, a long opening cut through either side, as she alone was built."""
    A = P('Break'); A.crease = 32; out.append(A); z = ZB; w0, w1 = half(z, MY(z)), half(z, FC(z)); top = [(w1*(1-k/6), U(w1*(1-k/6), z+.01), z) for k in range(13)]; ZE = z-3.9; y = FC(z)
    A.add([(-w0, MY(z)-.03, z), (w0, MY(z)-.03, z)]+top, [tuple(range(15))[::-1]], 'grey')
    with A.at(T(0, 0, 0)):
        for s in (1, -1):
            with A.at(T(s*3.5, U(3.3, z-.3)+.06, z) @ RY(pi)): A.door(0, 0, 0, 'z+', .7, 1.62)
            hosecoil(A, s*4.4, 4.7, z-.03, pi)
            xs = [lerp(z+.05, ZE, i/10) for i in range(11)]; e = [(ME(q)+.0 if q < z else half(z, FC(z)), q) for q in xs]; inn = 2.42; o = [(inn, ZE), (e[-1][0]-.6, ZE), (e[-1][0], ZE+.7)]+e[::-1][2:]+[(inn, z+.05)]; u = S_(o, s); A.prism(u, y-.1, y-.002, 'grey', top=False); A.prism(u, y-.002, y+.002, 'lino', bottom=False); A.tube([(a, y-.05, b) for a, b in u[:-1]] if s > 0 else [(a, y-.05, b) for a, b in u[1:]], .05, 6, 'grey')
            # her side carried on up to it, the opening's edge rolled
            n = 26; zz = [lerp(z+.04, ZE+.55, i/n) for i in range(n+1)]; hx = lambda q, v: s*(half(min(q, z-.02), min(v, MY(z-.1)-.02))+.0) if v < MY(z)-.05 else s*lerp(half(z-.05, MY(z-.05)), ME(z-.05), 1.0); lo = lambda q: MY(q)-.03; h0, h1 = MY(z)+.42, y-.55; z0, z1 = z-.55, ZE+1.0
            def two(V, F):                                                                    # plate seen from both sides: its two faces a finger apart, wound to look outward and inboard
                (a, b, c) = (Vector(V[k]) for k in F[0][:3]); F = F if (b-a).cross(c-a).x*s > 0 else [f[::-1] for f in F]; A.add(V, F, 'grey'); A.add([(x-s*.03, v, q) for x, v, q in V], [f[::-1] for f in F], 'grey')
            def strip(ya, yb, q0, q1, m=12):
                Z = [lerp(q0, q1, i/m) for i in range(m+1)]; two([(s*(ME(min(q, z-.05))), ya(q) if callable(ya) else ya, q) for q in Z]+[(s*(ME(min(q, z-.05))), yb, q) for q in Z], [(i, i+1, m+2+i, m+1+i) for i in range(m)])
            strip(lo, h0, z+.02, ZE+.55); strip(h1, y-.02, z+.02, ZE+.2); strip(h0-.01, h1+.01, z+.02, z0, 3); strip(h0-.01, h1+.01, z1, ZE+.55, 2)
            xq = lambda q: s*(ME(min(q, z-.05))+.02); r_ = .42; cor = lambda cz, cy, a: [(cz+r_*math.cos(t), cy+r_*math.sin(t)) for t in [a+pi/2*k/6 for k in range(7)]]; P_ = cor(z0-r_, h1-r_, 0)+cor(z1+r_, h1-r_, pi/2)+cor(z1+r_, h0+r_, pi)+cor(z0-r_, h0+r_, 1.5*pi); A.tube([(xq(a), b, a) for a, b in P_], .05, 7, 'grey', closed=True)
            for k, (cz, cy) in enumerate(((z0, h1), (z1, h1), (z1, h0), (z0, h0))):              # the plate left in the four rounded corners
                V = [(xq(a), b, a) for a, b in [(cz, cy)]+P_[7*k:7*k+7]]; two(V, [(0, m, m+1) for m in range(1, 7)])
            # abaft the opening her side comes down to the weather deck in one hollow sweep
            Q = [(ZE+.2-.35*t-2.6*t**3.2, lerp(y-.08, lo(ZE-2.4)+.12, 1-(1-t)**1.55)) for t in [k/14 for k in range(15)]]; V = [(xq(a), b, a) for a, b in Q]+[(xq(max(a, ZE+.55)), b, ZE+.55) for a, b in Q]+[(xq(a), lo(a), a) for a, b in Q]
            a, b = Q[0]; two([(xq(a), b, a), (xq(ZE+.55), b, ZE+.55), (xq(ZE+.55), lo(ZE+.55), ZE+.55)], [(0, 1, 2)]); W_ = [(xq(a), lo(a), a) for a in [lerp(ZE+.55, Q[-1][0], k/14) for k in range(15)]]; two(V[:15]+W_, [(m, m+1, m+16, m+15) for m in range(14)]); A.tube(V[:15], .045, 7, 'grey')
            [A.tube([(xq(z0-.05)*.997, h0+v, z0-.05), (xq(z1+.1)*.997, h0+v, z1+.1)], .016, 5, 'rail') for v in (.3, .6)]; [A.beam((xq(a)*.99, lo(a), a), (xq(a)*.99, h0, a), .05, .1, 'grey') for a in (lerp(z0, z1, .33), lerp(z0, z1, .66))]
            [A.tube([(s*(ME(a)-1.5), U(ME(a)-1.5, a), a), (s*(ME(a)-1.5), y-.1, a)], .07, 9, 'grey') for a in (ZE+.4,)]; A.stairs((s*3.05, U(3, ZE-1.3), ZE-1.7), (s*3.05, y, ZE+.05), .62)
            l = S_([(ME(a)-.12, a) for a in (z-.3, z-1.5, ZE+.8)]+[(ME(ZE)-.65, ZE+.12)], s); lines_on(A, l, y, h=.95, every=1.1); lines_on(A, S_([(3.4, ZE+.1), (ME(ZE)-.7, ZE+.1)], s), y, h=.95, every=1.0)


def boats_(out):
    A = P('Cutters'); out.append(A)
    for s in (1, -1): cutter(out, A, s, 4.25, 26.9, 7.2, U, 1.35)
def platforms(out):
    bowtie(out, U, P1[0], P1[1], P1[2], 'Platform_1', 1.9, (1.6, 1.75), legs='posts')
    A = P('Platform_House'); A.crease = 32; out.append(A); walled(A, [(1.0, -4.95), (1.35, -4.55), (1.35, -2.4), (1.1, -2.0)], U, P1[1]-.12, ((5.2, (1.4, 2.4)),), (1.0,), louv=((2.3, 6.3, .9, .7),), lip_=False)
def lamp_(out):
    by(-10.35, Y.lamp_tower)(out); A = P('Lamp_Tower_Vents'); A.crease = 30; out.append(A)
    for s in (1, -1): vent(A, s*1.75, U(1.7, -16.1), -16.0, s*1.05, .8, 2.7); vent(A, s*1.5, U(1.5, -18.0), -17.3, s*2.3, .6, 2.0)


def after_house(out):
    """Her after house, a long one with her second twin on its after end: its fans' trunk by the mainmast, vents, the reels and davits along its sides."""
    A = P('After_House'); A.crease = 32; out.append(A); o = [(1.0, -37.9), (1.8, -37.2), (2.15, -35.4), (2.15, -29.6), (1.6, -28.4), (.9, -27.9)]
    walled(A, o, U, HR, ((4.95, (1.6, 3.6, 4.6, 6.6, 8.8, 10.6)),), (2.6, 7.7), louv=((5.6, 4.7, .6, .5),)); v0 = HR; A.lathe([(1.86, v0-.02), (1.86, v0+.26), (1.8, v0+.32), (0, v0+.32)], 0, 0, ZT2, 'y', 60, 'grey'); A.ring(1.88, .03, 0, v0+.04, ZT2, 'y', 60, 5, 'grey')
    with A.at(T(0, U(0, -37.9)+.08, -37.92) @ RY(pi)): A.door(-.4, 0, 0, 'z+', .62, 1.5); A.port(.5, 1.4, 0, 'z+', .14)
    q = [(.65, -30.1), (.8, -29.9), (.8, -28.8), (.65, -28.6)]; walled(A, q, HR, HR+2.0, (), (), every=.6, lip_=False)
    for s in (1, -1):
        with A.at(T(s*.81, HR+1.2, -29.35) @ RY(s*pi/2)): dd.fn.louvre(A, .8, .9)
        lines_on(A, S_([(2.05, -32.6), (2.05, -29.7), (1.5, -28.5)], s), HR, h=.92, every=1.1); mushroom(A, s*1.6, HR, -30.9, .22, .7); A.locker(s*1.5, HR, -32.0, .8, .5, .4, s*pi/2, 'grey'); raft(A, s*2.24, U(2.2, -33)+.5, -33.1, s*pi/2, 1.7, 1.2)
        x, z, _ = AG[3]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-1.2), U(x-1, z)-.01, z-1.2, .7, .55, .4, s*pi/2); mushroom(A, s*3.2, U(3.2, -30.6), -30.6, .24, .75); mushroom(A, s*3.0, U(3.0, -39.4), -39.4, .22, .7); hosereel(A, s*3.4, U(3.4, -28.0), -28.0, s*pi/2, .3, .46); valve(A, s*2.5, U(2.5, -36.0)+.5, -36.0, 0, .1, .08, .5)
    # a round tub at its fore end for her after conning place
    z = -28.6; A.lathe([(.4, HR-.02), (.4, HR+.4), (.85, HR+.85), (.9, HR+.9), (0, HR+.9)], 0, 0, z+1.1, 'y', 32, 'grey') if False else None


def rigging_(out):
    w = P('Rigging'); out.append(w); pz = 19.3; mz = (-19.5-7.3)*KZ
    def aerial(A, B, sag=.5, n=12, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .009, 4, 'rail')
        for t in ins:
            for d in (-.012, 0, .012): c = pt(t+d); w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], c[0], c[1], c[2], 'z', 7, 'dark')
    yy = 12.9*KY; tt = 16.2*KY
    for s in (1, -1):
        aerial((s*3.6, 17.2, pz+.1), (s*2.4, yy, mz)); aerial((s*1.6, 22.0, pz), (s*1.1, yy+.05, mz), .7); [w.rod((s*3.9*t, 17.1, pz+.1), (s*(1.6+1.0*t), FL+1.08, 19.9+1.4*t), .008, 3, 'rail') for t in (.45, .6, .75, .9)]
        w.rod((s*.08, 20.4, pz), (s*4.7, U(4.7, 14.2)+.05, 14.2), .011, 4, 'rail'); w.rod((s*.05, tt-.6, mz), (s*4.3, U(4.3, -33)+.02, -33.4), .011, 4, 'rail'); w.rod((s*.05, tt-.6, mz), (s*4.6, U(4.6, -24.6)+.02, -24.4), .011, 4, 'rail')
    a, b = (0, 23.8, pz-.1), (.25, FC(63.4)+4.4, 64.0); w.tube([(.25*t, lerp(a[1], b[1], t)-2.0*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail'); aerial((0, 23.6, pz-.1), (0, tt, mz-.1), .6); a, b = (0, tt, mz-.1), (.24, U(0, -63.4)+4.4, -65.1); w.tube([(.24*t, lerp(a[1], b[1], t)-1.6*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail')


PARTS = [by(0, Y.underwater, Y.on_side, Y.forecastle), break2, bridge_, mast_, post, by(FWD, Y.fore_house), by(0, Y.funnels, Y.waist), platforms, lamp_, after_house, by(-7.3, Y.mainmast), by(0, Y.boats, Y.quarterdeck), boats_, rigging_]


def build():
    out = []; LAMPS.clear(); Y.LAMPS.clear()
    def hull(o): H = P('Hull'); top, low, dk = LY.shell(H, STATIONS, STERN, rows=30); H.crease = 40; o.append(H); dk(top, lambda z: 'lino' if Y.ZB < z < 44.6 else 'grey', 12); dk(low, lambda z: 'lino' if -42.6 < z < Y.ZB else 'grey')
    by(0, hull)(out)
    for f in PARTS: f(out)
    LAMPS.extend((k, x*KX, y*KY, (z-10.35)*KZ, *r) for k, x, y, z, *r in Y.LAMPS); return out, stand(out, SEATS, KINDS, crease_by={'t127c': 34, 'tt5j': 34})
