# RN Napoli (Remodeled)
"""Steel Currents: Naval Battles. The Napoli, an Italian large cruiser that never was: nine 254 mm in three triples, twelve
152 mm in four, six stabilised 90 mm, nine closed houses of two 37 mm, ten sixfold 20 mm, two banks of four tubes; a broad
round bridge in two storeys with her conning director on it, a slim tower behind it that opens out into a glazed gallery and two
winged directors, two capped funnels, kingposts for her boats, a catapult on either side.

What stands where, how high and how broad was measured off three pictures of a model of her supplied by the owner of
the game, by working out where each was taken from; every face here is drawn new, in her own plain greys. What the
pictures don't show is the game's. Metres: x to port, z ahead of her middle, y over her waterline. Her searchlights are the
game's own (shared/lampSeats.js)."""
from regia import *
from regia_dd import *
import regia as rg, regia_dd as rd, napoli_guns as ng
import roma as ro, doria as do, kirov as ki, soyuz as so
from kriegsmarine import smooth, cowl, cable_drum, cradle, windscreen, voicepipes, stand_box, wall_gear
from usn_cruiser import pole, yard_on, launch
from hullform import FT
from napoli_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
import usn_cruiser as us
from usn_battleship import side
from decks import *
from ijn import glasses

P.port_seg = 12; P.door_seg = 2
K_ = Deck(L, None); ME = K_.ME; ZB = L.zb
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; FC = L.upper_y; FM = L.main_y
def U(x, z): return L.deck(x, z)
def Q(x, z): return L.deck(x, z, True)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey, louvre, winch, slit, pipe_rail, lip = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey, ki.louvre, ki.winch, so.slit, so.pipe_rail, so.lip))
def loop(A, x, y, z, R=.62, h=.7):
    """A direction finder's crossed hoops on their post."""
    A.lathe([(.2, 0), (.2, .05), (.11, .1), (.1, h), (.17, h+.05), (.17, h+.16), (0, h+.16)], x, y, z, 'y', 14, 'grey'); n = 30
    for k in (0, 1): A.tube([(x+R*math.cos(2*pi*i/n)*(1-k), y+h+.1+R+R*math.sin(2*pi*i/n), z+R*math.cos(2*pi*i/n)*k) for i in range(n)], .035, 6, 'grey', closed=True)



