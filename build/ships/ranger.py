"""Steel Currents: Naval Battles. USS Ranger (CV-4) as she was in the winter of 1943-44, home from her raid
on Bodo: the first American carrier laid down as one, her flight deck standing over an open hangar on
her main deck, six small funnels that fold down outboard abaft amidships, a narrow island hung out on her
starboard side; eight open 5-inch at the corners of her flight deck, six quadruple Bofors (on her stem,
at her stern, either side of her bow and before and abaft her island) and forty-six Oerlikons in the
galleries along her deck's edge.

Everything about her is off the Navy's own booklet of her general plans as corrected on 24 July 1944
(archive.org cv4bogp1944): her lines (ranger_lines.py), her outboard and inboard profiles, every deck
from her hold to the head of her mast, her island level by level, and the seat of every gun; the look of
them off her photographs of 1942 to 1944 (navsource.net 020432, 020445d-f, 020448, 020476, 020487).
Positions are frames four feet apart (Z), feet of half-breadth, feet over her base line (y); her island's
are from its own middle line, 40.65 feet to starboard, port of it positive (I). The game lays her flight
deck's planking, her lifts and her hangar's insides itself."""
from common import *
from hullform import FT
from ranger_lines import L, STATIONS, STERN
from parts import anchor, bilge_keel, rudder
import usn
import usn_cruiser as us
import guns as light
from usn_cruiser import *
from usn_battleship import *
from decks import *

Z, y = L.z, L.y
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None)
FD, UND, GAL, G5 = y(77.5), y(75.7), y(73.1), y(68.0)                                    # flight deck, its underside, the walks along it, the 5-inch platforms
MAIN, POOP = y(51.0), y(60.9)                                                            # her main deck, which is her hangar's; the crew's deck over it aft
FCS = lambda f: L.sheer_at(Z(f))                                                         # her forecastle, which rises to her stem
L1, L2, L3, L4 = y(86.25), y(94.75), y(102.75), y(110.25)                                # air intelligence, navigating bridge, flag bridge, forward fire control
PA, PB, PC, RAD = y(127.4), y(138.0), y(150.4), y(158.6)                                 # the platforms of her mast, her air search set
XI = -40.65*FT


def aft(half, sg): return side([(w*FT, Z(f)) for w, f in half], sg)                       # half-breadths and frames, from aft forward
def IP(pts): return [(XI+w*FT, Z(f)) for w, f in pts]                                      # places on her island, as they come
def IS(half, sg=1): return IP(half if sg > 0 else [(-w, f) for w, f in half[::-1]])
def I(half): return IP(half+[(-w, f) for w, f in half[::-1] if abs(w) > 1e-6])
def edge(sg, f, h=51.0): return L.half(Z(f), y(h))                                        # her side there, metres
def up(sg, f): return L.half(Z(f), FCS(f)-.02)


# half-breadths of her flight deck, of her hangar's outer walls, of her walks and gun platforms
NOTCH = [(131.1, 133.8), (137.7, 140.4), (144.3, 147.0)]
E_ = [(.9, 32.9), (37.3, 32.9), (38.4, 36.5), (38.41, 43.0)]+[q for a, b in NOTCH for q in ((a-.01, 43.0), (a, 32.6), (b, 32.6), (b+.01, 43.0))]+[(164.1, 43.0), (165.9, 37.7), (182.7, 37.7)]
E = table(E_)
BAYS = [(50.2, 62.0), (62.0, 77.0), (77.0, 90.0), (90.0, 104.4), (104.4, 121.0), (121.0, 128.0), (128.0, 148.0), (148.0, 164.0)]
WP = [35.0, 33.9, 37.0, 33.9, 33.4, 37.3, 33.4, 34.0]; WS = [35.0, 33.9, 37.0, 33.6, 33.4, 37.3, 33.4, 34.0]
def W(sg, f): return next(((WP if sg > 0 else WS)[i] for i, (a, b) in enumerate(BAYS) if a <= f <= b), 34.0)
FW = table([(18, 25.2), (21.6, 25.3), (40, 31.4), (50.2, 34.4)])                          # the walls of the deckhouses forward
PW = table([(164, 44.9), (168, 44.0), (171, 42.8), (174, 41.0), (177, 38.6), (179, 37.0)])  # the crew's house aft, at her poop
LIFTS = [(-12.5, 20.5, 63.2, 76.3), (-12.5, 20.5, 90.4, 103.7), (0, 17.8, 167.5, 177.6)]   # (middle, half-breadth, ft), its frames
F0, F1 = 1.9, 181.2

KINDS = {'dp25': us.KINDS['s25'], 'aa4': us.KINDS['aa4'], 'aa1': light.KINDS['aa1']}
FIVE = [(38.3, 25.0, .75, 8.1), (38.1, 31.6, 1.05, 8.0), (44.3, 168.4, 1.75, 7.6), (41.3, 174.6, 2.15, 8.0)]     # (feet off, frame, rest, its wing's radius)
G20 = [([16.4, 13.1, 9.6, 6.3, 2.7], 39.2, 4.8, [(37.3, 21.2), (41.9, 18.0), (41.9, 1.4)]),                     # frames, feet off, the bulges' radius, the platform's edge from aft
       ([72.2, 69.3, 66.2, 63.3, 60.0, 57.5, 54.3, 51.3], 48.5, 5.0, [(47.4, 76.7), (51.3, 73.8), (51.3, 49.6), (47.4, 46.6)]),
       ([124.3, 121.8, 118.2, 115.0, 111.9], 48.5, 5.0, [(47.4, 126.0), (51.3, 125.4), (51.3, 110.6), (47.4, 108.8)]),
       ([159.25, 156.0, 152.7, 149.7], 47.7, 5.0, [(47.4, 163.8), (50.6, 160.6), (50.6, 148.4), (47.4, 147.6)])]
# her Bofors: (feet off, frame, floor, rest, tub's radius)
QUAD = {'Stem': (0, -2.7, y(61.0), 0, 8.4), 'Bow_P': (40.6, 36.1, y(70.5), 1.45, 8.9), 'Bow_S': (-40.6, 36.1, y(70.5), -1.45, 8.9), 'Island_F': (-42.0, 81.5, y(85.7), -.35, 9.3), 'Island_A': (-42.0, 107.1, y(85.7), -2.8, 9.3), 'Stern': (0, 185.5, MAIN, pi, 8.8)}

SEATS = []
for sg, s_ in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a, _) in enumerate(FIVE): SEATS.append(('dp25', f'Five_{s_}{i+1}', sg*w*FT, G5+.02, Z(f), sg*a))
for k, (w, f, v, a, _) in QUAD.items(): SEATS.append(('aa4', f'Bofors_{k}', w*FT, v+PED+(.09 if k in ('Stem', 'Stern') else .07), Z(f), a))
for sg, s_ in ((1, 'P'), (-1, 'S')):
    n = 0
    for fs, w, _, _ in G20:
        for f in fs: SEATS.append(('aa1', f'Oerlikon_{s_}{n}', sg*w*FT, GAL+.03, Z(f), sg*(1.2 if f < 90 else 1.8))); n += 1
    SEATS.append(('aa1', f'Oerlikon_E{s_}', sg*15.5*FT, MAIN+.03, Z(184.0), sg*2.6))

