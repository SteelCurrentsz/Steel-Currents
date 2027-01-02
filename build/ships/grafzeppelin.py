"""Steel Currents: Naval Battles. The carrier Graf Zeppelin (Remodeled), laid out over the owner's five pictures of her (2 Jan 2027):
her clipper bow open under the braced fore end of her flight deck, the deck flush on her sides from there aft with a planked
walk all along under its edge, sixteen 15 cm in pairs in recesses low on her quarters, her bulges, and to starboard one long
low island: conning house, four ball directors, a tower with its head of steel tubs, a great funnel with a raked plum-dark cap.

The pictures' cameras were solved from points seen in two or more of them, so a place here is a place measured (to about a hand;
what only one side shows is taken as the same on the other). Her hull and sides are here, what stands over her deck and along
its edge is grafzeppelin_up.py. Her lines are in grafzeppelin_lines.py. Metres: x to port, z ahead of her middle, y over her
waterline. The game lays her flight deck's planking, her lifts and her hangars' insides itself."""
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
UD, FD = 6.0, 13.4                                                                   # her upper deck, her flight deck
ZF, ZA, ZK = 114.2, -127.6, -108.0                                                   # the flight deck's two ends; where it begins to round down
def FDY(z): return FD-1.6*(max(0, ZK-z)/(ZK-ZA))**1.7
E = table([(ZA, 8.7), (-124, 9.5), (-120, 10.2), (-112, 11.1), (-100, 12.1), (-80, 13.3), (-60, 14.1), (-45, 14.5), (-20, 14.6), (20, 14.5), (45, 14.35), (55, 14.0), (66, 13.3), (76, 12.5), (84, 11.95), (91, 11.5), (100, 10.7), (108, 9.9), (ZF, 9.4)])       # its half-breadth
DRUMS = {1: [99.2, 97.0, 95.0, 93.0, 90.9, 88.9, 86.9, 84.85, 82.8], -1: [103.0, 95.6, 93.4, 91.3, 88.6]}   # the smoke floats stood along it forward
EG = {sg: (lambda z, a=min(q)-1.0, b=max(q)+1.0: E(z)-1.62*max(0, min(1, (z-a+.6)/.6, (b+.6-z)/.6))) for sg, q in DRUMS.items()}   # the runway's own edge, inside them
UN = lambda z: FDY(z)-.45
LIFTS = [(6.5, -94.8, -81.2), (6.5, -27.2, -13.6), (6.5, 50.2, 63.8)]
PF, PA, HB = 90.0, -114.0, 8.9                                                        # where her flush sides end, fore and aft; the wall inside them
CAS, HD = 9.35, 11.0                                                                  # the head of the gun recesses; the deck over her side openings
ISA, ISF, XI, XO = -13.1, 58.7, -9.7, -16.3                                            # her island: its ends, its inner wall, its outer edge
D1, D2, D3 = 16.0, 15.2, 14.2                                                         # its decks: over the long base, and the two it steps down by aft

def H8(z): return L.half(z, UD-.02)
def W(z, y):
    """Her flush side over the upper deck."""
    t = max(0, min(1, (y-UD)/(UN(z)-UD))); return lerp(H8(z), E(z)-.05, t**1.05)

# ---- her foredeck: its line and height -------------------------------------------------------------------------------
FCY = lambda z: 8.55+.4*(max(0, z-90)/42)**2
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
A3 = 14.6                                                                              # the stand of the third 10.5 cm, before her island
G105 = [(-13.0, 78.0, FD+.02, 0), (-13.0, 69.6, FD+.02, 0), (-13.0, 62.3, A3, 0), (-13.0, -2.7, D2, pi), (-13.0, -9.8, D3, pi), (-13.0, -16.4, FD+.02, pi)]
GV, TB = 12.1, 11.9                                                                    # the walk under her deck's edge; the floor of the gun bays on it
GX = lambda z: max(E(z), W(max(PA, min(PF, z)), 11.5))+2.1
S37 = {1: [79.9, 19.2, 7.3, -61.7], -1: [-40.8, -61.7]}
S20 = {1: [65.0, 43.8, -4.8, -40.2, -93.4, -105.6], -1: [-93.4, -105.6]}
SEATS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(G15): SEATS.append(('c15gz', f'Casemate_{s}{i+1}', sg*x, UD+.16, z, sg*a))
for i, (x, z, v, a) in enumerate(G105): SEATS.append(('dp105', f'Flak105_{i+1}', x, v+.08, z, a))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(S37[sg]): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*(GX(z)+.25), TB+.06, z, sg*pi/2))
    for i, z in enumerate(S20[sg]): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*(GX(z)+.1), TB+.06, z, sg*pi/2))
SEATS += [('aa37d', 'Flak37_Bow', 0, FCY(121)+.16, 120.2, 0), ('aa37d', 'Flak37_Island', -11.55, D1+.05, 43.3, pi/2), ('aa20q', 'Vierling_Stern', 0, 7.1, -122.4, pi)]
SHEET = {'main': ['c15gz'], 'piece': 'main', 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'aa': [
    ('dp105', '10.5 cm SK C/33', 105, 4.2, 6400, 'dp', (-.14, 1.396), ['Her six 10.5 cm twins, all to starboard on her flight deck in line with her island: three', 'forward of it and three abaft, the inner ones stepped up to fire over the outer.'], 'dp'),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Eight 3.7 cm twins: on round stands along her deck edge, on her island and right forward.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .12, 1900, 'aa20q', (-.17, 1.57), ['And nine fourfold 2 cm, in bays along her deck edge and right aft.'])]}
