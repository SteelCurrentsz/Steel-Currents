"""(Remodeled) Steel Currents: Naval Battles. The heavy cruiser Trento as she fought in 1940 and 1941: eight
203 mm in four twins, twelve 100 mm in twin shields along her waist, her fire control stacked up a
stout mast of five legs before a broad funnel, a second funnel far aft behind a tripod that carries
her searchlights and her boats' long boom, on a hull with one deck from stem to stern.

Traced off the owner's photographs of her (January 2027); her upperworks are in trento_up.py.
Metres: x to port, z ahead of her middle, y over her waterline. Her searchlights are the game's own
(shared/lampSeats.js)."""
from regia import *
import regia as rg
import roma as ro
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from trento_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .03; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; FC = lambda z: L.sheer(z)
def U(x, z): return MD(x, z)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight))
cir = lambda r, z, n=48, e=1.0: [(r*math.sin(a), z+r*e*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
HC, B1, B2, NB, NR = 7.65, 8.2, 10.35, 12.1, 14.15                                    # the roofs of her long house and of the two storeys under her bridge; her bridge's floor, its roof
TT = [(51.1, 7.55), (42.7, 10.1), (-47.2, 8.2), (-56.5, 5.35)]; BR = 2.92
MZ, AF, FF = -12.8, -21.0, 15.8                                                      # her mainmast, her after funnel, her fore one
def turret_t(b, g):
    """One of her 203 mm turrets off the photographs: a wedge of plain plate, high at its after end, its roof running down to
    a rounded brow, the two guns close together in brown canvas, a rangefinder's box on each after quarter, a hood on the roof."""
    top = lambda z: lerp(3.32, 2.42, (z+4.7)/7.6); hw = lambda z: 2.42 if z > -3.7 else lerp(2.1, 2.42, (z+4.7)/1.0)
    def sec(z, w, y0, y1, k): z = z*.82 if z > 0 else z*.84; return [(w, y0, z), (w, y1-k, z), (w-.3*k, y1-.34*k, z), (w-k, y1, z), (-w+k, y1, z), (-w+.3*k, y1-.34*k, z), (-w, y1-k, z), (-w, y0, z)]
    R = [sec(z, hw(z), .1, top(z), .4) for z in (-4.7, -3.7, -1.0, 1.6, 2.6)]+[sec(3.0, 2.36, .1, 2.2, .5), sec(3.3, 2.2, .1, 1.95, .6)]; b.loft(R, 'grey', caps=True)
    b.lathe([(0, -.16), (2.92, -.16), (2.92, .6), (3.0, .64), (3.0, .76), (2.92, .8), (0, .8)], ax='y', seg=64, mat='grey')
    for q in (-1, 1):
        b.box(1.0, .68, 1.7, q*2.78, 2.35, -2.9, .05, 'grey'); b.box(.72, .44, .06, q*2.8, 2.35, -2.04, .01, 'black'); b.box(.5, .5, .5, q*2.5, 2.2, -1.5, .04, 'grey'); b.box(.3, .3, .2, q*2.34, 1.45, 2.2, .02, 'black')
        b.tube([(q*2.43, .9, 1.9), (q*2.43, 1.7, -1.3)], .016, 4, 'grey')
    b.box(1.15, .62, 1.1, 1.35, top(-3.7)+.2, -3.1, .12, 'grey'); b.box(.8, .2, .05, 1.35, top(-3.7)+.28, -2.54, .01, 'black')
    for x in (-.62, .62):                                                                               # her canvas: a deep apron that runs up over the brow
        b.loft([[(x+w*math.cos(a), y+h*math.sin(a), z) for a in [2*pi*i/20 for i in range(20)]] for z, w, h, y in ((2.1, .5, 1.0, 1.35), (2.85, .5, .95, 1.3), (3.3, .44, .7, 1.3), (3.75, .36, .42, 1.35))], 'dark', caps=True); g.lathe([(.34, 2.9), (.34, 3.95), (.3, 4.0)], x, 1.35, 0, 'z', 20, 'dark')
        g.lathe([(0, .9), (.3, .9), (.3, 4.5), (.26, 4.6), (.2, 7.2), (.165, 9.8), (.19, 9.95), (.19, 10.2), (.13, 10.22), (.12, 9.9), (0, 9.9)], x, 1.35, 0, 'z', 24, 'grey')
    return 1.35, .6


import regia_dd
KINDS = {**rg.KINDS, 't203r': (turret_t, 2), 'tt3i': regia_dd.KINDS['tt3i']}
S100 = [(6.25, 8.07, 25.4, 0), (8.9, None, 9.0, 0), (8.9, None, -19.3, 0)]
A37 = [(5.6, 7.95, -21.7, 1.3), (5.65, 7.95, -29.7, 1.3)]
A13 = [(2.2, 17.18, 30.1, .6), (2.5, 16.27, -16.9, 1.8), (5.6, None, 63.0, .4), (7.1, None, 42.2, .5), (7.5, None, 35.4, .7), (6.6, None, -45.7, 2.4), (4.7, None, -69.1, 2.6), (2.4, None, -81.1, 2.8)]
SEATS = [('t203r', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(S100): SEATS.append(('s100i', f'Second_{s}{i+1}', sg*x, U(x, z)+.04 if v is None else v, z, sg*a if a else 0))
    SEATS.append(('tt3i', f'Tubes_{s}', sg*8.35, U(8.35, -5.0)+.3, -5.0, 0))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(A13): SEATS.append(('aa20i', f'Twin20_{s}{i+1}', sg*x, U(x, z)+.02 if v is None else v, z, sg*a))
SHEET = {'main': ['t203r'], 'sec': ['s100i'], 'tt': ['tt3i'], 'aa': [
    ('aa37i', '37 mm/54 Breda twin', 37, .4, 3500, 'aa2', (-.175, 1.396), ['Four 37 mm/54 Breda twins about her after funnel, where her aftermost 100 mm had stood.']),
    ('aa20i', '20 mm/65 Breda twin', 20, .12, 1800, 'aa20', (-.175, 1.571), ['Sixteen 20 mm/65 Breda twins: a pair in the cups on her foremast, a pair up her mainmast, the rest along her forecastle and quarterdeck.'])]}
VIEWS = {'port': ((270, 16, 0), (0, 11, 0), 43), 'top': ((0, 280, 0), (0, 0, 0), 42), 'bow': ((-66, 26, 160), (0, 8, 30), 32), 'quarter': ((72, 32, -166), (0, 6, -34), 32), 'bridge': ((-26, 19, 62), (0, 14, 32), 36), 'bridgeaft': ((26, 24, 4), (0, 16, 28), 42), 'tower': ((-15, 27, 46), (0, 22, 28), 36), 'ahead': ((0, 15, 84), (0, 15, 30), 28),
         'waist': ((38, 24, -30), (2, 9, -6), 44), 'funnel': ((24, 22, 34), (0, 12, 14), 42), 'after': ((-28, 22, -56), (0, 10, -30), 42), 'mast': ((22, 24, -34), (0, 14, -15), 42), 'fcsl': ((22, 18, 104), (0, 6, 72), 42), 'stern': ((-26, 10, -124), (0, 3, -90), 38), 'under': ((-34, -14, -122), (0, -4, -76), 34), 'side': ((34, 15, 46), (6, 8, 22), 46), 'guns': ((20, 17, 72), (0, 9, 46), 34), 'aft': ((18, 14, -76), (0, 7, -50), 40)}
LAMPS = [('sl_eu120', sg*2.88, 11.2, -25.0, sg) for sg in (1, -1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'deck' if -42.7 < z < 31.5 else 'wood'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203r': 32, 's100i': 34})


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
    K_.screws(K, [q(4.7, -47.0, -4.7, 5.54, -68.65, -4.99, ((-66.0, 3.3, 6.3), (-57.6, 4.0, 5.8)), 5.6), q(2.7, -62.5, -4.7, 2.57, -84.87, -4.97, ((-83.4, .7, 3.3),), 8.0)])
    rudder(K, [(-6.6, -86.7), (-4.4, -86.4), (-3.4, -86.3), (-1.6, -86.3)], [(-6.6, -94.0), (-3.6, -94.4), (-.9, -94.3)], .66); K.lathe([(.42, -2.6), (.42, -.9)], 0, 0, -89.2, 'y', 20, 'hull')
    bilge_keel(K, L, -35, 15.5, y=lambda z: -5.15+.5*((z-1)/30)**2, d=.75)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (1.8, 2.8, 4.0, 5.4, 6.8, 8.4, 10, 11.6, 13, 13.95)]], .08, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(-96.6, 97.9, i/130) for i in range(131)]], .05, 6, 'grey')
        # her scuttles where the plate has them: a row under her deck nearly end to end, two more forward, one low down aft
        for z in (-97.0, -95.6, -94.2, -92.7, -91.0, -89.7, -88.3, -86.9, -85.1, -83.2, -81.4, -79.8, -77.7, -75.8, -73.9, -72.0, -70.1, -66.0, -63.7, -61.8, -59.7, -56.5, -54.3, -52.6, -49.9, -47.3, -44.8, -41.6, -40.3, -38.8, -33.3, -31.3, -25.0, -11.8, -9.6, -7.4, -1.9, .8, 3.6, 6.2, 16.1, 20.9, 25.1, 29.4, 31.8, 34.2, 36.6, 38.3, 40.5, 42.4, 44.5, 46.6, 48.5, 50.4, 52.2, 54.0, 55.6, 58.7, 61.6, 64.7): scuttle(F, sg, z, sh(z)-1.3, .15) if abs(z) < 96.4 else None
        for z in (71.0, 73.7, 76.0, 78.7, 81.9, 83.8, 85.8): scuttle(F, sg, z, sh(z)-1.0, .15)
        for z in (54.7, 56.8, 58.6, 62.9, 65.4, 67.9, 70.2, 72.6, 75.0): scuttle(F, sg, z, 2.95, .14)
        for z in (64.4, 66.8, 69.3, 71.6, 73.8, 75.7, 77.3, 79.4, 81.6, 83.6, 85.7, 88.0): scuttle(F, sg, z, 1.45, .14)
        for z in (-93.0, -91.3, -89.3, -87.5, -85.7, -83.8, -82.0, -80.1, -78.3, -76.4, -74.1): scuttle(F, sg, z, 1.45, .14)
        zg, v = -68.4, 1.0; R = 2.9; o = lambda a: (sg*(L.half(zg+R*math.cos(a), v)+1.5*max(0, math.sin(a))**.8), v, zg+R*math.cos(a)); A_ = [lerp(.02, pi-.02, i/18) for i in range(19)]; F.tube([o(a) for a in A_], .085, 8, 'grey'); F.tube([(o(a)[0]-sg*.34*math.sin(a), v, zg+(R-.34)*math.cos(a)) for a in A_], .042, 6, 'grey')         # the guards over her screws
        for a in (.42, .86, 1.32, 1.82, 2.28, 2.72): x, _, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, zg, .2)), .05, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.2)-.04), v+1.2, lerp(z, zg, .2)), .042, 6, 'grey')
        zc = 91.4
        z = zc-.3; x = L.half(z, sh(z)-.7); a = math.atan2(L.half(z-.5, 5.6)-L.half(z+.5, 5.6), 1)
        with F.at(T(sg*(x+.34), sh(z)-.62, z) @ RY(sg*(pi/2-a)) @ RX(.16) @ Matrix.Scale(1.0, 4)):
            F.beam((0, .75, -.28), (0, -.95, 0), .24, .22, 'dark'); F.lathe([(.3, -.62), (.34, -.3), (.34, .3), (.3, .62)], 0, -1.0, .02, 'x', 14, 'dark'); [F.plate([(-.24, 0), (.24, 0), (.2, .85), (0, 1.3), (-.2, .85)], .13, m=T(q*.6, -1.0, .2) @ RZ(-q*.12) @ RX(.1), c=.01, mat='dark') for q in (-1, 1)]; F.ring(.2, .045, 0, .8, -.3, 'x', 14, 6, 'dark')
        z0, z1 = -54.6, -45.6; x, v = sg*(ME(-50)-.1), sh(-50)+.18; F.stairs((x, v-.05, z0), (x, v+.02, z1), .8); z0, z1 = 16.2, 26.6; x, v = sg*(ME(21)+.3), sh(21)-.1; F.stairs((x, v-.05, z0), (x, v+.02, z1), .8)



# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------
def bitts(p, x, z, k=1.0):
    y = U(x, z); p.box(.7*k, .1, 1.7*k, x, y+.05, z, .02, 'grey'); [p.lathe([(.24*k, y), (.24*k, y+.62*k), (.29*k, y+.66*k), (.29*k, y+.8*k), (0, y+.84*k)], x, 0, z+e*.5*k, 'y', 18, 'grey') for e in (-1, 1)]
def capstan(p, x, z, k=1.0): y = U(x, z); p.lathe([(a*k, y+b*k) for a, b in ((.95, 0), (.95, .1), (.72, .18), (.62, .5), (.6, 1.0), (.7, 1.3), (.84, 1.4), (.84, 1.7), (.76, 1.78), (0, 1.82))], x, 0, z, 'y', 32, 'grey')
def vent(p, x, z): y = U(x, z); p.lathe([(.27, y-.02), (.27, y+.95), (.33, y+1.0), (.33, y+1.28), (.2, y+1.36), (0, y+1.38)], x, 0, z, 'y', 18, 'grey')
def sky(p, x, z, w, l): y = U(x, z); p.box(w, .42, l, x, y+.2, z, .05, 'grey'); [p.lathe([(.16, y+.4), (.16, y+.43), (0, y+.43)], x, 0, z+e*l/3, 'y', 14, 'dark') for e in (-1, 0, 1)]
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        a, b = (sg*3.0, 90.6), (sg*1.5+.3, 77.3); f = lambda t: (lerp(a[0], b[0], t), lerp(a[1], b[1], t)); F.cable([(f(i/26)[0], U(*f(i/26))+.14, f(i/26)[1]) for i in range(27)], .085); capstan(F, sg*1.5+.4, 76.4)
        for t in (.3, .62): x, z = f(t); F.box(.5, .3, 1.0, x, U(x, z)+.17, z, .04, 'grey')
        for z in (88.0, 70.0, 52.5, 31.5): bitts(F, sg*(ME(z)-.9), z)
        for x, z in ((4.4, 77.0), (3.2, 67.5), (5.4, 57.0)): vent(F, sg*x, z)
    capstan(F, -1.8, 84.5, .8); sky(F, 0, 72.0, 1.2, 1.9); sky(F, 0, 66.0, 1.2, 1.9)
    for x, z in ((1.5, 61.0), (1.2, 57.2)): up.oval_raft_(F, x, U(x, z)+.36, z)
    up.reel(F, 4.6, U(4.6, 48.6), 48.6, .6, 1.3)
    K_.lines(F, fr(96.6), fr(92.8), 1.4); K_.lines(F, fr(87.2), fr(27.0), 1.75)
    b = U(0, 96.8); F.tube([(0, b, 96.8), (0, b+4.6, 97.0)], .045, 8, 'grey')


