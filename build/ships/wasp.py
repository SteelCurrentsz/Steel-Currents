"""Steel Currents: Naval Battles. USS Wasp (CV-7) as she went to Guadalcanal in August 1942: the last
carrier built inside the Treaty's tonnage, broader to port than to starboard to balance her island,
the first with a lift at her deck's edge; eight open 5-inch at the corners of her flight deck, four
quadruple 1.1-inch before and abaft her island, one quadruple Bofors on her port quarter, and her
Oerlikons in tubs along her galleries.

Everything about her is off the Navy's own booklet of her general plans as corrected on 23 September
1942 (archive.org cv7bogp1942): her lines (wasp_lines.py), her flight deck's outline and lifts, the
gallery deck under it, her hangar's sides with every roller curtain, her island level by level, her
tripod, uptakes and masts and the seat of every gun; the look of them off her photographs of 1942
(navsource.net 020712, 020720 and their fellows). Positions are frames four feet apart (Z), feet of
half-breadth to port and to starboard, feet over her base line (y); her island's are from its own
middle line, 32.7 feet to starboard, port of it positive (I). The game lays her flight deck's
planking, her lifts and her hangar's insides itself."""
from common import *
from hullform import FT
from wasp_lines import L, STATIONS, STERN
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
FD, UND, GAL, GD, G5 = y(80.15), y(78.35), y(75.65), y(73.0), y(68.5)                    # flight deck, its underside, the walks along it, the foot of her gallery deck, the 5-inch platforms
MAIN, FCS, POOP, BOAT = y(52.85), y(61.4), y(60.35), y(78.4)                            # hangar deck, forecastle, poop, the boat platform outboard of her island
L1, L2, L2F, L3, L3F = y(87.65), y(96.65), y(98.4), y(104.23), y(106.2)                 # communication platform, navigating bridge and its raised fore end, their tops
UT, SL, SKY, SHEL, RAD = y(138.1), y(126.7), y(122.5), y(130.5), y(144.2)               # top of her uptakes, searchlights, sky control and its shelter, the radar platform
XI = -32.7*FT


def side_(half, sg): return side([(w*FT, Z(f)) for w, f in half], sg)
def IP(pts): return [(XI+w*FT, Z(f)) for w, f in pts]                                      # places on her island, as they come
def IS(half, sg=1): return IP(half if sg > 0 else [(-w, f) for w, f in half[::-1]])
def I(half): return IP(half+[(-w, f) for w, f in half[::-1] if abs(w) > 1e-6])
def dd(q): return [a for i, a in enumerate(q) if not i or math.dist(a, q[i-1]) > 1e-4]
def edge(sg, f, h=52.85): return L.on(sg).half(Z(f), y(h))                                 # her side there, metres


# half-breadths of her flight deck, port and starboard; of her hangar's outer walls; of the walks along her deck
EP = table([(-4.6, 34.8), (-3.47, 35.2), (0, 37.1), (4.3, 44.2), (33.9, 44.4), (37.5, 46.2), (42.4, 48.8), (53, 51.9), (63.5, 57), (71.4, 60), (104, 60.2), (123, 54.8), (138, 49.2), (154, 43.8), (179.8, 43.7)])
ES = table([(-4.6, 34.4), (-3.47, 34.6), (0, 35.3), (4.3, 40.6), (60.6, 40.2), (60.7, 36), (64, 36), (64.1, 29.8), (67.9, 29.8), (68, 29), (71.2, 24.4), (98.1, 24.4), (98.2, 30.3), (107.5, 30.3), (107.6, 35), (110, 35), (110.1, 44.1), (137.2, 44.1), (138.7, 39.6), (179.8, 39.5)])
WP = table([(8, 32.4), (12.9, 35.3), (25, 40), (37.9, 45.2), (38, 37.3), (53.8, 43.4), (53.9, 49.9), (62, 50.1), (104, 50.2), (138.9, 49.6), (139, 47.2), (154.9, 44.6), (155, 46.8), (168, 41.8), (180, 41)])
WS = table([(8, 31.6), (12.9, 33.3), (25, 36.7), (37.9, 40.2), (38, 39.6), (56, 40.6), (86, 41), (104.9, 41.7), (105, 28.8), (137, 28.8), (137.1, 42.3), (155, 42.2), (168, 41.4), (180, 41)])
def E(sg, f): return (EP if sg > 0 else ES)(f)
def W(sg, f): return (WP if sg > 0 else WS)(f)
def GE(sg, f): return EP(f)-.5 if sg > 0 else (48.9 if 60.8 < f < 110 else ES(f)-.5)        # her gallery deck's outer plating
LIFTS = [(0, 22.0, 74.4, 86.4), (1.7, 22.0, 155.3, 167.3)]                                # (middle, half-breadth, ft), its frames
F0, F1 = -3.47, 177.5

KINDS = {'dp38o': (lambda b, g: light.five38(b, g), 1), 'aa4': us.KINDS['aa4'], 'aa11': us.KINDS['aa11'], 'aa1': light.KINDS['aa1']}
FIVE = {1: [(48.2, 26.9, 1.1), (48.2, 34.0, 1.35), (47.8, 159.4, 1.8), (47.8, 165.5, 2.0)], -1: [(42.6, 26.4, 1.1), (42.6, 33.3, 1.35), (43.5, 159.4, 1.8), (43.5, 165.5, 2.0)]}
# her 1.1-inch: (feet off, frame, floor, rest, tub's radius)
PIANO = [(-43.3, 62.9, FD+.12, -.9, 7.2), (-37.2, 65.6, L1+.05, -.5, 6.6), (-37.2, 105.6, L1+.05, -2.6, 6.6), (-43.3, 108.4, FD+.12, -2.2, 7.6)]
BOF = (54.0, 149.0, GAL+.0, 2.0, 9.0)
TR = 1.6
ROWS = {1: [(63.2, 67.2), (61.8, 63.0), (60.6, 60.3), (60.6, 57.6), (59.2, 54.6), (61.0, 115.0), (60.8, 117.6), (60.4, 120.3), (59.8, 123.5), (59.2, 126.6), (57.8, 129.3), (56.7, 131.9), (55.4, 134.4), (54.6, 137.0), (53.8, 139.6)],
        -1: [(46.1, 54.8), (46.1, 52.2), (46.1, 49.6), (46.1, 47.0), (46.1, 44.4), (46.1, 41.8), (47.4, 136.4), (46.4, 139.0), (45.0, 141.6), (45.0, 144.2), (45.0, 146.8), (45.0, 149.8), (45.0, 152.4)]}
ISL = [76.5, 73.6, 71.0, 68.4]                                                           # and four on the boat platform beside her island
ENDS = [(8.6, .6, FCS, .3), (-8.6, .6, FCS, -.3), (27.4, 172.7, MAIN, 2.7), (-26.8, 172.7, MAIN, -2.7)]

SEATS = []
for sg, s_ in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(FIVE[sg]): SEATS.append(('dp38o', f'Five_{s_}{i+1}', sg*w*FT, G5+.02, Z(f), sg*a))
SEATS.append(('aa4', 'Bofors_1', BOF[0]*FT, BOF[2]+PED+.05, Z(BOF[1]), BOF[3]))
for i, (w, f, v, a, _) in enumerate(PIANO): SEATS.append(('aa11', f'Piano_{i+1}', w*FT, v+.1, Z(f), a))
for sg, s_ in ((1, 'P'), (-1, 'S')):
    for i, (w, f) in enumerate(ROWS[sg]): SEATS.append(('aa1', f'Oerlikon_{s_}{i}', sg*w*FT, GAL+.03, Z(f), sg*(1.2 if f < 90 else 1.8)))
for i, f in enumerate(ISL): SEATS.append(('aa1', f'Oerlikon_I{i}', -47.0*FT, BOAT+.03, Z(f), -1.4))
for i, (w, f, v, a) in enumerate(ENDS): SEATS.append(('aa1', f'Oerlikon_E{i}', w*FT, v+(.75 if f < 100 else .03), Z(f), a))

