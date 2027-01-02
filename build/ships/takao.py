# (Remodeled)
"""Steel Currents: Naval Battles. The heavy cruiser Takao as she was in 1944: ten 20.3 cm in five twins, four twin
12.7 cm in their cups on her shelter deck, four quadruple banks of 61 cm tubes behind the openings in her side; six
twin, six triple and thirty single 25 mm; two catapults, and the bridge that had them call her a castle
(takao_up.py, traced off the owner's pictures of her).

Where things stand along her, and how high, is off drawings of her in 1944, square off her side and from over her,
set against photographs of her on her trials of 1939 and of her and the Atago in the war, and against pictures of
detailed models of her. What her hull shares with the Suzuya's (her sides' strakes and scuttles, ground tackle,
tubes) is read out of suzuya.py with her own numbers put in. Metres: x to port, z ahead of her middle, y over her
waterline. Her catapults' girders and her searchlights are the game's own (seaplaneFits.js, lampSeats.js)."""
import os, types
import suzuya as sz
import takao_up as up
import ijn_fine

_s = sz.TEXT
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r('import suzuya_lines\n', 'import takao_lines\n'); _r("from suzuya_lines import L, STATIONS, STERN, F0, T0\\nZC = 26.0", "from takao_lines import L, STATIONS, STERN, F0, T0\\nZC = 26.0"); _s = _s.replace("'from furutaka_lines import L, STATIONS, STERN, F0, T0', 'from suzuya_lines import", "'from furutaka_lines import L, STATIONS, STERN, F0, T0', 'from takao_lines import")
_r('SD, HT = 7.0, 9.2', 'SD, HT = 6.42, 8.4'); _r('ZA, ZF = -39.4, 37.4', 'ZA, ZF = -19.9, 21.85')
_r("TT = [(55.6, U(0, 55.6)+.25), (43.1, 8.45), (-48.9, 8.6), (-58.7, U(0, -58.7)+.25)]", "TT = [(60.0, U(0, 60.0)+.4), (51.5, 7.35), (43.0, U(0, 43.0)+.4), (-48.6, 7.9), (-57.4, U(0, -57.4)+.4)]")
_r('SX, SZ, SR = 8.05, (8.8, -4.9), 3.4', 'SX, SZ, SR = 7.45, (10.9, -9.6), 2.75'); _r('for z in SZ: sponson(F, sg, SX, z, SD, SR, 4.0)', 'pass'); _r('near = lambda z: any(abs(z-q) < 3.6 for q in SZ)', 'near = lambda z: False'); _r('TB = [(-38.2, -30.8), (-17.1, -9.7)]', 'TB = [(-8.4, -.7), (11.7, 19.2)]')
_r("(66.4, 4.7, .32, .95), (62.6, 6.4, .3, .9)", "(66.6, 4.7, .32, .95), (64.6, 6.0, .3, .9)"); _r("(45.6, 5.0, .32, .95), (43.0, 4.4, .3, .9), (39.6, 6.8, .3, .9)", "(46.8, 6.7, .32, .95), (41.2, 7.4, .3, .9), (37.8, 6.3, .3, .9), (35.6, 3.2, .32, .95)")
_r("cowl(F, sg*3.8, U(3.8, 39.6), 39.4, 0, .3, 1.5); ", "cowl(F, sg*4.9, U(4.9, 36.2), 36.2, 0, .3, 1.5); "); _r("(6.0, 43.4, .85, 1.2), (4.9, 39.6, .85, 1.2)", "(7.5, 44.6, .85, 1.2), (4.6, 38.2, .85, 1.2)"); _r("((5.7, 60.2, 1.5), (5.6, 41.4, 1.3), (7.0, 51.6, 1.3))", "((6.7, 63.0, 1.5), (7.9, 39.6, 1.3), (7.9, 48.0, 1.3))")
_r("(94.6, 85.6, 74.6, 58.4, 46.0)", "(94.6, 85.6, 74.6, 58.4, 46.0, 34.6)"); _r("(92.4, 82.6, 67.6, 48.4, 39.0)", "(92.4, 82.6, 66.0, 50.4, 36.8)")
_r("(-42.0, 5.4, .32, .95), (-46.6, 6.2, .32, .95), (-52.4, 6.6, .3, .9)", "(-45.2, 6.9, .32, .95), (-50.4, 5.8, .32, .95), (-53.6, 6.8, .3, .9)"); _r("(7.0, -44.4, .85, 1.2)", "(7.3, -47.6, .85, 1.2)"); _r("((3.7, -75.6, 1),)", "((3.1, -84.0, 1),)"); _r("(-83.4, 3.0, .28, .85), (-86.0, 2.2, .26, .8)", "(-80.6, 1.9, .28, .85), (-87.6, 1.7, .26, .8)")
_r("cowl(F, sg*2.9, U(2.9, -81.6), -81.8, pi, .24, 1.25)", "cowl(F, sg*3.9, U(3.9, -80.4), -80.6, pi, .24, 1.25)"); _r("hosereel(F, sg*3.9, U(3.9, -83.6), -83.8, sg*pi/2, .34, .54)", "hosereel(F, sg*4.5, U(4.5, -76.6), -76.6, sg*pi/2, .34, .54)")
_r("(5.6, 11.6", "(5.6, 11.6") if False else None
_s = _s.replace("q(4.9, -47.0, -4.4, 6.0, -72.6, -4.3, ((-70.9, 3.3, 5.7), (-60.4, 4.3, 6.4)), 6.0), q(2.3, -61.0, -4.4, 2.55, -83.6, -4.1, ((-81.9, .8, 3.3),), 7.6)", "q(4.9, -49.0, -4.5, 6.0, -76.2, -4.35, ((-74.5, 3.2, 5.7), (-62.6, 4.2, 6.4)), 6.0), q(2.2, -64.0, -4.5, 2.45, -88.0, -4.15, ((-86.3, .75, 3.2),), 7.6)")
_r("[(-5.75, -87.6), (-3.8, -87.1), (-2.1, -86.9), (-1.0, -87.0)], [(-5.75, -93.6), (-3.4, -94.2), (-1.0, -94.1)], .56); K.lathe([(.37, -1.6), (.37, -.3)], 0, 0, -89.2", "[(-6.05, -90.4), (-4.0, -90.0), (-2.2, -89.8), (-.9, -89.9)], [(-6.05, -95.8), (-3.6, -96.4), (-.9, -96.2)], .56); K.lathe([(.37, -1.6), (.37, -.2)], 0, 0, -91.8")
_n0 = len(_s); _s = _s.replace("F.wall(w, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+hh(a), .05); F.tube([(a, U(a, b)+hh(a), b) for a, b in w], .04, 6, 'grey')", "pass").replace("for x in (1.0, 2.3, 3.6, 4.8): zb_", "for x in (): zb_"); print('no breakwater', _n0-len(_s))        # the owner's pictures of her have none
T_ = types.ModuleType('suzuya_for_takao'); T_.__file__ = sz._p; exec(compile(_s, sz._p, 'exec'), T_.__dict__)
globals().update({k: v for k, v in T_.__dict__.items() if not k.startswith('__') and k != 'FIT'})
from fine import *
from bearn import run_
import fine as fn
from takao_bridge import S_
up.MD = U

