"""Steel Currents: Naval Battles. USS Enterprise (CV-6) in the spring of 1944, as Puget Sound sent her
back in the autumn of 1943: blistered, eight open 5-inch/38 at the corners of her flight deck, six
quadruple and eight twin Bofors, fifty Oerlikons in scalloped rows along her galleries, two
heavy anti-aircraft directors, and the air search bedspring over a tripod's great fighting top.

Her lines are her own moulded offsets of 1934 and her blister's of 1943 (enterprise_lines.py). Her
decks, her hangar's walls, her island level by level, her uptakes, tripod, lifts and stern gear are
off the Navy's booklet of general plans of her class (1940); what her refit changed -- the round
bridges, the directors, the quads abreast her island, her tubs and her masts -- off photographs of
1943 and 1944 (National Archives; navsource.net 020628 and its fellows) and the plan of her guns.
Positions are frames four feet apart (Z), feet of half-breadth, feet over her base line (y); her
island's are measured from its own middle line, 36 feet to starboard, port of it positive (I).
The game lays her flight deck's planking, her lifts and her hangar's insides itself."""
from common import *
from hullform import FT
from enterprise_lines import L, STATIONS, STERN
from parts import anchor, bilge_keel, rudder, radar_ye
import usn_cruiser as us
import guns as light
from usn_cruiser import *
from usn_battleship import *
from decks import *

Z, y = L.z, L.y
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
FD, SD = y(80.3), y(79.9)                                                              # her flight deck; the steel deck beside it round her island
MAIN, FCS, GAL, G5, UND = y(52.5), y(61.5), y(75.6), y(71.6), y(78.5)                   # hangar deck, forecastle, the galleries, the 5-inch platforms, the underside of her flight deck
L1, L2, L3, L4 = y(87.0), y(94.5), y(102.0), y(109.5)                                 # her island: communications, flag bridge, navigating bridge, the open bridge over her pilothouse
UT, TP, TR = y(129.85), y(134.5), y(143.6)                                             # top of her uptakes' casing, her tripod's platform, the roof of the house on it
XI = -36.25*FT


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def S(half, sg): return side(O(half), sg)
def IP(pts): return [(XI+w*FT, Z(f)) for w, f in pts]                                      # places on her island, as they come
def IS(half, sg=1): return IP(half if sg > 0 else [(-w, f) for w, f in half[::-1]])
def I(half): return IP(half+[(-w, f) for w, f in half[::-1] if abs(w) > 1e-6])          # its port side aft to forward, and round to the other
def dd(q): return [a for i, a in enumerate(q) if not i or math.dist(a, q[i-1]) > 1e-4]
def nose(w, f0, f1, n=9): return [(w*math.cos(t), f0-(f0-f1)*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]


# half-breadths of her flight deck, and of what stands under it, to port and to starboard
EP = table([(-2, 28.2), (8.2, 38.4), (32.6, 38.4), (39, 40.3), (39.5, 44.3), (45, 45.3), (70, 50.4), (110.5, 50.5), (127, 48), (150, 43.3), (163, 40.8), (172, 39.3), (202, 39.3)])
ES = table([(-2, 28.6), (8, 38.5), (32.6, 38.5), (43, 39.5), (53, 40.8), (57.4, 41), (57.5, 36), (71.0, 36), (71.1, 41.2), (105, 41.2), (105.1, 36), (118.4, 36), (118.5, 45.6), (127.6, 45.6), (127.7, 38.5), (202, 38.5)])
WP = table([(14, 30.7), (38, 39.6), (42, 40), (53.5, 40), (54, 36.3), (66, 36.3), (70, 45.7), (112, 45.7), (141.4, 45.5), (141.5, 28.5), (172.4, 28.5), (172.5, 45), (186, 43.6), (186.1, 24), (200, 24)])
WS = table([(14, 30.7), (38, 39.6), (42, 40), (53.5, 40), (54, 36.3), (68, 36.3), (70, 43), (112, 43), (113, 45.5), (141.4, 45.5), (141.5, 28.5), (172.4, 28.5), (172.5, 45), (186, 43.6), (186.1, 24), (200, 24)])
def E(sg, f): return (EP if sg > 0 else ES)(f)
def W(sg, f): return (WP if sg > 0 else WS)(f)
LIFTS = [(0, 24.6, 26.2, 37.3), (-7.65, 22.35, 113.7, 126.0), (0, 22.8, 173.5, 185.7)]          # (middle, half-breadth, ft), its frames
F0, F1 = .6, 199.1                                                                 # where her deck starts to round down


def dp38(b, g): return light.five38(b, g)


KINDS = {'dp38o': (dp38, 1), 'aa4': us.KINDS['aa4'], 'aa2': light.KINDS['aa2'], 'aa1': light.KINDS['aa1']}
FIVE = [(45.2, 26.6, 1.1), (45.2, 33.6, 1.3), (44.6, 176.4, 1.8), (44.6, 183.4, 2.0)]
QR = 8.2                                                                           # a quad's tub, ft
QUADS = [(0, -1.9, y(64.2), 0, 7.0), (-45.4, 61.1, y(82.2), -1.0, QR), (-45.4, 66.5, y(87.4), -1.1, QR), (-45.7, 108.4, y(86.4), -1.9, QR), (-45.7, 114.9, y(82.2), -2.0, QR), (-47.2, 191.5, y(71.8), -2.3, QR)]
TWINS = [(48.6, 6.6, y(74.2), .8), (50.0, 17.7, y(74.2), 1.0), (-48.6, 6.6, y(74.2), -.8), (-50.0, 17.7, y(74.2), -1.0), (50.6, 143.6, y(74.8), 1.7), (50.0, 152.3, y(74.8), 1.8), (47.6, 189.9, y(74.4), 2.2), (-47.4, 134.8, y(74.8), -1.7)]
TWR = 2.1
ROWS = [(1, (40.6, 43.6, 46.6, 49.6), 1.1), (1, (55.1, 58.1, 61.1, 64.1, 67.1), 1.3), (1, (95.2, 98.3, 101.4), 1.5), (1, (116.1, 119.2, 122.2, 125.2, 128.3, 131.3), 1.6),
        (-1, (39.9, 42.9, 45.9, 48.8, 51.8), 1.2), (-1, (119.5, 121.7, 123.9, 126.0, 128.2), 1.6), (-1, (138.7, 141.7, 144.7), 1.7), (-1, (154.6, 157.5, 160.5, 163.4), 1.8)]
OW = lambda sg, f: 49.6 if sg < 0 and 118.6 < f < 128.4 else E(sg, f)+5.6                   # how far out a row's guns stand
ISL = [77.4+3.15*k for k in range(8)]                                                # the row outboard of her island
OUT = -51.2
HIGH = [(0, 68.75, L4+.26, 0, 1.18), (9.3, 103.0, L4, 1.9, 1.25), (-9.3, 103.0, L4, -1.9, 1.25)]      # and the ones on it: (from its middle line, frame, floor, rest, tub)
STERNERS = [(34.4, 2.9), (24.2, 3.0), (-23.0, -3.0), (-33.6, -2.9)]

SEATS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(FIVE): SEATS.append(('dp38o', f'Five_{s}{i+1}', sg*w*FT, G5+.02, Z(f), sg*a))
for i, (w, f, v, a, _) in enumerate(QUADS): SEATS.append(('aa4', f'Quad_{i+1}', w*FT, v+PED+.05, Z(f), a))
for i, (w, f, v, a) in enumerate(TWINS): SEATS.append(('aa2', f'Twin_{i+1}', w*FT, v+.14, Z(f), a))
for j, (sg, fs, a) in enumerate(ROWS):
    for i, f in enumerate(fs): SEATS.append(('aa1', f'Oerlikon_{"PS"[sg < 0]}{j}{i}', sg*OW(sg, f)*FT, GAL+.03, Z(f), sg*a))
for i, f in enumerate(ISL): SEATS.append(('aa1', f'Oerlikon_I{i}', OUT*FT, SD+.03, Z(f), -(1.3+.05*i)))
for i, (w, f, v, a, _) in enumerate(HIGH): SEATS.append(('aa1', f'Oerlikon_H{i}', XI+w*FT, v+.03, Z(f), a))
for i, (w, a) in enumerate(STERNERS): SEATS.append(('aa1', f'Oerlikon_A{i}', w*FT, GAL+.03, Z(200.6), a))

SHEET = {'main': ['dp38o'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'train': 2.4, 'aa': [
    ('aa4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Six quads: one on her stem, a pair before her island and a pair abaft it,', 'one on her starboard quarter.']),
    ('aa2', '40mm Bofors twin', 40, .3, 3400, 'bofors', (-.26, 1.57), ['Eight twins: two either bow, three on her port side aft, one to starboard.']),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Fifty single Oerlikons, in their rows along her galleries, outboard of her', 'island, on it, and across her stern.'])]}
FIT = dict(seed=6, dense=1.25, bridges=('Island', 'Bridge', 'Fire_Control', 'After_Island'), no=())
_i = XI
VIEWS = {'bow': ((70, 34, 178), (0, 8, 70), 30), 'quarter': ((-86, 40, -190), (0, 8, -60), 30), 'port': ((250, 40, 0), (0, 10, 0), 52), 'stbd': ((-250, 30, 0), (0, 10, 0), 52), 'top': ((0, 300, 0), (0, 0, .01), 46),
         'island': ((-52, 40, 66), (_i, 24, 14), 36), 'islandp': ((26, 32, 58), (_i, 24, 16), 36), 'islanda': ((22, 32, -42), (_i, 24, 8), 36), 'top2': ((6, 48, 50), (_i, 35, 20), 30), 'nav': ((8, 25, 52), (_i, 24, 28), 30),
         'fcsl': ((22, 13, 146), (0, 11, 112), 42), 'fwd5': ((46, 17, 100), (12, 13, 78), 40), 'mid': ((52, 14, 10), (12, 11, -12), 50), 'bay': ((48, 13, -78), (10, 10, -84), 46), 'stern': ((30, 15, -160), (0, 9, -116), 40), 'under': ((38, -16, -136), (0, -3, -84), 34), 'sides': ((-48, 14, 60), (-12, 12, 30), 46)}


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); sides(out); flight_deck(out); forecastle(out); hangar(out); guns5(out); galleries(out); bays(out); fantail(out)
    beside(out); island(out); bridge(out); tripod(out); uptakes(out); after_island(out); crane_(out); rigging(out)
    return out, stand(out, SEATS, KINDS)


# ---- below her waterline ----------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    bilge_keel(K, L, Z(133), Z(62), y=lambda z: y(4.6+4.2*abs((z-Z(96))/(Z(62)-Z(96)))**2.2), d=.8)
    K_.screws(K, [(20.4, 139, 8.6, 23.1, 160.2, 6.9, [(158.9, 15.6, 29.0)], 5.0), (9.6, 156, 7.6, 11.4, 174.4, 7.0, [(173.0, 4.4, 14.6), (165.4, 5.0, 14.0)], 3.4)])
    # her one rudder, hung on the after end of her skeg
    rudder(K, [(y(.7), Z(178.3)), (y(5), Z(178.0)), (y(9.8), Z(177.6)), (y(13.2), Z(177.35))], [(y(.7), Z(185.1)), (y(13.2), Z(185.3))], .62)
    rudder(K, [(y(13.2), Z(180.4)), (y(15.4), Z(180.4)), (y(17.9), Z(180.4))], [(y(13.2), Z(185.3)), (y(17.9), Z(185.3))], .6); K.lathe([(.44, 0), (.44, 1.6)], 0, y(13.0), Z(181.0), 'y', 22, 'hull')
    K.side([(Z(163), y(.0)), (Z(168.4), y(.0)), (Z(167.0), y(7.4)), (Z(163), y(4))], .36, 0, mat='hull', c=.1)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); F.tube([(0, y(h), Z(L.stem(h))+.02) for h in (1.6, 3, 8, 14, 20, 27, 33, 37, 41, 45, 48, 52, 56, 59, 61.2)], .075, 8, 'hull')
    for sg in (1, -1):
        rim = lambda f0, f1, n: F.tube([(sg*(ME(z)+.012), L.sheer_at(z)+.012, z) for z in [lerp(Z(f0), Z(f1), i/n) for i in range(n+1)]], .06, 6, 'grey')
        rim(38.4, -4.0, 36); rim(197.0, 38.7, 90)
        for f in range(6, 38, 2):
            if f % 6: side_port(F, L, sg, Z(f+.4), y(57.2))
            if 8 < f < 28 and f % 4 == 0: side_port(F, L, sg, Z(f+1.2), y(48.6))
        for f in range(40, 192, 3):
            if f % 12 and not (62 < f < 72): side_port(F, L, sg, Z(f+.3), y(48.4))
        for f in (3.4, 23.2, 60.0, 96.4, 132.2, 161.4, 194.2):                                       # rungs down her side
            z = Z(f); v = y(33 if f < 190 else 37); h1 = L.sheer_at(z)-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for f in range(44, 194, 10): z = Z(f); F.tube([(sg*(L.half(z, y(51.6))-.05), y(51.6), z), (sg*(L.half(z, y(51.4))+.1), y(51.3), z), (sg*(L.half(z, y(47.4))+.09), y(47.4), z)], .06, 6, 'grey')
        for f0, f1 in ((92.0, 84.0), (134.0, 126.0)): v = y(50.6); q_ = [(sg*(L.half(z, v)+.2), v, z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q_, .14, 10, 'wood'); [F.cube(.4, .12, .16, q_[k][0]-sg*.12, v-.16, q_[k][2], 'grey') for k in (0, 3, 6)]        # boat booms, swung in
        for f0, f1 in ((46.0, 38.6), (127.6, 135.2)):                                          # accommodation ladders, triced up
            z0, z1 = Z(f0), Z(f1); x = lambda z: sg*(L.half(z, y(50))+.42); F.stairs((x(z0), y(49.0), z0), (x(z1), y(49.9), z1), .8); [F.beam((sg*(L.half(e, y(49.4))-.1), y(48.8), e), (x(e)+sg*.4, y(48.9), e), .08, .1, 'grey') for e in (lerp(z0, z1, .1), lerp(z0, z1, .5), lerp(z0, z1, .9))]
        for h, f0, f1, n in ((59.2, 6, 38, 14), (51.0, 38.6, 190, 40)): F.tube([(sg*(L.half(z, y(h))+.045), y(h), z) for z in [lerp(Z(f0), Z(f1), i/n) for i in range(n+1)]], .05, 5, 'grey')          # her degaussing cable


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), its edges, what it stands on ------------------
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); F = P('Deck_Edges'); out.append(F); G = P('Deck_Girders'); out.append(G)
    def plate(p, v, mat, inset, wells, f0, f1, up):
        fs = {f0, f1, *[f for f in (8.2, 32.6, 39, 39.5, 45, 70, 110.5, 127, 150, 163, 172, 57.4, 57.5, 71, 71.1, 105, 105.1, 118.4, 118.5, 127.6, 127.7)]}
        for _, _, a, b in wells: fs |= {a, b}
        fs |= {f0+(f1-f0)*i/44 for i in range(1, 44)}; fs = sorted(f for f in fs if f0 <= f <= f1)
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((q for q in wells if q[2] < c < q[3]), None); xs = lambda f: (-(ES(f)-inset), EP(f)-inset)
            for lo, hi in (((0, 1),) if not hole else ((0, 'a'), ('b', 1))):
                X = lambda k, f: xs(f)[k] if k in (0, 1) else hole[0]-hole[1] if k == 'a' else hole[0]+hole[1]
                V = [(X(lo, a)*FT, v, Z(a)), (X(hi, a)*FT, v, Z(a)), (X(hi, b)*FT, v, Z(b)), (X(lo, b)*FT, v, Z(b))]
                if V[1][0]-V[0][0] < .02: continue
                p.add(V, [(0, 1, 2, 3)[::-1] if up else (0, 1, 2, 3)], mat)
    plate(D_, FD, 'deck', 0, LIFTS, F0, F1, True); plate(G, UND, 'dark', .3, [(m, h+1.0, a-.3, b+.3) for m, h, a, b in LIFTS], F0, F1, False)
    for sg in (1, -1):
        fs = [F0, 4, 8.1, 14, 20, 26, 32.6, 39, 39.5, 45, 57.4, 57.5, 64, 71, 71.1, 77, 90, 105, 105.1, 111, 118.4, 118.5, 127.6, 127.7, 139, 150, 163, 172, 186, F1] if sg < 0 else [F0, 4, 8.2, 14, 20, 26, 32.6, 39, 39.5, 45, 57, 70, 84, 97, 110.5, 119, 127, 138, 150, 163, 172, 186, F1]
        o = [(sg*E(sg, f)*FT, Z(f)) for f in fs]; o = o[::-1] if sg > 0 else o; F.wall(o, UND-.12, FD-.004, .06, 'grey'); F.tube([(x+sg*.05, FD-.09, z) for x, z in o], .075, 6, 'grey'); F.tube([(x+sg*.03, UND-.08, z) for x, z in o], .05, 5, 'grey')
        f = 3.0
        while f < 198:                                                         # scuppers, the deck-edge lamps' boxes
            if not (57 < f < 119 and sg < 0): x = sg*E(sg, f)*FT; F.cube(.08, .14, .4, x+sg*.03, FD-.3, Z(f), 'dark'); F.box(.12, .12, .22, x+sg*.1, FD-.2, Z(f+1.4), .02, 'grey')
            f += 2.9
    # her ends rolled down: forward across her whole breadth, aft between her stern's two galleries
    n = 9
    def roll(f, f2, drop, xa, xb, xa2, xb2):
        R = []
        for i in range(n+1): t = pi/2*i/n; k = math.sin(t); R.append((lerp(xa, xa2, k), lerp(xb, xb2, k), FD-drop*FT*(1-math.cos(t)), lerp(Z(f), Z(f2), k)))
        e = R[-1]; q = R+[(e[0], e[1], e[2]-.25, e[3]), (xa2, xb2, UND-.2, lerp(Z(f), Z(f2), .55)), (xa, xb, UND-.14, Z(f))]; V = [v for a, b, h, z in q for v in ((a*FT, h, z), (b*FT, h, z))]; m = len(q); fwd = f2 < f; FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(m-1)]
        F.add(V, FF if fwd else [a[::-1] for a in FF], 'grey')
        for s in (0, 1): c = tuple(2*i+s for i in range(m)); F.add(V, [c if (s == 0) == fwd else c[::-1]], 'grey')
        for i in range(1, 12): x = lerp(xa2, xb2, i/12)*FT; F.beam((x, FD-drop*FT*.5, lerp(Z(f), Z(f2), .9)-.02*(1 if fwd else -1)), (x, e[2]-.2, e[3]-.03*(1 if fwd else -1)), .05, .12, 'grey')
        F.tube([(xa2*FT, e[2]-.12, e[3]), (xb2*FT, e[2]-.12, e[3])], .07, 6, 'grey')
    roll(F0, -1.75, 3.6, -ES(F0)-.02, EP(F0)+.02, -29.0, 28.8); roll(F1, 201.45, 5.2, -19.4, 19.4, -19.4, 19.4)
    for a, b in ((-38.5, -19.4), (19.4, 39.3)): F.slab(a*FT, b*FT, UND-.12, FD-.004, Z(F1)-.06, Z(F1), 'grey'); F.tube([(a*FT, FD-.09, Z(F1)-.05), (b*FT, FD-.09, Z(F1)-.05)], .075, 6, 'grey')
    # the bents and girders she stands on, where one sees under her
    def bent(f, d, hw=None):
        z = Z(f); a, b = (-hw, hw) if hw else (-(ES(f)-.4), EP(f)-.4); G.slab(a*FT, b*FT, UND-d, UND, z-.05, z+.05, 'grey'); G.slab(a*FT, b*FT, UND-d-.05, UND-d, z-.2, z+.2, 'grey')
        for i in range(1, 14): x = lerp(a, b, i/14)*FT; G.beam((x, UND-d, z), (x, UND-.02, z), .05, .32, 'grey')
    for f in (1.6, 3.6, 5.8, 8.0, 10.2, 12.4): bent(f, .95)
    for f in (187.6, 189.8, 192.0, 194.2, 196.4, 198.4): bent(f, .95)
    for f in (143.0, 146.2, 149.4, 152.6, 155.8, 159.0, 162.2, 165.4, 168.6, 171.4): bent(f, .95)
    for x in (-24, -12, 0, 12, 24):
        for f0, f1 in ((1.0, 13.8), (186.4, 198.8)): G.slab(x*FT-.05, x*FT+.05, UND-.75, UND, Z(f1), Z(f0), 'grey'); G.slab(x*FT-.16, x*FT+.16, UND-.8, UND-.75, Z(f1), Z(f0), 'grey')
    for sg in (1, -1):                                                                                           # brackets out from her hangar's walls to her deck's edge
        f = 15.4
        while f < 186:
            w, e = W(sg, f), E(sg, f)
            if not (141 < f < 173) and e > w+1.2: G.front([(sg*(w-.2)*FT, UND), (sg*(e-.3)*FT, UND), (sg*(e-.3)*FT, UND-.26), (sg*(w-.2)*FT, UND-min(1.7, .3+(e-w)*.16))], .06, Z(f), mat='grey')
            f += 2.0