FIT = dict(seed=61, dense=1.1, bridges=('Island', 'Conning_House', 'Tower_Head'))
XC = -12.3
VIEWS = {'bow': ((-92, 26, 206), (0, 7, 64), 34), 'bowp': ((84, 24, 204), (0, 7, 68), 34), 'quarter': ((96, 34, -210), (0, 7, -66), 34), 'quarters': ((-96, 28, -206), (0, 7, -64), 34), 'port': ((310, 18, 0), (0, 10, 0), 46), 'stbd': ((-310, 18, 0), (0, 14, 0), 46), 'top': ((0, 340, 0), (0, 0, .01), 44),
         'island': ((-62, 32, 74), (XC, 21, 26), 40), 'islandp': ((26, 34, 72), (XC, 22, 28), 42), 'islanda': ((-50, 34, -40), (XC, 20, 8), 42), 'bridge': ((-32, 27, 78), (XC, 18, 48), 38), 'bridgep': ((12, 27, 72), (XC, 18, 46), 38), 'tower': ((-38, 40, 52), (XC, 31, 30), 40),
         'fore': ((26, 20, 142), (0, 10, 108), 44), 'side': ((52, 16, 16), (14, 10, -8), 46), 'sides': ((-52, 16, -8), (-14, 11, -26), 46), 'stern': ((32, 13, -160), (0, 7, -114), 40), 'under': ((-40, -16, -142), (0, -4, -96), 36)}
LAMPS = []
FACE_EACH = (6.5, 52, -128, 118, 15)


def build():
    LAMPS.clear(); out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=40, camber=.014, across=12, paint=lambda z: 'deck' if z > -112 else 'wood'); H.crease = 40; out.append(H)
    import grafzeppelin_up as U
    for f in (underwater, on_side, foredeck, flight_deck, upperworks, sponsons, stern_deck, *U.PARTS): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'c15gz': 30, 'dp105': 28})


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    K_.screws(K, [(5.9, FR(-72), -6.3, 5.9, FR(-94.9), -7.0, ((FR(-92.8), 3.6, 6.2),), 2.25*FEET*1.15), (2.1, FR(-84), -6.6, 2.0, FR(-108.1), -7.15, ((FR(-105.9), .9, 3.2),), 2.2*FEET*1.1)]) if False else shafts(K)
    for s in (1, -1): rudder(K, [(-7.5, -111.9), (-6.86, -111.7), (-6.8, -109.6), (-5.0, -109.3), (-3.4, -109.0)], [(-7.5, -117.0), (-5.0, -117.3), (-3.2, -117.4)], .7, x=s*2.84); K.lathe([(.42, -3.6), (.42, -1.6)], s*2.84, 0, -112.4, 'y', 22, 'hull')
    bilge_keel(K, L, -36, 38, y=lambda z: -7.0+.0011*abs(z)**1.7, d=.8)
    for z in (104.0, 90.0):                                                               # her two Voith-Schneider units, the blades let down under her keel
        K.lathe([(1.15, .05), (1.15, -.16), (1.05, -.22), (0, -.22)], 0, -8.5, z, 'y', 36, 'hull')
        for k in range(5): a = 2*pi*k/5+.3; x, q = .82*math.sin(a), z+.82*math.cos(a); K.loft([[(x+c*math.cos(a)*w-d*math.sin(a), v, q-c*math.sin(a)*w-d*math.cos(a)) for c, d in ((-.34, 0), (-.1, .07), (.3, .01), (.3, -.01), (-.1, -.07))] for v, w in ((-8.68, 1), (-9.7, .9), (-10.15, .5))], 'hull')