HR = 8.6                                                                                    # the roof of her long house
BZ, B1, B2, B3 = 24.6, 12.15, 14.6, 16.6                                                     # her bridge: its middle, its two walks, the deck her conning director stands on
WG, UP = 12.6, 14.95                                                                        # her lower wing's planking, her upper bridge's
TZ, G0, G1, G2 = 17.0, 20.3, 22.55, 23.9                                                     # her tower: its middle, its gallery's foot, floor and rail
DK = 26.9                                                                                   # the round platform under her main director
F1, F2, MM, AT = 6.1, -20.2, -40.8, -47.1
TT = [(50.0, 6.82), (35.65, 10.38), (-59.7, 8.76)]
S152 = [(8.3, 26.2, 0), (7.8, -50.2, pi)]
H90 = [(9.41, 9.69, 0), (9.64, -15.4, pi/2), (9.22, -33.7, pi)]
A37 = [(4.4, None, 64.1, 0), (5.65, 8.75, 15.3, .15), (2.6, HR+.12, -38.1, pi), (3.9, None, -81.0, pi)]
A20 = [(5.1, WG+.02, 10.9, .5), (3.2, 14.75, -20.1, .8), (6.55, 14.3, -20.1, pi/2), (3.35, 17.25, -44.7, pi-.5), (3.45, 10.35, -46.3, pi-.7)]
KINDS = {**rg.KINDS, **ng.KINDS}
SEATS = [('t254n', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S152): SEATS.append(('t152n', f'Six_{s}{i+1}', sg*x, U(x, z)+.32, z, sg*a))
    for i, (x, z, a) in enumerate(H90): SEATS.append(('h90', f'Ninety_{s}{i+1}', sg*x, U(x, z)+.3, z, sg*a))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37h', f'Twin37_{s}{i+1}', sg*x, v or (Q if z < ZB else U)(x, z)+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(A20): SEATS.append(('aa20x', f'Six20_{s}{i+1}', sg*x, v, z, sg*a))
    SEATS.append(('tt4i', f'Tubes_{s}', sg*6.15, Q(6, -72)+.04, -72.0, pi))
SEATS.append(('aa37h', 'Twin37_A5', 0, Q(0, -95)+.03, -95.0, pi))
SHEET = {'main': ['t254n'], 'sec': ['t152n'], 'aa': [
    ('h90', '90 mm/50 single', 90, 2.5, 6200, 'dp', (-.05, 1.3), ['Her 90 mm in their stabilised houses: three a side along her waist.'], 'dp'),
    ('aa37h', '37 mm/54 twin', 37, .5, 3300, 'aa2', (-.14, 1.4), ['Her nine closed twin 37 mm: two on her forecastle, two by her tower, two on her after house, three on her quarterdeck.']),
    ('aa20x', '20 mm/65 Breda sextuple', 20, .1, 2200, 'aa6', (-.17, 1.4), ['Her ten sixfold 20 mm: on her bridge wings, by her after funnel, on her mainmast and round her after tower.'])]}
FIT = dict(seed=31, dense=1.15, bridges=('Bridge', 'Tower', 'After_Tower'))
VIEWS = {'port': ((300, 16, 0), (0, 11, 0), 42), 'top': ((0, 310, 0), (0, 0, .01), 41), 'bow': ((74, 30, 164), (0, 7, 30), 32), 'quarter': ((80, 34, -176), (0, 5, -34), 32), 'bridge': ((27, 24, 50), (0, 17, 19), 42), 'bridgeaft': ((26, 30, -8), (0, 18, 15), 42), 'tower': ((15, 29, 34), (0, 25, 16), 42), 'ahead': ((0, 20, 84), (0, 17, 20), 30), 'wheel': ((17, 18, 38), (1, 13, 20), 42),
         'waist': ((34, 24, -34), (2, 9, -10), 46), 'funnel': ((26, 26, 20), (0, 14, 2), 44), 'after': ((28, 24, -66), (0, 12, -42), 42), 'fcsl': ((26, 22, 112), (0, 6, 74), 42), 'stern': ((28, 15, -134), (0, 3, -88), 40), 'under': ((-36, -15, -126), (0, -3, -82), 34), 'side': ((36, 14, 18), (6, 8, 0), 46), 'guns': ((24, 17, 74), (0, 8, 44), 38)}
LAMPS = [('sl_eu75', s*2.5, UP, 18.5, s) for s in (1, -1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood', 16); dk(low, lambda z: 'wood', 14)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t254n': 30, 't152n': 30, 'aa37h': 30})


def arc(x, z, r, a0, a1, n=24): return [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]      # measured from ahead, to port


def both(q): return q+[(-x, z) for x, z in reversed(q) if abs(x) > 1e-6]


def bulwark(A, q, y0, y1, closed=False, knees=1.1, lipr=.05):
    """A bridge's breast-high plate: two-sided, a rounded lip at its head, a bead at its foot, small knees inside."""
    A.wall(q, y0, y1, .05, closed=closed); A.tube([(x, y1, z) for x, z in q], lipr, 6, 'grey', closed=closed); A.tube([(x*1.0, y0, z) for x, z in q], .035, 5, 'grey', closed=closed)
    c = (sum(x for x, _ in q)/len(q), sum(z for _, z in q)/len(q)); d = 0
    for (a, b), (e, f) in zip(q, q[1:]+(q[:1] if closed else [])):
        d += math.dist((a, b), (e, f))
        if d < knees: continue
        d = 0; nx, nz = f-b, a-e; l = math.hypot(nx, nz) or 1; nx, nz = nx/l, nz/l; m = ((a+e)/2, (b+f)/2)
        if nx*(c[0]-m[0])+nz*(c[1]-m[1]) < 0: nx, nz = -nx, -nz
        A.beam((m[0]+nx*.06, y0+.04, m[1]+nz*.06), (m[0]+nx*.04, y1-.08, m[1]+nz*.04), .03, .1, 'grey')


def panes(A, x, z, r0, r1, y0, y1, aa, w):
    """Square windows let into a round wall that flares from r0 to r1: glass set back in frames under a shared brow."""
    t = math.atan2(r1-r0, y1-y0); r, y = (r0+r1)/2, (y0+y1)/2; h = math.hypot(r1-r0, y1-y0)
    for a in aa:
        with A.at(T(x, y, z) @ RY(a) @ T(0, 0, r) @ RX(t)):
            A.cube(w, h, .03, 0, 0, .0, 'black'); A.cube(w-.1, h-.12, .02, 0, 0, .02, 'glass'); A.tube([(-w/2, -h/2, .03), (w/2, -h/2, .03), (w/2, h/2, .03), (-w/2, h/2, .03)], .03, 5, 'grey', closed=True)


def casque(A, x, y, z, yaw, k=1.0):
    """A director under a helmet of flat plates: a low square house, its brow laid back with two slots for the glasses, the fat ends of the rangefinder out of either cheek. It looks along its own +z."""
    with A.at(T(x, y, z) @ RY(yaw) @ Matrix.Scale(k, 4)):
        A.lathe([(1.15, 0), (1.15, .14), (1.0, .2), (0, .2)], ax='y', seg=36, mat='grey'); F = [(1.22, .2, 1.15), (1.45, .2, .5), (1.45, .2, -1.05), (1.05, .2, -1.4)]; H = [(1.2, 1.42, 1.15), (1.42, 1.5, .5), (1.4, 1.75, -1.0), (1.0, 1.8, -1.35)]; R = [(.8, 2.1, .1), (.9, 2.2, -.15), (.9, 2.2, -.8), (.7, 2.16, -1.05)]
        ng.plated(A, F, H, R, (0, 1, 0), .022)
        for q in (-1, 1):
            A.lathe([(.3, 1.3), (.36, 1.4), (.4, 1.5), (.4, 2.05), (.34, 2.2), (.2, 2.27), (0, 2.28)], 0, .95, .28, 'x' if q > 0 else '-x', 22, 'grey'); A.ring(.405, .022, q*1.66, .95, .28, 'x', 22, 5, 'dark'); A.cyl(.17, .08, q*1.82, .95, .66, 'z', 16, .01, 'grey'); A.cyl(.13, .03, q*1.82, .95, .7, 'z', 14, 0, 'glass')
            with A.at(T(q*.42, 1.8, .6) @ RX(math.atan2(.68, 1.05)-pi/2)): A.box(.26, .74, .06, 0, 0, .0, .02, 'grey'); A.cube(.14, .6, .03, 0, 0, .035, 'black')
            A.port(q*.7, 1.0, 1.16, 'z+', .12); A.tube([(q*1.43, .5, -.5), (q*1.53, .5, -.5), (q*1.53, .5, -.95), (q*1.42, .5, -.95)], .016, 4, 'rail')
        A.box(.8, .14, .5, 0, 2.24, -.45, .04, 'grey'); A.lathe([(.1, 0), (.1, .14), (.17, .18), (.17, .28), (0, .33)], .55, 2.18, -.75, 'y', 12, 'grey'); A.door(0, .28, -1.4, 'z-', .58, 1.25)


def roundhouse(A, z, y0, y1, r, yaw=0.0):
    """Her conning directors: a drum of plate under a lid that domes a little, a square box out of each side for the ends of the rangefinder, a door, a lookout's lid."""
    h = y1-y0
    with A.at(T(0, y0, z) @ RY(yaw)):
        A.lathe([(r+.12, 0), (r+.12, .1), (r, .18), (r, h-.42), (r+.03, h-.4), (r+.03, h-.3), (r-.14, h-.16), (r*.6, h-.04), (0, h)], ax='y', seg=56, mat='grey'); A.bolts(30, r+.06, 0, .1, 0, r=.018); A.ring(r+.005, .02, 0, h*.52, 0, 'y', 56, 5, 'grey')
        for q in (-1, 1):
            A.box(.95, .82, .9, q*(r+.2), h*.55, -.25, .05, 'grey'); A.cube(.3, .42, .03, q*(r+.32), h*.56, .21, 'black'); A.cube(.2, .3, .03, q*(r+.32), h*.56, .225, 'glass'); A.cube(.62, .04, .2, q*(r+.3), h*.56+.3, .29, 'grey'); A.beam((q*(r+.2), h*.55-.42, -.25), (q*(r-.02), h*.55-.85, -.25), .1, .5, 'grey')
            for a in (.34, .78): A.push(RY(q*a)); A.box(.34, .3, .1, 0, h*.62, r+.01, .03, 'grey'); A.cube(.22, .17, .03, 0, h*.62, r+.065, 'glass'); A.cube(.42, .035, .18, 0, h*.62+.18, r+.08, 'grey'); A.pop()
            A.push(RY(q*2.35)); A.door(0, .2, r, 'z+', .58, 1.3); A.pop(); A.push(RY(q*1.0)); A.box(.5, .1, .5, 0, h-.1, r*.52, .03, 'grey'); A.pop()
        A.lathe([(.3, 0), (.3, .12), (.22, .2), (0, .24)], 0, h-.04, .3, 'y', 18, 'grey'); A.lathe([(.1, 0), (.1, .16), (.17, .2), (.17, .3), (0, .35)], -.8, h-.1, -.5, 'y', 12, 'grey'); A.push(RY(pi)); A.rungs(0, .3, h-.45, r, 'z+', .36, .33, .1); A.pop()


def casked(A, x, y, z, yaw):
    """A bridge lookout's sight under its white hood, like a helmet with a square window in its face."""
    with A.at(T(x, y, z) @ RY(yaw)):
        A.lathe([(.42, 0), (.42, .12), (.46, .18), (.52, .32), (.5, .48), (.36, .68), (.3, .76)], ax='y', seg=24, mat='grey'); A.ring(.44, .03, 0, .06, 0, 'y', 24, 5, 'dark'); A.loft([[(a*w, y_, b*w+o) for a, b in rrect(-.5, -.5, .5, .5, .16, 3)] for y_, w, o in ((.68, .56, 0), (.9, .66, .03), (1.16, .7, .05), (1.22, .6, .03))], 'grey'); A.cube(.34, .3, .03, 0, .99, .385, 'black'); A.cube(.24, .2, .02, 0, .99, .4, 'glass'); A.cube(.46, .04, .16, 0, 1.17, .42, 'grey')


def float_(A, x, y, z, w=1.5, l=2.3, h=.34, yaw=0.0):
    """A life float lying under its laced cover: a low oval drum, rounded at its edge."""
    with A.at(T(x, y, z) @ RY(yaw)):
        o = lambda k: [(w/2*k*math.copysign(abs(math.cos(t))**.8, math.cos(t)), l/2*k*math.copysign(abs(math.sin(t))**.8, math.sin(t))) for t in [2*pi*i/32 for i in range(32)]][::-1]; A.loft([[(a, v, b) for a, b in o(k)] for v, k in ((0, .9), (h*.25, .99), (h*.7, 1), (h*.93, .93), (h, .8), (h+.02, .3))], 'canvas'); A.tube([(a, h*.48, b) for a, b in o(1.015)], .02, 4, 'rail', closed=True)


# ---- under water -----------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(5.2, -52.0, -4.5, 6.0, -79.6, -3.9, ((-77.6, 4.2, 6.9),), 7.0), q(1.9, -70.0, -5.2, 2.25, -94.6, -3.5, ((-92.6, .5, 2.6),), 8.0)])
    rudder(K, [(-5.35, -97.6), (-3.6, -97.2), (-2.4, -96.9), (-.45, -97.0)], [(-5.3, -102.4), (-3.6, -103.9), (-.5, -103.8)], .8); K.lathe([(.42, -1.6), (.42, .6)], 0, 0, -99.2, 'y', 22, 'hull'); bilge_keel(K, L, -42, 30, y=lambda z: -4.15+.5*((z+6)/40)**2, d=.8)


# ---- on her side -------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (.6, 2.4, 4.2, 6.3, 8.6, 11.2, 13.4)]], .09, 8, 'hull')
    for s in (1, -1):
        F.tube([(s*(ME(z)+.014), sh(z)+.016, z) for z in [lerp(ZB, 105.7, i/110) for i in range(111)]], .055, 6, 'grey'); F.tube([(s*(L.half(z, lo(z))+.012), lo(z)+.016, z) for z in [lerp(ZB, -106.1, i/60) for i in range(61)]], .05, 6, 'grey')
        strake(F, s, ZB+.1, 104.6, lambda z: sh(z)-.36, .028, 90); strake(F, s, -105, ZB, lambda z: lo(z)-.36, .028, 50)
        for z0, z1, y in ((-103, 101, 3.4), (-98, 98, 1.9)): strake(F, s, z0, z1, lambda z, y=y: min(y, (sh(z) if z > ZB else lo(z))-.8), .016, 100)
        for i in range(43):                                                                                                                # the butts of her plates
            z = -102+4.83*i; t = (sh(z) if z > ZB else lo(z))-.36
            if z < 101: F.tube([(s*(L.half(z, v)+.004), v, z) for v in [lerp(t, .9, k/5) for k in range(6)]], .015, 5, 'grey')
        for z in (88, 66, 31, 7, -24, -44, -62, -78, -96):                                                                                  # rungs up her side
            v = 1.0; h1 = (sh(z) if z > ZB else lo(z))-.25
            while v < h1: x = L.half(z, v); F.tube([(s*(x-.02), v, z-.2), (s*(x+.12), v, z-.2), (s*(x+.12), v, z+.2), (s*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for z in (94, 90.5, 87, 83.5, 80, 76, 72.6, 69, 64, 60.6, 57, 53, 49.6, 46, 43, 39, 35.6, 32, 28, 24.6, 21, 17, 13.6, 10, 5, 1.6, -2, -6, -9.6, -13, -18, -21.6, -27, -31, -34.6, -38, -42, -47, -51, -54.6, -58): scuttle(F, s, z, sh(z)-.9, .15)
        for z in (85, 78, 74, 67, 62, 55, 48, 41): scuttle(F, s, z, sh(z)-3.1, .15)
        for z in (-66.5, -69.6, -74, -77, -81, -85, -88, -92, -95.6): scuttle(F, s, z, lo(z)-.95, .15)
        for z in (80, 58, 40, 20, -4, -16, -33, -48, -60, -72, -90): t = (sh(z) if z > ZB else lo(z))-.45; F.tube([(s*(L.half(z, t)-.05), t, z)]+[(s*(L.half(z, v)+.06), v, z) for v in [lerp(t-.1, 1.0, k/6) for k in range(7)]], .045, 6, 'grey')
        one_anchor(F, s, 97.4, 4.9, 1.1)
        for z0, z1 in ((45, 33.5), (-22, -32)):                                                                                             # her boat booms, housed along her side
            y = lambda z: sh(z)-.62; q = [(s*(L.half(z, y(z))+.2), y(z), z) for z in [lerp(z0, z1, i/6) for i in range(7)]]; F.tube(q, .1, 10, 'grey'); [F.cube(.34, .1, .14, a-s*.1, b-.14, c, 'grey') for a, b, c in q[::3]]
        z0, z1 = -3.0, -9.0; x, v = s*(ME(-6)+.42), sh(-6)-.6; F.stairs((x, v-.05, z0), (x, v+.03, z1), .7); [F.beam((s*(ME(e)-.25), v-.14, e), (x+s*.36, v-.11, e), .08, .1, 'grey') for e in (z0-.4, (z0+z1)/2, z1+.4)]                 # her ladder triced up
    # the end of her forecastle deck: a wall from side to side, on the slant at her sides, a house going on aft along her middle
    E = P('Break'); out.append(E); xs = [lerp(-1, 1, i/16) for i in range(17)]; V = [(L.half(ZB, y)*u*.999, y if j else Q(L.half(ZB, y)*u, ZB)-.1, ZB) for j, y in enumerate([lerp(FM(ZB)-.1, FC(ZB)-.02, i/6) for i in range(7)]) for u in xs]; V[6*17:] = [(x, U(x, ZB+.01), z) for x, y, z in V[6*17:]]
    E.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(6) for i in range(16)], 'grey'); E.tube([(x, U(x, ZB+.01)+.01, ZB) for x in [lerp(-1, 1, i/16)*(ME(ZB+.1)) for i in range(17)]], .055, 6, 'grey')
    o = [(.4, -73.2), (1.6, -73.0), (2.1, -72.4), (2.25, ZB)]; h = FC(ZB)-.02; E.prism(mirror(o), lambda x, z: Q(x, z)-.05, h, 'grey', top=False, bottom=False); deck_plate(E, mirror(o[:-1]+[(2.25, ZB+.05)]), h+.02, .1); ports(E, o[3], o[2], h-.85, (.2, .5, .8), .14); doors(E, o[3], o[2], Q(2, -69)+.1, (.35,), .62, 1.5); pipe_rail(E, both([(2.2, ZB-.3), (2.05, -72.3), (1.55, -72.95)])[0:6] if False else mirror([(2.2, ZB-.3), (2.05, -72.3), (1.55, -72.95), (.4, -73.1)]), h+.02, every=1.4)
    for k in range(3): float_(E, 0, h+.05+.36*k, -69.6, 1.5, 2.4)
    for s in (1, -1):
        E.stairs((s*3.3, Q(3.3, ZB-2.2), ZB-2.2), (s*3.3, U(3.3, ZB+.1), ZB+.02), .74); [E.door(s*x, Q(x, ZB)+.12, ZB-.01, 'z-', .66, 1.5) for x in (4.9, 8.0)]; [E.port(s*x, Q(x, ZB)+1.5, ZB-.01, 'z-', .14) for x in (6.0, 7.0)]
        pipe_rail(E, side([(9.7, ZB+.15), (3.8, ZB+.15)], s), U, every=1.4); pipe_rail(E, side([(2.8, ZB+.15), (2.3, ZB+.15)], s), U, every=1.4)


# ---- her forecastle -----------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 76.0, 96.6
    for x, z0, zc_ in ((1.7, zh, zc), (-1.7, zh, zc), (0, 98.4, 79.6)):                                                                      # three cables, a capstan to each
        n = 26; xh = x*2.0; f = lambda t: (lerp(xh, x, t), lerp(z0, zc_+1.1, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.14, f(i/n)[1]) for i in range(n+1)]+[(x, U(x, zc_)+.5, zc_+.66)], .095); winch(F, x, zc_, .64); F.cable([(x*.7+.5*(x == 0), U(x, zc_)+.45, zc_+.1), (x*.6+.5*(x == 0), U(x, zc_)+.2, zc_-1.0), (x*.6+.5*(x == 0), U(x, zc_)+.1, zc_-1.9)], .095)
        F.lathe([(.66, 0), (.66, .16), (.5, .32), (.36, .32), (.34, .02), (0, .02)], xh, U(xh, z0), z0+.15, 'y', 26, 'grey'); [F.box(.5, .28, .95, f(t)[0], U(*f(t))+.16, f(t)[1], .04, 'grey') for t in (.3, .6)]; F.lathe([(.4, 0), (.4, .14), (.3, .2), (0, .2)], x*.6+.5*(x == 0), U(x, zc_-2), zc_-2.0, 'y', 20, 'grey')
    for s in (1, -1):
        for x, z, r, h in ((1.0, 101.6, .28, .7), (2.3, 92.0, .32, .75), (3.6, 88.0, .3, .7), (4.6, 82.4, .32, .75), (2.6, 84.0, .3, .7), (5.2, 75.0, .34, .8), (3.2, 72.4, .32, .75), (6.6, 68.0, .34, .8), (7.4, 60.4, .34, .8), (6.2, 55.6, .36, .85), (7.2, 52.4, .34, .8), (5.6, 44.4, .34, .8), (8.8, 42.4, .36, .85), (6.9, 38.0, .34, .8), (9.6, 33.6, .34, .8), (6.0, 33.4, .34, .8)): fungo(F, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((2.0, 95.4, .8, 1.0), (4.4, 78.4, .85, 1.2), (7.0, 64.2, .85, 1.2), (8.6, 46.6, .85, 1.2), (9.4, 37.0, .85, 1.2)): hatch(F, s*x, U(x, z)+.02, z, w, l)
        for x, z, a in ((5.6, 79.6, .3), (8.2, 57.0, .3), (9.8, 41.0, pi/2)): hosereel(F, s*x, U(x, z)+.02, z, s*a, .4, .62)
        q = side([(11.2, 37.4), (6.3, 39.9), (4.3, 40.2)][::1], s); F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+.5, .05); F.tube([(a, U(a, b)+.5, b) for a, b in q], .04, 5, 'grey'); [F.rod((s*(4.4+.5*k), U(4.5, 42)+.55, 42.2), (s*(10.4+.5*k), U(10.5, 42)+.3, 42.6), .06, 6, 'grey') for k in ()]
        cable_drum(F, s*2.3, U(2.3, 58), 58.0, 0, .55, .8); cable_drum(F, s*3.5, U(3.5, 56.2), 56.2, 0, .55, .8); whaler(F, s*9.25, U(9.2, 52), 51.9, s*.16, 5.0)
        for x, z in ((8.9, 44.9), (7.6, 32.3)): coil(F, s*x, U(x, z)+.02, z, s*.3, .8) if z > 40 else None
        # her breakwater: two wings swept aft from her middle line, knees behind
        q = side([(7.6, 66.6), (4.6, 68.7), (1.6, 70.5), (.02, 71.2)], s); hh = .8; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .05); F.tube([(a, U(a, b)+hh, b) for a, b in q], .045, 6, 'grey')
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.2, .7): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.03)); F.side([(0, 0), (0, hh-.05), (-.1, hh-.05), (-.65, .05), (-.65, 0)], .04, 0, mat='grey'); F.pop()
        x, z = 4.4, 64.1; F.lathe([(1.45, -.06), (1.45, .02), (1.38, .05), (0, .05)], s*x, U(x, z)-.02, z, 'y', 40, 'grey'); F.locker(s*(x+1.9), U(x+1.9, z)+.02, z-.9, .9, .7, .5, s*.3, 'grey'); F.locker(s*(x-1.9), U(x-1.9, z)+.02, z-1.2, .9, .7, .5, 0, 'grey')
        for x, z in ((7.5, 62.6), (9.7, 47.0)): F.push(T(s*x, U(x, z)+.02, z) @ RY(s*.2)); [F.lathe([(.16, 0), (.18, .03), (.18, .5), (.14, .58), (0, .6)], .4*k, 0, 0, 'y', 12, 'canvas') for k in (-1, 0, 1)]; F.pop()
    for z, w, l in ((91.0, .9, 1.2), (87.0, .9, 1.1), (64.6, 1.0, 1.4), (41.9, 1.0, 1.0)): hatch(F, 0, U(0, z)+.02, z, w, l)
    K_.lines(F, fr(104.0), fr(-.8), 1.8); K_.lines(F, fr(-10.6), fr(ZB+.6), 1.8); K_.gear(F, tuple(fr(z) for z in (98.0, 86.0, 71.6, 53.4, 29.4, 5.4, -25.4, -44.6, -60.4)), tuple(fr(z) for z in (83.0, 69.4, 51.6, 27.6, -27.6, -58.2)), (), nets=(), rafts=())
    b = U(0, 104.6); F.tube([(0, b, 104.6), (0, b+6.0, 105.4)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .1), (0, .13)], 0, b+6.0, 105.4, 'y', 10, 'grey'); [F.rod((q*.5, U(.5, 103.4), 103.5), (0, b+2.4, 104.95), .028, 5, 'grey') for q in (-1, 1)]