SHEET = {'main': ['dp38o'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'train': 2.4, 'aa': [
    ('aa4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her one quadruple Bofors, put on her port quarter at Norfolk in June 1942.']),
    ('aa11', '1.1"/75 quad', 28, .4, 2800, 'quad', (-.26, 1.92), ['Her four quadruple 1.1-inch, a pair one over the other at either end of her island.']),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Her Oerlikons, along her galleries, beside her island, on her forecastle and', 'her fantail.'])]}
FIT = dict(seed=7, dense=1.25, bridges=('Island', 'Bridge', 'Fire_Control', 'After_Island'), no=())
_i = XI
VIEWS = {'bow': ((72, 34, 168), (0, 8, 66), 30), 'quarter': ((-84, 38, -180), (0, 8, -58), 30), 'bowp': ((-70, 30, 170), (0, 8, 66), 30), 'port': ((230, 36, 0), (0, 10, 0), 52), 'stbd': ((-230, 28, 0), (0, 10, 0), 52), 'top': ((0, 270, 0), (0, 0, .01), 46),
         'island': ((-52, 40, 58), (_i, 24, 6), 38), 'islandp': ((26, 32, 52), (_i, 24, 8), 38), 'islanda': ((22, 32, -48), (_i, 24, 0), 38), 'top2': ((6, 50, 38), (_i, 34, 8), 30), 'nav': ((8, 25, 40), (_i, 22, 18), 32),
         'fcsl': ((22, 13, 136), (0, 11, 102), 42), 'fwd5': ((46, 17, 92), (12, 13, 68), 40), 'mid': ((62, 14, 10), (14, 11, -12), 50), 'pock': ((-46, 13, -30), (-10, 10, -44), 46), 'stern': ((34, 15, -150), (0, 9, -106), 40), 'under': ((38, -16, -126), (0, -3, -78), 34), 'sides': ((-48, 14, 60), (-12, 12, 30), 46), 'fwd5s': ((-44, 17, 92), (-12, 13, 68), 40)}


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); on_side(out); flight_deck(out); forecastle(out); hangar(out); gallery(out); guns5(out); walks(out); pocket(out); poop(out); beside(out)
    island(out); bridge(out); tripod(out); uptakes(out); after_island(out); crane_(out); rigging(out)
    return out, stand(out, SEATS, KINDS)


def skin(p, sg, lo, hi, mat='grey', n=1, th=.05):
    """Plating stretched between a foot and a head line, both (x to her side, y, z) running aft: its outside, and its back."""
    m = len(lo); V, F = [], []
    for d in (0, th):
        o = len(V); V += [(sg*(lerp(a[0], b[0], k/n)-d), lerp(a[1], b[1], k/n), lerp(a[2], b[2], k/n)) for k in range(n+1) for a, b in zip(lo, hi)]
        for k in range(n):
            for i in range(m-1): q = (o+k*m+i, o+k*m+i+1, o+(k+1)*m+i+1, o+(k+1)*m+i); F.append(q[::-1] if (sg > 0) == (not d) else q)
    p.add(V, F, mat)


def lines1(p, sg, f0, f1, v, w=None, step=1.8, **k):
    """Lifelines along one side of her, frames f0 to f1."""
    n = max(1, round(abs(Z(f0)-Z(f1))/6)); lines_on(p, [(sg*((w(f)*FT if w else edge(sg, f, 61.4 if v > MAIN+1 else 52.85))-.12), Z(f)) for f in [lerp(f0, f1, i/n) for i in range(n+1)]], v, every=step, **k)


def wall_at(sg, f, v, X):
    """A place on a wall that slants fore and aft and leans: `X(f, v)` its half-breadth in metres; its outside is +z."""
    dz = (X(f+.4, v)-X(f-.4, v))/(.8*1.2192); dy = (X(f, v+.3)-X(f, v-.3))/.6; n = Vector((sg, -sg*0-dy*1.0, dz)); n = Vector((sg*1.0, -dy, dz)).normalized(); a = Vector((0, 1, 0)).cross(n).normalized(); b = n.cross(a); M = Matrix.Identity(4)
    for i in range(3): M[i][0], M[i][1], M[i][2] = a[i], b[i], n[i]
    return T(sg*X(f, v), v, Z(f)) @ M


def mesh_light(p, sg, f, h, w, t, x=None):
    """One of the big oval openings in her sides, screened with wire: its coaming, the dark behind it, the mesh. w long, t high, metres."""
    r = min(w, t)/2-.02; o = rrect(-w/2, -t/2, w/2, t/2, r, 6); X = x if callable(x) else (lambda f_, v: x) if x is not None else (lambda f_, v: W(sg, f_)*FT+.004)
    with p.at(wall_at(sg, f, y(h), X)):
        p.add([(a, b, .012) for a, b in o], [tuple(range(len(o)))], 'black'); k = len(o); g = rrect(-w/2-.13, -t/2-.13, w/2+.13, t/2+.13, r+.13, 6)
        p.add([(a, b, .0) for a, b in g]+[(a, b, .07) for a, b in g]+[(a, b, .07) for a, b in o]+[(a, b, .012) for a, b in o], [(i+j*k, (i+1) % k+j*k, (i+1) % k+(j+1)*k, i+(j+1)*k) for j in range(3) for i in range(k)], 'grey')
        n = max(3, round(w/.3))
        for e in (1, -1):
            for i in range(-round(t/.3), n+1):
                a = Vector((-w/2+i*w/n, -t/2)); s = Vector((1, 1)).normalized(); ts = [q for q in [j*.06 for j in range(int(t*1.45/.06)+1)] if (lambda u: abs(u.x) < w/2-.02 and abs(u.y) < t/2 and not (abs(u.x) > w/2-r and abs(u.y) > t/2-r and (abs(u.x)-w/2+r)**2+(abs(u.y)-t/2+r)**2 > r*r))(a+s*q)]
                if len(ts) > 1: u, v_ = a+s*ts[0], a+s*ts[-1]; p.rod((e*u.x, u.y, .03), (e*v_.x, v_.y, .03), .012, 3, 'grey')


# ---- below her waterline ----------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    bilge_keel(K, L, Z(122), Z(63), y=lambda z: y(4.4+4.6*abs((z-Z(92))/(Z(63)-Z(92)))**2.2), d=.75)
    K_.screws(K, [(17.6, 133, 12.6, 20, 159.6, 8.75, [(157.4, 8.6, 17.0), (147.4, 12.0, 24.0)], 5.0)])
    # her rudder: balanced, its fore part under her skeg, hung on the post at frame 164
    rudder(K, [(y(.9), Z(161.3)), (y(5), Z(161.1)), (y(9.0), Z(161.05))], [(y(.9), Z(167.6)), (y(9.0), Z(168.1))], .66)
    rudder(K, [(y(9.0), Z(164.06)), (y(14.4), Z(164.06))], [(y(9.0), Z(168.1)), (y(15.2), Z(168.2))], .62); K.lathe([(.4, 0), (.4, 1.4)], 0, y(12.6), Z(164.3), 'y', 22, 'hull')
    K.side([(Z(160.7), y(11.9)), (Z(161.0), y(9.2)), (Z(164.04), y(9.2)), (Z(164.04), y(13.6))], .5, 0, mat='hull', c=.08)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); F.tube([(0, y(h), Z(L.stem(h))+.02) for h in (1.6, 3, 8, 14, 20, 25, 29, 33, 37, 41, 45, 49, 53, 57, 61.2)], .07, 8, 'hull')
    for sg in (1, -1):
        S = L.on(sg)
        rim = lambda f0, f1, n: F.tube([(sg*(S.edge(z)+.012), L.sheer_at(z)+.012, z) for z in [lerp(Z(f0), Z(f1), i/n) for i in range(n+1)]], .06, 6, 'grey')
        rim(37.4, -2.8, 34); rim(176.2, 37.8, 90)
        for f in (5.4, 6.8, 9.4, 12.4, 14.2, 16.4, 18.4, 20.4, 22.6, 24.8, 26.6, 28.8, 30.4, 32.0, 33.6, 35.0): side_port(F, S, sg, Z(f), y(57.2))
        for f in ([38, 41.2, 45, 47, 48.6, 51.6, 53, 55, 57.6, 58.8, 60.2, 61.4, 64.2, 67, 69.2, 72, 74.2, 76.8, 80, 84, 88.6, 92, 95.4, 99.2, 100.6, 101.8, 104.2, 108, 112.6, 117, 121, 126, 130, 134.2, 137.6, 141.4, 146, 149, 153] if sg > 0 else [38, 40, 42, 44, 45.6, 47, 49, 51.4, 53.4, 55, 56.6, 58, 59.6, 61, 62.6, 65.4, 68.8, 70.4, 73, 75.2, 79, 83, 87.6, 91, 95, 99.8, 102.8, 105.8, 109, 112.4, 116, 120, 124.8, 128.4, 131, 134.2, 138.4, 142.4, 145.6, 149.8]): side_port(F, S, sg, Z(f), y(48.9))
        for f in (147, 149.4, 151.6, 153.6, 155.8, 157.6, 160, 162, 164.2, 166, 171.2, 172.4, 173.4): side_port(F, S, sg, Z(f), y(40.4))
        for f, h0 in ((3.9, 25), (58.4, 24), (104.6, 24), (112.2, 24), (132.4, 24), (169.2, 26)):                # the abandon-ship ladders down her side
            z = Z(f); v = y(h0); h1 = L.sheer_at(z)-.3
            while v < h1: x = S.half(z, v); F.tube([(sg*(x-.02), v, z-.22), (sg*(x+.11), v, z-.22), (sg*(x+.11), v, z+.22), (sg*(x-.02), v, z+.22)], .017, 4, 'rail'); v += .36
        for f in (45.6, 61.6, 78.6, 113.6, 126.6, 141.4, 157.6): x = S.half(Z(f), y(30.4)); F.box(.16, .26, .5, sg*(x+.03), y(30.4), Z(f), .04, 'grey'); F.cube(.06, .13, .15, sg*(x+.1), y(30.4), Z(f)-.1, 'dark')           # her mooring staples
        for f in range(42, 166, 9): z = Z(f); F.tube([(sg*(S.half(z, y(51.8))-.05), y(51.8), z), (sg*(S.half(z, y(51.6))+.1), y(51.5), z), (sg*(S.half(z, y(47.6))+.09), y(47.6), z)], .06, 6, 'grey')
        for f0, f1, h0, h1 in (((132.8, 148.4, 45.0, 45.0), (153.4, 168.2, 52.0, 44.8)) if sg > 0 else ((38.4, 53.0, 45.2, 51.0),)):                                     # her boat and seaplane booms, triced up along her side
            q_ = [(sg*(S.half(lerp(Z(f0), Z(f1), i/8), y(lerp(h0, h1, i/8)))+.24), y(lerp(h0, h1, i/8)), lerp(Z(f0), Z(f1), i/8)) for i in range(9)]; F.tube(q_, .15, 10, 'wood'); [F.cube(.44, .12, .16, q_[k][0]-sg*.12, q_[k][1]-.17, q_[k][2], 'grey') for k in (1, 4, 7)]; F.box(.5, .5, .3, q_[0 if f0 < 40 else 8][0]-sg*.1, q_[0 if f0 < 40 else 8][1], q_[0 if f0 < 40 else 8][2], .05, 'grey')
        for f0, f1 in ((67.0, 74.6), (104.4, 112.0)):                                          # accommodation ladders, triced up under her hangar deck
            z0, z1 = Z(f0), Z(f1); x = lambda z: sg*(S.half(z, y(50))+.42); F.stairs((x(z0), y(50.6), z0), (x(z1), y(51.2), z1), .8); [F.beam((sg*(S.half(e, y(50.4))-.1), y(50.4), e), (x(e)+sg*.4, y(50.5), e), .08, .1, 'grey') for e in (lerp(z0, z1, .1), lerp(z0, z1, .5), lerp(z0, z1, .9))]
        for h, f0, f1, n in ((59.4, 4, 37, 14), (51.2, 38, 168, 40)): F.tube([(sg*(S.half(z, y(h))+.045), y(h), z) for z in [lerp(Z(f0), Z(f1), i/n) for i in range(n+1)]], .05, 5, 'grey')          # her degaussing cable
        # the catapult's outrigger folded under her hangar deck's edge, the sheets of the deck-edge lift's track to port
        x, z = S.half(Z(46.3), y(50)), Z(46.3); F.side([(z-1.5, y(52.4)), (z+1.5, y(52.4)), (z+1.0, y(49.4)), (z-1.0, y(49.4))], .1, sg*(x+.2), mat='grey'); [F.beam((sg*(x+.3), y(52.2), z+e*1.3), (sg*(x+.3), y(49.6), z-e*.8), .1, .12, 'grey') for e in (1, -1)]


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), its edges, what it stands on ------------------
KNEES = (-3.47, 0, 4.3, 33.9, 37.5, 42.4, 53, 63.5, 71.4, 104, 123, 138, 154, 60.6, 60.7, 64, 64.1, 67.9, 68, 71.2, 98.1, 98.2, 107.5, 107.6, 110, 110.1, 137.2, 138.7)
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); F = P('Deck_Edges'); out.append(F); G = P('Deck_Girders'); out.append(G)
    def plate(p, v, mat, inset, wells, f0, f1, up, xs=None):
        fs = {f0, f1, *[f for f in KNEES]}
        for _, _, a, b in wells: fs |= {a, b}
        fs |= {f0+(f1-f0)*i/44 for i in range(1, 44)}; fs = sorted(f for f in fs if f0 <= f <= f1); xs = xs or (lambda f: (-(ES(f)-inset), EP(f)-inset))
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((q for q in wells if q[2] < c < q[3]), None)
            for lo, hi in (((0, 1),) if not hole else ((0, 'a'), ('b', 1))):
                X = lambda k, f: xs(f)[k] if k in (0, 1) else hole[0]-hole[1] if k == 'a' else hole[0]+hole[1]
                V = [(X(lo, a)*FT, v, Z(a)), (X(hi, a)*FT, v, Z(a)), (X(hi, b)*FT, v, Z(b)), (X(lo, b)*FT, v, Z(b))]
                if V[1][0]-V[0][0] < .02: continue
                p.add(V, [(0, 1, 2, 3)[::-1] if up else (0, 1, 2, 3)], mat)
    wl = [(m, h+1.0, a-.3, b+.3) for m, h, a, b in LIFTS]
    plate(D_, FD, 'deck', 0, LIFTS, F0, F1, True); plate(G, UND, 'dark', .3, wl, F0, F1, False)
    plate(G, GD, 'grey', 0, wl, 37.8, 154.8, False, lambda f: (-GE(-1, f), GE(1, f)))                               # the underside of her gallery deck, the ceiling of her hangar
    for sg in (1, -1):
        fs = sorted({F0, F1, *[f for f in KNEES if F0 < f < F1], *[k*6.0 for k in range(1, 30)]}); o = [(sg*E(sg, f)*FT, Z(f)) for f in fs]; o = o[::-1] if sg > 0 else o; F.wall(o, UND-.12, FD-.004, .06, 'grey'); F.tube([(x+sg*.05, FD-.09, z) for x, z in o], .075, 6, 'grey'); F.tube([(x+sg*.03, UND-.08, z) for x, z in o], .05, 5, 'grey')
        f = 1.0
        while f < 176:                                                         # scuppers, the deck-edge lamps' boxes, the arresting gear's sheaves under their hoods
            if not (60 < f < 111 and sg < 0): x = sg*E(sg, f)*FT; F.cube(.08, .14, .4, x+sg*.03, FD-.3, Z(f), 'dark'); F.box(.12, .12, .22, x+sg*.1, FD-.2, Z(f+1.4), .02, 'grey')
            f += 2.9
        for f in (9.4, 14.6, 20, 24.6, 30.7, 35.4, 42.8, 49, 54.8) if sg > 0 else (9.4, 14.6, 20, 24.6, 30.7, 35.4, 42.8, 49, 54.8): x = sg*E(sg, f)*FT; F.lathe([(.55, 0), (.55, .16), (.3, .2), (0, .2)], x+sg*.1, UND-.3, Z(f), 'y', 16, 'grey')
        for f in (165, 159.6, 154.6, 149.6, 144.6, 139.7, 134.6, 129.6, 123.7, 116.4): x = sg*E(sg, f)*FT; F.lathe([(.55, 0), (.55, .16), (.3, .2), (0, .2)], x+sg*.1, UND-.3, Z(f), 'y', 16, 'grey')
    # her ends rolled down across her whole breadth
    n = 9
    def roll(f, f2, drop, xa, xb, xa2, xb2):
        R = []
        for i in range(n+1): t = pi/2*i/n; k = math.sin(t); R.append((lerp(xa, xa2, k), lerp(xb, xb2, k), FD-drop*FT*(1-math.cos(t)), lerp(Z(f), Z(f2), k)))
        e = R[-1]; q = R+[(e[0], e[1], e[2]-.22, e[3]), (xa2, xb2, UND-drop*FT*.55, lerp(Z(f), Z(f2), .5)), (xa, xb, UND-.14, Z(f))]; V = [v for a, b, h, z in q for v in ((a*FT, h, z), (b*FT, h, z))]; m = len(q); fwd = f2 < f; FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(m-1)]
        F.add(V, FF if fwd else [a[::-1] for a in FF], 'grey')
        for s in (0, 1): c = tuple(2*i+s for i in range(m)); F.add(V, [c if (s == 0) == fwd else c[::-1]], 'grey')
        F.tube([(xa2*FT, e[2]-.12, e[3]), (xb2*FT, e[2]-.12, e[3])], .07, 6, 'grey')
        for i in range(1, 16): x = lerp(xa2, xb2, i/16)*FT; F.beam((x, FD-drop*FT*.42, lerp(Z(f), Z(f2), .8)-.0), (x, e[2]-.2, e[3]-.03*(1 if fwd else -1)), .05, .1, 'grey') if False else F.cube(.1, .1, .1, x, e[2]-.12, e[3]+(.06 if fwd else -.06), 'dark')
    roll(F0, -4.62, 3.4, -ES(F0)-.02, EP(F0)+.02, -ES(-4.6), EP(-4.6)); roll(F1, 179.9, 5.0, -39.52, 43.72, -39.4, 43.6)
    # the bents and girders she stands on, where one sees under her
    def bent(f, d):
        z = Z(f); a, b = -(ES(f)-.4), EP(f)-.4; G.slab(a*FT, b*FT, UND-d, UND, z-.05, z+.05, 'grey'); G.slab(a*FT, b*FT, UND-d-.05, UND-d, z-.2, z+.2, 'grey')
        for i in range(1, 14): x = lerp(a, b, i/14)*FT; G.beam((x, UND-d, z), (x, UND-.02, z), .05, .32, 'grey')
    for f in (-2.4, -.4, 1.8, 4.0, 6.0, 7.8): bent(f, 1.15)
    for f in (174.4, 176.2): bent(f, 1.15)
    for x in (-24, -12, 0, 12, 24):
        for f0, f1 in ((-3.2, 8.0), (173.6, 177.2)): G.slab(x*FT-.05, x*FT+.05, UND-.9, UND, Z(f1), Z(f0), 'grey'); G.slab(x*FT-.16, x*FT+.16, UND-.95, UND-.9, Z(f1), Z(f0), 'grey')
    for sg in (1, -1):                                                                                           # the plated knees out from her walls to her deck's edge over the guns and along her bow
        for f in [9.4+2.0*k for k in range(14)]+[156.0+2.0*k for k in range(7)]:
            w = {1: 27.0, -1: 23.3}[sg] if 24 < f < 37 else {1: 25.4, -1: 21.8}[sg] if 155 < f < 168.2 else W(sg, f); e = E(sg, f)
            if e > w+1.2 and f < 172: G.front([(sg*(w-.2)*FT, UND), (sg*(e-.3)*FT, UND), (sg*(e-.3)*FT, UND-.3), (sg*(w-.2)*FT, UND-min(1.9, .3+(e-w)*.12))], .06, Z(f), mat='grey')


# ---- her forecastle, under the fore end of her flight deck ----------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(3.4), y(55.6), 1.25)
    for sg in (1, -1):
        h, w = (sg*2.2, Z(4.0)), (sg*2.35, Z(9.6)); n = 14; F.cable([(lerp(h[0], w[0], i/n), FCS+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*2.35, FCS+.5, Z(10.3))], .085); F.lathe([(.55, 0), (.55, .16), (.38, .28), (.25, .28), (.25, .02), (0, .02)], h[0], FCS, h[1]+.2, 'y', 22, 'grey')
        x, z = sg*2.35, Z(11.0); F.lathe([(a, b) for a, b in ((.95, -.02), (.95, .07), (.76, .12), (.62, .22), (.46, .34), (.42, .7), (.48, .96), (.68, 1.1), (.68, 1.22), (.55, 1.32), (0, 1.34))], x, FCS, z, 'y', 32, 'grey'); [F.beam((x+.45*math.cos(a), FCS+.32, z+.45*math.sin(a)), (x+.5*math.cos(a), FCS+.95, z+.5*math.sin(a)), .07, .07, 'grey') for a in [2*pi*i/8 for i in range(8)]]
        x, z = sg*3.75, Z(10.4); F.lathe([(.62, 0), (.62, .1), (.42, .2), (.3, .5), (.32, .9), (.46, 1.04), (.46, 1.14), (0, 1.16)], x, FCS, z, 'y', 26, 'grey')               # her capstans
        for f in (6.0, 8.0): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .32, .95, xx, FCS+.18, z, .04, 'grey'); F.beam((xx, FCS+.3, z), (xx, FCS+.62, z-.38), .08, .08, 'dark')
        for f, w_ in ((7.9, 19.0), (4.0, 19.0), (-1.2, 9.4)): x = sg*w_*FT; F.tube([(x, FCS, Z(f)), (x, UND-1.1, Z(f))], .2, 16, 'grey'); F.lathe([(.36, 0), (.36, .05), (.2, .3)], x, FCS, Z(f), 'y', 16, 'grey'); F.front([(x-sg*.1, UND-1.1), (x-sg*1.1, UND-1.1), (x-sg*.1, UND-2.2)], .08, Z(f), mat='grey'); F.front([(x+sg*.1, UND-1.1), (x+sg*1.1, UND-1.1), (x+sg*.1, UND-2.2)], .08, Z(f), mat='grey')
        mushroom(F, sg*4.6, FCS, Z(7.0), .38, 1.0); mushroom(F, sg*6.6, FCS, Z(11.8), .42, 1.1); hosereel(F, sg*7.6, FCS, Z(12.0), 0, .44, .7); None
        for f in (1.6, 5.6, 9.4, 16.4): x = edge(sg, f, 61.4); a = math.atan2(edge(sg, f-.5, 61.4)-edge(sg, f+.5, 61.4), -1.22); chock(F, sg*(x-.24), FCS, Z(f), sg*(math.atan2(edge(sg, f+.4, 61.4)-edge(sg, f-.4, 61.4), .98)), 1.1, .44)
        for f in (7.0, 12.0): bitt(F, sg*(edge(sg, f, 61.4)-1.5), FCS, Z(f), sg*(math.atan2(edge(sg, f+.4, 61.4)-edge(sg, f-.4, 61.4), .98)), .18, .64, .92)
        # the gun's bandstand on her stem behind its bulwark
        w_, f, v, _ = ENDS[0 if sg > 0 else 1]; x, z = w_*FT, Z(f); F.lathe([(1.5, 0), (1.5, .66), (1.56, .72), (0, .72)], x, FCS, z, 'y', 30, 'grey'); oerlikon_seat(F, x, FCS+.72, z); [F.locker(x-sg*1.75, FCS, z-.4-.9*k, .8, .85, .42, -sg*pi/2, 'grey') for k in (0, 1)]
        q = [(edge(sg, g, 61.4), Z(g)) for g in (1.4, .6, -.3, -1.1, -1.8, -2.4, -2.9, -3.2)]; lo = [(a-.02, FCS, b) for a, b in q[::-1]]; hi = [(a+.12, FCS+(1.5 if 0 < i < len(q)-1 else .75), b) for i, (a, b) in enumerate(q[::-1])]; hi[-1] = (hi[-1][0], FCS+.1, hi[-1][2]); skin(F, sg, lo, hi); F.tube([(sg*a, b, c) for a, b, c in hi], .045, 5, 'grey'); [F.beam((sg*(a-.1), FCS, b), (sg*(a+.02), FCS+1.3, b), .05, .2, 'grey') for a, b in q[1:-1]]
        # the walls of her forward house: up to her gallery deck back to frame 23, and on inside her gun platforms
        w = [(W(sg, f)*FT, Z(f)) for f in (37.5, 25, 12.9)]; F.wall(side(w, sg), FCS, GD+.02 if False else G5+.02, .05); t = [(W(sg, f)*FT, Z(f)) for f in (22.9, 12.9)]; F.wall(side(t, sg), G5, GD, .05)
        dress(F, w, y(64.6), sg=(sg,), door=((0, .16), (0, .56)), sill=FCS+.18, every=2.6, r=.2); [F.tube([(sg*(a+.03), v, b) for a, b in w], .04, 5, 'grey') for v in (FCS+.05, y(66.2))]
        for f in (14.6, 21.0): x = sg*(W(sg, f)*FT+.34); F.push(T(x, FCS+1.35, Z(f)) @ RZ(-sg*pi/2)); raft_flat(F, 0, 0, 0, 1.5, 3.2, .19); F.pop(); F.locker(sg*(W(sg, f-1.6)*FT+.32), FCS, Z(f-1.7), 1.3, .95, .55, sg*pi/2, 'grey')
        x = sg*(W(sg, 18)*FT+.75); us.paravane(F, x, FCS+.1, Z(18.0), 0); F.rungs(sg*(W(sg, 13.6)*FT), FCS+.2, GD, Z(13.4), 'x+' if sg > 0 else 'x-', .42, .33, .1)
        lines1(F, sg, 22.2, 1.6, FCS); F.stairs((sg*(W(sg, 23)+4.0)*FT, FCS, Z(20.6)), (sg*(W(sg, 23)+4.4)*FT, G5+.02, Z(22.9)), .7)
    z = Z(12.9); a, b = -WS(12.9)*FT, WP(12.9)*FT; F.slab(a, b, FCS, GD, z-.05, z, 'grey'); F.tube([(a, FCS+.05, z+.02), (b, FCS+.05, z+.02)], .04, 5, 'grey')
    for x in (-8.8, -6.2, -3.6, 3.6, 6.2, 8.8): F.port(x, y(65.4), z, 'z+', .19)
    for x in (-7.5, -1.2, 1.2, 7.5): F.door(x, FCS+.18, z, 'z+', .74, 1.65) if abs(x) > 2 else F.port(x, y(66.0), z, 'z+', .19)
    lines_on(F, [(-4.6, Z(-2.6)), (4.6, Z(-2.6))], FCS, every=1.5) if False else None; hatch(F, 0, FCS, Z(3.8), .95, 1.25); hatch(F, 0, FCS, Z(6.4), .95, 1.25); F.cyl(.42, 1.3, 1.2, FCS+.62, Z(5.2), 'x', 20, .03, 'grey'); [F.cube(.06, .7, .5, 1.2+e, FCS+.35, Z(5.2), 'grey') for e in (-.75, .75)]
    [F.tube([(0, FCS, Z(f)), (0, UND-1.1, Z(f))], .12, 12, 'grey') for f in (.2, 4.9, 7.9)]
    a = Z(-3.0); F.tube([(0, FCS, a), (0, FCS+3.4, a+.15)], .045, 8, 'grey')
    # her gallery deck's fore part, out over the forecastle on that house: its walls, its scuttles, the arch before it
    G = P('Fore_Gallery'); out.append(G); o = [(WP(22.9)*FT, Z(22.9)), (WP(8)*FT+.1, Z(8.1)), (-WS(8)*FT-.1, Z(8.1)), (-WS(22.9)*FT, Z(22.9))]; G.prism(o, GD, UND, 'grey', top=False); G.tube([(x*1.003, GD+.04, z_) for x, z_ in o], .05, 5, 'grey')
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; [G.port(sg*lerp(W(sg, 22.9), W(sg, 8)+.3, (22.9-f)/14.8)*FT, y(75.9), Z(f), X, .19) for f in (9.4, 10.8, 12.2, 19.6, 21.4)]; [mesh_light(G, sg, f, 75.6, 2.6 if f < 14 else 2.2, .9, x=lerp(W(sg, 22.9), W(sg, 8)+.3, (22.9-f)/14.8)*FT+.004) for f in (14.4, 17.2)]
    z = Z(8.1)+.01; [G.door(x, GD+.16, z, 'z+', .7, 1.45) for x in (-6.4, -1.6, 6.4)]; [G.cyl(.24, 1.5, x, GD+.85, z+.32, 'y', 14, .05, 'grey') for x in [-9+.62*k for k in range(30)] if min(abs(x-e) for e in (-6.4, -1.6, 6.4)) > .75]          # the gas bottles stood along it
    A = P('Fore_Walk'); out.append(A); a, b = -31.0*FT, 31.8*FT; A.slab(a, b, GD-.02, GD+.04, Z(8.0), Z(6.7), 'dark'); A.slab(a, b, GD-.24, GD-.02, Z(6.8), Z(6.7), 'grey'); lines_on(A, [(b, Z(6.75)), (a, Z(6.75))], GD+.04, every=1.6); [A.rod((x, GD, Z(6.8)), (x, UND-1.0, Z(6.0)), .05, 6, 'grey') for x in (-9, -5.5, -2, 2, 5.5, 9)]


