"""Steel Currents: Naval Battles. HMS Illustrious as she was in the winter of 1940 and 1941, off Taranto and Malta: her hangar
a steel box under an armoured flight deck, sixteen 4.5-inch in eight twins at the deck's four corners, six eight-barrelled
pom-poms, her island and her one great funnel to starboard.

*Measured* off the Admiralty's own drawings of her and the Victorious (Director of Naval Construction, November 1936, an eighth
of an inch to the foot; National Maritime Museum, Greenwich): the profile, the flight deck and the four levels of her island,
her upper and lower gallery decks, and twelve cross sections. *From photographs*: her gunhouses, the front of her bridge.
*Worked out*: the fittings of her walls. Her lines are illustrious_lines.py's; her kit is her navy's (royalnavy.py, kgv.py).
Places are feet aft of her forward perpendicular (`Z`), feet of half-breadth (`X`), feet over her keel (`Y`), as the drawings
give them; her island's half-breadths are from its own middle line, 41 ft to starboard, its inboard side positive (`I`).
The game lays her flight deck and cuts its two lifts in it, and fits out her hangar."""
from common import *
from hullform import FT
from illustrious_lines import L, STATIONS, STERN, DR, HD, LG, UG, FD, f as FR
from parts import bilge_keel, rudder, radar_ye
from usn_cruiser import pole, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, capstan, shield
from kgv import starfish, ladder, raft_wall, both, X_, crane_rn
from rodney import lamp18
from fiji import aerial279

Z = lambda a: (351.4-a)*FT
Y = lambda h: (h-DR)*FT
T_ = lambda pts: table(sorted(pts))
bk.on = lambda x, z: Y(LG)
K_ = Deck(L, .0); ME = K_.ME
DP = 64.3                                                                               # the floor of her 4.5-inch platforms, feet
UND = FD-1.4                                                                              # the underside of her flight deck
AD, BD, CD, DD_ = 74.1, 82.1, 90.5, 98.2                                                    # her island's decks, A to D
XI = -41.0*FT

# ---- her flight deck: half its breadth to port and to starboard, where her guns' wells are cut in it, how it falls away aft
GUNS = [(38.7, 108.0), (38.7, 132.4), (38.5, 619.7), (38.5, 643.8)]                     # her 4.5-inch: (half-breadth, a)
WELL = 7.9
_E = [(-25.8, .3), (-25.3, 2.2), (-23.6, 4.3), (-21, 5.8), (-17.5, 6.4), (8.3, 6.4), (8.4, 18), (11.7, 20.7), (26.5, 25.8), (42.8, 30.8), (43.0, 34.7), (52.4, 34.9), (96, 35.2), (124, 35.3), (139.4, 38.8), (161, 46.9)]
_A = [(388, 46.4), (421, 44.6), (427.7, 40.7), (439.6, 40.7), (446, 44.6), (485, 46.6), (494, 46.6), (499, 43.3), (523, 43.3), (527, 46.7), (591.5, 45.3), (612, 38.2), (627, 35.8), (651, 35.6), (711, 35.6), (711.3, 27.4), (714, 23), (718.4, 19.7), (726.3, 19.7)]
EP0 = T_(_E+[(200, 46.4), (205, 42.5), (224, 42.4), (230, 46.2), (255.5, 46.2), (256, 53), (279.7, 53), (283.6, 46.4), (324, 46.4), (328.6, 53), (375.8, 52.5), (376.2, 46.5)]+_A)
ES0 = T_(_E+[(195, 47), (200, 43.4), (211.5, 43.4), (216, 47), (244, 47), (256, 53.8), (352, 53.5), (364, 46.6), (376, 46.5)]+_A)
def notch(v, a):
    for w, c in GUNS:
        if abs(a-c) < WELL: v = min(v, w-math.sqrt(WELL**2-(a-c)**2))
    return v
def E(sg, a): return notch((EP0 if sg > 0 else ES0)(a), a)
DH = table([(-30, FD), (655, FD), (672, 66.45), (687, 65.8), (700, 64.9), (712, 63.8), (727, 62.0)])      # its height
KN = sorted({*[a for a, _ in _E+_A], 200, 205, 224, 230, 255.5, 256, 279.7, 283.6, 324, 328.6, 375.8, 376.2, 195, 211.5, 216, 244, 352, 364, 672, 687, 700, *[c+WELL*math.sin(t) for _, c in GUNS for t in [pi/2*i/8 for i in range(-8, 9)]]})
LIFT = [(97.8, 143.0), (608.7, 654.0)]; LW = 11.1

# ---- her side over her hangar deck: how far out it stands at her two galleries and under her flight deck; where it is cut open
WL = T_([(-5.6, .4), (-.2, 5.7), (9, 9.9), (24.5, 16.3), (44.5, 23.2), (64.3, 28.6), (84.4, 33.6), (104, 37.6), (132, 41.5), (170, 45.2), (208, 46.8), (276, 48.0), (308, 48.0), (368, 47.9), (436, 48.4), (476, 48.4), (528, 47.6), (560, 46.3), (600, 42.1), (644, 35.6), (657, 33), (681, 27.7), (693, 24.6), (709, 20.0), (716, 15.0), (720.4, 8.5), (722.4, .4)])
WU = T_([(-17.2, .4), (-14.5, 4.5), (-10, 8.3), (7.6, 15.2), (24.5, 21), (54, 30), (75, 34.0), (96, 37), (110, 38.6), (148, 43.5), (170, 45.6), (208, 46.6), (276, 48.0), (308, 48.0), (368, 47.9), (436, 48.4), (476, 48.3), (528, 47), (560, 46), (600, 43.4), (640, 37.5), (662.7, 35), (691, 30), (706.7, 25.8), (715, 20.6), (722.5, 11), (725.7, .5)])
OUTB = T_([(244, 0), (256, 1), (352, 1), (364, 0)])                                          # abreast her island her starboard side flares out to carry it
def width(k, a, sg):
    if k == 0: return L.half(Z(a), Y(HD)-.002)/FT
    w = (WL if k == 1 else WU)(a); o = OUTB(a) if sg < 0 else 0; return w+o*(1.6 if k == 1 else 3.6)
STEM, TAIL, LV = (-3.3, -5.6, -17.2), (718.5, 722.4, 725.7), (HD, LG, UG)
def at_a(k, u): return lerp(STEM[k], 40, u/40) if u < 40 else lerp(680, TAIL[k], (u-680)/40) if u > 680 else u
def S(sg, u, h):
    """The point of her side at a height over her hangar deck; u runs 0 to 720 from her stem to her stern."""
    k = 0 if h <= LG else 1; t = (h-LV[k])/(LV[k+1]-LV[k]); p = [(width(j, at_a(j, u), sg), at_a(j, u)) for j in (k, k+1)]; w, a = lerp(p[0][0], p[1][0], t), lerp(p[0][1], p[1][1], t); return (sg*w*FT, Y(h), Z(a))
def U(a, h):
    k = 0 if h <= LG else 1; t = (h-LV[k])/(LV[k+1]-LV[k]); e0, e1 = lerp(STEM[k], STEM[k+1], t), lerp(TAIL[k], TAIL[k+1], t); return 40*(a-e0)/(40-e0) if a < 40 else 680+40*(a-680)/(e1-680) if a > 680 else a
def wt(sg, a): return E(sg, a)-.6 if not (92 < a < 148 or 604 < a < 660) else 30.6                       # under her flight deck
Q0, Q1 = 44.9, 50.2
OPEN = [(709.6, 720.0, Q0, Q1), (697.5, 707.3, Q0, Q1), (685.2, 695.5, Q0, Q1), (673.6, 683.2, Q0, Q1), (662.6, 671.4, Q0, Q1), (581.2, 603.2, Q0, Q1), (556.4, 572, Q0, Q1), (580.9, 596, 52.4, 57.8), (489, 556, 52.4, 58.4), (438.6, 483.4, 52.2, 58.8), (389.5, 426.6, 52.2, 58.8),
        (372.8, 387, Q0, Q1), (353.5, 370.8, Q0, Q1), (372.8, 386.5, 52.4, 57.8), (216.5, 243, 44.7, 49.4), (179.5, 194.6, 44.7, 49.4), (161.2, 171, Q0, Q1), (149, 159, Q0, Q1), (161.2, 171, 52.4, 57.8),
        (64.6, 83.6, 52.4, 57.2), (44.6, 63, 52.4, 57.2), (25, 42.8, 52.4, 57.2), (9, 23, 52.4, 57.2), (-6.6, 1.2, 52.8, 56.6)]
