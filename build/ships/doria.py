"""Steel Currents: Naval Battles. The battleship Andrea Doria as rebuilt between 1937 and 1940: ten 320 mm in
two triples and two twins, twelve 135 mm in four triples crowded round the foot of her tower, ten 90 mm in
single stabilised houses along her side, two slim funnels with slanted caps, a round tower stepped like the
Littorios', and a deck cut down abreast her after funnel.

What stands where along her and across her, and how high, is off the US Navy's recognition plate of her class
of 1943 (ONI 202, a side and a plan to one scale); what she looks like close to is off photographs of her at
Malta in September 1943 and at anchor, and of the Caio Duilio at sea. What none of them shows is the game's.
Metres: x to port, z ahead of her middle, y over her waterline. Her searchlights are the game's own
(shared/lampSeats.js)."""
from regia import *
import regia as rg
import roma as ro
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from doria_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; FC = lambda z: L.upper_y(z); FM = lambda z: L.main_y(z)
def U(x, z): return MD(x, z)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight))
cir = lambda r, z, n=48, e=1.0: [(r*math.sin(a), z+r*e*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
AH, HC, FA = 6.72, 9.5, 11.15                                                        # the roofs of the house abaft the break and of the long one amidships; the floor of her light guns' platforms
TT = [(42.4, 7.72), (28.8, 11.72), (-45.8, 8.45), (-59.9, 5.02)]
S135 = [(8.75, 9.3, 11.2, 0), (7.4, 7.2, 19.5, 0)]
H90 = [(10.9, z) for z in (-23.3, -17.6, -11.9, -6.15, -.4)]; HY = 7.12
KINDS = rg.KINDS
SEATS = [(k, f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (k, (z, v)) in enumerate(zip(('t320t', 't320w', 't320x', 't320t'), TT))]
A37 = [(7.55, FA, 5.0, 1.2)]; S37 = [(6.3, FA, 2.2, 1.7)]
A20 = [(5.0, HC, -27.6, 1.8), (3.0, 16.85, 6.3, 1.9), (6.4, None, -72.4, 2.2), (8.6, None, 37.2, .8)]
ON = {}
for i, (z, v) in ((1, TT[1]), (2, TT[2])):
    for sg, s in ((1, 'P'), (-1, 'S')): nm = f'Roof37_{i+1}{s}'; SEATS.append(('aa37i', nm, sg*3.35, v+2.99, z-5.8 if i == 1 else z+5.8, sg*(1.2 if i == 1 else 1.9))); ON[nm] = f'No.{i+1}'
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S135): SEATS.append(('t135i', f'Second_{s}{i+1}', sg*x, v, z, a))
    for i, (x, z) in enumerate(H90): SEATS.append(('h90', f'Ninety_{s}{i+1}', sg*x, HY, z, sg*pi/2))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(S37): SEATS.append(('aa37is', f'Single37_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(A20): SEATS.append(('aa20i', f'Twin20_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SEATS.append(('aa37is', 'Single37_A', 0, U(0, -79.0)+.06, -79.0, pi))
SHEET = {'main': ['t320t', 't320w', 't320x'], 'sec': ['t135i'], 'on': ON, 'pieces': {}, 'reach': {}, 'aa': [
    ('h90', '90 mm/50 Ansaldo 1939', 90, 2.6, 7000, 'dp', (-.052, 1.309), ['Ten 90 mm/50 in single stabilised houses, five a side along her deck.'], 'dp'),
    ('aa37i', '37 mm/54 Breda twin', 37, .4, 3500, 'aa2', (-.175, 1.396), ['Six 37 mm/54 Breda twins: a pair on the stand over No.2, a pair over No.3, and one a side', 'on the platforms abreast her tower.']),
    ('aa37is', '37 mm/54 Breda', 37, .4, 3500, 'aa1', (-.087, 1.571), ['Three single 37 mm/54: one a side beside those twins, one on her quarterdeck.']),
    ('aa20i', '20 mm/65 Breda twin', 20, .12, 1800, 'aa20', (-.175, 1.571), ['Eight 20 mm/65 Breda twins: her forecastle, the bridge behind her tower, her boat deck and her quarterdeck.'])]}
FIT = dict(seed=61, dense=1.25, bridges=('Tower_Foot', 'Bridge', 'Tower', 'After_Tower'))
VIEWS = {'port': ((258, 16, 0), (0, 12, 0), 43), 'top': ((0, 268, 0), (0, 0, 0), 42), 'bow': ((-68, 28, 154), (0, 8, 28), 32), 'quarter': ((74, 34, -160), (0, 6, -32), 32), 'bridge': ((-27, 22, 44), (0, 18, 13), 40), 'bridgeaft': ((27, 28, -14), (0, 18, 10), 44), 'tower': ((-17, 30, 38), (0, 25, 14), 36), 'ahead': ((0, 17, 72), (0, 17, 14), 32),
         'waist': ((40, 27, -32), (2, 10, -8), 44), 'funnel': ((26, 28, 14), (0, 14, -8), 42), 'after': ((-28, 24, -62), (0, 10, -34), 42), 'fcsl': ((25, 20, 104), (0, 7, 66), 42), 'stern': ((-28, 11, -122), (0, 3, -86), 38), 'under': ((-38, -15, -118), (0, -5, -76), 34), 'side': ((38, 17, 34), (6, 9, 8), 46), 'guns': ((22, 19, 66), (0, 10, 36), 38), 'aft': ((20, 16, -84), (0, 7, -52), 42)}
AZ = -34.6; LV = 18.3
LAMPS = [('sl_eu120', sg*x, y, z, sg) for x, y, z in ((1.75, LV+.07, AZ-1.2), (1.75, LV+.07, AZ+1.35)) for sg in (1, -1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 38 else 'wood', 16); dk(low, lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t320t': 26, 't320w': 26, 't320x': 26, 't135i': 34, 'h90': 34})


def storey(A, o, y0, y1, dv={}, pv=None, rng=None, step=1.7, lip=.1, roof='deck', foot=None):
    """A storey of a deckhouse on her: its walls through `o` (port side, aft to forward), its roof plate, beads, doors `dv` {wall: places}, a row of scuttles at `pv`, what hangs on it."""
    lo = foot or (lambda x, z: y0); A.prism(mirror(o), (lambda x, z: lo(x, z)-.05) if foot else y0-.02, y1-.09, 'grey', top=False, bottom=False); deck_plate(A, mirror(o), y1, lip, mat=roof); A.tube([(x*1.003, lo(x, z)+.06, z) for x, z in mirror(o)], .032, 5, 'grey', closed=True)
    for i, (a, b) in enumerate(zip(o, o[1:])):
        l = math.dist(a, b); d = dv.get(i, ()); v = lo((a[0]+b[0])/2, (a[1]+b[1])/2)+.1; doors(A, a, b, v, d, .68, 1.58) if d else None
        if rng and l > 1.2: wall_gear(A, a, b, v, y1-.15, [(t, .5/l) for t in d], rng)
        n = max(1, round(l/step))
        if pv and l > 1.1: ports(A, a, b, pv, [(j+.5)/n for j in range(n) if not d or min(abs((j+.5)/n-t) for t in d) > .8/l], .15)


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(3.6, -50.0, -7.0, 4.1, -73.4, -6.5, ((-71.6, 1.2, 4.5),), 8.4)])                                                                 # two shafts, since they took the outer pair out of her
    rudder(K, [(-9.0, -80.2), (-7.0, -79.6), (-4.4, -79.4), (-2.6, -79.5)], [(-8.9, -86.2), (-6.0, -87.0), (-2.4, -86.8)], .9); K.lathe([(.5, -4.0), (.5, -2.0)], 0, 0, -81.2, 'y', 20, 'hull'); rudder(K, [(-8.7, -68.6), (-7.6, -68.2), (-6.2, -68.1)], [(-8.6, -72.6), (-7.4, -73.0), (-5.0, -72.8)], .55)
    bilge_keel(K, L, -26, 30, y=lambda z: -7.7+.5*((z-2)/30)**2, d=.85)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (2.4, 3.6, 5, 6.6, 8.2, 9.6, 11, 12.6, 14.2, 15.8, 17.05)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.016), sh(z)+.02, z) for z in [lerp(ZB, 92.8, i/100) for i in range(101)]], .07, 6, 'grey'); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.02, z) for z in [lerp(ZB, -89.6, i/60) for i in range(61)]], .07, 6, 'grey')
        strake(F, sg, ZB+.1, 91.6, lambda z: sh(z)-.4, .04, 90); strake(F, sg, -88, 88, lambda z: min(lo(z)-.1, sh(z)-2.2) if z > ZB else lo(z)-.45, .03, 90); strake(F, sg, -62, 58, 2.45, .055, 80); strake(F, sg, -62, 58, .35, .04, 80)
        for e in (-62, 58): F.tube([(sg*L.half(e, v), v, e) for v in [lerp(.1, 2.45, i/6) for i in range(7)]], .045, 6, 'grey')
        for i in range(29):
            z = -22.0+3.9*i
            if z < 84: F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(lo(z)-.1, sh(z)-.4, k/4) for k in range(5)]], .02, 5, 'grey')
        for i in range(44):
            z = -86.0+3.9*i
            if z < 80: F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(2.45 if -62 < z < 58 else .2, lo(z)-(.12 if z > ZB else .45), k/4) for k in range(5)]], .018, 5, 'grey')
        for z in (72, 50, 26, 2, -20, -40, -66, -80):                                                                                         # rungs up her side
            v = .8; h1 = (sh(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        # her scuttles where the plate has them
        for p in (28, 88, 147, 203, 245, 287, 357, 434, 491, 556, 625, 670, 714, 760, 833, 862): scuttle(F, sg, p/22+25.1, sh(p/22+25.1)-.8)
        for p in (12, 42, 80, 112, 196, 258, 316, 390, 486, 519, 567, 623, 676, 725, 785, 847, 905): scuttle(F, sg, p/22+25.1, 3.35, .15)
        for p in (723, 756, 793, 905): scuttle(F, sg, p/22+25.1, 1.0, .14)
        for p in (192, 260, 290, 368, 455, 547, 572, 679, 710, 745, 777, 827, 893, 955, 1010, 1067, 1126): z = p/20.05-32.39; scuttle(F, sg, z, sh(z)-.85)
        for p in (192, 230, 290, 370, 420, 474, 506, 573, 602, 633, 732, 833, 870, 923, 975, 1033, 1080, 1118): scuttle(F, sg, p/20.05-32.39, 3.35, .15)
        for p in (128, 185, 242, 291, 365, 398, 461, 515, 573, 635, 687, 778, 813, 895, 935, 995, 1058, 1106, 1165, 1189, 1312, 1367, 1425, 1536): scuttle(F, sg, p/22.7-94.4, 3.05, .15) if p > 140 else None
        for p in (258, 271, 345, 391, 440, 511, 540, 607, 687): scuttle(F, sg, p/22.7-94.4, .95, .14)
        for z in (66, 52, 38, 24, 6, -12, -30, -50, -70): t = sh(z) if z > ZB else lo(z); b_ = 2.6 if -62 < z < 58 else 1.0; F.tube([(sg*(L.half(z, t-.6)-.05), t-.6, z)]+[(sg*(L.half(z, v)+.065), v, z) for v in [lerp(t-.7, b_, k/7) for k in range(8)]], .052, 6, 'grey')
        one_anchor(F, sg, 83.6, sh(83.6)-1.95, 1.1)
        q = [(sg*(L.half(z, 4.7)+.21), 4.7, z) for z in [lerp(35, 22, i/6) for i in range(7)]]; F.tube(q, .125, 10, 'wood'); [F.cube(.38, .12, .15, a-sg*.11, b-.16, c, 'grey') for a, b, c in q[::3]]                              # a boom housed along her side
        z0, z1 = -39.6, -33.6; x, v = sg*(ME(-36.6)+.5), lo(-36.6)-.55; F.stairs((x, v-.05, z0), (x, v+.03, z1), .8); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.42, v-.13, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------
def stripes(out):
    """The broad red and white bands across her forecastle that told her own airmen whose she was."""
    A = P('Forecastle_Bands'); out.append(A); m = .62; w = 3.2; z0 = 48.6; N = 14
    def ends(c):
        r = []
        for s in (1, -1):
            x = 6.0*s
            for _ in range(30): x = s*max(0, ME(min(92.8, max(40, c+m*x)))-.42)
            r.append(x)
        return r
    for k in range(16):
        a, b = z0+k*w, z0+(k+1)*w; ea, eb = ends(a), ends(b)
        if b+m*max(eb) > 91.4 or min(abs(e) for e in eb) < .5: break
        V = []
        for c, e in ((a, ea), (b, eb)): V += [(x, U(x, c+m*x)+.03, c+m*x) for x in [lerp(e[1], e[0], i/N) for i in range(N+1)]]
        A.add(V, [(i, N+1+i, N+2+i, i+1) for i in range(N)], 'red' if k % 2 == 0 else 'white')


def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 69.6, 83.8; dk = .03
    for sg in (1, -1):
        xc, xh = sg*1.85, sg*3.0; n = 28; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.15, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.15, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.56, zc+.7)], .1); F.cable([(xc-sg*.8, U(xc, zc)+.5, zc+.15), (xc-sg*.9, U(xc, zc)+.22, zc-.95), (xc-sg*.45, U(xc, zc)+.16, zc-1.9)], .1)
        F.lathe([(.7, 0), (.7, .18), (.55, .36), (.4, .36), (.38, .02), (0, .02)], xh, U(xh, zh), zh+.15, 'y', 26, 'grey')
        for t in (.25, .5, .75): x, z = f(t); F.box(.56, .32, 1.1, x, U(x, z)+.18, z, .05, 'grey'); F.beam((x, U(x, z)+.32, z), (x, U(x, z)+.7, z-.45), .09, .09, 'dark')
        for x, z, k in ((xc, zc, .95), (sg*2.0, 75.6, .6)):
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.4, -.05), (1.4, .08), (1.16, .14), (.98, .3), (.72, .5), (.66, .95), (.78, 1.3), (.98, 1.42), (1.0, 1.5), (1.0, 1.82), (.9, 1.9), (0, 1.94))], x, v, z, 'y', 38, 'grey'); [F.box(.2*k, .16*k, .05, x+1.0*k*math.sin(a), v+1.66*k, z+1.0*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(10): a = 2*pi*i/10; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.12, .2), (.84, .44), (.72, .8), (.78, 1.12), (.95, 1.38))], .06*k, 5, 'dark')
            F.bolts(16, 1.27*k, x, v+.08*k, z, r=.028)
        F.lathe([(.14, 0), (.11, .85), (0, .87)], sg*3.8, U(3.8, 68), 68.0, 'y', 12, 'grey'); F.handwheel(.32, sg*3.8, U(3.8, 68)+.96, 68.0, ax='y', mat='dark', knob=False)
        for x, z, r, h, w in ((1.0, 88.2, .3, .72, 0), (2.6, 80.0, .36, .82, 1), (3.9, 77.4, .34, .8, 0), (4.8, 72.2, .38, .86, 0), (5.6, 66.8, .36, .82, 1), (3.0, 64.4, .4, .9, 0), (6.8, 61.6, .38, .86, 0), (4.6, 58.4, .4, .9, 0), (7.8, 55.6, .38, .86, 0), (8.4, 48.0, .4, .9, 1), (9.4, 42.8, .38, .86, 0), (7.6, 34.6, .4, .9, 0), (10.4, 30.8, .38, .86, 0), (7.0, 25.6 if False else 33.0, .36, .82, 0)): fungo(F, sg*x, U(x, z)+(dk if 53 < z < 87 else 0), z, r, h, bool(w))
        for x, z, w, l in ((5.0, 62.6, .95, 1.35), (6.6, 52.8, .95, 1.35), (9.6, 38.8, .95, 1.4), (10.0, 26.6, .95, 1.35)): hatch(F, sg*x, U(x, z)+dk, z, w, l)
        for x, z, a in ((5.0, 75.0, .3), (7.6, 59.0, .25), (10.6, 35.2, pi/2)): hosereel(F, sg*x, U(x, z)+dk, z, sg*a, .42, .66)
        for x, z, a in ((6.2, 69.4, .25), (9.0, 45.4, .1), (10.8, 28.8, 0)): F.box(.85, 1.35, .58, sg*x, U(x, z)+.7, z, .04, 'grey', RY(sg*(pi/2+a)))
        cable_drum(F, sg*7.4, U(7.4, 50.4), 50.4, 0, .64, 1.0); us.paravane(F, sg*8.6, U(8.6, 40)+.48, 40.6, pi); x, z = A20[3][0], A20[3][2]; F.lathe([(.8, -.02), (.8, .05), (0, .05)], sg*x, U(x, z)-.02, z, 'y', 28, 'grey'); shield(F, ring_of(sg*x, z, 1.55, 0, 2*pi, 26)[:26], U(x, z)-.05, U(x, z)+1.0, closed=True, every=1.1)
        q = side([(8.9, 47.4), (6.0, 49.6), (3.0, 51.4), (.02, 52.4)], sg); hh = .7; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .055); F.tube([(a, U(a, b)+hh, b) for a, b in q], .046, 6, 'grey')
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.18, .5, .82): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.035)); F.side([(0, 0), (0, hh-.05), (-.09, hh-.05), (-.66, .05), (-.66, 0)], .038, 0, mat='grey'); F.pop()
    for z, w, l in ((86.0, .75, .95), (77.6, .9, 1.3), (66.0, 1.0, 1.4), (61.0, 1.5, 1.5), (58.6, 1.2, 1.4)): hatch(F, 0, U(0, z)+dk, z, w, l)
    for z in (80.6,): v = U(0, z)+dk; F.lathe([(.75, 0), (.75, .1), (.5, .18), (.46, .46), (0, .46)], 0, v, z, 'y', 24, 'grey'); F.box(.92, .66, .74, 0, v+.77, z, .05, 'grey'); [F.cyl(.18, .15, q*.53, v+.79, z, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(91.6), fr(85.6), 1.45); K_.lines(F, fr(81.8), fr(24.6), 1.8); K_.gear(F, tuple(fr(z) for z in (88.6, 74.0, 60.0, 45.0, 31.0)), tuple(fr(z) for z in (71.4, 55.4, 43.0)), (), nets=(), rafts=())
    b = U(0, 91.6); F.tube([(.25, b, 91.6), (.25, b+5.4, 91.8)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .1), (0, .14)], .25, b+5.4, 91.8, 'y', 10, 'grey'); [F.rod((.25+q*.5, b, 90.6), (.25, b+2.2, 91.7), .026, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets, the stands of her other guns ------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 4.86
    for i, (z, y1) in enumerate(TT):
        y0 = (FC if i < 2 else FM)(z); v1 = y1-.2; A.lathe([(r, y0-.4), (r, v1-.12), (r+.06, v1-.09), (r+.06, v1-.02), (r-.12, v1), (0, v1)], 0, 0, z, 'y', 76, 'grey'); A.ring(r+.02, .045, 0, U(0, z)+.02, z, 'y', 76, 5, 'grey')
        [A.beam(((r+.005)*math.sin(a), y0+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), v1-.14, z+(r+.005)*math.cos(a)), .2, .02, 'grey') for a in [2*pi*(k+.5)/14 for k in range(14)]]
        if i in (0, 3): continue
        fd = 1 if i == 1 else -1; m = lerp(y0, v1, .54); A.ring(r+.012, .03, 0, m, z, 'y', 76, 5, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            for s in (1, -1):
                for a in (.3, .95, 1.5): A.push(RY(s*a)); A.port(0, v1-.7, r, 'z+', .16); A.port(0, y0+1.5, r, 'z+', .16) if a != .95 else None; A.pop()
                A.push(RY(s*.66)); A.door(0, U(3, z)+.12, r, 'z+', .7, 1.6); A.pop(); A.push(RY(s*1.24)); A.rungs(0, y0+.4, v1-.1, r, 'z+', .4, .33, .12); A.pop(); A.push(RY(s*.98)); A.tube([(-1.0, m+.5, r+.05), (0, m+.48, r+.24), (1.0, m+.5, r+.05)], .15, 9, 'canvas'); A.pop()
                A.push(RY(s*.12)); A.box(.7, .95, .2, .5, U(1, z+4)+1.0, r+.06, .03, 'grey'); A.pop()


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for i, (x, v, z, _) in enumerate(S135):
            b = U(x, z)-.25; A.lathe([(2.58, b), (2.58, v-.3), (2.66, v-.2), (2.66, v-.15), (0, v-.15)], s*x, 0, z, 'y', 54, 'grey'); A.ring(2.6, .032, s*x, U(x-2, z)+.05, z, 'y', 54, 5, 'grey')
            if i == 0:
                A.ring(2.595, .026, s*x, lerp(b, v, .55), z, 'y', 54, 5, 'grey')
                for a in (.5, 1.3, 2.1): A.push(T(s*x, 0, z) @ RY(s*a)); A.port(0, b+1.7, 2.58, 'z+', .15); A.pop()
                A.push(T(s*x, 0, z) @ RY(s*1.72)); A.door(0, U(x, z)+.12, 2.58, 'z+', .66, 1.55); A.pop(); A.push(T(s*x, 0, z) @ RY(s*.9)); A.rungs(0, b+.4, v-.2, 2.58, 'z+', .38, .33, .12); A.pop()
        for i, (x, z) in enumerate(H90):                                                                                                   # the round pedestals, each with its foot's flange, its door, its cable trunks
            b = U(x, z)-.12; v = HY-.05; A.lathe([(2.04, b), (2.04, b+.12), (1.96, b+.16), (1.96, v-.12), (2.02, v-.1), (2.02, v), (0, v)], s*x, 0, z, 'y', 50, 'grey')
            for a in (1.2, 1.75, 5.0): A.push(T(s*x, 0, z) @ RY(s*a)); A.box(.24, .26, .16, 0, b+.32, 2.02, .02, 'grey'); A.pop()
        for i in range(4): z = lerp(H90[i][1], H90[i+1][1], .5); x = 12.3; A.box(.5, .78, 1.1, s*x, U(x, z)+.4, z, .04, 'grey'); A.cube(.04, .5, .85, s*(x+.26), U(x, z)+.42, z, 'dark') if i % 2 else None; ready_box(A, s*6.6, U(6.6, z), z, 1.0, .9, .5, s*pi/2)


# ---- the houses down her middle -----------------------------------------------------------------------------------------------------------------------
G1 = [(3.6, -43.0), (5.6, -41.6), (7.2, -38.6), (7.9, -34.0), (8.3, -24.4)]
H1 = [(2.4, -32.8), (5.0, -32.4), (5.6, -31.4), (5.7, -24.4), (5.7, -14.0), (5.7, -3.0), (5.7, 7.0), (5.2, 9.0), (4.0, 10.6)]
def house_(out):
    A = P('Deckhouse'); out.append(A); rng = random.Random(41)
    ys = [lerp(L.main_y(ZB)-.3, L.upper_y(ZB), i/8) for i in range(9)]; V = [(L.half(ZB, y)*u*.999, y if j < 8 else U(L.half(ZB, y)*u, ZB+.01), ZB) for j, y in enumerate(ys) for u in [lerp(-1, 1, i/16) for i in range(17)]]; A.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(8) for i in range(16)], 'grey')           # the wall her deck is cut down at
    A.tube([(x, U(x, ZB+.01)+.01, ZB-.01) for x in [lerp(-1, 1, i/20)*L.half(ZB, L.upper_y(ZB)) for i in range(21)]], .055, 6, 'grey')
    storey(A, G1, 4, AH, {0: (.5,), 1: (), 2: (.5,), 3: (.2, .55, .85)}, 5.75, rng, 1.7, .06, 'wood', foot=lambda x, z: U(x, min(z, ZB-.05)))
    storey(A, H1, 6.7, HC, {1: (), 3: (.3, .75), 4: (.15, .5, .85), 5: (.12, .4, .7, .92), 6: (.2, .55), 7: (.5,)}, 8.5, rng, 1.75, .1, foot=lambda x, z: AH if z < ZB+.1 else U(x, z))
    for s in (1, -1):
        A.stairs((s*9.6, U(9.6, ZB-2.4), ZB-2.5), (s*9.6, U(9.6, ZB+.2), ZB+.05), .9); [A.port(s*x, U(x, ZB-.5)+1.55, ZB-.01, 'z-', .16) for x in (11.2, 12.4)]; [A.cube(.13, 2.3, .025, s*x, 5.3, ZB-.01, 'grey') for x in (8.9, 10.8, 13.0)]
        for z, w in ((-20.4, 1.8), (-9.0, 1.6), (-.6, 1.8)): A.push(T(s*5.72, U(5.7, z)+1.45, z) @ RY(s*pi/2)); A.box(w, 1.1, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.2, .04, .06, 0, -.44+.14*k, .09, 'dark') for k in range(7)]; A.pop()
        lines_on(A, side([(3.7, -42.9), (5.6, -41.5), (7.15, -38.6), (7.85, -34.0), (8.2, -25.4)], s), AH, every=1.6); lines_on(A, side([(2.5, -32.75), (4.95, -32.35), (5.5, -31.4), (5.6, -24.4), (5.6, -11.9)], s), HC, every=1.5); lines_on(A, side([(5.6, -6.2), (5.6, .1)], s), HC, every=1.5)
        for z in (-28.6, -12.8): A.rungs(s*5.72, (AH if z < ZB else U(5.7, z))+.2, HC-.1, z, 'x+' if s > 0 else 'x-', .42, .33, .11)
        x = 6.35; A.stairs((s*x, U(6.3, -16), -16.2), (s*x, HC, -19.4), .7); A.box(.95, .08, 1.0, s*(x-.1), HC-.02, -19.9, .02, 'grey')
        for x, z, r, h in ((4.8, -10.8 if False else -5.0, .38, .85), (3.4, -8.0, .4, .9), (4.6, -14.8, .38, .85), (1.2, -8.2, .36, .8), (4.7, 1.0, .38, .85)): fungo(A, s*x, HC, z, r, h)
        for x, z, r, h in ((6.6, -29.6, .36, .82), (3.4, -39.4, .38, .85), (5.8, -37.4, .36, .82)): fungo(A, s*x, AH, z, r, h)
        cowl(A, s*4.9, HC, -20.6, pi, .32, 1.8); hosereel(A, s*5.0, HC, -17.8, s*pi/2, .4, .6); hatch(A, s*4.3, AH, -36.6, .95, 1.3); hatch(A, s*2.6, HC, .6, .9, 1.25); x, v, z, _ = A20[0]; A.lathe([(.8, -.02), (.8, .05), (0, .05)], s*x, v-.02, z, 'y', 28, 'grey'); ready_box(A, s*4.9, HC, -25.4, .95, .7, .46, s*pi/2)
    lines_on(A, [(-2.3, -32.75), (2.3, -32.75)], HC, every=1.3); lines_on(A, [(-3.5, -42.95), (3.5, -42.95)], AH, every=1.4)