# ---- her hangar's sides ---------------------------------------------------------------------------------------------------------------------
def curtain(p, sg, f0, f1, x=None, h0=53.4, h1=69.0, up=0.0, arch=True):
    """One of her hangar's steel roller curtains, set back in an opening with rounded corners: its coaming, slats, the pilaster of a wide one; `up`, how far it is raised."""
    X = x if x is not None else (W(sg, f0)+W(sg, f1))/2*FT; X2 = (W(sg, f1)-W(sg, f0))*FT if x is None else 0; a = math.atan2(X2, (f1-f0)*1.2192); m = (Z(f0)+Z(f1))/2; w = (f1-f0)*1.2192/math.cos(a); H = y(h1)-y(h0); r = min(1.5, w*.22) if arch else .12
    o = rrect(-w/2, -H/2, w/2, H/2, r, 6); k = len(o); flat = [(q[0], q[1]) if q[1] > 0 else (max(-w/2, min(w/2, math.copysign(w/2, q[0]))), -H/2) for q in o]; o = [q for i, q in enumerate(flat) if not i or math.dist(q, flat[i-1]) > 1e-6]; k = len(o)
    with p.at(T(sg*X, (y(h0)+y(h1))/2, m) @ RY(sg*(pi/2-a))):
        p.add([(u, v, .02) for u, v in o], [tuple(range(k))], 'black' if up else 'grey')
        g = [(u*(1+.24/w), v*(1+.24/H)) for u, v in o]; p.add([(u, v, -.01) for u, v in g]+[(u, v, .13) for u, v in g]+[(u, v, .13) for u, v in o]+[(u, v, .02) for u, v in o], [(i+j*k, (i+1) % k+j*k, (i+1) % k+(j+1)*k, i+(j+1)*k) for j in range(3) for i in range(k)], 'grey')
        s0 = lerp(-H/2, H/2, up); n = max(3, round((H/2-s0)/.23)); half = lambda v: w/2-.03 if v < H/2-r else w/2-r+math.sqrt(max(0, r*r-(v-H/2+r)**2))-.03; dh = (H/2-s0)/n*.42
        for i in range(n): v = lerp(s0, H/2, (i+.5)/n); p.cube(2*half(v+dh), (H/2-s0)/n*.8, .05, 0, v, .045, 'grey')
        if up: p.cube(w-.1, .16, .1, 0, s0, .06, 'grey'); lines_on(p, [], 0) if False else None
        if w > 9: p.cube(.3, H, .16, 0, 0, .08, 'grey'); p.cube(.1, H, .1, 0, 0, .18, 'grey')
        for v in (-H/2+.42, -H/2+.78, -H/2+1.14): p.tube([(-w/2, v, .22), (w/2, v, .22)], .014, 4, 'rail')
        for i in range(max(2, round(w/1.9))+1): u = lerp(-w/2+.05, w/2-.05, i/max(2, round(w/1.9))); p.rod((u, -H/2, .22), (u, -H/2+1.14, .22), .02, 4, 'rail')


CURT = {1: [(39.6, 53.0, .4), (56.8, 61.9, 0), (76.6, 83.0, .5), (88.5, 97.7, 0), (111.6, 117.0, .55), (125.0, 132.4, 0), (140.2, 154.2, .4)],
        -1: [(39.8, 52.8, 0), (57.2, 62.3, .5), (140.8, 153.6, 0)]}
LITTLE = {1: [(66.3, 67.9), (103.4, 104.9)], -1: [(66.3, 67.9), (103.1, 104.6)]}                         # the ladders' ports, each under its own small curtain
MESH = {1: [(63.4, 57.4, 3.1, 1.35), (70.6, 58.2, 3.4, 1.9), (84.4, 59.2, 1.5, 3.4), (86.6, 57.8, 2.6, 1.5), (100.6, 56.6, 2.7, 1.1), (108.6, 56.6, 2.7, 1.1), (119.6, 57.4, 3.0, 1.3), (134.6, 58.4, 2.1, 3.2), (137.4, 58.6, 1.6, 2.7)],
        -1: [(55.4, 57.8, 1.3, 2.9), (64.2, 58.0, 1.3, 2.9), (73.0, 57.8, 1.4, 2.9), (76.0, 57.8, 1.4, 2.9), (81.4, 57.8, 1.6, 3.2), (85.2, 55.6, 2.6, 1.3), (91.8, 54.9, 2.4, 1.0), (96.0, 54.9, 2.4, 1.0), (138.6, 58.0, 1.7, 3.2)]}


def hangar(out):
    A = P('Hangar_Walls'); out.append(A); B = P('Hangar_Fittings'); out.append(B)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; fr = [37.6, 46, 53.8] if sg > 0 else [37.6, 47, 56, 71, 86, 104.9]
        def wall(fs, h0=MAIN-.02, h1=GD+.02):
            for a, b, *_ in CURT[sg]:                                                                        # straight in way of each curtain
                if fs[0] < a and b < fs[-1]: fs = sorted([f for f in fs if not a-.3 < f < b+.3]+[a-.25, b+.25])
            q = side([(W(sg, 38.01 if f < 38 else f)*FT, Z(f)) for f in fs[::-1]], sg); A.wall(q, h0, h1, .06); [A.tube([(x+sg*.012, v, z) for x, z in q], .04, 5, 'grey') for v in (MAIN+.05, y(70.6))]
        wall(fr)
        if sg > 0:
            wall([53.9, 62, 74, 88, 104, 120, 138.9]); wall([139.0, 147, 154.98])
            for f, a, b in ((53.85, 43.4, 49.9), (138.95, 47.2, 49.6), (154.95, 44.6, 46.8)): q = [(a*FT, Z(f)), (b*FT, Z(f))]; A.wall(q if f < 60 else q[::-1], MAIN, GD, .05)
        else: wall([137.1, 147, 154.98])
        # the plated break of her side down from her forecastle to her hangar deck
        x0, x1 = W(sg, 38.0)*FT-.05, edge(sg, 37.6, 61.4); xm = edge(sg, 37.9)+.03; zb = Z(37.62); q_ = [(sg*x0, MAIN), (sg*xm, MAIN), (sg*(x1-.01), FCS), (sg*(x1-.01), G5), (sg*x0, G5)]; A.front(q_ if sg > 0 else q_[::-1], .06, zb-.02, mat='grey')
        fw_ = [37.62, 37.9, 38.3, 38.8, 39.4, 40.1, 40.9, 41.7]; hw_ = lambda f: lerp(61.4, 52.9, math.sin(pi/2*min(1, (f-37.62)/4.08))**.8); skin(B, sg, [(edge(sg, max(f, 37.7))-.02, MAIN, Z(f)) for f in fw_], [(L.on(sg).half(Z(f), y(hw_(f)))-.02, y(hw_(f)), Z(f)) for f in fw_], n=5); B.tube([(sg*(L.on(sg).half(Z(f), y(hw_(f)))-.02), y(hw_(f)), Z(f)) for f in fw_], .05, 5, 'grey')
        B.stairs((sg*(xm-1.2), MAIN, Z(41.2)), (sg*(xm-1.0), FCS, Z(37.7)), .7)
        for f0, f1, up in CURT[sg]: curtain(A, sg, f0, f1, up=up)
        for f0, f1 in LITTLE[sg]: curtain(A, sg, f0, f1, h1=61.8, up=.45, arch=True); x = sg*(W(sg, f0)*FT+.75); B.slab(x-.65, x+.65, MAIN-.1, MAIN, Z(f1)-.3, Z(f0)+.3, 'grey'); lines_on(B, [(x+sg*.6, Z(f1)-.2), (x+sg*.6, Z(f0)+.2)], MAIN, every=1.2)
        for f, h, w_, t in MESH[sg]: mesh_light(B, sg, f, h, w_, t)
        busy = [(a-.7, b+.7) for a, b, _ in CURT[sg]]+[(a-.6, b+.6) for a, b in LITTLE[sg]]+[(f-w_*.41-.5, f+w_*.41+.5) for f, _, w_, _ in MESH[sg]]+[(52.4, 54.8)]+([(104.4, 137.6)] if sg < 0 else [(138, 140)]); clear = lambda f, r=.0: not any(a-r < f < b+r for a, b in busy)
        n = 0; f = 39.4
        while f < 154:                                                        # what is left of her walls: scuttles, doors, stiffeners, pipes, rungs
            if clear(f):
                k = n % 7; x = W(sg, f)*FT
                if k in (0, 2, 4): B.port(sg*x, y(60.2), Z(f), X, .19); B.port(sg*x, y(67.4), Z(f), X, .17) if k != 2 else None
                elif k in (1, 5): B.beam((sg*(x+.05), MAIN+.1, Z(f)), (sg*(x+.05), y(70.4), Z(f)), .1, .12, 'grey')
                elif k == 3 and clear(f, .3): B.door(sg*x, MAIN+.18, Z(f), X, .76, 1.7)
                else: B.rungs(sg*x, MAIN+.4, GD-.3, Z(f), X, .42, .33, .1)
                n += 1
            f += 1.15
        # stowed along them: floats, hoses, the small platforms at the ladders' heads
        for f, h in (((64.8, 65.6), (73.2, 64.8), (86.6, 65.2), (99.4, 63.6), (107.2, 64.4), (119.6, 65.2)) if sg > 0 else ((55.4, 66.4), (64.2, 66.4), (73.0, 65.6), (89.0, 62.0))): x = sg*(W(sg, f)*FT+.3); B.push(T(x, y(h), Z(f)) @ RZ(-sg*pi/2)); raft_flat(B, 0, 0, 0, 1.6, 2.7, .19); B.pop(); [B.beam((sg*(W(sg, f)*FT-.05), y(h)-.84, Z(f)+e), (sg*(W(sg, f)*FT+.55), y(h)-.84, Z(f)+e), .06, .09, 'grey') for e in (-.9, .9)]
        for f in ((55.6, 64.8, 74.6, 87.0, 101.8, 109.8, 122.8, 135.8) if sg > 0 else (54.4, 63.6, 71.4, 87.4)): hosereel(B, sg*(W(sg, f)*FT+.42), MAIN+.0, Z(f), sg*pi/2, .4, .55) if edge(sg, f)-W(sg, f)*FT > .5 else None
        if sg > 0:                                                         # the ledge her hull makes forward where her walls stand in
            lines1(B, 1, 53.6, 41.8, MAIN); lines1(B, 1, 154.6, 139.4, MAIN); [bitt(B, edge(1, f)-.7, MAIN, Z(f), 0, .18, .64, .92) for f in (44.8, 143.0, 151.6)]; [chock(B, edge(1, f)-.24, MAIN, Z(f), 0, 1.1, .44) for f in (43.0, 49.6, 145.0)]
        # the gangways hung under her gallery deck, each with its ladder
        for f0, f1, h in (((62.4, 66.8, 64.0), (68.6, 75.4, 64.6), (86.2, 88.0, 63.4), (99.0, 110.6, 63.2), (137.2, 138.6, 64.4)) if sg > 0 else ((60.0, 66.0, 63.6), (68.4, 74.6, 63.6), (138.6, 140.4, 64.4))):
            x = W(sg, (f0+f1)/2)*FT; c = side([(x, Z(f1)), (x+1.15, Z(f1)), (x+1.15, Z(f0)), (x, Z(f0))], sg); deck_plate(B, c, y(h), .08, 'dark'); lines_on(B, [(sg*(x+1.1), Z(f1)), (sg*(x+1.1), Z(f0))], y(h), every=1.5); [bracket(B, (sg*x, Z(q)), (sg*(x+1.05), Z(q)), y(h)-.08, .8, .05) for q in (f0+.2, (f0+f1)/2, f1-.2)]; [B.rod((sg*(x+1.1), y(h), Z(q)), (sg*(x+1.1), GD, Z(q)), .03, 5, 'grey') for q in (f0+.1, f1-.1)]
            B.stairs((sg*(x+.6), y(h), Z(f0+.4)), (sg*(x+.6), GD, Z(f0+2.2) if f1-f0 > 3 else Z(f0+1.4)), .55)
        for f in ((93.2, 107.4) if sg > 0 else (100.6,)):                                                 # a whaleboat hung at her side under the gallery
            x = sg*(W(sg, f)*FT+1.75); v = y(58.2); B.whaleboat(x, v, Z(f), yaw=0, cover=True, gripes=(-2.4, 2.4))
            for e in (-2.7, 2.7): B.beam((sg*W(sg, f)*FT, GD-.14, Z(f)+e), (x+sg*.5, GD-.14, Z(f)+e), .14, .2, 'grey'); B.rod((x, GD-.1, Z(f)+e), (x, v+1.1, Z(f)+e), .02, 4, 'rail'); B.cube(.14, .3, .16, x, GD-.4, Z(f)+e, 'dark')
        # wall cranes for stores, folded back
        for f in ((58.0, 126.0) if sg > 0 else (61.0,)): x = sg*(W(sg, f)*FT+.35); z = Z(f+4.6); B.tube([(x, y(62.4), z), (x, y(69.8), z)], .09, 10, 'grey'); B.beam((x, y(69.4), z), (x+sg*.1, y(69.4), z+3.4), .12, .2, 'grey') if False else B.beam((x, y(69.6), z), (x, y(69.6), z-2.6), .12, .2, 'grey'); B.rod((x, y(64), z), (x, y(69.4), z-2.2), .05, 6, 'grey')


# ---- her gallery deck, slung between her flight deck and her hangar --------------------------------------------------------------------------
def gallery(out):
    A = P('Gallery'); out.append(A)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; fs = [37.8, 42.4, 53, 63.5, 71.4, 84, 95, 104, 113, 123, 131, 138, 146, 154.8] if sg > 0 else [37.8, 45, 53, 60.6, 60.7, 67, 78, 90, 103, 110.0, 110.1, 118, 128, 137.2, 138.7, 147, 154.8]
        q = side([(GE(sg, f)*FT, Z(f)) for f in fs[::-1]], sg); A.wall(q, GD-.02, UND-.1, .05); [A.tube([(x+sg*.012, v, z) for x, z in q], .045, 5, 'grey') for v in (GD+.02,)]
        for f in (37.8, 154.8):                                              # its ends, over her gun platforms
            a = -GE(-1, f)*FT; b = GE(1, f)*FT; z = Z(f); A.slab(a, b, GD, UND-.02, z-.04, z+.04, 'grey') if sg > 0 else None
            i_ = {(1, 37.8): 27, (-1, 37.8): 23.3, (1, 154.8): 25.4, (-1, 154.8): 21.8}[sg, f]; a, b = sorted((sg*i_*FT, sg*W(sg, 38.05 if f < 50 else 154.75)*FT)); A.slab(a, b, G5-.12, GD+.02, z-.03, z+.03, 'grey'); A.door(sg*(i_+3.0)*FT, G5+.12, z+(.03 if f < 50 else -.03), 'z+' if f < 50 else 'z-', .72, 1.2)
        f = 39.0
        while f < 153:
            x = GE(sg, f)*FT
            if not (sg < 0 and 58 < f < 111): A.port(sg*x, y(74.6), Z(f), X, .17) if int(f) % 3 else A.door(sg*x, GAL+.12, Z(f), X, .66, .74) if False else A.beam((sg*(x+.04), GD, Z(f)), (sg*(x+.04), UND-.2, Z(f)), .08, .12, 'grey')
            f += 1.7
        for f in [40+2.3*k for k in range(50)]:                                     # brackets from her side out to its foot
            w, e = W(sg, f), GE(sg, f)
            if e-w > 2.2 and not (sg < 0 and 104.4 < f < 137.6): A.front([(sg*(w-.05)*FT, GD), (sg*(e-.1)*FT, GD), (sg*(e-.1)*FT, GD-.2), (sg*(w-.05)*FT, GD-min(1.5, .3+(e-w)*FT*.55))], .06, Z(f), mat='grey')


