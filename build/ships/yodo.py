"""Steel Currents: Naval Battles. The Yodo, a light cruiser of 221 m that Japan never built, armed as the game asks:
twelve 15 cm guns in four triple turrets, twelve 12.7 cm in six twins, twenty twin 40 mm and twenty single 25 mm,
four quadruple banks of 61 cm tubes.

No plan of her survives to be had here, so she is drawn as the last cruisers her navy did build would have grown:
the Tone's round tower, her foremast and her one great funnel, the tubes behind openings in her side and a deck for
her aeroplanes abaft her mainmast, with turrets at either end of her as the Suzuya had them. What she shares with
those two is read out of tone.py and suzuya.py here, with her own numbers put in, each lot of it drawn about a place
of its own along her (yodo_lines.at). Metres: x to port, z ahead of her middle, y over her waterline. Her catapults'
girders and her searchlights are the game's own (seaplaneFits.js, lampSeats.js)."""
import os, sys, types

from mathutils import Matrix

import yodo_lines as Y
import suzuya as Z

_d = os.path.dirname(os.path.abspath(__file__)); _tone = open(os.path.join(_d, 'tone.py')).read()
FORE, AFT, BOW, STERN_ = 13.0, 3.0, 9.7, -9.7                                              # how far from the Tone's places her upperworks stand, her aeroplanes' deck, her forecastle and her quarterdeck


def _set(s, *rows):
    for a, b in rows: assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    return s


def _load(name, text, d=0.0):
    """tone.py's makers, as `text` has them, on her hull and drawn about a point d metres ahead of her middle; what they make is moved there."""
    n = f'yodo_lines_{name}'; sys.modules[n] = Y.at(d); text = text.replace('import tone_lines\n', f'import {n}\n').replace('import suzuya_lines\n', f'import {n}\n').replace("'from tone_lines import", f"'from {n} import").replace("'from suzuya_lines import", f"'from {n} import")
    m = types.ModuleType('yodo_'+name); m.__file__ = os.path.join(_d, 'tone.py'); exec(compile(text, 'tone.py for '+name, 'exec'), m.__dict__)
    if d:
        P0 = m.P
        class P1(P0):
            def __init__(s, *a, **k): super().__init__(*a, **k); s.stack = [m.T(0, 0, d) @ s.stack[0]]
        m.P = P1
    return m


