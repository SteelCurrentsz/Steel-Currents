"""Steel Currents: Naval Battles. The carrier Aquila, the liner Roma rebuilt at Genoa between 1941 and 1943: an open-ended
hangar on a liner's bulged hull, a long narrow island stepped up in storeys to a round tower, the great flat
funnel behind it with its horn aft, eight 135 mm and twelve 65 mm in half-round sponsons on her sides, and
twenty-two sextuple 20 mm along her deck's edge and about her island.

Off the photographs taken of her: at Genoa in 1943, 1945 and 1946, her port quarter from the quay with men under her
to measure by, her island from ahead, her port side in outline; adrift in 1944, and at La Spezia in 1951. Her
sizes, her lifts and what guns she was to have are as published; where each stood, where no photograph shows it, is
the game's. Her lines are in aquila_lines.py. Metres: x to port, z ahead of her middle, y over her waterline. The game
lays her flight deck's planking, her lifts and her hangar's insides itself."""
from regia import *
import regia as rg
import roma as ro
import doria as do
import bearn as be
from kriegsmarine import smooth, cowl, cable_drum, lamp_
from usn_cruiser import pole, yard_on
from hullform import FT
from aquila_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows, netbasket
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, .012); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; UD = lambda z: L.sheer(z)
def U(x, z): return MD(x, z)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake_, one_anchor, solid, round_, sight, storey = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey))
XH = lambda z, v: L.half(z, min(v, 12.2))
on, sc, dr, run_, strake = map(bind, (be.on, be.sc, be.dr, be.run_, be.strake)); sc.__defaults__ = (.16, XH); strake.__defaults__ = (.05, 2.5, .0, 'grey', XH)

FD, GAL = 17.9, 16.25                                                               # her flight deck; the walk along it
ZF, ZA, ZK = 100.2, -115.75, -100.0                                                 # its two ends; where it begins to round down aft
def FDY(z): return FD-1.3*(max(0, ZK-z)/(ZK-ZA))**1.6
E = table([(ZA, 10.6), (-104, 11.7), (-92, 12.6), (82, 12.6), (92, 11.9), (97, 10.9), (99.3, 9.7), (ZF, 8.6)])      # its half-breadth
UN = lambda z: FDY(z)-.45
LIFTS = [(7.2, 28.6, 43.4), (7.2, -8.4, 6.4)]                                       # half-breadth, from, to
HGA, HGF, HW = -74.0, 60.0, 9.6                                                       # her hangar's ends, half its breadth
XC, SA, SF = -15.95, -27.0, 33.0                                                       # the middle line of her island; how far aft and ahead what carries it reaches
S1, S2, S3, S4 = FD+2.85, FD+5.65, FD+8.4, FD+11.1                                         # the roofs of its storeys

def door_(p, M, w, h):
    with p.at(M): p.door(0, 0, .02, 'z+', w, h)


