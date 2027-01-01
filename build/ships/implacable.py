"""Steel Currents: Naval Battles. HMS Implacable as she was between 1945 and 1948: the Illustrious's armoured box drawn out for a
second hangar and four shafts, her bow plated up to a square-ended flight deck, sixteen 4.5-inch in eight twins at the deck's
four corners, five sextuple Bofors, three radar-laid twins, eighteen singles and twenty Oerlikons in galleries along her sides.

*From photographs*: her flight deck from straight overhead (IWM A 30361), her bow, her openings and her island from both sides
(A 24108 to A 24113, and one of 1946 off her starboard bow). *Off a detailed model*: where each gallery, gun and director of
hers stands. *From her half-sister's drawings*: her frames (implacable_lines.py) and what the two ships had in common, which is
illustrious.py's plating. *Worked out*: the fittings of her walls. Places along her are the Illustrious's feet aft of the
forward perpendicular (`Z`; `A` takes metres back to them); heights in feet are over her keel (`Y`); her island is in metres
over the water. The game lays her flight deck and cuts its two lifts in it, and fits out her hangar."""
from common import *
from hullform import FT
from implacable_lines import L, STATIONS, STERN, DR, HD, LG, UG, FD, SC, f as FR
from parts import bilge_keel, rudder
from usn_cruiser import launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import random
import royalnavy as rn
import bismarck as bk
from bismarck import footband, shield
from kgv import ladder, raft_wall, both, X_, crane_rn, hacs4
from rodney import lamp18
from fiji import aerial279
from fine import lattice
from rnguns import KINDS as GK
from nimitz import glazed

def run_(a, b, step): n = max(1, round(abs(b-a)/step)); return [lerp(a, b, i/n) for i in range(n+1)]
Z = lambda a: (351.4-a)*FT*SC
A = lambda z: 351.4-z/(FT*SC)
Y = lambda h: (h-DR)*FT
T_ = lambda pts: table(sorted(pts))
bk.on = lambda x, z: Y(LG)
K_ = Deck(L, .0); ME = K_.ME
DP = 68.3                                                                               # the floor of her 4.5-inch platforms, feet
UND = FD-1.4                                                                              # the underside of her flight deck
XI = -41.0*FT; F0 = Y(FD); GAL = Y(UG)                                                       # her island's middle line; her flight deck and her upper gallery, metres

# ---- her flight deck: half its breadth to port and to starboard, where her guns' wells are cut in it, how it falls away at its ends
GUNS = [(40.5, A(82.3)), (40.5, A(74.95)), (40.5, A(-73.0)), (40.5, A(-80.25))]              # her 4.5-inch: (half-breadth, a)
WELL = 7.9
_E = [(-25.8, .3), (-25.7, 24.5), (-25.2, 27.4), (-23.6, 29.4), (-20.5, 30.6), (-8, 32.4), (12, 33.8), (44, 34.9), (96, 35.2), (110, 35.6), (122, 39.4), (138, 46.4)]
_A = [(421, 44.6), (427.7, 40.7), (439.6, 40.7), (446, 44.6), (485, 46.6), (494, 45.6), (499, 43.3), (523, 43.3), (540, 45.6), (562, 44.0), (578, 38.6), (594, 36.0), (627, 35.8), (651, 35.6), (711, 35.6), (711.3, 27.4), (714, 23), (718.4, 19.7), (726.3, 19.7)]
EP0 = T_(_E+[(205, 46.4), (207, 44.0), (281, 44.0), (283, 46.4), (388, 46.4)]+_A)
ES0 = T_(_E+[(139, 47.4), (246, 47.6), (258, 56.6), (356, 56.6), (366, 48), (380, 47.6), (418, 47.0)]+_A[1:])
def notch(v, a):
    for w, c in GUNS:
        if abs(a-c) < WELL: v = min(v, w-math.sqrt(WELL**2-(a-c)**2))
    return v
def E(sg, a): return notch((EP0 if sg > 0 else ES0)(a), a)
DH = table([(-26, FD-1.9), (-20, FD-.9), (-12, FD-.25), (-2, FD), (655, FD), (672, FD-.25), (687, FD-.9), (700, FD-1.8), (712, FD-2.9), (727, FD-4.7)])      # its height
KN = sorted({*[a for a, _ in _E+_A], 205, 207, 281, 283, 388, 139, 246, 258, 356, 366, 380, 418, -26+.21, -20, -12, -2, 672, 687, 700, *[c+WELL*math.sin(t) for _, c in GUNS for t in [pi/2*i/8 for i in range(-8, 9)]]})
LIFT = [(A(64.85), A(51.15), 16.4), (A(-69.15), A(-82.85), 11.0)]

# ---- her side over her hangar deck: how far out it stands at her two galleries and under her flight deck; where it is cut open
WL = T_([(-5.6, .4), (-.2, 5.7), (9, 9.9), (24.5, 16.3), (44.5, 23.2), (64.3, 28.6), (84.4, 33.6), (104, 37.6), (132, 41.5), (170, 45.2), (208, 46.8), (276, 48.0), (308, 48.0), (368, 47.9), (436, 48.4), (476, 48.4), (528, 47.6), (560, 46.3), (600, 42.1), (644, 35.6), (657, 33), (681, 27.7), (693, 24.6), (709, 20.0), (716, 15.0), (720.4, 8.5), (722.4, .4)])
WU = T_([(-17.2, .4), (-14.5, 4.5), (-10, 8.3), (7.6, 15.2), (24.5, 21), (54, 30), (75, 34.0), (96, 37), (110, 38.6), (148, 43.5), (170, 45.6), (208, 46.6), (276, 48.0), (308, 48.0), (368, 47.9), (436, 48.4), (476, 48.3), (528, 47), (560, 46), (600, 43.4), (640, 37.5), (662.7, 35), (691, 30), (706.7, 25.8), (715, 20.6), (722.5, 11), (725.7, .5)])
OUTB = T_([(246, 0), (258, 1), (356, 1), (366, 0)])                                          # abreast her island her starboard side flares out to carry it
def width(k, a, sg):
    if k == 0: return L.half(Z(a), Y(HD)-.002)/FT
    w = (WL if k == 1 else WU)(a); o = OUTB(a) if sg < 0 else 0; return w+o*(7.4 if k == 1 else 8.4)
STEM, TAIL, LV = (-3.3, -5.6, -17.2), (718.5, 722.4, 725.7), (HD, LG, UG)
def at_a(k, u): return lerp(STEM[k], 40, u/40) if u < 40 else lerp(680, TAIL[k], (u-680)/40) if u > 680 else u
def S(sg, u, h):
    """The point of her side at a height over her hangar deck; u runs 0 to 720 from her stem to her stern."""
    if h > UG: return B_(sg, u, h)
    k = 0 if h <= LG else 1; t = (h-LV[k])/(LV[k+1]-LV[k]); p = [(width(j, at_a(j, u), sg), at_a(j, u)) for j in (k, k+1)]; w, a = lerp(p[0][0], p[1][0], t), lerp(p[0][1], p[1][1], t); return (sg*w*FT, Y(h), Z(a))
def U(a, h):
    k = 0 if h <= LG else 1; t = (h-LV[k])/(LV[k+1]-LV[k]); e0, e1 = lerp(STEM[k], STEM[k+1], t), lerp(TAIL[k], TAIL[k+1], t); return 40*(a-e0)/(40-e0) if a < 40 else 680+40*(a-680)/(e1-680) if a > 680 else a
def wt(sg, a): return E(sg, a)-.6 if not (70 < a < 126 or 572 < a < 628) else 32.0                       # under her flight deck
und = lambda a: DH(a)-1.4
SPLIT = 70.0                                                                                # as far aft as her bow flares up to the deck's edge in a curve
_FW, _FA = table([(0, 0), (.5, 26), (.62, 28.9), (.74, 30.6), (.86, 32.3), (1, 33.0)]), table([(0, -25.2), (.5, -25.1), (.62, -22.6), (.74, -17), (.86, -2), (1, 14)])
def B_(sg, u, h):
    """Her side over her upper gallery: at her bow it sweeps out from her sharp stem to the square end of her deck."""
    p = (width(2, at_a(2, u), sg), at_a(2, u))
    if u < 24: s_ = u/24; q = (_FW(s_), _FA(s_))
    else: a = lerp(14, SPLIT, (u-24)/(SPLIT-24)) if u < SPLIT else u; q = (E(sg, a)-.6 if u < SPLIT else wt(sg, a), a)
    H = und(q[1]); t = min(1, max(0, (h-UG)/(H-UG))); e = t**lerp(1.45, 1.0, min(1, u/SPLIT)); return (sg*lerp(p[0], q[0], e)*FT, Y(h), Z(lerp(p[1], q[1], e)))
Q0, Q1 = 44.9, 50.2
def _o(z1, z0, h0, h1): return (A(z1), A(z0), h0, h1)
OPEN = [(709.6, 720.0, Q0, Q1), (697.5, 707.3, Q0, Q1), (685.2, 695.5, Q0, Q1), (673.6, 683.2, Q0, Q1), (662.6, 671.4, Q0, Q1), (580.9, 596, 52.4, 57.8), (489, 556, 52.4, 58.4), (438.6, 483.4, 52.2, 58.8), (389.5, 426.6, 52.2, 58.8),
        _o(-37.0, -45.2, Q0, Q1), _o(-48.0, -58.0, Q0, Q1), _o(-5.6, -9.0, Q0, Q1), _o(39.7, 32.0, Q0, Q1), _o(46.9, 42.7, Q0, Q1), _o(53.6, 48.8, Q0, Q1), _o(60.4, 55.8, Q0, Q1), _o(69.6, 64.6, Q0, Q1),
        _o(94.6, 92.6, 52.5, 57.8), _o(100.4, 96.4, 52.5, 57.8), _o(103.2, 101.6, 52.5, 57.8), _o(107.4, 105.7, 52.8, 56.4)]