# her own middle: her side and what is in it, her barbettes
M0 = _load('mid', _set(Z.TEXT, ("ZC = 26.0'", "ZC = 31.0'"), ('SD, HT = 7.0, 9.2', 'SD, HT = 7.05, 10.0'), ('ZA, ZF = -39.4, 37.4', 'ZA, ZF = -53.0, 32.5'),
    ("TT = [(55.6, U(0, 55.6)+.25), (43.1, 8.45), (-48.9, 8.6), (-58.7, U(0, -58.7)+.25)]", "TT = [(61.5, U(0, 61.5)+.25), (48.2, 8.6), (-59.9, 8.6), (-70.0, U(0, -70.0)+.25)]"),
    ('SX, SZ, SR = 8.05, (8.8, -4.9), 3.4', 'SX, SZ, SR = 8.95, (14.4, 1.3, -11.8), 3.4'), ('CX, CZ, CY = 8.6, -26.6, 8.0', 'CX, CZ, CY = 9.55, -35.6, 8.0'), ('TB = [(-38.2, -30.8), (-17.1, -9.7)]', 'TB = [(-47.6, -40.2), (-25.9, -18.5)]'),
    ("(-28.6, -22.4, -19.8, 1.0, 2.6, 13.6, 16.0, 18.4, 20.8, 23.2, 25.6, 28.0, 30.4, 32.8, 35.2)", "(-51.0, -38.6, -31.6, -29.0, -16.8, -7.2, -5.2, -3.2, 5.8, 7.8, 9.8, 18.8, 21.2, 23.6, 26.0, 28.4, 30.8)"), ("for z in (-20.8, 14.8):", "for z in (-28.0, 20.0):"), ("for i in range(20):\n            z = ZA+1.6", "for i in range(22):\n            z = ZA+1.6"),
    ("((ZA+.3, -33.8), (-22.6, -9.0), (-.9, 4.8), (12.8, 13.4), (21.4, ZF-.2))", "((ZA+.3, -38.4), (-32.8, -15.6), (-8.0, -2.5), (5.1, 10.6), (18.2, 19.4), (28.6, ZF-.2))"),
    ("[(s*3.3, -38.9), (s*3.3, -8.9)]", "[(s*4.2, -48.4), (s*4.2, -17.7)]"), ("for z in (-38.9, -29.9, -18.0, -8.9): A.wall([(s*3.3, z)", "for z in (-48.4, -39.4, -26.7, -17.7): A.wall([(s*4.2, z)"), ("x = s*6.3; v = U(6.3, z)", "x = s*7.2; v = U(7.2, z)"),
    ("lerp(2.8, 14.2, i/26)", "lerp(2.8, 14.75, i/26)"), ("((-99.6, ZA), (ZF, 100.4))", "((-109.3, ZA), (ZF, 110.1))"), ("strake(F, sg, -96, 98.0,", "strake(F, sg, -105.6, 107.7,"), ("strake(F, sg, -87, 94, lambda z: .98+max(0, z-44)*.014, .028, 96)", "strake(F, sg, -96.5, 103.5, lambda z: .98+max(0, z-54)*.014, .028, 106)"), ("strake(F, sg, -60, 78, lambda z: 2.75+.012*max(0, z-22)", "strake(F, sg, -70, 88, lambda z: 2.75+.012*max(0, z-32)"), ("strake(F, sg, 66, 98, lambda", "strake(F, sg, 76, 107.7, lambda"),
    ("for i in range(48):\n            z = -92+3.95*i", "for i in range(53):\n            z = -101.6+3.95*i"), ("for i in range(66):\n            z = -76+2.6*i", "for i in range(74):\n            z = -86+2.6*i"), ("not 86 < z < 93.5", "not 95.6 < z < 103.2"), ("for i in range(62):\n            z = -72+2.35*i", "for i in range(70):\n            z = -82+2.35*i"), ("sh(z)-3.3+.1*(z > 66)", "sh(z)-3.3+.1*(z > 76)"),
    ("(85, 77, 69.4, 58.4, 47, 39, 29.6, 14.4, -7.4, -18.4, -31.6, -41.6, -53, -64, -74, -82)", "(94.7, 86, 78, 68, 56, 46, 36, 21, 7.8, -5.2, -28.4, -38.0, -50.4, -62, -73, -84, -92)"), ("for z in (72.4, 40.4, 21.6, -19.8, -58.6):", "for z in (82.0, 50.0, 25.0, -29.6, -68.0):"), ("one_anchor(F, sg, 90.0, 5.85, 1.0)", "one_anchor(F, sg, 99.7, 5.85, 1.0)"),
    ("strake(F, sg, -84, 82, lambda z, e=e", "strake(F, sg, -93.6, 91.6, lambda z, e=e"), ("for i in range(42): z = -82+3.95*i", "for i in range(47): z = -91.6+3.95*i"), ("zg = -72.0;", "zg = -81.7;")))
M5 = _load('rig', _set(_tone, ("def rigging(out):\n", "def rigging(out):\n    FZ, MZ, FW, FORE = 20.9, -25.7, 2.42, 13.0\n"), ("(s*(3.3+1.2*t), B2+1.02, 12.6+2.4*t)", "(s*(3.3+1.2*t), 14.1+1.02, 25.6+2.4*t)"), ("(s*4.4, HT+.02, -30.2)", "(s*4.4, HT+.02, -27.3)"), ("(s*8.6, SD+.02, -16.4)", "(s*9.9, SD+.02, -3.4)"), ("(s*8.8, SD+.02, 5.0)", "(s*9.9, SD+.02, 6.6)"),
    ("16.6, -4.6), (s*4.7, HT+.02, -10.6)", "16.6, 8.4), (s*4.7, HT+.02, 2.4)"), ("16.8, -3.6), (s*4.7, HT+.02, -1.4)", "16.8, 9.4), (s*4.7, HT+.02, 11.6)"), ("SH_(100.1)+5.6, 99.9)", "SH_(109.8)+5.6, 109.6)"), ("U(0, -100.1)+5.4, -101.5)", "U(0, -109.8)+5.4, -111.2)")))