def whaler(p, x, y, z, yaw=0.0, L_=6.4):
    """An open whaler griped down in her chocks: thwarts, oars, a coaming of planks."""
    us.chocks(p, x, y, z, L_, L_*.27, .7, yaw, .3) if hasattr(us, 'chocks') else cradle(p, x, y, z, L_*.7, .35); p.push(T(x, y+.32, z) @ RY(yaw) @ Matrix.Scale(L_/8.2, 4)); p.whaleboat(0, 0, 0, yaw=0, cover=False, gripes=(-2.2, 2.2)); p.pop()


# ---- what her guns stand on --------------------------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        r = (3.95, 4.06, 4.24)[i]; y0 = FC(z); v = y1-.02; A.lathe([(r+.3, y0-.3), (r+.3, y0+.14), (r+.2, y0+.2), (r, y0+.22), (r, v-.06), (r-.06, v), (0, v)], 0, 0, z, 'y', 72, 'grey'); A.bolts(44, r+.2, 0, y0+.18, z, r=.028)
        if i == 0: continue
        for y in (lerp(y0, v, .55),): A.ring(r+.006, .02, 0, y, z, 'y', 72, 5, 'grey')
        for a in [2*pi*k/10 for k in range(10)]: A.push(T(0, 0, z) @ RY(a)); A.tube([(0, y0+.2, r+.006), (0, v-.1, r+.006)], .016, 4, 'grey'); A.pop()
        for s in (1, -1):
            A.push(T(0, 0, z) @ RY(s*(1.15 if i == 1 else 2.0))); A.rungs(0, y0+.4, v-.2, r, 'z+', .38, .33, .11); A.pop(); A.push(T(0, 0, z) @ RY(s*.75)); A.door(0, y0+.26, r, 'z+', .62, 1.5) if i == 1 else A.box(.6, .5, .12, 0, y0+.9, r+.02, .03, 'grey'); A.pop()
            A.push(T(0, 0, z) @ RY(s*2.0)); A.box(.36, .5, .24, 0, y0+1.3, r+.1, .03, 'grey') if i == 1 else None; A.pop()
    for s in (1, -1):
        for x, z, _ in S152: y = U(x, z); A.lathe([(3.1, y-.3), (3.1, y+.06), (2.96, y+.11), (2.8, y+.12), (2.8, y+.3), (0, y+.3)], s*x, 0, z, 'y', 60, 'grey'); A.bolts(36, 2.97, s*x, y+.1, z, r=.022)
        for x, z, _ in H90: y = U(x, z); A.lathe([(2.38, y-.3), (2.38, y+.1), (2.26, y+.17), (2.15, y+.18), (2.15, y+.28), (0, y+.28)], s*x, 0, z, 'y', 52, 'grey'); A.bolts(30, 2.27, s*x, y+.15, z, r=.02)
        for (x, z), d in (((9.41, 9.69), -3.1), ((9.64, -15.4), 3.1), ((9.22, -33.7), 3.1)): A.locker(s*x, U(x, z+d)+.02, z+d, 1.3, .85, .6, 0, 'grey'); A.locker(s*(x-1.6), U(x-1.6, z+d)+.02, z+d, 1.1, .85, .6, 0, 'grey')