# ---- the rings under her turrets, the stands of her other guns ------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); A.crease = 30; out.append(A); r = BR
    for i, (z, y1) in enumerate(TT):
        y0 = FC(z)-.3; v1 = y1-.16; A.lathe([(r, y0), (r, v1-.3), (r+.1, v1-.22), (r+.1, v1-.05), (r, v1), (0, v1)], 0, 0, z, 'y', 72, 'grey')
        if i in (1, 2): A.tube([(r*1.004*math.sin(a), lerp(y0, v1, .6), z+r*1.004*math.cos(a)) for a in [2*pi*k/72 for k in range(72)]], .03, 5, 'grey', closed=True)


import trento_up as up
def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for z in (14.0, -12.6, -41.0): bitts(A, s*(ME(z)-.75), z)
    K_.lines(A, fr(15.6), fr(12.4), 1.7); K_.lines(A, fr(5.6), fr(-15.9), 1.7); K_.lines(A, fr(-22.7), fr(-27.0), 1.7); K_.lines(A, fr(-36.4), fr(-45.0), 1.7); K_.lines(A, fr(-55.2), fr(-96.4), 1.75)


def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        for z in (-64.25, -68.4): capstan(A, s*(1.75 if z > -66 else 1.45)+.3, z, .78)
        for x, z in ((1.9, -61.5), (2.2, -72.5), (7.6, -59.8), (3.4, -51.8)): vent(A, s*x, z)
        for x, z in ((5.75, -78.2), (4.0, -88.5)): bitts(A, s*x, z)
    for x, z, w, l in ((-.2, -61.6, 1.3, 2.1), (-.2, -66.5, 1.2, 1.5), (-.2, -71.0, 1.3, 2.2), (0, -76.4, 1.3, 2.1), (0, -87.0, 1.1, 1.6)): sky(A, x, z, w, l)
    b = U(0, -96.2); A.tube([(0, b, -96.9), (0, 13.9, -97.7)], .05, 8, 'grey'); [A.rod((q*.5, b, -96.0), (0, b+2.2, -97.1), .025, 5, 'grey') for q in (-1, 1)]


PARTS = (underwater, on_side, forecastle, barbettes, up.stands, up.house, up.bridge, up.tower, up.funnels, up.mainmast, up.after, up.boats, deck_gear, quarterdeck, up.rigging)
