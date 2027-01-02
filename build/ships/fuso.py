# Fuso (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The battleship Fusō as she fought in 1944: twelve 36 cm in six
twins, fourteen 15.2 cm in casemates, four twin 12.7 cm, ninety-five 25 mm in triples, pairs and
singles, one funnel between her third and her fourth turrets, and the tallest pagoda any ship had.

Where things stand along her and how high is off the US Navy's recognition plate of her class (ONI
41-42: her side and her deck from above), its intelligence drawing of 1938 and her published sizes.
Their shapes are drawn for the game with her photographs of 1933 and 1938 to look at. Her light guns
are as many as she reported in the summer of 1944; their places are the game's where no photograph
shows them. Metres: x to port, z ahead of her middle, y over her waterline. The girder of her
catapult and her big searchlights are the game's own (seaplaneFits.js, shared/lampSeats.js)."""
from ijn import *
from hullform import FT
from fuso44_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn
import random
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *
import fuso_bridge as fb
from fuso_bridge import grid, run_

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb
FC = lambda z: L.upper_y(z)                                                        # the edge of her forecastle deck
def FCD(x, z): return FC(z)+.012*13*max(0, 1-(x/13)**2)                                # and the deck itself, where her casemates carry it
HA, B1 = 10.3, 15.4                                                                # the 12.7 cm guns' deck; the roof of the house over it
B1, B2, B3, B4, B5, B6, B7, B8, B9 = 16.9, 19.5, 22.6, 25.7, 29.3, 32.9, 36.2, 39.3, 41.95    # the levels of the pagoda; the third is her compass bridge
CT, FP, LA, LF, PA, PB = 16.2, 11.8, 17.5, 14.5, 16.9, 21.9                             # her control tower's platform; round her funnel; the searchlights'; on her after tower
TT = [(56.2, 7.6), (43.5, 11.1), (6.6, 7.7), (-24.8, 9.3), (-53.5, 7.6), (-66.4, 4.5)]
KINDS = jn.KINDS
C1 = [(12.0, 43.1), (13.5, 28.6), (13.5, 14.8), (13.5, 1.3), (13.5, -12.5), (13.0, -25.9), (11.7, -35.7)]; CY = 3.56
XW = [13.15, 14.7, 14.7, 14.7, 14.7, 14.2, 12.85]                                       # how far out their wall stands by each
SEATS = [(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i], f'Turret_{i+1}', 0, v, z, 0 if i < 3 else pi) for i, (z, v) in enumerate(TT)]
HAG = [(6.7, fb.HA, 25.5), (4.1, 16.9, -46.8)]
A3 = [(10.4, None, 17.4, 1.3), (11.2, None, 10.4, 1.57), (11.2, None, 3.4, 1.57), (8.3, 9.05, -16.3, 1.57)]
A2G = [(1.4, fb.CTP, 33.2, .5), (1.6, fb.AAY, 19.6, 2.4), (5.6, 9.05, -3.3, 1.3), (3.95, 14.25, -11.6, 1.57)]
AG1 = [(5.4, 66.0, .5), (5.1, 71.6, .5), (4.5, 77.2, .5), (3.3, 83.6, .4), (9.9, 49.0, 1.2), (11.5, 32.9, 1.4), (12.9, 21.4, 1.5), (13.0, 7.2, 1.57), (13.0, -4.6, 1.57), (12.4, -19.4, 1.57), (11.4, -30.2, 1.8), (10.4, -41.0, 1.9),
       (10.6, -56.0, 1.8), (10.0, -60.6, 1.8), (9.4, -65.2, 1.8), (8.7, -69.8, 1.9), (7.9, -74.4, 1.9), (2.6, -99.4, 2.7)]
def deck_at(x, z): return fb.DK if (x, z) == (11.5, 32.9) else MD(x, z) if z > ZB or z < -51 else FCD(x, z)
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(C1): SEATS.append(('c15', f'Casemate_{s}{i+1}', sg*x, CY, z, sg*(.52 if i < 5 else 2.65)))
    for i, (x, v, z) in enumerate(HAG): SEATS.append(('h127t', f'Flak_{s}{i+1}', sg*x, v+.03, z, sg*1.57))
    for i, (x, v, z, a) in enumerate(A3): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, (FCD(x, z) if v is None else v)+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(A2G): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, z, a) in enumerate(AG1): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, deck_at(x, z)+.02, z, sg*a))
SEATS += [('aa25d', 'Twin25_C', 0, MD(0, -80.6)+.03, -80.6, pi), ('aa25s', 'Single25_C', 0, MD(0, 88.6)+.02, 88.6, 0)]
ON = {}
for n in (2, 3, 4, 5):                                                              # the pairs on the roofs of her inner turrets
    z, v = TT[n-1]; d = 1 if n < 4 else -1
    for sg, s in ((1, 'P'), (-1, 'S')): nm = f'Roof25_{n}{s}'; SEATS.append(('aa25d', nm, sg*1.95, v+2.65+.45, z-d*2.45, sg*1.57)); ON[nm] = f'No.{n}'