# ---- the platforms of her 5-inch, four at the corners of her flight deck ----------------------------------------------------------------
def guns5(out):
    A = P('Gun_Platforms'); out.append(A)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; pt = sg > 0
        for fw in (1, 0):
            half = ([(27, 37.75), (43.5, 37.75), (43.5, 36.8), (54.4, 35.0), (54.4, 24.6), (46.2, 23.0), (38.6, 22.9), (27, 24.9)] if pt else [(23.3, 37.75), (40.3, 37.75), (40.3, 36.8), (48.8, 35.2), (48.8, 24.6), (43.4, 23.6), (36.2, 22.9), (23.3, 24.9)]) if fw else ([(25.4, 168.0), (55.2, 168.0), (55.2, 155.0), (25.4, 155.0)] if pt else [(21.8, 168.0), (49.6, 168.0), (49.6, 155.0), (21.8, 155.0)])
            guns = (0, 1) if fw else (2, 3); o = side_(half, sg); deck_plate(A, o, G5, .12); W0 = half[4 if fw else 2][0]; fa, fb = (35.0, 24.6) if fw else (168.0, 155.0)
            hol = []
            for k in guns:                                                       # the rounded wings hinged out abreast each gun, its working circle, its ring
                w, f, _ = FIVE[sg][k]; x, z = sg*w*FT, Z(f); R = 9.0*FT; hol.append((x, z, R+.05)); d = max(-1, min(1, (W0-w)/9.0)); t = math.acos(d); c = [(x+sg*R*math.cos(a), z+R*math.sin(a)) for a in [lerp(-t, t, i/14) for i in range(15)]]; c = c if sg > 0 else c[::-1]; deck_plate(A, c, G5+.004, .1); lines_on(A, [(x+sg*(R-.06)*math.cos(a), z+(R-.06)*math.sin(a)) for a in [lerp(-t, t, i/14) for i in range(15)]], G5, every=1.3)
                [A.front([(sg*(W0-.1)*FT, G5-.1), (sg*((W0-.1)*FT+q_), G5-.1), (sg*((W0-.1)*FT+q_), G5-.22), (sg*(W0-.1)*FT, G5-.7)], .05, z+e, mat='grey') for e, q_ in ((-1.4, R*.86-(W0-w)*FT), (0, R-(W0-w)*FT-.05), (1.4, R*.86-(W0-w)*FT)) if q_ > .2]
                A.lathe([(1.62, -.02), (1.62, .012), (0, .012)], x, G5, z, 'y', 40, 'grey'); A.tube([(x+3.6*math.cos(a)*1.0, G5+.008, z+3.6*math.sin(a)) for a in [2*pi*i/48 for i in range(48)] if abs(x+3.6*math.cos(a)) < W0*FT-.1 and abs(x+3.6*math.cos(a)) > (half[-1][0] if fw else half[0][0])*FT+.1], .012, 3, 'white') if False else None
            rails(A, [(sg*(W0*FT-.06), Z(fa)), (sg*(W0*FT-.06), Z(fb))], G5, holes=hol, closed=False, every=1.6)
            if fw: lines_on(A, [(sg*(half[3][0]*FT-.06), Z(fa)), (sg*(half[2][0]*FT-.06), Z(36.7))], G5, every=1.3); lines_on(A, [(sg*(half[4][0]*FT-.06), Z(fb)), (sg*(half[5][0]*FT-.05), Z(half[5][1]+.1))], G5, every=1.3)
            # the plating of her side carried up to it, its flare, the knees under its edge
            if fw: fs = [37.62, 35, 32, 29, 26.5, 24.6, 23.6, 22.9]; lo = [(edge(sg, f, 61.4), FCS, Z(f)) for f in fs[::-1]]; hi = [(edge(sg, f, 61.4)+.12, G5-.1, Z(f)) for f in fs[::-1]]; hi[0] = (hi[0][0], FCS+.6, hi[0][2]); hi[1] = (hi[1][0], y(66.4), hi[1][2]); hi[2] = (hi[2][0], y(68.0), hi[2][2])
            else:
                fs = [155, 157, 159.5, 162, 164.5, 166.4, 168.0]; pw = lambda f: lerp(50.7, 48.4, (f-155)/13) if pt else lerp(45.5, 44.6, (f-155)/13)
                lo = [(edge(sg, f), MAIN, Z(f)) for f in fs]; mi = [(pw(f)*FT, POOP, Z(f)) for f in fs]; hi = [((pw(f)+1.2)*FT, G5-.1, Z(f)) for f in fs]; skin(A, sg, lo, mi, n=2); skin(A, sg, mi, hi); lo = mi; A.tube([(sg*(a+.012), b, c) for a, b, c in mi], .045, 5, 'grey')
                q_ = [(sg*(W(sg, 154.9)*FT-.1), MAIN), (sg*edge(sg, 155), MAIN), (sg*pw(155)*FT, POOP), (sg*(pw(155)+1.2)*FT, G5), (sg*(W(sg, 154.9)*FT-.1), G5)]; A.front(q_ if sg > 0 else q_[::-1], .06, Z(155.0)+.02, mat='grey')
            if fw: skin(A, sg, lo, hi)
            for f in ([35.2, 33, 30.8, 28.6, 26.4, 24.7] if fw else [167.6, 165.4, 163.2, 161, 158.8, 156.6, 155.2]):
                w = (edge(sg, f, 61.4)+.1 if fw else (pw(f)+1.1)*FT); e = W0*FT
                if e-w > .3: A.front([(sg*(w-.05), G5-.1), (sg*(e-.05), G5-.1), (sg*(e-.05), G5-.3), (sg*(w-.05), G5-.3-(e-w)*.9)], .06, Z(f), mat='grey')
            v = y(65.0); fm = 30.0 if fw else 162.4; XP = (lambda f_, v_: edge(sg, f_, 61.4)+lerp(.0, .12, (v_-FCS)/(G5-FCS))+.006) if fw else (lambda f_, v_: (pw(f_)+1.2*(v_-POOP)/(G5-POOP))*FT+.006 if v_ > POOP else lerp(edge(sg, f_), pw(f_)*FT, (v_-MAIN)/(POOP-MAIN))+.006); mesh_light(A, sg, fm, 65.2, 2.7, 1.25, x=XP)
            for f in ((25.8, 27.2, 33.4, 35.6) if fw else (156.4, 158.6, 165.0, 166.8)): A.push(wall_at(sg, f, y(65.4), XP)); A.port(0, 0, 0, 'z+', .19); A.pop()
            for f in () if fw else (156.6, 159, 161.4, 163.8, 166.2): A.push(wall_at(sg, f, y(57.0), XP)); A.port(0, 0, 0, 'z+', .19); A.pop()
            # the walls behind her guns up to her flight deck, their doors to the hoists; ready boxes against them
            wi = half[-1][0] if fw else half[0][0]; q = side([(wi*FT, Z(f)) for f in ((37.8, 24.9) if fw else (168.0, 155.0))], sg); A.wall(q, G5, UND-.02, .05); [A.door(sg*wi*FT, G5+.12, Z(e), X, .74, 1.6) for e in ((26.0, 30.4, 35.8) if fw else (156.4, 161.4, 166.6))]
            for e in ((27.6, 29.0, 32.0, 33.6) if fw else (158.0, 159.6, 163.0, 164.6)): A.locker(sg*(wi*FT+.32), G5, Z(e), 1.4, 1.35, .55, sg*pi/2, 'grey')
            if fw: r = side([(wi*FT, Z(24.95)), ((W(sg, 22.9))*FT, Z(22.95))], sg); A.wall(r if True else r[::-1], G5, UND-.02, .05)
            f = 30.2 if fw else 162.4; five_drill(A, sg*(wi+9)*FT, G5, Z(f)) if 'five_drill' in globals() else None; hosereel(A, sg*(wi+4)*FT, G5, Z(f)-2.4, sg*pi/2, .42, .6)
            for e in ((23.9, 36.4) if fw else (155.6, 167.4)): A.stairs((sg*(E(sg, e)-1.2)*FT, G5, Z(e)-(.9 if e in (36.4, 155.6) else -.9)*(1 if e != 155.6 else -1)), (sg*(E(sg, e)+2.6)*FT, GAL, Z(e)+(.0 if e in (23.9, 155.6) else 0)), .6) if False else A.stairs((sg*(E(sg, e)+1.4)*FT, G5, Z(e+(1.5 if e in (23.9, 155.6) else -1.5))), (sg*(E(sg, e)+1.6)*FT, GAL, Z(e+(-.6 if e in (23.9, 155.6) else .8))), .62)


# ---- the walks along her flight deck and the Oerlikons in them ----------------------------------------------------------------------------
def lane(sg): return lambda f: E(sg, f)+(4.4 if sg > 0 else 4.2)


def walk(A, sg, f0, f1, out_, holes=(), v=GAL):
    """A gallery from frame f0 aft to f1, `out_(f)` its outer edge, ft: its plates, the knees that carry it out from her gallery deck, its lifelines."""
    fs = sorted({f0, f1, *[k for k in KNEES if f0 < k < f1], *[f0+(f1-f0)*i/max(2, round((f1-f0)/3)) for i in range(1, max(2, round((f1-f0)/3)))]}); fs = [f for i, f in enumerate(fs) if not i or f-fs[i-1] > .2]
    a = [(sg*(GE(sg, f)-.1)*FT, Z(f)) for f in fs]; b = [(sg*out_(f)*FT, Z(f)) for f in fs]
    for i in range(len(fs)-1): q = [a[i], b[i], b[i+1], a[i+1]]; deck_plate(A, q if sg > 0 else q[::-1], v, .07, 'dark', edge=False)
    A.tube([(x, v-.04, z) for x, z in b], .055, 5, 'grey'); rails(A, [(x-sg*.04, z) for x, z in b], v, holes=holes, closed=False, every=1.7)
    f = f0+.6
    while f < f1-.2: g, e = GE(sg, f)*FT, out_(f)*FT; A.front([(sg*(g-.05), v-.07), (sg*(e-.05), v-.07), (sg*(e-.05), v-.2), (sg*(g-.05), v-.85)], .05, Z(f), mat='grey'); f += 2.4


def walks(out):
    A = P('Galleries'); out.append(A)
    for sg in (1, -1):
        hol = [(sg*w*FT, Z(f), TR+.12) for w, f in ROWS[sg]]+([(BOF[0]*FT, Z(BOF[1]), BOF[4]*FT+.1)] if sg > 0 else [])
        runs_ = [(38.0, 154.6)] if sg > 0 else [(38.0, 60.4), (110.4, 154.6)]
        for f0, f1 in runs_: walk(A, sg, f0, f1, lane(sg), holes=hol); [lines_on(A, [(sg*(GE(sg, e)+.2)*FT, Z(e)), (sg*lane(sg)(e)*FT, Z(e))], GAL, every=1.2) for e in ((f0, f1) if sg > 0 else (f1,) if f0 < 50 else (f0, f1))]
        for i, (w, f) in enumerate(ROWS[sg]):
            x, z = sg*w*FT, Z(f); a = 1.15; a0, a1 = (-a, a) if sg > 0 else (pi-a, pi+a); deck_plate(A, ring_of(x, z, TR, n=30), GAL+.012, .1); shield(A, ring_of(x, z, TR, a0, a1, 18), GAL-.1, GAL+1.16, every=1.0); oerlikon_seat(A, x, GAL+.012, z); g = GE(sg, f)*FT
            A.lathe([(TR-.05, -.1), (.55, -.62), (0, -.62)], x, GAL, z, 'y', 26, 'grey'); A.rod((x+sg*.3, GAL-.55, z), (sg*(g-.05), GD+.06, z), .07, 7, 'grey')
            i_ = g-.1; q = side([(i_, z-1.0), (abs(x)-TR*.7, z-1.0), (abs(x)-TR*.7, z+1.0), (i_, z+1.0)], sg); deck_plate(A, q, GAL+.004, .08, 'dark', edge=False); A.locker(sg*(E(sg, f)+.55)*FT, GAL, z+1.05, .8, .85, .34, sg*pi/2, 'grey')
        for (w0, f0), (w1, f1) in zip(sorted(ROWS[sg], key=lambda q: q[1]), sorted(ROWS[sg], key=lambda q: q[1])[1:]):              # the webs that close the gaps between them
            if f1-f0 < 3.6: x = sg*((w0+w1)/2*FT+.55); m = Z((f0+f1)/2); A.slab(x-.03, x+.03, GAL-.1, GAL+1.16, m-.5, m+.5, 'grey'); A.beam((x, GAL+1.17, m-.5), (x, GAL+1.17, m+.5), .08, .06, 'grey')
        f = 39.2
        while f < 154:                                                                       # hoses, nets, floats and ready boxes where no gun stands
            e = lane(sg)(f)*FT
            if any(a+1 < f < b-1 for a, b in runs_) and all(math.hypot(sg*e-x, Z(f)-z) > r+1.3 for x, z, r in hol):
                k = int(f*7) % 5
                if k in (0, 1): netbasket(A, sg*(e+.42), GAL-.05, Z(f), 2.7, .66, .72, 0)
                elif k == 2: hosereel(A, sg*(e-.62), GAL, Z(f), sg*pi/2, .4, .55)
                elif k == 3: A.push(T(sg*(e+.3), GAL+.35, Z(f)) @ RZ(-sg*pi/2)); raft_flat(A, 0, 0, 0, 1.4, 2.5, .17); A.pop()
                else: A.locker(sg*(e-.6), GAL, Z(f), 1.3, .95, .5, sg*pi/2, 'grey')
            f += 2.5
        for f in (44.0, 51.0, 71.0, 84.0, 95.0, 110.0, 144.0, 153.4) if sg > 0 else (39.2, 57.6, 112.6, 122.0, 132.0, 153.8): x = sg*E(sg, f)*FT; A.stairs((x+sg*.5, GAL, Z(f)-1.0), (x+sg*.5, FD-.12, Z(f)+.8), .6)         # up to her flight deck
        for f, h in ((78.0, 10.6), (106.0, 10.6)) if sg > 0 else ((118.0, 10.2), (128.0, 10.2)): whip9(A, sg*(lane(sg)(f)+.6)*FT, GAL-.1, Z(f), h); A.box(.5, .3, .5, sg*(lane(sg)(f)+.6)*FT, GAL-.2, Z(f), .04, 'grey')
    # the quadruple Bofors on her port quarter, its director's tub before it
    w, f, v, _, r = BOF; x, z = w*FT, Z(f); wing_quad(A, x, z, v+.02, r*FT, (-pi, 1.0), n=10, h=1.5, cone=1.6); deck_plate(A, [(GE(1, f)*FT-.1, z-1.8), (x, z-1.8), (x, z+1.8), (GE(1, f)*FT-.1, z+1.8)], v+.012, .1, edge=False)
    for e in (-1.9, 1.9): A.tube([(edge(1, f)-.25, MAIN, z+e*.9), (x+.7, v-.95, z+e*.5)], .13, 10, 'grey'); A.lathe([(.3, 0), (.3, .06), (.14, .24)], edge(1, f)-.25, MAIN, z+e*.9, 'y', 14, 'grey')
    # the light directors in their own tubs
    for sg, f in ((1, 143.4), (1, 69.8), (1, 112.4), (-1, 57.4), (-1, 134.0)): x, z = sg*(lane(sg)(f)+1.4)*FT, Z(f); tub(A, x, GAL+.35, z, .86, 1.0, n=20, floor=.1, cone=.9); mk51(A, x, GAL+.36, z, sg*1.4); A.beam((sg*(GE(sg, f)-.1)*FT, GAL-.1, z), (x, GAL-.1, z), .2, .2, 'grey')
    # the deck-edge lift, stowed: its two arms folded up on their pins at her hangar deck, the T they carry laid along under the walk, the long housing of its cylinder over the curtain
    arm = [((W(1, f)*FT+.42), Z(f)) for f in (39.0, 53.35)]
    for x, z in arm:
        A.side([(z-.34, MAIN), (z+.34, MAIN), (z+.2, MAIN+.75), (z-.2, MAIN+.75)], .5, x, mat='grey'); A.cyl(.17, .72, x, MAIN+.5, z, 'x', 18, .02, 'dark'); A.beam((x, MAIN+.5, z), (x, GD-1.0, z), .3, .42, 'grey'); [A.beam((x+.16, MAIN+.6, z+e), (x+.16, GD-1.0, z+e), .05, .05, 'grey') for e in (-.19, .19)]; [A.beam((x-.02, lerp(MAIN+.8, GD-1.2, t), z-.24), (x-.02, lerp(MAIN+.8, GD-1.2, t), z+.24), .36, .05, 'grey') for t in (.1, .3, .5, .7, .9)]
        A.cyl(.26, .3, x, GD-.95, z, 'x', 20, .03, 'grey'); A.cyl(.15, .62, x+.05, GD-.95, z, 'x', 16, .02, 'dark')
    a, b = (Vector((x+.2, GD-.95, z)) for x, z in arm); d = (b-a).normalized(); A.beam(tuple(a-d*.9), tuple(b+d*.9), .26, .5, 'grey'); [A.beam(tuple(a+(b-a)*t+Vector((.14, -.24, 0))), tuple(a+(b-a)*t+Vector((.14, .24, 0))), .05, .08, 'grey') for t in [i/12 for i in range(13)]]; [A.beam(tuple(a-d*.9+Vector((.02, e, 0))), tuple(b+d*.9+Vector((.02, e, 0))), .34, .05, 'grey') for e in (-.26, .26)]
    a, b = (Vector((W(1, f)*FT+.3, GD-.36, Z(f))) for f in (40.6, 52.6)); A.tube([tuple(a), tuple(b)], .27, 16, 'grey'); [A.tube([tuple(a+(b-a)*t-(b-a).normalized()*.06), tuple(a+(b-a)*t+(b-a).normalized()*.06)], .33, 16, 'grey') for t in (.01, .25, .5, .75, .99)]
    # her landing signalmen's platform to port aft, its screen
    x, z = EP(174)*FT+.15, Z(174.6); A.slab(x, x+1.7, FD-.42, FD-.34, z-1.0, z+1.0, 'dark'); A.beam((x+1.6, FD-.36, z-1.0), (x+1.6, FD-.36, z+1.0), .06, .1, 'grey'); [A.rod((x+1.6, FD-.4, z+e), (x-.2, UND-.7, z+e), .045, 6, 'grey') for e in (-.9, .9)]; [A.rod((x+e, FD-.34, z+1.0), (x+e, FD+1.5, z+1.0), .02, 5, 'grey') for e in (.05, .85, 1.65)]; A.slab(x+.05, x+1.65, FD-.2, FD+1.5, z+.985, z+1.0, 'canvas')
    lines_on(A, [(x+1.6, z-3.4), (x+1.6, z-1.2)], FD-.38, h=.7, every=1.0) if False else None