# ---- her light guns' platforms abreast her tower, the 90 mm directors' between her funnels --------------------------------------------------------------------
PA = smooth([(5.0, .3), (6.0, .25), (6.9, .9), (8.7, 3.0), (9.3, 4.4), (9.2, 5.6), (8.5, 6.6), (7.4, 7.0), (5.0, 7.0)], 3)
def platforms(out):
    A = P('Gun_Platforms'); out.append(A)
    for s in (1, -1):
        q = side(PA, s); A.prism(q, FA-.1, FA, 'grey', top=False); A.prism(q, FA-.002, FA, 'deck', bottom=False); shield(A, q, FA-.1, FA+1.1, every=1.05); plated(A, q, FA-.06, FA+1.04, 1.4); lines_on(A, side([(5.0, .5), (5.0, 6.8)], s), FA, every=1.1) if False else None
        for z in (1.0, 2.6, 4.2, 5.8): x = max(a for a, c in PA if abs(c-z) < .9)-.12; A.push(T(0, 0, z)); w = [(s*5.6, FA-.1), (s*x, FA-.1), (s*x, FA-.24), (s*(x-1.0), FA-.4), (s*5.6, FA-.95)]; w = w[::-1] if s > 0 else w; A.plate(w, .06, m=Matrix.Identity(4), c=0, mat='grey'); A.pop()
        for x, z in ((8.6, 3.6), (8.5, 6.0), (6.3, 1.0)): pillar(A, s*x, U(x, z), FA-.1, z, .09)
        A.box(1.6, FA-HC-.1, 6.4, s*4.9, (FA+HC)/2-.05, 3.7, .04, 'grey'); [A.port(s*5.7, HC+.95, z, 'x+' if s > 0 else 'x-', .14) for z in (1.6, 5.8)]
        for x, v, z, _ in A37: A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, FA-.02, z, 'y', 32, 'grey')
        for x, v, z, _ in S37: A.lathe([(.86, -.02), (.86, .05), (0, .05)], s*x, FA-.02, z, 'y', 32, 'grey')
        for x, z, a in ((5.6, 5.0, pi/2), (7.7, 2.95, .85), (5.4, 1.0, pi/2)): ready_box(A, s*x, FA, z, .95, .8, .46, s*a)
        A.rungs(s*5.05, HC+.2, FA+1.0, .22, 'z-', .38, .33, .12); sight(A, s*8.4, FA, 5.0, s*1.4) if False else None
        # the high-angle director on its column between her funnels, the round gallery under it
        x, z = 6.0, -9.07; A.lathe([(1.5, U(x, z)-.1), (1.5, U(x, z)+.2), (1.05, U(x, z)+.4), (1.0, 11.2), (1.2, 11.5), (2.5, 11.95), (2.6, 12.02), (2.6, 12.1), (0, 12.1)], s*x, 0, z, 'y', 48, 'grey'); c = ring_of(s*x, z, 2.57, 0, 2*pi, 36)[:36]; shield(A, c, 12.0, 13.15, closed=True, every=1.05); [A.ring(1.02, .028, s*x, y, z, 'y', 40, 5, 'grey') for y in (8.8, 10.4)]
        A.lathe([(.95, 12.1), (.95, 14.05), (1.25, 14.4), (1.3, 14.45), (0, 14.45)], s*x, 0, z, 'y', 40, 'grey'); director90(A, s*x, 14.45, z, s*pi/2)
        A.push(T(s*x, 0, z) @ RY(s*1.5)); A.door(0, U(x, z)+.45, 1.03, 'z+', .56, 1.5); A.pop(); A.push(T(s*x, 0, z) @ RY(s*.4)); A.door(0, 12.15, .95, 'z+', .54, 1.45); A.pop(); A.push(T(s*x, 0, z) @ RY(s*3.0)); A.rungs(0, 10.0, 13.0, 1.2, 'z+', .36, .33, 1.4) if False else None; A.pop(); ready_box(A, s*(x+1.8), 12.1, z, .7, .6, .36, s*pi/2)