KINDS = rg.KINDS; SEATS = []
G135 = [(15.05, 11.0, 66.0, .35), (15.2, 11.0, 54.6, .6), (15.2, 11.0, -49.0, 2.5), (15.0, 11.0, -60.6, 2.8)]
G65 = [(14.9, 13.55, 76.6, .5), (15.0, 13.55, 44.2, .9), (15.0, 13.55, 37.4, 1.2), (15.0, 13.55, -31.6, 1.9), (15.0, 13.55, -38.6, 2.2), (14.6, 13.55, -71.0, 2.6)]
TY = 16.5                                                                          # the floor of the tubs along her deck's edge
EDGE = {1: [86.6, 27.6, 19.6, 11.6, 3.6, -4.4, -12.4, -20.4, -80.6, -89.4], -1: [86.6, 48.6, -80.6, -89.4]}
ISL = [(XC+.0, S1, 30.4, 0), (XC, S2, 27.2, 0), (-19.9, S1-.0, 20.4, -1.57), (-19.9, S1, 10.6, -1.57), (-19.9, S1, .8, -1.57), (-19.9, S1, -9.0, -1.57), (XC, S1, -23.2, pi), (XC, S2, -19.0, pi)]
def tubx(z): return E(z)+1.75
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(G135): SEATS.append(('s135i', f'Gun135_{s}{i+1}', sg*x, v+.18, z, sg*a))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(G65): SEATS.append(('s65i', f'Gun65_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, z in enumerate(EDGE[sg]): SEATS.append(('aa20x', f'Six20_{s}{i+1}', sg*tubx(z), TY+.03, z, sg*1.57))
for i, (x, v, z, a) in enumerate(ISL): SEATS.append(('aa20x', f'Six20_I{i+1}', x, v+.03, z, a))
SHEET = {'main': ['s135i'], 'piece': 'main', 'sec': ['s65i'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'aa': [
    ('aa20x', '20 mm/65 Breda sextuple', 20, .1, 2200, 'aa6', (-.17, 1.48), ['Her sextuple 20 mm Breda: ten along her deck\'s edge to port and four to starboard, eight about her', 'island.'])]}
FIT = dict(seed=88, dense=1.15, bridges=('Island', 'Bridge', 'Tower'))
VIEWS = {'bow': ((-92, 26, 196), (0, 9, 60), 32), 'bowp': ((80, 24, 190), (0, 9, 66), 32), 'quarter': ((92, 34, -200), (0, 9, -62), 32), 'quarters': ((-92, 28, -190), (0, 9, -60), 32), 'port': ((290, 18, 0), (0, 10, 0), 44), 'stbd': ((-290, 18, 0), (0, 14, 0), 44), 'top': ((0, 320, 0), (0, 0, .01), 42),
         'island': ((-54, 32, 58), (XC, 24, 8), 42), 'islandp': ((20, 34, 50), (XC, 24, 8), 42), 'islanda': ((-46, 34, -46), (XC, 23, -4), 42), 'bridge': ((-32, 32, 46), (XC, 26, 20), 36), 'tower': ((-2, 40, 44), (XC, 32, 17), 36), 'chamber': ((-52, 9, 48), (-16, 12, 8), 42),
         'fcsl': ((26, 21, 136), (0, 13, 92), 44), 'guns': ((44, 15, 82), (13, 12, 58), 42), 'guns2': ((42, 20, -26), (13, 12, -48), 42), 'side': ((44, 20, 24), (13, 14, 2), 46), 'stern': ((34, 14, -142), (0, 9, -98), 40), 'sterns': ((-40, 7, -130), (-2, 6, -92), 40), 'under': ((-38, -16, -128), (0, -4, -84), 36), 'sidef': ((52, 9, 108), (8, 11, 74), 44)}
LAMPS = [('sl_eu120', XC-2.55, S3+.07, 12.0, -1), ('sl_eu120', XC-2.45, S2+.07, -14.4, -1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=.012, across=12, paint=lambda z: 'deck' if -78 < z < 62 else 'wood'); H.crease = 40; out.append(H)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'s135i': 26, 's65i': 34, 'aa20x': 34})


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(6.6, -56.0, -4.8, 7.1, -78.0, -4.5, ((-76.4, 3.6, 7.3), (-66.6, 5.4, 7.4)), 7.2), q(2.9, -71.0, -5.0, 3.1, -90.4, -4.6, ((-88.8, .7, 3.6),), 7.6)])
    rudder(K, [(-6.8, -94.2), (-4.6, -93.7), (-3.4, -93.6), (-1.5, -93.9)], [(-6.8, -99.4), (-3.8, -100.4), (-.7, -100.2)], .75); K.lathe([(.5, -2.6), (.5, .6)], 0, 0, -95.6, 'y', 20, 'hull'); bilge_keel(K, L, -34, 34, y=lambda z: -5.9+.5*(z/34)**2, d=.8)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F); rng = random.Random(8); F.tube([(0, h-T0, F0-L.stem(h/FT)+.02) for h in (3, 5, 7.3, 10, 13, 16, 19, 21.5)], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), UD(z)+.014, z) for z in run_(114.4, -103.4, 1.6)], .07, 6, 'grey')
        strake(F, sg, 111, -101, lambda z: UD(z)-2.4, .03, 3); strake(F, sg, 108, -99, 6.6, .028, 3); strake(F, sg, 106, -96.4, 3.9, .026, 3)
        for z in run_(-96, 106, 4.1): F.tube([(sg*(XH(z, v)), v, z) for v in run_(UD(z)-.2, 3.9 if abs(z) < 60 else 1.0, 1.1)], .018, 4, 'grey')
        q = run_(64, -70, 2.0); F.tube([(sg*(L.half(z, 2.85)+.0), 2.85, z) for z in q], .05, 6, 'grey')                                                        # the shoulder of her bulge
        # a liner's scuttles, four rows of them
        for v, r, a, b in ((11.1, .17, 104, -98), (8.5, .17, 102, -97), (5.4, .16, 99, -93), (3.35, .15, 86, 66)):
            z = b
            while z < a:
                z += rng.choice((1.9, 2.2, 2.2, 2.5, 4.4))
                if z < a and not (any(abs(z-q) < 3.0 for _, _, q, _ in G135) and v < 10.9) and not (sg < 0 and SA-1 < z < SF+1 and v > 8) and not any(abs(z-q[2]) < 2.6 and v > 10 for q in G65+G135): sc(F, sg, z, v, r)
        for z in (92, 74, 46, 24, -16, -44, -78, -92):
            for v in run_(1.3 if abs(z) > 70 else 4.2, UD(z)-.4, .38): x = XH(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail')
        for z in (88, 70, 60, 33, 14, -6, -26, -55, -66, -84): F.tube([(sg*(XH(z, 11.6)-.05), 11.6, z)]+[(sg*(XH(z, v)+.07), v, z) for v in run_(11.4, 3.6, .9)], .055, 6, 'grey')
        for z, w, h in ((50, 1.4, 2.2), (17.5, 1.6, 2.4), (-22, 1.5, 2.2), (-42, 1.4, 2.2)): F.push(on(sg, z, 7.0, XH)); F.box(w, h, .07, 0, 0, .02, .05, 'grey'); [F.beam((e, -h/2+.1, .06), (e, h/2-.1, .06), .05, .05, 'grey') for e in (-w/2+.18, w/2-.18)]; [F.cube(.1, .16, .08, q*w/2, e, .05, 'dark') for q in (-1, 1) for e in (-.7, 0, .7)]; F.pop()     # the liner's shell doors
        one_anchor(F, sg, 103.6, UD(103.6)-2.7, 1.25)
        z0, z1 = -26.5, -17.5; x = sg*(12.6+.55); F.stairs((x, 7.4, z0), (x, 8.0, z1), .85); [F.beam((sg*12.5, 7.3, e), (x+sg*.48, 7.35, e), .09, .12, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]
        F.tube([(sg*(XH(z, 9.6)+.22), 9.6, z) for z in run_(-8, 6, 2)], .13, 10, 'wood'); [F.box(.4, .13, .18, sg*(12.6+.1), 9.42, z, .02, 'grey') for z in (-7, -1, 5)]
        for z in (98, 80, 30, -10, -36, -74, -90): F.push(on(sg, z, 4.6, XH)); F.box(.26, .46, .15, 0, 0, .03, .04, 'grey'); F.cube(.13, .15, .06, -.05, 0, .11, 'dark'); F.pop()


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), its edges, what carries its ends ----------------------------------------------------------
FZ = sorted({ZA, ZK, ZF, SA, SF, -104.0, -92.0, 82.0, 92.0, 97.0, 99.3, 60.0, HGA}|set(run_(ZK, ZA, 1.6))|set(run_(ZK, 82, 4.0))|{v for _, a, b in LIFTS for v in (a, b)})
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
        zs = FZ; segs = [zs] if sg > 0 else [[z for z in zs if z <= SA], [z for z in zs if z >= SF]]
        for zz in segs:
            o = [(sg*E(z), z) for z in zz]; q = o if sg > 0 else o[::-1]; F.wall(q, lambda x, z: UN(z)-.12, lambda x, z: FDY(z)-.004, .06, 'grey'); F.tube([(x+sg*.05, FDY(z)-.09, z) for x, z in o], .075, 6, 'grey'); F.tube([(x+sg*.03, UN(z)-.05, z) for x, z in o], .05, 5, 'grey')
        for z in run_(-112, 97, 2.9):
            if sg < 0 and SA-.5 < z < SF+.5: continue
            x = sg*E(z); F.cube(.08, .14, .4, x+sg*.03, FDY(z)-.3, z, 'dark'); F.box(.12, .12, .2, x+sg*.1, FDY(z)-.19, z-1.3, .02, 'grey')
        # the nets at its edge forward and aft
        for z0, z1 in ((91.0, 98.6), (-94, -112)):
            q_ = run_(z0, z1, 2.0); A = [(sg*(E(z)+.06), FDY(z)-.24, z) for z in q_]; B = [(sg*(E(z)+1.0), FDY(z)-.02, z) for z in q_]; [F.rod(a, b, .028, 5, 'grey') for a, b in zip(A, B)]; F.tube(B, .022, 5, 'rail'); [F.tube([tuple(lerp(u, w, t) for u, w in zip(a, b)) for a, b in zip(A, B)], .012, 4, 'rail') for t in (.3, .53, .76)]
            for i in range(len(q_)-1): [F.rod(tuple(lerp(u, w, k/5) for u, w in zip(A[i], A[i+1])), tuple(lerp(u, w, k/5) for u, w in zip(B[i], B[i+1])), .007, 3, 'rail') for k in range(1, 5)]
    # its fore end: a rounded lip; its after one, thicker, plated under
    for z, d, drop in ((ZF, 1, .62), (ZA, -1, .8)):
        w = E(z); y0 = FDY(z); R = [(y0-drop*(1-math.cos(a)), z+d*.5*math.sin(a)) for a in [pi/2*i/6 for i in range(7)]]; V = [(s*w, y, q) for y, q in R for s in (-1, 1)]; FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(6)]; F.add(V, FF if d < 0 else [k[::-1] for k in FF], 'grey'); F.add([(x, y-.04, q-d*.03) for x, y, q in V], FF if d > 0 else [k[::-1] for k in FF], 'grey')
        F.tube([(-w, R[-1][0], R[-1][1]), (w, R[-1][0], R[-1][1])], .06, 6, 'grey')
        for sg in (1, -1): F.side([(z, y0-.95)]+[(q, y) for y, q in R[::-1]], .05, sg*(w-.03), mat='grey')
    # what one sees from under her, forward and aft: beams across, girders along
    for z in run_(61.6, 99.4, 1.9)+run_(-113.8, -75.6, 1.9):
        u = UN(z); a = E(z)-.3; d = .55 if int(round(z*10)) % 3 else .85; G.slab(-a, a, u-d, u+.02, z-.03, z+.03, 'grey'); G.slab(-a, a, u-d-.05, u-d, z-.13, z+.13, 'grey')
    for x in (-7.6, -3.8, 0, 3.8, 7.6):
        for z0, z1 in ((60.5, 99.6), (-114.6, -74.5)): q_ = [z for z in run_(z0, z1, 1.7) if E(z) > abs(x)+.3]; [G.beam((x, UN(a)-.24, a), (x, UN(b)-.24, b), .06, .46, 'grey') for a, b in zip(q_, q_[1:])]
    # aft: the two deep girders down her quarters that carry the overhang, plated from the hull's end out to the lip
    for sg in (1, -1):
        bz = run_(-94.0, -114.8, 1.3); lo = lambda z: lerp(UD(-94)+.05, UN(-114.8)-.35, max(0, (-97.5-z)/17.3)**.8) if z < -97.5 else UD(z)+.02; X = lambda z: E(z)-.9 if z < -99 else min(E(z)-.9, ME(z)-.1)+0*z
        for a, b in zip(bz, bz[1:]): G.add([(sg*X(a), lo(a), a), (sg*X(b), lo(b), b), (sg*X(b), UN(b), b), (sg*X(a), UN(a), a)], [(0, 1, 2, 3)[::sg]], 'grey'); G.add([(sg*(X(a)-.05), lo(a), a), (sg*(X(b)-.05), lo(b), b), (sg*(X(b)-.05), UN(b), b), (sg*(X(a)-.05), UN(a), a)], [(3, 2, 1, 0)[::sg]], 'grey')
        G.tube([(sg*(X(z)-.02), lo(z), z) for z in bz], .1, 7, 'grey'); [G.beam((sg*(X(z)+.03), lo(z)+.05, z), (sg*(X(z)+.03), UN(z)-.02, z), .12, .05, 'grey') for z in bz[1:-1:2]]
        for z in (-101.0, -106.0, -111.0): G.front([(sg*(X(z)-.04), UN(z)), (sg*(X(z)-.04), lerp(lo(z), UN(z), .1)), (sg*(X(z)-3.4), UN(z)-.5), (sg*(X(z)-3.4), UN(z))][::sg], .06, z, mat='grey')


