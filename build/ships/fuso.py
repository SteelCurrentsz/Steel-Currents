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
from fuso_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn
import random
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *
import fuso_bridge as fb, fine as fn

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
import ijn_fine as jf; KINDS = {**jn.KINDS, **jf.KINDS}                              # her guns are the fleet's own, one master each
C1 = [(12.0, 43.1), (13.5, 28.6), (13.5, 14.8), (13.5, 1.3), (13.5, -12.5), (13.0, -25.9), (11.7, -35.7)]; CY = 3.56
XW = [13.15, 14.7, 14.7, 14.7, 14.7, 14.2, 12.85]                                       # how far out their wall stands by each
SEATS = [(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i], f'Turret_{i+1}', 0, v, z, 0 if i < 3 else pi) for i, (z, v) in enumerate(TT)]
HAG = [(fb.PC[0], fb.PT, fb.PC[1]), (4.45, PA, -46.4)]
A3 = [(10.4, None, 17.4, 1.3), (11.2, None, 10.4, 1.57), (11.2, None, 4.7, 1.57), (7.3, FP, -14.7, 1.57)]
A2G = [fb.G2[0], fb.G2[1], (4.55, FP, -8.8, 1.5), (2.5, fb.PF, -39.85, 1.4)]
AG1 = [(5.4, 66.0, .5), (5.1, 71.6, .5), (4.5, 77.2, .5), (3.3, 83.6, .4), (9.9, 49.0, 1.2), (10.8, 37.0, 1.4), (12.9, 21.4, 1.5), (13.0, 7.2, 1.57), (13.0, -4.6, 1.57), (12.4, -19.4, 1.57), (11.4, -30.2, 1.8), (10.4, -41.0, 1.9),
       (10.6, -56.0, 1.8), (9.9, -62.3, 1.8), (9.4, -65.2, 1.8), (8.7, -69.8, 1.9), (7.9, -74.4, 1.9), (2.7, -98.0, 2.7)]