SHEET = {'main': ['t36', 't36a'], 'sec': ['c15'], 'on': ON, 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6800, 'ha', (-.14, 1.57), ['Four 12.7 cm/40 Type 89 twins in their shields, two a side: at the foot of her pagoda, and on', 'the platform round her after tower.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Eight triple 25 mm Type 96: three a side on her deck between her pagoda and her funnel, and one', 'a side on the platform round the funnel.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Seventeen pairs: two on the roof of each of her inner turrets, the rest up her towers, before', 'her funnel and on her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And thirty-seven singles, along her weather decks.'])]}
FIT = dict(seed=61, dense=1.3, bridges=('Bridge_House', 'Lower_Bridge', 'Compass_Bridge', 'Director_Deck', 'Pagoda', 'Foretop'))
VIEWS = {'abeam': ((-190, 32, 24), (0, 29, 24), 15), 'tq': ((-52, 34, 2), (0, 30, 26), 34), 'bow': ((-72, 28, 160), (0, 9, 30), 32), 'quarter': ((76, 32, -162), (0, 7, -32), 32), 'port': ((275, 18, 0), (0, 14, 0), 45), 'stbd': ((-275, 18, 0), (0, 14, 0), 45), 'top': ((0, 290, 0), (0, 0, .01), 43),
         'bridge': ((-34, 34, 72), (0, 27, 27), 40), 'bridgeaft': ((32, 34, -6), (0, 26, 25), 42), 'tower': ((-24, 44, 56), (0, 36, 27), 36), 'towertop': ((-14, 50, 48), (0, 42, 27), 38), 'fcsl': ((26, 22, 114), (0, 7, 70), 42), 'side': ((52, 14, 52), (12, 6, 20), 40),
         'waist': ((-44, 24, -12), (0, 11, 2), 46), 'funnel': ((30, 28, 14), (0, 15, -11), 44), 'after': ((-32, 28, -72), (0, 14, -40), 42), 'aftp': ((32, 24, -26), (0, 13, -43), 44), 'quarterdeck': ((32, 26, -120), (0, 5, -78), 44), 'stern': ((-28, 13, -132), (0, 2, -95), 38), 'under': ((-44, -16, -126), (0, -5, -80), 34), 'ahead': ((0, 16, 180), (0, 22, 26), 22)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -45 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    for f in (underwater, on_side, casemates, forecastle, waist): f(out)
    import fuso_upper as fu; n = len(out); fb.tower(out); fu.upper(out, lambda x, z: FCD(x, z+fb.DZ), LAMPS); LAMPS.append(('sl_jpn60', 3.35, fb.L3+1.12, 29.4+fb.DZ, 1)); LAMPS.append(('sl_jpn60', -3.35, fb.L3+1.12, 29.4+fb.DZ, -1))
    for f in (davits, catapult, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t36': 32, 't36a': 32, 'c15': 30, 'h127t': 34})


# ---- the outline of her casemates' wall: each gun stands half out of its corner, the wall drawn in ahead of it to let it look forward ----------
def bay(xg, zg, xo, d=1):
    i = xg-1.2; q = [(xo, zg-d*1.15), (i, zg+d*1.15), (i, zg+d*1.6), (lerp(i, xo, .42), zg+d*3.1), (lerp(i, xo, .8), zg+d*4.8), (xo, zg+d*6.4)]; return q if d > 0 else q[::-1]


W1 = [(4.2, -52.6), (6.6, -52.3), (12.2, -46.8), (12.6, -43.6)]
for i in range(6, -1, -1): W1 += bay(*C1[i], XW[i], 1 if i < 5 else -1)
W1 += [(12.5, 51.6), (11.4, 57.0), (10.6, 62.4)]


def cover(W, guns, o=.13):
    """The deck's edge over the battery: along the wall, and out over the drum of every gun."""
    out = []; cut = lambda z: next((1 for xg, zg, d in guns if -1.3 < (z-zg)*d < 1.72), None)
    for x, z in W:
        if not cut(z): out.append((x+o, z))
    for xg, zg, d in guns: X = next(a for a, b in W if abs(b-(zg-d*1.15)) < .06); out += [(X+o, zg-d*1.3), (X+o, zg+d*.28), (xg+.68, zg+d*1.32), (xg-.5, zg+d*1.68), (xg-1.05, zg+d*1.85)]
    return sorted(out, key=lambda q: q[1])


D1E = cover(W1[1:], [(x, z, 1 if i < 5 else -1) for i, (x, z) in enumerate(C1)])
D1C = [(10.02, ZB)]+[(x, z) for x, z in reversed(D1E)]+[(4.1, -52.65)]                        # the forecastle deck's edge from the break aft


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(6.6, -50.0, -5.8, 6.9, -74.4, -5.8, ((-72.3, 4.4, 7.6), (-62.4, 6.2, 8.0)), 7.0), q(3.3, -62.0, -6.8, 3.4, -83.4, -6.7, ((-81.3, 1.1, 4.2),), 9.0)])
    for x in (2.2, -2.2): rudder(K, [(-9.55, -89.0), (-9.0, -87.6), (-7.6, -87.0), (-6.2, -87.2), (-5.2, -87.8)], [(-9.55, -91.6), (-8.9, -93.2), (-7.5, -93.9), (-6.2, -93.6), (-5.2, -92.6)], .72, x=x); K.lathe([(.48, -5.4), (.48, -3.6)], x, 0, -88.2, 'y', 20, 'hull')
    bilge_keel(K, L, -36, 32, y=lambda z: -7.55+.6*((z+2)/36)**2, d=.9)