_bow = _set(_tone, ('ZA, ZF = -56.0, 19.5', 'ZA, ZF = -62.7, 22.8'),
    ("(70.6, 4.4, .3, .86), (64.6, 6.6, .32, .95), (56.4, 6.9, .3, .9), (54.4, 7.7, .34, 1.0), (45.2, 5.4, .32, .95), (43.0, 4.2, .3, .9), (39.2, 6.8, .3, .9), (31.0, 6.4, .32, .95), (27.4, 5.7, .3, .9)", "(70.6, 4.4, .3, .86), (66.4, 6.6, .32, .95), (59.6, 5.4, .3, .9), (57.8, 7.4, .34, 1.0), (45.2, 5.4, .32, .95), (44.0, 6.6, .3, .9), (36.0, 8.4, .3, .9), (34.8, 7.4, .32, .95), (25.0, 7.6, .3, .9)"),
    ("cowl(F, sg*3.6, U(3.6, 45.6), 45.0, 0, .3, 1.5)", "cowl(F, sg*5.0, U(5.0, 30.8), 30.6, 0, .3, 1.5)"), ("cowl(F, sg*4.4, U(4.4, 26.8), 26.6, 0, .3, 1.5)", "cowl(F, sg*6.0, U(6.0, 27.6), 27.4, 0, .3, 1.5)"), ("hosereel(F, sg*5.3, U(5.3, 47.0), 46.8, sg*pi/2, .4, .62)", "hosereel(F, sg*7.6, U(7.6, 44.2), 44.0, sg*pi/2, .4, .62)"),
    ("(6.9, 60.4, .85, 1.2), (6.4, 49.4, .85, 1.2), (4.6, 43.0, .85, 1.2), (7.1, 33.4, .85, 1.2), (6.7, 21.6, .85, 1.2)", "(6.9, 59.8, .85, 1.2), (7.8, 47.4, .85, 1.2), (6.0, 42.6, .85, 1.2), (8.2, 33.0, .85, 1.2), (6.4, 25.4, .85, 1.2)"), ("((4.7, 59.4, 1.5), (5.6, 41.4, 1.3), (5.7, 30.2, 1.3))", "((4.0, 60.8, 1.5), (8.6, 41.4, 1.3), (6.6, 29.8, 1.3))"),
    ("valve(F, sg*4.4, U(4.4, 57.0)+.6, 57.0, 0, .12, .1, .6)", "valve(F, sg*3.4, U(3.4, 58.8)+.6, 58.8, 0, .12, .1, .6)"), ("us.paravane(F, sg*6.4, U(6.4, 53.6)+.44, 52.4, 0)", "us.paravane(F, sg*8.0, U(8.0, 53.6)+.44, 52.4, 0)"))
M1 = _load('bow', _bow, BOW); M2 = _load('stern', _set(Z.TEXT, ('ZA, ZF = -39.4, 37.4', 'ZA, ZF = -43.3, 37.4'), ('for z in (-42.6, -57.0, -69.0, -82.0, -92.2):', 'for z in (-46.0, -58.6, -69.0, -82.0, -92.2):'), ('for z in (-45.0, -62.6, -76.0, -85.2, -93.6):', 'for z in (-48.6, -64.0, -76.0, -85.2, -93.6):'),
    ("((-42.0, 5.4, .32, .95), (-46.6, 6.2, .32, .95), (-52.4, 6.6, .3, .9),", "((-45.0, 6.4, .32, .95), (-54.6, 6.4, .3, .9),"), ("(7.0, -44.4, .85, 1.2), (6.7, -60.6, .85, 1.2)", "(7.9, -46.6, .85, 1.2), (7.2, -54.8, .85, 1.2)")), STERN_)
M3 = _load('fore', _set(_tone, ('ZA, ZF = -56.0, 19.5', 'ZA, ZF = -66.0, 19.5'), ('A3 = [(2.35, B1, 22.7, .35), (7.35, SD, 15.2, 1.2), (3.5, PA+.4, -24.4, 1.9)', 'A3 = [(2.35, B1, 22.7, .35), (8.1, SD, 15.2, 1.2), (3.5, PA+.4, -34.4, 1.9)'),
    ('HH = [(4.4, -30.7), (4.8, -30.2)', 'HH = [(4.4, -40.7), (4.8, -40.2)'), ('for z in (-29.6, 10.4)', 'for z in (-39.6, 10.4)'), ('for i in range(16): z = -29.0+2.6*i', 'for i in range(20): z = -39.4+2.6*i'), ('((-30.0, -27.4), (-21.6, -15.4), (-1.6, 3.6))', '((-40.0, -37.6), (-31.4, -24.0), (-21.6, -15.4), (-1.6, 3.6))'), ('dr = (.03, .11, .2, .33, .45, .56, .68, .8, .93)', 'dr = (.03, .11, .2, .3, .4, .49, .58, .67, .76, .85, .95)'),
    ('A.locker(s*3.4, HT, -27.0, 1.2, .7, .45, 0, \'grey\'); hatch(A, s*2.4, HT, -26.3, .85, 1.2)', 'A.locker(s*3.9, HT, -30.4, 1.2, .7, .45, s*pi/2, \'grey\'); hatch(A, s*3.4, HT, -23.0, .85, 1.2)'), ('(2.0, -28.2, .3, .9)', '(2.6, -31.6, .3, .9)'), ('raft(A, s*4.84, SD+.35, -20.0', 'raft(A, s*4.84, SD+.35, -23.0'),
    ('z = -22.6 if False else -23.6;', 'z = -33.7;'), ('(7.6, -31.4 if False else -17.2, .28, .85)', '(7.7, -15.6, .28, .85)'), ('(6.3, -18.2, .85, 1.2)', '(5.6, -21.0, .85, 1.2)'), ('for z in (-14.2 if False else -19.6, 4.6)', 'for z in (-21.0, 4.6)')), FORE)
