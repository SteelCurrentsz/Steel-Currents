"""Steel Currents: Naval Battles. The Sovetsky Soyuz of Project 23 as she might have been finished: nine 406 mm in three
triples, twelve 152 mm in six twins stepped along her side, eight 100 mm in four, eight round houses of four 37 mm, a tall
tapering tower bridge with a closed bridge box, an open bridge and a top tub round it, three main directors, two
broad funnels and a catapult on her quarterdeck.

What stands where, how high and how broad was measured off three pictures of a model of her supplied by the owner of
the game, by working out where each was taken from; every face here is drawn new, in her own plain greys. What the
pictures don't show is off her published figures, or is the game's. Metres: x to port, z ahead of her middle, y over
her waterline. Her searchlights are the game's own (shared/lampSeats.js)."""
from soviet_big import *
import soviet_big as sv, soyuz_guns as sg_
from soyuz_guns import kdp, boxed, drum, soft
import roma as ro, doria as do, kirov as ki
from kriegsmarine import smooth, cowl, cable_drum, cradle, windscreen, voicepipes, stand_box, wall_gear
from usn_cruiser import pole, yard_on
from hullform import FT
from soyuz_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from decks import *
from ijn import glasses

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); ME = K_.ME; ZB = L.zb
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; FC = L.upper_y; FM = L.main_y
def U(x, z): return L.deck(x, z)
def Q(x, z): return L.deck(x, z, True)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey, louvre, ribbed, screen, winch = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey, ki.louvre, ki.ribbed, ki.screen, ki.winch))
W0, RD = 10.6, 13.45                                                                     # the step of her fore house; its red deck
WR, CR, DH = 15.55, 16.45, 15.55                                                         # the wheelhouse's roof, the conning tower's, the planked house's
LH, BX, BR_, OB, TP = 17.9, 22.45, 24.6, 24.8, 29.35                                    # the low house abaft her tower, her bridge box, its roof, the open bridge, the top tub
BD, TK = 10.6, 15.0                                                                      # her boat deck, the head of the trunk under her fore funnel
AW, GL = 13.9, 13.0                                                                      # the walk round her after tower, the gallery at her after end
FZ, AZ, MZ, DZ = -10.8, -41.0, -33.4, -54.0
TT = [(65.4, 7.03), (41.5, 10.03), (-74.4, 7.7)]
S152 = [(14.7, 7.25, -2.2, 0), (14.5, 8.95, -18.7, 0), (14.6, 7.25, -30.2, pi)]
S100 = [(9.3, 11.2, -25.1, 0), (8.8, 11.15, -36.4, pi)]
Q37 = [(5.0, 10.75, 8.9, .25), (11.0, 10.55, 3.6, .1), (5.3, 12.75, -47.5, 2.9), (8.5, 7.95, -42.6, 2.9)]
KINDS = {**sv.KINDS, **sg_.KINDS}
SEATS = [('t406s', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S152): SEATS.append(('s152z', f'Six_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(S100): SEATS.append(('d100z', f'Hundred_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(Q37): SEATS.append(('q37r', f'Quad37_{s}{i+1}', sg*x, v, z, sg*a))
SHEET = {'main': ['t406s'], 'sec': ['s152z'], 'aa': [
    ('d100z', '100 mm B-54', 100, 4.0, 6000, 'dp', (-.14, 1.48), ['Her 100 mm B-54 twins on tall drums abreast her boat deck, two a side.'], 'dp'),
    ('q37r', '37 mm/67 46-K quad', 37, .4, 3500, 'aa2', (-.17, 1.48), ['Her eight quadruple 37 mm in their round houses: two a side abreast her tower, two a side by her after one.'])]}
FIT = dict(seed=23, dense=1.3, bridges=('Bridge', 'Tower', 'Wheelhouse', 'After_Tower'))
VIEWS = {'port': ((368, 18, 0), (0, 14, 0), 43), 'top': ((0, 384, 0), (0, 0, .01), 42), 'bow': ((90, 36, 208), (0, 8, 40), 32), 'quarter': ((98, 42, -220), (0, 6, -42), 32), 'bridge': ((36, 27, 52), (0, 19, 12), 42), 'bridgeaft': ((32, 34, -22), (0, 20, 8), 42), 'tower': ((18, 31, 34), (0, 25, 6), 42), 'ahead': ((0, 22, 90), (0, 19, 10), 30),
         'waist': ((42, 27, -42), (2, 10, -14), 46), 'funnel': ((32, 29, 8), (0, 15, -14), 42), 'after': ((34, 27, -76), (0, 13, -46), 42), 'mast': ((30, 30, -8), (0, 20, -34), 44), 'fcsl': ((30, 24, 142), (0, 7, 98), 42), 'stern': ((34, 17, -168), (0, 3, -112), 40), 'under': ((-44, -19, -158), (0, -5, -104), 34), 'side': ((44, 16, 28), (8, 9, 2), 46), 'guns': ((28, 20, 92), (0, 9, 54), 38), 'wheel': ((17, 21, 44), (0, 15, 20), 40), 'turret': ((26, 16, -100), (0, 9, -72), 38)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood', 16); dk(low, lambda z: 'wood', 14)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406s': 34, 's152z': 34, 'd100z': 34})


def slit(A, x, y, z, yaw, w=.5, lean=0.0):
    with A.at(T(x, y, z) @ RY(yaw) @ RX(lean)): A.box(w+.16, .2, .05, 0, 0, .0, .015, 'grey'); A.cube(w, .09, .03, 0, 0, .02, 'black')


def lip(A, o, y, r=.11, closed=True, mat='grey'): A.tube([(x, y, z) for x, z in o], r, 8, mat, closed=closed)        # the rounded white edge her platforms have


def pipe_rail(A, q, v, h=1.0, every=1.5): lines_on(A, q, v, h=h, wires=2, every=every)


class Taper:
    """Flat plates drawn in as they climb: two outlines (port side, front to back) at two heights, and where to hang a thing on any plate."""
    def __init__(s, o0, y0, o1, y1): s.o0, s.y0, s.o1, s.y1 = o0, y0, o1, y1
    def o(s, y): t = (y-s.y0)/(s.y1-s.y0); return [(lerp(a, c, t), lerp(b, d, t)) for (a, b), (c, d) in zip(s.o0, s.o1)]
    def draw(s, A, mat='grey', n=1, seams=()):
        k = [(x, z) for x, z in s.o0]; full = lambda y: [(x, y, z) for x, z in s.o(y)]+[(-x, y, z) for x, z in reversed(s.o(y))]; A.loft([full(lerp(s.y0, s.y1, i/n)) for i in range(n+1)], mat, caps=False)
        for y in seams: A.tube([(x*1.002, y, z) for x, y, z in full(y)], .018, 4, 'grey', closed=True)
        for i in range(len(k)):
            for q in (1, -1): a, b = s.o0[i], s.o1[i]; A.tube([(q*a[0], s.y0, a[1]), (q*b[0], s.y1, b[1])], .035, 5, 'grey')
    def at(s, i, t, y, q=1):
        o = s.o(y); (a, b), (c, d) = o[i], o[i+1]; nx, nz = -(d-b), (c-a); l = math.hypot(nx, nz); nx, nz = nx/l, nz/l; mx, mz = (a+c)/2, (b+d)/2; m = (sum(p[0] for p in o)/len(o)*.3, sum(p[1] for p in o)/len(o))
        if nx*(mx-m[0])+nz*(mz-m[1]) < 0: nx, nz = -nx, -nz
        return T(q*lerp(a, c, t), y, lerp(b, d, t)) @ RY(q*math.atan2(nx, nz))
    def front(s, y): return s.o(y)[0]


# ---- under water ---------------------------------------------------------------------------------------------------------------------------------
def blade(K, x, pts, mat='hull'):
    """A skeg: stations of (z, its foot, its head, its half breadth), a soft nosed fin down from her bottom to the boss at its after end."""
    R = []
    for z, y0, y1, b in pts: R.append([(x+b*c*(1 if s_ > 0 else 1), y, z) for s_, c, y in [(1, k, v) for k, v in ((0, y0), (.55, y0+.12), (.9, y0+.42), (1, lerp(y0, y1, .3)), (1.15, lerp(y0, y1, .65)), (1.5, y1))]]+[(x-b*c, y, z) for c, y in ((1.5, y1), (1.15, lerp(y0, y1, .65)), (1, lerp(y0, y1, .3)), (.9, y0+.42), (.55, y0+.12))])
    K.loft(R, mat)


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); bot = lambda x, z: next((v for v in [-T0+.04*i for i in range(260)] if L.half(z, v) > x), 0)
    for s in (1, -1):
        x = 9.6; zs = [-74, -80, -86, -91, -95, -97.6, -98.8]; f = [bot(x, -74)+.05, -9.0, -8.75, -8.5, -8.28, -8.15, -8.1]; blade(K, s*x, [(z, y, bot(min(x+.9, L.half(z, 0)-.3), z)+.6, b) for z, y, b in zip(zs, f, (.15, .35, .48, .55, .6, .62, .6))]); K.lathe([(0, -1.6), (.45, -1.4), (.66, -.6), (.68, .6), (.62, 2.0), (.5, 2.1), (0, 2.1)], s*x, -7.55, -99.2, '-z', 24, 'hull')
    zs = [-97, -102, -107, -111, -113.8, -115.4, -116.1]; blade(K, 0, [(z, y, L.k(L.f(z))*FT-T0+.9, b) for z, y, b in zip(zs, (-10.05, -9.7, -9.3, -9.0, -8.75, -8.65, -8.6), (.3, .5, .62, .68, .7, .68, .62))]); K.lathe([(0, -1.8), (.5, -1.5), (.7, -.6), (.72, .5), (.64, 1.5), (.52, 1.6), (0, 1.6)], 0, -8.05, -115.9, '-z', 26, 'hull')
    rudder(K, [(-10.3, -119.7), (-9.9, -119.45), (-5.0, -119.4), (-3.2, -119.6)], [(-9.95, -125.6), (-9.0, -126.1), (-4.0, -126.3), (-2.9, -126.2)], .95); K.lathe([(.62, -4.4), (.62, -1.6)], 0, 0, -121.5, 'y', 24, 'hull')
    bilge_keel(K, L, -52, 42, y=lambda z: -8.05+.75*((z+5)/47)**2, d=1.05)


# ---- on her side -----------------------------------------------------------------------------------------------------------------------------------
B0, B1 = -97.0, 99.0
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (.8, 2.95, 5.7, 7.9, 10.1, 12.9, 16.1, 18.6, 19.4)]], .11, 8, 'hull')
    for s in (1, -1):
        # the head of her armour belt: a ledge along her from end to end, sloped at its edge
        n = 110; Y = ((3.55, -.03), (3.35, .55), (3.15, .62), (1.2, .5), (-1.2, .3), (-3.4, -.03)); m = len(Y); V = [(s*(L.half(z, y)+d), y, z) for z in [lerp(B0, B1, i/n) for i in range(n+1)] for y, d in Y]
        f = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n) for j in range(m-1)]; F.add(V, f if s < 0 else [q[::-1] for q in f], 'hull')
        for z, up in ((B0, 0), (B1, 1)): c = [(s*(L.half(z, y)+d), y, z) for y, d in Y]+[(s*(L.half(z, y)-.05), y, z) for y in (-3.4, -1.2, 1.2, 3.15, 3.35, 3.55)]; k = [(i, i+1, 10-i, 11-i) for i in range(5)]; F.add(c, k if (s > 0) == (not up) else [q[::-1] for q in k], 'hull')
        F.tube([V[i*m+2] for i in range(n+1)], .04, 5, 'hull')
        F.tube([(s*(ME(z)+.014), sh(z)+.016, z) for z in [lerp(ZB, 133.6, i/120) for i in range(121)]], .06, 6, 'grey'); F.tube([(s*(L.half(z, lo(z))+.012), lo(z)+.016, z) for z in [lerp(ZB, -134.0, i/70) for i in range(71)]], .055, 6, 'grey')
        strake(F, s, ZB+.1, 132.5, lambda z: sh(z)-.4, .03, 110); strake(F, s, -132, ZB, lambda z: lo(z)-.4, .03, 60)
        for z0, z1, y in ((-131, 131, 5.0), (B1+.3, 130, 2.6)): strake(F, s, z0, z1, lambda z, y=y: min(y, (sh(z) if z > ZB else lo(z))-.9), .016, 120)
        for i in range(52):
            z = -130+5.02*i; t = (sh(z) if z > ZB else lo(z))-.4
            if z < 128: F.tube([(s*(L.half(z, v)+.004), v, z) for v in [lerp(t, 3.5 if B0 < z < B1 else 1.2, k/5) for k in range(6)]], .015, 5, 'grey')
        for z in (104, 76, 44, 12, -26, -60, -80, -106, -124):
            v = 3.7 if B0 < z < B1 else 1.2; h1 = (sh(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(s*(x-.02), v, z-.2), (s*(x+.12), v, z-.2), (s*(x+.12), v, z+.2), (s*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z in (112, 108, 103, 98, 94.6, 90, 87, 83, 79.4, 74, 71, 67.6, 63, 60, 56.4, 53, 49, 46, 42, 39.4, 36, 33, 29, 26.4, 23, 20, 17.4, 14, 10, 7.4, 4, 1, -2, -5, -8.6, -11, -14, -17, -21, -23.6, -29, -32, -35, -38, -42, -45, -49, -52.4, -56, -58.6, -63, -66, -69, -72, -77, -79.6, -82.6): scuttle(F, s, z, sh(z)-.95, .17)
        for z in (-91, -94, -99, -104, -107, -113, -116, -120.5, -125): scuttle(F, s, z, lo(z)-1.0, .17)
        for z in (88, 58, 34, 5, -15, -36, -54, -74, -101, -118): t = (sh(z) if z > ZB else lo(z))-.5; b_ = 3.65 if B0 < z < B1 else 1.3; F.tube([(s*(L.half(z, t)-.05), t, z)]+[(s*(L.half(z, v)+.07), v, z) for v in [lerp(t-.1, b_, k/6) for k in range(7)]], .05, 6, 'grey')
        # her anchor, hove up into a bolster at her deck's edge
        one_anchor(F, s, 120.0, 7.15, 1.35)
        q = [(s*(L.half(z, 5.3)+.24), 5.3, z) for z in [lerp(-62, -77, i/6) for i in range(7)]]; F.tube(q, .12, 10, 'wood'); [F.cube(.4, .12, .16, a-s*.12, b-.17, c, 'grey') for a, b, c in q[::3]]                                     # her boat boom
    # her forecastle deck's end: two slopes of plate from her sides to the long house on her middle line
    E = P('Break'); out.append(E); H = [(L.half(ZB, FC(ZB)), ZB), (14.3, -87.4), (10.6, -93.6), (6.9, -94.4)]; zb = lambda x: 0
    for s in (1, -1):
        for (a, b), (c, d) in zip(H, H[1:]):
            n = 6; V = [(s*min(lerp(a, c, i/n), L.half(lerp(b, d, i/n), y(lerp(a, c, i/n), lerp(b, d, i/n)))+.02), y(lerp(a, c, i/n), lerp(b, d, i/n)), lerp(b, d, i/n)) for i in range(n+1) for y in (lambda x, z: Q(min(x, ME(z)), z)-.05, lambda x, z: FC(ZB)+.02+.014*17*(1-(x/17)**2))]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; E.add(V, f if s < 0 else [q[::-1] for q in f], 'grey'); E.tube([V[2*i+1] for i in range(n+1)], .07, 6, 'grey')
        up = lambda x, z: FC(ZB)+.02+.014*17*(1-(x/17)**2); o = [(6.8, ZB+.05), (H[0][0]-.02, ZB+.05)]+H[1:]; V = [(s*x, up(x, z), z) for x, z in o]; E.add(V, [tuple(range(len(V)))] if s > 0 else [tuple(range(len(V)))[::-1]], 'wood'); pipe_rail(E, side([(14.9, ZB+.5), (14.2, -87.3), (10.55, -93.45), (7.1, -94.2)], s), lambda x, z: up(x, z), every=1.6)
        for (a, b), (c, d), t in ((H[1], H[2], .6), (H[2], H[3], .5)): x, z = lerp(a, c, t), lerp(b, d, t); w = math.atan2(-(d-b)*-1, (c-a)*-1); E.push(T(s*x, Q(x, z)+.12, z) @ RY(s*(pi-abs(math.atan2(d-b, a-c))*1.0))); E.door(0, 0, .02, 'z+', .7, 1.65); E.pop()
        E.stairs((s*9.2, Q(9.2, -96.6), -96.9), (s*9.2, up(9.2, -93.9), -94.1), .75)


# ---- her forecastle ---------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 101.2, 118.6
    for s in (1, -1):
        xc, xh = s*2.7, s*3.6; n = 40; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.2, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.16, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.6, zc+.8)], .105); F.cable([(xh, U(3.6, zh)+.12, zh), (s*4.6, U(4.6, 120.2)+.14, 119.8), (s*5.55, FC(120)-.1, 120.1)], .1)
        F.lathe([(.7, 0), (.7, .2), (.55, .36), (.42, .36), (.4, .03), (0, .03)], xh, U(xh, zh), zh+.14, 'y', 26, 'grey'); F.tube([(s*(ME(z)-.05), FC(z)+.16, z) for z in (122.2, 121.2, 120.0, 118.8, 117.8)], .22, 8, 'dark')
        for t in (.3, .6): x, z = f(t); F.box(.6, .34, 1.2, x, U(x, z)+.2, z, .05, 'grey'); F.beam((x, U(x, z)+.34, z), (x, U(x, z)+.8, z-.5), .1, .1, 'dark')
        winch(F, xc, zc, 1.0); F.lathe([(a, b) for a, b in ((.72, 0), (.72, .1), (.5, .2), (.42, .55), (.5, .9), (.62, 1.02), (.62, 1.18), (0, 1.24))], s*1.5, U(1.5, 97.2), 97.2, 'y', 26, 'grey'); F.handwheel(.3, s*4.4, U(4.4, 99.4)+1.0, 99.4, ax='y', mat='dark', knob=False); F.lathe([(.14, 0), (.11, .9), (0, .95)], s*4.4, U(4.4, 99.4), 99.4, 'y', 12, 'grey')
        for x, z, r, h in ((1.4, 126.0, .3, .7), (3.2, 112.4, .34, .8), (5.8, 106.6, .34, .8), (6.4, 95.2, .34, .8), (3.4, 91.0, .34, .8), (8.8, 88.4, .36, .85), (11.2, 62.6, .36, .85), (10.6, 47.4, .36, .85), (12.4, 36.4, .36, .85), (9.6, 29.6, .36, .85)): fungo(F, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((1.3, 115.6, 1.0, 1.4), (4.2, 95.4, 1.1, 1.5), (6.6, 91.4, 1.0, 1.4), (5.0, 86.9, .9, 1.2), (9.4, 57.2, 1.1, 1.5), (7.9, 54.4, 1.0, 1.3), (11.8, 42.2, 1.0, 1.4), (12.8, 27.6, 1.2, 1.7), (11.0, 21.4, 1.1, 1.5), (13.6, 15.8, 1.0, 1.4)): hatch(F, s*x, U(x, z), z, w, l)
        for x, z, a in ((7.2, 97.6, .4), (9.8, 52.2, 1.2), (13.2, 31.6, pi/2)): hosereel(F, s*x, U(x, z), z, s*a, .42, .66)
        cable_drum(F, s*10.9, U(10.9, 84.4), 84.6, s*.9, .6, .9); us.paravane(F, s*11.9, U(11.9, 86.0)+.45, 88.5, pi-s*.25)
        # her breakwaters, each a fence of plate swept aft with its ends stepped down, its knees behind; doors in the fore one
        for q, h in (([(14.3, 77.7), (9.3, 81.4), (6.9, 82.7), (2.9, 84.6), (.02, 85.1)], 1.2), ([(16.0, 49.0), (11.2, 50.9), (5.3, 53.0), (.02, 54.1)], 1.0)):
            e = side(q, s); H_ = lambda x, z: U(x, z)+h*(1 if abs(x) < q[1][0]+.05 else .86); F.wall(e, lambda a, b: U(a, b)-.05, H_, .05); F.tube([(a, H_(a, b), b) for a, b in e], .05, 6, 'grey')
            for (a, b), (c, d) in zip(e, e[1:]):
                m = max(2, round(math.dist((a, b), (c, d))/1.3))
                for i in range(m): x, z = lerp(a, c, (i+.5)/m), lerp(b, d, (i+.5)/m); F.push(T(x, U(x, z), z-.03)); F.side([(0, 0), (0, h*.8), (-.1, h*.8), (-.85, .06), (-.85, 0)], .04, 0, mat='grey'); F.pop()
        # a cutter on its chocks each side of A turret's muzzles
        with F.at(T(s*8.9, U(8.9, 75.6), 75.4) @ RY(-s*.72)): cradle(F, 0, 0, 0, 5.4, .45); F.whaleboat(0, .35, 0, 7.6, 2.1, 1.0, cover=s > 0)
        # lines of rail bent over at her deck's edge for her ladders
        for z in (92.0, 46.0, 18.0): x = ME(z)-.4; F.tube([(s*x, U(x, z-2), z-2), (s*(x-.05), U(x, z)+1.2, z+.1), (s*(x+.02), U(x, z)+.8, z+1.0), (s*x, U(x, z+1.8), z+1.8)], .055, 7, 'grey')
        # a boat in her davits abreast her tower, swung in over her side
        z = 12.4; x = ME(z)-1.5; b = U(x, z); cradle(F, s*x, b, z, 5.0, .55); F.whaleboat(s*x, b+.5, z, 8.4, 2.3, 1.05, cover=False)
        for e in (-3.6, 3.6): d = ME(z+e)-.15; F.lathe([(.2, 0), (.2, .5), (.12, .6)], s*d, U(d, z+e), z+e, 'y', 14, 'grey'); F.tube([(s*d, b, z+e), (s*d, b+3.1, z+e), (s*(d-.15), b+3.8, z+e), (s*(d-.6), b+4.3, z+e), (s*(d-1.5), b+4.4, z+e)], .1, 10, 'grey'); F.lathe([(.12, -.25), (.12, .1), (0, .12)], s*(d-1.5), b+4.2, z+e, 'y', 10, 'dark'); [F.rod((s*(d-1.5)+k*.05, b+4.0, z+e), (s*(d-1.45)+k*.05, b+1.6, z+e*.92), .014, 4, 'rail') for k in (-1, 1)]
    for z, w, l in ((122.4, .9, 1.2), (109.4, 1.1, 1.5), (92.8, 1.0, 1.3), (88.0, 1.2, 1.6), (56.2, 1.2, 1.5)): hatch(F, 0, U(0, z), z, w, l)
    K_.lines(F, fr(132.4), fr(124.0), 1.5); K_.lines(F, fr(116.0), fr(ZB+.4), 1.8)
    K_.gear(F, tuple(fr(z) for z in (129.0, 124.6, 107.4, 92.6, 62.0, 26.0, -12.0, -46.0, -70.0)), tuple(fr(z) for z in (115.2, 102.6, 95.0, 50.4, 24.0, -7.0, -57.0)), (), nets=(), rafts=())
    b = U(0, 132.6); F.tube([(0, b, 132.6), (0, b+5.2, 133.6)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .1), (0, .15)], 0, b+5.2, 133.6, 'y', 10, 'grey'); [F.rod((q*.55, b, 131.6), (0, b+2.4, 133.06), .028, 5, 'grey') for q in (-1, 1)]