# ---- on her side ----------------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.16):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.05, n=60, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def one_anchor(F, sg, z, v, size=1.25):
    x = L.half(z, v); a = math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1); b = math.atan2(L.half(z, v+.4)-L.half(z, v-.4), .8)
    with F.at(T(sg*x, v, z) @ RY(sg*(pi/2-a)) @ RX(b) @ Matrix.Scale(size, 4)):
        F.lathe([(.66, -.3), (.74, .04), (.66, .2), (.46, .14), (.4, -.3)], 0, .55, 0, 'z', 24, 'grey'); F.lathe([(.44, .08), (0, .07)], 0, .55, 0, 'z', 16, 'black'); F.beam((0, .6, .18), (0, -1.05, .32), .26, .24, 'dark'); F.side([(.12, -1.35), (.64, -1.3), (.64, -.95), (.12, -.85)], 1.35, 0, mat='dark')
        for q in (-1, 1): F.plate([(-.24, 0), (.24, 0), (.2, .8), (0, 1.25), (-.2, .8)], .12, m=T(q*.52, -1.15, .44) @ RZ(-q*.14) @ RX(.16), c=.01, mat='dark')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (7.4, 8.4, 9.69, 11.2, 12.8, 14.3, 15.8, 17.2, 18.2)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 105.8, i/60) for i in range(61)]], .075, 6, 'grey'); F.tube([(sg*(L.half(z, sh(z)-.32)+.02), sh(z)-.32, z) for z in [lerp(ZB, 104.9, i/50) for i in range(51)]], .05, 6, 'grey')
        F.tube([(sg*(ME(z)+.014), L.main_y(z)+.014, z) for z in [lerp(-105.8, ZB-.02, i/160) for i in range(161)]], .06, 6, 'grey')                       # the edge of her quarterdeck and of the ledge over her bulge
        strake(F, sg, ZB+.1, 100, lambda z: sh(z)-2.3, .03, 40); strake(F, sg, ZB, 102, lambda z: 3.1+.25*max(0, (z-ZB)/30), .035, 40); strake(F, sg, -100, ZB, lambda z: 1.3, .03, 100); strake(F, sg, -98, -45, lambda z: L.main_y(z)-1.6, .03)
        for i in range(27):
            z = -44+4.3*i; F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.1, L.main_y(z)-.05, k/6) for k in range(7)]], .026, 5, 'grey')
        for z in (-58, -40, -19, 8, 21, 36, 55, 79, 93):
            v = 1.0; h1 = (sh(z) if z > ZB else L.main_y(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for i in range(14): z = 74.4+2.06*i; (scuttle(F, sg, z, sh(z)-1.35) if i % 6 != 4 else None)
        for i in range(10): z = 75.2+2.5*i; (scuttle(F, sg, z, sh(z)-3.7) if i % 5 != 3 else None)
        for i in range(27): z = -100.6+2.05*i; (scuttle(F, sg, z, L.main_y(z)-1.15) if i % 8 != 5 else None)
        for z in (75.6, 83, 90, -52, -60, -68, -78, -88):                                                                        # waste pipes
            t = sh(z) if z > ZB else L.main_y(z); F.tube([(sg*(L.half(z, t-.7)-.05), t-.7, z)]+[(sg*(L.half(z, v)+.07), v, z) for v in [lerp(t-.8, 1.4, k/7) for k in range(8)]], .055, 6, 'grey')
        v, zc, R = .6, -74.4, 4.2; o = lambda a: (sg*(L.half(zc+R*math.cos(a), v)+1.5*math.sin(a)**.8), v, zc+R*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .1, 8, 'grey')          # the guards over her outer screws
        for a in (.42, .86, 1.32, 1.82, 2.28, 2.72): x, _, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, zc, .22)), .06, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.4)-.04), v+1.4, lerp(z, zc, .22)), .05, 6, 'grey')
        one_anchor(F, sg, 92.4, 5.7); one_anchor(F, sg, 88.0, 5.6, 1.05) if sg < 0 else None
        z = 95.6; e = ME(z); F.push(T(sg*(e+.02), sh(z)+.05, z) @ RY(-sg*math.atan2(ME(z-.5)-ME(z+.5), 1))); [F.tube([(sg*-.12, 0, k*.95), (sg*-.12, .42, k*.8), (sg*-.1, .66, k*.5), (sg*-.06, .6, k*.24)], .13, 8, 'grey') for k in (-1, 1)]; F.beam((sg*-.1, .06, -1.0), (sg*-.1, .06, 1.0), .3, .16, 'grey'); F.pop()
    F.lathe([(.62, 0), (.62, .05), (.5, .09), (.2, .12), (0, .13)], 0, 7.5, F0-L.stem((7.5+T0)/FT)+.1, 'z', 32, 'brass')                                  # the crest at her stem
    for i in range(16): a = 2*pi*i/16; F.push(T(0, 7.5, F0-L.stem((7.5+T0)/FT)+.16) @ RZ(a)); F.box(.13, .4, .05, 0, .36, .0, .02, 'brass'); F.pop()


