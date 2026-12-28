"""Steel Currents: Naval Battles. The carrier Graf Zeppelin as she was to be finished in 1943: a cruiser's clipper bow open
under the fore end of her flight deck, the deck flush on her sides from there aft, sixteen 15 cm in pairs behind round
shields in recesses low on her quarters, her bulges, and to starboard one long low island with a ball director at either
end of a great flat funnel and all her 10.5 cm in line with it.

She was launched and never finished. What is here is after the design as published and the photographs of her at Kiel,
Gotenhafen and Stettin: her sizes, her lifts, how many guns she was to have and roughly where; what no source settles is
the game's. Her lines are in grafzeppelin_lines.py. Metres: x to port, z ahead of her middle, y over her waterline. The game
lays her flight deck's planking, her lifts and her hangars' insides itself."""
from common import *
from hullform import FT
from grafzeppelin_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, raft_flat
from usn_battleship import side, light_shield
from decks import Deck
from kriegsmarine import *
import types, random
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, shield, capstan
import bearn as be, roma as ro
from hildebrand import lit
from hipper import raft, X_
from raiders import *
from beowulf import tub, lifebuoy_

K_ = Deck(L, .014); MD, ME = K_.MD, K_.ME
def on_(x, z): return MD(x, z)
bind = lambda f, **k: types.FunctionType(f.__code__, {**f.__globals__, **globals(), **k}, f.__name__, f.__defaults__)
run_ = be.run_; spot_ = be.on
UD, FD = 8.0, 15.7                                                                   # her upper deck, her flight deck
ZF, ZA, ZK = 113.5, -126.5, -108.0                                                   # the flight deck's two ends; where it begins to round down
def FDY(z): return FD-1.5*(max(0, ZK-z)/(ZK-ZA))**1.7
E = table([(ZA, 8.7), (-122, 9.8), (-118, 10.6), (-110, 11.9), (-100, 13.0), (-85, 14.2), (-70, 14.9), (-50, 15.35), (40, 15.35), (55, 14.9), (66, 14.25), (76, 13.6), (84, 13.1), (91, 12.4), (97, 11.4), (102, 10.3), (107, 9.6), (ZF, 9.3)])       # its half-breadth
UN = lambda z: FDY(z)-.45
LIFTS = [(6.5, -47.0, -33.0), (6.5, 7.0, 21.0), (6.5, 51.0, 65.0)]
PF, PA, HB = 90.0, -114.0, 8.9                                                        # where her flush sides end, fore and aft; the wall inside them
CAS, HD = 11.7, 13.0                                                                  # the head of the gun recesses; the deck over her side openings
ISA, ISF, XI, XO = -1.0, 57.4, -8.9, -16.2                                            # her island: its ends, its inner wall, its outer edge
D1, D2, D3 = 18.6, 21.0, 23.4                                                         # the roof of its long house, of the bridge, of the wheelhouse

def H8(z): return L.half(z, UD-.02)
def W(z, y):
    """Her flush side over the upper deck."""
    t = max(0, min(1, (y-UD)/(UN(z)-UD))); return lerp(H8(z), E(z)-.05, t**1.05)

# ---- her foredeck: its line and height -------------------------------------------------------------------------------
FCY = lambda z: 11.1+.55*(max(0, z-90)/42)**2
TIP = 132.2
FE = table([(90, 11.0), (96, 10.35), (102, 9.6), (108, 8.75), (114, 7.55), (119, 6.15), (123, 4.7), (126.5, 3.15), (129.2, 1.75), (131, .75), (131.9, .25), (TIP, 0)])
REC = lambda z: 4.5*max(0, min(1, (105.0-z)/12.4))**1.25                               # how deep the notch is cut for the fore guns to fire ahead
class Fore:
    """What the deck fittings ask of a deck, answered for the raised foredeck."""
    f0, space, base = L.f0, L.space, L.base
    def z(s, f): return L.z(f)
    def y(s, h): return L.y(h)
    def edge(s, z): return FE(z)-REC(z)
    def deck(s, x, z, cam): return FCY(z)
    def sheer(s, z): return FCY(z)
    def half(s, z, y): return FE(z)
KF = Deck(Fore(), 0)

# ---- her mountings ------------------------------------------------------------------------------------------
GR = 2.1
def casemate15(b, g):
    """The 15 cm SK C/28 twin in her sides: the pair on one cradle in a round shield that turns under the deck over it, two
    tall ports in its face."""
    ty, tz, L_ = 1.42, .55, 6.3; R, H = GR, 3.0; m = 72; A = lambda i: 2*pi*i/m; hw, px = .235, .47; lo, hi = .72, 2.62
    ys = [.16, .4, lo, 1.1, 1.7, 2.3, hi, 2.8, H]
    cut = lambda a, v: lo < v < hi and math.cos(a) > 0 and px-hw < abs(R*math.sin(a)) < px+hw
    xs = sorted({round(math.asin(q/R), 6) for q in (px-hw, px+hw, -px+hw, -px-hw, 0)}|{A(i)-pi for i in range(m) if abs(A(i)-pi) > math.asin((px+hw)/R)+.03}); n = len(xs)
    P_ = lambda a, v, r: (r*math.sin(a), v, r*math.cos(a)); V, F_ = [], []
    for i, a in enumerate(xs):
        c = xs[(i+1) % n]; am = (a+c)/2 if c > a else a+(c+2*pi-a)/2
        for v0, v1 in zip(ys, ys[1:]):
            if cut(am, (v0+v1)/2): continue
            k = len(V); V += [P_(a, v0, R), P_(c, v0, R), P_(c, v1, R), P_(a, v1, R)]; F_.append((k, k+1, k+2, k+3))
    b.add(V, F_, 'grey'); b.lathe([(R+.1, 0), (R+.1, .16), (R, .16)], ax='y', seg=60, mat='grey'); b.lathe([(R, H), (R-.1, H+.09), (0, H+.12)], ax='y', seg=60, mat='grey'); b.lathe([(R-.02, .01), (0, .01)], ax='y', seg=40, mat='dark')
    b.lathe([(R-.2, lo-.3), (R-.2, hi+.3)], ax='y', seg=40, mat='black') if False else None
    for x in (-px, px):                                                                       # the ports' own depth, the dark behind, their rims
        z0 = lambda x_: math.sqrt(R*R-x_*x_)
        for e in (-hw, hw): X = x+e; b.add([(X, lo, z0(X)), (X, hi, z0(X)), (X, hi, .7), (X, lo, .7)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], 'grey')
        for v in (lo, hi): b.add([(x-hw, v, z0(x-hw)), (x+hw, v, z0(x+hw)), (x+hw, v, .7), (x-hw, v, .7)], [(0, 1, 2, 3) if v == lo else (3, 2, 1, 0)], 'grey')
        b.add([(x-hw, lo, .75), (x+hw, lo, .75), (x+hw, hi, .75), (x-hw, hi, .75)], [(0, 1, 2, 3)], 'black')
        b.tube([(x+e, v, z0(x+e)+.012) for e, v in rrect(-hw, lo, hw, hi, .09, 3)], .032, 5, 'grey', closed=True)
        boot(g, x, ty, 1.3, 2.75, .2, [(0, .225, .3, .3), (.3, .225, .28, .28), (.6, .21, .23, .23), (1, .2, .2, .2)], 'dark', 16, (.3, .6))
        barrel(g, x, ty, tz, [(.18, .4), (.18, 2.5), (.188, 2.52), (.188, 2.62), (.165, 2.66), (.15, 3.9), (.132, 5.2), (.128, 5.7)], .0746, L_, 24)
    b.bolts(44, R+.012, 0, .3, 0, r=.018) if False else None
    for v in (.3, 2.86): [b.lathe([(.022, 0), (.018, .016), (0, .018)], *P_(A(i)+.04, v, R), 'y', 5, 'grey') for i in range(0, m, 2)]
    for a in (.9, -.9, 1.75, -1.75, 2.6, -2.6): b.push(RY(a)); b.beam((0, .2, R+.004), (0, H-.05, R+.004), .11, .016, 'grey'); b.pop()
    for q in (-1, 1):                                                                         # the sights' hoods either side of the ports, a door behind
        b.push(RY(q*.56)); b.box(.46, .56, .3, 0, 1.72, R+.06, .04, 'grey'); b.cube(.24, .2, .02, 0, 1.76, R+.215, 'glass'); b.pop(); b.push(RY(q*2.2)); b.rungs(0, .4, 2.7, R, 'z+', .36, .33, .1); b.pop()
    b.push(RY(pi)); b.door(0, .3, R-.02, 'z+', .7, 1.6); b.pop()
    for x, z in ((.9, -.4), (-.9, -.4)): b.lathe([(.24, 0), (.24, .1), (.17, .14), (0, .15)], x, H+.08, z, 'y', 18, 'grey')
    return ty, tz

KINDS = {**km.KINDS, 'c15gz': (casemate15, 2)}
G15 = [(8.0, 88.15, .33), (8.86, 80.15, .33), (13.6, -56.6, 2.79), (13.5, -64.5, 2.75)]
FL = 15.72
G105 = [(-11.05, 78.8, FL, 0), (-11.05, 70.2, FL, 0), (-12.3, 62.0, 16.75, 0), (-12.3, -2.8, 17.75, pi), (-12.3, -9.6, 16.75, pi), (-12.3, -16.1, FL, pi)]
TB = 14.3                                                                              # the floor of the tubs at her deck's edge
S37 = {1: [63.6, 42.6, -5.0, -39.6, -94.0, -106.5], -1: [-39.5, -93.4, -106.3]}
S20 = {1: [80.0, 18.7, 6.85, -60.9], -1: [-60.6]}
tubx = lambda z, r: max(E(z), W(z, 13))+r+.18
R37, R20 = 1.95, 1.75
SEATS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(G15): SEATS.append(('c15gz', f'Casemate_{s}{i+1}', sg*x, UD+.16, z, sg*a))
for i, (x, z, v, a) in enumerate(G105): SEATS.append(('dp105', f'Flak105_{i+1}', x, v+.02, z, a))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(S37[sg]): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*tubx(z, R37), TB+.05, z, sg*pi/2))
    for i, z in enumerate(S20[sg]): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*tubx(z, R20), TB+.45, z, sg*pi/2))
SEATS += [('aa37d', 'Flak37_Bow', 0, FCY(121)+.06, 120.6, 0), ('aa37d', 'Flak37_Island', -17.0, D1+.05, 36.7, -pi/2), ('aa20q', 'Vierling_Island', -17.7, FD+.35, 5.4, -pi/2), ('aa20q', 'Vierling_Stern', 0, 8.32, -127.0, pi)]
SHEET = {'main': ['c15gz'], 'piece': 'main', 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'aa': [
    ('dp105', '10.5 cm SK C/33', 105, 4.2, 6400, 'dp', (-.14, 1.396), ['Her six 10.5 cm twins, all to starboard on her flight deck in line with her island: three', 'forward of it and three abaft, the inner ones stepped up to fire over the outer.'], 'dp'),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Eleven 3.7 cm twins: along her deck edge, on her island and right forward.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .12, 1900, 'aa20q', (-.17, 1.57), ['And seven fourfold 2 cm, along her deck edge, on her island and right aft.'])]}
FIT = dict(seed=61, dense=1.1, bridges=('Island', 'Bridge', 'Tower'))
XC = -12.3
VIEWS = {'bow': ((-92, 26, 206), (0, 8, 64), 34), 'bowp': ((84, 24, 204), (0, 8, 68), 34), 'quarter': ((96, 34, -210), (0, 8, -66), 34), 'quarters': ((-96, 28, -206), (0, 8, -64), 34), 'port': ((310, 18, 0), (0, 10, 0), 46), 'stbd': ((-310, 18, 0), (0, 14, 0), 46), 'top': ((0, 340, 0), (0, 0, .01), 44),
         'island': ((-62, 34, 74), (XC, 23, 26), 40), 'islandp': ((26, 36, 72), (XC, 24, 28), 42), 'islanda': ((-50, 36, -40), (XC, 22, 8), 42), 'bridge': ((-36, 30, 80), (XC, 21, 48), 38), 'bridgep': ((14, 30, 72), (XC, 21, 46), 38), 'tower': ((-42, 40, 20), (XC, 28, 26), 46),
         'fcsl': ((30, 24, 142), (0, 11, 106), 44), 'under_f': ((26, 14, 128), (2, 12, 98), 44), 'guns': ((36, 15, 112), (9, 10, 82), 40), 'gunsa': ((44, 15, -86), (13, 10, -60), 40), 'side': ((52, 18, 16), (14, 12, -8), 46), 'sides': ((-52, 18, -8), (-14, 12, -26), 46), 'stern': ((32, 15, -160), (0, 9, -112), 40), 'sterns': ((-42, 9, -148), (-2, 8, -106), 40),
         'under': ((-40, -16, -142), (0, -4, -96), 36), 'edge': ((36, 26, -20), (14, 14, -52), 46), 'edgef': ((42, 24, 96), (13, 14, 62), 46)}