# ---- what her guns stand on ---------------------------------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = 6.55
    for i, (z, y1) in enumerate(TT):
        y0 = FC(z); v = y1-.62; A.lathe([(7.1, y0-.3), (7.1, y0+.34), (6.95, y0+.42), (r, y0+.44), (r, v-.08), (r-.08, v), (0, v)], 0, 0, z, 'y', 84, 'grey'); A.bolts(60, 6.84, 0, y0+.42, z, r=.035)
        if y1-y0 < 2.5: 
            with A.at(T(0, 0, z)):
                for a in (.9, 2.2, 4.0, 5.3): A.push(RY(a)); A.lathe([(.14, 0), (.14, .8), (.22, .85), (.22, 1.05), (0, 1.1)], 0, y0+.1, 7.5, 'y', 12, 'grey'); A.pop()
        if i != 1: continue
        with A.at(T(0, 0, z)):
            for s in (1, -1):
                for a, w in ((.28, .75), (1.0, .7), (1.3, 1.1)): A.push(RY(s*a)); A.box(w, v-y0-.3, .34, 0, (v+y0)/2, r+.1, .05, 'grey'); [A.cube(w+.06, .08, .4, 0, lerp(y0+.6, v-.3, k/2), r+.1, 'grey') for k in range(3)]; A.pop()
                A.push(RY(s*1.95)); A.lathe([(.22, 0), (.22, .9), (0, .95)], -.45, y0+1.0, r+.3, 'x', 16, 'grey'); A.box(.3, .5, .2, .9, y0+1.2, r+.08, .03, 'grey'); A.pop()
                A.push(RY(s*2.5)); A.door(0, y0+.55, r, 'z+', .72, 1.65); A.pop(); A.push(RY(s*2.15)); A.rungs(0, y0+.6, v-.1, r, 'z+', .4, .33, .12); A.pop(); A.push(RY(s*.62)); A.ring(.4, .085, 0, y0+1.7, r+.1, 'z', 22, 8, 'white'); A.pop()
            A.ring(r+.015, .03, 0, (y0+v)/2+.2, 0, 'y', 84, 5, 'grey')


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A); rng = random.Random(4)
    def dr(x, z, y1, r, R, foot=.3):
        b = U(x, z)-.08; round_(A, x, z, [(R+foot, b), (R+foot, b+.16), (R+.02, b+.24), (r, b+.26), (r, y1-.3), (R, y1-.26), (R, y1-.05), (R-.06, y1), (0, y1)], 56); A.bolts(28, R+foot-.14, x, b+.2, z, r=.03)
        if y1-b > 3: A.ring(r+.012, .024, x, b+lerp(0, y1-b, .5), z, 'y', 56, 5, 'grey')
        return b
    for s in (1, -1):
        out_ = pi/2*s
        for i, (x, v, z, a) in enumerate(S152):
            b = dr(s*x, z, v, 2.68, 2.7)
            with A.at(T(s*x, 0, z)):
                for k, t in enumerate((.5, 1.4, 2.5)): A.push(RY(s*t)); A.lathe([(.1, 0), (.1, .5), (.17, .55), (.17, .8), (0, .84)], 0, b+.2, 2.85, 'y', 12, 'grey'); A.pop()
                if i == 1: A.push(RY(-s*1.9)); A.door(0, b+.32, 2.68, 'z+', .66, 1.55); A.pop(); A.push(RY(s*2.2)); A.rungs(0, b+.4, v-.4, 2.68, 'z+', .38, .33, .11); A.pop()
        for i, (x, v, z, a) in enumerate(S100):
            b = dr(s*x, z, v, 2.1, 2.16)
            with A.at(T(s*x, 0, z)):
                for t in (1.1, 2.6): A.push(RY(s*t)); A.lathe([(.14, 0), (.14, .8), (.22, .86), (.22, 1.15), (0, 1.2)], 0, b+.2, 2.3, 'y', 12, 'grey'); A.pop()
                A.push(RY(s*(2.2 if i == 0 else 1.0))); A.door(0, b+.32, 2.1, 'z+', .62, 1.55); A.pop(); A.push(RY(s*(.6 if i == 0 else 2.4))); A.rungs(0, b+.4, v-.4, 2.1, 'z+', .38, .33, .11); A.pop()
        x, v, z, a = Q37[1]; b = dr(s*x, z, v, 2.0, 2.18, .22)
        with A.at(T(s*x, 0, z)):
            A.push(RY(s*.4)); A.lathe([(.22, 0), (.22, .9), (0, .92)], -.45, b+.9, 2.25, 'x', 14, 'grey'); A.pop(); A.push(RY(-s*1.2)); A.door(0, b+.32, 2.0, 'z+', .62, 1.5); A.pop(); A.push(RY(s*2.5)); A.rungs(0, b+.4, v-.4, 2.0, 'z+', .38, .33, .11); A.pop(); A.push(RY(s*1.15)); A.lathe([(.1, 0), (.1, .5), (.17, .55), (.17, .8), (0, .84)], 0, b+.2, 2.2, 'y', 12, 'grey'); A.pop()
        x, v, z, a = Q37[2]; b = dr(s*x, z, v, 1.66, 2.16, -.2); A.lathe([(1.66, v-1.1), (2.16, v-.28)], s*x, 0, z, 'y', 48, 'grey'); A.tube([(s*(x+.5), b+.2, z-1.72), (s*(x+.5), v-.5, z-1.72)], .09, 8, 'grey')
        x, v, z, a = Q37[3]; b = dr(s*x, z, v, 2.0, 2.18, .22); A.push(T(s*x, 0, z) @ RY(s*2.6)); A.box(.9, .4, .2, 0, b+.9, 2.05, .04, 'grey'); A.pop()
        # the vent house abaft them, its window and its louvres on her side
        x0, x1, z0, z1 = 6.7, 9.2, -52.6, -50.0; b = U(8, -51); A.box(x1-x0, 2.62, z1-z0, s*(x0+x1)/2, b+1.28, (z0+z1)/2, .08, 'grey'); A.box(x1-x0+.12, .1, z1-z0+.12, s*(x0+x1)/2, b+2.6, (z0+z1)/2, .03, 'grey')
        with A.at(T(s*x1, b, -51.3) @ RY(s*pi/2)): A.box(1.0, .8, .1, 0, 1.75, .0, .03, 'grey'); A.cube(.76, .56, .03, 0, 1.75, .06, 'dark'); [A.box(2.0, .1, .14, 0, .3+.24*k, .03, .02, 'grey') for k in range(4)]
        for x, z in ((10.6, -49.6), (11.6, -55.8), (11.4, -64.6), (12.2, -66.4), (12.9, -74.6), (11.4, -43.9), (11.9, -12.2), (12.8, 6.6)): hatch(A, s*x, U(x, z), z, 1.0, 1.4)
        for x, z, r, h in ((12.6, -24.2, .36, .85), (11.8, -9.8, .36, .85), (12.9, -36.4, .36, .85), (7.6, -57.4, .36, .85), (13.4, -69.4, .34, .8), (11.2, -81.6, .34, .8), (12.6, -83.2, .34, .8)): fungo(A, s*x, U(x, z), z, r, h)