# ---- her forecastle, under the fore end of her flight deck ----------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(5.6), y(54.6), 1.25)
    for sg in (1, -1):
        h, w = (sg*1.3, Z(5.2)), (sg*1.75, Z(11.0)); n = 16; F.cable([(lerp(h[0], w[0], i/n), FCS+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*1.8, FCS+.5, Z(11.7))], .085); F.lathe([(.55, 0), (.55, .16), (.38, .28), (.25, .28), (.25, .02), (0, .02)], h[0], FCS, h[1]+.2, 'y', 22, 'grey')
        x, z = sg*1.8, Z(12.4); F.lathe([(a, b) for a, b in ((.95, -.02), (.95, .07), (.76, .12), (.62, .22), (.46, .34), (.42, .7), (.48, .96), (.68, 1.1), (.68, 1.22), (.55, 1.32), (0, 1.34))], x, FCS, z, 'y', 32, 'grey'); [F.beam((x+.45*math.cos(a), FCS+.32, z+.45*math.sin(a)), (x+.5*math.cos(a), FCS+.95, z+.5*math.sin(a)), .07, .07, 'grey') for a in [2*pi*i/8 for i in range(8)]]
        for f in (7.4, 9.4): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .32, .95, xx, FCS+.18, z, .04, 'grey'); F.beam((xx, FCS+.3, z), (xx, FCS+.62, z-.38), .08, .08, 'dark')
        for f in (2.6, 7.8): x = sg*(ME(Z(f))/FT-1.6)*FT; F.tube([(x, FCS, Z(f)), (x, UND-.9, Z(f))], .2, 16, 'grey'); F.lathe([(.36, 0), (.36, .05), (.2, .3)], x, FCS, Z(f), 'y', 16, 'grey'); F.front([(x-sg*.1, UND-.9), (x-sg*1.1, UND-.9), (x-sg*.1, UND-2.0)], .08, Z(f), mat='grey')
        F.tube([(sg*2.4, FCS, Z(4.2)), (sg*2.4, UND-.9, Z(4.2))], .16, 14, 'grey')
        ready_box(F, sg*4.2, FCS, Z(3.4), 1.2, .85, .5, sg*pi/2); mushroom(F, sg*3.4, FCS, Z(9.8), .38, 1.0); mushroom(F, sg*5.0, FCS, Z(12.8), .42, 1.1); hatch(F, sg*4.8, FCS, Z(7.0), .95, 1.25); hosereel(F, sg*6.6, FCS, Z(13.0), 0, .44, .7)
        # the walls of her forward house, back to where her side turns in to her hangar deck
        w = O([(39.6, 38.4), (30.7, 14)]); dress(F, w, y(66.4), sg=(sg,), door=((0, .06), (0, .5), (0, .92)), sill=FCS+.18, every=3.2, r=.18)
        for f in (17, 24, 31): netbasket(F, sg*(W(sg, f)+1.6)*FT, FCS, Z(f), 3.0, .7, .75, 0)
        for f in (20.4, 27.6, 34.6): x = sg*(W(sg, f)+.35)*FT; F.locker(x+sg*.3, FCS, Z(f), 1.5, .95, .6, sg*pi/2, 'grey')
        for h in (64.2, 69.0): F.tube([(sg*(W(sg, f)*FT+.06), y(h), Z(f)) for f in (37.6, 30, 22, 14.4)], .045, 6, 'grey')
        F.rungs(sg*(W(sg, 22.4)*FT), FCS+.2, G5, Z(22.0), 'x+' if sg > 0 else 'x-', .42, .33, .1)
    o = O([(39.6, 38.4), (30.7, 14)]); F.prism(mirror(o), FCS-.02, UND, 'grey', top=False, bottom=False); z = Z(14)
    for x, r in ((-7.6, 1), (-2.8, 0), (2.8, 0), (7.6, 1)): F.door(x, FCS+.18, z, 'z+', .74, 1.65) if r else F.port(x, y(66.6), z, 'z+', .18)
    for x in (-5.2, 5.2, 0): F.port(x, y(66.6), z, 'z+', .18)
    for x in (-5.4, 0, 5.4): F.louvre_ = None; us_louvre(F, x, y(72.6), z)
    K_.lines(F, 13.6, .6, 1.8); K_.gear(F, (2.6, 9.4, 16.2, 30.0), (6.0, 15.4, 28.6), ()); a = Z(-3.6)
    # the quad on her stem: its tub on a drum, its magazine's hatch, its ladder
    w, f, v, _, r = QUADS[0]; zq = Z(f); R = r*FT; F.lathe([(1.35, FCS-v), (1.35, -.75), (R-.06, -.14)], 0, v, zq, 'y', 40, 'grey'); [F.beam((1.36*math.sin(t), FCS+.02, zq+1.36*math.cos(t)), (1.36*math.sin(t), v-.7, zq+1.36*math.cos(t)), .06, .08, 'grey') for t in [2*pi*k/10 for k in range(10)]]
    deck_plate(F, ring_of(0, zq, R, n=44), v+.02, .14); shield(F, ring_of(0, zq, R, pi/2+pi*1.18-pi*.0-pi+.0, pi/2+pi*1.18-pi+2*pi-.36*pi, 40) if False else ring_of(0, zq, R, -pi/2+.42, 3*pi/2-.42, 40), v-.12, v+1.5, every=1.35); seat4(F, 0, v+.02, zq)
    [F.locker((R-.2)*math.cos(t), v+.6, zq+(R-.2)*math.sin(t), .7, .7, .2, math.atan2(-math.cos(t), -math.sin(t)), 'grey') for t in [-.7+i*(pi+1.4)/11 for i in range(12)]]; F.rungs(0, FCS+.1, v+.1, zq-R-.02, 'z-', .42, .3, .1)
    F.tube([(0, FCS, a), (0, FCS+4.6, a+.4)], .05, 8, 'grey'); [F.rod((s*.5, FCS, a-1.1), (0, FCS+2.2, a+.2), .03, 5, 'grey') for s in (1, -1)]