LAMPS = []


def build():
    LAMPS.clear(); out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=40, camber=.014, across=12, paint=lambda z: 'deck' if z > -112 else 'wood'); H.crease = 40; out.append(H)
    for f in (underwater, on_side, foredeck, flight_deck, upperworks, sponsons, gallery, stern_deck, island_base, island, bridge, tower, funnel, directors, edge_gear, masts, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'c15gz': 30, 'dp105': 28})


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET; h = lambda y: (y+8.5)*m
    K_.screws(K, [(6.6*m, FR(-68), h(-4.9), 7.19*m, FR(-93.7), h(-5.19), ((FR(-91.6), 4.6*m, 7.4*m),), 10.0), (2.9*m, FR(-82), h(-5.7), 3.46*m, FR(-106.1), h(-5.33), ((FR(-104.0), 1.1*m, 3.9*m),), 9.0)])
    for s in (1, -1): rudder(K, [(-6.6, -110.2), (-4.6, -109.8), (-2.9, -109.6), (-1.4, -109.6)], [(-6.6, -114.4), (-4.4, -115.3), (-1.2, -115.1)], .7, x=s*2.58); K.lathe([(.42, -2.4), (.42, -.4)], s*2.58, 0, -111.2, 'y', 20, 'hull')
    bilge_keel(K, L, -36, 38, y=lambda z: -7.0+.0011*abs(z)**1.7, d=.8)
    for z in (89.0, 103.0): K.lathe([(1.0, .03), (1.0, -.04), (.93, -.07), (0, -.07)], 0, -8.5, z, 'y', 36, 'hull')               # the doors her two Voith-Schneider units come down through


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
sc = bind(be.sc); sc.__defaults__ = (.16, lambda z, v: H8(z) if v > UD else L.half(z, v)); XH = lambda z, v: L.half(z, min(v, UD-.02)) if v < UD else (W(z, v) if z < PF else fore_half(z, v)); XHO = lambda z, v: XH(z, v)+.003
def fore_half(z, v): t = max(0, min(1, (v-UD)/(FCY(z)-UD))); return lerp(H8(z), FE(z), t**1.2)
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F); rng = random.Random(11); F.tube([(0, h-8.5, FR(0)-L.stem(h*FEET)*1.0+.02) for h in (1, 3, 5.5, 8, 10.5, 13, 15, 16.4)], .09, 8, 'hull')
    for sg in (1, -1):
        for v, a, b, r in ((4.2, 118, -112, .16), (1.45, 60, -70, .1)): F.tube([(sg*(L.half(z, v)+.02), v, z) for z in run_(a, b, 2.0)], r, 7, 'grey')
        F.tube([(sg*(H8(z)+.012), UD-.02, z) for z in run_(127.5, 105.5, 1.6)], .03, 5, 'grey'); F.tube([(sg*(H8(z)+.03), UD, z) for z in run_(-112, -128, 1.4)], .07, 6, 'grey')
        for z in run_(-108, 116, 6.2): F.tube([(sg*(XH(z, v)), v, z) for v in run_(UD-.15, 4.4, .9)], .016, 4, 'grey')
        for v, a, b in ((6.3, 116, -118), (2.9, 108, 74), (2.9, -78, -108)):
            z = b if a > b else a; hi = max(a, b); z = min(a, b)
            while z < hi: z += rng.choice((2.0, 2.4, 2.4, 2.9, 4.6)); (not (-71 < z < -50 and v > 4)) and z < hi and sc(F, sg, z, v, .17, XHO)
        for z in (98, 64, 30, -12, -44, -78, -101):
            for v in run_(1.6, UD-.4 if not -71 < z < -50 else 3, .38): x = XH(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail')
        for z in (74, 50, 22, 4, -20, -36, -86, -97): F.tube([(sg*(XH(z, UD)-.05), UD-.05, z)]+[(sg*(XH(z, v)+.06), v, z) for v in run_(UD-.3, 3.4, .9)], .055, 6, 'grey')
        ro_anchor(F, sg, 119.5, 9.4, 1.05)
    F.lathe([(.5, -.3), (.62, .02), (.56, .16), (.4, .12), (.36, -.3)], 0, 9.9, 130.6, 'z', 22, 'grey')


def ro_anchor(F, sg, z, v, size):
    f = types.FunctionType(ro.one_anchor.__code__, {**ro.one_anchor.__globals__, 'L': types.SimpleNamespace(half=fore_half)}); f(F, sg, z, v, size)


# ---- a side of plate cut open where her openings are ----------------------------------------------------------------------
def panel(p, sg, zs, hs, X, holes=(), th=.07):
    """Plating over (z, height), X its half-breadth, left open at each hole (z0, z1, y0, y1)."""
    zs = sorted({round(z, 4) for z in zs}|{round(v, 4) for h in holes for v in h[:2]}); hs = sorted({round(h, 4) for h in hs}|{round(v, 4) for h in holes for v in h[2:4]}); V, F = [], []
    for a, b in zip(zs, zs[1:]):
        for c, d in zip(hs, hs[1:]):
            zm, hm = (a+b)/2, (c+d)/2
            if any(q[0] < zm < q[1] and q[2] < hm < q[3] for q in holes): continue
            for t in (0, th):
                k = len(V); f = (lambda z, h: (sg*(X(z, min(h, UN(z)) if h > 14 else h)-t), min(h, UN(z)) if h > 14 else h, z)); V += [f(a, c), f(a, d), f(b, d), f(b, c)]; q = (k, k+1, k+2, k+3); F.append(q if (sg > 0) == (not t) else q[::-1])
    p.add(V, F, 'grey')


def frame_(p, sg, h, X, r=.6, n=5, low=True):
    """An opening's corners filled in round, its rim, its plating's edge turned in."""
    z0, z1, y0, y1 = h[:4]; r0 = r if low else .02; f = lambda z, y, e=0.0: (sg*(X(z, y)+e), y, z)
    for zc, yc, dz, dy, q in ((z0, y0, 1, 1, r0), (z1, y0, -1, 1, r0), (z1, y1, -1, -1, r), (z0, y1, 1, -1, r)):
        if q < .05: continue
        o = [(zc, yc)]+[(zc+dz*q*(1-math.sin(t)), yc+dy*q*(1-math.cos(t))) for t in [pi/2*i/n for i in range(n+1)]]
        for e, flip in ((0, 0), (-.07, 1)): V = [f(z, y, e) for z, y in o]; K = [(0, i, i+1) for i in range(1, len(o)-1)]; s = ((dz*dy > 0) == (sg > 0)) != bool(flip); p.add(V, [k if s else k[::-1] for k in K], 'grey')
    c = lambda zc, yc, t0, q: [(zc+q*math.cos(t), yc+q*math.sin(t)) for t in [t0+pi/2*i/n for i in range(n+1)]]
    o = c(z1-r, y1-r, 0, r)+c(z0+r, y1-r, pi/2, r)+c(z0+r0, y0+r0, pi, r0)+c(z1-r0, y0+r0, 3*pi/2, r0); Q = [f(z, y, .015) for z, y in o]; p.tube(Q, .05, 5, 'grey', closed=True); m = len(Q); V = Q+[(x-sg*.3, y, z) for x, y, z in Q]; K = [(k, (k+1) % m, m+(k+1) % m, m+k) for k in range(m)]; p.add(V, K if sg < 0 else [k[::-1] for k in K], 'grey')


# ---- her foredeck, raised over her upper deck; the notch either side of it for her fore guns ---------------------------------------------------------
def foredeck(out):
    A = P('Foredeck'); A.crease = 36; out.append(A); F = P('Forecastle'); out.append(F); n = 44; Z0 = PF; s8 = FR(0)
    q = [(i/n)**1.35 for i in range(n+1)]; hs = [0, .25, .5, .75, 1]
    for sg in (1, -1):
        V = []
        for t in q:
            z8, zt = lerp(s8, Z0+15.0, t), lerp(TIP, Z0+15.0, t)
            for h in hs: z = lerp(z8, zt, h**.9); V.append((sg*lerp(max(0, H8(z8)) if t > 0 else 0, FE(zt), h**1.2), lerp(UD-.02, FCY(zt), h), z))
        m = len(hs); K = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n) for j in range(m-1)]; A.add(V, K if sg < 0 else [k[::-1] for k in K], 'grey')
        # the notch: a wall that comes in off her side to the recess
        zz = run_(Z0+15.0, Z0+2.6, .9); B0 = lambda z: lerp(H8(z), FE(z), min(1, REC(z)/1.2))
        V = [(sg*(lerp(B0(z), FE(z), h**1.2)-REC(z)), lerp(UD-.02, FCY(z), h), z) for z in zz for h in hs]; K = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(len(zz)-1) for j in range(m-1)]; A.add(V, K if sg < 0 else [k[::-1] for k in K], 'grey')
        A.tube([(sg*(FE(z)-REC(z)+.01), FCY(z)-.02, z) for z in run_(TIP-.1, Z0, 1.2)], .06, 6, 'grey'); A.tube([(sg*(ME(z)-.03), UD+.02, z) for z in run_(Z0+14.4, Z0-13.8, 1.2)], .06, 6, 'grey')
    zz = sorted(set(run_(TIP, Z0-.8, 1.5)), reverse=True); V = [(s*(FE(z)-REC(z)), FCY(z), z) for z in zz for s in (-1, 1)]; A.add(V, [(2*i, 2*i+2, 2*i+3, 2*i+1)[::-1] for i in range(len(zz)-1)], 'wood')
    # her ground tackle and what stands about it
    on = lambda x, z: FCY(z)
    for sg in (1, -1):
        h, w = (sg*2.2, 116.6), (sg*1.9, 108.6); m = 22; pt = lambda t: (lerp(h[0], w[0], t), lerp(h[1], w[1], t)); F.cable([(sg*(FE(117.4)-.3), on(0, 117.4)+.18, 117.4), (sg*3.9, on(0, 117)+.16, 117.1)]+[(pt(i/m)[0], on(0, pt(i/m)[1])+.15, pt(i/m)[1]) for i in range(m+1)], .1); capstan_(F, w[0], on(0, w[1]), w[1], 1.0)
        F.lathe([(.6, 0), (.6, .16), (.44, .3), (.28, .3), (.28, .02), (0, .02)], sg*2.4, on(0, 105.6), 105.6, 'y', 24, 'grey')
        for t in (.25, .7): x, z = pt(t); F.box(.5, .33, 1.0, x, on(0, z)+.18, z, .04, 'grey'); F.beam((x, on(0, z)+.3, z), (x, on(0, z)+.65, z-.4), .08, .08, 'dark')
        for x, z, r, hh in ((.9, 126.6, .22, .6), (3.4, 113.2, .32, .7), (5.6, 109.0, .3, .7), (4.6, 100.8, .32, .7), (2.2, 97.4, .3, .7), (6.4, 104.0, .3, .7)): mushroom(F, sg*x, on(0, z), z, r, hh)
        for x, z in ((4.0, 104.4), (2.4, 101.4), (4.8, 95.6)): hatch(F, sg*x, on(0, z), z, 1.0, 1.4)
        cable_drum(F, sg*5.2, on(0, 98.4), 98.2, 0, .72, 1.1); cable_drum(F, sg*4.8, on(0, 106.4), 106.4, .3*sg, .6, 1.0); F.locker(sg*3.6, on(0, 98.6), 98.6, 1.4, .9, .55, sg*pi/2, 'grey')
        for k in range(3): raft(F, sg*3.6, on(0, 94)+.05+.42*k, 93.6, 1.5, 2.0)
    F.lathe([(1.95, -.02), (1.95, .05), (0, .05)], 0, on(0, 120.6), 120.6, 'y', 40, 'grey'); shield(F, [(1.95*math.sin(a), 120.6+1.95*math.cos(a)) for a in [lerp(2.2, -2.2, i/22) for i in range(23)]], on(0, 120.6), on(0, 120.6)+.85, every=1.1)
    q = [(6.6, 110.4), (3.4, 111.9), (0, 113.0)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; F.wall(q, lambda a, b: on(a, b)-.05, lambda a, b: on(a, b)+.95, .055); F.tube([(a, on(a, b)+.95, b) for a, b in q], .05, 6, 'grey')                       # her breakwater
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, on(x, z), z-.05)); F.side([(0, 0), (0, .8), (-.1, .8), (-.8, .06), (-.8, 0)], .045, 0, mat='grey'); F.pop()
    KF.lines(F, FR(104.6), FR(130.4), 1.7); KF.gear(F, [FR(z) for z in (126.0, 115.0, 107.0)], [FR(z) for z in (122.6, 111.6, 101.4)])
    b = on(0, 130.6); F.tube([(0, b, 130.8), (0, b+4.4, 131.4)], .05, 8, 'grey'); [F.rod((q_*.3, b, 130.0), (0, b+2.0, 131.0), .024, 5, 'grey') for q_ in (-1, 1)]