# ---- the house under her bridge --------------------------------------------------------------------------------------------------------------------
HF = [(0.0, 26.5), (1.3, 26.4), (2.4, 25.7), (3.1, 25.0), (3.7, 24.1), (4.05, 23.0), (4.1, 18.8), (4.6, 17.0)]
HL = [(6.0, 14.5), (6.9, 11.7), (7.6, 9.7), (8.1, 7.3), (8.05, 3.7), (7.6, 1.2), (6.9, .2)]
RE = [(4.7, 16.5), (4.5, 13.5), (3.3, 10.7), (3.15, 8.7), (4.45, 6.7), (7.3, 6.9), (7.95, 6.3), (7.8, 2.9), (6.8, .9)]
def fore_house(out):
    A = P('Deckhouse'); out.append(A); A.crease = 30; rng = random.Random(23); dk = lambda x, z: U(x, z)
    full = HF+RE; lower = [(4.6, 17.0)]+HL; cl = lambda o: o[::-1]
    A.prism(mirror(cl(full)), lambda x, z: dk(x, z)-.05 if z > 16.6 else W0-.02, RD-.1, 'grey', top=False, bottom=False); A.prism(mirror(cl(lower+[(6.9, .2)])), lambda x, z: dk(x, z)-.05, W0-.06, 'grey', top=False, bottom=False)
    deck_plate(A, mirror(cl([(4.3, 17.6)]+lower)), W0, .1, mat='grey'); deck_plate(A, mirror(cl([(x*1.02, z+.05) for x, z in full])), RD, .14, mat='lino'); lip(A, mirror(cl([(x*1.02, z+.06) for x, z in full])), RD-.04, .12); lip(A, mirror(cl([(4.3, 17.6)]+lower)), W0-.02, .07)
    A.tube([(x*1.004, dk(x, z)+.07, z) for x, z in mirror(cl(HF+lower[1:]))], .05, 5, 'grey')
    for s in (1, -1):
        # three rows of scuttles round her front, as they step down aft
        arc = HF; cum = [0]
        for a, b in zip(arc, arc[1:]): cum.append(cum[-1]+math.dist(a, b))
        def on(d):
            i = next((i for i in range(len(arc)-1) if d <= cum[i+1]), len(arc)-2); a, b = arc[i], arc[i+1]; t = (d-cum[i])/(cum[i+1]-cum[i]); return lerp(a[0], b[0], t), lerp(a[1], b[1], t), math.atan2(-(b[1]-a[1]), b[0]-a[0])
        for y, D_ in ((12.15, (.75, 2.6, 4.8, 6.6, 8.25)), (10.15, (1.9, 3.8, 5.6, 8.3)), (8.2, (1.0, 5.4, 7.2))):
            for d in D_: x, z, w = on(d); A.push(T(s*x, y, z) @ RY(s*w)); A.port(0, 0, .0, 'z+', .22); A.lathe([(.285, 0), (.285, .04), (.25, .05)], ax='z', seg=16, mat='brass'); A.pop()
        # the square trunk up the corner, doors, vents' heads, a life ring, a locker at her side
        A.box(.8, 4.9, .9, s*4.55, dk(4.5, 18.4)+2.4, 18.3, .05, 'grey'); A.box(.7, 2.5, .8, s*6.15, dk(6, 13.6)+1.25, 13.9, .05, 'grey')
        wl = lambda i, t: wallspot(cl(lower)[len(lower)-2-i], cl(lower)[len(lower)-1-i], 1-t)
        for i, t in ((0, .5), (1, .75), (3, .6)): x, z, w = wl(i, t); A.push(T(s*x, dk(x, z)+.15, z) @ RY(s*w)); A.door(0, 0, .0, 'z+', .7, 1.65); A.pop()
        for i, t in ((1, .25), (0, .1)): x, z, w = wl(i, t); A.push(T(s*x, 9.2, z) @ RY(s*w)); A.port(0, 0, 0, 'z+', .2); A.lathe([(.26, 0), (.26, .04), (.23, .05)], ax='z', seg=16, mat='brass'); A.pop()
        x, z, w = wl(1, .5); A.push(T(s*x, dk(x, z)+1.6, z) @ RY(s*w)); A.ring(.36, .08, 0, 0, .1, 'z', 20, 8, 'white'); A.pop(); x, z, w = wl(2, .3); A.push(T(s*x, dk(x, z), z) @ RY(s*w)); A.box(1.1, .6, .5, 0, .35, .3, .04, 'grey'); A.pop()
        for i, t in ((0, .8), (2, .7), (2, .95), (3, .2), (3, .85)): x, z, w = wl(i, t); A.push(T(s*x, dk(x, z), z) @ RY(s*w)); A.lathe([(.08, 0), (.08, .75), (.17, .8), (.17, 1.0), (.08, 1.08), (0, 1.1)], 0, 0, .32, 'y', 12, 'grey'); A.pop()
        for i in range(1, 5): a, b = cl(lower)[len(lower)-2-i], cl(lower)[len(lower)-1-i]; wall_gear(A, a, b, dk(*a)+.1, W0-.1, [(.5, .5)], rng)
        # rails along her walks; the step ladder, the pelorus at the walk's turn, lockers
        pipe_rail(A, side([(x*1.0, z) for x, z in cl(HF[4:]+RE)], s), RD, every=1.35); x, z = 4.35, 15.0; A.lathe([(.26, 0), (.26, .06), (.13, .12), (.12, 1.15), (.24, 1.22), (.24, 1.34), (.12, 1.42), (0, 1.42)], s*3.9, RD, 13.6, 'y', 16, 'grey')
        A.box(.55, .7, .5, s*3.9, RD+.36, 17.9, .04, 'grey'); hosereel(A, s*7.0, RD, 3.6, s*pi/2, .34, .5); A.stairs((s*7.5, dk(7.5, -2.4), -3.0), (s*7.2, W0, -.1), .72); A.rungs(s*6.0, W0+.2, RD-.1, 6.84, 'z+', .38, .33, .12); A.rungs(s*7.95, dk(8, 5)+.2, W0-.1, 5.2, 'x+' if s > 0 else 'x-', .38, .33, .12)
        x, v, z, _ = Q37[0]; round_(A, s*x, z, [(2.42, W0-.02), (2.42, W0+.08), (2.3, v-.02), (0, v-.02)], 52)
        boxed(A, s*5.6, RD, 2.3, 0)
        # at its foot forward: a paravane on its trestle, a wagon of a reel, mushroom vents, the sounding boat's stock
        b = dk(6, 25); us.paravane(A, s*6.3, b+1.35, 25.2, pi-s*.5); [A.tube([(s*(6.3+q*.4+e*.45), b, 25.2+e*.9), (s*(6.3+e*.4), b+1.15, 25.2+e*.9)], .05, 6, 'grey') for q in (-1, 1) for e in (-1, 1)]; [A.beam((s*(6.3+e*.4)-.5, b+.55, 25.2+e*.9), (s*(6.3+e*.4)+.5, b+.55, 25.2+e*.9), .06, .06, 'grey') for e in (-1, 1)]
        with A.at(T(s*6.4, b, 20.6) @ RY(s*.25)): A.box(1.5, .9, 2.6, 0, .85, 0, .12, 'grey'); A.lathe([(.55, -.7), (.55, .7), (0, .7)], 0, 1.25, .2, 'x', 22, 'grey'); [A.lathe([(.28, -.06), (.28, .06), (0, .07)], q*.8, .3, e, 'x', 16, 'dark') for q in (-1, 1) for e in (-.8, .8)]; A.tube([(-.6, 1.3, -1.1), (-.6, 1.75, -1.2), (.6, 1.75, -1.2), (.6, 1.3, -1.1)], .03, 6, 'rail'); A.box(.9, .5, .7, 0, .55, 1.7, .05, 'grey')
        # the loop on its bracket before her front, the anchor light's post on the deck below
        if s < 0: A.box(1.6, .1, .8, -2.3, RD-.06, 26.5, .03, 'grey', RY(-.55)); loop(A, -2.9, RD, 26.9, .62)
        for x, z in ((2.0, 29.6), (1.2, 27.9)): b = dk(x, z); A.lathe([(.2, 0), (.2, .05), (.1, .1), (.1, .9), (.2, .95), (.16, 1.2), (0, 1.25)], s*x, b, z, 'y', 12, 'grey')


def loop(A, x, y, z, R=.62, h=.7):
    """A direction finder's crossed hoops on their post."""
    A.lathe([(.2, 0), (.2, .05), (.11, .1), (.1, h), (.17, h+.05), (.17, h+.16), (0, h+.16)], x, y, z, 'y', 14, 'grey'); n = 30
    for k in (0, 1): A.tube([(x+R*math.cos(2*pi*i/n)*(1-k), y+h+.1+R+R*math.sin(2*pi*i/n), z+R*math.cos(2*pi*i/n)*k) for i in range(n)], .035, 6, 'grey', closed=True)