def us_louvre(p, x, v, z, side_='z+', w=1.5, h=.8): 
    import usn; usn.louvre(p, x, v, z, side_, w, h, 8, .1)


# ---- her hangar's walls -----------------------------------------------------------------------------------------------------------------
def curtain(p, sg, f0, f1, h0=53.2, h1=69.6, up=0.0):
    """One of her hangar's steel roller curtains in its frame: its slats, its guides, the drum it winds on; `up`, how far it is raised, the dark behind it."""
    x = sg*(W(sg, (f0+f1)/2)*FT); a, b = Z(f1), Z(f0); y0, y1 = y(h0), y(h1); w = b-a; m = (a+b)/2; s0 = lerp(y0, y1, up)
    p.slab(x-sg*.02, x+sg*.035, y0, y1, a, b, 'black' if up else 'grey')
    for z in (a, b): p.beam((x+sg*.07, y0-.1, z), (x+sg*.07, y1+.55, z), .22, .2, 'grey')
    p.box(.5, .55, w+.3, x+sg*.2, y1+.28, m, .06, 'grey'); p.slab(x-sg*.02, x+sg*.12, y0-.12, y0, a-.1, b+.1, 'grey')
    n = max(3, round((y1-s0)/.21)); [p.beam((x+sg*.075, lerp(s0, y1, (i+.5)/n), a+.08), (x+sg*.075, lerp(s0, y1, (i+.5)/n), b-.08), .055, (y1-s0)/n*.8, 'grey') for i in range(n)]; p.slab(x+sg*.03, x+sg*.05, s0, y1, a+.05, b-.05, 'grey'); p.beam((x+sg*.08, s0, a+.08), (x+sg*.08, s0, b-.08), .12, .16, 'grey')


CURT = {1: [(43.0, 47.6, .5), (48.2, 52.8, 0), (57.0, 62.4, 0), (74.0, 79.4, .35), (82.4, 87.6, 0), (92.0, 97.2, .6), (103.0, 108.2, 0), (118.0, 123.2, .4), (126.0, 131.2, 0)],
        -1: [(43.0, 47.6, 0), (48.2, 52.8, .55), (57.0, 62.4, .3), (75.4, 79.4, .5), (87.4, 91.4, .5), (99.0, 103.0, .5), (118.0, 123.2, 0), (126.0, 131.2, .45)]}


def hangar(out):
    A = P('Hangar_Walls'); out.append(A); B = P('Hangar_Fittings'); out.append(B)
    hp = [f for f in (141.45, 112, 70, 66, 54, 53.5, 42, 38.4)]; hs = [38.4, 42, 53.5, 54, 68, 70, 112, 113, 141.45]
    o = [(WP(f)*FT, Z(f)) for f in hp]+[(-WS(f)*FT, Z(f)) for f in hs]; A.prism(o, MAIN-.02, UND, 'grey', top=False, bottom=False)
    [A.tube([(x*1.002, v, z) for x, z in o], .04, 5, 'grey', closed=True) for v in (MAIN+.05, y(71.4))]
    a2 = O([(45, 185.9), (45, 172.5)]); a2 = [(WP(185.9)*FT, Z(185.9)), (45*FT, Z(172.55))]; A.prism(mirror(a2), MAIN-.02, G5-.1, 'grey', top=False, bottom=False); [A.tube([(x*1.002, v, z) for x, z in mirror(a2)], .04, 5, 'grey', closed=True) for v in (MAIN+.05, y(71.2))]
    ib = O([(28.5, 172.6), (28.5, 141.4)]); A.prism(mirror(ib), MAIN-.02, UND, 'grey', top=False, bottom=False)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for f0, f1, up in CURT[sg]: curtain(A, sg, f0, f1, up=up)
        busy = [(a-.8, b+.8) for a, b, _ in CURT[sg]]; clear = lambda f: not any(a < f < b for a, b in busy)
        for f in [40+1.6*k for k in range(64)]:                                                    # scuttles and doors in what is left of her walls
            if clear(f) and clear(f+.4) and not 53 < f < 55 and not 65 < f < 71 and f < 141: B.port(sg*W(sg, f)*FT, y(59.4), Z(f), X, .18); (int(f*10) % 3 == 0 and B.port(sg*W(sg, f)*FT, y(67.0), Z(f), X, .18))
        for f in (55.6, 72.6, 80.8, 90.0, 110.0, 115.4, 133.4, 139.6) if sg > 0 else (55.6, 73.4, 83.6, 95.2, 106.6, 115.4, 133.4, 139.6): B.door(sg*W(sg, f)*FT, MAIN+.18, Z(f), X, .76, 1.7)
        for f in (174.6, 177.6, 180.6, 183.6): x = sg*lerp(45, WP(185.9), (f-172.55)/13.35)*FT; B.port(x, y(58.6), Z(f), X, .18); B.port(x, y(66.6), Z(f), X, .18) if f != 180.6 else B.door(x, MAIN+.18, Z(182.2), X, .76, 1.7)
        # stiffeners down the plain walls, pipes, the floats and nets hung on them
        for f in (56.2, 63.6, 73.2, 81.4, 89.0, 98.6, 101.6, 110.6, 114.8, 124.6, 132.8, 138.6):
            if clear(f): B.beam((sg*(W(sg, f)*FT+.05), MAIN+.1, Z(f)), (sg*(W(sg, f)*FT+.05), y(71.2), Z(f)), .1, .12, 'grey')
        for f, h, w_ in ((64.6, 62.4, 1.5), (89.8, 63.4, 1.6), (100.0, 63.4, 1.6), (112.6, 64.0, 1.6), (134.8, 63.0, 1.6), (137.4, 63.0, 1.6)):
            if clear(f): x = sg*(W(sg, f)*FT+.3); B.push(T(x, y(h), Z(f)) @ RZ(-sg*pi/2)); raft_flat(B, 0, 0, 0, w_, 2.7, .19); B.pop(); [B.beam((sg*(W(sg, f)*FT-.05), y(h)-w_/2-.04, Z(f)+e), (sg*(W(sg, f)*FT+.55), y(h)-w_/2-.04, Z(f)+e), .06, .09, 'grey') for e in (-.9, .9)]
        K_.lines(B, 141.0, 113.6, 1.8); K_.lines(B, 69.0, 54.4, 1.8); K_.lines(B, 53.0, 42.6, 1.8); K_.lines(B, 111.6, 71.0, 1.8); K_.lines(B, 172.0, 142.0, 1.8)
        # the plated break of her side down from her forecastle to her hangar deck
        x0, x1 = ME(Z(38.4))-.06, ME(Z(38.9)); B.add([(sg*W(sg, 38.4)*FT, MAIN, Z(38.4)-.02), (sg*(x0+.02), MAIN, Z(38.4)-.02), (sg*(x0+.02), FCS, Z(38.4)-.02), (sg*W(sg, 38.4)*FT, FCS, Z(38.4)-.02)], [(0, 1, 2, 3) if sg < 0 else (3, 2, 1, 0)], 'grey')
        B.side([(Z(38.4), FCS), (Z(38.4), MAIN), (Z(41.6), MAIN), (Z(40.2), y(55.2)), (Z(39.2), y(58.4))], .05, sg*(ME(Z(39.6))-.05), mat='grey'); B.stairs((sg*(W(sg, 40.6)+2.2)*FT, MAIN, Z(42.4)), (sg*(W(sg, 38)+2.0)*FT, FCS, Z(38.2)), .7)
        # whaleboats slung under her galleries
        for f in ((92.4, 104.6) if sg > 0 else (83.4, 95.2)):
            x = sg*(W(sg, f)*FT+1.75); v = y(59.2); B.whaleboat(x, v, Z(f), yaw=0, cover=True, gripes=(-2.4, 2.4))
            for e in (-2.7, 2.7): B.beam((sg*W(sg, f)*FT, y(71.0), Z(f)+e), (x+sg*.5, y(71.0), Z(f)+e), .14, .2, 'grey'); B.rod((sg*W(sg, f)*FT, y(66.8), Z(f)+e), (x+sg*.4, y(70.8), Z(f)+e), .05, 6, 'grey'); B.rod((x, y(71), Z(f)+e), (x, v+1.1, Z(f)+e), .02, 4, 'rail'); B.cube(.14, .3, .16, x, y(70.4), Z(f)+e, 'dark')
        for f in (56.0, 72.4, 98.8, 111.2, 124.6, 133.8): hosereel(B, sg*(W(sg, f)*FT+.5), MAIN, Z(f), sg*pi/2, .42, .6) if clear(f) else None


# ---- the platforms of her 5-inch, four at the corners of her flight deck ----------------------------------------------------------------
def guns5(out):
    A = P('Gun_Platforms'); out.append(A)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for half, guns, fw, ribs in (([(39.0, 41.2), (43.6, 40.8), (50.5, 37.4), (50.5, 24.2), (47.4, 22.9), (36.4, 22.5)], (0, 1), 1, (39.4, 36.8, 34.2, 31.6, 29.0, 26.4, 23.8)), ([(26, 187.2), (47.2, 186.8), (49.8, 185.6), (49.8, 173.4), (47.4, 172.2), (28, 171.6)], (2, 3), 0, (186.0, 183.6, 181.0, 178.4, 175.8, 173.2))):
            o = S(half, sg); deck_plate(A, o, G5, .12); s = S(half[1:-1], sg); shield(A, s, G5-.12, G5+.72, every=1.35); [A.tube([(x, v, z) for x, z in s], .04, 5, 'grey') for v in (G5-.02,)]
            # their undersides, plated slantwise down to her side
            foot = lambda f: (min(L.half(Z(f), FCS), W(sg, f)*FT) if fw and f < 38.4 else W(sg, min(max(f, 172.6), 185.8))*FT); h = FCS+.05 if fw else y(61.0)
            for f in ribs:
                e = table([(q[1], q[0]) for q in sorted(half[1:-1], key=lambda q: q[1])])(f)*FT; w = foot(f)-.05
                if e-w > .5: A.front([(sg*w, G5-.1), (sg*(e-.05), G5-.1), (sg*(e-.05), G5-.34), (sg*w, h if fw and f < 37 else y(62.4))], .07, Z(f), mat='grey')
            fs = [f for f in ribs if table([(q[1], q[0]) for q in sorted(half[1:-1], key=lambda q: q[1])])(f)*FT-foot(f) > .5]
            V = []
            for f in fs: e = table([(q[1], q[0]) for q in sorted(half[1:-1], key=lambda q: q[1])])(f)*FT; V += [(sg*(e-.02), G5-.1, Z(f)), (sg*(foot(f)-.02), h+.02 if fw and f < 37 else y(62.5), Z(f))]
            A.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) if sg < 0 else (2*i+2, 2*i+3, 2*i+1, 2*i) for i in range(len(fs)-1)], 'grey')
            for k in guns:
                w, f, _ = FIVE[k]; x, z = sg*w*FT, Z(f); A.lathe([(1.62, -.02), (1.62, .012), (0, .012)], x, G5, z, 'y', 40, 'grey')
                for e in (-1.9, 1.9): A.locker(sg*(W(sg, f) if fw else 35.5)*FT+sg*.36, G5, z+e, 1.2, 1.3, .5, sg*pi/2, 'grey') if (fw or True) else None
                for t in range(4): a = sg*(-1.2-t*.0)+pi*0; A.lathe([(.1, 0), (.1, .72), (.04, .86), (0, .87)], sg*(46.9-1.1*t)*FT, G5, z+2.65, 'y', 10, 'brass')         # rounds stood ready for the loader's drill
            f = 30.1 if fw else 179.9; A.box(.9, 1.5, 1.1, sg*48.2*FT, G5+.75, Z(f), .05, 'grey'); hosereel(A, sg*47.6*FT, G5, Z(f)-1.6, sg*pi/2, .42, .6); hosereel(A, sg*46.4*FT, G5, Z(f)+1.5, sg*pi/2, .42, .6)
            # the walls behind her guns up to her flight deck, their doors to the hoists
            if not fw:
                q = side([(24.2*FT, Z(186.2)), (35.4*FT, Z(186.2)), (35.4*FT, Z(172.4)), (28.4*FT, Z(172.4))], sg); A.wall(q, G5, UND, .05); [A.door(sg*35.4*FT, G5+.12, Z(e), X, .74, 1.6) for e in (174.0, 179.9, 185.6)]
            else: [A.door(sg*W(sg, e)*FT, G5+.12, Z(e), X, .74, 1.6) for e in (24.2, 30.1, 36.4)]
            for e in ((23.6, 38.6) if fw else (186.0, 172.8)): A.stairs((sg*42.8*FT, G5, Z(e)), (sg*42.0*FT, GAL, Z(e)+(1.6 if e in (23.6, 172.8) else -1.6)), .62)