# ---- her side between the hull and the flight deck: a colonnade of round-cornered openings, plated shut amidships; the hangar's wall behind it -------------------------------------------------
def bay(p, sg, z0, z1, y0, y1, X, r=.62, n=5):
    """An opening's four corners filled in round, its rim."""
    for zc, yc, dz, dy in ((z0, y0, 1, 1), (z1, y0, -1, 1), (z1, y1, -1, -1), (z0, y1, 1, -1)):
        a = [(zc+dz*r*(1-math.sin(t)), yc+dy*r*(1-math.cos(t))) for t in [pi/2*i/n for i in range(n+1)]]; o = [(zc, yc)]+a; V = [(sg*(X(z)+e), y, z) for e in (0, -.07) for z, y in o]; m = len(o); f = [(0, i, i+1) for i in range(1, m-1)]; s = (dz*dy > 0) == (sg > 0); p.add(V, [k if s else k[::-1] for k in f]+[tuple(m+j for j in (k[::-1] if s else k)) for k in f], 'grey')
    q = [(z0, y0+r), (z0, y1-r)]; c = lambda zc, yc, t0: [(zc+r*math.cos(t), yc+r*math.sin(t)) for t in [t0+pi/2*i/n for i in range(n+1)]]
    o = c(z1-r, y1-r, 0)+c(z0+r, y1-r, pi/2)+c(z0+r, y0+r, pi)+c(z1-r, y0+r, 3*pi/2); p.tube([(sg*(X(z)+.02), y, z) for z, y in o], .045, 5, 'grey', closed=True)


XS = lambda z: min(max(ME(z), 9.7), E(z)-.06) if z > 60 else min(ME(z), E(z)-.06)                                                                             # the line of that wall
BAYS = {1: [(63.0+4.7*i, 66.9+4.7*i) for i in range(7)]+[(-93.0+4.9*i, -89.0+4.9*i) for i in range(4)], -1: [(63.0+4.7*i, 66.9+4.7*i) for i in range(7)]+[(-93.0+4.9*i, -89.0+4.9*i) for i in range(4)]}
def upperworks(out):
    B = P('Upperworks'); B.port_seg = 10; out.append(B); H = P('Hangar_Walls'); H.port_seg = 8; out.append(H); rng = random.Random(23); y0 = lambda z: UD(z)-.03
    for sg in (1, -1):
        zs = sorted({96.4, -94.0}|{v for b in BAYS[sg] for v in b}|set(run_(-72, 62, 2.6))); lo_, hi_ = 13.15, 15.75
        for a, b in zip(zs, zs[1:]):
            op = any(abs(a-p) < 1e-6 and abs(b-q) < 1e-6 for p, q in BAYS[sg]); col = a > 62.9 or a < -73.9
            for u, v in ((y0, lambda z: max(lo_, UD(z)+.5)), (lambda z: hi_, UN)) if op else ((y0, UN),): skin(B, sg, [(XS(b), u(b), b), (XS(a), u(a), a)], [(XS(b), v(b), b), (XS(a), v(a), a)], th=.07)
            if op: bay(B, sg, a, b, max(lo_, UD((a+b)/2)+.5), hi_, XS); z = (a+b)/2; lines_on(B, side([(XS(b-.1)-.16, b-.1), (XS(a+.1)-.16, a+.1)], sg), max(lo_, UD(z)+.5), every=1.2, h=.85)
        for v in (12.9, 15.95): B.tube([(sg*(XS(z)+.012), max(v, UD(z)+.3), z) for z in run_(96.2, -93.8, 2.6)], .03, 5, 'grey')
        for z in run_(-70, 60, 5.2): B.tube([(sg*(XS(z)+.004), v, z) for v in (12.3, 17.2)], .02, 4, 'grey')
        for z in (62.0, -73.0, 96.4, -94.0): B.beam((sg*(XS(z)-.03), y0(z), z), (sg*(XS(z)-.03), UN(z), z), .16, .16, 'grey')
        # amidships: doors, scuttles, louvres, pipes on the shut plating
        n = 0
        for z in run_(-69.6, 59.6, 1.72):
            if sg < 0 and SA-1.2 < z < SF+1.2: continue
            n += 1; k = n % 8; X = lambda z_, v: XS(z_)+.004; g = any(abs(z-q[2]) < 2.3 for q in G65)
            if k in (0,) or (g and k in (2, 4)): dr(B, sg, z, 13.66 if g else 12.36, X, .7, 1.55)
            elif k in (1, 3, 5): sc(B, sg, z, 14.5, .17, X)
            elif k == 2: B.push(on(sg, z, 14.4, X)); B.box(1.15, .95, .1, 0, 0, .02, .03, 'grey'); [B.cube(.98, .04, .06, 0, -.36+.12*j, .09, 'dark') for j in range(7)]; B.pop()
            elif k == 4: B.push(on(sg, z, 13.2, X)); B.box(.5, .44, .2, 0, .4, .09, .03, 'grey'); B.tube([(0, .6, .1), (0, 2.6, .1)], .03, 5, 'grey'); B.pop()
            elif k == 6: B.push(on(sg, z, 12.4, X)); B.tube([(0, 0, .12), (0, 4.0, .12)], .075, 7, 'grey'); [B.cube(.24, .06, .16, 0, e, .08, 'grey') for e in (.8, 2.4)]; B.pop()
            else: B.push(on(sg, z, 13.6, X)); hosecoil(B, 0, 0, 0, 0); B.pop()
        # the hangar's own wall, set in, seen through the openings; its doors and trunks
        w = HW; hz = run_(HGF, HGA, 6.7); skin(H, sg, [(w, U(w, z)-.02, z) for z in hz], [(w, UN(z)+.0, z) for z in hz], th=.06)
        for z in run_(63.0, 90.0, 9.0)+[-77.6, -87.4]: H.beam((sg*8.6, U(8.6, z), z), (sg*8.6, UN(z)-.4, z), .26, .26, 'grey'); [H.beam((sg*8.6, UN(z)-1.6, z), (sg*8.6, UN(z+e)-.45, z+e), .12, .14, 'grey') for e in (-1.3, 1.3)]
    for z, d in ((HGF, 1), (HGA, -1)):                                                                                                                             # its two ends, the roller doors in them
        H.front([(-HW, U(HW, z)-.03), (-HW, UN(z)), (HW, UN(z)), (HW, U(HW, z)-.03)][::-1], .08, z, mat='grey'); zz = z+d*.05; X = 'z+' if d > 0 else 'z-'
        H.box(9.4, 4.5, .06, 0, U(0, z)+2.3, z+d*.06, .02, 'grey'); [H.cube(9.2, .05, .05, 0, U(0, z)+.3+.36*k, z+d*.1, 'dark') for k in range(12)]; [H.beam((s*4.85, U(4, z), z+d*.1), (s*4.85, UN(z)-.1, z+d*.1), .22, .22, 'grey') for s in (1, -1)]; H.box(10.4, .5, .4, 0, UN(z)-.4, z+d*.2, .06, 'grey')
        for s in (1, -1): [door_(H, T(s*x, U(x, z)+.13, zz) @ RY(0 if d > 0 else pi), .74, 1.68) for x in (6.3, 8.4)]; [H.port(s*x, U(x, z)+3.4, zz, X, .18) for x in (6.3, 7.4, 8.5)]