# ---- the wheelhouse and the conning tower standing up through it -----------------------------------------------------------------------------------------
WH = [(.35, 26.9), (1.45, 26.72), (2.3, 26.4), (2.85, 25.85), (2.85, 21.4)]
CO = [(0.0, 24.15), (.95, 23.98), (1.7, 23.45), (2.2, 22.55), (2.35, 21.4), (2.4, 20.0), (2.35, 18.7)]
def wheelhouse(out):
    W = P('Wheelhouse'); out.append(W); W.crease = 30; cl = WH[::-1]; w = mirror(cl+[]); 
    W.prism(w, RD-.02, WR-.08, 'grey', top=False, bottom=False); o = [(x*1.035, 24+(z-24)*1.03) for x, z in w]; deck_plate(W, o, WR, .1, mat='grey'); lip(W, o, WR-.05, .05)
    for y in (RD+.08, 14.35): W.tube([(x*1.003, y, 24+(z-24)*1.002) for x, z in w], .025, 5, 'grey')
    v = 14.93                                                                            # her windows: one band round the front, two more on each side, the rest plate
    for i, (a, b) in enumerate(zip(WH, WH[1:])):
        l = math.dist(a, b); n = 2 if i < 3 and l > 1.0 else 1; spots = [(j+.5)/n for j in range(n)] if i < 3 else [.13, .31]; wd = (l/n-.16) if i < 3 else .56
        for s in (1, -1):
            for t in spots: W.push(T(s*lerp(a[0], b[0], t), v, lerp(a[1], b[1], t)) @ RY(s*math.atan2(-(b[1]-a[1]), b[0]-a[0]))); W.box(wd+.12, .84, .06, 0, 0, .0, .02, 'grey'); W.cube(wd, .68, .03, 0, 0, .025, 'glass'); W.cube(wd+.16, .05, .2, 0, .46, .08, 'grey'); W.cube(wd+.1, .05, .1, 0, -.43, .04, 'grey'); W.pop()
    W.box(.6, .84, .06, 0, v, 26.96, .02, 'grey'); W.cube(.46, .68, .03, 0, v, 26.985, 'glass')
    c = mirror(CO[::-1]); W.prism(c, RD-.02, CR-.06, 'grey', top=False, bottom=False); o = [(x*1.05, 21.8+(z-21.8)*1.035) for x, z in c]; deck_plate(W, o, CR, .16, mat='lino'); lip(W, o, CR-.05, .13); W.tube([(x*1.005, RD+.08, z) for x, z in c], .04, 5, 'grey')
    for i, t in ((1, .5), (2, .5), (3, .55), (4, .6), (5, .35)):
        for s in (1, -1): a, b = CO[i], CO[i+1]; slit(W, s*lerp(a[0], b[0], t)*1.004, 15.98, lerp(a[1], b[1], t), s*math.atan2(-(b[1]-a[1]), b[0]-a[0]), .5)
    slit(W, 0, 15.98, 24.16, 0, .6)
    for s in (1, -1): W.push(T(s*2.43, 14.75, 19.1) @ RY(s*pi/2)); W.ring(.38, .085, 0, 0, .1, 'z', 22, 8, 'white'); W.pop(); W.rungs(s*2.42, RD+.2, CR-.2, 20.0, 'x+' if s > 0 else 'x-', .36, .33, .11); W.push(T(s*2.85, 0, 22.2) @ RY(s*pi/2)); W.door(0, RD+.1, .0, 'z+', .66, 1.55); W.pop()
    W.push(T(-.9, 0, 18.5)); W.door(0, RD+.1, .02, 'z-', .7, 1.6); W.pop(); W.stairs((1.55, RD, 16.5), (1.55, CR, 18.4), .7)
    kdp(W, 0, CR, 21.95, 0)
    W.lathe([(.62, 0), (.62, .1), (.5, .14), (.46, .55), (.52, .6), (.5, .9), (.34, 1.15), (0, 1.22)], 1.75, CR, 19.1, 'y', 20, 'grey'); W.box(.1, .7, .5, 1.75, CR+1.0, 19.45, .03, 'grey')                  # the hooded compass at her after corner
    pipe_rail(W, [(-2.4, 20.2), (-2.35, 18.5), (-.1, 18.4)], CR, every=1.1); pipe_rail(W, [(2.45, 19.9), (2.42, 18.5), (2.1, 18.45)], CR, every=1.1)


# ---- the planked house between the two, and her tower ------------------------------------------------------------------------------------------------
L0 = [(1.25, 9.45), (2.4, 9.15), (3.72, 8.2), (3.95, 6.7), (3.8, 3.1), (2.6, 1.5)]
L1 = [(1.2, 9.3), (2.3, 9.0), (3.6, 8.1), (3.75, 6.6), (3.45, 3.6), (2.4, 2.2)]
U0_ = [(1.1, 8.2), (1.85, 7.8), (2.6, 6.8), (2.65, 4.0), (1.8, 2.7)]
U1_ = [(.9, 7.55), (1.5, 7.35), (2.45, 6.5), (2.4, 4.2), (1.6, 3.0)]
LOW, UPP = Taper(L0, RD, L1, BX), Taper(U0_, OB, U1_, TP)
def planked(out):
    A = P('Lookout_House'); out.append(A); o = [(2.0, 9.0), (1.95, 14.6), (1.2, 15.0)]; A.prism(mirror(o), RD-.02, DH-.1, 'grey', top=False, bottom=False); o2 = [(x*1.05, z+.05) for x, z in o]; deck_plate(A, mirror(o2), DH, .12, mat='wood'); lip(A, mirror(o2), DH-.05, .07)
    for s in (1, -1):
        pipe_rail(A, side([(2.0, 9.6), (2.0, 11.6)], s), DH, every=1.0); pipe_rail(A, side([(1.05, 11.7), (1.05, 14.2)], s), DH, every=1.1); A.port(s*2.0, 14.75, 12.4, 'x+' if s > 0 else 'x-', .2); A.lathe([(.26, 0), (.26, .04), (.23, .05)], s*1.99, 14.75, 12.4, 'x' if s > 0 else '-x', 16, 'brass'); A.tube([(s*2.02, 14.1, 9.8), (s*2.05, 14.1, 12.0), (s*2.02, 14.1, 14.2)], .025, 5, 'grey'); [A.tube([(s*2.03, RD, z), (s*2.03, DH-.15, z)], .03, 5, 'grey') for z in (9.9, 10.5)]
        A.push(T(s*2.0, 0, 11.0) @ RY(s*pi/2)); A.door(0, RD+.1, 0, 'z+', .66, 1.55); A.pop()
    A.lathe([(.5, 0), (.5, .06), (.42, .1), (.36, 1.55), (.4, 1.62), (0, 1.62)], 0, DH, 12.1, 'y', 20, 'grey'); A.lathe([(.3, -.34), (.38, -.2), (.38, .2), (.3, .34), (0, .36)], 0, DH+1.95, 12.1, 'x', 18, 'grey'); [A.cyl(.08, .5, q*.18, DH+2.3, 12.2, 'z', 12, .01, 'brass') for q in (-1, 1)]; pipe_rail(A, [(-1.1, 14.3), (1.1, 14.3)], DH, every=1.0)
    A.box(1.0, .1, .9, -2.3, DH-.55, 14.2, .03, 'grey'); loop(A, -2.4, DH-.5, 14.3, .62, .8); [A.rod((-2.0, DH-1.4, 14.2), (-2.6, DH-.6, 14.2), .03, 5, 'grey')]


def hang(A, M, f): A.push(M); f(); A.pop()


TUB_F = [(1.45, 8.9), (2.0, 9.15), (1.95, 9.9), (1.62, 10.35), (1.2, 10.5), (0.0, 10.55)]
AH = [(2.9, 5.5), (3.5, 5.4), (3.85, 5.0), (3.95, 3.4), (3.85, -.1), (3.5, -.6)]
BF = [(0.0, 10.85), (1.5, 10.77), (2.8, 10.45), (3.2, 10.2), (4.15, 9.15), (4.5, 8.4), (4.55, 7.9)]
WG = [(4.6, 7.95), (5.2, 7.95), (5.6, 7.2), (5.65, 5.6), (5.5, 4.0), (5.05, 2.7), (4.3, 2.2)]
OF = [(0.0, 9.3), (1.2, 9.28), (1.95, 9.2), (2.7, 8.8), (3.35, 8.15)]
OS = [(3.35, 8.15), (3.85, 7.0), (4.0, 6.0), (4.0, 4.8), (3.85, 3.6), (3.2, 2.5)]
TF = [(0.0, 9.05), (1.1, 9.03), (1.85, 8.95), (2.95, 7.8), (3.3, 6.7), (3.2, 4.5), (2.9, 2.15)]
def tub_(A, q, y0, y1, floor='grey', th=.07, r=.075, close=True):
    """A platform's bulwark as she had them: one smooth plate from under its floor to a rounded coping, with its floor and its soffit. q: port side, aft to forward."""
    o = mirror(q) if close else q; A.wall(o, y0, y1, th); A.tube([(x, y1, z) for x, z in o], r, 7, 'grey'); A.tube([(x, y0+.02, z) for x, z in o], r*.7, 6, 'grey'); A.prism(o, y0, y0+.02, 'grey', top=False); A.prism(o, y0+.14, y0+.15, floor, bottom=False); return o


