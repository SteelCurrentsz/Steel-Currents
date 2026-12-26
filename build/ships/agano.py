"""Steel Currents: Naval Battles. The light cruiser Agano, first of four built to lead the destroyer flotillas, as her class was
in 1944: six 15.2 cm in three twins, two twin 7.6 cm high-angle on shelves abreast her bridge, two quadruple banks of 61 cm tubes
on her centreline under and abaft her aircraft deck, ten triple 25 mm and eighteen singles, one catapult.

Where things stand along her, and how high, is measured off pictures of a detailed model of her and the photographs of her at
Sasebo in October 1942. Her weather decks and the fittings of her sides are the Ōyodo's (oyodo.py), of the same drawing office,
brought in to her size; her funnel, trunked as the Ōyodo's was, is too. Her bridge is agano_bridge.py. Metres: x to port, z ahead
of her middle, y over her waterline."""
import os, sys, types

import agano_lines as AL
from agano_lines import KZ, KX, under as uw
import aki_bridge as ak, agano_bridge as gb, mutsu_bridge as mb, yumihari as yu, fine as fn
from mutsu_bridge import *
from kongo_bridge import seamed
from ise import run_, seabee
from ijn import director94, horn22, charge_rack
import ijn as jn

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oyodo.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r("SX, SZ, SR, SF = 5.9, (13.0, -9.4), 3.66, 5.75", f"SX, SZ, SR, SF = 5.9, ({18.2/KZ:.2f}, {18.2/KZ:.2f}), 3.66, 5.75")
_r("((-94.8, SZ[1]-3.3), (SZ[1]+3.3, SZ[0]-3.3), (SZ[0]+3.3, 95.6))", "((-94.8, SZ[1]-3.3), (SZ[0]+3.3, 95.6))"); _r("(62.6, 2.2, .3, .9)", "(65.4, 3.4, .3, .9)"); _r("[F.tube([(e, d(e, q)+.005, q)" if False else "K_.lines(F, fr(94.6), fr(17.2), 1.6, h=1.0)", "K_.lines(F, fr(94.6), fr(24.2), 1.6, h=1.0)")
# her quarterdeck without the catapult that stood on the Ōyodo's
_i = _s.index("    # the catapult's column, the roller path round it"); _j = _s.index("    for sg in (1, -1):\n        for zz, w, r, hh in ((-46.0"); _s = _s[:_i]+_s[_j:]
_r("(-46.0, 5.0, .31, .92), (-55.0, 5.4, .3, .9), (-60.8, 3.6, .3, .9)", "(-55.0, 5.9, .3, .9)"); _r("(3.4, -52.0, .85, 1.2), (3.2, -56.4, .85, 1.2)", "(4.6, -52.0, .85, 1.2), (4.2, -65.4, .85, 1.2)"); _r("cowl(F, sg*4.3, U(4.3, -58.0), -58.2, pi, .26, 1.3)", "cowl(F, sg*3.4, U(3.4, -70.0), -70.2, pi, .24, 1.2)")
_r("range(11)]], .012, 4, 'brass') for e in ()" if False else "for e in (-5.4, -3.6, -1.8, 0, 1.8, 3.6, 5.4): F.tube(", "for e in (): F.tube(")
_O = _s; Q = types.ModuleType('oyodo_for_agano'); Q.__file__ = _p; exec(compile(_s, _p, 'exec'), Q.__dict__)
globals().update({k: v for k, v in Q.__dict__.items() if not k.startswith('__')})
from mutsu_bridge import *
U_O, hs_O = Q.U, Q.hs
L, STATIONS, STERN, F0, T0 = AL.L, AL.STATIONS, AL.STERN, AL.F0, AL.T0
K_ = type(Q.K_)(L, Q.CAM); MD, ME, CAM = K_.MD, K_.ME, Q.CAM; U = lambda x, z: U_O(x/KX, z/KZ); SH_ = L.sheer; hs = lambda z, v: L.half(z, min(v, SH_(z))); fr = lambda z: F0-z
def moved(out, f, makers, name=None):
    """What `makers` make, every point of it put through f."""
    A = []; back = lambda V: [f(*v) for v in V] if V and isinstance(V[0], (tuple, list)) else f(*V) if V and len(V) == 3 and isinstance(V, tuple) else V
    for m in makers: m(A)
    for p in A:
        p.V = [f(*v) for v in p.V]; p.stack = [Matrix.Identity(4)]
        p.rec = [(r[0], *[back(q) if isinstance(q, (list, tuple)) else q for q in r[1:]]) for r in p.rec]
    out += A
def oyodo_(*m): return lambda out: moved(out, lambda x, y, z: (x*KX, uw(y), z*KZ), m)

# ---- her guns ------------------------------------------------------------------------------------------------------------------------------------------
H15 = dict(ty=1.12, tz=.95, H=2.2, gx=.68, guns=(-.68, .68), port=.3, roller=2.3, foot=[(1.72, 2.72), (2.16, 2.3), (2.2, .2), (2.18, -2.0), (1.9, -3.72)], head=[(1.6, 1.42), (1.95, 1.1), (2.0, .1), (1.98, -2.0), (1.76, -3.62)],
           straps=((1, (.35, .75)), (2, (.3, .7)), (3, (.5,))), sight=(1, .3), cap=(1, .75), slit=(2, .3), rungs=(2, .7), grab=2, door=1.1, hood=(1.45, .55), vents=((-1.0, 1.5, .17), (-2.2, 1.45, .17), (-.2, .5, .14)), lid=-1.5,
           rail=[(1.85, .4), (1.88, -1.0), (1.86, -2.2), (1.66, -3.4)], butts=((.7, 1.8), (-.7, 1.85), (-2.0, 1.8), (-3.0, 1.7)), mid=.75, aa=(-2.0, -.5, 1.8), rf=(-3.45, -1.0, 2.6), cap2=-2.5,
           gun=[(0, .8), (.3, .8), (.3, 1.5), (.27, 1.58), (.27, 2.9), (.23, 3.0), (.22, 4.1), (.185, 4.2), (.15, 6.0), (.128, 7.35), (.128, 7.42), (.15, 7.52), (.15, 7.64), (.138, 7.68), (.082, 7.68), (.078, 7.55), (.078, 7.0), (0, 7.0)],
           hoops=((1.54, .29), (2.95, .25), (4.15, .21), (5.2, .175)))
K15 = .72                                                                              # her house drawn over full size and brought down, its fittings with it: they are a light cruiser's
def _up(v): return tuple(map(_up, v)) if isinstance(v, tuple) else list(map(_up, v)) if isinstance(v, list) else v/K15 if isinstance(v, float) else v if not v or v is True else v/K15
H15 = {k: v if k in ('straps', 'sight', 'cap', 'slit', 'rungs', 'grab') else _up(v) for k, v in H15.items()}
def turret152(b, g):
    for p in (b, g): p.push(Matrix.Scale(K15, 4))
    t = jn.gunhouse(b, g, H15)
    for p in (b, g): p.pop()
    return t[0]*K15, t[1]*K15
