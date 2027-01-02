"""Steel Currents: Naval Battles. (Remodeled) HMS Illustrious, traced off the owner's five photographs of her: their cameras were
solved together off her own length and beam and every level, wall, window and platform read off them in metres. Her island, her
bridge, her funnel, her masts and what stands along her deck's edge are illustrious_up.py's; her lines are illustrious_lines.py's.
What the photographs leave out of sight (her starboard side, the face of her island that looks outboard) mirrors what they show.
Places are feet aft of her forward perpendicular (`Z`), feet of half-breadth (`X`), feet over her keel (`Y`).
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
import royalnavy as rn, sys
sys.modules.setdefault('illustrious', sys.modules[__name__])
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
_F = [(108.5, 9.05), (101.2, 9.85), (100.0, 8.75), (97.1, 8.75), (96.3, 11.2), (77.2, 11.45), (64.9, 11.4), (64.3, 10.4)]           # metres, z and half-breadth, off the photographs; bow and quarter alike on both sides
_Q = [(-12.3, 14.2), (-20.4, 13.7), (-22.7, 12.25), (-26.4, 12.25), (-27.6, 14.0), (-40, 14.4), (-47.3, 14.45), (-49.2, 12.1), (-50.8, 11.7), (-52.4, 12.5), (-53.7, 14.24), (-59.2, 14.04), (-60.6, 12.9), (-63.1, 12.7), (-65, 14.06), (-73.5, 13.4), (-79, 11.4), (-91.3, 11.0), (-92, 10.45), (-112.0, 10.5), (-112.9, 10.25), (-113.6, 9.5), (-114.05, 8.3)]
FE = lambda q: T_([(351.4-z/FT, w/FT) for z, w in q])
EP0 = FE(_F+[(56.8, 12.2), (43, 14.94), (38.7, 11.45), (35.3, 10.6), (34.9, 13.6), (31.3, 13.9), (23.6, 14.33), (20.6, 11.0), (16.2, 11.0), (14.5, 14.2), (3.75, 14.5), (-.3, 10.7), (-3.5, 10.7), (-5.1, 14.2)]+_Q)
ES0 = FE(_F+[(57, 13.0), (53.5, 14.6), (52.6, 16.7), (-14.5, 16.6), (-15.4, 14.9)]+[q for q in _Q if q[0] < -16])
KZ = sorted({round(351.4-z/FT, 3) for z, _ in _F+_Q+[(z, 0) for z in (56.8, 43, 38.7, 35.3, 34.9, 31.3, 23.6, 20.6, 16.2, 14.5, 3.75, -.3, -3.5, -5.1, 57, 53.5, 52.6, -14.5, -15.4)]})
def notch(v, a):
    for w, c in GUNS:
        if abs(a-c) < WELL: v = min(v, w-math.sqrt(WELL**2-(a-c)**2))
    return v
def E(sg, a): return notch((EP0 if sg > 0 else ES0)(a), a)
A0, A1 = 351.4-108.5/FT, 351.4+114.05/FT
DH = table([(-30, 65.2), (A0, 65.35), (18, 66.1), (40, FD), (655, FD), (672, 66.45), (687, 65.8), (700, 64.9), (712, 63.8), (727, 62.0)])      # its height
KN = sorted({*KZ, 18, 40, 655, 672, 687, 700, 712, *[c+WELL*math.sin(t) for _, c in GUNS for t in [pi/2*i/8 for i in range(-8, 9)]]})
LIFT = [(97.8, 143.0), (608.7, 654.0)]; LW = 11.1

# ---- her side over her hangar deck: how far out it stands at her two galleries and under her flight deck; where it is cut open
WL = T_([(-5.6, .4), (-.2, 5.7), (9, 9.9), (24.5, 16.3), (44.5, 23.2), (64.3, 28.6), (84.4, 33.6), (104, 37.6), (132, 41.5), (170, 45.2), (208, 46.8), (276, 48.0), (308, 48.0), (368, 47.9), (436, 48.4), (476, 48.4), (528, 47.6), (560, 46.3), (600, 42.1), (644, 35.6), (657, 33), (681, 27.7), (693, 24.6), (709, 20.0), (716, 15.0), (720.4, 8.5), (722.4, .4)])
WU = T_([(-17.2, .4), (-14.5, 4.5), (-10, 8.3), (7.6, 15.2), (24.5, 21), (54, 30), (75, 34.0), (96, 37), (110, 38.6), (148, 43.5), (170, 45.6), (208, 46.6), (276, 48.0), (308, 48.0), (368, 47.9), (436, 48.4), (476, 48.3), (528, 47), (560, 46), (600, 43.4), (640, 37.5), (662.7, 35), (691, 30), (706.7, 25.8), (715, 20.6), (722.5, 11), (725.7, .5)])
OUTB = T_([(180, 0), (196, 1), (380, 1), (400, 0)])                                          # abreast her island her starboard side flares out to carry it
def width(k, a, sg):
    if k == 0: return L.half(Z(a), Y(HD)-.002)/FT
    w = (WL if k == 1 else WU)(a); o = OUTB(a) if sg < 0 else 0; return w+o*(1.6 if k == 1 else 3.6)
STEM, TAIL, LV = (-3.3, -5.6, -9.5), (718.5, 722.4, 725.7), (HD, LG, UG)
def at_a(k, u): return lerp(STEM[k], 40, u/40) if u < 40 else lerp(680, TAIL[k], (u-680)/40) if u > 680 else u
def S(sg, u, h):
    """The point of her side at a height over her hangar deck; u runs 0 to 720 from her stem to her stern."""
    k = 0 if h <= LG else 1; t = (h-LV[k])/(LV[k+1]-LV[k]); p = [(width(j, at_a(j, u), sg), at_a(j, u)) for j in (k, k+1)]; w, a = lerp(p[0][0], p[1][0], t), lerp(p[0][1], p[1][1], t); return (sg*w*FT, Y(h), Z(a))
def U(a, h):
    k = 0 if h <= LG else 1; t = (h-LV[k])/(LV[k+1]-LV[k]); e0, e1 = lerp(STEM[k], STEM[k+1], t), lerp(TAIL[k], TAIL[k+1], t); return 40*(a-e0)/(40-e0) if a < 40 else 680+40*(a-680)/(e1-680) if a > 680 else a
def wt(sg, a): return E(sg, a)-.6 if not (100 < a < 140.4 or 611.7 < a < 651.8) else 30.6                       # under her flight deck
Q0, Q1 = 44.9, 50.2
OPEN = [(706, 710, 45.1, 50.2), (698.3, 704.2, 45.1, 50.3), (690.8, 696.7, 45.1, 50.4), (682.6, 689, 45.1, 50.5), (671, 680.6, 45.1, 50.6), (659.5, 669, 45.2, 50.7), (584.8, 597.8, 45.2, 49.3), (568, 583.4, 45.2, 49.3), (570.2, 582.7, 52.4, 57.8),
        (368.8, 381, 45.2, 49), (352.4, 366.8, 45.2, 50.2), (371.3, 379.4, 52.4, 57.8), (232.5, 242.1, 45.2, 50.2), (220.4, 229.9, 45.2, 50.2), (184.6, 214, 45.2, 49.6), (154.2, 175.4, 45.2, 49.6),
        (78.3, 84.1, 52.3, 56), (58.2, 63.9, 52.3, 55.8), (49.9, 55.6, 52.3, 54.5), (37.4, 44.8, 52.3, 54.4), (33.2, 36.2, 52.3, 54.0)]
WIN = [(257.3, 266), (304.5, 314.4), (316.1, 325.3), (327, 337.4)]; BAY = (386.3, 486); BAY1 = 566                      # windows high in her side under her deck's edge, to port; the boats' bay, open right up to it
def openings(sg): return OPEN

# ---- her mountings ------------------------------------------------------------------------------------------
import rn_mounts as rm_
KINDS = {**rn.KINDS, 'oer2v': rm_.KINDS['oer2v']}
SEATS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, a) in enumerate(GUNS): SEATS.append(('qf45', f'Gun_{s}{i+1}', sg*w*FT, Y(DP)+.02, Z(a), 0 if i < 2 else pi))
import illustrious_up as up
KINDS['qf45'] = (up.turret45, 2)
for i, (x, z, y) in enumerate(up.POM): SEATS.append(('pom8', f'Pom_{i+1}', x, y, z, (pi/2, pi/2, 0, 0, pi, pi)[i]))
for i, (x, z, r, y) in enumerate(up.OER): SEATS.append(('oer2v', f'Oer_{i+1}', up.XC+x, y-.98, z, 0 if z > 10 else pi))
for i, (x, z) in enumerate(up.SIDE_OER): SEATS.append(('oer2v', f'Oer_{i+6}', x, 10.97 if x > 0 else up.D0+.05, z, pi/2 if x > 0 else -pi/2))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['qf45'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'train': 2.6, 'on': {}, 'aa': [
    ('pom8', 'QF 2-pdr Mk VIII octuple', 40, .3, 3200, 'pompom', (-.17, 1.40), ['Her six eight-barrelled pom-poms: two on stages at the edge of her flight deck to port, two', 'before her island, one on a stage at its after end and one on her deck abaft it.']),
    ('oer2v', '20mm Oerlikon twin', 20, .12, 1800, 'aa2', (-.09, 1.48), ['Her seven twin 20 mm, in the tubs of her island and at her deck\'s edge.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 12, -2), 14.8), 'bow': ((84, 38, 168), (0, 8, 60), 32), 'quarter': ((-96, 44, -190), (0, 8, -60), 32), 'port': ((280, 40, 0), (0, 10, 0), 48), 'stbd': ((-280, 30, 0), (0, 10, 0), 48), 'top': ((0, 520, 0), (0, 0, .01), 27),
         'island': ((-54, 34, 66), (-12, 21, 14), 36), 'islandp': ((26, 32, 62), (-12, 22, 16), 36), 'islanda': ((20, 34, -44), (-12, 22, 8), 38), 'nav': ((6, 24, 56), (-12, 21, 26), 26), 'isl2': ((-46, 22, 8), (-12, 19, 16), 40),
         'fwd': ((44, 21, 118), (6, 10, 82), 44), 'nose': ((22, 12, 146), (0, 9, 106), 40), 'gun': ((38, 18, 96), (10, 11, 70), 36), 'boats': ((50, 14, -8), (12, 9, -26), 48), 'aft': ((44, 20, -128), (4, 9, -92), 44), 'stern': ((20, 12, -148), (0, 8, -104), 40), 'under': ((40, -14, -138), (0, -3, -84), 34), 'sides': ((-48, 12, 84), (-13, 9, 52), 48), 'midp': ((52, 22, 40), (12, 11, 12), 44)}
LAMPS = [(sg*x, y, z, sg*1.3) for x, y, z in ((9.9, 10.02, 99.3), (14.3, 10.0, -62.0)) for sg in (1, -1)]


def I(pts): return [(XI+w*FT, Z(a)) for w, a in pts]                                         # places on her island
def IB(half): return I(half+[(-w, a) for w, a in half[::-1] if abs(w) > 1e-6])


def build():
    out = []; H = P('Hull'); top = L.shell(H, STATIONS, STERN, rows=34, across=6, camber=0); H.crease = 40; out.append(H)
    underwater(out); sides(out); galleries(out); flight_deck(out); edges(out); sponsons(out); bow(out); stern(out); boats(out); posts(out)
    for f_ in (up.island, up.bridge, up.funnel, up.mast, up.edge): f_(out)
    up.bow_cap(out, 9.05, Y(DH(A0)))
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
        for h, a0, a1, st, skip in ((40.3, 10, 712, 17, ()),):
            a = a0
            while a < a1: side_port(F, L, sg, Z(a), Y(h), .16); a += st*(1.0 if int(a) % 3 else 1.35)
        for a0, h0, w0, a1, h1, w1 in ((213.1, 42.8, 14.58, 224.8, 28.5, 14.87), (560.5, 43.8, 14.73, 573.4, 28.2, 14.02)):         # her accommodation ladders, let down
            F.stairs((sg*(w1+.35), Y(h1), Z(a1)), (sg*(w0+.35), Y(h0), Z(a0)), .75); F.box(1.3, .1, 1.3, sg*(w0+.3), Y(h0), Z(a0)+.7*(1 if a0 < 300 else 1), .02, 'grey'); F.box(1.1, .1, 1.2, sg*(w1+.35), Y(h1)+.3, Z(a1)-.5, .02, 'grey'); lines_on(F, [(sg*(w1+.85), Z(a1)), (sg*(w1+.85), Z(a1)-1.0)], Y(h1)+.3, h=.95)
        for a0, a1 in ((370, 452), (160, 215)): F.tube([(sg*(half(Z(a), 42.6)+.24), Y(42.6), Z(a)) for a in [lerp(a0, a1, i/6) for i in range(7)]], .1, 10, 'grey')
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
        us = sorted({round(u, 3) for u in base+[*BAY, BAY1]+[q for o in OP for q in o[:2]]}); us = [u for i, u in enumerate(us) if not i or u-us[i-1] > .02]; hs = sorted({HD, LG, UG, *[q for o in OP for q in o[2:]]})
        V = [S(sg, u, h) for u in us for h in hs]; n = len(hs); F = []
        for i in range(len(us)-1):
            for j in range(n-1):
                um, hm = (us[i]+us[i+1])/2, (hs[j]+hs[j+1])/2
                if any(a < um < b and c < hm < d for a, b, c, d in OP) or hm > LG and BAY[0] < um < BAY1: continue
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
        ws = WIN if sg > 0 else []; aa = sorted({A0+.02, 711.0, *BAY, 99.9, 140.5, 611.6, 651.9, *[q for w in ws for q in w], *[a for a in KN if A0 < a < 711], *range(12, 711, 10)}); aa = [a for i, a in enumerate(aa) if not i or a-aa[i-1] > .05]
        HT = lambda a: min(UND, DH(a)-1.4, lerp(60.2, UND, min(1, max(0, (a-9)/3.5)))); V = []; notch_ = []; hr = lambda a: (UG, lerp(UG, HT(a), .24), lerp(UG, HT(a), .88), HT(a))
        for a in aa:
            for k, h in enumerate(hr(a)): t = (h-UG)/(HT(a)-UG); V.append((sg*lerp(min(width(2, a, sg), 99), wt(sg, a), t)*FT, Y(h), Z(a)))
        F = []
        for i in range(len(aa)-1):
            m = (aa[i]+aa[i+1])/2
            if BAY[0] < m < BAY[1]: continue
            if 225 < m < 580 and min(E(sg, aa[i]), E(sg, aa[i+1])) < 42.5: notch_.append(i); continue
            for k in range(3):
                if k == 1 and any(w0 < m < w1 for w0, w1 in ws): continue
                F.append((4*i+k, 4*i+k+1, 4*i+k+5, 4*i+k+4))
        G.add(V, F if sg < 0 else [f_[::-1] for f_ in F], 'grey')
        for i in notch_:                                                                            # where her deck's edge is let in for a director or a gun: a floor at her upper gallery, the wall down to it
            a, b = aa[i], aa[i+1]; P4 = [(sg*E(sg, a)*FT, Y(UG), Z(a)), (sg*width(2, a, sg)*FT, Y(UG), Z(a)), (sg*width(2, b, sg)*FT, Y(UG), Z(b)), (sg*E(sg, b)*FT, Y(UG), Z(b))]; fw_ = lambda p, o: p.add(o, [(0, 1, 2, 3) if sg > 0 else (3, 2, 1, 0)], 'grey'); bk = lambda p, o: p.add(o, [(3, 2, 1, 0) if sg > 0 else (0, 1, 2, 3)], 'grey'); fw_(G, P4); bk(G, [(x, y-.06, z) for x, y, z in P4])
            W4 = [(sg*E(sg, a)*FT, Y(UG), Z(a)), (sg*E(sg, b)*FT, Y(UG), Z(b)), (sg*E(sg, b)*FT, Y(DH(b)-1.55), Z(b)), (sg*E(sg, a)*FT, Y(DH(a)-1.55), Z(a))]; fw_(G, W4)
            for c, o_ in ((a, i-1), (b, i+1)):
                if o_ not in notch_ and not BAY[0] < (aa[o_]+aa[o_+1])/2 < BAY[1]: T3 = [(sg*E(sg, c)*FT, Y(UG), Z(c)), (sg*width(2, c, sg)*FT, Y(UG), Z(c)), (sg*wt(sg, c)*FT, Y(UND), Z(c)), (sg*E(sg, c)*FT, Y(UND), Z(c))]; fw_(G, T3); bk(G, [(x, y, z-.05) for x, y, z in T3]); bk(G, [(x, y, z+.05) for x, y, z in T3]); fw_(G, [(x, y, z+.1) for x, y, z in T3]) if False else None
        sw = lambda a, t, d=0: (sg*(lerp(width(2, a, sg), wt(sg, a), t)*FT-d), Y(lerp(UG, HT(a), t)), Z(a))
        for w0, w1 in ws:                                                                          # the tall windows between her two stages: a frame, rails across
            G.tube([sw(w0, .24), sw(w1, .24), sw(w1, .88), sw(w0, .88)], .07, 6, 'grey', closed=True); [G.tube([sw(w0, t, .1), sw(w1, t, .1)], .025, 5, 'rail') for t in (.36, .46, .56)]
        for a in BAY: G.beam(sw(a, 0, .05), sw(a, 1, .05), .12, .12, 'grey')
        # (no seams: her side is clean plate)
        # scuttles, doors and pipes along what is left whole of her
        rng = random.Random(7 if sg > 0 else 9)
        for h, a0, a1 in ((47.6, 90, 660), (55.2, 66, 640), (62.4, 20, 700)):
            a = a0
            while a < a1:
                blocked = any(o[0]-3 < a < o[1]+3 and o[2]-2 < h < o[3]+2 for o in openings(sg)) or any(abs(a-c) < 20 for c in (289, 355)) or BAY[0]-3 < a < BAY1+3 and 50 < h < 60 or BAY[0]-3 < a < BAY[1]+3 and h > 50 or any(w[0]-3 < a < w[1]+3 for w in WIN) and h > 58 or (h < 65 and (94 < a < 150 or 602 < a < 662)) or (h > 60 and wt(sg, a) < width(2, a, sg)-3)
                if not blocked:
                    def q_(u, h_):                                                                        # on the plate itself, which is flat from one frame to the next
                        if h_ < UG: return S(sg, u, h_)
                        i = max(0, min(len(aa)-2, sum(q <= u for q in aa)-1)); e, g = aa[i], aa[i+1]; r_ = (u-e)/(g-e); t = (h_-UG)/(UND-UG)
                        return (sg*lerp(lerp(width(2, e, sg), width(2, g, sg), r_), lerp(wt(sg, e), wt(sg, g), r_), t)*FT, Y(h_), Z(u))
                    p_ = Vector(q_(a, h)); nrm = (Vector(q_(a-.6, h))-Vector(q_(a+.6, h))).cross(Vector(q_(a, h+.6))-Vector(q_(a, h-.6))).normalized()       # square to her plating, however it slopes
                    if nrm.x*sg < 0: nrm = -nrm
                    k = rng.random()
                    with G.at(T(*p_) @ RY(math.atan2(nrm.x, nrm.z)) @ RX(-math.asin(nrm.y))): G.port(0, 0, 0, 'z+', .17)
                a += rng.choice((11.6, 13.6, 16.4))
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
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); G = P('Deck_Underside'); out.append(G); as_ = sorted({*[k for k in KN if k > A0], 177.0, 402.0, *range(0, 724, 6), A0, *[q for l in LIFT for q in l]}); as_ = [a for i, a in enumerate(as_) if not i or a-as_[i-1] > .02]
    isl = lambda a: 177.0 < a < 402.0
    for p, dy, mat, up in ((D_, 0, 'deck', True), (G, -1.35, 'dark', False)):
        for a, b in zip(as_, as_[1:]):
            m = (a+b)/2; hole = next((l for l in LIFT if l[0] < m < l[1]), None)
            for lo, hi in (((-1, 1),) if not hole else ((-1, 'a'), ('b', 1))):
                X = lambda k, q: (k*(min(E(k, q), 31.0) if k < 0 and isl(m) and up else E(k, q)-(0 if up else .35))) if k in (-1, 1) else (-LW if k == 'a' else LW)
                V = [(X(lo, a)*FT, Y(DH(a)+dy), Z(a)), (X(hi, a)*FT, Y(DH(a)+dy), Z(a)), (X(hi, b)*FT, Y(DH(b)+dy), Z(b)), (X(lo, b)*FT, Y(DH(b)+dy), Z(b))]; p.add(V, [(0, 1, 2, 3)[::-1] if up else (0, 1, 2, 3)], mat)
    # the steel deck beside her island, which is hers and not the runway's
    W = P('Island_Deck'); out.append(W); aa = [a for a in as_ if 177.0 <= a <= 402.0]; aa = [177.0]+aa+[402.0]; V = []
    for a in aa: V += [(-31.0*FT, Y(FD)-.004, Z(a)), (-E(-1, a)*FT, Y(FD)-.004, Z(a))]
    W.add(V, [(2*i+2, 2*i+3, 2*i+1, 2*i) for i in range(len(aa)-1)], 'deck')


def edges(out):
    F = P('Deck_Edges'); out.append(F)
    for sg in (1, -1):
        q = [(sg*E(sg, a)*FT, a) for a in KN if A0 <= a <= A1]; lo = lambda a: DP-.1 if any(abs(a-c) < WELL+.3 for _, c in GUNS) else 60.1 if a < 9 else lerp(60.1, DH(a)-1.6, min(1, (a-9)/3.5)) if a < 12.5 else DH(a)-1.6
        o = [(x, Z(a)) for x, a in q]; A = {round(Z(a), 6): a for _, a in q}; g = lambda z: A[round(z, 6)]; o = o[::-1] if sg > 0 else o; F.wall(o, lambda x, z: Y(lo(g(z))), lambda x, z: Y(DH(g(z)))-.006, .06, 'grey'); F.tube([(x+sg*.04, Y(DH(g(z)))-.08, z) for x, z in o], .07, 6, 'grey'); F.tube([(x+sg*.03, Y(DH(g(z))-1.5), z) for x, z in o if lo(g(z)) > DP], .045, 5, 'grey') if False else None
        for a in range(20, 700, 13):                                                                    # scuppers and the deck-edge lamps
            if not any(abs(a-c) < 9 for _, c in GUNS): x = sg*E(sg, a)*FT; F.cube(.08, .14, .4, x+sg*.03, Y(DH(a))-.26, Z(a), 'dark'); F.box(.12, .12, .22, x+sg*.1, Y(DH(a))-.18, Z(a+5), .02, 'grey')
    a = A1; F.slab(-8.3, 8.3, Y(DH(a)-1.6), Y(DH(a))-.006, Z(a), Z(a)+.06, 'grey')                    # her deck's after edge, a net hung below it
    for i in range(9): x = lerp(-19, 19, i/8)*FT; F.beam((x, Y(60.0), Z(a)), (x, Y(60.0), Z(730.4)), .06, .07, 'grey'); F.beam((x, Y(60.0), Z(a)), (x, Y(DH(a)-1), Z(a)), .06, .07, 'grey')
    F.rod((-19*FT, Y(60.0), Z(730.4)), (19*FT, Y(60.0), Z(730.4)), .035, 6, 'grey')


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
            top = [(x, z) for x, y, z in R_[-1]]; o = top[::-1] if sg > 0 else top; A.prism(o, Y(DP)-.1, Y(DP), 'grey', top=False, bottom=False); A.prism(o, Y(DP)-.05, Y(DP)-.002, 'deck', bottom=False); rim = R_[-1][1:-1]; A.tube(R_[-1], .06, 6, 'grey')
            mid = (a0+a1)/2
            for w, a in GUNS:
                if a0 < a < a1: x, z = sg*w*FT, Z(a); A.lathe([(2.75, -.02), (2.75, .02), (0, .02)], x, Y(DP), z, 'y', 52, 'grey')
            e = a1-3.4 if fw else a0+3.6; A.stairs((sg*43*FT, Y(DP), Z(e)), (sg*(E(sg, e)-.2)*FT, Y(FD), Z(e)), .7)


# ---- her cable deck, open along both sides under her flight deck; the round lobes for her light guns at bow and stern -----------------------------
def lobes(F, a_, w_, r, h, sg, k=1.0):
    """A boat-bottomed round platform off her deck's corner, a screen round it, a fourfold half-inch in it."""
    x, z = sg*w_*FT, Z(a_); R = r*FT; F.lathe([(.4, -4.6*FT), (R*.55, -4.0*FT), (R*.88, -2.2*FT), (R, -.4*FT), (R, 0), (0, 0)], x, Y(h), z, 'y', 40, 'grey'); F.lathe([(R-.06, .012), (0, .012)], x, Y(h), z, 'y', 40, 'deck')
    shield(F, ring_of(x, z, R-.03, n=36), Y(h)-.1, Y(h)+1.05, True, every=1.2); quad05(F, x, Y(h)+.02, z, 0 if a_ < 300 else pi, .25); [ready_box(F, x+(R-.55)*math.cos(t), Y(h), z+(R-.55)*math.sin(t), .7, .7, .4, -t+pi/2) for t in (.6, 2.5)]