def deck_at(x, z): return MD(x, z) if z > ZB or z < -51 else FCD(x, z)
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
FIT = dict(seed=61, dense=1.3, bridges=('Bridge_House', 'Bridge_Foot', 'Control_Tower', 'Compass_Bridge', 'Gun_Platform', 'Lamp_Deck', 'Fighting_Bridge', 'Lookout_Deck', 'Yard_Deck', 'Sight_Deck', 'Bridge_Wings', 'Tower_Trunk', 'Foretop'))
VIEWS = {'abeam': ((-190, 32, 24), (0, 29, 24), 15), 'tq': ((-52, 34, 2), (0, 30, 26), 34), 'bow': ((-72, 28, 160), (0, 9, 30), 32), 'quarter': ((76, 32, -162), (0, 7, -32), 32), 'port': ((275, 18, 0), (0, 14, 0), 45), 'stbd': ((-275, 18, 0), (0, 14, 0), 45), 'top': ((0, 290, 0), (0, 0, .01), 43),
         'bridge': ((-34, 34, 72), (0, 27, 27), 40), 'bridgeaft': ((32, 34, -6), (0, 26, 25), 42), 'tower': ((-24, 44, 56), (0, 36, 27), 36), 'towertop': ((-14, 50, 48), (0, 42, 27), 38), 'fcsl': ((26, 22, 114), (0, 7, 70), 42), 'side': ((52, 14, 52), (12, 6, 20), 40),
         'waist': ((-44, 24, -12), (0, 11, 2), 46), 'funnel': ((30, 28, 14), (0, 15, -11), 44), 'after': ((-32, 28, -72), (0, 14, -40), 42), 'aftp': ((32, 24, -26), (0, 13, -43), 44), 'quarterdeck': ((32, 26, -120), (0, 5, -78), 44), 'stern': ((-28, 13, -132), (0, 2, -95), 38), 'under': ((-44, -16, -126), (0, -5, -80), 34), 'ahead': ((0, 16, 180), (0, 22, 26), 22)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -45 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    for f in (underwater, on_side, casemates, forecastle, waist, tower, funnel, lamps, after_tower, mainmast, boats, catapult, quarterdeck, rigging): f(out)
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
    for x in (2.2, -2.2): rudder(K, [(-9.2, -86.8), (-7.0, -86.3), (-5.0, -86.2), (-3.2, -86.4)], [(-9.2, -91.6), (-6.2, -92.4), (-3.2, -92.2)], .72, x=x); K.lathe([(.48, -4.2), (.48, -1.8)], x, 0, -88.2, 'y', 20, 'hull')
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
        for z, w, r, hh in ((87.4, 3.8, .34, .95), (81.0, 4.8, .4, 1.05), (69.6, 7.0, .36, 1.0), (63.2, 7.8, .42, 1.1), (60.2, 8.8, .34, .95), (52.4, 8.6, .36, 1.0), (97.6, 1.6, .28, .85), (49.6, 6.8, .42, 1.1), (45.6, 9.6, .36, .95), (39.4, 9.4, .36, .95), (35.8, 6.6, .4, 1.05)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*6.4, U(6.4, 74), 74.0, 0, .3, 1.5); cowl(F, sg*8.6, U(8.6, 55.4), 55.4, 0, .32, 1.6); cowl(F, sg*7.6, U(7.6, 34.4), 34.4, 0, .34, 1.8)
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
        for x, z, r, h in ((7.6, 20.0, .42, 1.1), (6.4, 17.6, .36, 1.0), (8.8, 13.6, .34, .95), (9.0, 6.8, .4, 1.05), (12.8, 24.6, .34, .95), (13.2, 14.0, .3, .9), (7.4, -2.6, .42, 1.1), (6.2, 0.0, .36, 1.0), (12.9, -8.6, .32, .9), (8.8, -20.4, .42, 1.1), (5.6, -34.8, .36, 1.0), (4.8, -38.2, .4, 1.05), (8.2, -44.0, .36, .95), (10.4, -47.0, .32, .9), (4.6, -33.0, .3, .9)): mushroom(A, sg*x, U(x, z), z, r, h)
        cowl(A, sg*4.4, U(4.4, 13.6), 14.0, 0, .34, 1.8); cowl(A, sg*4.6, U(4.6, -2.0), -1.6, pi, .34, 1.8); cowl(A, sg*3.3, U(3.3, -36.6), -36.8, pi, .3, 1.5); cowl(A, sg*6.0, U(6, -17.8), -18.4, pi, .3, 1.6) if False else None
        hatch(A, sg*4.2, U(4.2, 16.4), 16.4, .95, 1.4); hatch(A, sg*12.6, U(12.6, -1.0), -1.2, .9, 1.3); hatch(A, sg*8.8, U(8.8, -27.6), -28.6, .95, 1.4); hatch(A, sg*5.0, U(5, -41), -36.6, .9, 1.3); hosereel(A, sg*7.0, U(7, 11.6), 14.4, sg*pi/2, .42, .66); hosereel(A, sg*9.6, U(9.6, -24.0), -23.6, sg*pi/2, .42, .66)
        A.box(1.6, .95, .75, sg*9.3, U(9.3, 20.7)+.5, 20.7, .05, 'grey', RY(pi/2)); A.box(1.6, .95, .75, sg*10.6, U(10.6, -33.8)+.5, -34.2, .05, 'grey', RY(pi/2)); A.box(1.3, .8, .7, sg*12.9, U(12.9, 1.4)+.42, .9, .04, 'grey', RY(pi/2)) if False else None
        raft_flat(A, sg*11.2, U(11.2, -14.4)+.24, -14.4, 1.5, 2.7, .18); raft_flat(A, sg*9.6, U(9.6, 28.0)+.24, 32.4, 1.5, 2.7, .18)
        for z in (24.8, 16.4, -16.6, -32.9): bitt(A, sg*(12.6 if z > -20 else 11.4), U(12, z), z, 0, .14, .44, .72)


# ---- the house at the foot of her tower, the 12.7 cm guns' deck -------------------------------------------------------------------------------------


def tower(out):
    """All her tower over that deck, and the conning tower before it: fuso_bridge.py."""
    fb.CT0 = FC; fb.build_all(out); fb.lamps_(LAMPS)


# ---- her funnel, and the platforms that stand round it -------------------------------------------------------------------------------------
FZ, FW, FL, FT_, FC_ = -13.0, 2.25, 2.95, 26.1, 23.2
def fov(k, v, e=0.0): return [(x*k+e*x/FW, v, FZ+q*k+e*q/FL) for x, q in oval(FW, FL, 52, .34)]
H0 = [(3.3, -16.6), (3.3, -10.7), (6.0, -10.4), (6.0, -7.2), (3.1, -6.9), (3.1, -3.3)]                 # the house her uptakes stand in


def lattice(A, x0, x1, z0, z1, ya, yb, r=.06, n=2):
    """A square lattice tower on four legs, braced crosswise on every face."""
    c = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]; [A.beam((x, ya, z), (x, yb, z), .16, .16, 'grey') for x, z in c]
    for i in range(n):
        a, b = lerp(ya, yb, i/n), lerp(ya, yb, (i+1)/n)
        for (p, q), (s, t) in zip(c, c[1:]+c[:1]): A.rod((p, a, q), (s, b, t), r*.6, 5, 'grey'); A.rod((s, a, t), (p, b, q), r*.6, 5, 'grey'); A.beam((p, b, q), (s, b, t), .09, .09, 'grey')