def openings(sg): return [o for o in OPEN if not (sg < 0 and 250 < o[0] < 388) and not (sg < 0 and abs(o[0]-A(46.9)) < 1)]

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'aa1n': GK['aa1n']}
SEATS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, a) in enumerate(GUNS): SEATS.append(('qf45', f'Gun_{s}{i+1}', sg*w*FT, Y(DP)+.02, Z(a), 0 if i < 2 else pi))
G0, G1, G2, G3 = F0+.03, 15.15, 17.4, 19.65                                                  # the four galleries outboard of her island, metres over the water
AFT = 14.96                                                                               # the top of the drum the sextuple abaft her island stands on
SIX = [(-13.0, F0, 60.8, -pi/2), (-13.0, F0+.45, 47.45, -pi/2), (17.2, GAL, 40.25, pi/2), (17.2, GAL, 26.15, pi/2), (-13.7, AFT, -12.0, -pi/2)]
STAAG = [(17.0, GAL, -3.9, pi/2), (17.0, GAL, -11.6, pi/2), (-15.4, F0, -18.2, -pi/2)]
ONE = [(17.0, GAL, 59.9, pi/2), (-17.4, GAL, 58.6, -pi/2), (17.0, GAL, 34.6, pi/2), (17.0, GAL, 31.8, pi/2), (17.4, GAL, 20.2, pi/2), (17.4, GAL, 6.3, pi/2),
       (-18.0, G1, 26.1, -pi/2), (-17.6, G1, -3.1, -pi/2), (-17.75, G2, 21.7, -pi/2), (-17.75, G2, 6.2, -pi/2), (-17.75, G2, 2.2, -pi/2), (-18.3, G3, 17.3, -pi/2), (-18.3, G3, 13.9, -pi/2), (-18.3, G3, 10.5, -pi/2), (-9.4, G3, 3.8, pi/2), (-9.4, G3, .4, pi/2),
       (17.2, GAL, -44.2, pi/2), (17.2, GAL, -50.8, pi/2)]
OER = [(sg*12.2, F0-1.25, z, sg*pi/2) for sg in (1, -1) for z in (100.6, 97.6)]+[(-18.35, G0, z, -pi/2) for z in (21.6, 14.6, 12.6, 5.4)]+[(-18.35, G1, z, -pi/2) for z in (21.7, 16.0, 12.2, 9.0, 5.1)]+[(12.2, F0-1.35, -98.4, pi/2), (12.2, F0-1.35, -102.2, pi/2), (-12.2, F0-1.35, -98.4, -pi/2), (-12.2, F0-1.35, -102.2, -pi/2)]+[(x, Y(62.6), Z(727.9), pi) for x in (4.2, 0, -4.2)]
for k, n, rows in (('bof6', 'Six', SIX), ('staag', 'Twin', STAAG), ('bof1', 'One', ONE), ('aa1n', 'Oer', OER)):
    for i, (x, v, z, r) in enumerate(rows): SEATS.append((k, f'{n}_{i+1:02d}', x, v+.01, z, r))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['qf45'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'train': 2.6, 'on': {}, 'aa': [
    ('bof6', '40mm Bofors Mk VI sextuple', 40, .26, 3400, 'aa2', (-.17, 1.40), ['Her five sextuple Bofors: two on her flight deck before her island and one on a drum abaft it, two in', 'the gallery along her port side.']),
    ('staag', '40mm Bofors STAAG twin', 40, .3, 3400, 'aa3', (-.17, 1.40), ['Her three radar-laid twins, two to port amidships and one to starboard abaft her island.']),
    ('bof1', '40mm Bofors Mk VII', 40, .5, 3600, 'aa1', (-.17, 1.45), ['Her single Bofors, about her island and along her galleries.']),
    ('aa1n', '20mm Oerlikon', 20, .1, 1800, 'oer', (-.17, 1.40), ['And her single Oerlikons, in the galleries outboard of her island, at her bow and across her stern.'])]}
VIEWS = {'z1': ((60, 6, 112), (13, 7, 88), 26), 'z2': ((40, 6, -112), (10, 7, -92), 26), 'z3': ((-50, 10, -34), (-15, 8, -4), 26), 'z4': ((-50, 10, 66), (-15, 8, 36), 26), 'ov': ((-20, 70, 60), (-12, 14, 24), 40), 'ov2': ((10, 40, 100), (-4, 13, 60), 34), 'plan': ((-900, 14, -2), (0, 12, -2), 14.8), 'bow': ((84, 38, 168), (0, 8, 60), 32), 'quarter': ((-96, 44, -190), (0, 8, -60), 32), 'port': ((280, 40, 0), (0, 10, 0), 48), 'stbd': ((-280, 30, 0), (0, 10, 0), 48), 'top': ((0, 520, 0), (0, 0, .01), 27),
         'island': ((-62, 36, 70), (-12, 21, 14), 36), 'islandp': ((26, 32, 62), (-12, 22, 16), 36), 'islanda': ((20, 34, -44), (-12, 22, 8), 38), 'nav': ((6, 24, 60), (-12, 20, 27), 26), 'isl2': ((-60, 30, 12), (-14, 16, 12), 42), 'gal': ((-42, 26, 30), (-16, 17, 14), 36),
         'fwd': ((44, 21, 118), (6, 10, 82), 44), 'nose': ((34, 6, 150), (0, 8, 106), 36), 'gun': ((38, 20, 96), (10, 12, 76), 36), 'boats': ((50, 14, -8), (12, 9, -26), 48), 'aft': ((44, 20, -128), (4, 9, -92), 44), 'stern': ((20, 14, -148), (0, 9, -104), 40), 'under': ((40, -14, -138), (0, -3, -84), 34), 'sides': ((-48, 14, 84), (-13, 11, 52), 48), 'midp': ((52, 20, 40), (14, 10, 16), 44), 'midf': ((44, 14, 74), (12, 9, 40), 44)}
LAMPS = [(-11.7, F0+.95, 39.6, -1), (-15.9, 22.35, 13.9, -1)]


def I(pts): return [(XI+w, z) for w, z in pts]                                                 # places on her island: metres off its middle line, metres along her
def IB(half): return I(half+[(-w, z) for w, z in half[::-1] if abs(w) > 1e-6])


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, across=6, camber=0); H.crease = 40; out.append(H)
    underwater(out); sides(out); galleries(out); flight_deck(out); edges(out); sponsons(out); bow(out); stern(out); boats(out); platforms(out); directors(out)
    island(out); outboard(out); bridge(out); funnel(out); mast(out); masts(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'qf45': 28, 'bof6': 30, 'staag': 30, 'bof1': 32, 'aa1n': 35})


# ---- below her waterline -------------------------------------------------------------------------------------------
SCREWS = [(8.08, -77.0), (4.28, -90.6)]
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); r = A
    a, b = r(-76.3), r(-89.9)
    K_.screws(K, [(20.5, FR(540), 10.0, 8.08/FT, FR(a), 9.3, ((FR(a-4.5), 21.0, 30.0),), 14.0), (9.0, FR(566), 8.4, 4.28/FT, FR(b), 8.3, ((FR(b-4.5), 6.0, 18.5),), 14.0)])
    rudder(K, [(Y(.6), -94.1), (Y(9), -94.3), (Y(16.9), -94.5)], [(Y(.6), -100.9), (Y(9), -101.1), (Y(16.9), -100.8)], .95, x=0); K.lathe([(.5, 0), (.5, 1.2)], 0, Y(16.6), -96.6, 'y', 24, 'hull')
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
        # from her upper gallery up to her flight deck: swept out in a curve at her bow, straight from there aft
        ub = [u for u in us if u < SPLIT-1]+[SPLIT]; hh = [lerp(0, 1, k/9) for k in range(10)]; V = []
        for u in ub:
            H_ = und(-25.2) if u < 1e-6 else und(max(-25.2, _FA(u/24) if u < 24 else lerp(14, SPLIT, (u-24)/(SPLIT-24)))); V += [B_(sg, u, lerp(UG+1e-6, H_, t)) for t in hh]
        F = [(i*10+j, i*10+j+1, (i+1)*10+j+1, (i+1)*10+j) for i in range(len(ub)-1) for j in range(9)]; G.add(V, F if sg < 0 else [f_[::-1] for f_ in F], 'grey')
        aa = sorted({SPLIT, 711.0, *[a for a in KN if SPLIT < a < 711], *range(80, 711, 10)}); aa = [a for i, a in enumerate(aa) if not i or a-aa[i-1] > .05]; V = []
        for a in aa: V += [(sg*min(width(2, a, sg), 99)*FT, Y(UG), Z(a)), (sg*wt(sg, a)*FT, Y(und(a)), Z(a))]
        F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(aa)-1)]; G.add(V, F if sg < 0 else [f_[::-1] for f_ in F], 'grey')
        rim = lambda h, r=.05: G.tube([S(sg, u, h) for u in us], r, 5, 'grey'); rim(LG); rim(UG)
        # scuttles, doors and pipes along what is left whole of her
        rng = random.Random(7 if sg > 0 else 9)
        for h, a0, a1 in ((47.6, 40, 660), (55.2, 86, 700), (64.6, 76, 700)):
            a = a0
            while a < a1:
                blocked = any(o[0]-3 < a < o[1]+3 and o[2]-2 < h < o[3]+2 for o in openings(sg)) or (h < 65 and (68 < a < 132 or 570 < a < 634)) or (h > 60 and wt(sg, a) < width(2, a, sg)-3)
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
            for a0, a1 in ((150, 214), (256, 300), (320, 372), (528, 554)):
                if not any(o[0] < a1 and a0 < o[1] and o[2] < h < o[3] for o in openings(sg)): G.tube([(x+sg*.06, y, z) for x, y, z in ([S(sg, a, h) for a in [lerp(a0, a1, i/8) for i in range(9)]] if h < UG else [(sg*lerp(width(2, a, sg), wt(sg, a), (h-UG)/(UND-UG))*FT, Y(h), Z(a)) for a in [lerp(a0, a1, i/8) for i in range(9)]])], .035, 5, 'grey')
        # floats hung along her: on the plain runs of her upper gallery
        for a in ((222, 228, 234, 240, 246, 252, 303, 309, 315) if sg > 0 else (150, 157, 196, 203)): x = sg*(S(sg, a, 55.3)[0]*sg+.06); raft_wall(G, T(x, Y(55.3), Z(a)) @ RY(sg*pi/2), 1.3, 2.4, False)
    for u, fd in ((0, 1), (720, -1)):                                                              # the bar of her stem over her hangar deck, and of her stern
        hh = [lerp(HD-.3, UG if fd < 0 else und(-25.2), i/24) for i in range(25)]; R_ = [S(1, u, max(h, HD)) for h in hh]; V = [q for x, y, z in R_ for q in ((x+.012, y, z), (-x-.012, y, z))]; F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(24)]; G.add(V, F if fd < 0 else [f_[::-1] for f_ in F], 'grey'); G.tube([(0, y, z) for x, y, z in R_], .13, 10, 'grey')
    # what stands inside: her hangar's walls, the decks of her galleries, the bulkheads behind her openings
    hw = 31.2; G.crease = 34; B = P('Hangar_Box'); out.append(B); bx = [(hw*FT, Z(636)), (hw*FT, Z(104))]; B.prism(mirror(bx), Y(HD)-.01, Y(UND), 'grey', bottom=False, top=False)
    def ring(k, u0, u1, n=60): return [S(1, lerp(u1, u0, i/n), LV[k]-(.002 if k else 0)) for i in range(n+1)]
    for k, u0, u1, h in ((1, 0, 720, LG), (2, 0, 720, UG)):
        q = [(x-.03, z) for x, y, z in ring(k, u0, u1)]; o = [(x, z) for x, z in q if x > .02]; o = mirror(o); D_.prism(o, Y(h)-.1, Y(h)-.002, 'deck' if k == 1 else 'grey')
    for sg in (1, -1):                                                     # the walls of the rooms along her galleries, seen through her openings
        for a0, a1, h0, h1, w in ((353, 388, HD, UG, 38), (466, 545, HD, LG, 38), (118, 256, HD, UG, 36.5), (556, 604, LG, UG, 34), (488, 556, LG, UG, 31.5)): D_.wall([(sg*w*FT, Z(a1)), (sg*w*FT, Z(a0))] if sg > 0 else [(sg*w*FT, Z(a0)), (sg*w*FT, Z(a1))], Y(h0), Y(h1), .05, 'grey'); [D_.door(sg*w*FT, Y(h0 if h0 > 45 else HD)+.1, Z(lerp(a0, a1, t)), X_(sg), .72, 1.7) for t in (.25, .7)]
    for a, fd, k in ((104, 1, 1), (661, -1, 0)):                          # the bulkheads at the after end of her cable deck, at the fore end of her quarterdeck
        w = width(k, a, 1)*FT; z = Z(a); D_.slab(-w, w, Y(LV[k]), Y(LV[k+1]), z-.04, z+.04, 'grey')
        for x in (-8.4, -5.0, -1.6, 1.6, 5.0, 8.4): D_.door(x, Y(LV[k])+.12, z+fd*.05, 'z+' if fd > 0 else 'z-', .74, 1.65) if abs(x) not in (5.0,) else D_.port(x, Y(LV[k])+1.5, z+fd*.05, 'z+' if fd > 0 else 'z-', .17)