def openings(sg): return [o for o in OPEN if not (sg < 0 and 340 < o[0] < 388)]

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = rn.KINDS
POM = [(47.5, 266.7, 67.0, pi/2), (47.4, 339.0, 67.0, pi/2), (47.5, 365.0, 67.0, pi/2), (-39.0, 184.9, 67.0, 0), (-39.0, 220.9, 69.6, 0), (-38.9, 369.6, 67.0, pi)]
SEATS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, a) in enumerate(GUNS): SEATS.append(('qf45', f'Gun_{s}{i+1}', sg*w*FT, Y(DP)+.02, Z(a), 0 if i < 2 else pi))
for i, (w, a, h, r) in enumerate(POM): SEATS.append(('pom8', f'Pom_{i+1}', w*FT, Y(h), Z(a), r))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['qf45'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'train': 2.6, 'on': {}, 'aa': [
    ('pom8', 'QF 2-pdr Mk VIII octuple', 40, .3, 3200, 'pompom', (-.17, 1.40), ['Her six eight-barrelled pom-poms: three at the edge of her flight deck to port, two before', 'her island, the after one raised, and one abaft it.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 12, -2), 14.8), 'bow': ((84, 38, 168), (0, 8, 60), 32), 'quarter': ((-96, 44, -190), (0, 8, -60), 32), 'port': ((280, 40, 0), (0, 10, 0), 48), 'stbd': ((-280, 30, 0), (0, 10, 0), 48), 'top': ((0, 520, 0), (0, 0, .01), 27),
         'island': ((-54, 34, 66), (-12, 21, 14), 36), 'islandp': ((26, 32, 62), (-12, 22, 16), 36), 'islanda': ((20, 34, -44), (-12, 22, 8), 38), 'nav': ((6, 24, 56), (-12, 21, 26), 26), 'isl2': ((-46, 22, 8), (-12, 19, 16), 40),
         'fwd': ((44, 21, 118), (6, 10, 82), 44), 'nose': ((22, 12, 146), (0, 9, 106), 40), 'gun': ((38, 18, 96), (10, 11, 70), 36), 'boats': ((50, 14, -8), (12, 9, -26), 48), 'aft': ((44, 20, -128), (4, 9, -92), 44), 'stern': ((20, 12, -148), (0, 8, -104), 40), 'under': ((40, -14, -138), (0, -3, -84), 34), 'sides': ((-48, 12, 84), (-13, 9, 52), 48), 'midp': ((52, 22, 40), (12, 11, 12), 44)}
LAMPS = [(49.3*FT, Y(UG)+.1, Z(519.9), 1), (48.8*FT, Y(UG)+.1, Z(207.7), 1)]


def I(pts): return [(XI+w*FT, Z(a)) for w, a in pts]                                         # places on her island
def IB(half): return I(half+[(-w, a) for w, a in half[::-1] if abs(w) > 1e-6])


def build():
    out = []; H = P('Hull'); top = L.shell(H, STATIONS, STERN, rows=34, across=6, camber=0); H.crease = 40; out.append(H)
    underwater(out); sides(out); galleries(out); flight_deck(out); edges(out); sponsons(out); bow(out); stern(out); boats(out); posts(out)
    island(out); bridge(out); funnel(out); mast(out); masts(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'qf45': 28, 'pom8': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); Q = 1/FT
    K_.screws(K, [(17.5, FR(556), 10.4, 21.2, FR(610), 9.4, ((FR(607.4), 8.0, 24.0),), 14.0), (.01, FR(619), 8.3, .01, FR(653.6), 8.3, (), 4.0)])
    # her skeg: the bossing her middle shaft runs out through, and the arch over its screw down to her rudder's head
    K.loft([[(x*(1 if k in (0, 3) else 1), Y(h), Z(a)) for k, (a, h) in enumerate([(596, 0), (617, 0), (628, 4.2), (637, 6.6), (650, 6.9), (650.6, 9.7), (642, 11.6), (641, 15.0), (645, 18.2), (620, 19), (600, 8)])] for x in (-.3, .3)], 'hull')
    K.lathe([(0, 0), (.42, 0), (.62, 1.0), (.62, 4.4), (.5, 5.6), (0, 5.6)], 0, Y(8.3), Z(651.5), 'z', 26, 'hull')
    rudder(K, [(Y(.5), Z(666.0)), (Y(9), Z(665.6)), (Y(16.6), Z(665.2))], [(Y(.5), Z(684.6)), (Y(9), Z(685.4)), (Y(16.6), Z(684.4))], .95, x=0); K.lathe([(.5, 0), (.5, 1.2)], 0, Y(16.4), Z(673), 'y', 24, 'hull')
    bilge_keel(K, L, Z(470), Z(238), y=lambda z: Y(3.4)+.00016*abs(z-Z(352))**2, d=1.0)


# ---- on her side, under her hangar deck ---------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.port_seg = 10; out.append(F); F.tube([(0, y, L.z(L.stem((y-L.base)/FT))+.02) for y in [lerp(Y(2), Y(HD), i/24) for i in range(25)]], .1, 8, 'hull')
    zz = [lerp(Z(716), Z(-3), i/170) for i in range(171)]; half = lambda z, h: L.half(z, Y(h))
    for sg in (1, -1):
        F.tube([(sg*(half(z, HD-.1)+.02), Y(HD)-.03, z) for z in zz], .06, 6, 'grey')
        # her armour belt: its lower and upper lips, its ends, its butts
        a0, a1 = 206, 520; rn_ = [lerp(Z(a1), Z(a0), i/90) for i in range(91)]
        for h in (29.6, HD-.5): F.tube([(sg*(half(z, h)+.02), Y(h), z) for z in rn_], 1, mat='grey', sq=(.08, .08))
        for a in (a0, a1): F.tube([(sg*(half(Z(a), h)+.02), Y(h), Z(a)) for h in [lerp(28.6, HD-.5, i/8) for i in range(9)]], 1, mat='grey', sq=(.08, .08))
        for a in range(222, 520, 16): F.tube([(sg*(half(Z(a), h)+.004), Y(h), Z(a)) for h in (30, 36, 42)], .02, 4, 'grey')
        for h, a0, a1, st, skip in ((40.3, 10, 712, 11.6, ()), (33.6, 24, 206, 12.4, ()), (33.6, 524, 704, 12.4, ())):
            a = a0
            while a < a1: side_port(F, L, sg, Z(a), Y(h), .16); a += st*(1.0 if int(a) % 3 else 1.35)
        for a in (36, 92, 176, 262, 348, 432, 520, 604, 684):                                       # rungs up her side
            v = Y(29.5)
            while v < Y(HD)-.3: x = L.half(Z(a), v); F.tube([(sg*(x-.02), v, Z(a)-.2), (sg*(x+.11), v, Z(a)-.2), (sg*(x+.11), v, Z(a)+.2), (sg*(x-.02), v, Z(a)+.2)], .016, 4, 'rail'); v += .36
        for a in range(60, 700, 32): F.tube([(sg*(half(Z(a), 43)-.05), Y(43), Z(a)), (sg*(half(Z(a), 42.6)+.09), Y(42.6), Z(a)), (sg*(half(Z(a), 32)+.09), Y(32), Z(a))], .05, 6, 'grey')
        for a in (150, 300, 480, 560): F.beam((sg*(half(Z(a), 36)+.08), Y(37), Z(a)), (sg*(half(Z(a), 30)+.1), Y(30), Z(a)), .24, .44, 'grey')
        # her accommodation ladders under her galleries; boat booms swung in
        for a0, a1 in ((567, 592), (214, 236)): F.stairs((sg*(half(Z(a1), 30)+.62), Y(30), Z(a1)) if a0 > 300 else (sg*(half(Z(a0), 30)+.62), Y(30), Z(a0)), (sg*(half(Z(a0 if a0 > 300 else a1), 44)+.6), Y(HD)+.1, Z(a0 if a0 > 300 else a1)), .7)
        for a0, a1 in ((398, 452), (126, 168)): F.tube([(sg*(half(Z(a), 42.6)+.24), Y(42.6), Z(a)) for a in [lerp(a0, a1, i/6) for i in range(7)]], .13, 10, 'wood'); [F.cube(.4, .12, .16, sg*(half(Z(a), 42)+.1), Y(42.2), Z(a), 'grey') for a in (a0+4, (a0+a1)/2, a1-4)]
    # anchors: two in their hawses to starboard, one to port, their mouths low in her flare
    for sg, a in ((-1, 11.1), (-1, 23.6), (1, 11.1)):
        h = 42.6; z = Z(a); x = half(z, h)*1.0; yaw = math.atan2(half(z-.8, h)-half(z+.8, h), 1.6); b = math.atan2(half(z, h+1.4)-half(z, h-2.4), 3.8*FT)
        with F.at(T(sg*(x+.1), Y(h), z) @ RY(sg*(pi/2-yaw)) @ RX(b) @ Matrix.Scale(1.12, 4)):
            F.lathe([(.74, -.3), (.9, -.12), (.9, .05), (.7, .15), (.6, .02), (.6, -.24)], 0, .1, 0, 'z', 28, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.75, .2), .3, .28, 'dark'); F.box(1.9, .42, .36, 0, -1.82, .22, .06, 'dark')
            for q in (-1, 1): F.side([(.06, -1.76), (.42, -1.76), (.37, -.85), (.24, -.5), (.09, -.85)], .3, q*.74, mat='dark')
    e = .3; [F.tube([(s*e, Y(h), L.z(L.stern(h))-.1) for h in (29, 33, 37, 41, 44)], .025, 6, 'rail') for s in (1, -1)]; [F.rod((-e, Y(h), L.z(L.stern(h))-.1), (e, Y(h), L.z(L.stern(h))-.1), .016, 5, 'rail') for h in [29+1.1*i for i in range(14)]]


# ---- her side over her hangar deck: her two galleries, cut open where they were ------------------------------------------------------------
def galleries(out):
    G = P('Galleries'); G.crease = 34; out.append(G); D_ = P('Gallery_Decks'); out.append(D_)
    base = [0, 1.2, 3, 5.5, 9, 13, 18, 24, 31, *range(40, 681, 10), 688, 695, 701, 706, 710, 713.5, 716, 718, 719.3, 720]
    for sg in (1, -1):
        OP = [(U(a0, (h0+h1)/2), U(a1, (h0+h1)/2), h0, h1) for a0, a1, h0, h1 in openings(sg)]
        us = sorted({round(u, 3) for u in base+[q for o in OP for q in o[:2]]}); us = [u for i, u in enumerate(us) if not i or u-us[i-1] > .02]; hs = sorted({HD, LG, UG, *[q for o in OP for q in o[2:]]})
        V = [S(sg, u, h) for u in us for h in hs]; n = len(hs); F = []
        for i in range(len(us)-1):
            for j in range(n-1):
                um, hm = (us[i]+us[i+1])/2, (hs[j]+hs[j+1])/2
                if any(a < um < b and c < hm < d for a, b, c, d in OP): continue
                q = (i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j); F.append(q if sg < 0 else q[::-1])
        L.add(G, V, F, 'grey')
        # each opening: its corners rounded, a bead round it, its plating turned in
        for a, b, c, d in OP:
            r = .95; ku = lambda u: u; P_ = []
            for cu, ch, su, sh in ((a+r, c+r, -1, -1), (b-r, c+r, 1, -1), (b-r, d-r, 1, 1), (a+r, d-r, -1, 1)):
                t0 = {(-1, -1): pi, (1, -1): 1.5*pi, (1, 1): 0, (-1, 1): .5*pi}[(su, sh)]; arc = [(cu+r*math.cos(t0+pi/2*k/5), ch+r*math.sin(t0+pi/2*k/5)) for k in range(6)]; P_ += arc
                C = [S(sg, cu+su*r, ch+sh*r)]+[S(sg, u, h) for u, h in arc]; ff = [(0, k+1, k+2) for k in range(5)]; G.add(C, ff, 'grey'); G.add(C, [f_[::-1] for f_ in ff], 'grey')
            Q = [S(sg, u, h) for u, h in P_]; G.tube([(x+sg*.01, y, z) for x, y, z in Q], .055, 6, 'grey', closed=True)
            m = len(Q); W = Q+[(x-sg*.32, y, z) for x, y, z in Q]; ff = [(k, (k+1) % m, m+(k+1) % m, m+k) for k in range(m)]; G.add(W, ff, 'grey'); G.add(W, [f_[::-1] for f_ in ff], 'grey')
            if d-c > 5 and b-a > 8:                                                                    # guard rails across the wide ones
                for h in (c+1.2, c+2.4, c+3.4): G.tube([tuple(p_-(sg*.1 if k == 0 else 0) for k, p_ in enumerate(S(sg, u, h))) for u in [lerp(a+.1, b-.1, i/6) for i in range(7)]], .02, 4, 'rail')
                k = max(2, round((b-a)/6)); [G.rod(tuple(p_-(sg*.1 if j == 0 else 0) for j, p_ in enumerate(S(sg, lerp(a, b, i/k), c))), tuple(p_-(sg*.1 if j == 0 else 0) for j, p_ in enumerate(S(sg, lerp(a, b, i/k), c+3.5))), .025, 5, 'rail') for i in range(1, k)]
        # from her upper gallery up to her flight deck, straight
        aa = sorted({8.4, 711.0, *[a for a in KN if 8.4 < a < 711], *range(12, 711, 10)}); aa = [a for i, a in enumerate(aa) if not i or a-aa[i-1] > .05]; V = []
        for a in aa: V += [(sg*min(width(2, a, sg), 99)*FT, Y(UG), Z(a)), (sg*wt(sg, a)*FT, Y(UND), Z(a))]
        F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(aa)-1)]; G.add(V, F if sg < 0 else [f_[::-1] for f_ in F], 'grey')
        rim = lambda h, r=.05: G.tube([S(sg, u, h) for u in us], r, 5, 'grey'); rim(LG); rim(UG)
        # scuttles, doors and pipes along what is left whole of her
        rng = random.Random(7 if sg > 0 else 9)
        for h, a0, a1 in ((47.6, 40, 660), (55.2, 86, 700), (62.4, 40, 700)):
            a = a0
            while a < a1:
                blocked = any(o[0]-3 < a < o[1]+3 and o[2]-2 < h < o[3]+2 for o in openings(sg)) or (h < 65 and (94 < a < 150 or 602 < a < 662)) or (h > 60 and wt(sg, a) < width(2, a, sg)-3)
                if not blocked:
                    def q_(u, h_):                                                                        # on the plate itself, which is flat from one frame to the next
                        if h_ < UG: return S(sg, u, h_)
                        i = max(0, min(len(aa)-2, sum(q <= u for q in aa)-1)); e, g = aa[i], aa[i+1]; r_ = (u-e)/(g-e); t = (h_-UG)/(UND-UG)
                        return (sg*lerp(lerp(width(2, e, sg), width(2, g, sg), r_), lerp(wt(sg, e), wt(sg, g), r_), t)*FT, Y(h_), Z(u))
                    p_ = Vector(q_(a, h)); nrm = (Vector(q_(a-.6, h))-Vector(q_(a+.6, h))).cross(Vector(q_(a, h+.6))-Vector(q_(a, h-.6))).normalized()       # square to her plating, however it slopes
                    if nrm.x*sg < 0: nrm = -nrm
                    k = rng.random()
                    with G.at(T(*p_) @ RY(math.atan2(nrm.x, nrm.z)) @ RX(-math.asin(nrm.y))): G.port(0, 0, 0, 'z+', .17) if k < .8 else jbox(G, 0, 0, 0, 0) if k < .9 else hosecoil(G, 0, 0, 0, 0)
                a += rng.choice((6.6, 7.6, 9.4))
        for h in (53.6, 60.4):
            for a0, a1 in ((166, 214), (246, 338), (340, 372), (528, 554), (560, 600)):
                if not any(o[0] < a1 and a0 < o[1] and o[2] < h < o[3] for o in openings(sg)): G.tube([(x+sg*.06, y, z) for x, y, z in ([S(sg, a, h) for a in [lerp(a0, a1, i/8) for i in range(9)]] if h < UG else [(sg*lerp(width(2, a, sg), wt(sg, a), (h-UG)/(UND-UG))*FT, Y(h), Z(a)) for a in [lerp(a0, a1, i/8) for i in range(9)]])], .035, 5, 'grey')
        # floats hung along her: on the plain runs of her upper gallery
        for a in ((258, 268, 296, 306, 316) if sg > 0 else (166, 176, 230, 262, 272, 300, 310, 320, 330)): x = sg*(S(sg, a, 55.3)[0]*sg+.06); raft_wall(G, T(x, Y(55.3), Z(a)) @ RY(sg*pi/2), 1.3, 2.4, False)
    for u, fd in ((0, 1), (720, -1)):                                                              # the bar of her stem over her hangar deck, and of her stern
        hh = [lerp(HD-.3, UG, i/24) for i in range(25)]; R_ = [S(1, u, max(h, HD)) for h in hh]; V = [q for x, y, z in R_ for q in ((x+.012, y, z), (-x-.012, y, z))]; F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(24)]; G.add(V, F if fd < 0 else [f_[::-1] for f_ in F], 'grey'); G.tube([(0, y, z) for x, y, z in R_], .13, 10, 'grey')
    # what stands inside: her hangar's walls, the decks of her galleries, the bulkheads behind her openings
    hw = 31.2; G.crease = 34; B = P('Hangar_Box'); out.append(B); bx = [(hw*FT, Z(660)), (hw*FT, Z(104))]; B.prism(mirror(bx), Y(HD)-.01, Y(UND), 'grey', bottom=False, top=False)
    def ring(k, u0, u1, n=60): return [S(1, lerp(u1, u0, i/n), LV[k]-(.002 if k else 0)) for i in range(n+1)]
    for k, u0, u1, h in ((1, 0, 720, LG), (2, 0, 150, UG), (2, 596, 720, UG)):
        q = [(x-.03, z) for x, y, z in ring(k, u0, u1)]; o = [(x, z) for x, z in q if x > .02]; o = mirror(o); D_.prism(o, Y(h)-.1, Y(h)-.002, 'deck' if k == 1 else 'grey')
    for sg in (1, -1):                                                     # the walls of the rooms along her galleries, seen through her openings
        for a0, a1, h0, h1, w in ((353, 388, HD, UG, 38), (556, 604, HD, UG, 34), (148, 244, HD, UG, 37), (488, 556, LG, UG, 31.5)): D_.wall([(sg*w*FT, Z(a1)), (sg*w*FT, Z(a0))] if sg > 0 else [(sg*w*FT, Z(a0)), (sg*w*FT, Z(a1))], Y(h0), Y(h1), .05, 'grey'); [D_.door(sg*w*FT, Y(h0 if h0 > 45 else HD)+.1, Z(lerp(a0, a1, t)), X_(sg), .72, 1.7) for t in (.25, .7)]
    for a, fd, k in ((104, 1, 1), (661, -1, 0)):                          # the bulkheads at the after end of her cable deck, at the fore end of her quarterdeck
        w = width(k, a, 1)*FT; z = Z(a); D_.slab(-w, w, Y(LV[k]), Y(LV[k+1]), z-.04, z+.04, 'grey')
        for x in (-8.4, -5.0, -1.6, 1.6, 5.0, 8.4): D_.door(x, Y(LV[k])+.12, z+fd*.05, 'z+' if fd > 0 else 'z-', .74, 1.65) if abs(x) not in (5.0,) else D_.port(x, Y(LV[k])+1.5, z+fd*.05, 'z+' if fd > 0 else 'z-', .17)