def tower(out):
    A = P('Tower'); out.append(A); A.crease = 28; rng = random.Random(8); LOW.draw(A, seams=(15.9, 18.6, 21.2)); UPP.draw(A, seams=(27.9,))
    for s in (1, -1):
        for i, t, y, w in ((2, .5, 15.0, .5), (2, .5, 19.9, .55), (3, .5, 16.6, .4)): hang(A, LOW.at(i, t, y, s), lambda: slit(A, 0, 0, 0, 0, w))
        for t, y in ((.35, 15.75), (.35, 17.55)): hang(A, LOW.at(3, t, y, s), lambda: (A.port(0, 0, 0, 'z+', .2), A.lathe([(.26, 0), (.26, .04), (.23, .05)], ax='z', seg=16, mat='brass')))
        hang(A, LOW.at(3, .12, RD+.1, s), lambda: A.door(0, 0, 0, 'z+', .66, 1.6))
        a, b = L0[2], L1[2]; A.tube([(s*(a[0]+.1), RD, a[1]+.1), (s*(b[0]+.1), BX, b[1]+.1)], .07, 8, 'grey'); [A.box(.26, .06, .26, s*(lerp(a[0], b[0], k/6)+.07), lerp(RD, BX, k/6), lerp(a[1], b[1], k/6)+.07, .01, 'grey') for k in range(1, 6)]; A.tube([(s*(a[0]+.02), RD, a[1]+.24), (s*(b[0]+.02), BX, b[1]+.24)], .035, 6, 'grey')
        for i, t, y, w in ((0, .5, 26.95, .5), (1, .5, 26.95, .55), (2, .3, 26.95, .5), (2, .75, 26.95, .5), (0, .5, 29.0, .5), (1, .5, 29.0, .55), (2, .3, 29.0, .5), (2, .75, 29.0, .5)): hang(A, UPP.at(i, t, y, s), lambda: slit(A, 0, 0, 0, 0, w))
        hang(A, UPP.at(2, .5, OB+.12, s), lambda: A.door(0, 0, 0, 'z+', .62, 1.5)); hang(A, UPP.at(3, .5, OB+.1, s), lambda: A.rungs(0, .3, 4.1, .0, 'z+', .36, .33, .11))
    for y, v in ((27.0, UPP), (29.02, UPP)): slit(A, 0, y, v.front(y)[1]+.005, 0, .7)
    z = lambda y: lerp(L0[0][1], L1[0][1], (y-RD)/(BX-RD)); A.rungs(.75, RD+.2+2.2, 19.0, 9.47, 'z+', .38, .33, .13); [A.box(.3, .24, .08, x, 18.0, z(18)+.03, .02, 'brass') for x in (-.7, -.3)]; A.lathe([(.12, 0), (.12, .1), (0, .14)], -.5, 17.4, z(17.4), 'z', 12, 'brass'); A.box(.9, 1.6, .05, -.5, 20.4-2.9, z(17.5)+.005, .02, 'dark')
    # the little tub on her front, half way up
    B = P('Bridge'); out.append(B); B.crease = 32; q = TUB_F; o = mirror(q); R_ = lambda k, y, dz=0.0: [(x*k, y, 9.3+(z-9.3)*(1-dz)) for x, z in o]; B.loft([R_(.93, 19.25, .22), R_(1, 19.55), R_(1, 21.1)], 'grey', caps=False); B.loft([R_(1, 21.1), R_(.955, 21.1, .05), R_(.955, 19.9, .05)], 'grey', caps=False); B.tube(R_(.98, 21.1), .07, 7, 'grey'); B.prism([(x, z) for x, _, z in R_(.96, 0, .04)], 19.88, 19.9, 'grey', bottom=False); B.add(R_(.93, 19.25, .22), [tuple(range(len(o)))[::-1], tuple(range(len(o)))], 'grey')
    glasses(B, -.6, 19.9, 9.95, 0); glasses(B, .7, 19.9, 9.95, .3)
    # the low house abaft, planked on top, its slits and its door; a square tub for a lamp on either side of it
    q = AH[::-1]; o = mirror(q); B.loft([[(x*.96, LH-.25, 2+(z-2)*.95) for x, z in o], [(x, LH, z) for x, z in o], [(x, 20.05, z) for x, z in o]], 'grey', caps=False); B.add([(x*.96, LH-.25, 2+(z-2)*.95) for x, z in o], [tuple(range(len(o)))[::-1], tuple(range(len(o)))], 'grey'); deck_plate(B, [(x*1.02, z) for x, z in o], 20.15, .12, mat='wood'); lip(B, [(x*1.02, z) for x, z in o], 20.1, .06)
    for s in (1, -1):
        pipe_rail(B, side([(x*.99, z) for x, z in q[:-1]], s), 20.15, every=1.2)
        for (a, b), t in (((AH[1], AH[2]), .5), ((AH[2], AH[3]), .5), ((AH[3], AH[4]), .25)): slit(B, s*lerp(a[0], b[0], t), 19.45, lerp(a[1], b[1], t), s*math.atan2(-(b[1]-a[1]), b[0]-a[0]), .5)
        B.push(T(s*3.89, 0, .55) @ RY(s*pi/2)); B.door(0, LH+.15, .0, 'z+', .62, 1.55); B.pop()
        x0, x1, z0, z1 = 3.8, 6.2, 1.0, 3.2; w = [(s*x0, z1), (s*x1, z1), (s*x1, z0), (s*x0, z0)]; B.wall(w if s < 0 else w[::-1], 18.15, 19.4, .06); B.tube([(a, 19.4, b) for a, b in w], .05, 6, 'grey'); B.box(x1-x0+.06, .1, z1-z0+.06, s*(x0+x1)/2, 18.2, (z0+z1)/2, .02, 'grey'); B.beam((s*3.8, 17.3, 2.1), (s*5.8, 18.13, 2.1), .1, .2, 'grey'); B.box(1.0, .5, 2.0, s*3.8, 18.2, 2.1, .05, 'grey')
        B.tube([(s*2.55, RD, .7), (s*2.3, 24.5, 1.6)], .06, 7, 'grey'); B.tube([(s*3.4, RD, -.1), (s*3.4, LH-.2, -.1)], .12, 10, 'grey')
    B.door(0, LH+.15, -.72, 'z-', .7, 1.6); pipe_rail(B, [(-3.3, -.68), (3.3, -.68)], 20.15, every=1.2)
    # her closed bridge: a box round her front with slits under its roof, a breast of armour standing before it, its ends carried out and back; open wings behind
    f = mirror(BF[::-1]); inner = [(0.0, 10.3), (1.5, 10.25), (2.6, 9.95), (3.25, 9.3), (3.6, 9.74)]+BF[4:]; i_ = mirror(inner[::-1]); ba = [(3.75, 3.5), (3.8, 2.6), (3.7, 1.15), (3.0, .95)]; br = [(3.62, 9.74), (3.2, 10.2), (2.8, 10.45), (1.5, 10.77), (0.0, 10.85)]
    B.prism(i_, BX, BR_-.02, 'grey', top=False, bottom=False); roof = mirror([(3.0, 4.0), (4.5, 7.8)]+BF[::-1][1:3]+[(3.2, 10.2), (2.8, 10.3), (1.5, 10.5), (0.0, 10.55)]); deck_plate(B, roof, BR_+.05, .14, mat='grey'); B.wall(mirror(br), BX, 23.85, .1); B.tube([(x, 23.85, z) for x, z in mirror(br)], .075, 7, 'grey'); B.add([(x, BX, z) for x, z in f]+[(x, BX, z) for x, z in ((-2.9, 8.0), (2.9, 8.0))], [tuple(range(len(f)+2))[::-1], tuple(range(len(f)+2))], 'grey'); B.tube([(x, BX+.02, z) for x, z in f], .06, 6, 'grey'); B.prism([(3.55, 9.7), (3.15, 10.15), (2.8, 10.4), (0, 10.8), (-2.8, 10.4), (-3.15, 10.15), (-3.55, 9.7), (-3.25, 9.3), (-2.6, 9.95), (0, 10.3), (2.6, 9.95), (3.25, 9.3)], 23.15, 23.17, 'grey', bottom=False)
    for s in (1, -1):
        for a, b, t, w in ((inner[0], inner[1], .25, .5), (inner[1], inner[2], .15, .5), (inner[1], inner[2], .8, .5), (BF[3], BF[4], .75, .5)): slit(B, s*lerp(a[0], b[0], t), 24.2, lerp(a[1], b[1], t)+.005, s*math.atan2(-(b[1]-a[1]), b[0]-a[0]), w)
        for x, z in ((.9, 10.1), (3.3, 9.45), (2.3, 9.85), (4.15, 8.3)): B.lathe([(.24, 0), (.24, .05), (.2, .07), (.2, .03), (0, .03)], s*x, BR_+.05, z, 'y', 18, 'brass')
        # its wing: a floor, a smooth bulwark with a rail over it, the lamp's stand, a door in the box's end
        q = side(WG[::-1], s); B.wall(q, BX, 23.65, .07); B.tube([(x, 23.65, z) for x, z in q], .075, 7, 'grey'); B.tube([(x, BX+.02, z) for x, z in q], .05, 6, 'grey'); fl = [(s*2.9, 8.2)]+[(x, z) for x, z in side(WG, s)[::(1 if s > 0 else -1)]]+[(s*2.6, 2.3)]; B.prism(fl, BX, BX+.02, 'grey', top=False); B.prism(fl, BX+.12, BX+.13, 'lino', bottom=False)
        pipe_rail(B, side([(x-.04, z) for x, z in WG[::-1][1:-1]], s), 23.6, h=.55, every=1.3); B.push(T(s*4.2, 0, 7.84) @ RY(pi)); B.door(0, BX+.15, .02, 'z+', .55, 1.5); B.pop(); B.push(T(s*3.77, 0, 6.2) @ RY(s*(pi/2-.05))); B.door(0, BX+.15, -.03, 'z+', .62, 1.5); B.box(.5, .4, .24, 1.1, 24.0, .1, .04, 'grey'); B.pop()
        glasses(B, s*5.0, BX+.13, 6.6, s*1.5); pelorus(B, s*4.9, BX+.13, 7.6); stand_box(B, s*4.95, BX+.13, 5.5, s*pi/2, 0); voicepipes(B, s*3.75, BX+.13, 7.3, s*pi/2, 3)
        for z in (7.4, 5.4, 3.6): bracket(B, (s*3.55, z), (s*5.3, z), BX, 1.3, .07)
        for x, z, X, Z in ((1.2, 9.2, 1.2, 10.5), (2.6, 8.7, 3.3, 9.7)): bracket(B, (s*x, z), (s*X, Z), BX, 1.1, .07)
        B.lathe([(.14, 0), (.14, .26), (.1, .3), (0, .32)], s*4.5, 22.95, 8.15, 'x' if s > 0 else '-x', 12, 'glass'); B.box(.12, .5, .8, s*4.56, 23.0, 7.9, .03, 'dark')          # her side light
    for s in (1, -1): w = [(s*3.74, 7.95), (s*3.74, 3.4)]; B.wall(w, BX, BR_+.02, .07); B.tube([(s*3.79, BX+.16, 7.9), (s*3.79, BX+.16, 3.5)], .03, 5, 'grey')                             # the trunk of her tower between her bridge and the house abaft it
    ab = mirror(ba[::-1]); B.prism(ab, BX, BR_-.02, 'grey', top=False); deck_plate(B, [(x*1.02, z) for x, z in ab], BR_+.02, .12, mat='grey')
    for s in (1, -1): B.push(T(s*3.72, 0, 1.6) @ RY(s*pi/2)); B.port(0, 23.8, .03, 'z+', .16); B.pop(); B.lathe([(.24, 0), (.24, .05), (.2, .07), (.2, .03), (0, .03)], s*3.3, BR_+.02, 1.7, 'y', 18, 'brass'); slit(B, s*3.81, 24.1, 2.6, s*pi/2, .4); bracket(B, (s*2.3, 1.6), (s*3.6, 1.6), BX, 1.4, .07)
    loop(B, -3.5, BR_+.05, 9.0, .62, .55)
    # the open bridge over it: a low breast round her front, its wings a man's height; the glasses and the compass at their stands
    q = mirror(OS[::-1]+OF[::-1][1:]); k = len(OS)-1; B.prism(q, OB-.1, OB-.08, 'grey', top=False); B.prism(q, OB+.04, OB+.05, 'lino', bottom=False); fr_ = mirror(OF[::-1]); B.wall(fr_, OB-.1, 25.85, .08); B.tube([(x, 25.85, z) for x, z in fr_], .08, 7, 'grey'); B.tube([(x, OB-.08, z) for x, z in q], .07, 6, 'grey')
    for s in (1, -1):
        w = side(OS[::-1], s); B.wall(w, OB-.1, 26.88, .08); B.tube([(x, 26.88, z) for x, z in w], .08, 7, 'grey'); B.tube([(s*3.35, 25.85, 8.15), (s*3.35, 26.88, 8.15)], .07, 6, 'grey'); windscreen(B, side([(3.25, 8.1), (2.65, 8.7), (1.9, 9.1), (1.1, 9.18)], s), 25.85)
        for i, t in ((1, .5), (2, .5), (3, .5)): a, b = OS[i], OS[i+1]; slit(B, s*lerp(a[0], b[0], t)*1.01, 26.35, lerp(a[1], b[1], t), s*math.atan2(-(b[1]-a[1]), b[0]-a[0]), .45)
        glasses(B, s*1.4, OB+.05, 8.6, s*.3); glasses(B, s*2.7, OB+.05, 7.9, s*.9); glasses(B, s*3.5, OB+.05, 6.2, s*1.6); stand_box(B, s*2.1, OB+.05, 8.5, s*.2, 1); voicepipes(B, s*.7, OB+.05, 9.0, 0, 3); stand_box(B, s*3.4, OB+.05, 4.4, s*pi/2, 0); signal12(B, s*3.5, OB+.05, 5.3, s*1.7)
        B.box(.5, .7, .4, s*2.7, OB+.4, 2.8, .04, 'grey')
    pelorus(B, 0, OB+.05, 8.6)
    # the tub at its head, a hooded port in its front, and her main director
    q = TF[::-1]; o = tub_(B, q, TP, 30.75, 'lino', .08, .08); B.wall([(-2.9, 2.15), (2.9, 2.15)][::-1], TP, 30.75, .07); B.tube([(-2.9, 30.75, 2.15), (2.9, 30.75, 2.15)], .07, 6, 'grey'); B.box(.34, .3, .12, -.9, 30.05, 9.07, .03, 'grey'); B.cube(.22, .14, .03, -.9, 30.05, 9.15, 'black'); B.box(.4, .05, .26, -.9, 30.24, 9.12, .015, 'grey')
    for s in (1, -1):
        for a, c in (((1.4, 7.3), (1.5, 8.8)), ((2.45, 6.0), (3.15, 6.2)), ((2.4, 4.4), (3.0, 4.2))): bracket(B, (s*a[0], a[1]), (s*c[0], c[1]), TP, .6, .06)
        glasses(B, s*2.5, TP+.15, 7.5, s*.9); glasses(B, s*2.7, TP+.15, 2.9, s*1.9); ready_box(B, s*2.75, TP+.15, 4.2, .8, .7, .4, s*pi/2)
    kdp(B, 0, TP+.15, 5.4, 0)
    # her signal yards, splayed out aft from her head, their struts; the bracket her aerials are brought to
    M = P('Foreyards'); out.append(M)
    for s in (1, -1):
        M.tube([(s*1.6, 27.9, 3.4), (s*3.0, 28.35, -.4), (s*4.3, 28.65, -4.0)], .085, 8, 'grey'); M.tube([(s*2.2, 28.9, 4.0), (s*3.1, 28.4, -.8)], .05, 7, 'grey'); M.tube([(s*2.2, 26.8, 3.8), (s*3.3, 28.4, -1.3)], .05, 7, 'grey'); M.rod((s*3.0, 28.35, -.4), (0, 28.35, -.4), .04, 6, 'grey')
        M.tube([(s*1.4, 30.3, 2.3), (s*1.95, 30.6, -4.3)], .06, 7, 'grey'); M.tube([(s*1.4, 29.5, 2.4), (s*1.85, 30.5, -2.6)], .04, 6, 'grey'); [M.lathe([(.05, -.25), (.07, -.15), (.05, -.03)], s*lerp(3.1, 4.27, t), lerp(28.38, 28.64, t), lerp(-.8, -3.9, t), 'y', 8, 'dark') for t in (.1, .4, .7, 1.0)]
        for t in (.1, .4, .7, 1.0): a = (s*lerp(3.1, 4.27, t), lerp(28.15, 28.4, t), lerp(-.8, -3.9, t)); M.rod(a, (s*lerp(4.6, 5.6, t), RD-2.7, lerp(-1.0, -3.0, t)), .009, 3, 'rail')
    M.rod((-1.95, 30.6, -4.3), (1.95, 30.6, -4.3), .05, 6, 'grey')