# ---- her galleries: the walks along her deck's edges, the Oerlikons' scalloped rows, the twins' tubs -----------------------------------------------
def walk(A, sg, f0, f1, out_, n=None, holes=(), nets=True, v=GAL, rail=True):
    """A gallery from frame f0 aft to f1, `out_(f)` its outer edge, ft: plates, knees to her side, lifelines, the flotation nets hung in them."""
    n = n or max(2, round((f1-f0)/3)); fs = [lerp(f0, f1, i/n) for i in range(n+1)]; a = [(sg*(E(sg, f)-.9)*FT, Z(f)) for f in fs]; b = [(sg*out_(f)*FT, Z(f)) for f in fs]
    for i in range(n): deck_plate(A, [a[i], b[i], b[i+1], a[i+1]], v, .07, 'dark', edge=False)
    A.tube([(x, v-.04, z) for x, z in b], .055, 5, 'grey')
    if rail: rails(A, [(x-sg*.04, z) for x, z in b], v, holes=holes, closed=False, every=1.7)
    f = f0+.6
    while f < f1-.2:
        w, e = W(sg, f)*FT, out_(f)*FT
        if e-w > .3 and not 141 < f < 172.6 and not 14 > f and f < 186: A.front([(sg*(w-.05), v-.07), (sg*(e-.05), v-.07), (sg*(e-.05), v-.2), (sg*(w-.05), v-min(2.2, .4+(e-w)*.5))], .05, Z(f), mat='grey')
        else: i_ = (E(sg, f)-3.4)*FT; A.front([(sg*i_, UND), (sg*(e-.06), v-.07), (sg*(e-.06), v-.2), (sg*(i_-.1), UND-.35)], .06, Z(f), mat='grey') if False else A.rod((sg*(e-.1), v-.1, Z(f)), (sg*i_, UND-.1, Z(f)), .05, 6, 'grey'); 
        f += 2.4
    return b


def gun_row(A, sg, fs, v=GAL):
    """Oerlikons side by side in their scalloped tubs along a gallery."""
    R = 1.62
    for f in fs:
        x, z = sg*OW(sg, f)*FT, Z(f); deck_plate(A, ring_of(x, z, R, n=30), v+.012, .1); a0 = -pi/2+.62 if sg > 0 else pi/2+.62; a1 = a0+2*pi-1.24
        a0, a1 = (-1.12, 1.12) if sg > 0 else (pi-1.12, pi+1.12); shield(A, ring_of(x, z, R, a0, a1, 18), v-.1, v+1.16, every=1.0); oerlikon_seat(A, x, v+.012, z); A.rod((x+sg*1.2, v-.1, z), (sg*W(sg, f)*FT if W(sg, f) > 35 else sg*(E(sg, f)-2)*FT, v-1.75 if W(sg, f) > 35 else UND-.1, z), .06, 6, 'grey')
        A.locker(x-sg*1.25, v, z+1.15, .7, .8, .34, sg*pi/2, 'grey')
    for f, g in zip(fs, fs[1:]):                                                                                    # the webs that close the gaps between them
        x = sg*(OW(sg, (f+g)/2)*FT+.62); A.slab(x-.03, x+.03, v-.1, v+1.16, Z((f+g)/2)-.42, Z((f+g)/2)+.42, 'grey'); A.beam((x, v+1.17, Z((f+g)/2)-.42), (x, v+1.17, Z((f+g)/2)+.42), .08, .06, 'grey')


def twin_tub(A, w, f, v, n=8):
    """A twin Bofors in its tub out from her side, on its cone and its two raked legs."""
    sg = 1 if w > 0 else -1; x, z = w*FT, Z(f); g = .5; a0 = pi+g if sg > 0 else g; a1 = a0+2*pi-2*g; deck_plate(A, ring_of(x, z, TWR, n=36), v, .12); shield(A, ring_of(x, z, TWR, a0, a1, 32), v-.12, v+1.26, every=1.2)
    A.lathe([(TWR-.06, -.12), (.72, -1.35), (0, -1.35)], x, v, z, 'y', 30, 'grey'); A.lathe([(.98, 0), (.98, .1), (.9, .13), (0, .13)], x, v, z, 'y', 28, 'grey')
    [A.locker(x+(TWR-.2)*math.cos(t), v+.55, z+(TWR-.2)*math.sin(t), .62, .6, .2, math.atan2(-math.cos(t), -math.sin(t)), 'grey') for t in [(0 if sg > 0 else pi)+(-1.7+3.4*(i+.5)/n) for i in range(n)]]
    i_ = (E(sg, f)-.5)*FT; deck_plate(A, side([(i_, z-1.0), (abs(x)-TWR*.8, z-1.0), (abs(x)-TWR*.8, z+1.0), (i_, z+1.0)], sg), v-.01, .1, edge=False)
    deep = L.sheer_at(z); s_ = min(abs(x)-.3, L.edge(z)-.15 if hasattr(L, 'edge') else 0)
    for e in (-1.3, 1.3): A.tube([(sg*s_, deep, z+e*.9), (x-sg*.5, v-.75, z+e*.45)], .11, 10, 'grey'); A.lathe([(.24, 0), (.24, .05), (.12, .2)], sg*s_, deep, z+e*.9, 'y', 12, 'grey')
    q = 1.6/(v-.75-deep); xt, w_ = lerp(sg*s_, x-sg*.5, q), 1.3*lerp(.9, .45, q)+.05; A.rod((xt, deep+1.6, z-w_), (xt, deep+1.6, z+w_), .06, 6, 'grey')


def galleries(out):
    A = P('Galleries'); out.append(A); lane = lambda sg: (lambda f: E(sg, f)+3.7)
    rows = {1: [f for s, fs, _ in ROWS if s > 0 for f in fs], -1: [f for s, fs, _ in ROWS if s < 0 for f in fs]}
    for sg in (1, -1):
        hol = [(sg*OW(sg, f)*FT, Z(f), 1.75) for f in rows[sg]]+[(w*FT, Z(f), TWR+.25) for w, f, *_ in TWINS if w*sg > 0]
        runs_ = [(1.0, 22.3), (41.4, 113.4), (113.4, 171.4), (187.4, 199.0)] if sg > 0 else [(1.0, 22.3), (41.4, 57.3), (128.6, 171.4), (187.4, 199.0)]
        for f0, f1 in runs_: walk(A, sg, f0, f1, lane(sg), holes=hol)
        if sg < 0: walk(A, sg, 118.6, 128.5, lambda f: 50.6, holes=hol+[(sg*52*FT, Z(e), 1.9) for e in (119.5, 121.7, 123.9, 126.0, 128.2)])
        for s, fs, _ in ROWS:
            if s != sg: continue
            if fs[0] == 119.5: gun_row_flat(A, sg, fs)
            else: gun_row(A, sg, fs)
        # flotation nets in their baskets, hose reels, ready boxes and rafts where no gun stands
        f = 3.4
        while f < 197:
            e = lane(sg)(f)*FT; ok = any(a+1 < f < b-1 for a, b in runs_) and all(math.hypot(sg*e-x, Z(f)-z) > r+1.5 for x, z, r in hol)
            if ok:
                k = int(f*7) % 5
                if k in (0, 1, 3): netbasket(A, sg*(e+.42), GAL-.05, Z(f), 2.7, .66, .72, 0)
                elif k == 2: hosereel(A, sg*(e-.6), GAL, Z(f), sg*pi/2, .4, .55)
                else: A.push(T(sg*(e+.3), GAL+.35, Z(f)) @ RZ(-sg*pi/2)); raft_flat(A, 0, 0, 0, 1.4, 2.5, .17); A.pop()
            f += 2.6
        for f in (12.0, 46.0, 71.5, 87.0, 107.0, 134.0, 147.8, 165.0, 193.6) if sg > 0 else (12.0, 54.6, 131.4, 150.0, 166.0, 196.6): x = sg*E(sg, f)*FT; A.stairs((x+sg*.55, GAL, Z(f)-1.0), (x+sg*.55, FD-.12, Z(f)+.8), .6)         # up to her flight deck
        for f, h in ((192.4, 10.6), (20.6, 9.6)) if sg > 0 else ((21.2, 9.6), (170.0, 10.6)): whip9(A, sg*(lane(sg)(f)+.6)*FT, GAL-.1, Z(f), h)
        for f in ((36.8, 52.6, 90.0, 135.6, 156.4) if sg > 0 else (54.4, 132.0, 149.4)):                                                         # her light directors in their tubs
            if any(math.hypot((lane(sg)(f)+1.4)*FT*sg-x, Z(f)-z) < r+1.0 for x, z, r in hol): continue
            x, z = sg*(lane(sg)(f)+1.6)*FT, Z(f)
            if f == 36.8: continue
            tub(A, x, GAL+.35, z, .86, 1.0, n=20, floor=.1, cone=.9); mk51(A, x, GAL+.36, z, sg*1.4)
    for w, f, v, _ in TWINS: twin_tub(A, w, f, v)
    # her starboard quarter's quad
    w, f, v, _, r = QUADS[5]; x, z = w*FT, Z(f); wing_quad(A, x, z, v, r*FT, (-pi/2, .7), n=10, h=1.5, cone=1.6); deck_plate(A, [((-E(-1, f)+2)*FT, z-1.2), (x+r*FT*.8, z-1.2), (x+r*FT*.8, z+1.2), ((-E(-1, f)+2)*FT, z+1.2)], v-.012, .1, edge=False)
    for e in (-1.6, 1.6): A.tube([(-(L.edge(z)-.2), MAIN, z+e*.8), (x+.7, v-.9, z+e*.5)], .13, 10, 'grey')
    # her signalmen's platforms on her port side for landing aeroplanes, its screen
    x, z = (EP(189)*FT+.2), Z(196.2); A.slab(x, x+1.7, FD-.42, FD-.34, z-1.0, z+1.0, 'dark'); A.beam((x+1.6, FD-.36, z-1.0), (x+1.6, FD-.36, z+1.0), .06, .1, 'grey'); [A.rod((x+1.6, FD-.4, z+e), (x, GAL+.1, z+e), .045, 6, 'grey') for e in (-.9, .9)]; [A.rod((x+e, FD-.34, z+1.0), (x+e, FD+1.5, z+1.0), .02, 5, 'grey') for e in (.05, .85, 1.65)]; A.slab(x+.05, x+1.65, FD-.2, FD+1.5, z+.985, z+1.0, 'canvas')


def gun_row_flat(A, sg, fs):
    """The row on her starboard gallery abaft her island, behind one straight screen."""
    a, b = Z(fs[-1])-1.7, Z(fs[0])+1.7; x = sg*52.4*FT; deck_plate(A, side([(46*FT, a), (52.4*FT, a), (52.4*FT, b), (46*FT, b)], sg), GAL+.012, .1); shield(A, side([(48.5*FT, a), (52.4*FT, a), (52.4*FT, b), (48.5*FT, b)], sg), GAL-.1, GAL+1.16, every=1.2)
    for f in fs: oerlikon_seat(A, sg*OW(sg, f)*FT, GAL+.012, Z(f)); A.front([(sg*45*FT, GAL-.1), (sg*52.3*FT, GAL-.1), (sg*52.3*FT, GAL-.25), (sg*45*FT, GAL-1.9)], .06, Z(f), mat='grey')
    for f, g in zip(fs, fs[1:]): A.locker(sg*46.4*FT, GAL, Z((f+g)/2), .9, .85, .4, sg*pi/2, 'grey')