def funnel(out):
    A = P('Funnel'); out.append(A); y0 = FC(-10); house(A, mirror(H0), y0-.05, FP, lip=.05); o = [(x, z) for x, z in H0]
    A.tube([(x*1.003, y0+.14, -10+(z+10)*1.003) for x, z in mirror(H0)], .04, 5, 'grey', closed=True); [lit(A, H0[i], H0[i+1], v, 1.4, skip=(1,) if v < 9 else ()) for i in (0, 2, 4) for v in (8.3, 10.6)]
    doors(A, H0[4], H0[5], y0+.14, (.45,), .7, 1.6); doors(A, H0[0], H0[1], y0+.14, (.3,), .7, 1.6); wall_gear(A, H0[4], H0[5], y0+.1, FP-.4, [(.45, .15)], random.Random(21))
    A.loft([fov(1.13, FP), fov(1.1, FP+.5), fov(1.0, FP+1.3), fov(1.0, FC_)], 'grey', caps=False); A.loft([fov(1.0, FC_), fov(1.012, FC_+.02), fov(1.012, FT_-.3), fov(1.045, FT_-.22), fov(1.045, FT_), fov(.985, FT_+.02), fov(.96, FT_-.1), fov(.95, 21.0)], 'black', caps=False); A.prism([(x*.96, FZ+(z-FZ)*.96) for x, _, z in fov(1.0, 0)], 21.0, 21.05, 'black')
    for v in (14.6, 16.2, 17.8, 19.4, 21.0, 22.4): A.tube(fov(1.0, v, .008), .024, 5, 'grey', closed=True)
    for v in (24.2, 25.2): A.tube(fov(1.012, v, .008), .026, 5, 'black', closed=True)
    N = 52; base = oval(FW, FL, N, .34)
    for i in range(2, N, 4): x, q = base[i]; n = math.atan2(x/FW, q/FL); A.push(T(x, 0, FZ+q) @ RY(n)); A.cube(.12, 9.6, .02, 0, 18.2, .004, 'grey'); A.pop()
    for e in [lerp(-2.4, 2.4, i/7) for i in range(8)]: w = FW*max(0, 1-(abs(e)/FL)**2.4)**(1/2.4)*.94; A.beam((-w, FT_-.35, FZ+e), (w, FT_-.35, FZ+e), .05, .18, 'black')
    for x in (-1.4, -.47, .47, 1.4): w = FL*max(0, 1-(abs(x)/FW)**2.4)**(1/2.4)*.94; A.beam((x, FT_-.35, FZ-w), (x, FT_-.35, FZ+w), .05, .18, 'black')
    for t, rr, tp in [(s*t, r_, h) for s in (1, -1) for t, r_, h in ((.5, .16, 27.0), (.86, .11, 25.9), (1.1, .13, 25.6), (1.34, .1, 25.9), (1.62, .19, 26.8), (1.86, .11, 25.6), (2.08, .14, 25.9), (2.36, .1, 25.4), (2.65, .19, 27.4))]:
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0]/FW, base[i][1]/FL)-t+pi) % (2*pi)-pi)); x, q = base[i]; nx, nz = math.sin(t), math.cos(t); X, Z_ = x*1.04+nx*(rr+.06), FZ+q*1.03+nz*(rr+.06)
        A.tube([(X, FP+.1, Z_), (X, 17, Z_), (X, FC_, Z_)], rr, 10, 'grey'); A.tube([(X, FC_, Z_), (X, tp, Z_)], rr*1.01, 10, 'black'); A.ring(rr+.01, .025, X, tp, Z_, 'y', 10, 4, 'black' if tp > 25 else 'grey'); [A.box(rr*2+.1, .07, rr*2+.16, X-nx*.05, v, Z_-nz*.05, .01, 'grey', RY(t)) for v in (14.2, 16.6, 19.0, 21.7)]
    e = fov(1.045, 25.3, .5); A.tube(e, .035, 5, 'black', closed=True); [A.rod(e[i], fov(1.045, 25.7, .0)[i], .022, 4, 'black') for i in range(0, 52, 4)]                             # the hoop that stands off her cap
    v = 20.4; A.loft([[(x, v, z) for x, _, z in fov(1.0, v, .02)], [(x, v, z) for x, _, z in fov(1.0, v, .68)], [(x, v-.05, z) for x, _, z in fov(1.0, v, .68)], [(x, v-.05, z) for x, _, z in fov(1.0, v, .02)]], 'grey', caps=False); q_ = fov(1.0, v, .64); lines_on(A, [(x, z) for x, _, z in q_]+[(q_[0][0], q_[0][2])], v, h=.95, wires=3, every=1.4)
    for i in range(0, N, 5): x, q = base[i]; A.rod((x, v-.7, FZ+q), (x+.6*x/FW, v-.06, FZ+q+.6*q/FL), .028, 5, 'grey')
    # her two aerials for air warning, the only ones any battleship carried on her funnel, on brackets either side of it
    for s in (1, -1): [A.beam((s*2.1, y, FZ+.4), (s*3.2, y, FZ+.4), .09, .09, 'grey') for y in (21.8, 24.8)]; ladder13(A, s*3.15, 21.4, FZ+.5, 4.8, 1.0, 0)
    for s in (1, -1): A.lathe([(.13, 0), (.13, .4), (.2, .66), (.2, .76), (0, .76)], s*.5, 18.6, FZ+FL+.3, 'y', 14, 'brass'); A.tube([(s*.5, 17.8, FZ+FL+.05), (s*.5, 18.6, FZ+FL+.3)], .05, 7, 'grey'); A.rungs(s*FW, 13.4, 20.3, FZ+.9, 'x+' if s > 0 else 'x-', .42, .33, .12)
    # the platforms at her sides for the triples, on posts from the deck
    for s in (1, -1):
        q = [(3.2, -16.5), (5.6, -17.0), (8.4, -16.8), (9.3, -15.6), (9.3, -13.4), (8.0, -11.6), (6.05, -10.5)]; full = side(q+[(3.2, -10.6)], s); A.prism(full, FP-.1, FP, 'deck'); shield(A, side(q, s), FP-.1, FP+1.02, every=1.1); plated(A, side(q, s), FP-.06, FP+.96, 1.5); A.lathe([(1.1, 0), (1.1, .05), (1.0, .07)], s*A3[3][0], FP-.02, A3[3][2], 'y', 30, 'grey')
        for x, z in ((8.7, -15.9), (8.7, -13.0), (5.4, -16.3)): A.beam((s*x, FCD(x, z)-.03, z), (s*x, FP-.1, z), .18, .18, 'grey'); A.lathe([(.26, 0), (.26, .05), (.14, .1)], s*x, FCD(x, z), z, 'y', 12, 'grey'); [A.side([(z+e*.09, FP-.11), (z+e*.7, FP-.11), (z+e*.09, FP-.85)], .035, s*x, mat='grey') for e in (-1, 1)]
        A.rod((s*8.7, 7.0, -15.9), (s*8.7, FP-.4, -13.0), .04, 6, 'grey'); A.rod((s*8.7, 7.0, -13.0), (s*8.7, FP-.4, -15.9), .04, 6, 'grey'); A.beam((s*3.2, FP-.26, -15.9), (s*8.8, FP-.22, -15.9), .12, .3, 'grey'); A.beam((s*3.2, FP-.26, -13.0), (s*8.8, FP-.22, -13.0), .12, .3, 'grey')
        for x, z, a in ((4.3, -16.15, 2.9), (6.0, -16.4, 2.9), (7.8, -12.3, .7)): A.locker(s*x, FP, z, .8, .75, .45, s*a, 'grey')
        q = [(6.0, -10.3), (6.0, -7.3), (3.1, -7.0), (3.1, -3.35)]; lines_on(A, side(q, s), FP+.03, every=1.3); mushroom(A, s*2.4, FP, -4.1, .36, 1.0); cowl(A, s*2.45, FP, -5.7, 0, .28, 1.5); A.rungs(s*6.0, y0+.2, FP-.1, -8.0, 'x+' if s > 0 else 'x-', .42, .33, .11); A.locker(s*2.6, FP, -7.6, .85, .72, .42, 0, 'grey')
        x, v, z = A2G[2][:3]; A.lathe([(.8, 0), (.8, .05), (.7, .06)], s*x, FP+.0, z, 'y', 26, 'grey')
    lines_on(A, [(-3.1, -3.35), (3.1, -3.35)], FP+.03, every=1.2)