def capstan_(F, x, y, z, k):
    f = types.FunctionType(bk.capstan.__code__, {**bk.capstan.__globals__, 'on': lambda a, b: y}, 'c', bk.capstan.__defaults__); f(F, x, z, k)


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), its edges, what carries its ends ----------------------------------------------------------
FZ = sorted({ZA, ZK, ZF, ISA, ISF, -122.0, -118.0, -110.0, -100.0, 84.0, 91.0, 97.0, 102.0, 107.0, 110.0}|set(run_(ZK, ZA, 1.6))|set(run_(ZK, 84, 4.0))|{v for _, a, b in LIFTS for v in (a, b)})
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); F = P('Deck_Edges'); out.append(F); G = P('Deck_Girders'); out.append(G)
    def plate(p, y_, mat, inset, grow, up):
        fs = sorted(set(FZ)|{v for _, a, b in LIFTS for v in (a-grow*.3, b+grow*.3)})
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((h for h, u, v in LIFTS if u-grow*.3 < c < v+grow*.3), None); ea, eb = E(a)-inset, E(b)-inset
            for lo, hi in ((-1, 1),) if hole is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, e: k*e if k in (-1, 1) else -(hole+grow) if k == 'a' else hole+grow
                V = [(X(lo, ea), y_(a), a), (X(hi, ea), y_(a), a), (X(hi, eb), y_(b), b), (X(lo, eb), y_(b), b)]; p.add(V, [(0, 1, 2, 3)[::-1] if up else (0, 1, 2, 3)][::1], mat)
    plate(D_, FDY, 'deck', 0, 0, False); plate(G, UN, 'dark', .25, .7, True)
    for sg in (1, -1):
        zs = FZ; segs = [zs] if sg > 0 else [[z for z in zs if z <= ISA], [z for z in zs if z >= ISF]]
        for zz in segs:
            o = [(sg*E(z), z) for z in zz]; q = o if sg > 0 else o[::-1]; F.wall(q, lambda x, z: UN(z)-.12, lambda x, z: FDY(z)-.004, .06, 'grey'); F.tube([(x+sg*.05, FDY(z)-.09, z) for x, z in o], .075, 6, 'grey'); F.tube([(x+sg*.03, UN(z)-.05, z) for x, z in o], .05, 5, 'grey')
        for z in run_(-122, 110, 2.9):
            if sg < 0 and ISA-.5 < z < ISF+.5: continue
            x = sg*E(z); F.cube(.08, .14, .4, x+sg*.03, FDY(z)-.3, z, 'dark'); F.box(.12, .12, .2, x+sg*.1, FDY(z)-.19, z-1.3, .02, 'grey')
        # the nets at its edge forward and aft
        for z0, z1 in ((93.0, 112.6), (-111.0, -124.4)):
            q_ = run_(z0, z1, 2.0); A = [(sg*(E(z)+.06), FDY(z)-.24, z) for z in q_]; B = [(sg*(E(z)+1.0), FDY(z)-.02, z) for z in q_]; [F.rod(a, b, .028, 5, 'grey') for a, b in zip(A, B)]; F.tube(B, .022, 5, 'rail'); [F.tube([tuple(lerp(u, w, t) for u, w in zip(a, b)) for a, b in zip(A, B)], .012, 4, 'rail') for t in (.3, .53, .76)]
            for i in range(len(q_)-1): [F.rod(tuple(lerp(u, w, k/5) for u, w in zip(A[i], A[i+1])), tuple(lerp(u, w, k/5) for u, w in zip(B[i], B[i+1])), .007, 3, 'rail') for k in range(1, 5)]
    # its fore end: a rounded lip; its after one, thicker, plated under
    for z, d, drop in ((ZF, 1, .62), (ZA, -1, .8)):
        w = E(z); y0 = FDY(z); R = [(y0-drop*(1-math.cos(a)), z+d*.5*math.sin(a)) for a in [pi/2*i/6 for i in range(7)]]; V = [(s*w, y, q) for y, q in R for s in (-1, 1)]; FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(6)]; F.add(V, FF if d < 0 else [k[::-1] for k in FF], 'grey'); F.add([(x, y-.04, q-d*.03) for x, y, q in V], FF if d > 0 else [k[::-1] for k in FF], 'grey')
        F.tube([(-w, R[-1][0], R[-1][1]), (w, R[-1][0], R[-1][1])], .06, 6, 'grey')
        for sg in (1, -1): F.side([(z, y0-.95)]+[(q, y) for y, q in R[::-1]], .05, sg*(w-.03), mat='grey')
    # what one sees from under her, forward and aft: beams across, girders along
    for z in run_(94.0, 112.6, 1.9)+run_(-125.2, -115.0, 1.7):
        u = UN(z); a = E(z)-.3; d = .55 if int(round(z*10)) % 3 else .85; G.slab(-a, a, u-d, u+.02, z-.03, z+.03, 'grey'); G.slab(-a, a, u-d-.05, u-d, z-.13, z+.13, 'grey')
    for x in (-7.6, -3.8, 0, 3.8, 7.6):
        for z0, z1 in ((92.9, 113.0), (-125.8, -114.2)): q_ = [z for z in run_(z0, z1, 1.7) if E(z) > abs(x)+.3]; [G.beam((x, UN(a)-.24, a), (x, UN(b)-.24, b), .06, .46, 'grey') for a, b in zip(q_, q_[1:])]
    # forward: the pillars from her foredeck, raked out under the deck's edge, their braces; the head of the overhang plated across
    for sg in (1, -1):
        for z, a, b in ((97.4, 5.2, 7.7), (102.4, 5.0, 7.7), (107.4, 6.2, 7.7), (112.4, 5.6, 7.7)):
            v = FCY(z); G.rod((sg*a, v, z), (sg*b, UN(z)-.75, z), .17, 12, 'grey'); G.lathe([(.34, 0), (.34, .06), (0, .06)], sg*a, v, z, 'y', 16, 'grey')
            G.rod((sg*lerp(a, b, .45), lerp(v, UN(z)-.75, .45), z), (sg*3.8, UN(z)-.75, z), .1, 8, 'grey')
        for a, b, c, d in ((5.2, 97.4, 7.7, 102.4), (6.2, 107.4, 7.7, 102.4), (5.6, 112.4, 7.7, 107.4)): G.rod((sg*lerp(a, 7.7, .1), FCY(b)+.35, b), (sg*c, UN(d)-.75, d), .1, 8, 'grey')
        # aft: the lattice that carries the round-down out over her quarterdeck
        X = lambda z: E(z)-.6; zz = [-114.2, -118.2, -122.2, -125.9]; lo = lambda z: lerp(HD-.6, UN(ZA)-.5, (-114.2-z)/11.7)
        G.tube([(sg*X(z), lo(z), z) for z in zz], .16, 10, 'grey'); G.tube([(sg*X(z), UN(z)-.12, z) for z in zz], .12, 8, 'grey')
        for a, b in zip(zz, zz[1:]): G.rod((sg*X(a), lo(a), a), (sg*X(b), UN(b)-.12, b), .09, 8, 'grey'); G.rod((sg*X(b), lo(b), b), (sg*X(b), UN(b)-.12, b), .1, 8, 'grey')
        G.rod((sg*(W(PA, 10)-.3), 10.0, PA-.1), (sg*X(-122.2), lo(-122.2), -122.2), .14, 9, 'grey'); G.rod((sg*4.2, UD+.05, -119.6), (sg*4.6, UN(-119.6)-.8, -119.6), .2, 12, 'grey'); G.rod((sg*5.4, UD+.05, -122.6), (sg*3.4, UN(-124.6)-.7, -124.8), .16, 10, 'grey'); G.rod((sg*4.2, UD+2.6, -119.6), (sg*4.2, UN(-124)-.8, -124.0), .1, 8, 'grey')
        G.lathe([(.36, 0), (.36, .06), (0, .06)], sg*4.2, UD+.02, -119.6, 'y', 16, 'grey')
    for z in (-118.2, -122.2): G.beam((-E(z)+.6, lerp(HD-.6, UN(ZA)-.5, (-114.2-z)/11.7), z), (E(z)-.6, lerp(HD-.6, UN(ZA)-.5, (-114.2-z)/11.7), z), .16, .2, 'grey')
    # her two catapults, let into the deck forward: the rails, the slot of the shuttle, the bars across
    T_ = P('Catapults'); out.append(T_)
    for sg in (1, -1):
        x = sg*7.55; y = FD+.03; a, b = 91.0, 112.9; T_.beam((x, y-.02, a), (x, y-.02, b), 1.5, .05, 'dark')
        for e in (-.62, .62): T_.beam((x+e, y+.04, a), (x+e, y+.04, b), .13, .1, 'grey')
        for e in (-.12, .12): T_.beam((x+e, y+.02, a), (x+e, y+.02, b), .06, .07, 'grey')
        for i, z in enumerate(run_(a+.5, b-.4, 1.15)): T_.beam((x-.62, y+.01, z), (x+.62, y+.01, z), .1, .05, 'grey'); T_.beam((x-.6*(-1)**i, y+.01, z), (x+.6*(-1)**i, y+.01, min(b, z+1.15)), .05, .03, 'grey') if z+1.15 < b else None
        T_.box(1.7, .16, .5, x, y+.04, b, .03, 'grey'); T_.box(1.2, .14, 1.1, x, y+.05, a+1.2, .04, 'grey')


# ---- her flush sides, their openings; what stands behind them --------------------------------------------------------------------------------------
OPEN = {-1: [(-113.2, -107.2, 8.0, 10.5), (-51.0-0, -40.8, 8.0, 10.7), (-39.6, -28.2, 8.0, 12.7), (-27.0, -15.0, 8.0, 12.7), (-13.8, -5.2, 8.0, 10.7), (-4.0, 4.2, 8.0, 10.6), (35.0, 42.0, 8.0, 10.6), (46.0, 50.6, 8.0, 10.4)],
        1: [(-113.2, -107.2, 8.0, 10.5), (-49.6, -40.8, 8.0, 10.7), (-37.6, -25.8, 8.0, 12.7), (-23.4, -11.4, 8.0, 12.7), (-9.4, 2.6, 8.0, 12.7), (5.0, 15.0, 8.0, 10.7), (17.4, 29.2, 8.0, 12.7), (31.6, 40.8, 8.0, 10.7), (45.4, 51.0, 8.0, 10.6)]}