# ---- the open bays abaft her hangar's curtains: her boats, the cranes that work them -----------------------------------------------------------------
def bays(out):
    B = P('Boat_Bays'); out.append(B)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; s = lambda f: sg*(L.edge(Z(f))-.35)
        for f in (146.2, 152.6, 159.0, 165.4): B.tube([(s(f)-sg*.1, MAIN, Z(f)), (s(f)-sg*.1, UND-.9, Z(f))], .2, 14, 'grey'); B.lathe([(.36, 0), (.36, .05), (.21, .3)], s(f)-sg*.1, MAIN, Z(f), 'y', 14, 'grey'); [B.side([(Z(f), UND-.95), (Z(f)+e*1.2, UND-.95), (Z(f), UND-2.2)], .07, s(f)-sg*.1, mat='grey') for e in (1, -1)]
        for e, f in ((1, 141.6), (-1, 172.3)): B.side([(Z(f), UND-.9), (Z(f)-e*1.7, UND-.9), (Z(f)-e*.35, UND-2.6), (Z(f)-e*.35, MAIN+1.2), (Z(f)-e*1.1, MAIN), (Z(f), MAIN)], .1, s(f), mat='grey')         # the plated corners of the opening
        w = O([(28.5, 172.4), (28.5, 141.6)]); dress(B, w, y(59.6), sg=(sg,), door=((0, .08), (0, .3), (0, .62), (0, .9)), sill=MAIN+.18, every=2.6, r=.18); dress(B, w, y(67.4), sg=(sg,), every=4.2, r=.18)
        x = sg*11.6; v = MAIN+.75; us.launch(B, x, v, Z(166.4), 12.2, 3.2, 1.6, cabin=sg > 0, cover=sg < 0); [B.side([(Z(166.4)+e-.12, MAIN), (Z(166.4)+e+.12, MAIN), (Z(166.4)+e+.12, v+.45), (Z(166.4)+e-.12, v+.45)], 2.3, x, mat='wood') for e in (-3.2, 3.0)]
        B.whaleboat(sg*11.4, MAIN+1.0, Z(147.0), yaw=0, cover=True, gripes=(-2.2, 2.2)); [B.side([(Z(147)+e-.1, MAIN), (Z(147)+e+.1, MAIN), (Z(147)+e+.1, MAIN+1.3), (Z(147)+e-.1, MAIN+1.3)], 1.4, sg*11.4, mat='wood') for e in (-2.2, 2.2)]
        # the crane: a plated post that curves over into its jib, laid aft under her gallery
        zc = Z(156.2); xc = sg*(L.edge(zc)-.55); B.lathe([(.95, 0), (.95, .12), (.78, .2), (.72, 1.0), (.8, 1.1), (.8, 1.25), (0, 1.27)], xc, MAIN, zc, 'y', 30, 'grey')
        c = [(zc, MAIN+1.2, .95), (zc-.05, MAIN+2.6, 1.0), (zc-.45, MAIN+4.0, 1.0), (zc-1.4, MAIN+5.1, .92), (zc-3.0, MAIN+5.65, .78), (zc-6.0, MAIN+5.95, .6), (zc-9.4, MAIN+6.15, .42), (zc-10.6, MAIN+6.2, .34)]; R = []
        for i, (z, v_, w_) in enumerate(c):
            p0, p1 = c[max(0, i-1)], c[min(len(c)-1, i+1)]; tz, ty = p1[0]-p0[0], p1[1]-p0[1]; l = math.hypot(tz, ty); nz, ny = ty/l, -tz/l; h = w_/2; R.append([(xc+a*w_*.32, v_+ny*b*h, z+nz*b*h) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        B.loft(R, 'grey'); [B.tube([(R[i][k][0]*1.0, R[i][k][1], R[i][k][2]) for i in range(len(R))], .045, 5, 'grey') for k in range(4)]
        z = c[-1][0]; B.cyl(.3, .16, xc, c[-1][1]-.1, z-.1, 'x', 18, .02, 'dark'); B.rod((xc, c[-1][1]-.3, z-.25), (xc, c[-1][1]-1.5, z-.25), .016, 4, 'rail'); B.box(.2, .4, .16, xc, c[-1][1]-1.7, z-.25, .03, 'dark'); B.box(.9, .8, 1.1, xc-sg*1.2, MAIN+.42, zc+.6, .05, 'grey'); B.cyl(.3, .8, xc-sg*1.2, MAIN+1.0, zc+.6, 'x', 18, .02, 'dark')
        for f, w_, h_ in ((143.2, 31, 1.0), (150.2, 31, 1.0), (170.6, 31, 1.0)): B.locker(sg*w_*FT, MAIN, Z(f), 1.6, h_, .6, sg*pi/2, 'grey')
        for f in (148.4, 162.0): bitt(B, s(f)-sg*.9, MAIN, Z(f), 0, .18, .64, .92); chock(B, s(f)+sg*.1, MAIN, Z(f)+1.6, 0, 1.1, .44)
        mushroom(B, sg*31.6*FT, MAIN, Z(154.4), .4, 1.0); mushroom(B, sg*31.6*FT, MAIN, Z(160.6), .45, 1.1); hosereel(B, sg*30.6*FT, MAIN, Z(157.4), sg*pi/2, .42, .6)


# ---- her fantail, open under the after end of her flight deck ---------------------------------------------------------------------------------
def fantail(out):
    F = P('Fantail'); out.append(F); h = O([(24, 191.0), (24, 185.8)]); F.prism(mirror(h), MAIN-.02, UND, 'grey', top=False, bottom=False)
    dress(F, h, y(58.4), door=((0, .3),), sill=MAIN+.18, every=2.2, r=.18); [F.door(x, MAIN+.18, Z(191.0), 'z-', .76, 1.7) for x in (-4.6, 4.6)]; [F.port(x, y(58.6), Z(191.0), 'z-', .18) for x in (-6.4, -2.4, 0, 2.4, 6.4)]
    for sg in (1, -1):
        z = Z(186.0); [F.door(sg*w*FT, MAIN+.18, z, 'z-', .76, 1.7) for w in (28.6, 38.0)]; F.port(sg*33.2*FT, y(58.6), z, 'z-', .18); F.port(sg*33.2*FT, y(66.6), z, 'z-', .18)
        for f in (189.6, 194.6): x = sg*(L.edge(Z(f))-.5); F.tube([(x, MAIN, Z(f)), (x, UND-.95, Z(f))], .2, 14, 'grey'); F.lathe([(.36, 0), (.36, .05), (.21, .3)], x, MAIN, Z(f), 'y', 14, 'grey'); F.front([(x, UND-.95), (x-sg*1.3, UND-.95), (x, UND-2.2)], .08, Z(f), mat='grey')
        F.tube([(sg*4.2, MAIN, Z(195.4)), (sg*4.2, UND-.95, Z(195.4))], .18, 14, 'grey'); F.tube([(sg*4.2, y(60), Z(195.4)), (sg*7.4, UND-1.0, Z(198.4))], .11, 10, 'grey')
        for f in (188.2, 193.2): e, a = K_.at_edge(f); bitt(F, sg*(e-1.05), MAIN, Z(f), -sg*a, .18, .64, .92)
        for f in (187.4, 191.4, 195.2): e, a = K_.at_edge(f); chock(F, sg*(e-.24), MAIN, Z(f), -sg*a, 1.1, .44)
        ready_box(F, sg*3.6, MAIN, Z(193.4), 1.3, .9, .55, 0); mushroom(F, sg*5.4, MAIN, Z(192.6), .4, 1.0); hatch(F, sg*2.2, MAIN, Z(194.4), .95, 1.25); netbasket(F, sg*(ME(Z(192.0))-.9), MAIN, Z(192.2), 2.4, .7, .75, 0); hosereel(F, sg*8.4, MAIN, Z(190.4), sg*pi/2, .42, .6)
        # the galleries across her stern and the Oerlikons in them
        x0, x1 = 19.6*FT, 39.0*FT; deck_plate(F, side([(x0, Z(199.0)), (x0, Z(201.0)), (x1, Z(201.0)), (x1, Z(199.0))], sg), GAL, .1, 'dark'); [F.rod((sg*x, GAL-.1, Z(200.9)), (sg*x, UND-1.2 if False else y(70.0), Z(198.2)), .07, 7, 'grey') for x in (x0+.4, (x0+x1)/2, x1-.4)]; F.beam((sg*x0, y(70.0), Z(198.2)), (sg*x1, y(70.0), Z(198.2)), .1, .16, 'grey'); [F.rod((sg*x, y(70.0), Z(198.2)), (sg*x, UND-.9, Z(198.2)), .06, 6, 'grey') for x in (x0+.4, x1-.4)]
    for w, _ in STERNERS: x, z = w*FT, Z(200.6); deck_plate(F, ring_of(x, z, 1.5, n=30), GAL+.012, .1); shield(F, ring_of(x, z, 1.5, pi+.35, 2*pi-.35, 20), GAL-.1, GAL+1.16, every=1.0); oerlikon_seat(F, x, GAL+.012, z); F.lathe([(1.42, -.1), (.5, -.75), (0, -.75)], x, GAL, z, 'y', 24, 'grey')
    lines_on(F, [(sg*(ME(Z(f))-.12), Z(f)) for sg in (1,) for f in (186.4, 189, 191.6, 194, 195.8, 196.9)]+[(0, Z(197.6))]+[(-(ME(Z(f))-.12), Z(f)) for f in (196.9, 195.8, 194, 191.6, 189, 186.4)], MAIN, every=1.6)
    F.tube([(0, MAIN, Z(197.2)), (0, MAIN+3.4, Z(198.4))], .055, 8, 'grey')


# ---- the steel deck to starboard round her island: her quads, the row of Oerlikons outboard ------------------------------------------------------
def beside(out):
    A = P('Island_Deck'); out.append(A)
    o = [(-54.4, 113.6), (-54.4, 71.0), (-54.4, 63.6), (-52.4, 60.0), (-49.0, 57.6), (-35.6, 57.6), (-35.6, 118.3), (-53.6, 118.3), (-54.4, 117.4)]; deck_plate(A, O(o), SD, .12); A.beam((-35.8*FT, SD+.04, Z(118.2)), (-35.8*FT, SD+.04, Z(106.4)), .12, .16, 'grey'); A.beam((-35.8*FT, SD+.04, Z(70.8)), (-35.8*FT, SD+.04, Z(57.7)), .12, .16, 'grey')
    # the plated box of her gallery deck under it, its scuttles
    g = O([(-54.2, 113.4), (-54.2, 71.2), (-43.1, 71.2), (-43.1, 113.4)]); A.prism(g, y(72.0), SD-.1, 'grey', top=False); [A.tube([(-54.2*FT-.012, v, Z(f)) for f in (113.4, 71.2)], .04, 5, 'grey') for v in (y(72.1), y(76.0), SD-.12)]
    for k in range(17): f = 73.2+2.4*k; A.port(-54.2*FT, y(74.2) if k % 2 else y(77.6), Z(f), 'x-', .17)
    for k in range(18): z = Z(72.4+2.3*k); A.front([(-54.0*FT, y(72.0)), (-43.2*FT, y(72.0)), (-43.2*FT, y(67.6))], .07, z, mat='grey')
    for f in (58.6, 61.0, 63.4, 65.8, 68.2, 70.4): A.front([(-36.2*FT, SD-.12), (-53.6*FT, SD-.12), (-53.6*FT, SD-.36), (-36.2*FT, y(72.6))], .07, Z(f), mat='grey')
    for f in (114.2, 116.2, 118.0): A.front([(-45.4*FT, SD-.12), (-53.6*FT, SD-.12), (-53.6*FT, SD-.36), (-45.4*FT, y(71.0))], .07, Z(f), mat='grey')
    # her quads, each on its drum
    for (w, f, v, a, r), gap in zip(QUADS[1:5], ((-pi*.5+pi, .8), (pi, .8), (0, .8), (pi*.5, .8))):
        x, z = w*FT, Z(f); R = r*FT; deck_quad(A, x, z, v, R, (0 if f in (61.1, 114.9) and False else (.2 if f < 100 else pi-.2), .75), SD, n=9, h=1.45)
        if v > SD+1.2:
            A.push(T(x, SD+.15, z) @ RY(pi/2+.5)); A.door(0, 0, R-.03, 'z+', .7, 1.55); A.pop(); A.push(T(x, 0, z) @ RY(-pi/2)); A.rungs(0, SD+.2, v+.2, R-.02, 'z+', .42, .33, .11); A.pop()
            for t in range(12): b = 2*pi*t/12; A.beam((x+(R+.0)*math.sin(b), SD+.05, z+(R+.0)*math.cos(b)), (x+(R+.0)*math.sin(b), v-.05, z+(R+.0)*math.cos(b)), .07, .07, 'grey')
    # the row outboard of her island, behind its long screen
    s = [(-54.2*FT, Z(74.6)), (-54.2*FT, Z(101.8))]; shield(A, [(-49.6*FT, Z(74.6))]+s+[(-49.6*FT, Z(101.8))], SD-.1, SD+1.2, every=1.25)
    for f in ISL: oerlikon_seat(A, OUT*FT, SD, Z(f))
    for f in [ISL[0]-1.9]+[(a+b)/2 for a, b in zip(ISL, ISL[1:])]: A.locker(-44.0*FT-.25, SD, Z(f), 1.3, .95, .5, -pi/2, 'grey')
    lines_on(A, [(-54.2*FT, Z(f)) for f in (102.2, 104.4)], SD, every=1.5); lines_on(A, [(-54.2*FT, Z(f)) for f in (71.4, 74.2)], SD, every=1.5); lines_on(A, O([(-49.2, 57.8), (-37.0, 57.8)]), SD, every=1.5)
    # what is lashed down along it
    for f, w in ((104.6, -45.2), (72.6, -46.4)): A.push(T(w*FT, SD+.05, Z(f))); raft_flat(A, 0, .2, 0, 1.5, 2.7, .19); raft_flat(A, 0, .6, 0, 1.5, 2.7, .19); A.pop()
    for f in (84.0, 95.0): hosereel(A, -44.4*FT, SD, Z(f), -pi/2, .42, .6)
    x, z = -39.5*FT, Z(70.1); A.locker(x, SD, z, 2.2, 1.1, .7, 0, 'grey'); A.locker(-39.0*FT, SD, Z(68.4), 1.6, 1.1, .8, pi/2, 'grey')
    # the deck tractor's and the crash crew's gear abaft her island
    A.box(1.3, .7, 2.1, -40.4*FT, SD+.62, Z(111.4), .08, 'yellow'); [A.cyl(.32, .24, -40.4*FT+a*.62, SD+.32, Z(111.4)+b*.66, 'x', 14, .03, 'dark') for a in (-1, 1) for b in (-1, 1)]; A.box(.5, .4, .5, -40.4*FT, SD+1.1, Z(111.4)-.5, .04, 'dark'); A.handwheel(.2, -40.4*FT, SD+1.34, Z(111.4)-.1, ax='z', mat='dark', knob=False)


# ---- her island ------------------------------------------------------------------------------------------------------------------------------
HW, IF0, IF1 = 6.7, 71.1, 106.1
def wallport(B, w, f, v, sg, r=.17): B.port(XI+sg*w*FT+sg*.004, v, Z(f), 'x+' if sg > 0 else 'x-', r)


def island(out):
    """Her island up to her navigating bridge: plain high plating, three rows of scuttles, the trunks and pipes that run up it."""
    B = P('Island'); out.append(B); half = [(2.4, 108.7), (HW, IF1), (HW, IF0+.5), (HW-1.2, IF0)]; o = I(half); B.prism(o, SD-.02, L3-.02, 'grey', top=False, bottom=False)
    [B.tube([(XI+(x-XI)*1.004, v, z+(.012 if z > Z(80) else -.012)) for x, z in o], .035, 5, 'grey', closed=True) for v in (SD+.06, L1, L2, L3-.05)]
    # scuttles and doors: (height, side, frames)
    for v, sg, fs in ((SD+1.75, 1, (77.6, 80.4, 84.6, 88.0, 94.4, 98.0, 103.2)), (L1+1.3, 1, (73.6, 77.0, 80.2, 83.4, 86.6, 91.0, 95.4, 99.8, 104.2)), (L2+1.3, 1, (74.0, 85.8, 89.0, 92.2, 95.4, 98.6, 101.8)),
                      (SD+1.75, -1, (74.4, 78.0, 84.6, 89.4, 93.6, 98.6)), (L1+1.3, -1, (74.0, 77.0, 80.0, 83.0, 86.0, 92.0, 97.0, 102.0)), (L2+1.3, -1, (74.0, 77.0, 84.4, 87.2, 90.0, 95.0, 100.0))):
        for f in fs: wallport(B, HW, f, v, sg)
    for sg, fs in ((1, (82.4, 90.6, 100.6, 105.0)), (-1, (72.8, 81.2, 91.4, 104.2))): [B.door(XI+sg*HW*FT, SD+.18, Z(f), 'x+' if sg > 0 else 'x-', .76, 1.7) for f in fs]
    for w in (-4.0, 0, 4.0): B.port(XI+w*FT, L1+1.3, Z(IF0), 'z+', .17); B.port(XI+w*FT, L2+1.0, Z(IF0), 'z+', .17)
    B.door(XI-2.6*FT, SD+.18, Z(IF0), 'z+', .76, 1.7); B.port(XI+3.4*FT, SD+1.75, Z(IF0), 'z+', .17)
    # the great louvred intake low on her flight deck side, forward
    x = XI+HW*FT; a, b = Z(76.6), Z(72.0); B.slab(x, x+.05, SD+.45, SD+2.85, a, b, 'black'); [B.beam((x+.09, SD+.45+2.4*i/7, a-.05), (x+.09, SD+.45+2.4*i/7, b+.05), .09, .1, 'grey') for i in range(8)]; [B.beam((x+.09, SD+.4, lerp(a, b, i/10)), (x+.09, SD+2.9, lerp(a, b, i/10)), .1, .07, 'grey') for i in range(11)]
    # trunks and pipes up her sides
    for sg, f, w_, h1 in ((1, 87.2, .42, L3), (1, 93.2, .3, L3), (-1, 88.2, .46, L3), (-1, 94.6, .34, L3), (-1, 82.4, .3, L2)): B.beam((XI+sg*(HW*FT+w_/2), SD+.02, Z(f)), (XI+sg*(HW*FT+w_/2), h1-.12, Z(f)), w_, w_*1.3, 'grey'); [B.beam((XI+sg*(HW*FT+w_/2), SD+k, Z(f)-w_*.72), (XI+sg*(HW*FT+w_/2), SD+k, Z(f)+w_*.72), w_+.08, .07, 'grey') for k in (1.4, 3.2, 5.0)]
    for sg, f, r in ((1, 78.9, .09), (1, 79.4, .06), (1, 96.6, .1), (1, 102.2, .07), (-1, 79.4, .1), (-1, 86.4, .07), (-1, 96.8, .09), (-1, 103.0, .07)): x = XI+sg*(HW*FT+r+.05); B.tube([(x, SD+.1, Z(f)), (x, L3-.15, Z(f))], r, 9, 'grey'); [B.cube(r*2+.1, .06, r*2+.12, x, SD+k, Z(f), 'grey') for k in (1.0, 2.6, 4.2, 5.8)]
    for sg, f in ((1, 98.9), (-1, 92.4)): B.rungs(XI+sg*HW*FT, SD+.3, L3-.1, Z(f), 'x+' if sg > 0 else 'x-', .42, .33, .11)
    # the squadrons' board and the crash crew's lockers at her foot; litters on the wall
    for f in (85.6, 95.6): B.locker(XI+HW*FT+.3, SD, Z(f), 1.5, 1.05, .55, pi/2, 'grey')
    for f in (89.0, 97.0): x = XI+HW*FT+.1; B.box(.14, .6, 2.0, x, SD+2.75, Z(f), .04, 'canvas'); [B.beam((x, SD+2.4, Z(f)+e), (x+.12, SD+2.4, Z(f)+e), .05, .08, 'grey') for e in (-.7, .7)]
    # the flat after end of it: ladders up from the deck, a landing at each level
    for v0, v1, f, k in ((SD, L1, 110.6, 1), (L1, L2, 111.2, -1), (L2, L3, 110.6, 1)):
        g = I([(3.4, 111.6), (3.4, 107.7)]); deck_plate(B, g, v1, .09, 'dark'); rails(B, g[0:1]+[g[3]], v1, closed=False, every=1.1); lines_on(B, [g[0], g[3]], v1, every=1.1); lines_on(B, [g[3], g[2]], v1, every=1.1); lines_on(B, [g[0], g[1]], v1, every=1.1); B.stairs((XI+k*2.2*FT, v0, Z(108.8)), (XI+k*2.2*FT, v1, Z(111.0)), .6)
    [B.tube([(XI+w*FT, SD, Z(111.5)), (XI+w*FT, L3, Z(111.5))], .07, 8, 'grey') for w in (-3.3, 3.3)]


NB = [(HW, 84.8), (10.9, 84.6), (12.3, 82.0), (12.3, 75.4)]+nose(12.3, 75.0, 67.3, 12)                       # the outline of her navigating bridge
PH = [(HW, 78.6), (7.6, 77.6)]+nose(7.6, 77.2, 70.7, 9)                                                    # the round front of her pilothouse
OB = [(HW+.4, 84.8), (8.6, 84.0), (8.9, 77.0)]+nose(8.9, 76.6, 69.5, 10)                                     # the open bridge over it


def bridge(out):
    """Her bridges as her refit left them, rounded off forward one over another: the wide navigating bridge behind its deep screen, her pilothouse's big round lights under the brow, the open bridge with its gun's round tub on its nose and the forward director standing in it, the box her fliers are controlled from."""
    B = P('Bridge'); out.append(B); o = I(NB); deck_plate(B, o, L3, .12); full = o[1:-1]; k0 = 3
    fl = (8.2, 13.3, 78.6, 84.8)                                                            # primary fly control: its box on her port side
    port_ = [q for q in IP(NB[3:])]; stb = [(2*XI-x, z) for x, z in IP(NB)[::-1]][:-1]; s = dd(IP([(12.3, 78.5)])+port_[0:]+stb); shield(B, s, L3-.12, L3+1.16, every=1.2)
    for (ax, az), (bx, bz) in zip(s, s[1:]):                                                              # the wind's lip on her screen, forward
        if min(az, bz) < Z(75.8): continue
        l = math.dist((ax, az), (bx, bz)); nx, nz = (bz-az)/l, -(bx-ax)/l; V_ = [(ax, L3+1.0, az), (bx, L3+1.0, bz), (bx+nx*.3, L3+1.34, bz+nz*.3), (ax+nx*.3, L3+1.34, az+nz*.3)]; B.add(V_+[(a-nx*.03, b+.03, c-nz*.03) for a, b, c in V_], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7)], 'grey')
    # the curved brackets that carry it
    for t, w0, w1 in [(f, HW, 12.1) for f in (84.0, 82.0, 80.0, 78.0, 76.0, 74.2, 72.6)]:
        for sg in (1, -1):
            e = 12.1 if t > 75 else 12.3*math.sqrt(max(0, 1-((75.0-t)/7.7)**2))-.2; n = 7; a = XI+sg*w0*FT; c = XI+sg*e*FT; d = abs(c-a); q = [(a, L3-.12), (c, L3-.12), (c, L3-.24)]+[(a+sg*d*(1-math.sin(u)), L3-.24-1.5*(1-math.cos(u))) for u in [pi/2*i/n for i in range(1, n+1)]]; B.front(q, .06, Z(t), mat='grey')
    for w in (-5, -2.5, 0, 2.5, 5):
        z0, z1 = Z(IF0), Z(75.0-7.7*math.sqrt(1-(w/12.3)**2))-.06; B.side([(z0, L3-.12), (z1, L3-.12), (z1, L3-.24), (z0, L3-1.5)], .06, XI+w*FT, mat='grey')
    # her pilothouse and the houses abaft it, up to the open bridge
    ph = IP([(HW, IF1), (HW, 78.6), (7.6, 77.6)]+nose(7.6, 77.2, 70.7, 9)); ph = ph+[(2*XI-x, z) for x, z in ph[::-1] if abs(x-XI) > 1e-6]; af = [(2.4, 108.7)]; af = IP(af); ph = dd(af+ph+[(2*XI-af[0][0], af[0][1])])
    B.prism(ph, L3-.03, L4-.1, 'grey', top=False, bottom=False); B.tube([(x, L3+.05, z) for x, z in ph], .035, 5, 'grey', closed=True); deck_plate(B, [(XI+(x-XI)*.99, z) for x, z in I(PH)], L3+.004, .06)
    fr = IP(PH[1:]); fr = dd(fr+[(2*XI-x, z) for x, z in fr[::-1][1:]])
    for (ax, az), (bx, bz) in zip(fr, fr[1:]):                                                             # her big round lights, each under its own brow
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.72)); w = math.atan2(bz-az, -(bx-ax))
        for i in range(n): t = (i+.5)/n; B.push(T(lerp(ax, bx, t), L3+1.62, lerp(az, bz, t)) @ RY(w)); B.port(0, 0, 0, 'z+', .235); B.tube([(.33*math.cos(a), .33*math.sin(a), .035) for a in [pi*k/8 for k in range(9)]], .022, 4, 'grey'); B.pop()
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; [B.door(XI+sg*HW*FT, L3+.16, Z(f), X, .74, 1.65) for f in ((86.6, 94.0, 102.0) if sg > 0 else (80.2, 86.6, 94.0, 102.0))]
        [wallport(B, HW, f, L3+1.6, sg) for f in ((88.6, 91.0, 96.4, 98.8) if sg > 0 else (82.0, 84.0, 88.6, 91.0, 96.4, 98.8))]
        # the walk along both sides of it to the after control
        g = IS([(HW, 109.0), (10.4, 107.8), (10.4, 84.6), (HW, 84.6)], sg); deck_plate(B, g, L3-.004, .1); lines_on(B, IS([(10.3, 102.8), (10.3, 85.0)], sg), L3, every=1.5); [bracket(B, (XI+sg*HW*FT, Z(f)), (XI+sg*10.2*FT, Z(f)), L3-.1, .9, .05) for f in (106.6, 104.0, 101.2, 98.4, 95.6, 92.8, 90.0, 87.2)]
        lookout(B, XI+sg*10.6*FT, L3, Z(76.6), sg*pi/2); lookout(B, XI+sg*9.6*FT, L3, Z(73.2), sg*.9); pelorus(B, XI+sg*10.4*FT, L3, Z(78.0) if sg < 0 else Z(74.9)); signal12(B, XI+sg*5.2*FT, L3, Z(69.4), sg*.4, 1.3)
    signal12(B, XI-10.8*FT, L3, Z(80.4), -pi/2, 1.25); flagbag(B, XI-9.2*FT, L3, Z(83.4), 1.5); B.locker(XI-9.0*FT, L3, Z(88.4), 1.4, .95, .5, -pi/2, 'grey')
    # primary fly control
    w0, w1, a, b = fl; bx = IP([(HW, b), (w1, b), (w1, a), (HW, a)]); v0, v1 = y(99.2), y(112.3); B.prism(bx, v0, v1-.05, 'grey'); deck_plate(B, IP([(HW-.2, b+.12), (w1+.25, b+.12), (w1+.25, a-.12), (HW-.2, a-.12)]), v1, .09); [B.tube([(x, v, z) for x, z in bx], .035, 5, 'grey', closed=True) for v in (v0+.04, L3+.02, L4-.02)]
    for f in (79.7, 81.0, 82.3, 83.7): B.window(XI+w1*FT, y(106.6), Z(f), 'x+', 1.05, .95)
    for w in (8.6, 11.2): B.window(XI+w*FT, y(106.6), Z(a), 'z+', .78, .95); B.window(XI+w*FT, y(106.6), Z(b), 'z-', .78, .95)
    [bracket(B, (XI+HW*FT, Z(f)), (XI+(w1-.3)*FT, Z(f)), v0, 1.7, .07) for f in (84.4, 82.4, 80.6, 79.0)]; lines_on(B, IP([(HW, b), (w1, b), (w1, a), (HW+2.4, a)]), v1, every=1.2); signal12(B, XI+12.0*FT, v1, Z(80.0), pi/2, 1.2); B.lathe([(.12, 0), (.12, .4), (.3, .7), (.3, .78), (0, .78)], XI+w1*FT+.16, y(103), Z(84.3), 'y', 14, 'grey')
    # the open bridge
    ob = I(OB); deck_plate(B, IP([(2.4, 108.9), (HW+.4, 106.3)])+ob[:]+IP([(-HW-.4, 106.3), (-2.4, 108.9)]), L4, .12); s = IP(OB[2:]); st = [(2*XI-x, z) for x, z in IP(OB[1:])[::-1]][1:]; nx = [q for q in dd(s+st) if math.dist(q, (XI, Z(HIGH[0][1]))) > 1.2]; ln = [q for q in nx if q[0] > XI]; rn = [q for q in nx if q[0] < XI]
    shield(B, ln, L4-.12, L4+1.32, every=1.15); shield(B, rn, L4-.12, L4+1.32, every=1.15)
    w, f, v, _, R = HIGH[0]; z = Z(f); tub(B, XI, v, z, R, 1.24, n=28, floor=.1, a0=-pi/2+.7+.0, a1=3*pi/2-.7); B.lathe([(R-.02, -.1), (R-.02, -.75), (.5, -1.05), (0, -1.05)], XI, v, z, 'y', 28, 'grey'); oerlikon_seat(B, XI, v, z)
    for sg in (1, -1):
        for a_, zz in ((7.6, 80.6), (7.6, 78.2), (6.8, 73.4)): lookout(B, XI+sg*a_*FT, L4, Z(zz), sg*(pi/2 if zz > 75 else .8))
        pelorus(B, XI+sg*4.4*FT, L4, Z(71.6)); lines_on(B, IS([(HW+.3, 88.0), (HW+.3, 84.8)], sg), L4, every=1.3)
    # the armoured tube of her conning tower with its slits, the forward heavy anti-aircraft director on it
    zd = Z(75.6); DF = y(114.6); r = 1.72; B.lathe([(r, 0), (r, DF-L4-.3), (r+.14, DF-L4-.16), (r+.14, DF-L4), (0, DF-L4)], XI, L4, zd, 'y', 46, 'grey'); [B.tube([(XI+(r+.012)*math.sin(t), v, zd+(r+.012)*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .025, 4, 'grey', closed=True) for v in (L4+.06, L4+1.1)]
    for a_ in (.0, .62, -.62, 1.24, -1.24, 1.9, -1.9): B.push(T(XI, L4+.86, zd) @ RY(a_)); B.box(.62, .2, .1, 0, 0, r, .03, 'grey'); B.box(.5, .1, .06, 0, 0, r+.05, .02, 'black'); B.pop()
    mk37(B, XI, DF, zd)
    # the after control: its windows look down her deck
    for sg in (1, -1):
        g = IS([(HW, 108.0), (12.6, 107.2), (12.6, 103.6), (10.2, 102.6), (HW, 102.4)], sg); X = 'x+' if sg > 0 else 'x-'; deck_plate(B, g, L3+.008, .13); shield(B, IS([(HW+.1, 108.0), (12.6, 107.2), (12.6, 103.6), (10.2, 102.6)], sg), L3-.12, L3+1.1, every=1.2)
        gg = IS([(HW, 107.0), (10.6, 106.6), (10.6, 104.2), (HW, 104.0)], sg)
        if sg > 0: B.prism(gg, L3+.01, L4-.12, 'grey'); [B.window(XI+sg*10.6*FT, L3+1.45, Z(f), X, .85, .8) for f in (104.9, 106.0)]; B.window(XI+sg*8.6*FT, L3+1.45, Z(106.8)-.03, 'z-', .8, .8)
        signal12(B, XI+sg*11.6*FT, L3, Z(104.0) if sg < 0 else Z(103.2), sg*pi/2, 1.25); [bracket(B, (XI+sg*HW*FT, Z(f)), (XI+sg*12.4*FT, Z(f)), L3-.12, 1.4, .06) for f in (106.6, 105.2, 103.8)]


# ---- her tripod and the great fighting top on it ------------------------------------------------------------------------------------------
def tripod(out):
    B = P('Fire_Control'); out.append(B); zm = Z(80.3); L_ = lambda pts: IP(pts)
    pole(B, (XI, L4, zm), (XI, TP-.9, zm), lambda v: .4, 22); [B.tube([(XI+.41*math.sin(t), v, zm+.41*math.cos(t)) for t in [2*pi*k/24 for k in range(24)]], .03, 4, 'grey', closed=True) for v in (L4+.06, L4+2.6, L4+5.2)]
    for sg in (1, -1):
        pole(B, (XI+sg*5.3*FT, L4, Z(85.2)), (XI+sg*2.4*FT, TP-.85, Z(82.4)), lambda v: .36, 20); B.lathe([(.62, 0), (.62, .06), (.42, .3)], XI+sg*5.3*FT, L4, Z(85.2), 'y', 20, 'grey')
        B.rod((XI+sg*.3, L4+3.7, zm-.2), (XI+sg*4.2*FT, L4+3.4, Z(84.1)), .07, 7, 'grey')
    # the ladder up between its legs
    a, b = Vector((XI-.9, L4, Z(83.6))), Vector((XI-.9, TP-.5, Z(81.8))); [B.tube([a+Vector((e, 0, 0)), b+Vector((e, 0, 0))], .035, 5, 'grey') for e in (-.24, .24)]; [B.rod(a+(b-a)*(i/22)+Vector((-.24, 0, 0)), a+(b-a)*(i/22)+Vector((.24, 0, 0)), .016, 4, 'rail') for i in range(1, 22)]
    # the platform: a six-sided pan with a deep underside
    pf = [(3.2, 87.6), (8.3, 85.6), (8.6, 79.4), (5.6, 77.5), (2.0, 76.6)]; o = I(pf); n = len(o); c = (sum(x for x, _ in o)/n, sum(z for _, z in o)/n); lo = [(c[0]+(x-c[0])*.5, z_+(c[1]-z_)*.42) for x, z_ in o]
    B.add([(x, TP-.95, z) for x, z in lo]+[(x, TP-.08, z) for x, z in o], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)][::1], 'grey') if False else B.loft([[(x, TP-.95, z) for x, z in lo], [(x, TP-.1, z) for x, z in o]], 'grey'); deck_plate(B, o, TP, .12)
    s = o[:3]; shield(B, [o[-3], o[-2], o[-1]][0:0] or [o[-4], o[-3], o[-2], o[-1], o[0], o[1], o[2]][1:], TP-.1, TP+1.5, every=1.15) if False else shield(B, [o[7], o[8], o[9], o[0], o[1], o[2]], TP-.1, TP+1.55, every=1.15)
    # the house on its fore end, windows right round its face
    h = [(5.4, 83.2), (5.4, 78.8), (4.0, 77.7), (1.7, 77.0)]; o = I(h); B.prism(o, TP-.02, TR-.1, 'grey', top=False, bottom=False); [B.tube([(XI+(x-XI)*1.004, v, z) for x, z in o], .035, 5, 'grey', closed=True) for v in (TP+.05, TP+1.35, TP+2.4)]
    for (ax, az), (bx, bz) in zip(o, o[1:]):
        l = math.dist((ax, az), (bx, bz)); n_ = max(1, round(l/1.0)); w = math.atan2(bz-az, -(bx-ax))
        for i in range(n_): t = (i+.5)/n_; B.push(T(lerp(ax, bx, t), TP+1.86, lerp(az, bz, t)) @ RY(w)); B.window(0, 0, 0, 'z+', min(.72, l/n_-.22), .66); B.pop()
    B.door(XI+.8, TP+.14, Z(83.2), 'z-', .66, 1.6); r_ = I([(6.4, 83.9), (6.4, 78.4), (4.6, 77.0), (2.0, 76.1)]); deck_plate(B, r_, TR, .1); rails(B, r_, TR, holes=[(XI, Z(77.9), 1.0)], every=1.2)
    for sg in (1, -1): lookout(B, XI+sg*7.0*FT, TP, Z(81.0), sg*pi/2); lookout(B, XI+sg*7.0*FT, TP, Z(83.6), sg*pi/2); lookout(B, XI+sg*4.4*FT, TP, Z(86.2), sg*2.4); mk51(B, XI+sg*2.2*FT, TP, Z(85.0), sg*1.7); ready_box(B, XI+sg*6.4*FT, TP, Z(79.4), .9, .75, .45, sg*pi/2)
    # the loud-hailers hung under it
    for w, f, a in ((8.4, 80.6, pi/2), (8.4, 83.0, pi/2), (6.2, 86.4, 2.4), (-8.4, 82.0, -pi/2), (-6.2, 86.4, -2.4)):
        x, z = XI+w*FT, Z(f); B.push(T(x, TP-.42, z) @ RY(a)); B.lathe([(0, -.45), (.2, -.45), (.24, -.36), (.27, .1), (.43, .42), (.45, .5), (.4, .5), (.24, .18), (0, .14)], ax='z', seg=22, mat='grey'); B.lathe([(.24, .19), (0, .19)], ax='z', seg=16, mat='dark'); B.beam((0, .24, 0), (0, .5, -.1), .07, .07, 'grey'); B.pop()
    # her long signal yard across the after side of the house, its halyards
    zy = Z(84.0); v = TR-.05; hy = 9.4
    B.tube([(XI-hy, v+.25, zy), (XI-hy*.5, v+.06, zy), (XI, v, zy), (XI+hy*.5, v+.06, zy), (XI+hy, v+.25, zy)], .085, 9, 'grey')
    for q in (-1, 1):
        B.rod((XI+q*5.4*FT, TR+1.5, Z(83.0)), (XI+q*hy*.62, v+.12, zy), .035, 5, 'grey'); B.rod((XI+q*8.0*FT, TP+1.4, Z(84.0)), (XI+q*hy*.62, v+.06, zy), .045, 6, 'grey'); B.tube([(XI+q*2.0, v-.1, zy), (XI+q*4, v-.5, zy-.05), (XI+q*6.4, v-.42, zy-.05), (XI+q*9.1, v+.18, zy)], .012, 4, 'rail')
        for t in (.98, .8): B.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (.08, .29), (0, .33)], XI+q*hy*t, v+.3, zy, 'y', 12, 'glass'); B.tube([(XI+q*hy*t, v+.2, zy), (XI+q*hy*t, v+.34, zy)], .05, 8, 'grey')
        for t in (.46, .56, .66, .76, .86, .95): B.box(.06, .14, .06, XI+q*hy*t, v-.02, zy, .01, 'dark'); B.rod((XI+q*hy*t, v-.08, zy), (XI+q*(3.3+1.0*t), L3+1.1 if q < 0 else y(112.6)+.9, Z(83.4)), .009, 3, 'rail')
    # the air search set's bedspring on its drum, the height finder's dish, the topmast between them
    zs = Z(77.9); B.lathe([(1.0, 0), (.98, .12), (.72, .3), (.66, 1.5), (.78, 1.6), (.78, 1.74), (0, 1.76)], XI, TR, zs, 'y', 34, 'grey'); [B.beam((XI+.66*math.sin(t), TR+.1, zs+.66*math.cos(t)), (XI+.98*math.sin(t), TR+.08, zs+.98*math.cos(t)), .05, .3, 'grey') for t in [2*pi*k/8 for k in range(8)]]; us.radar_sk(B, XI, TR+1.74, zs-.2)
    zt = Z(80.8); yt = y(178.0); pole(B, (XI, TR, zt), (XI, yt, zt), table([(TR, .16), (yt, .085)]), 14); [B.rod((XI+a*.05, TR+5.4, zt), (XI+a*1.75, TR+.05, zt+b*1.4), .02, 5, 'rail') for a in (-1, 1) for b in (-1, 1)]
    for k in range(int((yt-TR-1)/.38)): v = TR+.4+.38*k; B.tube([(XI-.15, v, zt-.08), (XI-.15, v, zt-.24), (XI+.15, v, zt-.24), (XI+.15, v, zt-.08)], .012, 4, 'rail')
    B.lathe([(.5, 0), (.5, .05), (.12, .3)], XI, yt-1.7, zt, 'y', 16, 'grey', r=None); radar_ye(B, XI, yt, zt); B.beam((XI-1.7, yt-2.4, zt), (XI+1.7, yt-2.4, zt), .07, .07, 'grey'); [B.rod((XI+q*1.6, yt-2.4, zt), (XI+q*1.6, yt-1.3, zt), .018, 5, 'grey') for q in (-1, 1)]
    zg = Z(82.7); B.lathe([(.7, 0), (.68, .1), (.42, .3), (.38, .9), (.5, 1.0), (.5, 1.12), (0, 1.14)], XI, TR, zg, 'y', 24, 'grey'); B.push(T(XI, TR+1.12, zg) @ Matrix.Scale(.5, 4)); us.radar_sk2(B, 0, 0, 0, 2.6, pi*.86); B.pop()
    for q in (-1, 1): whip9(B, XI+q*5.8*FT, TR, Z(83.5), 5.2)