def twin76(b, g):
    """The 7.6 cm/60 Type 98 twin: the 10 cm's little sister, in the same many-sided house made small."""
    k = .72
    for p in (b, g): p.push(Matrix.Scale(k, 4))
    ty, tz = jn.turret100(b, g)
    for p in (b, g): p.pop()
    return ty*k, tz*k
KINDS = dict(jn.KINDS); KINDS['t152'] = (turret152, 2); KINDS['h76'] = (twin76, 2)

FT, GP, AD, HM = gb.FT_, gb.GP, 8.4, 7.0                                                 # her fore house's roof, the guns' platform before her bridge, her aircraft deck, the house round her mainmast
ZB = 22.0                                                                                # the middle of her bridge
TT = [(54.5, U(0, 54.5)+.3), (45.5, 8.2), (-53.4, U(0, -53.4)+.3)]
SX, SZ, SR, SF = 5.55, (18.2,), 2.75, 5.45
TZ = (-6.84, -25.16)
CP = (0, 8.5, -31.9)                                                                     # the head of her catapult's column
SEATS = [('t152', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]+[('tt4j', f'Tubes_{i+1}', 0, U(0, z)+.02, z, 0 if not i else pi) for i, z in enumerate(TZ)]
PF = 9.4                                                                                 # the platforms abreast her funnel
A3 = [(3.05, GP, 29.05, .5), (6.1, AD+.25, -2.4, 1.57), (6.3, AD+.25, -17.2, 1.57), (3.4, 7.95, -42.0, 1.9), (2.2, None, -68.8, 2.7)]
A1 = [(3.9, None, 61.4, .5), (4.6, None, 50.2, .7), (4.9, None, 40.2, .9), (1.35, 10.5, 36.2, 1.0), (5.2, PF, 3.6, 1.57), (6.3, None, 11.6, 1.5), (5.9, None, -40.9, 1.8), (5.2, None, -51.0, 2.0), (4.4, None, -62.4, 2.4)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS.append(('h76', f'High_{s}1', sg*SX, SF+.03, SZ[0], sg*1.2))
    for i, (x, v, z, a) in enumerate(A3): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, (v if v else U(x, z)+.5)+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(A1): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, (v if v else U(x, z))+.02, z, sg*a))
SHEET = {'main': ['t152'], 'sec': ['h76'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her ten triple 25 mm: a pair on the platform before her bridge, two pairs in the tubs on her', 'aircraft deck, a pair before her mainmast and a pair on her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 2500, 'aa25s', (-.175, 1.396), ['And eighteen singles along her weather decks, on the house before her bridge and beside her funnel.'])]}
FIT = dict(seed=77, dense=1.25, bridges=('Tower_Foot', 'Signal_Deck', 'Compass_Bridge', 'Lookout_Deck', 'Tower'))
VIEWS = {'bow': ((-56, 24, 130), (0, 7, 24), 32), 'quarter': ((56, 24, -132), (0, 6, -20), 32), 'port': ((232, 12, 0), (0, 9, 0), 44), 'stbd': ((-232, 12, 0), (0, 9, 0), 44), 'top': ((0, 240, 0), (0, 0, .01), 43), 'bridge': ((-24, 21, 52), (0, 13, 24), 38), 'front': ((3, 12, 66), (0, 13, 24), 30), 'bridgeaft': ((24, 25, -4), (0, 13, 17), 42),
         'guns': ((-13, 15, 66), (0, 7, 49), 44), 'fcsl': ((19, 16, 92), (0, 6, 60), 42), 'funnel': ((-27, 18, 18), (0, 10, 4), 46), 'waist': ((-30, 19, -26), (0, 7, -10), 48), 'waistp': ((26, 20, -30), (0, 7, -12), 50), 'cat': ((22, 17, -42), (0, 8, -28), 44), 'mast': ((24, 20, -62), (0, 13, -46), 44), 'stern': ((-19, 13, -106), (0, 3, -73), 42), 'under': ((-31, -11, -102), (0, -3.4, -67), 34), 'sponson': ((-20, 9, 28), (-5, 7, 17), 40)}
LAMPS = []


def pane(A, M, t, y, fn_, sg, L_, off=.02):
    with A.at(M.frame(t if sg > 0 else L_-t, y, off)): fn_()
def walled(A, o, y0, y1, scut=(), drs=(), laps=(), every=1.2, louv=(), top='lino', lip_=True):
    """A house of plate: its wall strapped and riveted, scuttles, doors and louvres at lengths along it, its roof. `y0` may follow her deck."""
    f = mirror(o); lo = y0 if callable(y0) else (lambda x, z: y0); A.prism(f, lambda x, z: lo(x, z)-.06, y1-.05, 'grey', top=False, bottom=False); b0 = max(lo(x, z) for x, z in o); seamed(A, o, b0, y1-.08, every, laps); deck_plate(A, lip(f) if lip_ else f, y1, .09, top); A.tube([(x*1.002, lo(x, z)+.03, z) for x, z in f], .04, 5, 'grey', closed=True)
    for s in (1, -1):
        M = Line(S_(o, s))
        for v, ts in scut: [pane(A, M, t, v, lambda: A.port(0, 0, 0, 'z+', .15), s, M.L) for t in ts]
        for t in drs: x, z = M.at(t if s > 0 else M.L-t); pane(A, M, t, lo(abs(x), z)+.07, lambda: A.door(0, 0, 0, 'z+', .66, 1.55), s, M.L)
        for t, v, w, h in louv: pane(A, M, t, v, lambda: louvre(A, w, h), s, M.L)


# ---- the shelves of her high-angle guns ----------------------------------------------------------------------------------------------------------------------
_i = _O.index('def shelves(out):'); _j = _O.index('\n\n\n', _i); exec(compile(_O[_i:_j].replace('(1.7, 0), (1.7, .06), (1.6, .1)', '(1.4, 0), (1.4, .06), (1.3, .1)').replace('3.2*math.', '2.32*math.').replace(', .75, .55, .38, a)', ', .6, .45, .3, a)').replace('(-sg*.62, -sg*2.52)', '(-sg*1.1, -sg*2.05)').replace('72,', '56,'), 'oyodo.py for her shelves', 'exec'))