# ---- the long house she carries everything on -------------------------------------------------------------------------------------------------------
HO = [(1.0, -50.6), (1.8, -49.6), (3.0, -45.6), (4.4, -38.6), (5.4, -29.0), (6.35, -22.0), (6.4, -14.0), (6.4, 3.0), (5.9, 8.0), (5.45, 12.8), (4.3, 17.0), (3.6, 19.6), (3.45, 28.0), (2.9, 31.4)]
def long_house(out):
    A = P('House'); out.append(A); foot = lambda x, z: U(x, z); storey(A, HO, 5.6, HR, {3: (.5,), 4: (.25, .75), 6: (.22, .8), 8: (.5,)}, None, None, 1.7, .12, foot=foot)
    for s in (1, -1):
        for i, t in ((2, .35), (2, .75), (3, .2), (3, .82), (4, .5), (5, .3), (5, .7), (6, .07), (6, .42), (6, .62), (6, .94), (7, .4), (7, .72), (8, .2)): x, z, w = wallspot(HO[i], HO[i+1], t); A.push(T(s*x, 7.7, z) @ RY(s*w)); A.port(0, 0, .0, 'z+', .15); A.pop()
        for i, t, w_ in ((5, .5, 1.8), (6, .32, 2.2), (6, .7, 2.2), (4, .62, 1.3)):                                                              # roller shutters and louvres, in frames
            x, z, w = wallspot(HO[i], HO[i+1], t); A.push(T(s*x, U(x, z)+.98, z) @ RY(s*w)); A.box(w_, 1.5, .08, 0, 0, .01, .03, 'grey'); [A.cube(w_-.2, .05, .05, 0, -.62+.155*k, .06, 'grey' if i == 6 else 'dark') for k in range(9)]; A.pop()
        for z, y in ((30.0, 7.5), (21.6, 7.2)): pass
        x, z, w = wallspot(HO[11], HO[12], .86); A.push(T(s*x, 7.5, z) @ RY(s*w)); A.box(1.7, 1.25, .08, 0, 0, .01, .03, 'grey'); [A.cube(1.4, .16, .04, 0, -.36+.36*k, .05, 'black') for k in range(3)]; A.pop()
        for z, x in ((-27.0, 5.6), (12.0, 5.5)): A.stairs((s*(x+.5), U(x+.5, z-2.2), z-2.2), (s*(x+.5), HR, z), .66); [A.box(.85, .05, .85, s*(x+.5), HR-.02, z+.38, .01, 'grey') for z, x in ((-27.0, 5.6), (12.0, 5.5))]
        pipe_rail(A, side([(1.75, -49.5), (2.95, -45.5), (4.35, -38.5), (5.3, -29.2)], s), HR, every=1.5); pipe_rail(A, side([(5.75, -26.4), (6.27, -22.0), (6.32, -14.0), (6.32, -9.6)], s), HR, every=1.6); pipe_rail(A, side([(6.32, .6), (6.32, 3.0), (5.85, 7.6)], s), HR, every=1.6)
        # the rafts on their trestles before her bridge, one pile a side
        for x, z in ((1.9, 29.6),): [A.beam((s*(x+a), HR, z+b), (s*(x+a), HR+.5, z+b), .06, .06, 'grey') for a in (-.5, .5) for b in (-.7, .7)]; [float_(A, s*x, HR+.5+.36*k, z, 1.35, 2.0) for k in range(3)]
        for x, z, n in ((1.75, -4.6, 1), (4.9, -8.0, 2)): [float_(A, s*x, HR+.04+.36*k, z, 2.5, 2.4) for k in range(n)]
        for x, z, r, h in ((4.9, 2.6, .34, .8), (3.5, -2.4, .32, .75), (3.4, -7.9, .36, .85), (5.4, -12.0, .34, .8), (3.0, -12.4, .32, .75), (5.2, -25.2, .34, .8), (4.0, -36.0, .32, .75), (1.9, -41.9+.0, .3, .7)): fungo(A, s*x, HR, z, r, h)
        hatch(A, s*3.3, HR+.01, -9.8, .9, 1.3); hosereel(A, s*5.6, HR+.01, -9.6, s*pi/2, .36, .56); A.locker(s*4.6, HR+.01, -11.0, 1.2, .8, .5, 0, 'grey'); cowl(A, s*1.6, HR, -12.2, pi, .3, 1.5); cowl(A, s*1.2, HR, 1.4, pi, .3, 1.5); coil(A, s*5.5, HR+.01, -14.8, 0, .75)
        x, v, z, _ = A37[2]; A.lathe([(1.45, HR-.02), (1.45, HR+.06), (1.36, HR+.11), (0, HR+.11)], s*x, 0, z, 'y', 40, 'grey')
    for x, z in ((0, -1.2), (0, -8.2), (0, -10.9), (2.9, -14.9-.0), (-2.9, -14.9)): skylight(A, x, HR, z, 1.5, 2.0)


def skylight(A, x, y, z, w, l):
    """A skylight over her machinery: a low coaming, two leaves laid back against each other, round lights in them."""
    A.box(w, .5, l, x, y+.24, z, .03, 'grey'); a = math.atan2(.34, w/2)
    for q in (-1, 1):
        with A.at(T(x+q*w*.25, y+.67, z) @ RZ(-q*a)): A.box(w*.55, .06, l*.96, 0, 0, 0, .015, 'grey'); [A.lathe([(.15, 0), (.15, .04), (.11, .05), (0, .045)], 0, .03, e*l*.3, 'y', 12, 'glass') for e in (-1, 0, 1)]
        A.add([(x-w/2, y+.49, z+q*l*.47), (x+w/2, y+.49, z+q*l*.47), (x, y+.82, z+q*l*.47)], [(0, 1, 2) if q > 0 else (1, 0, 2)], 'grey')