# ---- the casing of her uptakes: a tall flat-sided block, three pipes in the top of it ----------------------------------------------------------------
def uptakes(out):
    B = P('Uptakes'); out.append(B); w, fa, fb, r = 5.6, 104.4, 87.2, 4.2; n = 8; zc0, zc1 = Z(fa), Z(fb); hw = w*FT; R = r*FT
    arc = lambda zc, s0: None; rr = []
    for cx, cz, a0 in ((hw-R, zc1-R, 0), (-(hw-R), zc1-R, pi/2), (-(hw-R), zc0+R, pi), (hw-R, zc0+R, 3*pi/2)): rr += [(cx+R*math.cos(a0+pi/2*i/n), cz+R*math.sin(a0+pi/2*i/n)) for i in range(n+1)]
    ring = lambda k, v, d=0.0: [(XI+x+math.copysign(d, x)*min(1, abs(x)/hw*1.4), v, z+(d if z > (zc0+zc1)/2 else -d)*min(1, abs(z-(zc0+zc1)/2)/((zc1-zc0)/2)*1.2)) for x, z in rr]
    o = [(XI+x, z) for x, z in rr]; B.prism(o, L4-.02, UT-.1, 'grey', top=False, bottom=False); [B.tube([(XI+(x-XI)*1.004, v, z) for x, z in o], .03, 5, 'grey', closed=True) for v in (L4+.08, y(116.5), y(122.6))]
    for sg in (1, -1):
        for f in (89.6, 92.0, 94.4, 96.8, 99.2, 101.6): B.tube([(XI+sg*(hw+.005), L4+.1, Z(f)), (XI+sg*(hw+.005), UT-.15, Z(f))], .018, 4, 'grey')
    # the lip round its top, the roof let down inside it, her three uptakes with their spiders
    lip = [(a, b) for a, _, b in ring(0, 0, .42)]; deck_plate(B, lip, UT, .12); rails(B, lip, UT, every=1.35); [B.beam((XI+sg*hw, UT-.55, Z(f)), (XI+sg*(hw+.38), UT-.13, Z(f)), .05, .07, 'grey') for sg in (1, -1) for f in (89, 91, 93, 95, 97, 99, 101, 103)]
    for f in (91.7, 95.8, 99.9):
        z = Z(f); q = 1.36; B.lathe([(q+.12, 0), (q+.12, .42), (q, .5), (q, .2)], XI, UT, z, 'y', 36, 'grey'); B.lathe([(q, .21), (0, .21)], XI, UT, z, 'y', 36, 'black'); B.lathe([(.36, .4), (.36, .52), (0, .52)], XI, UT, z, 'y', 16, 'dark'); [B.beam((XI+.34*math.cos(t), UT+.46, z+.34*math.sin(t)), (XI+q*math.cos(t), UT+.46, z+q*math.sin(t)), .05, .1, 'dark') for t in [2*pi*k/8 for k in range(8)]]
    for f, x in ((93.75, .9), (97.9, -.9), (102.2, .8)): mushroom(B, XI+x, UT, Z(f), .3, .75)
    B.tube([(XI-.5, UT, Z(102.6)), (XI-.5, UT+1.4, Z(102.6)), (XI-.5, UT+1.65, Z(102.9))], .16, 10, 'grey')
    # her whistles and siren on its fore end
    for w_, r0 in ((3.2, .16), (-3.2, .12)): x = XI+w_*FT; B.tube([(x, UT, Z(87.0)), (x, UT+.8, Z(87.0))], .05, 6, 'grey'); B.lathe([(r0, 0), (r0, .5), (r0*.6, .58), (r0*1.1, .7), (r0*1.1, 1.1), (0, 1.16)], x, UT+.75, Z(87.0), 'y', 16, 'brass')
    # the surface search set's little tripod
    zf = Z(93.6)+.0; pt = UT+3.3; [B.rod((XI+1.35*math.sin(t), UT, zf+1.35*math.cos(t)), (XI+.4*math.sin(t), pt, zf+.4*math.cos(t)), .055, 7, 'grey') for t in (.5, .5+2*pi/3, .5+4*pi/3)]; B.tube([(XI, UT+.0, zf), (XI, pt+.8, zf)], .1, 12, 'grey'); c = ring_of(XI, zf, .95, n=24); B.prism(c, pt-.08, pt, 'grey'); lines_on(B, c+[c[0]], pt, h=.9, every=.8); radar_sg(B, XI, pt+.8, zf, .25)
    # the great cowl on its fore corner, the lookouts' and lamps' platforms on its sides
    x, z = XI+(w+2.4)*FT, Z(88.9); B.lathe([(.5, 0), (.68, .3), (.72, .9), (.72, 2.9), (.9, 3.1), (.9, 3.3), (.7, 3.3), (.7, 3.0), (0, 3.0)], x, y(114.8), z, 'y', 30, 'grey'); B.lathe([(.7, 3.02), (0, 3.02)], x, y(114.8), z, 'y', 24, 'black'); B.beam((XI+hw, y(117), z), (x, y(117), z), .5, .8, 'grey'); B.lathe([(.74, 0), (.76, .04), (.74, .08)], x, y(119), z, 'y', 30, 'grey')
    LAMPS.clear()
    for sg in (1, -1):
        v = y(115.2) if sg > 0 else y(119.6); f = 93.4 if sg > 0 else 97.4; zz = Z(f); q = [(XI+sg*hw, zz-2.6), (XI+sg*(hw+1.6), zz-2.6), (XI+sg*(hw+2.35), zz-1.5), (XI+sg*(hw+2.5), zz), (XI+sg*(hw+2.35), zz+1.5), (XI+sg*(hw+1.6), zz+2.6), (XI+sg*hw, zz+2.6)]; q = q if sg > 0 else q[::-1]
        deck_plate(B, q, v, .11); light_shield(B, q[1:-1] if False else q, v, .95); [bracket(B, (XI+sg*hw, zz+e), (XI+sg*(hw+2.1-abs(e)*.25), zz+e), v-.1, 1.3, .06) for e in (-2.0, -.7, .7, 2.0)]; LAMPS.append((XI+sg*(hw+1.35), v+.02, zz, sg)); lookout(B, XI+sg*(hw+1.0), v, zz-1.9, sg*pi/2); signal12(B, XI+sg*(hw+1.0), v, zz+1.9, sg*pi/2, 1.2)
        B.rungs(XI+sg*hw, L4+.3, UT-.2, Z(100.6), 'x+' if sg > 0 else 'x-', .42, .33, .11); us.light36 if False else None
        for f_, vv in ((89.0, 113.6), (97.0, 113.6), (102.0, 113.6), (102.6, 121.0), (90.6, 124.4)):
            if sg > 0 or f_ != 97: B.port(XI+sg*hw, y(vv), Z(f_), 'x+' if sg > 0 else 'x-', .16)
        B.door(XI+sg*hw, L4+.15, Z(94.6) if sg < 0 else Z(98.6), 'x+' if sg > 0 else 'x-', .72, 1.6); B.door(XI+sg*hw, v+.12, zz+.0, 'x+' if sg > 0 else 'x-', .66, 1.5)
        # steam pipes run up it
        for f_, rr_ in ((103.2, .13), (100.0, .1), (88.4, .1) if sg < 0 else (101.2, .09)): x_ = XI+sg*(hw+rr_+.03); B.tube([(x_, L4+.1, Z(f_)), (x_, UT-.2, Z(f_)), (x_+sg*.38, UT+.1, Z(f_)), (x_+sg*.38, UT+1.2, Z(f_))], rr_, 9, 'grey'); [B.cube(rr_*2+.1, .06, rr_*2+.12, x_, lerp(L4, UT, e), Z(f_), 'grey') for e in (.2, .45, .7)]
        lines_on(B, IS([(HW+.3, 101.4), (HW+.3, 88.0)], sg), L4, every=1.4)