# ---- her funnels ----------------------------------------------------------------------------------------------------------------------------------
def stack(A, z0, z1, r, yb, yt, pipes, n=64):
    """A round stack leaning a little aft: rings, pipes and rungs up it, a black flared brim at its head, a lip over that and the wires of its grid."""
    c = lambda y: lerp(z0, z1, (y-yb)/(yt-yb)); ring = lambda y, R: [(R*math.sin(a), y, c(y)+R*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
    A.loft([ring(yb, r+.18), ring(yb+.25, r+.18), ring(yb+.3, r)]+[ring(lerp(yb+.3, yt-1.5, k/5), r) for k in range(1, 6)], 'grey', caps=False); A.loft([ring(yt-1.5, r), ring(yt-.25, r)], 'dark', caps=False)
    A.loft([ring(yt-.28, r), ring(yt-.12, r+.5), ring(yt+.02, r+.6), ring(yt+.16, r+.5), ring(yt+.3, r+.12), ring(yt+.75, r-.18), ring(yt+.85, r-.22), ring(yt+.85, r-.36), ring(yt-.2, r-.45), ring(yt-1.6, r-.5), ring(yt-1.6, .05)], 'black', caps=False); A.tube(ring(yt+.02, r+.6), .06, 6, 'black', closed=True)
    top = (0, yt+1.15, c(yt)); e = ring(yt+.85, r-.28)
    for i in range(0, n, 4): A.tube([e[i], tuple(lerp(u, v, .45) for u, v in zip(e[i], (top[0], top[1]+.12, top[2]))), top], .035, 5, 'black')
    for k in (.35, .68): A.tube([(lerp(a, top[0], k), lerp(b, top[1], k)+.1*math.sin(pi*k), lerp(q, top[2], k)) for a, b, q in e], .028, 4, 'black', closed=True)
    for y in [lerp(yb, yt-1.4, k/4) for k in (1, 2, 3)]: A.tube(ring(y, r+.01), .03, 5, 'grey', closed=True)
    rr = ring(yt-1.05, r+.28); A.tube(rr, .026, 5, 'rail', closed=True); A.tube(ring(yt-.75, r+.28), .02, 4, 'rail', closed=True); [A.rod(ring(yt-1.05, r)[i], ring(yt-.72, r+.28)[i], .02, 4, 'rail') for i in range(0, n, 6)]
    for a, R, t in pipes:
        p = [((r+R+.05)*math.sin(a), y, c(y)+(r+R+.05)*math.cos(a)) for y in (yb+.1, lerp(yb, yt, .5), lerp(yb, yt, t))]; p.append((p[-1][0]*1.05, p[-1][1]+.35, c(yt)+(p[-1][2]-c(yt))*1.05)); A.tube(p, R, 10, 'grey'); A.tube([(p[-1][0], p[-1][1]-.02, p[-1][2]), (p[-1][0], p[-1][1]+.5, p[-1][2])], R*.9, 10, 'dark'); [A.box(R*2+.12, .07, R*2+.12, (r+R)*math.sin(a), lerp(yb, yt, q), c(lerp(yb, yt, q))+(r+R)*math.cos(a), .01, 'grey', RY(a)) for q in (.15, .4, .65, .85) if q < t]
    for s in (1, -1):
        for k in range(int((yt-yb-1.6)/.36)): y = yb+.5+.36*k; q = lambda d, e_: ((r+e_)*math.sin(s*2.1+d), y, c(y)+(r+e_)*math.cos(s*2.1+d)); w = .2/r; A.tube([q(-w, -.02), q(-w, .13), q(w, .13), q(w, -.02)], .017, 4, 'rail')
    return c


def funnels(out):
    A = P('Funnels'); out.append(A); A.crease = 36; rng = random.Random(5)
    c = stack(A, FZ+.25, FZ-.35, 3.85, TK-.02, 22.35, [(.5, .13, .94), (.72, .1, .9), (-.5, .13, .94), (-.72, .1, .9), (1.5, .12, .9), (-1.5, .12, .9), (2.5, .1, .8), (-2.5, .1, .8), (pi, .14, .92)])
    # the trunk under it: a block with its corners cut off, its walls leaning in, vents and doors in them
    K = Taper([(4.2, -3.6), (6.2, -4.8), (6.3, -9.0), (6.3, -14.6), (4.9, -16.2)], BD-.3, [(3.6, -5.6), (4.7, -6.6), (4.75, -9.0), (4.75, -13.8), (3.6, -15.4)], TK); K.draw(A, seams=(12.9,)); o = mirror(K.o(TK)); deck_plate(A, [(x*1.02, z) for x, z in o], TK+.02, .1, mat='grey')
    for s in (1, -1):
        hang(A, K.at(1, .3, BD+.1, s), lambda: A.door(0, 0, .04, 'z+', .68, 1.6))
        for i, t, y in ((1, .7, 12.0), (2, .3, 12.0), (2, .75, 12.0)): hang(A, K.at(i, t, y, s) @ RX(-.3), lambda: (A.box(1.3, 1.5, .1, 0, 0, .05, .03, 'grey'), [A.cube(1.1, .05, .1, 0, -.6+.17*k, .12, 'dark') for k in range(8)]))
        for x, z, r, h in ((4.2, -14.8, .34, .8), (4.1, -7.0, .34, .8)): fungo(A, s*x, TK, z, r, h)
        x, y, z = 3.85*math.sin(s*2.2), 19.2, FZ-.1+3.85*math.cos(2.2); o = [(x+s*a, z+b) for a, b in ((-.3, .3), (1.25, .5), (1.4, -.9), (-.2, -1.3))]; A.prism(o, y-.08, y, 'grey'); lines_on(A, o[1:3], y, h=.8, wires=2, every=.9); A.lathe([(.16, 0), (.16, .7), (.1, .8), (.24, 1.0), (.24, 1.2), (0, 1.25)], x+s*.7, y, z-.2, 'y', 14, 'brass'); A.beam((x-s*.1, y-.9, z-.2), (x+s*1.1, y-.1, z-.2), .07, .12, 'grey')
        A.tube([(s*3.6, TK, FZ+1.8), (s*3.7, TK+.5, FZ+2.1), (s*4.4, 12.6, FZ+3.8), (s*5.2, BD, FZ+4.2)], .08, 8, 'grey')
    stack(A, AZ+.4, AZ-.05, 2.6, AW-.1, 22.1, [(.9, .11, .92), (-.9, .11, .92), (1.9, .1, .9), (-1.9, .1, .9), (2.7, .12, .94), (-2.7, .12, .94), (pi, .1, .86)], 52)
    A.prism(mirror([(3.1, -44.6), (3.3, -41), (3.2, -37.4)]), GL-.1, AW, 'grey')


# ---- her waist: the boat deck, the boats, the drums of her light directors, her cranes ------------------------------------------------------------------------
HM = [(5.6, -39.0), (5.9, -34.0), (6.3, -30.0), (6.5, -22.0), (6.9, -14.0), (7.2, -8.5), (7.2, -2.0), (6.7, .6)]
OM = [(5.9, -39.4), (6.4, -34.2), (7.4, -32.6), (8.0, -30.6), (7.4, -28.4), (6.7, -27.6), (6.9, -22.6), (8.4, -14.6), (9.4, -14.0), (10.4, -12.6), (10.4, -11.0), (9.6, -9.8), (8.5, -9.2), (8.3, -2.2), (7.3, .2)]
def waist(out):
    A = P('Waist'); out.append(A); rng = random.Random(9); foot = lambda x, z: U(x, z); storey(A, HM, 5.0, BD-.12, {1: (.5,), 3: (.3, .8), 5: (.5,), 6: (.4,)}, 9.1, rng, 1.7, .02, foot=foot); deck_plate(A, mirror(OM), BD, .14, mat='lino'); lip(A, mirror(OM), BD-.05, .1); W = P('Lifelines'); out.append(W)
    for s in (1, -1):
        pipe_rail(W, side([(8.35, -14.7), (9.3, -14.1)], s), BD, every=1.3); pipe_rail(W, side([(8.45, -9.0), (8.25, -2.3), (7.25, .05)], s), BD, every=1.4); pipe_rail(W, side([(6.8, -22.6), (7.9, -16.8)], s), BD, every=1.5)
        for z, a, b in ((-3.6, 7.2, 8.1), (-7.6, 7.2, 8.2), (-16.4, 6.8, 7.7), (-20.4, 6.55, 7.0), (-30.6, 6.25, 7.7)): bracket(A, (s*a, z), (s*b, z), BD-.12, 1.3, .06)
        # the drum director on its column
        x, z = 9.1, -11.8; b = U(x, z)-.1; round_(A, s*x, z, [(1.75, b), (1.75, b+.18), (1.42, b+.28), (1.42, BD-.3), (1.75, BD-.1)], 44, beads=((1.43, 8.4),)); round_(A, s*x, z, [(1.42, BD), (1.42, BD+.35), (1.9, BD+.55), (1.95, BD+.66), (0, BD+.66)], 44); drum(A, s*x, BD+.66, z, s*.5); A.tube([(s*x+1.9*math.sin(a), BD+1.3, z+1.9*math.cos(a)) for a in [2*pi*i/36 for i in range(36)]], .02, 4, 'rail', closed=True); [A.rod((s*x+1.9*math.sin(a), BD+.6, z+1.9*math.cos(a)), (s*x+1.9*math.sin(a), BD+1.3, z+1.9*math.cos(a)), .018, 4, 'rail') for a in [2*pi*i/10 for i in range(10)]]
        A.push(T(s*x, 0, z) @ RY(s*.9)); A.door(0, b+.32, 1.42, 'z+', .6, 1.5); A.pop(); A.push(T(s*x, 0, z) @ RY(s*2.2)); A.rungs(0, b+.4, BD-.3, 1.42, 'z+', .36, .33, .11); A.pop()
        A.stairs((s*9.0, U(9, -4.6), -4.4), (s*8.0, BD, -7.0), .72); A.stairs((s*5.2, BD, -.9), (s*5.2, RD, .9), .7)
        for x, z, r, h in ((5.6, -17.8, .36, .85), (7.4, -4.2, .36, .85), (3.4, -2.6, .36, .85), (5.2, -36.8, .34, .8)): fungo(A, s*x, BD, z, r, h)
        hosereel(A, s*6.9, BD, -17.2, s*pi/2, .38, .6); A.locker(s*7.4, BD, -9.2, 1.1, .8, .5, s*pi/2, 'grey'); hatch(A, s*4.9, BD, -26.8, 1.0, 1.4); cable_drum(A, s*3.6, BD, -28.9, s*.2, .6, 1.0); raft_flat(A, s*2.3, BD+.25, -28.0, 1.4, 2.4, .16)
        # her crane: a lattice post on a round foot, the jib laid down forward along the boats, its stays
        C = P('Crane_'+('P' if s > 0 else 'S')); out.append(C); x, z = 6.4, -30.7; y0, y1 = BD, 20.6; C.lathe([(1.5, 0), (1.5, .16), (1.25, .26), (1.15, .9), (1.3, 1.0), (1.3, 1.16), (0, 1.16)], s*x, y0, z, 'y', 40, 'grey')
        h = lambda y: lerp(.85, .32, (y-y0-1.1)/(y1-y0-1.1)); K4 = ((1, 1), (1, -1), (-1, -1), (-1, 1)); [C.rod((s*x+a*h(y0+1.1), y0+1.1, z+b*h(y0+1.1)), (s*x+a*h(y1), y1, z+b*h(y1)), .07, 6, 'grey') for a, b in K4]; m = 8; Y = [lerp(y0+1.1, y1, (i/m)**.92) for i in range(m+1)]
        for a, b in zip(Y, Y[1:]):
            C.tube([(s*x+u*h(b), b, z+v*h(b)) for u, v in K4], .035, 5, 'grey', closed=True)
            for (u, v), (p, q) in zip(K4, K4[1:]+K4[:1]): C.rod((s*x+u*h(a), a, z+v*h(a)), (s*x+p*h(b), b, z+q*h(b)), .03, 4, 'grey'); C.rod((s*x+p*h(a), a, z+q*h(a)), (s*x+u*h(b), b, z+v*h(b)), .03, 4, 'grey')
        C.box(.9, .24, .9, s*x, y1+.1, z, .04, 'grey'); [C.lathe([(.34, -.06), (.34, .06), (0, .07)], s*x+q*.22, y1+.45, z, 'x', 18, 'dark') for q in (-1, 1)]; [C.beam((s*x+q*.4, y1+.2, z), (s*x+q*.4, y1+.6, z), .06, .4, 'grey') for q in (-1, 1)]; C.box(1.3, .9, 1.1, s*x, y0+1.65, z-1.3, .06, 'grey'); C.lathe([(.4, -.5), (.4, .5), (0, .5)], s*x, y0+2.3, z-1.2, 'x', 20, 'dark')
        a, b = Vector((s*x, y0+2.5, z+.9)), Vector((s*4.9, 15.9, -15.4)); d = (b-a); u = Vector((1, 0, 0)); v = Vector((0, 1, 0)); w = lambda t: .42*(1-.72*abs(2*t-.9)**2.2 if t > .1 else .55+t*3); N = 13; G = [[a+d*(i/N)+u*p*w(i/N)+v*q*w(i/N) for p, q in ((1, 1), (1, -1), (-1, -1), (-1, 1))] for i in range(N+1)]
        for k in range(4): C.tube([g[k] for g in G], .05, 5, 'grey')
        for i in range(N): [C.rod(G[i][k], G[i+1][(k+1) % 4], .026, 4, 'grey') for k in range(4)]; C.tube(G[i+1], .024, 4, 'grey', closed=True)
        C.lathe([(.22, -.12), (.22, .12), (0, .13)], *b, 'x', 16, 'dark'); C.rod(b, (b.x, b.y-1.1, b.z), .02, 4, 'rail'); C.tube([(b.x, b.y-1.1, b.z), (b.x, b.y-1.4, b.z+.12), (b.x, b.y-1.55, b.z-.05), (b.x, b.y-1.4, b.z-.16)], .04, 6, 'dark'); [C.rod((s*x+q*.2, y1+.75, z), (b.x+q*.1, b.y+.2, b.z), .016, 4, 'rail') for q in (-1, 1)]; C.beam((s*5.1, BD, -17.6), (s*5.1, lerp(a.y, b.y, .84)-.45, -17.6), .12, .12, 'grey'); C.beam((s*4.5, lerp(a.y, b.y, .84)-.45, -17.6), (s*5.7, lerp(a.y, b.y, .84)-.45, -17.6), .14, .12, 'grey')
        # her boats: a motor yacht at the edge of the deck, a launch inboard of her, cutters under them on the deck below
        B = P('Boats_'+('P' if s > 0 else 'S')); out.append(B); yacht(B, s*6.55, BD+.95, -18.4+0.0, 13.6, s); cradle(B, s*6.55, BD, -18.4, 9.0, 1.0); cradle(B, s*2.9, BD, -22.0, 7.4, .55); us.launch(B, s*2.9, BD+.45, -22.0, 10.8, 3.0, 1.6, cover=False, cabin=False)
        b = U(10.2, -18.4); cradle(B, s*10.0, b, -18.6, 6.4, .9); B.whaleboat(s*10.0, b+.85, -18.6, 8.6, 2.3, 1.1, cover=False)


def yacht(p, x, y, z, L_, s):
    """Her captain's motor boat: a flared bow, a red cabin top in two steps, scuttles along her, a well aft."""
    n, m = 22, 7; B = 3.1; H = 1.75
    def at(t, u): a = B/2*(1-max(0, t)**2.6)*(1-.16*max(0, -t)**2); sh_ = H*(1+.34*max(0, t)**2); return max(.02, a*math.sin(pi/2*min(1, 1.1*u))**(.55+.7*max(0, t))) if u else .03, lerp(.5*max(0, t)**4, sh_, u**1.2), t*L_/2-.1*L_*(1-u)*max(0, t)**3
    T_ = [-1+2*i/n for i in range(n+1)]; w = m+1
    with p.at(T(x, y, z)):
        for q in (1, -1): V = [(q*a, b, c) for t in T_ for a, b, c in [at(t, j/m) for j in range(m+1)]]; f = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n) for j in range(m)]; lo = [g for g in f if g[0] % w < 3]; hi = [g for g in f if g[0] % w >= 3]; [p.add(V, g if q < 0 else [h[::-1] for h in g], k) for g, k in ((lo, 'red'), (hi, 'grey'))]
        V = [(q*at(-1, j/m)[0], at(-1, j/m)[1], at(-1, j/m)[2]) for q in (1, -1) for j in range(m+1)]; p.add(V, [(j, j+1, w+j+1, w+j) for j in range(m)], 'grey'); V = [(q*(at(t, 1)[0]-.03), at(t, 1)[1]-.1, at(t, 1)[2]) for t in T_ for q in (1, -1)]; p.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(n)], 'wood'); [p.tube([(q*at(t, 1)[0], *at(t, 1)[1:]) for t in T_], .06, 6, 'wood') for q in (1, -1)]
        o = lambda k, z0, z1: [(k*.8, z0), (k, z0+.6), (k, z1-1.4), (k*.55, z1-.2), (-k*.55, z1-.2), (-k, z1-1.4), (-k, z0+.6), (-k*.8, z0)]
        p.prism(o(1.12, -3.6, 3.6), H-.15, H+.62, 'grey', top=False, bottom=False); p.prism(o(1.2, -3.7, 3.7), H+.62, H+.72, 'red'); p.prism(o(.95, -2.6, 1.6), H+.7, H+1.4, 'grey', top=False, bottom=False); p.prism(o(1.06, -2.8, 1.75), H+1.4, H+1.5, 'red')
        for q in (1, -1): [p.port(q*1.12, H+.25, z_, 'x+' if q > 0 else 'x-', .11) for z_ in (-2.6, -1.6, -.6, .4, 1.4)]; [p.cube(.03, .4, .7, q*.96, H+1.08, z_, 'glass') for z_ in (-1.5, -.6)]; p.tube([(q*(at(t, 1)[0]-.1), at(t, 1)[1]+.5, at(t, 1)[2]) for t in (.55, .7, .85, .97)], .02, 5, 'rail'); p.box(.5, .3, .9, q*.6, H+.05, -5.0, .04, 'wood')
        p.cube(1.0, .4, .03, 0, H+1.08, 1.42, 'glass'); p.lathe([(.09, 0), (.07, 1.5), (0, 1.55)], 0, H+1.5, -.8, 'y', 8, 'wood'); p.lathe([(.2, 0), (.2, .5), (0, .52)], 0, H+1.5, -1.8, 'y', 14, 'red'); p.beam((0, .25, -L_/2-.05), (0, H*.8, -L_/2-.1), .06, .5, 'wood')