# ---- her bridge ------------------------------------------------------------------------------------------------------------------------------------
RL, RU = 3.8, 3.77
LOW = arc(0, BZ, RL, 0, 1.42, 16)+[(4.0, 23.95), (4.5, 23.7), (5.2, 21.6), (5.3, 19.6), (5.0, 17.9), (4.86, 17.2)]                            # the edge of her lower walk, from ahead round to port
UPP = arc(0, BZ, RU, 0, 1.5, 16)+[(3.78, 23.4), (3.66, 21.0), (3.5, 18.6)]                                                                     # her upper bridge's
WING = [(4.86, 17.2), (4.92, 14.0), (5.35, 12.3), (6.0, 11.9), (6.55, 11.2), (6.62, 10.2), (6.3, 9.0), (5.6, 8.2), (4.6, 7.8), (3.6, 7.9)]     # her wing's planking, the round of the 20 mm's place at its end
PLNK = [(3.5, 18.6), (3.1, 16.6), (2.62, 14.5)]                                                                                              # her upper bridge's planked after part
def bridge(out):
    A = P('Bridge'); out.append(A); rev = lambda q: q[::-1]
    round_(A, 0, BZ, [(3.3, HR-.02), (3.3, HR+.12), (3.2, HR+.2), (3.2, B1)], 72, beads=((3.2, 10.3),))                                        # the drum at its foot
    # the plates of her lower side, sheer from her deck up to the walk: in to her house ahead, its after end across
    S_ = [(3.5, 23.9), (4.45, 21.9), (5.22, 19.6)]
    for s in (1, -1):
        q = side(rev(S_), s); A.wall(q, lambda x, z: U(x, z)-.06, B1+.1, .06); A.tube([(x, U(x, z)+.05, z) for x, z in q], .05, 5, 'grey'); A.tube([(s*5.22, U(5.2, 19.6), 19.6), (s*5.22, B1, 19.6)], .045, 6, 'grey'); A.wall([(s*5.22, 19.6), (s*3.2, 19.6)], lambda x, z: U(x, z)-.06, B1+.1, .05); A.wall([(s*3.5, 23.9), (s*2.9, 24.6)], lambda x, z: U(x, z)-.06, B1+.1, .05)
        for a, b in zip(S_, S_[1:]):
            A.tube([(s*a[0], U(*a), a[1]), (s*a[0], B1, a[1])], .03, 5, 'grey'); ports(A, b, a, 11.72, (.3, .75), .17, (s,)); ports(A, b, a, 9.75, (.2, .8), .17, (s,)); ports(A, b, a, 7.6, (.3,), .15, (s,))
            for y in (10.7, 8.5): A.tube([(s*(a[0]+.01), y, a[1]), (s*(b[0]+.01), y, b[1])], .018, 4, 'grey')
        x, z, w = wallspot(S_[2], S_[1], .16); A.push(T(s*x, 0, z) @ RY(s*w)); A.rungs(0, 6.9, B1-.1, .03, 'z+', .36, .33, .11); A.pop(); louvre(A, s, 5.0, 7.4, 20.3, .0, .0, 2) if False else None; A.door(s*4.2, U(4.2, 19.6)+.12, 19.57, 'z-', .66, 1.5); A.port(s*4.2, 10.6, 19.57, 'z-', .15)
    # the lower walk: its floor, the sloped plates under its edge, its bulwark, the wall with its windows
    fl = mirror(rev(LOW+[(3.3, 17.2)]))if False else both(rev(LOW)[0:])[::1]; fl = [(x, z) for x, z in rev(LOW)]+[(-x, z) for x, z in LOW if x > 1e-6]; A.prism(fl, B1, B1+.1, 'grey', top=False); A.prism(fl, B1+.1, B1+.102, 'deck', bottom=False)
    n = 30; C_ = [[(r*math.sin(a), y, BZ+r*math.cos(a)) for a in [lerp(-1.42, 1.42, i/n) for i in range(n+1)]] for r, y in ((3.21, B1-.62), (3.5, B1-.34), (RL, B1+.06))]; A.add([p for r in C_ for p in r], [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(2) for i in range(n)], 'grey')
    full = [(-x, z) for x, z in rev(LOW[1:])]+LOW; bulwark(A, full, B1+.04, 13.84); A.wall(outset(full[::-1], .018), 13.1, 13.16, .02)
    wl = 3.16; A.lathe([(wl, B1+.1), (wl, B2)], 0, 0, BZ, 'y', 64, 'grey', -pi/2 if False else 0, 2*pi); panes(A, 0, BZ, wl+.01, wl+.01, 13.2, 13.95, [-1.32+.24*k for k in range(12)], .46)
    L2 = [(3.16, 24.4), (3.72, 23.5), (3.62, 21.0), (3.46, 18.6)]                                                                          # the wall along the walk, under her upper bridge's side
    for s in (1, -1):
        A.wall(side(rev(L2), s), B1+.1, B2, .05); A.tube([(s*x, B1+.16, z) for x, z in L2], .03, 5, 'grey'); A.push(T(s*3.66, B1+.12, 22.2) @ RY(s*(pi/2+.04))); A.door(0, 0, .02, 'z+', .62, 1.55); A.box(.95, .44, .22, 1.6, 1.55, .1, .03, 'grey'); [A.cube(.1, .44, .03, 1.2+.2*k, 1.55, .22, 'dark') for k in range(5)]; A.pop()
        for z in (19.3, 20.6): A.push(T(s*3.57, 13.6, z) @ RY(s*(pi/2+.06))); A.port(0, 0, .03, 'z+', .15); A.pop()
        for (x, z), a in zip(((4.4, 21.5), (4.62, 20.45), (4.66, 19.4), (4.55, 18.35)), (.95, 1.1, 1.5, 1.65)): A.lathe([(.3, 0), (.24, .1), (.24, 1.14), (.42, 1.3), (0, 1.3)], s*x, B1+.1, z, 'y', 20, 'grey'); casked(A, s*x, B1+1.38, z, s*a)
        glasses(A, s*4.1, B1+.1, 23.0, s*.9, .11)
    # her upper bridge: floor, the slope under it, its bulwark, the drum with a row of ports, the planked part aft
    fu = [(x, z) for x, z in rev(UPP)]+[(-x, z) for x, z in UPP if x > 1e-6]; A.prism(fu, B2-.06, B2, 'grey', top=False); A.prism(fu, B2, B2+.002, 'deck', bottom=False); C_ = [[(r*math.sin(a), y, BZ+r*math.cos(a)) for a in [lerp(-1.5, 1.5, i/n) for i in range(n+1)]] for r, y in ((3.18, B2-.42), (RU, B2-.02))]; A.add([p for r in C_ for p in r], [(i, i+1, n+2+i, n+1+i) for i in range(n)], 'grey')
    fq = [(-x, z) for x, z in rev(UPP[1:])]+UPP; bulwark(A, fq, B2-.04, 16.05); A.lathe([(2.69, B2), (2.69, B3-.1), (2.8, B3-.06), (2.8, B3), (0, B3)], 0, 0, BZ, 'y', 64, 'grey'); A.lathe([(2.72, B3+.002), (0, B3+.002)], 0, 0, BZ, 'y', 64, 'deck'); panes(A, 0, BZ, 2.7, 2.7, 15.62, 16.2, [-1.9+.2714*k for k in range(15)], .4); pipe_rail(A, [(x, z) for x, z in arc(0, BZ, 2.72, -2.6, 2.6, 26)], B3, every=1.1)
    roundhouse(A, BZ, B3, 19.3, 1.79); A.stairs((0, UP, 20.2), (0, B3, 21.95), .62)
    pl = [(3.46, 21.8)]+PLNK; f_ = [(x, z) for x, z in rev(pl)]; A.prism(mirror(f_), UP-.08, UP, 'grey', top=False); A.prism(mirror(f_), UP, UP+.002, 'wood', bottom=False)
    A.wall(mirror([(2.9, 21.8), (2.69, 22.2)])[1:3] if False else [(-3.4, 21.8), (3.4, 21.8)], B2, UP, .05)
    for s in (1, -1):
        q = side(rev(PLNK), s); A.wall(q, B1+.1, UP, .05); A.tube([(x, UP-.02, z) for x, z in q], .05, 6, 'grey'); pipe_rail(A, side(rev([(3.42, 18.4), (3.04, 16.6), (2.56, 14.6)]), s), UP, every=1.3); A.push(T(s*2.95, B1+.12, 16.0) @ RY(s*(pi/2+.24))); A.door(0, 0, .02, 'z+', .62, 1.55); A.port(1.1, 1.5, .03, 'z+', .14); A.pop()
        glasses(A, s*2.9, UP, 16.3, s*1.5, .12); glasses(A, s*2.5, UP, 21.3, s*1.2, .1); stand_box(A, s*1.5, UP, 21.2, 0, 1); stand_box(A, s*.8, UP, 21.3, 0, 0); voicepipes(A, s*1.9, UP, 20.3, s*.6, 3)
        A.wall(side([(2.9, 21.9), (3.0, 20.2)], s), UP, UP+1.5, .05); A.tube([(s*2.9, UP+1.5, 21.9), (s*3.0, UP+1.5, 20.2)], .04, 6, 'grey')
        for k in range(3): A.box(.5, .8, .3, s*(1.2+.55*k), UP+.42, 14.85, .04, 'canvas')                                                          # the flag lockers by its after rail
    A.wall(mirror([(2.62, 14.5)]), B1+.1, UP, .05); pipe_rail(A, [(-2.55, 14.55), (2.55, 14.55)], UP, every=1.3); A.door(0, B1+.12, 14.47, 'z-', .66, 1.55); stand_box(A, 0, UP, 21.35, 0, 2)
    A.wall([(-4.84, 17.24), (-3.3, 17.24)], B1, WG, .05); A.wall([(3.3, 17.24), (4.84, 17.24)], B1, WG, .05)
    # her wings: planked, the wall under them from her house's roof, the round end for the 20 mm
    wg = [(x, z) for x, z in rev(WING)]; wp = wg+[(2.6, 17.2), (2.6, 10.0), (3.4, 8.4)]
    for s in (1, -1):
        q = side(wp, s); A.prism(q, WG-.12, WG, 'grey', top=False); A.prism(q, WG, WG+.002, 'wood', bottom=False); A.tube([(x, WG-.04, z) for x, z in side(wg, s)], .06, 6, 'grey')
        u = [(3.4, 8.6), (4.6, 8.35), (5.3, 8.8), (5.75, 9.6), (5.75, 10.6), (5.3, 11.5), (4.5, 12.4), (3.5, 13.2), (3.0, 14.4), (3.0, 19.6)]; A.wall(side(u, s), HR-.02, WG-.1, .05); A.tube([(x, HR+.06, z) for x, z in side(u, s)], .04, 5, 'grey')
        for y in (10.0, 11.3): A.tube([(x*1.002, y, z) for x, z in side(u, s)], .016, 4, 'grey')
        for (a, b), t, y in (((u[3], u[4]), .5, 11.6), ((u[2], u[3]), .5, 10.3), ((u[5], u[6]), .4, 11.6), ((u[8], u[9]), .3, 10.9), ((u[8], u[9]), .7, 10.9), ((u[6], u[7]), .5, 10.3)): ports(A, a, b, y, (t,), .15, (s,))
        doors(A, u[3], u[4], HR+.1, (.5,), .6, 1.5, (s,)); doors(A, u[8], u[9], HR+.1, (.15,), .6, 1.5, (s,)); [bracket(A, (s*a, b), (s*c, d), WG-.12, .9, .05) for a, b, c, d in ((3.02, 16.4, 4.8, 16.4), (3.02, 14.8, 4.82, 14.8), (4.2, 12.7, 5.0, 13.3))]
        pipe_rail(A, side(rev([(4.8, 17.0), (4.84, 14.0), (5.3, 12.35), (5.98, 11.95)]), s), WG, every=1.3); x, _, z, _ = A20[0]; rr = ring_of(x+.0, z-.8, 1.72, n=30); q_ = [(a, b) for a, b in rev(WING[3:9])]; A.wall(side([(a*.995, b) for a, b in q_], s), WG, WG+.55, .03); A.tube([(a, WG+.55, b) for a, b in side([(a*.995, b) for a, b in q_], s)], .035, 5, 'grey')
        glasses(A, s*4.3, WG, 15.9, s*1.4, .12); glasses(A, s*4.4, WG, 13.4, s*1.7, .1); stand_box(A, s*3.4, WG, 15.2, s*1.5, 1); voicepipes(A, s*3.1, WG, 13.6, s*1.5, 3); casked(A, s*3.5, WG, 12.3, s*2.0); A.locker(s*3.0, WG, 11.0, 1.1, .8, .5, pi/2, 'grey'); A.lathe([(.34, 0), (.36, .04), (.36, .7), (.3, .78), (0, .8)], s*4.3, WG, 12.2, 'y', 16, 'grey')
    # the gun that stands in the crook of each wing
    for s in (1, -1):
        x, v, z, _ = A37[1]; round_(A, s*x, z, [(1.1, HR-.05), (1.1, HR-.0)], 40); b = U(x, z); A.lathe([(1.25, b-.1), (1.25, v-.55), (1.94, v-.12), (1.94, v-.02), (0, v-.02)], s*x, 0, z, 'y', 48, 'grey'); A.wall(ring_of(s*x, z, 1.92, n=40), v-.04, v+.34, .03, closed=True); A.ring(1.93, .03, s*x, v+.34, z, 'y', 40, 5, 'grey')
        for a in (.4, 1.3, 2.2): A.push(T(s*x, 0, z) @ RY(s*a)); A.side([(1.2, v-1.3), (1.86, v-.14), (1.2, v-.14)], .05, 0, mat='grey'); A.port(0, b+1.1, 1.25, 'z+', .13) if a == 1.3 else None; A.pop()