LAMPS = []


# ---- the after end of her island: the after director, the mast behind her uptakes ----------------------------------------------------------------------------
def after_island(out):
    B = P('After_Island'); out.append(B); zd = Z(106.9); DF = y(112.9); r = 1.36; tube_house(B, zd, L4, DF, r, rings=(L4+.5,), door=None, rungs=None, x=XI); mk37(B, XI, DF, zd, True)
    for sg in (1, -1):
        w, f, v, _, R = HIGH[1]; x, z = XI+sg*w*FT, Z(f); a0 = -pi/2+.0; tub(B, x, L4+.012, z, R, 1.16, n=26, floor=.12, a0=(-pi+.75 if sg > 0 else .75), a1=(pi-.75 if sg > 0 else 2*pi-.75)); deck_plate(B, IS([(HW-.2, f+1.2), (w-1.0, f+1.0), (w-1.0, f-1.0), (HW-.2, f-1.2)], sg), L4+.004, .12); oerlikon_seat(B, x, L4+.012, z); [bracket(B, (XI+sg*HW*FT, z+e), (XI+sg*(w+2.6)*FT, z+e), L4-.12, 1.5, .06) for e in (-.6, .6)]
        ready_box(B, XI+sg*5.0*FT, L4, Z(105.0), .9, .8, .45, sg*pi/2)
    lines_on(B, IP([(HW+.3, 106.3), (2.3, 108.8), (-2.3, 108.8), (-HW-.3, 106.3)]), L4, every=1.2)
    # her after mast, stepped against the uptakes: its yard, its gaff, the beacon on its truck
    zm = Z(104.4)-.42; yt = y(164.0); pole(B, (XI, L4, zm), (XI, yt, zm), table([(L4, .22), (y(140), .17), (yt, .09)]), 16); [B.beam((XI, v, zm), (XI, v, zm+.5), .3, .12, 'grey') for v in (y(114), y(121), y(128))]
    v = y(143); hy = 4.4; B.tube([(XI-hy, v+.06, zm), (XI, v, zm), (XI+hy, v+.06, zm)], .06, 8, 'grey'); [B.rod((XI+q*hy*.9, v+.05, zm), (XI, v+2.6, zm), .012, 4, 'rail') for q in (-1, 1)]; [B.rod((XI+q*hy*t, v, zm), (XI+q*(1.0+1.4*t), UT+.1, zm+.6), .009, 3, 'rail') for q in (-1, 1) for t in (.4, .65, .9)]
    B.tube([(XI, y(147), zm), (XI, y(154), zm-3.0)], .045, 7, 'grey'); B.rod((XI, y(154), zm-3.0), (XI, y(161), zm), .01, 4, 'rail'); B.rod((XI, y(153.8), zm-2.95), (XI, L4+1.2, zm-1.6), .008, 3, 'rail')
    for h in (y(152), y(157)): B.lathe([(.46, 0), (.46, .04), (.1, .2)], XI, h, zm, 'y', 14, 'grey'); [B.lathe([(.07, 0), (.07, .16), (0, .2)], XI+q*.34, h+.05, zm, 'y', 10, 'glass') for q in (-1, 1)]
    B.lathe([(.1, 0), (.24, .1), (.24, .6), (.12, .75), (0, .78)], XI, yt, zm, 'y', 16, 'grey')
    for k in range(int((yt-UT)/.38)): B.tube([(XI-.15, UT+.38*k, zm-.1), (XI-.15, UT+.38*k, zm-.26), (XI+.15, UT+.38*k, zm-.26), (XI+.15, UT+.38*k, zm-.1)], .012, 4, 'rail')
    [B.rod((XI+q*.05, y(150), zm), (XI+q*5.0*FT, UT+.05, Z(100)), .014, 4, 'rail') for q in (-1, 1)]