def barbettes(out):
    F = P('Barbettes'); out.append(F); r = 2.42
    for i in (0, 2): z, y1 = TT[i]; y0 = U(0, z); F.lathe([(r+.1, y0-.5), (r+.1, y1-.1), (r-.02, y1-.02), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 64, 'grey'); F.ring(r+.12, .03, 0, y0+.03, z, 'y', 64, 5, 'grey'); F.bolts(36, r+.04, 0, y1-.04, z, r=.026)
    z, y1 = TT[1]; y0 = U(0, z); F.lathe([(r-.12, y0-.5), (r-.12, y1-.62), (r+.14, y1-.42), (r+.14, y1-.1), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 64, 'grey'); [F.ring(r-.1, .028, 0, v, z, 'y', 64, 5, 'grey') for v in (y0+.04, 6.5, 7.2)]; [F.beam(((r-.1)*math.sin(a), 6.9, z+(r-.1)*math.cos(a)), ((r+.1)*math.sin(a), y1-.44, z+(r+.1)*math.cos(a)), .07, .16, 'grey') for a in [2*pi*(k+.5)/18 for k in range(18)]]; [F.beam(((r-.11)*math.sin(a), y0, z+(r-.11)*math.cos(a)), ((r-.11)*math.sin(a), y1-.6, z+(r-.11)*math.cos(a)), .09, .014, 'grey') for a in [2*pi*k/14 for k in range(14)]]
    for a in (-1.0, -.35, .35, 1.0):
        with F.at(T(0, 6.4, z) @ RY(a)): F.port(0, 0, r-.12, 'z+', .14)


def fore_house(out):
    """The long house her second turret and her bridge stand on; the many-sided drying-room on its fore end with the light guns on its roof; the round sighting tower abaft that."""
    A = P('Fore_House'); A.crease = 32; out.append(A); o = [(2.5, 12.4), (3.1, 13.2), (3.1, 40.4), (2.5, 43.0), (1.7, 44.0)]; Lh = Line(o).L
    walled(A, o, U, FT, ((6.55, [t for t in run_(2.6, 28.4, 1.75) if all(abs(t-d) > .75 for d in (4.4, 11.6, 19.2, 26.4))]),), (4.4, 11.6, 19.2, 26.4, 30.2), louv=((8.0, 5.7, .9, .5), (15.2, 5.75, 1.0, .5), (22.8, 5.8, .9, .5)))
    q = [(3.02, z) for z in run_(12.9, 18.0, 1.6)]+[(3.02, 21.2)]
    for s in (1, -1):
        lines_on(A, S_([(3.0, z) for z in run_(31.6, 40.2, 1.45)]+[(2.4, 42.9)], s), FT, h=.95, every=1.45); lines_on(A, S_([(3.0, z) for z in run_(13.2, 17.6, 1.45)], s), FT, h=.95, every=1.45)
        for x, z, r, h in ((2.55, 39.8, .24, .75), (2.6, 31.9, .25, .8), (2.5, 14.0, .25, .8)): mushroom(A, s*x, FT, z, r, h)
        A.rungs(s*3.12, U(3.1, 38.8)+.3, FT, 38.6, 'x+' if s > 0 else 'x-', .42, .34, .11); hosecoil(A, s*3.13, 6.3, 30.6, s*pi/2); raft(A, s*3.2, 5.25, 35.4, s*pi/2, 2.0, 1.4)
        for k in range(3): A.tube([(s*3.12, 7.0-.1*k, z) for z in (13.4, 40.0)], .028, 6, 'grey')
        A.locker(s*2.4, FT, 34.4, 1.2, .7, .5, s*pi/2, 'grey'); hatch(A, s*1.9, FT, 41.0, .7, .95)
    o = [(1.45, 34.4), (1.85, 34.8), (1.85, 37.3), (1.2, 38.5)]; y = 10.5; walled(A, o, FT-.02, y, ((8.7, (1.2, 2.6, 3.7)),), (1.9,), every=.9, lip_=False); w = [(0, 34.4)]+o+[(0, 38.5)]; screen(A, mirror(o), y-.05, y+.95, .8, closed=True); [A.lathe([(.7, 0), (.7, .04), (.6, .06)], s*1.35, y, 36.2, 'y', 28, 'grey') for s in (1, -1)]; A.locker(0, y, 34.9, .9, .6, .45, 0, 'grey')
    with A.at(T(0, 0, 38.5)): [A.port(q, 9.3, 0, 'z+', .15) for q in (-.7, 0, .7)]
    A.rungs(.0, FT+.2, y+.6, 34.38, 'z-', .4, .34, .1)
    # the sighting tower: a drum on a drum, its head a hood with a slot to turn under
    z = 33.0; director94(A, 0, 10.25, z, 0); A.lathe([(.95, FT-.02), (.95, 9.55), (1.12, 9.8), (1.12, 10.24), (0, 10.24)], 0, 0, z, 'y', 44, 'grey'); [A.ring(r, .022, 0, v, z, 'y', 44, 5, 'grey') for r, v in ((.965, FT+.08), (.965, 8.6), (1.135, 9.84))]
    with A.at(T(0, FT+.05, z) @ RY(pi*.6)): A.door(0, 0, .96, 'z+', .58, 1.45)
    A.rungs(-.97, FT+.4, 10.2, z, 'x-', .38, .34, .1)


# ---- between her bridge and her funnel -----------------------------------------------------------------------------------------------------------------------------------
def mast_house(out):
    """The wireless house on its trestle between her bridge and her funnel, that her foremast grows out of: braced posts on her deck, the uptakes of her fore boiler room's fans leaning up under it; the tripod."""
    A = P('Mast_House'); A.crease = 32; out.append(A); y0, y1 = 9.95, 12.3; o = [(1.55, 13.0), (1.85, 13.3), (1.85, 16.3), (1.45, 16.8)]
    A.prism(mirror(o), y0-.12, y0, 'grey'); walled(A, o, y0, y1, ((11.3, (1.0, 2.4, 3.2)),), (1.6,), every=.85, lip_=False, top='grey'); p4 = [(1.75, 13.3), (1.75, 16.4)]
    lines_on(A, S_([(1.5, 13.1), (1.75, 13.4), (1.75, 16.3)], 1), y1, h=.9, every=.9); lines_on(A, S_([(1.5, 13.1), (1.75, 13.4), (1.75, 16.3)], -1), y1, h=.9, every=.9)
    for s in (1, -1):
        for x, z in p4: A.tube([(s*x, FT, z), (s*x, y0-.1, z)], .1, 12, 'grey'); A.lathe([(.22, 0), (.22, .05), (.12, .16)], s*x, FT, z, 'y', 16, 'grey')
        a, b = p4; A.rod((s*a[0], FT+.1, a[1]), (s*b[0], y0-.2, b[1]), .045, 7, 'grey'); A.rod((s*b[0], FT+.1, b[1]), (s*a[0], y0-.2, a[1]), .045, 7, 'grey')
    for x, z in p4: A.rod((x, FT+.1, z), (-x, y0-.2, z), .045, 7, 'grey'); A.rod((-x, FT+.1, z), (x, y0-.2, z), .045, 7, 'grey')
    # the fans' trunk, square, cranked forward under the bridge's after face
    G = [[(e*1.05*k, v+f*.55*(1 if f > 0 else 1), z+f*.42) for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for v, z, k in ((FT-.05, 14.9, 1), (8.6, 15.0, 1), (9.4, 15.3, .96))]; rings_(A, [[(x, (FT-.05 if i == 0 else y), z) for x, y, z in g] for i, g in enumerate(G)], cap=False) if False else None
    for s in (1, -1): cowl(A, s*.85, FT, 15.6, 0, .34, 1.7); A.lathe([(.36, 0), (.36, .1), (.28, .2), (.28, 1.6), (.44, 1.7), (.44, 2.0), (0, 2.2)], s*.7, FT, 13.9, 'y', 24, 'grey')
    f, h = Vector((0, y1-.02, 15.0)), Vector((0, 31.0, 12.4)); on = lambda y: f.lerp(h, (y-f.y)/(h.y-f.y)); us.pole(A, tuple(f), tuple(h), table([(y1, .3), (20, .24), (26, .14), (31.0, .06)]), 18); A.lathe([(.62, 0), (.62, .1), (.36, .3)], 0, y1, 15.0, 'y', 24, 'grey'); A.beam((0, y0, 15.2), (0, y1, 15.0), .5, .5, 'grey')
    legs = {s: (Vector((s*2.55, FT-.02, 12.95)), on(20.4)) for s in (1, -1)}
    for s, (a, b) in legs.items():
        A.tube([tuple(a), tuple(b)], .17, 14, 'grey'); A.lathe([(.42, 0), (.42, .06), (.24, .24)], a.x, a.y, a.z, 'y', 18, 'grey')
        for t in run_(.03, .95, .028): c = a.lerp(b, t); A.tube([(c.x+s*.15, c.y, c.z-.16), (c.x+s*.28, c.y, c.z-.16), (c.x+s*.28, c.y, c.z+.16), (c.x+s*.15, c.y, c.z+.16)], .013, 4, 'rail')
        for t in (.45, .62, .8): A.rod(tuple(a.lerp(b, t)), tuple(on(lerp(FT, 20.4, t))), .045, 7, 'grey')
        A.rod(tuple(a.lerp(b, .45)), tuple(on(lerp(FT, 20.4, .62))), .035, 6, 'grey')
    [A.rod(tuple(legs[1][0].lerp(legs[1][1], t)), tuple(legs[-1][0].lerp(legs[-1][1], t)), .045, 7, 'grey') for t in (.45, .62, .8)]
    for y, w in ((16.1, 1.35), (20.5, 1.15)):                                              # her stages, a lamp and glasses on them
        c = on(y); q = [(0, c.z-w), (w*.7, c.z-w*.85), (w, c.z), (w*.7, c.z+w*.6), (0, c.z+w*.7)]; mb.deckp(A, q, y, .08, .5); lines_on(A, [(x*.95, z) for x, z in mirror(q)]+[(0, q[0][1])], y, every=.7); [A.rod((s*w*.7, y-.08, c.z-.3), (s*.2, y-1.5, on(y-1.5).z), .04, 7, 'grey') for s in (1, -1)]
    big_glasses(A, .6, 16.1, on(16.1).z-.6, 2.4, .1); lamp60(A, -.55, 16.1, on(16.1).z-.6, -2.4)
    us.yard_on(A, 22.4, on(22.4).z, 5.6, .09, (.25, .45, .65, .85, .96)); us.yard_on(A, 27.6, on(27.6).z, 2.4, .05, (.45, .9))
    for s in (1, -1): A.beam((s*.1, 22.2, on(22.2).z), (s*2.6, 22.35, on(22.4).z), .05, .05, 'grey'); A.rod((s*4.0, 22.4, on(22.4).z), (0, 26.6, on(26.6).z), .012, 4, 'rail'); [A.rod((s*x, 22.3, on(22.4).z-.05), (s*(2.5+.35*i), 12.4 if i else 12.4, 17.1), .009, 3, 'rail') for i, x in enumerate((3.0, 4.0, 5.0))]
    c = on(24.2); ladder13(A, 0, 23.4, c.z-.7, 3.6, .9, pi); [A.beam((0, v, on(v).z-.05), (0, v, c.z-.66), .07, .07, 'grey') for v in (23.9, 26.3)]


def funnel_house(out):
    """The house over her uptakes' feet, and either side of it the tower that carries a platform for a 25 mm and the pan of a high-angle director."""
    A = P('Funnel_House'); A.crease = 32; out.append(A); o = [(1.5, -.4), (2.0, .3), (2.0, 11.4), (1.4, 12.2)]; y1 = Q.FT_-.9
    walled(A, o, U, y1, ((6.05, (2.2, 9.8, 11.0)),), (4.0, 8.0), louv=((2.9, 5.8, .8, .7), (6.0, 5.9, 1.4, .8)))
    for s in (1, -1):
        # the tower: its sides rounded, a door, rungs, the platform's webs
        q = [(2.6, 2.4), (4.6, 2.4), (5.3, 3.1), (5.35, 6.2), (4.7, 7.5), (3.4, 7.9), (2.6, 7.2)]; q = rnd(q+[q[0]], 1)[:-1]; u = S_(q, s); y = PF; A.prism(u, lambda x, z: U(x, z)-.05, y-.1, 'grey', top=False, bottom=False); M = Line(u+[u[0]]); plated(A, outset(u, .012, True), U(4, 5)+.1, y-.2, 1.0, True)
        A.push(T(s*5.33, U(5.3, 4.6)+.07, 4.6) @ RY(s*pi/2)); A.door(0, 0, .02, 'z+', .66, 1.6); A.port(-1.1, 2.7, .02, 'z+', .15); A.port(1.0, 2.7, .02, 'z+', .15); A.port(0, 3.4, .02, 'z+', .15) if False else None; A.pop()
        with A.at(T(s*3.6, 6.3, 2.4) @ RY(pi)): louvre(A, 1.2, 1.0)
        p = [(2.3, 2.1), (5.2, 1.7), (6.9, 3.0), (7.0, 5.0), (6.0, 6.3), (5.2, 7.0), (4.8, 7.9), (3.2, 7.9), (2.3, 7.2)]; w = S_(p, s); A.prism(w, y-.1, y-.002, 'grey', top=False); A.prism(w, y-.002, y, 'deck', bottom=False); tread(A, w, y, .6); A.tube([(x, y-.05, z) for x, z in w], .05, 6, 'grey', closed=True); e = S_(p[1:6], s); screen(A, e, y-.06, y+1.02, .8)
        for (x0, z0), (x, z) in (((5.3, 3.0), (6.8, 3.0)), ((5.35, 4.2), (6.95, 4.2)), ((5.3, 5.3), (6.7, 5.3)), ((4.4, 2.4), (4.6, 1.8))): knee(A, (s*x0, z0), (s*x, z), y-.1, 1.0, .05, True, .12)
        A.lathe([(.7, 0), (.7, .04), (.6, .06)], s*5.2, y, 3.6, 'y', 28, 'grey'); ready_box(A, s*3.6, y, 2.5, .8, .55, .4, pi); A.locker(s*2.9, y, 4.6, .9, .6, .4, s*pi/2, 'grey')
        x, z, v = 4.1, 6.7, 10.85; pan(A, s*x, z, v, y, 1.28, .5, rungs=False); director94(A, s*x, v, z, s*.4); A.rungs(s*(x+.0), y+.3, v, z-.55, 'z-', .34, .34, .1)
        lines_on(A, S_([(2.4, 2.15), (5.1, 1.78)], s), y, h=.95, every=.9)
        # a searchlight on its own stand beside the funnel, from her deck house up
        x, z = 2.95, 10.4; v = 9.9; [A.tube([(s*(x+a), U(x, z), z+b), (s*(x+a*.55), v-.1, z+b*.55)], .07, 9, 'grey') for a in (-.8, .8) for b in (-.9, .9)]; [A.rod((s*(x+a), U(x, z)+.2, z+b), (s*(x+a*.55), v-.3, z-b*.55), .035, 6, 'grey') for a in (-.8, .8) for b in (-.9, .9)]; [A.rod((s*(x+b*.9), U(x, z)+.2, z+a), (s*(x-b*.5), v-.3, z+a*.55), .035, 6, 'grey') for a in (-.9, .9) for b in (-.9, .9)]
        c = [(s*x+1.05*math.sin(a), z+1.05*math.cos(a)) for a in [2*pi*i/8+pi/8 for i in range(8)]]; A.prism(c[::-1] if False else c, v-.1, v-.002, 'grey', top=False); A.prism(c, v-.002, v, 'deck', bottom=False); A.tube([(a, v-.05, b) for a, b in c], .045, 5, 'grey', closed=True); screen(A, c, v-.05, v+.62, .7, closed=True, plates=False); A.lathe([(.62, 0), (.62, .06), (.44, .12), (.4, .62), (.56, .7), (.56, .78), (0, .78)], s*x, v, z, 'y', 32, 'grey'); LAMPS.append(('sl_jpn110', s*x, v+.78, z, s)); A.rungs(s*(x+.0), U(x, z)+.3, v, z+.95, 'z+', .34, .34, .02)
        cowl(A, s*1.55, y1, 9.6, 0, .3, 1.6); mushroom(A, s*1.5, y1, 7.7, .26, .8)


def funnel_(out): moved(out, lambda x, y, z: (x*.95, y-.9, z-1.2), [Q.funnel])


# ---- her aircraft deck -----------------------------------------------------------------------------------------------------------------------------------------------------------
AO = [(2.5, -22.9), (4.6, -21.3), (7.05, -19.4), (7.2, -.2)]                               # its outline to port
OP = (-3.85, 3.85, -10.9, -4.55)                                                         # the well her fore tubes train in
def aircraft_deck(out):
    """The deck over her fore tubes where her floatplanes stand: plate on girders, its side a wall of plate with great round-cornered openings, the well over the tubes, the tubs at its edges, rails, a turntable and trolleys."""
    A = P('Aircraft_Deck'); A.crease = 32; out.append(A); y = AD; x0, x1, z0, z1 = OP
    # its plate in four pieces round the well
    for o in ([(x, z) for x, z in mirror([(2.5, -22.9), (4.6, -21.3), (7.05, -19.4), (7.12, z0)])], [(7.12, z0), (7.18, z1), (x1, z1), (x1, z0)][::-1], [(-7.12, z0), (-7.18, z1), (x0, z1), (x0, z0)], [(x, z) for x, z in mirror([(7.18, z1), (7.2, -.2)])]):
        a2 = sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(o, o[1:]+o[:1])); o = o if a2 > 0 else o[::-1]; o = o[::-1]; A.prism(o, y-.1, y-.004, 'grey', top=False); A.prism(o, y-.004, y, 'deck', bottom=False); tread(A, o, y, .75)
    f = mirror(AO); A.tube([(x, y-.05, z) for x, z in f], .055, 6, 'grey', closed=True); A.tube([(x, y-.05, z) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], .05, 6, 'grey', closed=True)
    for z in (-21.4, -19.4, -17.2, -14.9, -12.9, z0, z1, -2.4, -.35): hw = 4.5 if z < -21 else 7.0; A.beam((-hw, y-.32, z), (hw, y-.32, z), .1, .44, 'grey')
    for x in (-5.4, -1.8, 1.8, 5.4): [A.beam((x, y-.28, a), (x, y-.28, b), .08, .34, 'grey') for a, b in ((-19.4 if abs(x) > 5 else -21.4, z0), (z1, -.35))]
    [A.beam((s*x1, y-.28, z0), (s*x1, y-.28, z1), .08, .34, 'grey') for s in (1, -1)]
    # the walls down either side of her, pierced; every opening flanged
    def hole(a, b, lo, hi, r=.5): return [(lerp(a, b, .5)+math.copysign(1, math.cos(t))*((b-a)/2-r)+r*math.cos(t), lerp(lo, hi, .5)+math.copysign(1, math.sin(t))*((hi-lo)/2-r)+r*math.sin(t)) for t in [2*pi*(i+.5)/24 for i in range(24)]]
    zz = (-19.3, -.3); H = [hole(-18.9, -15.6, 5.75, 7.85), hole(-14.5, -11.6, 5.75, 7.85), hole(-10.5, -3.4, 5.35, 7.85)]
    for s in (1, -1):
        X = 7.08; b0 = U(X, -10)-.03; A.side([(zz[0], b0), (zz[0], y-.08), (zz[1], y-.08), (zz[1], b0)], .06, s*X, H, mat='grey')
        for h in H: [A.tube([(s*(X+e), v, z) for z, v in h], .045, 6, 'grey', closed=True) for e in (-.04, .04)]; zc = sum(z for z, _ in h)/len(h); c = [(s*(X-.05), z) for z in (min(z for z, _ in h)+.15, zc, max(z for z, _ in h)-.15)]; [A.tube([(s*(X-.02), v, c[0][1]-.15), (s*(X-.02), v, c[2][1]+.15)], .016, 5, 'rail') for v in (6.05, 6.35) if zc < -8]
        for z in (-15.25, -14.85, -11.25, -10.85, -3.1, -1.2): A.beam((s*(X+.035), b0+.1, z), (s*(X+.035), y-.12, z), .09, .014, 'grey')
        for z in (-15.05, -11.05, -2.9): A.side([(z-.05, b0), (z-.05, y-.1), (z+.05, y-.1), (z+.05, b0)], 1.0, s*(X-.52), (), mat='grey') if False else A.box(.8, y-.1-b0, .07, s*(X-.42), (y-.1+b0)/2, z, .01, 'grey')
        A.push(T(s*(X+.04), b0+.35, -2.0) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .66, 1.6); A.pop()
        # the after wall, slanting in under the deck's cut corner, a tall opening in it
        a, c = Vector((s*X, 0, -19.3)), Vector((s*4.6, 0, -21.3)); w = math.atan2(-(c-a).z*s, 0) if False else None; [A.beam((v.x, U(abs(v.x), v.z)-.05, v.z), (v.x, y-.1, v.z), .24, .24, 'grey') for v in (a, c)]; [A.rod((a.x, 7.9, a.z), (c.x, 7.9, c.z), .06, 7, 'grey')]
        [A.tube([(s*x, U(x, z)-.05, z), (s*x, y-.5, z)], .1, 12, 'grey') for x, z in ((2.4, -21.6), (4.4, z0-.2), (4.4, z1+.3), (4.4, -17.0))]
        # tubs for the triple 25 mm: eight-sided, half over her side, webs under them
        for (tx, tv, tz, _) in A3[1:3]:
            c = [(s*tx+2.02*math.sin(a), tz+2.02*math.cos(a)) for a in [2*pi*(i+.5)/8 for i in range(8)]]; A.prism(c, y-.14, tv-.002, 'grey', top=False); A.prism(c, tv-.002, tv, 'deck', bottom=False); screen(A, c, y-.14, tv+1.02, .75, closed=True); A.lathe([(1.15, 0), (1.15, .05), (1.0, .08)], s*tx, tv, tz, 'y', 36, 'grey')
            for e in (-1.3, 0, 1.3): knee(A, (s*(X+.02), tz+e*.7), (s*(tx+1.75), tz+e*.7), y-.14, 1.25, .05, True, .12)
            ready_box(A, s*(tx-1.3), tv, tz+.0, .7, .45, .36, -s*pi/2); A.rungs(s*(tx-1.95), y, tv+.9, tz+.8, 'x-' if s > 0 else 'x+', .36, .3, .1)
        lines_on(A, S_([(7.1, z) for z in run_(-14.6, -5.0, 1.55)], s), y, h=1.0, every=1.6); lines_on(A, S_([(3.6, -22.0), (4.6, -21.25), (6.0, -20.2)], s), y, h=1.0, every=1.2); lines_on(A, S_([(3.95, z) for z in run_(z0+.1, z1-.1, 1.5)], s), y, h=1.0, every=1.5)
        A.rungs(s*4.75, U(4.7, -21)+.3, y, -21.35, 'z-', .4, .34, .12)
        for x, z, w, d, h in ((4.2, -13.6, 1.1, .8, .9), (5.4, -12.5, .9, .9, 1.0), (2.7, -4.0 if False else -3.3, .7, .6, .8)): A.box(w, h, d, s*x, y+h/2, z, .03, 'grey'); A.box(w*.94, .05, d*.94, s*x, y+h+.03, z, .015, 'grey'); [A.cube(.06, .12, .05, s*(x-w*.3), y+h*.7, z-d/2-.02, 'dark'), A.cube(.06, .12, .05, s*(x+w*.3), y+h*.7, z-d/2-.02, 'dark')]
    lines_on(A, [(x, z1-.02+.12) for x in run_(-3.8, 3.8, 1.5)], y, h=1.0, every=1.5); lines_on(A, [(x, z0-.1) for x in run_(-3.8, 3.8, 1.5)], y, h=1.0, every=1.5)
    # the crew's shelter on its fore end; the turntable, the rails across and along, two trolleys folded on them
    o = [(1.95, -3.0), (2.15, -2.8), (2.15, -.75), (1.95, -.55)]; walled(A, o, y, 10.55, ((9.85, (1.0, 2.0)),), (1.4,), every=.8, top='grey'); [mushroom(A, s*1.2, 10.55, -1.2, .24, .6) for s in (1, -1)]
    z = -13.4; A.lathe([(1.35, 0), (1.35, .05), (1.28, .08), (0, .08)], 0, y, z, 'y', 44, 'grey'); A.lathe([(1.2, .09), (0, .09)], 0, y, z, 'y', 40, 'deck'); [A.beam((e, y+.11, z-1.3), (e, y+.11, z+1.3), .08, .06, 'dark') for e in (-.34, .34)]
    [A.beam((e, y+.045, -22.6), (e, y+.045, z-1.4), .08, .08, 'dark') for e in (-.34, .34)]; [A.beam((s*1.4, y+.045, z+e), (s*6.9, y+.045, z+e), .08, .08, 'dark') for e in (-.34, .34) for s in (1, -1)]
    fn.steam(A, [(1.9, y, -11.6), (1.9, y+.5, -11.6)], .05, .06, 1); [hatch(A, s*2.9, y, -16.6, .8, 1.0) for s in (1, -1)]; hosereel(A, 2.6, y, -19.6, 0, .35, .55)


def tubes_gear(out):
    """Round her banks of tubes: the training rings on her deck, the reload torpedoes in their cases under her aircraft deck, the trolleys' rails to them, the davits that sling them."""
    A = P('Torpedo_Gear'); A.crease = 32; out.append(A)
    for z in TZ: v = U(0, z); A.lathe([(2.0, -.12), (2.0, .012), (0, .012)], 0, v, z, 'y', 56, 'grey'); A.bolts(26, 1.85, 0, v+.012, z, r=.02)
    for s in (1, -1):
        for z, l in ((-15.2, 9.3),):                                                       # the cases of the spares, in the lee of her side walls
            x = 5.5; v = U(x, z); A.box(1.75, 1.35, l, s*x, v+.72, z, .06, 'grey'); [A.box(1.8, .08, .1, s*x, v+1.2, z+e, .01, 'grey') for e in (-3.8, -1.3, 1.3, 3.8)]; [A.beam((s*(x-.89), v+.1, z+e), (s*(x-.89), v+1.35, z+e), .02, .1, 'grey') for e in (-4.2, -2.6, -.9, .9, 2.6, 4.2)]; [A.cube(.04, .5, 1.3, s*(x-.89), v+.75, z+e, 'grey') for e in (-3.4, -1.75, 0, 1.75, 3.4)]
        [A.beam((s*e, U(2.8, zz)+.04, zz), (s*e, U(2.8, zz+3)+.04, zz+7.0), .06, .07, 'dark') for e in (3.0, 3.6) for zz in (-20.4,)]
        x, z = 6.0, -23.2; v = U(x, z); A.tube([(s*x, v, z), (s*x, v+2.1, z), (s*(x-.15), v+2.6, z-.1), (s*(x-.7), v+2.9, z-.4), (s*(x-1.6), v+2.95, z-.9)], .09, 10, 'grey'); A.lathe([(.24, 0), (.24, .06), (.13, .2)], s*x, v, z, 'y', 16, 'grey'); hook(A, s*(x-1.55), v+2.5, z-.88, .8); A.rod((s*(x-1.55), v+2.95, z-.88), (s*(x-1.55), v+2.5, z-.88), .012, 4, 'rail')


# ---- her catapult's column, her boats, her mainmast -------------------------------------------------------------------------------------------------------------------------------
def catapult(out):
    A = P('Catapult_Column'); A.crease = 32; out.append(A); x, y, z = CP; b = U(0, z)
    A.lathe([(1.68, b-.05), (1.68, b+.1), (1.42, b+.2), (1.3, y-.62), (1.55, y-.36), (1.55, y), (0, y)], 0, 0, z, 'y', 56, 'grey'); A.bolts(28, 1.55, 0, b+.1, z, r=.026); [A.ring(r, .024, 0, v, z, 'y', 52, 5, 'grey') for r, v in ((1.4, b+.9), (1.36, b+1.9))]; [A.beam((1.3*math.sin(a), y-.95, z+1.3*math.cos(a)), (1.5*math.sin(a), y-.38, z+1.5*math.cos(a)), .07, .16, 'grey') for a in [2*pi*(k+.5)/14 for k in range(14)]]; [A.beam((1.42*math.sin(a), b+.2, z+1.42*math.cos(a)), (1.32*math.sin(a), y-.64, z+1.32*math.cos(a)), .1, .014, 'grey') for a in [2*pi*k/12 for k in range(12)]]
    with A.at(T(0, b+.12, z) @ RY(2.4)): A.door(0, 0, 1.4, 'z+', .6, 1.4)
    A.rungs(-1.35, b+.4, y-.4, z, 'x-', .36, .34, .13); A.box(1.5, 1.1, 1.0, 0, b+.6, z-3.1, .04, 'grey'); A.lathe([(.32, -.8), (.32, .8), (0, .8)], 0, b+1.35, z-3.1, 'x', 20, 'dark'); wire_reel(A, 2.6, U(2.6, z), z-1.6, .6)


def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        x, z = 5.15, -34.2; v = U(x, z); fn.chocks(A, s*x, v, z, 10.6, 2.6, 1.4, 0, .5); (fn.motor_boat(A, s*x, v+.5, z, 0, 10.6, 2.6, 1.4) if s > 0 else fn.open_boat(A, s*x, v+.5, z, 10.6, 2.6, 1.15, 0, True))
        # a cutter turned in on its chocks abreast her fore platform, its davits lying over it
        x, z = 5.75, 28.6; v = U(x, z); fn.chocks(A, s*x, v, z, 8.6, 2.1, .95, 0, .4); fn.open_boat(A, s*x, v+.4, z, 8.6, 2.15, .9, 0)
        for e in (-3.9, 3.9): zz = z+e; a = ME(zz)-.35; t = U(a, zz); A.tube([(s*a, t-.05, zz), (s*a, t+1.7, zz), (s*(a-.12), t+2.3, zz), (s*(a-.5), t+2.75, zz), (s*x, t+2.9, zz)], .1, 10, 'grey'); A.lathe([(.25, 0), (.25, .07), (.15, .22), (.14, .8), (0, .8)], s*a, t, zz, 'y', 16, 'grey'); [A.rod((s*x+k, t+2.86, zz), (s*x+k, v+1.35, z+e*.9), .012, 4, 'rail') for k in (-.05, .05)]; fn.block(A, s*x, v+1.4, z+e*.9)


def after_house(out):
    """The house her mainmast stands on, its fore end a platform for two triple 25 mm on webs; the mast, a thick post with the crane's heel round it, two legs, a stage for her after searchlight; the crane topped up beside it."""
    A = P('After_House'); A.crease = 32; out.append(A); o = [(1.9, -48.6), (2.5, -47.9), (2.55, -39.9), (1.8, -39.1)]; walled(A, o, U, HM, ((6.15, (2.2, 5.8, 7.6, 9.4)),), (4.0, 10.6), louv=((3.0, 5.7, .8, .7),))
    y = A3[3][1]; q = [(2.2, -44.4), (4.6, -44.0), (5.35, -43.0), (5.35, -40.8), (4.5, -39.7), (0, -39.3)]; p = [(0, -44.4)]+q; mb.deckp(A, p, y, .1, .6); b = rnd([(1.9, -44.1), (2.4, -43.6), (2.4, -40.1), (1.6, -39.6)], 1); A.loft([[(x, v, z) for x, z in mirror(b)] for v in (HM-.02, y-.08)], 'grey', caps=False); e = whole(q); screen(A, whole([(4.6, -44.0), (5.35, -43.0), (5.35, -40.8), (4.5, -39.7), (0.01, -39.3)]), y-.08, y+1.02, .85)
    for s in (1, -1):
        for z in (-43.2, -41.9, -40.6): knee(A, (s*2.4, z), (s*5.3, z), y-.1, 1.5, .05, True, .16); A.tube([(s*4.7, U(4.7, z), z), (s*4.7, y-.35, z)], .07, 10, 'grey') if z == -41.9 else None
        A.lathe([(1.15, 0), (1.15, .05), (1.0, .08)], s*3.4, y, -42.0, 'y', 36, 'grey'); ready_box(A, s*1.4, y, -40.1, .8, .5, .4, 0); ready_box(A, s*1.2, y, -43.9, .8, .5, .4, pi); lines_on(A, S_([(2.4, -44.3), (4.5, -44.0)], s), y, h=.95, every=.9); lines_on(A, S_([(2.45, -44.8), (2.45, -47.8), (1.85, -48.5)], s), HM, h=.95, every=1.2)
        mushroom(A, s*1.9, HM, -47.4, .24, .75); cowl(A, s*1.8, HM, -45.4, pi, .26, 1.4); A.rungs(s*2.57, U(2.5, -46)+.3, HM, -45.6, 'x+' if s > 0 else 'x-', .4, .34, .11)
    A.stairs((0, HM, -45.9), (0, y-.02, -44.6), .6) if False else ladderway(A, 0, -45.7, HM, -44.45, y, .6)
    M = P('Mainmast'); M.crease = 34; out.append(M); zm = -47.2; f, h = Vector((0, HM-.02, zm)), Vector((0, 28.2, zm-.7)); on = lambda v: f.lerp(h, (v-f.y)/(h.y-f.y)); us.pole(M, tuple(f), tuple(h), table([(HM, .5), (14.6, .42), (15.2, .26), (22, .16), (28.2, .06)]), 22); [M.ring(r, .03, 0, v, on(v).z, 'y', 28, 5, 'grey') for r, v in ((.5, 8.4), (.47, 10.6), (.44, 13.2), (.42, 14.6))]
    legs = {s: (Vector((s*2.0, HM-.02, zm+2.3)), on(15.6)) for s in (1, -1)}
    for s, (a, b) in legs.items():
        M.tube([tuple(a), tuple(b)], .15, 13, 'grey'); M.lathe([(.4, 0), (.4, .06), (.22, .22)], a.x, a.y, a.z, 'y', 18, 'grey'); [M.rod(tuple(a.lerp(b, t)), tuple(on(lerp(HM, 15.6, t))), .045, 7, 'grey') for t in (.3, .55, .78)]
    [M.rod(tuple(legs[1][0].lerp(legs[1][1], t)), tuple(legs[-1][0].lerp(legs[-1][1], t)), .045, 7, 'grey') for t in (.55, .78)]
    # the stage abaft it for her after searchlight
    y = 12.0; c = on(y).z; q = [(0, c-2.7), (.9, c-2.5), (1.3, c-1.6), (1.0, c-.2), (0, c)]; mb.deckp(M, q, y, .09, .5); screen(M, mirror(q[:4]), y-.06, y+.6, .7, plates=False); [knee(M, (e, c-.4), (e, c-2.3), y-.09, 1.5, .05, True, .16) for e in (-.45, .45)]; M.lathe([(.6, 0), (.6, .06), (.42, .12), (.38, .55), (.54, .62), (.54, .7), (0, .7)], 0, y, c-1.6, 'y', 32, 'grey'); LAMPS.append(('sl_jpn110', 0, y+.7, c-1.6, 1))
    y = 17.6; c = on(y).z; q = [(0, c-1.1), (.75, c-.95), (1.0, c), (.7, c+.8), (0, c+.95)]; mb.deckp(M, q, y, .07, .5); lines_on(M, [(x*.95, z) for x, z in mirror(q)]+[(0, q[0][1])], y, every=.7); [M.rod((s*.7, y-.07, c), (s*.2, y-1.3, on(y-1.3).z), .035, 6, 'grey') for s in (1, -1)]; lamp60(M, .1, y, c-.6, pi)
    us.yard_on(M, 21.0, on(21).z, 3.6, .07, (.3, .55, .8, .96)); us.yard_on(M, 25.4, on(25.4).z, 1.7, .045, (.5, .9)); v = HM+.6
    while v < 27.6: g = table([(HM, .5), (14.6, .42), (15.2, .26), (22, .16), (28.2, .06)])(v); M.tube([(-.16, v, on(v).z-g*.9), (-.16, v, on(v).z-g-.13), (.16, v, on(v).z-g-.13), (.16, v, on(v).z-g*.9)], .013, 4, 'rail'); v += .36
    # the crane: a collar round the mast's foot, a lattice jib topped up steep over to starboard and forward, its winch
    a, b = Vector((-.95, 9.3, zm+.9)), Vector((-5.6, 24.0, zm+3.6)); n = 15; d = (b-a).normalized(); u = Vector((0, 0, 1)); u = (u-d*u.dot(d)).normalized(); w = d.cross(u); M.lathe([(.85, 8.95), (.85, 9.2), (.72, 9.3), (.72, 9.5), (.52, 9.6)], 0, 0, zm, 'y', 32, 'grey'); M.beam((0, 9.2, zm), tuple(a), .4, .36, 'grey'); M.lathe([(.3, -.4), (.3, .4), (0, .4)], a.x, a.y, a.z, 'z', 18, 'grey')
    R_ = [[a.lerp(b, i/n)+(u*e+w*g)*(.1+.26*math.sin(pi*max(.07, i/n)**.8)) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [M.tube([tuple(q[k]) for q in R_], .05, 7, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): M.rod(tuple(R_[i][k]), tuple(R_[i+1][(k+1) % 4] if i % 2 else R_[i+1][k-1]), .024, 5, 'grey'); M.rod(tuple(R_[i][k]), tuple(R_[i][(k+1) % 4]), .024, 5, 'grey')
    [M.rod(tuple(a.lerp(b, t)), tuple(on(23.0)), .016, 4, 'rail') for t in (.55, 1.0)]; [M.lathe([(.22, -.05), (.22, .05), (0, .05)], b.x, b.y+.05, b.z+e, 'z', 16, 'dark') for e in (-.1, .1)]; M.rod(tuple(b), (b.x, 17.2, b.z), .013, 4, 'rail'); fn.hook(M, b.x, 16.8, b.z); M.box(1.0, .7, .8, -1.4, HM+.36, -46.4, .04, 'grey'); M.lathe([(.26, -.45), (.26, .45), (0, .45)], -1.4, HM+.85, -46.4, 'x', 18, 'dark')


def stern_guns(out):
    A = P('Stern_Tubs'); A.crease = 32; out.append(A)
    for s in (1, -1): x, _, z, _ = A3[4]; b = U(x, z); y = b+.5; A.lathe([(2.0, b-.1), (2.0, y-.08), (1.95, y), (0, y)], s*x, 0, z, 'y', 48, 'grey'); A.lathe([(1.9, y+.012), (0, y+.012)], s*x, 0, z, 'y', 44, 'lino'); r = ring_of(s*x, z, 1.95, 0, 2*pi, 36)[:-1]; shield(A, [(a, c) for a, c in r], y-.05, y+.95, closed=True, every=1.0); A.lathe([(1.1, 0), (1.1, .05), (.95, .08)], s*x, y, z, 'y', 36, 'grey')
    ready_box(A, 0, U(0, -66.2), -66.2, 1.0, .7, .5, 0); [charge_rack(A, s*1.25, U(1.25, -82.6)-.01, -82.4, 5, 0) for s in (1, -1)]


def waist(out):
    A = P('Waist'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((6.2, 9.2, .28, .85), (5.6, 22.6, .28, .85), (4.6, 35.8, .27, .85), (6.6, -26.9, .24, .55), (3.6, -30.4, .28, .85), (3.4, -38.0, .28, .85), (4.6, -46.4, .28, .85)): mushroom(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((4.9, 13.6, .8, 1.1), (6.2, -28.2, .75, 1.0), (4.4, -45.0, .8, 1.1), (4.3, 23.4, .8, 1.1)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*6.6, U(6.6, 8.0), 8.0, s*pi/2, .36, .58); hosereel(A, s*6.4, U(6.4, -39.0) if False else U(6.0, -39.2), -39.2, s*pi/2, .34, .55)
        for z in (12.4, -25.6, -38.4): bitt(A, s*(ME(z)-.5), U(ME(z)-.5, z), z, 0, .13, .44, .64)
        [lines_on(A, S_([(ME(z)-.1, z) for z in run_(a, b, 1.55)], s), lambda x, z: U(x, z)-.01, h=1.0, every=1.6) for a, b in ((-41.2, -29.8), (-21.6, -19.9))]; w = [(ME(z)-.1, z) for z in run_(.1, 15.2, 1.55)]; lines_on(A, S_(w, s), lambda x, z: U(x, z)-.01, h=1.0, every=1.6)
        A.locker(s*4.3, U(4.3, 37.2)-.01, 37.6, 1.3, .7, .55, s*pi/2, 'grey'); A.locker(s*3.6, U(3.6, -47.4)-.01, -48.0, 1.2, .7, .5, s*pi/2, 'grey'); fn.stay(A, (s*6.9, U(6.9, 6.5), 9.6), (s*1.8, 15.0, 4.6)) if False else None


def bridge_(out): gb.LAMPS.clear(); moved(out, lambda x, y, z: (x, y, z+ZB), [gb.tower]); LAMPS.extend((k, x, y, z+ZB, *r) for k, x, y, z, *r in gb.LAMPS)


def rigging(out):
    w = P('Rigging'); out.append(w); f, m = Vector((0, 22.4, 13.6)), Vector((0, 21.0, -47.7))
    def aerial(A, B, sag=.6, n=12):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .011, 4, 'rail')
        for t in (.04, .96):
            for d in (-.009, 0, .009): c = pt(t+d); w.lathe([(0, -.07), (.05, -.045), (.05, .045), (0, .07)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*5.2, 22.4, 13.5), (s*3.3, 21.0, -47.7)); aerial((s*3.0, 22.4, 13.5), (s*1.9, 21.0, -47.7)); w.rod((s*.1, 20.6, -47.6), (s*4.9, U(4.9, -53)+.02, -52.6), .013, 4, 'rail'); w.rod((s*.15, 26.4, 13.0), (s*6.6, U(6.6, 9)+.02, 9.4), .013, 4, 'rail')
        w.rod((s*1.8, 15.0, 3.4), (s*4.6, PF, 2.2), .012, 4, 'rail'); w.rod((s*1.8, 14.6, .2), (s*3.9, AD+.02, -3.6), .012, 4, 'rail')
    a, b = Vector((0, 27.6, 12.9)), Vector((.27, SH_(86.4)+5.6, 86.3)); w.tube([tuple(a.lerp(b, t)-Vector((0, 3.4*4*.25*t*(1-t), 0))) for t in [i/10 for i in range(11)]], .011, 4, 'rail'); aerial((0, 28.0, 12.8), (0, 27.4, -47.9), .9)
    a, b = Vector((0, 25.4, -47.8)), Vector((.26, U(0, -86.4)+3.9, -88.6)); w.tube([tuple(a.lerp(b, t)-Vector((0, 2.2*t*(1-t), 0))) for t in [i/8 for i in range(9)]], .011, 4, 'rail')


PARTS = [oyodo_(Q.underwater, Q.on_side, Q.forecastle, Q.quarterdeck), shelves, barbettes, fore_house, bridge_, mast_house, funnel_house, funnel_, aircraft_deck, tubes_gear, catapult, boats, after_house, stern_guns, waist, rigging]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -81 < z < 67 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t152': 34, 'h76': 34, 'tt4j': 34})