# ---- her casemates, and the forecastle deck over them ----------------------------------------------------------------
def casemates(out):
    A = P('Casemates'); out.append(A); o = mirror(W1); A.prism(o, lambda x, z: L.main_y(z)-.08, lambda x, z: FC(z)+.02, 'grey', top=False, bottom=False); ze = W1[-1][1]; xe = W1[-1][0]
    for sg in (1, -1):
        t = lambda z: (ZB-z)/(ZB-ze); zz = [ZB, 70.4, 68.2, 65.4, ze-.05]; X0, X1 = L.half(ZB, L.main_y(ZB)), 10.02
        skin(A, sg, [(lerp(X0, xe, t(z)), L.main_y(z)-.08, z) for z in zz], [(lerp(X1, xe, t(z)), FC(z)+.03, z) for z in zz], n=3)
        A.tube([(sg*x, FC(z), z) for x, z in D1C], .075, 6, 'grey'); A.tube([(sg*(x+.02), L.main_y(z)+.05, z) for x, z in W1[1:]], .05, 5, 'grey'); A.tube([(sg*(x+.02), FC(z)-.62, z) for x, z in W1[1:]], .028, 5, 'grey')
        for x, z in C1:                                                               # what each drum turns in: its pedestal on the ledge, the lid under the deck
            A.lathe([(1.62, L.main_y(z)-.1-CY), (1.62, -.12), (1.52, -.02), (1.4, .03), (0, .03)], sg*x, CY, z, 'y', 40, 'grey'); A.lathe([(0, -.02), (1.5, -.02), (1.5, .1), (0, .1)], sg*x, FC(z)-.12, z, 'y', 36, 'grey')
    v = 5.0; flats = [(W1[i], W1[i+1]) for i in range(len(W1)-1)]
    for i, (a, b) in enumerate(flats):
        l = math.dist(a, b); g = any(-1.4 < z-q[1] < 1.4 for z in (a[1], b[1]) for q in C1) and l < 2.6
        if i == 0 or g or l < 1.0: continue
        (lit(A, a, b, v, 1.95) if l > 3 else ports(A, a, b, v, (.5,), .16))
    for a, b in ((W1[2], W1[3]), ((14.7, 7.7), (14.7, 13.6)), ((14.7, 21.2), (14.7, 27.4)), ((14.7, -6.1), (14.7, .1)), ((14.7, -24.7), (14.7, -13.7))): doors(A, a, b, 3.12, (.72,), .74, 1.7) if a[0] == 14.7 and a[1] > -20 else None
    rng = random.Random(3)
    for a, b in (((14.7, 7.8), (14.7, 13.5)), ((14.7, 21.3), (14.7, 27.3)), ((14.7, -6.0), (14.7, 0)), (W1[-3], W1[-2])): wall_gear(A, a, b, 3.1, 6.2, [(.72, .1)], rng)
    for sg in (1, -1):                                                                # the ledge: bollards, eyes, the ladders up to her deck
        for z in (-9.6 if False else -8.4, 10.6, 24.4): A.rungs(sg*14.7, 3.1, 6.4, z, 'x+' if sg > 0 else 'x-', .42, .33, .11) if z > 0 else None
        for z in (-42, -29.6, -17.6, 6.2, 19.6, 33.4, 49.4, 58.6): bitt(A, sg*(L.half(z, 2.8)-.55), L.main_y(z), z, 0, .14, .44, .72)
        for z in (-45, -38, -22, -8, 9, 23, 38, 47, 55, 65): A.lathe([(.1, 0), (.1, .06), (.05, .1), (.05, .22), (0, .24)], sg*(L.half(z, 2.8)-.3), L.main_y(z), z, 'y', 8, 'grey')
        lines_on(A, side([(x-.12, z) for x, z in D1E if z < ZB]+[(9.9, ZB-.1)], sg), lambda x, z: FCD(x, z)-.02, every=2.0)