def shafts(K):
    for s in (1, -1):
        for x0, z0, y0, x1, z1, y1, r, zs in ((5.9, -74, -6.1, 5.9, -94.9, -7.0, 2.3, -92.9), (2.2, -86, -6.5, 2.0, -108.1, -7.15, 2.2, -105.9)):
            K.tube([(s*x0, y0, z0), (s*x1, y1, z1+.5)], .27, 14, 'hull'); K.lathe([(.27, 0), (.44, .3), (.46, 1.5), (.4, 1.9), (0, 1.9)], s*x1, lerp(y1, y0, .09), zs-.9, 'z', 20, 'hull')
            at = Vector((s*x1, lerp(y1, y0, .09), zs)); [foil(K, at, Vector((s*(x1+e), -3.2, zs+.5)), 1.5, .13) for e in (-1.9, 1.5)]
            K.lathe([(.42, 0), (.44, -.5), (.34, -1.0), (.12, -1.35), (0, -1.4)], s*x1, y1, z1+.3, 'z', 20, 'bronze')
            for k in range(3):
                a = 2*pi*k/3+.5; V = []
                for t in [i/7 for i in range(8)]: q = lerp(.36, r, t); w = .62*math.sin(pi*min(1, .2+t*.78))**.7*(1 if t < 1 else .25); p_ = lerp(1.05, .5, t); V += [(s*x1+math.sin(a)*q+math.cos(a)*c*w*math.cos(p_), y1+math.cos(a)*q-math.sin(a)*c*w*math.cos(p_), z1+s*c*w*math.sin(p_)) for c in (-1, 0, 1)]
                F_ = [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3) for i in range(7) for j in (0, 1)]; K.add(V, F_, 'bronze'); K.add(V, [f[::-1] for f in F_], 'bronze')


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
sc = bind(be.sc); sc.__defaults__ = (.16, lambda z, v: H8(z) if v > UD else L.half(z, v)); XH = lambda z, v: L.half(z, min(v, UD-.02)) if v < UD else (W(z, v) if z < PF else fore_half(z, v)); XHO = lambda z, v: XH(z, v)+.003
def fore_half(z, v): t = max(0, min(1, (v-UD)/(FCY(z)-UD))); return lerp(H8(z), FE(z), t**1.2)
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F); rng = random.Random(11); F.tube([(0, h-8.5, FR(0)-L.stem(h*FEET)*1.0+.02) for h in (1, 3, 5.5, 8, 10.5, 12.5, 13.6, 14.4)], .09, 8, 'hull')
    for sg in (1, -1):
        for v, a, b, r in ((2.55, 118, -122, .17),): F.tube([(sg*(L.half(z, v)+.02), v, z) for z in run_(a, b, 2.0)], r, 7, 'grey')
        F.tube([(sg*(H8(z)+.012), UD-.02, z) for z in run_(127.5, 105.5, 1.6)], .03, 5, 'grey'); F.tube([(sg*(H8(z)+.03), UD, z) for z in run_(-112, -128, 1.4)], .06, 6, 'grey')
        for z in run_(-108, 116, 6.2): F.tube([(sg*(XH(z, v)), v, z) for v in run_(UD-.15, 2.7, .9)], .016, 4, 'grey')
        for v, a, b in ((5.3, 119, 93), (5.4, 73, -49), (5.4, -72, -122), (3.35, 112, -49), (3.35, -72, -120), (1.2, 88, 74)):
            z = b if a > b else a; hi = max(a, b); z = min(a, b)
            while z < hi: z += rng.choice((2.0, 2.4, 2.4, 2.9, 4.6)); (not (-71 < z < -50 and v > 2)) and z < hi and sc(F, sg, z, v, .17, XHO)
        for z in (98, 64, 30, -12, -44, -78, -101):
            for v in run_(.9, UD-.4, .38): x = XH(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail')
        for z in (74, 50, 22, 4, -20, -36, -86, -97): F.tube([(sg*(XH(z, UD)-.05), UD-.05, z)]+[(sg*(XH(z, v)+.06), v, z) for v in run_(UD-.3, 2.8, .9)], .055, 6, 'grey')
        ro_anchor(F, sg, 119.2, 7.3, 1.05); arms_(F, sg, 125.1, 7.45)
    F.lathe([(.5, -.3), (.62, .02), (.56, .16), (.4, .12), (.36, -.3)], 0, 7.9, 131.2, 'z', 22, 'grey')


def arms_(F, sg, z, v):
    """The arms on her bow: a shield in red, blue and gold, its rim."""
    X = lambda q, y: fore_half(q, y)+.03; out = [(-.95, .95), (.95, .95), (.95, -.1), (.55, -.75), (0, -1.05), (-.55, -.75), (-.95, -.1)]; f = lambda a, b: (sg*X(z+a, v+b), v+b, z+a)
    F.tube([f(a, b) for a, b in out], .06, 6, 'brass', closed=True)
    for (a, b, c, d), m in (((-.93, .1, 0, .93), 'yellow'), ((0, .1, .93, .93), 'red'), ((-.93, -.5, 0, .1), 'red'), ((0, -.5, .93, .1), 'yellow'), ((-.5, -.95, .5, -.5), 'blue')): V = [f(a, b), f(c, b), f(c, d), f(a, d)]; F.add(V, [(0, 1, 2, 3)[::-1] if sg > 0 else (0, 1, 2, 3)], m)
    V = [(x+sg*.012, y, q) for x, y, q in (f(-.36, -.25), f(.36, -.25), f(.36, .42), f(-.36, .42))]; F.add(V, [(0, 1, 2, 3)[::-1] if sg > 0 else (0, 1, 2, 3)], 'white')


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
                k = len(V); f = (lambda z, h: (sg*(X(z, min(h, UN(z)) if h > 12 else h)-t), min(h, UN(z)) if h > 12 else h, z)); V += [f(a, c), f(a, d), f(b, d), f(b, c)]; q = (k, k+1, k+2, k+3); F.append(q if (sg > 0) == (not t) else q[::-1])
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
    o = ring_of(0, 120.2, 2.9, n=48); F.prism(o, on(0, 117.4)-.05, on(0, 122)+.13, 'grey', bottom=False, top=False); F.prism(o, on(0, 122)+.1, on(0, 122)+.14, 'wood', bottom=False); F.tube([(x, on(0, 122)+.13, z) for x, z in ring_of(0, 120.2, 2.93, n=48)], .08, 7, 'grey', closed=True); lines_on(F, ring_of(0, 120.2, 2.75, .5, 2*pi-.5, 24), on(0, 122)+.12, h=.9, every=1.3); F.lathe([(1.25, .1), (1.25, .17), (0, .17)], 0, on(0, 121), 120.2, 'y', 36, 'grey')
    KF.lines(F, FR(104.6), FR(130.4), 1.7); KF.gear(F, [FR(z) for z in (126.0, 115.0, 107.0)], [FR(z) for z in (122.6, 111.6, 101.4)])
    b = on(0, 130.6); F.tube([(0, b, 131.6), (0, b+4.1, 132.0)], .07, 8, 'grey'); F.rod((0, b, 128.6), (0, b+2.7, 131.8), .05, 6, 'grey'); F.box(.34, .3, .34, 0, b+2.8, 131.85, .05, 'grey')
    F.tube([(0, 6.4, 129.9), (0, 6.3, 131.2)], .2, 10, 'grey'); F.lathe([(.5, -.5), (.62, -.3), (.62, .3), (.5, .5)], 0, 6.2, 130.9, 'x', 20, 'grey'); [F.side([(129.0, 6.35), (131.0, 6.5), (131.3, 6.2), (131.0, 5.9), (129.4, 6.1)], .14, q_*.42, mat='grey') for q_ in (-1, 1)]


def capstan_(F, x, y, z, k):
    f = types.FunctionType(bk.capstan.__code__, {**bk.capstan.__globals__, 'on': lambda a, b: y}, 'c', bk.capstan.__defaults__); f(F, x, z, k)


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), its edges, what carries its ends ----------------------------------------------------------
FZ = sorted({ZA, ZK, ZF, ISA, ISF, -122.0, -118.0, -110.0, -100.0, 84.0, 91.0, 97.0, 102.0, 107.0, 110.0}|set(run_(ZK, ZA, 1.6))|set(run_(ZK, 84, 4.0))|{v for _, a, b in LIFTS for v in (a, b)})
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); F = P('Deck_Edges'); out.append(F); G = P('Deck_Girders'); out.append(G)
    def plate(p, y_, mat, inset, grow, up, E1=None):
        fs = sorted({v for w in DRUMS.values() for e in (-1.6, -1.0) for v in (min(w)+e, max(w)-e)}|set(FZ)|{v for _, a, b in LIFTS for v in (a-grow*.3, b+grow*.3)})
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((h for h, u, v in LIFTS if u-grow*.3 < c < v+grow*.3), None); ed = lambda sg, z: (E1[sg] if E1 else E)(z)-inset; ea, eb = {k: ed(k, a) for k in (1, -1)}, {k: ed(k, b) for k in (1, -1)}
            for lo, hi in ((-1, 1),) if hole is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, e: k*e[k] if k in (-1, 1) else -(hole+grow) if k == 'a' else hole+grow
                V = [(X(lo, ea), y_(a), a), (X(hi, ea), y_(a), a), (X(hi, eb), y_(b), b), (X(lo, eb), y_(b), b)]; p.add(V, [(0, 1, 2, 3)[::-1] if up else (0, 1, 2, 3)][::1], mat)
    plate(D_, FDY, 'deck', 0, 0, False, EG); plate(G, UN, 'dark', .25, .7, True)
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
    for z, d, drop in ((ZF, 1, .62), (ZA, -1, .95)):
        w = E(z); y0 = FDY(z); R = [(y0-drop*(1-math.cos(a)), z+d*(.5 if d > 0 else 2.3)*math.sin(a)) for a in [pi/2*i/6 for i in range(7)]]; V = [(s*w, y, q) for y, q in R for s in (-1, 1)]; FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(6)]; F.add(V, FF if d < 0 else [k[::-1] for k in FF], 'grey'); F.add([(x, y-.04, q-d*.03) for x, y, q in V], FF if d > 0 else [k[::-1] for k in FF], 'grey')
        F.tube([(-w, R[-1][0], R[-1][1]), (w, R[-1][0], R[-1][1])], .06, 6, 'grey')
        for sg in (1, -1): F.side([(z, y0-.95)]+[(q, y) for y, q in R[::-1]], .05, sg*(w-.03), mat='grey')
    # what one sees from under her, forward and aft: beams across, girders along
    for z in run_(94.0, 112.6, 1.9)+run_(-126.6, -115.0, 1.7):
        u = UN(z); a = E(z)-.3; d = .55 if int(round(z*10)) % 3 else .85; G.slab(-a, a, u-d, u+.02, z-.03, z+.03, 'grey'); G.slab(-a, a, u-d-.05, u-d, z-.13, z+.13, 'grey')
    for x in (-7.6, -3.8, 0, 3.8, 7.6):
        for z0, z1 in ((92.9, 113.0), (-125.8, -114.2)): q_ = [z for z in run_(z0, z1, 1.7) if E(z) > abs(x)+.3]; [G.beam((x, UN(a)-.24, a), (x, UN(b)-.24, b), .06, .46, 'grey') for a, b in zip(q_, q_[1:])]
    # forward: the pillars from her foredeck, raked out under the deck's edge, their braces; the head of the overhang plated across
    for sg in (1, -1):
        # the deep girder under each edge, its knees out to it; the legs, two plates to each meeting at the foot
        g = [(z, 1.55 if z < 104 else lerp(1.55, .9, (z-104)/9)) for z in run_(92.8, 113.0, 1.5)]; x = lambda z: E(z)-1.5
        for t in (0, .09): V = [(sg*(x(z)-t), y, z) for z, d in g for y in (UN(z)-d, UN(z)+.02)]; K = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(g)-1)]; G.add(V, K if (sg > 0) == (not t) else [k[::-1] for k in K], 'grey')
        G.tube([(sg*(x(z)-.04), UN(z)-d, z) for z, d in g], .09, 7, 'grey'); [G.front([(sg*(x(z)-.05), UN(z)-1.1), (sg*(E(z)-.1), UN(z)-.1), (sg*(E(z)-.1), UN(z)+.02), (sg*(x(z)-.05), UN(z)+.02)][::sg], .05, z, mat='grey') for z in run_(93.6, 112.8, 1.6)]
        for z, a in ((99.0, 6.3), (105.5, 6.0), (111.8, 5.8)):
            v = FCY(z); G.lathe([(.5, 0), (.5, .07), (0, .07)], sg*a, v, z, 'y', 20, 'grey'); d = dict(g).get(z, 1.5)
            for e in (-1.25, 1.25): G.beam((sg*a, v, z+e*.12), (sg*(x(z)-.05), UN(z)-1.0, z+e), .2, .52, 'grey')
            G.rod((sg*a, v+.3, z), (sg*(a-2.2), UN(z)-.6, z), .13, 9, 'grey')
        for a, b, c, d in ((6.3, 99.0, 7.8, 105.5), (6.0, 105.5, 7.5, 111.8)): G.rod((sg*a, FCY(b)+.3, b), (sg*c, UN(d)-1.2, d-1.3), .08, 8, 'grey')
        G.tube([(sg*(x(93.9)-.1), FCY(93.9), 93.9), (sg*(x(93.9)-.1), UN(93.9)-1.2, 93.9)], .24, 14, 'grey')
        # aft: the lattice that carries the round-down out over her quarterdeck
        X = lambda z: E(z)-.6; zz = [-114.2, -118.2, -122.2, -125.9]; lo = lambda z: lerp(HD-.6, UN(ZA)-.5, (-114.2-z)/11.7)
        G.tube([(sg*X(z), lo(z), z) for z in zz], .16, 10, 'grey'); G.tube([(sg*X(z), UN(z)-.12, z) for z in zz], .12, 8, 'grey')
        for a, b in zip(zz, zz[1:]): G.rod((sg*X(a), lo(a), a), (sg*X(b), UN(b)-.12, b), .09, 8, 'grey'); G.rod((sg*X(b), lo(b), b), (sg*X(b), UN(b)-.12, b), .1, 8, 'grey')
        G.rod((sg*(W(PA, 9)-.3), 9.0, PA-.1), (sg*X(-122.2), lo(-122.2), -122.2), .14, 9, 'grey'); G.rod((sg*4.2, UD+.05, -119.6), (sg*4.6, UN(-119.6)-.8, -119.6), .2, 12, 'grey'); G.rod((sg*5.4, UD+.05, -122.6), (sg*3.4, UN(-124.6)-.7, -124.8), .16, 10, 'grey'); G.rod((sg*4.2, UD+2.6, -119.6), (sg*4.2, UN(-124)-.8, -124.0), .1, 8, 'grey')
        G.lathe([(.36, 0), (.36, .06), (0, .06)], sg*4.2, UD+.02, -119.6, 'y', 16, 'grey')
    for z in (-118.2, -122.2): G.beam((-E(z)+.6, lerp(HD-.6, UN(ZA)-.5, (-114.2-z)/11.7), z), (E(z)-.6, lerp(HD-.6, UN(ZA)-.5, (-114.2-z)/11.7), z), .16, .2, 'grey')
    # her two catapults: the lattice of each track flush in its dark way, the shuttle's rails, the head over her deck's fore end
    T_ = P('Catapults'); out.append(T_)
    for sg in (1, -1):
        x = sg*7.55; y = FD+.03; a, b = 88.6, 113.9; T_.beam((x, y-.02, a), (x, y-.02, b), 1.9, .05, 'dark')
        for e in (-.62, .62): T_.beam((x+e, y+.04, a), (x+e, y+.04, b), .13, .1, 'grey')
        for e in (-.14, .14): T_.beam((x+e, y+.02, a), (x+e, y+.02, b), .05, .07, 'grey')
        for i, z in enumerate(run_(a+.4, b-.3, .8)): T_.beam((x-.62, y+.01, z), (x+.62, y+.01, z), .07, .05, 'grey'); T_.beam((x-.6*(-1)**i, y+.01, z), (x+.6*(-1)**i, y+.01, min(b, z+.8)), .05, .03, 'grey') if z+.8 < b else None
        T_.box(1.2, .14, 1.1, x, y+.05, a+.9, .04, 'grey')