def pu(p, m): p.push(m)
G1, G2 = 11.4, 11.35                                                                    # the light guns' platforms abreast her fore uptake, and those aft
H1, H2, H3 = 11.2, 13.3, 11.1                                                           # the tops of the houses under her fore uptake, between the two, under the after one
LF, LA = 10.45, 12.35                                                                   # where her searchlights stand, fore pair and after
ZD, DY = -12.4, 13.95                                                                   # her after director
GH = 9.2                                                                                # the houses her triples stand on abreast her after uptake
OPEN = [(-8.4, -.7), (1.5, 5.7), (11.7, 19.2)]                                        # the openings in her side
WELL, STRIP, BAYS, HOUSE = -14.8, -19.9, -41.9, -50.2                                   # the boats' well; how far the shelter deck runs on beside it; the open bays under her aircraft deck; the house round her fourth barbette
KINDS = {**jn.KINDS, **ijn_fine.KINDS, 't203em': (lambda b, g: turret_mast(b, g), 2)}
SEATS = [('t203em' if i == 1 else 't203e', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
A2 = [(*up.FP[:2], up.FP[2], 1.57), (*up.AP[:2], up.AP[2], 1.57), (up.CU[0], up.CU[1], up.CU[2], 1.75)]
A3 = [(*up.TUB[:2], up.TUB[2], .9), (6.6, up.LH, -3.35, 1.57), (3.1, None, -84.0, 2.4)]
A1 = [(3.3, None, 74.4, .7), (5.4, None, 70.8, .8), (6.9, None, 58.4, 1.0), (4.9, None, 36.6, .6), (7.2, None, 32.4, .9), (8.1, None, 29.4, 1.2), (9.2, SD, .2, 1.57), (6.6, up.LH, -.4, 1.57), (9.3, SD, -5.2, 1.57), (7.7, SD, -15.2, 1.57), (3.7, 6.3, -40.4, 1.8), (8.1, None, -43.6, 1.8), (6.0, None, -65.2, 2.2), (5.3, None, -69.6, 2.2), (4.4, None, -74.4, 2.3)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('h127t', f'High_{s}{i+1}', sg*SX, SD+.03, z, sg*pi/2))
    for k, n, S__ in (('aa25t', 'Triple25', A3), ('aa25d', 'Twin25', A2), ('aa25s', 'Single25', A1)):
        for i, (x, v, z, a) in enumerate(S__): SEATS.append((k, f'{n}_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t203e', 't203em'], 'sec': ['h127t'], 'aa': [
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.17, 1.4), ['Six twins: four on the platforms abreast her funnels, two in the cups by her after director.']),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Six triples: two in their cups on the shoulders of her bridge, two on the houses abreast her after funnel,', 'two on her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 2500, 'aa25s', (-.175, 1.396), ['And thirty singles along her weather decks.'])]}
VIEWS = {'bow': ((-66, 26, 150), (0, 7, 28), 32), 'quarter': ((66, 27, -152), (0, 6, -24), 32), 'port': ((265, 14, 0), (0, 10, 0), 44), 'stbd': ((-265, 14, 0), (0, 10, 0), 44), 'top': ((0, 276, 0), (0, 0, .01), 43), 'mid': ((95, 15, 8), (0, 14, 8), 34), 'plan': ((0, 95, 2), (0, 0, 2.01), 44),
         'bridge': ((-30, 22, 58), (0, 14.5, 24), 36), 'front': ((-9, 13, 70), (0, 14.5, 24), 34), 'bridgeaft': ((26, 26, -6), (0, 15.5, 18), 42), 'guns': ((-6, 22, 30), (0, 6, 56), 56), 'fcsl': ((20, 17, 108), (0, 6, 72), 42), 'funnel': ((-28, 22, 18), (0, 13, 3), 46), 'funnelaft': ((26, 26, -22), (0, 12, 0), 46), 'waist': ((-32, 22, -30), (0, 9, -8), 48), 'waistp': ((34, 13, 6), (0, 11, 2), 46),
         'well': ((22, 26, -40), (0, 8, -20), 48), 'acdeck': ((-32, 24, -56), (0, 7, -32), 46), 'mast': ((24, 26, -58), (0, 17, -36), 46), 'fmast': ((22, 24, -4), (0, 20, 13), 44), 'stern': ((-20, 14, -124), (0, 3, -80), 42), 'under': ((-36, -13, -120), (0, -3.8, -80), 34), 'opening': ((-26, 7, 6), (-8, 6.4, 0), 42), 'afterg': ((-22, 18, -80), (0, 7, -52), 44)}