# ---- her flight deck's plate, which the game takes up and lays afresh; its edges, its underside ------------------------------------------------
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); G = P('Deck_Underside'); out.append(G); as_ = sorted({*KN, 252.0, 380.0, *range(-18, 724, 6), *[q for l in LIFT for q in l[:2]]}); as_ = [a for i, a in enumerate(as_) if not i or a-as_[i-1] > .02]
    isl = lambda a: 252.0 < a < 380.0
    for p, dy, mat, up in ((D_, 0, 'deck', True), (G, -1.35, 'dark', False)):
        for a, b in zip(as_, as_[1:]):
            m = (a+b)/2; hole = next((l for l in LIFT if l[0] < m < l[1]), None)
            for lo, hi in (((-1, 1),) if not hole else ((-1, 'a'), ('b', 1))):
                X = lambda k, q: (k*(min(E(k, q), 31.0) if k < 0 and isl(m) and up else E(k, q)-(0 if up else .35))) if k in (-1, 1) else (-hole[2] if k == 'a' else hole[2])
                V = [(X(lo, a)*FT, Y(DH(a)+dy), Z(a)), (X(hi, a)*FT, Y(DH(a)+dy), Z(a)), (X(hi, b)*FT, Y(DH(b)+dy), Z(b)), (X(lo, b)*FT, Y(DH(b)+dy), Z(b))]; p.add(V, [(0, 1, 2, 3)[::-1] if up else (0, 1, 2, 3)], mat)
    # the steel deck beside her island, which is hers and not the runway's
    W = P('Island_Deck'); out.append(W); aa = [a for a in as_ if 252.0 < a < 380.0]; aa = [252.0]+aa+[380.0]; V = []
    for a in aa: V += [(-31.0*FT, Y(FD)-.004, Z(a)), (-E(-1, a)*FT, Y(FD)-.004, Z(a))]
    W.add(V, [(2*i+2, 2*i+3, 2*i+1, 2*i) for i in range(len(aa)-1)], 'deck')


def edges(out):
    F = P('Deck_Edges'); out.append(F)
    for sg in (1, -1):
        q = [(sg*E(sg, a)*FT, a) for a in KN if a > -25.75]; q = [(0, -25.8)]+q; lo = lambda a: DP-.1 if any(abs(a-c) < WELL+.3 for _, c in GUNS) else DH(a)-1.6
        o = [(x, Z(a)) for x, a in q]; A = {round(Z(a), 6): a for _, a in q}; g = lambda z: A[round(z, 6)]; o = o[::-1] if sg > 0 else o; F.wall(o, lambda x, z: Y(lo(g(z))), lambda x, z: Y(DH(g(z)))-.006, .06, 'grey'); F.tube([(x+sg*.04, Y(DH(g(z)))-.08, z) for x, z in o], .07, 6, 'grey'); F.tube([(x+sg*.03, Y(DH(g(z))-1.5), z) for x, z in o if lo(g(z)) > DP], .045, 5, 'grey') if False else None
        for a in range(-14, 700, 13):                                                                    # scuppers and the deck-edge lamps
            if not any(abs(a-c) < 9 for _, c in GUNS): x = sg*E(sg, a)*FT; F.cube(.08, .14, .4, x+sg*.03, Y(DH(a))-.26, Z(a), 'dark'); F.box(.12, .12, .22, x+sg*.1, Y(DH(a))-.18, Z(a+5), .02, 'grey')
        # safety nets hung out along her edge: frames, wires, their stanchions folded down
        for a0, a1 in (((140, 160), (184, 203), (290, 322), (404, 420), (447, 484), (529, 560), (630, 640)) if sg > 0 else ((190, 208), (216, 236), (418, 424), (447, 484), (529, 560))):
            y = lambda a: Y(DH(a))-.35; n = max(3, round((a1-a0)/6)); w = 1.15; e = lambda a: E(sg, a)*FT
            for i in range(n+1): a = lerp(a0, a1, i/n); F.beam((sg*e(a), y(a)-.1, Z(a)), (sg*(e(a)+w), y(a)+.12, Z(a)), .06, .07, 'grey'); F.beam((sg*(e(a)+.02), y(a)-.55, Z(a)), (sg*(e(a)+w*.6), y(a), Z(a)), .05, .05, 'grey')
            for k in range(6): F.tube([(sg*(e(a)+w*(k+1)/6), y(a)-.1+.22*(k+1)/6, Z(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]], .03 if k == 5 else .012, 4, 'grey' if k == 5 else 'rail')
            m = round((a1-a0)*FT/.42)
            for i in range(m+1): a = lerp(a0, a1, i/m); F.rod((sg*e(a), y(a)-.1, Z(a)), (sg*(e(a)+w), y(a)+.12, Z(a)), .011, 3, 'rail')
        # brackets under the deck where it stands out past her side
        for a in range(156, 600, 8):
            w = width(2, a, sg)*FT; e = E(sg, a)*FT
            if e > w+.5: F.front([(sg*(w-.1), Y(UND)), (sg*(e-.05), Y(UND)), (sg*(e-.05), Y(UND)-.2), (sg*(w-.1), Y(UND)-min(1.7, .4+(e-w)*.8))], .06, Z(a), mat='grey')
    a = 726.3; F.slab(-19.7*FT, 19.7*FT, Y(DH(a)-1.6), Y(DH(a))-.006, Z(a), Z(a)+.06, 'grey')
    # the gallery hung under her deck's after end for three of her Oerlikons, its brackets, a net below its lip
    x, y0, z0, z1 = 7.4, Y(62.6), Z(719.5), Z(730.2); o = [(x, z0), (x, z1+.7), (x-.7, z1), (-x+.7, z1), (-x, z1+.7), (-x, z0)]; deck_plate(F, o, y0, .12); shield(F, o, y0-.12, y0+.95, every=1.1)
    for i in range(7): v = lerp(-x+.4, x-.4, i/6); F.side([(z0+.2, y0-.1), (z1+.3, y0-.1), (z1+.3, y0-.35), (z0+.2, y0-1.9)], .07, v, mat='grey')
    for v in (6.2, 2.1, -2.1, -6.2): ready_box(F, v, y0, Z(722.6), .9, .8, .45, 0)
    F.slab(-34*FT, 34*FT, Y(UG), Y(DH(711))-.3, Z(711)-.03, Z(711)+.03, 'grey'); [F.port(w*FT, Y(63.6), Z(711)-.04, 'z-', .17) for w in (-30, -14, -7, 7, 14, 30)]; [F.door(s*22*FT, Y(UG)+.1, Z(711)-.05, 'z-', .74, 1.7) for s in (1, -1)]


# ---- the four platforms of her 4.5-inch: sponsons that swell out of her side ------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); A.crease = 30; out.append(A)
    for sg in (1, -1):
        for a0, a1, outw, fw in ((70.5, 124.8, 49.6, 1), (572.5, 628.0, 49.6, 0)):
            def ring_(h):
                t = min(1, max(0, (h-HD)/(57.4-HD))); s_ = t**.8; b0, b1 = (lerp(a0+9, a0, s_), lerp(a1-13, a1, s_)) if fw else (lerp(a0+15, a0, s_), lerp(a1-9, a1, s_)); R = lerp(4, 9.5, s_); pts = []; o_ = []
                for i in range(33):
                    a = lerp(b0, b1, i/32); d = min(a-b0, b1-a); c = R-math.sqrt(max(0, R*R-(R-d)**2)) if d < R else 0; base = lerp(width(0, a, sg), width(1, a, sg), max(0, h-HD)/(LG-HD)) if h <= LG else lerp(width(1, a, sg), width(2, a, sg), (h-LG)/(UG-LG)) if h < UG else min(width(2, a, sg), 36)
                    w = max(base-.9, lerp(width(0, a, sg)-.5, outw, s_)-c*min(1, s_*2.5)); o_.append((w, a))
                return [(sg*33*FT, Y(h), Z(b0))]+[(sg*w*FT, Y(h), Z(a)) for w, a in o_]+[(sg*33*FT, Y(h), Z(b1))]
            hs = [HD-.4, 46.5, 49, 51.6, 54, 56, 57.4, 60, 64, DP]; R_ = [ring_(h) for h in hs]; n = len(R_[0]); V = [p for r in R_ for p in r]; F = [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i) for k in range(len(hs)-1) for i in range(n-1)]
            A.add(V, F if sg > 0 else [f_[::-1] for f_ in F], 'grey')
            top = [(x, z) for x, y, z in R_[-1]]; o = top[::-1] if sg > 0 else top; A.prism(o, Y(DP)-.1, Y(DP), 'grey', top=False, bottom=False); A.prism(o, Y(DP)-.05, Y(DP)-.002, 'deck', bottom=False); rim = R_[-1][1:-1]; A.tube(R_[-1], .06, 6, 'grey'); A.tube(R_[6][1:-1], .04, 5, 'grey')
            q = [(x-sg*.18, z) for x, y, z in rim]; q = q[::-1]; lines_on(A, q[1:-1], Y(DP), h=1.0, every=1.5)
            for a in [lerp(a0+6, a1-6, i/5) for i in range(6)]: A.port(sg*(outw+.02)*FT, Y(64), Z(a), X_(sg), .16)
            mid = (a0+a1)/2
            for w, a in GUNS:
                if a0 < a < a1: x, z = sg*w*FT, Z(a); A.lathe([(2.34, -.02), (2.34, .02), (0, .02)], x, Y(DP), z, 'y', 52, 'grey')
            # by her guns: ready-use lockers, the ladder to her flight deck, the drum of a hose
            for a, w in ((a0+19, 47.9) if fw else (a0+5.4, 44.6), (mid+(3 if fw else 0), 47.6), (a1-6, 44.4)): ready_box(A, sg*w*FT, Y(DP), Z(a), 1.1, .9, .55, sg*pi/2)
            e = a1-3.4 if fw else a0+3.6; A.stairs((sg*43*FT, Y(DP), Z(e)), (sg*(E(sg, e)-.2)*FT, Y(FD), Z(e)), .7)


