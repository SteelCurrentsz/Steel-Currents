"""Steel Currents: Naval Battles. The carrier Shinano as she commissioned in November 1944: the third hull
of the Yamato's class carried up to an armoured flight deck, one hangar half open down its sides, her
island out on a great sponson over her starboard side with her funnel leaning away from it, eight 12.7 cm
twins on brackets at her deck's edge and thirty-five 25 mm triples between them.

There is one photograph of her under way, taken on her trials in Tokyo Bay on 11 November 1944, and one
from 32,000 ft on the 1st, which gives her deck's outline. What stands where along her, and what her island
looked like, is off the side view drawn of her by Shizuo Fukui, who had photographed ships for the
Imperial Navy: in the public domain, and measured here against her length. Her sizes and what guns she had
are as published. What neither shows -- most of her port side among it -- is the game's, after her sisters
and the carriers she was built alongside. Her lines are in shinano_lines.py. Metres: x to port, z ahead of
her middle, y over her waterline. The game lays her flight deck's planking, her lifts and her hangar's
insides itself."""
import os, random, re
from ijn import *
from hullform import FT
from shinano_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; MY = L.main_y; FY = L.upper_y; FC = FY        # her quarterdeck, her weather deck
def UPY(z): return FY(z) if z >= ZB else MY(z)


def _lift(name, *fns, **new):
    """The small makers another ship's file already has, on these lines."""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name+'.py')).read()
    for f in fns:
        m = re.search(r'^def '+f+r'\(.*?(?=^\S|\Z)', t, re.S | re.M); s = m.group(0)
        for a, b in new.get(f, ()): assert a in s, (f, a); s = s.replace(a, b)
        exec(compile(s, name+'.py: '+f, 'exec'), globals())


# ---- her flight deck: how high it runs, how broad to port and to starboard; her sides under it ------------------------------------------------
FD = 14.8
FDY = table([(-130, 14.3), (-128, 14.58), (-126, 14.74), (-124, FD), (-60, FD), (128, FD)])
ES = EP = table([(-130, 17.7), (-116, 19.0), (-101, 19.75), (-88, 20.0), (26, 20.0), (46, 19.4), (72, 17.3), (100, 14.4), (128, 12.6)])
def E(sg, z): return (EP if sg > 0 else ES)(z)
ZA, ZF = -129.7, 127.0
LIFTS = [(7.5, 57.0, 71.0), (6.5, -72.5, -59.5)]                                     # half-breadth, from and to
KN = [-128, -126, -124, -116, -101, -88, 26, 46, 72, 100]                               # where an edge or her sheer turns
U = lambda z: FDY(z)-.6                                                             # the underside of her deck's plating
GAL = lambda z: 12.75                                                             # the walk along her deck
HF, HB = 92.3, -99.4                                                                 # her hangar's fore and after walls
XT = table([(-100, 14.1), (-80, 16.6), (-60, 17.9), (-30, 18.4), (30, 18.4), (50, 17.7), (66, 16.1), (80, 14.0), (93, 12.2)])
def XF(z): return L.half(z, FY(z))-.03
def XW(z, v):
    """Her hangar's side: flush with her hull at its foot, leaning out to where it carries her deck."""
    t = max(0, min(1, (v-FY(z))/4.7)); return lerp(XF(z), XT(z), t)
def XH(z, v): return L.half(z, v) if v <= UPY(z) else XW(z, v)

HZ = [84.9, 72.1, -38.8, -52.7]; HAG = {s: [(E(s, z)+2.1, z) for z in HZ] for s in (1, -1)}; HY, HR = 11.7, 3.1
A3 = {1: [59.1, 55.0, 50.7, 33.1, 28.8, 24.4, -66.6, -70.9, -75.2, -86.0, -90.3, -94.6]}; A3[-1] = A3[1]; A25 = A3; TR = 1.7
AI = [(27.7, 15.9, 9.9), (27.7, 15.9, 5.4), (27.9, 13.45, -10.7), (27.9, 13.45, -15.9), (24.6, 13.45, 27.6)]        # and those round her island: how far out, the platform, where
AE = [(0, 12.2, 129.4, 0), (4.4, 12.2, 129.0, .45), (-4.4, 12.2, 129.0, -.45), (0, 8.9, -131.0, pi), (4.6, 8.9, -128.6, pi-.6), (-4.6, 8.9, -128.6, -pi+.6)]    # and at her two ends
SIGHT = {1: [44.6, 18.0, -60.8, -80.6], -1: [44.6, -60.8, -80.6]}                             # the light guns' sights in tubs of their own
LAMPED = [(1, 9.0), (1, -20.0), (-1, -30.6)]                                          # her searchlights, in the walk
DIRS = [(1, 13.2), (1, -26.0)]                                                       # her port high-angle directors
MASTS = {1: [65.2, 39.6, -46.0], -1: [65.2, 39.6, -46.0]}
def tubx(sg, z): return E(sg, z)+1.6
def _singles(sg, n, R_=.98):
    """Her single guns go where there is still a yard of her walk to spare, in the longest gaps first."""
    busy_ = [(z, 3.3) for z in HZ]+[(z, 1.75) for z in A3[sg]]+[(z, 1.3) for z in SIGHT[sg]]+[(z, 1.85) for s, z in LAMPED if s == sg]+[(z, 2.1) for s, z in DIRS if s == sg]+[(z, .9) for z in MASTS[sg]]+([(z, .9) for z in [-24+.8*i for i in range(69)]] if sg < 0 else [])+[(-98.9, .5), (-82.7, .4)]
    out, b0 = [], sorted(busy_+[(-99.4, 0), (92.0, 0)])
    for (a, ra), (b, rb) in zip(b0, b0[1:]):
        w = (b-rb)-(a+ra); k = int((w-.1)//2.35); out += [((a+ra)+w*(i+.5)/k, w/k) for i in range(k)]
    return sorted(z for z, _ in sorted(out, key=lambda q: (-q[1], q[0]))[:n]) if len(out) >= n else print('only', len(out), 'singles', sg) or [z for z, _ in out]
A1 = {1: _singles(1, 26), -1: _singles(-1, 14)}; RS = .98
def tubs_(sg, z): return E(sg, z)+1.2
RK = [105.4, 101.9, 98.4, -116.4, -119.9, -123.4]; RKP = [(96.4, 107.3), (-125.4, -114.4)]; RY_ = 12.6                         # her rocket mountings, three to a platform hung from her deck's edge, forward and aft either side
def rkx(sg, z): return E(sg, z)+1.45
def GO(sg, z):
    """How far out the walk goes: drawn in behind the platforms of her guns."""
    d = min(abs(z-b) for _, b in HAG[sg]); k = max(0, min(1, (d-HR-.1)/.9)); return lerp(max(E(sg, z)-.5, XW(z, 12)+.8), E(sg, z)+1.35, k)
KINDS = {**jn.KINDS, 'h127m': jn.KINDS['h127t']}; SEATS = []; LAMPS = []                       # her 12.7 cm twins are her main battery
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(HAG[sg]): SEATS.append(('h127m', f'High_{s}{i+1}', sg*x, HY+.05, z, sg*pi/2))
for i, (x, v, z, a) in enumerate(AE): SEATS.append(('aa25t', f'Triple25_{"FA"[z < 0]}{i % 3+1}', x, v+.03, z, a))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(A3[sg]): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*tubx(sg, z), GAL(z)+.13, z, sg*1.57))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(A1[sg]): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*tubs_(sg, z), GAL(z)+.13, z, sg*1.57))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(RK): SEATS.append(('rk12', f'Rocket_{s}{i+1}', sg*rkx(sg, z), RY_+.03, z, sg*1.57))
for i, (x, v, z) in enumerate(AI): SEATS.append(('aa25t', f'Triple25_I{i+1}', -x, v+.03, z, -1.57))
SHEET = {'main': ['h127m'], 'piece': 'main', 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her thirty-five Type 96 25 mm triples: three over her stem and three over her stern, twelve a', 'side in threes along the edge of her flight deck, and five round her island.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 3000, 'aa25s', (-.175, 1.396), ['Her forty singles, on stands of their own along her walks.']),
    ('rk12', '12 cm AA rocket', 120, 3.2, 3000, 'rk', (0, 1.4), ['And her twelve 12 cm rocket mountings, three to a platform forward and aft on either side,', 'twenty-eight tubes to each: a barrage of incendiary rockets thrown up ahead of an attack.', 'Loud, and by every account it hit almost nothing.'])]}
FIT = dict(seed=71, dense=1.25, bridges=('Island', 'Compass_Bridge', 'Island_Top'))
XI = -22.2; BR = FD+.034; S1, S2, S3, S4 = BR+2.62, BR+5.05, BR+7.2, BR+9.68                      # the middle line of her island, its deck; its stages, the compass bridge's floor, the open bridge on its roof
VIEWS = {'bow': ((-90, 40, 232), (0, 8, 74), 34), 'bowp': ((90, 40, 232), (0, 8, 74), 34), 'quarter': ((-100, 40, -230), (0, 7, -74), 34), 'quarterp': ((100, 40, -230), (0, 7, -74), 34), 'port': ((310, 18, 0), (0, 10, 0), 46), 'stbd': ((-310, 18, 0), (0, 10, 0), 46), 'top': ((0, 330, 0), (0, 0, .01), 44),
         'island': ((4, 34, 46), (XI, 22, 4), 38), 'islands': ((-62, 24, 36), (XI-2, 18, 0), 38), 'islanda': ((-6, 34, -46), (XI, 22, -4), 38), 'bridge': ((-8, 28, 36), (XI, 24, 10), 34), 'islandtop': ((-6, 44, 26), (XI, 26, 2), 40), 'funnel': ((-54, 34, 14), (-25, 28, -6), 34), 'funnela': ((-46, 36, -34), (-24, 27, -8), 34), 'sponson': ((-58, 7, 30), (-24, 9, 0), 36),
         'guns': ((-46, 18, 100), (-16, 11, 74), 40), 'gunsp': ((52, 18, -24), (20, 11, -46), 40), 'side': ((50, 13, 66), (18, 10, 36), 44), 'sides': ((-50, 13, -108), (-18, 9, -76), 44), 'fcsl': ((22, 17, 152), (0, 9, 112), 42), 'fcsla': ((0, 14, 162), (0, 11, 118), 40), 'fore': ((-30, 20, 146), (0, 11, 122), 36),
         'stern': ((38, 14, -164), (0, 8, -112), 38), 'sterns': ((-42, 11, -150), (0, 8, -112), 38), 'aft': ((0, 12, -176), (0, 9, -120), 34), 'under': ((46, -17, -150), (0, -5, -100), 34), 'ahead': ((0, 24, 230), (0, 12, 60), 22), 'wingi': ((-11, 27, -7), (-19.4, 23.2, .6), 30), 'wingo': ((-36, 26, 12), (-25.6, 23.4, 3), 34), 'rkf': ((38, 17, 122), (15, 13, 101), 34), 'rka': ((-42, 17, -140), (-18, 13, -114), 34), 'edge': ((-46, 32, -40), (-18, 13, -62), 40), 'recess': ((-54, 9, -92), (-14, 6, -88), 30)}
_lift('bearn', 'on', 'sc', 'dr', 'run_', 'strake', 'arch', 'ladder', 'fuze_box', 'plating'); _lift('nagato', 'one_anchor'); _lift('akagi', 'column', 'cup', 'loop_', 'isl', 'pipe')
REC = (-80.5, -98.6)                                                                # the long openings in her sides that her boats are run in through
_lift('musashi', 'in_rec', 'recess_cut', 'recesses', recesses=[('def recesses(', 'def boat_recesses(')])


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32); H.crease = 40; recess_cut(H); out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'h127m': 34})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(9.4, -64.5, -6.5, 10.2, -90.5, -6.6, ((-88.1, 6.9, 10.8), (-77.5, 8.4, 11.0)), 9.0), q(3.6, -76.5, -7.5, 3.7, -102.1, -6.9, ((-99.7, .9, 4.4),), 10.0)])
    rudder(K, [(-10.1, -107.8), (-8.3, -107.2), (-5.9, -106.9), (-3.3, -107.3)], [(-10.0, -113.7), (-6.3, -114.9), (-3.2, -114.5)], 1.15); K.lathe([(.62, -4.7), (.62, -2.1)], 0, 0, -109.4, 'y', 22, 'hull')                       # her main rudder, and the small one ahead of it
    rudder(K, [(-10.0, -91.1), (-8.3, -90.7), (-6.1, -90.6)], [(-9.9, -94.9), (-7.9, -95.5), (-6.1, -95.3)], .8); K.lathe([(.45, -7.3), (.45, -5.3)], 0, 0, -92.3, 'y', 20, 'hull')
    bilge_keel(K, L, -46, 36, y=lambda z: -8.5+.5*((z+5)/42)**2, d=1.0)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------