# ---- the foot of her tower, the platform round its fore side, the battery's directors -----------------------------------------------------------------------------------------------
TZ = 15.0; Y0, Y1, Y2, Y3 = 13.6, 17.0, 21.3, 24.4
PB = smooth([(3.6, 9.6), (4.6, 10.6), (5.05, 12.6), (5.1, 15.0), (4.8, 17.2), (3.7, 19.0), (2.0, 20.0), (.8, 20.25)], 3)
def tower_foot(out):
    B = P('Tower_Foot'); out.append(B); rng = random.Random(19); lo = lambda z: U(0, z); n = 56
    B.lathe([(4.35, 6.4), (4.35, Y0-.1)], 0, 0, TZ-.4, 'y', n, 'grey'); [B.ring(4.365, .032, 0, y, TZ-.4, 'y', n, 5, 'grey') for y in (6.85, 9.0, 11.3, Y0-.3)]
    for s in (1, -1):
        for a, y in ((.25, 12.4), (.7, 12.4), (1.15, 12.4), (1.6, 12.4), (.3, 10.1), (.85, 10.1), (.55, 7.9)): B.push(T(0, 0, TZ-.4) @ RY(s*a)); B.port(0, y, 4.35, 'z+', .16); B.pop()
        B.push(T(0, 0, TZ-.4) @ RY(s*.42)); B.door(0, U(2, 18)+.12, 4.35, 'z+', .7, 1.6); B.pop(); B.push(T(0, 0, TZ-.4) @ RY(s*2.2)); B.door(0, HC+.1, 4.35, 'z+', .68, 1.6); B.rungs(1.2, HC+.3, Y0, 4.2, 'z+', .38, .33, .14); B.pop()
        for a in (.9, 1.9, 2.75): B.tube([(4.42*math.sin(s*a), HC if a > 1.5 else 7.0, TZ-.4+4.42*math.cos(a)), (4.42*math.sin(s*a), Y0-.2, TZ-.4+4.42*math.cos(a))], .05, 6, 'grey')
        for a, y in ((1.0, 11.2), (.12, 11.4), (1.4, 10.4)): B.push(T(0, y, TZ-.4) @ RY(s*a)); hosecoil(B, 0, 0, 4.36, 0) if a == 1.0 else jbox(B, 0, 0, 4.36, 0); B.pop()
    f = whole(PB); deck_plate(B, mirror(PB), Y0, .1); shield(B, f, Y0-.1, Y0+1.15, every=1.05); plated(B, f, Y0-.06, Y0+1.1, 1.4); lines_on(B, [(-3.6, 9.6), (3.6, 9.6)], Y0, every=1.2)
    for s in (1, -1):
        for x, z in PB[4:-1:3]: v = Vector((x, 0, z-TZ+.4)); u = v.normalized()*4.3; bracket(B, (s*u.x, TZ-.4+u.z), (s*x*.985, z), Y0-.1, .8, .05) if v.length > 4.5 else None
        voicepipes(B, s*4.4, Y0, 16.0, -s*pi/2, 3); sight(B, s*4.3, Y0, 13.6, s*1.3); glasses(B, s*3.4, Y0, 18.6, s*.6); B.box(1.2, .85, .5, s*1.7, Y0+.45, 19.3, .04, 'grey', RY(s*.3)); [pillar(B, s*x, HC, Y0-.1, z, .1) for x, z in ((3.9, 9.9),)]
        # the 135 mm battery's director: a drum on its column, the rangefinder in its open house on it
        x, z = 5.45, 8.2; round_(B, s*x, z, [(1.4, U(x, z)-.1), (1.4, U(x, z)+.2), (1.0, U(x, z)+.45), (.95, 12.3), (1.35, 12.9), (1.5, 13.0), (1.5, 13.1), (0, 13.1)], 40, beads=((1.0, 9.6), (.98, 11.2))); director152(B, s*x, 13.1, z, s*pi/2); c = ring_of(s*x, z, 1.9, 0, 2*pi, 28); B.prism(c, 12.98, 13.04, 'dark'); stanchions(B, [(a, 13.04, b) for a, b in c+c[:1]], h=.9, wires=2, every=1.1); B.push(T(s*x, 0, z) @ RY(s*2.2)); B.rungs(0, U(x, z)+.6, 13.0, 1.0, 'z+', .36, .33, .14); B.pop()