# ---- her tower --------------------------------------------------------------------------------------------------------------------------------------
def tower(out):
    A = P('Tower'); out.append(A); n = 48; z0, z1, z2, zg = 17.2, 16.9, 17.55, 17.85; ring = lambda r, y, z, x=1: [(x*r*math.sin(2*pi*i/n), y, z+r*math.cos(2*pi*i/n)) for i in range(n)]
    A.loft([ring(1.62, HR, z0), ring(1.56, UP, z0), ring(1.38, G0+.1, z1)], 'grey', caps=False); A.ring(1.6, .05, 0, UP+.06, z0, 'y', n, 6, 'grey')
    for y in (16.8, 18.6): r = lerp(1.56, 1.38, (y-UP)/5.45); A.ring(r+.004, .016, 0, y, lerp(z0, z1, (y-UP)/5.45), 'y', n, 4, 'grey')
    for s in (1, -1): A.push(T(0, 0, z0) @ RY(s*1.9)); A.door(0, UP+.1, 1.55, 'z+', .6, 1.55); A.port(.0, 18.0, 1.44, 'z+', .13); A.pop()
    A.push(T(0, 0, z0-.1) @ RY(pi)); A.rungs(0, UP+.3, 22.0, 1.5, 'z+', .38, .33, .14); A.pop()
    # the gallery: a round of plate that stands out ahead of the shaft, its windows raked out, a bulwark over them
    A.loft([ring(1.36, G0-.02, z1+.1), ring(2.1, G0, zg-.05), ring(2.23, G0+.1, zg), ring(2.34, 21.55, zg)], 'grey', caps=False); A.loft([ring(2.34, 21.55, zg), ring(2.48, 22.5, zg), ring(2.48, G1, zg)], 'grey', caps=False); aa = [s*(.2+.235*k) for s in (1, -1) for k in range(6)]; panes(A, 0, zg, 2.35, 2.47, 21.65, 22.42, aa, .42); A.ring(2.37, .03, 0, 21.55, zg, 'y', n, 5, 'grey')
    A.lathe([(2.48, G1), (0, G1)], 0, 0, zg, 'y', n, 'deck')
    wg = [(.8, 20.3), (1.7, 19.8), (2.35, 18.95), (2.62, 18.0), (2.72, 17.2), (3.6, 16.95), (4.9, 16.85), (5.45, 16.45), (5.68, 15.7), (5.68, 13.5), (5.4, 12.75), (4.8, 12.45), (2.6, 12.45), (1.6, 13.2)]; o = both(wg); o = o[::-1]              # the gallery's floor and its wings: one sheet, one bulwark
    A.prism(o, G1-.06, G1, 'grey', top=False); A.prism(o, G1, G1+.002, 'deck', bottom=False); lo, hi = o, [(x*1.03, (z-z2)*1.03+z2) for x, z in o]; m = len(o)
    A.add([(x, G1-.02, z) for x, z in lo]+[(x, G2-.05, z) for x, z in hi], [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)], 'grey'); A.add([(x*.985, G1, (z-z2)*.985+z2) for x, z in lo]+[(x*.985, G2-.05, (z-z2)*.985+z2) for x, z in hi], [(m+i, m+(i+1) % m, (i+1) % m, i) for i in range(m)], 'grey'); A.tube([(x*.993, G2-.04, (z-z2)*.993+z2) for x, z in hi], .055, 6, 'grey', closed=True); A.tube([(x, G1-.05, z) for x, z in lo], .035, 5, 'grey', closed=True)
    for s in (1, -1):                                                                                                                      # the knees that carry the wings, curved, in box plates from low on the shaft
        k = [(.95, 18.5), (1.25, 19.4), (1.75, 20.4), (2.6, 21.4), (3.8, 22.1), (5.3, G1-.05)]
        for z_, zi in ((16.55, 16.9), (14.3, 15.9)):
            a_ = [(s*x, y, lerp(zi, z_, min(1, (x-.95)/1.6))) for x, y in k]; b_ = [(s*(.7), 18.5, zi), (s*.7, G1-.05, zi), (s*5.2, G1-.05, z_)]; V = [tuple(Vector(p)+Vector((0, 0, e))) for e in (-.05, .05) for p in a_+[(s*2.6, G1-.05, z_), (s*.7, G1-.05, zi)]]; c = len(V)//2
            fc = [tuple(range(c)), tuple(range(2*c-1, c-1, -1))]+[(i, c+i, c+(i+1) % c, (i+1) % c) for i in range(c)]; A.add(V, fc if s > 0 else [f[::-1] for f in fc], 'grey')
        V = [(s*x, y, lerp(16.9, 16.55, min(1, (x-.95)/1.6))) for x, y in k]+[(s*x, y, lerp(15.9, 14.3, min(1, (x-.95)/1.6))) for x, y in k]; c = len(k); f = [(i, i+1, c+i+1, c+i) for i in range(c-1)]; A.add(V, f if s > 0 else [q[::-1] for q in f], 'grey'); [A.tube([V[e+i] for i in range(c)], .035, 5, 'grey') for e in (0, c)]
        A.lathe([(1.2, 0), (1.2, .1), (1.08, .2), (1.08, .74), (0, .74)], s*4.3, G1, 14.6, 'y', 36, 'grey'); casque(A, s*4.3, G1+.68, 14.6, s*pi/2, .98); A.rungs(s*1.6, UP+.3, 15, 15.6, 'z-', .3, .33, .1) if False else None
        glasses(A, s*1.9, G1+.02, 18.3, s*.9, .09); glasses(A, s*1.1, G1+.02, 19.1, s*.35, .09)
    # the small platform ahead of it: a fixed light at its nose, the direction finder's hoop
    q = [(.28, 22.9), (.85, 22.2), (1.35, 20.2), (1.5, 18.9)]; A.prism(both(q)[::-1], G1-.16, G1-.06, 'grey', top=False); A.prism(both(q)[::-1], G1-.06, G1-.058, 'deck', bottom=False); pipe_rail(A, [(-1.25, 20.5), (-.8, 22.15), (-.26, 22.8), (.26, 22.8), (.8, 22.15), (1.25, 20.5)], G1-.06, every=.9); A.side([(22.9, G1-.16), (19.7, G1-.9), (19.7, G1-.16)], .05, 0, mat='grey')
    A.beam((0, G1-.1, 22.8), (0, G1-.06, 23.4), .4, .05, 'grey'); A.lathe([(.16, 0), (.2, .06), (.24, .4), (.2, .44), (0, .45)], 0, G1-.05, 23.25, 'y', 14, 'white'); loop(A, 0, G1-.06, 22.1, .46, .9)
    # the upper shaft, ports in it, its rungs and the trunk behind, the round platform on its knees
    A.lathe([(1.3, G1), (1.3, G1+.1), (1.23, G1+.16), (1.23, DK)], 0, 0, TZ, 'y', 44, 'grey'); [A.tube([(math.sin(a)*1.235, G1+.2, TZ+math.cos(a)*1.235), (math.sin(a)*1.235, DK-.3, TZ+math.cos(a)*1.235)], .014, 4, 'grey') for a in (.9, 2.3, -.9, -2.3)]
    for s in (1, -1):
        for a in (1.35, 2.0): A.push(T(0, 0, TZ) @ RY(s*a)); A.port(0, 24.3, 1.23, 'z+', .13); A.port(0, 26.1, 1.23, 'z+', .13); A.pop()
        A.push(T(0, 0, TZ) @ RY(s*.6)); A.door(0, G1+.14, 1.23, 'z+', .5, 1.3) if s > 0 else A.lathe([(.3, 0), (.3, .12), (.2, .2), (0, .22)], 0, 24.4, 1.2, 'z', 16, 'grey'); A.pop()
    A.push(T(0, 0, TZ) @ RY(2.75)); A.rungs(0, G1+.3, DK-.2, 1.23, 'z+', .36, .33, .11); A.pop()
    A.box(1.5, 2.3, 1.2, 0, G1+1.16, 15.1, .06, 'grey'); A.box(.5, .24, .5, .3, G1+2.42, 15.1, .04, 'canvas'); A.door(0, G1+.12, 14.5, 'z-', .58, 1.4); A.tube([(-.6, G1, 14.35), (-.6, G1+2.6, 14.35), (-.6, G1+2.8, 14.6)], .05, 8, 'grey'); A.box(.6, 3.5, .5, 0, G1+1.8, 13.85, .05, 'grey')                                                           # the trunk up to the platform's after end
    pf = [(0.0, 19.3), (.95, 19.05), (1.7, 18.3), (1.95, 17.0), (1.8, 15.9), (1.5, 14.6), (1.5, 12.3)]; d = mirror([(x, z) for x, z in pf[::-1]]); A.prism(d, DK-.12, DK, 'grey', top=False); A.prism(d, DK, DK+.002, 'deck', bottom=False); pipe_rail(A, [(-1.45, 12.35)]+[(x*.97, z) for x, z in d if z > 12.5 and x < 0][::1]+[(0, 18.9)]+[(x*.97, z) for x, z in reversed(d) if z > 12.5 and x > 0]+[(1.45, 12.35)] if False else [(x*.97, z) for x, z in [(-1.5, 12.35), (-1.5, 14.6), (-1.8, 15.9), (-1.95, 17), (-1.7, 18.3), (-.95, 19.05), (0, 19.27), (.95, 19.05), (1.7, 18.3), (1.95, 17), (1.8, 15.9), (1.5, 14.6), (1.5, 12.35)]], DK, every=.9)
    for a in (0, .8, -.8, 1.6, -1.6): A.push(T(0, 0, TZ) @ RY(a)); A.side([(1.2, DK-.62), (1.85, DK-.12), (1.2, DK-.12)], .05, 0, mat='grey'); A.pop()
    for s in (1, -1):                                                                                                                      # the signal yards standing out on lattice from its after corners
        a, b = Vector((s*1.3, DK-.06, 14.2)), Vector((s*1.55, DK-.02, 10.4)); c = Vector((s*.9, DK-.9, 15.7)); A.tube([tuple(a), tuple(b)], .06, 6, 'grey'); A.tube([tuple(c), tuple(b)], .045, 6, 'grey'); [A.rod(tuple(a.lerp(b, t)), tuple(c.lerp(b, t+(.0 if i % 2 else .12))), .025, 5, 'grey') for i, t in enumerate((.05, .2, .35, .5, .65, .8))]; [A.box(.06, .14, .06, s*lerp(1.3, 1.55, t), DK-.2, lerp(14.2, 10.4, t), .01, 'dark') for t in (.62, .74, .86, .97)]
    # her main director: a house round ahead, square behind, the rangefinder's boxes low at its after corners, the mattress of its radar before it
    y0, y1 = 28.0, 29.98; A.lathe([(1.25, DK), (1.25, DK+.1), (1.2, DK+.16), (1.2, y0)], 0, 0, TZ, 'y', 44, 'grey'); A.ring(1.24, .03, 0, y0-.05, TZ, 'y', 44, 5, 'grey'); h = [(1.55, 15.0), (1.7, 15.6), (1.75, 17.4)]+[(1.75*math.cos(t), 17.4+1.5*math.sin(t)) for t in (.3, .6, .9, 1.2)]+[(0, 18.9)]; o = mirror(h); z_ = lambda q: (q-17)
    A.loft([[(x*k, y-.05*abs(x)/1.75*(y > 30), TZ+(z-TZ)*k) for x, z in o] for y, k in ((y0, .93), (y0+.1, 1), (y1-.14, 1), (y1, .93))], 'grey'); [A.tube([(x*1.004, y, TZ+(z-TZ)*1.004) for x, z in o], .018, 4, 'grey', closed=True) for y in (28.7, 29.4)]
    for s in (1, -1):
        A.box(1.6, 1.1, 1.15, s*2.35, 29.28, 15.95, .05, 'grey'); A.box(1.0, .7, 1.0, s*1.95, 28.4, 15.95, .05, 'grey'); [A.cube(.05, .7, .03, s*(2.15+.12*k), 29.28, 16.54, 'black') for k in (0, 1)]; A.cyl(.17, .06, s*2.85, 29.33, 16.54, 'z', 14, .01, 'grey'); A.cyl(.12, .03, s*2.85, 29.33, 16.58, 'z', 12, 0, 'glass'); A.cube(.03, .8, .8, s*3.16, 29.28, 15.95, 'grey')
        A.push(T(s*1.75, 0, 17.35) @ RY(s*pi/2)); A.rungs(0, y0+.15, y1-.2, 0, 'z+', .5, .36, .09); A.port(-.6, 29.65, 0, 'z+', .13); A.pop(); A.push(T(s*1.1, 29.65, 18.55) @ RY(s*.62)); A.port(0, 0, .03, 'z+', .13); A.pop(); A.door(s*.7, y0+.14, 14.99, 'z-', .5, 1.5)
    M_ = 19.55; g = lambda x, y: (x, y, M_+.12*((y-29.3)/1.3)); [A.rod(g(-2.55, y), g(2.55, y), .022, 4, 'rail') for y in [27.95+.33*k for k in range(9)]]; [A.rod(g(x, 27.95), g(x, 30.6), .018, 4, 'rail') for x in [-2.55+.34*k for k in range(16)]]; A.tube([g(-2.55, 27.95), g(2.55, 27.95), g(2.55, 30.6), g(-2.55, 30.6)], .04, 5, 'grey', closed=True)
    for y in (28.28, 29.1, 29.93): [A.rod((x, y, M_-.16), (x, y, M_+.3), .016, 4, 'rail') for x in [-2.38+.68*k for k in range(8)]]; [A.rod((x-.26, y, M_+.3), (x+.26, y, M_+.3), .018, 4, 'rail') for x in [-2.38+.68*k for k in range(8)]]
    for x, y in ((-1.2, 28.5), (1.2, 28.5), (-1.2, 29.7), (1.2, 29.7)): A.rod((x, y, 18.1), (x*1.1, y, M_), .045, 6, 'grey')
    A.lathe([(.28, 0), (.28, .14), (.2, .2), (0, .22)], .5, y1-.02, 16.4, 'y', 16, 'grey'); A.box(.6, .1, .6, -.6, y1, 16.6, .03, 'grey')