def barbette(A, i, y0, skirt=True):
    (z, y1), r = TT[i], 4.62; A.lathe([(r, y0-.4), (r, y1-.12), (r+.07, y1-.09), (r+.07, y1-.02), (r-.15, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); A.ring(r+.02, .05, 0, y0+.05, z, 'y', 72, 5, 'grey')
    if y1-y0 > 1.6: [A.beam(((r+.005)*math.sin(a), y0+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), y1-.14, z+(r+.005)*math.cos(a)), .2, .02, 'grey') for a in [2*pi*(k+.5)/10 for k in range(10)]]; A.ring(r+.012, .028, 0, lerp(y0, y1, .5), z, 'y', 72, 5, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); U = deck_at
    for sg in (1, -1):
        zh, xh, zc, xc = 91.6, sg*2.3, 74.6, sg*2.2; n = 26; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.1, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.12, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.5, zc+.62)], .085)
        F.lathe([(.58, 0), (.58, .17), (.42, .3), (.28, .3), (.28, .02), (0, .02)], xh, U(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.2, .42, .66): x, z = f(t); F.box(.5, .32, 1.0, x, U(x, z)+.18, z, .04, 'grey'); F.beam((x, U(x, z)+.3, z), (x, U(x, z)+.64, z-.4), .08, .08, 'dark')
        F.box(1.3, .05, 15.4, (xh+xc)/2, U(2.4, 83.4)+.03, 83.4, .02, 'dark', RX(-math.atan2(U(2.3, 91)-U(2.3, 76), 15)))
        x, z = xc, zc; v = U(x, z); F.lathe([(1.02, -.03), (1.02, .08), (.84, .14), (.68, .26), (.5, .4), (.46, .8), (.52, 1.06), (.72, 1.2), (.72, 1.34), (.58, 1.46), (0, 1.48)], x, v, z, 'y', 34, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.49*math.cos(a), v+.35, z+.49*math.sin(a)), (x+.55*math.cos(a), v+1.04, z+.55*math.sin(a)), .08, .08, 'grey')
        F.lathe([(.13, 0), (.1, .8), (0, .82)], x+sg*1.3, U(x, z-1.5), z-1.5, 'y', 12, 'grey'); F.handwheel(.28, x+sg*1.3, U(x, z-1.5)+.9, z-1.5, ax='y', mat='dark', knob=False)
        z0, w, hh = 72.2, 8.2, .85; q = side([(w, z0-6.4), (w*.55, z0-3.2), (.9, z0-.6), (.02, z0)], sg); F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .05); F.tube([(a, U(a, b)+hh, b) for a, b in q], .045, 6, 'grey')           # her breakwater
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.2, .5, .8):
                if math.dist((a, b), (c, d)) > 2: x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.04)); F.side([(0, 0), (0, hh-.05), (-.1, hh-.05), (-.75, .05), (-.75, 0)], .04, 0, mat='grey'); F.pop()
        for z, w, r, hh in ((87.4, 3.8, .34, .95), (81.0, 4.8, .4, 1.05), (69.6, 7.0, .36, 1.0), (63.2, 7.8, .42, 1.1), (60.2, 8.8, .34, .95), (52.4, 8.6, .36, 1.0), (97.6, 1.6, .28, .85), (49.6, 6.8, .42, 1.1), (45.6, 9.6, .36, .95), (39.4, 9.4, .36, .95)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*6.4, U(6.4, 74), 74.0, 0, .3, 1.5); cowl(F, sg*8.6, U(8.6, 55.4), 55.4, 0, .32, 1.6);
        hatch(F, sg*4.4, U(4.4, 85), 85.0, .95, 1.4); hatch(F, sg*7.8, U(7.8, 66.6), 66.2, .95, 1.4); hatch(F, sg*10.4, U(10.4, 47.0), 46.6, .9, 1.3); hatch(F, sg*8.0, U(8, 50.6), 50.8, .9, 1.3); hosereel(F, sg*6.2, U(6.2, 76), 76.2, sg*.3, .42, .66); hosereel(F, sg*9.6, U(9.6, 53.2), 53.2, sg*pi/2, .42, .66)
        us.paravane(F, sg*6.6, U(6.6, 63)+.5, 65.0, pi); F.box(1.5, .95, .7, sg*8.0, U(8, 47.4)+.5, 47.6, .05, 'grey', RY(pi/2)); valve(F, sg*5.6, U(5.6, 68)+.75, 68.0, 0, .14, .1, .7)
        for x, z, a in ((6.4, 61.2, 0), (9.2, 57.6, sg*.6)): F.box(1.1, .72, .55, sg*x, U(x, z)+.38, z, .04, 'grey', RY(a))
        for x, z, _ in AG1[:6]: F.lathe([(.78, 0), (.78, .05), (.7, .07)], sg*x, U(x, z)-.05, z, 'y', 26, 'grey'); ready_box(F, sg*(x-1.45 if x > 4 else x+.0), U(x, z)-.02, z-(.2 if x > 4 else 1.7), .8, .62, .45, sg*pi/2 if x > 4 else 0)
    for z, w, l in ((79.4, .9, 1.3), (98.4, .8, .9), (67.4, 1.0, 1.5)): hatch(F, 0, U(0, z), z, w, l)
    F.lathe([(.78, 0), (.78, .05), (.7, .07)], 0, U(0, 88.6)-.04, 88.6, 'y', 26, 'grey'); ready_box(F, 0, U(0, 86.6), 86.6, .8, .62, .45, 0)
    K_.lines(F, fr(104.9), fr(97.4), 1.5); K_.lines(F, fr(94.0), fr(ZB+.2), 1.8)
    K_.gear(F, tuple(fr(z) for z in (102.2, 86.4, 78.6)), tuple(fr(z) for z in (84.2, 75.0)), (), nets=(), rafts=())
    b = MD(0, 104.4); F.tube([(0, b, 104.4), (0, b+7.0, 104.9)], .06, 8, 'grey'); F.lathe([(.1, 0), (.1, .1), (0, .15)], 0, b+7.0, 104.9, 'y', 10, 'grey'); [F.rod((q*.7, b, 103.4), (0, b+2.8, 104.6), .03, 5, 'grey') for q in (-1, 1)]
    barbette(F, 0, FC(56.2)); barbette(F, 1, FC(43.5))