# ---- her boats' pockets, let into her starboard side abaft her island -------------------------------------------------------------------------
def pocket(out):
    B = P('Boat_Bays'); out.append(B); wi = 28.8*FT; f0, f1 = 104.9, 137.1; q = side([(wi, Z(f1)), (wi, Z(f0))], -1); B.wall(q, MAIN, GD+.02, .05); [B.tube([(x-.012, v, z) for x, z in q], .04, 5, 'grey') for v in (MAIN+.05, y(70.6))]
    for f in (f0, f1): wo = W(-1, f0-.05 if f == f0 else f1+.05)*FT; B.slab(-wo, -wi, MAIN, GD, Z(f)-.03, Z(f)+.03, 'grey')
    e = lambda f: -(edge(-1, f)-.3)
    for f0_, f1_, up in ((106.8, 111.6, .4), (113.6, 118.2, 0), (122.4, 126.4, 0), (127.4, 131.4, 0), (132.4, 136.2, .35)): curtain(B, -1, f0_, f1_, x=wi, h1=67.6, up=up)
    for f, e_ in ((105.0, 1), (120.6, -1), (121.6, 1), (137.0, -1)): B.side([(Z(f), GD), (Z(f)-e_*1.6, GD), (Z(f)-e_*.4, y(69.0)), (Z(f)-e_*.4, y(57)), (Z(f)-e_*1.0, MAIN), (Z(f), MAIN)], .1, e(f), mat='grey')          # the plated corners of the openings
    B.slab(e(121)-.05, -wi, MAIN, GD, Z(121.4), Z(120.8), 'grey'); B.door(e(121)-.05, MAIN+.18, Z(121.1), 'x-', .6, 1.6) if False else None; B.rungs(e(121)-.05, MAIN+.4, GD-.3, Z(121.1), 'x-', .42, .33, .1)
    X = -36.2*FT; v = MAIN+.7
    us.launch(B, X, v, Z(114.0), 15.2, 3.3, 1.7, cabin=True); us.launch(B, X, v, Z(129.8), 15.2, 3.4, 1.7); us.launch(B, X, v+2.5, Z(129.8), 15.2, 3.4, 1.7, cover=True)
    for f, hs in ((114.0, (0,)), (129.8, (0, 2.5))):
        for q in (-4.4, 0, 4.4): B.side([(Z(f)+q-.12, MAIN), (Z(f)+q+.12, MAIN), (Z(f)+q+.12, v+.45), (Z(f)+q-.12, v+.45)], 2.2, X, mat='wood')
        if len(hs) > 1:
            for q in (-4.2, 4.2):
                for a in (-1.9, 1.9): B.rod((X+a, MAIN, Z(f)+q), (X+a, v+2.75, Z(f)+q), .07, 8, 'grey')
                B.beam((X-1.95, v+2.6, Z(f)+q), (X+1.95, v+2.6, Z(f)+q), .16, .24, 'grey')
    for f in (108.0, 119.4, 123.6, 136.0): bitt(B, e(f)+.9, MAIN, Z(f), 0, .18, .64, .92) if f in (108.0, 136.0) else B.locker(e(f)+1.3, MAIN, Z(f), 1.5, 1.0, .6, -pi/2, 'grey')
    for a, b in ((106.0, 120.0), (122.2, 136.4)): lines_on(B, [(-(edge(-1, f)-.12), Z(f)) for f in (a, (a+b)/2, b)], MAIN, every=1.8)
    for f in (106.0, 112.6, 119.4, 121.9, 126.9, 131.9): B.port(-wi, y(68.6), Z(f), 'x-', .17); hosereel(B, -wi-.42, MAIN, Z(f), -pi/2, .4, .55) if f in (112.6, 126.9) else None
    [B.beam((-wi, GD-.16, Z(f)), (e(f), GD-.16, Z(f)), .12, .3, 'grey') for f in (107.6, 110.2, 112.8, 115.4, 118.0, 123.6, 126.2, 128.8, 131.4, 134.0)]


# ---- her poop and her fantail, open under the after end of her flight deck --------------------------------------------------------------------
PW = {1: lambda f: lerp(50.7, 48.4, (f-155)/13), -1: lambda f: lerp(45.5, 44.6, (f-155)/13)}
def poop(out):
    F = P('Fantail'); out.append(F); fb = 172.6; o = [(PW[1](fb)*FT, Z(fb)), (PW[1](168)*FT, Z(168)), (-PW[-1](168)*FT, Z(168)), (-PW[-1](fb)*FT, Z(fb))]; c = [(24.5*FT, Z(174.4)), (24.5*FT, Z(fb)-.05), (-21.5*FT, Z(fb)-.05), (-21.5*FT, Z(174.4))]
    deck_plate(F, o, POOP, .12); deck_plate(F, c, POOP, .12)
    # the bulkheads across her at frame 168, below and on the poop; the inside walls of the guns' platforms down to the poop
    z = Z(168.0)-.03; ml = lambda sg: edge(sg, 168.0)-.05; F.slab(-ml(-1), ml(1), MAIN, POOP-.1, z, z+.05, 'grey'); F.slab(-21.8*FT, 25.4*FT, POOP, UND-.02, z, z+.05, 'grey')
    for sg in (1, -1): q = [(sg*(21.8 if sg < 0 else 25.4)*FT, POOP), (sg*PW[sg](168)*FT, POOP), (sg*(PW[sg](168)+1.2)*FT, G5-.05), (sg*(21.8 if sg < 0 else 25.4)*FT, G5-.05)]; F.front(q if sg > 0 else q[::-1], .06, z+.03, mat='grey')
    for x in (-10.6, -5.2, 1.4, 6.4, 11.4): F.door(x, MAIN+.18, z, 'z-', .76, 1.7); F.port(x+1.8, y(57.6), z, 'z-', .18)
    for x in (-8.6, -3.4, 4.0, 9.2): F.door(x, POOP+.14, z, 'z-', .72, 1.65); F.port(x-1.6, y(65.8), z, 'z-', .18); F.port(x+1.4, y(72.4), z, 'z-', .18)
    # the shop on her poop, bottles along it
    h = [(23.8*FT, Z(174.2)), (23.8*FT, Z(170.4)), (9.0*FT, Z(170.4)), (9.0*FT, Z(174.2))]; F.prism(h, POOP, UND-.9, 'grey'); [F.port(x, y(65.6), Z(174.2), 'z-', .18) for x in (3.6, 5.0, 6.4)]; F.door(9.0*FT, POOP+.14, Z(172.0), 'x-', .7, 1.6); F.door(4.2, POOP+.14, Z(170.4), 'z+', .7, 1.6)
    [F.cyl(.2, 1.4, 23.8*FT+.26, POOP+.82, Z(170.8)-.44*k, 'y', 14, .05, 'grey') for k in range(9)]; F.box(1.3, 1.0, 1.6, -7.4*FT, POOP+.52, Z(173.2), .05, 'grey'); five_drill(F, -14.4*FT, POOP, Z(170.9))
    for x, f in ((-2.6, 170.6), (13.2, 170.4), (-11.8, 171.8)): hatch(F, x, POOP, Z(f), .95, 1.3)
    for sg in (1, -1):
        x = sg*(PW[sg](170.3)-.3)*FT; light_shield(F, [(sg*(PW[sg](f)-.1)*FT, Z(f)) for f in ((168.0, 170.3, fb) if sg > 0 else (168.0, 170.3, fb))], POOP, 1.1); lines_on(F, [(sg*(PW[sg](fb)-.4)*FT, Z(fb)+.08), (sg*(24.8 if sg > 0 else 21.8)*FT, Z(fb)+.08)], POOP, every=1.5)
        for f in (168.8, 171.8): xx = sg*(PW[sg](f)-3.4)*FT; F.tube([(xx, POOP, Z(f)), (xx, UND-1.1, Z(f))], .17, 12, 'grey'); F.lathe([(.32, 0), (.32, .05), (.18, .26)], xx, POOP, Z(f), 'y', 14, 'grey')
        # its plating down to her side where it stands out, the knees under it, the after anchor light's stay
        lo = [(edge(sg, f), MAIN, Z(f)) for f in (168.0, 169.6)]; hi = [(PW[sg](f)*FT, POOP-.1, Z(f)) for f in (168.0, 169.6)]; skin(F, sg, lo, hi)
        for f in (170.6, 172.4): a = edge(sg, f)-.3; b = PW[sg](f)*FT; F.front([(sg*(a-1.6), POOP-.12), (sg*(b-.1), POOP-.12), (sg*(b-.1), POOP-.3), (sg*(a-1.6), POOP-1.2)], .07, Z(f), mat='grey')
        for w, f in ((24.0, 171.6), (24.0, 174.2), (38.4, 171.2)):
            if edge(sg, f) > w*FT+.4: F.tube([(sg*w*FT, MAIN, Z(f)), (sg*w*FT, POOP-.12, Z(f))], .14, 12, 'grey'); F.lathe([(.28, 0), (.28, .05), (.15, .22)], sg*w*FT, MAIN, Z(f), 'y', 14, 'grey')
        F.tube([(sg*13.4*FT, POOP, Z(174.2)), (sg*13.4*FT, UND-1.1, Z(174.2))], .2, 14, 'grey') if sg < 0 else None; F.tube([(sg*12.0*FT, MAIN, Z(175.9)), (sg*12.0*FT, UND-1.0, Z(176.6))], .16, 12, 'grey')
        F.stairs((sg*30.0*FT, MAIN, Z(171.4)), (sg*30.6*FT, POOP, Z(170.0)), .7) if False else F.rungs(sg*20*FT, MAIN+.2, POOP-.1, Z(174.4), 'z-', .42, .33, .1)
        # the gun on her quarter, its ring and its lockers
        w, f, v, _ = ENDS[2 if sg > 0 else 3]; x, zz = w*FT, Z(f); F.lathe([(1.5, 0), (1.5, .03), (0, .03)], x, MAIN, zz, 'y', 32, 'dark'); oerlikon_seat(F, x, MAIN+.03, zz); ready_box(F, x-sg*2.3, MAIN, zz+1.2, 1.2, .9, .5, 0); ready_box(F, x-sg*2.4, MAIN, zz-.4, 1.0, .9, .5, sg*pi/2)
        # hawser reels, bitts, chocks
        for w_, f_ in ((20.6, 172.6), (24.0, 170.9)): F.cyl(.42, 1.1, sg*w_*FT, MAIN+.62, Z(f_), 'x', 20, .03, 'canvas'); [F.lathe([(.58, -.03), (.58, .03), (0, .03)], sg*w_*FT+e*.6, MAIN+.62, Z(f_), 'x', 20, 'grey') for e in (-1, 1)]; [F.cube(.08, .6, .5, sg*w_*FT+e*.7, MAIN+.3, Z(f_), 'grey') for e in (-1, 1)]
        bitt(F, sg*8.6*FT, MAIN, Z(174.0), sg*1.2, .18, .64, .92); bitt(F, sg*33.6*FT, MAIN, Z(170.6), sg*.5, .18, .64, .92)
        for f in (169.6, 171.8, 174.8, 175.9): e, a = edge(sg, f), math.atan2(edge(sg, f+.2)-edge(sg, f-.2), .4*1.2192); chock(F, sg*(e-.24), MAIN, Z(f), sg*a, 1.1, .44) if f != 171.8 or True else None
        F.locker(sg*16.6*FT, MAIN, Z(173.4), 1.7, 1.3, 1.2, 0, 'grey'); [F.cyl(.14, 1.3, sg*19.6*FT+sg*.3*k, MAIN+.68, Z(174.9), 'y', 12, .04, 'grey') for k in range(4)]
        lines_on(F, [(sg*(edge(sg, f)-.12), Z(f)) for f in (168.3, 170.0, 171.6, 172.8, 173.8, 174.6, 175.3, 175.9)]+[(sg*5.4*FT, Z(176.35))], MAIN, every=1.5)
        # the after 5-inch platforms' hung lamps, a float in its rack, the ladder up her stern
        F.push(T(sg*(PW[sg](170.6)*FT+.3), y(64.2), Z(170.6)) @ RZ(-sg*pi/2)); raft_flat(F, 0, 0, 0, 1.4, 2.6, .19); F.pop()
        for k, f in enumerate((171.6, 173.2)): F.push(T(sg*(26+5*k)*FT, UND-1.0, Z(f+1.4))); F.pop()
    F.lathe([(.7, 0), (.7, .1), (.45, .2), (.32, .5), (.34, .9), (.5, 1.04), (.5, 1.14), (0, 1.16)], 0, MAIN, Z(172.6), 'y', 28, 'grey'); hatch(F, 0, MAIN, Z(170.4), .95, 1.3); mushroom(F, 2.6, MAIN, Z(171.4), .4, 1.0); mushroom(F, -3.4, MAIN, Z(170.6), .4, 1.0); F.tube([(0, MAIN, Z(176.2)), (0, MAIN+3.4, Z(177.3))], .055, 8, 'grey')
    [F.box(.5, .5, .24, x, y(h), Z(174.4)-.16, .04, 'dark') for x, h in ((-1.0, 63), (-1.0, 66), (-1.0, 69))]