def lamps(out):
    """Her searchlights in pairs, on lattice towers before and abaft her funnel."""
    A = P('Searchlight_Towers'); out.append(A)
    for z, y, ya, z0, z1, fore in ((-17.35, LA, 13.6, -16.9, -15.9, -1), (-8.1, LA, FP, -8.9, -7.5, 1), (-5.2, LF, FP, -4.4 if False else -4.5, -3.7, 1)):
        x0 = 1.35 if fore < 0 or y > 15 else 1.35; lattice(A, -x0, x0, z0, z1, ya, y-.1, n=2)
        if fore < 0: [A.beam((s*x0, ya, z0), (s*1.4, ya-.05, FZ-FL+.35), .16, .2, 'grey') for s in (1, -1)]; [A.rod((s*x0, ya, z0), (s*1.2, ya-1.9, FZ-FL+.2), .05, 6, 'grey') for s in (1, -1)]
        o = [(1.4, z-1.2), (2.6, z-1.05), (3.0, z), (2.6, z+1.05), (1.4, z+1.2)]; deck_plate(A, mirror(o), y, .1); f = whole(o)+[(1.4, z-1.2)]; shield(A, f, y-.1, y+.5, every=.95); lines_on(A, f, y+.42, h=.55, wires=2, every=1.1)
        for s in (1, -1): A.lathe([(.75, 0), (.75, .06), (.6, .08), (0, .08)], s*1.52, y, z, 'y', 26, 'grey'); LAMPS.append(('sl_jpn110', s*1.52, y+.08, z, s)); A.rod((s*2.5, y-.1, z), (s*x0, y-1.5, (z0+z1)/2), .06, 7, 'grey')
        A.rungs(0, ya+.1, y, z1+.02 if fore > 0 else z0-.02, 'z+' if fore > 0 else 'z-', .4, .33, .1)