# ---- her cable deck, open along both sides under her upper gallery; her quarterdeck -----------------------------------------------------------------------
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
    [F.tube([(0, y, Z(a)), (0, Y(UG)-.1, Z(a))], .16, 14, 'grey') for a in (64, 45, 26)]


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


# ---- the platforms along her sides at her upper gallery, and at her flight deck's edge ----------------------------------------------------------------------
def arc(x, z, r, t0, t1, n=14): return [(x+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(t0, t1, i/n) for i in range(n+1)]]
def rnd(o, r=.8, n=5):
    """An outline's inner corners rounded off."""
    q = [o[0]]
    for a, b, c in zip(o, o[1:], o[2:]):
        a, b, c = Vector(a), Vector(b), Vector(c); d, e = (a-b), (c-b); k = min(r, d.length*.48, e.length*.48); p0, p1 = b+d.normalized()*k, b+e.normalized()*k
        q += [tuple(p0*(1-t)**2+b*2*t*(1-t)+p1*t*t) for t in [i/n for i in range(n+1)]]
    return q+[o[-1]]


def strip(p, sg, y, o, xi, drop=2.6, h=1.0, every=1.7, screen=True, skip=0, post=None):
    """A gallery out past her side: its plate, a splinter screen along its edge, brackets back to her plating."""
    q = side(o, sg); deck_plate(p, q, y, .12); s = q[skip:len(q)-skip] if skip else q
    shield(p, s, y-.12, y+h, every=1.15) if screen else lines_on(p, s, y, h=1.0, every=1.3)
    z0, z1 = o[0][1], o[-1][1]; n = max(2, round((z1-z0)/every))
    for i in range(n+1):
        z = lerp(z0+.25, z1-.25, i/n); x = max((lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(o, o[1:]) if a[1] <= z <= b[1] and b[1] > a[1]), default=o[len(o)//2][0])
        w = xi(z, y-drop) if callable(xi) else xi; p.front([(sg*(w-.2), y-.1), (sg*(x-.08), y-.1), (sg*(x-.08), y-.32), (sg*(w-.2), y-drop)], .06, z, mat='grey')


def hull_x(sg): return lambda z, y: abs((S if y < GAL else B_)(sg, A(z), y/FT+DR)[0])


def platforms(out):
    G = P('Side_Platforms'); G.crease = 32; out.append(G); wp, ws = hull_x(1), hull_x(-1); c = math.acos(.7/3.0); d = 2.2
    strip(G, 1, GAL, [(13.2, 22.9)]+arc(17.2, 26.15, 3.0, -d, c)+arc(17.2, 40.25, 3.0, -c, d)+[(13.2, 43.5)], wp, skip=1)
    strip(G, 1, GAL, [(13.6, -13.9)]+arc(17.0, -11.6, 2.1, -d, 1.2)+arc(17.0, -3.9, 2.1, -1.2, d)+[(13.6, -1.6)], wp, skip=1)
    for z in (20.2, 6.3): strip(G, 1, GAL, [(13.6, z-2.3)]+arc(17.3, z, 1.75, -d, d)+[(13.6, z+2.3)], wp, 2.0, skip=1)
    strip(G, 1, GAL, [(13.8, 57.6)]+arc(16.9, 59.9, 1.75, -d, d)+[(13.8, 62.2)], wp, 2.0, skip=1); strip(G, -1, GAL, [(13.8, 56.3)]+arc(17.3, 58.6, 1.75, -d, d)+[(13.8, 60.9)], ws, 2.0, skip=1)
    strip(G, 1, GAL, [(13.4, -53.4)]+rnd([(17.6, -53.4), (18.9, -52.0), (18.9, -43.0), (17.6, -41.6)], .9)+[(13.4, -41.6)], wp, 2.6)
    # under her sextuples and the radar-laid twins the swelling of their sponsons; what is kept ready round each
    for z, r, k in ((26.15, 2.7, 4.6), (40.25, 2.7, 4.6), (-3.9, 1.9, 3.4), (-11.6, 1.9, 2.0)): G.lathe([(.5, GAL-k), (1.0, GAL-k*.78), (r*.72, GAL-k*.4), (r, GAL-.12)], 16.9, 0, z, 'y', 36, 'grey')
    for x, z, yaw in ((14.9, 23.7, 0), (14.6, 29.6, pi/2), (14.6, 37.0, pi/2), (15.0, 42.6, 0), (15.0, -14.0, 0), (14.7, -7.8, pi/2), (15.0, 18.3, 0), (15.0, 8.2, 0), (15.0, 4.4, 0), (15.0, 58.0, 0), (15.0, 61.8, 0), (-15.3, 56.7, 0), (-15.3, 60.5, 0), (15.6, -47.4, pi/2), (18.2, -47.5, pi/2), (15.4, -53.0, 0)):
        ready_box(G, x, GAL, z, 1.05, .85, .5, yaw)
    # on her flight deck, before her island and abaft it: the sextuples' stands, their screens, the radar-laid twin's ledge over her side
    x, v, z = SIX[0][:3]; G.lathe([(3.0, F0-.3), (3.0, F0+.02), (0, F0+.02)], x, 0, z, 'y', 52, 'grey'); shield(G, ring_of(x, z, 3.0, pi*.62, pi*1.38, 24), F0, F0+1.0, every=1.2)
    x, v, z = SIX[1][:3]; G.lathe([(3.05, F0-.3), (3.05, v-.06), (2.98, v), (0, v)], x, 0, z, 'y', 52, 'grey'); shield(G, ring_of(x, z, 3.0, pi*.6, pi*1.4, 24), v, v+1.0, every=1.2)
    for z in (60.8, 47.45): [G.side([(z+e-.05, F0-.3), (z+e+.05, F0-.3), (z+e+.05, F0-2.0), (z+e-.05, F0-2.0)], .9, -15.0, mat='grey') for e in (-1.5, 0, 1.5)]
    x, v, z = STAAG[2][:3]; strip(G, -1, F0-.01, [(13.9, z-2.2)]+arc(15.6, z, 2.15, -1.9, 1.9)+[(13.9, z+2.2)], ws, 2.2, skip=1)
    # at her bow and right aft, her Oerlikons' ledges just under her deck's edge
    for sg in (1, -1):
        for y, z0, z1, xi in ((F0-1.25, 95.9, 102.3, 10.2), (F0-1.35, -104.0, -96.6, 10.6)):
            strip(G, sg, y, [(xi, z0)]+rnd([(12.4, z0), (13.3, z0+.9), (13.3, z1-.9), (12.4, z1)], .6)+[(xi, z1)], (lambda x: lambda z, y_: x)(xi), 1.5); ready_box(G, sg*11.0, y, (z0+z1)/2, .8, .8, .4, pi/2)
    A_ = P('Deck_Gear'); A_.crease = 30; out.append(A_)
    for sg in (1, -1):                                                                          # the sheaves of her arrester wires, her barriers' stanchions folded
        for a in (566, 548, 526, 505, 484, 462, 440, 415): x = sg*(E(sg, a)-1.4)*FT; A_.box(.55, .16, .9, x, F0+.08, Z(a), .03, 'grey'); A_.cyl(.2, .12, x, F0+.2, Z(a), 'y', 18, .02, 'dark')
        for a in (330, 306, 282): x = 13.0 if sg > 0 else -9.0; A_.box(.35, .2, 1.8, x, F0+.1, Z(a), .03, 'grey'); A_.beam((x, F0+.22, Z(a)-.8), (x, F0+.22, Z(a)+.8), .14, .12, 'dark'); A_.cyl(.16, .5, x, F0+.18, Z(a)-.9, 'x', 14, .02, 'dark')


def directors(out):
    A_ = P('Directors'); A_.crease = 28; out.append(A_)
    def post(x, y0, y1, z, r, ax): A_.lathe([(r+.1, y0), (r+.1, y0+.1), (r, y0+.14), (r, y1-.2), (r+.15, y1-.02), (0, y1-.02)], x, 0, z, 'y', 36, 'grey'); A_.rungs(x+(ax*r if ax else 0), y0+.3, y1, z-(0 if ax else r), 'x+' if ax > 0 else 'x-' if ax < 0 else 'z-', .4, .32, .1)
    for x, z, y0, y1, sg in ((16.3, 51.8, GAL, 11.5, 1), (-16.7, 38.2, GAL, 12.5, -1), (-16.6, -25.4, GAL, 11.7, -1)):                      # her three high-angle directors on her sides: each on its trunk, a round gallery at its foot, a cone back to her plating
        strip(A_, sg, GAL, [(13.8, z-2.0)]+arc(abs(x), z, 2.1, -1.9, 1.9)+[(13.8, z+2.0)], hull_x(sg), 2.4, screen=False, skip=1); A_.lathe([(.4, GAL-4.2), (1.1, GAL-2.6), (1.7, GAL-.12)], x-sg*.3, 0, z, 'y', 32, 'grey'); post(x, GAL, y1, z, 1.25, -sg); hacs4(A_, x, y1, z, 0 if z > 0 else pi)
    for x, z, y0, y1, r, yw in ((-14.5, 54.2, F0, F0+1.7, .72, 0), (-14.6, 43.2, F0, F0+2.9, .78, 0), (15.0, 36.9, GAL, F0-.7, .7, .8), (15.0, 29.6, GAL, F0-.7, .7, .8)): post(x, y0, y1, z, r, 0); pomdir(A_, x, y1, z, yw)
    x, y, z, _ = LAMPS[0]; A_.lathe([(.8, F0), (.8, F0+.08), (.55, F0+.16), (.5, y-.12), (.72, y-.02), (0, y-.02)], x, 0, z, 'y', 28, 'grey')
    # her deck's great mobile crane stowed before her island with its jib laid forward; two tractors and a fire truck by it
    with A_.at(T(-13.1, F0, 34.6) @ RY(.16)):
        A_.box(2.0, .5, 3.6, 0, .82, -.3, .05, 'grey'); [A_.cyl(.42, .32, q*.92, .42, e, 'x', 24, .06, 'dark') for q in (1, -1) for e in (-1.6, .9)]; [A_.cyl(.2, .34, q*.92, .42, e, 'x', 14, .02, 'grey') for q in (1, -1) for e in (-1.6, .9)]
        A_.cyl(.8, .16, 0, 1.15, -.5, 'y', 30, .02, 'grey'); A_.box(1.5, 1.15, 1.5, 0, 1.8, -1.2, .06, 'grey'); A_.side([(-.3, 1.25), (.75, 1.25), (.75, 1.9), (.4, 2.5), (-.3, 2.5)], .8, .42, mat='grey'); A_.box(.6, .5, .03, .42, 2.1, .6, .01, 'glass', RX(-.5)); A_.cyl(.3, .9, -.3, 1.6, .1, 'x', 18, .02, 'dark')
        a, b = Vector((0, 1.45, .4)), Vector((0, 4.4, 7.4)); u = (b-a); n = 11; W = lambda t: .36 if .1 < t < .9 else .2; up = Vector((0, 7.0, -2.95)).normalized()
        P_ = lambda t, i, j: tuple(a+u*t+Vector((i*W(t), 0, 0))+up*(j*W(t)))
        for i in (1, -1):
            for j in (1, -1): A_.tube([P_(k/n, i, j) for k in range(n+1)], .035, 5, 'grey')
        for k in range(n):
            for i in (1, -1): A_.rod(P_(k/n, i, 1 if k % 2 else -1), P_((k+1)/n, i, -1 if k % 2 else 1), .02, 4, 'grey'); A_.rod(P_(k/n, 1 if k % 2 else -1, i), P_((k+1)/n, -1 if k % 2 else 1, i), .02, 4, 'grey')
        A_.cyl(.24, .3, 0, b.y, b.z+.1, 'x', 20, .02, 'dark'); [A_.rod((q*.3, 2.5, -1.7), (q*.12, b.y+.1, b.z), .018, 4, 'rail') for q in (1, -1)]; A_.rod((0, b.y-.2, b.z+.2), (0, 1.3, b.z+.2), .016, 4, 'rail'); A_.lathe([(.1, -.2), (.16, 0), (.1, .2)], 0, 1.3, b.z+.2, 'y', 12, 'dark')
    for x, z, yaw in ((-15.6, 33.6, .1), (-10.4, 36.2, .3)):
        with A_.at(T(x, F0, z) @ RY(yaw)):
            A_.box(1.05, .42, 2.0, 0, .62, 0, .07, 'grey'); A_.box(.9, .3, .85, 0, .95, .5, .09, 'grey'); A_.box(.5, .08, .4, 0, .9, -.35, .02, 'canvas'); A_.box(.5, .4, .07, 0, 1.12, -.6, .02, 'canvas'); A_.rod((0, .9, .1), (0, 1.2, -.08), .025, 6, 'dark'); A_.ring(.17, .018, 0, 1.22, -.1, 'z', 16, 5, 'dark')
            for q in (1, -1): A_.cyl(.4, .24, q*.62, .4, -.6, 'x', 22, .05, 'dark'); A_.cyl(.28, .2, q*.58, .28, .68, 'x', 20, .04, 'dark')


# ---- her island ----------------------------------------------------------------------------------------------------------------------------------------
IW = 3.03
def tail_(w, z0, z1, n=12): return [(w*math.sin(t), lerp(z0, z1, 1-math.cos(t))) for t in [pi/2*i/n for i in range(n+1)]]
def nose_(w, z0, z1, n=10): return [(w*math.cos(t), lerp(z0, z1, math.sin(t))) for t in [pi/2*i/n for i in range(n+1)]]
AFT_ = tail_(IW, -8.6, -5.6)[1:]
BR1, BR2, BR3, TOP = 17.0, 19.45, 21.85, 22.8                                                    # her bridge's three floors; the roof of the house abaft it


def island(out):
    A_ = P('Island'); A_.crease = 28; out.append(A_)
    o0 = IB(AFT_+nose_(IW, 27.3, 31.1)); A_.prism(o0, F0-.05, BR1-.05, 'grey', bottom=False, top=False); footband(A_, o0, F0, .22)
    o1 = IB(AFT_+[(IW, 26.4)]); A_.prism(o1, BR1-.06, G3-.06, 'grey', bottom=False, top=False); q = IB(AFT_+[(IW, 14.6)]); deck_plate(A_, q, G3, .1)
    o2 = IB([(IW, 14.6), (IW, 26.4)]); A_.prism(o2, G3-.08, TOP-.08, 'grey', bottom=False, top=False); deck_plate(A_, o2, TOP, .1); footband(A_, IB([(IW, 14.6), (IW, 22.5)]), G3, .16)
    for h in (F0+2.25, BR1): A_.tube([(x, h, z) for x, z in o0], .035, 5, 'grey', closed=True)
    A_.tube([(x, G3-.9, z) for x, z in o1], .03, 5, 'grey', closed=True); A_.tube([(x, TOP-1.0, z) for x, z in o2], .03, 5, 'grey', closed=True)
    r = random.Random(41)
    def wall_(sg, h, plan):
        x = XI+sg*IW; X = X_(sg)
        for z, k in plan:
            if k == 'd': A_.door(x, h+.12, z, X, .74, 1.7); A_.box(.35, .05, .9, x+sg*.17, h+1.98, z, .01, 'grey')
            elif k == 'g': grille(A_, x, h+1.5, z, sg*pi/2, 1.0, .8)
            elif k == 'w': A_.box(.05, .7, .95, x, h+1.55, z, .03, 'grey'); A_.cube(.03, .52, .78, x+sg*.02, h+1.55, z, 'glass')
            elif k == 'b': A_.box(.3, 1.1, .8, x+sg*.14, h+.9, z, .04, 'grey'); A_.box(.02, .9, .6, x+sg*.295, h+.9, z, .01, 'grey')
            elif k == 'h': hosereel(A_, x+sg*.3, h, z, sg*pi/2, .42, .6)
            else: scuttle_lid(A_, x, h+1.5, z, sg*pi/2)
            if r.random() < .5: (jbox if r.random() < .6 else valve)(A_, x, h+1.15, z+.95, sg*pi/2)
    wall_(1, F0, ((25.6, 'd'), (23.4, 's'), (21.2, 'w'), (18.6, 'g'), (16.0, 'd'), (13.4, 'b'), (11.0, 's'), (8.6, 's'), (6.0, 'd'), (3.2, 'g'), (.6, 's'), (-2.0, 'h'), (-4.4, 'd')))
    wall_(1, F0+2.25, ((25.2, 's'), (22.6, 's'), (20.0, 's'), (17.4, 'g'), (14.6, 's'), (12.0, 's'), (9.4, 's'), (6.8, 'g'), (4.2, 's'), (1.6, 's'), (-1.0, 's'), (-3.6, 's')))
    wall_(1, F0+4.45, ((24.4, 's'), (21.6, 's'), (18.8, 's'), (15.0, 's'), (11.6, 's'), (8.2, 's'), (4.8, 's'), (1.4, 's'), (-2.2, 's')))
    wall_(1, G3+.6, ((24.8, 's'), (22.4, 'g'), (20.0, 's'), (17.4, 'd')))
    wall_(-1, G0, ((26.4, 'd'), (23.6, 'b'), (21.0, 's'), (18.4, 'd'), (16.0, 'b'), (13.4, 's'), (10.8, 'd'), (8.0, 'b'), (5.4, 's'), (2.8, 'd'), (0, 's'), (-3.6, 's'))); wall_(-1, G1, ((24.4, 'd'), (21.8, 's'), (19.0, 'b'), (16.2, 's'), (13.6, 'd'), (10.8, 'b'), (8.0, 's'), (5.2, 'd'), (2.2, 'b'), (-1.4, 's'), (-3.4, 'd')))
    wall_(-1, G2, ((22.8, 'd'), (20.0, 's'), (16.6, 'b'), (13.6, 'd'), (10.4, 's'), (7.6, 'b'), (4.4, 'd'), (1.2, 's'))); wall_(-1, G3, ((23.6, 's'), (21.2, 'g'), (18.2, 'd'), (15.6, 's')))
    # pipes and cable runs along her wall over the flight deck, a rubbing strake, her name's board, floats and the ladder up her after end
    x = XI+IW; [A_.tube([(x+.06+.03*k, F0+2.05-.12*k, 26.6), (x+.06+.03*k, F0+2.05-.12*k, -5.2)], .03, 5, 'grey') for k in range(3)]
    for z in run_(-4.6, 26.4, 3.1): A_.beam((x+.02, F0+.3, z+1.3), (x+.02, BR1-.2, z+1.3), .06, .03, 'grey')
    [raft_wall(A_, T(x+.05, G2-.2, z) @ RY(pi/2), 1.25, 2.3, False) for z in (-1.0, 6.5)]; A_.rungs(XI, F0+.3, G3+.9, -8.6, 'z-', .42, .33, .16)
    n = nose_(IW, 27.3, 31.1)
    for h in (F0+1.55, F0+3.55):
        for k in (1, 3, 5, 7, 9):
            for sg in (1, -1): p_, q_ = n[k], n[k+1]; scuttle_lid(A_, XI+sg*(p_[0]+q_[0])/2, h, (p_[1]+q_[1])/2, sg*(pi/2-math.atan2(p_[0]-q_[0], q_[1]-p_[1]))) if not (k == 3 and h < 15) else None
    # the deck over her casing, before her funnel and abaft it: rails, her lattice's foot, lockers, mushroom vents; screens for her two singles
    e = AFT_+[(IW, -1.2)]; [lines_on(A_, I([(sg*w, z) for w, z in e]), G3, h=1.05, every=1.3) for sg in (1, -1)]
    o = side([(IW-.05, -1.3)]+rnd([(4.4, -.9), (4.4, 5.0)], .8)+[(IW-.05, 5.4)], 1); o = I(o); deck_plate(A_, o, G3, .1); shield(A_, o, G3-.1, G3+1.0, every=1.1); [A_.front([(x-.05, G3-.1), (x+1.25, G3-.1), (x+1.25, G3-.3), (x-.05, G3-1.3)], .05, z, mat='grey') for z in (-.8, 1.2, 3.2, 4.8)]
    for w, z, k in ((-1.9, -5.4, 0), (1.9, -5.4, 0), (-2.2, 2.6, 1), (.4, 3.0, 1), (-2.2, .9, 0)): ready_box(A_, XI+w, G3, z, 1.0, .8, .5, 0) if k == 0 else mushroom(A_, XI+w, G3, z, .28, .7)
    A_.lathe([(1.3, G3), (1.3, G3+.1), (1.1, G3+.16), (1.1, G3+.6), (1.3, G3+.72), (0, G3+.72)], XI, 0, -2.6, 'y', 36, 'grey'); hacs4(A_, XI, G3+.72, -2.6, pi)
    A_.lathe([(.95, G3), (.95, G3+.08), (.84, G3+.12), (.84, G3+2.0), (.98, G3+2.1), (0, G3+2.1)], XI, 0, -7.1, 'y', 32, 'grey'); pomdir(A_, XI, G3+2.1, -7.1, pi)
    # the drum abaft it that her fifth sextuple stands on: its flare, its screen, the ladder, floats on its side
    x, v, z = SIX[4][:3]; A_.lathe([(2.05, F0-.02), (2.05, v-1.25), (2.95, v-.25), (2.95, v), (0, v)], x, 0, z, 'y', 48, 'grey'); A_.lathe([(2.1, F0), (2.1, F0+.2), (2.05, F0+.22)], x, 0, z, 'y', 48, 'dark'); shield(A_, ring_of(x, z, 2.95, 0, 2*pi, 40)[:-1], v-.1, v+1.0, True, every=1.2)
    for t in (.4, -.5, 3.0, 3.8): A_.push(T(x, 0, z) @ RY(t)); A_.port(0, F0+1.4, 2.05, 'z+', .16); A_.pop()
    A_.rungs(x+2.05, F0+.2, v+.9, z, 'x+', .42, .33, .2)
    lines_on(A_, [(-(E(-1, a)-.4)*FT, Z(a)) for a in (244, 250)], F0, h=1.05, every=1.6)


def outboard(out):
    """The four galleries hung outboard of her island, one over another, with her light guns in them; her floats down her side."""
    G = P('Island_Galleries'); G.crease = 30; out.append(G); xi = abs(XI)+IW-.02
    LV_ = [(G0, rnd([(xi, -2.4), (17.7, -2.4), (18.95, -1.1), (18.95, 27.2), (17.7, 28.5), (xi, 28.5)], .9), 1.6),
           (G1, rnd([(xi, -5.2), (17.9, -5.2), (19.25, -4.0), (19.25, -1.5), (18.65, -.4), (18.65, 23.0), (19.45, 24.2), (19.45, 28.0), (18.2, 29.3), (xi, 29.3)], .9), 1.0),
           (G2, rnd([(xi, -.9), (17.3, -.9), (19.2, .5), (19.2, 8.0), (18.4, 9.1), (18.4, 18.9), (19.2, 20.0), (19.2, 23.3), (18.0, 24.8), (xi, 24.8)], .9), 1.0),
           (G3, rnd([(xi, 8.3), (18.1, 8.3), (19.95, 9.9), (19.95, 17.9), (18.1, 19.5), (xi, 19.5)], 1.5, 8), 1.0)]
    def X(o, z): return max((lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(o, o[1:]) if a[1] <= z <= b[1] and b[1] > a[1]), default=xi)
    for i, (y, o, drop) in enumerate(LV_):
        q = side(o, -1); deck_plate(G, q, y, .12); shield(G, q[1:-1], y-.12, y+1.0, every=1.1); G.tube([(x-.02 if x < 0 else x, y+.45, z) for x, z in q[1:-1]], .02, 4, 'grey')
        for z in run_(o[0][1]+.4, o[-1][1]-.4, 1.62):                                                     # brackets under each; posts up to the next where they stand over one another
            x = X(o, z); w = hull_x(-1)(z, y-drop) if i == 0 else xi; G.front([(-(w-.1), y-.1), (-(x-.1), y-.1), (-(x-.1), y-.34), (-(w-.1), y-drop+.05)], .05, z, mat='grey')
            if i:
                l, lo = LV_[i-1][0], LV_[i-1][1]
                if lo[0][1]+.3 < z < lo[-1][1]-.3 and not any(abs(z-t) < 1.05 and abs(v-l) < .2 for t, v in GAP): e = min(x, X(lo, z))-.22; G.tube([(-e, l, z+.8), (-e, y-.1, z+.8)], .05, 8, 'grey') if o[0][1] < z+.8 < o[-1][1] else None
    # ready-use lockers against the wall behind each gun, buckets, ladders from floor to floor
    for v, zs in ((G0, (24.8, 20.0, 15.0, 9.6, 4.2, -1.0)), (G1, (27.6, 17.8, 12.4, 6.6, .6, -4.4)), (G2, (24.0, 18.3, 12.0, 8.9, 2.9)), (G3, (18.9, 12.2, 9.1))): [ready_box(G, -(xi+.42), v, z, 1.05, .9, .5, pi/2) for z in zs]
    for v0, v1, z in ((G0, G1, 23.0), (G1, G2, 9.6), (G2, G3, 19.9), (G0, G1, 1.6)): G.stairs((-16.3, v0, z), (-16.3, v1, z-1.5), .55) if v1 != G3 else G.rungs(-(xi+.02), v0+.2, v1+.9, z, 'x-', .42, .33, .14)
    # two rows of her floats down her side under them
    for i in range(16):
        z = -1.0+1.74*i
        for h in (52.6, 63.6):
            if h > 60 and not 2 <= i <= 13: continue
            p_, q_, r_ = (Vector((S if h_ < UG else B_)(-1, A(z_), h_)) for z_, h_ in ((z, h), (z+.5, h), (z, h+2))); nr = (q_-p_).cross(r_-p_).normalized(); nr = nr if nr.x < 0 else -nr
            raft_wall(G, T(*(p_+nr*.05)) @ RY(math.atan2(nr.x, nr.z)) @ RX(-math.asin(nr.y)), 1.22, 2.35, True)


GAP = [(z, y) for _, y, z, _ in ONE+OER]


# ---- her bridge: two glazed floors round the fore end of her island, an open one over them ----------------------------------------------------------------------
def bridge(out):
    B = P('Bridge'); B.crease = 26; out.append(B)
    h1 = [(4.0, 25.6)]+nose_(4.0, 28.2, 32.5, 12); h2 = [(3.45, 23.2)]+nose_(3.45, 27.8, 31.6, 12); h3 = [(4.05, 22.7)]+nose_(4.05, 28.0, 32.2, 12)
    p1, p2, p3 = IB(h1), IB(h2), IB(h3); n1 = len(p1); n2 = len(p2)
    # the corbel under it, swept out from her casing's round front
    a = I(nose_(IW, 27.3, 31.1, 12)); b = I(nose_(4.0, 28.2, 32.5, 12)); a = a+[(2*XI-x, z) for x, z in a[-2::-1]]; b = b+[(2*XI-x, z) for x, z in b[-2::-1]]
    V = [(x, BR1-1.0, z) for x, z in a]+[(lerp(x, u, .55), BR1-.4, lerp(z, w, .55)) for (x, z), (u, w) in zip(a, b)]+[(x, BR1-.1, z) for x, z in b]; m = len(a); B.add(V, [(k*m+i, k*m+i+1, (k+1)*m+i+1, (k+1)*m+i)[::-1] for k in range(2) for i in range(m-1)], 'grey')
    deck_plate(B, p1, BR1, .14); glazed(B, p1, BR1, BR2, (0, n1-2), BR1+1.15, .78, 51, .82)
    deck_plate(B, I([(w, z) for w, z in [(4.35, 23.2), (4.35, 28.2)]+nose_(4.35, 28.2, 32.9, 12)]+[(-w, z) for w, z in ([(4.35, 23.2), (4.35, 28.2)]+nose_(4.35, 28.2, 32.9, 12))[::-1]]), BR2, .12); w_ = I([(w, z) for w, z in [(4.3, 23.4)]+nose_(4.3, 28.2, 32.85, 12)]); q = w_+[(2*XI-x, z) for x, z in w_[-2::-1]]
    lines_on(B, q, BR2, h=1.0, every=1.1)
    glazed(B, p2, BR2, BR3, (0, n2-2), BR2+1.1, .8, 53, .8)
    deck_plate(B, p3, BR3, .12); q = I(h3); q = q+[(2*XI-x, z) for x, z in q[-2::-1]]; shield(B, q, BR3-.12, BR3+1.2, every=1.0); windscreen(B, q[3:-3], BR3+1.2, .2, .3, .8)
    for sg in (1, -1):
        for z in (24.4, 26.6, 28.6): B.front([(XI+sg*3.45, BR3-.1), (XI+sg*3.98, BR3-.1), (XI+sg*3.45, BR3-.7)], .05, z, mat='grey')
        B.door(XI+sg*4.0, BR1+.12, 26.3, X_(sg), .7, 1.7) if False else None; pelorus(B, XI+sg*2.6, BR3, 29.0); target_post(B, XI+sg*3.2, BR3, 27.4, sg*.9); lookout(B, XI+sg*3.1, BR3, 25.6, sg*1.4); lamp18(B, XI+sg*3.35, BR3, 23.8, sg*1.5); voicepipes(B, XI+sg*1.1, BR3, 31.0, sg*.2, 4, 1.1)
        lookout(B, XI+sg*1.9, BR3, 30.3, sg*.5); signal12(B, XI+sg*3.75, BR2, 24.6, sg*1.6, 1.2); B.box(.5, .6, .4, XI+sg*4.2, BR1-1.2, 27.0, .04, 'grey') if False else None
        # her big signal lamps in sponsons at the foot of her bridge
        x = XI+sg*4.0; B.lathe([(.3, BR1-2.3), (.75, BR1-1.75), (.8, BR1-1.7), (0, BR1-1.7)], x-sg*.25, 0, 25.0, 'y', 28, 'grey'); signal12(B, x-sg*.15, BR1-1.7, 25.0, sg*1.7, 1.1)
    B.prism(I([(.75, 28.5), (.75, 30.0), (-.75, 30.0), (-.75, 28.5)]), BR3, BR3+.14, 'wood'); B.lathe([(.24, .14), (.24, .2), (.16, .28), (.14, 1.05), (.22, 1.1), (.24, 1.3), (.1, 1.45), (0, 1.46)], XI, BR3, 29.3, 'y', 22, 'brass'); B.box(1.2, .95, .55, XI, BR3+.48, 31.45, .04, 'grey'); B.box(1.26, .05, .8, XI, BR3+1.0, 31.35, .02, 'canvas')
    B.box(3.4, 1.0, 1.7, XI, BR3+.5, 24.0, .04, 'grey') if False else None; flagbag(B, XI+1.9, TOP, 16.0, 1.4); flagbag(B, XI-1.9, TOP, 16.0, 1.4)
    e = I([(IW-.05, 22.5), (IW-.05, 14.7)]); lines_on(B, e, TOP, h=1.05, every=1.2); lines_on(B, [(2*XI-x, z) for x, z in e], TOP, h=1.05, every=1.2); lines_on(B, I([(IW-.05, 14.7), (-IW+.05, 14.7)]), TOP, h=1.05, every=1.2)
    for w, z in ((2.0, 20.6), (-2.0, 20.6)): ready_box(B, XI+w, TOP, z, .9, .8, .45, 0)
    # the surface set's dish on its pedestal at the after end of her open bridge
    y, z = TOP, 22.0-.4; B.lathe([(.8, y), (.8, y+.1), (.5, y+.22), (.42, y+1.2), (.6, y+1.3), (.6, y+1.5), (0, y+1.5)], XI, 0, z, 'y', 28, 'grey'); [B.beam((XI+q*.55, y+1.4, z), (XI+q*.95, y+2.6, z), .1, .22, 'grey') for q in (1, -1)]
    with B.at(T(XI, y+2.65, z+.1) @ RX(-.06)):
        k = 9
        for i in range(k+1): r = 1.32*i/k; B.ring(max(.04, r), .016 if i < k else .035, 0, 0, .3*(r/1.32)**2, 'z', 40, 5, 'grey')
        for i in range(16): t = 2*pi*i/16; B.tube([(r*math.cos(t), r*math.sin(t), .3*(r/1.32)**2-.02) for r in (0, .44, .88, 1.32)], .022, 5, 'grey')
        B.lathe([(0, 0), (.44, .034), (.88, .134), (1.31, .296), (1.31, .29), (.88, .124), (0, -.012)], ax='z', seg=40, mat='grey'); [B.rod((1.0*math.cos(t), 1.0*math.sin(t), .18), (0, 0, .95), .018, 5, 'grey') for t in (.8, 2.35, 3.95, 5.5)]; B.box(.2, .3, .16, 0, 0, .95, .02, 'dark'); B.cyl(.95, .02, 0, 0, 0, 'x', 6, .001, 'grey') if False else None


def funnel(out):
    F = P('Funnel'); F.crease = 32; out.append(F); w, z1, z0, y1 = 2.15, 15.0, 4.9, 26.6
    half = [(w*math.cos(t), lerp(z1-2.2, z1, math.sin(t))) for t in [pi/2*i/12 for i in range(13)]][::-1]+[(w, z) for z in (11.4, 10.2)]+[(w*(1-((10.2-z)/(10.2-z0))**2.2), z) for z in [lerp(10.2, z0, i/10) for i in range(1, 11)]]
    o = IB(half[::-1]); n = len(o); cx, cz = XI, 10.2
    def O(d, y): return [(cx+(x-cx)*(1+d/w), y, cz+(z-cz)*(1+d/5.0)) for x, z in o]
    F.loft([O(0, G3-.02), O(0, y1-.7), O(.02, y1-.6), O(.34, y1-.3), O(.34, y1-.18), O(.04, y1), O(-.08, y1+.06), O(-.1, y1-.9), O(-.1, y1-3)], 'grey', caps=False); c = O(-.09, y1-2.6); F.add(c, [tuple(range(n))[::-1]], 'black'); F.add(c, [tuple(range(n))], 'black')
    F.loft([O(.1, G3-.03), O(.1, G3+.4), O(0, G3+.46)], 'dark', caps=False); [F.tube(O(.02, y), 1, mat='grey', closed=True, sq=(.12, .05)) for y in (G3+1.6, G3+3.9, y1-1.2)]; F.tube(O(.34, y1-.24), .035, 6, 'dark', closed=True)
    F.tube(O(.24, y1-1.5), .018, 5, 'rail', closed=True); [F.rod(O(0, y1-1.5)[i], O(.24, y1-1.5)[i], .014, 4, 'rail') for i in range(0, n, 3)]
    for i in range(1, n, 3): F.beam(O(.01, G3+.4)[i], O(.01, y1-.7)[i], .06, .025, 'grey')
    wz = lambda z: next((lerp(p_[0], q_[0], (p_[1]-z)/(p_[1]-q_[1])) for p_, q_ in zip(half, half[1:]) if q_[1] <= z <= p_[1] and p_[1] > q_[1]), .3)
    for z in (14.0, 12.4, 10.8, 9.2, 7.6, 6.2): F.tube([(XI+wz(z)*.96*math.cos(t), y1+.02+.55*math.sin(t), z) for t in [pi*j/12 for j in range(13)]], .03, 5, 'dark')
    F.tube([(XI, y1+.56, z) for z in (14.2, 11, 8, 6)], .03, 5, 'dark'); [F.tube([(XI+q*wz(z)*.6, y1+.46, z) for z in (13.6, 10.8, 7.8)], .025, 5, 'dark') for q in (1, -1)]
    for s in (1, -1):
        F.rungs(XI+s*w, G3+.5, y1-.6, 11.0, X_(s), .4, .33, .1); F.tube([(XI+s*.75, TOP, z1+.42), (XI+s*.75, y1+.2, z1+.42), (XI+s*.75, y1+1.0, z1+.2)], .11, 12, 'grey'); F.tube([(XI+s*1.35, G3, z0+1.6), (XI+s*1.35, y1-.8, z0+1.7)], .07, 10, 'grey')
        siren_(F, XI+s*1.5, y1-2.2, z1-.3) if False else F.lathe([(.06, 0), (.08, .26), (.2, .68), (.22, .72), (.17, .72), (.04, .26)], XI+s*.35, y1-1.6, z1+.05, 'z', 16, 'brass')
    # the walk round it, and the round sponson at its fore corner that one of her great lamps stands in
    lines_on(F, I([(-IW+.05, 14.5), (-IW+.05, 6.4)]), G3+1.75, h=1.0, every=1.2) if False else None; x, y, z, _ = LAMPS[1]
    F.lathe([(.3, y-1.5), (.95, y-.5), (1.25, y-.1), (1.25, y), (0, y)], x, 0, z, 'y', 36, 'grey'); q = ring_of(x, z, 1.25, .75*pi-.35, 1.25*pi+.9, 22); shield(F, q, y-.1, y+.95, every=1.0); F.beam((XI-1.9, y-.12, z), (x+1.0, y-.12, z), .9, .1, 'grey'); F.beam((XI-1.9, y-1.4, z), (x+.6, y-.3, z), .1, .12, 'grey')


# ---- her masts ---------------------------------------------------------------------------------------------------------------------------------------------
MZ = 19.6
def mast(out):
    M_ = P('Mast'); M_.crease = 28; out.append(M_); z = MZ; M_.tube([(XI, TOP-.02, z), (XI, 34.6, z)], .34, 24, 'grey'); M_.lathe([(.66, 0), (.66, .1), (.42, .22), (0, .22)], XI, TOP, z, 'y', 26, 'grey')
    lg = lambda s, y: (XI+s*lerp(2.1, .2, (y-TOP)/9.4), y, lerp(15.3, z-.5, (y-TOP)/9.4))
    for s in (1, -1): M_.tube([lg(s, TOP), lg(s, 32.2)], .24, 18, 'grey'); M_.lathe([(.5, 0), (.5, .1), (.32, .18), (0, .18)], lg(s, TOP)[0], TOP, 15.3, 'y', 20, 'grey'); [M_.tube([lg(s, y), (XI, y, z)], .05, 7, 'grey') for y in (25.6, 28.8)]
    for y in (25.6, 28.8): M_.tube([lg(1, y), lg(-1, y)], .05, 7, 'grey')
    M_.beam((XI, 25.6, z), lg(1, 28.8), .05, .05, 'grey'); M_.beam((XI, 25.6, z), lg(-1, 28.8), .05, .05, 'grey')
    def stage(y, hz, dz):
        o = [(XI+x, z_) for x, z_ in both([(.7, z-dz), (hz, z-dz*.5), (hz, z+dz*.5), (.7, z+dz)])]; deck_plate(M_, o, y, .08); lines_on(M_, o+o[:1], y, h=1.0, every=1.0); [M_.beam((XI, y-.9, z), (XI+a_*hz*.9, y-.05, z+b_*dz*.5), .05, .05, 'grey') for a_ in (1, -1) for b_ in (1, -1)]
    stage(30.0, 1.5, 1.7); ladder(M_, lambda v: (XI, z), TOP+.6, 33.6, .34, -1)
    for q, h in ((1.0, 1.0), (-1.0, 1.0)): M_.lathe([(.16, 0), (.16, .5), (.3, .6), (.3, .95), (0, 1.05)], XI+q, 30.0, z+.7, 'y', 16, 'grey')
    yard = lambda y, hy, r, zz=.45: (M_.tube([(XI-hy, y, z+zz), (XI, y, z+zz), (XI+hy, y, z+zz)], r, 9, 'grey'), [M_.cube(.05, .16, .07, XI+s*hy*k, y-.12, z+zz, 'dark') for s in (1, -1) for k in (.4, .6, .8, .97)], M_.beam((XI, y, z), (XI, y, z+zz), .16, .16, 'grey'))
    yard(31.9, 4.6, .085); yard(28.2, 2.6, .06); [M_.lathe([(.07, 0), (.07, .5), (0, .55)], XI+s*4.4, 31.95, z+.45, 'y', 10, 'dark') for s in (1, -1)]; [M_.rod((XI+s*3.6, 31.9, z+.45), (XI+s*3.6, 33.1, z+.45), .03, 6, 'dark') for s in (1, -1)]
    # the drum of her homing beacon, slatted round, on the head of her tripod; over it her topmast with its crosstrees and her air warning set
    y0 = 34.6; M_.lathe([(.4, -.5), (1.35, -.02), (1.35, .1), (0, .1)], XI, y0, z, 'y', 36, 'grey'); [M_.beam((XI+1.28*math.cos(t), y0, z+1.28*math.sin(t)), (XI+1.28*math.cos(t), y0+2.5, z+1.28*math.sin(t)), .1, .03, 'grey') for t in [2*pi*i/20 for i in range(20)]]
    M_.lathe([(1.2, .1), (1.2, 2.5)], XI, y0, z, 'y', 36, 'grey'); [M_.ring(1.3, .03, XI, y0+h, z, 'y', 36, 5, 'grey') for h in (.1, .85, 1.7, 2.45)]; M_.lathe([(1.36, 2.5), (1.36, 2.6), (.3, 2.85), (0, 2.85)], XI, y0, z, 'y', 36, 'grey')
    M_.tube([(XI, y0+2.6, z), (XI, y0+8.6, z)], .13, 14, 'grey'); y = y0+4.7; [M_.tube([(XI-h, v, z+.16), (XI+h, v, z+.16)], .045, 8, 'grey') for v, h in ((y, 2.5), (y+1.5, 1.5))]; M_.tube([(XI, y, z-1.3), (XI, y, z+1.3)], .04, 8, 'grey')
    for s in (1, -1): [M_.rod((XI+s*x, y, z+.16), (XI+s*x, y+h, z+.16), .025, 6, 'dark') for x, h in ((2.4, 1.3), (1.6, .8))]; M_.rod((XI+s*2.4, y, z+.16), (XI, y+1.5, z), .014, 4, 'rail'); M_.lathe([(.1, 0), (.12, .14), (0, .22)], XI+s*1.4, y+1.52, z+.16, 'y', 10, 'glass')
    M_.push(T(XI, 0, 0)); aerial279(M_, y0+8.7, z); M_.pop()
    # her after mast on the roof of her island: a pole on two struts with its own crosstrees and aerials
    N = P('After_Mast'); N.crease = 28; out.append(N); z = -4.9; N.tube([(XI, G3-.02, z), (XI, 33.4, z)], .17, 16, 'grey'); N.lathe([(.4, 0), (.4, .08), (.24, .16), (0, .16)], XI, G3, z, 'y', 20, 'grey')
    for s in (1, -1): N.tube([(XI+s*1.9, G3, z+1.0), (XI+s*.12, 27.4, z+.1)], .11, 12, 'grey'); N.lathe([(.26, 0), (.26, .07), (0, .1)], XI+s*1.9, G3, z+1.0, 'y', 14, 'grey'); N.tube([(XI+s*1.0, 23.5, z+.55), (XI, 23.5, z)], .035, 6, 'grey')
    o = [(XI+x, z_) for x, z_ in both([(.5, z-.9), (1.0, z-.4), (1.0, z+.5), (.5, z+1.0)])]; deck_plate(N, o, 27.5, .07); lines_on(N, o+o[:1], 27.5, h=.95, every=.9); ladder(N, lambda v: (XI, z), G3+.5, 32.0, .19, -1)
    for v, h in ((29.3, 2.4), (31.4, 1.5)): N.tube([(XI-h, v, z+.2), (XI+h, v, z+.2)], .045, 8, 'grey'); [N.rod((XI+s*h*k, v-.6, z+.2), (XI+s*h*k, v+.7, z+.2), .024, 6, 'dark') for s in (1, -1) for k in (.6, .96)]
    N.lathe([(.34, 28.0), (.4, 28.1), (.4, 28.6), (.34, 28.7), (0, 28.7)], XI, 0, z+.0, 'y', 20, 'grey'); N.box(.9, .7, .1, XI, 33.8, z, .02, 'dark'); [N.rod((XI-.4, 33.5+.15*k, z+.08), (XI+.4, 33.5+.15*k, z+.08), .015, 4, 'grey') for k in range(5)]


WM = {1: (12.6, -32.4, -63.8, 66.6), -1: (-31.0, -63.8, 66.6)}
def masts(out):
    """Her wireless masts, lattice, hinged to be laid flat outboard for flying; they stand."""
    M_ = P('Wireless_Masts'); out.append(M_)
    for sg in (1, -1):
        for z in WM[sg]:
            a = A(z); w = hull_x(sg)(z, GAL-.1); x = sg*(max(w, E(sg, a)*FT)+.95); y0 = GAL-.4; H = 15.8; n = 15; W = lambda t: lerp(.42, .09, t)
            for q in (1, -1): M_.beam((sg*(w-.1), y0-.1, z+q*.34), (x+sg*.3, y0-.1, z+q*.34), .12, .16, 'grey'); M_.beam((sg*(w-.1), y0-1.5, z+q*.34), (x, y0-.2, z+q*.34), .08, .08, 'grey')
            c = lambda t, i, j: (x+i*W(t), y0+H*t, z+j*W(t))
            for i, j in ((1, 1), (1, -1), (-1, -1), (-1, 1)): M_.beam(c(0, i, j), c(1, i, j), .06, .06, 'grey')
            for k in range(n):
                t0, t1 = k/n, (k+1)/n
                for (i, j), (p_, q_) in (((1, 1), (1, -1)), ((1, -1), (-1, -1)), ((-1, -1), (-1, 1)), ((-1, 1), (1, 1))): M_.rod(c(t0, i, j), c(t1, p_, q_), .018, 3, 'grey')
            M_.tube([(x, y0+H-.6, z), (x, y0+H+4.2, z)], .05, 7, 'grey'); M_.box(.5, .12, .5, x, y0+H-.5, z, .02, 'grey')
    # her ensign staff, off her middle line at the after end of her deck
    x = 5.6; y = Y(DH(724)); z = Z(724); M_.tube([(x, y, z), (x, y+6.0, z-.7)], .055, 8, 'grey'); [M_.rod((x+s*.5, y, z+.5), (x, y+2.4, z-.25), .028, 5, 'grey') for s in (1, -1)]; M_.lathe([(.08, 0), (.11, .06), (0, .14)], x, y+6.0, z-.7, 'y', 12, 'grey')


def rigging(out):
    W = P('Rigging'); out.append(W); z = MZ; y1 = 31.9
    def w(a, b, r=.013, sag=0.0, n=8):
        p = [tuple(lerp(a[k], b[k], i/n)-(sag*4*(i/n)*(1-i/n) if k == 1 else 0) for k in range(3)) for i in range(n+1)]; [W.rod(p[i], p[i+1], r, 3, 'rail') for i in range(n)]
    for s in (1, -1):
        for k, a in ((4.3, 16.3), (3.7, 16.0), (3.1, 15.7)): w((XI+s*k, y1, z+.45), (XI+s*2.1, TOP+1.0, a), .009, n=2)
        w((XI+s*.2, 34.0, z), (XI+s*2.9, TOP, 22.3), n=3); w((XI+s*.1, 42.4, z), (XI+s*2.5, 39.3, z+.16), n=2); w((XI+s*.1, 33.0, -4.9), (XI+s*2.6, G3, -.9), n=3)
    w((XI, 37.6, z), (XI, 33.0, -4.9), .011, .5, 12)
    for sg in (1, -1):                                                                                          # aerials between her lattice masts
        t = lambda z_: (sg*(max(hull_x(sg)(z_, GAL-.1), E(sg, A(z_))*FT)+.95), GAL+19.5, z_); w(t(-63.8), t(-32.4 if sg > 0 else -31.0), .011, .7, 12)
        if sg > 0: w(t(-32.4), t(12.6), .011, .9, 12); w(t(12.6), t(66.6), .011, 1.2, 16)
        else: w(t(-31.0), (XI-1.4, 29.3, -4.7), .011, .5, 8); w((XI-1.4, y1, z+.45), t(66.6), .011, 1.0, 14)