# ---- her bridge: the shaft, the great drum of the wheelhouse, the open collar over it, the deck behind ----------------------------------------------------------------------------
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 28; n = 60; c = TZ; R = 4.1
    B.lathe([(3.35, Y0-.02), (3.35, 15.3), (3.6, 15.7), (R-.02, 16.4), (R, 16.5), (R, Y1+1.05)], 0, 0, c, 'y', n, 'grey'); [B.ring(r+.012, .032, 0, y, c, 'y', n, 5, 'grey') for r, y in ((3.35, Y0+.06), (3.36, 15.25), (R, 16.5), (R, Y1+1.05))]; w0, w1 = Y1+1.05, Y1+1.85
    B.lathe([(R, w0), (R-.14, w0)], 0, 0, c, 'y', n, 'grey'); B.lathe([(R-.14, w0-.02), (R-.14, w1+.02)], 0, 0, c, 'y', n, 'black'); B.lathe([(R-.14, w1), (R, w1), (R, 20.0), (R-.12, 20.0)], 0, 0, c, 'y', n, 'grey'); B.lathe([(R-.12, 19.98), (R-.12, 20.62)], 0, 0, c, 'y', n, 'black'); B.lathe([(R-.12, 20.6), (R, 20.6), (R, 20.95), (4.55, Y2-.12)], 0, 0, c, 'y', n, 'grey'); [B.ring(R+.012, .03, 0, y, c, 'y', n, 5, 'grey') for y in (w1, 19.98, 20.62)]
    arc = lambda r, a0, a1, k: [(r*math.sin(a), c+r*math.cos(a)) for a in [lerp(a0, a1, i/k) for i in range(k+1)]]
    windows(B, arc(R-.1, 2.25, -2.25, 40), (w0+w1)/2, .72, .6, .72, .13); windows(B, arc(R-.08, 2.0, -2.0, 36), 20.3, .82, .62, .5, .12); B.wall(arc(R-.06, 4.03, 2.25, 14), w0-.05, w1+.05, .05); B.wall(arc(R-.05, 4.28, 2.0, 18), 19.95, 20.65, .05)
    for k in range(18): a = 2*pi*(k+.5)/18; B.push(T(0, 0, c) @ RY(a)); B.cube(.14, 1.4, .02, 0, 17.25, R+.003, 'grey'); B.cube(.14, 1.0, .02, 0, 19.4, R+.003, 'grey'); B.pop()
    for s in (1, -1):
        for a in (.5, 1.1, 1.7, 2.3): B.push(T(0, 0, c) @ RY(s*a)); B.port(0, 14.75, 3.35, 'z+', .15); B.pop()
        for a in (.35, 1.0, 1.6): B.push(T(0, 0, c) @ RY(s*a)); B.port(0, 19.35, R, 'z+', .14); B.pop()
        B.push(T(0, 0, c) @ RY(s*2.55)); B.door(0, Y1+.1, R, 'z+', .66, 1.6); B.pop(); B.push(T(0, 0, c) @ RY(s*2.0)); B.door(0, Y0+.1, 3.37, 'z+', .66, 1.55); B.pop()
        B.push(T(0, 0, c) @ RY(s*1.45)); B.box(.62, .66, .42, 0, 17.2, R+.2, .05, 'grey'); B.cube(.46, .4, .04, 0, 17.2, R+.42, 'glass'); B.cube(.74, .05, .54, 0, 17.6, R+.24, 'grey'); B.pop()                                          # her sidelights
        for a in (2.75, 1.9): B.tube([(R*1.02*math.sin(s*a), 16.5, c+R*1.02*math.cos(a)), (R*1.02*math.sin(s*a), 20.9, c+R*1.02*math.cos(a))], .045, 6, 'grey')
        B.push(T(0, 0, c) @ RY(s*2.1)); jbox(B, 0, 19.2, R+.01, 0); lamp_(B, .7, 19.6, R+.01, 0); B.pop()
    # the open collar: her admiral's walk, a deep screen round it, run out aft on both sides to the foremast
    o = [(3.0, 8.9), (3.5, 9.2), (3.7, 10.4), (3.8, 12.0)]+[(4.65*math.sin(a), c+.35+4.65*math.cos(a)) for a in [lerp(2.0, 0, i/16) for i in range(17)]][:-1]+[(.3, c+5.0)]; f = whole(o); deck_plate(B, mirror(o), Y2, .12); shield(B, f, Y2-.12, Y2+1.25, every=1.0); plated(B, f, Y2-.08, Y2+1.2, 1.35); windscreen(B, f, Y2+1.25, .16, .24) if False else None; lines_on(B, [(-3.0, 8.9), (3.0, 8.9)], Y2, every=1.0)
    for s in (1, -1):
        B.beam((s*2.6, Y2-.3, 9.0), (s*2.6, Y2-.3, 12.4), .16, .34, 'grey'); [B.rod((s*2.5, 19.2, 12.4), (s*2.9, Y2-.2, 10.2), .07, 8, 'grey')]; glasses(B, s*3.6, Y2, 17.6, s*.9); glasses(B, s*1.9, Y2, 19.2, s*.4); voicepipes(B, s*3.9, Y2, 16.0, -s*pi/2, 3, 1.0); signal12(B, s*4.0, Y2, 13.6, s*1.5, 1.25); flagbag(B, s*2.4, Y2, 10.4, 1.3); stand_box(B, s*1.0, Y2, 19.5, 0, 1)
    pelorus(B, 0, Y2, 19.5); B.rungs(0, Y1+.2, Y2-.05, c-R-.0, 'z-', .38, .33, .14)
    # the deck behind the wheelhouse, on posts over the light guns' house, two of them on its wings
    q = [(2.6, 4.9), (3.7, 5.3), (4.0, 6.4), (3.9, 9.4), (3.3, 11.6)]; v = 16.85; deck_plate(B, mirror(q), v, .1); [shield(B, side(q, s), v-.1, v+1.1, every=1.0) for s in (1, -1)]; [plated(B, side(q, s), v-.06, v+1.05, 1.3) for s in (1, -1)]; lines_on(B, [(-2.6, 4.9), (2.6, 4.9)], v, every=1.0)
    D = [(2.3, 5.6), (3.0, 6.0), (3.0, 10.4), (2.6, 10.9)]; storey(B, D, HC, 13.3, {1: (.25, .75)}, 11.0, random.Random(4), 1.5, .1)
    for s in (1, -1):
        [pillar(B, s*x, 13.3, v-.1, z, .09) for x, z in ((3.0, 5.7), (3.1, 8.0), (3.0, 10.2))]; x, _, z, _a = A20[1]; B.lathe([(.8, -.02), (.8, .05), (0, .05)], s*x, v-.02, z, 'y', 28, 'grey'); ready_box(B, s*3.5, v, 8.4, .85, .65, .42, s*pi/2); B.stairs((s*1.3, 13.3, 5.4), (s*1.3, v, 7.6), .6) if False else None; [B.beam((s*2.4, v-.2, z), (s*3.85, v-.16, z), .1, .16, 'grey') for z in (6.4, 9.0)]
        lines_on(B, side([(2.6, 5.4), (3.45, 5.8), (3.45, 10.6)], s), 13.3, every=1.0); raft_flat(B, s*2.2, 13.5, 7.4, 1.1, 2.2, .14)
    lines_on(B, [(-2.5, 5.3), (2.5, 5.3)], 13.3, every=1.0)