# ---- her flight deck's plate, which the game takes up and lays afresh; its edges, its underside ------------------------------------------------
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); G = P('Deck_Underside'); out.append(G); as_ = sorted({*KN, 257.4, 337.2, *range(-20, 724, 6), *[q for l in LIFT for q in l]}); as_ = [a for i, a in enumerate(as_) if not i or a-as_[i-1] > .02]
    isl = lambda a: 257.4 < a < 337.2
    for p, dy, mat, up in ((D_, 0, 'deck', True), (G, -1.35, 'dark', False)):
        for a, b in zip(as_, as_[1:]):
            m = (a+b)/2; hole = next((l for l in LIFT if l[0] < m < l[1]), None)
            for lo, hi in (((-1, 1),) if not hole else ((-1, 'a'), ('b', 1))):
                X = lambda k, q: (k*(min(E(k, q), 31.0) if k < 0 and isl(m) and up else E(k, q)-(0 if up else .35))) if k in (-1, 1) else (-LW if k == 'a' else LW)
                V = [(X(lo, a)*FT, Y(DH(a)+dy), Z(a)), (X(hi, a)*FT, Y(DH(a)+dy), Z(a)), (X(hi, b)*FT, Y(DH(b)+dy), Z(b)), (X(lo, b)*FT, Y(DH(b)+dy), Z(b))]; p.add(V, [(0, 1, 2, 3)[::-1] if up else (0, 1, 2, 3)], mat)
    # the steel deck beside her island, which is hers and not the runway's
    W = P('Island_Deck'); out.append(W); aa = [a for a in as_ if 257.4 <= a <= 337.2]; aa = [257.4]+aa+[337.2]; V = []
    for a in aa: V += [(-31.0*FT, Y(FD)-.004, Z(a)), (-E(-1, a)*FT, Y(FD)-.004, Z(a))]
    W.add(V, [(2*i+2, 2*i+3, 2*i+1, 2*i) for i in range(len(aa)-1)], 'deck')