# ---- the open deck between her towers: her light guns' stands, ventilators, the houses round her uptakes ------------------------------------------------
def waist(out):
    A = P('Waist'); out.append(A); barbette(A, 2, FC(6.6)); barbette(A, 3, FC(-24.8)); barbette(A, 4, FC(-53.5)); U = FCD
    for sg in (1, -1):
        for x, _, z, _ in A3[:3]:
            v = U(x, z); A.lathe([(2.02, -.1), (2.02, .02), (1.1, .021), (1.1, .05), (1.0, .07), (0, .07)], sg*x, v-.02, z, 'y', 40, 'grey'); shield(A, ring_of(sg*x, z, 1.98, *((-.5, pi+.5) if sg > 0 else (pi-.5, 2*pi+.5)), 24), v-.05, v+1.02, every=.95); lockers(A, sg*x, v, z, 1.98, 5, (.2 if sg > 0 else pi+.2), (pi-.2 if sg > 0 else 2*pi-.2), .6, .55)
        for x, z, _ in AG1[6:12]: v = U(x, z); A.lathe([(.78, 0), (.78, .05), (.7, .07)], sg*x, v-.05, z, 'y', 26, 'grey'); ready_box(A, sg*(x-1.4), v-.02, z-.2, .8, .62, .45, sg*pi/2)
        for x, z, r, h in ((7.6, 20.0, .42, 1.1), (6.4, 17.6, .36, 1.0), (8.8, 13.6, .34, .95), (9.0, 6.8, .4, 1.05), (12.8, 24.6, .34, .95), (13.2, 14.0, .3, .9), (7.4, -2.6, .42, 1.1), (6.2, 0.0, .36, 1.0), (12.9, -8.6, .32, .9), (8.8, -20.4, .42, 1.1), (7.2, -31.0, .4, 1.05), (9.0, -34.4, .34, .95), (5.6, -34.8, .36, 1.0), (4.8, -38.2, .4, 1.05), (8.2, -44.0, .36, .95), (10.4, -47.0, .32, .9), (4.6, -33.0, .3, .9)): mushroom(A, sg*x, U(x, z), z, r, h)
        cowl(A, sg*4.4, U(4.4, 13.6), 14.0, 0, .34, 1.8); cowl(A, sg*4.6, U(4.6, -2.0), -1.6, pi, .34, 1.8); cowl(A, sg*7.0, U(7, -36.6), -36.8, pi, .34, 1.8); cowl(A, sg*6.0, U(6, -17.8), -18.4, pi, .3, 1.6) if False else None
        hatch(A, sg*12.6, U(12.6, -1.0), -1.2, .9, 1.3); hatch(A, sg*8.8, U(8.8, -27.6), -28.6, .95, 1.4); hatch(A, sg*5.0, U(5, -41), -36.6, .9, 1.3); hosereel(A, sg*7.0, U(7, 11.6), 14.4, sg*pi/2, .42, .66); hosereel(A, sg*9.6, U(9.6, -24.0), -23.6, sg*pi/2, .42, .66)
        A.box(1.6, .95, .75, sg*6.0, U(6, 20.4)+.5, 20.4, .05, 'grey', RY(pi/2)); A.box(1.6, .95, .75, sg*10.6, U(10.6, -33.8)+.5, -34.2, .05, 'grey', RY(pi/2)); A.box(1.3, .8, .7, sg*12.9, U(12.9, 1.4)+.42, .9, .04, 'grey', RY(pi/2)) if False else None
        raft_flat(A, sg*7.9, U(7.9, -40)+.24, -39.4, 1.5, 2.7, .18)
        for z in (24.8, 16.4, -16.6, -30.6): bitt(A, sg*(12.6 if z > -20 else 11.4), U(12, z), z, 0, .14, .44, .72)


