"""Steel Currents: Naval Battles. The heavy cruiser Takao as she was in 1944: ten 20.3 cm in five twins, four twin
12.7 cm in their cups on her shelter deck, four quadruple banks of 61 cm tubes behind the openings in her side; six
twin, six triple and thirty single 25 mm; two catapults, and the bridge that had them call her a castle
(takao_bridge.py).

Where things stand along her, and how high, is off drawings of her in 1944, square off her side and from over her,
set against photographs of her on her trials of 1939 and of her and the Atago in the war, and against pictures of
detailed models of her. What her hull shares with the Suzuya's (her sides' strakes and scuttles, ground tackle,
tubes) is read out of suzuya.py with her own numbers put in. Metres: x to port, z ahead of her middle, y over her
waterline. Her catapults' girders and her searchlights are the game's own (seaplaneFits.js, lampSeats.js)."""
import os, types
import suzuya as sz
import takao_bridge as br
import ijn_fine

_s = sz.TEXT
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r('import suzuya_lines\n', 'import takao_lines\n'); _r("from suzuya_lines import L, STATIONS, STERN, F0, T0\\nZC = 26.0", "from takao_lines import L, STATIONS, STERN, F0, T0\\nZC = 26.0"); _s = _s.replace("'from furutaka_lines import L, STATIONS, STERN, F0, T0', 'from suzuya_lines import", "'from furutaka_lines import L, STATIONS, STERN, F0, T0', 'from takao_lines import")
_r('SD, HT = 7.0, 9.2', 'SD, HT = 7.16, 9.2'); _r('ZA, ZF = -39.4, 37.4', 'ZA, ZF = -20.6, 25.6')
_r("TT = [(55.6, U(0, 55.6)+.25), (43.1, 8.45), (-48.9, 8.6), (-58.7, U(0, -58.7)+.25)]", "TT = [(60.0, U(0, 60.0)+.4), (51.5, 9.15), (43.0, U(0, 43.0)+.4), (-48.6, 8.95), (-57.4, U(0, -57.4)+.4)]")
_r('SX, SZ, SR = 8.05, (8.8, -4.9), 3.4', 'SX, SZ, SR = 7.45, (11.0, -8.9), 2.75'); _r('for z in SZ: sponson(F, sg, SX, z, SD, SR, 4.0)', 'pass'); _r('near = lambda z: any(abs(z-q) < 3.6 for q in SZ)', 'near = lambda z: False'); _r('TB = [(-38.2, -30.8), (-17.1, -9.7)]', 'TB = [(-8.05, -.4), (13.55, 21.0)]')
_r("(66.4, 4.7, .32, .95), (62.6, 6.4, .3, .9)", "(66.6, 4.7, .32, .95), (64.6, 6.0, .3, .9)"); _r("(45.6, 5.0, .32, .95), (43.0, 4.4, .3, .9), (39.6, 6.8, .3, .9)", "(46.8, 6.7, .32, .95), (41.2, 7.4, .3, .9), (37.8, 6.3, .3, .9), (35.6, 3.2, .32, .95)")
_r("cowl(F, sg*3.8, U(3.8, 39.6), 39.4, 0, .3, 1.5); ", "cowl(F, sg*4.9, U(4.9, 36.2), 36.2, 0, .3, 1.5); "); _r("(6.0, 43.4, .85, 1.2), (4.9, 39.6, .85, 1.2)", "(7.5, 44.6, .85, 1.2), (4.6, 38.2, .85, 1.2)"); _r("((5.7, 60.2, 1.5), (5.6, 41.4, 1.3), (7.0, 51.6, 1.3))", "((6.7, 63.0, 1.5), (7.9, 39.6, 1.3), (7.9, 48.0, 1.3))")
_r("(94.6, 85.6, 74.6, 58.4, 46.0)", "(94.6, 85.6, 74.6, 58.4, 46.0, 34.6)"); _r("(92.4, 82.6, 67.6, 48.4, 39.0)", "(92.4, 82.6, 66.0, 50.4, 36.8)")
_r("(-42.0, 5.4, .32, .95), (-46.6, 6.2, .32, .95), (-52.4, 6.6, .3, .9)", "(-45.2, 6.9, .32, .95), (-50.4, 5.8, .32, .95), (-53.6, 6.8, .3, .9)"); _r("(7.0, -44.4, .85, 1.2)", "(7.3, -47.6, .85, 1.2)"); _r("((3.7, -75.6, 1),)", "((3.1, -84.0, 1),)"); _r("(-83.4, 3.0, .28, .85), (-86.0, 2.2, .26, .8)", "(-80.6, 1.9, .28, .85), (-87.6, 1.7, .26, .8)")
_r("cowl(F, sg*2.9, U(2.9, -81.6), -81.8, pi, .24, 1.25)", "cowl(F, sg*3.9, U(3.9, -80.4), -80.6, pi, .24, 1.25)"); _r("hosereel(F, sg*3.9, U(3.9, -83.6), -83.8, sg*pi/2, .34, .54)", "hosereel(F, sg*4.5, U(4.5, -76.6), -76.6, sg*pi/2, .34, .54)")
_r("(5.6, 11.6", "(5.6, 11.6") if False else None
_s = _s.replace("q(4.9, -47.0, -4.4, 6.0, -72.6, -4.3, ((-70.9, 3.3, 5.7), (-60.4, 4.3, 6.4)), 6.0), q(2.3, -61.0, -4.4, 2.55, -83.6, -4.1, ((-81.9, .8, 3.3),), 7.6)", "q(4.9, -49.0, -4.5, 6.0, -76.2, -4.35, ((-74.5, 3.2, 5.7), (-62.6, 4.2, 6.4)), 6.0), q(2.2, -64.0, -4.5, 2.45, -88.0, -4.15, ((-86.3, .75, 3.2),), 7.6)")
_r("[(-5.75, -87.6), (-3.8, -87.1), (-2.1, -86.9), (-1.0, -87.0)], [(-5.75, -93.6), (-3.4, -94.2), (-1.0, -94.1)], .56); K.lathe([(.37, -1.6), (.37, -.3)], 0, 0, -89.2", "[(-6.05, -90.4), (-4.0, -90.0), (-2.2, -89.8), (-.9, -89.9)], [(-6.05, -95.8), (-3.6, -96.4), (-.9, -96.2)], .56); K.lathe([(.37, -1.6), (.37, -.2)], 0, 0, -91.8")
T_ = types.ModuleType('suzuya_for_takao'); T_.__file__ = sz._p; exec(compile(_s, sz._p, 'exec'), T_.__dict__)
globals().update({k: v for k, v in T_.__dict__.items() if not k.startswith('__')})
from fine import *
from bearn import run_
import fine as fn
from takao_bridge import covered_sight, director, P1, P2, S_, Skin