def edges(out):
    F = P('Deck_Edges'); out.append(F)
    for sg in (1, -1):
        q = [(sg*E(sg, a)*FT, a) for a in KN if a > -25.7]; q = [(sg*.0, -25.8)]+q if sg > 0 else [(0, -25.8)]+q; lo = lambda a: DP-.1 if any(abs(a-c) < WELL+.3 for _, c in GUNS) else DH(a)-1.6
        o = [(x, Z(a)) for x, a in q]; A = {round(Z(a), 6): a for _, a in q}; g = lambda z: A[round(z, 6)]; o = o[::-1] if sg > 0 else o; F.wall(o, lambda x, z: Y(lo(g(z))), lambda x, z: Y(DH(g(z)))-.006, .06, 'grey'); F.tube([(x+sg*.04, Y(DH(g(z)))-.08, z) for x, z in o], .07, 6, 'grey'); F.tube([(x+sg*.03, Y(DH(g(z))-1.5), z) for x, z in o if lo(g(z)) > DP], .045, 5, 'grey') if False else None
        for a in range(20, 700, 13):                                                                    # scuppers and the deck-edge lamps
            if not any(abs(a-c) < 9 for _, c in GUNS): x = sg*E(sg, a)*FT; F.cube(.08, .14, .4, x+sg*.03, Y(DH(a))-.26, Z(a), 'dark'); F.box(.12, .12, .22, x+sg*.1, Y(DH(a))-.18, Z(a+5), .02, 'grey')
        # safety nets hung out along her edge: frames, wires, their stanchions folded down
        for a0, a1 in (((173, 198), (232, 254), (285, 322), (390, 420), (447, 484), (529, 574)) if sg > 0 else ((150, 170), (218, 242), (390, 420), (447, 484), (498, 512), (529, 574))):
            y = lambda a: Y(DH(a))-.35; n = max(3, round((a1-a0)/6)); w = 1.15; e = lambda a: E(sg, a)*FT
            for i in range(n+1): a = lerp(a0, a1, i/n); F.beam((sg*e(a), y(a)-.1, Z(a)), (sg*(e(a)+w), y(a)+.12, Z(a)), .06, .07, 'grey'); F.beam((sg*(e(a)+.02), y(a)-.55, Z(a)), (sg*(e(a)+w*.6), y(a), Z(a)), .05, .05, 'grey')
            for k in range(6): F.tube([(sg*(e(a)+w*(k+1)/6), y(a)-.1+.22*(k+1)/6, Z(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]], .03 if k == 5 else .012, 4, 'grey' if k == 5 else 'rail')
            m = round((a1-a0)*FT/.42)
            for i in range(m+1): a = lerp(a0, a1, i/m); F.rod((sg*e(a), y(a)-.1, Z(a)), (sg*(e(a)+w), y(a)+.12, Z(a)), .011, 3, 'rail')
        # brackets under the deck where it stands out past her side
        for a in range(156, 600, 8):
            w = width(2, a, sg)*FT; e = E(sg, a)*FT
            if e > w+.5: F.front([(sg*(w-.1), Y(UND)), (sg*(e-.05), Y(UND)), (sg*(e-.05), Y(UND)-.2), (sg*(w-.1), Y(UND)-min(1.7, .4+(e-w)*.8))], .06, Z(a), mat='grey')
    F.slab(-18*FT, -6.4*FT, Y(UG), Y(FD)-.006, Z(8.4), Z(8.4)+.06, 'grey'); F.slab(6.4*FT, 18*FT, Y(UG), Y(FD)-.006, Z(8.4), Z(8.4)+.06, 'grey')
    # the tongue her accelerator runs out along: its box down to her upper gallery, the sheave in its nose, gallows for its bridles
    q = [(6.2, 8.4), (6.2, -17.5), (5.6, -21), (4.1, -23.6), (2.0, -25.2)]; o = [(w*FT, Z(a)) for w, a in q]; F.prism(both(o), lambda x, z: Y(UG)+max(0, (z-Z(-13)))*.62, Y(FD)-.4, 'grey', top=False)
    F.cyl(1.0, 1.1, 0, Y(FD)-1.35, Z(-20.4), 'x', 36, .05, 'dark'); [F.port(s*6.2*FT, Y(62.6), Z(a), X_(s), .15) for s in (1, -1) for a in (-10, -3, 4)]
    a = 726.3; F.slab(-19.7*FT, 19.7*FT, Y(DH(a)-1.6), Y(DH(a))-.006, Z(a), Z(a)+.06, 'grey')                    # her deck's after edge, a net hung below it
    for i in range(9): x = lerp(-19, 19, i/8)*FT; F.beam((x, Y(60.4), Z(a)), (x, Y(60.9), Z(730.4)), .06, .07, 'grey')
    [F.rod((-19*FT, Y(60.4+.12*k), Z(a+1.0*k)), (19*FT, Y(60.4+.12*k), Z(a+1.0*k)), .03 if k == 4 else .012, 4, 'rail') for k in range(1, 5)]; [F.rod((x, Y(60.4), Z(a)), (x, Y(60.9), Z(730.4)), .011, 3, 'rail') for x in [lerp(-19, 19, i/28)*FT for i in range(29)]]


# ---- the four platforms of her 4.5-inch: sponsons that swell out of her side ------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); A.crease = 30; out.append(A)
    for sg in (1, -1):
        for a0, a1, outw, fw in ((96.5, 148.3, 49.7, 1), (604.4, 659.4, 49.5, 0)):
            def ring_(h):
                t = min(1, max(0, (h-HD)/(57.4-HD))); s_ = t**.8; b0, b1 = (lerp(a0+9, a0, s_), lerp(a1-13, a1, s_)) if fw else (lerp(a0+15, a0, s_), lerp(a1-9, a1, s_)); R = lerp(4, 9.5, s_); pts = []; o_ = []
                for i in range(33):
                    a = lerp(b0, b1, i/32); d = min(a-b0, b1-a); c = R-math.sqrt(max(0, R*R-(R-d)**2)) if d < R else 0; base = (width(0, a, sg)+.25 if h <= LG else width(1, a, sg)) if h < UG else width(2, a, sg)
                    w = max(base-.9, lerp(width(0, a, sg)-.5, outw, s_)-c*min(1, s_*2.5)); o_.append((w, a))
                return [(sg*33*FT, Y(h), Z(b0))]+[(sg*w*FT, Y(h), Z(a)) for w, a in o_]+[(sg*33*FT, Y(h), Z(b1))]
            hs = [HD-.4, 46.5, 49, 51.6, 54, 56, 57.4, 60, DP]; R_ = [ring_(h) for h in hs]; n = len(R_[0]); V = [p for r in R_ for p in r]; F = [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i) for k in range(len(hs)-1) for i in range(n-1)]
            A.add(V, F if sg > 0 else [f_[::-1] for f_ in F], 'grey')
            top = [(x, z) for x, y, z in R_[-1]]; o = top[::-1] if sg > 0 else top; A.prism(o, Y(DP)-.1, Y(DP), 'grey', top=False, bottom=False); A.prism(o, Y(DP)-.05, Y(DP)-.002, 'deck', bottom=False); rim = R_[-1][1:-1]; A.tube(R_[-1], .06, 6, 'grey'); A.tube(R_[6][1:-1], .04, 5, 'grey')
            q = [(x-sg*.18, z) for x, y, z in rim]; q = q[::-1]; lines_on(A, q[1:-1], Y(DP), h=1.0, every=1.5)
            for a in [lerp(a0+6, a1-6, i/5) for i in range(6)]: A.port(sg*(outw+.02)*FT, Y(61), Z(a), X_(sg), .16)
            mid = (a0+a1)/2
            for w, a in GUNS:
                if a0 < a < a1: x, z = sg*w*FT, Z(a); A.lathe([(2.34, -.02), (2.34, .02), (0, .02)], x, Y(DP), z, 'y', 52, 'grey')
            # by her guns: ready-use lockers, the ladder to her flight deck, the drum of a hose
            for a, w in ((a0+19, 47.9) if fw else (a0+5.4, 44.6), (mid+(3 if fw else 0), 47.6), (a1-6, 44.4)): ready_box(A, sg*w*FT, Y(DP), Z(a), 1.1, .9, .55, sg*pi/2)
            e = a1-3.4 if fw else a0+3.6; A.stairs((sg*43*FT, Y(DP), Z(e)), (sg*(E(sg, e)-.2)*FT, Y(FD), Z(e)), .7)


# ---- her cable deck, open along both sides under her flight deck; the round lobes for her light guns at bow and stern -----------------------------
def lobes(F, a_, w_, r, h, sg, k=1.0):
    """A boat-bottomed round platform off her deck's corner, a screen round it, a fourfold half-inch in it."""
    x, z = sg*w_*FT, Z(a_); R = r*FT; F.lathe([(.4, -4.6*FT), (R*.55, -4.0*FT), (R*.88, -2.2*FT), (R, -.4*FT), (R, 0), (0, 0)], x, Y(h), z, 'y', 40, 'grey'); F.lathe([(R-.06, .012), (0, .012)], x, Y(h), z, 'y', 40, 'deck')
    shield(F, ring_of(x, z, R-.03, n=36), Y(h)-.1, Y(h)+1.05, True, every=1.2); quad05(F, x, Y(h)+.02, z, 0 if a_ < 300 else pi, .25); [ready_box(F, x+(R-.55)*math.cos(t), Y(h), z+(R-.55)*math.sin(t), .7, .7, .4, -t+pi/2) for t in (.6, 2.5)]