# ---- the walk along her flight deck, the tubs of her sixes on it ------------------------------------------------------------------------------------------------------------------
TR = 1.62; NET = {1: [36.6, -28.4], -1: [58.0]}
def G_(z): return E(z)+1.15
def gallery(out):
    A = P('Galleries'); out.append(A); C = P('Gun_Tubs'); out.append(C)
    for sg in (1, -1):
        for z0, z1 in (((89.6, -91.8),) if sg > 0 else ((89.6, SF+.4), (SA-.4, -91.8))):
            q = run_(z0, z1, 2.0); X0 = lambda z: E(z)-.16
            for a, b in zip(q, q[1:]): o = side([(X0(b), b), (G_(b), b), (G_(a), a), (X0(a), a)], sg); A.prism(o, GAL-.08, GAL-.001, 'grey', top=False); A.prism(o, GAL-.001, GAL+.002, 'dark', bottom=False)
            A.tube([(sg*G_(z), GAL-.05, z) for z in q], .05, 6, 'grey'); tubs = [t for t in EDGE[sg]+NET[sg] if z1 < t < z0]; at = z0
            for c in sorted(tubs, reverse=True)+[z1-TR-.05]:
                if at-(c+TR+.05) > .5: lines_on(A, side([(G_(z)-.07, z) for z in run_(c+TR+.05, at, 2.0)], sg), GAL, every=1.6)
                at = c-TR-.05
            for z in (z0, z1): lines_on(A, [(sg*(E(z)+.05), z), (sg*(G_(z)-.08), z)], GAL, every=1.0)
            for z in run_(z0-.5, z1+.5, 2.3): x0 = XS(z)-.02; A.front([(sg*x0, GAL-.08), (sg*(G_(z)-.05), GAL-.08), (sg*(G_(z)-.05), GAL-.24), (sg*x0, GAL-1.25)][::sg], .05, z, mat='grey')
            for i, z in enumerate(run_(z0-2.4, z1+2.4, 3.6)):
                if any(abs(z-t) < TR+1.4 for t in tubs): continue
                k = i % 4; x = sg*(E(z)+.0)
                if k == 0: A.push(T(sg*(G_(z)+.18), GAL+.55, z) @ RZ(-sg*pi/2)); raft_flat(A, 0, 0, 0, 1.15, 2.2, .15); A.pop()
                elif k == 1: netbasket(A, sg*(G_(z)+.34), GAL-.1, z, 2.1, .55, .62, 0)
                elif k == 2: A.locker(sg*(E(z)+.3), GAL, z, 1.2, .85, .42, sg*pi/2, 'grey')
                else: A.stairs((sg*(E(z)+.62), GAL, z-.95), (sg*(E(z)+.62), FD-.1, z+.55), .56)
        for z in EDGE[sg]+NET[sg]:
            x = tubx(z); c = ring_of(sg*x, z, TR, 0, 2*pi, 30)[:30]; C.lathe([(.5, TY-1.55), (.9, TY-1.1), (TR-.02, TY-.12), (TR, TY-.08), (TR, TY)], sg*x, 0, z, 'y', 30, 'grey'); C.prism(c, TY-.02, TY, 'deck', bottom=False); shield(C, c, TY-.1, TY+.95, closed=True, every=1.0); C.lathe([(1.08, -.02), (1.08, .04), (0, .04)], sg*x, TY, z, 'y', 28, 'grey')
            for e in (-.7, .7): C.front([(sg*(XS(z)-.02), TY-.3), (sg*(x-.2), TY-.3), (sg*(x-.2), TY-.9), (sg*(XS(z)-.02), TY-2.7)][::sg], .06, z+e, mat='grey')
            [ready_box(C, sg*x+1.36*math.sin(a), TY, z+1.36*math.cos(a), .56, .5, .28, a) for a in (sg*-1.57+.5, sg*-1.57-.5)]
            if z in NET[sg]: director_(C, sg*x, TY+.0, z, sg*pi/2)