def foremast(out):
    A = P('Foremast'); out.append(A); at = pole(A, (0, DK-.1, 12.95), (0, 41.3, 12.35), lambda y: lerp(.27, .08, (y-DK)/14.4)); A.beam((0, DK-.06, 13.7), (0, DK-.06, 12.6), .8, .1, 'grey'); A.tube([(0, G1, 13.0), (0, DK, 12.95)], .28, 16, 'grey')
    yard_on(A, 34.5, at(34.5).z+.2, 4.95, .07); yard_on(A, 38.5, at(38.5).z+.15, 2.75, .05, (.5, .75)); [A.lathe([(.2, -.1), (.2, .1)], 0, y, at(y).z, 'y', 14, 'grey') for y in (34.5, 38.5, 32.4)]; A.push(T(0, 0, at(33).z) @ RY(pi)); A.rungs(0, DK+.4, 38.0, .2, 'z+', .3, .36, .05); A.pop()
    z = at(31.85).z; A.beam((0, 31.85, z+.1), (0, 31.85, z+1.1), .5, .05, 'grey'); A.side([(z+1.0, 31.83), (z+.1, 31.05), (z+.1, 31.83)], .04, 0, mat='grey'); A.lathe([(.16, 0), (.2, .08), (.2, .2), (.17, .22), (.17, .6), (.22, .64), (.2, .76), (0, .82)], 0, 31.87, z+.85, 'y', 14, 'grey'); A.lathe([(.06, 0), (.06, .3), (.12, .34), (0, .44)], 0, 41.25, 12.35, 'y', 10, 'grey')


# ---- her funnels ----------------------------------------------------------------------------------------------------------------------------------------
def trunk(A, z, rows, N=56):
    """What a funnel stands on: ovals (y, half-breadth, half-length, its middle's shift aft), beads where they meet."""
    R = [[(x, y, z-d+q) for x, q in rg.oval(a, b, N, .32)] for y, a, b, d in rows]; A.loft(R, 'grey', caps=False); [A.tube(r, .035, 5, 'grey', closed=True) for r in R]


def funnels(out):
    A = P('Funnels'); out.append(A)
    trunk(A, F1, [(HR-.02, 2.95, 5.35, .3), (HR+.5, 2.9, 5.3, .3), (10.6, 2.62, 4.8, .15), (12.5, 2.38, 4.3, 0), (12.95, 2.32, 4.15, 0), (13.15, 2.2, 3.75, 0), (13.6, 2.12, 3.46, 0)])
    rg.capped_funnel(A, F1, (2.05, 1.98), (3.4, 3.36), 13.0, 19.2, 21.95, 2.02, 3.5, hoops=5); trunk(A, F2, [(HR-.02, 3.25, 4.6, 0), (HR+.4, 3.2, 4.5, 0), (10.6, 3.0, 4.1, 0), (12.9, 2.75, 3.72, 0), (13.15, 2.4, 3.64, 0), (13.5, 2.03, 3.6, 0)]); rg.capped_funnel(A, F2, (1.98, 1.92), (3.56, 3.5), 12.9, 19.3, 22.0, 1.98, 3.62, hoops=5)
    for s in (1, -1):
        for z, y in ((3.6, 10.2), (7.6, 10.2)): A.push(T(s*2.76, y, z) @ RY(s*pi/2)); A.box(1.3, 1.1, .2, 0, 0, -.06, .03, 'grey'); [A.cube(1.1, .05, .05, 0, -.4+.2*k, .07, 'dark') for k in range(5)]; A.pop()
        for z in (-22.2, -18.2): A.push(T(s*3.02, 10.4, z) @ RY(s*pi/2)); A.box(1.1, 1.3, .24, 0, 0, -.06, .03, 'grey'); [A.cube(.9, .05, .05, 0, -.48+.19*k, .07, 'dark') for k in range(6)]; A.pop()
        # the directors on their cones by her fore funnel, a round pillar outboard under each
        x, z = 3.7, 7.7; y = 14.7; o = both([(1.9, 10.2), (3.2, 9.9), (4.7, 9.4), (5.25, 8.4), (5.25, 7.2), (4.6, 6.2), (3.2, 5.6), (1.9, 5.4)][:0]) or side([(1.9, 5.4), (3.2, 5.6), (4.6, 6.2), (5.25, 7.2), (5.25, 8.4), (4.7, 9.4), (3.2, 9.9), (1.9, 10.2)], s)
        A.prism(o, y-.12, y, 'grey', top=False); A.prism(o, y, y+.002, 'deck', bottom=False); pipe_rail(A, side([(2.3, 5.52), (3.2, 5.66), (4.55, 6.25), (5.18, 7.2), (5.18, 8.4), (4.65, 9.34), (3.2, 9.82), (2.3, 10.05)], s), y, every=1.1); A.lathe([(.72, WG-.1), (.72, WG+.3), (1.35, y-.14), (0, y-.14)], s*3.95, 0, 7.9, 'y', 32, 'grey'); A.lathe([(.36, HR), (.36, WG)], s*4.35, 0, 7.9, 'y', 20, 'grey'); A.lathe([(.5, HR), (.5, HR+.1), (.36, HR+.16)], s*4.35, 0, 7.9, 'y', 20, 'grey'); casque(A, s*x, y, z, s*pi/2, .8)
        # her lamps' platform higher up it, joined round her fore face
        q = side([(1.5, 3.6), (2.7, 4.2), (3.0, 5.2), (3.0, 7.0), (2.2, 9.4), (1.0, 10.4)], s); A.prism(q, 17.38, 17.5, 'grey', top=False); A.prism(q, 17.5, 17.502, 'deck', bottom=False); pipe_rail(A, side([(1.9, 3.7), (2.64, 4.25), (2.93, 5.2), (2.93, 7.0), (2.14, 9.34), (1.0, 10.3)], s), 17.5, every=1.0); [bracket(A, (s*1.9, z), (s*2.9, z), 17.38, .8, .05) for z in (5.0, 7.0)]
        # the 20 mm's places by the after funnel: one on her collar's shelf, one outboard of the kingpost
        q = side([(1.9, -22.6), (3.6, -22.4), (4.5, -21.6), (4.72, -20.1), (4.5, -18.7), (3.6, -17.8), (1.9, -17.6)], s); A.prism(q, 14.6, 14.72, 'grey', top=False); A.prism(q, 14.72, 14.722, 'deck', bottom=False); shield(A, side([(2.1, -22.5), (3.6, -22.35), (4.45, -21.6), (4.66, -20.1), (4.45, -18.7), (3.6, -17.86), (2.1, -17.7)], s), 14.66, 15.5, every=1.1); [bracket(A, (s*2.0, z), (s*4.2, z), 14.6, 1.3, .05) for z in (-21.6, -18.6)]
        x, v, z, _ = A20[2]; o = ring_of(s*(x+.0), z, 1.4, n=32); A.prism(o, v-.14, v-.02, 'grey', top=False); A.prism(o, v-.02, v-.018, 'deck', bottom=False); shield(A, o, v-.1, v+.42, closed=True, every=1.1); pipe_rail(A, [(a*1.0, b) for a, b in o if (a-s*x)*s > -.9], v, every=.8); [A.rod((s*(5.2+.5), v-2.2, z+e*.3), (s*(x+1.0), v-.14, z+e*.8), .06, 6, 'grey') for e in (-1, 1)]; A.beam((s*4.4, v-.2, z), (s*5.0, v-.2, z), .6, .1, 'grey')
        # the kingposts, a flat cap to each, the derrick's boom laid aft and up
        x, z = 5.2, -20.15; b = HR; A.lathe([(.95, b-.02), (.95, b+.14), (.72, b+.26), (.67, b+.5), (.64, 18.1), (.78, 18.2), (.84, 18.34), (.84, 18.5), (.7, 18.66), (0, 18.74)], s*x, 0, z, 'y', 32, 'grey'); [A.ring(.665, .025, s*x, y, z, 'y', 28, 5, 'grey') for y in (10.6, 12.6, 15.6, 17.0)]; A.push(T(s*x, 0, z) @ RY(s*1.2)); A.rungs(0, b+.5, 17.9, .66, 'z+', .34, .36, .1); A.pop()
        a_, b_ = Vector((s*5.9, 10.3, -20.6)), Vector((s*1.7, 18.2, -28.2)); A.tube([tuple(a_.lerp(b_, t)) for t in (0, .15, .5, .85, 1)], .15, 10, 'grey'); A.box(.5, .4, .5, *a_, .05, 'dark'); A.cyl(.2, .16, *b_, 'x', 14, .02, 'dark'); [A.rod((s*5.2+e, 18.3, -20.5), (b_.x+e*.3, b_.y+.1, b_.z+.1), .016, 4, 'rail') for e in (-.15, .15)]; A.tube([tuple(b_), (b_.x, b_.y-3.6, b_.z)], .016, 4, 'rail'); A.box(.16, .3, .16, b_.x, b_.y-3.7, b_.z, .02, 'dark')