# ---- her tower over it: the cone, the drum with the rangefinders' ears, the tall drum of the director ---------------------------------------------------------------------------------
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 30; n = 56; c = TZ
    B.lathe([(2.5, Y2-.02), (2.5, 22.4), (2.3, 23.4), (1.95, 24.1), (1.9, 24.5)], 0, 0, c, 'y', n, 'grey'); [B.ring(r+.012, .028, 0, y, c, 'y', n, 5, 'grey') for r, y in ((2.5, 22.35), (2.31, 23.35), (1.92, 24.2))]
    for a in (0, .5, -.5, 1.0, -1.0, 1.6, -1.6): B.push(T(0, 0, c) @ RY(a)); B.port(0, 22.0, 2.5, 'z+', .15) if a else B.box(.5, .36, .14, 0, 22.95, 2.42, .03, 'grey'); B.pop()
    B.push(T(0, 0, c) @ RY(pi)); B.door(0, Y2+.1, 2.5, 'z+', .62, 1.5) if False else B.rungs(0, Y2+.2, 24.6, 2.45, 'z+', .38, .33, .16); B.pop(); [B.tube([(r*math.sin(a), y, c+r*math.cos(a)) for r, y in ((2.56, Y2), (2.56, 22.4), (2.36, 23.4), (2.0, 24.2))], .045, 6, 'grey') for a in (2.5, -2.5, 2.8)]
    DR = ((24.6, 27.25, 2.45, 24.25), (27.95, 30.7, 1.92, 27.2), (30.85, 32.85, 2.02, 30.6))
    for i, (y0, y1, r, yb) in enumerate(DR):
        rb = 1.9 if i == 0 else 1.7; B.lathe(([(rb, yb-.06), (r-.06, y0-.1)] if i == 0 else [(1.7, 27.2), (1.7, 27.7), (r-.05, y0-.06)] if i == 1 else [(1.9, 30.6), (r-.04, y0-.06)])+[(r, y0), (r, y1-.05), (r-.05, y1), (0, y1)], 0, 0, c, 'y', n, 'grey'); [B.ring(r+.012, .028, 0, y, c, 'y', n, 5, 'grey') for y in (y0+.02, y1-.06)]
        for k in range(12):
            a = 2*pi*(k+.5)/12
            if i or abs(abs((a+pi) % (2*pi)-pi)-1.95) > .55: B.beam((r*1.002*math.sin(a), y0+.05, c+r*1.002*math.cos(a)), (r*1.002*math.sin(a), y1-.1, c+r*1.002*math.cos(a)), .12, .02, 'grey')
        for a in (.0, .42, -.42, .84, -.84):
            with B.at(T(0, y0+(y1-y0)*.64, c) @ RY(a)):
                if a == 0: B.box(.5, .38, .28, 0, 0, r+.05, .04, 'grey'); B.cube(.34, .18, .03, 0, 0, r+.2, 'glass'); B.cube(.6, .04, .36, 0, .22, r+.1, 'grey')
                elif abs(a) == .42: B.lathe([(.23, -.02), (.23, .12), (.18, .15), (.18, .08), (0, .08)], 0, 0, r, 'z', 18, 'grey'); B.lathe([(.17, .09), (0, .09)], 0, 0, r, 'z', 14, 'glass')
                else: B.port(0, .05, r, 'z+', .15)
        B.push(T(0, y0+.12, c) @ RY(pi)); B.door(0, 0, r, 'z+', .54, 1.4); B.pop(); [B.push(T(0, y0+1.4, c) @ RY(a)) or B.port(0, 0, r, 'z+', .14) or B.pop() for a in ()]
    y0, y1 = 24.5, 27.1
    for s in (1, -1):                                                                                                                                             # the rangefinder's ears on her quarters: rounded towers of plate joined to the drum
        with B.at(T(0, 0, c) @ RY(s*1.95)):
            o = lambda k: [(x, z) for x, z in rrect(-1.05+k, 1.6, 1.05-k, 4.1-k, .5, 5)]; R = [[(x, y, z) for x, z in o(k)] for y, k in ((y0-.55, .42), (y0, .06), (y0+.1, 0), (y1-.1, 0), (y1, .06))]; B.loft([q[::-1] for q in R][::-1], 'grey'); [B.tube([(x, y, z) for x, z in o(0)], .026, 5, 'grey', closed=True) for y in (y0+.12, y1-.12)]
            B.box(.06, 1.5, .9, -s*1.06, y0+1.4, 3.2, .02, 'grey'); B.cube(.04, 1.0, .62, -s*1.1, y0+1.4, 3.2, 'black'); B.cube(.3, .05, 1.0, -s*1.18, y0+2.05, 3.2, 'grey'); B.port(0, y0+1.7, 4.1, 'z+', .15); [B.lathe([(.024, 0), (.02, .02), (0, .024)], x, y0+.5+.4*k, 4.1, 'z', 5, 'grey') for x in (-.45, .45) for k in range(5)]
    y = 32.85; B.lathe([(1.5, 0), (1.46, .22), (1.2, .4), (.6, .5), (0, .52)], 0, y-.005, c, 'y', 36, 'grey'); [B.push(T(0, y+.13, c) @ RY(2*pi*k/7)) or B.pop() for k in ()]; B.lathe([(.34, .45), (.34, .62), (.24, .7), (.22, 1.1), (.32, 1.16), (.32, 1.42), (.18, 1.54), (0, 1.56)], 0, y, c+.15, 'y', 20, 'grey'); B.box(.4, .24, .4, 0, y+1.32, c+.35, .03, 'dark')
    q = [(1.96*math.sin(a), y, c+1.96*math.cos(a)) for a in [2*pi*k/24 for k in range(24)]]; stanchions(B, q+[q[0]], h=.72, wires=2, every=.95); B.tube([(-.9, y, c-1.5), (-.9, 38.4, c-1.6)], .05, 6, 'grey'); [B.beam((-1.35, v, c-1.55), (-.45, v, c-1.55), .05, .05, 'grey') for v in (35.6, 37.2)]
    for s in (1, -1): B.beam((s*1.7, 30.9, c-1.0), (s*4.2, 31.0, c-1.3), .09, .11, 'grey'); B.rod((s*1.9, 30.2, c-.9), (s*3.4, 30.95, c-1.2), .03, 5, 'grey'); B.lathe([(.05, 0), (.15, .1), (.17, .3), (.1, .48), (0, .52)], s*4.15, 31.05, c-1.3, 'y', 12, 'glass')