GUNH = [(-69.4, -51.7, 8.0, CAS)]; FGUN = [(76.0, PF, 8.0, CAS)]
def upperworks(out):
    B = P('Upperworks'); B.port_seg = 10; B.crease = 34; out.append(B); H = P('Hangar_Walls'); H.port_seg = 8; out.append(H); rng = random.Random(23)
    for sg in (1, -1):
        holes = OPEN[sg]+GUNH+FGUN; panel(B, sg, run_(PA, PF, 2.4)+[ISF], [UD-.02, 9.4, 10.6, CAS, HD, 14.2, 15.25], W, [(a, b, UD-.03 if c < 8.1 else c, d) for a, b, c, d in holes])
        for h in OPEN[sg]:
            frame_(B, sg, (h[0], h[1], UD+.02, h[3]), W, .62); zz = [lerp(h[0]+.35, h[1]-.35, i/4) for i in range(5)]; lines_on(B, side([(W(z, UD)-.2, z) for z in zz], sg), lambda x, z: on_(x, z)-.01, every=1.6)
        for h in GUNH: frame_(B, sg, (h[0], h[1], UD+.02, h[3]), W, .75, low=False)
        zz = run_(76.0, 84.1, .55); arch = [(z, CAS-1.05*abs((z-80.05)/4.05)**3) for z in zz]+[(z, CAS-1.05*max(0, (87.0-z)/2.9)**3) for z in run_(84.1, PF, .55)[1:]]       # two arches over her fore guns, no post between them
        for t in (0, .07): V = [(sg*(W(z, y)-t), y, z) for z, v in arch for y in (v, CAS+.01)]; K = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(arch)-1)]; B.add(V, K if (sg > 0) == (not t) else [k[::-1] for k in K], 'grey')
        B.tube([(sg*(W(76, UD)+.01), UD+.02, 76.0), (sg*(W(76, 10.6)+.01), 10.6, 76.0)]+[(sg*(W(z, v)+.01), v, z) for z, v in arch], .055, 6, 'grey')
        # seams, the line of the hangar deck, pipes and doors on her side
        for v in (HD+.02,): B.tube([(sg*(W(z, v)+.01), v, z) for z in run_(PF, PA, 2.4)], .03, 5, 'grey')
        gaps = [h for h in holes]; free = lambda z, m: not any(a-m < z < b+m for a, b, *_ in gaps)
        for z in run_(PA+2, PF-2, 5.4):
            if sg < 0 or True: B.tube([(sg*(W(z, v)+.004), v, z) for v in (HD+.1, 14.2, 15.1)], .018, 4, 'grey')
        XW = lambda z, v: W(z, v)+.004; k = 0
        for z in run_(-105.6, 74.6, 1.9):
            k += 1; low = free(z, .8)
            if low and k % 5 == 0: B.push(spot_(sg, z, UD+.16, XW)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop()
            elif low and k % 5 in (1, 3): sc(B, sg, z, 9.7, .17, XW)
            elif low and k % 5 == 2: B.push(spot_(sg, z, 9.6, XW)); B.box(1.1, .85, .1, 0, 0, .02, .03, 'grey'); [B.cube(.94, .04, .06, 0, -.32+.12*j, .09, 'dark') for j in range(6)]; B.pop()
            elif low: B.push(spot_(sg, z, UD+.2, XW)); B.tube([(0, 0, .12), (0, 4.6, .12)], .075, 7, 'grey'); [B.cube(.24, .06, .16, 0, e, .08, 'grey') for e in (.8, 2.4, 4.0)]; B.pop()
            if k % 3 == 0: sc(B, sg, z, 11.9, .15, XW) if free(z, 1.0) or all(h[3] < 11.2 for h in gaps if h[0]-1 < z < h[1]+1) else None
        # behind: the walk's inner wall with its doors, the deck over it, a bulkhead between each opening and the next
        hz = run_(74.6, PA, 3.0); lo = [(HB, on_(HB, z)-.02, z) for z in hz]; be.skin(H, sg, lo, [(HB, HD, z) for z in hz], th=.06); o = side([(HB, PA), *[(W(z, HD)-.05, z) for z in run_(PA, 75.4, 3.0)], (HB, 75.4)], sg); deck_plate(H, o, HD, .12, 'grey', edge=False)
        ends = sorted({h[0] for h in holes}|{h[1] for h in holes}); hs_ = sorted(OPEN[sg]+GUNH); mids = [(a[1]+b[0])/2 for a, b in zip(hs_, hs_[1:]) if b[0]-a[1] < 6]+[v for a, b in zip(hs_, hs_[1:]) if b[0]-a[1] >= 6 for v in (a[1]+1.0, b[0]-1.0)]+[hs_[-1][1]+1.0, hs_[0][0]+.0]
        for z in mids: H.front([(sg*(HB-.05), UD-.03), (sg*(HB-.05), HD), (sg*(W(z, HD)-.05), HD), (sg*(W(z, UD)-.05), UD-.03)][::-sg], .08, z, mat='grey')
        for i, h in enumerate(OPEN[sg]):
            z = (h[0]+h[1])/2; X = X_(sg); v = on_(HB, z); H.push(T(sg*(HB+.01), 0, z) @ RY(sg*pi/2)); H.door(-1.6, v+.16, 0, 'z+', .74, 1.66); H.box(.8, .6, .24, 1.4, v+1.0, .1, .03, 'grey'); H.tube([(2.4, v, .14), (2.4, HD-.1, .14)], .09, 8, 'grey'); H.tube([(-2.9, v, .1), (-2.9, HD-.1, .1)], .05, 6, 'grey'); H.pop(); hosecoil(H, sg*(HB+.02), v+1.4, z+3.0, sg*pi/2)
            for e in (-.3, .3): H.beam((sg*HB, HD-.3, z+e*(h[1]-h[0])), (sg*(W(z, HD)-.1), HD-.3, z+e*(h[1]-h[0])), .14, .4, 'grey')
            if h[3] > 12 or i == (4 if sg < 0 else 7):                                                               # a boat in each of the great ones, on its rail under the deckhead
                big = h[3] > 12; x = sg*(W(z, 9)-1.75); l = 9.6 if big else 6.6; v = on_(x, z)
                launch(H, x, v+.55, z, l, 2.5) if big and i % 2 else H.whaleboat(x, v+.75, z, l, 2.2, 1.0, yaw=0, cover=not big, gripes=(-l*.28, l*.28)); [H.side([(z+e-.09, v), (z+e+.09, v), (z+e+.07, v+.85), (z+e-.07, v+.85)], 1.6, x, mat='grey') for e in (-l*.27, l*.27)]
                if big:
                    for e in (-l*.36, l*.36): H.beam((sg*(HB+.4), 12.55, z+e), (sg*(W(z, 12.5)+.5), 12.55, z+e), .16, .26, 'grey'); H.box(.4, .34, .3, x, 12.3, z+e, .04, 'dark'); H.rod((x, 12.2, z+e), (x, v+1.75, z+e), .02, 5, 'dark')
            else: H.locker(sg*(HB+1.0), on_(HB+1, z-1.4), z-1.4, 1.5, .9, .6, sg*pi/2, 'grey'); bitts_(H, sg*(W(z, UD)-1.1), on_(12, z), z); mushroom(H, sg*(HB+2.0), on_(HB+2, z+2.2), z+2.2, .26, .7)
        # the recess of the fore guns: its back, its after end, its head; the wall that closes her sides round to the bulkhead forward
        bz = [75.8, 80, 84, 88, 89, 90, 91, 92, PF+2.62]; bx = lambda z: lerp(5.6, FE(PF+2.6)-REC(PF+2.6), max(0, (z-88)/4.6)**1.5) if z > 88 else 5.6; be.skin(B, sg, [(bx(z), UD-.03, z) for z in bz[::-1]], [(bx(z), CAS+.02, z) for z in bz[::-1]], th=.06)
        B.front([(sg*5.55, UD-.03), (sg*5.55, HD), (sg*(W(75.8, HD)-.05), HD), (sg*(W(75.8, UD)-.05), UD-.03)][::-sg], .08, 75.8, mat='grey')
        nose = [(W(PF, 15.2)-.0, PF)]+[(lerp(7.4, E(PF)-.05, math.cos(t)), PF+2.7*math.sin(t)) for t in [pi/2*i/9 for i in range(1, 10)]]+[(0, PF+2.7)]; rel = lambda y: W(PF, y)/(W(PF, 15.2))
        rows = [CAS, HD, 14.2, UN(PF)]; V = [(sg*(lerp(7.4, 7.4+(x-7.4)*1.0, 1) if x <= 7.4 else 7.4+(x-7.4)*(W(PF, y)-7.4)/(W(PF, 15.2)-7.4)), y, z) for y in rows for x, z in nose]; m = len(nose); K = [(j*m+i, (j+1)*m+i, (j+1)*m+i+1, j*m+i+1) for j in range(len(rows)-1) for i in range(m-1)]; B.add(V, K if sg < 0 else [k[::-1] for k in K], 'grey')
        head = side([(5.5, 75.8), *[(W(z, CAS)-.04, z) for z in (75.8, 78, 80, 82, 84, 86, 88, PF)], *[(7.4+(x-7.4)*(W(PF, CAS)-7.4)/(W(PF, 15.2)-7.4), z) for x, z in nose[1:-1]], (5.5, PF+2.7)], sg); B.prism(head, CAS-.0, CAS+.06, 'grey')
        B.tube([(sg*(7.4+(x-7.4)*(W(PF, CAS)-7.4)/(W(PF, 15.2)-7.4) if x > 7.4 else x), CAS+.02, z) for x, z in nose[:-1]], .05, 5, 'grey')
        for x, z, a in G15: B.lathe([(GR+.36, CAS-.52), (GR+.36, CAS+.02), (GR+.1, CAS+.02), (GR+.1, CAS-.52), (GR+.36, CAS-.52)], sg*x, 0, z, 'y', 56, 'grey') if z > 0 else B.lathe([(GR+.28, CAS-.52), (GR+.28, HD-.1), (0, HD-.1)], sg*x, 0, z, 'y', 56, 'grey') or B.lathe([(GR+.28, CAS-.52), (0, CAS-.52)], sg*x, 0, z, 'y', 56, 'dark'); B.lathe([(GR+.32, -.05), (GR+.32, .12), (0, .12)], sg*x, on_(x, z), z, 'y', 56, 'grey')
        for z in (78.4, 84.1): B.push(T(sg*5.61, 0, z) @ RY(sg*pi/2)); B.door(0, UD+.14, .06, 'z+', .72, 1.62); B.pop()
        for z in (84.15,): B.front([(sg*5.6, UD-.02), (sg*5.6, CAS), (sg*8.2, CAS), (sg*7.0, UD-.02)][::-sg], .07, z, mat='grey') if False else None
    # the bulkhead across the end of her hangar, on the foredeck; its doors
    B.front([(-6.2, FCY(PF)-.2), (-6.2, CAS+.01), (6.2, CAS+.01), (6.2, FCY(PF)-.2)][::-1], .07, PF+2.68, mat='grey')
    for x in (-5.4, -1.5, 1.5, 5.4): B.push(T(x, FCY(92.8)+.02, PF+2.71)); B.door(0, .1, .02, 'z+', .78, 1.72); B.pop()
    for x in (-6.6, -3.4, 0, 3.4, 6.6): B.port(x, 13.0, PF+2.72, 'z+', .18)
    for x in (-4.4, 4.4): B.push(T(x, 13.6, PF+2.72)); B.box(1.5, 1.1, .1, 0, 0, .02, .03, 'grey'); [B.cube(1.3, .04, .06, 0, -.42+.12*j, .09, 'dark') for j in range(8)]; B.pop()


def bitts_(F, x, y, z): [F.lathe([(.24, 0), (.24, .06), (.17, .1), (.16, .6), (.22, .66), (.22, .74), (0, .78)], x, y, z+e, 'y', 16, 'grey') for e in (-.45, .45)]; F.box(.6, .08, 1.7, x, y+.04, z, .02, 'grey')


# ---- the long bay her after guns stand in, out from her side and faired back into it --------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); A.crease = 40; out.append(A); z0, z1, xo = -70.8, -50.4, 16.35; n = 40; zc, hz = (z0+z1)/2, (z1-z0)/2
    rim = [(lerp(H8(zc+hz*math.sin(t))-.08, xo, math.cos(t)**.42 if abs(t) < pi/2-1e-6 else 0), zc+hz*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]
    for sg in (1, -1):
        o = side(rim, sg); A.prism(o, UD-.12, UD+.0, 'grey', top=False); A.prism(o, UD-.0, UD+.012, 'deck', bottom=False); G = []; m = 9; depth = 4.6
        for j in range(m+1):
            t = j/m; y = UD-.02-depth*t; k = max(0, 1-t**1.7)**.95; row = []
            for x, z in rim: zz = zc+(z-zc)*(.62+.38*k); hx = L.half(zz, y)-.06; row.append((sg*max(hx, lerp(hx, x+(H8(zz)-H8(z))*0, k)), y, zz))
            G.append(row)
        q = n+1; V = [p for g in G for p in g]; K = [(j*q+i, (j+1)*q+i, (j+1)*q+i+1, j*q+i+1) for j in range(m) for i in range(n)]; A.add(V, K if sg > 0 else [k[::-1] for k in K], 'grey')
        for i in range(4, n-3, 4): A.tube([g[i] for g in G], .022, 4, 'grey')
        w = side(rim[2:-2], sg); shield(A, w, UD-.05, UD+.55, every=1.4)
        for z in (-53.4, -60.6, -67.8): A.locker(sg*(HB+.9), on_(HB+1, z), z, 1.3, .9, .6, sg*pi/2, 'grey')
        for z in (-52.8, -68.2): A.push(T(sg*(HB+.01), 0, z) @ RY(sg*pi/2)); A.door(0, on_(HB, z)+.15, .03, 'z+', .74, 1.64); A.pop()
        for z in run_(-68.4, -52.8, 2.0): sc(A, sg, z, 6.2, .17, lambda a, b: 1e3) if False else None


# ---- the walk along her deck's edge, the bays of her light guns on it ----------------------------------------------------------------------------------
GV = 14.05
GX = lambda z: max(E(z), W(max(PA, min(PF, z)), 13.5))+1.35
WALK = {1: [(74.0, -104.0)], -1: [(-20.5, -104.0)]}
LAMPT = {1: [30.0, -28.0], -1: [-72.0]}
def bay_(A, sg, x, z, r, v, scr, back):
    """A tub on her side: its round floor squared off to her plating, faired under, its shield, its ready boxes."""
    n = 26; o = [(back, z-r-.5)]+[(x+(r)*math.cos(t), z+r*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]+[(back, z+r+.5)]; q = side(o, sg); A.prism(q, v-.1, v, 'grey', top=False, bottom=False); A.prism(q, v-.001, v+.002, 'deck', bottom=False); shield(A, side(o[1:-1], sg), v-.1, v+scr, every=1.0)
    for a, b in ((o[0], o[1]), (o[-1], o[-2])): c = ((a[0]+b[0])/2, (a[1]+b[1])/2)
    G = []; m = 7
    for j in range(m+1):
        t = j/m; y = v-.1-t*2.9; k = max(0, 1-t**1.6)**.8; G.append([(sg*lerp(W(max(PA, min(PF, zz)), max(y, UD))-.03 if -114 < zz < 90 else back, xx, k if xx > back+.05 else 0), y, lerp(z, zz, .5+.5*k)) for xx, zz in o])
    V = [p for g in G for p in g]; w = len(o); K = [(j*w+i, (j+1)*w+i, (j+1)*w+i+1, j*w+i+1) for j in range(m) for i in range(w-1)]; A.add(V, K if sg > 0 else [k[::-1] for k in K], 'grey')
    [ready_box(A, sg*(x-r+.05), v, z+e, .7, .6, .34, sg*pi/2) for e in (-r*.72, r*.72)]


def gallery(out):
    A = P('Galleries'); out.append(A); C = P('Gun_Bays'); C.crease = 40; out.append(C)
    for sg in (1, -1):
        tubs = [(z, R37, 0) for z in S37[sg]]+[(z, R20, 1) for z in S20[sg]]+[(z, 1.35, 2) for z in LAMPT[sg]]
        for z0, z1 in WALK[sg]:
            q = run_(z0, z1, 2.0); X0 = lambda z: min(E(z), W(max(PA, z), 14.0))-.1
            for a, b in zip(q, q[1:]): o = side([(X0(b), b), (GX(b), b), (GX(a), a), (X0(a), a)], sg); A.prism(o, GV-.08, GV-.001, 'grey', top=False); A.prism(o, GV-.001, GV+.002, 'dark', bottom=False)
            A.tube([(sg*GX(z), GV-.05, z) for z in q], .05, 6, 'grey'); at = z0
            for c, r in sorted([(t[0], t[1]) for t in tubs if z1 < t[0] < z0], reverse=True)+[(z1-2, 1.9)]:
                if at-(c+r+.4) > .5: lines_on(A, side([(GX(z)-.07, z) for z in run_(c+r+.4, at, 2.0)], sg), GV, every=1.7)
                at = c-r-.4
            for z in (z0, z1): lines_on(A, [(sg*(E(z)+.05), z), (sg*(GX(z)-.08), z)], GV, every=1.0)
            for z in run_(z0-.5, z1+.5, 2.4): x0 = W(z, 13)-.02; A.front([(sg*x0, GV-.08), (sg*(GX(z)-.05), GV-.08), (sg*(GX(z)-.05), GV-.22), (sg*x0, GV-1.1)][::sg], .05, z, mat='grey')
            for i, z in enumerate(run_(z0-3, z1+3, 7.3)):
                if any(abs(z-t[0]) < t[1]+1.6 for t in tubs): continue
                if i % 2: A.stairs((sg*(E(z)+.5), GV, z-.75), (sg*(E(z)+.5), FD-.1, z+.5), .56)
                else: A.locker(sg*(E(z)+.3), GV, z, 1.2, .85, .42, sg*pi/2, 'grey'); hosecoil(A, sg*(E(z)+.02), GV+1.0, z+1.4, sg*pi/2)
        for z, r, k in tubs:
            x = tubx(z, r) if k < 2 else GX(z)+.75; v = TB if k == 0 else TB+.4 if k == 1 else GV+.05; bay_(C, sg, x, z, r, v, .85 if k == 0 else .8 if k == 1 else .75, min(E(z), W(max(PA, min(PF, z)), 14))-.1)
            if k == 0: C.lathe([(1.25, -.02), (1.25, .05), (0, .05)], sg*x, v, z, 'y', 32, 'grey')
            elif k == 1: C.lathe([(1.0, -.02), (1.0, .05), (0, .05)], sg*x, v, z, 'y', 32, 'grey')
            else: LAMPS.append((sg*x, v+.02, z, sg))


# ---- her quarterdeck under the round-down ----------------------------------------------------------------------------------------------------------------
def stern_deck(out):
    A = P('Quarterdeck'); out.append(A)
    # what shuts the after end of her hangar, its great roller door, a door either side
    A.front([(-W(PA, UD), UD-.02), (-W(PA, HD), HD), (-W(PA, 15), UN(PA)), (W(PA, 15), UN(PA)), (W(PA, HD), HD), (W(PA, UD), UD-.02)], .08, PA+.04, mat='grey')
    A.box(6.4, 5.0, .08, 0, 10.6, PA-.03, .02, 'grey'); [A.cube(6.2, .05, .05, 0, 8.3+.36*k, PA-.08, 'dark') for k in range(14)]; [A.beam((s*3.3, UD, PA-.08), (s*3.3, 13.3, PA-.08), .2, .2, 'grey') for s in (1, -1)]; A.box(7.0, .4, .36, 0, 13.3, PA-.16, .05, 'grey')
    for s in (1, -1):
        for x in (5.0, 7.6): A.push(T(s*x, on_(x, PA)+.13, PA-.02) @ RY(pi)); A.door(0, 0, .02, 'z+', .74, 1.68); A.pop(); A.port(s*(x+1.0 if x < 7 else x-.9), 11.6, PA-.02, 'z-', .18)
        for x, z, r, h in ((6.6, -116.4, .3, .7), (2.0, -121.6, .3, .7), (3.4, -124.4, .26, .6)): mushroom(A, s*x, on_(x, z), z, r, h)
        capstan_(A, s*2.7, on_(2.7, -117.2), -117.2, .8); hatch(A, s*6.4, on_(6.4, -119.0), -119.2, 1.0, 1.4); cable_drum(A, s*7.0, on_(7, -121.6), -122.0, 0, .6, 1.0); bitts_(A, s*(ME(-120.6)-1.0), on_(7, -120.6), -120.6); [raft(A, s*7.6, on_(7.6, -117)+.05+.42*k, -116.6, 1.5, 2.0) for k in range(2)]
    hatch(A, 0, on_(0, -118.6), -118.6, 1.6, 2.0); A.lathe([(1.7, -.02), (1.7, .05), (0, .05)], 0, 8.27, -127.0, 'y', 36, 'grey'); A.lathe([(1.7, on_(0, -127)-.1), (1.7, 8.28)], 0, 0, -127.0, 'y', 36, 'grey')
    K_.lines(A, FR(-115.0), FR(-127.0), 1.6); q = [(ME(z)-.12, z) for z in (-127.0, -128.4, -129.3)]+[(0, -129.86)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: on_(x, max(z, -129.0))-.01, every=1.4)
    K_.gear(A, [FR(-117.4), FR(-125.0)], [FR(-122.4)]); A.tube([(0, 8.0, -129.0), (0, 13.0, -129.9)], .045, 8, 'grey')


# ---- her island: what carries it out over her side; the long house -----------------------------------------------------------------------------------------------
def house(p, o, y0, y1, plan=(), foot=True):
    """A closed house on the outline `o` (port wall going forward first), its bands, its fittings."""
    p.prism(o, y0-.01, y1, 'grey', bottom=False, top=False); footband(p, o, y0) if foot else None; p.tube([(x, y1-.35, z) for x, z in outset(o, .015, True)], .028, 5, 'grey', closed=True); fit(p, o+[o[0]], y0, y1-.1, list(plan), sg=(1,))

HA = [(XI, 30.8), (XI, 57.0), (-10.2, 57.4), (-14.2, 57.4), (-15.6, 56.6), (-15.6, 34.0), (-14.6, 30.8)]                                   # forward: her bridge stands on it
HC = [(XI, 11.6), (XI, 28.6), (-11.0, 29.2), (-13.6, 28.0), (-13.6, 12.4), (-12.4, 11.6)]                                                  # amidships: her uptakes
HE = [(XI, -.6), (XI, 9.4), (-13.8, 9.4), (-15.4, 8.0), (-15.4, -.6)]                                                                     # aft
def island_base(out):
    A = P('Island_Shelf'); A.crease = 30; out.append(A); zz = run_(ISF+4.0, ISA-4.0, 2.2); xo = lambda z: lerp(E(z)-.02, 16.3, max(0, min(1, (ISF+4.0-z)/4.0, (z-ISA+4.0)/4.0))**.8)
    for a, b in zip(zz, zz[1:]): A.prism([(-E(a)+.05, a), (-xo(a), a), (-xo(b), b), (-E(b)+.05, b)], FD-.02, FD+.03, 'deck')
    lo = lambda z: 13.9; V = [(-(xo(z) if j == 0 else W(max(PA, z), 13.2)), FD+.03 if j == 0 else 13.2, z) for z in zz for j in (0, 1)]; V += [(-xo(z), FD-.55, z) for z in zz]; n = len(zz)
    A.add(V, [f for i in range(n-1) for f in ((2*i, 2*i+2, 2*n+i+1, 2*n+i), (2*n+i, 2*n+i+1, 2*i+3, 2*i+1))], 'grey')
    A.tube([(-xo(z)-.02, FD, z) for z in zz], .06, 6, 'grey'); A.tube([(-xo(z)-.01, FD-.55, z) for z in zz], .04, 5, 'grey')
    for z in run_(ISF-1, ISA+1, 3.4): A.tube([(-xo(z)-.01, FD-.5, z), (-W(z, 13.2)-.02, 13.3, z)], .03, 4, 'grey')
    lines_on(A, [(-xo(z)+.08, z) for z in run_(ISF+3.4, 9.4, 2.2)], FD+.03, every=1.8); lines_on(A, [(-xo(z)+.08, z) for z in run_(1.6, ISA-3.4, 2.2)], FD+.03, every=1.8)
    # her inner ends stepped up for the guns ahead and astern of it
    for (x, z, v, a), n_ in zip(G105, 'ABCDEF'):
        A.lathe([(2.45, -.02), (2.45, .06), (2.3, .1), (0, .1)], x, v-.06, z, 'y', 48, 'grey'); A.bolts(28, 2.38, x, v+.02, z, r=.024)
        if v > FD+.3:
            s = 1 if a == 0 else -1; o = [(XI, z-3.1), (XI, z+3.1), (-15.7, z+3.1), (-15.7, z-3.1)]; A.prism(o, FD+.02, v-.04, 'grey', bottom=False, top=False); deck_plate(A, o, v-.03, .08); footband(A, o, FD+.03)
            lines_on(A, [(XI-.08, z-3.0), (XI-.08, z+3.0)], v, h=.9, every=1.5); lines_on(A, [(-15.6, z-3.0), (-15.6, z+3.0)], v, h=.9, every=1.5)
            fit(A, o+[o[0]], FD+.02, v-.05, [(0, .2, 'l'), (0, .7, 'l')] if v-FD < 1.4 else [(0, .3, 'd'), (0, .75, 'g')], sg=(1,)) if v-FD > 1.7 else [A.port(XI, FD+.6, z+e, 'x+', .13) for e in (-1.6, 0, 1.6)]
            A.stairs((-15.0, v-1.0, z+s*4.1), (-15.0, v, z+s*3.0), .6)
        for e in (-1, 1): ready_box(A, x+e*3.0 if e < 0 else -9.35, v-.03, z-(2.2 if a == 0 else -2.2), .95, .8, .45, pi/2)
    vierling = SEATS[-2]; x, y, z = vierling[2:5]; A.prism(ring_of(x, z, 1.8, n=36), y-.12, y-.04, 'grey', top=False); A.prism(ring_of(x, z, 1.8, n=36), y-.045, y-.04, 'deck', bottom=False); shield(A, [(x-1.8*math.sin(a), z+1.8*math.cos(a)) for a in [lerp(.35, pi-.35, i/20) for i in range(21)]], y-.12, y+.7, every=1.0); A.lathe([(1.8, -.08), (1.5, -.5), (.9, -1.4), (.4, -1.9), (0, -2.0)], x, y-.04, z, 'y', 36, 'grey'); A.lathe([(1.0, -.04), (1.0, .02), (0, .02)], x, y, z, 'y', 30, 'grey')
    [A.rod((x+.2, y-.5, z+e), (-W(z, 13.4), 13.4, z+e*.8), .09, 8, 'grey') for e in (-1.1, 1.1)]


def island(out):
    A = P('Island'); A.crease = 26; out.append(A); v = FD+.03
    house(A, HA, v, D1-.08, [(0, .05, 's'), (0, .12, 'd'), (0, .2, 's'), (0, .29, 'g'), (0, .38, 's'), (0, .47, 'b'), (0, .55, 's'), (0, .64, 'd'), (0, .73, 's'), (0, .82, 'g'), (0, .92, 's'), (2, .25, 'd'), (2, .7, 's'), (4, .07, 's'), (4, .17, 'd'), (4, .27, 's'), (4, .38, 'G'), (4, .5, 's'), (4, .6, 'g'), (4, .7, 'd'), (4, .8, 's'), (4, .92, 's'), (6, .3, 's'), (6, .75, 'd')])
    house(A, HC, v, D1-.08, [(0, .08, 's'), (0, .22, 'G'), (0, .4, 'G'), (0, .58, 'G'), (0, .76, 'G'), (0, .92, 's'), (3, .1, 'g'), (3, .28, 'G'), (3, .5, 'd'), (3, .7, 'G'), (3, .9, 's'), (5, .5, 'd')])
    house(A, HE, v, D1-.08, [(0, .15, 's'), (0, .4, 'd'), (0, .65, 's'), (0, .88, 'g'), (1, .3, 's'), (1, .7, 'd'), (3, .25, 's'), (3, .6, 'd'), (3, .88, 's'), (4, .3, 'g'), (4, .7, 'd')])
    # the deck over all three, out to its edge, on brackets and pillars; its rails
    o = [(XI+.06, -.7), (XI+.06, 57.0), (-10.2, 57.55), (-14.3, 57.55), (XO, 56.2), (XO, -.7)]; deck_plate(A, o, D1, .1); [bracket(A, (-15.55, z), (XO, z), D1-.1, .5, .05) for z in run_(55, 35, 2.4)]
    for z in run_(27.4, 1.0, 3.3): A.rod((XO+.12, v, z), (XO+.12, D1-.1, z), .07, 9, 'grey') if not 3 < z < 7.8 else None; A.beam((-13.5 if 12 < z < 28 else -15.3, D1-.2, z), (XO, D1-.2, z), .08, .2, 'grey')
    # to her deck she shows a wall a man high round the foot of the bridge; rails elsewhere
    shield(A, [(XI+.05, 34.4), (XI+.05, 43.6)], D1-.1, D1+1.0, every=1.2); lines_on(A, [(XI-.02, 27.6), (XI-.02, 33.9)], D1, every=1.5); lines_on(A, [(XI-.02, -.5), (XI-.02, 13.4)], D1, every=1.6); lines_on(A, [(XI-.4, -.6), (XO+.4, -.6)], D1, every=1.6)
    lines_on(A, [(XO+.08, z) for z in (34.2, 30, 24, 18, 12, 6, -.4)], D1, every=1.8); lines_on(A, [(XO+.08, 39.2), (XO+.08, 44.0)], D1, every=1.6)
    x, y, z = SEATS[-3][2:5]; q = [(x-1.95*math.sin(a), z+1.95*math.cos(a)) for a in [lerp(-.25, pi+.25, i/24) for i in range(25)]]; A.prism([(XO+.1, z+2.0)]+q+[(XO+.1, z-2.0)], D1-.1, D1+.002, 'grey'); shield(A, q, D1-.1, D1+.85, every=1.0); A.lathe([(1.9, -.1), (1.6, -.6), (1.0, -1.6), (.5, -2.2), (0, -2.4)], x, D1, z, 'y', 36, 'grey'); A.lathe([(1.25, -.02), (1.25, .05), (0, .05)], x, D1, z, 'y', 32, 'grey')
    # the ways through between the houses: ladders up from the flight deck, the trunk over
    A.stairs((-12.6, v, 29.6), (-15.4, D1, 29.8), .7); A.stairs((-12.0, v, 10.4), (-15.4, D1, 10.6), .7)
    for z in (30.4, 9.8): lamp_(A, XI-.6, D1-.4, z, 0)
    for z, w in ((53.4, 1.1), (47.0, 1.1), (37.0, 1.1), (24.6, 1.1), (15.4, 1.1), (5.6, 1.1)): A.push(T(XI+.1, v+1.25, z) @ RY(pi/2)); A.lathe([(.3, 0), (.34, .06), (.34, .16), (.26, .2), (0, .2)], 0, .9, 0, 'z', 18, 'grey') if z in (47.0, 5.6) else None; A.pop()
    for z in (52.0, 44.0, 36.0, 20.0, 3.0): A.tube([(XI+.12, v, z), (XI+.12, D1-.3, z)], .06, 7, 'grey')
    A.tube([(XI+.14, v+2.3, z) for z in (31.4, 56.6)], .05, 6, 'grey'); A.tube([(XI+.14, v+2.5, z) for z in (31.4, 56.6)], .035, 6, 'grey')
    # abaft her uptakes: a radio house, vents, floats
    b = [(-9.6, 6.2), (-9.6, 7.6), (-11.0, 7.6), (-11.0, 6.2)]; A.prism(b, D1-.01, D1+1.7, 'grey', bottom=False); mushroom(A, -14.9, D1, 11.6, .28, .8); mushroom(A, -9.7, D1, 11.4, .24, .7); cowl(A, -15.1, D1, 8.0, -1.4, .3, 1.6); cowl(A, -15.1, D1, 1.4, -1.8, .3, 1.6); ready_box(A, -15.4, D1, 5.0, .95, .8, .45, pi/2)
    [raft(A, -15.0, D1+.05+.42*k, 20.0, 1.5, 2.1) for k in range(3)]; [raft(A, -15.0, D1+.05+.42*k, 23.4, 1.5, 2.1) for k in range(3)]


# ---- her bridge --------------------------------------------------------------------------------------------------------------------------------------------
BO = [(-9.4, 43.6), (-9.4, 53.4), (-10.6, 55.6), (-12.3, 56.2), (-14.0, 55.6), (-15.2, 53.4), (-15.2, 43.6)]                                   # the bridge house
BW = [(-8.3, 45.4), (-8.3, 54.0), (-10.0, 56.7), (-12.3, 57.45), (-14.6, 56.7), (-16.6, 54.0), (-16.6, 45.4)]                                     # the open walk round it
WH = [(-10.0, 45.2), (-10.0, 52.6), (-11.0, 54.4), (-12.3, 54.8), (-13.6, 54.4), (-14.6, 52.6), (-14.6, 45.2)]                                      # the wheelhouse on it
RF_ = [(-9.5, 44.6), (-9.5, 53.0), (-10.7, 55.2), (-12.3, 55.8), (-13.9, 55.2), (-15.1, 53.0), (-15.1, 44.6)]
def lit_(B, y, o, rows, w, h):
    """Her bridge's windows along the walls of `o`: (wall, how many, from, to)."""
    for i, n, t0, t1 in rows:
        (ax, az), (bx, bz) = o[i], o[(i+1) % len(o)]; a = math.atan2(bz-az, -(bx-ax))
        for k in range(n):
            t = lerp(t0, t1, (k+.5)/n)
            with B.at(T(lerp(ax, bx, t), y, lerp(az, bz, t)) @ RY(a)):
                B.box(w+.16, h+.18, .06, 0, 0, .01, .02, 'grey'); B.cube(w, h, .03, 0, 0, .035, 'glass'); B.cube(w+.24, .045, .24, 0, h*.62, .12, 'grey'); [B.lathe([(.022, 0), (0, .024)], e*(w/2+.04), c*(h/2+.045), .04, 'z', 5, 'grey') for e in (-1, 1) for c in (-1, 1)]; B.beam((-.1, h*.5, .07), (.08, -.1, .07), .02, .015, 'dark')


def bridge(out):
    B = P('Bridge'); B.crease = 24; out.append(B)
    # the first storey: her charthouse and plot, a walk with a high bulwark round its fore end
    house(B, BO, D1, D2-.08, [(0, .1, 'd'), (0, .24, 's'), (0, .4, 's'), (0, .58, 'd'), (0, .74, 's'), (0, .9, 's'), (5, .1, 's'), (5, .26, 's'), (5, .42, 'd'), (5, .6, 's'), (5, .76, 'g'), (5, .9, 'd'), (6, .2, 's'), (6, .5, 'd'), (6, .8, 's')]); lit_(B, D1+1.55, BO, ((1, 2, .06, .94), (2, 2, .06, .94), (3, 2, .06, .94), (4, 2, .06, .94)), .62, .62)
    deck_plate(B, BW, D2, .11); shield(B, BW, D2-.12, D2+1.15, every=1.1); windscreen(B, BW[1:6], D2+1.15, .18, .3); lines_on(B, [(-8.4, 45.3), (-16.5, 45.3)], D2, every=1.5)
    for (a, b), (c, d) in (((-9.4, 46.4), (-8.4, 46.4)), ((-9.4, 49.6), (-8.4, 49.6)), ((-9.4, 52.8), (-8.4, 52.8)), ((-10.2, 54.8), (-9.4, 55.7)), ((-14.4, 54.8), (-15.2, 55.7)), ((-15.2, 46.4), (-16.5, 46.4)), ((-15.2, 49.6), (-16.5, 49.6)), ((-15.2, 52.8), (-16.5, 52.8))): bracket(B, (a, b), (c, d), D2-.12, .9, .06)
    # her wheelhouse: lights all round its fore end, a visor over them
    house(B, WH, D2, D3-.08, [(0, .12, 'd'), (0, .3, 's'), (5, .7, 's'), (5, .88, 'd'), (6, .3, 's'), (6, .7, 'g')]); lit_(B, D2+1.5, WH, ((0, 4, .42, .98), (1, 2, .06, .94), (2, 2, .04, .96), (3, 2, .04, .96), (4, 2, .06, .94), (5, 4, .02, .58)), .66, .74)
    q = outset(WH, .02, True); [B.tube([(x, v, z) for x, z in q], .03, 5, 'grey', closed=True) for v in (D2+.95,)]
    # the open bridge on its roof
    deck_plate(B, RF_, D3, .12, 'wood'); shield(B, RF_, D3-.14, D3+1.15, every=1.1); windscreen(B, RF_[1:6], D3+1.15, .18, .3); lines_on(B, [(-9.6, 44.7), (-15.0, 44.7)], D3, every=1.5); [bracket(B, a, b, D3-.12, .5, .05) for a, b in (((-10.0, 47), (-9.5, 47)), ((-10.0, 50), (-9.5, 50)), ((-14.6, 47), (-15.1, 47)), ((-14.6, 50), (-15.1, 50)))]
    for x, z, a in ((-10.4, 53.2, .7), (-14.2, 53.2, -.7), (-9.0, 52.2, 1.4), (-15.9, 52.2, -1.4)): target_post(B, x, D3 if abs(x+12.3) < 3 else D2, z, a)
    pelorus(B, -12.3, D3, 54.4); voicepipes(B, -11.2, D3, 54.7, pi, 3); voicepipes(B, -13.4, D3, 54.7, pi, 3); stand_box(B, -12.3, D3, 52.9, pi, 0); duckboard(B, -12.3, D3, 53.6, 2.6, .7); lookout(B, -10.1, D3, 50.4, pi/2); lookout(B, -14.5, D3, 50.4, -pi/2); jbox(B, -9.6, D3+.9, 48.6, -pi/2); speaker(B, -10.0, D2+1.9, 47.4, pi/2); phone(B, -9.38, D1+1.2, 46.0, pi/2)
    lookout(B, -8.95, D2, 49.0, pi/2); lookout(B, -16.0, D2, 49.0, -pi/2); pelorus(B, -9.0, D2, 54.0); pelorus(B, -15.8, D2, 54.0); duckboard(B, -9.1, D2, 50.6, .7, 2.0); duckboard(B, -15.8, D2, 50.6, .9, 2.0)
    for x, s in ((-8.95, 1), (-15.95, -1)): signal_(B, x, D2, 46.6, s*pi/2)
    # the rangefinder on her open bridge
    B.lathe([(1.55, 0), (1.42, .1), (1.42, .5), (0, .5)], XC, D3-.02, 48.6, 'y', 40, 'grey'); cupola(B, XC, D3+.42, 48.6, 3.1, False)
    B.stairs((-15.75, D1, 41.6), (-15.75, D2, 45.0), .66); B.stairs((-10.7, D2, 44.4), (-10.7, D3, 45.2), .6) if False else B.rungs(-12.3, D2+.3, D3-.05, 45.2, 'z-', .42, .33, .12); B.rungs(-11.4, D1+.3, D2-.05, 43.6, 'z-', .42, .33, .12); [lifebuoy_(B, x, D2+.4, 47.8, s) for x, s in ((-8.22, 1), (-16.68, -1))]
    # flag lockers abaft it, the signal yard's halyards made fast by them
    for x in (-10.4, -14.2): B.box(1.5, 1.15, .6, x, D1+.6, 42.4, .03, 'grey'); [B.cube(.02, 1.0, .02, x-.7+.2*k, D1+.6, 42.08, 'dark') for k in range(8)]; [B.cube(1.4, .02, .02, x, D1+.2+.25*k, 42.08, 'dark') for k in range(5)]


def signal_(p, x, y, z, yaw):
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.2, 0), (.2, .05), (.07, .1), (.07, .95), (0, .95)], ax='y', seg=14, mat='grey'); p.beam((-.24, .95, 0), (.24, .95, 0), .05, .06, 'grey'); [p.beam((q*.24, .95, 0), (q*.24, 1.25, 0), .03, .05, 'grey') for q in (-1, 1)]; p.lathe([(0, -.2), (.15, -.18), (.2, -.05), (.2, .2), (.17, .22), (0, .2)], 0, 1.25, 0, 'z', 18, 'grey'); p.lathe([(.17, .225), (0, .225)], 0, 1.25, 0, 'z', 16, 'glass')