LAMPS = up.LAMPS; T_.LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -93.5 < z < 78.4 else 'grey'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203e': 34, 't203em': 34, 'h127t': 34})


def plate(p, o, y, mat='deck', th=.1, edge=.045):
    """A platform's or a deck's floor, its edge bar round it."""
    p.prism(o, y-th, y-.002, 'grey', top=False); p.prism(o, y-.002, y, mat, bottom=False); p.tube([(x, y-.04, z) for x, z in o], edge, 6, 'grey', closed=True)


# ---- her shelter deck ------------------------------------------------------------------------------------------------------------------------------
OY0, OY1 = 4.45, 5.52


def turret_mast(b, g):
    "the second turret, and on its roof the low three-legged mast her aerials were led to"
    r = jn.turret203(b, g, True); top = Vector((0, 6.9, .4)); ft = [Vector(v) for v in ((-1.0, 2.66, 1.1), (1.0, 2.66, 1.1), (0, 2.66, -.55))]
    for p in ft: b.tube([p, top], .05, 8, 'grey'); b.lathe([(.13, 0), (.13, .04), (.07, .1)], *p, 'y', 12, 'grey')
    for k in (.3, .58):
        v = [p+(top-p)*k for p in ft]; [b.rod(tuple(v[i]), tuple(v[(i+1) % 3]), .028, 6, 'grey') for i in range(3)]
    b.lathe([(.14, 0), (.14, .05), (.05, .1), (0, .22)], 0, 6.88, .4, 'y', 12, 'grey'); return r