def bow(out):
    F = P('Cable_Deck'); out.append(F); y = Y(LG); X = lambda w: w*FT
    for sg in (1, -1): lobes(F, .6, sg*sg*14.2, 8.0, 61.6, sg)
    for w, a, h in ((8.2, 86.7, (5.3, 18.9)), (-7.7, 86.7, (-5.1, 18.6)), (-13.7, 86.7, (-10, 30.3))):              # her three cables: holder, stopper, hawse
        x0, z0, x1, z1 = X(w), Z(a), X(h[0]), Z(h[1]); n = 44; F.cable([(lerp(x1, x0, i/n), y+.12, lerp(z1, z0, i/n)) for i in range(n+1)], .1)
        F.lathe([(q, v) for q, v in ((.95, -.02), (.95, .07), (.76, .12), (.62, .22), (.46, .34), (.42, .7), (.48, .96), (.68, 1.1), (.68, 1.22), (.55, 1.32), (0, 1.34))], x0, y, z0, 'y', 32, 'grey'); F.lathe([(1.0, 0), (1.0, .14), (.72, .28), (.5, .28), (.5, .02), (0, .02)], x1, y, z1, 'y', 26, 'grey')
        for t in (.3, .55): xx, zz = lerp(x1, x0, t), lerp(z1, z0, t); F.box(.5, .32, .95, xx, y+.18, zz, .04, 'grey'); F.beam((xx, y+.3, zz), (xx, y+.66, zz-.4), .08, .08, 'dark')
    F.lathe([(q, v) for q, v in ((1.1, -.02), (1.1, .1), (.8, .16), (.6, .3), (.5, .5), (.46, .9), (.56, 1.2), (.8, 1.36), (.8, 1.5), (.6, 1.62), (0, 1.64))], 0, y, Z(77.3), 'y', 36, 'grey')
    for sg in (1, -1):
        for w, a in ((26, 74.6), (23, 52), (16.6, 34), (8.4, 9)):
            F.bitts(sg*X(w), y, Z(a), sg*.3, .2, .75) if False else [F.lathe([(.3, 0), (.3, .06), (.2, .1), (.19, .7), (.27, .76), (.27, .84), (0, .88)], sg*X(w)+q*.05*sg, y, Z(a)+q*.42, 'y', 18, 'grey') for q in (1, -1)]
        for a in (64, 24): mushroom(F, sg*X(3.4), y, Z(a), .3, .8); hosereel(F, sg*X(30 if a > 40 else 13.5), y, Z(a+12), 0, .42, .6)
        for a in (92, 71, 50): F.tube([(sg*X(19 if a > 60 else 12), y, Z(a)), (sg*X(19 if a > 60 else 12), Y(UG)-.1, Z(a))], .14, 14, 'grey')
        for a in (90, 97): ready_box(F, sg*X(22), y, Z(a), 1.2, .9, .6, 0)
        # her deck over her cables: the walk round the tongue, ladders up to it
        lines_on(F, [(sg*(WU(a)-.4)*FT, Z(a)) for a in (-13.6, -10, -6.8)], Y(UG), every=1.3)
        F.stairs((sg*X(8.0), Y(61.6), Z(7.2)), (sg*X(8.0), Y(FD), Z(10.4)), .6) if False else F.rungs(sg*X(12), Y(61.6), Y(FD)-.1, Z(8.4)+.06, 'z+', .42, .32, .12)
    [F.tube([(0, y, Z(a)), (0, Y(UG)-.1, Z(a))], .16, 14, 'grey') for a in (64, 45, 26)]
    F.tube([(0, Y(UG), Z(-16)), (0, Y(FD)+2.4, Z(-16.5))], .05, 8, 'grey') if False else None


def stern(out):
    F = P('Quarterdeck'); out.append(F); y = Y(HD)
    for sg in (1, -1): lobes(F, 718.6, 28.6, 7.6, 61.4, sg)
    capstan_ = lambda x, a: F.lathe([(q, v) for q, v in ((.95, -.02), (.95, .07), (.7, .14), (.5, .3), (.42, .7), (.5, 1.0), (.72, 1.14), (.72, 1.26), (0, 1.32))], x, y, Z(a), 'y', 30, 'grey'); capstan_(0, 678)
    for sg in (1, -1):
        for w, a in ((21, 672), (18, 692), (12, 706), (5.6, 713)): [F.lathe([(.3, 0), (.3, .06), (.2, .1), (.19, .7), (.27, .76), (.27, .84), (0, .88)], sg*w*FT, y, Z(a)+q*.42, 'y', 18, 'grey') for q in (1, -1)]
        for w, a in ((14, 668), (9, 688), (4.6, 700)): F.tube([(sg*w*FT, y, Z(a)), (sg*w*FT, Y(LG)-.1, Z(a))], .13, 14, 'grey')
        for w, a in ((8, 666), (11, 682)): ready_box(F, sg*w*FT, y, Z(a), 1.2, .9, .6, 0)
        mushroom(F, sg*6*FT, y, Z(694), .3, .8); hosereel(F, sg*17*FT, y, Z(680), 0, .42, .6); hatch(F, sg*5.2*FT, y, Z(672), 1.0, 1.4)
        # the admiral's stern walk: scuttles and windows round her after end on both galleries
        for h, us in ((55.2, (684, 690, 696, 702, 707, 711.5, 715, 717.6)), (62.0, ())):
            for u in us:
                x, v, z = S(sg, u, h); x1, _, z1 = S(sg, u+.4, h); ang = math.atan2(sg*abs(z-z1), abs(x-x1)) if False else 0; yaw = math.atan2((z1-z)*-1, (x1-x)) if sg < 0 else math.atan2((z-z1), (x1-x)*-1); q_ = math.atan2(sg*abs(z1-z), -abs(x1-x))
                with F.at(T(x, v, z) @ RY(q_)): F.lathe([(.21, -.03), (.23, .03), (.17, .05), (.16, .0)], ax='z', seg=16, mat='grey'); F.lathe([(.17, .012), (0, .012)], ax='z', seg=14, mat='glass')
    a = 711; [F.port(s*w*FT, Y(62.6), Z(a)-.05, 'z-', .17) for s in (1, -1) for w in (9, 15)]
    F.tube([(.6, Y(UG), Z(723.6)), (.6, Y(UG)+6.4, Z(725.6))], .06, 8, 'grey') if False else None


# ---- her boats in the long recess under her flight deck, her two cranes ------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); B.crease = 32; out.append(B); y = Y(LG)
    for sg in (1, -1):
        # the deck she carries them on, out past her side; its brackets
        o = side([(47.0*FT, Z(485)), (52.3*FT, Z(476)), (52.3*FT, Z(392)), (47.0*FT, Z(387.5))], sg); B.prism(o, y-.16, y-.002, 'grey', top=False); B.prism(o, y-.05, y, 'deck', bottom=False); B.tube([(x, y-.05, z) for x, z in o[(0 if sg > 0 else 0):]], .06, 6, 'grey')
        for a in range(392, 482, 7): B.front([(sg*(WL(a)-.3)*FT, y-.12), (sg*52*FT, y-.12), (sg*52*FT, y-.3), (sg*(WL(a)-.5)*FT, y-1.7)], .06, Z(a), mat='grey')
        def craft(w, a, LL, BB, HH, cab, up=.55):
            launch(B, sg*w*FT, y+up, Z(a), LL, BB, HH, 0, cover=False, cabin=cab)
            for e in (-.32, 0, .32): B.box(BB*.8, .2, .2, sg*w*FT, y+.1, Z(a)+e*LL, .02, 'wood'); [B.beam((sg*w*FT+s*BB*.38, y+.05, Z(a)+e*LL), (sg*w*FT+s*BB*.44, y+.8, Z(a)+e*LL), .1, .1, 'wood') for s in (1, -1)]
        craft(49.4, 456.5, 9.75, 2.6, 1.2, False); craft(49.6, 407, 10.67, 2.7, 1.3, True); craft(38.2, 458.5, 10.67, 2.7, 1.3, True); craft(38.0, 408, 10.97, 2.9, 1.3, True)
        launch(B, sg*37*FT, y+.45, Z(505), 4.88, 1.7, .85, 0, cover=False, cabin=True); launch(B, sg*37*FT, y+.45, Z(526), 4.27, 1.5, .75, 0, cover=True); B.whaleboat(sg*46.4*FT, y+.75, Z(539.5), 9.75, 2.7, 1.15, cover=False); B.whaleboat(sg*36.6*FT, y+.6, Z(541), 8.23, 2.0, .95, cover=True); launch(B, sg*46.6*FT, y+.5, Z(505.5), 7.62, 2.1, 1.0, 0, cover=False, cabin=True)
        for a, l in ((505, 4.6), (526, 4.0), (539.5, 9), (541, 7.6), (505.5, 7)): [B.box(1.5, .4, .16, sg*(46.4 if a in (539.5, 505.5) else 37)*FT, y+.2, Z(a)+e*l, .02, 'wood') for e in (-.28, .28)]
        for a in (548, 531): B.beam((sg*32*FT, Y(UND)-.3, Z(a)), (sg*50*FT, Y(UND)-.3, Z(a)), .16, .3, 'grey'); B.cube(.16, .34, .18, sg*46.4*FT, Y(UND)-.75, Z(a), 'dark'); B.rod((sg*46.4*FT, Y(UND)-.6, Z(a)), (sg*46.4*FT, y+1.7, Z(a)), .02, 4, 'rail')
        # winches and lockers against her hangar's wall
        for a in (433, 484): ready_box(B, sg*34*FT, y, Z(a), 1.4, 1.0, .6, sg*pi/2)
        with B.at(T(sg*36*FT, y, Z(430)) @ RY(pi/2)): B.box(1.7, .3, 1.0, 0, .15, 0, .04, 'grey'); B.cyl(.34, .7, 0, .62, 0, 'x', 20, .03, 'grey'); [B.cyl(.42, .06, e, .62, 0, 'x', 20, .015, 'grey') for e in (-.4, .4)]; B.box(.5, .6, .7, .72, .6, 0, .05, 'grey')
        C = P('Crane_Port' if sg > 0 else 'Crane_Starboard'); C.crease = 28; out.append(C)
        with C.at(T(sg*49.0*FT, y, Z(432.5)) @ RY(pi) @ Matrix.Scale(.8, 4)): crane_rn(C, 0, 0, 0, .02)