# ---- outboard of her island: the boat platform a step under her flight deck, her 1.1-inch, her crane's launch ------------------------------------------
def beside(out):
    A = P('Island_Deck'); out.append(A); fs = [110.0, 107.6, 107.5, 98.2, 98.1, 71.2, 68.0, 67.9, 64.1, 64.0, 60.7]; o = [(-(ES(f)-.25)*FT, Z(f)) for f in fs[::-1]]; o = [(-49.0*FT, Z(110.0)), (-49.0*FT, Z(63.0)), (-46.0*FT, Z(60.7))][::-1]+[]
    inn = [(-(ES(f)-.25)*FT, Z(f)) for f in fs]                                                                         # its inner edge, tucked under her flight deck's
    for a, b in zip(inn, inn[1:]):                                                                                    # laid in strips from her flight deck's edge out
        if abs(a[1]-b[1]) < .05: continue
        w_ = lambda z: -(49.0 if z < Z(63) else lerp(46.0, 49.0, (Z(60.7)-z)/(Z(60.7)-Z(63))))*FT; m = [a[1], b[1]] if not a[1] < Z(63) < b[1] else [a[1], Z(63), b[1]]
        for s, t in zip(m, m[1:]): k = lambda z: lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])); deck_plate(A, [(k(s), s), (k(t), t), (w_(t), t), (w_(s), s)], BOAT, .1, edge=False)
    rim = [(-49.0*FT, Z(110.0)), (-49.0*FT, Z(63.0)), (-46.0*FT, Z(60.7))]; A.wall(rim, UND-.12, BOAT-.002, .05); A.tube([(x-.05, BOAT-.08, z) for x, z in rim], .07, 6, 'grey')
    for f in (60.7, 110.0): A.slab(-(48.9 if f > 100 else 46)*FT, -(ES(f+.05 if f < 100 else f-.05)-.2)*FT, UND-.1, BOAT-.004, Z(f)-.03, Z(f)+.03, 'grey')
    for k in range(19): A.port(-48.9*FT-.004, y(75.4), Z(63.4+2.5*k), 'x-', .17) if not 70 < 63.4+2.5*k < 78 else None
    for f in (71.4, 74.2, 77.0): mesh_light(A, -1, f, 75.8, 2.5, 1.35, x=48.9*FT+.006)
    # the four quadruple 1.1-inch: the lower pair on their drums at her deck's edge
    for i in (0, 3):
        w, f, v, a, r = PIANO[i]; x, z = w*FT, Z(f); R = r*FT; deck_quad(A, x, z, v, R, ((.2 if f < 100 else pi-.2), .8), BOAT, n=9, h=1.2, seat=seat11); [A.beam((x+R*math.sin(b), BOAT+.02, z+R*math.cos(b)), (x+R*math.sin(b), v-.05, z+R*math.cos(b)), .07, .07, 'grey') for b in [2*pi*t/14 for t in range(14)]]
        for e in (-1.6, 0, 1.6): A.front([(-48.8*FT, BOAT-.1), (x-R*math.sqrt(max(0, 1-(e/R)**2)), BOAT-.1), (x-R*math.sqrt(max(0, 1-(e/R)**2)), BOAT-.25), (-48.8*FT, GD+.2)], .06, z+e, mat='grey')
    # the row of Oerlikons beside her, behind its screen
    s = [(-44.2*FT, Z(78.4)), (-48.9*FT, Z(78.4)), (-48.9*FT, Z(66.7)), (-44.2*FT, Z(66.7))]; shield(A, s, BOAT-.1, BOAT+1.2, every=1.25); [oerlikon_seat(A, -47.0*FT, BOAT, Z(f)) for f in ISL]; [A.locker(-41.8*FT, BOAT, Z(f), 1.3, .95, .5, -pi/2, 'grey') for f in (77.4, 75.0, 72.3, 69.7)]
    # the big launch in its chocks, the lifelines past it
    x, z = -45.6*FT, Z(94.6); v = BOAT+.55; us.launch(A, x, v, z, 12.2, 3.0, 1.6, cover=True); [A.side([(z+e-.12, BOAT), (z+e+.12, BOAT), (z+e+.12, v+.4), (z+e-.12, v+.4)], 2.0, x, mat='wood') for e in (-3.4, 0, 3.2)]; [A.beam((x+a, BOAT, z+e), (x+a*.9, v+1.3, z+e), .08, .1, 'grey') for a in (-1.45, 1.45) for e in (-3.4, 3.2)]
    lines_on(A, [(-48.9*FT, Z(106.2)), (-48.9*FT, Z(78.8))], BOAT, every=1.8); lines_on(A, [(-46.0*FT, Z(60.9)), (-(ES(60.8)+.4)*FT, Z(60.9))], BOAT, every=1.4) if False else None
    for f in (81.4, 84.8, 103.4): hosereel(A, -41.9*FT, BOAT, Z(f), -pi/2, .42, .6) if f != 84.8 else A.locker(-42.2*FT, BOAT, Z(f), 1.8, 1.0, .6, -pi/2, 'grey')
    A.push(T(-46.4*FT, BOAT+.05, Z(82.6))); raft_flat(A, 0, .2, 0, 1.5, 2.7, .19); raft_flat(A, 0, .6, 0, 1.5, 2.7, .19); A.pop()
    for f in (100.2, 104.6): A.push(T(-46.6*FT, BOAT+.05, Z(f))); A.pop()
    # the crash crew's tractor and gear before her after guns
    x, z = -37.4*FT, Z(99.6); A.box(1.2, .6, 1.9, x, BOAT+.62, z, .08, 'yellow'); [A.cyl(.3, .22, x+a*.58, BOAT+.3, z+b*.6, 'x', 14, .03, 'dark') for a in (-1, 1) for b in (-1, 1)]; A.box(.5, .4, .5, x, BOAT+1.05, z-.45, .04, 'dark'); A.handwheel(.2, x, BOAT+1.25, z-.08, ax='z', mat='dark', knob=False)


def seat11(p, x, v, z): p.lathe([(1.15, 0), (1.15, .06), (1.05, .1), (0, .1)], x, v-.03, z, 'y', 32, 'grey')


# ---- her island ------------------------------------------------------------------------------------------------------------------------------
HW, IF0, IF1 = 8.25, 71.2, 98.0
def XW(w): return XI+w*FT
def nose_(w, f, r=1.2, n=5): return [((w-r+r*math.cos(t)), f+r/4*(1-math.sin(t))) for t in [pi/2*i/n for i in range(n+1)]]                # a corner rounded off, port side, forward
def Xs(sg): return 'x+' if sg > 0 else 'x-'


def island(out):
    """Her island up to her navigating bridge: the long house on her flight deck, the two small houses that carry her upper 1.1-inch, the decks between."""
    B = P('Island'); out.append(B); o = IP([(HW, IF1), (HW, IF0), (3.7, 67.9), (-HW+.9, 67.9), (-HW, 68.5), (-HW, IF1)]); B.prism(o, BOAT-.02, L1-.02, 'grey', top=False, bottom=False); [B.tube([(XI+(x-XI)*1.003, v, z) for x, z in o], .035, 5, 'grey', closed=True) for v in (FD+.06, L1-.06)]
    u = I([(HW, IF1)]+nose_(HW, IF0)); B.prism(u, L1-.02, L2-.02, 'grey', top=False, bottom=False); [B.tube([(XI+(x-XI)*1.003, v, z) for x, z in u], .035, 5, 'grey', closed=True) for v in (L1+.06, L2-.05)]
    # the two houses fore and aft, under her upper guns
    for g in ([(2.6, 67.0), (2.6, 64.7), (1.4, 64.1), (-8.3, 64.1), (-8.3, 67.0)], [(2.2, 106.3), (2.2, 102.4), (-8.3, 102.4), (-8.3, 106.3)]):
        q = IP(g); B.prism(q, BOAT-.02, L1-.1, 'grey', bottom=False); [B.tube([(x, v, z) for x, z in q], .035, 5, 'grey', closed=True) for v in (FD+.06, L1-.14)]
    # her communication platform run out fore and aft to the guns, on its struts
    fw = IP([(8.0, 71.3), (2.6, 67.0), (2.4, 65.6), (-9.0, 65.6), (-HW-.2, 71.3)]); af = IP([(-HW-.2, 105.6), (2.4, 105.6), (2.4, 103.4), (6.4, 101.0), (7.8, 97.9), (-HW-.2, 97.9)][::-1]) ; af = IP([(2.4, 105.6), (2.4, 103.4), (6.4, 101.0), (7.8, 97.9), (-HW-.2, 97.9), (-HW-.2, 105.6)])
    for q in (fw, af): deck_plate(B, q, L1, .1)
    lines_on(B, fw[:2], L1, every=1.3); lines_on(B, [(fw[3][0], Z(67.6)), fw[4]], L1, every=1.3); lines_on(B, af[1:4], L1, every=1.3); lines_on(B, [(af[5][0], Z(103.6)), (af[4][0], Z(98.2))], L1, every=1.3)
    for i in (1, 2):
        w, f, v, a, r = PIANO[i]; x, z = w*FT, Z(f); wing_quad(B, x, z, v-.02, r*FT, ((pi if f < 100 else 0)+0, 1.3), n=8, h=1.2, seat=seat11); [bracket(B, (XW(-8.2), z+e), (x-r*FT*math.sqrt(1-(e/(r*FT))**2)+.05, z+e), L1-.12, .9, .06) for e in (-.9, .9)]
        for t in (-.9, 0, .9): zz = z+(1 if f < 100 else -1)*r*FT*math.cos(t)*.92; B.rod((x+r*FT*math.sin(t)*.92, L1-.12, zz), (x+r*FT*math.sin(t)*.6, FD+.2, Z(64.1) if f < 100 else Z(106.3)), .06, 7, 'grey')
    # its scuttles and doors: (height, side, frames)
    for v, sg, fs in ((FD+1.75, 1, (72.6, 75.6, 81.0, 87.2, 91.0, 95.2)), (FD+1.75, -1, (69.6, 73.4, 78.6, 80.6, 92.6, 96.4)), (L1+1.45, 1, (73.4, 75.4, 77.4, 80.8, 82.8, 85.0, 87.2, 91.6, 96.8)), (L1+1.45, -1, (72.6, 74.6, 77.0, 80.2, 83.6, 87.0, 91.6, 95.8))):
        for f in fs: B.port(XW(sg*HW)+sg*.004, v, Z(f), Xs(sg), .18)
    for sg, fs in ((1, (74.2, 85.8, 93.2, 96.4)), (-1, (71.2, 76.2, 90.6, 94.4))): [B.door(XW(sg*HW), (FD if sg > 0 else BOAT)+.18, Z(f), Xs(sg), .76, 1.7) for f in fs]
    for f in (84.2, 88.6): mesh_light(B, -1, f, 82.8, 2.2, 1.1, x=(32.7+HW)*FT+.006); [B.lathe([(.2, 0), (.2, .5), (.28, .55), (.28, .7), (0, .72)], XW(-HW)-.24, y(84.8), Z(f)+e, 'y', 14, 'grey') for e in (-.7, 0, .7)]
    for sg, v0 in ((1, FD), (-1, FD)): [B.port(XW(sg*3.0-2.8), FD+1.75, Z(64.1), 'z+', .17), B.door(XW(2.6 if sg > 0 else -8.3), FD+.14, Z(65.8), Xs(sg), .7, 1.6), B.door(XW(2.2 if sg > 0 else -8.3), FD+.14, Z(104.2 if sg > 0 else 103.4), Xs(sg), .7, 1.6), B.port(XW(2.2 if sg > 0 else -8.3)+sg*.004, FD+1.75, Z(105.4), Xs(sg), .17)]
    for w in (-6.2, -2.0, 2.0): B.port(XW(w), L1+1.45, Z(IF0), 'z+', .18); B.port(XW(w), FD+1.75, Z(IF1), 'z-', .17); B.port(XW(w), L1+1.45, Z(IF1), 'z-', .18)
    B.door(XW(5.2), L1+.16, Z(IF0), 'z+', .74, 1.65); B.door(XW(-5.0), L1+.16, Z(IF1), 'z-', .74, 1.65); B.door(XW(5.2), FD+.18, Z(IF1), 'z-', .74, 1.7); B.door(XW(-3.0), FD+.18, Z(67.9), 'z+', .74, 1.7)
    # trunks, pipes and rungs up its sides, seams on its plating
    for sg, f, w_, h1 in ((1, 78.6, .34, L2), (1, 89.4, .42, L2), (-1, 85.6, .4, L2), (-1, 93.6, .32, L2)): x = XW(sg*HW)+sg*w_/2; B.beam((x, FD+.02, Z(f)), (x, h1-.14, Z(f)), w_, w_*1.3, 'grey'); [B.beam((x, FD+k, Z(f)-w_*.72), (x, FD+k, Z(f)+w_*.72), w_+.08, .07, 'grey') for k in (.9, 2.0, 3.3, 4.4)]
    for sg, f, r in ((1, 79.6, .09), (1, 80.0, .06), (1, 90.4, .08), (1, 94.8, .06), (-1, 79.4, .1), (-1, 86.6, .07), (-1, 97.2, .09), (-1, 75.6, .06)): x = XW(sg*HW)+sg*(r+.05); B.tube([(x, FD+.1, Z(f)), (x, L2-.16, Z(f))], r, 9, 'grey'); [B.cube(r*2+.1, .06, r*2+.12, x, FD+k, Z(f), 'grey') for k in (.7, 2.2, 3.7)]
    for sg in (1, -1): [B.tube([(XW(sg*HW)+sg*.002, FD+.1, Z(f)), (XW(sg*HW)+sg*.002, L2-.1, Z(f))], .016, 4, 'grey') for f in (74.8, 78.2, 82.2, 86.4, 90.0, 94.0)]; B.rungs(XW(sg*HW), FD+.3, L2-.2, Z(84.8 if sg > 0 else 88.0+1.2), Xs(sg), .42, .33, .11)
    # what is lashed to it: litters, lockers, floats, the squadrons' board
    for f in (76.8, 87.8): B.locker(XW(HW)+.3, FD, Z(f), 1.5, 1.05, .5, pi/2, 'grey')
    for f in (82.0, 91.8): x = XW(HW)+.1; B.box(.14, .55, 2.0, x, y(87.0), Z(f), .04, 'canvas'); [B.beam((x, y(85.9), Z(f)+e), (x+.12, y(85.9), Z(f)+e), .05, .08, 'grey') for e in (-.7, .7)]
    B.push(T(XW(-8.3)-.28, FD+1.5, Z(65.0)) @ RZ(pi/2)); raft_flat(B, 0, 0, 0, 1.1, 1.9, .17); B.pop(); B.box(.08, 1.1, 1.9, XW(HW)+.08, y(91.6), Z(73.9), .02, 'dark'); B.box(.05, 1.2, 2.0, XW(HW)+.05, y(91.6), Z(73.9), .02, 'grey')
    # the ladders up abaft it, and from the walk round her fore end
    B.stairs((XW(5.4), FD, Z(101.6)), (XW(5.4), L1, Z(99.2)), .7); B.stairs((XW(-6.4), L1, Z(101.2)), (XW(-6.4), L2, Z(98.6)), .7) if False else B.stairs((XW(-HW-1.5), L1+.02, Z(98.8)), (XW(-HW-1.5), L2, Z(96.4)), .7); deck_plate(B, IP([(-HW-.1, 99.6), (-HW-.1, 98.6), (-HW-3.0, 98.6), (-HW-3.0, 99.6)][::-1]), L1, .08, 'dark')
    # the round tub of the 1.1-inch guns' director on its post over her fore walk
    x, z = XW(-.8), Z(68.5); v = y(93.0); B.lathe([(.5, L1-v), (.5, L1-v+.06), (.32, L1-v+.12), (.32, -.5), (.9, -.12)], x, v, z, 'y', 24, 'grey'); tub(B, x, v, z, 1.15, 1.12, n=30, floor=.1, a0=-pi/2+.4, a1=3*pi/2-.4); mk51(B, x, v+.02, z, 0); B.tube([(x-.5, L1, z-1.12), (x-.5, v+.2, z-1.12)], .03, 5, 'grey'); B.tube([(x+.0, L1, z-1.12), (x, v+.2, z-1.12)], .03, 5, 'grey'); [B.rod((x-.5, L1+.35*k, z-1.12), (x, L1+.35*k, z-1.12), .016, 4, 'rail') for k in range(1, 5)]


PH = [(12.4, 74.7), (12.4, 71.7), (9.4, 70.1)]                                                                # her pilothouse, squared off, its corners cut
WN = [(4.6, 101.2), (8.4, 100.2), (13.0, 98.9), (13.0, 91.6), (11.2, 91.2), (11.2, 74.6)]                              # the walk of her navigating bridge to port, to starboard
WS_ = [(4.6, 101.2), (8.4, 98.6), (11.2, 96.8), (11.2, 74.6)]


def glazed(B, a, b, v, w, h, sg=0):
    """Windows evenly along one wall from a to b (wound with its outside to the right of the way)."""
    l = math.dist(a, b); n = max(1, round(l/(w+.2))); r = math.atan2(b[1]-a[1], -(b[0]-a[0])); w = min(w, l/n-.16)
    for i in range(n): t = (i+.5)/n; B.push(T(lerp(a[0], b[0], t), v, lerp(a[1], b[1], t)) @ RY(r)); B.window(0, 0, 0, 'z+', w, h); B.tube([(-w/2-.05, h/2+.12, .16), (w/2+.05, h/2+.12, .16)], .03, 5, 'grey'); B.pop()