SHEET = {'main': ['dp25'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'train': 2.4, 'aa': [
    ('aa4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her six quadruple Bofors: on her stem, at her stern, one on each bow, a pair before', 'and abaft her island.']),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Her Oerlikons, in the galleries along her flight deck and on her fantail.'])]}
FIT = dict(seed=4, dense=1.25, bridges=('Island', 'Bridge', 'Fire_Control'), no=())
_i = XI
VIEWS = {'bow': ((72, 34, 172), (0, 8, 68), 30), 'quarter': ((-84, 38, -184), (0, 8, -62), 30), 'bowp': ((-70, 30, 174), (0, 8, 68), 30), 'port': ((238, 36, 0), (0, 10, 0), 52), 'stbd': ((-238, 28, 0), (0, 10, 0), 52), 'top': ((0, 280, 0), (0, 0, .01), 46),
         'island': ((-50, 38, 44), (_i, 24, -5), 38), 'islandp': ((22, 32, 40), (_i, 25, -4), 38), 'islanda': ((18, 32, -54), (_i, 24, -8), 38), 'top2': ((4, 50, 26), (_i, 32, -5), 30), 'nav': ((2, 29, 26), (_i, 24, 1), 34),
         'fcsl': ((22, 15, 142), (0, 11, 104), 42), 'fwd5': ((44, 18, 96), (11, 13, 72), 40), 'mid': ((54, 14, -30), (12, 12, -56), 46), 'mids': ((-52, 14, 40), (-12, 12, 12), 46), 'stern': ((36, 16, -154), (0, 10, -108), 42), 'under': ((38, -16, -134), (0, -3, -88), 34), 'side1': ((52, 14, 60), (12, 12, 30), 46), 'side2': ((52, 13, 4), (12, 11, -22), 46), 'fwd5s': ((-42, 17, 96), (-11, 13, 72), 40)}


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); on_side(out); flight_deck(out); forecastle(out); forehouse(out); hangar(out); stacks(out); boats(out); poop(out); guns5(out); walks(out); fantail(out)
    island(out); bridge(out); control(out); tripod(out); rigging(out)
    return out, stand(out, SEATS, KINDS)


def skin(p, sg, lo, hi, mat='grey', n=1, th=.05):
    """Plating stretched between a foot and a head line, both (x to her side, y, z) running aft: its outside, and its back."""
    m = len(lo); V, F = [], []
    for d in (0, th):
        o = len(V); V += [(sg*(lerp(a[0], b[0], k/n)-d), lerp(a[1], b[1], k/n), lerp(a[2], b[2], k/n)) for k in range(n+1) for a, b in zip(lo, hi)]
        for k in range(n):
            for i in range(m-1): q = (o+k*m+i, o+k*m+i+1, o+(k+1)*m+i+1, o+(k+1)*m+i); F.append(q[::-1] if (sg > 0) == (not d) else q)
    p.add(V, F, mat)


def wall_at(sg, f, v, X):
    """A place on a wall that slants fore and aft and leans: `X(f, v)` its half-breadth in metres; its outside is +z."""
    dz = (X(f+.4, v)-X(f-.4, v))/(.8*1.2192); dy = (X(f, v+.3)-X(f, v-.3))/.6; n = Vector((sg*1.0, -dy, dz)).normalized(); a = Vector((0, 1, 0)).cross(n).normalized(); b = n.cross(a); M = Matrix.Identity(4)
    for i in range(3): M[i][0], M[i][1], M[i][2] = a[i], b[i], n[i]
    return T(sg*X(f, v), v, Z(f)) @ M


def wport(p, M, r=.18):
    with p.at(M): p.port(0, 0, 0, 'z+', r)


def lines1(p, sg, f0, f1, v, w, step=1.8, **k):
    """Lifelines along one side of her, frames f0 to f1; `w(f)` where they stand, metres."""
    n = max(1, round(abs(Z(f0)-Z(f1))/4)); fs = [lerp(f0, f1, i/n) for i in range(n+1)]; stanchions(p, [(sg*(w(f)-.12), v(f) if callable(v) else v, Z(f)) for f in fs], every=step, **k)


def bigraft(p, sg, x, v, f, n=4, lean=.42):
    """One of her nests of big floats, stood on edge against a wall on their skids, leaning in to it."""
    p.push(T(sg*x, v, Z(f)) @ RY(sg*pi/2))
    carley(p, 0, 1.36, 1.05, RY(pi/2) @ RZ(pi/2-lean), 2.5, 4.1, .235, nest=1)
    for k in range(1, n): carley(p, 0, 1.36-.13*k, 1.05-.31*k*1.0+.0, RY(pi/2) @ RZ(pi/2-lean), 2.5-.34*k*(k < n-1)-.5*(k == n-1), 4.1-.34*k, .2, nest=1) if k < 3 else None
    for q in (-1.15, 1.15): p.beam((q, .03, -.25), (q, .1, 1.75), .1, .1, 'grey'); p.beam((q, .1, 1.62), (q, 1.0, 1.5), .08, .08, 'grey'); p.beam((q, .05, -.15), (q, 2.2, -.1), .08, .1, 'grey'); p.tube([(q*.72, .25, 1.72), (q*.72, 2.55, .82), (q*.72, 2.62, .2)], .03, 5, 'canvas', sq=(.1, .02))
    p.pop()


# ---- below her waterline ----------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    bilge_keel(K, L, Z(126), Z(60), y=lambda z: y(4.6+4.6*abs((z-Z(92))/(Z(60)-Z(92)))**2.2), d=.75)
    K_.screws(K, [(10.7, 155.5, 10.6, 11.8, 173.2, 8.5, [(171.6, 7.6, 14.6), (164.7, 6.4, 15.6)], 5.0)])
    # her one rudder abaft them, hung on a horn under her counter
    rudder(K, [(y(.1), Z(175.1)), (y(5), Z(174.9)), (y(9.6), Z(174.9))], [(y(.1), Z(180.6)), (y(5.5), Z(181.3)), (y(9.6), Z(181.6))], .7)
    rudder(K, [(y(9.6), Z(177.3)), (y(16.2), Z(177.3))], [(y(9.6), Z(181.6)), (y(18.0), Z(181.4))], .66)
    K.side([(Z(175.0), y(16.0)), (Z(175.1), y(9.85)), (Z(177.25), y(9.85)), (Z(177.25), y(17.4))], .56, 0, mat='hull', c=.08)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); F.tube([(0, y(h), Z(L.stem(h))+.02) for h in (1.6, 3, 8, 14, 20, 26, 31, 34, 38, 42, 46, 50.6, 56, 61.1)], .07, 8, 'hull')
    for sg in (1, -1):
        rim = lambda f0, f1, n: F.tube([(sg*(L.edge(z)+.012), L.sheer_at(z)+.012, z) for z in [lerp(Z(f0), Z(f1), i/n) for i in range(n+1)]], .06, 6, 'grey')
        rim(49.8, -5.0, 40); rim(185.6, 50.3, 90)
        for f in (4.2, 5.4, 7.0, 8.6, 10.2, 12.0, 14.0, 16.2, 18.0, 20.2, 22.0, 24.0, 26.0, 28.0, 30.0, 31.6, 33.4, 34.8, 37.0, 38.6, 40.6, 42.8, 45.2, 47.6): side_port(F, L, sg, Z(f), y(55.8))
        for f in (6.4, 9.0, 13, 17, 21, 25.4, 29, 33, 37.4, 41.6, 45.0, 49.0, 52.6, 56, 59.8, 63.6, 66.8, 69.0, 72.4, 76, 80.2, 84.6, 87.6, 91.4, 95, 99.2, 103, 107.6, 112, 116.4, 121, 125, 129.6, 134, 138.4, 142.8, 145.6, 150, 153.6, 157.4, 161.4, 165.6, 168.2, 172, 176, 179.8, 180.6, 182.2): side_port(F, L, sg, Z(f), y(47.2))
        for f in (150.4, 152.8, 155.2, 157.8, 160.2, 163, 165.8, 168.6, 171.4, 174, 176.6, 179): side_port(F, L, sg, Z(f), y(38.4))
        for f, h0 in ((2.6, 23.5), (43.2, 23), (68.9, 23), (111.6, 23), (124.4, 23), (135.8, 23), (144.4, 23), (157.4, 23), (181.4, 25)):       # the abandon-ship ladders down her side
            z = Z(f); v = y(h0); h1 = L.sheer_at(z)-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.22), (sg*(x+.11), v, z-.22), (sg*(x+.11), v, z+.22), (sg*(x-.02), v, z+.22)], .017, 4, 'rail'); v += .36
        for f in (40.6, 56.6, 73.6, 93.0, 108.6, 127.6, 146.8, 160.6): x = L.half(Z(f), y(30.4)); F.box(.16, .26, .5, sg*(x+.03), y(30.4), Z(f), .04, 'grey'); F.cube(.06, .13, .15, sg*(x+.1), y(30.4), Z(f)-.1, 'dark')           # her mooring staples
        for f in range(53, 178, 9): z = Z(f); F.tube([(sg*(L.half(z, y(50.2))-.05), y(50.2), z), (sg*(L.half(z, y(49.9))+.1), y(49.8), z), (sg*(L.half(z, y(45.8))+.09), y(45.8), z)], .06, 6, 'grey')
        for f0, f1, h0, h1 in ((119.8, 134.4, 41.6, 50.4), (147.6, 162.8, 41.6, 50.0)):                   # her boat booms, triced up along her side
            q_ = [(sg*(L.half(lerp(Z(f0), Z(f1), i/8), y(lerp(h0, h1, i/8)))+.24), y(lerp(h0, h1, i/8)), lerp(Z(f0), Z(f1), i/8)) for i in range(9)]; F.tube(q_, .15, 10, 'wood'); [F.cube(.44, .12, .16, q_[k][0]-sg*.12, q_[k][1]-.17, q_[k][2], 'grey') for k in (1, 4, 7)]; F.box(.5, .5, .3, q_[8][0]-sg*.1, q_[8][1], q_[8][2], .05, 'grey'); F.box(.4, .34, .3, q_[0][0]-sg*.08, q_[0][1], q_[0][2], .04, 'grey')
        # her accommodation ladder, triced up under her main deck
        z0, z1 = Z(78.8), Z(87.0); xx = lambda z: sg*(L.half(z, y(49))+.42); F.stairs((xx(z0), y(48.7), z0), (xx(z1), y(49.3), z1), .8); [F.beam((sg*(L.half(e, y(48.6))-.1), y(48.6), e), (xx(e)+sg*.4, y(48.6), e), .08, .1, 'grey') for e in (lerp(z0, z1, .1), lerp(z0, z1, .5), lerp(z0, z1, .9))]
        for h, f0, f1, n in ((57.6, 2, 49.6, 20), (49.4, 50.6, 181, 44)): F.tube([(sg*(L.half(z, y(h))+.045), y(h), z) for z in [lerp(Z(f0), Z(f1), i/n) for i in range(n+1)]], .05, 5, 'grey')          # her degaussing cable
        # her sidelights and the lead's little platform folded up
        z = Z(82.0); x = L.half(z, y(50)); F.box(.12, .9, 1.5, sg*(x+.07), y(48.6), z-4.4, .03, 'grey'); [F.beam((sg*(x+.14), y(47.3), z-4.4+e), (sg*(x+.14), y(49.9), z-4.4+e), .05, .06, 'grey') for e in (-.6, 0, .6)]


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), its edges, what it stands on ------------------
KNEES = tuple(f for f, _ in E_)
JOINTS = (40.7, 61.3, 89.3, 148.9)
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); F = P('Deck_Edges'); out.append(F); G = P('Deck_Girders'); out.append(G)
    def plate(p, v, mat, inset, wells, f0, f1, upw):
        fs = {f0, f1, *[f for f in KNEES]}
        for _, _, a, b in wells: fs |= {a, b}
        fs |= {f0+(f1-f0)*i/44 for i in range(1, 44)}; fs = sorted(f for f in fs if f0 <= f <= f1)
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((q for q in wells if q[2] < c < q[3]), None); ea, eb = E(a+1e-4)-inset, E(b-1e-4)-inset
            for lo, hi in (((-1, 1),) if not hole else ((-1, 'a'), ('b', 1))):
                X = lambda k, e: k*e if k in (-1, 1) else hole[0]-hole[1] if k == 'a' else hole[0]+hole[1]
                V = [(X(lo, ea)*FT, v, Z(a)), (X(hi, ea)*FT, v, Z(a)), (X(hi, eb)*FT, v, Z(b)), (X(lo, eb)*FT, v, Z(b))]
                if V[1][0]-V[0][0] < .02: continue
                p.add(V, [(0, 1, 2, 3)[::-1] if upw else (0, 1, 2, 3)], mat)
    wl = [(m, h+.8, a-.2, b+.2) for m, h, a, b in LIFTS]
    plate(D_, FD, 'deck', 0, LIFTS, F0, F1, True); plate(G, UND, 'dark', .3, wl, F0, F1, False)
    for sg in (1, -1):
        fs = sorted({F0, F1, *[f for f in KNEES if F0 < f < F1], *[k*6.0 for k in range(1, 31)]}); o = [(sg*E(f)*FT, Z(f)) for f in fs]; o = o[::-1] if sg > 0 else o; F.wall(o, UND-.12, FD-.004, .06, 'grey'); F.tube([(x+sg*.05, FD-.09, z) for x, z in o], .075, 6, 'grey'); F.tube([(x+sg*.03, UND-.08, z) for x, z in o], .05, 5, 'grey')
        f = 3.0
        while f < 180:                                                         # scuppers, the deck-edge lamps' boxes, the arresting gear's sheaves under their hoods
            if not any(a-.4 < q < b+.4 for a, b in NOTCH for q in (f, f+1.4)) and not (sg < 0 and 88 < f < 105): x = sg*E(f)*FT; F.cube(.08, .14, .4, x+sg*.03, FD-.3, Z(f), 'dark'); F.box(.12, .12, .22, x+sg*.1, FD-.2, Z(f+1.4), .02, 'grey')
            f += 2.9
        for f in (6, 11.6, 17.0, 22.4, 28.0, 33.4, 42.6, 48.4, 54.2, 60.0, 108.4, 114.0, 119.6, 125.4, 135.8, 142.4, 150.6, 156.0, 161.6, 167.0, 173.0, 178.6): x = sg*E(f)*FT; F.lathe([(.55, 0), (.55, .16), (.3, .2), (0, .2)], x+sg*.1, UND-.3, Z(f), 'y', 16, 'grey')
        # the cut-outs her funnels rise through: their coamings, the plates that close them when they are down, hinged up along the inner edge
        for a, b in NOTCH:
            x = sg*32.6*FT; za, zb = Z(a), Z(b); F.wall([(x, zb), (x, za)] if sg > 0 else [(x, za), (x, zb)], UND-.5, FD, .06, 'grey'); q = lambda t: (x-sg*.02+sg*.35*t, FD+.02+1.55*t)
            V = [(q(t)[0]-sg*s, q(t)[1], z) for s in (0, .07) for t in (0, 1) for z in (za-.08, zb+.08)]; F.add(V, [(0, 1, 3, 2), (6, 7, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)] if sg > 0 else [(2, 3, 1, 0), (4, 5, 7, 6), (6, 7, 3, 2), (4, 6, 2, 0), (3, 7, 5, 1)], 'grey')
            for k in range(6): z = lerp(za-.3, zb+.3, k/5); F.beam((q(.05)[0]+sg*.05, q(.05)[1], z), (q(.96)[0]+sg*.05, q(.96)[1], z), .06, .1, 'grey'); F.cyl(.05, .26, x+sg*.02, FD+.03, z, 'z', 8, .01, 'dark')
            [F.beam((q(t)[0]+sg*.05, q(t)[1], za-.1), (q(t)[0]+sg*.05, q(t)[1], zb+.1), .08, .06, 'grey') for t in (.04, .5, .97)]
    # her ends rolled down across her whole breadth
    n = 9
    def roll(f, f2, drop, w, w2):
        R = []
        for i in range(n+1): t = pi/2*i/n; k = math.sin(t); R.append((lerp(w, w2, k), FD-drop*FT*(1-math.cos(t)), lerp(Z(f), Z(f2), k)))
        e = R[-1]; q = R+[(e[0], e[1]-.22, e[2]), (w2, UND-drop*FT*.55, lerp(Z(f), Z(f2), .5)), (w, UND-.14, Z(f))]; V = [v for a, h, z in q for v in ((-a*FT, h, z), (a*FT, h, z))]; m = len(q); fwd = f2 < f; FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(m-1)]
        F.add(V, FF if fwd else [a[::-1] for a in FF], 'grey')
        for s in (0, 1): c = tuple(2*i+s for i in range(m)); F.add(V, [c if (s == 0) == fwd else c[::-1]], 'grey')
        F.tube([(-w2*FT, e[1]-.12, e[2]), (w2*FT, e[1]-.12, e[2])], .07, 6, 'grey')
        for i in range(1, 16): F.cube(.1, .1, .1, lerp(-w2, w2, i/16)*FT, e[1]-.12, e[2]+(.06 if fwd else -.06), 'dark')
        for i in range(0, 13): x = lerp(-w2+.4, w2-.4, i/12)*FT; F.side([(Z(f), UND-.1), (lerp(Z(f), Z(f2), .5), UND-drop*FT*.55), (Z(f2)+(.05 if not fwd else -.05), e[1]-.2), (Z(f), e[1]-.2)], .06, x, mat='grey')
    roll(F0, .9, 4.2, 32.92, 32.8); roll(F1, 182.75, 7.4, 37.72, 37.6)
    # aft her deck's sides are plated down as deep as that, back to her crew's house, a big round hole in each cheek
    for sg in (1, -1):
        x = sg*37.7*FT; q = [(Z(179.0), UND), (Z(F1), UND), (Z(182.2), UND-.7), (Z(182.7), y(69.9)), (Z(179.0), y(69.9))]; F.side(q if sg > 0 else q, .06, x-sg*.03, mat='grey'); c = [(x+sg*.012, y(72.9)+.52*math.sin(t), Z(181.2)+.52*math.cos(t)) for t in [2*pi*k/28 for k in range(28)]]; F.add(c, [tuple(range(28)) if sg < 0 else tuple(range(28))[::-1]], 'black'); F.tube(c, .05, 6, 'grey', closed=True)
    # the bents and lattice girders she stands on, where one sees under her
    def bent(f, d, half):
        z = Z(f); a = (half-.4)*FT; G.slab(-a, a, UND-d, UND, z-.05, z+.05, 'grey'); G.slab(-a, a, UND-d-.05, UND-d, z-.2, z+.2, 'grey')
        for i in range(1, 14): x = lerp(-a, a, i/14); G.beam((x, UND-d, z), (x, UND-.02, z), .05, .32, 'grey')
    for f in (2.6, 4.3, 6.4, 8.4, 10.4, 12.4): bent(f, 1.15, 32.9)
    for f in (179.6, 180.8): bent(f, 1.15, 37.7)
    for x in (-25, -12.5, 0, 12.5, 25):
        for f0, f1 in ((2.0, 14.6), (179.0, 181.2)): G.slab(x*FT-.05, x*FT+.05, UND-.9, UND, Z(f1), Z(f0), 'grey'); G.slab(x*FT-.16, x*FT+.16, UND-.95, UND-.9, Z(f1), Z(f0), 'grey')
    for f in JOINTS:                                                                                     # her expansion joints: the covers over them at her edges
        for sg in (1, -1): x = sg*(43 if f > 40 else 33)*FT; F.box(.2, .5, .5, x+sg*.06, FD-.3, Z(f), .03, 'grey'); [F.box(.12, .3, .16, x+sg*.12, FD-.34, Z(f)+e, .02, 'dark') for e in (-.42, .42)]
    for sg in (1, -1):                                                                                   # girders out from her walls to her deck's edge
        for i, (a, b) in enumerate(BAYS):
            n_ = max(2, round((b-a)/2.6))
            for k in range(n_+1):
                f = lerp(a+.3, b-.3, k/n_); w = W(sg, (a+b)/2); e = E(f)
                if e > w+1 and not (sg < 0 and 89 < f < 105): G.front([(sg*(w-.2)*FT, UND), (sg*(e-.3)*FT, UND), (sg*(e-.3)*FT, UND-.35), (sg*(w-.2)*FT, UND-.75)], .07, Z(f), mat='grey')