# ---- along her flight deck: her pom-poms' rounds, her directors, her great lamps' stages -----------------------------------------------------------------
def posts(out):
    A = P('Deck_Posts'); A.crease = 30; out.append(A)
    for w, a, h, r in POM:
        x, z, R = w*FT, Z(a), 8.1*FT; h0 = Y(FD); A.lathe([(1.85, h0-.05), (1.85, Y(h)-.1), (1.75, Y(h)-.01), (0, Y(h)-.01)], x, 0, z, 'y', 44, 'grey'); sg = 1 if w > 0 else -1
        if h > 68: A.lathe([(1.2, 0), (1.2, .02)], x, h0, z, 'y', 30, 'grey'); [A.rungs(x, h0+.1, Y(h), z-1.86, 'z-', .4, .3, .06)]
        # its screen, open to the deck it is served from; ready-use lockers inside it
        b = math.atan2(0, sg); t0 = (0 if sg > 0 else pi)-1.25; q = ring_of(x, z, R, t0, t0+2.5, 26)
        if sg > 0: shield(A, q, h0-.02, h0+1.1, every=1.25)
        for t in ((2.2, 2.75, 3.5, 4.05) if sg > 0 else (.8, .3, -.3, -.85) if a < 300 else (.8, .3, -.3, -.85)): ready_box(A, x+(R-.1)*math.cos(t), h0, z+(R-.1)*math.sin(t), 1.05, .85, .5, -t+pi/2) if sg < 0 else ready_box(A, x+(R-.1)*math.cos(t), h0, z+(R-.1)*math.sin(t), 1.05, .55, .5, -t+pi/2)
    def stage(sg, a0, a1, w0, w1, h, drop=6.0):                                         # a six-sided stage bracketed off her side
        o = side([(w0*FT, Z(a1)), (w1*FT, Z(a1-3.4)), (w1*FT, Z(a0+3.4)), (w0*FT, Z(a0))], sg); deck_plate(A, o, Y(h), .12); lines_on(A, o, Y(h), h=1.0, every=1.2); lw = lambda a: S(sg, a, h-drop)[0]*sg-.05
        for a in (a0+3.4, (a0+a1)/2, a1-3.4): A.front([(sg*lw(a), Y(h)-.1), (sg*(w1-.3)*FT, Y(h)-.1), (sg*(w1-.3)*FT, Y(h)-.35), (sg*lw(a), Y(h-drop))], .07, Z(a), mat='grey')
    for sg, a, w in ((1, 519.9, 49.3), (-1, 519.9, 49.3), (1, 207.7, 48.8), (-1, 205.0, 48.8)): stage(sg, a-7.5, a+7.5, 45.4, 54.4, UG)
    for sg, a, w in ((1, 504, 48.2), (-1, 504, 48.2), (1, 223.7, 48.6)):
        o = side([(43.6*FT, Z(a+5)), (51.6*FT, Z(a+5)), (53*FT, Z(a+3)), (53*FT, Z(a-3)), (51.6*FT, Z(a-5)), (43.6*FT, Z(a-5))], sg); x, z = sg*w*FT, Z(a); A.lathe([(1.3, Y(UG)-1.5), (1.45, Y(UG)-.4), (1.45, Y(65.6)), (0, Y(65.6))], x, 0, z, 'y', 36, 'grey'); hacs(A, x, Y(65.6), z, 0); A.rungs(x+sg*1.45, Y(UG), Y(65.6), z, X_(sg), .4, .32, .1)
        A.front([(sg*(width(1, a, sg)-.6)*FT, Y(UG)-.2), (x+sg*.9, Y(UG)-.2), (x+sg*.9, Y(UG)-.8), (sg*(width(1, a, sg)-.6)*FT, Y(UG)-2.6)], .5, z, mat='grey')
    # the arresting gear's posts at her deck's edge, batsmen's screens; the lids of her bomb lifts; wind-breaks folded flat forward
    for sg in (1, -1):
        for a in (586, 562, 538, 513, 489, 465): x = sg*(E(sg, a)-1.6)*FT; A.box(.6, .16, .9, x, Y(FD)+.08, Z(a), .03, 'grey'); A.cyl(.2, .12, x, Y(FD)+.2, Z(a), 'y', 18, .02, 'dark')
        w0, w1 = 24.6*FT, 34.4*FT
        for a0, a1 in ((52.6, 65.8), (66.4, 80)): A.box(w1-w0, .05, (a1-a0)*FT-.1, sg*(w0+w1)/2, Y(FD)+.035, Z((a0+a1)/2), .015, 'grey') if False else None
    A.box(4.0, .06, 9.2, 0, 0, 0, .02, 'grey') if False else None


# ---- her island ----------------------------------------------------------------------------------------------------------------------------------------
def tail(w, a0, a1, n=16): return [(w*math.sin(t), lerp(a0, a1, 1-math.cos(t))) for t in [pi/2*i/n for i in range(n+1)]]       # its after end, drawn to a round point
H1 = tail(9.95, 337.0, 303)+[(9.95, 260.5)]
def nose(w, a0, a1, n=10): return [(w*math.cos(t), lerp(a0, a1, math.sin(t))) for t in [pi/2*i/n for i in range(n+1)]]


def island(out):
    A = P('Island'); A.crease = 28; out.append(A); fl = lambda h: Y(h)-.06
    q0 = H1[:-1]+[(9.95, 257.5)]; o = IB(q0[1:]); A.prism(o, Y(FD)-.05, fl(AD), 'grey', bottom=False, top=False); footband(A, o, Y(FD), .22)
    q1 = H1+nose(9.95, 260.5, 252.3)[1:]; o1 = IB(q1[1:]); deck_plate(A, o1, Y(AD), .1); A.prism(o1, Y(AD)-.01, fl(BD), 'grey', bottom=False, top=False); footband(A, o1, Y(AD), .16)
    q2 = H1[:-1]+[(9.95, 295)]; o2 = IB(q2[1:]); A.prism(o2, Y(BD)-.01, fl(CD), 'grey', bottom=False, top=False)
    [A.tube([(x, Y(h), z) for x, z in (o1 if h < BD else o2)], .035, 5, 'grey', closed=True) for h in (AD, 78, BD, 86.3)]
    # what is cut in its walls
    wall_ = [(9.95, 303), (9.95, 260.5)]
    for sg in (1, -1):
        w = I([(sg*q, a) for q, a in wall_]); lo = lambda pts: pts if sg > 0 else pts[::-1]; x = XI+sg*9.95*FT; X = X_(sg); r = random.Random(31+sg)
        for h0, plan in ((FD, ((300, 'd'), (294, 's'), (288.6, 's'), (283, 'g'), (277.6, 's'), (272.4, 'd'), (266.4, 'p'), (262.8, 'p'))), (AD, ((299, 's'), (293.6, 'd'), (288, 's'), (282.6, 's'), (277, 'g'), (271.4, 's'), (266, 's'), (261.6, 's')))):
            for a, k in plan:
                z = Z(a)
                if k == 'd': A.door(x, Y(h0)+.12, z, X, .74, 1.7)
                elif k == 'g': grille(A, x, Y(h0)+1.5, z, sg*pi/2, 1.0, .8)
                elif k == 'p': A.box(.05, .8, .95, x, Y(h0)+1.55, z, .03, 'grey'); A.cube(.03, .62, .78, x+sg*.02, Y(h0)+1.55, z, 'glass')
                else: scuttle_lid(A, x, Y(h0)+1.5, z, sg*pi/2)
                jbox(A, x, Y(h0)+1.2, z+.95, sg*pi/2) if r.random() < .45 else valve(A, x, Y(h0)+.9, z+.95, sg*pi/2) if r.random() < .4 else None
        for a in (326, 316, 308): t = next(((p_, q_) for p_, q_ in zip(q2, q2[1:]) if min(p_[1], q_[1]) <= a <= max(p_[1], q_[1])), None); w_ = lerp(t[0][0], t[1][0], (a-t[0][1])/(t[1][1]-t[0][1])); A.rungs(XI+sg*(w_*FT+.0), Y(FD)+.3, Y(CD)-.2, Z(a), X, .42, .33, .16) if a == 316 else scuttle_lid(A, XI+sg*w_*FT, Y(FD+4.6), Z(a), sg*(pi/2+.3)); [A.beam((XI+sg*(w_*FT+.02), Y(FD), Z(a)), (XI+sg*(w_*FT+.02), Y(CD)-.1, Z(a)), .07, .03, 'grey')]
        for h in (FD+6.9, AD+6.6): A.tube([(x+sg*.06, Y(h), Z(a)) for a in (302, 262)], .03, 5, 'grey'); A.tube([(x+sg*.06, Y(h)-.1, Z(a)) for a in (302, 262)], .02, 5, 'grey')
        raft_wall(A, T(XI+sg*9.95*FT+sg*.05, Y(BD)+1.25, Z(299)) @ RY(sg*pi/2), 1.25, 2.3, False)
    # her upper steering position's round front, ports all round it; the twelve-foot rangefinder's stage before it on its two posts
    n = nose(9.95, 260.5, 252.3); 
    for k in (1, 3, 5, 7, 9):
        for sg in (1, -1): p_, r_ = n[k], n[k+1]; mx, ma = (p_[0]+r_[0])/2, (p_[1]+r_[1])/2; yaw = math.atan2(sg*(p_[1]-r_[1])*1.0, (p_[0]-r_[0])); scuttle_lid(A, XI+sg*mx*FT, Y(AD)+1.55, Z(ma), sg*math.atan2((p_[1]-r_[1]), (p_[0]-r_[0])) if False else sg*(pi/2-math.atan2(p_[0]-r_[0], p_[1]-r_[1])))
    rp = I([(3.5, 253.5), (3.5, 244.8), (2.4, 242.6), (-2.4, 242.6), (-3.5, 244.8), (-3.5, 253.5)]); deck_plate(A, rp, Y(AD), .1); lines_on(A, rp, Y(AD), h=1.0, every=1.1); [A.tube([(XI+s*2.9*FT, Y(FD), Z(243.8)), (XI+s*2.9*FT, Y(AD)-.1, Z(243.8))], .07, 9, 'grey') for s in (1, -1)]; A.beam((XI-.9, Y(FD)+.3, Z(243.8)), (XI+.9, Y(AD)-.2, Z(243.8)), .05, .05, 'grey')
    from usn_battleship import rangefinder
    rangefinder(A, XI, Y(AD), Z(246.3), L=3.66, yaw=0.0, foot=1.0)
    # after it: the stage of one pom-pom's director on its holed bracket, the balloon station's hut under it
    ap = I([(4.9, 333), (4.9, 341.5), (3.4, 345.6), (-3.4, 345.6), (-4.9, 341.5), (-4.9, 333)])[::-1]; h = 77.4; deck_plate(A, ap, Y(h), .1); shield(A, ap, Y(h)-.1, Y(h)+1.25, every=1.1); pomdir(A, XI, Y(h)+.02, Z(341.4), pi)
    for s in (1, -1):
        A.side([(Z(334), Y(h)-.1), (Z(345), Y(h)-.1), (Z(345), Y(h)-.5), (Z(337), Y(FD+4.6)), (Z(334), Y(FD+4.6))], .06, XI+s*3.6*FT, mat='grey'); [A.lathe([(.32, -.05), (.36, .05), (.28, .05), (.28, -.05)], XI+s*3.6*FT, Y(h)-.75, Z(a), 'x', 18, 'dark') for a in (337.4, 340.6)]; A.tube([(XI+s*3.6*FT, Y(FD), Z(343.4)), (XI+s*3.6*FT, Y(h)-.4, Z(344.6))], .06, 8, 'grey')
    # on the steel deck round it: her deck tractors' and crash party's lockers, the crane's hook, vents
    for w, a, k in ((-15.5, 262, 0), (-15.5, 276, 0), (-15.5, 290, 0), (-15.8, 306, 0), (-13.5, 322, 0), (13, 341, 1)): ready_box(A, XI+w*FT, Y(FD), Z(a), 1.2, 1.0, .6, pi/2) if k == 0 else None
    for a in (268, 283, 298, 314): mushroom(A, XI-16.0*FT, Y(FD), Z(a), .28, .8)
    e = [(-(E(-1, a)-.5)*FT, Z(a)) for a in (246, 252, 256, 270, 290, 310, 330, 352, 358, 363)]; lines_on(A, e, Y(FD), h=1.05, every=1.6)