def on_side(out):
    """What is on her hull itself: plain plate, as the owner wants her: the bar of her stem, her deck's edge, two rows of scuttles, her anchors, the guards over her screws."""
    F = P('Hull_Fittings'); out.append(F); sh = T_.SH_
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(2.8, 13.0, i/26) for i in range(27)]]], .07, 8, 'hull')
    for sg in (1, -1):
        for z0, z1 in ((-99.6, STRIP), (21.85, 100.4)): F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(z0, z1, i/80) for i in range(81)]], .05, 6, 'grey')
        for i in range(62):
            z = -72+2.35*i
            if i % 6 != 4 and not -28 < z < 24 and not 86 < z < 93.5: T_.scuttle(F, sg, z, sh(z)-1.5)
        for i in range(52):
            z = -52+2.35*i
            if i % 6 != 3 and not -28 < z < 26 and z < 70: T_.scuttle(F, sg, z, sh(z)-3.0)
        T_.one_anchor(F, sg, 93.6, 4.15, 1.0)
        zg = -72.0; o = lambda a: (sg*(L.half(zg+3.7*math.cos(a), .9)+1.5*max(0, math.sin(a))**.8), .9, zg+3.7*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .08, 8, 'grey')
        for a in (.45, .95, 1.57, 2.2, 2.7): x, v, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.05), v, lerp(z, zg, .2)), .05, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.2)-.05), v+1.2, lerp(z, zg, .2)), .04, 6, 'grey')