def bow(out):
    F = P('Cable_Deck'); out.append(F); y = Y(LG); X = lambda w: w*FT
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
        F.stairs((sg*X(8.0), Y(61.6), Z(7.2)), (sg*X(8.0), Y(FD), Z(10.4)), .6) if False else F.rungs(sg*X(12), Y(61.6), Y(FD)-.1, Z(8.4)+.06, 'z+', .42, .32, .12)
    [F.tube([(0, y, Z(a)), (0, Y(UG)-.1, Z(a))], .16, 14, 'grey') for a in (64, 45, 26)]
    F.tube([(0, Y(UG), Z(-16)), (0, Y(FD)+2.4, Z(-16.5))], .05, 8, 'grey') if False else None


def stern(out):
    F = P('Quarterdeck'); out.append(F); y = Y(HD)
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
        # the deck she carries them on, its edge out past her side, her side drawn out to meet it
        e_ = [(46.9, 572), (49.6, 561), (49.9, 491), (52.3, 484), (52.3, 392), (46.9, 385)]; o = side([(w*FT, Z(a)) for w, a in e_], sg); B.prism(o, y-.12, y-.002, 'grey', top=False); B.prism(o, y-.05, y, 'deck', bottom=False)
        ew = lambda a: next(lerp(p_[0], q_[0], (a-p_[1])/(q_[1]-p_[1])) for p_, q_ in zip(e_, e_[1:]) if q_[1] <= a <= p_[1]); qa = [572, 566, 561, 549, 537, 525, 513, 502, 491, 484, 470, 456, 442, 428, 414, 403, 392, 385]
        V = [q for a in qa for q in ((sg*ew(a)*FT, y-.1, Z(a)), (sg*max(lerp(ew(a), width(0, a, sg), .55), width(0, a, sg)+.1)*FT, lerp(y, Y(HD), .5), Z(a)), (sg*(width(0, a, sg)+.08)*FT, Y(HD)-.05, Z(a)))]; F_ = [(3*i+k, 3*i+k+1, 3*i+k+4, 3*i+k+3) for i in range(len(qa)-1) for k in (0, 1)]; B.add(V, F_ if sg < 0 else [f_[::-1] for f_ in F_], 'grey')
        B.tube([(sg*ew(a)*FT, y+.02, Z(a)) for a in qa], .09, 6, 'grey')
        V = [(sg*15.9, y-.1, -20.6), (sg*15.9, y-.1, -26.6), (sg*(width(0, 430, sg)*FT+.02), y-.1, -19.9), (sg*(width(0, 430, sg)*FT+.02), y-.1, -27.2), (sg*(width(0, 430, sg)*FT+.9), 5.6, -23.0), (sg*(width(0, 430, sg)*FT+.9), 5.6, -24.2), (sg*(width(0, 430, sg)*FT-.1), 3.4, -23.2), (sg*(width(0, 430, sg)*FT-.1), 3.4, -24.0)]; f9 = [(0, 4, 5, 1), (4, 6, 7, 5), (2, 6, 4, 0), (3, 1, 5, 7)]; B.add(V, f9 if sg > 0 else [q[::-1] for q in f9], 'grey')        # the wedge her crane stands over
        for a in (497, 507, 528, 538): B.beam((sg*13.7, Y(UG)+.1, Z(a)), (sg*17.0, y+.75, Z(a)), .2, .24, 'grey'); B.rod((sg*16.6, y+.95, Z(a)), (sg*14.05, Y(64.5), Z(a)+.5), .03, 5, 'rail'); B.cyl(.14, .4, sg*17.0, y+.75, Z(a), 'z', 14, .02, 'grey')        # her boat booms, let down over the edge
        def craft(w, a, LL, BB, HH, cab, up=.55):
            launch(B, sg*w*FT, y+up, Z(a), LL, BB, HH, 0, cover=False, cabin=cab)
            for e in (-.32, 0, .32): B.box(BB*.8, .2, .2, sg*w*FT, y+.1, Z(a)+e*LL, .02, 'wood'); [B.beam((sg*w*FT+s*BB*.38, y+.05, Z(a)+e*LL), (sg*w*FT+s*BB*.44, y+.8, Z(a)+e*LL), .1, .1, 'wood') for s in (1, -1)]
        craft(49.4, 456.5, 9.75, 2.6, 1.2, False); craft(49.6, 407, 10.67, 2.7, 1.3, True); craft(38.2, 458.5, 10.67, 2.7, 1.3, True); craft(38.0, 408, 10.97, 2.9, 1.3, True)
        launch(B, sg*37*FT, y+.45, Z(505), 4.88, 1.7, .85, 0, cover=False, cabin=True); launch(B, sg*37*FT, y+.45, Z(526), 4.27, 1.5, .75, 0, cover=True); B.whaleboat(sg*46.4*FT, y+.75, Z(539.5), 9.75, 2.7, 1.15, cover=False); B.whaleboat(sg*36.6*FT, y+.6, Z(541), 8.23, 2.0, .95, cover=True); launch(B, sg*46.6*FT, y+.5, Z(505.5), 7.62, 2.1, 1.0, 0, cover=False, cabin=True)
        for a, l in ((505, 4.6), (526, 4.0), (539.5, 9), (541, 7.6), (505.5, 7)): [B.box(1.5, .4, .16, sg*(46.4 if a in (539.5, 505.5) else 37)*FT, y+.2, Z(a)+e*l, .02, 'wood') for e in (-.28, .28)]
        # winches and lockers against her hangar's wall
        for a in (433, 484): ready_box(B, sg*34*FT, y, Z(a), 1.4, 1.0, .6, sg*pi/2)
        with B.at(T(sg*36*FT, y, Z(430)) @ RY(pi/2)): B.box(1.7, .3, 1.0, 0, .15, 0, .04, 'grey'); B.cyl(.34, .7, 0, .62, 0, 'x', 20, .03, 'grey'); [B.cyl(.42, .06, e, .62, 0, 'x', 20, .015, 'grey') for e in (-.4, .4)]; B.box(.5, .6, .7, .72, .6, 0, .05, 'grey')
        C = P('Crane_Port' if sg > 0 else 'Crane_Starboard'); C.crease = 28; out.append(C)
        with C.at(T(sg*49.0*FT, y, Z(432.5)) @ RY(pi) @ Matrix.Scale(.8, 4)): crane_rn(C, 0, 0, 0, .02)


# ---- along her flight deck: her pom-poms' rounds, her directors, her great lamps' stages -----------------------------------------------------------------
def posts(out):
    A = P('Deck_Posts'); A.crease = 30; out.append(A)
    # the arresting gear's posts at her deck's edge, batsmen's screens; the lids of her bomb lifts; wind-breaks folded flat forward
    for sg in (1, -1):
        for a in (586, 562, 538, 513, 489, 465): x = sg*(E(sg, a)-1.6)*FT; A.box(.6, .16, .9, x, Y(FD)+.08, Z(a), .03, 'grey'); A.cyl(.2, .12, x, Y(FD)+.2, Z(a), 'y', 18, .02, 'dark')