# ---- her foremast behind it ------------------------------------------------------------------------------------------------------------------------------------------------
MZ = 8.6
def foremast(out):
    M = P('Foremast'); out.append(M); pole(M, (0, 13.3, MZ), (0, 31.4, MZ), lambda y: .3 if y < 22 else .25); pole(M, (0, 31.2, MZ), (0, 44.8, MZ), lambda y: lerp(.17, .06, (y-31.2)/13.6)); [M.ring(.32, .028, 0, y, MZ, 'y', 20, 5, 'grey') for y in (15.4, 19.6, 24.0, 26.2, 30.2)]; M.rungs(0, 17.2, 31.2, MZ-.28, 'z-', .36, .33, .12)
    v = 28.35; o = [(.55, MZ-.9), (.62, MZ+.6), (.55, c_ := TZ-1.75)]; deck_plate(M, mirror(o), v, .08); [lines_on(M, side(o, s), v, h=.95, wires=3, every=.9) for s in (1, -1)]; [M.beam((s*.5, v-.16, MZ-.6), (s*.5, v-.16, c_), .08, .2, 'grey') for s in (1, -1)]                                                                  # the gangway to her tower
    v = 27.7                                                                                                                                                # the lattice arms of her signal yard
    for s in (1, -1):
        for z in (MZ-.3, MZ+.3): M.tube([(s*.3, v-.02, z), (s*5.6, v+.1, MZ+(z-MZ)*.3)], .045, 6, 'grey'); M.tube([(s*.3, v-1.0, MZ), (s*3.1, v-.32, z), (s*5.4, v+.04, MZ)], .036, 5, 'grey')
        for k in range(5): x = 1.2+k*.85; w = .3*(1-.7*x/5.6); M.rod((s*x, v+.02, MZ-w), (s*x, v+.02, MZ+w), .02, 4, 'grey'); M.rod((s*x, v+.02, MZ), (s*(x+.4), v-.85+.15*x, MZ), .02, 4, 'grey')
        for x in (2.0, 3.2, 4.4, 5.4): M.lathe([(.03, 0), (.06, -.05), (.06, -.13), (0, -.18)], s*x, v-.03, MZ, 'y', 8, 'dark')
        M.rod((s*.25, 21.0, MZ), (s*2.4, Y2-.1, 9.6), .05, 6, 'grey')
    M.lathe([(.3, 30.4), (.75, 31.0), (1.2, 31.25), (1.25, 31.3), (1.25, 31.36), (0, 31.36)], 0, 0, MZ, 'y', 32, 'grey'); shield(M, ring_of(0, MZ, 1.23, 0, 2*pi, 26)[:26], 31.3, 32.5, closed=True, every=.9)
    yard_on(M, 38.0, MZ, 4.2, .07); yard_on(M, 42.6, MZ, 2.2, .045, drops=(.5, .9)); [[M.box(.22, .32, .22, q*.29, y, MZ, .03, 'dark') for q in (-1, 1)] or None for y in (33.6, 35.0, 36.4)]; M.lathe([(.08, 0), (.18, .08), (.2, .26), (.1, .4), (0, .44)], 0, 44.7, MZ, 'y', 14, 'dark')