def pu(p, m): p.push(m)
G1, G2 = 11.4, 11.35                                                                    # the light guns' platforms abreast her fore uptake, and those aft
H1, H2, H3 = 11.2, 13.3, 11.1                                                           # the tops of the houses under her fore uptake, between the two, under the after one
LF, LA = 10.45, 12.35                                                                   # where her searchlights stand, fore pair and after
ZD, DY = -12.4, 13.95                                                                   # her after director
GH = 9.2                                                                                # the houses her triples stand on abreast her after uptake
OPEN = [(-8.05, -.4), (2.0, 7.7), (13.55, 21.0)]                                        # the openings in her side
WELL, STRIP, BAYS, HOUSE = -14.8, -20.6, -41.9, -50.2                                   # the boats' well; how far the shelter deck runs on beside it; the open bays under her aircraft deck; the house round her fourth barbette
KINDS = {**jn.KINDS, **ijn_fine.KINDS}
SEATS = [('t203em' if i in (1, 3) else 't203e', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
A2 = [(5.55, P1, 27.95, .7), (5.05, G1, 9.25, 1.57), (4.55, G2, -4.7, 1.57)]
A3 = [(6.75, GH, -3.3, 1.57), (4.05, G2, -12.3, 1.75), (3.1, None, -84.0, 2.4)]
A1 = [(3.3, None, 74.4, .7), (5.4, None, 70.8, .8), (6.9, None, 58.4, 1.0), (4.9, None, 34.4, .6), (6.7, None, 31.8, .8), (7.9, None, 28.6, 1.1), (9.2, SD, 1.2, 1.57), (6.75, GH, -.3, 1.57), (9.3, SD, -4.6, 1.57), (7.7, SD, -15.2, 1.57), (4.3, SD, -40.2, 1.8), (8.1, None, -43.6, 1.8), (6.0, None, -65.2, 2.2), (5.3, None, -69.6, 2.2), (4.4, None, -74.4, 2.3)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('h127t', f'High_{s}{i+1}', sg*SX, SD+.03, z, sg*pi/2))
    for k, n, S__ in (('aa25t', 'Triple25', A3), ('aa25d', 'Twin25', A2), ('aa25s', 'Single25', A1)):
        for i, (x, v, z, a) in enumerate(S__): SEATS.append((k, f'{n}_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03+(.06 if k == 'aa25d' and i == 0 else 0), z, sg*a))
SHEET = {'main': ['t203e', 't203em'], 'sec': ['h127t'], 'aa': [
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.17, 1.4), ['Six twins: two in their cups on the shoulders of her bridge, four on the platforms abreast her uptakes.']),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Six triples: two on the houses abreast her after uptake, two by her after director, two on her', 'quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 2500, 'aa25s', (-.175, 1.396), ['And thirty singles along her weather decks.'])]}
FIT = dict(seed=84, dense=1.3, bridges=('Bridge', 'Compass_Bridge', 'Inner_Tower', 'Bridge_Ladders', 'After_Director'))
VIEWS = {'bow': ((-66, 26, 150), (0, 7, 28), 32), 'quarter': ((66, 27, -152), (0, 6, -24), 32), 'port': ((265, 14, 0), (0, 10, 0), 44), 'stbd': ((-265, 14, 0), (0, 10, 0), 44), 'top': ((0, 276, 0), (0, 0, .01), 43), 'mid': ((95, 15, 8), (0, 14, 8), 34), 'plan': ((0, 95, 2), (0, 0, 2.01), 44),
         'bridge': ((-30, 22, 58), (0, 14.5, 24), 36), 'front': ((-9, 13, 70), (0, 14.5, 24), 34), 'bridgeaft': ((26, 26, -6), (0, 15.5, 18), 42), 'guns': ((-6, 22, 30), (0, 6, 56), 56), 'fcsl': ((20, 17, 108), (0, 6, 72), 42), 'funnel': ((-28, 22, 18), (0, 13, 3), 46), 'funnelaft': ((26, 26, -22), (0, 12, 0), 46), 'waist': ((-32, 22, -30), (0, 9, -8), 48), 'waistp': ((34, 13, 6), (0, 11, 2), 46),
         'well': ((22, 26, -40), (0, 8, -20), 48), 'acdeck': ((-32, 24, -56), (0, 7, -32), 46), 'mast': ((24, 26, -58), (0, 17, -36), 46), 'fmast': ((22, 24, -4), (0, 20, 13), 44), 'stern': ((-20, 14, -124), (0, 3, -80), 42), 'under': ((-36, -13, -120), (0, -3.8, -80), 34), 'opening': ((-26, 7, 6), (-8, 6.4, 0), 42), 'afterg': ((-22, 18, -80), (0, 7, -52), 44)}
LAMPS = []; T_.LAMPS = LAMPS


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -93.5 < z < 78.4 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203e': 34, 't203em': 34, 'h127t': 34})


def plate(p, o, y, mat='deck', th=.1, edge=.045):
    """A platform's or a deck's floor, its edge bar round it."""
    p.prism(o, y-th, y-.002, 'grey', top=False); p.prism(o, y-.002, y, mat, bottom=False); p.tube([(x, y-.04, z) for x, z in o], edge, 6, 'grey', closed=True)


# ---- her shelter deck ------------------------------------------------------------------------------------------------------------------------------
OY0, OY1 = 5.32, 6.3


def shelter(out):
    """Her sides amidships run up a deck higher: the walls with their three openings, the deck on them, the strips that carry on beside her boats, the cups her high-angle guns stand in, what stands along its edge."""
    A = P('Shelter'); out.append(A); lo = lambda x, z: SH_(z)-.06; ZF_ = br.FLANK.r[0][1][0][1]
    zz = [STRIP]
    while zz[-1] < ZF_-1e-6: zz.append(min(ZF_, zz[-1]+1.6))
    span = lambda a, b: [(ME(z), z) for z in [a]+[q for q in zz if a+.05 < q < b-.05]+[b]]; ends = [STRIP]+[c for a, b in OPEN for c in (a, b)]+[ZF_]
    for s in (1, -1):
        for k in range(0, len(ends), 2): A.wall(side(span(ends[k], ends[k+1]), s), lo, SD-.02, .07, 'grey')
        for a, b in OPEN:
            w = side(span(a, b), s); A.wall(w, lo, OY0, .07, 'grey'); A.wall(w, OY1, SD-.02, .07, 'grey'); q = [(s*(ME(z)+.01), v, z) for v, z in [(OY0, a+.35), (OY0, b-.35), (OY0+.1, b-.1), (OY0+.35, b), (OY1-.35, b), (OY1-.1, b-.1), (OY1, b-.35), (OY1, a+.35), (OY1-.1, a+.1), (OY1-.35, a), (OY0+.35, a), (OY0+.1, a+.1)]]; A.tube(q, .055, 7, 'grey', closed=True)
            for z, d in ((a, 1), (b, -1)):
                for v, sv in ((OY0, 1), (OY1, -1)): A.plate([(0, 0), (.35, 0), (.1, .1), (0, .35)], .06, m=T(s*(ME(z)-.035), v, z) @ RY(-pi/2 if d > 0 else pi/2) @ Matrix.Scale(sv, 4, (0, 1, 0)), c=0, mat='grey')
        A.tube([(s*(ME(z)+.02), SD-.02, z) for z in zz], .055, 6, 'grey'); A.tube([(s*(ME(z)+.012), SH_(z)+.02, z) for z in zz], .03, 5, 'grey')
        shut = lambda z, e=.25: not any(a-e < z < b+e for a, b in OPEN); face = lambda z, v: T(s*ME(z), v, z) @ RY(s*(pi/2-math.atan2(ME(z-.4)-ME(z+.4), .8)))
        for i in range(24):
            z = STRIP+.9+1.95*i
            if z < ZF_-.3: A.tube([(s*(ME(z)+.006), v, z) for v in ((SH_(z), SD-.05) if shut(z) else (OY1+.06, SD-.05))], .017, 5, 'grey'); [stud(A.push(face(z, v)) or A, e, 0, .008, .013, .013) or A.pop() for v in run_(SH_(z)+.2, SD-.2, .3) if shut(z) or v > OY1+.1 for e in (-.06, .06)]
        for z in (24.6, 22.6, 12.2, 10.6, 9.2, 1.0, -9.6, -11.4, -13.2, -15.6, -17.6, -19.6): A.push(face(z, 6.05)); A.port(0, 0, .004, 'z+', .16); A.pop()
        for z in (11.4, -12.3): [(A.push(face(z, v)), A.tube([(-.2, 0, 0), (-.2, 0, .14), (.2, 0, .14), (.2, 0, 0)], .015, 4, 'rail'), A.pop()) for v in run_(5.0, SD-.2, .34)]
        # inside, behind the openings: the bulkheads of her torpedo rooms
        A.wall([(s*3.2, -9.0), (s*3.2, 22.0)][::s], U, SD-.05, .06, 'grey')
        for z in (-9.0, .4, 1.6, 8.2, 12.6, 22.0): A.wall([(s*3.2, z), (s*(ME(z)-.05), z)][::s], U, SD-.05, .06, 'grey')
        for z in (3.4, 6.2): A.box(1.1, 1.2, .9, s*7.6, U(7.6, z)+.6, z, .05, 'grey'); A.lathe([(.3, 0), (.3, .7), (.2, .8), (0, .82)], s*6.0, U(6, z), z, 'y', 16, 'grey')
        # the strip that runs on beside the boats, and the light bridge on from it to her catapult's column
        o = [(5.0, WELL), (5.4, -16.6), (6.9, -19.2), (6.9, STRIP), (ME(STRIP), STRIP)]; A.wall([(s*x, z) for x, z in o[:4]][::-s], lambda x, z: U(x, z)-.05, SD-.03, .06, 'grey'); A.wall([(s*6.9, STRIP), (s*ME(STRIP), STRIP)][::-s], lambda x, z: U(x, z)-.05, SD-.03, .06, 'grey')
        for x0, x1, z0, z1 in ((8.3, 9.1, STRIP-.02, -23.55),):
            grating(A, *sorted((s*x0, s*x1)), z1, z0, SD-.02, .24, 'z', 'grey', .06); [A.beam((s*x, SD-.1, z0), (s*x, SD-.1, z1), .06, .14, 'grey') for x in (x0, x1)]; lines_on(A, [(s*x0, z0), (s*x0, z1)], SD, h=.95, every=1.1)
        with A.at(T(s*7.8, 0, STRIP-.04) @ RY(pi)): A.door(0, U(7.8, STRIP)+.12, 0, 'z+', .68, 1.55); A.port(-1.0 if s > 0 else 1.0, 6.3, 0, 'z+', .15)
        # rails along its edge
        for a, b in ((STRIP+.05, -11.9), (-5.9, 2.9), (7.7 if False else 7.4, 8.0), (14.0, 25.5)): n = max(1, round((b-a)/2.4)); lines_on(A, side([(ME(z)-.1, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], s), SD, h=.95, every=1.35)
        lines_on(A, S_([(5.05, WELL-.1), (5.45, -16.6), (6.95, -19.2), (6.95, STRIP+.1)], s)[::-1], SD, h=.95, every=1.2); lines_on(A, S_([(7.3, ZF_-.1), (ME(ZF_)-.12, ZF_-.1)], s), SD, h=.95, every=1.1); ladderway(A, s*8.4, ZF_+2.1, U(8.4, ZF_+2.1), ZF_-.06, SD, .62)
        for z in SZ: cup(A, s, z)
        for x, z, a in ((9.0, 5.35, 0),):                                                  # the great skylight over her boiler rooms' lift: a grid of gratings in a coaming, two hoods across it
            A.box(2.1, .3, 3.5, s*x, SD+.14, z, .02, 'grey'); grating(A, *sorted((s*(x-.95), s*(x+.95))), z-1.65, z+1.65, SD+.34, .2, 'z', 'dark', .05); [A.box(1.7, .22, .42, s*x, SD+.44, z+e, .05, 'grey') for e in (-.75, .75)]
    d = [(ME(z), z) for z in zz]; o = d[::-1][::-1]; deck_plate(A, mirror([(ME(z), z) for z in [WELL]+[q for q in zz if q > WELL+.05]]), SD, .12, 'deck')
    for s in (1, -1): q = S_([(5.0, WELL), (5.4, -16.6), (6.9, -19.2), (6.9, STRIP)][::1]+[(ME(z), z) for z in [STRIP]+[q for q in zz if STRIP+.05 < q < WELL-.05]+[WELL]], s); deck_plate(A, q, SD, .12, 'deck')
    A.wall([(x, WELL) for x in (-5.0, -2.5, 0, 2.5, 5.0)][::-1], lambda x, z: U(x, z)-.05, SD-.04, .07, 'grey')
    with A.at(T(0, 0, WELL-.04) @ RY(pi)):
        for q in (-1, 1): A.door(q*3.4, U(3.4, WELL)+.1, 0, 'z+', .7, 1.55); [A.port(q*x, 6.3, 0, 'z+', .15) for x in (.6, 1.6, 2.5, 4.4)]
    for z in run_(-14.0, 25.0, 1.95): w = ME(z)-.1; A.tube([(-w, SD+.004, z), (w, SD+.004, z)], .012, 4, 'grey')
    for x in (3.6, 6.6): [A.tube([(s*x, SD+.004, z) for z in (WELL, 25.0)], .012, 4, 'grey') for s in (1, -1)]


def cup(A, s, z):
    """The cup of plate each of her high-angle twins stands in: ten flats about it, ribbed, a lip at its top; its floor plate, the ready rounds in their lockers round its after side."""
    x = s*SX; o = [(x+SR*math.sin(a), z+SR*math.cos(a)) for a in [2*pi*(i+.5)/10 for i in range(10)]]; o = [(math.copysign(min(abs(a), ME(b)-.03), a), b) for a, b in o]; screen(A, o, SD-.02, SD+1.12, .55, closed=True, plates=False); A.lathe([(1.7, -.02), (1.7, .02), (0, .02)], x, SD, z, 'y', 40, 'deck'); A.ring(1.74, .035, x, SD+.02, z, 'y', 40, 5, 'grey')
    for k in range(10): a = 2*pi*k/10; A.push(T(x, SD, z) @ RY(a)); web(A, [(SR*.951+.04, .0), (SR*.951+.34, .0), (SR*.951+.04, 1.0)], .035) if abs(x+SR*1.1*math.sin(a)) < ME(z)-.1 else None; A.pop()
    for e, w in ((-1.0, 1.2), (.1, .9), (1.05, .9)): a = pi+e if s > 0 else pi-e; a = (-s*pi/2+e); A.locker(x+2.2*math.sin(a), SD, z+2.2*math.cos(a), w, .55, .42, a, 'grey')


def barbettes(out):
    F = P('Barbettes'); out.append(F)
    for i, (z, y1) in enumerate(TT):
        r = 3.0; y0 = U(0, z) if i != 3 else SD
        if i not in (1, 3): F.lathe([(r+.12, y0-.5), (r+.12, y1-.1), (r-.02, y1-.02), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); F.ring(r+.14, .035, 0, y0+.03, z, 'y', 72, 5, 'grey'); F.bolts(40, r+.05, 0, y1-.04, z, r=.03); continue
        F.lathe([(r, y0-.6), (r, y1-.5), (r+.12, y1-.4), (r+.12, y1-.12), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); F.ring(r+.02, .045, 0, y0+.04, z, 'y', 72, 5, 'grey'); [F.ring(r+.012, .02, 0, v, z, 'y', 72, 5, 'grey') for v in ((7.0, 8.1) if i == 1 else (7.95,))]
        for k in range(12): F.push(T(0, 0, z) @ RY(2*pi*(k+.5)/12)); strap(F, .14, y1-.55-y0, 0, (y1-.55+y0)/2, r+.0, .02); [stud(F, e, v, r+.015, .014, .014) for v in run_(y0+.15, y1-.7, .24) for e in (-.045, .045)]; F.pop()
        for a in (1.9, -1.9): F.push(T(0, 0, z) @ RY(a)); F.rungs(0, y0+.3, y1-.5, r+.0, 'z+', .42, .34, .11); F.pop()
        for a in (1.2, -1.2, 2.6, -2.6): F.push(T(0, y0, z) @ RY(a)); F.box(.62, .5, .3, 0, 1.0, r+.12, .03, 'grey'); [F.cube(.44, .02, .02, 0, 1.0+q, r+.28, 'dark') for q in (-.12, 0, .12)]; F.tube([(.6, .02, r+.06), (.6, y1-y0-.6, r+.06)], .045, 7, 'grey'); F.pop()


# ---- her uptakes, the houses they come out of --------------------------------------------------------------------------------------------------------
def house_(A, o, y0, y1, dr=(), po=(), lo=(), rail=True, seed=1):
    """A house on her shelter deck (o its port outline, aft to forward): plated and riveted, with its doors, scuttles and louvred intakes (each: how far along its long side, how high, how big), gear on its walls."""
    f = mirror(o); L_ = Line(o); A.wall(f, y0-.03, y1-.05, .05, closed=True); plate(A, outset(f, .06, True), y1, 'deck', .09); A.tube([(x, y0+.03, z) for x, z in outset(f, .03, True)], .04, 5, 'grey', closed=True); a, b = max(zip(o, o[1:]), key=lambda q: math.dist(*q)); l = math.dist(a, b); rng = random.Random(seed)
    for s in (1, -1):
        W = Line(S_(o, s)); t0 = next(i for i in range(1, len(W.p)) if abs(math.dist(W.p[i-1], W.p[i])-l) < 1e-6) if hasattr(W, 'p') else 1; m = lambda t, v, n=0.0: T(s*(lerp(a[0], b[0], t)+n), v, lerp(a[1], b[1], t)) @ RY(s*pi/2)
        for t in run_(.0, 1, 1.15/l): A.push(m(t, (y0+y1)/2, .024)); strap(A, .09, y1-y0-.12, 0, 0, 0, .014); [stud(A, e, v, .012, .012, .012) for v in run_(-(y1-y0)/2+.15, (y1-y0)/2-.15, .26) for e in (-.028, .028)]; A.pop()
        for t in dr: A.push(m(t, y0+.1, .02)); A.door(0, 0, 0, 'z+', .68, 1.6); A.pop()
        for t, v in po: A.push(m(t, v, .03)); A.port(0, 0, 0, 'z+', .15); A.pop()
        for t, v, w, h in lo: A.push(m(t, v, .03)); louvre(A, w, h); A.pop()
        for k in range(max(1, int(l/2.2))): t = rng.uniform(.08, .92); A.push(m(t, y1-.62-rng.random()*.5, .03)); fn.jbox(A, 0, 0, 0, 0, .24, .32, .5) if hasattr(fn, 'jbox') else (A.box(.26, .34, .14, 0, 0, .06, .02, 'grey'), A.tube([(0, .17, .05), (0, .55, .04)], .018, 5, 'dark')); A.pop()
        A.tube([(s*(lerp(a[0], b[0], t)+.09), y1-.3, lerp(a[1], b[1], t)) for t in run_(.03, .97, .08)], .035, 6, 'grey')
        if rail: lines_on(A, S_([(x-.08, z) for x, z in o if x > .5], s), y1, h=.95, every=1.2)


HO1 = [(1.7, 2.75), (2.9, 3.1), (3.05, 5.2), (3.05, 8.6), (2.2, 9.9)]; HO2 = [(2.25, -.95), (2.25, 1.3)]; HO3 = [(1.6, -7.9), (3.0, -7.2), (3.0, -1.6), (2.4, -.95)]
def funnel_house(out):
    A = P('Funnel_House'); out.append(A); house_(A, HO1, SD, H1, (.5,), ((.15, 8.7), (.85, 8.7)), ((.18, 9.9, 1.1, 1.3), (.8, 9.9, 1.1, 1.3)), False, 3); house_(A, HO2, SD, H2, (.3,), ((.75, 8.8), (.3, 10.4), (.75, 10.4)), ((.5, 12.0, 1.5, 1.4),), True, 4); house_(A, HO3, SD, H3, (.2, .84), ((.36, 8.7), (.66, 8.7)), ((.3, 9.95, 1.3, 1.2), (.72, 9.95, 1.3, 1.2)), False, 5)
    A.box(3.6, .3, 1.4, 0, H2+.14, .2, .05, 'grey'); [A.box(1.0, .24, 1.0, q*1.1, H2+.4, .2, .06, 'grey') for q in (-1, 1)]; A.lathe([(.2, 0), (.2, .9), (.3, .95), (.3, 1.1), (0, 1.2)], 0, H2, -.62, 'y', 16, 'grey')
    for s in (1, -1):
        # the fans' trunks between the houses, their mouths screened; mushrooms, hoses, ready lockers along their feet
        A.push(T(s*3.35, SD, .2)); A.box(1.5, 2.6, 1.7, 0, 1.3, 0, .1, 'grey'); [(A.push(T(0, 1.75, q*.86) @ RY(0 if q > 0 else pi)), louvre(A, 1.1, 1.2), A.pop()) for q in (-1, 1)]; A.push(T(s*.76, 1.5, 0) @ RY(s*pi/2)); louvre(A, 1.2, 1.7); A.pop(); A.pop()
        for x, z, r, h in ((3.9, 13.0, .3, .9), (5.6, 6.2, .3, .9), (4.4, 2.2, .28, .85), (4.3, -9.6, .28, .85), (5.9, -13.9, .3, .9), (4.5, 15.4 if False else 3.8, .22, .7)): mushroom(A, s*x, SD, z, r, h)
        blower(A, s*4.1, SD, 5.4, s*1.57, 1.1, 1.2, 1.2); hatch(A, s*6.4, SD, 7.3, .85, 1.2); hatch(A, s*8.6, SD, -13.2, .85, 1.2); hosereel(A, s*8.7, SD, 7.6, s*pi/2, .36, .56) if False else None; wire_reel(A, s*4.0, SD, 7.4, .3); A.locker(s*3.5, SD, -9.0 if False else -.75, 1.0, .6, .5, s*pi/2, 'grey') if False else None; hosecoil(A, s*3.12, SD+1.5, -4.0, s*pi/2)
        float_rack_(A, s*3.1, 9.0, 6.6, s); A.rungs(s*2.27, SD+.2, H2, .85, 'x+' if s > 0 else 'x-', .4, .33, .12); A.rungs(s*3.02, SD+.2, H3, -6.7, 'x+' if s > 0 else 'x-', .4, .33, .12); A.rungs(s*3.07, SD+.2, H1, 8.3, 'x+' if s > 0 else 'x-', .4, .33, .12)
        # the closed sights between her uptakes on their columns
        covered_sight(A, s, 3.4, 2.0, .7, False); A.lathe([(.62, SD), (.62, SD+.08), (.42, SD+.2), (.42, 11.9), (.6, 12.1)], s*3.4, 0, 2.0, 'y', 24, 'grey'); [A.ring(.43, .025, s*3.4, v, 2.0, 'y', 24, 5, 'grey') for v in (8.6, 10.2)]; A.beam((s*2.2, 11.6, 1.2), (s*3.2, 11.6, 1.9), .1, .2, 'grey')


def float_rack_(A, x, y, z, s): A.push(T(x, y, z) @ RY(s*pi/2) @ Matrix.Scale(.8, 4)); fn.float_rack(A, 2.3, 2); A.pop()


FT_ = [((16.4, 12.45), (16.4, 9.3), 2.15), ((15.0, 12.75), (15.2, 9.5), 2.2), ((13.7, 13.45), (13.9, 10.0), 2.26), ((12.4, 14.4), (12.2, 10.9), 2.32), ((11.2, 15.55), (10.3, 12.3), 2.38), ((10.3, 16.85), (8.5, 14.0), 2.43), ((9.65, 18.1), (7.1, 16.1), 2.46), ((9.15, 19.3), (6.4, 18.65), 2.46)]


def head(A, ring, dep, bars, cross, k=1.0):
    """An uptake's black cap: the band, the thick lip rolled over, the inside, the grid across it and the hoops over that keep the cover off it. ring(d, e): its outline d under its lip, e metres out."""
    A.loft([ring(dep, 0), ring(dep, .035), ring(.2, .035), ring(.14, .1), ring(.02, .1), ring(-.02, .03), ring(.12, -.08), ring(1.4, -.12)], 'black', caps=False); A.loft([ring(1.46, -.12), ring(1.4, -.12)], 'black'); A.tube(ring(dep, .05), .035, 5, 'grey', closed=True); [A.tube(ring(d, .05), .02, 4, 'black', closed=True) for d in (dep*.35, dep*.68)]
    for (a, b, h) in bars: A.beam(a, b, .05, .16, 'black') if h == 0 else A.tube([tuple(Vector(a).lerp(Vector(b), i/12)+Vector((0, h*math.sin(pi*i/12)**.7, 0))) for i in range(13)], .03, 5, 'black')


def funnel(out):
    """Her two uptakes. The fore one: her forward boiler rooms' great trunk out of the arch in her bridge, swept up and aft; close behind it the second trunk, narrowing aft; a head to each. The after one, broad
    ahead and fine aft, upright on its house. Steam pipes, waste pipes, walks and rails about them."""
    from hullform import spline
    A = P('Funnel'); out.append(A); M = 56; d_ = [0.0]
    for p, q in zip(FT_, FT_[1:]): d_.append(d_[-1]+math.dist(((p[0][0]+p[1][0])/2, (p[0][1]+p[1][1])/2), ((q[0][0]+q[1][0])/2, (q[0][1]+q[1][1])/2)))
    c = [spline(d_, [f(p) for p in FT_]) for f in (lambda p: p[0][0], lambda p: p[0][1], lambda p: p[1][0], lambda p: p[1][1], lambda p: p[2])]; END = d_[-1]
    def sec(u, e=0.0, drop=0.0):
        a, b = Vector((0, c[1](u), c[0](u))), Vector((0, c[3](u), c[2](u))); m, h = (a+b)/2, (a-b)/2; l = h.length; h = h/l; k = min(1, max(0, (u-END*.55)/(END*.45))); out_ = []
        for t in [2*pi*i/M for i in range(M)]:
            C, S = math.cos(t), math.sin(t); ex = lerp(.8, .74, k); w = c[4](u)*(1-.1*k*max(0, -S)); out_.append(tuple(m+Vector((math.copysign(abs(C)**ex, C)*(w+e), 0, 0))+h*(math.copysign(abs(S)**lerp(.8, .86, k), S)*(l+e))-Vector((0, drop, 0))))
        return out_
    # the trunk
    G = [sec(lerp(0, END-2.05, i/44)) for i in range(45)]; A.add([p for g in G for p in g], [((j+1)*M+i, j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M) for j in range(len(G)-1) for i in range(M)][::1], 'grey') if False else A.loft(G, 'grey', caps=False)
    for u in run_(.7, END-2.3, .82): A.tube(sec(u, .012), .026, 5, 'grey', closed=True)
    for i in range(0, M, 4): q = [sec(u, .008)[i] for u in run_(.1, END-2.2, .5)]; [A.beam(a, b, .06, .012, 'grey') for a, b in zip(q, q[1:])]
    ra = lambda d, e: sec(END-d, e); top = sec(END); ctr = lambda q: Vector((0, lerp(19.3, 18.65, q), lerp(9.15, 6.4, q))); wa = lambda q: 2.38*max(0, 1-abs(2*q-1)**2.4)**(1/2.2)
    bars = [(tuple(ctr(q)+Vector((-wa(q), -.2, 0))), tuple(ctr(q)+Vector((wa(q), -.2, 0))), 0) for q in run_(.08, .92, .14)]+[(tuple(ctr(.04)+Vector((x*(1), -.22, 0))), tuple(ctr(.96)+Vector((x, -.22, 0))), 0) for x in (-1.3, -.45, .45, 1.3)]+[(tuple(ctr(q)+Vector((-wa(q), 0, 0))), tuple(ctr(q)+Vector((wa(q), 0, 0))), .55) for q in (.2, .5, .8)]+[(tuple(ctr(0)+Vector((x, 0, 0))), tuple(ctr(1)+Vector((x, 0, 0))), .5) for x in (-1.2, 0, 1.2)]
    head(A, ra, 2.05, bars, None)
    # the second trunk behind it: broad ahead where the first shuts it, narrow and round aft
    def rb(y0, e=0.0, k=0.0):                                                              # its outline where its after edge stands at y0
        z1 = lerp(5.95, 7.9, min(1, max(0, (15.6-y0)/3.8))); z0 = lerp(1.35, 2.5, min(1, max(0, (17.5-y0)/7.5))**.8); f = lambda z: lerp(y0, y0+1.0*k, (z-z0)/(z1-z0)); o = [(1.0, z0+.02), (1.12, z0+.12)]+[(lerp(1.15, 2.32, t**.85), lerp(z0+.3, z1-.32, t)) for t in [i/8 for i in range(9)]]+[(2.28, z1-.1), (2.1, z1)]; o = [(0, z0-.12), (.55, z0-.08)]+o; o = full_(outset(o, e)) if e else full_(o); return [(x, f(z), z) for x, z in o]
    tilt = lambda y: min(1, max(0, (y-13.0)/3.0)); ys = run_(H1-.05, 15.45, .4)+[15.5]; A.loft([rb(y, 0, tilt(y)) for y in ys], 'grey', caps=False); [A.tube(rb(y, .012, tilt(y)), .026, 5, 'grey', closed=True) for y in run_(11.9, 15.0, .78)]; N = len(rb(12))
    for i in range(1, N, 3): q = [rb(y, .006, tilt(y))[i] for y in run_(H1, 15.4, .6)]; [A.beam(a, b, .06, .012, 'grey') for a, b in zip(q, q[1:])]
    A.tube(rb(H1+.05, .06), .06, 6, 'grey', closed=True); w2 = lambda z: lerp(1.1, 2.3, (z-1.6)/4.1)*.97; hy = lambda z: 17.5+(z-1.35)/4.6
    head(A, lambda d, e: rb(17.5-d, e, 1.0), 2.0, [((-w2(z), hy(z)-.2, z), (w2(z), hy(z)-.2, z), 0) for z in run_(1.9, 5.6, .42)]+[((x*.45, hy(1.5)-.22, 1.5), (x, hy(5.8)-.22, 5.8), 0) for x in (-1.6, -.55, .55, 1.6)]+[((-w2(z), hy(z), z), (w2(z), hy(z), z), .5) for z in (2.3, 3.4, 4.6)]+[((x*.45, hy(1.4), 1.4), (x, hy(5.85), 5.85), .45) for x in (-1.5, 0, 1.5)], None)
    # the after uptake
    def rc(y, e=0.0): z1, z0 = -1.45, lerp(-7.0, -6.75, min(1, max(0, (y-11)/7.6))); o = [(0, z0-.1), (.55, z0), (.95, z0+.32)]+[(lerp(1.0, 2.5, math.sin(t*pi/2)**.9), lerp(z0+.42, -3.4, t)) for t in [i/8 for i in range(1, 9)]]+[(2.5*math.cos(a), -3.4+(z1+3.4)*math.sin(a)) for a in [pi/2*i/9 for i in range(1, 10)]]; o = [(max(0, x), z) for x, z in o]; o = full_(outset(o, e)) if e else full_(o); return [(x, y, z) for x, z in o]
    A.loft([rc(H3-.05, .1), rc(H3+.12, .1), rc(H3+.14, 0)]+[rc(y) for y in run_(11.6, 16.5, .5)]+[rc(16.55)], 'grey', caps=False); [A.tube(rc(y, .012), .026, 5, 'grey', closed=True) for y in run_(12.0, 16.2, .8)]; N = len(rc(12))
    for i in range(0, N, 3): a, b = rc(H3+.2, .006)[i], rc(16.5, .006)[i]; A.beam(a, b, .06, .012, 'grey')
    w3 = lambda z: 2.5*math.sqrt(max(0, 1-((z+3.4)/1.95)**2))*.97 if z > -3.4 else lerp(1.0, 2.5, math.sin(max(0, (z+6.4)/3.0)*pi/2)**.9)*.97
    head(A, lambda d, e: rc(18.6-d, e), 2.05, [((-w3(z), 18.4, z), (w3(z), 18.4, z), 0) for z in run_(-6.2, -1.8, .44)]+[((x*.4, 18.38, -6.5), (x, 18.38, lerp(-1.6, -2.4, abs(x)/1.7)), 0) for x in (-1.7, -.6, .6, 1.7)]+[((-w3(z), 18.6, z), (w3(z), 18.6, z), .55) for z in (-5.6, -4.3, -3.0)]+[((x*.35, 18.6, -6.6), (x, 18.6, lerp(-1.5, -2.2, abs(x)/1.6)), .5) for x in (-1.6, 0, 1.6)], None)
    # what climbs them: her boilers' steam pipes up the sides of the sweep, the galley's and the auxiliaries' behind; rungs; walks round the sweep with their rails
    for s in (1, -1):
        for f, r, u0, u1, y1 in ((.1, .17, 1.6, END*.72, 17.6), (-.28, .14, 2.0, END*.66, 16.9), (.42, .1, 1.3, END*.78, 18.4)):
            def at(u, f=f, r=r): a, b = Vector((0, c[1](u), c[0](u))), Vector((0, c[3](u), c[2](u))); m = (a+b)/2+(a-b)/2*f; return (s*(c[4](u)*max(.2, 1-abs(f)**2.5)**.4+r+.1), m.y, m.z)
            q = [at(lerp(u0, u1, i/12)) for i in range(13)]; e = q[-1]; q = [(q[0][0]+s*.1, SD+.05, q[0][2]+.4), (q[0][0]+s*.05, q[0][1]-.5, q[0][2]+.35)]+q+[(e[0], (e[1]+y1)/2+.2, e[2]-.4), (e[0], y1, e[2]-.55)]; steam(A, q, r, .4, 1.8, sec=12)
        for x, z, r, y1 in ((1.35, 1.35, .13, 17.9), (.75, .95, .1, 18.3), (1.25, -7.0, .13, 19.2), (.55, -7.35, .16, 19.5), (2.0, -6.2, .09, 18.2)): steam(A, [(s*x, H1 if z > 0 else H3, z), (s*x, y1, z)], r, .3, 1.7, sec=12); [A.beam((s*x, v, z), (s*x*.85, v, z+(.55 if z > 0 else .5)), .05, .05, 'grey') for v in (12.6, 14.6, 16.4)]
        # the walks: one out from her bridge along the shoulder of the trunk, one round its front under the cap
        for k in range(16): u = lerp(1.4, END*.74, k/15); a = sec(u, .0); p = a[round(M*.18) if s > 0 else M//2-round(M*.18)]; A.tube([(p[0]-s*.18, p[1]+.02, p[2]), (p[0]-s*.18, p[1]+.16, p[2]), (p[0]+s*.18, p[1]+.06, p[2]), (p[0]+s*.18, p[1]-.1, p[2])], .015, 4, 'rail')
        q = [sec(u, .0)[round(M*.13) if s > 0 else M//2-round(M*.13)] for u in run_(1.6, END*.74, .5)]; A.tube([(x+s*.05, y+.85, z) for x, y, z in q], .02, 5, 'rail'); A.tube([(x+s*.05, y+.45, z) for x, y, z in q], .014, 4, 'rail'); [A.rod((x, y-.05, z), (x+s*.05, y+.85, z), .018, 4, 'rail') for x, y, z in q[::2]]
        A.rungs(s*2.52, H3+.3, 16.4, -3.4, 'x+' if s > 0 else 'x-', .4, .33, .12)
        for v, u in ((14.6, None),): A.tube([(x, y, z) for x, y, z in rc(14.0, .16)][2 if s > 0 else N//2:(N//2-1) if s > 0 else N-2], .02, 5, 'rail')
    for u, w in ((END*.6, .75), (END*.8, .7)):                                               # platforms of grating round its front
        a, b = sec(u, .02), sec(u, w); K = M//2; I = [i for i in range(M) if .06*M <= i <= .44*M]; y = max(p[1] for p in a)-1.0; ina = [(a[i][0], a[i][2]) for i in I]; oub = [(b[i][0], b[i][2]) for i in I]; z_ = lambda pt: pt; f = ina+oub[::-1]; ring_ = [(x, a[i][1]) for i, (x, _) in zip(I, ina)]
        A.add([(a[i][0], a[i][1], a[i][2]) for i in I]+[(b[i][0], b[i][1]-.05, b[i][2]) for i in I], [q for i in range(len(I)-1) for q in ((i, i+1, len(I)+i+1, len(I)+i), (len(I)+i, len(I)+i+1, i+1, i))], 'dark'); A.tube([(b[i][0], b[i][1]-.05, b[i][2]) for i in I], .035, 5, 'grey'); [A.tube([(b[i][0], b[i][1]+h, b[i][2]) for i in I], .016, 4, 'rail') for h in (.45, .9)]; [A.rod((b[i][0], b[i][1]-.05, b[i][2]), (b[i][0], b[i][1]+.9, b[i][2]), .02, 4, 'rail') for i in I[::3]]; [A.beam(a[i][:1]+(a[i][1]-.5,)+a[i][2:], (b[i][0], b[i][1]-.08, b[i][2]), .05, .06, 'grey') for i in I[::3]]


def full_(o): return o+[(-x, z) for x, z in reversed(o) if abs(x) > 1e-6]


# ---- the platforms about her uptakes: light guns, searchlights, her after director -----------------------------------------------------------------------
def oct_(x, z, R, n=8, a0=.5): return [(x+R*math.sin(2*pi*(i+a0)/n), z+R*math.cos(2*pi*(i+a0)/n)) for i in range(n)]


def gun_cup(A, s, x, y, z, R, n=16, floor=1.0, wall=1.05, open_=None, a0=0.0):
    """A light gun's cup on its platform: floor, screen with its lip and knees, the ring it turns on, ready lockers."""
    o = oct_(s*x, z, R, n, a0); plate(A, o, y, 'deck', .1); screen(A, o, y-.1, y+wall, .55, closed=True, plates=R > 1.8); A.lathe([(floor, 0), (floor, .025), (floor-.1, .03)], s*x, y-.005, z, 'y', 32, 'grey'); m = 8
    for k in range(m): a = 2*pi*(k+.5)/m; e = R*.93; knee(A, (s*x+.3*math.sin(a), z+.3*math.cos(a)), (s*x+e*math.sin(a), z+e*math.cos(a)), y-.1, .62, .04, R > 1.5, .08)
    A.lathe([(.45, y-.1), (.42, y-.6), (.3, y-.85)], s*x, 0, z, 'y', 20, 'grey')
    for a in ((2.4, -2.4) if R > 1.6 else (2.6,)): ready_box(A, s*x+(R-.42)*math.sin(s*a), y, z+(R-.42)*math.cos(a), .6, .5, .4, s*a)


def gun_platforms(out):
    A = P('Gun_Platforms'); out.append(A)
    for s in (1, -1):
        x, y, z, _ = A2[1]; gun_cup(A, s, x, y, z, 1.72); q = S_([(2.9, 7.5), (3.9, 7.9), (3.7, 10.4), (2.5, 9.8)], s); plate(A, q, H1+.1 if False else y, 'deck', .09); lines_on(A, S_([(2.95, 7.6), (3.9, 7.95)], s), y, h=.95, every=.9)
        for e, f in ((1.0, 1.0), (1.0, -1.0)): A.tube([(s*(x+.9*e), SD, z+f), (s*(x+.7*e), y-.35, z+.75*f)], .1, 10, 'grey'); A.lathe([(.24, 0), (.24, .05), (.14, .12)], s*(x+.9*e), SD, z+f, 'y', 14, 'grey')
        A.rod((s*(x+.9), SD+.3, z-1), (s*(x+.72), y-.6, z+.78), .035, 6, 'grey'); A.rod((s*(x+.9), SD+.3, z+1), (s*(x+.72), y-.6, z-.78), .035, 6, 'grey'); A.beam((s*3.0, y-.2, z), (s*x, y-.2, z), .1, .22, 'grey')
        # the walk that slants aft from it over her boiler rooms to the middle house
        for z0, z1, x0, x1 in ((7.55, 1.35, 3.35, 2.55),):
            q = S_([(x1-.45, z1), (x1+.45, z1), (x0+.45, z0), (x0-.45, z0)], s); A.prism(q, y-.06, y, 'dark'); [A.tube([(s*(x0+e), y-.05, z0), (s*(x1+e), y-.05, z1)], .05, 5, 'grey') for e in (-.47, .47)]; lines_on(A, [(s*(x0+.47), z0), (s*(x1+.47), z1)], y, h=.95, every=1.1)
        x, y, z, _ = A2[2]; gun_cup(A, s, x, y, z, 1.7); q = S_([(2.9, -6.2), (3.7, -6.0), (3.7, -3.4), (2.9, -3.2)], s); plate(A, q, y, 'deck', .09)
        for f in (-1, 1): A.tube([(s*(x+.75), GH, z+.95*f), (s*(x+.6), y-.35, z+.7*f)], .09, 10, 'grey')
        A.rod((s*(x+.75), GH+.2, z-.95), (s*(x+.6), y-.5, z+.72), .03, 6, 'grey'); A.rod((s*(x+.75), GH+.2, z+.95), (s*(x+.6), y-.5, z-.72), .03, 6, 'grey')
        # the long low house abreast her after uptake: a triple on its lid, a single ahead of it
        o = S_([(4.75, -5.75), (8.3, -5.75), (8.45, -4.9), (8.45, .4), (7.7, 1.0), (4.75, 1.0)], s); A.wall(o, SD-.03, GH-.05, .05, closed=True); plate(A, outset(o, .06, True), GH, 'deck', .09); lid = Line(S_([(8.45, -4.9), (8.45, .4)], s)); seams(A, lid, SD+.02, GH-.1, 1.05, laps=(SD+1.0,)); lines_on(A, S_([(5.0, -5.65), (8.25, -5.65), (8.37, -4.9), (8.37, .4), (7.65, .92)], s), GH, h=.95, every=1.2)
        for t in (-4.0, -.9): A.push(T(s*8.48, SD+.1, t) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .68, 1.55); A.pop()
        for t in (-3.0, -2.2, -.0): A.push(T(s*8.48, 8.5, t) @ RY(s*pi/2)); A.port(0, 0, 0, 'z+', .15); A.pop()
        A.lathe([(1.12, 0), (1.12, .03), (1.0, .035)], s*A3[0][0], GH-.005, A3[0][2], 'y', 34, 'grey'); A.lathe([(.7, 0), (.7, .03), (.6, .035)], s*A1[7][0], GH-.005, A1[7][2], 'y', 26, 'grey'); [ready_box(A, s*5.15, GH, z_, .8, .6, .45, s*pi/2) for z_ in (-2.6, -1.6)]; A.rungs(s*7.0, SD+.2, GH, -5.78, 'z-', .4, .33, .12)
        # by her after director
        x, y, z, _ = A3[1]; gun_cup(A, s, x, y, z, 2.02, 8, 1.1, 1.05, a0=.5); A.lathe([(.8, SD), (.8, SD+.08), (.6, SD+.18), (.6, 9.4), (.95, 10.5)], s*x, 0, z, 'y', 26, 'grey'); [pu(A, T(s*x, 0, z) @ RY(2*pi*k/8)) or web(A, [(.6, 9.0), (1.7, y-.12), (.6, y-.12)], .04) or A.pop() for k in range(8)]; A.push(T(s*x, 0, z) @ RY(s*2.6)); A.rungs(0, SD+.3, y-.2, .62, 'z+', .4, .33, .12); A.pop()
        for i, (x, v, z, a) in enumerate(A1):
            if i in (7,): continue
            v = U(x, z) if v is None else v; A.lathe([(.7, -.03), (.7, .03), (.6, .035)], s*x, v, z, 'y', 26, 'grey'); ready_box(A, s*(x-.95*math.sin(a)), v-.01, z-.95*math.cos(a), .55, .45, .36, s*a)


def lamps(out):
    """Her four big searchlights: the fore pair on drums at the edge of her shelter deck between her uptakes, the after pair on lattice towers abaft the after one, a bridge between the two."""
    A = P('Searchlight_Towers'); out.append(A)
    ped = lambda x, y, z: (A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .28), (.52, .34), (.52, .42), (0, .42)], x, y-.01, z, 'y', 28, 'grey'), A.bolts(10, .56, x, y+.05, z, r=.018))
    for s in (1, -1):
        x, z = s*7.05, 2.35; A.lathe([(1.12, SD-.02), (1.12, SD+.08), (1.02, SD+.14), (1.02, 9.5), (1.1, 9.62), (1.32, 10.2), (1.4, LF-.1), (1.4, LF), (0, LF)], x, 0, z, 'y', 44, 'grey'); [A.ring(1.03, .02, x, v, z, 'y', 44, 5, 'grey') for v in (7.9, 8.8)]; [pu(A, T(x, 0, z) @ RY(2*pi*k/10)) or strap(A, .08, 2.3, 0, 8.4, 1.01, .02) or web(A, [(1.06, 9.4), (1.36, LF-.12), (1.06, LF-.3)], .03) or A.pop() for k in range(10)]
        A.push(T(x, 0, z) @ RY(-s*pi/2)); A.door(0, SD+.12, 1.0, 'z+', .56, 1.5); A.pop(); A.push(T(x, 0, z) @ RY(s*.3)); A.rungs(0, SD+.3, LF, 1.02, 'z+', .36, .33, .12); A.port(.0, 9.2, 1.0, 'z+', .13) if False else None; A.pop(); lines_on(A, ring_of(x, z, 1.32, .15, 2*pi-.15, 24), LF, h=.95, every=.85); tread(A, ring_of(x, z, 1.3, n=20), LF, .36); ped(x, LF, z); LAMPS.append(('sl_jpn110', x, LF+.42, z, s))
        x, z = s*3.0, -8.75; b = SD; legs = [((x+q*1.0, b-.02, z+e*.95), (x+q*.62, LA-.7, z+e*.62)) for q in (-1, 1) for e in (-1, 1)]; at = lambda l_, v: tuple(lerp(l_[0][k], l_[1][k], (v-b)/(LA-.7-b)) for k in range(3))
        for l_ in legs: A.tube([l_[0], l_[1]], .09, 9, 'grey'); A.lathe([(.24, 0), (.24, .05), (.13, .12)], l_[0][0], b-.01, l_[0][2], 'y', 12, 'grey')
        lv = (b+.3, 8.6, 9.8, 10.9, LA-.8)
        for v0, v1 in zip(lv, lv[1:]):
            for i, j in ((0, 1), (2, 3), (0, 2), (1, 3)): A.rod(at(legs[i], v0), at(legs[j], v1), .03, 5, 'grey'); A.rod(at(legs[j], v0), at(legs[i], v1), .03, 5, 'grey'); A.rod(at(legs[i], v1), at(legs[j], v1), .045, 6, 'grey')
        A.lathe([(.75, LA-.85), (1.0, LA-.65), (1.36, LA-.18), (1.42, LA-.1), (1.42, LA), (0, LA)], x, 0, z, 'y', 40, 'grey'); [pu(A, T(x, 0, z) @ RY(2*pi*k/10)) or web(A, [(.78, LA-.8), (1.4, LA-.12), (1.0, LA-.12)], .03) or A.pop() for k in range(10)]; screen(A, ring_of(x, z, 1.4, n=22), LA-.04, LA+.9, .6, closed=True, plates=False); tread(A, ring_of(x, z, 1.3, n=20), LA, .36); ped(x, LA, z); LAMPS.append(('sl_jpn110', x, LA+.42, z, s)); A.push(T(x, 0, z) @ RY(s*pi/2)); A.rungs(0, b+.3, LA-.4, 1.02, 'z+', .36, .33, .1); A.pop()
    A.prism([(-1.7, -9.1), (1.7, -9.1), (1.7, -8.4), (-1.7, -8.4)], LA-.1, LA, 'dark'); [lines_on(A, [(-1.65, z), (1.65, z)], LA, h=.95, every=1.1) for z in (-9.08, -8.42)]; [A.beam((-1.7, LA-.16, z), (1.7, LA-.16, z), .06, .16, 'grey') for z in (-9.1, -8.4)]


def after_director(out):
    """The tower abaft her uptakes with her second director for her main battery on its head."""
    A = P('After_Director'); out.append(A); z = ZD; o = oct_(0, z, 1.95, 12); A.wall(o, SD-.03, G2-.05, .05, closed=True); seams(A, Line(o+o[:1]), SD+.05, G2-.15, .95, laps=(8.5, 9.9)); plate(A, [(x*1.12, ZD+(zz-ZD)*1.12) for x, zz in o], G2, 'deck', .1); lines_on(A, [(x*1.1, ZD+(zz-ZD)*1.1) for x, zz in oct_(0, z, 1.95, 12)][4:9], G2, h=.95, every=.9)
    for s in (1, -1):
        A.beam((s*1.6, G2-.14, z), (s*2.4, G2-.14, z), 1.1, .12, 'grey'); A.push(T(0, 0, z) @ RY(s*pi/2)); [A.port(e, v, 1.88, 'z+', .15) for e in (-.3, .3) for v in (8.9, 10.4)]; A.pop(); A.push(T(0, 0, z) @ RY(pi+s*.5)); A.port(0, 10.2, 1.88, 'z+', .15); louvre(A.push(T(0, 8.6, 1.9)) or A, .7, .9); A.pop(); A.pop(); knee(A, (s*1.8, z-.5), (s*2.6, z-.5), G2-.1, .7, .045, True, .1)
    A.push(T(0, 0, z) @ RY(pi)); A.door(0, SD+.1, 1.89, 'z+', .68, 1.55); A.rungs(.0, 9.2, G2, 1.9, 'z+', .4, .33, .12); A.pop()
    A.lathe([(1.62, G2), (1.62, G2+.08), (1.5, G2+.16), (1.5, DY-.35), (1.62, DY-.22), (1.85, DY-.1), (1.85, DY), (0, DY)], 0, 0, z, 'y', 48, 'grey'); [A.ring(1.51, .02, 0, v, z, 'y', 48, 5, 'grey') for v in (12.2, 13.0)]; [pu(A, T(0, 0, z) @ RY(2*pi*k/12)) or strap(A, .08, 2.0, 0, 12.6, 1.49, .02) or web(A, [(1.5, DY-.7), (1.83, DY-.1), (1.5, DY-.1)], .03) or A.pop() for k in range(12)]
    A.push(T(0, 0, z) @ RY(pi-.6)); A.door(0, G2+.18, 1.48, 'z+', .56, 1.45); A.pop(); lines_on(A, ring_of(0, z, 1.78, .1, 2*pi-.1, 30), DY, h=.9, every=.9); A.push(T(0, DY, z) @ RY(pi) @ Matrix.Diagonal((.93, .98, .93, 1))); director(A, 0, 0, 0); A.pop(); [A.lathe([(.05, 0), (.04, 1.6), (0, 1.62)], s*1.72, DY, z-.2, 'y', 8, 'grey') for s in (1, -1)]


# ---- her boats, the deck for her aeroplanes ----------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):                                                                     # a nine-metre cutter either side of her bridge, at its davits
        x, z, y = s*8.35, 19.3, SD+.52; open_boat(A, x, y, z, 9.0, 2.35, .9, 0, mat='grey'); chocks(A, x, SD, z, 9.0, 2.35, .9, 0, .5, True)
        for e in (-3.9, 3.9): hx, hy = davit(A, s, s*(ME(z+e)-.55), SD, z+e, 1.35, 4.1, None, 0.0); fall(A, (hx, hy-.1, z+e), (hx-s*.6, y+1.5, z+e*.93), 3)
        A.rod((s*(ME(z)-.5), SD+3.4, z-3.9), (s*(ME(z)-.5), SD+3.4, z+3.9), .013, 3, 'rail')
    # the beams across the well, the walks between them, the boats that stand there: a twelve-metre launch, an eleven-metre motor boat either side
    for z in (-15.9, -17.7, -19.5, -21.3, -23.1, -24.9): w = 5.15 if z > -17 else 6.1 if z > -18.5 else 6.85 if z > -20.7 else 7.8; [A.beam((-w, SD-.12+e, z), (w, SD-.12+e, z), t, .03, 'grey') for e, t in ((.1, .24), (-.12, .24))]; A.beam((-w, SD-.13, z), (w, SD-.13, z), .03, .22, 'grey'); [A.tube([(q, U(q, z), z), (q, SD-.22, z)], .08, 9, 'grey') for q in (-5.6, -2.0, 2.0, 5.6)] if z < -17 else [A.tube([(q, U(q, z), z), (q, SD-.22, z)], .08, 9, 'grey') for q in (-2.0, 2.0)]
    for x in (-1.95, 1.95, -5.55, 5.55): z0 = WELL if abs(x) < 3 else -17.7; A.beam((x, SD-.1, z0), (x, SD-.1, -25.7), .08, .16, 'grey'); grating(A, x-.22, x+.22, -25.6, z0-.05, SD, .22, 'z', 'dark', .04)
    open_boat(A, 0, SD+.4, -20.7, 11.8, 3.1, 1.3, pi if False else 0, power=True, cover=False); chocks(A, 0, SD, -20.7, 11.8, 3.1, 1.3, 0, .4, True)
    for s in (1, -1): motor_boat(A, s*3.75, SD+.4, -20.0, 0, 11.0, 2.7, 1.45); chocks(A, s*3.75, SD, -20.0, 11.0, 2.7, 1.45, 0, .4, True); mushroom(A, s*7.7, U(7.7, -22), -22.6, .28, .85); hatch(A, s*4.0, U(4, -26.4), -26.6, .85, 1.2)


AC = [(4.55, -43.9), (5.2, -41.9), (8.95, -35.8), (9.45, -31.6), (9.55, -26.0), (4.35, -25.65), (1.6, -27.4)]
TTB = [(6.0, -26.9), (6.0, -34.3)]
def aircraft_deck(out):
    """The deck for her aeroplanes, held up over her upper deck on pillars: rails and turntables let into it in a great X, the columns her catapults stand on out over her side, petrol gear along its edges."""
    A = P('Aircraft_Deck'); out.append(A); y = SD; o = [(4.3, -45.6)]+AC; deck_plate(A, mirror(o), y, .1, 'deck'); [A.tube([(s*x, y-.06, z) for x, z in AC], .06, 6, 'grey') for s in (1, -1)]
    for z in run_(-43.6, -28.0, 1.7): w = lerp(5.0, 8.95, min(1, (z+42.2)/6.4)) if z < -35.8 else 9.3; w = max(4.6, w); A.tube([(-w, y+.004, z), (w, y+.004, z)], .012, 4, 'grey'); A.beam((-w+.1, y-.2, z), (w-.1, y-.2, z), .08, .2, 'grey')
    for x in (-3.4, 0, 3.4): A.tube([(x, y+.004, -44), (x, y+.004, -27.6)], .012, 4, 'grey')
    for s in (1, -1):
        for x, z in ((9.2, -28.6), (9.2, -31.4), (8.75, -34.2), (8.1, -36.9), (6.6, -39.4), (5.4, -41.6), (5.2, -29.0), (5.2, -34.0), (4.6, -38.4)): A.tube([(s*x, U(x, z), z), (s*x, y-.12, z)], .09, 10, 'grey'); A.lathe([(.2, 0), (.2, .05), (.12, .1)], s*x, U(x, z)-.01, z, 'y', 12, 'grey'); knee(A, (s*x, z), (s*x, z-.55), y-.12, .55, .04, False, .06); knee(A, (s*x, z), (s*x, z+.55), y-.12, .55, .04, False, .06)
        # the rails: troughs of plate cross-ribbed, from turntable to turntable and out to her catapults
        tr = lambda a, b, w=.62: track(A, (s*a[0], a[1]), (s*b[0], b[1]), y, w)
        tr((0, -30.6), (4.95, -27.35)); tr((0, -30.6), (4.95, -33.85)); tr(TTB[0], (6.0, -33.3)); tr((TTB[0][0]+.9, -26.6), (8.5, -26.35)) if False else None; tr((6.55, -35.1), (7.5, -38.0)); tr((7.0, -33.7), (8.6, -31.5)); tr((6.0, -27.8), (6.0, -29.0)) if False else None
        for x, z in TTB: turntable(A, s*x, y, z)
        A.box(2.0, .16, 1.35, s*3.9, y+.07, -30.6, .03, 'grey'); lines_on(A, [(s*3.9+e, -30.6+f) for e, f in ((-1.05, -.75), (1.05, -.75), (1.05, .75), (-1.05, .75), (-1.05, -.6))], y, h=.8, wires=1, every=.95)
        # her catapult's column: from her upper deck out over her side, a cone under it
        x, z = 9.05, CZ_; R = 1.35; A.lathe([(R, 4.6), (R, CY_-.35), (R+.18, CY_-.22), (R+.18, CY_), (0, CY_)], s*x, 0, z, 'y', 44, 'grey'); A.bolts(24, R+.1, s*x, CY_, z, r=.026); [A.ring(R+.012, .022, s*x, v, z, 'y', 44, 5, 'grey') for v in (5.4, 6.4, 7.3)]; [pu(A, T(s*x, 0, z) @ RY(2*pi*k/12)) or strap(A, .08, 2.6, 0, 6.2, R-.01, .02) or A.pop() for k in range(12)]
        G = []; N = 28; am = 1.7
        for t in [i/9 for i in range(10)]:
            v = lerp(4.75, 3.15, t); row = []
            for a in [lerp(-am, am, i/N) for i in range(N+1)]: rx, rz = x+R*math.cos(a), R*math.sin(a); qz = z+rz*(1-t)**.75; h = hs(qz, v)-.05; row.append((s*max(h, lerp(rx, h, t**.95)), v, qz))
            G.append(row)
        A.add([p for g in G for p in g], [((j*(N+1)+i, j*(N+1)+i+1, (j+1)*(N+1)+i+1, (j+1)*(N+1)+i) if s > 0 else ((j+1)*(N+1)+i, (j+1)*(N+1)+i+1, j*(N+1)+i+1, j*(N+1)+i)) for j in range(9) for i in range(N)], 'grey'); [A.tube([(g[i][0]+s*.012, g[i][1], g[i][2]) for g in G], .018, 4, 'grey') for i in (6, 10, 14, 18, 22)]
        A.beam((s*8.0, y-.1, z), (s*6.2, y-.1, z), .9, .1, 'grey'); A.push(T(s*x, 0, z) @ RY(-s*pi/2)); A.door(0, 5.2, R-.03, 'z+', .56, 1.4); A.pop()
        # along its edges
        lines_on(A, S_([(4.47, -43.6), (5.12, -41.9), (8.85, -35.8), (9.35, -31.6), (9.45, -28.4)], s), y, h=.95, every=1.35); lines_on(A, S_([(4.4, -25.75), (1.62, -27.32)], s)[::-1], y, h=.95, every=1.2)
        for x, z, r, h in ((3.0, -41.0, .28, .85), (7.7, -35.6, .28, .8)): mushroom(A, s*x, y, z, r, h)
        A.locker(s*3.6, y, -36.4, 1.6, .8, .6, s*pi/2, 'grey'); A.locker(s*1.4, y, -43.4, 1.4, .7, .55, 0, 'grey'); hosereel(A, s*3.6, y, -39.0, s*pi/2, .36, .56); A.lathe([(.26, 0), (.26, .85), (.2, .95), (.08, 1.0), (.08, 1.08), (0, 1.08)], s*8.2, y, -33.0, 'y', 18, 'grey')
        ladderway(A, s*7.3, -41.3, U(7.3, -41.3)+.02, -38.6, y, .6)
    turntable(A, 0, y, -30.6)
    for q, z in ((-1, -36.9), (1, -38.4)): track(A, (0, -31.6), (0, -36.5), y, .62) if q > 0 else None
    # the house round her fourth barbette, flush with it
    o = [(3.6, HOUSE), (4.3, -49.4), (4.55, -43.9), (4.3, BAYS)]; f = mirror(o); A.wall(f, lambda x, z: U(x, z)-.05, SD-.06, .06, closed=True); deck_plate(A, mirror([(3.6, HOUSE), (4.3, -49.4), (4.5, -45.5)]), SD, .1, 'deck')
    for s in (1, -1):
        W = lambda z: lerp(4.3, 4.55, (z+49.4)/5.5)
        for z in run_(-49.2, -44.0, 1.05): A.push(T(s*(W(z)+.03), 6.05, z) @ RY(s*pi/2)); strap(A, .09, 2.0, 0, 0, 0, .014); [stud(A, e, v, .012, .012, .012) for v in run_(-.9, .9, .26) for e in (-.028, .028)]; A.pop()
        for z in (-46.1,): A.push(T(s*(W(z)+.03), U(4.4, z)+.1, z) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .68, 1.55); A.pop()
        for z in (-44.7, -47.4, -48.4): A.push(T(s*(W(z)+.03), 6.3, z) @ RY(s*pi/2)); A.port(0, 0, 0, 'z+', .15); A.pop()
        lines_on(A, S_([(3.5, HOUSE+.1), (4.22, -49.4), (4.45, -44.2)], s), SD, h=.95, every=1.2); A.push(T(s*2.4, 0, HOUSE-.04) @ RY(pi)); A.door(0, U(2.4, HOUSE)+.1, 0, 'z+', .68, 1.55); A.pop(); raft(A, s*4.62, 5.6, -45.4 if False else -43.0, s*pi/2, 1.8, 1.2) if False else None


CZ_, CY_ = -24.9, 8.0
def turntable(A, x, y, z, R=.98): A.lathe([(R, 0), (R, .05), (R-.07, .07), (0, .07)], x, y, z, 'y', 40, 'grey'); A.lathe([(R-.14, .1), (0, .1)], x, y, z, 'y', 36, 'deck'); A.bolts(16, R-.05, x, y+.07, z, r=.02); [A.beam((x+e, y+.12, z-R*.85), (x+e, y+.12, z+R*.85), .07, .07, 'dark') for e in (-.3, .3)]
def track(A, a, b, y, w):
    """A run of her aeroplanes' trolley rails: the two rails on their cross-ribbed plates."""
    d = Vector((b[0]-a[0], 0, b[1]-a[1])); l = d.length; A.push(T(a[0], y, a[1]) @ RY(math.atan2(d.x, d.z))); A.box(w*2.0, .05, l, 0, .02, l/2, .01, 'grey'); [A.beam((e, .08, 0), (e, .08, l), .07, .07, 'dark') for e in (-.3, .3)]; [A.cube(w*2.0, .035, .06, 0, .055, z, 'grey') for z in run_(.12, l-.1, .34)]; [A.beam((e, .06, 0), (e, .06, l), .04, .04, 'grey') for e in (-w, w)]; A.pop()


# ---- her masts ------------------------------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    """Her foremast, astride the sweep of her uptake: a tapering tower of plate on two legs, its after pair carried down to her shelter deck; a stage on its head, two light legs on to the head of it with the
    mattress that searched the sky, the slanting yards, and behind it the ladder of her other set."""
    M_ = P('Foremast'); out.append(M_); y0, y1 = P2+.02, 22.2; c0 = [(1.75, 12.85), (1.75, 14.98)]; c1 = [(.78, 13.55), (.78, 14.75)]; at = lambda k, q: (lerp(c0[k][0], c1[k][0], q), lerp(y0, y1, q), lerp(c0[k][1], c1[k][1], q)); full4 = lambda q, e=0.0: [(x+e, y, z-e) for x, y, z in [at(0, q)]]+[(x+e, y, z+e) for x, y, z in [at(1, q)]]+[(-x-e, y, z+e) for x, y, z in [at(1, q)]]+[(-x-e, y, z-e) for x, y, z in [at(0, q)]]
    M_.loft([full4(q) for q in (0, .25, .5, .75, .992)], 'grey'); [M_.tube(full4(q, .01), .03, 5, 'grey', closed=True) for q in (.02, .13, .26, .4, .54, .68, .82, .97)]
    for k in range(4): M_.tube([full4(q, .0)[k] for q in (0, 1)], .06, 8, 'grey')
    for s in (1, -1):
        K = Skin([(y0, [(1.75, 12.85), (1.75, 14.98)]), (y1, [(.78, 13.55), (.78, 14.75)])])
        for y, t in ((15.6, .3), (15.6, .7), (17.6, .5), (20.2, .5)): M_.push(K.frame(y, t, s, .015)); M_.port(0, 0, 0, 'z+', .15); M_.pop()
        for t in (.36, .66): [stud(M_.push(K.frame(y, t, s, .0)) or M_, 0, 0, 0, .013, .013) or M_.pop() for y in run_(y0+.2, y1-.2, .28)]; M_.tube([tuple(K.frame(y, t, s, .004) @ Vector((0.06, 0, 0))) for y in run_(y0, y1, .8)], .014, 4, 'grey')
        M_.push(K.frame(18.8, .5, s, .0)); louvre(M_, .7, .9); M_.pop()
        a = at(0, .02); b = (s*3.0, SD-.02, 13.35); M_.tube([(s*a[0], a[1], a[2]), b], .17, 14, 'grey'); M_.lathe([(.38, 0), (.38, .08), (.24, .22)], *b, 'y', 20, 'grey'); [M_.ring(.18, .025, *[lerp(p, q, t) for p, q in zip((s*a[0], a[1], a[2]), b)], 'y', 14, 5, 'grey') for t in (.3, .6)]
        M_.tube([(s*1.72, P2-.1, 14.95), (s*2.6, P2-1.4, 15.12)], .09, 8, 'grey'); knee(M_, (s*1.7, 14.9), (s*1.7, 13.0), P2+.02, .001, .05, False, .01) if False else None
    M_.push(T(0, 0, 0)); fa = lambda q: (lerp(12.85, 13.55, q)); [M_.tube([(-.18, lerp(y0, y1, q), fa(q)-.01), (-.18, lerp(y0, y1, q), fa(q)-.16), (.18, lerp(y0, y1, q), fa(q)-.16), (.18, lerp(y0, y1, q), fa(q)-.01)], .014, 4, 'rail') for q in run_(.04, .97, .042)]; M_.pop()
    M_.push(T(0, y0+.1, 12.86) @ RY(pi) @ RX(-.09)); M_.door(-.95, 0, 0, 'z+', .56, 1.45); M_.pop()
    # its head's stage; the two light legs on
    q = [(1.0, 12.6), (1.5, 13.0), (1.5, 15.0), (1.0, 15.5)]; o = mirror(q); plate(M_, o, y1, 'grey', .08); lines_on(M_, o+o[:1], y1, h=.92, every=.9); [knee(M_, (s*.7, z), (s*1.45, z), y1-.08, .7, .04, True, .08) for s in (1, -1) for z in (13.3, 14.7)]; [big_glasses(M_, s*1.1, y1, 14.8, s*.9, .2) for s in (1, -1)]
    H_ = 27.4; [M_.tube([(s*.62, y1, 14.55), (s*.14, H_, 14.15)], .11, 12, 'grey') for s in (1, -1)]; M_.tube([(0, y1, 13.3), (0, H_-.3, 13.95)], .1, 12, 'grey')
    for v in (23.4, 24.7, 26.0): k = (v-y1)/(H_-y1); w = lerp(.62, .14, k); zf, za = lerp(14.55, 14.15, k), lerp(13.3, 13.95, k); M_.rod((-w, v, zf), (w, v, zf), .045, 6, 'grey'); [M_.rod((s*w, v, zf), (0, v, za), .045, 6, 'grey') for s in (1, -1)]
    M_.tube([(0, H_-1.4, 14.1), (0, 29.6, 14.05)], .07, 10, 'grey'); M_.lathe([(.1, 0), (.1, .06), (0, .14)], 0, 29.58, 14.05, 'y', 10, 'grey'); M_.lathe([(.4, H_-1.75), (.55, H_-1.6), (.55, H_-1.5), (0, H_-1.5)], 0, 0, 14.25, 'y', 20, 'grey'); fn.radar21(M_, 0, H_-1.5, 14.55, 3.0, 1.7, 0.0, False)
    fn.radar13(M_, 0, 22.3, 12.5, 3.9, pi); [M_.beam((0, v, 12.6), (0, v, 13.5), .06, .08, 'grey') for v in (23.0, 25.6)]
    for s in (1, -1):
        a, b = Vector((s*.4, 23.2, 14.6)), Vector((s*5.8, 25.7, 15.1)); p = lambda t: a+(b-a)*t; M_.tube([a, p(.5), b], .065, 9, 'grey'); M_.rod((s*.3, 25.6, 14.3), tuple(p(.6)), .02, 5, 'rail'); [M_.lathe([(.02, 0), (.06, -.06), (.06, -.2), (0, -.25)], *(p(t)-Vector((0, .06, 0))), 'y', 8, 'dark') for t in (.35, .5, .65, .8, .97)]; M_.lathe([(.08, 0), (.1, .05), (.1, .2), (0, .27)], *(b+Vector((0, .05, 0))), 'y', 10, 'brass')
    us.yard_on(M_, 28.6, 14.05, 1.3, .035, (.5, .9)); M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, y1+.5, 15.7, 'y', 14, 'brass'); M_.beam((0, y1+.46, 15.4), (0, y1+.46, 15.75), .16, .05, 'grey')


MZ = -39.4
def mainmast(out):
    """Her mainmast at the after end of her aircraft deck: a stout post, the crane's king post as well, two legs spread abaft it, rungs all the way up between them; the crane's cab-like head, a lamp's stage,
    the pole and its yards and gaff; the long lattice jib that lies forward over her aeroplanes."""
    M_ = P('Mainmast'); out.append(M_); b = SD; J = 21.9; M_.tube([(0, b-.05, MZ), (0, 27.0, MZ)], .38, 22, 'grey'); M_.lathe([(.78, 0), (.78, .1), (.5, .3)], 0, b, MZ, 'y', 26, 'grey'); M_.bolts(12, .68, 0, b+.1, MZ, r=.025); [M_.ring(.4, .03, 0, v, MZ, 'y', 24, 5, 'grey') for v in (9.4, 11.4, 14.4, 17.0, 19.6)]
    lg = lambda s, v: Vector((s*lerp(2.25, .42, (v-b)/(J-b)), v, lerp(-41.95, MZ-.62, (v-b)/(J-b))))
    for s in (1, -1): M_.tube([lg(s, b-.02), lg(s, J)], .2, 16, 'grey'); M_.lathe([(.44, 0), (.44, .08), (.28, .24)], *lg(s, b), 'y', 18, 'grey')
    lv = [8.7, 10.3, 11.9, 13.5, 15.1, 16.7, 18.3, 19.9, 21.3]
    for i, v in enumerate(lv):
        M_.rod(lg(1, v), lg(-1, v), .07, 8, 'grey'); [M_.rod(lg(s, v), (0, v, MZ), .06, 8, 'grey') for s in (1, -1)]; [M_.lathe([(.23, -.1), (.25, -.08), (.25, .08), (.23, .1)], *lg(s, v), 'y', 14, 'grey') for s in (1, -1)]
        if i: u = lv[i-1]; M_.rod(lg(1, u), lg(-1, v), .032, 5, 'grey'); M_.rod(lg(-1, u), lg(1, v), .032, 5, 'grey'); [M_.rod(lg(s, u), (0, v, MZ), .03, 5, 'grey') for s in (1, -1)]
    for y, z0, w in ((13.55, -41.2, 1.0), (17.4, -40.8, .85)):                                 # two small stages up its back
        q = [(-w, z0-1.2), (w, z0-1.2), (w, z0+.35), (-w, z0+.35)]; plate(M_, q, y, 'grey', .07, .035); lines_on(M_, [(w-.04, z0+.3), (w-.04, z0-1.15), (-w+.04, z0-1.15), (-w+.04, z0+.3)], y, h=.9, every=.8); [knee(M_, (s*w*.6, z0+.3), (s*w*.6, z0-1.1), y-.07, .7, .04, True, .08) for s in (1, -1)]
    big_glasses(M_, 0, 17.4, -41.4, pi, .1); lamp60(M_, 0, 13.55, -41.7, pi)
    # its head: a broad ribbed housing for the crane's upper sheaves, a stage round it
    q = [(.9, MZ-1.2), (1.35, MZ-.8), (1.35, MZ+1.0), (.9, MZ+1.5)]; o = mirror(q); plate(M_, o, J, 'grey', .08); lines_on(M_, o+o[:1], J, h=.95, every=.85); [knee(M_, (s*.4, MZ+e), (s*1.3, MZ+e), J-.08, .75, .04, True, .09) for s in (1, -1) for e in (-.5, .6)]
    M_.box(1.1, 1.9, 1.3, 0, J+1.9, MZ+.1, .06, 'grey'); [M_.beam((s*.56, J+1.0, MZ+.1+e), (s*.56, J+2.8, MZ+.1+e), .05, .05, 'grey') for s in (1, -1) for e in (-.45, 0, .45)]; [M_.lathe([(.36, -.04), (.36, .04), (.3, .04), (0, .02)], e, J+2.3, MZ+.85, 'x', 20, 'dark') for e in (-.3, -.1, .1, .3)]; [M_.beam((e, J+2.3, MZ+.6), (e, J+2.3, MZ+1.0), .04, .5, 'grey') for e in (-.42, .42)]
    y = 26.0; M_.lathe([(.4, y-.6), (.95, y-.12), (1.0, y-.05), (1.0, y), (0, y)], 0, 0, MZ, 'y', 28, 'grey'); lines_on(M_, ring_of(0, MZ, .95, .1, 2*pi-.1, 20), y, h=.85, wires=1, every=.8); lamp60(M_, .5, y, MZ+.45, .6)
    pz = lambda v: MZ-.05-(v-27)*.02; us.pole(M_, (0, 25.4, pz(25.4)-.35), (0, 34.9, pz(34.9)-.35), table([(25, .15), (29, .1), (34.9, .045)]), 14); us.yard_on(M_, 31.6, pz(31.6)-.45, 2.2, .045, (.45, .7, .95)); us.yard_on(M_, 28.8, pz(28.8)-.45, 1.4, .04, (.6, .95)); M_.lathe([(.06, 0), (.06, .08), (0, .14)], 0, 34.88, pz(34.9)-.35, 'y', 10, 'grey'); [(M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, v, pz(v)+.2, 'y', 14, 'brass'), M_.beam((0, v-.03, pz(v)-.35), (0, v-.03, pz(v)+.3), .16, .05, 'grey')) for v in (27.6, 30.2)]
    a, e = Vector((0, 27.4, MZ-.5)), Vector((0, 30.6, MZ-3.4)); M_.tube([a, e], .06, 9, 'grey'); M_.rod(e, (0, 33.4, pz(33.4)-.4), .012, 3, 'rail')
    for i, v in enumerate(run_(b+.5, 25.6, .34)): M_.tube([(.33, v, MZ+.16), (.62, v, MZ+.16), (.62, v, MZ-.18), (.33, v, MZ-.18)], .014, 4, 'rail')
    for v in run_(27.0, 33.6, .38): z = pz(v)-.35; M_.tube([(-.15, v, z-.05), (-.15, v, z-.24), (.15, v, z-.24), (.15, v, z-.05)], .012, 4, 'rail')
    # the crane's jib, its heel on a sleeve that turns on the post
    M_.lathe([(.4, 11.55), (.62, 11.62), (.62, 12.7), (.4, 12.78)], 0, 0, MZ, 'y', 30, 'grey'); [M_.ring(.63, .03, 0, v, MZ, 'y', 30, 5, 'grey') for v in (11.72, 12.6)]; [M_.box(.16, .8, .8, q*.5, 12.15, MZ+.75, .04, 'grey') for q in (-1, 1)]; M_.rod((-.62, 12.15, MZ+.95), (.62, 12.15, MZ+.95), .07, 10, 'dark')
    k0, k1 = Vector((0, 12.15, MZ+.95)), Vector((0, 14.15, -19.4)); n = 26; sd = Vector((1, 0, 0)); u = (k1-k0).normalized(); up = u.cross(sd); w = table([(0, .2), (5, .52), (17, .5), (n, .17)]); R_ = [[tuple(k0+(k1-k0)*(i/n)+sd*(p*w(i)*.95)+up*(q*w(i))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]
    for k in range(4): M_.tube([r[k] for r in R_], .06, 7, 'grey')
    for i in range(n):
        for k in range(4): M_.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .026, 5, 'grey'); M_.rod(R_[i][k], R_[i][(k+1) % 4], .026, 5, 'grey')
    [M_.box(.34, .34, .02, *R_[i][k], .0, 'grey') if False else None for i in () for k in ()]; e = k1; [M_.lathe([(.34, -.03), (.34, .03), (.27, .03), (0, .015)], q*.13, e.y+.02, e.z+.1, 'x', 20, 'dark') for q in (-1, 1)]; [M_.beam((q*.24, e.y, e.z-.4), (q*.24, e.y, e.z+.3), .04, .3, 'grey') for q in (-1, 1)]
    p = k0+(k1-k0)*.62; [M_.rod((q*.3, J+2.4, MZ+1.1), (q*.3, p.y+.5, p.z), .018, 4, 'rail') for q in (-1, 1)]; [M_.rod((q*.1, J+2.6, MZ+1.15), (q*.13, e.y+.3, e.z), .018, 4, 'rail') for q in (-1, 1)]; block(M_, 0, p.y+.75, p.z, .2, 'x', 1); fall(M_, (0, e.y-.35, e.z+.1), (0, e.y-2.1, e.z+.1), 4, .012, .15); fn.hook(M_, 0, e.y-2.3, e.z+.1, .9)
    # its winches at the post's foot
    for s in (1, -1): M_.push(T(s*1.75, b, MZ+.3)); M_.box(1.0, .12, 1.5, 0, .06, 0, .02, 'grey'); M_.cyl(.3, .7, 0, .55, .2, 'x', 18, .02, 'dark'); [M_.lathe([(.42, -.03), (.42, .03), (0, .03)], q*.38, .55, .2, 'x', 20, 'grey') for q in (-1, 1)]; M_.box(.6, .6, .55, 0, .42, -.5, .05, 'grey'); M_.pop()


def rigging(out):
    w = P('Rigging'); out.append(w); mz = lambda v: MZ-.4-(v-27)*.02
    def aerial(A, B, sag=.8, n=14, ins=(.04, .96)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .012, 4, 'rail')
        for t in ins:
            for d in (-.009, 0, .009): c = pt(t+d); w.lathe([(0, -.07), (.055, -.045), (.055, .045), (0, .07)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*5.7, 25.65, 15.05), (s*2.15, 31.6, mz(31.6))); aerial((s*3.9, 24.85, 14.95), (s*1.35, 28.8, mz(28.8)))
        for t in (.35, .5, .65, .8, .95): p = Vector((s*(.4+5.4*t), 23.2+2.5*t-.3, 14.6+.5*t)); w.rod(tuple(p), (s*(3.2+.8*t), 15.95, 17.4+1.0*t), .01, 3, 'rail')
        w.rod((s*.3, 26.6, 14.2), (s*8.9, SD+.02, 8.4 if False else 14.3), .013, 4, 'rail'); w.rod((s*.3, 25.4, MZ), (s*8.6, SD+.02, -33.4), .013, 4, 'rail'); w.rod((s*2.45, 16.2, -3.4), (s*8.2, GH+.02, -3.9), .012, 4, 'rail') if False else None
    a, b = (0, 28.9, 14.1), (.3, SH_(100.1)+5.6, 99.9); w.tube([(.3*t, lerp(a[1], b[1], t)-3.4*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail'); aerial((0, 29.4, 14.0), (0, 34.6, mz(34.6)), 1.0); a, b = (0, 34.6, mz(34.6)), (.28, U(0, -99.5)+5.4, -100.9); w.tube([(.28*t, lerp(a[1], b[1], t)-3.0*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail')


PARTS = [T_.underwater, T_.on_side, shelter, T_.tubes, T_.forecastle, barbettes, br.tower, br.compass_bridge, br.inner_tower, br.stairs_, foremast, funnel_house, funnel, lamps, gun_platforms, after_director, boats, aircraft_deck, mainmast, T_.quarterdeck, rigging]