# ---- her after tower --------------------------------------------------------------------------------------------------------------------------
ATZ = -43.2

def after_tower(out): fb.after_tower(out, FC(-43.2), main_director)                                       # it is drawn beside her pagoda, in fuso_bridge.py


MZ = -40.55
def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); H = 30.4; us.pole(M_, (0, FC(MZ)-.1, MZ), (0, H, MZ), table([(6, .42), (18, .36), (H, .28)]), 20); [M_.ring(.43-.006*(v-8), .03, 0, v, MZ, 'y', 20, 5, 'grey') for v in (9, 12, 14.8, 20.6, 23.8, 26.6, 28.8)]
    y = H-1.2; M_.lathe([(.3, -1.4), (.62, -.5), (.72, -.1), (.72, .12), (0, .14)], 0, y, MZ, 'y', 22, 'grey'); f = [(.8, MZ-1.3), (1.5, MZ-.8), (1.5, MZ+.8), (.8, MZ+1.3)]; deck_plate(M_, mirror(f), y+.2, .07); lines_on(M_, whole(f)+[f[0]], y+.2, every=.9)
    for s in (1, -1):
        M_.lathe([(0, 0), (.13, 0), (.11, 4.0), (.05, 7.4), (0, 7.4)], 0, y-.2, MZ, 'x' if s > 0 else '-x', 12, 'grey'); [M_.rod((s*x, y-.25, MZ), (0, y-1.8-.12*x, MZ), .03, 5, 'grey') for x in (2.2, 4.2, 6.0)]
        for x in (3.0, 4.6, 6.2, 7.2): M_.lathe([(.03, 0), (.065, -.05), (.065, -.14), (0, -.19)], s*x, y-.3, MZ, 'y', 8, 'dark')
        for z1 in (.9, -.9): M_.rod((0, y-.2, MZ), (s*2.4, y+.1, MZ+z1*1.6), .05, 7, 'grey'); M_.rod((s*2.4, y+.1, MZ+z1*1.6), (s*3.8, y-.2, MZ), .02, 4, 'rail')
    us.pole(M_, (0, H-.6, MZ-.05), (0, 44.0, MZ-.2), table([(28, .2), (36, .13), (44, .05)]), 14); us.yard_on(M_, 39.6, MZ-.17, 2.9, .06, (.35, .6, .85)); us.yard_on(M_, 34.6, MZ-.12, 4.1, .075, (.3, .5, .7, .9)); us.pole(M_, (0, H-1.2, MZ+.42), (0, 35.4, MZ+.3), table([(28, .1), (36, .08)]), 10); [M_.beam((0, v, MZ+.45), (0, v, MZ-.05), .07, .07, 'grey') for v in (31.5, 33.6, 35.2)]; [M_.lathe([(.13, 0), (.13, .22), (.05, .3), (0, .31)], 0, v, MZ+.1, 'y', 10, 'dark') for v in (33.4, 38.6)]
    v = FC(MZ)+.4
    while v < H-1.5: M_.tube([(-.2, v, MZ+.3), (-.2, v, MZ+.52), (.2, v, MZ+.52), (.2, v, MZ+.3)], .014, 4, 'rail'); v += .36
    M_.tube([(0, 26.2, MZ-.2), (0, 29.8 if False else 28.4, MZ-5.4)], .07, 8, 'grey'); M_.rod((0, 29.2, MZ-.3), (0, 28.4, MZ-5.3), .014, 4, 'rail')                               # her ensign's gaff