def funnels(out):
    A = P('Funnels'); out.append(A); capped_funnel(A, -2.95, (1.95, 1.85), (2.6, 2.45), HC, 19.7, 21.8, 1.6, 2.15); capped_funnel(A, -13.5, (1.95, 1.85), (2.6, 2.45), HC, 18.3, 20.4, 1.6, 2.15)


# ---- her after tower: a column, a cup, the platform of her four searchlights, her mainmast ----------------------------------------------------------------------------------------
def after_tower(out):
    B = P('After_Tower'); out.append(B); B.crease = 28; n = 48; z = AZ
    B.lathe([(1.75, AH-.02), (1.75, AH+.2), (1.45, AH+.6), (1.42, 13.4), (1.55, 13.6), (1.8, 14.4), (1.85, 15.9), (2.1, 16.0), (2.55, 16.15), (2.55, LV-.05), (2.5, LV)], 0, 0, z, 'y', n, 'grey'); [B.ring(r+.012, .028, 0, y, z, 'y', n, 5, 'grey') for r, y in ((1.44, 9.2), (1.43, 11.4), (1.43, 13.35), (1.86, 15.85), (2.55, 16.2))]
    for k in range(12): B.push(T(0, 0, z) @ RY(2*pi*(k+.5)/12)); B.cube(.12, 1.7, .02, 0, 17.2, 2.553, 'grey'); B.pop()
    for s in (1, -1):
        for a in (.2, .85, 1.5, 2.15, 2.8): B.push(T(0, 0, z) @ RY(s*a)); B.port(0, 17.3, 2.55, 'z+', .15); B.port(0, 15.0, 1.83, 'z+', .14) if a in (.85, 2.15) else None; B.pop()
        B.push(T(0, 0, z) @ RY(s*1.2)); B.door(0, AH+.7, 1.45, 'z+', .6, 1.5); B.pop(); B.push(T(0, 0, z) @ RY(s*2.4)); B.rungs(0, AH+.8, 13.6, 1.44, 'z+', .36, .33, .12) if s > 0 else jbox(B, 0, 9.0, 1.45, 0); B.pop()
    o = smooth([(1.0, z-3.35), (2.3, z-3.1), (3.05, z-2.0), (3.0, z-.4), (3.05, z+1.2), (2.4, z+2.3), (.9, z+2.6)], 3); f = whole(o); deck_plate(B, mirror(o), LV, .1); shield(B, f, LV-.75, LV+.5, every=1.0); plated(B, f, LV-.7, LV+.44, 1.3); lines_on(B, f, LV+.46, h=.55, wires=2, every=1.2); shield(B, [(-1.0, z-3.35), (1.0, z-3.35)], LV-.75, LV+.5, every=1.0)
    for s in (1, -1):
        for zz in (z-1.2, z+1.35): B.lathe([(.72, 0), (.72, .05), (0, .05)], s*1.75, LV, zz, 'y', 30, 'grey')
        for x, zz in ((2.9, z-1.6), (2.9, z+.9), (1.6, z-3.0)): u = Vector((x, 0, zz-z)).normalized(); bracket(B, (s*u.x*2.5, z+u.z*2.5), (s*x, zz), LV-.75, .7, .05) if False else None
        glasses(B, s*2.6, LV, z+.1, s*1.6); voicepipes(B, s*.8, LV, z-2.7, s*2.6, 2, .9)
    pole(B, (0, LV, z+.5), (0, 25.6, z+.6), lambda y: .36 if y < 22 else .3); B.lathe([(.7, LV), (.7, LV+.12), (.45, LV+.4)], 0, 0, z+.5, 'y', 24, 'grey'); B.rungs(0, LV+.3, 25.2, z+.2, 'z-', .34, .33, .1)
    B.lathe([(.3, 25.0), (.5, 25.2), (.55, 25.3), (.55, 25.6), (.4, 25.7), (0, 25.7)], 0, 0, z+.6, 'y', 22, 'grey'); yard_on(B, 25.0, z+.6, 2.7, .06); pole(B, (0, 25.6, z+.6), (0, 33.6, z+.6), lambda y: lerp(.14, .055, (y-25.6)/8)); yard_on(B, 31.8, z+.6, 2.2, .045, drops=(.45, .85)); B.lathe([(.06, 0), (.15, .1), (.15, .28), (.08, .4), (0, .42)], 0, 33.6, z+.6, 'y', 12, 'dark')
    B.tube([(0, 22.0, z+.3), (0, 24.6, z-2.4)], .05, 6, 'wood'); B.rod((0, 25.4, z+.4), (0, 24.6, z-2.4), .014, 4, 'rail')                                                                    # her ensign's gaff
    # the boom for her boats: from the column, ahead over them, topped from the mast's head
    a, b = Vector((0, 12.6, z+1.75)), Vector((0, 13.2, -17.6)); n = 14; w = lambda t: .13+.18*math.sin(pi*min(1, t*1.05))**.6; u = (b-a).normalized(); up = Vector((1, 0, 0)).cross(u)*-1; R_ = [[tuple(a+(b-a)*(i/n)+Vector((p*w(i/n), 0, 0))+up*(q*w(i/n))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [B.tube([r[k] for r in R_], .042, 6, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): B.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .02, 4, 'grey'); B.rod(R_[i][k], R_[i][(k+1) % 4], .02, 4, 'grey')
    B.box(.6, .8, .5, 0, 12.55, z+1.6, .05, 'grey'); [B.lathe([(.24, -.03), (.24, .03), (0, .03)], q*.1, b.y+.05, b.z, 'x', 18, 'dark') for q in (-1, 1)]; [B.rod((q*.22, 24.2, z+.95), (q*.1, b.y+.18, b.z), .017, 4, 'rail') for q in (-1, 1)]; [B.rod((q*.07, b.y, b.z), (q*.07, b.y-1.4, b.z), .013, 4, 'rail') for q in (-1, 1)]; B.lathe([(0, 0), (.12, -.05), (.17, -.26), (.12, -.46), (.04, -.52), (.04, -.68), (0, -.68)], 0, b.y-1.35, b.z, 'y', 14, 'dark')


# ---- her boats and the gear along her decks ---------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        cradle(A, s*2.4, HC, -24.2, 9.6, .55); seabee(A, s*2.4, HC+.5, -24.2, 10.4, 2.6, 1.55) if s > 0 else us.launch(A, s*2.4, HC+.5, -24.2, 10.2, 2.7, 1.55, cover=True)
        K_.davit_boat(A, s, fr(-30.6), True, 7.4, -.5); K_.davit_boat(A, s, fr(-41.6), s > 0, 7.4, -.5)
        A.whaleboat(s*6.6, AH+.32, -28.4, 6.0, 1.7, .8, 0.0, True) if False else None


def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((11.6, 15.4, .38, .86), (11.2, 21.6, .36, .82), (12.0, 5.0, .38, .86), (7.0, -21.4, .38, .86), (7.2, -3.2, .36, .82), (12.6, -26.0 if False else -20.6, .34, .78)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((11.6, 8.4, .95, 1.4), (10.6, 23.8, .95, 1.4), (7.2, -14.8 if False else -12.8, .9, 1.3)): hatch(A, s*x, U(x, z), z, w, l)
        for x, z in ((12.2, 12.4), (12.3, 2.6), (11.2, -26.8)): hosereel(A, s*x, U(x, z), z, s*pi/2, .44, .66)
        for x, z in ((11.9, 18.4), (10.4, -28.0)): A.box(1.4, .9, .7, s*x, U(x, z)+.46, z, .05, 'grey', RY(pi/2))
        cowl(A, s*6.6, U(6.6, 2.0), -2.2, 0, .32, 1.8); raft_flat(A, s*11.4, U(11.4, 5.8)+.21, 6.6, 1.5, 2.8, .16); raft_flat(A, s*9.8, U(9.8, -34)+.21, -35.2, 1.5, 2.8, .16)
        for x, z, r, h in ((9.4, -33.2 if False else -32.4, .38, .86), (8.6, -44.0, .38, .86), (7.2, -49.4, .4, .9), (9.4, -52.6, .36, .82), (7.4, -57.8, .4, .9), (8.2, -63.2, .36, .82)): fungo(A, s*x, U(x, z), z, r, h)
        hatch(A, s*9.6, U(9.6, -47.4), -47.4, .95, 1.4); hatch(A, s*7.8, U(7.8, -54.6), -54.8, .95, 1.4); hosereel(A, s*9.6, U(9.6, -55.6), -56.4, s*pi/2, .44, .66)
    K_.lines(A, fr(24.0), fr(ZB+.5), 1.8); K_.gear(A, tuple(fr(z) for z in (16.6, -3.4, -20.4, -46.0, -58.6)), tuple(fr(z) for z in (20.6, -9.0, -50.4)), (), nets=(), rafts=())
    v = U(0, ZB+.2); lines_on(A, [(-13.6, ZB+.16), (-10.2, ZB+.16)], lambda x, z: U(x, z), every=1.5); lines_on(A, [(10.2, ZB+.16), (13.6, ZB+.16)], lambda x, z: U(x, z), every=1.5)


def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A); Q = U
    for s in (1, -1):
        x, _, z, _a = A20[2]; A.lathe([(.82, -.02), (.82, .05), (0, .05)], s*x, Q(x, z)-.02, z, 'y', 28, 'grey'); shield(A, ring_of(s*x, z, 1.6, 0, 2*pi, 26)[:26], Q(x, z)-.06, Q(x, z)+1.0, closed=True, every=1.1); ready_box(A, s*(x-2.3), Q(x-2, z), z, .95, .75, .48, s*pi/2)
        for x, z, r, h in ((5.0, -67.6, .4, .9), (3.0, -71.2, .38, .86), (5.4, -76.6, .38, .86), (3.4, -80.8, .36, .82), (4.2, -84.6, .34, .78), (1.6, -88.6, .32, .74)): fungo(A, s*x, Q(x, z), z, r, h)
        for x, z, w, l in ((6.8, -68.8, .95, 1.4), (4.0, -78.4, .95, 1.4)): hatch(A, s*x, Q(x, z), z, w, l)
        hosereel(A, s*6.4, Q(6.4, -78.6), -78.6, s*1.4, .42, .64); raft_flat(A, s*7.6, Q(7.6, -65.4)+.21, -65.6, 1.5, 2.8, .16); cable_drum(A, s*2.6, Q(2.6, -86.4), -86.2, 0, .6, .95)
        A.lathe([(a*.72, b*.72) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*2.0, Q(2, -83.4), -83.2, 'y', 30, 'grey')
    A.lathe([(1.0, -.02), (1.0, .05), (0, .05)], 0, Q(0, -79.0)-.0, -79.0, 'y', 32, 'grey'); [ready_box(A, s*1.8, Q(1.8, -79), -79.0+.6, .85, .7, .46, s*pi/2) for s in (1, -1)]
    z, w, l = -68.8, 1.9, 2.5; v = Q(0, z); A.prism(mirror([(w/2, z-l/2), (w/2, z+l/2)]), v-.05, v+.65, 'grey', bottom=False)
    for q in (-1, 1): A.push(T(q*w*.25, v+.8, z) @ RZ(-q*.42)); A.box(w*.56, .06, l*.98, 0, 0, 0, .01, 'grey'); [A.cube(w*.4, .02, .5, 0, .035, e, 'glass') for e in (-.75, 0, .75)]; A.pop(); A.side([(z+q*l*.47-.04, v+.63), (z+q*l*.47+.04, v+.63), (z+q*l*.47+.04, v+1.04), (z+q*l*.47-.04, v+1.04)], .5, 0, mat='grey')
    for z, w, l in ((-73.6, 1.3, 1.6), (-84.4, 1.1, 1.4)): hatch(A, 0, Q(0, z), z, w, l)
    K_.lines(A, fr(ZB-.8), fr(-29.0), 1.6); K_.lines(A, fr(-34.4), fr(-39.8 if False else -37.6), 1.6); K_.lines(A, fr(-45.4), fr(-88.6), 1.8); K_.gear(A, tuple(fr(z) for z in (-68.6, -80.6, -87.4)), tuple(fr(z) for z in (-74.6, -84.8)), (), nets=(), rafts=())
    q = [(ME(z)-.12, z) for z in (-88.8, -90.4, -91.8, -92.7)]+[(0, -93.1)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: Q(x, max(z, -92.6))-.01, every=1.2)
    v = Q(0, -91.8); A.tube([(-.4, v, -91.6), (-.4, v+5.8, -92.8)], .05, 8, 'wood'); A.lathe([(.08, 0), (.08, .1), (0, .14)], -.4, v+5.8, -92.8, 'y', 10, 'brass'); [A.rod((-.4+q*.5, v, -90.7), (-.4, v+2.2, -92.0), .026, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.017: R.rod(a, b, r, 4, 'rail'); az = AZ+.6
    for s in (1, -1):
        w((s*4.0, 38.0, MZ), (s*2.1, 31.8, az)); w((s*2.4, 38.0, MZ), (s*1.2, 31.8, az)); w((s*4.0, 38.0, MZ), (s*3.4, Y2+1.2, 9.4)); w((s*2.1, 42.6, MZ), (s*3.9, 38.0, MZ)); w((s*2.1, 31.8, az), (s*3.4, AH, -42.6)); w((s*.1, 41.0, MZ), (s*5.4, HC, -4.6)); w((s*.1, 30.4, az), (s*5.4, HC, -30.8)); w((s*5.4, 27.75, MZ), (s*3.8, 17.9, 6.2)); w((s*4.2, 27.75, MZ), (s*3.6, 17.9, 7.4)); w((s*2.0, 25.0, az), (s*3.0, LV+1.0, AZ-1.6))
    w((0, 43.6, MZ), (0, 33.0, az))


PARTS = (underwater, on_side, stripes, forecastle, house_, barbettes, gun_seats, platforms, tower_foot, bridge, tower, foremast, funnels, after_tower, boats, deck_gear, quarterdeck, rigging)