# ---- her flush sides, their openings; what stands behind them --------------------------------------------------------------------------------------
BAYS = [(54.8, 63.3, 6.0, 8.5), (31.3, 42.4, 6.0, 10.7), (19.9, 29.6, 6.0, 10.7), (8.1, 18.6, 6.0, 10.7), (-4.8, 6.8, 6.0, 10.7), (-26.9, -14.2, 6.0, 10.7), (-39.6, -28.6, 6.0, 10.7), (-49.6, -41.2, 6.0, 10.7), (-113.2, -107.2, 6.0, 8.5)]
OPEN = {1: BAYS, -1: BAYS}
GUNH = [(-69.4, -51.7, UD, CAS)]; FGUN = [(76.0, PF, UD, CAS)]
def upperworks(out):
    B = P('Upperworks'); B.port_seg = 10; B.crease = 34; out.append(B); H = P('Hangar_Walls'); H.port_seg = 8; out.append(H); rng = random.Random(23)
    for sg in (1, -1):
        holes = OPEN[sg]+GUNH+FGUN; panel(B, sg, run_(PA, PF, 2.4)+[ISF], [UD-.02, 7.2, 8.2, CAS, HD, 12.1, 12.85], W, [(a, b, UD-.03 if c < UD+.1 else c, d) for a, b, c, d in holes])
        for h in OPEN[sg]:
            frame_(B, sg, (h[0], h[1], UD+.02, h[3]), W, .62); zz = [lerp(h[0]+.35, h[1]-.35, i/4) for i in range(5)]; lines_on(B, side([(W(z, UD)-.2, z) for z in zz], sg), lambda x, z: on_(x, z)-.01, every=1.6)
        for h in GUNH: frame_(B, sg, (h[0], h[1], UD+.02, h[3]), W, .75, low=False)
        zz = [76.0+2.8*(1-math.cos(pi/2*k/9)) for k in range(10)]+run_(78.8, PF, .6)[1:]; arch = [(z, UD+.05+(CAS-UD-.05)*math.sqrt(max(0, 1-((78.8-z)/2.8)**2)) if z < 78.8 else CAS-.8*math.sin(pi*(z-78.8)/(PF-78.8))**1.3) for z in zz]       # one long opening over her fore guns, scooped out at its after end, its head a slow curve
        for t in (0, .07): V = [(sg*(W(z, y)-t), y, z) for z, v in arch for y in (v, CAS+.01)]; K = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(arch)-1)]; B.add(V, K if (sg > 0) == (not t) else [k[::-1] for k in K], 'grey')
        B.tube([(sg*(W(z, v)+.01), v, z) for z, v in arch], .055, 6, 'grey')
        # seams, the line of the hangar deck, pipes and doors on her side
        for v in (HD+.02,): B.tube([(sg*(W(z, v)+.01), v, z) for z in run_(PF, PA, 2.4)], .03, 5, 'grey')
        gaps = [h for h in holes]; free = lambda z, m: not any(a-m < z < b+m for a, b, *_ in gaps)
        for z in run_(PA+2, PF-2, 5.4):
            if sg < 0 or True: B.tube([(sg*(W(z, v)+.004), v, z) for v in (HD+.1, 12.0, 12.75)], .018, 4, 'grey')
        XW = lambda z, v: W(z, v)+.004; k = 0
        for z in run_(-105.6, 74.6, 1.9):
            k += 1; low = free(z, .8)
            if low and k % 5 == 0: B.push(spot_(sg, z, UD+.16, XW)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop()
            elif low and k % 5 in (1, 3): sc(B, sg, z, 7.7, .17, XW)
            elif low and k % 5 == 2: B.push(spot_(sg, z, 7.6, XW)); B.box(1.1, .85, .1, 0, 0, .02, .03, 'grey'); [B.cube(.94, .04, .06, 0, -.32+.12*j, .09, 'dark') for j in range(6)]; B.pop()
            elif low: B.push(spot_(sg, z, UD+.2, XW)); B.tube([(0, 0, .12), (0, 4.6, .12)], .075, 7, 'grey'); [B.cube(.24, .06, .16, 0, e, .08, 'grey') for e in (.8, 2.4, 4.0)]; B.pop()
            if k % 2 == 0: sc(B, sg, z, 9.95, .17, XW) if free(z, 1.0) or all(h[3] < 9.4 for h in gaps if h[0]-1 < z < h[1]+1) else None
        # behind: the walk's inner wall with its doors, the deck over it, a bulkhead between each opening and the next
        hz = run_(74.6, PA, 3.0); lo = [(HB, on_(HB, z)-.02, z) for z in hz]; be.skin(H, sg, lo, [(HB, HD, z) for z in hz], th=.06); o = side([(HB, PA), *[(W(z, HD)-.05, z) for z in run_(PA, 75.4, 3.0)], (HB, 75.4)], sg); deck_plate(H, o, HD, .12, 'grey', edge=False)
        ends = sorted({h[0] for h in holes}|{h[1] for h in holes}); hs_ = sorted(OPEN[sg]+GUNH); mids = [(a[1]+b[0])/2 for a, b in zip(hs_, hs_[1:]) if b[0]-a[1] < 6]+[v for a, b in zip(hs_, hs_[1:]) if b[0]-a[1] >= 6 for v in (a[1]+1.0, b[0]-1.0)]+[hs_[-1][1]+1.0, hs_[0][0]+.0]
        for z in mids: H.front([(sg*(HB-.05), UD-.03), (sg*(HB-.05), HD), (sg*(W(z, HD)-.05), HD), (sg*(W(z, UD)-.05), UD-.03)][::-sg], .08, z, mat='grey')
        for i, h in enumerate(OPEN[sg]):
            z = (h[0]+h[1])/2; X = X_(sg); v = on_(HB, z); H.push(T(sg*(HB+.01), 0, z) @ RY(sg*pi/2)); H.door(-1.6, v+.16, 0, 'z+', .74, 1.66); H.box(.8, .6, .24, 1.4, v+1.0, .1, .03, 'grey'); H.tube([(2.4, v, .14), (2.4, HD-.1, .14)], .09, 8, 'grey'); H.tube([(-2.9, v, .1), (-2.9, HD-.1, .1)], .05, 6, 'grey'); H.pop(); hosecoil(H, sg*(HB+.02), v+1.4, z+3.0, sg*pi/2)
            for e in (-.3, .3): H.beam((sg*HB, HD-.3, z+e*(h[1]-h[0])), (sg*(W(z, HD)-.1), HD-.3, z+e*(h[1]-h[0])), .14, .4, 'grey')
            H.locker(sg*(HB+.5), on_(HB+.5, h[0]+1.2), h[0]+1.3, 1.5, .9, .6, sg*pi/2, 'grey'); mushroom(H, sg*(HB+.6), on_(HB+1, h[1]-1.2), h[1]-1.2, .26, .7)
        # the recess of the fore guns: its back, its after end, its head; the wall that closes her sides round to the bulkhead forward
        bz = [75.8, 80, 84, 88, 89, 90, 91, 92, PF+2.62]; bx = lambda z: lerp(5.6, FE(PF+2.6)-REC(PF+2.6), max(0, (z-88)/4.6)**1.5) if z > 88 else 5.6; be.skin(B, sg, [(bx(z), UD-.03, z) for z in bz[::-1]], [(bx(z), CAS+.02, z) for z in bz[::-1]], th=.06)
        B.front([(sg*5.55, UD-.03), (sg*5.55, HD), (sg*(W(75.8, HD)-.05), HD), (sg*(W(75.8, UD)-.05), UD-.03)][::-sg], .08, 75.8, mat='grey')
        nose = [(W(PF, 12.85)-.0, PF)]+[(lerp(7.4, E(PF)-.05, math.cos(t)), PF+2.7*math.sin(t)) for t in [pi/2*i/9 for i in range(1, 10)]]+[(0, PF+2.7)]; rel = lambda y: W(PF, y)/(W(PF, 12.85))
        rows = [CAS, HD, 12.1, UN(PF)]; V = [(sg*(lerp(7.4, 7.4+(x-7.4)*1.0, 1) if x <= 7.4 else 7.4+(x-7.4)*(W(PF, y)-7.4)/(W(PF, 12.85)-7.4)), y, z) for y in rows for x, z in nose]; m = len(nose); K = [(j*m+i, (j+1)*m+i, (j+1)*m+i+1, j*m+i+1) for j in range(len(rows)-1) for i in range(m-1)]; B.add(V, K if sg < 0 else [k[::-1] for k in K], 'grey')
        head = side([(5.5, 75.8), *[(W(z, CAS)-.04, z) for z in (75.8, 78, 80, 82, 84, 86, 88, PF)], *[(7.4+(x-7.4)*(W(PF, CAS)-7.4)/(W(PF, 12.85)-7.4), z) for x, z in nose[1:-1]], (5.5, PF+2.7)], sg); B.prism(head, CAS-.0, CAS+.06, 'grey')
        B.tube([(sg*(7.4+(x-7.4)*(W(PF, CAS)-7.4)/(W(PF, 12.85)-7.4) if x > 7.4 else x), CAS+.02, z) for x, z in nose[:-1]], .05, 5, 'grey')
        for x, z, a in G15: B.lathe([(GR+.36, CAS-.52), (GR+.36, CAS+.02), (GR+.1, CAS+.02), (GR+.1, CAS-.52), (GR+.36, CAS-.52)], sg*x, 0, z, 'y', 56, 'grey') if z > 0 else B.lathe([(GR+.28, CAS-.52), (GR+.28, HD-.1), (0, HD-.1)], sg*x, 0, z, 'y', 56, 'grey') or B.lathe([(GR+.28, CAS-.52), (0, CAS-.52)], sg*x, 0, z, 'y', 56, 'dark'); B.lathe([(GR+.32, -.05), (GR+.32, .12), (0, .12)], sg*x, on_(x, z), z, 'y', 56, 'grey')
        for z in (78.4, 84.1): B.push(T(sg*5.61, 0, z) @ RY(sg*pi/2)); B.door(0, UD+.14, .06, 'z+', .72, 1.62); B.pop()
        for z in (84.15,): B.front([(sg*5.6, UD-.02), (sg*5.6, CAS), (sg*8.2, CAS), (sg*7.0, UD-.02)][::-sg], .07, z, mat='grey') if False else None
    # the bulkhead across the end of her hangar, on the foredeck; its doors
    B.front([(-6.2, FCY(PF)-.2), (-6.2, CAS+.01), (6.2, CAS+.01), (6.2, FCY(PF)-.2)][::-1], .07, PF+2.68, mat='grey')
    for x in (-5.4, -1.5, 1.5, 5.4): B.push(T(x, FCY(92.8)+.02, PF+2.71)); B.door(0, .1, .02, 'z+', .78, 1.72); B.pop()
    for x in (-6.6, -3.4, 0, 3.4, 6.6): B.port(x, 10.7, PF+2.72, 'z+', .18)
    for x in (-4.4, 4.4): B.push(T(x, 11.7, PF+2.72)); B.box(1.5, 1.1, .1, 0, 0, .02, .03, 'grey'); [B.cube(1.3, .04, .06, 0, -.42+.12*j, .09, 'dark') for j in range(8)]; B.pop()


def bitts_(F, x, y, z): [F.lathe([(.24, 0), (.24, .06), (.17, .1), (.16, .6), (.22, .66), (.22, .74), (0, .78)], x, y, z+e, 'y', 16, 'grey') for e in (-.45, .45)]; F.box(.6, .08, 1.7, x, y+.04, z, .02, 'grey')


# ---- the long bay her after guns stand in, out from her side and faired back into it --------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); A.crease = 40; out.append(A); z0, z1, xo = -69.9, -51.4, 16.2; n = 40; zc, hz = (z0+z1)/2, (z1-z0)/2
    rim = [(lerp(H8(zc+hz*math.sin(t))-.08, xo, math.cos(t)**.42 if abs(t) < pi/2-1e-6 else 0), zc+hz*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]
    for sg in (1, -1):
        o = side(rim, sg); A.prism(o, UD-.12, UD+.0, 'grey', top=False); A.prism(o, UD-.0, UD+.012, 'deck', bottom=False); G = []; m = 9; depth = 3.9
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


# ---- her quarterdeck under the round-down ----------------------------------------------------------------------------------------------------------------
def stern_deck(out):
    A = P('Quarterdeck'); out.append(A)
    # what shuts the after end of her hangar, its great roller door, a door either side
    A.front([(-W(PA, UD), UD-.02), (-W(PA, HD), HD), (-W(PA, 12.8), UN(PA)), (W(PA, 12.8), UN(PA)), (W(PA, HD), HD), (W(PA, UD), UD-.02)], .08, PA+.04, mat='grey')
    A.box(6.4, 5.0, .08, 0, 8.6, PA-.03, .02, 'grey'); [A.cube(6.2, .05, .05, 0, 6.3+.36*k, PA-.08, 'dark') for k in range(14)]; [A.beam((s*3.3, UD, PA-.08), (s*3.3, 11.3, PA-.08), .2, .2, 'grey') for s in (1, -1)]; A.box(7.0, .4, .36, 0, 11.3, PA-.16, .05, 'grey')
    for s in (1, -1):
        for x in (5.0, 7.6): A.push(T(s*x, on_(x, PA)+.13, PA-.02) @ RY(pi)); A.door(0, 0, .02, 'z+', .74, 1.68); A.pop(); A.port(s*(x+1.0 if x < 7 else x-.9), 9.6, PA-.02, 'z-', .18)
        for x, z, r, h in ((6.6, -116.4, .3, .7), (2.0, -121.6, .3, .7), (3.4, -124.4, .26, .6)): mushroom(A, s*x, on_(x, z), z, r, h)
        capstan_(A, s*2.7, on_(2.7, -117.2), -117.2, .8); hatch(A, s*6.4, on_(6.4, -119.0), -119.2, 1.0, 1.4); cable_drum(A, s*7.0, on_(7, -121.6), -122.0, 0, .6, 1.0); bitts_(A, s*(ME(-120.6)-1.0), on_(7, -120.6), -120.6); [raft(A, s*7.6, on_(7.6, -117)+.05+.42*k, -116.6, 1.5, 2.0) for k in range(2)]
    hatch(A, 0, on_(0, -118.6), -118.6, 1.6, 2.0); A.lathe([(1.7, -.02), (1.7, .05), (0, .05)], 0, 7.05, -122.4, 'y', 36, 'grey'); A.lathe([(1.7, on_(0, -122)-.1), (1.7, 7.06)], 0, 0, -122.4, 'y', 36, 'grey')
    K_.lines(A, FR(-115.0), FR(-127.0), 1.6); q = [(ME(z)-.12, z) for z in (-127.0, -128.4, -129.3)]+[(0, -129.05)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: on_(x, max(z, -129.0))-.01, every=1.4)
    K_.gear(A, [FR(-117.4), FR(-125.0)], [FR(-122.4)]); staff(A)


def staff(A):
    "the staff of her ensign, raked out over her stern on its frame"
    v = UD+.05; a = (0, 9.3, -130.7); A.tube([a, (0, 11.9, -133.3)], .07, 8, 'grey'); A.lathe([(0, .1), (.1, 0), (0, -.1)], 0, 11.95, -133.35, 'y', 8, 'grey'); A.box(.45, .4, .4, *a, .06, 'grey'); A.rod((0, v+1.0, -126.4), a, .07, 8, 'grey')
    for q in (-1, 1): A.rod((q*1.3, v, -127.9), a, .06, 8, 'grey'); A.rod((q*.9, v, -128.7), (q*.5, v+1.1, -132.2), .05, 6, 'grey'); A.rod(a, (q*.5, v+1.1, -132.2), .05, 6, 'grey')
    A.rod((-.5, v+1.1, -132.2), (.5, v+1.1, -132.2), .05, 6, 'grey')


# ---- what houses are built with (other ships borrow these) -----------------------------------------------------------------------------------------------
def house(p, o, y0, y1, plan=(), foot=True):
    """A closed house on the outline `o` (port wall going forward first), its bands, its fittings."""
    p.prism(o, y0-.01, y1, 'grey', bottom=False, top=False); footband(p, o, y0) if foot else None; p.tube([(x, y1-.35, z) for x, z in outset(o, .015, True)], .028, 5, 'grey', closed=True); fit(p, o+[o[0]], y0, y1-.1, list(plan), sg=(1,))


def lit_(B, y, o, rows, w, h):
    """Her bridge's windows along the walls of `o`: (wall, how many, from, to)."""
    for i, n, t0, t1 in rows:
        (ax, az), (bx, bz) = o[i], o[(i+1) % len(o)]; a = math.atan2(bz-az, -(bx-ax))
        for k in range(n):
            t = lerp(t0, t1, (k+.5)/n)
            with B.at(T(lerp(ax, bx, t), y, lerp(az, bz, t)) @ RY(a)):
                B.box(w+.16, h+.18, .06, 0, 0, .01, .02, 'grey'); B.cube(w, h, .03, 0, 0, .035, 'glass'); B.cube(w+.24, .045, .24, 0, h*.62, .12, 'grey'); [B.lathe([(.022, 0), (0, .024)], e*(w/2+.04), c*(h/2+.045), .04, 'z', 5, 'grey') for e in (-1, 1) for c in (-1, 1)]; B.beam((-.1, h*.5, .07), (.08, -.1, .07), .02, .015, 'dark')


def signal_(p, x, y, z, yaw):
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.2, 0), (.2, .05), (.07, .1), (.07, .95), (0, .95)], ax='y', seg=14, mat='grey'); p.beam((-.24, .95, 0), (.24, .95, 0), .05, .06, 'grey'); [p.beam((q*.24, .95, 0), (q*.24, 1.25, 0), .03, .05, 'grey') for q in (-1, 1)]; p.lathe([(0, -.2), (.15, -.18), (.2, -.05), (.2, .2), (.17, .22), (0, .2)], 0, 1.25, 0, 'z', 18, 'grey'); p.lathe([(.17, .225), (0, .225)], 0, 1.25, 0, 'z', 16, 'glass')
