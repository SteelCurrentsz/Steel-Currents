# Sovetsky Soyuz (Remodeled)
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
Q37 = [(5.45, 11.3, 9.35, 0), (11.0, 10.55, 3.6, 0), (5.3, 12.75, -47.5, 2.9), (8.5, 7.95, -42.6, 2.9)]
KINDS = {**sv.KINDS, **sg_.KINDS}
SEATS = [('t406s', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S152): SEATS.append(('s152z', f'Six_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(S100): SEATS.append(('d100z', f'Hundred_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(Q37): SEATS.append(('q37r', f'Quad37_{s}{i+1}', sg*x, v, z, sg*a))
SHEET = {'main': ['t406s'], 'sec': ['s152z'], 'aa': [
    ('d100z', '100 mm B-54', 100, 4.0, 6000, 'dp', (-.14, 1.48), ['Her 100 mm B-54 twins on tall drums abreast her boat deck, two a side.'], 'dp'),
    ('q37r', '37 mm/67 46-K quad', 37, .4, 3500, 'aa2', (-.17, 1.48), ['Her eight quadruple 37 mm in their round houses: two a side abreast her tower, two a side by her after one.'])]}
FIT = dict(seed=23, dense=1.3, skip=('Bridge', 'Tower', 'Wheelhouse', 'Lookout_House', 'Deckhouse', 'Foreyards', 'After_Tower', 'Mainmast', 'Funnels'), bridges=())      # nothing on her bridge the pictures don't show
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
        cable_drum(F, s*10.9, U(10.9, 84.4), 84.6, s*.9, .6, .9); us.paravane(F, s*11.9, U(11.9, 88.5), 88.5, pi-s*.25)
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


# ---- her bridge, traced: soyuz_bridge.py -----------------------------------------------------------------------------------------------------------
import soyuz_after as sa_
import soyuz_bridge as sb_
sb_.U = sa_.U = U; funnels = sa_.funnels; fore_house, wheelhouse, planked, tower = sb_.fore_house, sb_.wheelhouse, sb_.planked, sb_.tower; W0, RD, WR, CR, DH, BX, BR_, TP = sb_.W0, sb_.RD, sb_.WR, sb_.CR, sb_.DH, sb_.BX, sb_.BR_, sb_.TP
hang = lambda A, M, f: (A.push(M), f(), A.pop())


# ---- her funnels ----------------------------------------------------------------------------------------------------------------------------------
# ---- her waist: the boat deck, the boats, the drums of her light directors, her cranes ------------------------------------------------------------------------
HM = [(7.0, -12.1), (7.0, -8.5), (6.4, -7.0), (6.4, -5.5), (4.6, -5.3)]                      # the house under her boat deck, and the deck: low before the second drum of her directors
OM = [(8.5, -12.0), (9.75, -9.6), (8.97, -9.3), (7.9, -9.87), (7.86, -7.9), (7.84, -6.1), (7.5, -5.4), (7.05, -5.2), (4.4, -4.85)]
AD = sa_.MD                                                                                # a storey higher abaft it, where her boats lie and her mast stands
HN = [(5.2, -39.0), (5.3, -34.0), (6.1, -30.0), (6.3, -22.0), (7.2, -17.0), (7.2, -11.9)]
ON = [(5.3, -39.4), (5.7, -36.6), (6.0, -34.8), (7.4, -32.6), (7.9, -30.6), (7.4, -28.4), (6.7, -27.6), (6.7, -21.9), (8.3, -20.5), (8.45, -18.7), (7.65, -17.3), (7.65, -15.0), (7.9, -14.0), (7.9, -11.9)]
def waist(out):
    A = P('Waist'); out.append(A); rng = random.Random(9); foot = lambda x, z: U(x, z); W = P('Lifelines'); out.append(W)
    storey(A, HM, 5.0, BD-.12, {1: (.5,), 2: (.5,)}, 9.1, rng, 1.7, .02, foot=foot); deck_plate(A, mirror(OM), BD, .14, mat='lino'); sa_.edge(A, mirror(OM), BD-.07, .09, True)
    storey(A, HN, 5.0, AD-.12, {1: (.5,), 2: (.3, .8), 4: (.5,)}, 9.1, rng, 1.7, .02, foot=foot); deck_plate(A, mirror(ON), AD, .14, mat='lino'); sa_.edge(A, mirror(ON), AD-.07, .09, True)
    for s in (1, -1):
        for q, v in (([(8.9, -9.25), (7.82, -9.8), (7.78, -7.9), (7.76, -6.15), (7.42, -5.48), (7.0, -5.3)], BD), ([(6.1, -5.15), (4.75, -4.95)], BD), ([(7.8, -14.0), (7.55, -15.0), (7.55, -17.3), (8.35, -18.7), (8.2, -20.4), (6.75, -21.8)], AD)): sb_.rail_(W, side(q, s), v, .95, 2, 1.3)
        W.rod((s*7.8, AD+.95, -14.0), (s*7.8, AD, -13.1), .02, 5, 'rail'); [A.box(.2, BD-.1-U(7.7, z_), .2, s*7.68, (BD-.1+U(7.7, z_))/2, z_, .02, 'grey') for z_ in (-6.5, -9.6)]
        # the drum director on its column
        x, z = 9.1, -11.8; b = U(x, z)-.1; round_(A, s*x, z, [(1.75, b), (1.75, b+.18), (1.42, b+.28), (1.42, BD-.3), (1.75, BD-.1)], 44, beads=((1.43, 8.4),)); round_(A, s*x, z, [(1.42, BD), (1.42, BD+.35), (1.9, BD+.55), (1.95, BD+.66), (0, BD+.66)], 44); drum(A, s*x, BD+.66, z, s*.5); A.tube([(s*x+1.9*math.sin(a), BD+1.3, z+1.9*math.cos(a)) for a in [2*pi*i/36 for i in range(36)]], .02, 4, 'rail', closed=True); [A.rod((s*x+1.9*math.sin(a), BD+.6, z+1.9*math.cos(a)), (s*x+1.9*math.sin(a), BD+1.3, z+1.9*math.cos(a)), .018, 4, 'rail') for a in [2*pi*i/10 for i in range(10)]]
        A.push(T(s*x, 0, z) @ RY(s*.9)); A.door(0, b+.32, 1.42, 'z+', .6, 1.5); A.pop(); A.push(T(s*x, 0, z) @ RY(s*2.2)); A.rungs(0, b+.4, BD-.3, 1.42, 'z+', .36, .33, .11); A.pop()
        A.stairs((s*6.6, U(6.6, -3.2), -3.1), (s*6.6, BD, -5.3), .74); cable_drum(A, s*2.85, AD, -30.5, s*.2, .6, 1.7)
        sa_.crane(out, s, U)
        # her boats: the captain's motor boat along the edge of the deck, and a big open launch each side of the middle
        B = P('Boats_'+('P' if s > 0 else 'S')); out.append(B); sa_.motor_boat(B, s*6.2, AD+.3, -15.6, 11.9, s); cradle(B, s*6.2, AD, -15.6, 7.6, .7); sa_.launch(B, s*2.4, AD+.45, -20.6, 11.2); cradle(B, s*2.4, AD, -20.6, 7.4, .7)


# ---- her after tower, her mainmast ------------------------------------------------------------------------------------------------------------------
HA = [(3.0, -64.0+1.4), (4.6, -61.2), (5.5, -58.4), (5.7, -55.0), (5.0, -52.4), (3.4, -50.2), (3.4, -45.4), (4.0, -43.0), (4.0, -41.5)]
GA = [(1.6, -64.6), (3.3, -64.0), (5.2, -62.0), (6.2, -59.2), (6.5, -56.0), (6.1, -53.0), (4.9, -50.8), (3.9, -49.9)]
AT = [(1.7, -31.9), (2.5, -32.7), (2.7, -34.4), (2.6, -37.6), (1.8, -38.4)]
def after_ends(out):
    B = P('After_House'); out.append(B); rng = random.Random(14); foot = lambda x, z: U(x, z); storey(B, HA, 5.0, GL-.12, {1: (.5,), 3: (.3,), 5: (.5,)}, 11.4, rng, 1.7, .02, foot=foot); deck_plate(B, mirror(GA), GL, .16, mat='lino'); lip(B, mirror(GA), GL-.05, .13)
    for s in (1, -1):
        for v in (8.2, 9.8):
            for a, b in ((HA[1], HA[2]), (HA[2], HA[3])): x, z, w = wallspot(a, b, .35); B.push(T(s*x, v, z) @ RY(s*w)); B.port(0, 0, 0, 'z+', .2); B.lathe([(.26, 0), (.26, .04), (.23, .05)], ax='z', seg=16, mat='brass'); B.pop()
        pipe_rail(B, side(GA, s), GL, every=1.5)
        for a, b in (((4.4, -61.3), (5.1, -61.9)), ((5.5, -58.0), (6.2, -58.4)), ((5.6, -55.0), (6.4, -55.2)), ((2.8, -62.5), (3.2, -63.7))): bracket(B, (s*a[0], a[1]), (s*b[0], b[1]), GL-.14, 1.1, .07)
        # the block on her side that carries her square after director, the walk from it to the tower
        x, z = 5.15, -40.9; b = U(x, z); round_(B, s*x, z, [(1.5, b-.1), (1.5, b+.15), (1.3, b+.25), (1.3, AW-.1), (1.52, AW), (1.52, 14.2), (0, 14.2)], 40, beads=((1.31, 9.0), (1.31, 11.2))); boxed(B, s*x, 14.2, z, s*pi)
        drum(B, s*3.7, GL, -60.2, pi-s*.3, 1.1) if s > 0 else None
        for x, z, r, h in ((5.4, -57.6, .34, .8), (4.6, -52.4, .34, .8)): fungo(B, s*x, GL, z, r, h)
        B.rungs(s*3.42, U(3.4, -47)+.3, GL-.1, -46.0, 'x+' if s > 0 else 'x-', .38, .33, .12)
        hosereel(B, s*4.7, GL, -59.0, s*.6, .36, .55); B.locker(s*3.0, GL, -62.6, 1.2, .8, .5, s*.5, 'grey')
    drum(B, -3.7, GL, -60.2, pi+.3, 1.1)
    # the drum her after main director stands on, its platform
    storey(B, [(2.6, -50.4), (2.7, -46.0), (2.6, -44.0)], GL-.02, 15.0, {0: (.5,)}, None, rng, 1.5, .03); round_(B, 0, DZ, [(2.6, GL), (2.6, GL+.1), (2.5, GL+.15), (2.5, 15.1), (3.3, 15.34), (3.34, 15.5), (0, 15.5)], 60, beads=((2.51, 14.2),)); B.lathe([(3.24, 15.51), (0, 15.51)], 0, 0, DZ, 'y', 60, 'lino'); lip(B, [(3.3*math.sin(a), DZ+3.3*math.cos(a)) for a in [2*pi*i/48 for i in range(48)]], 15.46, .08); pipe_rail(B, [(3.2*math.sin(a), DZ+3.2*math.cos(a)) for a in [2*pi*i/24 for i in range(25)]], 15.5, every=1.3); kdp(B, 0, 15.5, DZ, pi)
    hatch(B, 0, 15.0, -47.6, 1.1, 1.5); [fungo(B, q*1.9, 15.0, -45.6, .34, .7) for q in (1, -1)]; [pipe_rail(B, [(q*2.55, -50.0), (q*2.65, -44.2)], 15.0, every=1.4) for q in (1, -1)]
    for s in (1, -1): B.push(T(0, 0, DZ) @ RY(s*1.6)); B.door(0, GL+.12, 2.5, 'z+', .62, 1.5); B.pop(); B.push(T(0, 0, DZ) @ RY(s*2.4)); B.port(0, 14.4, 2.5, 'z+', .18); B.pop(); B.push(T(0, 0, DZ) @ RY(s*.8)); B.rungs(0, GL+.2, 15.3, 2.5, 'z+', .36, .33, .11); B.pop()


after_tower = lambda out: sa_.after_tower(out, after_ends)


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
        u = (i/5*2-1); wire((u*3.98, 31.03, 1.31), (u*4.0, 37.05, z+.3), .25)                                  # her flat-topped aerial, from the yard at the head of her tower to the upper yard, and down over the spreader to C turret's roof
        wire((u*4.0, 37.05, z+.3), (u*4.1, 25.53, -51.6), .15); wire((u*4.1, 25.53, -51.6), (u*.25, 12.05, -74.6), .2, ins=(.05,))
    w.tube([(-4.3, 25.5, -51.6), (4.3, 25.5, -51.6)], .05, 7, 'grey'); wire((-4.0, 37.1, z+.3), (0, 39.6, z+.4), 0, ins=()); wire((4.0, 37.1, z+.3), (0, 39.6, z+.4), 0, ins=())
    for i in range(6): w.rod(((i/5*2-1)*4.09, 26.63, -49.82), (2.97, 15.95, -46.94), .018, 4, 'rail'); w.ring(.07, .03, (i/5*2-1)*4.09, 26.63, -49.82, 'x', 10, 5, 'dark')        # a drop from each of the six, all six to one eye on the after works
    w.lathe([(.16, 0), (.16, .05), (.06, .1), (.06, .9), (.1, .95), (0, 1.0)], 2.55, 15.0, -46.94, 'y', 12, 'grey'); w.rod((2.55, 15.92, -46.94), (2.97, 15.95, -46.94), .05, 6, 'grey')
    for s in (1, -1):
        # her stays: from the fans on her head and her bridge forward to B turret's roof, a leg from each down to the plates on her deck, the short one round her house
        a, b, k_, t = (s*3.12, 29.58, 6.22 if s > 0 else 7.6), (s*3.83, 22.97, 8.12), (s*1.84, 21.2, 26.1), (s*.3, 13.95, 41.0); f = (s*2.1, 8.05, 27.72)
        w.rod(a, k_, .03, 5, 'rail'); w.rod(k_, t, .03, 5, 'rail'); w.rod(k_, f, .03, 5, 'rail'); w.rod(a, b, .03, 5, 'rail'); w.rod(b, (s*3.2, 17.94, 5.76), .03, 5, 'rail'); w.rod(b, (s*3.45, 12.55, 25.05), .03, 5, 'rail'); w.rod((s*3.45, 12.55, 25.05), f, .03, 5, 'rail'); w.rod((s*3.45, 12.55, 25.05), (s*3.4, 13.0, 24.8), .012, 4, 'rail')
        # the cage aerial from the end of the yard: four wires held apart by hoops, down to the ring on her funnel, and from a spreader there forward to her deck
        if s < 0: continue
        C = [Vector(c) for c in ((s*3.97, 30.25, .25), (s*4.24, 26.4, -3.48), (s*4.28, 22.47, -7.4))]; d = (C[2]-C[0]).normalized(); e1 = d.cross(Vector((s, 0, 0))).normalized(); e2 = Vector((s, 0, 0)); R = .36
        for i in range(4): a_ = pi/4+pi/2*i; o = e1*(R*math.cos(a_))+e2*(R*math.sin(a_)); w.rod((s*4.0, 31.0, 1.31), tuple(C[0]+o), .016, 4, 'rail'); w.rod(tuple(C[0]+o), tuple(C[2]+o), .016, 4, 'rail')
        for c in C: w.tube([tuple(c+e1*(R*math.cos(a_))+e2*(R*math.sin(a_))) for a_ in [2*pi*i/20 for i in range(20)]], .028, 5, 'white', closed=True)
        g0, g1 = Vector((s*4.5, 21.69, -7.27)), Vector((s*.75, 15.06, -4.6)); [w.rod(tuple(g0+Vector((0, .2*q, .32*q))), tuple(g1+Vector((0, .1*q, .35*q))), .016, 4, 'rail') for q in (-1, -.33, .33, 1)]; w.tube([tuple(g0+Vector((0, .2*q, .32*q))) for q in (-1.3, 1.3)], .045, 6, 'white'); w.tube([tuple(g0.lerp(g1, .62)+Vector((0, .15*q, .4*q))) for q in (-1, 1)], .03, 5, 'white'); w.rod((s*3.6, 21.85, -9.3), tuple(g0), .02, 4, 'rail'); w.rod((s*3.85, 22.5, -8.6), tuple(C[2]), .02, 4, 'rail')


PARTS = [underwater, on_side, forecastle, barbettes, gun_seats, fore_house, wheelhouse, planked, tower, funnels, waist, after_tower, quarterdeck, rigging]