def bridge(out):
    """Her navigating bridge: a squared pilothouse standing out over her island's face, its windows right round it; the long walks either side, primary fly control out over her flight deck; the lamps, boards and lookouts on top."""
    B = P('Bridge'); out.append(B); o = IP(WN+[(-w, f) for w, f in WS_[::-1]]); deck_plate(B, o, L2, .1)
    # what carries it: brackets along both sides, the props under its after end
    for sg in (1, -1):
        for f in [75.8+2.2*k for k in range(10)]+([97.4] if sg > 0 else []): e = (12.8 if 91.8 < f < 98.8 else 11.0) if sg > 0 else 11.0; bracket(B, (XW(sg*HW), Z(f)), (XW(sg*e), Z(f)), L2-.1, 1.0+.1*(e > 12), .06)
        B.tube([(XW(sg*4.4), L1, Z(101.0)), (XW(sg*4.4), L2-.1, Z(101.0))], .1, 10, 'grey'); B.rod((XW(sg*4.4), L1+.2, Z(100.8)), (XW(sg*3.4), L2-.3, Z(98.2)), .05, 6, 'grey')
    # the house on it, back to the after conning station
    h = IP([(4.5, 101.0), (HW, 98.4), (HW, 74.6), (-HW, 74.6), (-HW, 98.4), (-4.5, 101.0)]); B.prism(h, L2-.02, L3-.08, 'grey', top=False, bottom=False); [B.tube([(XI+(x-XI)*1.003, v, z) for x, z in h], .035, 5, 'grey', closed=True) for v in (L2+.05, y(103.4))]
    for sg in (1, -1):
        X = Xs(sg); [B.door(XW(sg*HW), L2+.15, Z(f), X, .72, 1.65) for f in ((76.2, 84.4, 91.0, 97.0) if sg > 0 else (76.0, 86.0, 92.0, 96.4))]; [B.port(XW(sg*HW)+sg*.004, L2+1.55, Z(f), X, .18) for f in ((83.2, 86.0, 87.6, 89.2, 93.2, 95.0) if sg > 0 else (77.8, 79.4, 81.0, 82.6, 84.2, 88.0, 89.8, 94.2))]
        for f, w_ in ((85.2, .3), (92.2, .36)): x = XW(sg*HW)+sg*w_/2; B.beam((x, L2+.02, Z(f)), (x, L3-.1, Z(f)), w_, w_*1.3, 'grey')
        for f, r in ((80.2, .07), (90.4, .06), (95.8, .08)): x = XW(sg*HW)+sg*(r+.04); B.tube([(x, L2+.05, Z(f)), (x, L3-.12, Z(f))], r, 8, 'grey')
        w = [(a, b) for a, b in (WN if sg > 0 else WS_) if b < 101]; ln = IP([(sg*(a-.12), b) for a, b in w]); p0 = [q for q in ln if q[1] < Z(82.3)]
        if sg > 0: lines_on(B, p0+[(ln[-1][0], Z(82.4))], L2, every=1.5)
        else: lines_on(B, ln[:-1]+[(ln[-1][0], Z(75.2))], L2, every=1.5)
        hosereel(B, XW(sg*(HW+1.0)), L2, Z(88.6), sg*pi/2, .34, .45); B.locker(XW(sg*HW)+sg*.26, L2, Z(82.0 if sg < 0 else 94.0), 1.2, .9, .42, sg*pi/2, 'grey'); lookout(B, XW(sg*10.4), L2, Z(94.6 if sg > 0 else 90.4), sg*pi/2)
        for f in (79.0, 87.0) if sg < 0 else (86.2,): B.lathe([(.36, -.06), (.44, 0), (.36, .06), (.28, 0), (.36, -.06)], XW(sg*(11.2))+sg*.02, L2+.62, Z(f), 'x', 22, 'canvas')                         # life rings on the rails
    pelorus(B, XW(11.6), L2, Z(98.0)); pelorus(B, XW(-9.9), L2, Z(96.4)); B.window(XW(2.6), L2+1.5, Z(101.0)-.02, 'z-', .8, .75); B.window(XW(0), L2+1.5, Z(101.0)-.02, 'z-', .8, .75); B.window(XW(-2.6), L2+1.5, Z(101.0)-.02, 'z-', .8, .75)
    B.box(1.4, 1.5, .1, XW(-9.8), L2+.85, Z(92.4), .02, 'dark'); [B.rod((XW(-9.8)+e, L2, Z(92.4)), (XW(-9.8)+e, L2+1.7, Z(92.4)), .025, 5, 'grey') for e in (-.7, .7)]                          # the screen of her loop aerial
    # her pilothouse, raised a step, its deep brow and the splinter screen over it
    ph = I(PH); q = [(XI+(x-XI)*.985, z-.03) for x, z in ph]; B.prism(ph, L2-.16, L2F, 'grey'); B.prism(q, L2F, L3F-.1, 'grey', top=False, bottom=False); [B.tube([(x, v, z) for x, z in ph], .04, 5, 'grey', closed=True) for v in (L2-.12, L2F+.02)]; B.tube([(XI+(x-XI)*1.003, L2F+.98, z) for x, z in q], .03, 5, 'grey', closed=True)
    for i in range(len(q)-1): glazed(B, q[i], q[i+1], L2F+1.58, .86, .72)
    bq = [(XI+(x-XI)*1.035, z+.0) for x, z in ph]; bq = I([(12.7, 74.8), (12.7, 71.6), (9.55, 69.85)]); deck_plate(B, bq, L3F, .13); s = [(XI+(x-XI)*.992, z-.03) for x, z in bq]; shield(B, s, L3F-.1, y(110.3), every=1.1); shield(B, [s[-1], s[0]], L3F-.1, y(107.6), every=1.1) if False else None
    for w in (-7.2, -4.4, -1.5, 1.5, 4.4, 7.2): zz = Z(70.1); z0 = Z(IF0)-.02; B.side([(z0, L2-.16), (zz-.05, L2-.16), (zz-.05, L2-.3)]+[(zz-.05-(zz-z0)*math.sin(t), L2-.3-1.3*(1-math.cos(t))) for t in [pi/2*i/6 for i in range(1, 7)]], .06, XW(w), mat='grey')
    for sg in (1, -1):
        for f in (74.2, 73.0, 71.9): n = 6; a, c = XW(sg*HW), XW(sg*12.2); d = abs(c-a); B.front([(a, L2-.16), (c, L2-.16), (c, L2-.28)]+[(a+sg*d*(1-math.sin(t)), L2-.28-1.3*(1-math.cos(t))) for t in [pi/2*i/n for i in range(1, n+1)]], .06, Z(f), mat='grey')
        # the docking platforms hinged out from it
        x0, x1 = sorted((XW(sg*12.2), XW(sg*19.6))); B.slab(x0, x1, L2F-.12, L2F-.05, Z(72.45), Z(71.75), 'dark'); lines_on(B, [(XW(sg*12.6), Z(71.8)), (XW(sg*19.5), Z(71.8)), (XW(sg*19.5), Z(72.4)), (XW(sg*12.6), Z(72.4))], L2F-.05, h=1.0, every=1.1); B.rod((XW(sg*18.4), L2F-.12, Z(72.1)), (XW(sg*12.3), L2F-1.2 if False else L2-.2, Z(72.1)), .05, 6, 'grey'); pelorus(B, XW(sg*18.6), L2F-.05, Z(72.1))
        B.door(XW(sg*12.21), L2F+.1, Z(73.9), Xs(sg), .68, 1.6) if False else None; X_ = XW(sg*11.2); lookout(B, X_, L3F, Z(73.6), sg*pi/2); lookout(B, XW(sg*10.6), L3F, Z(71.9), sg*1.0); signal12(B, XW(sg*7.4), L3F, Z(70.6), sg*.4, 1.35)
        [bullhorn(B, XW(sg*12.9), y(111.0), Z(f), sg*a) for f, a in ((70.9, .6),)]
    pelorus(B, XW(0), L3F, Z(71.3)); B.box(1.3, 1.0, .5, XW(-3.4), L3F+.52, Z(70.8), .05, 'grey'); B.box(1.3, 1.0, .5, XW(3.4), L3F+.52, Z(70.8), .05, 'grey')
    # primary fly control: its box out over her flight deck, sliding windows all round it, the windshield on its corner
    bx = IP([(HW, 81.9), (15.0, 81.9), (15.0, 77.6), (HW, 77.6)]); v0 = L2-.7; B.prism(bx, v0, L3-.06, 'grey'); deck_plate(B, IP([(HW+.1, 82.02), (15.3, 82.02), (15.3, 77.48), (HW+.1, 77.48)]), L3+.012, .1); [B.tube([(x, v, z) for x, z in bx], .035, 5, 'grey', closed=True) for v in (v0+.04, L2+.9)]
    glazed(B, bx[1], bx[2], L2+1.5, .88, .8); glazed(B, bx[2], bx[3], L2+1.5, .84, .8); glazed(B, bx[0], bx[1], L2+1.5, .84, .8); [bracket(B, (XW(HW), Z(f)), (XW(14.7), Z(f)), v0, 1.5, .07) for f in (81.6, 80.2, 79.2, 77.9)]
    zs = Z(77.55); x0, x1 = XW(15.0), XW(17.8); B.slab(x0, x1, L2-.12, L2-.04, Z(78.4), zs, 'dark'); [B.beam((x, L2-.1, zs), (x, L2+1.55, zs), .06, .06, 'grey') for x in (x0+.03, x1)]; [B.beam((x0, v_, zs), (x1, v_, zs), .06, .06, 'grey') for v_ in (L2-.04, L2+.7, L2+1.55)]; B.slab(x0+.06, x1-.04, L2-.02, L2+.68, zs-.012, zs+.012, 'grey'); B.slab(x0+.06, x1-.04, L2+.73, L2+1.52, zs-.01, zs+.01, 'glass'); B.rod((x1-.05, L2-.1, Z(77.9)), (x0, L2-.75, Z(77.9)), .045, 6, 'grey'); lines_on(B, [(x0, Z(78.35)), (x1-.03, Z(78.35)), (x1-.03, zs-.1)], L2-.04, h=.95, every=1.0)
    bullhorn(B, XW(15.3), L2-.4, Z(81.0), pi/2); bullhorn(B, XW(15.3), L2-.4, Z(78.7), pi/2)
    # the top of it all: her sky lookouts' screens aft, the wings for her signalling lights
    tp = [(4.7, 101.3), (HW+.3, 98.5), (HW+.3, 74.7)]; deck_plate(B, I(tp), L3, .12)
    for sg in (1, -1):
        wg = 14.6 if sg > 0 else 15.4; g = IS([(HW, 82.6), (11.6, 82.6), (wg, 81.7), (wg, 79.0), (11.6, 77.8), (HW, 77.4)], sg)
        if sg < 0: deck_plate(B, g, L3+.004, .12); [bracket(B, (XW(sg*HW), Z(f)), (XW(sg*(wg-.6)), Z(f)), L3-.12, 1.2, .06) for f in (81.6, 80.3, 79.0)]
        c = 10.9 if sg > 0 else 13.0
        if sg > 0: rails(B, IP([(HW+.3, 82.0), (15.2, 82.0), (15.2, 77.5), (HW+.3, 77.5)]), L3, closed=False, every=1.3)
        else: rails(B, g, L3, closed=False, every=1.3)
        LAMPS24.append((XW(sg*c), L3+.02, Z(80.4), sg)); signal12(B, XW(sg*(wg-1.6)), L3, Z(78.4), sg*pi/2, 1.3); signal12(B, XW(sg*7.0), L3, Z(78.0), sg*1.1, 1.3)
        lines_on(B, IS([(HW+.2, 95.6), (HW+.2, 82.7)], sg), L3, every=1.5); lines_on(B, IS([(HW+.2, 77.3), (HW+.2, 74.9)], sg), L3, every=1.3)
        a, b = Vector((XW(sg*8.6), L3, Z(83.0))), Vector((XW(sg*5.0), L3, Z(85.9))); B.add([tuple(a), tuple(b), tuple(b+Vector((0, 2.3, 0))), tuple(a+Vector((0, 2.3, 0)))], [(0, 1, 2, 3), (3, 2, 1, 0)], 'dark'); [B.beam(tuple(a+(b-a)*t), tuple(a+(b-a)*t+Vector((0, 2.35, 0))), .06, .08, 'grey') for t in (0, .33, .66, 1)]; [B.beam(tuple(a+Vector((0, k, 0))), tuple(b+Vector((0, k, 0))), .05, .05, 'grey') for k in (.05, .8, 1.55, 2.33)]          # her signal boards
        flagbag(B, XW(sg*6.4), L3, Z(84.4), 1.5)
    shield(B, IP([(HW+.2, 95.7), (HW+.2, 98.5), (4.6, 101.2), (-4.6, 101.2), (-HW-.2, 98.5), (-HW-.2, 95.7)][::-1])[::-1], L3-.12, y(107.6), every=1.1); [lookout(B, XW(sg*6.6), L3, Z(98.6), sg*2.3) for sg in (1, -1)]; lookout(B, XW(0), L3, Z(100.4), pi)
    # the oval stand of her standard compass, the rack of flags on its side
    v = y(111.85); c = [(XW(2.9*math.cos(t)*(1 if math.sin(t) < 0 else .8)), Z(84.6)+2.35*math.sin(t)*1.0) for t in [2*pi*k/28 for k in range(28)]]; c = c if (c[1][0]-c[0][0])*(c[2][1]-c[1][1])-(c[1][1]-c[0][1])*(c[2][0]-c[1][0]) < 0 else c[::-1]; B.prism(c, L3, v-.1, 'grey', top=False, bottom=False); deck_plate(B, [(XI+(x-XI)*1.12, Z(84.6)+(z-Z(84.6))*1.08) for x, z in c], v, .1); lines_on(B, [(XI+(x-XI)*1.08, Z(84.6)+(z-Z(84.6))*1.05) for x, z in c]+[(XI+(c[0][0]-XI)*1.08, Z(84.6)+(c[0][1]-Z(84.6))*1.05)], v, every=1.0)
    [B.tube([(XI+(x-XI)*1.01, h_, Z(84.6)+(z-Z(84.6))*1.01) for x, z in c], .03, 4, 'grey', closed=True) for h_ in (L3+.06, y(108))]; B.lathe([(.3, 0), (.24, .1), (.2, .85), (.27, .9), (.27, 1.05), (.2, 1.22), (0, 1.28)], XI, v, Z(83.9), 'y', 20, 'brass'); [B.rod((XI+.22*q, v+.95, Z(83.9)), (XI+.4*q, v+.95, Z(83.9)), .09, 8, 'dark') for q in (1, -1)]; B.door(XW(2.4), L3+.12, Z(85.4), 'x+', .6, 1.5); B.rungs(XW(-2.75), L3+.2, v, Z(84.6), 'x-', .4, .33, .11)
    # the forward heavy anti-aircraft director on its tube, the ring its crew works from
    aa_director(B, Z(75.6), L3, y(115.4), 1)


LAMPS24 = []
def bullhorn(p, x, v, z, a, s=1.0):
    p.push(T(x, v, z) @ RY(a) @ Matrix.Scale(s, 4)); p.lathe([(0, -.45), (.2, -.45), (.24, -.36), (.27, .1), (.43, .42), (.45, .5), (.4, .5), (.24, .18), (0, .14)], ax='z', seg=22, mat='grey'); p.lathe([(.24, .19), (0, .19)], ax='z', seg=16, mat='dark'); p.beam((0, .24, 0), (0, .5, -.1), .07, .07, 'grey'); p.pop()


def aa_director(B, z, v0, df, fd):
    r = .62; tube_house(B, z, v0, df-.62, r, rings=(v0+.5, v0+1.9), door=None, rungs=None, x=XI); B.lathe([(r, -1.0), (1.16, -.5), (1.16, 0), (0, 0)], XI, df, z, 'y', 36, 'grey'); c = [(XI+1.95*math.sin(t), z+1.95*math.cos(t)) for t in [2*pi*(k+.5)/8 for k in range(8)]]; deck_plate(B, c, df-.98, .09, 'dark'); rails(B, c, df-.98, every=1.0)
    [B.rod((XI+1.8*math.sin(t), df-1.06, z+1.8*math.cos(t)), (XI+r*math.sin(t), df-2.1, z+r*math.cos(t)), .05, 6, 'grey') for t in [2*pi*k/8 for k in range(8)]]; [B.tube([(XI+e, v0, z-fd*(r+.22)), (XI+e, df-.95, z-fd*(r+.22))], .03, 5, 'grey') for e in (-.2, .2)]; [B.rod((XI-.2, v0+.35*k, z-fd*(r+.22)), (XI+.2, v0+.35*k, z-fd*(r+.22)), .016, 4, 'rail') for k in range(1, int((df-.95-v0)/.35))]
    mk33(B, XI, df+.93, z, fd)