# ---- the house at the foot of her tower, the 12.7 cm guns' deck -------------------------------------------------------------------------------------
# ---- her pagoda is fuso_bridge.py; her funnel, her after tower and her mast are fuso_upper.py -------------------------------------------------------
def davits(out):
    A = P('Davits'); out.append(A)
    for s in (1, -1): K_.davit_boat(A, s, fr(-50.4), True, 9.0, -.35)


CP = (-4.4, 4.55, -90.0)                                                                # the head of the catapult's column


def catapult(out):
    """What stands about her catapult: the column it turns on, the rails her aeroplanes are wheeled along, their turntable, the crane at her port quarter."""
    A = P('Aircraft_Deck'); out.append(A); x, z = CP[0], CP[2]; b = MD(x, z); h = CP[1]-b; A.lathe([(1.6, -.05), (1.6, .08), (1.35, .18), (1.3, h-.3), (1.45, h-.2), (1.45, h), (0, h)], x, b, z, 'y', 42, 'grey'); A.bolts(24, 1.5, x, b+.08, z, r=.026)
    # the after end of her quarterdeck in brown linoleum between brass strips, where her aeroplanes were handled: its fore edge a blunt arrow
    zf = lambda x: -80.7+8.3*abs(x)/11; A.crease = 34; edge = lambda z: ME(z)-.16; n = 14
    for i in range(n):
        for sg in (1, -1):
            u0, u1 = i/n, (i+1)/n; col = lambda u: [(x, z) for t in [k/26 for k in range(27)] for z in [lerp(-104.6, zf(u*edge(-80.7+8.3*u)), t)] for x in [min(u*edge(zf(u*10.6)), u*edge(z))]]
            c0, c1 = col(u0), col(u1); g = [[(sg*x, MD(x, z)+.022, z) for x, z in c] for c in (c0, c1)]; fb.grid(A, g, 'lino', flip=sg < 0)
    for z in run_(-103.6, -81.4, 1.95): h = edge(z); A.tube([(x, MD(x, z)+.02, z) for x in [lerp(-h, h, i/8) for i in range(9)]], .03, 4, 'brass')
    for sg in (1, -1): h = edge(-72.6); A.tube([(sg*x, MD(x, zf(x))+.02, zf(x)) for x in [lerp(0, h, i/8) for i in range(9)]], .05, 5, 'grey'); [A.tube([(sg*k*edge(z), MD(k*edge(z), z)+.02, z) for z in [lerp(-104, zf(k*10.6), i/10) for i in range(11)]], .03, 4, 'brass') for k in (.33, .66)]
    # the trolleys' rails: from abreast No.6 along her side, across her to the turntables
    way = [(8.6, -66.6), (6.7, -75.2), (4.6, -80.0), (2.6, -83.4), (1.5, -87.4), (1.5, -96.0), (-.6, -100.0)]
    for e in (-.45, .45): A.tube([(x+e, MD(x+e, z)+.07, z) for x, z in way], .045, 5, 'dark'); A.tube([(x+e*1.4, MD(x+e, z)+.03, z) for x, z in way], .05, 4, 'grey')
    for x, z in ((2.2, -84.4), (-1.6, -100.4)): A.lathe([(1.35, 0), (1.35, .09), (1.25, .12), (0, .12)], x, MD(x, z), z, 'y', 40, 'grey'); A.ring(1.1, .03, x, MD(x, z)+.12, z, 'y', 40, 5, 'dark'); [A.cube(.06, .05, 2.4, x+e, MD(x, z)+.14, z, 'dark', RY(.35)) for e in (-.45, .45)]
    q = [(ME(z)-.25, z) for z in run_(-85.0, -67.4, 2.0)]; q2 = [(x-.75, z) for x, z in q]; A.prism(q+q2[::-1], lambda x, z: MD(x, z)-.02, lambda x, z: MD(x, z)+.34, 'grey', bottom=False)      # the trough her spare floats lay in
    x, z = 6.0, -89.2; ijn_crane(A, x, MD(x, z)-.02, z, 0, 2.6, 8.4, .02)


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); barbette(F, 5, MD(0, -66.4))
    for sg in (1, -1):
        for z, w, r_, hh in ((-57.6, 7.8, .4, 1.05), (-60.0, 6.6, .34, .95), (-71.8, 5.6, .38, 1.0), (-73.4, 3.6, .36, .95), (-78.8, 6.2, .34, .95), (-94.6, 1.4 if sg > 0 else 3.6, .3, .85), (-101.0, 1.8, .28, .8)): mushroom(F, sg*w, MD(w, z), z, r_, hh)
        cowl(F, sg*7.6, MD(7.6, -68.2), -68.4, pi, .3, 1.5); cowl(F, sg*4.2, MD(4.2, -97.0), -97.4, pi, .26, 1.35); hatch(F, sg*7.0, MD(7, -64.0), -63.4, .95, 1.4); hatch(F, sg*4.8, MD(4.8, -76.4), -76.6, .95, 1.4); hatch(F, sg*8.2, MD(8.2, -59.4), -58.6, .9, 1.3)
        hosereel(F, sg*6.8, MD(6.8, -71.0), -74.6, sg*pi/2, .42, .66); F.box(1.2, .9, 1.4, sg*6.2, MD(6.2, -55.0)+.45, -57.2, .05, 'grey')
        for x, z, _ in AG1[12:18]: F.lathe([(.78, 0), (.78, .05), (.7, .07)], sg*x, MD(x, z)-.04, z, 'y', 26, 'grey'); ready_box(F, sg*(x-1.35 if x > 4 else x), MD(x, z), z-(.2 if x > 4 else -1.6), .8, .62, .45, sg*pi/2 if x > 4 else 0)
        z0, z1 = -70.6, -65.4; x, w = sg*(ME(-68)+.5), L.main_y(-68)-.5; F.stairs((x, w-.05, z0), (x, w+.02, z1), .82); [F.beam((sg*(ME(e)-.3), w-.2, e), (x+sg*.44, w-.16, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]; F.box(1.0, .08, 1.3, sg*(ME(-64.6)+.45), L.main_y(-64.6), -64.6, .02, 'grey')
    x, z = 0, -92.6; v = MD(x, z); F.lathe([(.86, -.03), (.86, .07), (.68, .13), (.54, .24), (.42, .36), (.38, .72), (.44, .94), (.62, 1.08), (.62, 1.2), (.5, 1.3), (0, 1.32)], x, v, z, 'y', 30, 'grey'); [F.beam((x+.41*math.cos(a), v+.32, z+.41*math.sin(a)), (x+.47*math.cos(a), v+.92, z+.47*math.sin(a)), .07, .07, 'grey') for a in [2*pi*i/8 for i in range(8)]]
    F.lathe([(.8, 0), (.8, .05), (.7, .06)], 0, MD(0, -80.6)-.02, -80.6, 'y', 26, 'grey'); shield(F, ring_of(0, -80.6, 1.55, .5, 2*pi-.5, 22) if False else ring_of(0, -80.6, 1.55, -.9, .9, 14), MD(0, -80.6)-.05, MD(0, -80.6)+.8, every=.9); ready_box(F, 0, MD(0, -78.6), -78.2, 1.0, .8, .5, 0)
    z = -84.6; v = MD(0, z); F.prism([(1.0, z-1.5), (1.0, z+1.5), (-1.0, z+1.5), (-1.0, z-1.5)] if False else [(.0-.3, z-1.5), (-.3, z+1.5), (-1.9, z+1.5), (-1.9, z-1.5)], v-.05, v+.42, 'grey', bottom=False, top=False); F.push(T(-1.1, 0, 0)); F.front([(-.88, v+.42), (.88, v+.42), (0, v+.86)], 3.1, z, mat='grey')           # the skylight over her admiral's cabin
    for q in (-1, 1):
        for e in (-.95, 0, .95):
            with F.at(T(q*.44, v+.655, z+e) @ RZ(-q*.464)): F.cube(.56, .03, .62, 0, .02, 0, 'glass')
    F.pop()
    for z, w, l in ((-74.6, 1.0, 1.5), (-96.6, .85, 1.0)): hatch(F, 0, MD(0, z), z, w, l)
    K_.lines(F, fr(-46.0 if False else -47.4), fr(-102.4), 1.8); o = [(ME(z)-.12, z) for z in (-102.8, -104.0, -105.0, -105.6)]+[(.9, -106.0)]; lines_on(F, (o+[(-x, z) for x, z in o[::-1]])[::-1], lambda x, z: MD(x, z)-.01, every=1.4)
    K_.gear(F, tuple(fr(z) for z in (-55.8, -72.4, -86.6, -98.8)), tuple(fr(z) for z in (-60.2, -80.6, -94.6)), (), nets=(), rafts=())
    z = -103.6; v = MD(0, z); F.tube([(0, v, z), (0, v+6.8, z-2.7)], .055, 8, 'grey'); F.lathe([(.1, 0), (.1, .09), (0, .13)], 0, v+6.8, z-2.7, 'y', 10, 'grey'); [F.rod((q*.7, v, z+.9), (0, v+2.5, z-1.0), .028, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins:
            c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    Z = fb.DZ; MZ = -39.3+Z
    for s in (1, -1):
        for x0, x1 in ((3.0, 4.0), (2.4, 2.6)): aerial((s*x0, 36.9, 23.0+Z), (s*x1, 34.1, MZ), .9)
        for t in (.42, .62, .76, .9): x, y, z = lerp(2.9, 8.2, t), lerp(32.35, 32.75, t), lerp(25.0, 20.4, t)+Z; w.rod((s*x, y-.3, z), (s*(4.9+.9*t), fb.L3+1.15, 21.6+Z-.4*t), .009, 3, 'rail')
    a, b = (0, 41.6, MZ), (0, 10.2, -105.9); w.tube([(0, lerp(a[1], b[1], t)-4.0*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); a, b = (0, 42.6, 26.35+Z), (0, MD(0, 104.4)+6.8, 104.9); w.tube([(0, lerp(a[1], b[1], t)-3.6*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