# ---- her boats ------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s, cab in ((1, False), (-1, True)):
        x, z = 10.3, -6.0; v = FCD(x, z); [A.box(1.7, .34, .14, s*x, v+.15, z+q, .03, 'grey') for q in (-2.4, 2.4)]; fn.open_boat(A, s*x, v+.3, z, 9.0, 2.4, .85); x, z = 8.3, -34.8; v = FCD(x, z); cradle(A, s*x, v, z, 10.6, .5); (seabee(A, s*x, v+.5, z, 10.8, 2.7, 1.5) if cab else us.launch(A, s*x, v+.5, z, 10.8, 2.75, 1.5, cover=True))
        K_.davit_boat(A, s, fr(-50.4), True, 9.0, -.35)
    # her boats' derrick, hinged at the back of the tower and topped up over No.3
    a, b = Vector((7.75, fb.HR+.6, 22.3)), Vector((6.4, 24.6, 7.8)); A.lathe([(.32, 0), (.32, .1), (.26, .2), (.26, .8), (0, .8)], a.x, fb.HR, a.z-.05, 'y', 16, 'grey'); A.tube([a, a.lerp(b, .5), b], .2, 12, 'grey'); [A.ring(.22, .03, *a.lerp(b, t), 'z', 14, 5, 'grey') for t in (.2, .5, .8)]
    A.rod((3.85, fb.AA-.08, 17.2), tuple(b), .02, 4, 'rail'); A.rod((4.9, fb.AD-.1, 15.8), tuple(a.lerp(b, .55)), .016, 4, 'rail'); A.box(.24, .5, .3, b.x, b.y-.5, b.z, .04, 'dark'); A.rod((b.x, b.y-.7, b.z), (b.x, b.y-4.4, b.z), .018, 4, 'rail'); A.tube([(b.x, b.y-4.4, b.z), (b.x, b.y-4.8, b.z+.12), (b.x, b.y-4.95, b.z-.04), (b.x, b.y-4.8, b.z-.16)], .035, 6, 'dark')