def director_(p, x, y, z, yaw):
    """A light battery's sight: a drum of a pedestal, a hooded sight with two glasses on it, the men's ring."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.62, 0), (.62, .1), (.4, .2), (.34, .85), (.46, .92), (.46, 1.0), (0, 1.0)], ax='y', seg=26, mat='grey'); p.box(.9, .5, .62, 0, 1.27, 0, .05, 'grey'); p.cyl(.17, 2.0, 0, 1.36, .05, 'x', 18, .02, 'grey'); [p.box(.22, .24, .3, q*.95, 1.36, .12, .02, 'grey') or p.cube(.12, .13, .02, q*.95, 1.36, .28, 'glass') for q in (-1, 1)]; p.lathe([(.1, .3), (.1, .48), (.075, .5), (0, .5)], 0, 1.3, 0, 'z', 14, 'dark'); p.cube(.6, .04, .3, 0, 1.55, .2, 'grey')


# ---- the half-round sponsons of her guns, each on its long teardrop of plate -----------------------------------------------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); out.append(A)
    def spon(sg, x, v, z, R, depth, scr):
        X = lambda z_, y_: XH(z_, y_) if y_ < 12.2 else XS(z_); n = 20; a_ = [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]; rim = [(X(z-R, v)-.05, z-R)]+[(x+R*math.cos(a), z+R*math.sin(a)) for a in a_]+[(X(z+R, v)-.05, z+R)]
        o = side([(rx, rz) for rx, rz in rim], sg); inner = (sg*(X(z, v)-.1)); full = o; A.prism(full, v-.1, v, 'grey', top=False); A.prism(full, v-.002, v, 'deck', bottom=False); shield(A, o, v-.55, v+scr, every=1.1); plated(A, o, v-.5, v+scr-.05, 1.4); A.tube([(a, v-.55, b) for a, b in o], .05, 5, 'grey')
        # the teardrop: rings that draw in and back to her side as they go down
        G = []; m = 8
        for j in range(m+1): t = j/m; y = v-.1-depth*t; k = (1-t**1.7)**.8 if t < 1 else 0; G.append([(sg*(max(X(z+(rz-z)*(.25+.75*k), y)-.05, lerp(X(z+(rz-z)*(.25+.75*k), y)-.04, rx-.04, k))), y, z+(rz-z)*(.25+.75*k)) for rx, rz in rim])
        q = len(rim); V = [p for g in G for p in g]; A.add(V, [((j*q+i, (j+1)*q+i, (j+1)*q+i+1, j*q+i+1) if sg > 0 else (j*q+i+1, (j+1)*q+i+1, (j+1)*q+i, j*q+i)) for j in range(m) for i in range(q-1)], 'grey')
        for i in (1, 6, 11, 16, 21): A.tube([g[i] for g in G], .025, 4, 'grey')
        for j in (3,): A.tube(G[j], .025, 4, 'grey')
        return X
    for sg in (1, -1):
        for x, v, z, _ in G135:
            X = spon(sg, x, v, z, 2.72, 5.6, .62); A.lathe([(2.06, -.02), (2.06, .1), (1.96, .15), (0, .15)], sg*x, v, z, 'y', 48, 'grey')
            # the recess behind it, a door in, its ready racks
            for e in (-1.5, 1.5): A.push(on(sg, z+e, v+.14, lambda z_, v_: XH(z_, v_)+.004)); A.door(0, 0, 0, 'z+', .66, 1.1) if e < 0 else A.box(.9, .7, .22, 0, .4, .1, .03, 'grey'); A.pop()
        for x, v, z, _ in G65:
            X = spon(sg, x, v, z, 2.02, 4.4, .85); A.lathe([(.98, -.02), (.98, .03), (0, .03)], sg*x, v, z, 'y', 32, 'grey'); [ready_box(A, sg*(x+1.45*math.cos(a)), v, z+1.45*math.sin(a), .66, .58, .34, sg*(pi/2)-a*sg) for a in (1.15, -1.15)]


# ---- forward: the open deck at her stem, the pillars under her flight deck's lip -------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        for z, x in ((97.2, 7.4), (97.2, 3.2), (92.4, 5.6)): F.beam((sg*x, U(x, z), z), (sg*x, UN(z)-.5, z), .3, .3, 'grey'); [F.beam((sg*x, UN(z)-1.7, z), (sg*(x+e), UN(z)-.55, z), .13, .15, 'grey') for e in (-1.3, 1.3)]; F.box(.6, .1, .6, sg*x, U(x, z)+.05, z, .02, 'grey')
        F.beam((sg*3.2, U(3.2, 97.2)+.1, 97.2), (sg*7.4, UN(97.2)-.7, 97.2), .1, .14, 'grey')
        xc, zc, xh, zh = sg*1.9, 98.4, sg*2.9, 105.4; n = 18; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.1, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.15, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.55, zc+.68)], .1); F.lathe([(.7, 0), (.7, .18), (.55, .36), (.4, .36), (.38, .02), (0, .02)], xh, U(xh, zh), zh+.15, 'y', 26, 'grey')
        for t in (.3, .65): x, z = f(t); F.box(.54, .3, 1.05, x, U(x, z)+.17, z, .05, 'grey'); F.beam((x, U(x, z)+.3, z), (x, U(x, z)+.66, z-.42), .08, .08, 'dark')
        for x, z, k in ((xc, zc, .92), (sg*4.6, 94.6, .6)): v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.4, -.05), (1.4, .08), (1.16, .14), (.98, .3), (.72, .5), (.66, .95), (.78, 1.3), (.98, 1.42), (1.0, 1.5), (1.0, 1.82), (.9, 1.9), (0, 1.94))], x, v, z, 'y', 36, 'grey'); [F.box(.2*k, .16*k, .05, x+1.0*k*math.sin(a), v+1.66*k, z+1.0*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]; F.bolts(16, 1.27*k, x, v+.08*k, z, r=.028)
        for x, z, r, h in ((1.2, 109.4, .28, .66), (3.4, 103.0, .34, .78), (5.6, 100.8, .34, .78), (6.6, 88.4, .36, .82), (4.0, 85.0, .36, .82), (7.4, 79.6, .36, .82), (3.4, 73.6, .38, .86), (7.4, 67.4, .36, .82)): fungo(F, sg*x, U(x, z), z, r, h)
        for x, z, w, l in ((4.6, 82.0, 1.0, 1.5), (7.0, 72.8, 1.0, 1.5), (3.0, 89.0, 1.0, 1.4)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z in ((5.2, 104.4), (6.8, 84.4), (6.6, 64.6)): hosereel(F, sg*x, U(x, z), z, sg*pi/2, .44, .66)
        cable_drum(F, sg*4.4, U(4.4, 77.4), 77.4, 0, .62, 1.0); us.launch(F, sg*6.4, U(6.4, 75)+.55, 76.6, 7.6, 2.0, 1.2, cover=True) if False else F.whaleboat(sg*8.2, U(8.2, 92)+.36, 87.6 if False else 90.6, 7.0, 1.9, .85, 0.0, True) if False else None
        q = side([(6.8, 99.6), (4.4, 101.4), (2.0, 102.6), (.02, 103.2)], sg); F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+.62, .055) if False else None
    for z, w, l in ((108.0, .8, 1.0), (101.6, 1.0, 1.3), (92.0, 1.2, 1.6), (80.0, 2.0, 2.4), (68.4, 1.6, 2.0)): hatch(F, 0, U(0, z), z, w, l)
    K_.lines(F, fr(114.4), fr(97.0), 1.5); K_.gear(F, tuple(fr(z) for z in (111.6, 100.0, 86.0, 70.0)), tuple(fr(z) for z in (106.0, 93.6, 77.6)), (), nets=(), rafts=())
    b = U(0, 114.2); F.tube([(.3, b, 114.2), (.3, b+4.6, 114.5)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .1), (0, .14)], .3, b+4.6, 114.5, 'y', 10, 'grey')


def stern_deck(out):
    A = P('Stern_Deck'); out.append(A)
    for sg in (1, -1):
        for z in (-80.4, -88.0): A.beam((sg*4.2, U(4.2, z), z), (sg*4.2, UN(z)-.5, z), .3, .3, 'grey'); [A.beam((sg*4.2, UN(z)-1.7, z), (sg*(4.2+e), UN(z)-.55, z), .13, .15, 'grey') for e in (-1.3, 1.3)]
        A.beam((sg*3.6, U(3.6, -99.6), -99.6), (sg*3.6, UN(-108)-.6, -108.0), .3, .34, 'grey'); A.beam((sg*3.6, U(3.6, -96), -96.0), (sg*3.6, UN(-96)-.6, -96.0), .3, .3, 'grey'); A.rod((sg*3.6, lerp(U(3.6, -99.6), UN(-108)-.6, .5), -103.8), (sg*3.6, UN(-101)-.5, -100.4), .09, 8, 'grey')
        for x, z, r, h in ((6.4, -78.4, .36, .82), (2.4, -84.4, .36, .82), (6.0, -91.4, .36, .82), (2.0, -98.4, .34, .78)): fungo(A, sg*x, U(x, z), z, r, h)
        x, z, k = sg*2.6, -94.4, .75; v = U(x, z); A.lathe([(a*k, b*k) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], x, v, z, 'y', 32, 'grey')
        hosereel(A, sg*7.0, U(7, -84.6), -84.6, sg*pi/2, .44, .66); hatch(A, sg*5.4, U(5.4, -83.4), -82.6, 1.0, 1.5); cable_drum(A, sg*4.6, U(4.6, -92), -91.4 if False else -86.0, 0, .62, 1.0); raft_flat(A, sg*7.4, U(7.4, -88)+.21, -89.6, 1.5, 2.8, .16)
    for z, w, l in ((-79.6, 1.8, 2.2), (-90.4, 1.2, 1.6), (-101.6, .9, 1.1)): hatch(A, 0, U(0, z), z, w, l)
    K_.lines(A, fr(-94.4), fr(-103.6), 1.4); q = [(ME(z)-.12, z) for z in (-103.6, -105.0, -105.8)]+[(0, -106.0)]; lines_on(A, [(a, b) for a, b in q]+[(-a, b) for a, b in reversed(q[:-1])], lambda x, z: U(x, max(z, -105.6))-.01, every=1.2); K_.gear(A, tuple(fr(z) for z in (-97.0, -101.6)), (fr(-99.4),), (), nets=(), rafts=())


# ---- what carries her island: the side swells out under it from her hull to its outer wall ------------------------------------------------------------------------------------------------
XO = -19.35
def island_base(out):
    B = P('Island_Base'); B.port_seg = 10; out.append(B); fl = lambda z: min(1, max(0, (SF-z)/6.0), max(0, (z-SA)/6.0)) if SA < z < SF else 0
    def X(z, y):                                                                                                                                       # how far out that swell stands
        k = min(1, max(0, (SF-z)/5.5))*min(1, max(0, (z-SA)/5.5)); k = k*k*(3-2*k)*.62+.38*(k > 0); t = min(1, max(0, (y-7.6)/(15.4-7.6))); w = XH(z, y) if y < 12.2 else 12.6; return w+(-XO-12.6)*k*(1-(1-t)**1.9 if y < 15.4 else 1)
    zs = run_(SF, SA, 2.0); ys = [7.6, 8.6, 9.8, 11.0, 12.2, 13.4, 14.6, 15.4, 16.6, FD-.02]; m = len(zs)
    for d in (0, .07): V = [(-(X(z, y)-d), y, z) for y in ys for z in zs]; f = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(len(ys)-1) for i in range(m-1)]; B.add(V, f if not d else [k[::-1] for k in f], 'grey')
    for z, e in ((SF, 1), (SA, -1)):
        q = [(-12.4, 7.6), (-12.4, FD-.02), (-X(z-e*.01, FD), FD-.02)]+[(-X(z-e*.01, y), y) for y in ys[::-1][1:]]; B.front(q if e > 0 else q, .07, z-e*.02, mat='grey'); [B.port(-14.0, y, z+e*.02, 'z+' if e > 0 else 'z-', .17) for y in (14.2,)]; B.push(T(-13.6, GAL+.1, z+e*.02) @ RY(0 if e > 0 else pi)); B.door(0, -.0, 0, 'z+', .7, 1.45); B.pop()
    for y in (9.8, 12.2, 15.4): B.tube([(-(X(z, y)+.01), y, z) for z in zs], .03, 5, 'grey')
    for z in run_(SF-4, SA+4, 3.7): B.tube([(-(X(z, y)+.004), y, z) for y in ys], .02, 4, 'grey')
    for v, st in ((16.55, 2.3), (13.9, 2.0), (11.6, 2.6)):
        for z in run_(SF-5.6, SA+5.6, st): B.push(on(-1, z, v, X)); B.port(0, 0, 0, 'z+', .17); B.pop()
    for z in (22, 6, -14): B.push(on(-1, z, 13.0, X)); B.box(1.3, 1.0, .1, 0, 0, .02, .03, 'grey'); [B.cube(1.12, .04, .06, 0, -.38+.13*k, .09, 'dark') for k in range(7)]; B.pop()
    for z in (28.0, -21.0): [B.tube([(-(X(z, v)-.02), v, z-.2), (-(X(z, v)+.12), v, z-.2), (-(X(z, v)+.12), v, z+.2), (-(X(z, v)-.02), v, z+.2)], .016, 4, 'rail') for v in run_(9.0, FD-.3, .38)]
    # the plate round its foot, a hand under the planking; the open strip along its outer wall
    q = run_(SF, SA, 2.0)
    for a, b in zip(q, q[1:]): B.add([(-12.4, FD-.06, a), (-12.4, FD-.06, b), (-X(b, FD), FD-.06, b), (-X(a, FD), FD-.06, a)], [(0, 1, 2, 3)[::-1]], 'deck')
    lines_on(B, [(-(X(z, FD)-.08), z) for z in q], FD-.05, every=1.7); [lines_on(B, [(-12.75, z), (-(X(z-e*.01, FD)-.08), z)], FD-.05, every=1.4) for z, e in ((SF-.1, 1), (SA+.1, -1))]


# ---- her island: three storeys, each with its screened walk, the tower ahead, the funnel behind -----------------------------------------------------------------------------------------------
I1 = [(1.5, -21.6), (2.3, -20.6), (2.55, -19.0), (2.55, -8.0), (2.55, 6.0), (2.55, 20.0), (2.55, 26.0), (2.1, 28.0), (1.1, 29.2)]
I2 = [(1.4, -17.4), (2.2, -16.4), (2.4, -15.0), (2.4, -4.0), (2.4, 9.0), (2.4, 21.6), (2.0, 24.0), (1.0, 25.0)]
I3 = [(1.4, -13.6), (2.1, -12.6), (2.25, -11.0), (2.25, 2.0), (2.25, 11.0), (2.25, 19.0), (1.9, 21.0), (1.0, 22.0)]
def walk(A, o, v, scr, every=1.1, floor=.1): f = whole(o); deck_plate(A, mirror(o), v+.035, floor); shield(A, f, v-floor, v+scr, every=every); plated(A, f, v-floor+.04, v+scr-.05, 1.4)
def island(out):
    A = P('Island'); out.append(A); rng = random.Random(61)
    with A.at(T(XC, 0, 0)):
        storey(A, I1, FD-.05, S1, {1: (.5,), 3: (.12, .55, .9), 4: (.2, .62), 5: (.3, .8), 6: (.5,), 7: (.5,)}, FD+1.9, rng, 1.6, .1); storey(A, I2, S1, S2, {1: (.5,), 3: (.2, .7), 4: (.15, .6), 5: (.4, .85), 6: (.5,)}, S1+1.85, rng, 1.5, .1); storey(A, I3, S2, S3, {1: (.5,), 3: (.3, .8), 4: (.4,), 5: (.6,)}, S2+1.8, rng, 1.5, .1)
        # the walks: broad plates round her fore end at the head of each storey, screened, smaller ones aft
        for v, o, scr in ((S1, [(3.3, 21.0), (3.5, 22.4), (3.5, 29.4), (2.8, 31.6), (1.5, 32.6), (.4, 32.8)], 1.1), (S2, [(3.2, 17.4), (3.4, 18.6), (3.4, 26.0), (2.7, 28.4), (1.4, 29.6), (.4, 29.8)], 1.1), (S3, [(3.0, 8.6), (3.2, 9.8), (3.2, 22.0), (2.5, 24.2), (1.2, 25.2), (.4, 25.3)], 1.12)):
            walk(A, o, v, scr); [bracket(A, (s*2.4, z), (s*(o[1][0]-.1), z), v-.1, .7, .05) for s in (1, -1) for z in run_(o[1][1]+.6, o[2][1]-.6, 2.1)]; lines_on(A, [(-o[0][0], o[0][1]), (-2.6, o[0][1])], v, every=.6); lines_on(A, [(2.6, o[0][1]), (o[0][0], o[0][1])], v, every=.6)
        for v, zb, o in ((S1, -17.6, [(.4, -26.0), (1.6, -25.8), (2.8, -24.6), (3.2, -22.6), (3.2, -17.6)]), (S2, -13.8, [(.4, -21.6), (1.5, -21.4), (2.7, -20.2), (3.0, -18.4), (3.0, -13.8)])):
            f = whole(o); deck_plate(A, mirror(o), v+.035, .1); shield(A, side(o, 1)[::1], v-.1, v+1.1, every=1.0); shield(A, side(o, -1), v-.1, v+1.1, every=1.0); A.wall([(-.42, o[0][1]), (.42, o[0][1])], v-.1, v+1.1, .05); [bracket(A, (0, zb-2.0), (0, o[0][1]+.2), v-.1, 1.2, .06)]; [pillar(A, s*1.9, v-2.75, v-.1, o[2][1]+.4, .08) for s in (1, -1)]
        # the stages on her outer side for her sixes: a long plate, a tub to each
        for s, zz in ((-1, (20.4, 10.6, .8, -9.0)),):
            for z in zz:
                x = -19.9-XC; c = ring_of(x, z, 1.62, 0, 2*pi, 30)[:30]; A.lathe([(.4, S1-1.7), (.85, S1-1.2), (1.6, S1-.12), (1.62, S1-.08), (1.62, S1)], x, 0, z, 'y', 30, 'grey'); A.prism(c, S1-.02, S1+.002, 'deck', bottom=False); q = [p for p in ring_of(x, z, 1.62, 0, 2*pi, 30)[:30]]; k = 22; q = q[k:]+q[:k]; shield(A, q, S1-.1, S1+1.0, closed=True, every=1.0); [A.beam((x+.9, S1-.9, z+e), (-2.5, S1-2.1, z+e), .1, .14, 'grey') for e in (-.8, .8)]; A.prism([(-2.5, z-.7), (-2.5, z+.7), (x+1.3, z+.7), (x+1.3, z-.7)][::-1], S1-.08, S1-.01, 'dark')
                A.lathe([(1.08, -.02), (1.08, .02), (0, .02)], x, S1, z, 'y', 28, 'grey')
        for x, v, z, _ in ISL[:2]+ISL[6:]: A.lathe([(1.08, -.02), (1.08, .02), (0, .02)], 0, v, z, 'y', 28, 'grey')
        lines_on(A, side([(2.5, -16.8), (2.5, 20.6)], 1), S1, every=1.6); lines_on(A, side([(2.35, -13.2), (2.35, 17.0)], 1), S2, every=1.6); lines_on(A, side([(2.35, -13.2), (2.35, 17.0)], -1), S2, every=1.6); lines_on(A, side([(2.2, -11.2), (2.2, 8.2)], 1), S3, every=1.6); lines_on(A, side([(2.2, -11.2), (2.2, 8.2)], -1), S3, every=1.6); lines_on(A, [(-1.4, -13.5), (1.4, -13.5)], S3, every=1.0)
        # what is on its walls and its roofs
        for s in (1, -1):
            for z, v0, v1 in ((16.6, FD, S1), (-13.0, FD, S1)): A.rungs(s*2.57, v0+.2, v1-.1, z, 'x+' if s > 0 else 'x-', .4, .33, .11)
            A.rungs(s*2.42, S1+.2, S2-.1, 13.0, 'x+' if s > 0 else 'x-', .4, .33, .11); A.rungs(s*2.27, S2+.2, S3-.1, -7.0, 'x+' if s > 0 else 'x-', .4, .33, .11)
            for z in (23.8, 2.2, -5.4): A.push(T(s*2.57, FD+1.5, z) @ RY(s*pi/2)); A.box(1.4, 1.1, .1, 0, 0, .02, .03, 'grey'); [A.cube(1.2, .04, .06, 0, -.42+.14*k, .09, 'dark') for k in range(7)]; A.pop()
            for z, r in ((8.0, .1), (8.4, .07), (-10.2, .09)): A.tube([(s*(2.55+r+.05), FD+.1, z), (s*(2.55+r+.05), S1-.12, z)], r, 9, 'grey'); [A.cube(r*2+.1, .06, r*2+.12, s*(2.55+r), FD+e, z, 'grey') for e in (.6, 1.6, 2.5)]
            glasses(A, s*2.8, S1, 25.4, s*1.2); sight(A, s*2.7, S2, 21.6, s*1.4); voicepipes(A, s*2.9, S2, 24.4, -s*pi/2, 3, 1.0); ready_box(A, s*2.3, S1, 27.6, .7, .56, .34, s*pi/2); ready_box(A, s*2.2, S2, 24.6 if False else 26.2, .6, .5, .3, s*2.2); ready_box(A, s*2.4, S1, -20.8, .7, .56, .34, s*pi/2)
        flagbag(A, 2.55, S3, 10.4, 1.4); flagbag(A, -2.55, S3, 10.4, 1.4) if False else None; signal12(A, 2.6, S3, 20.6, 1.5, 1.25); signal12(A, -2.6, S3, 20.6, -1.5, 1.25); pelorus(A, 0, S3, 24.2); raft_flat(A, 1.2, S3+.2, 6.8, 1.1, 2.1, .14) if False else None


# ---- the tower: the pilots' house with its slits, the broad screened platform over it, the drum with the rangefinder's ears, the bowl, the set ------------------------------------------------
TZ = 15.6
def tower(out):
    B = P('Bridge'); out.append(B); o = lambda k: [(1.5+k, TZ-4.2-k), (2.15+k, TZ-3.4-k*.4), (2.15+k, TZ+2.6+k*.4), (1.4+k*.7, TZ+4.4+k), (.3, TZ+4.8+k)]
    with B.at(T(XC, 0, 0)):
        q = o(0); w0, w1 = S3+1.15, S3+1.85; B.prism(mirror(q), S3-.02, w0, 'grey', top=False, bottom=False); B.prism(mirror(o(-.12)), w0-.02, w1+.02, 'black', top=False, bottom=False); B.prism(mirror(q), w1, S4, 'grey', bottom=False); f = whole(q); [B.tube([(x*1.003, v, z) for x, z in mirror(q)], .032, 5, 'grey', closed=True) for v in (S3+.06, w0, w1, S4-.05)]
        windows(B, f, (w0+w1)/2, .66, .62, .74, .09); [door_(B, T(s*2.15, S3+.1, TZ-2.4) @ RY(s*pi/2), .66, 1.6) for s in (1, -1)]
        for s in (1, -1): [B.port(s*2.15, S3+2.35, z, 'x+' if s > 0 else 'x-', .14) for z in (TZ-1.0, TZ+.8)]; B.rungs(s*1.2, S3+.2, S4+.1, TZ-4.2, 'z-', .36, .33, .11) if s > 0 else jbox(B, -1.0, S3+1.3, TZ-4.2, pi)
        p = [(2.4, TZ-5.6), (3.3, TZ-4.4), (3.5, TZ-2.0), (3.5, TZ+3.0), (2.8, TZ+5.2), (1.3, TZ+6.3), (.4, TZ+6.4)]; v = S4+.12; deck_plate(B, mirror(p), v, .12); f = whole(p); shield(B, f, v-.5, v+1.15, every=1.0); plated(B, f, v-.46, v+1.1, 1.3); windscreen(B, f[2:-2], v+1.15, .15, .26); B.tube([(a, v-.5, b) for a, b in f], .045, 5, 'grey'); lines_on(B, [(-2.4, TZ-5.6), (2.4, TZ-5.6)], v, every=1.0)
        for s in (1, -1): [bracket(B, (s*2.15, z), (s*3.45, z), v-.12, .85, .05) for z in (TZ-3, TZ-.8, TZ+1.4)]; pelorus(B, s*2.9, v, TZ+2.4); glasses(B, s*2.5, v, TZ+4.3, s*.7); sight(B, s*2.9, v, TZ-1.4, s*1.5); voicepipes(B, s*1.9, v, TZ+4.6, s*pi, 2, 1.0); signal12(B, s*2.7, v, TZ-3.7, s*1.8, 1.25)
    A = P('Tower'); out.append(A); A.crease = 30
    with A.at(T(XC, 0, TZ-.4)):
        v = S4+.12; A.lathe([(1.7, v-.02), (1.7, v+1.9), (1.45, v+2.2), (1.4, v+2.4)], ax='y', seg=44, mat='grey'); d0, d1 = v+2.9, v+5.2; A.lathe([(1.4, v+2.38), (1.85, d0-.1), (1.9, d0), (1.9, d1-.05), (1.85, d1), (0, d1)], ax='y', seg=48, mat='grey'); [A.ring(r_, .028, 0, y, 0, 'y', 48, 5, 'grey') for r_, y in ((1.71, v+.1), (1.46, v+2.2), (1.912, d0+.06), (1.912, d1-.08))]
        for a in (0, .8, -.8, 1.7, -1.7, 2.5): A.push(RY(a)); A.port(0, v+1.25, 1.7, 'z+', .14); A.pop()
        for k in range(12): A.push(RY(2*pi*(k+.5)/12)); A.cube(.11, 2.1, .02, 0, (d0+d1)/2, 1.903, 'grey') if k not in (2, 3, 8, 9) else None; A.pop()
        for a in (0, .45, -.45): A.push(T(0, d0+1.4, 0) @ RY(a)); A.box(.5, .36, .26, 0, 0, 1.94, .04, 'grey'); A.cube(.34, .18, .03, 0, 0, 2.08, 'glass'); A.cube(.6, .04, .34, 0, .21, 1.98, 'grey'); A.pop()
        for s in (1, -1):
            A.lathe([(.42, 1.6), (.42, 2.2), (.52, 2.24), (.52, 3.0), (.44, 3.06), (0, 3.06)], 0, d0+1.1, 0, 'x' if s > 0 else '-x', 22, 'grey'); A.box(.62, 1.05, .8, s*2.72, d0+1.1, 0, .06, 'grey'); A.box(.42, .5, .1, s*2.72, d0+1.15, .44, .02, 'grey'); A.cube(.3, .34, .03, s*2.72, d0+1.15, .5, 'glass'); A.cube(.62, .05, .32, s*2.72, d0+1.5, .5, 'grey')
        b0 = d1; A.lathe([(1.25, b0-.02), (1.25, b0+.35), (1.6, b0+.7), (2.45, b0+1.25), (2.5, b0+1.32), (2.5, b0+2.35), (2.44, b0+2.35), (2.44, b0+1.36), (0, b0+1.36)], ax='y', seg=52, mat='grey'); A.ring(2.52, .035, 0, b0+2.33, 0, 'y', 52, 5, 'grey'); A.ring(2.51, .03, 0, b0+1.34, 0, 'y', 52, 5, 'grey'); [A.box(.1, .9, .02, 2.502*math.sin(a), b0+1.84, 2.502*math.cos(a), .004, 'grey', RY(a)) for a in [2*pi*k/14 for k in range(14)]]
        A.lathe([(.9, b0+1.34), (.9, b0+1.5), (.6, b0+1.7), (.56, b0+2.5), (.72, b0+2.6), (.72, b0+2.7), (0, b0+2.7)], ax='y', seg=30, mat='grey'); gufo(A, 0, b0+2.7, 0); [glasses(A, 1.9*math.sin(a), b0+1.37, 1.9*math.cos(a), a) for a in (.9, -.9, 2.3, -2.3)]
        A.push(RY(pi)); A.rungs(0, v+.2, b0+1.0, 1.92, 'z+', .36, .33, .16); A.pop(); A.push(RY(pi-.6)); A.door(0, v+.1, 1.7, 'z+', .58, 1.5); A.pop()


FC_, FA_ = 3.6, -12.4
def funnel(out):
    A = P('Funnel'); out.append(A); zc, b_ = (FC_+FA_)/2, (FC_-FA_)/2; N = 60; top = lambda z: S3+7.2-(FC_-z)*.055; ring = lambda y, k=1.0, e=0.0: [(XC+x*k+e*x/1.85, y if not callable(y) else y(zc+q), zc+q*k+e*q/b_) for x, q in oval(1.85, b_, N, .42)]
    A.loft([ring(S3-.02, 1.05), ring(S3+.55, 1.05), ring(S3+.78, 1.0)], 'grey', caps=False); A.tube(ring(S3+.55, 1.053), .035, 5, 'grey', closed=True); lv = [S3+.78+(k/5)*4.7 for k in range(6)]; A.loft([ring(y) for y in lv]+[ring(lambda z: top(z)-.55)], 'grey', caps=False)
    for y in lv[1:]: A.tube(ring(y, 1, .006), .026, 5, 'grey', closed=True)
    for i in range(0, N, 4): A.tube([ring(y, 1, .006)[i] for y in (lv[0], lv[-1])], .02, 4, 'grey')
    # the lip: a flange right round it that runs out aft into a flat horn
    fl = lambda e, dy: [(XC+x*(1+e/1.85), top(z_)+dy, z_+((q/b_)*e if q > 0 else (q/b_)*e+(-2.6*max(0, -q/b_-.55)/.45 if e > .2 else 0))) for x, q in oval(1.85, b_, N, .42) for z_ in [zc+q]]
    A.loft([fl(0, -.55), fl(.12, -.35), fl(.34, -.2), fl(.36, -.12), fl(.1, -.05), fl(.0, -.04), fl(-.1, -.06)], 'grey', caps=False); A.tube(fl(.36, -.16), .05, 6, 'grey', closed=True)
    inn = fl(-.12, -.04); A.loft([fl(.0, .9), fl(-.05, .92), fl(-.12, .86), [(x, y-1.3, z) for x, y, z in fl(-.14, .5)]], 'black', caps=False); A.loft([fl(.02, -.06), fl(0, .9)], 'black', caps=False); A.prism([(x, z) for x, _, z in fl(-.13, 0)], S3+5.6, S3+5.7, 'black', bottom=False); A.tube(fl(-.03, .92), .045, 6, 'black', closed=True)
    for q in (-6.4, -4.2, -2.0, .2, 2.4, 4.6, 6.6): w = 1.78*max(.2, (1-abs(q/b_)**4))**.5; z = zc+q; A.beam((XC-w, top(z)+.74, z), (XC+w, top(z)+.74, z), .06, .16, 'black')
    for x in (-.7, .7): A.beam((XC+x, top(zc-7)+.76, zc-7), (XC+x, top(zc+7)+.76, zc+7), .05, .12, 'black')
    at = lambda i, y, e: ring(y, 1, e)[i % N]
    for s, i0 in ((1, 0), (-1, N//2)):
        for k in range(16): y = S3+1.1+.36*k; p, m = at(i0, y, 0), at(i0, y, .13); A.tube([(p[0], y, p[2]-.2), (m[0], y, m[2]-.2), (m[0], y, m[2]+.2), (p[0], y, p[2]+.2)], .016, 4, 'rail')
        x = XC+s*1.86; o = [(1.85, 1.6-3), (2.8, 1.9-3), (2.9, 4.4-3), (1.85, 4.7-3)]; v = S3+3.6; q = [(XC+s*a, b+zc) for a, b in o]; A.prism(q if s > 0 else q[::-1], v-.07, v, 'dark'); lines_on(A, [(XC+s*1.95, zc-1.4), (XC+s*2.72, zc-1.05), (XC+s*2.82, zc+1.35), (XC+s*1.95, zc+1.65)], v, every=.8); [A.lathe([(.05, 0), (.06, .12), (.1, .2), (.2, .46), (.22, .48), (.18, .44), (0, .28)], XC+s*2.2, v+.9, zc+e, 'z', 16, 'brass') for e in (-.5, .6)]; [A.lathe([(.12, 0), (.12, .9), (0, .92)], XC+s*2.2, v, zc+e, 'y', 12, 'grey') for e in (-.5, .6)]
    for i, r_, y1 in ((13, .12, 1), (16, .12, 1), (19, .1, 0), (10, .1, 0), (41, .15, 1), (45, .15, 1), (49, .15, 1), (37, .1, 0), (53, .1, 0)):
        t = top(at(i, S3+3, 0)[2])-.75; pts = [at(i, y, r_+.05) for y in (S3+.82, S3+3, S3+4.6, t-(0 if y1 else 1.6))]; A.tube(pts, r_, 10, 'grey'); [A.box(r_*2+.1, .06, r_*2+.12, *at(i, S3+e, r_*.7), .01, 'grey') for e in (1.6, 3.4, 5.0)]; A.ring(r_+.01, .022, *pts[-1], 'y', 10, 4, 'black')
    # her mast: a pole raked aft off the back of the funnel's foot, a crow's nest, two yards
    M = P('Mainmast'); out.append(M); a, b = Vector((XC, S3, -12.9)), Vector((XC, S3+18.5, -15.6)); u = lambda t: tuple(a.lerp(b, t)); M.tube([u(k/8) for k in range(9)], .2, 12, 'grey'); [M.tube([(XC+s*1.6, S3, -10.6 if False else -11.6), u(.42)], .1, 9, 'grey') for s in (1, -1)]; M.lathe([(.5, 0), (.5, .1), (.28, .3)], XC, S3, -12.9, 'y', 20, 'grey')
    for k in range(int(9/.33)): t = .05+.33*k/18.5; c = a.lerp(b, t); M.tube([(XC-.17, c.y, c.z-.16), (XC-.17, c.y, c.z-.3), (XC+.17, c.y, c.z-.3), (XC+.17, c.y, c.z-.16)], .014, 4, 'rail')
    c = a.lerp(b, .55); M.lathe([(.22, -.7), (.75, -.15), (.8, -.05), (.8, 0), (0, 0)], *c, 'y', 24, 'grey'); shield(M, ring_of(XC, c.z, .79, 0, 2*pi, 22)[:22], c.y-.05, c.y+1.0, closed=True, every=.8)
    for t, w in ((.72, 3.4), (.9, 2.2)):
        c = a.lerp(b, t); M.tube([(XC-w, c.y, c.z), (XC, c.y+.05, c.z+.16), (XC+w, c.y, c.z)], .06, 8, 'grey'); [M.rod((XC+s*w*.55, c.y, c.z+.05), (XC, c.y-.9, c.z+.2), .022, 4, 'grey') for s in (1, -1)]; [M.lathe([(.03, 0), (.06, -.05), (.06, -.13), (0, -.18)], XC+s*w*e, c.y-.03, c.z+.03, 'y', 8, 'dark') for s in (1, -1) for e in (.4, .65, .92)]
    M.lathe([(.05, 0), (.15, .1), (.15, .28), (.08, .4), (0, .42)], *b, 'y', 12, 'dark')


def lamps_(out):
    A = P('Lamp_Stages'); out.append(A)
    for (k, x, v, z, _), y in zip(LAMPS, (S3, S2)):
        r = 1.25; c = ring_of(x, z, r, 0, 2*pi, 28)[:28]; A.lathe([(.35, y-1.3), (.7, y-.8), (r-.02, y-.12), (r, y-.08), (r, y)], x, 0, z, 'y', 28, 'grey'); A.prism(c, y-.01, y+.008, 'deck', bottom=False); shield(A, c, y-.08, y+.5, closed=True, every=1.0); A.lathe([(.72, 0), (.72, .05), (0, .05)], x, y, z, 'y', 28, 'grey')


def rigging(out):
    R = P('Rigging'); out.append(R); w = lambda a, b, r=.016: R.rod(a, b, r, 4, 'rail'); a, b = Vector((XC, S3, -12.9)), Vector((XC, S3+18.5, -15.6)); y1, y2 = a.lerp(b, .72), a.lerp(b, .9); h = S4+6.6
    for s in (1, -1): w((XC+s*3.2, y1.y, y1.z), (XC+s*1.8, h, TZ-.6)); w((XC+s*2.1, y2.y, y2.z), (XC+s*3.2, y1.y, y1.z)); w((XC+s*3.3, y1.y, y1.z), (XC+s*2.8, S2+1.0, -19.6)); w((XC+s*.1, a.lerp(b, .5).y, a.lerp(b, .5).z), (XC+s*2.2, S3, 2.0)); w((XC+s*2.0, y1.y, y1.z), (XC+s*2.2, S3+.9, -10.8))
    w(tuple(b), (XC, h+.1, TZ-.6))


PARTS = (underwater, on_side, flight_deck, upperworks, gallery, sponsons, forecastle, stern_deck, island_base, island, tower, funnel, lamps_, rigging)