# ---- the tower of her main director, her mast ------------------------------------------------------------------------------------------------------------
TZ, TX = 31.8, -12.1
def tower(out):
    A = P('Tower'); A.crease = 28; out.append(A); top = 33.4; A.lathe([(1.5, 0), (1.5, .12), (1.32, .2), (1.32, top-D1-1.6), (1.5, top-D1-1.0), (2.1, top-D1-.14), (2.1, top-D1-.1)], TX, D1, TZ, 'y', 44, 'grey')
    for v in run_(D1+2.2, top-2.2, 2.3): A.ring(1.33, .028, TX, v, TZ, 'y', 44, 4, 'grey')
    for a in run_(0, 5.8, .7854): A.push(T(TX, 0, TZ) @ RY(a)); A.beam((0, D1+.2, 1.325), (0, top-1.7, 1.325), .08, .02, 'grey'); A.pop()
    A.push(T(TX, 0, TZ) @ RY(-pi/2)); A.rungs(0, D1+.4, top-.2, 1.32, 'z+', .42, .33, .14); [A.port(0.0, v, 1.33, 'z+', .15) for v in ()]; A.pop()
    for a, v in ((.6, 21.4), (.6, 25.2), (.6, 28.8), (2.6, 23.2), (2.6, 27.0), (-2.4, 23.2), (-2.4, 27.0)): A.push(T(TX, 0, TZ) @ RY(a)); A.port(0, v, 1.325, 'z+', .15); A.pop()
    A.push(T(TX, 0, TZ) @ RY(.1)); A.door(0, D1+.12, 1.3, 'z+', .66, 1.6); A.pop()
    # half way: a gallery with the sights of her light guns; at the head the great rangefinder and its aerial
    for v, r, scr in ((26.4, 2.5, 1.0), (top, 3.0, 1.05)):
        o = ring_of(TX, TZ, r, n=36); deck_plate(A, o, v, .11); shield(A, o, v-.12, v+scr, closed=True, every=1.1)
        for k in range(8): a = 2*pi*k/8; bracket(A, (TX+1.3*math.sin(a), TZ+1.3*math.cos(a)), (TX+(r-.1)*math.sin(a), TZ+(r-.1)*math.cos(a)), v-.1, 1.0, .05)
    for a in (.9, -.9): target_post(A, TX+1.9*math.sin(a), 26.4, TZ+1.9*math.cos(a), a)
    lookout(A, TX+1.85, 26.4, TZ-.7, 1.9); lookout(A, TX-1.85, 26.4, TZ-.7, -1.9)
    A.lathe([(1.7, 0), (1.55, .1), (1.55, .7), (0, .7)], TX, top, TZ, 'y', 44, 'grey'); cupola(A, TX, top+.62, TZ, 3.6, True)
    # her mast, stepped against it: a pole, its yard, the lamps on it
    M_ = P('Foremast'); out.append(M_); z0 = 29.0; at = pole(M_, (TX, D1, z0), (TX, 47.0, z0-.3), table([(D1, .34), (33, .28), (40, .16), (47, .07)])); [M_.beam((TX, v, z0-.05), (TX, v, TZ-1.3), .1, .14, 'grey') for v in (22.0, 26.0, 30.0)]
    M_.push(T(TX, 0, 0)); yard_on(M_, 39.2, z0-.22, 5.4); yard_on(M_, 42.6, z0-.26, 2.8); M_.pop(); M_.lathe([(.12, 0), (.12, .06), (.09, .1), (.09, .3), (0, .36)], TX, 47.0, z0-.3, 'y', 12, 'glass')
    M_.rungs(TX, D1+.5, 38.6, z0-.32, 'z-', .36, .36, .1); mattress(M_, TX, 36.4, z0-1.25, 2.6, 1.7, pi); M_.lathe([(.45, 0), (.45, .1), (.2, .3), (.2, .9)], TX, 34.9, z0-1.25, 'y', 18, 'grey'); M_.beam((TX, 34.95, z0), (TX, 34.95, z0-1.7), .7, .1, 'grey'); [M_.rod((TX+e, 34.9, z0-1.6), (TX, 33.6, z0-.2), .035, 6, 'grey') for e in (-.3, .3)]
    for v in (37.4, 38.2): M_.box(.34, .24, .3, TX, v, z0+.35, .04, 'grey'); M_.lathe([(.1, 0), (0, .06)], TX, v, z0+.5, 'z', 12, 'glass')