def shelter(out):
    """Her sides amidships run up a deck higher: the walls with their three openings, the deck on them, the strips that carry on beside her boats, the cups her high-angle guns stand in, what stands along its edge."""
    A = P('Shelter'); out.append(A); lo = lambda x, z: SH_(z)-.06; ZF_ = 21.85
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
        for z in (20.5, 10.4, 7.4, .4, -9.6, -11.4, -13.2, -15.6, -17.6): A.push(face(z, 5.1)); A.port(0, 0, .004, 'z+', .16); A.pop()
        # inside, behind the openings: the bulkheads of her torpedo rooms
        A.wall([(s*3.2, -9.0), (s*3.2, 20.8)][::s], U, SD-.05, .06, 'grey')
        for z in (-9.0, .2, 1.0, 6.3, 10.8, 20.8): A.wall([(s*3.2, z), (s*(ME(z)-.05), z)][::s], U, SD-.05, .06, 'grey')
        for z in (2.7, 4.8): A.box(1.1, 1.2, .9, s*7.6, U(7.6, z)+.6, z, .05, 'grey'); A.lathe([(.3, 0), (.3, .7), (.2, .8), (0, .82)], s*6.0, U(6, z), z, 'y', 16, 'grey')
        # the strip that runs on beside the boats, and the light bridge on from it to her catapult's column
        o = [(5.0, WELL), (5.4, -16.6), (6.9, -19.2), (6.9, STRIP), (ME(STRIP), STRIP)]; A.wall([(s*x, z) for x, z in o[:4]][::-s], lambda x, z: U(x, z)-.05, SD-.03, .06, 'grey'); A.wall([(s*6.9, STRIP), (s*ME(STRIP), STRIP)][::-s], lambda x, z: U(x, z)-.05, SD-.03, .06, 'grey')
        with A.at(T(s*7.8, 0, STRIP-.04) @ RY(pi)): A.door(0, U(7.8, STRIP)+.12, 0, 'z+', .68, 1.55); A.port(-1.0 if s > 0 else 1.0, 5.4, 0, 'z+', .15)
        # rails along its edge
        for a, b in ((STRIP+.05, -13.2), (-6.2, 7.5), (14.5, 21.75)): n = max(1, round((b-a)/2.4)); lines_on(A, side([(ME(z)-.1, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], s), SD, h=.95, every=1.5)
        lines_on(A, S_([(5.05, WELL-.1), (5.45, -16.6), (6.95, -19.2), (6.95, STRIP+.1)], s)[::-1], SD, h=.95, every=1.4)
        for z in SZ: cup(A, s, z)
    d = [(ME(z), z) for z in zz]; o = d[::-1][::-1]; deck_plate(A, mirror([(ME(z), z) for z in [WELL]+[q for q in zz if q > WELL+.05]]), SD, .12, 'deck')
    for s in (1, -1): q = S_([(5.0, WELL), (5.4, -16.6), (6.9, -19.2), (6.9, STRIP)][::1]+[(ME(z), z) for z in [STRIP]+[q for q in zz if STRIP+.05 < q < WELL-.05]+[WELL]], s); deck_plate(A, q, SD, .12, 'deck')
    A.wall([(x, WELL) for x in (-5.0, -2.5, 0, 2.5, 5.0)][::-1], lambda x, z: U(x, z)-.05, SD-.04, .07, 'grey')
    with A.at(T(0, 0, WELL-.04) @ RY(pi)):
        for q in (-1, 1): A.door(q*3.4, U(3.4, WELL)+.1, 0, 'z+', .7, 1.55); [A.port(q*x, 5.4, 0, 'z+', .15) for x in (.6, 1.6, 2.5, 4.4)]


def cup(A, s, z):
    """The low flat-sided cup of plate each of her high-angle twins stands in, cut off flush with her side; its floor."""
    x = s*SX; e = lambda q: min(10.3, ME(q)-.02); o = S_([(e(z+2.45), z+2.45), (8.9, z+3.3), (6.0, z+3.3), (4.75, z+2.0), (4.75, z-2.0), (6.0, z-3.2), (8.4, z-3.2), (e(z-2.45), z-2.45)], s); A.wall(o, SD-.04, SD+1.38, .05, closed=True); [A.tube([(a, v, b) for a, b in o], .05, 6, 'grey', closed=True) for v in (SD+.02, SD+1.38)]; A.lathe([(1.7, -.02), (1.7, .02), (0, .02)], x, SD, z, 'y', 40, 'deck')
    for a, b in ((5.5, 2.3), (5.5, -2.3)): A.box(1.2, .6, .5, s*a, SD+.32, z+b, .03, 'grey')


def barbettes(out):
    F = P('Barbettes'); out.append(F)
    for i, (z, y1) in enumerate(TT):
        r = 3.0; y0 = U(0, z) if i != 3 else 6.3; F.lathe([(r+.12, y0-.5), (r+.12, y1-.1), (r-.02, y1-.02), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey')
        if i in (1, 3): F.lathe([(r+.13, y1-1.15), (r+.34, y1-1.0), (r+.34, y1-.12), (r-.1, y1-.03)], 0, 0, z, 'y', 72, 'grey')


PARTS = [T_.underwater, on_side, shelter, T_.tubes, T_.forecastle, barbettes, up.tower, up.bridge, up.stairs_, up.foremast, up.funnels, up.deckhouses, up.after_director, up.boats, up.aircraft_deck, up.mainmast, T_.quarterdeck, up.rigging]