TRUNKS = [z for z in (61.9, 40.6, 37.2, 18.8, 11.5, -13.3, -10.0, -4.8, -31.8, -49.0)]             # off the drawing of her: the discharges of her pumps, flat trunks from her belt's head to the water
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); HL = L.half; shut = lambda z: REC[1]-1 < z < REC[0]+1
    F.tube([(0, h-T0, F0-L.stem(h/FT)+.02) for h in (8.6, 9.8, 10.4, 11.6, 13, 14.6, 16.2, 17.8, 19.2, 20.2)], .12, 8, 'hull')
    S_ = lambda v: F0-L.stem((v+T0)/FT); tilt = math.atan2(S_(8.1)-S_(7.1), 1.0)                              # the crest on her stem, lying to its rake
    with F.at(T(0, 7.6, S_(7.6)+.02) @ RX(tilt)): F.lathe([(.78, -.05), (.78, .1), (.62, .14), (.25, .18), (0, .19)], 0, 0, 0, 'z', 36, 'brass'); [F.beam((.3*math.cos(a), .3*math.sin(a), .17), (.7*math.cos(a), .7*math.sin(a), .12), .11, .03, 'brass') for a in [2*pi*i/16 for i in range(16)]]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), FY(z)+.012, z) for z in run_(132.2, ZB, 1.6)], .065, 6, 'grey'); F.tube([(sg*(HL(z, MY(z))+.012), MY(z)+.012, z) for z in run_(ZB, -128.4, 1.2)], .065, 6, 'grey')
        S = lambda z0, z1, v, r, st=3, o=.0: strake(F, sg, z0, z1, v, r, st, o, 'grey', HL)
        S(86, -76, lambda z: 2.6, .06, 3, .02); S(122, -122, lambda z: 1.2, .026); S(125, -78, lambda z: MY(z), .028); S(ZB, -126, lambda z: MY(z)-1.6, .022); S(127, -78, lambda z: FY(z)-.5, .024)             # the head of her belt, the laps of her plating over it
        for z in run_(119, -122, 4.6): F.tube([(sg*HL(z, v), v, z) for v in run_(2.7, (4.2 if shut(z) else UPY(z)-.1), .9)], .018, 4, 'grey')
        for z in run_(116.7, -119, 4.6): F.tube([(sg*HL(z, v), v, z) for v in run_(.2, 2.5, .8)], .018, 4, 'grey')
        for i in range(94):                                                      # two rows of scuttles down her hull, broken as they were
            z = 118-2.55*i; n_ = sg < 0 and -18.6 < z < 18.6
            if i % 9 not in (4, 6) and z > ZB+1.5 and not n_ and not shut(z): sc(F, sg, z, FY(z)-1.35, .16, HL)
            if (i % 7 in (0, 1, 2) or z > 88) and z > ZB+2 and not n_: sc(F, sg, z-1.2, 4.1 if z > -76 else 3.7, .15, HL)
            if z < ZB-1.5 and i % 6 != 3: sc(F, sg, z, MY(z)-1.4, .16, HL)
        for z in TRUNKS:
            w, v0, v1 = .95, .15, 2.95; X = lambda e, v: HL(z+e, v); R = [[(sg*(X(e, v)+o), v, z+e) for e in (-w/2, 0, w/2)] for v, o in ((v0, .02), (v0+.3, .14), (v1-.25, .14), (v1, .02))]
            F.add([p for r in R for p in r], [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3)[::-1 if sg > 0 else 1] for i in range(3) for j in range(2)], 'dark'); [F.add([R[i][k] for i in range(4)], [(0, 1, 2, 3)[::1 if (k > 0) == (sg > 0) else -1]], 'dark') for k in (0, 2)]; F.tube([R[0][0], R[1][0], R[2][0], R[2][2], R[1][2], R[0][2]], .035, 5, 'grey')
        for z in (104, 66.6, 21.6, -21.4, -56, -106): [F.tube([(sg*(HL(z, a)-.02), a, z-.2), (sg*(HL(z, a)+.12), a, z-.2), (sg*(HL(z, a)+.12), a, z+.2), (sg*(HL(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(1.4, UPY(z)-.3, .38)]
        for z in (108, 97, 82, 69, 44, 24.6, -24, -42, -58, -71, -112): F.tube([(sg*(HL(z, UPY(z)-.4)-.05), UPY(z)-.4, z), (sg*(HL(z, UPY(z)-.5)+.1), UPY(z)-.5, z), (sg*(HL(z, 4)+.1), 4.0, z), (sg*(HL(z, 1.4)+.1), 1.4, z)], .055, 6, 'grey')
        for z in (110, 88, 60, 30, -28, -54, -76, -116): F.push(on(sg, z, 3.4, HL)); F.box(.3, .55, .16, 0, 0, .03, .04, 'grey'); F.cube(.15, .17, .06, -.05, 0, .11, 'dark'); F.pop()                  # mooring staples
        one_anchor(F, sg, 118.9, 6.3, 1.4)
        q_ = [(sg*(HL(z, 5.7)+.26), 5.7, z) for z in run_(58.4, 39.6, 1.9)]; F.tube(q_, .14, 10, 'wood'); [F.box(.5, .12, .2, q_[k][0]-sg*.14, 5.52, q_[k][2], .02, 'grey') for k in (1, len(q_)//2, -2)]          # a boat boom along her side
        for z0, z1 in ((-68.6, -59.0), (28.4, 38.0)):                                           # her accommodation ladders, triced up
            x = sg*(HL(z0, 6)+.55); F.stairs((x, 5.6, z0), (x, 6.3, z1), .84); [F.beam((sg*(HL(z0, 6)-.1), 5.48, e), (x+sg*.46, 5.58, e), .09, .12, 'grey') for e in (z0+.6, (z0+z1)/2, z1-.6)]; F.box(1.05, .08, 1.4, x, 6.46, z1+.9, .02, 'grey')
        for z in (-91, -102.6): F.tube([(sg*(HL(z+e, 1.7)+o), 1.7, z+e) for e, o in ((-1.2, 0), (-1.1, .6), (1.1, .6), (1.2, 0))], .08, 7, 'grey')                                # guards over her screws
        # the sloping bulwark down from her weather deck to her quarterdeck
        z1 = ZB-6.6
        for d in (0, .06):
            e = [(sg*(HL(ZB, v)+.004-d), v, ZB) for v in run_(FY(ZB), MY(ZB), .4)]; n = len(e); m = [(sg*(HL(lerp(ZB, z1, k/4), MY(ZB))-d), MY(lerp(ZB, z1, k/4)), lerp(ZB, z1, k/4)) for k in range(1, 5)]
            F.add(e+m, [(i, i+1, n+3) if (sg < 0) == (not d) else (n+3, i+1, i) for i in range(n-1)]+[((n-1, n, n+3), (n, n+1, n+3), (n+1, n+2, n+3))[k][::1 if (sg < 0) == (not d) else -1] for k in range(3)], 'grey')
        F.tube([(sg*(HL(ZB, FY(ZB))-.02), FY(ZB), ZB), (sg*(HL(z1, MY(z1))-.02), MY(z1), z1)], .07, 7, 'grey'); F.tube([(sg*(HL(ZB, v)-.01), v, ZB+.01) for v in run_(FY(ZB), MY(ZB)-.1, .4)], .055, 6, 'grey')
    F.lathe([(.27, -.5), (.27, .1), (.3, .14), (.3, .22), (.17, .24), (.17, 0), (0, 0)], 0, FY(132)-.34, F0-.3, 'z', 20, 'grey')


# ---- the walls of her hangar ------------------------------------------------------------------------------------------------------------------------
LV = [lambda z: FY(z)-.04, lambda z: 9.4, lambda z: 11.3, lambda z: 12.2, GAL, lambda z: U(z)+.03]
# openings in them, shut with rollers: (aft end, fore end, from which level, to which, how deep)
OPEN = {1: [(18.1, 37.5, 0, 2, .75), (48.4, 63.2, 0, 2, .75), (-33.4, -25.3, 0, 2, .75), (-16.0, -4.0, 0, 2, .75)], -1: [(19.4, 37.5, 0, 2, .75), (48.4, 63.2, 0, 2, .75), (-33.4, -25.3, 0, 2, .75)]}
_lift('akagi', 'hangar_walls', hangar_walls=[("{84, 89}", "{-60, -30, 30, 50, 66, 80}")])


def leg_at(*a): return False
def busy(sg, z, v, r=.9):
    """Whether something of hers stands on her side there."""
    m = [q for _, b in HAG[sg] for q in ((b-HR-.1, b+HR+.1, 9.6, 13.4), (b-1.25, b+1.25, 5.2, 11.6))]+[(a-.35, b+.35, LV[l0](a)-.3, LV[l1](a)+.3) for a, b, l0, l1, _ in OPEN[sg]]+([(-18.4, 18.4, 2.6, 15)] if sg < 0 else []); return any(a-r < z < b+r and c-r*.5 < v < d+r*.5 for a, b, c, d in m)


def wall_fittings(out):
    B = P('Wall_Fittings'); B.port_seg = 8; out.append(B); C = P('Vent_Trunks'); out.append(C)
    pl = lambda sg, z, v: on(sg, z, v, XW)
    for sg in (1, -1):
        def lap(v, r, a=HB+.1, b=HF-.1):                                                   # a line along her side, broken where something stands
            run = []
            for z in run_(a, b, 1.4)+[None]:
                y = v(z) if z is not None and callable(v) else v
                if z is None or busy(sg, z, y, .0):
                    if len(run) > 1: B.tube(run, r, 5, 'grey')
                    run = []
                else: run.append((sg*(XW(z, y)+.008), y, z))
        for v, r in ((9.4, .03), (11.3, .045), (12.2, .028)): lap(v, r)
        lap(lambda z: FY(z)+.03, .05); lap(10.4, .022); lap(8.7, .02)
        for z in run_(HB+2.0, HF-1.8, 4.4):                                              # the butts of its plates
            for a, b in ((7.9, 9.3), (9.5, 11.2)):
                if not any(busy(sg, z, v, .1) for v in (a, b)): B.tube([(sg*XW(z, v), v, z) for v in run_(a, b, 1.1)], .016, 4, 'grey')
        TR_ = [(-96.4, .9, 7.95, 11.9), (-83.0, 1.2, 7.95, 12.3), (-77.6, .8, 7.95, 11.0), (-62.8, 1.2, 7.95, 12.3), (-46.0, 1.0, 7.95, 12.3), (-35.6, .8, 7.95, 11.4), (-21.6, 1.2, 7.95, 12.3), (0.6, 1.2, 7.95, 12.3), (12.0, 1.0, 7.95, 12.3), (15.8, .8, 7.95, 11.4), (39.6, 1.2, 7.95, 12.3), (45.8, 1.0, 7.95, 12.3), (66.0, .9, 7.95, 12.0), (78.6, 1.1, 7.95, 12.3), (89.8, .9, 8.1, 11.8)]
        TR_ = [t for t in TR_ if not any(busy(sg, t[0], v, .2) for v in run_(t[2], t[3], .8))]
        for z, w, v0, v1 in TR_:                                                        # the trunks of her hangar's ventilators, up her side, their louvred mouths at the head
            d = .36; q = run_(v0, v1, 1.6)
            C.add([(sg*(XW(z, v)+o-.02), v, z+e) for v in q for e, o in ((-w/2, 0), (-w/2, d), (w/2, d), (w/2, 0))], [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4)[::1 if sg < 0 else -1] for i in range(len(q)-1) for j in range(3)], 'grey')
            for v, t in ((v0, 0), (v1, 1)): C.add([(sg*(XW(z, v)+o-.02), v, z+e) for e, o in ((-w/2, 0), (-w/2, d), (w/2, d), (w/2, 0))], [(0, 1, 2, 3)[::1 if (sg < 0) != (not t) else -1]], 'grey')
            C.push(pl(sg, z, v1-.65)); C.box(w-.14, .88, .06, 0, 0, d, .02, 'grey'); [C.cube(w-.28, .045, .05, 0, -.33+.105*k, d+.05, 'dark') for k in range(7)]; C.pop()
            C.push(pl(sg, z, lerp(v0, v1, .4))); C.box(w+.08, .1, .05, 0, 0, d, .012, 'grey'); C.pop()
        PZ = [z for z in (-93.0, -73.4, -57.8, -43.2, 8.6, 41.8, 68.0, 81.0) if not any(busy(sg, z, v, .1) for v in run_(8.0, 12, .8))]; TK = [(z, w/2+.3, v0, v1) for z, w, v0, v1 in TR_]+[(z+.14, .45, 7.8, 12.3) for z in PZ]
        for i, z in enumerate(run_(HB+2.4, HF-1.8, 3.2)):                                      # doors, reels, lockers, rungs, floats lashed on
            for v, h in ((FY(z)+.05, 1), (9.75, 2)):
                k = (i*5+h*3) % 8
                if busy(sg, z, v+.8, .95) or any(abs(z-t) < 1.5 for t, *_ in TR_) or any(abs(z-t) < .9 for t in PZ): continue
                if k not in (1, 7): TK.append((z, 1.25 if k == 2 else .75, v-.1, v+(3.2 if k == 3 else 1.9)))
                if k == 0:
                    dr(B, sg, z, v+.1, XW, .72, 1.6); B.push(pl(sg, z, v)); B.box(1.3, .06, .7, 0, 0, .36, .015, 'dark'); [B.beam((e, -.03, .62), (e, -.6, .02), .05, .06, 'grey') for e in (-.55, .55)]; B.tube([(-.62, 0, .68), (-.62, 1.0, .68), (.62, 1.0, .68), (.62, 0, .68)], .018, 5, 'rail'); B.pop()
                elif k == 2: B.push(pl(sg, z, v+.95)); B.push(RX(pi/2)); raft_flat(B, 0, .18, 0, 2.3, 1.2, .16); B.pop(); [B.beam((e, -.72, 0), (e, -.72, .42), .06, .08, 'grey') for e in (-.7, .7)]; B.pop()
                elif k == 3: [B.tube([(sg*(XW(z, a)-.02), a, z-.2), (sg*(XW(z, a)+.13), a, z-.2), (sg*(XW(z, a)+.13), a, z+.2), (sg*(XW(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(v+.2, min(v+3.1, 12.3), .36)]
                elif k == 4: B.push(pl(sg, z, v+.8)); B.box(1.0, .7, .3, 0, 0, .14, .03, 'grey'); B.cube(.8, .05, .04, 0, .1, .3, 'dark'); [B.lathe([(.05, 0), (0, .05)], e, -.2, .29, 'z', 8, 'dark') for e in (-.3, .3)]; B.pop()
                elif k == 5: B.push(pl(sg, z, v+.95)); jbox(B, 0, 0, 0, 0, .34, .42, .8); B.pop()
                elif k == 6: B.push(pl(sg, z, v+1.0)); valve(B, 0, 0, 0, 0, .15, .6, .9); B.pop()
        for v, st, r, o in ((9.05, 2.5, .16, .4), (10.9, 2.5, .17, 1.4)):                                                 # scuttles in their broken rows
            for i, z in enumerate(run_(HB+1.5+o, HF-1.2, st)):
                if (i*7+int(v*3)) % 9 < 6 and not busy(sg, z, v, .5) and not any(abs(z-a) < w and v0-.2 < v < v1+.2 for a, w, v0, v1 in TK): sc(B, sg, z, v, r, XW)
        for z in PZ:                                                                   # pipes down it
            q = run_(7.9, 12.3, .8)
            for e in (0, .28): B.tube([(sg*(XW(z, v)+.09), v, z+e) for v in q], .055, 6, 'grey')
            for v in (8.6, 10.2, 11.8): B.push(pl(sg, z+.14, v)); B.cube(.56, .07, .16, 0, 0, .06, 'grey'); B.pop()


def recesses(out):
    """The great openings down her hangar's sides, their roller shutters down, the posts between them, the rail along their sills."""
    B = P('Shutters'); out.append(B)
    for sg in (1, -1):
        for a, b, l0, l1, d in OPEN[sg]:
            m = (a+b)/2; y0, y1 = LV[l0](m)+.04, LV[l1](m); xi = min(XW(z, y) for z in (a, m, b) for y in (y0, y1))-d; n = max(1, round((b-a)/4.7)); X = 'x+' if sg > 0 else 'x-'
            for i in range(n):
                p, q = lerp(a, b, i/n), lerp(a, b, (i+1)/n); open_ = (i*3+n) % 5 == 1
                for k in range(int((y1-y0-.45)/.2)):
                    if open_ and k < 6: continue
                    B.tube([(sg*(xi+.05), y0+.1+.2*k, p+.2), (sg*(xi+.05), y0+.1+.2*k, q-.2)], .085, 6, 'grey')
                B.cyl(.2, q-p-.3, sg*(xi+.24), y1-.24, (p+q)/2, 'z', 14, .02, 'dark')
                if open_: B.cube(.04, 1.2, q-p-.4, sg*(xi+.02), y0+.02, (p+q)/2, 'black'); lines_on(B, [(sg*(xi+.16), z) for z in ((p+.2, q-.2) if sg > 0 else (q-.2, p+.2))], y0, h=.9, every=1.5)
            for i in range(n+1):
                z = lerp(a, b, i/n); z = min(b-.12, max(a+.12, z)); w0, w1 = XW(z, y0), XW(z, y1); B.beam((sg*(w0-.16), y0-.02, z), (sg*(w1-.16), y1+.02, z), .3, .24, 'grey'); [B.tube([(sg*(w0-.0), y0, z+e), (sg*(w1-.0), y1, z+e)], .03, 5, 'grey') for e in (-.14, .14)]
            B.tube([(sg*(xi+.3), y1-.55, a+.1), (sg*(xi+.3), y1-.55, b-.1)], .045, 6, 'grey')


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), what carries its ends -----------------------------------
FPIL = [(108.3, 109.0, 6.0, 9.4, 1.1), (122.6, 122.0, 3.1, 7.6, .95)]                                       # her bow's pillars: foot, head (z), foot, head (x), how thick
APIL = [(-114.8, 9.0, 12.2, 1.5), (-124.0, 6.7, 10.6, 1.8)]                                            # and her stern's: where, foot, head, how broad
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); Q = P('Deck_Girders'); out.append(Q)
    def plate(p, y_, mat, inset, grow, upw):
        fs = {ZA, ZF, *KN}
        for _, a, b in LIFTS: fs |= {a-grow, b+grow}
        fs = sorted(fs|set(run_(ZA, ZF, 4.0)))
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((h for h, u, v in LIFTS if u-grow < c < v+grow), None)
            for lo, hi in ((-1, 1),) if hole is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, z: k*(E(k, z)-inset) if k in (-1, 1) else -(hole+grow) if k == 'a' else hole+grow
                V = [(X(lo, a), y_(a), a), (X(hi, a), y_(a), a), (X(hi, b), y_(b), b), (X(lo, b), y_(b), b)]; p.add(V, [(0, 3, 2, 1)[::-1] if not upw else (0, 3, 2, 1)], mat)
    plate(D_, FDY, 'deck', 0, 0, True); plate(Q, U, 'dark', .25, .6, False)
    for z in sorted(run_(HF+1.2, ZF-.5, 1.75)+run_(ZA+.6, HB-1.4, 1.75)): u = U(z); d = .5; a = E(1, z)-.3; Q.slab(-a, a, u-d, u+.02, z-.03, z+.03, 'grey'); Q.slab(-a, a, u-d-.05, u-d, z-.13, z+.13, 'grey')        # the beams and girders one sees from under her, forward and aft
    for z in [q[1] for q in FPIL]+[q[0] for q in APIL]:
        u = U(z); d = 1.15; b = E(1, z)-.35; o = [(-b, u), (b, u), (b, u-.4), (.7*b, u-d), (-.7*b, u-d), (-b, u-.4)]; Q.front(o[::-1], .08, z, mat='grey'); Q.tube([(x, y, z) for x, y in o[2:]], .09, 6, 'grey'); [Q.beam((x, u-.05, z), (x, u-d+.05 if abs(x) < .7*b else u-.55, z), .05, .3, 'grey') for x in run_(-b+1.2, b-1.2, 1.9)]
    for x in (-10.0, -7.5, -5.0, -2.5, 0, 2.5, 5.0, 7.5, 10.0):
        for f0, f1 in ((HF, ZF-.4), (ZA+.5, HB)): q_ = run_(f0, f1, 2.0); [Q.beam((x, U(a)-.24, a), (x, U(b)-.24, b), .06, .46, 'grey') for a, b in zip(q_, q_[1:])]
    for sg in (1, -1):                                                              # knees out from her hangar's sides to her deck's edge
        for z in run_(HB+.8, HF-.6, 2.35):
            if sg < 0 and -24.2 < z < 26.2: continue
            w, e, u = XW(z, 13.6), E(sg, z)-.12, U(z)
            if e-w > .35 and not any(abs(z-b) < 1.2 for _, b in HAG[sg]): Q.front([(sg*(w-.05), u), (sg*e, u), (sg*e, u-.26), (sg*lerp(e, w, .55), u-.26-min(.7, (e-w)*.25)), (sg*(w-.05), u-.32-min(.85, (e-w)*.4))][::sg], .07, z, mat='grey')


def deck_edges(out):
    F = P('Deck_Edges'); out.append(F); N = P('Nets'); out.append(N)
    for sg in (1, -1):
        zs = sorted({ZA, ZF, *KN}|set(run_(ZA, ZF, 3.0))); zs = [z for i, z in enumerate(zs) if not i or z-zs[i-1] > .05]; gone = (-24.0, 26.0) if sg < 0 else (900, 901)
        for part in ([z for z in zs if z < gone[0]]+([gone[0]] if sg < 0 else []), ([gone[1]] if sg < 0 else [])+[z for z in zs if z > gone[1]]):
            if len(part) < 2: continue
            o = [(sg*E(sg, z), z) for z in part][::-1]; q = o[::-1] if sg > 0 else o
            F.wall(q, lambda x, z: U(z)-.1, lambda x, z: FDY(z)-.004, .06, 'grey'); F.tube([(x+sg*.05, FDY(z)-.09, z) for x, z in o], .075, 6, 'grey'); F.tube([(x+sg*.03, U(z)-.05, z) for x, z in o], .05, 5, 'grey')
        clear = lambda z: not (sg < 0 and -24.6 < z < 26.6)
        for z in run_(ZA+2, ZF-2, 2.9):                                                # scuppers, the lamps along her edge
            if clear(z): x = sg*E(sg, z); F.cube(.08, .14, .4, x+sg*.03, FDY(z)-.36, z, 'dark'); F.box(.12, .12, .2, x+sg*.1, FDY(z)-.19, z-1.3, .02, 'grey')
        for z in (-112, -104, -97.4, -88.2, -80.6, -72.9, -57.6, -47.6, -33.6, 40.6): x = sg*E(sg, z); F.box(.5, .36, .8, x+sg*.24, U(z)-.02, z, .03, 'grey'); F.lathe([(.26, -.06), (.26, .06), (0, .06)], x+sg*.5, U(z)-.02, z, 'x' if sg > 0 else '-x', 14, 'dark')          # the sheaves of her wires and barriers
        for f0, f1 in ((109.4, 123.8), (-113.6, -101.6)):                                  # the nets at her edge forward and aft, triced out on their stanchions
            q_ = run_(f0, f1, 2.4); A = [(sg*(E(sg, z)+.06), FDY(z)-.3, z) for z in q_]; B = [(sg*(E(sg, z)+1.15), FDY(z)-.1, z) for z in q_]; [N.rod(a, b, .028, 5, 'grey') for a, b in zip(A, B)]; N.tube(B, .022, 5, 'rail'); [N.tube([tuple(lerp(u, w, t) for u, w in zip(a, b)) for a, b in zip(A, B)], .012, 4, 'rail') for t in (.3, .53, .76)]
            for i in range(len(q_)-1): [N.rod(tuple(lerp(u, w, k/5) for u, w in zip(A[i], A[i+1])), tuple(lerp(u, w, k/5) for u, w in zip(B[i], B[i+1])), .007, 3, 'rail') for k in range(1, 5)]
        z = -98.6; x = E(sg, z)                                                         # the frame of lamps an aeroplane is brought down the slope by
        for e, h, m in ((0, 0, 'red'), (15.9, .0, 'glass')): F.beam((sg*(x-.1), FDY(z)-.5, z+e), (sg*(E(sg, z+e)+3.9), FDY(z)-.42, z+e), .09, .12, 'grey'); F.rod((sg*(x+3.4), FDY(z)-.46, z+e), (sg*(x-.6), 12.3, z+e), .04, 6, 'grey'); [F.lathe([(.15, 0), (.15, .2), (.09, .26), (0, .27)], sg*(E(sg, z+e)+1.7+.7*k), FDY(z)-.36, z+e-.16, '-z', 12, 'dark') for k in range(4)]; [F.lathe([(.12, .0), (0, .012)], sg*(E(sg, z+e)+1.7+.7*k), FDY(z)-.36, z+e-.43, '-z', 12, m) for k in range(4)]
    # her ends: a rounded lip across them, the after one turned well down
    for z, d, R_ in ((ZF, 1, .7), (ZA, -1, 1.0)):
        y0 = FDY(z); a, b = -E(-1, z), E(1, z); R = [(y0-R_*(1-math.cos(t)), z+d*R_*.85*math.sin(t)) for t in [pi/2*i/7 for i in range(8)]]; V = [(x, y, q) for y, q in R for x in (a, b)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]; F.add(V, [k[::-1] for k in FF] if d < 0 else FF, 'grey')
        F.add([(x, y-.05, q-d*.05) for x, y, q in V], FF if d < 0 else [k[::-1] for k in FF], 'dark'); F.tube([(a, R[-1][0], R[-1][1]), (b, R[-1][0], R[-1][1])], .06, 6, 'grey'); [F.side([(z, y0-.59), (z+d*R_*.72, y0-R_*.7), (z, y0-1.15)], .06, lerp(a+.2, b-.2, i/11), mat='grey') for i in range(12)]
        for x in (a, b): F.tube([(x, y, q) for y, q in R], .04, 5, 'grey'); F.side([(z, y0-R_)]+[(q, y) for y, q in R[::-1]], .05, x*(1-.03/abs(x)), mat='grey')


# ---- her forecastle, open under the fore end of her flight deck -----------------------------------------------------------------------------------------
def gun_stage(F, o, y, sg_=1, th=.12):
    """A platform for light guns: its plate, the bulwark round it on its stiffeners, the plates on it."""
    F.prism(o, y-th, y-.001, 'grey', top=False); F.prism(o, y-.001, y+.002, 'deck', bottom=False); shield(F, o, y-th, y+1.05, every=1.0); plated(F, o, y-.06, y+.98, 1.4); F.tube([(x, y-.07, z) for x, z in o], .055, 5, 'grey', closed=True)


def forecastle(out):
    F = P('Forecastle'); out.append(F); Q = P('Bow_Pillars'); Q.crease = 40; out.append(Q); u = lambda x, z: MD(x, z); u.__name__ = 'u'
    for sg in (1, -1):
        for z0, z1, x0, x1, th in FPIL: column(Q, (sg*x0, u(x0, z0)-.03, z0), (sg*x1, U(z1)-1.1, z1), .8*th, 1.25*th, 1.7)
        Q.beam((sg*7.9, U(110)-1.0, 110.0), (sg*8.1, U(121)-1.0, 121.0), .2, .8, 'grey'); Q.beam((sg*(XT(HF)-.4), U(HF)-.9, HF), (sg*9.4, U(108)-1.0, 108.0), .2, .8, 'grey')
        zh, xh, zc, xc = 121.4, sg*1.6, 112.2, sg*2.3; n = 16; f_ = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.1, t)); F.cable([(f_(i/n)[0], u(*f_(i/n))+.13, f_(i/n)[1]) for i in range(n+1)]+[(xc, u(xc, zc)+.55, zc+.66)], .095); F.lathe([(.64, 0), (.64, .18), (.46, .32), (.3, .32), (.3, .02), (0, .02)], xh, u(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f_(t); F.box(.55, .34, 1.1, x, u(x, z)+.2, z, .04, 'grey'); F.beam((x, u(x, z)+.32, z), (x, u(x, z)+.68, z-.42), .08, .08, 'dark')
        x, z = xc, zc; v = u(x, z); F.lathe([(1.12, -.03), (1.12, .09), (.92, .15), (.75, .28), (.55, .43), (.5, .88), (.57, 1.16), (.79, 1.32), (.79, 1.47), (.64, 1.6), (0, 1.62)], x, v, z, 'y', 34, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.54*math.cos(a), v+.38, z+.54*math.sin(a)), (x+.6*math.cos(a), v+1.14, z+.6*math.sin(a)), .09, .09, 'grey')
        F.lathe([(.14, 0), (.11, .85), (0, .87)], x+sg*1.45, u(x, z), z-1.0, 'y', 12, 'grey'); F.handwheel(.3, x+sg*1.45, u(x, z)+.93, z-1.0, ax='y', mat='dark', knob=False)
        for z, w, r, hh in ((124.6, 2.0, .3, .9), (117.0, 3.6, .36, 1.0), (105.0, 5.2, .38, 1.05), (99.4, 3.4, .38, 1.05), (95.4, 7.4, .34, 1.0)): mushroom(F, sg*w, u(w, z), z, r, hh)
        hosereel(F, sg*4.4, u(4.4, 102.4), 102.4, 0, .45, .7); hosereel(F, sg*3.0, u(3, 94.4), 94.2, 0, .42, .66); F.locker(sg*5.6, u(5, 93.0), 93.0, 1.5, 1.0, .55, 0, 'grey'); F.locker(sg*6.3, u(6, 101), 101.0, 1.4, .9, .55, sg*pi/2, 'grey'); us.paravane(F, sg*7.0, u(7, 98.4)+.45, 98.0, 0) if hasattr(us, 'paravane') else None
        lines_on(F, side([(ME(z)-.14, z) for z in run_(HF, 131.6, 1.8)], sg), lambda x, z: MD(x, z)-.01, every=1.9)
        for z in (126.4, 104.0, 96.4): bitt(F, sg*(ME(z)-.95), u(ME(z)-1, z), z, 0, .18, .62, .9)
        for z in (129.0, 120.4, 100.4): chock(F, sg*(ME(z)-.24), MD(ME(z)-.2, z), z, sg*(-math.atan2(ME(z-.5)-ME(z+.5), 1)), 1.1, .44)
        F.wall([(sg*.2, 118.2), (sg*6.2, 113.6)][::-1 if sg > 0 else 1], lambda x, z: u(x, z)-.05, lambda x, z: u(x, z)+.8, .05, 'grey') if False else None
    for z, w, l in ((116.6, .95, 1.3), (107.0, 1.0, 1.4), (100.6, .95, 1.3)): hatch(F, 0, u(0, z), z, w, l)
    F.lathe([(.86, -.03), (.86, .08), (.66, .14), (.48, .33), (.42, .77), (.48, 1.0), (.66, 1.14), (.66, 1.26), (.53, 1.34), (0, 1.36)], 0, u(0, 126.6), 126.6, 'y', 28, 'grey')          # her warping capstan
    b = u(0, 130.6); F.tube([(.3, b, 130.6), (.3, b+3.4, 131.1)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], .3, b+3.4, 131.1, 'y', 10, 'grey'); [F.rod((.3+q*.6, b, 129.9), (.3, b+1.5, 130.8), .028, 5, 'grey') for q in (-1, 1)]
    # the stage for three triples over her stem, on legs up from her forecastle and arms from her flight deck
    y = 12.2; h = [(6.9, 126.2), (6.9, 129.6), (5.6, 131.4), (2.0, 132.0)]; gun_stage(F, h+[(-x, z) for x, z in h[::-1]], y)
    for sg in (1, -1):
        for x0, z0, x1, z1 in ((1.9, 127.6, 2.4, 128.0), (1.1, 130.2, 2.2, 130.6), (3.0, 124.8, 6.0, 127.2)): F.tube([(sg*x0, u(x0, z0), z0), (sg*x1, y-.12, z1)], .16, 10, 'grey'); F.lathe([(.34, 0), (.34, .05), (.18, .12)], sg*x0, u(x0, z0), z0, 'y', 14, 'grey')
        for z0 in (126.4,): F.beam((sg*6.6, y-.1, z0), (sg*6.8, U(125.6)-.3, 125.6), .14, .24, 'grey'); F.beam((sg*2.2, y-.1, z0), (sg*2.2, U(125.6)-.4, 125.6), .14, .24, 'grey')
        [F.beam((sg*x, y-.2, 126.4), (sg*x*.94, y-.2, 131.4 if x < 5 else 129.8), .08, .24, 'grey') for x in (.9, 3.2, 5.6)]; F.beam((sg*.02, y-.24, 127.8), (sg*6.6, y-.24, 127.8), .1, .3, 'grey'); F.beam((sg*.02, y-.24, 130.4), (sg*5.4, y-.24, 130.4), .1, .3, 'grey')
        [F.lathe([(1.0, 0), (1.0, .03), (0, .03)], x, y, z, 'y', 28, 'grey') for x, _, z, _ in AE[:3] if (x > 0) == (sg > 0) and x or (not x and sg > 0)]; [F.locker(sg*x, y+.03, z, .8, .6, .36, a, 'grey') for x, z, a in ((2.2, 131.3, pi), (6.3, 127.4, sg*-pi/2))]
        F.rungs(sg*2.7, u(2.7, 126.0)+.3, y-.3, 126.12, 'z-', .42, .34, .1) if False else ladder(F, (sg*5.2, FY(121)+.1, 119.4), (sg*5.2, y-.02, 126.0), .6) if False else None
    # her hangar's fore wall: doors, scuttles, louvres, a walk across it with its ladders
    z = HF+.01; v = FY(z)
    for q in (-1, 1):
        for x, y_ in ((2.2, v+.14), (6.6, v+.14)): F.door(q*x, y_, z, 'z+', .78, 1.7)
        for x, y_ in ((3.6, 9.5), (4.8, 9.5), (8.4, 9.5), (1.1, 11.9), (2.7, 11.9), (4.3, 11.9), (8.0, 11.9), (9.6, 11.9), (1.6, 13.3), (4.9, 13.3), (7.2, 13.3), (10.4, 13.3)): F.port(q*x, y_, z, 'z+', .18)
        F.push(T(q*6.2, 12.0, z)); F.box(1.5, .95, .12, 0, 0, .04, .03, 'grey'); [F.cube(1.3, .05, .05, 0, -.36+.115*k, .115, 'dark') for k in range(7)]; F.pop()
        F.rungs(q*5.7, 8.3, 13.6, z, 'z+', .42, .33, .12); F.tube([(q*.4, 8.0, z+.06), (q*.4, 13.7, z+.06)], .06, 6, 'grey'); F.locker(q*4.1, v, z+.34, 1.4, 1.0, .5, 0, 'grey'); F.rungs(q*9.0, 8.3, 11.0, z, 'z+', .42, .33, .12)
    for y in (9.4, 11.3, 12.2, 13.75): x = XW(HF, y); F.tube([(-x, y, z), (x, y, z)], .035, 5, 'grey')
    for x in run_(-9, 9, 2.25): F.tube([(x, 9.45, z), (x, 11.25, z)], .018, 4, 'grey')
    for sg in (1, -1):                                                              # the way forward along her edge from the hangar to the stage over her stem
        q = run_(HF-1.0, 126.4, 2.2); xo = lambda z: lerp(E(sg, z)-.7, 6.6, max(0, min(1, (z-112)/14.4))**1.5); wy = lambda z: lerp(GAL(z), 12.2, max(0, min(1, (z-108)/16)))
        for a, b in zip(q, q[1:]):
            V = [(sg*x, y+d, z_) for d in (0, -.09) for x, y, z_ in ((xo(a)-1.1, wy(a), a), (xo(a), wy(a), a), (xo(b), wy(b), b), (xo(b)-1.1, wy(b), b))]; F.add(V, [(0, 1, 2, 3)[::-1 if sg > 0 else 1]], 'dark'); F.add(V, [(4, 5, 6, 7)[::1 if sg > 0 else -1]], 'grey')
        F.tube([(sg*xo(z_), wy(z_)-.05, z_) for z_ in q], .05, 6, 'grey'); F.tube([(sg*(xo(z_)-1.1), wy(z_)-.05, z_) for z_ in q], .05, 6, 'grey'); lines_on(F, side([(xo(z_)-.05, z_) for z_ in q], sg), lambda x, z_: wy(z_), every=2.0)
        [F.rod((sg*(xo(z_)-e), wy(z_)-.05, z_), (sg*(xo(z_)-e), U(z_)-.35, z_), .035, 5, 'grey') for z_ in q[::2] for e in (.02, 1.08)]


# ---- the walk along her flight deck -----------------------------------------------------------------------------------------------------------------------
_lift('ryujo', 'gallery', gallery=[("([(HB+.4, HF)] if sg > 0 else [(HB+.4, -17.6), (-.4, HF)])", "([(HB+.4, HF)] if sg > 0 else [(HB+.4, -24.4), (30.0, HF)])"), ("{-27.0, -22.0}|", ""), ("[(z, 2.05) for s, z in DIRS if s == sg]", "[(z, 2.05) for s, z in DIRS if s == sg]+[(z, .9) for z in MASTS[sg]]+[(z, RS+.02) for z in A1[sg]]"), (" or -28 < z < -21: continue", ": continue"), ("if z > 53.8: continue", "if any(abs(z-b) < 1.3 for b in MASTS[sg]): continue")])


def tubs(out):
    C = P('Gun_Tubs'); out.append(C); D = P('Directors'); out.append(D)
    for sg in (1, -1):
        for z, k in [(z, 0) for z in A3[sg]]+[(z, 1) for z in SIGHT[sg]]:
            x = tubx(sg, z); R = TR if not k else 1.2; v = GAL(z)+.1; w = XW(z, 12); x -= .2*k; cup(C, sg, x, v, z, R, 1.25, w); gap = .62
            q = [(sg*(x+R*math.cos(a)), z+R*math.sin(a)) for a in [lerp(-pi+gap, pi-gap, i/18) for i in range(19)]]; q = q if sg > 0 else q[::-1]; shield(C, q, v-.05, v+(1.02 if not k else 1.2), every=1.2)
            for a in (-1.9, 1.9) if not k else (-1.7,): C.locker(sg*(x+(R-.2)*math.cos(a)), v+.04, z+(R-.2)*math.sin(a), .6, .5, .26, math.atan2(-sg*math.cos(a), -math.sin(a)), 'grey')
            if k: sight95(C, sg*x, v, z, sg*pi/2)
        for z in A1[sg]:                                                             # the single guns' stands: a round step out from the walk, a low bulwark round it
            x, v = tubs_(sg, z), GAL(z)+.1; cup(C, sg, x, v, z, RS, .75, XW(z, 12), n=20); q = [(sg*(x+RS*math.cos(a)), z+RS*math.sin(a)) for a in [lerp(-pi+.95, pi-.95, i/12) for i in range(13)]]; shield(C, q if sg > 0 else q[::-1], v-.05, v+.62, every=.9)
        for z0, z1 in RKP:                                                           # the platforms of her rocket mountings, hung from her deck's edge
            xe = lambda z: E(sg, z)-.45; xo = lambda z: E(sg, z)+2.75; zz = run_(z0, z1, 1.8); o = [(xe(z0), z0)]+[(xo(z)-(.7 if z in (zz[0], zz[-1]) else 0), z) for z in zz]+[(xe(z1), z1)]; o = side(o, sg) if z1 > z0 else o; o = o if sg > 0 else o
            q = [(sg*xe(z0), z0), (sg*(xo(z0)-.8), z0), (sg*xo(z0+.8), z0+.8), (sg*xo(z1-.8), z1-.8), (sg*(xo(z1)-.8), z1), (sg*xe(z1), z1)][::sg]; y = RY_; C.prism(q, y-.12, y-.001, 'grey', top=False); C.prism(q, y-.001, y+.002, 'deck', bottom=False); C.tube([(x, y-.07, z) for x, z in q], .05, 5, 'grey', closed=True); lines_on(C, q, y, h=.95, every=1.5)
            for z in run_(z0+.4, z1-.4, 1.7): u = U(z); C.front([(sg*(E(sg, z)-2.6), u), (sg*(E(sg, z)-.1), u), (sg*(E(sg, z)-.1), y-.1), (sg*(xo(z)-.3), y-.1), (sg*(xo(z)-.3), y-.34), (sg*(E(sg, z)-.3), y-1.0), (sg*(E(sg, z)-.75), y-.8), (sg*(E(sg, z)-1.0), u-.6)][::sg], .08, z, mat='grey')
            [C.locker(sg*(E(sg, z)+.05), y, z, 1.2, .8, .5, sg*pi/2, 'grey') for z in (z0+3.7, z1-3.7)]; [C.lathe([(1.0, 0), (1.0, .03), (0, .03)], sg*rkx(sg, z), y, z, 'y', 28, 'grey') for z in RK if z0 < z < z1]
        for s, z in LAMPED:                                                          # her searchlights in their wells in the walk
            if s != sg: continue
            x = E(sg, z)+1.7; v = GAL(z)-.35; cup(C, sg, x, v, z, 1.7, 1.5, XW(z, 11)); lines_on(C, [(sg*(x+1.62*math.cos(a)), z+1.62*math.sin(a)) for a in [lerp(-2.1, 2.1, i/14) for i in range(15)]][::sg], v, every=.9); LAMPS.append((sg*x, v+.02, z, sg))
        for s, z in DIRS:                                                            # her port high-angle directors, on drums at her deck's edge
            if s != sg: continue
            x = E(sg, z)+2.3; v = GAL(z)+.42; cup(D, sg, x, v, z, 1.95, 1.9, XW(z, 11)); ha_director(D, sg*x, v+.05, z, sg*pi/2); lines_on(D, [(sg*(x+1.85*math.cos(a)), z+1.85*math.sin(a)) for a in [lerp(-1.6, 1.6, i/14) for i in range(15)]][::sg], v, every=1.0, h=.8)


# ---- the platforms of her 12.7 cm on their brackets ------------------------------------------------------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); A.crease = 40; out.append(A); B = P('Sponson_Gear'); out.append(B)
    for sg in (1, -1):
        for x, z in HAG[sg]:
            v = HY; w = min(XW(z-HR, v), XW(z, v), XW(z+HR, v)); o = [(x+HR*math.cos(a), z+HR*math.sin(a)) for a in [lerp(-pi/2, pi/2, i/20) for i in range(21)]]; o = [(XW(z-HR, v)-.04, z-HR), (lerp(w, x, .5), z-HR)]+o+[(lerp(w, x, .5), z+HR), (XW(z+HR, v)-.04, z+HR)]; n = len(o); s = side(o, sg)
            R = [[(sg*a, v, b) for a, b in o], [(sg*a, v-.45, b) for a, b in o]]
            for t in (.25, .5, .75, 1.0): R.append([(sg*lerp(a, min(a, w+(x-w)*.78), t), v-.45-1.15*t, z+(b-z)*lerp(1, .3, t**.8)) for a, b in o])                       # drawn in under it to the head of its bracket
            V = [q for r in R for q in r]; A.add(V, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j)[::1 if sg > 0 else -1] for i in range(len(R)-1) for j in range(n-1)], 'grey'); A.prism(s, v-.06, v, 'deck', bottom=False)
            # the bracket: a box as broad as a man is long, down to a point on her side
            xo = w+(x-w)*.78; HL = L.half; X0 = lambda y: XW(z, y) if y > FY(z) else HL(z, y); lv = [(v-1.45, xo), (8.6, lerp(xo, X0(8), .42)), (7.2, lerp(xo, X0(7), .66)), (5.3, HL(z, 5.3)-.02)]; wd = [.95, .95, .95, .0]
            pts = [[(sg*(X0(y)-.1), y, z-d), (sg*x_, y, z-d), (sg*x_, y, z+d), (sg*(X0(y)-.1), y, z+d)] for (y, x_), d in zip(lv, wd)]; V = [q for r in pts for q in r]; A.add(V, [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4)[::1 if sg > 0 else -1] for i in range(3) for j in range(3)], 'grey')
            for j in (1, 2): A.tube([r[j] for r in pts], .04, 5, 'grey')
            for i in (1, 2): A.tube(pts[i], .03, 5, 'grey')
            for e in (-1.9, 1.9): A.front([(sg*(w-.04), v-.5), (sg*(xo+.4), v-.5), (sg*(xo+.3), v-.75), (sg*(w-.04), v-2.6)][::sg], .07, z+e, mat='grey'); [A.lathe([(r, -.05), (r, .05), (0, .05)], sg*lerp(w, xo, t), v-lerp(1.4, .85, t), z+e, 'z', 14, 'dark') for r, t in ((.26, .25), (.18, .62))]
            A.tube([(a+sg*.02, b, c) for a, b, c in R[0]], .06, 6, 'grey'); A.tube([(a+sg*.01, b, c) for a, b, c in R[1]], .04, 5, 'grey')
            shield(B, side([(a, z+(b-z)*.985) for a, b in o[1:-1]], sg), v-.02, v+.62, every=1.1); q = side([(a-.06, z+(b-z)*.97) for a, b in o[1:-1]], sg); B.tube([(a, v+1.05, b) for a, b in q], .02, 5, 'rail'); [B.rod((a, v+.6, b), (a, v+1.05, b), .018, 4, 'rail') for a, b in q[::2]]
            B.lathe([(1.95, 0), (1.95, .03), (1.7, .05), (0, .05)], sg*x, v, z, 'y', 44, 'grey')
            for d in (-1, 1): dr(B, sg, z+d*2.35, v+.1, XW, .72, 1.58); B.push(on(sg, z+d*1.05, v, XW)); B.locker(0, 0, .28, 1.4, 1.1, .5, 0, 'grey'); B.pop(); fuze_box(B, sg*(x+1.75), v, z+d*2.25); B.locker(sg*(w+1.2), v, z+d*2.72, 1.2, .7, .42, 0 if d < 0 else pi, 'grey')
            phone(B, sg*(XW(z+1.7, v+1.3)), v+1.3, z+1.7, sg*pi/2)


# ---- the great sponson her island stands out on ----------------------------------------------------------------------------------------------------------------------------
XO = 26.0; Z0, Z1 = -18.0, 17.8; ZS0, ZS1 = -23.8, 25.8                                        # its outer face; its ends; how far the island's deck runs beyond them
def sponson(out):
    A = P('Island_Sponson'); A.crease = 36; out.append(A); B = P('Sponson_Fittings'); out.append(B); HL = L.half
    foot = lambda z: 8.0-5.05*(lambda t: t*t*(3-2*t))(max(0, min(1, (z-Z0)/4.6, (Z1-z)/3.4)))
    zs = run_(Z0, Z1, 1.2); prof = lambda z: [(lerp(HL(z, foot(z))-.06, XO, t), lerp(foot(z), 8.1, t)) for t in [i/5 for i in range(6)]]+[(XO, 10.2), (XO, 12.3), (XO, FD-.55)]
    n = 9; V = [(-x, y, z) for z in zs for x, y in prof(z)]; A.add(V, [(i*n+k, i*n+k+1, (i+1)*n+k+1, (i+1)*n+k) for i in range(len(zs)-1) for k in range(n-1)], 'grey')
    for z, d in ((Z0, -1), (Z1, 1)): w = lambda y: (HL(z, y) if y < FY(z) else XW(z, y))-.08; o = [(-w(8.0), 8.0), (-XO, 8.1), (-XO, FD-.3), (-w(13), FD-.3), (-w(10.4), 10.4)]; A.front(o[::-1], .06, z-d*.03, mat='grey'); A.tube([(x, y, z) for x, y in o[:4]], .06, 6, 'grey')
    A.tube([(-XO-.01, 8.1, z) for z in zs], .055, 6, 'grey'); [A.tube([(-XO-.008, y, z) for z in zs], .028, 4, 'grey') for y in (9.4, 10.55, 12.5, 13.4)]; A.tube([(-(HL(z, foot(z))+.02), foot(z), z) for z in zs], .05, 6, 'grey')
    for i in range(3, len(zs)-3, 3): A.tube([(-x-.008, y, zs[i]) for x, y in prof(zs[i])], .02, 4, 'grey')
    # the round-cornered openings along it, their coamings, what one sees inside them
    for a, b in ((-2.8, .4), (1.4, 4.5), (6.1, 9.1), (12.9, 15.9), (-8.4, -5.6)):
        m, h, y = (a+b)/2, (b-a)/2, 11.5; c = .42; o = [(m+sx*(h-c)+c*math.cos(t), y+sy*(.86-c)+c*math.sin(t)) for sx, sy, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for t in [t0+pi/2*k/5 for k in range(6)]]
        B.add([(-XO-.02, y_, z_) for z_, y_ in o], [tuple(range(len(o)))], 'black'); B.tube([(-XO-.05, y_, z_) for z_, y_ in o], .07, 7, 'grey', closed=True); [B.tube([(-XO-.05, y-.8, m+e), (-XO-.05, y+.8, m+e)], .035, 5, 'grey') for e in (-h/3, h/3)]; [B.tube([(-XO-.05, y+e, a+.05), (-XO-.05, y+e, b-.05)], .02, 4, 'rail') for e in (-.42, -.1)]; B.cube(.12, .05, 2*h+.3, -XO-.07, y+1.02, m, 'grey')
    for i, z in enumerate(run_(-14.6, 15.2, 1.65)):
        if i % 6 != 4 and all(abs(z-q) > .5 for q in (-16.6, -4.2, 5.3, 16.8)): B.port(-XO, 8.85, z, 'x-', .15)
    for z, y in ((-12.4, 9.7), (10.9, 11.0)): B.door(-XO, y, z, 'x-', .74, 1.62); B.slab(-XO-.75, -XO, y-.1, y-.04, z-.7, z+.7, 'dark'); [B.beam((-XO-.7, y-.1, z+e), (-XO, y-.75, z+e), .06, .08, 'grey') for e in (-.6, .6)]; B.tube([(-XO-.72, y-.05, z-.66), (-XO-.72, y+.95, z-.66), (-XO-.72, y+.95, z+.66), (-XO-.72, y-.05, z+.66)], .02, 5, 'rail')
    for z in (-16.6, -4.2, 5.3, 16.8): B.tube([(-XO-.09, 14.1, z), (-XO-.09, 8.2, z), (-lerp(HL(z, foot(z)), XO, .9)-.1, 7.6, z)], .055, 6, 'grey'); [B.cube(.16, .07, .3, -XO-.06, y, z, 'grey') for y in (9.0, 11.0, 13.0)]
    for z in (.9, -10.4): [B.tube([(-XO, y, z-.2), (-XO-.13, y, z-.2), (-XO-.13, y, z+.2), (-XO, y, z+.2)], .016, 4, 'rail') for y in run_(8.5, 14.2, .36)]
    for z in run_(Z0+1.4, Z1-1.4, 3.9): B.push(T(-XO-.02, 13.9, z) @ RY(-pi/2)); (jbox(B, 0, 0, 0, 0, .3, .38, .5) if int(z*3) % 2 else B.box(.5, .16, .1, 0, 0, .04, .02, 'dark')); B.pop()
    # the deck her island stands on, run on fore and aft of it past the end of the sponson
    o = [(-18.3, ZS0), (-18.3, ZS1), (-24.6, ZS1), (-XO-.02, Z1+2.2), (-XO-.02, Z0-2.0), (-24.8, ZS0)]; A.prism(o[::-1], FD-.55, FD-.004, 'grey', top=False); A.prism(o[::-1], FD-.006, BR, 'deck', bottom=False); A.tube([(x, FD-.1, z) for x, z in o[1:]+o[:1]], .075, 6, 'grey')
    A.prism([(-17.4, ZS0-.9), (-19.4, ZS0-.9), (-19.4, ZS1+.9), (-17.4, ZS1+.9)][::-1], FD-.35, FD-.06, 'deck')                        # her deck runs on under the edge of the runway, so no slit shows between the two
    for z in (-22.8, -20.4, 19.6, 21.8, 24.6): w = XW(z, 12); e = 24.0 if abs(z) > 22 else 25.4; A.front([(-(w-.05), FD-.55), (-e, FD-.55), (-e, FD-.9), (-lerp(e, w, .5), FD-1.7), (-(w-.05), FD-4.2)][::-1], .08, z, mat='grey'); [A.lathe([(r, -.05), (r, .05), (0, .05)], -lerp(w, e, t), FD-lerp(1.9, .95, t), z, 'z', 14, 'dark') for r, t in ((.4, .22), (.28, .55))]
    r_ = [(-24.75, ZS0+.1), (-XO+.05, Z0-1.9)]; lines_on(B, r_, BR, every=1.3); lines_on(B, [(-XO+.05, Z1+2.1), (-24.55, ZS1-.1), (-20.4, ZS1-.1)], BR, every=1.4); lines_on(B, [(-20.4, ZS0+.1), (-24.75, ZS0+.1)][::1], BR, every=1.4)
    # the two platforms for light guns that hang outside it, on their struts and brackets
    for y, z0, z1, xo in ((13.45, -18.6, -8.0, 30.2), (15.9, 3.0, 12.4, 30.0)):
        o = [(-XO+.02, z0), (-(xo-1.2), z0), (-xo, z0+1.2), (-xo, z1-1.2), (-(xo-1.2), z1), (-XO+.02, z1)]; q = o[::-1]; B.prism(q, y-.12, y-.001, 'grey', top=False); B.prism(q, y-.001, y+.002, 'deck', bottom=False); shield(B, q, y-.12, y+1.05, every=1.0); plated(B, q, y-.06, y+.98, 1.4); B.tube([(x, y-.07, z) for x, z in o], .055, 5, 'grey')
        for z in run_(z0+.9, z1-.9, 1.75): B.front([(-(XO-.03), y-.12), (-(xo-.4), y-.12), (-(xo-.4), y-.4), (-(XO+1.2), y-1.0), (-(XO-.03), min(y-2.9, FD-.7))][::-1], .07, z, mat='grey')
        for z in (z0+2.7, z1-2.5): B.tube([(-(xo-.7), y-.15, z), (-(xo-.7), y-1.6, z), (-(XO+.1), 9.6, z)], .12, 9, 'grey')
        if y > FD: B.wall([(-XO+.02, z1), (-XO+.02, z0)], FD-.6, y-.05, .05, 'grey')
    for x, v, z in AI: B.lathe([(1.0, 0), (1.0, .03), (0, .03)], -x, v, z, 'y', 28, 'grey')
    for x, z in ((26.6, -13.3), (26.6, 7.6), (28.0, -18.0), (28.0, 11.8)): B.locker(-x, 13.45 if z < 0 else 15.9, z, 1.1, .8, .42, 0 if z < 0 else pi, 'grey') if abs(z) > 11 and x > 27 else B.locker(-x, 13.45 if z < 0 else 15.9, z, 1.3, .8, .42, pi/2, 'grey')
    # and the single tub at the fore end of its deck, the sight in its cup abreast the funnel
    x, v, z, _ = 24.6, 13.45, 27.6, 0; cup(B, -1, x, v, z, 1.75, 1.4, XW(z, 11)); q = [(-(x+1.75*math.cos(a)), z+1.75*math.sin(a)) for a in [lerp(-pi+.62, pi-.62, i/24) for i in range(25)]][::-1]; shield(B, q, v-.05, v+1.02, every=.95); B.slab(-23.2, -19.4, v-.06, v, 26.6, 28.6, 'dark'); lines_on(B, [(-19.6, 28.55), (-23.0, 28.55)], v, every=1.2)
    x, v, z = 27.4, 16.2, -4.4; B.prism(ring_of(-x, z, 1.3, n=24), v-.1, v-.001, 'grey', top=False); B.prism(ring_of(-x, z, 1.3, n=24), v-.001, v+.002, 'deck', bottom=False); shield(B, [(-(x+1.3*math.cos(a)), z+1.3*math.sin(a)) for a in [lerp(-2.4, 2.4, i/22) for i in range(23)]][::-1], v-.1, v+1.1, every=.9); sight95(B, -x, v, z, -pi/2); [B.front([(-(XO-.8), v-.1), (-(x+.7), v-.1), (-(x+.6), v-.35), (-(XO-.03), v-1.9), (-(XO-.8), v-1.9)][::-1], .07, z+e, mat='grey') for e in (-.7, .7)]


# ---- her island -------------------------------------------------------------------------------------------------------------------------------------
def rows(B, w, v, zs, r=.17, sg=(1, -1)): [B.port(XI+s*w, v, z, 'x+' if s > 0 else 'x-', r) for s in sg for z in zs]
def island(out):
    B = P('Island'); B.crease = 40; out.append(B); w = 3.2; za, zf = -15.2, 13.3; o = isl(w, za, zf, 1.6, 1.9); YR = S4-.35
    B.prism(o, BR, YR, 'grey', bottom=False, top=False); B.prism(o, YR-.06, YR, 'deck', bottom=False); B.tube([(x, BR+.05, z) for x, z in o], .05, 5, 'grey', closed=True); B.tube([(x, YR-.04, z) for x, z in outset(o, .02, True)], .05, 6, 'grey', closed=True)
    for v, r in ((S1, .035), (S2, .035), (S3-.1, .035), (BR+1.35, .018), (S1+1.25, .018), (S2+1.15, .018), (S3+1.1, .018)): B.tube([(x, v, z) for x, z in outset(o, .012, True)], r, 5, 'grey', closed=True)
    for z in run_(za+2.1, zf-2.4, 2.3): [B.tube([(XI+s*(w+.008), a, z), (XI+s*(w+.008), b, z)], .016, 4, 'grey') for s in (1, -1) for a, b in ((BR+.1, S1-.05), (S1+.05, S2-.05), (S2+.05, S3-.15), (S3, YR-.1))]
    for sg, X in ((1, 'x+'), (-1, 'x-')):
        x = XI+sg*w
        for z, v in ((-12.6, BR), (-3.4, BR), (6.0, BR), (10.6, BR), (-9.0, S1), (2.6, S1), (9.2, S1), (-13.4, S2), (-1.6, S2), (-11.8, S3)):
            if sg < 0 and v == BR and z in (6.0, 10.6): continue
            B.door(x, v+.14, z, X, .74, 1.66)
            if v > BR and sg > 0: B.slab(*sorted((x, x+.95)), v+.0, v+.07, z-.95, z+.95, 'dark'); [B.beam((x+.88, v+.02, z+e), (x, v-.75, z+e), .06, .08, 'grey') for e in (-.8, .8)]; lines_on(B, [(x+.9, z-.92), (x+.9, z+.92)], v+.07, h=.95, every=.92)
        rows(B, w, BR+1.6, (-10.4, -8.9, -7.4, -.6, .9, 2.4, 8.2), .17, (sg,)); rows(B, w, S1+1.4, (-13.2, -11.6, -5.8, -4.3, -1.0, .5, 5.0, 6.5), .17, (sg,)); rows(B, w, S2+1.35, (-10.8, -9.3, -7.0, -5.5, 1.2, 2.7, 5.2, 7.0, 8.8), .17, (sg,)); rows(B, w, S3+1.3, (-13.8, -9.2, -7.6), .17, (sg,))
        for z, v, wd, h in ((-6.0, BR+1.5, 1.5, 1.0), (4.4, BR+1.5, 1.2, .9), (-7.4, S1+1.3, 1.3, .9), (-3.6, S2+1.3, 1.3, .9), (-4.2, S3+1.2, 1.5, .9), (-1.6, S3+1.2, 1.5, .9)):                             # louvres of her fan rooms
            B.push(T(x, v, z) @ RY(sg*pi/2)); B.box(wd, h, .12, 0, 0, .04, .03, 'grey'); [B.cube(wd-.18, .05, .05, 0, -h/2+.12+.115*k, .115, 'dark') for k in range(int((h-.14)/.115))]; B.pop()
        for z, v in ((-14.4, BR), (-1.9, BR), (4.0, S1), (-8.2, S2), (10.4, S1), (-13.0, S1)): B.push(T(x, v+1.0, z) @ RY(sg*pi/2)); jbox(B, 0, 0, 0, 0, .32, .4, .6); B.pop()
        for z, a, b in ((-11.2, BR, YR), (-2.5, BR, YR), (-2.22, BR, YR), (7.6, BR, S3-.4), (11.7, BR, S3-.5)): B.tube([(x+sg*.08, a+.1, z), (x+sg*.08, b-.1, z)], .055, 6, 'grey'); [B.cube(.14, .07, .3, x+sg*.05, y, z, 'grey') for y in run_(a+.7, b-.6, 1.6)]
        hosereel(B, x+sg*.4, BR, 3.0, sg*pi/2, .3, .45) if sg > 0 else None; extinguisher(B, x+sg*.02, BR+1.0, 7.0, sg*pi/2); phone(B, x+sg*.02, BR+1.3, -4.4, sg*pi/2); lamp_(B, x, BR+1.95, -3.4, sg*pi/2); lamp_(B, x, BR+1.95, -12.6, sg*pi/2); valve(B, x+sg*.04, S1+1.1, 8.2, sg*pi/2); [B.locker(x+sg*.28, BR, z, 1.2, .9, .45, sg*pi/2, 'grey') for z in (-9.6, .8)] if sg > 0 else None
    # rungs and a raft or two on her inboard side
    B.rungs(XI+w, BR+.3, S3-.3, 12.2-1.6, 'x+', .42, .34, .12) if False else B.rungs(XI+w, BR+.3, YR+.5, -14.3, 'x+', .42, .34, .12)
    for z, v in ((-6.0, S2+1.2), (3.9, S2+1.3)): B.push(T(XI+w, v, z) @ RY(pi/2)); B.push(RX(pi/2)); raft_flat(B, 0, .18, 0, 2.2, 1.15, .16); B.pop(); [B.beam((e, -.66, 0), (e, -.66, .42), .06, .08, 'grey') for e in (-.7, .7)]; B.pop()
    # the low block abaft it with a lamp on its roof
    q = [(XI+2.7, -17.7), (XI+2.7, za+.1), (XI-2.7, za+.1), (XI-2.7, -17.7)]; y = BR+3.9; B.prism(q, BR, y, 'grey', bottom=False, top=False); B.prism(outset(q, .12, True), y-.08, y, 'deck'); r = [(XI-2.65, za+.1), (XI-2.65, -17.65), (XI+2.65, -17.65), (XI+2.65, za+.1)]; lines_on(B, r, y, every=1.2); lamp60(B, XI+1.6, y, -16.7, pi*.75); lamp60(B, XI-1.6, y, -16.7, -pi*.75); B.locker(XI, y, -15.6, 1.4, .9, .45, pi, 'grey')
    B.push(T(XI, BR, -17.7) @ RY(pi)); B.door(-1.2, .14, 0, 'z+', .74, 1.66); B.port(.4, 1.6, 0, 'z+', .17); B.port(1.6, 1.6, 0, 'z+', .17); B.port(-1.2, 3.0, 0, 'z+', .17); B.port(1.0, 3.0, 0, 'z+', .17); B.pop(); [B.tube([(x_, v, z) for x_, z in outset(q, .012, True)], .025, 4, 'grey', closed=True) for v in (BR+1.35, S1)]
    for x_, z in ((XI-3.5, -8.0), (XI-3.5, 1.4)): B.tube([(x_, BR, z), (x_, BR+1.1, z)], .16, 12, 'grey'); B.lathe([(.16, 0), (.3, .12), (.3, .34), (.1, .5), (0, .5)], x_, BR+1.05, z, 'y', 16, 'grey')
    B.push(T(XI, 0, za) @ RY(pi)); [B.door(q*1.9, y+.12, 0, 'z+', .72, 1.6) for q, y in ((1, BR+3.9), (-1, S3))]; [B.port(x_, y, 0, 'z+', .17) for x_, y in ((-2.0, S2+1.3), (-.6, S2+1.3), (.3, S3+1.3), (1.8, S3+1.3), (.4, S1+2.0+.05))]; B.box(1.6, 1.0, .12, -.2, S2+2.9, .04, .03, 'grey'); [B.cube(1.42, .05, .05, -.2, S2+2.5+.115*k, .115, 'dark') for k in range(8)]
    B.slab(-2.7, -1.0, S3-.03, S3+.05, .02, .95, 'dark'); lines_on(B, [(-2.65, .9), (-1.05, .9)], S3+.05, every=.8); B.rungs(2.75, BR+4.1, YR+.5, 0, 'z+', .4, .34, .12) if False else None; B.pop()
    # the block before it: rounded forward, lookouts' glasses and a rangefinder on its roof behind their bulwark
    p = isl(2.75, zf-.6, 17.7, 1.9, 1.3); y = BR+6.3; B.prism(p, BR, y, 'grey', bottom=False, top=False); f = isl(3.0, zf+.05, 18.0, 2.0, 1.35); B.prism(f, y-.1, y-.001, 'grey', top=False); B.prism(f, y-.001, y+.002, 'deck', bottom=False); g = [t for t in f if t[1] > zf]; shield(B, g, y-.1, y+1.1, every=.9); plated(B, g, y-.05, y+1.02, 1.15); windscreen(B, g[1:-1], y+1.1)
    [B.tube([(x_, v, z) for x_, z in outset(p, .012, True)], .028, 5, 'grey', closed=True) for v in (BR+.05, S1, S2)]; rf15(B, XI, y, 16.6, 0, 2.0); [glasses(B, XI+s*2.0, y, 15.8, s*.9) for s in (-1, 1)]; [voicepipes(B, XI+s*.9, y, 17.2, 0, 2, 1.0) for s in (-1, 1)]
    for s, X in ((1, 'x+'), (-1, 'x-')): B.door(XI+s*2.75, BR+.14, 14.6, X, .74, 1.66); [B.port(XI+s*2.75, v, z, X, .17) for v in (BR+1.6, S1+1.4) for z in (15.6,)]; B.port(XI+s*2.75, S1+1.4, 14.2, X, .17)
    [B.port(XI+x_, v, 17.7, 'z+', .17) for x_ in (-.7, .7) for v in (BR+1.6, S1+1.4, S2+.7)]
    # her two high-angle directors on their towers at the island's ends, the air search set on the after one
    for z, h, a in ((21.0, 2.35, 0), (-20.6, 1.55, pi)):
        v = BR+h; B.lathe([(1.62, -h), (1.62, -.4), (1.95, -.14), (1.95, 0), (0, 0)], XI, v, z, 'y', 44, 'grey'); [B.ring(1.63, .025, XI, BR+q, z, 'y', 44, 5, 'grey') for q in (.08, h*.55)]; ha_director(B, XI, v+.02, z, a); lines_on(B, ring_of(XI, z, 1.86, a+.9, a+2*pi-.9, 22) if a == 0 else ring_of(XI, z, 1.86, .9+pi, 2*pi-.9+pi, 22), v, h=.85, every=1.1)
        with B.at(T(XI, BR, z) @ RY(pi/2 if a == 0 else pi/2)): B.door(0, .12, 1.6, 'z+', .62, 1.5 if h > 2 else 1.2)
        for q in (-.7, .7): B.port(XI+q*0, BR+h*.6, z, 'z+', .01) if False else None
    B.beam((XI, BR+1.55+2.2, -20.6), (XI, BR+1.55+2.7, -20.6), .3, .3, 'grey'); radar21(B, XI, BR+4.2, -20.9, 3.2, 1.6, pi)
    x_, z = XI+.2, 24.4; B.push(T(x_, BR+1.22, z)); B.lathe([(0, -.95), (1.15, -.95), (1.15, .7), (1.05, .8), (.94, .82), (.94, .68), (.5, .64), (.5, .78), (.42, .8), (.4, .7), (0, .7)], ax='z', seg=40, mat='grey'); B.lathe([(.39, .71), (0, .715)], ax='z', seg=26, mat='glass'); [B.ring(1.16, .03, 0, 0, e, 'z', 40, 5, 'grey') for e in (-.8, -.1, .55)]                   # a searchlight in its round shelter, slats over it
    for i in range(32): a = 2*pi*i/32; B.rod((.53*math.cos(a), .53*math.sin(a), .69), (.92*math.cos(a), .92*math.sin(a), .73), .025, 5, 'wood')
    B.cube(2.2, .5, 1.6, 0, -1.22, -.1, 'grey'); B.pop(); loop_(B, XI-1.9, BR, 23.6, .42, .9, .4); loop_(B, XI+2.4, BR, -21.8, .4, .9, .9)


def compass_bridge(out):
    B = P('Compass_Bridge'); B.crease = 40; out.append(B); w = 3.95; zb, zf = 1.0, 14.35; o = isl(w, zb, zf, 2.3, 2.1); full = isl(w, -.6, zf, 2.3, 2.1)
    B.prism(full, S3-.1, S3-.001, 'grey', top=False); B.prism(full, S3-.001, S3+.002, 'deck', bottom=False); B.tube([(x, S3-.06, z) for x, z in full], .055, 5, 'grey')
    for sg in (1, -1): [bracket(B, (XI+sg*3.18, z), (XI+sg*(w-.08), z), S3-.1, .85, .05) for z in run_(.2, 11.6, 1.5)]
    [bracket(B, (XI+x, 13.2), (XI+x*1.1, zf-.1), S3-.1, .8, .05) for x in (-1.6, -.55, .55, 1.6)]
    B.wall(o, S3-.1, S4-.08, .05); plating(B, o, S3+.02, S3+1.12, 1.3, (S3+.55,)); windows(B, o, S3+1.62, .84, .7, .74, .22); [B.tube([(x, v, z) for x, z in outset(o, .02)], .035, 5, 'grey') for v in (S3+1.18, S3+2.1)]
    B.wall([(XI-w, zb), (XI+w, zb)], S3-.05, S4-.08, .05); B.push(T(XI, S3, zb) @ RY(pi)); [B.door(q*3.55, .13, 0, 'z+', .62, 1.62) for q in (-1, 1)]; B.pop()
    B.wall(isl(w-.55, 12.6, zf-.5, 2.0, 1.9), BR+6.25, S3-.09, .05); [B.port(XI+q, BR+6.72, zf-.5, 'z+', .13) for q in (-1.1, 0, 1.1)]                          # the trunk under its fore end, down to the roof before it
    # the open wings abaft it, their dodgers, lamps, glasses; her sidelights; the signal lamps' own wings
    for sg in (1, -1):
        q = [(XI+sg*w, -.6), (XI+sg*w, zb)]; q = q if sg > 0 else q[::-1]; shield(B, q, S3-.1, S3+1.1, every=.8); B.wall([(XI+sg*3.2, -.6), (XI+sg*w, -.6)][::-1 if sg > 0 else 1][::-1], S3-.1, S3+1.1, .04)
        for z_, t_ in ((zb, S4-.1), (-.6, S3+1.12)): B.beam((XI+sg*(w-.01), S3-.12, z_), (XI+sg*(w-.01), t_, z_), .12, .12, 'grey')                                 # the posts at its corners
        B.beam((XI+sg*3.15, S3-.06, -.6), (XI+sg*w, S3-.06, -.6), .13, .13, 'grey')
        x, z = XI+sg*(w+1.0), 5.2; p = [(XI+sg*w, z-1.4), (x+sg*.2, z-1.4), (x+sg*.8, z-.7), (x+sg*.8, z+.7), (x+sg*.2, z+1.4), (XI+sg*w, z+1.4)]; p_ = p if sg > 0 else p[::-1]; v = S3-.05; B.prism(p_, v-.09, v-.001, 'grey', top=False); B.prism(p_, v-.001, v+.002, 'deck', bottom=False); shield(B, p_, v-.09, v+1.05, every=.8); plated(B, p_, v-.04, v+1.0, .9); lamp60(B, x-sg*.05, v, z-.4, sg*pi/2); glasses(B, x+sg*.1, v, z+.7, sg*pi/2); [bracket(B, (XI+sg*3.2, z+e), (x+sg*.4, z+e), v-.09, 1.5, .05) for e in (-1.0, 0, 1.0)]
        B.box(.08, .36, .62, XI+sg*(w+.36), S3+.75, 10.0, .02, 'grey'); B.beam((XI+sg*w, S3+.66, 10.0), (XI+sg*(w+.36), S3+.66, 10.0), .08, .1, 'grey'); B.lathe([(.15, 0), (.15, .05), (0, .06)], XI+sg*(w+.41), S3+.75, 10.0, 'x' if sg > 0 else '-x', 12, 'red' if sg > 0 else 'dark')
    # its roof, the open bridge's floor, standing out over the windows
    r = isl(w+.3, zb-.4, zf+.32, 2.45, 2.2); B.prism(r, S4-.12, S4-.001, 'grey', top=False); B.prism(r, S4-.001, S4+.002, 'deck', bottom=False); B.tube([(x, S4-.06, z) for x, z in r], .055, 5, 'grey', closed=True)


def island_top(out):
    B = P('Island_Top'); out.append(B); w = 4.25; r = isl(w, .6, 14.67, 2.45, 2.2); shield(B, r, S4-.12, S4+1.12, every=.95); plated(B, r, S4-.06, S4+1.05, 1.3); windscreen(B, [q for q in r if q[1] > 5], S4+1.12)
    [B.wall([(XI+a, .6), (XI+b, .6)], S4-.12, S4+1.12, .04) for a, b in ((-w, -3.4), (-2.3, 2.3), (3.4, w))]; YR = S4-.35
    # her high-angle director and the air search set over it, sights, glasses, the flag lockers
    z = 8.6; v = S4+1.25; B.lathe([(1.4, -1.25), (1.4, -.3), (1.72, -.12), (1.72, 0), (0, 0)], XI, v, z, 'y', 44, 'grey'); B.push(T(XI, S4+.1, z) @ RY(pi)); B.door(0, 0, 1.38, 'z+', .56, .98); B.pop(); ha_director(B, XI, v+.02, z, 0); B.beam((XI, v+2.2, z-.3), (XI, v+2.75, z-.3), .28, .28, 'grey'); radar21(B, XI, v+2.6, z-.1, 3.3, 1.7, 0)
    rf15(B, XI, S4, 13.4, 0, 2.2); [sight95(B, XI+s*3.0, S4, 10.8, s*1.1) for s in (-1, 1)]; [glasses(B, XI+s*q, S4, z_, s*a) for s in (-1, 1) for q, z_, a in ((1.7, 13.2, .4), (3.5, 7.4, pi/2), (3.5, 5.6, 1.8))]; pelorus(B, XI, S4, 11.7); [voicepipes(B, XI+s*.9, S4, 12.9, 0, 3, 1.0) for s in (-1, 1)]; duckboard(B, XI, S4, 12.3, 3.2, .9); [stand_box(B, XI+s*3.6, S4, 3.2, s*pi/2, 0) for s in (-1, 1)]; [flagbag(B, XI+s*1.5, S4, 1.1, 1.6) for s in (-1, 1)]; horn22(B, XI+2.6, S4+1.0, 13.0, .5); B.box(.8, 1.0, .8, XI+2.6, S4+.5, 13.0, .03, 'grey'); horn22(B, XI-2.6, S4+1.0, 13.0, -.5); B.box(.8, 1.0, .8, XI-2.6, S4+.5, 13.0, .03, 'grey')
    [B.stairs((XI+s*2.85, YR, -.9), (XI+s*2.85, S4, .65), .6) if False else None for s in (-1, 1)]; [B.box(.98, .17, .5, XI+s*2.85, YR+.09, .3, .02, 'grey') for s in (-1, 1)]
    # the tripod between the bridge and her funnel: its yards, the ladder aerials on it, the lamps up it
    zm = 3.6; H = 38.4; Y = 32.4; B.tube([(XI, S4-.1, zm), (XI, Y, zm-.5), (XI, H, zm-1.0)], .24, 14, 'grey') if False else us.pole(B, (XI, S4-.1, zm), (XI, H, zm-1.0), table([(S4, .27), (Y, .2), (H, .08)]), 18)
    for s in (-1, 1): B.tube([(XI+s*1.7, S4-.1, zm-2.2), (XI+s*.16, Y-.4, zm-.6)], .15, 10, 'grey'); [B.rod((XI+s*lerp(1.7, .16, t), lerp(S4-.1, Y-.4, t), lerp(zm-2.2, zm-.6, t)), (XI, lerp(S4-.1, Y-.4, t), lerp(zm, zm-.5, t)), .05, 6, 'grey') for t in (.25, .5, .75)]; [B.rod((XI+s*lerp(1.7, .16, t), lerp(S4-.1, Y-.4, t), lerp(zm-2.2, zm-.6, t)), (XI-s*lerp(1.7, .16, t+.25), lerp(S4-.1, Y-.4, t+.25), lerp(zm-2.2, zm-.6, t+.25)), .03, 5, 'grey') for t in (0, .25, .5)]
    B.prism(ring_of(XI, zm-.55, 1.05, n=20), Y-.08, Y, 'grey'); lines_on(B, ring_of(XI, zm-.55, .98, n=16)+[ring_of(XI, zm-.55, .98, n=16)[0]], Y, h=.9, every=.8); ladder13(B, XI, Y+1.2, zm-.3, 3.8, .9, 0); ladder13(B, XI, Y+1.4, zm-1.1, 3.6, .9, pi)
    for y, h, e in ((Y+4.6, 2.4, -.8), (Y-1.2, 4.2, -.35)):
        B.tube([(XI-h, y+.08, zm+e), (XI, y, zm+e), (XI+h, y+.08, zm+e)], .07, 8, 'grey'); B.box(.42, .34, .42, XI, y, zm+e, .03, 'grey')
        for q in (-1, 1): B.rod((XI+q*h*.8, y+.06, zm+e), (XI, y+1.4, zm+e*1.1), .014, 4, 'rail'); B.lathe([(.08, 0), (.1, .05), (.1, .3), (0, .36)], XI+q*(h-.1), y+.1, zm+e, 'y', 12, 'glass'); [B.cube(.06, .14, .06, XI+q*h*t, y-.06, zm+e, 'dark') for t in (.3, .5, .7, .9)]
    for q in (-1, 1): [B.rod((XI+q*4.2*t, Y-1.24, zm-.35), (XI+q*(1.2+1.2*t), S4+1.0, 1.4), .01, 3, 'rail') for t in (.5, .7, .9)]
    B.lathe([(.13, 0), (.17, .08), (.17, .38), (.08, .48), (0, .5)], XI, H-.1, zm-1.0, 'y', 12, 'glass'); [B.lathe([(.17, 0), (.17, .26), (0, .3)], XI, y, zm-.2, 'y', 12, 'glass') for y in (Y-2.4, Y+.4)]; [B.tube([(XI-.18, y, zm+.02), (XI-.18, y, zm+.3), (XI+.18, y, zm+.3), (XI+.18, y, zm+.02)], .013, 4, 'rail') for y in run_(S4+1.0, Y-.6, .36)]
    # the roof abaft: its rail, the ventilators, the after lookouts' stage
    a, c = [(XI-3.1, -.3), (XI-3.1, -15.1), (XI+3.1, -15.1), (XI+3.1, -.3)], None; lines_on(B, a, YR, every=1.35); [mushroom(B, XI+s*2.5, YR, z_, .3, .85) for s in (-1, 1) for z_ in (-14.3,)]; glasses(B, XI, YR, -14.4, pi); [B.locker(XI+s*1.4, YR, -13.9, 1.0, .8, .42, pi, 'grey') for s in (-1, 1)]; B.tube([(XI+2.4, YR, -13.4), (XI+2.4, YR+4.6, -13.4)], .06, 8, 'grey')


# ---- her funnel, leaning out over her side at twenty-six degrees --------------------------------------------------------------------------------------------------------
LEAN = math.radians(26)
def funnel(out):
    A = P('Funnel'); A.crease = 40; out.append(A); zc, hl, hw = -6.2, 6.45, 2.75; c, s = math.cos(LEAN), math.sin(LEAN); YR = S4-.35; at = lambda t: (22.35+s*t, YR-.9+c*t); N_ = 60
    path = [(*at(t), 1.0) for t in (0, .8, 2.0, 3.4, 4.8, 6.2, 7.6, 9.0, 10.2)]; R = pipe(path, hl, hw, zc, n=N_, sq=.3); A.loft(R, 'grey', caps=False)
    e = lambda t, k: (*at(t), k); M_ = pipe([e(9.4, 1.03), e(9.9, 1.05), e(11.0, 1.1), e(12.0, 1.1), e(12.0, 1.03), e(10.8, .97), e(8.6, .95)], hl, hw, zc, n=N_, sq=.3); A.loft(M_, 'black', caps=False); A.add(M_[-1], [tuple(range(N_))], 'black'); [A.tube([tuple(q) for q in M_[i]], .07, 6, 'black', closed=True) for i in (2, 3)]
    T_ = T(-at(0)[0], at(0)[1], zc) @ RZ(LEAN)                                                 # her funnel's own frame: y up it, x inboard, z along her
    with A.at(T_):
        for z in run_(-5.4, 5.4, 1.2): A.beam((-hw+.15, 11.75, z), (hw-.15, 11.75, z), .06, .22, 'dark')                                              # the grating over its mouth
        for x in (-1.3, 0, 1.3): A.beam((x, 11.72, -hl+.4), (x, 11.72, hl-.4), .06, .18, 'dark')
        A.slab(-hw+.2, hw-.2, 9.0, 11.6, -1.9, -1.8, 'black'); A.slab(-hw+.2, hw-.2, 9.0, 11.6, 1.8, 1.9, 'black')                                                     # the walls between her four uptakes
        # the arched openings low on its outboard side that let the air in round the uptakes, their ribs
        for z in (-2.7, 0, 2.7):
            o = [(z-.95, 2.4), (z+.95, 2.4), (z+.95, 4.2)]+[(z+.95*math.cos(t), 4.2+.75*math.sin(t)) for t in [pi*k/8 for k in range(1, 8)]]+[(z-.95, 4.2)]; A.add([(-hw-.03, y, z_) for z_, y in o], [tuple(range(len(o)))], 'black'); A.tube([(-hw-.05, y, z_) for z_, y in o], .09, 7, 'grey', closed=True); [A.tube([(-hw-.05, y, z-.95), (-hw-.05, y, z+.95)], .03, 5, 'grey') for y in (3.0, 3.6, 4.2)]; A.tube([(-hw-.05, 2.4, z), (-hw-.05, 4.9, z)], .035, 5, 'grey')
        for z in (-4.05, -1.35, 1.35, 4.05): A.tube([(-hw-.09, .7, z), (-hw-.09, 9.4, z)], .09, 8, 'grey')
        # pipes for steam up its fore and after sides, hoops round it, rungs, a siren's stage
        for z, sz in ((hl+.2, 1), (-hl-.2, -1)): [A.tube([(x, .4, z-sz*.1), (x, 11.2, z), (x, 12.6, z)], r, 9, 'grey') for x, r in ((-.7, .15), (-.2, .11), (.35, .15), (.85, .09))]; [A.box(2.1, .1, .34, .1, y, z-sz*.02, .02, 'grey') for y in (2.4, 5.0, 7.6)]; [A.lathe([(r, 0), (r+.05, .1), (r+.05, .24), (0, .24)], x, 12.5, z, 'y', 12, 'black') for x, r in ((-.7, .15), (.35, .15))]
        hx = min(-at(0)[0]*0+(hw*(1-(abs(q_)/hl)**2.6)**(1/2.6)) for q_ in (3.6, 4.02)); [A.tube([(hx-.1, y, 3.6), (hx+.16, y, 3.6), (hx+.16, y, 4.02), (hx-.1, y, 4.02)], .016, 4, 'rail') for y in run_(1.6, 11.0, .37)]
        y = 6.6; o = [(hw-.1, -2.6), (hw+1.1, -2.6), (hw+1.1, 2.6), (hw-.1, 2.6)]; A.prism(o[::-1], y-.08, y, 'dark'); lines_on(A, [(hw+.1, -2.55), (hw+1.05, -2.55), (hw+1.05, 2.55), (hw+.1, 2.55)], y, h=.95, every=1.3); [A.beam((hw+1.0, y-.08, z), (hw-.02, y-1.0, z), .07, .1, 'grey') for z in (-2.3, 0, 2.3)]
        for z in (-1.2, 1.2): A.lathe([(.12, 0), (.12, .3), (.2, .4), (.2, .7), (.32, .95), (.3, .97), (.14, .74), (0, .74)], hw+.5, y+.05, z, 'y', 16, 'brass')
    for i in range(2, 9, 2): m = [tuple(Vector(q)+(Vector(q)-Vector((-path[i][0], path[i][1], q[2]))).normalized()*.02) for q in R[i]]; A.tube(m, .05, 5, 'grey', closed=True)
    for j in range(0, N_, 5): A.tube([tuple(Vector(R[i][j])+(Vector(R[i][j])-Vector((-path[i][0], path[i][1], R[i][j][2]))).normalized()*.01) for i in range(1, len(R))], .02, 4, 'grey')
    q = [(-(at(1.05)[0]+(hw/c+.05)*math.copysign(abs(math.cos(t)), math.cos(t))), YR+.05, zc+(hl+.12)*math.copysign(abs(math.sin(t))**.7, math.sin(t))) for t in [2*pi*j/48 for j in range(48)]]; A.tube(q, .11, 8, 'grey', closed=True)


# ---- her wireless masts, let down over the water for flying ------------------------------------------------------------------------------------------
_lift('akagi', 'wireless_masts', wireless_masts=[("w = XW(z, 17.5)", "w = XW(z, 12)"), ("y0 = FDY(z)-1.15", "y0 = FDY(z)-1.0"), ("y0-3.4)", "y0-2.6)"), ("y0-3.6,", "y0-2.6,")])


# ---- her stern: the open quarterdeck under the after end of her flight deck ----------------------------------------------------------------------------------------------------
def after_deck(out):
    F = P('After_Deck'); out.append(F); Q = P('Stern_Pillars'); Q.crease = 40; out.append(Q); u = lambda x, z: MD(x, z); z = HB-.01; v = FY(HB)
    w0 = L.half(ZB, FY(ZB)); F.front([(-w0+.02, MY(ZB)-.02), (w0-.02, MY(ZB)-.02), (w0-.02, FY(ZB)+.0), (-w0+.02, FY(ZB)+.0)], .06, ZB+.03, mat='grey') if False else F.front([(-L.half(ZB, y)+.02, y) for y in run_(MY(ZB)-.02, FY(ZB), .5)][::-1]+[(L.half(ZB, y)-.02, y) for y in run_(MY(ZB)-.02, FY(ZB), .5)], .06, ZB+.03, mat='grey')
    with F.at(T(0, 0, ZB-.0) @ RY(pi)):                                                    # the face of the step up to her weather deck
        for q in (1, -1): [F.door(q*x, MY(ZB)+.14, 0, 'z+', .76, 1.68) for x in (1.6, 5.4, 9.2)]; [F.port(q*x, 6.9, 0, 'z+', .18) for x in (3.0, 4.2, 7.0, 8.0, 10.8)]; F.locker(q*3.6, MY(ZB), .3, 1.5, .95, .5, 0, 'grey'); hosereel(F, q*7.4, MY(ZB), .6, 0, .42, .66)
    with F.at(T(0, 0, z) @ RY(pi)):                                                      # her hangar's after wall: its roller doors, doors, scuttles, louvres
        for x in (-4.3, 0, 4.3): F.beam((x, v, .06), (x, v+4.3, .06), .2, .16, 'grey')
        F.beam((-4.5, v+4.35, .1), (4.5, v+4.35, .1), .4, .26, 'grey'); [F.tube([(a+.12, v+.14+.22*k, .04), (a+4.18, v+.14+.22*k, .04)], .09, 6, 'grey') for a in (-4.3, 0) for k in range(19)]
        for y in (9.4, 11.3, 12.9): [F.tube([(q*4.6, y, .02), (q*(XW(HB, y)-.02), y, .02)], .035, 5, 'grey') for q in (1, -1)]
        for q in (1, -1):
            for x_, y in ((6.2, v+.12), (10.6, v+.12)): F.door(q*x_, y, 0, 'z+', .76, 1.68)
            for x_, y in ((7.5, 9.0), (8.7, 9.0), (11.8, 9.0), (5.6, 10.9), (7.0, 10.9), (10.4, 10.9), (12.0, 10.9), (5.4, 12.4), (7.2, 12.4), (9.0, 12.4), (10.8, 12.4), (12.6, 12.4)): F.port(q*x_, y, 0, 'z+', .18)
            F.push(T(q*8.7, 11.2, 0)); F.box(1.5, 1.0, .12, 0, 0, .04, .03, 'grey'); [F.cube(1.3, .05, .05, 0, -.4+.115*k, .115, 'dark') for k in range(8)]; F.pop(); F.rungs(q*9.6, v+.4, 13.5, 0, 'z+', .42, .33, .12); F.tube([(q*5.0, v+.1, .07), (q*5.0, 13.6, .07)], .06, 6, 'grey')
    lines_on(F, [(w0-.3, ZB+.12), (3.4, ZB+.12)][::-1][::-1], FY(ZB), every=1.6); lines_on(F, [(-3.4, ZB+.12), (-w0+.3, ZB+.12)], FY(ZB), every=1.6)
    YS = 8.9                                                                           # the light guns' stage over her stern, and the walks to it either side
    for sg in (1, -1):
        for zz, x0, x1, d in APIL: column(Q, (sg*x0, u(x0, zz)-.03, zz), (sg*x1, U(zz)-1.1, zz), .85, d, 2.0); Q.lathe([(.9, 0), (.9, .06), (.6, .14)], sg*x0, u(x0, zz), zz, 'y', 20, 'grey')
        Q.beam((sg*12.2, U(-114)-1.0, -114.8), (sg*10.6, U(-124)-1.0, -124.0), .2, .9, 'grey'); Q.beam((sg*(XT(HB)-.5), U(HB)-.9, HB), (sg*12.2, U(-114)-1.0, -114.8), .2, .9, 'grey')
        xo = lambda z_: lerp(L.half(ZB, FY(ZB))+.2, 7.6, max(0, min(1, (z_+100)/-26))**1.25); q = run_(HB, -126.4, 2.2)
        for a, b in zip(q, q[1:]): wy = lambda z_: lerp(FY(ZB)+.05, YS, min(1, (HB-z_)/4)); V = [(sg*x, y+d, z_) for d in (0, -.09) for x, y, z_ in ((xo(a)-1.3, wy(a), a), (xo(a), wy(a), a), (xo(b), wy(b), b), (xo(b)-1.3, wy(b), b))]; F.add(V, [(0, 1, 2, 3)[::1 if sg > 0 else -1]], 'dark'); F.add(V, [(4, 5, 6, 7)[::-1 if sg > 0 else 1]], 'grey')
        F.tube([(sg*xo(z_), wy(z_)-.05, z_) for z_ in q], .055, 6, 'grey'); F.tube([(sg*(xo(z_)-1.3), wy(z_)-.05, z_) for z_ in q], .055, 6, 'grey'); lines_on(F, side([(xo(z_)-.05, z_) for z_ in q[::-1]], sg), lambda x, z_: wy(z_), every=2.0); [F.tube([(sg*(xo(z_)-.65), wy(z_)-.1, z_), (sg*(L.half(z_, 5.24)-.6), u(5, z_), z_)], .1, 8, 'grey') for z_ in q[2:-1:2]]
        lines_on(F, side([(L.half(z_, MY(z_))-.14, z_) for z_ in [-129.4, -128.6, -127.4]+run_(-126.0, ZB-7.2, 2.1)], sg), lambda x, z_: MY(z_)-.01, every=1.9)
        for z_, w_, r, hh in ((-103.4, 8.0, .38, 1.05), (-111.4, 3.6, .36, 1.0), (-119.6, 6.6, .36, 1.0)): mushroom(F, sg*w_, u(w_, z_), z_, r, hh)
        for z_, w_ in ((-121.0, 8.0), (-107.0, 11.2)): bitt(F, sg*(L.half(z_, 5.24)-1.0), u(w_, z_), z_, -sg*.15, .18, .62, .9); chock(F, sg*(L.half(z_-2.6, 5.24)-.26), MY(z_), z_-2.6, sg*.12, 1.1, .44)
        bitt(F, sg*3.2, u(3, -127.0), -127.0, sg*.5, .17, .58, .86); hosereel(F, sg*5.0, u(5, -112.6), -112.6, 0, .42, .66); F.push(T(sg*2.0, u(2, -128.2), -128.2) @ RY(-sg*.5)); F.lathe([(.36, -.55), (.38, -.5), (.38, .5), (.36, .55), (0, .56)], 0, .55, 0, 'z', 18, 'grey'); F.lathe([(0, -.56), (.36, -.55)], 0, .55, 0, 'z', 18, 'grey'); [F.beam((-.4, .1, k), (.4, .1, k), .08, .2, 'grey') for k in (-.35, .35)]; F.pop()                  # her smoke floats
        F.stairs((sg*4.4, u(4, -122.0), -121.4), (sg*4.4, YS, -125.4), .66)
    h = [(7.6, -125.4), (7.6, -129.6), (6.2, -132.0), (2.4, -133.2)]; o = h+[(-x, z_) for x, z_ in h[::-1]]; gun_stage(F, o[::-1], YS)
    for sg in (1, -1):
        for x0, y0, z0, x1, z1 in ((3.4, 5.24, -128.6, 5.6, -131.2), (1.2, 5.24, -129.6, 1.6, -132.4), (5.6, 5.24, -126.4, 6.8, -128.4)): F.tube([(sg*x0, y0-.05, z0), (sg*x1, YS-.12, z1)], .17, 10, 'grey')
        [F.beam((sg*x, YS-.24, -125.6), (sg*x*.95, YS-.24, -132.6 if x < 3 else -131.6 if x < 6 else -129.4), .09, .26, 'grey') for x in (.8, 2.6, 4.6, 7.0)]; [F.beam((sg*.02, YS-.26, z_), (sg*7.3, YS-.26, z_), .1, .28, 'grey') for z_ in (-127.0, -129.6)]; [F.locker(sg*x, YS+.03, z_, .8, .6, .36, a, 'grey') for x, z_, a in ((2.4, -132.6, 0), (7.1, -126.6, -sg*pi/2))]
    for x, v_, z_, _ in AE[3:]: F.lathe([(1.0, 0), (1.0, .03), (0, .03)], x, v_, z_, 'y', 28, 'grey')
    for z_, w_, l in ((-103.0, 1.0, 1.4), (-120.6, .95, 1.3)): hatch(F, 0, u(0, z_), z_, w_, l)
    F.lathe([(.9, -.03), (.9, .08), (.7, .14), (.54, .28), (.44, .42), (.4, .82), (.46, 1.04), (.66, 1.18), (.66, 1.32), (.52, 1.42), (0, 1.44)], 0, u(0, -124.6), -124.6, 'y', 30, 'grey')
    b = YS; F.tube([(.35, b, -132.9), (.35, b+4.2, -134.6)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], .35, b+4.2, -134.6, 'y', 10, 'grey'); [F.rod((.35+q*.6, b+.0, -131.9), (.35, b+1.8, -133.55), .028, 5, 'grey') for q in (-1, 1)]; F.lathe([(.18, 0), (.18, .3), (0, .36)], 0, 4.4, -129.85, '-z', 14, 'glass')
    # the crane at her starboard quarter, its jib folded along under her deck's edge
    sg = -1; z0, z1 = -99.9, -112.6; xe = E(sg, -108)+.75; a = [Vector((sg*(xe+q), FD-1.35, z0)) for q in (-.32, .32)]; b = [Vector((sg*(xe+q-.6), FD-1.35, z1)) for q in (-.12, .12)]; n = 13
    for c, d in zip(a, b):
        for h0, h1 in ((0, 0), (-.75, -.26)): F.tube([tuple(c+Vector((0, h0, 0))), tuple(d+Vector((0, h1, 0)))], .055, 6, 'grey')
        for i in range(n): s, t = i/n, (i+1)/n; F.rod(tuple(c.lerp(d, s)+Vector((0, lerp(-.75, -.26, s) if i % 2 else 0, 0))), tuple(c.lerp(d, t)+Vector((0, 0 if i % 2 else lerp(-.75, -.26, t), 0))), .026, 4, 'grey')
    for i in range(n+1): t = i/n; F.rod(tuple(a[0].lerp(b[0], t)), tuple(a[1].lerp(b[1], t)), .022, 4, 'grey')
    F.lathe([(.55, -1.8), (.55, .3), (.46, .36), (0, .36)], sg*(xe-.05), FD-1.5, z0+.8, 'y', 22, 'grey'); [F.beam((sg*(E(sg, z_)-.6), U(z_)-.2, z_), (sg*(xe+.2), U(z_)-.85, z_), .1, .16, 'grey') for z_ in (z0-.5, -104.0, -108.4, z1+.5)]; F.front([(sg*(E(sg, z0)-1.6), U(z0)), (sg*(xe-.1), FD-3.3), (sg*(xe-.1), FD-1.4)][::sg], .12, z0+.8, mat='grey')


def boats(out):
    B = P('Boats'); out.append(B)
    for x, z, L_, W_, k in ((2.2, -107.4, 11.6, 2.9, 'bee'), (-2.2, -107.4, 11.6, 2.9, 'bee'), (6.0, -108.6, 10.4, 2.7, 'launch'), (-6.0, -108.6, 10.4, 2.7, 'launch')):
        y = MD(x, z); v = y+.55; cradle(B, x, y, z, L_-.4, .55)
        if k == 'bee': seabee(B, x, v, z, L_, W_, 1.5)
        else: us.launch(B, x, v, z, L_, W_, 1.45, cover=x > 0)
    for x in (2.0, -2.0): y = MD(x, -117.0); cradle(B, x, y, -117.0, 6.4, .5); B.whaleboat(x, y+1.05, -117.0, 7.6, 2.1, 1.0, yaw=0, cover=x > 0, gripes=(-2.2, 2.2))


PARTS = [boat_recesses, underwater, on_side, hangar_walls, wall_fittings, recesses, flight_deck, deck_edges, forecastle, gallery, tubs, sponsons, sponson, island, compass_bridge, island_top, funnel, wireless_masts, after_deck, boats]