# ---- her after tower, her mainmast ------------------------------------------------------------------------------------------------------------------
HA = [(3.0, -64.0+1.4), (4.6, -61.2), (5.5, -58.4), (5.7, -55.0), (5.0, -52.4), (3.4, -50.2), (3.4, -45.4), (4.0, -43.0), (4.0, -38.0), (5.0, -36.0), (5.2, -31.4), (4.0, -30.0)]
GA = [(1.6, -64.6), (3.3, -64.0), (5.2, -62.0), (6.2, -59.2), (6.5, -56.0), (6.1, -53.0), (4.9, -50.8), (3.9, -49.9)]
AT = [(1.7, -31.9), (2.5, -32.7), (2.7, -34.4), (2.6, -37.6), (1.8, -38.4)]
def after_tower(out):
    B = P('After_House'); out.append(B); rng = random.Random(14); foot = lambda x, z: U(x, z); storey(B, HA, 5.0, GL-.12, {1: (.5,), 3: (.3,), 5: (.5,), 8: (.5,), 10: (.5,)}, 11.4, rng, 1.7, .02, foot=foot); deck_plate(B, mirror(GA), GL, .16, mat='lino'); lip(B, mirror(GA), GL-.05, .13)
    for s in (1, -1):
        for v in (8.2, 9.8):
            for a, b in ((HA[1], HA[2]), (HA[2], HA[3])): x, z, w = wallspot(a, b, .35); B.push(T(s*x, v, z) @ RY(s*w)); B.port(0, 0, 0, 'z+', .2); B.lathe([(.26, 0), (.26, .04), (.23, .05)], ax='z', seg=16, mat='brass'); B.pop()
        pipe_rail(B, side(GA, s), GL, every=1.5)
        for a, b in (((4.4, -61.3), (5.1, -61.9)), ((5.5, -58.0), (6.2, -58.4)), ((5.6, -55.0), (6.4, -55.2)), ((2.8, -62.5), (3.2, -63.7))): bracket(B, (s*a[0], a[1]), (s*b[0], b[1]), GL-.14, 1.1, .07)
        # the block on her side that carries her square after director, the walk from it to the tower
        x, z = 5.15, -40.9; b = U(x, z); round_(B, s*x, z, [(1.5, b-.1), (1.5, b+.15), (1.3, b+.25), (1.3, GL+.6), (1.75, GL+1.0), (1.75, 14.2), (0, 14.2)], 40, beads=((1.31, 9.0), (1.31, 11.2))); boxed(B, s*x, 14.2, z, s*pi)
        B.beam((s*3.2, AW-.14, -40.9), (s*4.0, AW-.14, -40.9), 1.0, .14, 'grey')
        drum(B, s*3.7, GL, -60.2, pi-s*.3, 1.1) if s > 0 else None
        for x, z, r, h in ((5.4, -57.6, .34, .8), (4.6, -52.4, .34, .8)): fungo(B, s*x, GL, z, r, h)
        B.rungs(s*3.42, U(3.4, -47)+.3, GL-.1, -46.0, 'x+' if s > 0 else 'x-', .38, .33, .12)
        hosereel(B, s*4.7, GL, -59.0, s*.6, .36, .55); B.locker(s*3.0, GL, -62.6, 1.2, .8, .5, s*.5, 'grey')
    drum(B, -3.7, GL, -60.2, pi+.3, 1.1)
    # the drum her after main director stands on, its platform
    storey(B, [(2.6, -50.4), (2.7, -46.0), (2.6, -44.0)], GL-.02, 15.0, {0: (.5,)}, None, rng, 1.5, .03); round_(B, 0, DZ, [(2.6, GL), (2.6, GL+.1), (2.5, GL+.15), (2.5, 15.1), (3.3, 15.34), (3.34, 15.5), (0, 15.5)], 60, beads=((2.51, 14.2),)); B.lathe([(3.24, 15.51), (0, 15.51)], 0, 0, DZ, 'y', 60, 'lino'); lip(B, [(3.3*math.sin(a), DZ+3.3*math.cos(a)) for a in [2*pi*i/48 for i in range(48)]], 15.46, .08); pipe_rail(B, [(3.2*math.sin(a), DZ+3.2*math.cos(a)) for a in [2*pi*i/24 for i in range(25)]], 15.5, every=1.3); kdp(B, 0, 15.5, DZ, pi)
    hatch(B, 0, 15.0, -47.6, 1.1, 1.5); [fungo(B, q*1.9, 15.0, -45.6, .34, .7) for q in (1, -1)]; [pipe_rail(B, [(q*2.55, -50.0), (q*2.65, -44.2)], 15.0, every=1.4) for q in (1, -1)]
    for s in (1, -1): B.push(T(0, 0, DZ) @ RY(s*1.6)); B.door(0, GL+.12, 2.5, 'z+', .62, 1.5); B.pop(); B.push(T(0, 0, DZ) @ RY(s*2.4)); B.port(0, 14.4, 2.5, 'z+', .18); B.pop(); B.push(T(0, 0, DZ) @ RY(s*.8)); B.rungs(0, GL+.2, 15.3, 2.5, 'z+', .36, .33, .11); B.pop()
    # the tower before her after funnel, on its red walk
    A = P('After_Tower'); out.append(A); A.crease = 30; wk = [(3.3, -38.6), (4.6, -37.0), (5.4, -35.6), (5.5, -31.6), (4.2, -29.8), (2.0, -29.4)]; storey(A, [(3.0, -38.2), (4.3, -36.4), (4.5, -32.0), (3.4, -30.6)], GL-.14, AW-.14, {}, None, rng, 1.6, .02); deck_plate(A, mirror(wk), AW, .14, mat='lino'); lip(A, mirror(wk), AW-.05, .1)
    o = AT[::-1]; A.prism(mirror(o), AW-.02, 19.9, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x*1.06, z+(.08 if z > -33 else 0)) for x, z in o]), 20.05, .14, mat='lino'); lip(A, mirror([(x*1.06, z+(.08 if z > -33 else 0)) for x, z in o]), 20.0, .07)
    top = [(1.6, -36.4), (1.75, -34.4), (1.3, -33.0), (.8, -32.7)]; A.prism(mirror(top), 20.05, 21.85, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x*1.05, z) for x, z in top]), 21.95, .1, mat='lino'); A.lathe([(.55, 0), (.55, .1), (.42, .2), (.42, .9), (.52, 1.0), (.52, 1.35), (.3, 1.6), (0, 1.66)], .55, 21.95, -35.2, 'y', 20, 'grey')
    for s in (1, -1):
        pipe_rail(A, side(wk, s), AW, every=1.5); pipe_rail(A, side([(1.95, -38.3), (2.75, -37.6), (2.85, -34.4), (2.65, -32.6), (1.8, -31.8)], s), 20.05, every=1.2)
        for i, t, y in ((1, .5, 15.9), (1, .5, 18.0), (2, .5, 17.0)): x, z, w = wallspot(o[i], o[i+1], t); A.push(T(s*x, y, z) @ RY(s*w)); A.port(0, 0, 0, 'z+', .2); A.lathe([(.26, 0), (.26, .04), (.23, .05)], ax='z', seg=16, mat='brass'); A.pop()
        x, z, w = wallspot(o[1], o[2], .8); A.push(T(s*x, AW+.1, z) @ RY(s*w)); A.door(0, 0, 0, 'z+', .66, 1.6); A.pop(); A.port(s*1.72, 21.1, -34.9, 'x+' if s > 0 else 'x-', .16); slit(A, s*1.52, 21.2, -33.7, s*1.2, .5)
        # the platforms her lamps stand on, out on either side of it
        q = [(2.6, -36.6), (4.6, -36.2), (5.0, -35.2), (4.8, -33.8), (3.6, -33.0), (2.4, -32.8)]; f = side(q, s); deck_plate(A, f, 17.9, .12, mat='lino'); lip(A, f, 17.86, .07); pipe_rail(A, f, 17.9, every=1.1); [bracket(A, (s*2.65, z_), (s*4.6, z_), 17.78, 1.2, .06) for z_ in (-35.8, -34.2)]; A.rungs(s*2.68, AW+.2, 17.8, -36.9, 'x+' if s > 0 else 'x-', .36, .33, .11); A.rungs(s*2.68, 18.0, 20.0, -35.0, 'x+' if s > 0 else 'x-', .36, .33, .11)
        glasses(A, s*3.3, 17.9, -33.5, s*.9); glasses(A, s*2.3, 20.05, -36.9, s*1.8)
    # the half-round gallery across its front
    g = [(2.45*math.sin(a), -32.4+1.9*math.cos(a)) for a in [lerp(-pi/2, pi/2, i/16) for i in range(17)]][::-1]; deck_plate(A, g, 17.9, .12, mat='lino'); lip(A, g, 17.86, .07); pipe_rail(A, g, 17.9, every=1.1); [bracket(A, (x*.66, -31.95), (x, z_), 17.78, 1.0, .06) for x, z_ in ((-1.5, -31.0), (0, -30.6), (1.5, -31.0))]
    # her mainmast: a pole up out of the tower and two legs raked aft, a round top where they meet, the topmast with its yards
    M = P('Mainmast'); out.append(M); z = MZ; hd = 27.0; M.tube([(0, 19.8, z), (0, hd+.2, z)], .36, 18, 'grey')
    for s in (1, -1):
        b = Vector((s*.35, hd, z-.5)); a = Vector((s*3.35, AW, -39.9)); M.tube([a, b], .29, 16, 'grey'); M.lathe([(.55, 0), (.55, .1), (.34, .3)], *a, 'y', 20, 'grey');
        for t in (.62, .8): c = a+(b-a)*t; M.rod(c, (0, c.y, z), .07, 7, 'grey')
        n = 26
        for k in range(1, n): c = a+(b-a)*(k/n); M.tube([(c.x-.17, c.y, c.z-.26), (c.x-.17, c.y+.03, c.z-.42), (c.x+.17, c.y+.03, c.z-.42), (c.x+.17, c.y, c.z-.26)], .016, 4, 'rail')
    M.lathe([(.4, hd-.5), (.62, hd-.2), (1.75, hd-.02), (1.8, hd+.1), (0, hd+.1)], 0, 0, z, 'y', 34, 'grey'); M.lathe([(1.72, hd+.11), (0, hd+.11)], 0, 0, z, 'y', 34, 'lino'); pipe_rail(M, [(1.7*math.sin(a), z+1.7*math.cos(a)) for a in [2*pi*i/16 for i in range(17)]], hd+.1, h=.9, every=.9)
    pole(M, (0, hd, z), (0, 43.3, z+.5), lambda y: lerp(.27, .07, (y-hd)/16.3)); M.rungs(0, hd+.3, 36.5, z-.22, 'z-', .32, .33, .1); M.lathe([(.16, 43.1), (.16, 43.2), (0, 43.25)], 0, 0, z+.5, 'y', 12, 'grey')
    for y, h in ((28.3, 4.5), (37.1, 4.1)): yard_on(M, y, z+.5*(y-hd)/16.3, h, .075); [M.rod((s*.15, y-1.2, z), (s*h*.55, y-.05, z+.2), .03, 5, 'grey') for s in (1, -1)]; [M.rod((s*.05, y+2.5, z+.4), (s*h*.97, y+.05, z+.3), .014, 4, 'rail') for s in (1, -1)]
    M.tube([(0, 29.4, z-.15), (0, 31.6, z-3.4)], .07, 8, 'grey'); M.rod((0, 33.6, z-.1), (0, 31.6, z-3.35), .016, 4, 'rail'); M.box(.5, .5, .5, .0, 29.3, z+.45, .05, 'grey'); [M.lathe([(.1, 0), (.1, .16), (0, .2)], 0, y, z+.35, 'z', 12, 'glass') for y in (32.0, 34.4)]
    for s in (1, -1): [M.rod((s*4.4*t, 28.25, z+.1), (s*(2.0+1.6*t), 20.1 if t < .5 else 17.9, -33.6-1.4*t), .009, 3, 'rail') for t in (.4, .55, .7, .85, .98)]