M4 = _load('aft', _set(_tone, ('CX, CZ, CY = 8.55, -38.6, 8.0', 'CX, CZ, CY = 9.55, -38.6, 8.0'), ('for z in (-33.0, -46.6, -53.8): A.locker(s*(ME(z)-1.1), SD, z if z != -46.6 else -48.6,', 'for z in (-33.0, -48.4): A.locker(s*(ME(z)-1.1), SD, z,'), ('(6.9, -51.4, .3, .9)', '(6.0, -51.0, .3, .9)'), ('s*7.4, SD, -52.8', 's*5.6, SD, -53.0'), ('hosereel(A, s*6.6, SD, -54.6', 'hosereel(A, s*3.2, SD, -54.2')), AFT)
T_ = M0
globals().update({k: v for k, v in M0.__dict__.items() if not k.startswith('__')})
L, STATIONS, STERN, F0, T0 = Y.L, Y.STATIONS, Y.STERN, Y.F0, Y.T0
B1, B2, B3, B4, B5, PA = M3.B1, M3.B2, M3.B3, M3.B4, M3.B5, M3.PA

SEATS = [('t155m' if i in (1, 2) else 't155p', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
A4 = [(2.35, B1, 22.7+FORE, .35), (8.1, SD, 15.2+FORE, 1.2), (4.35, PA, 6.6+FORE, 1.4), (4.35, PA, -5.6+FORE, 1.7), (8.3, SD, -5.2, 1.57), (3.5, PA+.4, -34.4+FORE, 1.9), (8.4, SD, -50.2, 1.8), (7.3, None, 37.6, 1.2), (5.2, None, 72.9, 1.0), (4.1, None, -86.3, 2.2)]
A1 = [(3.4, None, 94.3, .5), (4.9, None, 86.1, .8), (7.6, None, 68.2, 1.1), (9.0, None, 54.6, 1.3), (8.8, None, 34.4, 1.4), (9.5, SD, 21.2, 1.5), (8.4, None, -57.4, 1.7), (8.1, None, -64.9, 1.7), (5.6, None, -81.6, 1.9), (3.2, None, -97.2, 2.4)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('h127t', f'High_{s}{i+1}', sg*SX, SD+.03, z, sg*pi/2))
    for k, n, Q_ in (('m40t5', 'Twin40', A4), ('aa25s', 'Single25', A1)):
        for i, (x, v, z, a) in enumerate(Q_): SEATS.append((k, f'{n}_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t155m', 't155p'], 'sec': ['h127t'], 'aa': [
    ('m40t5', '40 mm Type 5 twin', 40, .5, 3800, 'm40', (-.17, 1.4), ['Her twenty twin 40 mm in their tubs, from abreast her bridge to her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .24, 3000, 'aa25s', (-.175, 1.396), ['And her twenty singles along her decks.'])]}
FIT = dict(seed=97, dense=1.3, bridges=('Bridge', 'Compass_Bridge', 'Tower_Top', 'Bridge_Wings', 'After_Control'))
VIEWS = {'bow': ((-70, 28, 162), (0, 7, 34), 32), 'quarter': ((70, 30, -166), (0, 6, -26), 32), 'port': ((290, 14, 0), (0, 10, 0), 44), 'top': ((0, 300, 0), (0, 0, .01), 44), 'side': ((150, 10, 8), (0, 12, 8), 40), 'bridge': ((-24, 19, 66), (0, 13.5, 28), 40), 'guns': ((-5, 22, 40), (0, 5, 66), 56), 'fcsl': ((20, 18, 116), (0, 6, 78), 42),
         'funnel': ((-30, 18, 26), (0, 11, 10), 48), 'waist': ((-32, 21, -36), (0, 8, -8), 48), 'air': ((-46, 60, 10), (0, 8, 4), 46), 'acdeck': ((-32, 22, -68), (0, 7, -36), 46), 'mast': ((26, 26, -44), (0, 15, -20), 44), 'stern': ((-20, 15, -132), (0, 3, -86), 42), 'under': ((-36, -13, -128), (0, -3.8, -88), 34), 'sponson': ((-27, 6, 26), (-8, 7, 6), 44)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -103.2 < z < 88.0 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in PARTS: f(out)
    for p in out: p.stack = [Matrix.Identity(4)]                                             # what is fitted to them after this is in her own places, not each lot's
    return out, stand(out, SEATS, KINDS, crease_by={'t155m': 34, 't155p': 34, 'h127t': 34, 'm40t5': 34})


def underwater(out):
    M2.bilge_keel = lambda *a, **k: None; M2.underwater(out)
    K = next(p for p in out if p.name == 'Keel') if hasattr(out[0], 'name') else out[-1]
    K.push(M2.T(0, 0, -STERN_)); bilge_keel(K, L, -37, 34, y=lambda z: -5.3+.5*((z-1)/37)**2, d=.8); K.pop()


def lamps(out):
    M3.LAMPS.clear(); M3.lamps(out); LAMPS.clear(); LAMPS.extend((k, x, y, z+FORE, s) for k, x, y, z, s in M3.LAMPS)


def after_control(out):
    """The house between her lamps and her mainmast with her after director on it, its rangefinder abaft that."""
    A = P('After_Control'); out.append(A); q = [(1.5, -18.2), (2.0, -17.7), (2.0, -13.6), (1.5, -13.1)]; y1 = 12.7; A.prism(mirror(q), HT-.02, y1-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(mirror(q)), y1, .09, 'grey'); [A.tube([(x*1.003, v, -15.6+(z+15.6)*1.003) for x, z in mirror(q)], .026, 5, 'grey', closed=True) for v in (HT+.05, 11.4)]
    doors(A, q[1], q[2], HT+.06, (.15, .85), .62, 1.5); ports(A, q[1], q[2], 11.9, (.35, .5, .65), .14); wall_gear(A, q[1], q[2], HT+.1, y1-.15, [(.15, .1), (.85, .1)], random.Random(3)); main_director(A, 0, y1, -14.8, pi); lines_on(A, [(1.9, -13.65), (1.9, -17.65), (1.45, -18.1), (-1.45, -18.1), (-1.9, -17.65), (-1.9, -13.65)], y1, h=.9, every=1.1); rf15(A, 0, y1, -17.3, pi, 1.8)
    [glasses(A, s*1.55, y1, -16.6, s*1.9) for s in (1, -1)]; A.rungs(0, HT+.2, y1, -18.22, 'z-', .4, .34, .1)


def tubs(out):
    """The low screens round the light guns that stand on her open decks."""
    A = P('Gun_Tubs'); out.append(A)
    for i, a0, a1 in ((4, .3, pi-.3), (6, .3, pi-.3), (7, -.2, pi-.5), (8, -.7, pi-1.0), (9, .5, pi+.3)):
        x, v, z, _ = A4[i]; v = U(x, z)-.03 if v is None else v
        for s in (1, -1): f = ring_of(s*x, z, 1.62, *((a0, a1) if s > 0 else (2*pi-a1, 2*pi-a0)), 24); shield(A, f, v-.04, v+.95, every=1.0); A.lathe([(1.14, 0), (1.14, .05), (1.06, .07)], s*x, v-.01, z, 'y', 32, 'grey'); ready_box(A, s*(x-1.75), v, z-.5, .7, .55, .42, s*pi/2)


PARTS = [underwater, M0.on_side, M0.shelter, M0.tubes, M1.forecastle, M0.barbettes, M3.bridge, M3.bridge_wings, M3.compass_bridge, M3.tower_top, M3.foremast, M3.funnel_house, M3.funnel, lamps, M3.gun_platforms, after_control, tubs, M3.boats, M3.waist, M4.aircraft_deck, M4.mainmast, M2.quarterdeck, M5.rigging]