# ---- the crane abaft her island, its boom stowed forward along her starboard side ----------------------------------------------------------------------
def crane_(out):
    B = P('Crane'); out.append(B); x, z = -37.4*FT, Z(111.9); b = SD; top = y(113.0); x = XI-.0; z = Z(113.0)+.0
    B.lathe([(.95, 0), (.95, .14), (.74, .24), (.7, 1.6), (.82, 1.7), (.82, 1.9), (.56, 2.0), (.4, top-b-1.1), (.62, top-b-.6), (.66, top-b), (0, top-b+.04)], x, b, z, 'y', 30, 'grey'); B.lathe([(.7, 0), (.3, .3), (0, .32)], x, top, z, 'y', 20, 'grey'); [B.beam((x+.72*math.cos(t), b+.2, z+.72*math.sin(t)), (x+.72*math.cos(t), b+1.6, z+.72*math.sin(t)), .07, .1, 'grey') for t in [2*pi*k/10 for k in range(10)]]; B.rungs(x+.42, b+2.2, top-1.2, z, 'x+', .4, .34, .16); B.box(1.1, .9, 1.0, x-1.4, b+.5, z-.4, .06, 'grey'); B.cyl(.34, .9, x-1.4, b+1.15, z-.2, 'x', 18, .02, 'dark')
    # its boom: four chords laced, topped up over her starboard walk
    o = Vector((x-1.0, b+2.3, z+.5)); e = Vector((XI-(12.4+2.4)*FT, y(107.6), Z(98.2))); d = (e-o); l = d.length; u = d.normalized(); s = Vector((0, 1, 0)).cross(u).normalized(); q = u.cross(s); N = 16; hf = lambda t: lerp(.14, .4, min(1, t/.25)) if t < .25 else .4 if t < .65 else lerp(.4, .13, (t-.65)/.35)
    C = [[o+d*(i/N)+s*(hf(i/N)*a)+q*(hf(i/N)*c) for i in range(N+1)] for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for c in C: B.tube([tuple(v) for v in c], .05, 5, 'grey')
    for k in range(4):
        f_, g_ = C[k], C[(k+1) % 4]
        for i in range(N): B.rod(tuple(f_[i] if i % 2 else g_[i]), tuple(g_[i+1] if i % 2 else f_[i+1]), .024, 4, 'grey')
        for i in range(0, N+1, 2): B.rod(tuple(f_[i]), tuple(g_[i]), .024, 4, 'grey')
    B.beam(tuple(Vector((x-.5, b+2.2, z+.2))), tuple(o), .5, .5, 'grey'); B.cyl(.24, .16, e.x, e.y+.1, e.z, 'x', 16, .02, 'dark'); [B.rod((x-.1+w, top+.1, z+.1), tuple(e+Vector((w, .25, 0))), .016, 4, 'rail') for w in (-.1, .1)]; B.rod(tuple(e), tuple(e-Vector((0, 1.5, 0))), .016, 4, 'rail'); B.box(.2, .42, .18, e.x, e.y-1.7, e.z, .03, 'dark'); B.beam((XI-HW*FT, y(105.2), Z(98.6)), (e.x+.3, y(106.0), Z(98.6)), .1, .16, 'grey') if False else None


def rigging(out):
    w = P('Rigging'); out.append(w); zt, zm = Z(80.8), Z(104.4)-.42
    for q in (-1, 1):
        A, B = Vector((XI+q*1.5, y(178)-2.4, zt)), Vector((XI+q*.9, y(157), zm)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.7*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*.7*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((XI+q*3.4*FT, TP+.1, Z(77.4)), (XI+q*7.6*FT, L4+1.3, Z(76.0)), .018, 4, 'rail'); w.rod((XI+q*2.0*FT, TP+.1, Z(76.8)), (XI+q*5.4*FT, L4+1.3, Z(72.0)), .018, 4, 'rail'); w.rod((XI+q*3.0*FT, TP, Z(87.4)), (XI+q*4.0*FT, UT+.1, Z(88.2)), .018, 4, 'rail')