# ---- the long house abaft C turret, her quarterdeck, her catapult's turntable -----------------------------------------------------------------------------------
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A); rng = random.Random(2); o = [(6.9, -94.5), (6.9, -86.6), (8.3, -86.2), (8.3, -83.4), (6.3, -83.1), (6.0, -81.4), (1.6, -81.2)]; h = 7.72
    A.prism(mirror(o), lambda x, z: (Q(x, z) if z < ZB else U(x, z))-.3, h, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.03, z) for x, z in o]), h+.05, .1, mat='grey');
    for x in (-6.9, -2.3, 2.3, 6.9): A.beam((x*.995, Q(x, -94.5), -94.52), (x*.995, h-.05, -94.52), .14, .06, 'grey')
    for z in (-84.4, -88.0, -91.4): A.box(13.5, .03, .2, 0, h+.07, z, .008, 'grey')
    for s in (1, -1):
        A.push(T(s*4.6, 0, -94.53)); A.door(0, Q(4.6, -94.6)+.15, 0, 'z-', .74, 1.75); A.pop(); A.box(3.4, 3.1, .08, 0, Q(0, -94.6)+1.75, -94.53, .03, 'grey') if s > 0 else None
        for z, x in ((-89.6, 6.9), (-93.0, 6.9)): A.port(s*x, 6.9, z, 'x+' if s > 0 else 'x-', .15)
        for x, z in ((3.0, -83.4), (4.8, -89.8)): fungo(A, s*x, h+.05, z, .32, .6)
        A.lathe([(.42, -.9), (.42, .9), (0, .92)], s*7.6, U(7.5, -88.2)+.55, -88.4, 'z', 18, 'grey'); [A.lathe([(.5, 0), (.5, 1.1), (.56, 1.15), (.56, 1.3), (0, 1.34)], s*x, FC(ZB)+.2, z, 'y', 22, 'grey') for x, z in ((9.1, -88.0), (9.9, -90.6))]; hatch(A, s*11.6, FC(ZB)+.2, -87.6, 1.1, 1.5)
        # the long screens stowed on her rail abreast C turret
        z0, z1 = -71.6, -81.6; x = lambda z: ME(z)-.3; A.beam((s*x(z0), U(x(z0), z0)+.75, z0), (s*x(z1), U(x(z1), z1)+.75, z1), .1, .9, 'grey'); [A.box(.3, 1.5, .8, s*x(z), U(x(z), z)+.75, z, .03, 'dark') for z in (z0, z1)]; [A.beam((s*(x(z)+.02), U(15, z)+.35, z), (s*(x(z)+.02), U(15, z)+1.2, z), .16, .05, 'dark') for z in [lerp(z0-.7, z1+.7, i/22) for i in range(23)]]
        for x, z, w, l in ((9.7, -96.4, 1.1, 1.5), (3.2, -106.3, .9, 1.2), (2.3, -110.7, .9, 1.2), (6.4, -101.0, 1.1, 1.5), (5.7, -106.0, .9, 1.2), (5.4, -112.4, 1.0, 1.4), (1.1, -128.3, .7, .9)): hatch(A, s*x, Q(x, z), z, w, l)
        for x, z in ((1.0, -94.9+-2.4), (2.9, -102.3), (.8, -108.4), (8.2, -104.4), (7.3, -114.2)): A.lathe([(.34, 0), (.34, .12), (.26, .2), (0, .22)], s*x, Q(x, z), z, 'y', 16, 'grey')
        x, z = s*2.2, -105.1; A.lathe([(a*1.05, b*1.05) for a, b in ((.85, 0), (.85, .1), (.66, .2), (.5, .5), (.56, .95), (.74, 1.1), (.74, 1.3), (.5, 1.42), (0, 1.46))], x, Q(2.2, z), z, 'y', 28, 'grey')
        A.tube([(s*1.9, Q(2, -97)+.07, -94.6), (s*1.9, Q(2, -97)+.07, -98.2), (s*2.2, Q(2, -100)+.07, -100.0), (s*2.2, Q(2, -103)+.07, -104.0)], .07, 6, 'grey')
    K_.lines(A, fr(ZB-3.0), fr(-131.5), 1.8); lines_on(A, [(x*1.0, -134.1+.14*abs(x)**1.5) for x in (-3.0, -2.0, -1.0, 0, 1.0, 2.0, 3.0)], lambda x, z: Q(x, z), every=1.2)
    for s in (1, -1):
        for z in (-95.8, -109.6, -126.8): x = ME(z)-1.5 if z > -120 else ME(z)-1.3; a = math.atan2(ME(z-.5)-ME(z+.5), 1); bitt(A, s*x, Q(x, z), z, -s*a, .24, .85, 1.15)
        for z in (-113.0, -130.2): x = ME(z)-.3; a = math.atan2(ME(z-.5)-ME(z+.5), 1); chock(A, s*x, Q(x, z), z, -s*a, 1.5, .55)
    # her stern's crane, folded down along her port side: two long lattice arms end to end, the winch where they join
    C = P('Stern_Crane'); out.append(C); pts = [Vector((7.3, Q(7, -101)+.75, -101.4)), Vector((6.9, Q(7, -105)+.45, -105.0)), Vector((7.0, Q(7, -118)+1.15, -117.6)), Vector((6.5, Q(6.5, -124)+.45, -124.8))]
    def arm(a, b, w0, w1, N):
        d = (b-a).normalized(); u = d.cross(Vector((0, 1, 0))).normalized(); G = [[a+(b-a)*(i/N)+(u*p+Vector((0, q, 0)))*lerp(w0, w1, i/N) for p, q in ((1, 1), (1, -1), (-1, -1), (-1, 1))] for i in range(N+1)]; [C.tube([g[k] for g in G], .045, 5, 'grey') for k in range(4)]
        for i in range(N): [C.rod(G[i][k], G[i+1][(k+1) % 4], .024, 4, 'grey') for k in range(4)]; C.tube(G[i+1], .022, 4, 'grey', closed=True)
    arm(pts[0], pts[1], .1, .32, 4); arm(pts[1], pts[2], .32, .42, 12); arm(pts[2], pts[3], .42, .1, 7); x, y, z = pts[2]; C.lathe([(.75, -.45), (.75, .45), (.5, .5), (0, .52)], x-.9, Q(6, z)+.95, z+.3, 'x', 24, 'grey'); C.lathe([(1.0, 0), (1.0, .1), (.6, .2), (.5, .6), (0, .6)], x-.9, Q(6, z), z+.3, 'y', 26, 'grey'); [C.box(1.0, .5, .3, pts[1].x-.0, Q(7, z_)+.14, z_, .03, 'wood') for z_ in (-107.0, -113.0, -121.0)]; C.lathe([(.25, -.1), (.25, .1), (0, .12)], *pts[3], 'x', 16, 'dark')
    # the turntable and the seat of her catapult; its girder is the game's own, as it trains
    x, z = CX, CZ; b = Q(x, z); A.lathe([(2.75, b-.25), (2.75, b+.55), (2.6, b+.7), (0, b+.7)], x, 0, z, 'y', 60, 'grey'); A.bolts(36, 2.5, x, b+.7, z, r=.03); A.ring(2.77, .04, x, b+.1, z, 'y', 60, 5, 'grey')
    v = Q(0, -133.4); A.tube([(.2, v, -133.4), (.2, v+7.6, -137.6)], .08, 9, 'grey'); A.lathe([(.11, 0), (.11, .12), (0, .17)], .2, v+7.6, -137.6, 'y', 10, 'brass'); [A.rod((.2+q*.7, v, -132.4), (.2, v+2.4, -134.7), .035, 5, 'grey') for q in (-1, 1)]


CX, CZ = -1.0, -119.3


def rigging(out):
    w = P('Rigging'); out.append(w); z = MZ
    def wire(a, b, sag, r=.014, ins=(.04, .96)):
        A, B = Vector(a), Vector(b); n = 12; f = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([f(i/n) for i in range(n+1)], r, 4, 'rail')
        for t in ins: c = f(t); d = (B-A).normalized(); w.tube([c-d*.25, c+d*.25], .045, 6, 'dark')
    for i in range(6):
        u = (i/5*2-1); wire((u*1.9, 30.65, -4.2), (u*4.0, 37.05, z+.3), .5)                                   # her flat-topped aerial, from the head of her tower to the upper yard, and down over the spreader to C turret's roof
        wire((u*4.0, 37.05, z+.3), (u*4.1, 25.5, -51.6), .15); wire((u*4.1, 25.5, -51.6), (u*.25, 12.05, -74.6), .2, ins=(.05,))
    w.tube([(-4.3, 25.45, -51.6), (4.3, 25.45, -51.6)], .05, 7, 'grey'); wire((-4.0, 37.1, z+.3), (0, 39.6, z+.4), 0, ins=()); wire((4.0, 37.1, z+.3), (0, 39.6, z+.4), 0, ins=())
    for s in (1, -1):
        wire((s*3.3, 30.0, 8.2), (s*2.0, U(2, 29.6)+1.1, 29.6), .2); wire((s*2.2, 30.0, 9.2), (s*.3, 13.95, 41.0), .35); [w.rod((s*3.0, 22.0, -8.6+.5*k), (s*(5.4+.1*k), 15.3, 1.4-.4*k), .012, 4, 'rail') for k in range(4)]


PARTS = [underwater, on_side, forecastle, barbettes, gun_seats, fore_house, wheelhouse, planked, tower, funnels, waist, after_tower, quarterdeck, rigging]