# ---- her funnel -------------------------------------------------------------------------------------------------------------------------------------------------
FZ0, FA_, FF_, FHW = 20.6, 14.4, 26.8, 1.95
def funnel(out):
    A = P('Funnel'); A.crease = 32; out.append(A); C = P('Funnel_Cap'); C.crease = 40; out.append(C); n = 15; cx = XC+.55; PV, CV = 27.6, 28.3
    st = [(FHW*math.cos(t), FF_-FHW+FHW*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(-FHW*math.cos(t), FA_+FHW-FHW*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]; mid = []
    for i, p in enumerate(st):
        mid.append(p)
        if i in (n, 2*n+1): q = st[(i+1) % len(st)]; mid += [(p[0], lerp(p[1], q[1], k/6)) for k in range(1, 6)]
    st = mid; N = len(st); ring = lambda k, y, dz=0.0: [(cx+x*k, y, FZ0+(z-FZ0)*(1+(k-1)*FHW/6.2)+dz) for x, z in st]
    A.loft([ring(1.12, D1-.02), ring(1.08, D1+.7), ring(1.0, D1+1.2), ring(1.0, 23), ring(1.0, CV+.4)], 'grey', caps=False)
    for v in run_(D1+2.4, CV-.6, 1.55): A.tube(ring(1.006, v), .035, 5, 'grey', closed=True)
    for i in range(0, N, 4): x, z = st[i]; A.beam((cx+x*1.004, D1+1.3, z), (cx+x*1.004, CV-.7, z), .07, .02, 'grey')
    # her cap: it climbs from its after lip to a dome forward, the mouth laid back along the top
    f = lambda z: max(0, min(1, (z-FA_)/(FF_-FA_))); H = lambda z: 1.0+4.9*(lambda q: q*q*(3-2*q))(min(1, f(z)*1.12+.02)); rows = []; m = 10
    for j in range(m+1):
        t = j/m; k = 1.03-.40*(1-math.cos(pi/2*t))**1.1; rows.append([(cx+x*k, CV+H(z)*math.sin(pi/2*t)**.95, FZ0-.4*t+(z-FZ0)*(1-.16*(1-math.cos(pi/2*t)))-(1.0*t**3 if z > FZ0 else 0)) for x, z in st])
    C.loft([ring(1.0, CV-.12), ring(1.05, CV-.06), ring(1.05, CV+.12)]+rows, 'black', caps=False); lip = rows[-1]; C.tube(lip, .09, 7, 'black', closed=True)
    inn = [(cx+(x-cx)*.95, y-.5, z) for x, y, z in lip]; C.loft([lip, inn, [(x, y-1.3, z) for x, y, z in inn]], 'dark', caps=False); C.add([(x, y-1.3, z) for x, y, z in inn], [tuple(range(N))], 'black'); C.add([(x, y-1.3, z) for x, y, z in inn], [tuple(range(N))[::-1]], 'black')
    ys = table(sorted({round(z, 3): y for x, y, z in lip}.items())); hw = lambda z: max([abs(x-cx) for x, y, zz in lip if abs(zz-z) < .8] or [0]); za, zb = min(p[2] for p in lip), max(p[2] for p in lip)
    for z in run_(zb-.8, za+.8, 1.25): C.beam((cx-hw(z)*.98, ys(z)-.05, z), (cx+hw(z)*.98, ys(z)-.05, z), .06, .2, 'dark')
    q_ = run_(zb-.3, za+.3, .9); [C.beam((cx+e, ys(a)-.05, a), (cx+e, ys(b)-.05, b), .06, .2, 'dark') for e in (-.55, .55) for a, b in zip(q_, q_[1:])]
    for v in (.35, .62): j = int(m*v); C.tube([(cx+(x-cx)*1.006, y+.01, z) for x, y, z in rows[j]], .03, 5, 'dark', closed=True)
    # the platform round it under the cap, its rail; another lower down with her searchlights
    o = [(cx+x*1.0+math.copysign(.95, x) if abs(x) > .2 else cx+x, z+(.95 if z > FF_-FHW else -.95 if z < FA_+FHW else 0)*min(1, abs((z-(FF_-FHW if z > FZ0 else FA_+FHW))/FHW))) for x, z in st]; o = [q for i, q in enumerate(o) if i == 0 or math.dist(q, o[i-1]) > .05]
    deck_plate(A, o, PV, .08, 'dark'); lines_on(A, o+[o[0]], PV, h=.95, every=1.6)
    for i in range(0, N, 4): x, z = st[i]; a = (cx+x*.98, z); b = (cx+x*(1+.8/FHW) if abs(x) > .3 else cx+x, z+(0 if FA_+FHW < z < FF_-FHW else math.copysign(.75, z-FZ0))); bracket(A, a, b, PV-.08, .8, .05)
    # searchlights: one on a stage abaft it, one on her outer side
    for x, z, back in ((cx, 11.9, (cx, 14.6)), (-15.35, 19.2, (cx-FHW, 19.2))):
        v = 25.2 if z < 12 else 23.6; r = 1.6; o2 = ring_of(x, z, r, n=30); deck_plate(A, o2, v, .1); shield(A, o2, v-.1, v+.62, closed=True, every=1.1); LAMPS.append((x, v+.02, z, -1))
        d = Vector((back[0]-x, 0, back[1]-z)).normalized(); nrm = Vector((d.z, 0, -d.x)); [A.rod((x+nrm.x*e-d.x*.3, v-.1, z+nrm.z*e-d.z*.3), (back[0]+nrm.x*e, v-2.4, back[1]+nrm.z*e), .09, 8, 'grey') for e in (-.8, .8)]; A.prism([(x+nrm.x*.9+d.x*.6, z+nrm.z*.9+d.z*.6), (back[0]+nrm.x*.9, back[1]+nrm.z*.9), (back[0]-nrm.x*.9, back[1]-nrm.z*.9), (x-nrm.x*.9+d.x*.6, z-nrm.z*.9+d.z*.6)], v-.09, v-.01, 'grey')
    # steam pipes up its flanks, the siren, ladders, louvred trunks at its foot
    for z, r, tp in ((16.8, .13, 31.2), (17.3, .1, 30.8), (23.6, .13, 34.4)):
        for s in (1, -1): x = cx+s*(FHW+.03+r); A.tube([(x, D1+1.3, z), (x, CV+.2, z), (x+s*.12, CV+.8, z), (x+s*.06, tp-1.4, z)], r, 9, 'grey'); [A.cube(.18, .07, r*2+.14, cx+s*(FHW+r*.5), v, z, 'grey') for v in (21.4, 24.2, 26.8)]
    for s in (1, -1): X = 'x+' if s > 0 else 'x-'; A.rungs(cx+s*FHW, D1+1.2, PV-.1, 20.4, X, .42, .33, .14); [grille(A, cx+s*(FHW+.005), 21.6, z, s*pi/2, 1.5, 1.0, lid=False) for z in (18.4, 22.2)]; A.lathe([(.1, 0), (.1, .25), (.18, .35), (.18, .9), (.12, 1.05), (0, 1.07)], cx+s*.7, PV+.9, FF_+.9, 'y', 16, 'brass'); A.beam((cx+s*.7, PV+.88, FF_-.3), (cx+s*.7, PV+.88, FF_+1.0), .1, .08, 'grey')
    A.rungs(cx, D1+1.2, PV-.1, FF_, 'z+', .42, .33, .14)


# ---- her four ball directors -----------------------------------------------------------------------------------------------------------------------------------
def directors(out):
    A = P('Directors'); out.append(A)
    for z, h, yaw, r in ((40.2, 2.3, 0, 1.78), (35.9, 4.4, 0, 1.78), (8.8, 4.2, pi, 1.78), (3.2, 2.2, pi, 1.78)):
        x = -12.0; sphere(A, x, D1, z, r, yaw, 1.25, h+.9); A.push(T(x, 0, z) @ RY(-pi/2)); A.rungs(0, D1+.3, D1+h, 1.35, 'z+', .4, .33, .13); A.pop(); [A.ring(1.36, .025, x, v, z, 'y', 40, 4, 'grey') for v in (D1+.9, D1+h*.75)]
        A.push(T(x, 0, z) @ RY(pi/2)); [A.port(0, v, 1.35, 'z+', .14) for v in run_(D1+1.4, D1+h, 1.9)]; A.pop()
    A.prism([(-11.0, 37.2), (-11.0, 38.9), (-13.0, 38.9), (-13.0, 37.2)], D1-.01, D1+2.3, 'grey', bottom=False); A.prism([(-11.0, 5.2), (-11.0, 6.9), (-13.0, 6.9), (-13.0, 5.2)], D1-.01, D1+2.1, 'grey', bottom=False)


# ---- along her deck's edge: the folding wind screens, the crane, the floats hung on her side ---------------------------------------------------------------------------------
SCRN = {1: [(38.6, 22.4), (-8.6, -23.6), (-44.0, -56.6), (-65.2, -90.0)], -1: [(-43.2, -56.6), (-64.6, -89.6)]}
def edge_gear(out):
    A = P('Wind_Screens'); out.append(A); C = P('Crane'); out.append(C); F = P('Floats'); out.append(F)
    for sg in (1, -1):
        for z0, z1 in SCRN[sg]:
            m = max(2, round((z0-z1)/4.2)); zs = [lerp(z0, z1, i/m) for i in range(m+1)]; lo, hi = (lambda z: (E(z)+.22, FD+.18)), (lambda z: (E(z)+1.75, FD+1.95))
            for i, z in enumerate(zs):
                (a, b), (c, d) = lo(z), hi(z); A.tube([(sg*(a-.02), b-.5, z), (sg*a, b, z), (sg*c, d, z)], .06, 7, 'grey'); A.rod((sg*lerp(a, c, .72), lerp(b, d, .72), z), (sg*(E(z)+.95), GV+.05, z-.5), .035, 6, 'grey'); A.rod((sg*lerp(a, c, .72), lerp(b, d, .72), z), (sg*(E(z)+.95), GV+.05, z+.5), .035, 6, 'grey')
            for a, b in zip(zs, zs[1:]):
                a, b = a-.1, b+.1; V = []
                for t in (.12, .5, .97): V += [(sg*lerp(lo(z)[0], hi(z)[0], t), lerp(lo(z)[1], hi(z)[1], t), z) for z in (a, b)]
                A.add(V, [(0, 1, 3, 2), (2, 3, 5, 4)], 'canvas'); A.add([(x+sg*.012, y-.012, z) for x, y, z in V], [(2, 3, 1, 0), (4, 5, 3, 2)], 'canvas'); [A.tube([V[i], V[i+1]], .028, 5, 'grey') for i in (0, 2, 4)]; A.rod(V[0], V[5], .012, 4, 'rail'); A.rod(V[1], V[4], .012, 4, 'rail')
        # her floats, hung in frames on her side under the walk
        for z in run_(-73.5 if sg < 0 else -71.0, -91.0, 2.6):
            x = W(z, 13)+.26; F.push(T(sg*x, 12.35, z) @ RZ(-sg*(pi/2-.06))); raft_flat(F, 0, 0, 0, 2.0, 2.2, .2); F.pop(); [F.tube([(sg*(x-.25), 13.5, z+e), (sg*(x+.3), 13.4, z+e), (sg*(x+.3), 11.3, z+e), (sg*(x-.2), 11.15, z+e)], .03, 5, 'grey') for e in (-.7, .7)]
    # the crane that hoisted her seaplanes and boats, laid down along her deck's edge
    x, z = -(E(-29)+.55), -28.6; C.lathe([(1.3, 13.4), (1.3, FD-.1), (1.45, FD), (1.45, FD+.12), (0, FD+.12)], x, 0, z, 'y', 40, 'grey'); [bracket(C, (-W(z+e, 13.4), z+e), (x-.9, z+e), 13.5, 1.8, .06) for e in (-.9, .9)]; C.lathe([(1.3, 13.4), (.5, 12.2), (0, 12.0)], x, 0, z, 'y', 40, 'grey')
    with C.at(T(x, FD+.12, z) @ RY(pi-.03)):
        C.lathe([(1.2, 0), (1.2, .14), (1.0, .2), (0, .2)], ax='y', seg=36, mat='grey'); C.box(1.7, 1.3, 2.0, 0, .85, -.2, .07, 'grey'); C.box(.9, .8, .6, 0, 1.0, -1.4, .05, 'grey'); [C.cube(.5, .4, .03, q*.86, 1.2, .1, 'glass', RY(q*pi/2)) for q in (-1, 1)]
        for q in (-1, 1):
            p_ = lambda t: (q*lerp(.8, .28, t), lerp(.55, .42, t), lerp(.7, 12.4, t)); C.tube([p_(t) for t in (0, 1)], .1, 8, 'grey'); C.tube([(p_(t)[0], p_(t)[1]+lerp(.9, .35, t), p_(t)[2]) for t in (0, 1)], .08, 8, 'grey')
            for i in range(9): a, b = i/9, (i+1)/9; u = lambda t: Vector(p_(t)); w = lambda t: Vector(p_(t))+Vector((0, lerp(.9, .35, t), 0)); C.rod(tuple(u(a)), tuple(w(b)), .035, 5, 'grey'); C.rod(tuple(w(b)), tuple(u(b)), .035, 5, 'grey')
            C.rod((q*.6, 1.4, -.6), (q*.55, 2.5, -1.2), .08, 7, 'grey'); C.rod((q*.55, 2.5, -1.2), (q*.7, 1.4, .5), .06, 7, 'grey')
        for i in range(9): t = (i+.5)/9; C.beam((-lerp(.8, .28, t), lerp(.55, .42, t), lerp(.7, 12.4, t)), (lerp(.8, .28, t), lerp(.55, .42, t), lerp(.7, 12.4, t)), .07, .07, 'grey')
        C.lathe([(.32, -.5), (.32, .5)], 0, 2.5, -1.2, 'x', 18, 'dark'); C.lathe([(.36, -.24), (.36, .24)], 0, .7, 12.4, 'x', 20, 'dark'); [C.rod((e, 2.7, -1.0), (e, 1.05, 12.2), .018, 4, 'dark') for e in (-.2, 0, .2)]; C.box(.3, .5, .3, 0, .1, 11.6, .04, 'dark')


# ---- the aerial masts along her edge, that lay down when she flew; the wires ------------------------------------------------------------------------------------
AM = {1: [(33.8, 15.6), (-14.4, 15.6), (-52.4, 14.6), (-79.0, 14.0)], -1: [(-54.6, 14.6), (-79.0, 14.0)]}
def masts(out):
    A = P('Aerial_Masts'); out.append(A)
    for sg in (1, -1):
        for z, h in AM[sg]:
            x = sg*(GX(z)+.45); v = GV-.25; A.box(.9, .9, .9, x, v, z, .08, 'grey'); bracket(A, (sg*(W(z, 13)-.02), z), (x+sg*.4, z), v-.4, 2.0, .1); A.lathe([(.27, 0), (.25, 4.4), (.33, 4.5), (.33, 4.8), (.19, 4.95), (.13, h), (0, h+.05)], x, v+.4, z, 'y', 18, 'grey')
            A.push(T(x, 0, z) @ RY(-pi/2 if sg > 0 else pi/2)); A.rungs(0, v+.9, v+h-.4, .16, 'z+', .3, .38, .16); [A.tube([(e, v+.8, .33), (e, v+h-.3, .33)], .014, 4, 'rail') for e in (-.15, .15)]; A.pop(); A.beam((x-.5, v+h+.1, z), (x+.5, v+h+.1, z), .06, .06, 'grey'); A.rod((x, v+.3, z), (x, v+.1, z-2.6), .07, 7, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); top = lambda sg, i: (sg*(GX(AM[sg][i][0])+.45), GV+.2+AM[sg][i][1], AM[sg][i][0])
    def span(a, b, sag=.5, r=.016, n=8):
        A_, B_ = Vector(a), Vector(b); w.tube([A_+(B_-A_)*t-Vector((0, 4*sag*t*(1-t), 0)) for t in [i/n for i in range(n+1)]], r, 4, 'rail'); [w.lathe([(0, -.2), (.045, -.12), (.03, 0), (.045, .12), (0, .2)], *(A_+(B_-A_)*t-Vector((0, 4*sag*t*(1-t), 0))), 'z', 6, 'dark') for t in (.04, .96)]
    for sg in (1, -1):
        for i in range(len(AM[sg])-1): [span(tuple(Vector(top(sg, i))+Vector((e, .1, 0))), tuple(Vector(top(sg, i+1))+Vector((e, .1, 0))), .8) for e in (-.45, .45)]
    for e, z in ((-3.4, 42.4), (-1.8, 42.6), (1.8, 42.6), (3.4, 42.4)): w.rod((TX+e, 39.1, 28.78), (TX+e*.62, D1+1.2, z), .009, 3, 'rail')
    for e in (-1, 1): w.rod((TX+e*.1, 41.5, 28.8), (TX+e*3.4, D1+.1, 27.2 if e < 0 else 28.4), .016, 4, 'rail') if e < 0 else None
    span((TX, 46.4, 28.7), (cxw(), 36.0, 24.6), .1) if False else None