# ---- her forecastle, under the fore end of her flight deck ----------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(1.4), y(55.4), 1.25); R = lambda x, f: L.deck(x, Z(f)) if hasattr(L, 'deck') else FCS(f)
    v = FCS
    for sg in (1, -1):
        h, w = (sg*2.2, Z(3.6)), (sg*2.35, Z(9.4)); n = 14; F.cable([(lerp(h[0], w[0], i/n), v(lerp(3.6, 9.4, i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*2.35, v(10)+.5, Z(10.1))], .085); F.lathe([(.55, 0), (.55, .16), (.38, .28), (.25, .28), (.25, .02), (0, .02)], h[0], v(3.4), h[1]+.2, 'y', 22, 'grey')
        x, z = sg*2.35, Z(10.7); F.lathe([(a, b) for a, b in ((.95, -.03), (.95, .07), (.76, .12), (.62, .22), (.46, .34), (.42, .7), (.48, .96), (.68, 1.1), (.68, 1.22), (.55, 1.32), (0, 1.34))], x, v(10.7), z, 'y', 32, 'grey'); [F.beam((x+.45*math.cos(a), v(10.7)+.32, z+.45*math.sin(a)), (x+.5*math.cos(a), v(10.7)+.95, z+.5*math.sin(a)), .07, .07, 'grey') for a in [2*pi*i/8 for i in range(8)]]
        x, z = sg*3.75, Z(10.6); F.lathe([(.62, -.03), (.62, .1), (.42, .2), (.3, .5), (.32, .9), (.46, 1.04), (.46, 1.14), (0, 1.16)], x, v(10.6), z, 'y', 26, 'grey')               # her capstans
        for f in (5.6, 7.6): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .34, .95, xx, v(f)+.17, z, .04, 'grey'); F.beam((xx, v(f)+.3, z), (xx, v(f)+.62, z-.38), .08, .08, 'dark')
        for f, w_ in ((4.3, 9.7), (11.0, 21.4)): x = sg*w_*FT; r = .3 if f < 5 else .2; F.tube([(x, v(f)-.05, Z(f)), (x, UND-1.1, Z(f))], r, 18, 'grey'); F.lathe([(r+.18, 0), (r+.18, .05), (r, .3)], x, v(f)-.02, Z(f), 'y', 18, 'grey'); [F.front([(x+e*r*.6, UND-1.1), (x+e*1.2, UND-1.1), (x+e*r*.6, UND-2.3)][::int(e)], .08, Z(f), mat='grey') for e in (1, -1)]
        F.tube([(sg*9.7*FT, v(4.3)+1.4, Z(4.2)), (sg*9.7*FT, UND-1.0, Z(2.3))], .12, 10, 'grey')                    # the raking strut to her deck's lip
        mushroom(F, sg*4.8, v(7), Z(7.0), .38, 1.0); mushroom(F, sg*6.8, v(12), Z(12.2), .42, 1.1); hosereel(F, sg*7.6, v(12.6), Z(12.6), 0, .44, .7)
        for f in (-1.2, 2.6, 6.8, 11.6, 16.2, 20.2): x = up(sg, f); chock(F, sg*(x-.24), v(f), Z(f), sg*(math.atan2(up(sg, f+.4)-up(sg, f-.4), .98)), 1.1, .44)
        for f in (.6, 9.0, 14.4): bitt(F, sg*(up(sg, f)-1.4), v(f), Z(f), sg*(math.atan2(up(sg, f+.4)-up(sg, f-.4), .98)), .18, .64, .92)
        lines1(F, sg, 21.0, .4, v, lambda f: up(sg, f))
        hosereel(F, sg*(up(sg, 7)-1.1), v(7), Z(6.4), sg*pi/2, .4, .55)
    hatch(F, 0, v(3), Z(5.0), .95, 1.25); hatch(F, 0, v(6), Z(7.6), .95, 1.25); F.cyl(.42, 1.3, 1.2, v(6)+.62, Z(6.2), 'x', 20, .03, 'grey'); [F.cube(.06, .7, .5, 1.2+e, v(6)+.35, Z(6.2), 'grey') for e in (-.75, .75)]
    # the quadruple Bofors on her stem in its round tub, its director abaft it, her jackstaff
    w_, f, vv, _, r = QUAD['Stem']; deck_quad(F, 0, Z(f), vv, r*FT, (0, 1.0), y(60.2), n=9, h=1.28)
    x, z = 0, Z(.5); F.lathe([(.62, -.05), (.62, .06), (.4, .12), (.4, 1.9), (.95, 2.2)], x, v(.5), z, 'y', 24, 'grey'); tub(F, x, v(.5)+2.3, z, 1.1, 1.1, n=30, floor=.1); mk51(F, x, v(.5)+2.32, z, 0); F.rungs(0, v(.5)+.2, v(.5)+3.2, z-.4, 'z-', .4, .33, .5)
    a = Z(-5.0); F.tube([(0, v(-5), a), (0, v(-5)+4.6, a+.1)], .05, 8, 'grey'); F.rod((0, v(-5)+2.4, a+.05), (0, v(-4.6), a-.4), .03, 5, 'grey')
    # her secondary conning station between the capstans; the catapult room's box abaft it, spare gear along its face
    o = [(6.2, 14.7), (6.2, 13.0), (4.4, 11.6), (3.0, 11.3)]; q = [(x*FT, Z(f)) for x, f in o]; q = q+[(-x, z) for x, z in q[::-1]]; F.prism(q, v(13)-.05, y(68.6), 'grey'); [F.tube([(x*1.003, h, z) for x, z in q], .035, 5, 'grey') for h in (v(13)+.05, y(68.5))]; glazed(F, q[3], q[4], y(66.4), .5, .42); [glazed(F, q[i], q[i+1], y(66.4), .5, .42) for i in (1, 2, 5, 6) if i < 7]
    [F.door(sg*6.2*FT, v(13.8)+.18, Z(13.9), 'x+' if sg > 0 else 'x-', .7, 1.6) for sg in (1, -1)]; [F.cyl(.36, 1.1, x*FT, v(14.4)+1.5, Z(14.5)+.42, 'x', 20, .03, 'canvas') for x in (-9.4, 9.4)]; [F.cube(.07, 1.7, .5, x*FT+e, v(14.4)+.85, Z(14.5)+.42, 'grey') for x in (-9.4, 9.4) for e in (-.6, .6)]


def glazed(B, a, b, v, w, h):
    """Windows evenly along one wall from a to b (wound with its outside to the right of the way)."""
    l = math.dist(a, b); n = max(1, round(l/(w+.2))); r = math.atan2(b[1]-a[1], -(b[0]-a[0])); w = min(w, l/n-.16)
    for i in range(n): t = (i+.5)/n; B.push(T(lerp(a[0], b[0], t), v, lerp(a[1], b[1], t)) @ RY(r)); B.window(0, 0, 0, 'z+', w, h); B.tube([(-w/2-.05, h/2+.12, .16), (w/2+.05, h/2+.12, .16)], .03, 5, 'grey'); B.pop()


# ---- the houses forward: the catapult's, the officers' rooms out to her side under her forward guns, the squadrons' offices abaft them ------------
def forehouse(out):
    A = P('Fore_House'); out.append(A); v = FCS
    def house_(half, v0, v1, th=.05): q = [(w*FT, Z(f)) for w, f in half]; A.prism(q+[(-x, z) for x, z in q[::-1]], v0, v1, 'grey', top=False, bottom=False)
    house_([(24.8, 18.0), (24.0, 14.6)], v(16)-.1, UND-.02); house_([(FW(21.6), 21.6), (25.2, 17.95)], G5-.1, UND-.02); house_([(FW(26), 26.0), (25.3, 21.6), (25.2, 17.95)], v(22)-.1, G5+.02)
    for x in (-19.5, -14.6, -9.4, 9.4, 14.6, 19.5): A.port(x*FT, y(70.2), Z(14.6), 'z+', .19); A.port(x*FT, y(64.4), Z(14.6), 'z+', .19) if abs(x) > 12 else None
    for x in (-17, -12, 12, 17): A.door(x*FT, v(14.6)+.18, Z(14.6), 'z+', .74, 1.65)
    [A.tube([(-24*FT, h, Z(14.6)+.02), (24*FT, h, Z(14.6)+.02)], .04, 5, 'grey') for h in (v(14.6)+.05, y(67.6))]; [A.beam((x*FT, v(14.6), Z(14.6)+.06), (x*FT, UND, Z(14.6)+.06), .1, .14, 'grey') for x in (-22, -16.8, -7.4, 7.4, 16.8, 22)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for h in (y(63.4), y(71.2)): [A.port(sg*24.6*FT+sg*.03, h, Z(f), X, .19) for f in (15.4, 16.8)]
        [A.port(sg*25.25*FT, y(71.4), Z(f), X, .19) for f in (18.8, 20.2)]; A.door(sg*25.3*FT, v(20)+.18, Z(19.2), X, .74, 1.65); A.port(sg*25.3*FT, y(64.4), Z(20.6), X, .19); A.port(sg*25.3*FT, y(64.4), Z(23.4), X, .19)
        us.paravane(A, sg*(25.3*FT+.8), v(17)+.1, Z(17.6), 0); A.stairs((sg*28.4*FT, v(19), Z(18.6)), (sg*28.8*FT, G5+.02, Z(21.8)), .7); hosereel(A, sg*(25.3*FT+.42), v(24), Z(24.6), sg*pi/2, .4, .55)
        [A.locker(sg*(25.3*FT+.32), v(f), Z(f), 1.3, .95, .55, sg*pi/2, 'grey') for f in (22.6, 23.8)]
        # her side carried up from her forecastle to her gun platform, frames 26 to 40, the bulkheads at its ends
        fs = [40, 38, 36, 34, 32, 30, 28, 26]; hw = lambda f, u: lerp(up(sg, f), up(sg, f)+.1, u); lo = [(hw(f, 0)-.01, v(f)-.03, Z(f)) for f in fs[::-1]]; hi = [(hw(f, 1), G5-.02, Z(f)) for f in fs[::-1]]; skin(A, sg, lo, hi); A.tube([(sg*(a+.015), b+.05, c) for a, b, c in lo], .045, 5, 'grey'); XP = lambda f, h: hw(f, (h-v(f))/(G5-v(f)))+.006
        for f in (27.0, 28.2, 30.0, 31.2, 32.6, 34.6, 36.0, 37.4, 38.8): A.push(wall_at(sg, f, y(64.6), XP)); A.port(0, 0, 0, 'z+', .19); A.pop()
        for f, fw in ((26.0, 1), (40.0, 0)): a, b = FW(f)*FT, hw(f, .5)-.02; q = [(sg*a, v(f)-.02), (sg*(b-.05), v(f)-.02), (sg*b, G5), (sg*a, G5)]; A.front(q if sg > 0 else q[::-1], .06, Z(f)+(-.03 if fw else .03), mat='grey'); z = Z(f)+(.004 if fw else -.004); D_ = 'z+' if fw else 'z-'; A.door(sg*lerp(a, b, .3), v(f)+.18, z, D_, .74, 1.65); A.port(sg*lerp(a, b, .7), y(65), z, D_, .19); A.port(sg*lerp(a, b, .84), y(65), z, D_, .19)
        # abaft it, frames 40 to 50, an open walk over her side: the offices' wall, the float in its rack, its rail, the ladder down to her main deck
        q = side([(FW(f)*FT, Z(f)) for f in (50.2, 45, 40)], sg); A.wall(q, v(45)-.02, UND-.02, .05); [A.tube([(x+sg*.012, h, z) for x, z in q], .04, 5, 'grey') for h in (v(45)+.05, y(69))]; [wport(A, wall_at(sg, f, h, lambda f_, _: FW(f_)*FT+.006), .18) for h in (y(64.6), y(71.6)) for f in (41.2, 42.4, 48.6)]; A.push(wall_at(sg, 49.6, v(49)+.18, lambda f_, _: FW(f_)*FT+.006)); A.door(0, 0, 0, 'z+', .74, 1.65); A.pop()
        bigraft(A, sg, FW(45.4)*FT+.35, v(45), 45.4); lines1(A, sg, 49.8, 40.3, v, lambda f: up(sg, f)); bitt(A, sg*(up(sg, 48)-.7), v(48), Z(48.0), 0, .18, .64, .92); chock(A, sg*(up(sg, 46)-.24), v(46), Z(42.2), 0, 1.1, .44)
        # the break of her side at frame 50: its bulkhead down to her main deck, the curve of her plating
        a, b = FW(50.2)*FT, edge(sg, 50.1)-.03; c = up(sg, 49.8)-.02; q = [(sg*(W(sg, 51)*FT-.4), MAIN), (sg*b, MAIN), (sg*c, v(49.8)-.02), (sg*(a-.1), v(49.8)-.02)]; A.front(q if sg > 0 else q[::-1], .06, Z(50.05), mat='grey')
        fw_ = [50.02, 50.3, 50.7, 51.2, 51.8, 52.5, 53.3, 54.1]; hw_ = lambda f: lerp(59.2, 51.1, math.sin(pi/2*min(1, (f-50.02)/4.08))**.8); xb = lambda f, h: lerp(edge(sg, f), up(sg, 49.8), (h-51)/8.2*max(0, 1-(f-50)/9)); skin(A, sg, [(edge(sg, max(f, 50.3))-.02, MAIN, Z(f)) for f in fw_], [(xb(f, hw_(f))-.02, y(hw_(f)), Z(f)) for f in fw_], n=5); A.tube([(sg*(xb(f, hw_(f))-.02), y(hw_(f)), Z(f)) for f in fw_], .05, 5, 'grey')
        A.stairs((sg*(b-1.3), MAIN, Z(53.6)), (sg*(b-1.1), v(49.9), Z(50.1)), .7); A.door(sg*(a+.9), MAIN+.18, Z(50.05)-.04, 'z-', .74, 1.65)


# ---- her hangar, open at its sides: the walls, the big roller curtains, the trunks at each bulkhead -----------------------------------------------
def curtain(p, sg, f0, f1, x, h0=51.4, h1=70.6, up=0.0):
    """A bay of her steel roller curtains between its posts: the frame, the leaves with their ribs, the mullions that ship between them; `up`, how far it is raised."""
    m = (Z(f0)+Z(f1))/2; w = (f1-f0)*1.2192; H = y(h1)-y(h0)
    with p.at(T(sg*x, (y(h0)+y(h1))/2, m) @ RY(sg*pi/2)):
        p.cube(w, H, .02, 0, 0, .012, 'black' if up else 'grey'); s0 = lerp(-H/2, H/2, up); n = max(3, round((H/2-s0)/.21)); dh = (H/2-s0)/n
        for i in range(n): p.cube(w-.06, dh*.78, .05, 0, lerp(s0, H/2, (i+.5)/n), .04, 'grey')
        if up: p.cube(w-.1, .16, .1, 0, s0, .06, 'grey'); p.tube([(q, s0, .1) for q in (-w/2+.1, w/2-.1)], .04, 5, 'grey')
        for q in (-1, 1): p.cube(.2, H+.3, .16, q*(w/2+.02), 0, .08, 'grey')
        p.cube(w+.4, .34, .3, 0, H/2+.12, .14, 'grey'); p.cube(w+.3, .1, .14, 0, -H/2-.02, .07, 'grey'); k = max(1, round(w/3.1))
        for i in range(1, k): p.cube(.24, H, .14, lerp(-w/2, w/2, i/k), 0, .1, 'grey'); p.cube(.08, H, .1, lerp(-w/2, w/2, i/k), 0, .2, 'grey')
        for v in (-H/2+.42, -H/2+.78, -H/2+1.14): p.tube([(-w/2, v, .3), (w/2, v, .3)], .014, 4, 'rail')
        r = max(2, round(w/1.9))
        for i in range(r+1): p.rod((lerp(-w/2+.05, w/2-.05, i/r), -H/2, .3), (lerp(-w/2+.05, w/2-.05, i/r), -H/2+1.14, .3), .02, 4, 'rail')


CURT = {1: [(51.4, 61.0, 0), (64.0, 75.6, 0), (78.6, 88.4, .55), (91.6, 102.6, 0), (106.4, 112.4, .8), (113.2, 119.4, .8), (149.8, 162.6, 0)],
        -1: [(51.4, 61.0, .45), (64.0, 75.6, 0), (78.6, 88.4, 0), (106.4, 112.4, .8), (113.2, 119.4, .8), (149.8, 162.6, .4)]}
TRUNKS = [(62.0, .55), (77.0, .7), (90.0, .55), (104.4, .7), (121.0, .5), (128.0, .3), (148.0, .3)]


def hangar(out):
    A = P('Hangar_Walls'); out.append(A); B = P('Hangar_Fittings'); out.append(B)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for i, (a, b) in enumerate(BAYS):
            w = (WP if sg > 0 else WS)[i]*FT; q = side([(w, Z(b)), (w, Z(a))], sg); A.wall(q, MAIN-.02, UND-.02, .06); [A.tube([(x+sg*.012, v, z) for x, z in q], .04, 5, 'grey') for v in (MAIN+.06, y(71.8))]
            if i:                                                                                  # across, where one bay stands out farther than the next
                w0 = (WP if sg > 0 else WS)[i-1]*FT; lo, hi_ = sorted((w0, w)); A.slab(*sorted((sg*lo, sg*hi_)), MAIN, UND-.02, Z(a)-.03, Z(a)+.03, 'grey') if hi_-lo > .02 else None
        for f0, f1, u in CURT[sg]: curtain(A, sg, f0, f1, W(sg, (f0+f1)/2)*FT, up=u)
        # the trunks for her vents and hoists at her main bulkheads, out to her side, spread at their heads to carry her gallery
        for f, d in TRUNKS:
            if sg < 0 and f in (90.0, 104.4): continue
            w = min(W(sg, f-.2), W(sg, f+.2)); o = 42.6 if f < 125 else 42.9; za, zb = Z(f)-d*1.2192, Z(f)+d*1.2192; a, c = sorted((sg*(w-.3)*FT, sg*(38.6 if f in (62.0, 90.0, 77.0, 104.4) else 39.6 if f == 121.0 else 42.6)*FT)); A.slab(a, c, MAIN, UND-.1, za, zb, 'grey'); e = c if sg > 0 else a
            for z in (za+.05, (za+zb)/2, zb-.05): A.front([(e-sg*.05, UND-.1), (e+sg*(43.0*FT-abs(e)), UND-.1), (e+sg*(47.2*FT-abs(e)), GAL-.12), (e+sg*(47.2*FT-abs(e)), GAL-.3), (e-sg*.05, y(63.4))][::sg], .07, z, mat='grey')
            for v in (MAIN+.06, y(57.6), y(64.2)): A.tube([(e+sg*.02, v, za-.02), (e+sg*.02, v, zb+.02)], .035, 5, 'grey')
            B.rungs(e, MAIN+.3, y(64), (za+zb)/2, X, .4, .33, .1) if f in (62.0, 104.4) else B.door(e, MAIN+.2, (za+zb)/2, X, .6, 1.55); [B.lathe([(.32, 0), (.32, .05), (.22, .09), (0, .09)], e, y(h), (za+zb)/2, X[0], 20, 'dark') for h in ((60.4, 66.6) if sg > 0 else ())]
            for r, dz in ((.07, .18), (.05, .02)): B.tube([(e-sg*(.5+r), MAIN+.05, zb+r+.02+dz), (e-sg*(.5+r), GAL-.3, zb+r+.02+dz)], r, 8, 'grey')
        # what is left of the walls: scuttles, doors, stiffeners, pipes, extinguishers, hoses
        busy = [(a-.5, b+.5) for a, b, _ in CURT[sg]]+[(f-d-.35, f+d+.35) for f, d in TRUNKS]+([(89, 105.4)] if sg < 0 else [])+[(128, 148)]; clear = lambda f, r=.0: not any(a-r < f < b+r for a, b in busy); n = 0; f = 50.8
        while f < 163.8:
            if clear(f):
                x = W(sg, f)*FT; k = n % 5
                if k in (0, 3): B.port(sg*x+sg*.004, y(58.4), Z(f), X, .19); B.port(sg*x+sg*.004, y(66.2), Z(f), X, .17)
                elif k == 1: B.beam((sg*(x+.05), MAIN+.1, Z(f)), (sg*(x+.05), y(71.6), Z(f)), .1, .12, 'grey')
                elif k == 2 and clear(f, .3): B.door(sg*x, MAIN+.18, Z(f), X, .76, 1.7)
                else: B.locker(sg*(x+.28), MAIN, Z(f), 1.0, 1.05, .45, sg*pi/2, 'grey')
                n += 1
            f += .95
        for f in (63.1, 78.1, 91.1, 105.8, 122.2, 149.0) if sg > 0 else (63.1, 78.1, 105.8, 122.2, 149.0): hosereel(B, sg*(W(sg, f)*FT+.42), MAIN, Z(f), sg*pi/2, .38, .5)
        # her nests of floats, bitts, chocks, the rail along her main deck
        for f in ((54.0, 58.4, 85.7, 124.3, 162.0) if sg > 0 else (54.0, 58.4, 64.8, 73.0, 85.7, 124.3, 157.2, 161.4)): bigraft(B, sg, W(sg, f)*FT+(.42 if W(sg, f) < 37 else .3), MAIN, f)
        for f in (52.6, 80.4, 118.2, 152.0) if sg > 0 else (52.6, 69.0, 80.4, 118.2, 152.0): bitt(B, sg*(edge(sg, f)-.75), MAIN, Z(f), 0, .18, .64, .92)
        for f in (55.8, 82.6, 106.8, 116.2, 126.6, 155.0): chock(B, sg*(edge(sg, f)-.24), MAIN, Z(f), 0, 1.1, .44)
        for a, b in (((163.4, 54.4),) if sg > 0 else ((163.4, 104.0), (89.6, 54.4))): lines1(B, sg, a, b, MAIN, lambda f: edge(sg, f))
        # ladders from her main deck up through her gallery, the small stages they land on
        for f in (60.9, 79.0, 105.4, 122.4, 149.4) if sg > 0 else (60.9, 79.0, 122.4, 149.4): x = sg*42.0*FT; B.stairs((x, MAIN, Z(f+3.2)), (x, y(62.2), Z(f+.9)), .62); B.stairs((x, y(62.2), Z(f+.7)), (x, GAL, Z(f+3.0)), .62); B.slab(x-.5, x+.5, y(62.2)-.06, y(62.2), Z(f+.95), Z(f-.1), 'dark'); lines_on(B, [(x+sg*.46, Z(f+.9)), (x+sg*.46, Z(f-.05)), (x-sg*.46, Z(f-.05))], y(62.2), every=.9); [B.rod((x+e, y(62.2), Z(f)), (x+e, GAL-.05, Z(f)), .03, 5, 'grey') for e in (-.45, .45)]
        for f in (56.0, 69.8, 83.4, 97.0, 113.0, 126.0, 156.0):                                                  # lamps and the sprinkling main under her deck's girders
            if not (sg < 0 and f == 97.0): B.lathe([(.16, 0), (.16, .08), (.1, .14), (.1, .24)], sg*41*FT, UND-1.0, Z(f), 'y', 12, 'glass')
        for w_, h, r in ((40.0, 74.4, .07), (41.0, 74.6, .05)): [B.tube([(sg*w_*FT, y(h)-.35, Z(a)), (sg*w_*FT, y(h)-.35, Z(b))], r, 7, 'grey') for a, b in (((127.6, 51.0),) if sg > 0 else ((127.6, 104.8), (89.6, 51.0)))]


# ---- her uptakes and the six small funnels, hinged at their feet to fold down outboard ---------------------------------------------------------------
STACKS = (145.6, 139.0, 132.4)
def stacks(out):
    B = P('Uptakes'); out.append(B); S = P('Funnels'); out.append(S); wx = 39.1*FT; vh = y(67.8)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; wi = 33.4*FT
        for f in (128.4, 135.7, 142.3, 147.8): a, c = sorted((sg*wi, sg*42.6*FT)); B.slab(a, c, MAIN, UND-.3, Z(f)-.05, Z(f)+.05, 'grey'); [B.beam((sg*42.55*FT, MAIN, Z(f)+e), (sg*42.55*FT, UND-.3, Z(f)+e), .1, .12, 'grey') for e in (-.06, .06)]; B.front([(sg*42.6*FT, UND-.3), (sg*47.2*FT, GAL-.12), (sg*47.2*FT, GAL-.3), (sg*42.6*FT, y(66.6))][::sg], .07, Z(f), mat='grey')
        for f in STACKS:
            z = Z(f)
            # the uptake out of her side: a square trunk, its elbow, the round neck up to the hinge
            B.slab(*sorted((sg*(wi-.1), sg*(wi+.3))), y(54.4), y(66.4), z-1.3, z+1.3, 'grey'); B.slab(*sorted((sg*(wi-.1), sg*(wi+.62))), y(55.4), y(63.4), z-1.13, z+1.13, 'grey')
            R = 1.04; c0 = Vector((sg*(wi+.2), y(59.2), z)); path = [c0]+[Vector((sg*(wx-1.35+1.35*math.sin(t)), y(59.2)+1.35*(1-math.cos(t)), z)) for t in [pi/2*k/7 for k in range(1, 8)]]+[Vector((sg*wx, vh-.12, z))]; B.tube([tuple(p) for p in path], R, 26, 'grey')
            [B.lathe([(R+.07, -.05), (R+.07, .05), (R-.02, .05)], sg*wx, h, z, 'y', 28, 'grey') for h in (y(64.2), vh-.42, vh-.08)]; [B.beam((sg*(wx-.05+.85*e), y(54.8), z+q), (sg*(wx-.05+.85*e), MAIN, z+q), .1, .12, 'grey') for e in (-1, 1) for q in (-.75, .75)]; B.slab(*sorted((sg*(wx-1.1), sg*(wx+1.0))), y(54.6), y(55.0), z-.9, z+.9, 'grey')
            for q in (-1.02, 1.02): B.beam((sg*(wi+.1), y(61.8), z+q*1.15), (sg*(wx+.3), y(66.6), z+q*1.15), .09, .12, 'grey')
            # the hinge outboard, its lugs and pin, the gear that lowers it
            for q in (-.62, .62): B.side([(z+q-.0-.28, vh-.5), (z+q+.28, vh-.5), (z+q+.18, vh+.42), (z+q-.18, vh+.42)], .1, sg*(wx+1.14), mat='grey')
            B.cyl(.11, 1.9, sg*(wx+1.18), vh+.18, z, 'z', 14, .02, 'dark'); B.box(.62, .7, .8, sg*(wi+.72), MAIN+.36, z+1.5, .05, 'grey'); B.cyl(.2, .5, sg*(wi+.72), MAIN+.92, z+1.5, 'z', 16, .02, 'dark'); B.tube([(sg*(wi+.72), MAIN+1.0, z+1.5), (sg*(wx+.9), vh-.3, z+1.28)], .03, 5, 'rail')
            # the funnel: widening upward, banded, its cone of bars on top, its steam pipes, rungs
            H = y(92.7)-vh; r0, r1 = 3.4*FT, 4.4*FT; r = lambda t: lerp(r0, r1, t); x = sg*wx
            S.lathe([(r0+.09, .02), (r0+.09, .14), (r0, .16), (r1, H), (r1-.07, H), (r1-.09, H-1.2), (0, H-1.25)], x, vh, z, 'y', 44, 'grey'); S.lathe([(r1-.1, H-.9), (0, H-.9)], x, vh, z, 'y', 30, 'black')
            for t in (.18, .36, .54, .72, .88): S.lathe([(r(t)+.005, -.045), (r(t)+.055, -.03), (r(t)+.055, .03), (r(t)+.005, .045)], x, vh+H*t, z, 'y', 44, 'grey')
            S.lathe([(r1-.02, -.16), (r1+.07, -.12), (r1+.07, 0), (r1-.07, .03)], x, vh+H, z, 'y', 44, 'grey')
            tip = (x, vh+H+.52, z); [S.rod((x+(r1-.04)*math.cos(a), vh+H, z+(r1-.04)*math.sin(a)), tip, .024, 5, 'grey') for a in [2*pi*k/12 for k in range(12)]]; [S.tube([(x+r1*k*math.cos(a), vh+H+.52*(1-k), z+r1*k*math.sin(a)) for a in [2*pi*i/28 for i in range(28)]], .018, 4, 'grey', closed=True) for k in (.33, .67)]; S.lathe([(.12, -.05), (.12, .05), (0, .07)], *tip, 'y', 12, 'grey')
            for a, rr in ((2.5, .1), (2.85, .07), (-2.6, .08)):
                an = a if sg > 0 else pi-a; c, s_ = math.cos(an), math.sin(an); S.tube([(x+(r0+rr+.05)*c, vh+.3, z+(r0+rr+.05)*s_), (x+(r1+rr+.05)*c, vh+H-.1, z+(r1+rr+.05)*s_), (x+(r1+rr+.02)*c, vh+H+.35, z+(r1+rr+.02)*s_)], rr, 9, 'grey'); [S.box(.24, .06, .24, x+(r(t)+rr+.02)*c, vh+H*t, z+(r(t)+rr+.02)*s_, .01, 'grey') for t in (.18, .36, .54, .72, .88)]
            S.push(T(x, vh, z) @ RX(0)); k = .5
            while k < H-.2: t = k/H; S.tube([(-.2, k, r(t)-.02), (-.2, k, r(t)+.13), (.2, k, r(t)+.13), (.2, k, r(t)-.02)], .014, 4, 'rail'); k += .34
            S.pop(); [S.rod((x+q*.0, vh+H*.72, z+q*(r(.72)+.04)), (sg*36.2*FT, FD, z+q*1.25), .016, 4, 'rail') for q in (-1, 1)]
        # the screens of her air intakes between them, the plates of the walk past them
        for f in (135.2, 141.9):
            for h in (56.6, 61.4): B.push(T(sg*(wi+.03), y(h), Z(f+(.0))) @ RY(sg*pi/2)); B.cube(1.05, 1.1, .04, 0, 0, .0, 'dark'); [B.cube(1.05, .035, .06, 0, -.5+.125*k, .03, 'grey') for k in range(9)]; [B.cube(.06, 1.16, .08, q*.54, 0, .03, 'grey') for q in (-1, 1)]; B.pop()
        for f in (130.0, 136.6, 143.0): B.door(sg*wi, MAIN+.18, Z(f), X, .74, 1.65)


# ---- her boats hung at her sides under her gallery, the cranes that hoist them ---------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    for sg, f, cv in ((1, 70.0, True), (1, 97.2, True), (1, 113.2, False), (-1, 113.2, True)):
        x, v, z = sg*41.0*FT, MAIN+.62, Z(f); B.whaleboat(x, v, z, yaw=0, cover=cv, gripes=(-2.4, 2.4))
        for e in (-2.5, 2.5): B.side([(z+e-.12, MAIN), (z+e+.12, MAIN), (z+e+.12, v+.32), (z+e-.12, v+.32)], 1.5, x, mat='wood'); [B.beam((x+a*.95, MAIN, z+e), (x+a*.9, v+.8, z+e), .07, .1, 'grey') for a in (-1, 1)]; B.beam((sg*(W(sg, f)-.1)*FT, UND-.5, z+e), (x+sg*.9, UND-.5, z+e), .14, .22, 'grey'); B.rod((x, UND-.55, z+e), (x, v+2.6, z+e), .02, 4, 'rail'); B.cube(.14, .34, .18, x, v+2.5, z+e, 'dark')
    # one crane a side abaft the island: a tapered post stepped on her main deck and its long arm swung in along her side
    for sg in (1, -1):
        x, z = sg*43.2*FT, Z(104.6); q = [(z-.72, y(66.2)), (z-.1, y(51.0)), (z+.42, y(51.0)), (z+.5, y(70.4)), (z-1.0, y(70.6)), (Z(112.4)-.0, y(72.2)), (Z(112.4), y(71.5)), (Z(106.6), y(68.6))]
        post = [(z-.14, MAIN), (z+.34, MAIN), (z+.42, y(70.0)), (z-.86, y(70.0)), (z-.86, y(67.0))]; arm = [(z+.42, y(70.0)), (z+.42, y(71.6)), (Z(112.6), y(72.3)), (Z(112.6), y(71.7)), (z-.86, y(68.6)), (z-.86, y(69.9))]
        for e in (-.2, .2): B.side(post, .06, x+e, mat='grey'); B.side(arm, .06, x+e, mat='grey')
        for a, b in ((post[0], post[4]), (post[1], arm[1]), (arm[1], arm[2]), (arm[3], arm[4]), (arm[2], arm[3])): B.beam((x, a[1], a[0]), (x, b[1], b[0]), .4, .06, 'grey') if abs(a[0]-b[0]) > .01 else B.beam((x, a[1], a[0]), (x, b[1], b[0]), .06, .4, 'grey')
        for t in (.16, .34, .52, .7, .86): zz = lerp(z-.9, Z(112.4), t); v = lerp(y(70.0), y(72.0), t); r = lerp(.3, .1, t); [B.lathe([(r, 0), (r+.05, .012), (r, .024)], x+e*1.17, v, zz, 'x', 20, 'dark') for e in (-.2, .2)]
        B.lathe([(.62, 0), (.62, .1), (.44, .2), (.44, .4), (0, .42)], x, MAIN, z+.1, 'y', 26, 'grey'); B.cyl(.18, .3, x, y(71.7), Z(112.3), 'x', 16, .02, 'dark'); B.rod((x, y(71.5), Z(112.3)), (x, y(66.6), Z(112.3)), .018, 5, 'rail'); B.box(.22, .5, .2, x, y(66.0), Z(112.3), .03, 'dark'); B.tube([(x, y(65.3), Z(112.3)), (x, y(64.8), Z(112.3)), (x, y(64.6), Z(112.3)+.1), (x, y(64.9), Z(112.3)+.18)], .03, 6, 'dark')
        B.box(.8, .8, 1.0, x-sg*1.2, MAIN+.42, z-.2, .05, 'grey'); B.cyl(.26, .7, x-sg*1.2, MAIN+1.0, z-.2, 'z', 18, .02, 'dark')


# ---- the crew's house aft, flush with her side from frame 164 to 179, under her after guns -----------------------------------------------------------------------
def pwall(f, h): return lerp(edge(1, f), PW(f)*FT, min(1, (h-MAIN)/(POOP-MAIN)))+(.12*max(0, (h-POOP)/(G5-POOP)))
def poop(out):
    F = P('After_House'); out.append(F); fs = [164.0, 166, 168, 170, 172, 174, 176, 177.6, 179.0]
    for sg in (1, -1):
        rows = [[(pwall(f, h)-.012, h-(.03 if h == MAIN else 0), Z(f)) for f in fs] for h in (MAIN, y(55.6), POOP, G5-.05)]; [skin(F, sg, a, b) for a, b in zip(rows, rows[1:])]; [F.tube([(sg*(a+.012), b+e, c) for a, b, c in rows[k]], .045, 5, 'grey') for k, e in ((0, .06), (2, 0))]
        XP = lambda f, h: pwall(f, h)+.004
        for h, ff in ((y(56.6), (165.4, 167.4, 169.4, 171.6, 173.4, 175.4, 177.4)), (y(65.4), (165.0, 167.0, 169.0, 171.0, 173.0, 175.0, 176.8, 178.2))): [wport(F, wall_at(sg, f, h, XP), .19) for f in ff]
        a, b = 33.9*FT, PW(164)*FT; q = [(sg*a, MAIN), (sg*(edge(sg, 164)-.02), MAIN), (sg*b, POOP), (sg*(b+.1), G5-.02), (sg*a, G5-.02)]; F.front(q if sg > 0 else q[::-1], .06, Z(164.0)+.03, mat='grey'); z = Z(164.0)+.062; F.door(sg*38*FT, MAIN+.18, z, 'z+', .76, 1.7); F.port(sg*41.6*FT, y(57), z, 'z+', .19); F.port(sg*40*FT, y(65.4), z, 'z+', .19)
        F.rungs(sg*pwall(170.4, y(60)), MAIN+.4, G5-.4, Z(170.4), 'x+' if sg > 0 else 'x-', .42, .33, .12) if False else None
    # the bulkhead across her at frame 179, up to her flight deck: doors, scuttles, the smoke bottles in their row, reels, pipes
    z = Z(179.0); e0, e1, e2 = edge(1, 179)-.03, PW(179)*FT, PW(179)*FT+.1; F.front([(-e0, MAIN), (e0, MAIN), (e1, POOP), (e2, G5-.02), (32.5*FT, G5-.02), (32.5*FT, UND-.1), (-32.5*FT, UND-.1), (-32.5*FT, G5-.02), (-e2, G5-.02), (-e1, POOP)], .07, z, mat='grey')
    zz = z-.036
    for x in (-29, -21.5, -11, 11, 21.5, 29): F.door(x*FT, MAIN+.18, zz, 'z-', .76, 1.7); F.port((x+(4 if x > 0 else -4))*FT, y(57.4), zz, 'z-', .19)
    for x in (-26, -15, 15, 26): F.door(x*FT, POOP+.14, zz, 'z-', .72, 1.65); F.port((x+3.4)*FT, y(65.6), zz, 'z-', .19); F.port((x-3.4)*FT, y(71.8), zz, 'z-', .19)
    for h in (MAIN+.06, POOP-.1, G5): F.tube([(-33*FT, h, zz-.01), (33*FT, h, zz-.01)], .045, 5, 'grey')
    for x in range(-30, 31, 5): F.beam((x*FT, y(68.6), zz-.05), (x*FT, UND-.2, zz-.05), .1, .16, 'grey')
    # the gallery along it at the height of her poop, its stairs, the tanks on it
    F.slab(-26*FT, 26*FT, POOP-.08, POOP, Z(180.9), z, 'dark'); F.slab(-26*FT, 26*FT, POOP-.24, POOP-.08, Z(180.9)-.03, Z(180.9)+.03, 'grey'); lines_on(F, [(26*FT-.05, z-.1), (26*FT-.05, Z(180.85)), (-26*FT+.05, Z(180.85)), (-26*FT+.05, z-.1)], POOP, every=1.6); [bracket(F, (x*FT, z), (x*FT, Z(180.8)), POOP-.08, 1.0, .06) for x in range(-25, 26, 5)]
    for x in range(-18, -1): F.cyl(.17, 1.35, x*.42+.2, POOP+.78, z-.3, 'y', 14, .05, 'grey'); 
    F.beam((-7.4, POOP+1.0, z-.5), (-.5, POOP+1.0, z-.5), .06, .06, 'grey'); F.beam((-7.4, POOP+.35, z-.5), (-.5, POOP+.35, z-.5), .06, .06, 'grey')
    for sg in (1, -1):
        F.stairs((sg*26.9*FT, MAIN, Z(181.6)), (sg*26.9*FT, POOP, Z(179.6)), .7); F.slab(*sorted((sg*26*FT, sg*28.1*FT)), POOP-.08, POOP, Z(179.7), z, 'dark')
        F.cyl(.55, 1.0, sg*30.6*FT, MAIN+.72, Z(180.0), 'x', 22, .03, 'canvas'); [F.lathe([(.74, -.03), (.74, .03), (0, .03)], sg*30.6*FT+e*.56, MAIN+.72, Z(180.0), 'x', 22, 'grey') for e in (-1, 1)]; [F.cube(.08, .7, .6, sg*30.6*FT+e*.66, MAIN+.35, Z(180.0), 'grey') for e in (-1, 1)]
        for r, x in ((.16, 8.2), (.16, 9.6), (.09, 10.7)): F.tube([(sg*x*FT, MAIN+.1, z-.26), (sg*x*FT, y(59.6), z-.26), (sg*x*FT, y(60.4), z-.12)], r, 12, 'grey')
        # the cage of her direction finder under each corner of her deck
        x, h0, h1 = sg*33.4*FT, y(66.0), y(69.8); C = [(x+a*.8, Z(180.3)+b*.8) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; [F.beam((a, h0, b), (a, h1+.3, b), .06, .06, 'grey') for a, b in C]; F.slab(x-.85, x+.85, h0-.06, h0, Z(180.3)-.85, Z(180.3)+.85, 'dark'); [F.tube([(a, h, b) for a, b in C], .03, 5, 'grey', closed=True) for h in (h0+.55, h0+1.05)]
        for (a, b), (c, d) in zip(C, C[1:]+C[:1]): F.rod((a, h0, b), (c, h0+1.05, d), .018, 4, 'grey'); F.rod((c, h0, d), (a, h0+1.05, b), .018, 4, 'grey')
        F.tube([(x+.38*math.cos(t), h0+.62+.38*math.sin(t), Z(180.3)) for t in [2*pi*k/20 for k in range(20)]], .03, 6, 'dark', closed=True)


# ---- the platforms of her 5-inch, two at each corner of her flight deck; her Bofors at the after end of the forward ones ----------------------------------------------
def arcs(sg, c, base, f0, f1):
    """An outline (from aft forward, port) with the round wings of its guns let in: `base` a list of (feet, frame), `c` circles (feet off, frame, radius ft)."""
    b = table(sorted([(f, w) for w, f in base])); lo, hi = min(f for _, f in base), max(f for _, f in base); n = max(12, round((hi-lo)*4)); o = []
    for i in range(n+1): f = lerp(hi, lo, i/n); w = max([b(f)]+[a+math.sqrt(max(0, r*r-((f-q)*4)**2)) for a, q, r in c if abs(f-q)*4 < r]); o.append((w, f))
    return o


FO = [(43.7, 40.0), (43.7, 38.3), (41.4, 33.6), (41.4, 26.4), (41.0, 23.6), (35.9, 22.0)]
AO = [(39.4, 179.0), (43.4, 176.6), (49.0, 175.0), (49.7, 172.0), (49.7, 166.2), (45.4, 164.0)]
def guns5(out):
    A = P('Gun_Platforms'); out.append(A)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for fw in (1, 0):
            G = FIVE[:2] if fw else FIVE[2:]; base = FO if fw else AO; o = arcs(sg, [(w, f, r) for w, f, _, r in G], base, 0, 0); inn = (lambda f: FW(f)) if fw else (lambda f: 32.5); f1, f0 = base[0][1], base[-1][1]; fs = [f for _, f in o]
            for i in range(len(o)-1): (a, fa), (b, fb) = o[i], o[i+1]; q = aft([(inn(fa)-.1, fa), (a, fa), (b, fb), (inn(fb)-.1, fb)], sg); A.prism(q, G5-.12, G5, 'grey', top=False); A.prism(q, G5-.002, G5+.002, 'deck', bottom=False)
            rim = aft(o, sg); A.tube([(x, G5-.06, z) for x, z in rim], .07, 6, 'grey')
            q = QUAD['Bow_P']; hol = [(sg*q[0]*FT, Z(q[1]), q[4]*FT+.02)] if fw else []; shields(A, rim, G5-.12, G5+1.06, holes=hol, closed=False, every=1.2)
            e = [(inn(f0)+.4, f0), (o[-1][0], f0)] if fw else [(o[0][0], f1), (inn(f1)+.4, f1)]; lines_on(A, [(sg*w*FT, Z(f)) for w, f in e], G5, every=1.3); lines_on(A, [(sg*(inn(f1 if fw else f0)+.4)*FT, Z(f1 if fw else f0)), (sg*(o[0][0] if fw else o[-1][0])*FT, Z(f1 if fw else f0))], G5, every=1.3)
            # the knees that carry it out from her side
            f = f0+.5
            while f < f1-.2:
                w = (up(sg, f)+.09 if 26 <= f <= 40 else FW(f)*FT) if fw else pwall(f, G5); w_ = max(a for a, q_ in o if abs(q_-f) < .35)*FT; d = min(2.2, .35+(w_-w)*.75); d = min(d, 3.2) if not fw or f > 26 else 2.2
                if w_-w > .3: A.front([(sg*(w-.05), G5-.1), (sg*(w_-.05), G5-.1), (sg*(w_-.05), G5-.32), (sg*(w-.05), G5-.1-d)][::sg], .07, Z(f), mat='grey')
                f += 1.15
            # the wall behind her guns up to her flight deck: doors to the hoists, ready boxes, scuttles
            wl = [(inn(f)*FT, Z(f)) for f in ((40, 30, 21.6) if fw else (179.0, 164.0))]; A.wall(side(wl, sg), G5-.02, UND-.02, .05); [A.tube([(sg*(x+.012), h, z) for x, z in wl], .04, 5, 'grey') for h in (G5+.06, y(74.6))]
            WX = lambda f, _: inn(f)*FT+.004
            for f in ((23.4, 28.2, 33.6, 38.8) if fw else (165.4, 171.4, 177.4)): A.push(wall_at(sg, f, G5+.14, WX)); A.door(0, 0, 0, 'z+', .74, 1.6); A.pop()
            for f in ((24.6, 26.8, 29.8, 32.4) if fw else (166.8, 169.6, 173.4, 175.6)): A.push(wall_at(sg, f, y(72.6), WX)); A.port(0, 0, 0, 'z+', .18); A.pop()
            for f in ((25.6, 27.0, 30.8, 32.2) if fw else (167.6, 169.0, 172.8, 174.4)): A.push(wall_at(sg, f, G5, WX)); A.locker(0, 0, .3, 1.4, 1.35, .55, 0, 'grey'); A.pop()
            for w, f, _, _r in G: A.lathe([(1.62, -.02), (1.62, .012), (0, .012)], sg*w*FT, G5, Z(f), 'y', 40, 'grey'); A.tube([(sg*w*FT+1.95*math.cos(a), G5+.004, Z(f)+1.95*math.sin(a)) for a in [2*pi*k/40 for k in range(40)]], .02, 4, 'grey', closed=True)
            f = 28.3 if fw else 171.6; five_drill(A, sg*(inn(f)+6.5)*FT, G5, Z(f)); hosereel(A, sg*(inn(f)*FT+.42), G5, Z(f+(1.4 if fw else -5.6)), sg*pi/2, .38, .5)
            for f in ((22.8,) if fw else (165.0, 178.0)): A.stairs((sg*(35.0 if fw else 40.0)*FT, G5, Z(f)-(.9 if f < 100 else -.9 if f > 170 else .9)), (sg*(35.0 if fw else 40.0)*FT, GAL, Z(f)+(.9 if f < 100 else -.9 if f > 170 else .9)), .6)
    # the quadruple Bofors at either side of her bow, a step up from her 5-inch
    for k in ('Bow_P', 'Bow_S'):
        w, f, v, _, r = QUAD[k]; x, z = w*FT, Z(f); sg = 1 if w > 0 else -1; A.lathe([(r*FT-.04, G5-v-.1), (r*FT-.04, -.1)], x, v, z, 'y', 44, 'grey'); wing_quad(A, x, z, v, r*FT, (-pi/2*1.0, 1.0), n=9, h=1.36)
        for e in (-1.9, 0, 1.9): a = up(sg, f)+.05; b = abs(x)+math.sqrt((r*FT)**2-e*e)-.06; A.front([(sg*a, G5-.08), (sg*b, G5-.08), (sg*b, G5-.3), (sg*a, G5-2.0)][::sg], .07, z+e, mat='grey')
        A.stairs((sg*(FW(f)+3.0)*FT, G5, z+1.0), (sg*(FW(f)+3.0)*FT, v, z-.2), .6) if False else A.rungs(x-sg*(r*FT+.0), G5+.1, v+.2, z, 'x-' if sg > 0 else 'x+', .4, .3, .1)


# ---- the walks along her flight deck's edge, her Oerlikons in their long galleries, her searchlights ------------------------------------------------------------
LAMPS, LAMPS24 = [], []
def walks(out):
    A = P('Galleries'); out.append(A); LAMPS.clear(); LAMPS24.clear()
    for sg in (1, -1):
        def knee(f, w_, fore=False):                                      # a plated bracket from her wall out under the gallery, deep at its root
            w = 32.6 if fore else W(sg, f)-.1; d = .85 if fore else 1.55
            if fore or not any(abs(f-q) < 1.45 for q in STACKS): A.front([(sg*w*FT, GAL+.02), (sg*(w_-.1)*FT, GAL-.07), (sg*(w_-.1)*FT, GAL-.24), (sg*w*FT, GAL-d)][::sg], .06, Z(f), mat='grey')
        runs_ = [(40.6, 163.8)] if sg > 0 else [(40.6, 89.3), (102.2, 163.8)]; gun_ = [(min(f for _, f in b), max(f for _, f in b)) for *_, b in G20[1:]]; lampf = [(38.9, 41.5), (126.3, 128.5), (41.7, 43.9)]
        for a, b in runs_:                                                     # its plates, its rail where no gun's gallery stands
            fs = sorted({a, b, *[q for q in KNEES if a < q < b], *[a+(b-a)*i/40 for i in range(1, 40)]})
            for p, q in zip(fs, fs[1:]):
                if q-p < .02: continue
                w = min(E(p+1e-3), E(q-1e-3), 43.0) if E((p+q)/2) > 33 else 43.0; o = [((w-.3)*FT, Z(q)), (47.4*FT, Z(q)), (47.4*FT, Z(p)), ((w-.3)*FT, Z(p))]; deck_plate(A, side(o, sg), GAL, .07, 'dark', edge=False)
            A.tube([(sg*47.4*FT, GAL-.04, Z(f)) for f in (a, b)], .055, 5, 'grey'); [lines_on(A, [(sg*43.2*FT, Z(e)), (sg*47.3*FT, Z(e))], GAL, every=1.2) for e in (a, b) if e > 45 and e < 160]
            cut = sorted(q for q in gun_+lampf if q[0] < b and q[1] > a); at = a
            for c, d in cut+[(b, b)]:
                if c-at > .4: lines_on(A, [(sg*47.32*FT, Z(at)), (sg*47.32*FT, Z(c))], GAL, every=1.6)
                at = max(at, d)
            f = a+.8
            while f < b-.4:
                knee(f, 47.4)
                f += 2.3
        for fs, w, r, base in G20:
            c = [(w, f, r) for f in fs]; o = arcs(sg, c, base, 0, 0); f1, f0 = base[0][1], base[-1][1]; inn = 32.6 if f1 < 30 else 47.2; rim = aft(o, sg)
            for (a, fa), (b, fb) in zip(o, o[1:]): q = aft([(inn, fa), (a, fa), (b, fb), (inn, fb)], sg); A.prism(q, GAL-.09, GAL-.002, 'grey', top=False); A.prism(q, GAL-.001, GAL+.003, 'dark', bottom=False)
            shield(A, rim, GAL-.1, GAL+1.0, every=.95); A.tube([(x, GAL-.07, z) for x, z in rim], .05, 5, 'grey')
            if f1 < 30: lines_on(A, [(sg*33.2*FT, Z(f0)), (sg*41.6*FT, Z(f0))], GAL, every=1.2); A.stairs((sg*35.4*FT, G5+.02, Z(22.4)), (sg*35.4*FT, GAL, Z(21.0)), .6) if False else None
            else: [A.slab(*sorted((sg*47.3*FT, sg*base[1][0]*FT)), GAL-.1, GAL+.0, Z(f)-.02, Z(f)+.02, 'grey') for f in ()]
            for f in fs:
                x, z = sg*w*FT, Z(f); oerlikon_seat(A, x, GAL+.006, z); A.lathe([(1.02, 0), (1.02, .014), (0, .014)], x, GAL, z, 'y', 32, 'grey'); knee(f, w+r-.2, f1 < 30)
                A.locker(sg*((33.5 if f1 < 30 else 43.7)*FT+.1), GAL, z+1.1, .9, .9, .36, sg*pi/2, 'grey')
            for f in [lerp(f0+.6, f1-.6, (i+.5)/len(fs)) for i in range(len(fs)+1)]: knee(f, base[1][0]-.2, f1 < 30) if f < f1-.4 and f1 < 30 else None
            if f1 < 30:
                A.slab(*sorted((sg*32.55*FT, sg*32.75*FT)), GAL-.92, UND, Z(21.4), Z(1.95), 'grey'); A.slab(*sorted((sg*32.1*FT, sg*33.2*FT)), GAL-.96, GAL-.9, Z(21.4), Z(1.95), 'grey'); [A.beam((sg*32.8*FT, GAL-.9, Z(f)), (sg*32.8*FT, UND, Z(f)), .06, .1, 'grey') for f in range(3, 21, 2)]
                for f in (2.6, 6.4, 10.4, 14.6, 18.2): A.beam((sg*32.6*FT, GAL-.16, Z(f)), (sg*41.6*FT, GAL-.16, Z(f)), .1, .22, 'grey')
        # hoses, nets, floats and lockers along it where no gun stands
        f = 44.6
        while f < 147:
            if any(a+.8 < f < b-.8 for a, b in runs_) and not any(a-1.2 < f < b+1.2 for a, b in gun_+lampf):
                k = int(f*3) % 5
                if k in (0, 1): netbasket(A, sg*(47.4*FT+.42), GAL-.05, Z(f), 2.7, .66, .72, 0)
                elif k == 2: hosereel(A, sg*(47.4*FT-.55), GAL, Z(f), sg*pi/2, .38, .5)
                elif k == 3: A.push(T(sg*(47.4*FT+.3), GAL+.35, Z(f)) @ RZ(-sg*pi/2)); raft_flat(A, 0, 0, 0, 1.4, 2.5, .17); A.pop()
                else: A.locker(sg*(47.4*FT-.5), GAL, Z(f), 1.3, .95, .45, sg*pi/2, 'grey')
            f += 2.5
        for f in (45.8, 78.6, 107.4, 129.6, 148.6, 162.4) if sg > 0 else (45.8, 78.6, 108.2, 129.6, 148.6, 162.4): x = sg*43*FT; A.stairs((x+sg*.48, GAL, Z(f)-1.0), (x+sg*.48, FD-.12, Z(f)+.8), .56)         # up to her flight deck
        for f, h in ((80.6, 10.6), (88.0, 10.6), (130.6, 10.4)): whip9(A, sg*(47.4+1.2)*FT, GAL-.1, Z(f), h); A.box(.5, .3, .5, sg*(47.4+1.1)*FT, GAL-.2, Z(f), .04, 'grey')
        # her searchlights' round platforms: the big ones by her forward guns, the small abaft amidships; her Bofors' directors
        for f, w, r, big in ((40.2, 47.7, 4.6, 1), (127.4, 50.0, 3.7, 0)):
            x, z = sg*w*FT, Z(f); v = GAL-.55 if big else GAL; tub(A, x, v, z, r*FT, .95, n=34, floor=.12, cone=1.1); A.beam((sg*(up(sg, f)-.05 if big else 43*FT), v-.2, z), (x, v-.2, z), .3, .3, 'grey'); (LAMPS if big else LAMPS24).append((x, v+.03, z, sg)); [A.rod((x+sg*.3, v-.6, z+e), (sg*(up(sg, f) if big else 42.8*FT), v-2.2, z+e), .06, 7, 'grey') for e in (-.7, .7)]
        x, z = sg*47.5*FT, Z(42.9); tub(A, x, GAL+.3, z, 4.0*FT, 1.0, n=30, floor=.1, cone=.9); mk51(A, x, GAL+.32, z, sg*1.4); A.beam((sg*42.6*FT, GAL+.1, z), (x, GAL+.1, z), .22, .22, 'grey')
        z = Z(41.9); A.slab(*sorted((sg*41.4*FT, sg*43.4*FT)), GAL-.2, GAL-.1, Z(43.4), Z(40.4), 'dark')
    # her landing signalmen's platform to port aft, its screen
    x, z = 37.7*FT+.15, Z(172.0); A.slab(x, x+1.7, FD-.42, FD-.34, z-1.0, z+1.0, 'dark'); A.beam((x+1.6, FD-.36, z-1.0), (x+1.6, FD-.36, z+1.0), .06, .1, 'grey'); [A.rod((x+1.6, FD-.4, z+e), (x-.2, UND-.7, z+e), .045, 6, 'grey') for e in (-.9, .9)]; [A.rod((x+e, FD-.34, z+1.0), (x+e, FD+1.5, z+1.0), .02, 5, 'grey') for e in (.05, .85, 1.65)]; A.slab(x+.05, x+1.65, FD-.2, FD+1.5, z+.985, z+1.0, 'canvas')


# ---- her fantail, open to the sea under the after end of her flight deck -------------------------------------------------------------------------------
def fantail(out):
    F = P('Fantail'); out.append(F); w, f, v, _, r = QUAD['Stern']; x, z = 0, Z(f); R = r*FT
    deck_quad(F, x, z, v+.02, R, (pi, 1.1), MAIN-.12, n=9, h=1.24); F.lathe([(.4, -2.0), (R*.55, -1.5), (R-.03, -.1)], x, v, z, 'y', 44, 'grey'); [F.beam((R*.9*math.sin(a), v-.2, z-R*.9*math.cos(a)), (.8*math.sin(a), v-1.7, Z(185.7)-.3*math.cos(a)), .07, .3, 'grey') for a in (-1.0, -.5, 0, .5, 1.0)]
    # its director on a drum before it, her after capstan, hatches, vents
    zd = Z(183.0); F.lathe([(.62, 0), (.62, .06), (.42, .12), (.42, 1.3), (.95, 1.6)], 0, MAIN, zd, 'y', 24, 'grey'); tub(F, 0, MAIN+1.7, zd, 1.12, 1.15, n=30, floor=.1); mk51(F, 0, MAIN+1.72, zd, pi); F.rungs(0, MAIN+.2, MAIN+2.6, zd+.42, 'z+', .4, .33, .46)
    F.lathe([(.7, 0), (.7, .1), (.45, .2), (.32, .5), (.34, .9), (.5, 1.04), (.5, 1.14), (0, 1.16)], 0, MAIN, Z(181.5), 'y', 28, 'grey'); hatch(F, 2.6, MAIN, Z(181.2), .95, 1.3); hatch(F, -2.6, MAIN, Z(181.2), .95, 1.3)
    for sg in (1, -1):
        # the Oerlikon on her quarter, its pan standing out past her edge, its screen
        xg, zg = sg*15.5*FT, Z(184.0); R = 1.6; deck_plate(F, ring_of(xg, zg, R, n=36), MAIN+.03, .16); shield(F, ring_of(xg, zg, R, *((-.6, pi*.72) if sg > 0 else (-pi*.72, .6)), 24), MAIN-.1, MAIN+1.05, every=1.0); oerlikon_seat(F, xg, MAIN+.03, zg); F.lathe([(.5, -.9), (R-.05, -.12)], xg, MAIN, zg, 'y', 34, 'grey')
        ready_box(F, sg*10.4*FT, MAIN, Z(183.6), 1.2, .9, .5, 0); mushroom(F, sg*6.0*FT, MAIN, Z(182.0), .38, 1.0)
        for f_ in (180.4, 182.0, 183.1): e, a = edge(sg, f_), math.atan2(edge(sg, f_+.2)-edge(sg, f_-.2), .4*1.2192); chock(F, sg*(e-.24), MAIN, Z(f_), sg*a, 1.1, .44)
        bitt(F, sg*24.4*FT, MAIN, Z(181.8), sg*.95, .18, .64, .92); lines_on(F, [(sg*(edge(sg, f_)-.12), Z(f_)) for f_ in (179.2, 180.2, 181.2, 182.0, 182.7, 183.2)], MAIN, every=1.4)
        F.cyl(.42, 1.1, sg*17.6*FT, MAIN+.62, Z(181.0), 'x', 20, .03, 'canvas'); [F.lathe([(.58, -.03), (.58, .03), (0, .03)], sg*17.6*FT+e*.6, MAIN+.62, Z(181.0), 'x', 20, 'grey') for e in (-1, 1)]; [F.cube(.08, .6, .5, sg*17.6*FT+e*.7, MAIN+.3, Z(181.0), 'grey') for e in (-1, 1)]
        for w_ in (12.0, 24.0): F.tube([(sg*w_*FT, POOP, Z(180.6)), (sg*w_*FT, y(70.4), Z(180.6))], .1, 10, 'grey')
    F.tube([(0, MAIN+1.2, Z(187.55)), (0, MAIN+5.2, Z(188.4))], .05, 8, 'grey')


# ---- her island ------------------------------------------------------------------------------------------------------------------------------
HW = 7.35
def XW(w): return XI+w*FT
def Xs(sg): return 'x+' if sg > 0 else 'x-'
def nose(h): return lerp(89.7, 87.65, max(0, min(1, (h-77.5)/16.0)))                       # where her island's face stands at a height: it rakes forward as it rises
def round_(w, f, d, n=6): return [(w*math.cos(t)**.62, f-d*math.sin(t)**1.5) for t in [pi/2*i/n for i in range(1, n+1)]]    # a rounded face, port half: from (w, f) round to her middle, d frames before it
def plan(h): f = nose(h); return I([(0.02, 104.7), (2.6, 104.2), (5.2, 102.9), (HW, 101.1), (HW, f+1.7)]+round_(HW, f+1.7, 1.7)[:-1]+[(0.0, f)])


def bullhorn(p, x, v, z, a, s=1.0):
    p.push(T(x, v, z) @ RY(a) @ Matrix.Scale(s, 4)); p.lathe([(0, -.45), (.2, -.45), (.24, -.36), (.27, .1), (.43, .42), (.45, .5), (.4, .5), (.24, .18), (0, .14)], ax='z', seg=22, mat='grey'); p.lathe([(.24, .19), (0, .19)], ax='z', seg=16, mat='dark'); p.beam((0, .24, 0), (0, .5, -.1), .07, .07, 'grey'); p.pop()


def island(out):
    """Her island up to her navigating bridge: a long narrow house, pointed aft, its face raking forward; its outer side carried down past her flight deck to her main deck; the houses under the Bofors before and abaft it."""
    B = P('Island'); out.append(B); hs = [73.0, 77.5, 81.0, 86.25, 90.0, 94.5]; R = [plan(h) for h in hs]; R = [r if True else r for r in R]
    B.loft([[(x, y(h), z) for x, z in r] for h, r in zip(hs, R)], 'grey', caps=False)
    for h in (77.75, 86.0, 86.5, 94.2): B.tube([(XI+(x-XI)*1.003, y(h), z) for x, z in plan(h)], .035, 5, 'grey', closed=True)
    # her side under it, from her main deck: the ready rooms' plating, its scuttles in three rows, its ends
    fs = [90.2, 93, 96, 99, 101.1]; lo = [(45.1*FT, MAIN-.02, Z(f)) for f in fs]; mi = [(47.3*FT, y(66.0), Z(f)) for f in fs]; hi = [((40.65+HW)*FT, y(73.2), Z(f)) for f in fs]; skin(B, -1, lo, mi, n=2); skin(B, -1, mi, hi); XP = lambda f, v: (lerp(45.1, 47.3, (v-MAIN)/(y(66)-MAIN)) if v < y(66) else lerp(47.3, 48.0, (v-y(66))/(y(73.2)-y(66))))*FT+.005
    for h, ff in ((56.4, (91.2, 93.0, 95.0, 97.4, 99.6)), (64.0, (91.6, 93.8, 96.2, 98.4, 100.2)), (71.4, (91.0, 92.8, 94.6, 96.6, 98.6, 100.4))): [wport(B, wall_at(-1, f, y(h), XP), .19) for f in ff]
    B.slab(-48.0*FT, -33.5*FT, y(73.0), y(73.2), Z(101.1), Z(90.2), 'grey')
    for h in (59.0, 66.0, 73.2): B.tube([(-XP(f, y(h)), y(h), Z(f)) for f in fs], .035, 5, 'grey')
    for f, e in ((90.2, 1), (101.1, -1)): q = [(-33.5*FT, MAIN), (-45.1*FT, MAIN), (-47.3*FT, y(66)), (-48.0*FT, y(73.2)), (-33.5*FT, y(73.2))]; B.front(q[::-1], .06, Z(f)-e*.03, mat='grey'); z = Z(f)+e*.004; X = 'z+' if e > 0 else 'z-'; [B.door(-40.0*FT, v+.16, z, X, .72, 1.65) for v in (MAIN, y(59), GAL)]; [B.port(-44.0*FT, v+1.6, z, X, .18) for v in (MAIN, y(59), y(66))]
    # the stages and ladders before and abaft it, one over the other, from her main deck up to her gallery
    for f0, f1, e in ((101.1, 104.2, -1), (87.4, 90.2, 1)):
        for k, h in enumerate((59.0, 66.0)): z0, z1 = Z(f1), Z(f0); B.slab(-46.6*FT, -36.0*FT, y(h)-.07, y(h), z0, z1, 'dark'); a = z0 if e < 0 else z1; b = z1 if e < 0 else z0; lines_on(B, [(-46.5*FT, b), (-46.5*FT, a-e*0), (-36.2*FT, a)], y(h), every=1.3); [B.rod((-46.4*FT, y(h)-7*FT, a+e*.1), (-46.4*FT, y(h)+7*FT, a+e*.1), .04, 6, 'grey')]
        for k, (h0, h1) in enumerate(((51, 59), (59, 66), (66, 73.1))): m = (Z(f0)+Z(f1))/2; q = 1 if k % 2 else -1; x = (-44.6 if k % 2 else -41.4)*FT; B.stairs((x, y(h0), m-q*1.15), (x, y(h1), m+q*1.15), .62)
    # its scuttles and doors above her flight deck: (height, side, frames)
    for v, sg, ff in ((FD+1.75, 1, (91.6, 94.4, 97.6, 100.4)), (y(81.8), -1, (91.8, 93.4, 95.0, 96.8, 98.6, 100.2)), (L1+1.45, 1, (90.6, 92.2, 93.6, 95.0, 96.6, 98.0, 99.4, 100.6)), (L1+1.45, -1, (90.4, 92.0, 93.8, 95.4, 97.2, 98.8, 100.4))):
        for f in ff: B.port(XW(sg*HW)+sg*.004, v, Z(f), Xs(sg), .18)
    for f in (92.8, 95.8, 99.0): B.door(XW(HW), FD+.18, Z(f), 'x+', .76, 1.7)
    for sg, f, r in ((1, 93.6, .09), (1, 93.95, .06), (1, 97.0, .08), (1, 101.0, .06), (-1, 92.6, .1), (-1, 96.0, .07), (-1, 99.6, .09)): x = XW(sg*HW)+sg*(r+.05); v0 = FD+.1 if sg > 0 else GAL+.1; B.tube([(x, v0, Z(f)), (x, L2-.16, Z(f))], r, 9, 'grey'); [B.cube(r*2+.1, .06, r*2+.12, x, v0+k, Z(f), 'grey') for k in (.7, 2.2, 3.7)]
    for sg in (1, -1): [B.tube([(XW(sg*HW)+sg*.002, FD+.1, Z(f)), (XW(sg*HW)+sg*.002, L2-.1, Z(f))], .016, 4, 'grey') for f in (91.2, 94.0, 96.4, 98.8)]; B.rungs(XW(sg*HW), FD+.3, L2-.2, Z(94.8 if sg > 0 else 97.6), Xs(sg), .42, .33, .11)
    # what is lashed to it: lockers, litters, the wires' long trunk aslant to the bridge, the squadrons' board
    for f in (91.2, 97.6): B.locker(XW(HW)+.3, FD, Z(f), 1.5, 1.05, .5, pi/2, 'grey')
    for f in (94.6, 100.2): x = XW(HW)+.1; B.box(.14, .55, 2.0, x, y(86.2), Z(f), .04, 'canvas'); [B.beam((x, y(85.1), Z(f)+e), (x+.12, y(85.1), Z(f)+e), .05, .08, 'grey') for e in (-.7, .7)]
    B.box(.08, 1.1, 1.9, XW(HW)+.08, y(90.6), Z(92.2), .02, 'dark'); B.box(.05, 1.2, 2.0, XW(HW)+.05, y(90.6), Z(92.2), .02, 'grey'); B.tube([(XW(HW)+.2, FD+.2, Z(98.2)), (XW(HW)+.2, y(84), Z(98.2)), (XW(HW)+.2, y(92.6), Z(95.2)), (XW(HW)+.2, L2-.12, Z(95.0))], .12, 10, 'grey')
    # the aeroplane booms laid along its outer side, their goosenecks
    for h0, h1, f0, f1 in ((70.0, 88.0, 90.6, 97.6), (59.6, 61.0, 91.0, 98.4)): a, b = (-XP(f0, y(h0))-.2 if h0 < 73 else XW(-HW)-.2, y(h0), Z(f0)), (XW(-HW)-.24 if h1 > 73 else -XP(f1, y(h1))-.2, y(h1), Z(f1)); B.tube([a, b], .1, 9, 'wood'); [B.cube(.3, .1, .14, lerp(a[0], b[0], t)+.12, lerp(a[1], b[1], t), lerp(a[2], b[2], t), 'grey') for t in (.05, .35, .65, .95)]
    # the plating of her flight deck about its foot, a hand under the planking, which stops short of all that stands on it
    for f0, f1 in ((78.4, 90.6), (90.6, 110.4)): B.slab(-42.9*FT, -33.7*FT, FD-.14, FD-.05, Z(f1), Z(f0), 'deck')
    # the houses under her two island quads, the round tubs on them, the scuttles their ready rooms pass through
    for k, g, d in (('Island_F', [(3.2, 84.4), (3.2, 80.7), (-6.0, 80.7), (-6.0, 84.4)], 1), ('Island_A', [(3.2, 108.2), (3.2, 104.9), (-6.0, 104.9), (-6.0, 108.2)], -1)):
        q = IP(g); B.prism(q, GAL-.1, y(85.5), 'grey', bottom=False); [B.tube([(XI+(x-XI)*1.003, v, z) for x, z in q], .035, 5, 'grey', closed=True) for v in (FD+.06, y(85.1))]
        w, f, v, _, r = QUAD[k]; x, z = w*FT, Z(f); wing_quad(B, x, z, v-.02, r*FT, (0 if d > 0 else pi, 1.2), n=9, h=1.27)
        for a in [2*pi*t/12 for t in range(12)]:
            sx, sz = math.sin(a), math.cos(a); x0 = max(XW(-6.0), min(XW(3.2), x+sx*2)); z0 = max(min(q[0][1], q[1][1]), min(max(q[0][1], q[1][1]), z+sz*2)); e = (x+sx*(r*FT-.1), z+sz*(r*FT-.1)); l = math.dist((x0, z0), e)
            if l > .5: bracket(B, (x0, z0), e, v-.12, min(1.2, .3+l*.6), .06)
        B.door(XW(3.2), FD+.16, Z(f+(1.6 if d > 0 else -.6)), 'x+', .72, 1.62); B.port(XW(3.2)+.004, FD+1.75, Z(f), 'x+', .17); [B.port(XW(-6.0)-.004, FD+h, Z(f+e), 'x-', .17) for h in (.4, 1.75) for e in (-.6, .8)]; B.rungs(XW(3.2), FD+.3, y(86.5), Z(f+(-.5 if d > 0 else .9)), 'x+', .42, .33, .11); B.port(XW(-1.4), FD+1.75, q[1][1] if d > 0 else q[0][1], 'z+' if d > 0 else 'z-', .17); B.locker(XW(3.2)+.28, FD, Z(f+(.9 if d > 0 else -1.6)), 1.2, 1.0, .5, pi/2, 'grey')
        for e in (-1, 1): B.box(.5, .55, .3, x+e*(r*FT+.12), v+.5, z-.2, .04, 'grey')                                          # the chutes the empty cases go out by
    # the forward quad's director on its open tower, the after one's hung at the end of her bridge
    x, z = -39.3*FT, Z(85.45); v = y(88.2); C = [(x+a*.85, z+b*.95) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; [B.beam((a, FD, b), (a, v, b), .11, .11, 'grey') for a, b in C]
    for (a, b), (c, d) in zip(C, C[1:]+C[:1]):
        for h in (.33, .66): B.beam((a, lerp(FD, v, h), b), (c, lerp(FD, v, h), d), .06, .06, 'grey')
        B.rod((a, FD+.1, b), (c, v-.1, d), .03, 5, 'grey'); B.rod((c, FD+.1, d), (a, v-.1, b), .03, 5, 'grey')
    tub(B, x, v, z, 1.32, 1.18, n=30, floor=.12); mk51(B, x, v+.02, z, -.3); B.rungs(x+.85, FD+.2, v+.6, z, 'x+', .4, .33, .06)
    x, z = -40.5*FT, Z(104.7); v = y(91.7); tub(B, x, v, z, 1.12, 1.38, n=30, floor=.12, cone=1.0); mk51(B, x, v+.02, z, pi+.3); [B.rod((x+e, v-.4, z+.4), (XW(e*2.2), y(87.5), Z(103.4)), .06, 7, 'grey') for e in (-.7, .7)]


def bridge(out):
    """Her navigating bridge: a round-fronted walk right about her island behind a deep solid screen, the pilothouse, charthouse and funnel controls down its middle; the flag bags' boxes on its quarters; her after director."""
    B = P('Bridge'); out.append(B); half = [(3.4, 104.0), (6.0, 103.0), (10.7, 101.3), (10.7, 89.6)]+round_(10.7, 89.6, 2.95, 9)[:-1]+[(0.0, 86.65)]; o = I(half); deck_plate(B, o, L2, .12); s = o; shield(B, s, L2-.14, y(98.7), closed=False, every=1.0); [B.tube([(XI+(x-XI)*1.003, h, z) for x, z in o], .035, 5, 'grey') for h in (L2-.1, L2+.55)]
    for sg in (1, -1):
        for f in [91.0+1.6*k for k in range(7)]: bracket(B, (XW(sg*HW), Z(f)), (XW(sg*10.5), Z(f)), L2-.1, .95, .06)
        # the flag bags' boxes, standing out and hanging down on either quarter
        b = [(10.6, 101.2), (12.9, 101.2), (12.9, 98.0), (10.6, 98.0)]; q = IS(b, sg); B.wall(q, y(92.6), y(98.72), .06, closed=True); B.prism(q, y(92.6), y(92.75), 'grey'); B.tube([(x, y(98.74), z) for x, z in q], .045, 5, 'grey'); [B.cube(.62, .5, .3, XW(sg*11.8), y(97.2), Z(98.4+.37*k), ('canvas', 'dark')[k % 2]) for k in range(8)]; [B.beam((XW(sg*12.95), y(92.8), Z(f)), (XW(sg*12.95), y(98.6), Z(f)), .05, .08, 'grey') for f in (98.5, 99.6, 100.7)]
        bracket(B, (XW(sg*HW), Z(98.8)), (XW(sg*12.7), Z(98.8)), y(92.6), 1.1, .06); bracket(B, (XW(sg*HW), Z(100.6)), (XW(sg*12.7), Z(100.6)), y(92.6), 1.1, .06)
        # what stands along the walk
        pelorus(B, XW(sg*9.6), L2, Z(90.2)); lookout(B, XW(sg*9.4), L2, Z(93.4), sg*pi/2); signal12(B, XW(sg*9.6), L2, Z(96.4), sg*pi/2, 1.55); hosereel(B, XW(sg*(5.4+1.2)), L2, Z(94.6), sg*pi/2, .32, .42); bullhorn(B, XW(sg*11.0), L2+.4, Z(92.2), sg*pi/2, .9); bullhorn(B, XW(sg*9.6), L2-.7, Z(88.6), sg*.7, .9)
        B.box(.5, .62, .5, XW(sg*11.1), L2+.1, Z(94.4), .05, 'grey'); B.lathe([(.36, -.06), (.44, 0), (.36, .06), (.28, 0), (.36, -.06)], XW(sg*10.78), L2+.5, Z(97.2), 'x', 22, 'canvas')
        B.tube([(XW(sg*10.6), L2+.2, Z(89.8)), (XW(sg*21), L2+.9, Z(89.0))], .05, 7, 'grey'); B.rod((XW(sg*20.6), L2+.88, Z(89.05)), (XW(sg*8.3), L3+.6, Z(90.6)), .014, 4, 'rail'); B.rod((XW(sg*20.6), L2+.88, Z(89.05)), (XW(sg*10.7), L2-.1, Z(91.5)), .014, 4, 'rail')              # her outriggers
        B.port(XW(sg*5.4)+sg*.004, L2+1.6, Z(95.6), Xs(sg), .17); [B.door(XW(sg*5.4), L2+.14, Z(f), Xs(sg), .66, 1.6) for f in (90.6, 94.0)]; B.port(XW(sg*5.4)+sg*.004, L2+1.6, Z(92.6), Xs(sg), .17); [B.window(XW(sg*5.4)+sg*.004, L2+1.66, Z(f), Xs(sg), .74, .66) for f in (89.7,)]
        for f, r in ((93.3, .07), (95.0, .09)): x = XW(sg*5.4)+sg*(r+.04); B.tube([(x, L2+.05, Z(f)), (x, L3-.12, Z(f))], r, 8, 'grey')
        B.stairs((XW(sg*6.9), L2, Z(98.9)), (XW(sg*6.9), L3, Z(96.9)), .62)
    # the houses down its middle: the pilothouse's round glazed front, the charthouse, the after control
    ph = [(5.4, 97.0), (5.4, 89.2)]+round_(5.4, 89.2, 1.5, 6)[:-1]+[(0.0, 87.7)]; q = I(ph); B.prism(q, L2-.02, L3-.08, 'grey', top=False, bottom=False); [B.tube([(XI+(x-XI)*1.004, h, z) for x, z in q], .035, 5, 'grey', closed=True) for h in (L2+.05, L2+1.14, L2+2.1)]; [glazed(B, q[i], q[i+1], L2+1.62, .74, .7) for i in range(2, len(q)-3)]; B.door(XW(0), L2+.14, Z(97.0), 'z-', .7, 1.62)
    for w in (-2.6, 2.6): B.port(XW(w), L2+1.6, Z(97.0), 'z-', .17)
    # the after heavy anti-aircraft director on its tube at its after end, her pyrotechnics, the loop aerial's screen
    aa_director(B, Z(101.3), L2, y(99.7), -1); B.locker(XW(3.0), L2, Z(99.2), 1.2, .9, .5, 0, 'grey'); B.locker(XW(-3.0), L2, Z(99.2), 1.2, .9, .5, 0, 'grey')
    # her flag bridge over it, its own round screen before the pilothouse's roof, the wings let out a foot
    fb = [(8.4, 97.4), (8.4, 91.7), (9.9, 91.0), (9.9, 89.4), (7.0, 89.3)]+round_(7.0, 89.3, 1.75, 7)[:-1]+[(0.0, 87.55)]; q = I(fb); deck_plate(B, q, L3, .12); shield(B, q, L3-.13, y(107.0), closed=False, every=.95); B.tube([(XI+(x-XI)*1.003, L3-.08, z) for x, z in q], .04, 5, 'grey'); lines_on(B, [q[0], q[-1]], L3, every=1.2) if False else lines_on(B, [q[-1], q[0]], L3, every=1.2)
    for sg in (1, -1):
        for f in (89.8, 91.4, 93.2, 95.0, 96.8): bracket(B, (XW(sg*5.4), Z(f)), (XW(sg*(9.7 if 89.4 < f < 91 else 8.2)), Z(f)), L3-.1, .7, .06)
        lookout(B, XW(sg*7.2), L3, Z(94.0), sg*pi/2); lookout(B, XW(sg*8.4), L3, Z(90.3), sg*1.2); signal12(B, XW(sg*7.4), L3, Z(96.4), sg*pi/2, 1.45); pelorus(B, XW(sg*5.0), L3, Z(89.0)); B.box(.9, .8, .4, XW(sg*2.4), L3+.42, Z(88.5), .04, 'grey')
    fp = I([(4.8, 96.0), (4.8, 90.8), (3.8, 90.2)]); B.prism(fp, L3-.02, L4-.08, 'grey', top=False, bottom=False); [B.tube([(XI+(x-XI)*1.004, h, z) for x, z in fp], .035, 5, 'grey', closed=True) for h in (L3+.05, L3+2.1)]; glazed(B, fp[2], fp[3], L3+1.55, .6, .56)
    for sg in (1, -1): B.door(XW(sg*4.8), L3+.14, Z(94.6), Xs(sg), .66, 1.6); [B.port(XW(sg*4.8)+sg*.004, L3+1.6, Z(f), Xs(sg), .17) for f in (91.6, 92.6, 93.6)]; B.tube([(XW(sg*4.8)+sg*.1, L3+.05, Z(95.5)), (XW(sg*4.8)+sg*.1, L4-.1, Z(95.5))], .07, 8, 'grey')


def aa_director(B, z, v0, df, fd):
    r = .62; tube_house(B, z, v0, df, r, rings=(v0+.5,), door=None, rungs=None, x=XI); B.lathe([(r, -.7), (1.16, -.3), (1.16, 0), (0, 0)], XI, df, z, 'y', 36, 'grey'); c = [(XI+1.95*math.sin(t), z+1.95*math.cos(t)) for t in [2*pi*(k+.5)/8 for k in range(8)]]; deck_plate(B, c, df-.3, .09, 'dark'); rails(B, c, df-.3, every=1.0)
    [B.rod((XI+1.8*math.sin(t), df-.38, z+1.8*math.cos(t)), (XI+r*math.sin(t), max(v0, df-1.4), z+r*math.cos(t)), .05, 6, 'grey') for t in [2*pi*k/8 for k in range(8)]]
    mk33(B, XI, df+.86, z, fd)


# ---- her forward fire control: the eight-sided lookouts' platform, its two lamps, the forward director, the tower her mast stands about -------------------------------
def octo(R, f=95.95, off=.5): return [(XI+R*FT*math.sin(t), Z(f)+R*FT*math.cos(t)) for t in [2*pi*(k+off)/8 for k in range(8)]]
def control(out):
    B = P('Fire_Control'); out.append(B); o = octo(7.9); deck_plate(B, o, L4, .12); shield(B, o, L4-.12, L4+1.14, closed=True, every=1.0); B.loft([[(x, L4-.12, z) for x, z in octo(7.7)], [(XI+(x-XI)*.72, L4-1.0, Z(95.95)+(z-Z(95.95))*.72) for x, z in octo(7.7)]], 'grey', caps=False)
    f_ = I([(4.7, 94.2), (4.7, 91.6), (7.2, 90.8), (7.2, 89.4), (4.6, 88.4), (2.0, 88.0)]); deck_plate(B, f_, L4+.004, .12); shield(B, f_[1:-1], L4-.12, L4+1.1, every=.95); [bracket(B, (XW(sg*4.6), Z(90.9)), (XW(sg*7.0), Z(90.4)), L4-.1, .8, .06) for sg in (1, -1)]
    for w in (-3, 0, 3): B.side([(Z(90.5), L4-.12), (Z(88.4), L4-.12), (Z(88.4), L4-.3), (Z(90.5), L4-1.3)], .06, XW(w), mat='grey')
    for sg in (1, -1):
        x, z = XW(sg*8.6), Z(95.95); tub(B, x, L4+.02, z, 1.18, 1.0, n=28, floor=.13, cone=.8); LAMPS24.append((x, L4+.04, z, sg)); lookout(B, XW(sg*4.6), L4, Z(97.2), sg*2.4); lookout(B, XW(sg*5.2), L4, Z(94.6), sg*1.0); bullhorn(B, XW(sg*7.0), L4-.5, Z(89.0), sg*.9, .9); lookout(B, XW(sg*6.0), L4, Z(90.1), sg*pi/2)
    # the director on its low ring, the stage its crew stand on
    B.lathe([(1.36, 0), (1.36, .22), (1.2, .3), (1.2, .42), (0, .42)], XI, L4, Z(90.0), 'y', 36, 'grey'); mk33(B, XI, L4+.86, Z(90.0), 1)
    # the tower: two tiers, each eight-sided, a lookouts' walk between, its head under the platform
    t0, t1 = y(118.4), y(124.4); a, b = octo(4.9), octo(3.5); B.prism(a, L4, t0-.1, 'grey', top=False, bottom=False); deck_plate(B, octo(6.6), t0, .1); rails(B, octo(6.4), t0, every=1.0); B.prism(b, t0, t1, 'grey'); [B.rod(tuple((x, t0-.12, z)), (XI+(x-XI)*.76, t0-1.2, Z(95.95)+(z-Z(95.95))*.76), .05, 6, 'grey') for x, z in octo(6.3)]
    [B.tube([(XI+(x-XI)*1.004, h, Z(95.95)+(z-Z(95.95))*1.004) for x, z in q], .03, 5, 'grey', closed=True) for q, h in ((a, L4+.06), (a, L4+1.2), (b, t0+.06), (b, t1-.1))]
    for i in (0, 1, 2, 6): glazed(B, a[(i+1) % 8], a[i], L4+1.7, .5, .4)
    for i in (0, 1, 2, 5, 6): glazed(B, b[(i+1) % 8], b[i], t0+1.35, .46, .34)
    B.door(XI, L4+.12, a[3][1], 'z-', .62, 1.55); B.door(XI, t0+.12, b[3][1], 'z-', .58, 1.4); [B.tube([(XW(sg*3.6), L4+.1, Z(97.0)-.08), (XW(sg*3.6), t0-.12, Z(97.0)-.08)], .06, 8, 'grey') for sg in (1, -1)]; B.rungs(XI+.95, L4+.3, PA-.1, Z(97.02), 'z-', .4, .33, .14)
    for sg in (1, -1): lookout(B, XW(sg*5.4), t0, Z(95.95), sg*pi/2); bullhorn(B, XW(sg*5.2), t0+.5, Z(94.7), sg*.8, .85)
    # her siren and whistle on the tower's face
    for w_, r0 in ((.9, .15), (-.9, .11)): zz = b[0][1]+.18; B.tube([(XI+w_, t0+.6, zz), (XI+w_, t1+.1, zz)], .05, 6, 'grey'); B.lathe([(r0, 0), (r0, .45), (r0*.6, .52), (r0*1.1, .62), (r0*1.1, 1.0), (0, 1.05)], XI+w_, t1+.1, zz, 'y', 16, 'brass'); B.rod((XI+w_, t1, zz), (XI+w_, t1, zz-.4), .04, 5, 'grey')


# ---- her mast: two legs raking up either side abaft the tower, the platform on their head, the lattice and the pole over it, her radars -----------------------------------
def tripod(out):
    B = P('Mast'); out.append(B); zc = Z(95.95)
    pole(B, (XI, y(124.3), zc), (XI, PA-.1, zc), lambda v: .3, 18)
    for sg in (1, -1):
        a, b = Vector((XW(sg*4.9), L2, Z(98.35))), Vector((XW(sg*1.9), PA-.05, Z(97.15))); at = pole(B, tuple(a), tuple(b), lambda v: .27, 18); B.lathe([(.5, 0), (.5, .06), (.32, .28)], a.x, L2, a.z, 'y', 20, 'grey'); [B.rod(tuple(at(y(h))), (XI, y(h), zc-.9), .06, 7, 'grey') for h in (112.5, 121.0)]
        for h in (103.0, 109.6, 116.0, 122.0): q = at(y(h)); B.lathe([(.29, -.1), (.31, 0), (.29, .1)], q.x, q.y, q.z, 'y', 18, 'grey')
        [B.tube([tuple(at(L2+.5+.36*k)+Vector((-.17, 0, -.24))), tuple(at(L2+.5+.36*k)+Vector((-.17, 0, -.4))), tuple(at(L2+.5+.36*k)+Vector((.17, 0, -.4))), tuple(at(L2+.5+.36*k)+Vector((.17, 0, -.24)))], .013, 4, 'rail') for k in range(27)] if sg > 0 else [B.tube([tuple(at(L2+.1)+Vector((e, 0, -.36))), tuple(at(PA-.1)+Vector((e, 0, -.36)))], .045, 6, 'grey') for e in (-.14, 0, .14)]
    # platform A, carried forward for the fighter directors' dish
    pf = [(6.0, 97.9), (6.0, 95.4), (4.2, 93.4), (4.2, 91.3), (2.6, 90.5)]; o = I(pf); deck_plate(B, o, PA, .1); rails(B, o, PA, every=1.15)
    for sg in (1, -1): B.beam((XW(sg*2.0), PA-.2, Z(98.0)), (XW(sg*2.0), PA-.2, Z(90.7)), .12, .3, 'grey'); B.rod((XW(sg*2.0), PA-.3, Z(91.4)), (XW(sg*2.6), y(119.6), Z(94.9)), .09, 9, 'grey'); B.rod((XW(sg*5.6), PA-.1, Z(97.4)), (XW(sg*2.2), PA-1.6, Z(97.2)), .06, 7, 'grey'); bullhorn(B, XW(sg*5.6), PA-.55, Z(96.0), sg*1.2, .9)
    [B.beam((XW(-5.8), PA-.16, Z(f)), (XW(5.8), PA-.16, Z(f)), .1, .2, 'grey') for f in (97.6, 95.6)]; us.radar_sk2(B, XI, PA, Z(92.0), 1.25); signal12(B, XW(4.6), PA, Z(96.6), 1.3, 1.3); signal12(B, XW(-4.6), PA, Z(96.6), -1.3, 1.3)
    # the lattice between, its platform, her signal yard
    C = [(XW(a), Z(b)) for a, b in ((2.2, 95.4), (2.2, 97.5), (-2.2, 97.5), (-2.2, 95.4))]; [B.tube([(x, PA, z), (XI+(x-XI)*.84, PB, zc+(z-zc)*.9)], .07, 8, 'grey') for x, z in C]; m = (PA+PB)/2
    lv = lambda x, z, t: (XI+(x-XI)*lerp(1, .84, t), lerp(PA, PB, t), zc+(z-zc)*lerp(1, .9, t))
    for (a, b), (c, d) in zip(C, C[1:]+C[:1]):
        for t in (0, .5): B.rod(lv(a, b, t), lv(c, d, t+.5), .032, 5, 'grey'); B.rod(lv(c, d, t), lv(a, b, t+.5), .032, 5, 'grey'); B.rod(lv(a, b, t+.5), lv(c, d, t+.5), .04, 5, 'grey')
    B.rungs(XW(0), PA+.2, PB+.4, Z(97.5), 'z-', .38, .33, .02); o = I([(4.6, 98.3), (4.6, 95.0), (2.6, 93.9)]); deck_plate(B, o, PB, .09, 'dark'); rails(B, o, PB, every=1.1); [B.rod((XW(sg*4.3), PB-.1, Z(f)), lv(XW(sg*2.2), Z(97.5 if f > 96 else 95.4), .6), .045, 6, 'grey') for sg in (1, -1) for f in (98.0, 95.2)]
    zy = Z(98.55); v = PB-.35; hy = 8.6; B.tube([(XI-hy, v+.18, zy), (XI-hy*.5, v+.05, zy), (XI, v, zy), (XI+hy*.5, v+.05, zy), (XI+hy, v+.18, zy)], .085, 9, 'grey'); [B.beam((XW(w), v, zy), (XW(w), v, Z(98.0)), .12, .16, 'grey') for w in (-2.4, 2.4)]
    for q in (-1, 1):
        B.rod((XW(q*4.4), PB+1.0, Z(98.3)), (XI+q*hy*.62, v+.12, zy), .03, 5, 'grey'); B.rod((XW(q*5.8), PA+.05, Z(97.9)), (XI+q*hy*.6, v-.05, zy), .035, 5, 'grey'); B.tube([(XI+q*1.8, v-.1, zy), (XI+q*3.6, v-.45, zy-.05), (XI+q*5.8, v-.38, zy-.05), (XI+q*(hy-.2), v+.12, zy)], .012, 4, 'rail')
        for t in (.98, .8): B.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (.08, .29), (0, .33)], XI+q*hy*t, v+.26, zy, 'y', 12, 'glass'); B.tube([(XI+q*hy*t, v+.12, zy), (XI+q*hy*t, v+.28, zy)], .05, 8, 'grey')
        for t in (.4, .5, .6, .7, .8, .9): B.box(.06, .14, .06, XI+q*hy*t, v-.02, zy, .01, 'dark'); B.rod((XI+q*hy*t, v-.08, zy), (XW(q*(11.0+2.0*(t-.4))), y(98.6), Z(98.4+4.6*(t-.4))), .009, 3, 'rail')
    # the pole: its foot in the lattice, a lookout's step, the surface search set on its arm, her homing beacon, her air search set over all
    zp = Z(97.0); yt = RAD-.05; pole(B, (XI, PA+1.5, zp), (XI, yt, zp), table([(PA, .17), (PB, .16), (yt, .1)]), 14); B.lathe([(.2, 0), (.2, .3), (0, .3)], XI, PB-.05, zp, 'y', 14, 'grey')
    for k in range(int((yt-PB-1)/.38)): h = PB+.4+.38*k; B.tube([(XI-.15, h, zp-.1), (XI-.15, h, zp-.26), (XI+.15, h, zp-.26), (XI+.15, h, zp-.1)], .012, 4, 'rail')
    [B.rod((XI, PC-.4, zp), (XW(q*4.4), PB+.05, Z(f)), .016, 4, 'rail') for q in (-1, 1) for f in (98.2, 95.1)]; o = I([(2.4, 98.0), (2.4, 95.4), (1.5, 94.6)]); deck_plate(B, o, PC, .07, 'dark'); rails(B, o, PC, every=.9, h=.8); [B.rod((XW(q*2.1), PC-.05, Z(f)), (XI, PC-1.1, zp), .035, 5, 'grey') for q in (-1, 1) for f in (97.7, 95.2)]
    radar_sg(B, XI, PC, Z(95.4), 0); [B.lathe([(.4, 0), (.4, .04), (.1, .18)], XI, h, zp, 'y', 14, 'grey') for h in (y(143.6), y(146.6))]; [B.lathe([(.07, 0), (.07, .16), (0, .2)], XI+q*.3, h+.05, zp, 'y', 10, 'glass') for q in (-1, 1) for h in (y(143.6), y(146.6))]
    B.beam((XI, y(153.6), zp-.1), (XI, y(153.6), zp-1.3), .1, .1, 'grey'); B.lathe([(.1, -.1), (.42, 0), (.42, .5), (.1, .6), (0, .6)], XI, y(153.8), zp-1.3, 'y', 20, 'grey'); [B.rod((XI+.55*math.cos(t), y(153.8), zp-1.3+.55*math.sin(t)), (XI+.55*math.cos(t), y(155.8), zp-1.3+.55*math.sin(t)), .014, 4, 'rail') for t in [2*pi*k/10 for k in range(10)]]; [B.tube([(XI+.55*math.cos(t), h, zp-1.3+.55*math.sin(t)) for t in [2*pi*k/20 for k in range(20)]], .018, 4, 'grey', closed=True) for h in (y(153.8), y(155.8))]
    radar_sc(B, XI, RAD, zp, 0); B.tube([(XI, PC, zp-.24), (XI, y(158.0), zp-.24)], .03, 6, 'grey'); B.tube([(XW(2.2), PC, Z(97.8)), (XW(2.2), y(176.0), Z(97.8))], .035, 7, 'grey'); B.lathe([(.07, 0), (.1, .06), (.1, .16), (0, .2)], XW(2.2), y(176.0), Z(97.8), 'y', 10, 'glass'); B.rod((XW(2.2), y(159), Z(97.8)), (XI, y(157.6), zp), .03, 5, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1): w.rod((XW(q*4.6), PB+.1, Z(98.2)), (XW(q*10.4), y(98.8), Z(102.0)), .016, 4, 'rail'); w.rod((XW(q*4.2), PA+.1, Z(91.4)), (XW(q*7.0), L4+1.2, Z(89.2)), .014, 4, 'rail')
    # the whips and the receiving aerials led aft from her mast to her island's end
    A, B = Vector((XI, PC+.9, Z(98.0))), Vector((XW(0), y(98.8), Z(104.2))); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.35*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
    for t in (.07, .93): c = A+(B-A)*t-Vector((0, 4*.35*t*(1-t), 0)); w.push(T(*c)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