# ---- her bridge: B, C and D decks over the armoured casing's fore end --------------------------------------------------------------------------------------
def bridge(out):
    B = P('Bridge'); B.crease = 28; out.append(B); fl = lambda h: Y(h)-.06; R = Y
    # B deck: a walk round, screened to a man's chest, wider at the compass platform, which looks out ahead of all; its house inside
    o = [(10.9, 296), (10.9, 268.6), (11.9, 267.4), (11.9, 258.6), (9.6, 255.0), (6.4, 252.6), (3.2, 251.6)]; pl = IB(o); deck_plate(B, pl, Y(BD), .1); knees_ = [(9.95, 292), (9.95, 262)]
    for sg in (1, -1):
        q = I([(sg*w, a) for w, a in o]); shield(B, q if sg > 0 else q, Y(BD)-.3, Y(BD)+1.36, every=1.05); B.wall([(XI+sg*10.9*FT, Z(296)), (XI+sg*9.9*FT, Z(296))], Y(BD), Y(BD)+1.36, .04, 'grey')
        for a in (290, 283, 276, 269, 262): B.front([(XI+sg*9.9*FT, Y(BD)-.08), (XI+sg*(10.8 if a > 268 else 11.8)*FT, Y(BD)-.08), (XI+sg*9.9*FT, Y(BD)-1.0)], .05, Z(a), mat='grey')
    nz = I([(3.2, 251.6), (-3.2, 251.6)]); shield(B, nz, Y(BD)-.3, Y(BD)+1.36, every=1.0); P_ = I([(11.9, 266), (11.9, 258.6), (9.6, 255.0), (6.4, 252.6), (3.2, 251.6), (-3.2, 251.6), (-6.4, 252.6), (-9.6, 255.0), (-11.9, 258.6), (-11.9, 266)]); windscreen(B, P_, Y(BD)+1.36)
    B.box(2.0, .9, .6, XI, Y(BD)+1.0, Z(250.8), .05, 'grey')                                                                     # the chart table's hood, let into its front
    h1 = [(7.2, 294), (7.2, 265.0)]; oh = IB(h1); B.prism(oh, Y(BD)-.01, fl(CD), 'grey', bottom=False); footband(B, oh, Y(BD), .16)
    for sg in (1, -1):
        x = XI+sg*7.2*FT
        for a, k in ((291, 'd'), (286.4, 's'), (281.8, 's'), (277.4, 's'), (272.6, 'd'), (268, 's')): B.door(x, Y(BD)+.1, Z(a), X_(sg), .7, 1.65) if k == 'd' else scuttle_lid(B, x, Y(BD)+1.5, Z(a), sg*pi/2)
        for w, a in ((9.4, 263.4),): target_post(B, XI+sg*w*FT, Y(BD), Z(a), sg*.9)
        lookout(B, XI+sg*9.6*FT, Y(BD), Z(258.8), sg*.8); lamp18(B, XI+sg*9.2*FT, Y(BD), Z(279.5), sg*1.5); voicepipes(B, XI+sg*4.6*FT, Y(BD), Z(254.4), sg*.4, 3); pillar(B, XI+sg*8.8*FT, Y(BD), fl(CD), Z(262.4), .06)
    z = Z(265)+.02; B.door(XI, Y(BD)+.1, z, 'z+', .7, 1.65); [B.port(XI+q*.95, Y(BD)+1.5, z, 'z+', .16) for q in (1, -1)]
    B.prism(I([(3.4, 257.8), (3.4, 253.4), (-3.4, 253.4), (-3.4, 257.8)]), Y(BD), Y(BD)+.1, 'wood')
    for w in (0, 2.6): B.lathe([(.24, 0), (.24, .05), (.12, .12), (.1, .95), (.22, 1.0), (.24, 1.2), (0, 1.26)], XI-w*FT, Y(BD)+.08, Z(254.4), 'y', 20, 'dark')
    # C deck: the admiral's, his plotting house on it; carried aft both sides of her funnel to the stage of two directors
    c = tail(9.8, 337, 322)[6:]+[(9.8, 268), (7.0, 260.2)]; pc = IB([(7.3, 343), (7.3, 334)]+c); deck_plate(B, pc, Y(CD), .1)
    for sg in (1, -1):
        q = I([(sg*w, a) for w, a in [(7.3, 343), (7.3, 334)]+c]); shield(B, q, Y(CD)-.1, Y(CD)+1.2, every=1.15); hh = [(7.4, 294), (7.4, 265.4)]
        pomdir(B, XI+sg*4.4*FT, Y(CD)+.02, Z(339), pi); pillar(B, XI+sg*8.4*FT, Y(CD), fl(DD_), Z(268.6), .06)
        x = XI+sg*7.4*FT; [B.door(x, Y(CD)+.1, Z(a), X_(sg), .7, 1.6) if k == 'd' else B.port(x, Y(CD)+1.5, Z(a), X_(sg), .16) for a, k in ((290, 'd'), (285, 's'), (280, 's'), (275, 's'), (270, 'd'))]; lamp18(B, XI+sg*8.6*FT, Y(CD), Z(299), sg*1.7) if False else None
    shield(B, I([(7.0, 260.2), (-7.0, 260.2)]), Y(CD)-.1, Y(CD)+1.2, every=1.1); shield(B, I([(-7.3, 343), (7.3, 343)]), Y(CD)-.1, Y(CD)+1.2, every=1.1)
    oh = IB([(7.4, 294), (7.4, 265.4)]); B.prism(oh, Y(CD)-.01, fl(DD_), 'grey', bottom=False); footband(B, oh, Y(CD), .16); z = Z(265.4)+.02; [B.port(XI+q, Y(CD)+1.5, z, 'z+', .16) for q in (-1.5, 1.5)]; B.door(XI, Y(CD)+.1, z, 'z+', .7, 1.6)
    # D deck: her lookouts and her air defence, broad and open; narrower forward for her pom-poms' directors, each a step over the next
    d = [(9.9, 309), (9.9, 303.6), (11.9, 303.0), (11.9, 274.4), (11.0, 273.2)]; wide = [(-5.2, 273.2), (-5.2, 256), (-3.2, 252.0), (3.2, 252.0), (5.2, 256), (5.2, 262), (8.6, 263.6), (8.6, 273.2)]
    pd = I(d)+I(wide[::-1])+I([(-w, a) for w, a in d[::-1]]); deck_plate(B, pd, Y(DD_), .1); q = pd+pd[:1]; shield(B, pd, Y(DD_)-.3, Y(DD_)+1.4, True, every=1.05)
    for sg in (1, -1):
        for a in (300, 293, 286, 279): B.front([(XI+sg*7.4*FT, Y(DD_)-.08), (XI+sg*11.8*FT, Y(DD_)-.08), (XI+sg*7.4*FT, Y(DD_)-1.25)], .05, Z(a), mat='grey')
        for a in (298.6, 287.4, 281.6): lookout(B, XI+sg*9.9*FT, Y(DD_), Z(a), sg*1.5)
        target_post(B, XI+sg*9.6*FT, Y(DD_), Z(292.8), sg*1.5); signal12(B, XI+sg*8.4*FT, Y(DD_), Z(306.4), sg*1.8, 1.3); lamp18(B, XI+sg*9.6*FT, Y(DD_), Z(276.4), sg*1.4); flagbag(B, XI+sg*5.0*FT, Y(DD_), Z(300.6), 1.5); ready_box(B, XI+sg*6.6*FT, Y(DD_), Z(282.6), .8, .8, .45, 0)
    sh = IB([(3.9, 276.4), (3.9, 265.6)]); B.prism(sh, Y(DD_)-.01, Y(105.2), 'grey', bottom=False); footband(B, sh, Y(DD_), .16); B.tube([(x, Y(105.2), z) for x, z in sh], .03, 5, 'grey', closed=True); B.door(XI, Y(DD_)+.1, Z(276.4)-.02, 'z-', .66, 1.6); [B.port(XI+s*3.9*FT, Y(DD_)+1.4, Z(a), X_(s), .14) for s in (1, -1) for a in (273, 269)]
    B.lathe([(1.0, Y(105.1)), (1.0, Y(108.4)), (0, Y(108.4))], XI, 0, Z(268.2), 'y', 36, 'grey'); hacs(B, XI, Y(108.4), Z(268.2), 0); B.rungs(XI, Y(105.3), Y(108.4), Z(268.2)-1.0, 'z-', .36, .3, .08)
    for w, a, h in ((6.4, 268.6, 100.6), (0, 261.4, 101.4), (0, 255.4, 98.4)): B.lathe([(1.0, Y(DD_)), (1.0, Y(h))], XI+w*FT, 0, Z(a), 'y', 28, 'grey'); pomdir(B, XI+w*FT, Y(h), Z(a), 0 if w == 0 else .7)
    # down from deck to deck abaft her funnel's casing: ladders to port
    B.stairs((XI+8.6*FT, Y(CD), Z(303.4)), (XI+8.6*FT, Y(DD_), Z(296.0)), .56) if False else B.rungs(XI+7.4*FT, Y(CD)+.2, Y(DD_)-.1, Z(292.6), 'x+', .4, .33, .12)