# ---- her tripod: sky control on its fore leg, the radar's platform on its head ----------------------------------------------------------------------
def tripod(out):
    B = P('Fire_Control'); out.append(B); zm = Z(80.1); top = RAD-.9
    pole(B, (XI, L3, zm), (XI, top, zm), lambda v: .43, 24); [B.tube([(XI+.44*math.sin(t), v, zm+.44*math.cos(t)) for t in [2*pi*k/24 for k in range(24)]], .03, 4, 'grey', closed=True) for v in (L3+.06, L3+2.0, L3+3.9, SHEL+.6)]
    for sg in (1, -1):
        a, b = Vector((XW(sg*5.9), L3, Z(82.9))), Vector((XW(sg*2.0), top+.1, Z(81.3))); pole(B, tuple(a), tuple(b), lambda v: .3, 18); B.lathe([(.56, 0), (.56, .06), (.36, .3)], a.x, L3, a.z, 'y', 20, 'grey'); [B.rod((XI, lerp(a.y, b.y, t)+.25, zm-.1), tuple(a+(b-a)*t), .06, 7, 'grey') for t in (.24, .8)]
    B.rungs(XI, L3+.3, SKY-1.0, zm-.44, 'z-', .4, .33, .12); B.rungs(XI, SHEL+.4, top, zm-.44, 'z-', .4, .33, .12); B.lathe([(.12, .3), (.2, .2), (.24, -.06), (.3, -.16), (0, -.12)], XI+.78, y(116.4), zm, 'y', 18, 'brass'); B.beam((XI+.4, y(117.6), zm), (XI+.82, y(117.6), zm), .06, .06, 'grey')                              # her bell
    # sky control: a deep pan round the mast, its screen, the glazed shelter on its fore end
    pf = [(6.0, 82.7), (6.0, 79.6), (4.6, 78.2), (2.2, 77.7)]; o = I(pf); n = len(o); c = (sum(x for x, _ in o)/n, sum(z for _, z in o)/n); B.loft([[(c[0]+(x-c[0])*.42, SKY-.95, c[1]+(z-c[1])*.42) for x, z in o], [(x, SKY-.1, z) for x, z in o]], 'grey'); deck_plate(B, o, SKY, .12); shield(B, o, SKY-.1, SKY+1.4, closed=True, every=1.1)
    h = I([(4.6, 80.3), (4.6, 79.2), (3.6, 78.1), (1.8, 77.75)]); B.prism(h, SKY, SHEL-.08, 'grey', top=False, bottom=False); [glazed(B, h[i], h[i+1], SKY+1.86, .66, .6) for i in range(len(h)-1)]; deck_plate(B, [(XI+(x-XI)*1.1, z+(.16 if z > Z(79) else -.1)) for x, z in h], SHEL, .1); [B.tube([(x, v, z) for x, z in h], .03, 5, 'grey', closed=True) for v in (SKY+1.44,)]
    for sg in (1, -1): lookout(B, XW(sg*5.0), SKY, Z(81.2), sg*pi/2); lookout(B, XW(sg*4.6), SKY, Z(82.2), sg*2.3); [B.tube([(XW(sg*w), SHEL, Z(78.6)), (XW(sg*w), SHEL+.35, Z(78.6))], .06, 8, 'dark') for w in (2.4,)]; bullhorn(B, XW(sg*5.4), SKY-.5, Z(82.4), sg*2.5)
    B.door(XW(1.4), SKY+.1, Z(80.3), 'z-', .62, 1.55)
    # the surface search set on its bracket before the mast, her siren and whistle
    v = y(133.4); B.front([(XI-.8, v-.06), (XI+.8, v-.06), (XI+.8, v), (XI-.8, v)], 1.5, zm+1.15, mat='grey'); B.side([(zm+.3, v-.06), (zm+1.8, v-.06), (zm+.3, v-1.3)], .08, XI, mat='grey'); lines_on(B, [(XI-.75, zm+.5), (XI-.75, zm+1.85), (XI+.75, zm+1.85), (XI+.75, zm+.5)], v, h=.85, every=.75); radar_sg(B, XI, v, zm+1.2, 0)
    for w_, r0, h_ in ((.75, .16, 137.0), (-.75, .12, 137.0)): B.tube([(XI+w_, y(h_)-1.0, zm+.3), (XI+w_, y(h_), zm+.3)], .05, 6, 'grey'); B.lathe([(r0, 0), (r0, .5), (r0*.6, .58), (r0*1.1, .7), (r0*1.1, 1.1), (0, 1.16)], XI+w_, y(h_), zm+.3, 'y', 16, 'brass'); B.rod((XI+w_, y(h_)+.1, zm+.3), (XI, y(h_)+.1, zm), .04, 5, 'grey')
    # the radar's platform, screened, on its deep girders
    pf = [(5.2, 82.8), (5.2, 79.6), (3.4, 78.8)]; o = I(pf); n = len(o); c = (sum(x for x, _ in o)/n, sum(z for _, z in o)/n); B.loft([[(c[0]+(x-c[0])*.34, RAD-1.0, c[1]+(z-c[1])*.4) for x, z in o], [(x, RAD-.1, z) for x, z in o]], 'grey'); deck_plate(B, o, RAD, .12); shield(B, o, RAD-.1, RAD+1.05, closed=True, every=1.0)
    us.radar_sk(B, XI, RAD, Z(79.9), 4.6); [bullhorn(B, XW(w), RAD-.7, Z(79.4), a) for w, a in ((4.2, .5), (-4.2, -.5))]
    # her main signal yard across the after side of it, its blinkers, halyards
    zy = Z(82.0); v = RAD-1.15; hy = 7.6; B.tube([(XI-hy, v+.2, zy), (XI-hy*.5, v+.05, zy), (XI, v, zy), (XI+hy*.5, v+.05, zy), (XI+hy, v+.2, zy)], .08, 9, 'grey')
    for q in (-1, 1):
        B.rod((XI+q*5.2*FT, RAD+1.0, zy), (XI+q*hy*.66, v+.12, zy), .035, 5, 'grey'); B.tube([(XI+q*1.6, v-.1, zy), (XI+q*3.4, v-.45, zy-.05), (XI+q*5.4, v-.38, zy-.05), (XI+q*7.4, v+.14, zy)], .012, 4, 'rail')
        for t in (.98, .82): B.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (.08, .29), (0, .33)], XI+q*hy*t, v+.26, zy, 'y', 12, 'glass'); B.tube([(XI+q*hy*t, v+.14, zy), (XI+q*hy*t, v+.3, zy)], .05, 8, 'grey')
        for t in (.42, .53, .64, .75, .86, .95): B.box(.06, .14, .06, XI+q*hy*t, v-.02, zy, .01, 'dark'); B.rod((XI+q*hy*t, v-.08, zy), (XW(q*(4.4+3.4*t)), L3+.75, Z(84.4)), .009, 3, 'rail')
    # the topmast at its after edge: ladder, yard, lights, the flagstaff over all
    zt = Z(82.6); yt = y(170.5); pole(B, (XI, RAD, zt), (XI, yt, zt), table([(RAD, .16), (yt, .085)]), 14); B.tube([(XI, yt-.5, zt-.06), (XI, y(180.5), zt-.06)], .035, 7, 'grey'); [B.rod((XI, RAD+5.2, zt), (XW(q*4.9), RAD+1.05, Z(80.0)), .018, 5, 'rail') for q in (-1, 1)]
    for k in range(int((yt-RAD-1)/.38)): v = RAD+.4+.38*k; B.tube([(XI-.15, v, zt-.08), (XI-.15, v, zt-.24), (XI+.15, v, zt-.24), (XI+.15, v, zt-.08)], .012, 4, 'rail')
    v = y(164.6); B.tube([(XI-2.6, v, zt+.1), (XI+2.6, v, zt+.1)], .045, 7, 'grey'); [B.rod((XI+q*2.4, v, zt+.1), (XI, v+1.3, zt), .012, 4, 'rail') for q in (-1, 1)]; [B.lathe([(.4, 0), (.4, .04), (.09, .2)], XI, h_, zt, 'y', 14, 'grey') for h_ in (y(166.6), y(168.6))]; [B.lathe([(.07, 0), (.07, .16), (0, .2)], XI+q*.3, h_+.05, zt, 'y', 10, 'glass') for q in (-1, 1) for h_ in (y(166.6), y(168.6))]; B.lathe([(.09, 0), (.14, .06), (.14, .22), (0, .26)], XI, yt, zt+.05, 'y', 12, 'glass')


# ---- the casing of her uptakes, rounded at both ends, its lamps' platform, the mast behind it ------------------------------------------------------------
def stadium(w, f0, f1, d=0.0, n=14):
    """A plan rounded off at both ends about her island's middle, frames f0 (forward) to f1: feet of half-breadth."""
    a, b = Z(f0)-w*FT, Z(f1)+w*FT; R = w*FT+d
    return [(XI+R*math.cos(t), (a if t <= pi else b)+R*math.sin(t)) for t in [pi*i/n for i in range(n+1)]+[pi+1e-9+pi*i/n for i in range(n+1)]]


LAMPS = []
def uptakes(out):
    B = P('Uptakes'); out.append(B); w, f0, f1 = 8.1, 86.7, 94.5; hw = w*FT; o = stadium(w, f0, f1)[::-1]; area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1])); cc = I([(1, 90), (1, 89)]); ar2 = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(cc, cc[1:]+cc[:1])); flip = area*ar2 < 0
    ring = lambda d=0.0, ww=w: (stadium(ww, f0, f1, d) if flip else stadium(ww, f0, f1, d)[::-1]); o = ring(); B.prism(o, L3-.02, UT-.1, 'grey', top=False, bottom=False); [B.tube([(x, v, z) for x, z in ring(.012)], .03, 5, 'grey', closed=True) for v in (L3+.08, y(111), y(118), y(125.8), y(132.4))]
    for x, z in ring(.004)[2::3]: B.tube([(x, L3+.1, z), (x, UT-.9, z)], .018, 4, 'grey')
    # the deep rim round its top, the two square uptakes with their gratings
    lip = ring(.5); B.wall(lip, y(135.6), UT-.06, .06, closed=True); deck_plate(B, lip, UT, .1); B.wall(ring(.46)[::-1], y(135.6), UT-.1, .02, closed=True) if False else None; [B.tube([(x, v, z) for x, z in lip], .05, 6, 'grey', closed=True) for v in (y(135.6), UT-.03)]; q = ring(.02); [B.add([(a[0], y(135.6), a[1]), (b[0], y(135.6), b[1]), (d[0], y(135.6), d[1]), (c[0], y(135.6), c[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey') for a, b, c, d in zip(lip, lip[1:]+lip[:1], q, q[1:]+q[:1])]
    rails(B, ring(.36), UT, every=1.3)
    for f in (88.55, 92.1):
        z = Z(f); s = 1.12; F_ = [(XI+a*s, z+b*s) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))]; B.wall(F_, UT, UT+.5, .1, closed=True); B.slab(XI-s, XI+s, UT+.02, UT+.05, z-s, z+s, 'black'); B.tube([(x, UT+.5, zz) for x, zz in F_], .07, 6, 'grey', closed=True); B.tube([(x*1.0, UT+.2, zz) for x, zz in F_], .04, 5, 'grey', closed=True)
        [B.beam((XI, UT+.42, z), (XI+a*s*.96, UT+.42, z+b*s*.96), .06, .1, 'dark') for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1), (1, 0), (-1, 0), (0, 1), (0, -1))]; B.lathe([(.22, .36), (.22, .5), (0, .5)], XI, UT, z, 'y', 14, 'dark')
    for f, x in ((90.3, 1.2), (90.3, -1.2), (87.0, 0)): mushroom(B, XI+x, UT, Z(f), .28, .65)
    # her searchlights' platform round it aft, its struts
    half = [(3.6, 96.0), (7.4, 95.5), (9.6, 94.5), (11.6, 94.05), (17.2, 94.05), (18.3, 93.6), (18.3, 89.7), (17.2, 89.2), (7.0, 89.2)]; o = I(half); deck_plate(B, o, SL, .12); light_shield(B, o, SL, 1.05); LAMPS.clear()
    for sg in (1, -1):
        LAMPS.append((XW(sg*13.6), SL+.02, Z(91.7), sg)); lookout(B, XW(sg*16.8), SL, Z(93.2), sg*pi/2); [bracket(B, (XW(sg*w), Z(f)), (XW(sg*17.8), Z(f)), SL-.12, 2.4, .07) for f in (89.6, 91.0, 92.4, 93.7)]; B.beam((XW(sg*17.6), SL-.16, Z(93.9)), (XW(sg*17.6), SL-.16, Z(89.4)), .1, .2, 'grey')
        for f, a in ((94.0, 2.3), (89.6, 1.0)): bullhorn(B, XW(sg*17.4), SL-.62, Z(f), sg*a, .9)
        B.rungs(XW(sg*w), L3+.3, UT-.7, Z(90.3), Xs(sg), .42, .33, .11); B.door(XW(sg*w), L3+.15, Z(91.8), Xs(sg), .7, 1.6); B.door(XW(sg*w), SL+.12, Z(90.9), Xs(sg), .62, 1.5); [B.port(XW(sg*w)+sg*.004, y(h), Z(f), Xs(sg), .16) for h, f in ((108.6, 89.3), (115.4, 90.0+1.6), (115.4, 89.4), (122.0, 91.6))]
        for f, r in ((89.1, .13), (92.7, .1), (92.35, .07)): x = XW(sg*w)+sg*(r+.03); B.tube([(x, L3+.1, Z(f)), (x, y(135.2), Z(f))], r, 9, 'grey') if f > 90 else B.tube([(x, L3+.1, Z(f)), (x, y(134.6), Z(f)), (x+sg*.62, y(135.8), Z(f)), (x+sg*.62, UT+1.1, Z(f))], r, 9, 'grey'); [B.cube(r*2+.1, .06, r*2+.12, x, lerp(L3, y(135), t), Z(f), 'grey') for t in (.15, .4, .62, .85)]
        B.locker(XW(sg*8.0), L3, Z(95.0), 1.1, .9, .42, sg*pi/2, 'grey') if False else None
    bullhorn(B, XW(1.6), SL-.62, Z(95.6), pi, .9); bullhorn(B, XW(-1.6), SL-.62, Z(95.6), pi, .9)
    [B.tube([(XW(sg*4.6), L3, Z(95.4)), (XW(sg*4.6), SL-.12, Z(95.4))], .07, 8, 'grey') for sg in (1, -1)] if False else None


def after_island(out):
    B = P('After_Island'); out.append(B); aa_director(B, Z(98.6), L3, y(112.6), -1)
    # her mainmast stepped behind her uptakes: its yard, its ladder, the lights on its truck
    zm = Z(94.75); yt = y(167.5); pole(B, (XI, L3, zm), (XI, yt, zm), table([(L3, .2), (y(140), .16), (yt, .08)]), 16); [B.beam((XI, v, zm), (XI, v, zm+.6), .26, .12, 'grey') for v in (y(112), y(120), y(131))]; v = y(158); hy = 3.9
    B.tube([(XI-hy, v+.05, zm), (XI, v, zm), (XI+hy, v+.05, zm)], .055, 8, 'grey'); [B.rod((XI+q*hy*.9, v+.05, zm), (XI, v+2.0, zm), .012, 4, 'rail') for q in (-1, 1)]; [B.rod((XI+q*hy*t, v, zm), (XI+q*(1.2+1.2*t), UT+.1, zm+.5), .009, 3, 'rail') for q in (-1, 1) for t in (.4, .65, .9)]
    B.tube([(XI, y(142), zm), (XI, y(150), zm-2.8)], .045, 7, 'grey'); B.rod((XI, y(150), zm-2.8), (XI, y(156), zm), .01, 4, 'rail'); B.rod((XI, y(149.8), zm-2.75), (XI, L3+1.2, zm-1.5), .008, 3, 'rail'); [B.rod((XI+q*.05, y(152), zm), (XW(q*7.4), UT+.05, Z(90.4)), .014, 4, 'rail') for q in (-1, 1)]
    for h in (y(162.6), y(165.4)): B.lathe([(.4, 0), (.4, .04), (.1, .18)], XI, h, zm, 'y', 14, 'grey'); [B.lathe([(.07, 0), (.07, .16), (0, .2)], XI+q*.3, h+.05, zm, 'y', 10, 'glass') for q in (-1, 1)]
    B.lathe([(.08, 0), (.16, .08), (.16, .26), (0, .3)], XI, yt, zm, 'y', 14, 'glass')
    for k in range(int((yt-L3-1)/.38)): B.tube([(XI-.15, L3+.4+.38*k, zm-.1), (XI-.15, L3+.4+.38*k, zm-.26), (XI+.15, L3+.4+.38*k, zm-.26), (XI+.15, L3+.4+.38*k, zm-.1)], .012, 4, 'rail')
    # the tall cowl abaft her island, on her after house
    x, z = XW(-1.2), Z(103.4); B.lathe([(.42, 0), (.42, 3.0), (.62, 3.15), (.62, 3.75), (.5, 3.9), (0, 3.92)], x, L1, z, 'y', 24, 'grey') if False else None


# ---- the crane abaft her island, its boom stowed forward along her starboard side ----------------------------------------------------------------------
def crane_(out):
    B = P('Crane'); out.append(B); x, z = XW(-3.7), Z(101.9); b = BOAT; top = y(101.6)
    B.lathe([(.86, 0), (.86, .12), (.62, .22), (.56, L1-b+.3), (.66, L1-b+.4), (.66, L1-b+.62), (.44, L1-b+.74), (.32, top-b-.5), (.46, top-b-.3), (.48, top-b), (0, top-b+.04)], x, b, z, 'y', 28, 'grey'); [B.beam((x+.58*math.cos(t), b+.18, z+.58*math.sin(t)), (x+.84*math.cos(t), b+.1, z+.84*math.sin(t)), .06, .16, 'grey') for t in [2*pi*k/8 for k in range(8)]]
    B.box(.9, .8, .9, x+1.3, L1+.42, z-.3, .05, 'grey'); B.cyl(.28, .8, x+1.3, L1+1.0, z-.2, 'x', 18, .02, 'dark')
    o = Vector((x-.75, L1+1.05, z+.25)); e = Vector((XW(-15.8), y(97.6), Z(91.2))); d = e-o; u = d.normalized(); s = Vector((0, 1, 0)).cross(u).normalized(); q = u.cross(s); N = 13; hf = lambda t: lerp(.13, .36, min(1, t/.25)) if t < .25 else .36 if t < .65 else lerp(.36, .12, (t-.65)/.35)
    C = [[o+d*(i/N)+s*(hf(i/N)*a)+q*(hf(i/N)*c) for i in range(N+1)] for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for c in C: B.tube([tuple(v) for v in c], .045, 5, 'grey')
    for k in range(4):
        f_, g_ = C[k], C[(k+1) % 4]
        for i in range(N): B.rod(tuple(f_[i] if i % 2 else g_[i]), tuple(g_[i+1] if i % 2 else f_[i+1]), .022, 4, 'grey')
        for i in range(0, N+1, 2): B.rod(tuple(f_[i]), tuple(g_[i]), .022, 4, 'grey')
    B.beam((x-.3, L1+1.0, z+.1), tuple(o), .4, .4, 'grey'); B.cyl(.22, .16, e.x, e.y+.1, e.z, 'x', 16, .02, 'dark'); [B.rod((x-.1+w, top+.05, z+.1), tuple(e+Vector((w, .25, 0))), .014, 4, 'rail') for w in (-.1, .1)]; B.rod(tuple(e), tuple(e-Vector((0, 1.3, 0))), .014, 4, 'rail'); B.box(.2, .4, .18, e.x, e.y-1.5, e.z, .03, 'dark')


def rigging(out):
    w = P('Rigging'); out.append(w); zt, zm = Z(82.6), Z(94.75)
    for q in (-1, 1):
        A, B = Vector((XI+q*2.4, y(164.6), zt+.1)), Vector((XI+q*3.0, y(158), zm)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.5*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
        for t in (.07, .93): c = A+(B-A)*t-Vector((0, 4*.5*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((XW(q*3.2), RAD+.1, Z(79.0)), (XW(q*9.0), y(110.3), Z(71.2)), .016, 4, 'rail'); w.rod((XW(q*4.6), RAD+.1, Z(82.6)), (XW(q*7.4), UT+.1, Z(88.6)), .016, 4, 'rail')