# ---- her boats ------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        cradle(A, s*1.45, HR, -30.4, 8.2, .5); launch(A, s*1.45, HR+.45, -30.4, 8.8, 2.3, 1.35, cabin=s > 0, cover=s < 0); whaler(A, s*4.2, HR+.01, -31.4, s*.09, 6.6); whaler(A, s*(ME(-87.6)-1.3), Q(5, -87.6), -87.6, s*.2, 5.6)


# ---- her after tower and her mainmast ------------------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    A = P('After_Tower'); out.append(A); z = AT; round_(A, 0, z, [(1.9, HR-.02), (1.9, HR+.1), (1.6, HR+.22), (1.54, HR+.4), (1.54, 12.7), (2.3, 13.1), (2.38, 13.2), (2.38, 13.3), (0, 13.3)], 52, beads=((1.54, 11.2),)); A.lathe([(2.34, 13.302), (0, 13.302)], 0, 0, z, 'y', 48, 'deck'); pipe_rail(A, ring_of(0, z, 2.3, .25, 2*pi-.25, 28), 13.3, every=1.0); roundhouse(A, z, 13.3, 16.1, 1.79, pi)
    for s in (1, -1):
        x, v, zz, _ = A20[4]; o = ring_of(s*x, zz, 1.55, n=34); A.prism(o, v-.16, v-.02, 'grey', top=False); A.prism(o, v-.02, v-.018, 'deck', bottom=False); shield(A, o, v-.12, v+.85, closed=True, every=1.1); A.lathe([(.9, HR-.4), (.9, v-.6), (1.4, v-.16)], s*(x-.95), 0, zz, 'y', 30, 'grey'); A.beam((s*1.3, v-.1, zz), (s*2.2, v-.1, zz), 1.0, .1, 'grey')
        A.push(T(0, 0, z) @ RY(s*2.3)); A.door(0, HR+.45, 1.54, 'z+', .6, 1.5); A.pop(); A.push(T(0, 0, z) @ RY(s*.55)); A.port(0, 11.8, 1.54, 'z+', .13); A.pop()
    A.push(T(0, 0, z) @ RY(pi)); A.rungs(0, HR+.6, 13.1, 1.56, 'z+', .36, .33, .12); A.pop()
    B = P('Mainmast'); out.append(B); leg = lambda a, b, r0, r1: B.tube([tuple(Vector(a).lerp(Vector(b), i/4)) for i in range(5)], [lerp(r0, r1, i/4) for i in range(5)], 14, 'grey')
    at = pole(B, (0, 21.6, MM-.1), (0, 39.9, -41.5), lambda y: lerp(.3, .08, (y-21.6)/18.3))
    for s in (1, -1):
        a, b = (s*1.25, HR-.05, MM), (s*.22, 28.0, MM-.3); B.tube([tuple(Vector(a).lerp(Vector(b), i/6)) for i in range(7)], .3, 14, 'grey'); B.lathe([(.55, HR), (.55, HR+.1), (.36, HR+.22)], s*1.25, 0, MM, 'y', 20, 'grey'); B.tube([(s*.9, 13.5, -45.0), (s*.2, 24.6, MM-.5)], .17, 10, 'grey')
        # the shelf for a 20 mm on either side, carried off the legs
        x, v, zz, _ = A20[3]; o = ring_of(s*x, zz, 1.5, n=32); B.prism(o, v-.15, v-.02, 'grey', top=False); B.prism(o, v-.02, v-.018, 'deck', bottom=False); shield(B, o, v-.1, v+.85, closed=True, every=1.1)
        for e in (-.5, .5): B.tube([(s*.72, v-.12, MM-.1), (s*(x+e), v-.12, zz+.9)], .09, 8, 'grey'); B.tube([(s*.86, 14.9, MM-.05), (s*(x+e), v-.18, zz+.3)], .07, 8, 'grey')
    B.tube([(-3.4, 17.12, -44.0), (3.4, 17.12, -44.0)], .09, 8, 'grey'); [B.rod((-.9+.04*k, 11+2.6*k, MM), (.9-.04*k, 11+2.6*k, MM), .07, 6, 'grey') for k in range(5)]
    o = ring_of(0, MM-.3, 1.15, n=24); B.prism(o, 28.0, 28.1, 'grey', top=False); B.prism(o, 28.1, 28.102, 'deck', bottom=False); pipe_rail(B, ring_of(0, MM-.3, 1.1, n=14)+[ring_of(0, MM-.3, 1.1, n=14)[0]], 28.1, every=.8); yard_on(B, 27.9, MM+.3, 4.0, .07); yard_on(B, 33.5, at(33.5).z+.2, 2.8, .05, (.5, .75)); B.tube([(0, 30.6, MM-.6), (0, 33.6, MM-4.2)], .05, 8, 'grey'); B.lathe([(.06, 0), (.06, .3), (.12, .34), (0, .44)], 0, 39.85, -41.5, 'y', 10, 'grey'); B.push(T(0, 21.6, MM-.1) @ RX(math.atan((-41.5-MM+.1)/18.3))); B.rungs(0, 7.0, 15.9, .17, 'z+', .3, .36, .05); B.pop()


# ---- along her waist, her quarterdeck ------------------------------------------------------------------------------------------------------------------------------
def deck_gear(out):
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((11.0, 20.0, .34, .8), (7.4, 12.6, .34, .8), (11.8, 14.6, .32, .75), (11.4, -19.8, .34, .8), (8.2, -21.0, .36, .85), (7.0, -37.4, .34, .8), (10.6, -28.4, .34, .8), (10.4, -39.6, .34, .8), (5.6, -43.2, .32, .75), (10.0, -56.2, .34, .8), (5.6, -60.6, .34, .8), (8.6, -62.0, .32, .75)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((10.6, 17.2, .9, 1.3), (8.2, -25.0, .9, 1.3), (9.6, -42.8, .9, 1.3), (6.6, -56.9, .9, 1.3)): hatch(A, s*x, U(x, z)+.02, z, w, l)
        for x, z in ((12.0, 4.6), (11.9, -22.6), (10.9, -46.4)): hosereel(A, s*x, U(x, z)+.01, z, s*pi/2, .4, .62)
        cable_drum(A, s*8.6, U(8.6, -40.4), -40.0, .2*s, .6, .95); float_(A, s*10.6, U(10.6, -24.8)+.04, -25.4, 1.45, 2.3); float_(A, s*10.6, U(10.6, -24.8)+.4, -25.4, 1.45, 2.3); cowl(A, s*7.6, U(7.6, -12.6), -12.4, pi, .32, 1.6); coil(A, s*9.8, U(9.8, -58.4)+.01, -60.2, s*.2, .8)
    F = P('Quarterdeck'); out.append(F)
    for s in (1, -1):
        for x, z, r, h in ((3.4, -66.8, .32, .75), (8.6, -66.6, .32, .75), (2.6, -77.4, .34, .8), (6.3, -78.0, .32, .75), (1.8, -84.0, .32, .75), (4.0, -85.0, .32, .75), (2.4, -90.6, .32, .75), (3.4, -94.4, .3, .7), (1.6, -99.6, .3, .7)): fungo(F, s*x, Q(x, z), z, r, h)
        for x, z, w, l in ((2.2, -80.6, .9, 1.3), (3.0, -88.0, .85, 1.2)): hatch(F, s*x, Q(x, z)+.02, z, w, l)
        x, z = 6.15, -72.0; F.lathe([(1.75, -.06), (1.75, .0), (1.68, .03), (0, .03)], s*x, Q(x, z), z, 'y', 48, 'grey'); hosereel(F, s*5.2, Q(5.2, -84), -84.4, s*1.3, .38, .6); winch(F, s*1.5, -101.2, .62)
        x, z = 3.9, -81.0; F.lathe([(1.45, -.06), (1.45, .02), (1.38, .05), (0, .05)], s*x, Q(x, z)-.02, z, 'y', 40, 'grey'); F.locker(s*(x-1.9), Q(2, z)+.02, z+1.7, .9, .7, .5, 0, 'grey')
    F.lathe([(1.45, -.06), (1.45, .02), (1.38, .05), (0, .05)], 0, Q(0, -95)-.02, -95.0, 'y', 40, 'grey'); skylight(F, 0, Q(0, -76.4), -76.4, 1.7, 2.1); hatch(F, 0, Q(0, -86.4)+.02, -86.4, 1.3, 1.5); coil(F, 0, Q(0, -98.4)+.01, -98.4, 0, .8)
    K_.lines(F, fr(ZB-.5), fr(-100.4), 1.8); K_.gear(F, tuple(fr(z) for z in (-69.0, -79.0, -90.4, -99.2)), tuple(fr(z) for z in (-77.0, -92.6)), (), nets=(), rafts=())
    q = [(ME(z)-.12, z) for z in (-100.4, -102.4, -104.0, -105.2)]+[(0, -106.1)]; lines_on(F, q+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: Q(x, max(z, -105.8))-.01, every=1.2); v = Q(0, -104.8); F.tube([(0, v, -104.8), (0, v+8.0, -106.2)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .1), (0, .13)], 0, v+8.0, -106.2, 'y', 10, 'grey'); [F.rod((e*.5, v, -103.8), (0, v+2.6, -105.25), .026, 5, 'grey') for e in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w)
    def wire(a, b, sag=.0, r=.013, ins=(.05, .95)):
        A, B = Vector(a), Vector(b); n = 10; f = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([f(i/n) for i in range(n+1)], r, 4, 'rail')
        for t in ins: c = f(t); d = (B-A).normalized(); w.tube([c-d*.2, c+d*.2], .04, 6, 'dark')
    for s in (1, -1):
        for x in (4.7, 3.2): wire((s*x, 34.5, 12.7), (s*x*.8, 27.95, MM+.3), .6)
        wire((s*2.6, 38.5, 12.6), (s*2.6, 33.5, -41.0), .8); wire((s*4.9, 34.5, 12.7), (0, 38.5, 12.5), 0, ins=()); wire((0, 32.8, 12.7), (s*2.4, 17.5, 9.0), 0, ins=()); wire((s*3.9, 27.95, MM+.3), (s*1.0, Q(1, -92)+.1, -92.0), .3); wire((0, 38.8, -41.4), (0, Q(0, -104.8)+2.4, -105.2), .8) if s > 0 else None
        for k in range(4): w.rod((s*(1.45+.03*k), DK-.1, 11.9-.45*k), (s*(1.6+.3*k), UP+1.0, 14.75), .01, 4, 'rail')
    wire((0, 37.6, 12.6), (0, U(0, 103)+1.0, 102.6), 1.0)


PARTS = (underwater, on_side, forecastle, barbettes, long_house, bridge, tower, foremast, funnels, boats, after_tower, deck_gear, rigging)