def funnel(out):
    F = P('Funnel'); F.crease = 32; out.append(F); a0, a1 = 330.8, 301.5; w = 5.6
    half = [(w*math.cos(t), lerp(a1+6.4, a1, math.sin(t))) for t in [pi/2*i/12 for i in range(13)]][::-1]+[(w, a) for a in (311, 315)]+[(w*(1-((a-315)/(a0-315))**2.1), a) for a in [lerp(315, a0, i/9) for i in range(1, 10)]]
    am = 314.0; o = IB(half[::-1]); n = len(o); cx, cz = XI, Z(am)
    def O(d, h): return [(cx+(x-cx)*(1+d/1.7), Y(h), cz+(z-cz)*(1+d/4.4)) for x, z in o]
    F.loft([O(.0, CD), O(0, 112.6), O(.02, 113.0), O(.34, 113.9), O(.34, 114.3), O(.04, 114.9), O(-.08, 115.1), O(-.1, 112.0), O(-.1, 106)], 'grey', caps=False); c = O(-.09, 107); F.add(c, [tuple(range(n))[::-1]], 'black'); F.add(c, [tuple(range(n))], 'black')
    F.loft([O(.1, CD-.1), O(.1, CD+1.1), O(.0, CD+1.3)], 'dark', caps=False); [F.tube(O(.02, h), 1, mat='grey', closed=True, sq=(.12, .05)) for h in (97, 104.6, 111)]; F.tube(O(.34, 114.1), .035, 6, 'dark', closed=True)
    F.tube(O(.2, 109.6), .018, 5, 'rail', closed=True); [F.rod(O(0, 109.6)[i], O(.2, 109.6)[i], .014, 4, 'rail') for i in range(0, n, 3)]
    for i in range(1, n, 4): F.beam(O(.01, CD)[i], O(.01, 112.6)[i], .06, .025, 'grey')
    for a in (304, 309, 314, 319, 324, 328):                                                                           # the grating over its mouth
        ww = next((lerp(p_[0], q_[0], (a-p_[1])/(q_[1]-p_[1])) for p_, q_ in zip(half, half[1:]) if p_[1] <= a <= q_[1] and q_[1] > p_[1]), .6)*FT*.97; F.tube([(XI+ww*math.cos(t), Y(115.0)+.5*math.sin(t), Z(a)) for t in [pi*j/10 for j in range(11)]], .03, 5, 'dark')
    F.tube([(XI, Y(115.0)+.5, Z(a)) for a in (303, 312, 322, 328)], .03, 5, 'dark')
    for s in (1, -1): F.rungs(XI+s*w*FT, Y(CD)+1.6, Y(112), Z(309), X_(s), .4, .33, .1); F.tube([(XI+s*2.0*FT, Y(CD), Z(299.6)), (XI+s*2.0*FT, Y(112), Z(299.6)), (XI+s*2.0*FT, Y(116.5), Z(300.2))], .12, 12, 'grey')
    F.tube([(XI+3.6*FT, Y(CD), Z(299.2)), (XI+3.6*FT, Y(108), Z(299.2))], .08, 10, 'grey'); F.lathe([(.06, 0), (.08, .26), (.2, .68), (.22, .72), (.17, .72), (.04, .26)], XI+3.6*FT, Y(107.6), Z(299.0), 'z', 16, 'brass')
    # the boxing bridge along its inboard side, the signal boom rigged out aft
    q = I([(7.2, 330), (9.6, 330), (9.6, 302), (7.2, 302)]); deck_plate(F, q, Y(94.6), .06) if False else None
    F.tube([(XI+9.9*FT, Y(CD)-.35, Z(302)), (XI+9.9*FT, Y(CD)-.4, Z(326))], .08, 9, 'wood')


MA = 283.5
def mast(out):
    M_ = P('Mast'); M_.crease = 28; out.append(M_); z = Z(MA); M_.tube([(XI, Y(DD_)-.02, z), (XI, Y(142), z)], .3, 24, 'grey'); M_.lathe([(.6, 0), (.6, .1), (.36, .2), (0, .2)], XI, Y(DD_), z, 'y', 26, 'grey')
    lg = lambda s, h: (XI+s*lerp(7.4, .5, (h-DD_)/(128-DD_))*FT, Y(h), Z(lerp(297.6, 285.4, (h-DD_)/(128-DD_))))
    for s in (1, -1): M_.tube([lg(s, DD_), lg(s, 128)], .23, 18, 'grey'); M_.lathe([(.48, 0), (.48, .1), (.3, .18), (0, .18)], lg(s, DD_)[0], Y(DD_), lg(s, DD_)[2], 'y', 20, 'grey'); [M_.tube([lg(s, h), (XI, Y(h), z)], .045, 7, 'grey') for h in (108, 118)]
    M_.tube([lg(1, 113), lg(-1, 113)], .05, 7, 'grey')
    def stage(h, hz, dz): o = [(XI+x, z_) for x, z_ in both([(.7, z-dz), (hz, z-dz*.5), (hz, z+dz*.5), (.7, z+dz)])]; deck_plate(M_, o, Y(h), .08); lines_on(M_, o+o[:1], Y(h), h=1.0, every=1.0); [M_.beam((XI, Y(h)-.9, z), (XI+a_*hz*.9, Y(h)-.05, z+b_*dz*.5), .05, .05, 'grey') for a_ in (1, -1) for b_ in (1, -1)]
    stage(121.9, 1.3, 1.5); stage(129.9, 1.5, 1.6)
    for v, hy, r in ((130.6, 4.0, .08), (122.4, 2.6, .06)): M_.tube([(XI-hy, Y(v), z+.42), (XI+hy, Y(v), z+.42)], r, 9, 'grey'); [M_.cube(.05, .16, .07, XI+s*hy*k, Y(v)-.12, z+.42, 'dark') for s in (1, -1) for k in (.4, .6, .8, .97)]
    ladder(M_, lambda v: (XI, z), Y(100), Y(141.4), .3, -1)
    # her homing beacon in its lantern on the masthead, her warning set's aerial over it
    y0 = Y(142.2); M_.lathe([(.36, -.1), (1.02, 0), (1.02, .08), (0, .08)], XI, y0, z, 'y', 28, 'grey'); [M_.rod((XI+.98*math.cos(t), y0, z+.98*math.sin(t)), (XI+.98*math.cos(t), y0+2.1, z+.98*math.sin(t)), .025, 5, 'grey') for t in [2*pi*i/12 for i in range(12)]]; [M_.ring(.98, .025, XI, y0+h, z, 'y', 28, 5, 'grey') for h in (.7, 1.4)]
    M_.lathe([(1.02, 2.08), (1.02, 2.16), (0, 2.3)], XI, y0, z, 'y', 28, 'grey'); M_.box(1.1, 1.3, .12, XI, y0+1.0, z, .03, 'dark'); M_.lathe([(.12, 0), (.1, 2.0)], XI, y0, z, 'y', 12, 'dark')
    M_.push(T(XI, 0, 0)); M_.lathe([(.1, 0), (.09, 1.4), (0, 1.4)], 0, y0+2.2, z, 'y', 12, 'grey'); aerial279(M_, y0+3.5, z); M_.pop()


def masts(out):
    """Her wireless masts, lattice, three a side, hinged to be laid flat outboard for flying; they stand."""
    M_ = P('Wireless_Masts'); out.append(M_)
    for sg in (1, -1):
        for a in (578.3, 485.6, 378.8, 173.0):
            if a == 378.8 and sg < 0: continue
            w = max(E(sg, a), width(2, a, sg)); x, z = sg*(w+2.6)*FT, Z(a); y0 = Y(UG)+.6; H = 15.6; n = 15; W = lambda t: lerp(.42, .09, t)
            for q in (1, -1): M_.beam((sg*(width(2, a, sg)-.2)*FT, y0-.1, z+q*.34), (x+sg*.3, y0-.1, z+q*.34), .12, .16, 'grey'); M_.beam((sg*(width(2, a, sg)-.2)*FT, y0-1.5, z+q*.34), (x, y0-.2, z+q*.34), .08, .08, 'grey')
            c = lambda t, i, j: (x+i*W(t), y0+H*t, z+j*W(t))
            for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1)): M_.beam(c(0, i, j), c(1, i, j), .06, .06, 'grey')
            for k in range(n):
                t0, t1 = k/n, (k+1)/n
                for (i, j), (p_, q_) in (((1, 1), (1, -1)), ((1, -1), (-1, -1)), ((-1, -1), (-1, 1)), ((-1, 1), (1, 1))): M_.rod(c(t0, i, j), c(t1, p_, q_) if k % 2 else c(t1, p_, q_), .018, 3, 'grey')
            M_.tube([(x, y0+H-.6, z), (x, y0+H+4.2, z)], .05, 7, 'grey'); M_.box(.5, .12, .5, x, y0+H-.5, z, .02, 'grey')
    # her ensign staff, off her middle line at the after end of her deck
    x = 17.6*FT; M_.tube([(x, Y(62.4), Z(725)), (x, Y(62.4)+6.0, Z(727.4))], .055, 8, 'grey'); [M_.rod((x+s*.5, Y(62.6), Z(723.4)), (x, Y(62.4)+2.4, Z(725.9)), .028, 5, 'grey') for s in (1, -1)]; M_.lathe([(.08, 0), (.11, .06), (0, .14)], x, Y(62.4)+6.0, Z(727.4), 'y', 12, 'grey')


def rigging(out):
    W = P('Rigging'); out.append(W); z = Z(MA); y1 = Y(130.6)
    def w(a, b, r=.013, sag=0.0, n=8):
        p = [tuple(lerp(a[k], b[k], i/n)-(sag*4*(i/n)*(1-i/n) if k == 1 else 0) for k in range(3)) for i in range(n+1)]; [W.rod(p[i], p[i+1], r, 3, 'rail') for i in range(n)]
    for s in (1, -1):
        for k, a in ((3.8, 297), (3.4, 299), (3.0, 301)): w((XI+s*k, y1, z+.42), (XI+s*(5.6*FT), Y(DD_)+1.0, Z(a)), .009, n=2)
        w((XI+s*.1, Y(129), z), (XI+s*11.2*FT, Y(DD_)+1.3, Z(277)), n=3); w((XI+s*.1, Y(129), z), (XI+s*11.2*FT, Y(DD_)+1.3, Z(302)), n=3); w((XI+s*.1, Y(141), z), (XI+s*1.4, Y(130.2), z), n=2)
    for sg in (1, -1):                                                                                          # aerials between her lattice masts
        t = lambda a: (sg*(max(E(sg, a), width(2, a, sg))+2.6)*FT, Y(UG)+19.6, Z(a)); w(t(578.3), t(485.6), .011, .7, 12); w(t(485.6), t(378.8) if sg > 0 else (XI-1.4, Y(130.4), z), .011, .8, 12); w((t(378.8) if sg > 0 else (XI-1.4, Y(130.4), z)), t(173.0), .011, 1.2, 16)