CP = (-4.4, 4.55, -90.0)                                                                # the head of the catapult's column


def catapult(out):
    """What stands about her catapult: the column it turns on, the rails her aeroplanes are wheeled along, their turntable, the crane at her port quarter."""
    A = P('Aircraft_Deck'); out.append(A); x, z = CP[0], CP[2]; b = MD(x, z); h = CP[1]-b; A.lathe([(1.6, -.05), (1.6, .08), (1.35, .18), (1.3, h-.3), (1.45, h-.2), (1.45, h), (0, h)], x, b, z, 'y', 42, 'grey'); A.bolts(24, 1.5, x, b+.08, z, r=.026)
    for e in (-.55, .55): A.tube([(2.2+e, MD(2.2, z)+.05, z) for z in (-95.0, -88, -80, -74.2)], .05, 4, 'dark')
    for z in (-86.4, -77.4): A.lathe([(1.35, 0), (1.35, .07), (1.25, .1), (0, .1)], 2.2, MD(2.2, z), z, 'y', 40, 'grey'); A.ring(1.1, .04, 2.2, MD(2.2, z)+.1, z, 'y', 40, 5, 'dark')
    x = ME(-84.0)-1.25; ijn_crane(A, x, MD(x, -84.0)-.02, -84.0, pi, 8.6, 12.6, .3)


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); barbette(F, 5, MD(0, -66.4))
    for sg in (1, -1):
        for z, w, r_, hh in ((-57.6, 7.8, .4, 1.05), (-60.0, 6.6, .34, .95), (-71.8, 5.6, .38, 1.0), (-73.4, 3.6, .36, .95), (-78.8, 6.2, .34, .95), (-94.6, 1.4 if sg > 0 else 3.6, .3, .85), (-101.0, 1.8, .28, .8)): mushroom(F, sg*w, MD(w, z), z, r_, hh)
        cowl(F, sg*7.6, MD(7.6, -68.2), -68.4, pi, .3, 1.5); cowl(F, sg*5.0, MD(5.0, -95.6), -95.8, pi, .26, 1.35); hatch(F, sg*7.0, MD(7, -64.0), -63.4, .95, 1.4); hatch(F, sg*4.8, MD(4.8, -76.4), -76.6, .95, 1.4); hatch(F, sg*8.2, MD(8.2, -59.4), -58.6, .9, 1.3)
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
    for s in (1, -1):
        for t, x1 in ((.98, 6.8), (.6, 5.0)): aerial((s*lerp(1.0, 7.6, t), fb.TH-lerp(.7, 1.6, t)-.1, lerp(23.6, 20.9, t)), (s*x1, 28.95, MZ), .9)
        for t in (.3, .46, .62, .78, .94): x, y, z = lerp(3.5, 10.4, t), lerp(fb.P7+.08, fb.P7+.45, t), lerp(22.9, 18.2, t); w.rod((s*x, y-.35, z), (s*5.2, fb.WG+3.27, 21.5-2.3*t), .009, 3, 'rail') if t > .4 else None
        w.rod((s*.3, 29.4, MZ), (s*10.4, FCD(10.4, -37.6), -37.6), .016, 4, 'rail'); w.rod((s*.1, 43.2, MZ-.2), (s*7.2, 29.05, MZ), .012, 4, 'rail'); w.rod((s*4.0, 34.6, MZ-.12), (s*.1, 39.4, MZ-.17), .01, 4, 'rail'); w.rod((s*4.0, 34.55, MZ-.12), (s*6.0, 29.0, MZ), .01, 4, 'rail')
        for a in (.6, 2.5): w.rod((s*1.6*math.sin(a), FT_-.9, FZ+2.3*math.cos(a)), (s*(8.6 if a < 1 else 7.8), FC(-10), FZ+(7.6 if a < 1 else -8.6)), .014, 4, 'rail') if False else None
    a, b = (0, 43.4, MZ-.2), (0, 10.2, -105.9); w.tube([(0, lerp(a[1], b[1], t)-4.0*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); a, b = (0, fb.P9+4.75, fb.Z1+1.8), (0, MD(0, 104.4)+6.8, 104.9); w.tube([(0, lerp(a[1], b[1], t)-3.6*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
