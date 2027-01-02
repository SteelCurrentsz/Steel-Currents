"""Steel Currents: Naval Battles. The light carrier Ryujo as she sailed for the Eastern Solomons in August
1942: a cruiser's hull with two hangars stood on it, a flight deck that begins over her bridge's windows
and runs out past her stern, two funnels out of her starboard side that bend down and aft over the water,
four 12.7 cm twins on platforms carried on great tapering trunks, and the twenty-two 25 mm guns she had
been given that spring.

Off the United States Navy's recognition drawing of her of 1935, her side and her plan, which gives where
everything on her stands; and the photographs taken of her: from ahead and from astern at Yokosuka in
June 1933, her flight deck and her funnels as she was finished, under way in September 1934, at anchor in
1936 with a deck added to her forecastle, and from the air in 1938 with her deck's markings. Her sizes,
her lifts and what guns she had are as published. Her lines are in ryujo_lines.py. Metres: x to port, z
ahead of her middle, y over her waterline. The game lays her flight deck's planking, her lifts and her
hangar's insides itself."""
import os, random, re
from ijn import *
from hullform import FT
from ryujo_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; MY = L.main_y; FY = L.upper_y        # her main deck, her forecastle deck
def UPY(z): return FY(z) if z >= ZB else MY(z)


def _lift(name, *fns, **new):
    """The small makers another ship's file already has, on these lines."""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name+'.py')).read()
    for f in fns:
        m = re.search(r'^def '+f+r'\(.*?(?=^\S|\Z)', t, re.S | re.M); s = m.group(0)
        for a, b in new.get(f, ()): assert a in s, (f, a); s = s.replace(a, b)
        exec(compile(s, name+'.py: '+f, 'exec'), globals())


# ---- her flight deck: how high it runs, how broad to port and to starboard; her sides under it ------------------------------------------------
FD = 14.4
FDY = table([(-90, 13.42), (-87.5, 13.84), (-85, 14.16), (-82.5, 14.35), (-80, FD), (-60, FD), (70, FD)])
ES = EP = table([(-90, 9.35), (-76, 10.6), (-62, 11.15), (-46, 11.45), (36, 11.45), (43, 11.0), (54, 9.35), (56, 8.35), (70, 8.3)])
def E(sg, z): return (EP if sg > 0 else ES)(z)
ZA, ZF = -90.0, 69.7
LIFTS = [(7.85, 31.4, 42.5), (4.0, -50.4, -39.6)]                                    # half-breadth, from and to
KN = [-87.5, -85, -82.5, -80, -76, -62, -46, 36, 43, 54, 55, 56]                      # where an edge or her sheer turns
U = lambda z: FDY(z)-.45                                                            # the underside of her deck's plating
def GAL(z): return 11.3 if z > -22 else 12.1 if z < -27 else lerp(12.1, 11.3, (z+27)/5)                     # the walk along her deck
HF, HB = 62.0, -68.6                                                                 # where her sides end: forward they run round into her bridge
XB = table([(-69, 7.7), (-60, 8.0), (-26, 8.2), (-20, 9.3), (38, 9.4), (48, 8.7), (56, 7.75), (62, 7.15), (70, 6.8)]); XT = table([(-69, 8.3), (-60, 8.6), (-26, 8.8), (-20, 10.05), (38, 10.05), (48, 9.3), (56, 8.15), (62, 7.7), (70, 7.4)])
def XW(z, v):
    """Her hangar's side, leaning out a little to where it carries her deck."""
    t = max(0, min(1, (v-3.7)/8.4)); return lerp(XB(z), XT(z), t)
def XH(z, v): return L.half(z, v) if v <= MY(z) or (z >= ZB and v <= FY(z)) else XW(z, v)

HAG = {1: [(13.5, 31.9), (13.5, 10.7)], -1: [(13.5, 32.4), (13.5, 18.9)]}; HY, HR = 11.3, 3.1
A3 = {1: [60.6, -47.1, -62.8], -1: [60.6, -47.1, -62.8]}; A2 = {1: [-10.7], -1: [1.9]}; A25 = {s: A3[s]+A2[s] for s in (1, -1)}; TR = 1.5
SIGHT = {1: [38.0, -55.0], -1: [37.6, -55.0]}                                             # the light guns' sights in tubs of their own
LAMPED = [(1, 45.2), (-1, 46.0), (1, -34.0)]                                          # her searchlights, in the walk
DIRS = [(1, 50.4), (-1, 50.6)]                                                       # her high-angle directors
MASTS = {1: [55.6, -18.4], -1: [41.6, -27.4]}
def tubx(sg, z): return E(sg, z)+(1.42 if z < 55 else 2.7)
GO_ = table([(-68, 11.6), (-60, 12.0), (-28, 12.3), (-22, 12.25), (36, 12.25), (42, 13.1), (57, 13.0), (59.5, 12.3), (62, 9.3), (66, 9.0)])
def GO(sg, z):
    """How far out the walk goes: drawn in behind the platforms of her guns."""
    d = min(abs(z-b) for _, b in HAG[sg]); k = max(0, min(1, (d-HR-.1)/.9)); return lerp(max(E(sg, z)-.6, XW(z, 12)+.8), GO_(z), k)
KINDS = {**jn.KINDS, 'h127m': jn.KINDS['h127t']}; SEATS = []; LAMPS = []                       # her 12.7 cm twins are her main battery
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(HAG[sg]): SEATS.append(('h127m', f'High_{s}{i+1}', sg*x, HY+.05, z, sg*pi/2))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(A3[sg]): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*tubx(sg, z), GAL(z)+.13, z, sg*1.57))
    for i, z in enumerate(A2[sg]): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*tubx(sg, z), GAL(z)+.13, z, sg*1.57))
SHEET = {'main': ['h127m'], 'piece': 'main', 'names': ['P1', 'P2', 'S1', 'S2'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her six Type 96 25 mm triples, put aboard in the spring of 1942: one a side in the walk', 'abreast her bridge, two a side at the edge of her deck aft.']),
    ('aa25d', '25 mm Type 96 twin', 25, .24, 3000, 'aa25d', (-.17, 1.4), ['Her two twins, where her third pair of 12.7 cm had stood till 1936.'])]}
FIT = dict(seed=67, dense=1.25, bridges=('Bridge', 'Bridge_Gear'))
VIEWS = {'bow': ((-50, 24, 128), (0, 6, 42), 32), 'wedge': ((24, 7, 72), (8, 4, 59), 34), 'wedges': ((-24, 7, 72), (-8, 4, 59), 34), 'bowp': ((56, 24, 124), (0, 6, 42), 32), 'quarter': ((-62, 24, -132), (0, 6, -42), 32), 'quarterp': ((62, 24, -132), (0, 6, -42), 32), 'port': ((210, 13, 0), (0, 6, 0), 46), 'stbd': ((-210, 13, 0), (0, 6, 0), 46), 'top': ((0, 220, 0), (0, 0, .01), 44),
         'bridge': ((14, 15, 92), (0, 10, 68), 36), 'bridges': ((-22, 14, 84), (-3, 10, 64), 36), 'wing': ((30, 17, 74), (9, 11, 56), 36), 'wings': ((-30, 17, 72), (-9, 11, 52), 36), 'funnel': ((-36, 14, 8), (-11, 9, -10), 40), 'funnela': ((-30, 6, -34), (-11, 9, -10), 40),
         'guns': ((-32, 15, 44), (-11, 8, 24), 40), 'gunsp': ((34, 15, 46), (11, 8, 20), 40), 'side': ((36, 10, -44), (9, 8, -30), 44), 'sides': ((-36, 10, -70), (-9, 8, -52), 44), 'fcsl': ((16, 14, 100), (0, 6, 78), 42), 'stern': ((24, 11, -112), (0, 7, -78), 38), 'sterns': ((-30, 8, -100), (0, 7, -76), 38), 'aft': ((0, 9, -122), (0, 7, -80), 34),
         'under': ((28, -11, -100), (0, -3, -68), 34), 'ahead': ((0, 14, 150), (0, 8, 60), 22), 'edge': ((-30, 23, -26), (-10, 13, -46), 40), 'leg': ((-30, 6, 34), (-11, 7, 24), 40)}
_lift('bearn', 'on', 'sc', 'dr', 'run_', 'strake', 'arch', 'ladder', 'fuze_box', 'plating'); _lift('nagato', 'one_anchor'); _lift('akagi42', 'column', 'cup', 'loop_')


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'h127m': 34})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    K_.screws(K, [(4.6/FT, fr(-46.0), hf(-4.9), 3.7/FT, fr(-76.4), hf(-4.35), [(fr(-74.6), 1.3/FT, 4.4/FT), (fr(-63.0), 2.6/FT, 5.0/FT)], 7.0)])
    rudder(K, [(-6.35, -83.0), (-4.2, -82.6), (-2.2, -82.45), (-.6, -82.5)], [(-6.35, -87.2), (-3.8, -88.0), (-.6, -88.1)], .5); K.lathe([(.36, -1.6), (.36, .3)], 0, 0, -84.0, 'y', 20, 'hull')
    bilge_keel(K, L, -32, 30, y=lambda z: -5.95+.7*(z/32)**2, d=.75)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------
def leg_at(sg, z, r=2.9): return any(abs(z-b) < r for _, b in HAG[sg])
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); HL = L.half
    F.tube([(0, h-T0, F0-L.stem(h/FT)+.02) for h in (4.6, 5.8, 7.1, 8.4, 9.8, 11.2, 12.4, 13.5, 14.4)], .08, 8, 'hull')
    zc = F0-L.stem((6.7+T0)/FT)+.09; F.lathe([(.56, 0), (.56, .05), (.45, .09), (.18, .12), (0, .13)], 0, 6.7, zc, 'z', 32, 'brass'); [F.beam((.22*math.cos(a), 6.7+.22*math.sin(a), zc+.11), (.5*math.cos(a), 6.7+.5*math.sin(a), zc+.07), .08, .03, 'brass') for a in [2*pi*i/16 for i in range(16)]]                          # the crest on her stem
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), FY(z)+.012, z) for z in run_(89.6, ZB, 1.4)], .055, 6, 'grey'); F.tube([(sg*(HL(z, MY(z))+.012), MY(z)+.012, z) for z in run_(ZB-.02, -86.4, 1.2)+[-87.6, -88.6, -89.3]], .055, 6, 'grey')
        S = lambda z0, z1, v, r, st=2.6, o=.0: strake(F, sg, z0, z1, v, r, st, o, 'grey', HL)
        S(84, -84, lambda z: 1.55, .03); S(86, ZB, lambda z: MY(z), .03); S(86, 60, lambda z: MY(z)-1.2, .018); S(56, -86, lambda z: MY(z)-.95, .022); S(52, -44, lambda z: 2.5, .04, 3, .015)            # the laps of her plating, the head of her bulge
        for z in run_(82, -84, 4.1): F.tube([(sg*HL(z, v), v, z) for v in run_(1.7, UPY(z)-.1, .8)], .016, 4, 'grey')
        for i in range(74):                                                      # her scuttles: one row under her main deck, one more under her forecastle
            z = 83-2.3*i
            if i % 9 != 6 and z > -84 and not leg_at(sg, z): sc(F, sg, z, MY(z)-1.45, .15, HL)
            if z > ZB+.8 and i % 6 != 4: sc(F, sg, z-1.0, FY(z)-1.3, .15, HL)
        for z, w, h in ((44, .45, 1.9), (39, .9, 2.0), (24.6, .5, 1.7), (5.2, .9, 2.0), (-3, .45, 1.8), (-14, 1.2, 2.1), (-23, .5, 1.8), (-31, 1.3, 2.0), (-41, .5, 1.8)):   # the discharges of her pumps and condensers, dark round their mouths
            if leg_at(sg, z, 3.0): continue
            v0, v1 = .2, h; X = lambda e, v: HL(z+e, v); R = [[(sg*(X(e, v)+o), v, z+e) for e in (-w/2, 0, w/2)] for v, o in ((v0, .02), (v0+.35, .08), (v1-.1, .08), (v1, .02))]
            F.add([p for r in R for p in r], [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3)[::-1 if sg > 0 else 1] for i in range(3) for j in range(2)], 'dark'); F.tube([R[0][0], R[1][0], R[2][0], R[2][2], R[1][2], R[0][2]], .03, 5, 'grey')
        for z in (70.6, 49.4, 3.4, -36.0, -74.0): [F.tube([(sg*(HL(z, a)-.02), a, z-.19), (sg*(HL(z, a)+.12), a, z-.19), (sg*(HL(z, a)+.12), a, z+.19), (sg*(HL(z, a)-.02), a, z+.19)], .016, 4, 'rail') for a in run_(1.0, UPY(z)-.3, .36)]
        for z in (52.0, 40.4, 6.6, -8, -20, -33.5, -44, -57): F.tube([(sg*(HL(z, 3.3)-.05), MY(z)-.35, z), (sg*(HL(z, 3)+.09), MY(z)-.45, z), (sg*(HL(z, 2)+.09), 2.0, z), (sg*(HL(z, 1.2)+.09), 1.2, z)], .05, 6, 'grey')
        for z in (74, 54, 1, -27, -50, -79): F.push(on(sg, z, 2.35, HL)); F.box(.24, .46, .14, 0, 0, .03, .04, 'grey'); F.cube(.12, .14, .05, -.05, 0, .1, 'dark'); F.pop()                  # mooring staples
        one_anchor(F, sg, 79.2, 4.75, 1.05)
        q_ = [(sg*(HL(z, 2.9)+.24), 2.95, z) for z in run_(50, 38, 1.7)]; F.tube(q_, .11, 10, 'wood'); [F.box(.46, .12, .2, q_[k][0]-sg*.13, 2.8, q_[k][2], .02, 'grey') for k in (1, len(q_)//2, -2)]          # a boat boom along her side
        z0, z1 = -44.0, -36.4; x = sg*(HL(z0, 3)+.5); F.stairs((x, 3.1, z0), (x, 3.6, z1), .8); [F.beam((sg*(HL(z0, 3)-.1), 2.98, e), (x+sg*.44, 3.06, e), .09, .12, 'grey') for e in (z0+.6, (z0+z1)/2, z1-.6)]; F.box(1.0, .08, 1.3, x, 3.72, z1+.85, .02, 'grey')      # her accommodation ladder, triced up
        for z in (-74.6, -78.4): F.tube([(sg*(HL(z+e, .9)+o), .9, z+e) for e, o in ((-.95, 0), (-.85, .45), (.85, .45), (.95, 0))], .06, 7, 'grey')                                # guards over her screws
    z = F0-.22; F.lathe([(.32, 0), (.32, .46), (.18, .52), (.18, 0)], 0, 7.72, z-.1, 'z', 18, 'grey')


# ---- the walls of her hangars ------------------------------------------------------------------------------------------------------------------------
BD = 6.35                                                                             # the boat deck, in the openings between her guns
LV = [lambda z: MY(z)-.04 if z < ZB else 6.24, lambda z: 6.3, lambda z: 9.0, lambda z: 11.2, lambda z: 12.7, lambda z: U(z)+.03]
# openings in them: (aft end, fore end, from which level, to which, how deep)
OPEN = {1: [(14.0, 28.6, 0, 2, 2.6), (-3.4, 7.4, 0, 2, 2.6), (43.4, 48.6, 1, 2, .9)], -1: [(22.2, 29.1, 0, 2, 2.6), (5.0, 15.6, 0, 2, 2.6), (43.0, 48.4, 1, 2, .9)]}
_lift('akagi42', 'hangar_walls', hangar_walls=[("{84, 89}", "{-26, -20, 38, 48, 56, ZB, ZB+.06}"), ("run_(HB, HF, 3.0))|", "run_(HB, HF, 2.6))|")])


def busy(sg, z, v, r=.9):
    """Whether something of hers stands on her side there."""
    m = [(b-HR-.1, b+HR+.1, 7.4, 13.2) for _, b in HAG[sg]]+[(b-2.35, b+2.35, 0, 11.4) for _, b in HAG[sg]]+[(a-.35, b+.35, LV[l0](a)-.3, LV[l1](a)+.3) for a, b, l0, l1, _ in OPEN[sg]]+([(-17.4, -.6, 8.4, 13.6), (-19.6, -2.0, 5.0, 9.5)] if sg < 0 else []); return any(a-r < z < b+r and c-r*.5 < v < d+r*.5 for a, b, c, d in m)


def wall_fittings(out):
    B = P('Wall_Fittings'); B.port_seg = 8; out.append(B); C = P('Vent_Trunks'); out.append(C)
    pl = lambda sg, z, v: on(sg, z, v, XW)
    for sg in (1, -1):
        def lap(v, r, a=HB+.1, b=HF-.1):                                                   # a line along her side, broken where something stands
            run = []
            for z in run_(a, b, 1.3)+[None]:
                y = v(z) if z is not None and callable(v) else v
                if z is None or busy(sg, z, y, .0) or (z > ZB and y < 6.5):
                    if len(run) > 1: B.tube(run, r, 5, 'grey')
                    run = []
                else: run.append((sg*(XW(z, y)+.008), y, z))
        for v, r in ((6.3, .045), (7.65, .022), (9.0, .045), (10.2, .024), (11.2, .03)): lap(v, r)
        lap(lambda z: MY(z)+.03, .05); lap(5.1, .022); lap(8.35, .03)
        for k, z in enumerate(run_(HB+2.0, HF-1.8, 4.0)):                               # the butts of its plates
            for a, b in ((3.9, 6.2), (6.4, 8.9), (9.1, 11.1)):
                if not any(busy(sg, z, v, .1) for v in (a, (a+b)/2, b)) and not (z > ZB-.5 and a < 6): B.tube([(sg*XW(z, v), v, z) for v in run_(a, b, 1.1)], .014, 4, 'grey')
        TR_ = [(-65.6, .8, 3.9, 8.6), (-58.4, 1.0, 6.5, 10.9), (-51.6, .8, 3.9, 9.6), (-37.6, 1.1, 3.9, 10.9), (-29.8, .8, 6.5, 10.9), (-22.6, 1.0, 3.9, 10.6), (-13.0, 1.0, 3.9, 8.2 if sg < 0 else 10.8), (38.0, .9, 3.9, 10.9), (40.6, .7, 6.5, 10.9), (51.4, 1.0, 3.9, 10.8), (56.4, .8, 6.6, 10.6)]
        TR_ = [t for t in TR_ if not any(busy(sg, t[0], v, .2) for v in run_(t[2], t[3], .8))]
        for z, w, v0, v1 in TR_:                                                        # the trunks of her hangars' ventilators, up her side, their louvred mouths at the head
            d = .32; q = run_(v0, v1, 1.6)
            C.add([(sg*(XW(z, v)+o-.02), v, z+e) for v in q for e, o in ((-w/2, 0), (-w/2, d), (w/2, d), (w/2, 0))], [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4)[::1 if sg < 0 else -1] for i in range(len(q)-1) for j in range(3)], 'grey')
            for v, t in ((v0, 0), (v1, 1)): C.add([(sg*(XW(z, v)+o-.02), v, z+e) for e, o in ((-w/2, 0), (-w/2, d), (w/2, d), (w/2, 0))], [(0, 1, 2, 3)[::1 if (sg < 0) != (not t) else -1]], 'grey')
            C.push(pl(sg, z, v1-.6)); C.box(w-.14, .82, .06, 0, 0, d, .02, 'grey'); [C.cube(w-.28, .045, .05, 0, -.3+.105*k, d+.05, 'dark') for k in range(7)]; C.pop()
            for v in (lerp(v0, v1, .3), lerp(v0, v1, .62)): C.push(pl(sg, z, v)); C.box(w+.08, .1, .05, 0, 0, d, .012, 'grey'); C.pop()
        PZ = [z for z in (-61.0, -45.6, -33.6, -10.2, 35.4, 53.6) if not any(busy(sg, z, v, .1) for v in run_(4.2, 11, 1.0))]; TK = [(z, w/2+.3, v0, v1) for z, w, v0, v1 in TR_]+[(z+.14, .45, 3.8, 11) for z in PZ]
        for i, z in enumerate(run_(HB+2.6, HF-2.0, 3.1)):                                      # doors, reels, lockers, rungs, floats lashed on
            for v, h in ((MY(z)+.05, 1), (6.45, 2), (9.1, 3)):
                k = (i*5+h*3) % 8
                if busy(sg, z, v+.8, .95) or any(abs(z-t) < 1.5 for t, *_ in TR_) or any(abs(z-t) < .9 for t in PZ) or (h == 1 and z > ZB-1.2) or (h == 3 and v+1.6 > GAL(z)-.2): continue
                if k not in (1, 7): TK.append((z, 1.25 if k == 2 else .75, v-.1, v+(2.4 if k == 3 else 1.9)))
                if k == 0:
                    dr(B, sg, z, v+.1, XW, .7, 1.58)
                    if h > 1: B.push(pl(sg, z, v)); B.box(1.3, .06, .7, 0, 0, .36, .015, 'dark'); [B.beam((e, -.03, .62), (e, -.6, .02), .05, .06, 'grey') for e in (-.55, .55)]; B.tube([(-.62, 0, .68), (-.62, 1.0, .68), (.62, 1.0, .68), (.62, 0, .68)], .018, 5, 'rail'); B.pop()
                elif k == 2: B.push(pl(sg, z, v+.9)); B.push(RX(pi/2)); raft_flat(B, 0, .18, 0, 2.2, 1.15, .16); B.pop(); [B.beam((e, -.68, 0), (e, -.68, .42), .06, .08, 'grey') for e in (-.7, .7)]; B.pop()
                elif k == 3: [B.tube([(sg*(XW(z, a)-.02), a, z-.2), (sg*(XW(z, a)+.13), a, z-.2), (sg*(XW(z, a)+.13), a, z+.2), (sg*(XW(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(v+.2, v+2.3, .35)]
                elif k == 4: B.push(pl(sg, z, v+.8)); B.box(.95, .7, .3, 0, 0, .14, .03, 'grey'); B.cube(.76, .05, .04, 0, .1, .3, 'dark'); [B.lathe([(.05, 0), (0, .05)], e, -.2, .29, 'z', 8, 'dark') for e in (-.3, .3)]; B.pop()
                elif k == 5: B.push(pl(sg, z, v+.95)); jbox(B, 0, 0, 0, 0, .34, .42, .8); B.pop()
                elif k == 6: B.push(pl(sg, z, v+1.0)); valve(B, 0, 0, 0, 0, .15, .6, .9); B.pop()
        for v, st, r, o in ((5.55, 2.4, .15, .4), (7.1, 2.5, .15, 1.5), (8.0, 3.1, .15, .2), (10.45, 2.4, .16, .9)):                  # scuttles, by decks, in their broken rows
            for i, z in enumerate(run_(HB+1.5+o, HF-1.2, st)):
                if (i*7+int(v*3)) % 9 < 6 and not busy(sg, z, v, .5) and not (z > ZB-.6 and v < 6.5) and not (z < -22 and v > 10) and not any(abs(z-a) < w and v0-.2 < v < v1+.2 for a, w, v0, v1 in TK): sc(B, sg, z, v, r, XW)
        for z in PZ:                                                                   # pipes down it
            q = run_(4.0, 11.0, .8)
            if any(busy(sg, z, v, .0) for v in q): continue
            for e in (0, .26): B.tube([(sg*(XW(z, v)+.085), v, z+e) for v in q], .05, 6, 'grey')
            for v in (4.8, 7.2, 9.6): B.push(pl(sg, z+.13, v)); B.cube(.52, .07, .15, 0, 0, .06, 'grey'); B.pop()
        # the plating that shuts in the walk between and before her guns, flush with her deck's edge: doors, scuttles, stiffeners
        for a, b in (((15.0, 27.4), (3.6, 6.4)) if sg > 0 else ((23.2, 27.9), (9.6, 14.6))):
            w = [(sg*(E(sg, z)-.1), z) for z in run_(a, b, 2.4)]; q = w if sg > 0 else w[::-1]; B.wall(q, 11.3, lambda x, z: U(z)+.02, .05, 'grey'); X = 'x+' if sg > 0 else 'x-'; x = sg*(E(sg, a)-.1)
            for z in (a, b): B.front([(sg*(XW(z, 12)-.03), 11.3), (sg*(E(sg, z)-.1), 11.3), (sg*(E(sg, z)-.1), U(z)), (sg*(XW(z, 12)-.03), U(z))][::sg], .05, z, mat='grey')
            for i, z in enumerate(run_(a+.8, b-.8, 1.5)): (B.door(x, 11.42, z, X, .7, 1.58) if i % 4 == 1 else B.port(x, 12.75, z, X, .15) if i % 2 == 0 else B.tube([(x+sg*.01, 11.3, z), (x+sg*.01, 13.95, z)], .014, 4, 'grey'))
            B.tube([(x+sg*.01, 12.1, a), (x+sg*.01, 12.1, b)], .018, 4, 'grey'); B.slab(*sorted((sg*(XW((a+b)/2, 11)-.05), x)), 11.2, 11.3, a, b, 'grey')


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), what carries its ends -----------------------------------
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
    plate(D_, FDY, 'deck', 0, 0, True); plate(Q, U, 'dark', .2, .5, False)
    for z in run_(ZA+.6, HB-1.0, 1.5): u = U(z); d = .5; a = E(1, z)-.3; Q.slab(-a, a, u-d, u+.02, z-.03, z+.03, 'grey'); Q.slab(-a, a, u-d-.05, u-d, z-.12, z+.12, 'grey')        # the beams one sees from under her, aft
    for x in (-7.5, -5.0, -2.5, 0, 2.5, 5.0, 7.5): q_ = run_(ZA+.5, HB, 2.0); [Q.beam((x, U(a)-.22, a), (x, U(b)-.22, b), .06, .42, 'grey') for a, b in zip(q_, q_[1:])]
    for sg in (1, -1):                                                              # knees out from her hangar's sides to her deck's edge
        for z in run_(HB+.8, HF-.6, 2.1):
            w, e, u = XW(z, 13), E(sg, z)-.12, U(z)
            if e-w > .35 and not leg_at(sg, z, 3.0): Q.front([(sg*(w-.05), u), (sg*e, u), (sg*e, u-.26), (sg*lerp(e, w, .55), u-.26-min(.8, (e-w)*.25)), (sg*(w-.05), u-.32-min(1.0, (e-w)*.4))][::sg], .06, z, mat='grey')


def deck_edges(out):
    F = P('Deck_Edges'); out.append(F); N = P('Nets'); out.append(N)
    for sg in (1, -1):
        zs = sorted({ZA, ZF, *KN}|set(run_(ZA, ZF, 3.0))); zs = [z for i, z in enumerate(zs) if not i or z-zs[i-1] > .05]; o = [(sg*E(sg, z), z) for z in zs][::-1]; q = o[::-1] if sg > 0 else o
        F.wall(q, lambda x, z: U(z)-.1, lambda x, z: FDY(z)-.004, .06, 'grey'); F.tube([(x+sg*.05, FDY(z)-.09, z) for x, z in o], .07, 6, 'grey'); F.tube([(x+sg*.03, U(z)-.05, z) for x, z in o], .045, 5, 'grey')
        for z in run_(ZA+2, 53, 2.6): x = sg*E(sg, z); F.cube(.08, .14, .38, x+sg*.03, FDY(z)-.3, z, 'dark'); F.box(.12, .12, .2, x+sg*.1, FDY(z)-.19, z-1.2, .02, 'grey')          # scuppers, the lamps along her edge
        for z in (-78, -71, -64.8, -56.6, -44, -36, -29.6, -21.2, 47.6): x = sg*E(sg, z); F.box(.5, .32, .75, x+sg*.24, U(z)-.06, z, .03, 'grey'); F.lathe([(.24, -.06), (.24, .06), (0, .06)], x+sg*.5, U(z)-.06, z, 'x' if sg > 0 else '-x', 14, 'dark')          # the sheaves of her wires and barriers
        f0, f1 = -88.4, -70.4; q_ = run_(f0, f1, 2.2); A = [(sg*(E(sg, z)+.06), FDY(z)-.3, z) for z in q_]; B = [(sg*(E(sg, z)+1.1), FDY(z)-.1, z) for z in q_]; [N.rod(a, b, .026, 5, 'grey') for a, b in zip(A, B)]; N.tube(B, .022, 5, 'rail'); [N.tube([tuple(lerp(u, w, t) for u, w in zip(a, b)) for a, b in zip(A, B)], .012, 4, 'rail') for t in (.3, .53, .76)]   # the nets at her edge aft, triced out on their stanchions
        for i in range(len(q_)-1): [N.rod(tuple(lerp(u, w, k/5) for u, w in zip(A[i], A[i+1])), tuple(lerp(u, w, k/5) for u, w in zip(B[i], B[i+1])), .007, 3, 'rail') for k in range(1, 5)]
        # the pierced wing that stands out either side of her after end, with the lamps an aeroplane is brought down the slope by
        z = -84.2; x = E(sg, z); w = 4.0; y = lambda t, z: FDY(z)-.34-.16*t; o_ = [(sg*x, z-1.5), (sg*(x+w), z-1.2), (sg*(x+w), z+1.2), (sg*x, z+1.5)]
        F.prism(o_ if sg < 0 else o_[::-1], FDY(z)-.42, FDY(z)-.36, 'grey') if False else F.prism([(p, r) for p, r in (o_ if sg > 0 else o_[::-1])], FDY(z)-.42, FDY(z)-.36, 'grey')
        for e in (-1.36, -.45, .45, 1.36): k = 1-.2*abs(e)/1.36*0; F.front([(sg*(x-.05), FDY(z)-.42), (sg*(x+w-.05), FDY(z)-.42), (sg*(x+w-.05), FDY(z)-.52), (sg*(x-.05), FDY(z)-1.15)][::sg], .05, z+e*.9, mat='grey', holes=None) if False else F.front([(sg*(x-.05), FDY(z)-.42), (sg*(x+w-.05), FDY(z)-.42), (sg*(x+w-.05), FDY(z)-.52), (sg*(x-.05), FDY(z)-1.15)][::sg], .05, z+e*.88, mat='grey')
        for i in range(6): [F.lathe([(.17-.012*i, -.03), (.17-.012*i, .03), (0, .03)], sg*(x+.4+.62*i), FDY(z)-.42-.32+.045*i, z+e*.88, 'z', 12, 'dark') for e in (-1.36, 1.36)]
        for i in range(4): F.lathe([(.14, 0), (.14, .2), (.09, .26), (0, .27)], sg*(x+1.1+.75*i), FDY(z)-.2, z-1.1, '-z', 12, 'dark'); F.lathe([(.11, 0), (0, .012)], sg*(x+1.1+.75*i), FDY(z)-.2, z-1.105-.27, '-z', 12, 'red' if i % 2 else 'glass'); F.rod((sg*(x+1.1+.75*i), FDY(z)-.36, z-1.0), (sg*(x+1.1+.75*i), FDY(z)-.2, z-1.05), .025, 5, 'grey')
        F.rod((sg*(x+w-.5), FDY(z)-.5, z), (sg*(8.0), 11.2, -82.4), .05, 6, 'grey')
    # her ends: a rounded lip across them
    for z, d, R_ in ((ZF, 1, .5), (ZA, -1, .7)):
        y0 = FDY(z); a, b = -E(-1, z), E(1, z); R = [(y0-R_*(1-math.cos(t)), z+d*R_*.85*math.sin(t)) for t in [pi/2*i/7 for i in range(8)]]; V = [(x, y, q) for y, q in R for x in (a, b)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]; F.add(V, [k[::-1] for k in FF] if d < 0 else FF, 'grey')
        F.add([(x, y-.05, q-d*.05) for x, y, q in V], FF if d < 0 else [k[::-1] for k in FF], 'dark'); F.tube([(a, R[-1][0], R[-1][1]), (b, R[-1][0], R[-1][1])], .055, 6, 'grey'); [F.side([(z, y0-.44), (z+d*R_*.72, y0-R_*.7), (z, y0-.95)], .05, lerp(a+.2, b-.2, i/9), mat='grey') for i in range(10)]
        for x in (a, b): F.tube([(x, y, q) for y, q in R], .04, 5, 'grey'); F.side([(z, y0-R_)]+[(q, y) for y, q in R[::-1]], .05, x*(1-.03/abs(x)), mat='grey')


# ---- her bridge, across the fore end of her hangars under the lip of her flight deck ------------------------------------------------------------------
def nose(w, z0=HF, l=7.0, n=14):
    """The round of her hangars' fore end at a height: port side aft, forward, across and back to starboard."""
    h = [(w*math.cos(t)**.42 if t < pi/2-1e-6 else 0, z0+l*math.sin(t)**.86) for t in [pi/2*(i/n) for i in range(n+1)]]; return h+[(-x, z) for x, z in h[-2::-1]]
def nz(x, y, l=7.0):
    """How far forward her front stands at an offing."""
    w = XW(HF, y); t = math.acos(min(1, max(1e-9, abs(x)/w)**(1/.42))); return HF+l*math.sin(t)**.86
BF, SILL, HEAD = 11.3, 12.42, 13.72                                                  # her bridge's floor, the foot of its windows and the head
def on_front(p, x, y, out=.0):
    """A frame on her front at an offing and a height, z out of it."""
    e = .05; dz = (nz(x+e, y)-nz(x-e, y))/(2*e); return T(x, y, nz(x, y)+out) @ RY(math.atan2(-dz, 1))


def bridge(out):
    B = P('Bridge'); B.crease = 40; out.append(B); lv = [6.2, 7.7, 9.0, 10.2, BF, 11.9, SILL]
    R = [[(x, y, z) for x, z in nose(XW(HF, y))] for y in lv]; n = len(R[0]); V = [q for r in R for q in r]; B.add(V, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j)[::-1] for i in range(len(R)-1) for j in range(n-1)], 'grey')
    for y in (6.95, 7.7, 9.0, 10.2, BF): B.tube([(x, y, z) for x, z in outset(nose(XW(HF, y)), .008)], .024 if y not in (9.0, BF) else .04, 5, 'grey')
    for k in (2, 5, 8, 11, 14, 17, 20, 23, 26): B.tube([R[i][k] for i in range(len(R))], .015, 4, 'grey')
    # the windows: a band of tall panes that runs right round her front and back along both sides, the wall over them, her deck's underside for a roof
    W = nose(XW(HF, SILL)); s = lambda sg: [(sg*XW(z, SILL), z) for z in (54.6, 57, 59.5, HF)]; o = s(1)+W[1:-1]+s(-1)[::-1]; B.wall(o, SILL-.02, U(66)+.02, .05); B.tube([(x, SILL, z) for x, z in outset(o, .03)], .05, 6, 'grey'); B.tube([(x, HEAD+.06, z) for x, z in outset(o, .03)], .04, 5, 'grey')
    windows(B, o, (SILL+HEAD)/2+.02, .86, .72, HEAD-SILL-.2, .2); plated(B, o, BF+.05, SILL-.06, 1.3)
    q = outset(o, .1); B.prism(q+[(q[-1][0]+.4, q[-1][1])][:0]+[(-XW(54.6, SILL)+.3, 54.6), (XW(54.6, SILL)-.3, 54.6)], 13.9, U(66)+.02, 'grey', top=False) if False else None
    B.tube([(x, 13.86, z) for x, z in outset(o, .02)], .05, 6, 'grey')
    # the open wing walks either side at the bridge's height run aft into the galleries; her front's own scuttles, doors, louvres
    for q in (-1, 1):
        for x, y in ((1.7, 10.65), (3.1, 10.65), (4.5, 10.65), (5.9, 10.65), (1.1, 8.3), (2.7, 8.3), (4.4, 8.3), (6.0, 8.3), (3.5, 7.2)): B.push(on_front(B, q*x, y)); B.port(0, 0, 0, 'z+', .16); B.pop()
        B.push(on_front(B, q*2.0, 6.52)); B.door(0, 0, 0, 'z+', .74, 1.62); B.pop(); B.push(on_front(B, q*5.1, 6.52)); B.door(0, 0, 0, 'z+', .7, 1.58); B.pop()
        B.push(on_front(B, q*.5, 9.6)); B.box(.9, .8, .1, 0, 0, .04, .03, 'grey'); [B.cube(.74, .045, .05, 0, -.3+.1*k, .1, 'dark') for k in range(7)]; B.pop()
        B.push(on_front(B, q*3.75, 6.5)); B.rungs(0, .3, 4.6, 0, 'z+', .4, .33, .1); B.pop(); B.push(on_front(B, q*4.25, 7.0)); jbox(B, 0, .3, 0, 0, .3, .38, .5); B.pop(); B.push(on_front(B, q*1.05, 6.4)); B.locker(0, 0, .3, 1.0, .9, .45, 0, 'grey'); B.pop(); B.push(on_front(B, q*6.2, 6.4)); hosereel(B, 0, 0, .3, 0, .32, .44); B.pop()
    for y in (6.62,): B.tube([(x, y-.18, z) for x, z in outset(nose(XW(HF, 6.4)), .03)], .06, 6, 'grey')


def bridge_gear(out):
    G = P('Bridge_Gear'); out.append(G)
    # the lookout's platform that stands out before the middle of her windows, on its knees: the rangefinder's box, lamps, glasses
    y = 10.5; zf = nz(0, y); o = [(2.6, zf-.35), (2.5, zf+1.7), (1.7, zf+2.7), (-1.7, zf+2.7), (-2.5, zf+1.7), (-2.6, zf-.35)]; G.prism(o, y-.1, y-.001, 'grey', top=False); G.prism(o, y-.001, y+.002, 'deck', bottom=False); shield(G, o, y-.1, y+1.12, every=.85); plated(G, o, y-.06, y+1.05, 1.2); windscreen(G, o[1:-1], y+1.12); G.tube([(x, y-.06, z) for x, z in o], .05, 5, 'grey')
    for x in (-1.9, -.65, .65, 1.9): z1 = zf+(2.55 if abs(x) < 1 else 2.0); G.side([(nz(x, 8.6)-.05, 8.5), (nz(x, y)-.08, y-.1), (z1, y-.1), (z1, y-.32), (nz(x, 9.0)+.5, 9.0)], .06, x, mat='grey')
    rf15(G, 0, y, zf+1.75, 0, 2.0); [glasses(G, q*1.35, y, zf+2.1, q*.35) for q in (-1, 1)]; [voicepipes(G, q*2.1, y, zf+1.0, q*pi/2, 2, 1.05) for q in (-1, 1)]; stand_box(G, -1.0, y, zf+.55, 0, 0); pelorus(G, 1.0, y, zf+1.0); duckboard(G, 0, y, zf+1.0, 2.2, .8)
    G.push(on_front(G, 1.6, y)); G.door(0, .1, 0, 'z+', .66, 1.5); G.pop()
    # to starboard of it, the box of her steering sight on a bracket; signal lamps at the corners
    x = -5.2; G.push(on_front(G, x, 11.2)); G.box(1.5, 1.5, 1.1, 0, .1, .5, .12, 'grey'); G.lathe([(.26, 0), (.26, .16), (.2, .2), (0, .2)], .2, .35, 1.05, 'z', 16, 'dark'); G.lathe([(.18, 0), (0, .02)], .2, .35, 1.25, 'z', 14, 'glass'); [G.side([(-.05, -1.7), (-.05, -.65), (1.0, -.65), (1.0, -.8)], .06, e, mat='grey') for e in (-.5, .5)]; G.tube([(-.72, -.4, 1.06), (.72, -.4, 1.06)], .02, 4, 'grey'); G.pop()
    for q in (1, -1):
        z = 65.6; x = XW(64, 11)+.55; v = BF; p = [(XW(63, 11)-.1, 62.4), (x+.9, 62.4), (x+1.0, 65.8), (x+.4, 66.8), (nose(XW(HF, 11))[7][0], nose(XW(HF, 11))[7][1]-.1)]
        G.prism(side(p, q), v-.09, v-.001, 'grey', top=False); G.prism(side(p, q), v-.001, v+.002, 'deck', bottom=False); s = side(p[1:], q); shield(G, s, v-.09, v+1.1, every=.85); plated(G, s, v-.05, v+1.04, 1.1); windscreen(G, s, v+1.1); lamp60(G, q*(x+.25), v+.01, 65.4, q*.9); glasses(G, q*(x+.45), v, 63.7, q*pi/2); voicepipes(G, q*(XW(64, 11)+.25), v, 64.6, q*pi/2, 3, 1.1)
        for e in (62.9, 64.4, 65.9): w = XW(HF, 10) if e < 63 else abs(next(a for a, b in nose(XW(HF, 9.6)) if b >= e)); G.front([(q*(w-.1), v-.09), (q*(x+.85), v-.09), (q*(x+.75), v-.3), (q*(w-.1), v-1.7)][::q], .06, e, mat='grey')
        G.box(.08, .34, .6, q*(x+1.05), v+.7, 63.4, .02, 'grey'); G.lathe([(.13, 0), (.13, .05), (0, .06)], q*(x+1.1), v+.7, 63.4, 'x' if q > 0 else '-x', 12, 'red' if q > 0 else 'dark')               # her sidelights
        # halyards and the short yard run out under her deck's lip
        zz = 66.8; e = E(q, zz); G.beam((q*(e-.4), U(zz)-.1, zz), (q*(e+2.6), U(zz)-.1, zz), .1, .12, 'grey'); [G.rod((q*(e+.5+.6*k), U(zz)-.15, zz), (q*(XW(64, 11)+1.3), BF+.6, 63.2+.16*k), .01, 3, 'rail') for k in range(4)]
    flagbag(G, 8.2, BF, 62.75, 1.2); flagbag(G, -8.2, BF, 62.75, 1.2)


# ---- her forecastle -------------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); u = lambda x, z: MD(x, z); u.__name__ = 'u'
    for sg in (1, -1):
        zh, xh, zc, xc = 83.0, sg*1.0, 76.4, sg*1.5; n = 14; f_ = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.9, t)); F.cable([(f_(i/n)[0], u(*f_(i/n))+.1, f_(i/n)[1]) for i in range(n+1)]+[(xc, u(xc, zc)+.42, zc+.5)], .07); F.lathe([(.48, 0), (.48, .15), (.36, .26), (.24, .26), (.24, .02), (0, .02)], xh, u(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f_(t); F.box(.42, .28, .85, x, u(x, z)+.16, z, .04, 'grey'); F.beam((x, u(x, z)+.26, z), (x, u(x, z)+.56, z-.35), .07, .07, 'dark')
        x, z = xc, zc; v = u(x, z); F.lathe([(.86, -.03), (.86, .07), (.7, .12), (.57, .22), (.42, .34), (.38, .68), (.44, .9), (.6, 1.02), (.6, 1.14), (.48, 1.24), (0, 1.26)], x, v, z, 'y', 32, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.41*math.cos(a), v+.3, z+.41*math.sin(a)), (x+.46*math.cos(a), v+.88, z+.46*math.sin(a)), .07, .07, 'grey')
        F.lathe([(.11, 0), (.09, .72), (0, .74)], x+sg*1.1, u(x, z), z-.8, 'y', 12, 'grey'); F.handwheel(.25, x+sg*1.1, u(x, z)+.8, z-.8, ax='y', mat='dark', knob=False)
        for z, w, r, hh in ((85.0, 1.2, .24, .75), (79.6, 2.6, .28, .85), (73.6, 3.9, .3, .9), (71.6, 1.4, .3, .9)): mushroom(F, sg*w, u(w, z), z, r, hh)
        hosereel(F, sg*4.8, u(4.8, 72.0), 72.0, 0, .36, .56); F.locker(sg*3.1, u(3, 71.0), 71.0, 1.2, .8, .5, 0, 'grey')
        lines_on(F, side([(ME(z)-.12, z) for z in run_(HF-2, 88.8, 1.6)], sg), lambda x, z: MD(x, z)-.01, every=1.7)
        for z in (66.6, 62.4): x = ME(z)-.75; bitt(F, sg*(ME(z)-.45), FY(z), z, 0, .12, .46, .66)
        # where it stops: the sloping plate at the break, a ladder down to her main deck
        a, b = XW(ZB, 5)-.04, L.half(ZB, 5.2)-.02; F.front([(sg*a, MY(ZB)-.02), (sg*(L.half(ZB, MY(ZB))-.02), MY(ZB)-.02), (sg*b, 5.2), (sg*(ME(ZB)-.02), FY(ZB)-.01), (sg*a, FY(ZB)+.02)][::sg], .05, ZB+.02, mat='grey')
        F.tube([(sg*(L.half(ZB, v)-.01), v, ZB+.01) for v in run_(FY(ZB), MY(ZB)-.1, .32)], .055, 6, 'grey')
        for d in (0, .05):                                                            # its outside, and its back
            e = [(sg*(L.half(ZB, v)+.004-d), v, ZB) for v in run_(FY(ZB), MY(ZB), .32)]; n = len(e); F.add(e+[(sg*(L.half(ZB-2.6, MY(ZB-2.6))-d), MY(ZB-2.6), ZB-2.6)], [(i, i+1, n) if (sg < 0) == (not d) else (n, i+1, i) for i in range(n-1)], 'grey')
        F.tube([(sg*(ME(ZB)-.02), FY(ZB), ZB), (sg*(L.half(ZB-2.6, MY(ZB-2.6))-.02), MY(ZB-2.6), ZB-2.6)], .05, 6, 'grey')
        lines_on(F, side([(L.half(z, MY(z))-.12, z) for z in run_(HB, ZB-3.2, 2.4) if not leg_at(sg, z, 2.6)], sg), lambda x, z: MY(z), every=2.0) if False else None
        for a, b in rail_runs(sg): lines_on(F, side([(L.half(z, MY(z))-.1, z) for z in run_(a, b, 2.2)], sg), lambda x, z: MY(z), every=1.9)
    K_.gear(F, tuple(fr(z) for z in (87.0, 81.4, 74.4)), tuple(fr(z) for z in (84.6, 78.4)), (), nets=(), rafts=()); hatch(F, 0, u(0, 80.2), 80.2, .85, 1.1); hatch(F, 0, u(0, 73.6), 73.6, .9, 1.2); F.lathe([(.64, -.03), (.64, .06), (.5, .11), (.36, .26), (.32, .6), (.37, .8), (.5, .9), (.5, 1.0), (.4, 1.06), (0, 1.08)], 0, u(0, 85.6), 85.6, 'y', 28, 'grey')          # her warping capstan
    b = u(0, 87.6); F.tube([(.25, b, 87.6), (.25, b+3.6, 88.1)], .045, 8, 'grey'); F.lathe([(.08, 0), (.08, .08), (0, .12)], .25, b+3.6, 88.1, 'y', 10, 'grey'); [F.rod((.25+q*.5, b, 87.0), (.25, b+1.6, 87.8), .025, 5, 'grey') for q in (-1, 1)]
    for sg in (1, -1): F.front([(0, 0)], .01, 0) if False else None; bw = [(sg*.12, 77.9), (sg*4.7, 75.0)]; F.wall(bw if sg < 0 else bw[::-1], lambda x, z: u(x, z)-.05, lambda x, z: u(x, z)+.75, .05, 'grey') if False else None


def rail_runs(sg):
    """Where the rail runs along her main deck: broken at the trunks under her guns."""
    c = sorted([b for _, b in HAG[sg]]); e = [HB]+[v for b in c for v in (b-2.75, b+2.75)]+[ZB-3.0]; return [(a, b) for a, b in zip(e[::2], e[1::2])]


# ---- the walk along her flight deck -----------------------------------------------------------------------------------------------------------------------
def gallery(out):
    A = P('Galleries'); out.append(A)
    for sg in (1, -1):
        for a0, b0 in ([(HB+.4, HF)] if sg > 0 else [(HB+.4, -17.6), (-.4, HF)]):
            q = sorted({-27.0, -22.0}|set(run_(a0, b0, 1.6))|{b+d for _, b in HAG[sg] for d in (-4.1, -3.2, 3.2, 4.1) if a0 < b+d < b0}); q = [z for z in q if a0-1e-6 <= z <= b0+1e-6]; wn = lambda z: XW(z, 12)-.04
            for a, b in zip(q, q[1:]):
                va, vb = GAL(a), GAL(b); V = [(sg*x, y+d, z) for d in (0, -.09) for x, y, z in ((wn(a), va, a), (GO(sg, a), va, a), (GO(sg, b), vb, b), (wn(b), vb, b))]; A.add(V, [(0, 1, 2, 3)[::-1 if sg > 0 else 1]], 'dark'); A.add(V, [(4, 5, 6, 7)[::1 if sg > 0 else -1]], 'grey')
            A.tube([(sg*GO(sg, z), GAL(z)-.05, z) for z in q], .055, 6, 'grey')
            tb = sorted([(z, TR+.1) for z in A25[sg]+SIGHT[sg]]+[(z, 1.8) for s, z in LAMPED if s == sg]+[(z, 2.05) for s, z in DIRS if s == sg]+[(z, HR+.05) for _, z in HAG[sg]]); at = a0
            for c, r in tb+[(b0+.1, 0)]:                                                       # its rail, broken at the tubs
                if c < a0: continue
                e = min(b0, c-r)
                if e-at > .6: zz = [z for z in q if at < z < e]; r_ = [(GO(sg, z)-.07, z) for z in [at]+zz+[e]]; lines_on(A, side(r_, sg), lambda x, z: GAL(z), every=1.6)
                at = max(at, c+r)
                if c > b0: break
            for z in run_(a0+.5, b0-.4, 2.0):                                                # the brackets under it, cut with holes
                w, g_ = wn(z), GO(sg, z)-.06; y = GAL(z)-.09
                if g_-w > .5 and not busy(sg, z, y-.8, .0) and not leg_at(sg, z, 3.2):
                    d = min(2.6, .5+(g_-w)*.5); A.front([(sg*w, y), (sg*g_, y), (sg*g_, y-.2), (sg*w, y-d)][::sg], .05, z, mat='grey')
                    if g_-w > 1.5: [A.lathe([(r, -.03), (r, .03), (0, .03)], sg*lerp(w, g_, t), y-lerp(d, .2, t)*.48, z, 'z', 12, 'dark') for t, r in ((.18, .24), (.42, .19), (.64, .13))]
            for i, z in enumerate(run_(a0+2, b0-2, 3.0)):                                       # what is stowed along it, the ladders to her flight deck
                if any(abs(z-t) < r+1.35 for t, r in tb) or -28 < z < -21: continue
                k = i % 5; g_ = GO(sg, z); y = GAL(z)
                if k == 0: A.push(T(sg*(g_+.2), y+.6, z) @ RZ(-sg*pi/2)); raft_flat(A, 0, 0, 0, 1.15, 2.1, .15); A.pop()
                elif k == 1: netbasket(A, sg*(g_+.34), y-.1, z, 2.0, .56, .66, 0)
                elif k == 2: A.locker(sg*(g_-.4), y, z, 1.1, .8, .4, sg*pi/2, 'grey')
                elif k == 3 and g_-.45 > E(sg, z)+.1: ladder(A, (sg*(g_-.45), y, z-.9), (sg*(g_-.45), FDY(z)-.12, z+.45), .54)
                else: hosereel(A, sg*(g_-.42), y, z, sg*pi/2, .28, .38)
            for i, z in enumerate(run_(a0+1.2, b0-1.2, 2.4)):                                    # and on the wall behind it
                w = lambda a, v: XW(a, 12)+.004; v = GAL(z)
                if z > 53.8 or -28 < z < -21: continue
                if i % 4 == 0: dr(A, sg, z, v+.12, w, .66, 1.4)
                elif i % 4 == 2: sc(A, sg, z, v+1.0, .15, w)
                elif i % 4 == 3: A.push(T(sg*(XW(z, 12)+.18), v, z) @ RY(sg*pi/2)); A.box(.85, .8, .34, 0, .45, 0, .03, 'grey'); A.cube(.66, .05, .03, 0, .6, .18, 'dark'); A.pop()


def tubs(out):
    C = P('Gun_Tubs'); out.append(C); D = P('Directors'); out.append(D)
    for sg in (1, -1):
        for z, k in [(z, 0) for z in A25[sg]]+[(z, 1) for z in SIGHT[sg]]:
            x = tubx(sg, z); R = TR if not k else 1.15; v = GAL(z)+.1; w = XW(z, 11); x -= .2*k; cup(C, sg, x, v, z, R, 1.25, w); gap = .62
            q = [(sg*(x+R*math.cos(a)), z+R*math.sin(a)) for a in [lerp(-pi+gap, pi-gap, i/24) for i in range(25)]]; q = q if sg > 0 else q[::-1]; shield(C, q, v-.05, v+(1.02 if not k else 1.2), every=.95)
            for a in (-1.9, 1.9) if not k else (-1.7,): C.locker(sg*(x+(R-.2)*math.cos(a)), v+.04, z+(R-.2)*math.sin(a), .6, .5, .26, math.atan2(-sg*math.cos(a), -math.sin(a)), 'grey')
            if k: sight95(C, sg*x, v, z, sg*pi/2)
        for s, z in LAMPED:                                                          # her searchlights in their wells in the walk
            if s != sg: continue
            x = GO_(z)+.35; v = GAL(z)+.05; cup(C, sg, x, v, z, 1.65, 1.5, XW(z, 10)); lines_on(C, [(sg*(x+1.57*math.cos(a)), z+1.57*math.sin(a)) for a in [lerp(-2.1, 2.1, i/14) for i in range(15)]][::sg], v, every=.9); LAMPS.append((sg*x, v+.02, z, sg))
        for s, z in DIRS:                                                            # her high-angle directors: a drum on its bracket, the tall box of its ladder under it
            if s != sg: continue
            x = 12.7; v = GAL(z)+.42; cup(D, sg, x, v, z, 1.95, 1.7, XW(z, 9.6)); ha_director(D, sg*x, v+.05, z, sg*pi/2); lines_on(D, [(sg*(x+1.85*math.cos(a)), z+1.85*math.sin(a)) for a in [lerp(-1.6, 1.6, i/14) for i in range(15)]][::sg], v, every=1.0, h=.8)
            D.box(1.7, 3.6, 1.7, sg*(x-.2), v-2.6, z-.2, .06, 'grey'); X = 'x+' if sg > 0 else 'x-'; D.port(sg*(x+.65), v-1.6, z-.2, X, .15); D.door(sg*(x+.65), v-4.2, z-.2, X, .62, 1.45); [D.tube([(sg*(x-1.06), y, z-1.06), (sg*(x+.66), y, z-1.06), (sg*(x+.66), y, z+.66), (sg*(x-1.06), y, z+.66)], .022, 4, 'grey') for y in (v-3.3, v-1.9)]
            for e in (-1.0, -.45, .1, .6): D.front([(sg*(XW(z, 7)-.03), v-6.3), (sg*(x-.9), v-4.38), (sg*(x+.5), v-4.38), (sg*(x-.9), v-4.7), (sg*(XW(z, 7)-.03), v-6.75)][::sg], .05, z+e, mat='grey')
            D.front([(sg*(XW(z, 9)-.04), v-4.3), (sg*(x-.95), v-4.3), (sg*(x-.95), v-1.2), (sg*(XW(z, 9)-.04), v-1.2)][::sg], .05, z-1.0, mat='grey'); D.front([(sg*(XW(z, 9)-.04), v-4.3), (sg*(x-.95), v-4.3), (sg*(x-.95), v-1.2), (sg*(XW(z, 9)-.04), v-1.2)][::sg], .05, z+.6, mat='grey'); D.slab(*sorted((sg*(XW(z, 8)-.04), sg*(x-.95))), v-4.36, v-4.3, z-1.0, z+.6, 'grey')


# ---- the platforms of her 12.7 cm and the trunks they stand on ----------------------------------------------------------------------------------------------------
def trunk_rings(x, z):
    """The platform's outline drawn down into a great tapering trunk that runs in to her side under it."""
    def ring(v, ho, hz, back):
        """A round-nosed outline at a height: how far out, how broad, where it meets her."""
        r = min(hz, ho-back) if ho-back > .05 else .05; h = [(back, z-hz), (max(back, ho-r), z-hz)]+[(max(back, ho-r)+r*math.sin(t)*min(1, (ho-back)/hz if ho-back < hz else 1), z-hz*math.cos(t)) for t in [pi*i/14 for i in range(1, 14)]]+[(max(back, ho-r), z+hz), (back, z+hz)]
        return [(a, v, b) for a, b in h]
    R = [ring(HY, x+HR, HR, XW(z, HY)-.1), ring(HY-.5, x+HR, HR, XW(z, HY)-.1)]
    for i in range(1, 7): t = i/6; k = 1-(1-t)**2; R.append(ring(HY-.5-1.6*t, lerp(x+HR, 14.6, k), lerp(HR, 2.2, k), XW(z, HY-1)-.1))
    for i in range(1, 9): t = i/8; v = lerp(HY-2.1, 1.7, t); b = (L.half(z, v) if v < MY(z) else XW(z, v))-.1; R.append(ring(v, max(b+.02, lerp(14.6, L.half(z, 1.7)-.03, t**1.12)), lerp(2.2, 2.05, t) if t < .7 else lerp(2.08, 1.5, ((t-.7)/.3)**2), b))
    return R


def sponsons(out):
    A = P('Sponsons'); A.crease = 40; out.append(A); B = P('Sponson_Gear'); out.append(B)
    for sg in (1, -1):
        for x, z in HAG[sg]:
            v = HY; R = [[(sg*a, b, c) for a, b, c in r] for r in trunk_rings(x, z)]; n = len(R[0]); V = [q for r in R for q in r]; A.add(V, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j)[::1 if sg > 0 else -1] for i in range(len(R)-1) for j in range(n-1)], 'grey')
            o = [(a*sg, c) for a, b, c in R[0]]; s = side(o, sg); A.prism(s, v-.06, v, 'deck', bottom=False); w = XW(z, v)
            A.tube([(a+sg*.02, b, c) for a, b, c in R[0]], .06, 6, 'grey'); A.tube([(a+sg*.01, b, c) for a, b, c in R[1]], .04, 5, 'grey')
            for j in (2, 6, 9, 13): A.tube([(R[i][j][0]+sg*.01, R[i][j][1], R[i][j][2]) for i in range(1, len(R)-1)], .02, 4, 'grey')
            for i in (7, 10, 12): A.tube([(a+sg*.01, b, c) for a, b, c in R[i]], .02, 4, 'grey')
            shield(B, side([(a, z+(b-z)*.985) for a, b in o[1:-1]], sg), v-.02, v+.62, every=1.1); r_ = [(a-.06, z+(b-z)*.97) for a, b in o[1:-1]]; q = side(r_, sg); B.tube([(a, v+1.05, b) for a, b in q], .02, 5, 'rail'); [B.rod((a, v+.6, b), (a, v+1.05, b), .018, 4, 'rail') for a, b in q[::2]]
            B.lathe([(1.95, 0), (1.95, .03), (1.7, .05), (0, .05)], sg*x, v, z, 'y', 44, 'grey')
            for d in (-1, 1):                                                              # doors in the wall behind it, ready lockers, a hose, the ladder up to her flight deck, what feeds the trunk
                dr(B, sg, z+d*2.3, v+.1, XW, .7, 1.58); B.push(on(sg, z+d*1.0, v, XW)); B.locker(0, 0, .28, 1.3, 1.1, .5, 0, 'grey'); B.pop(); fuze_box(B, sg*(x+1.75), v, z+d*2.25); B.locker(sg*(w+1.15), v, z+d*2.72, 1.2, .7, .42, 0 if d < 0 else pi, 'grey')
            B.push(on(sg, z, v+2.3, XW)); lamp_(B, 0, 0, 0, 0); B.pop(); phone(B, sg*(XW(z+1.62, v+1.3)), v+1.3, z+1.62, sg*pi/2)
            xo = lambda y: max(abs(a) for r in R for a, b, c in r if abs(b-y) < .62); X = 'x+' if sg > 0 else 'x-'
            [B.tube([(sg*(xo(y)-.02), y, z-.2), (sg*(xo(y)+.12), y, z-.2), (sg*(xo(y)+.12), y, z+.2), (sg*(xo(y)-.02), y, z+.2)], .015, 4, 'rail') for y in run_(4.4, 8.4, .4)] if False else None
            for d in (-1, 1): B.push(T(0, 0, z+d*2.2) @ (Matrix() if d > 0 else RY(pi))); B.door((1 if d > 0 else -1)*sg*11.2, MY(z)+.12, 0, 'z+', .66, 1.5); B.port((1 if d > 0 else -1)*sg*12.0, 7.6, 0, 'z+', .15); B.port((1 if d > 0 else -1)*sg*11.2, 7.6, 0, 'z+', .15); B.pop()


# ---- her two funnels, out of her starboard side, bent aft and down over the water -------------------------------------------------------------------------------
def duct(path, a, b, n=40, sq=.16):
    """Rings of an oval duct along a path in space [(x, y, z, scale)]: `a` its half breadth along her and across the run, `b` its half depth."""
    Pt = [Vector(q[:3]) for q in path]; m = len(Pt); R = []; up = Vector((0, 1, 0))
    for i in range(m):
        t = (Pt[min(m-1, i+1)]-Pt[max(0, i-1)]).normalized(); s = t.cross(up).normalized(); u = s.cross(t).normalized(); k = path[i][3]
        R.append([tuple(Pt[i]+s*(a*k*math.copysign(abs(math.cos(q))**(1-sq), math.cos(q)))+u*(b*k*math.copysign(abs(math.sin(q))**(1-sq), math.sin(q)))) for q in [2*pi*(j+.5)/n for j in range(n)]])
    return R


def smooth(pts, n=4):
    """More places along a path, eased through the ones given."""
    out = []; m = len(pts)
    for i in range(m-1):
        p0, p1, p2, p3 = pts[max(0, i-1)], pts[i], pts[i+1], pts[min(m-1, i+2)]
        for k in range(n): t = k/n; out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a, b, c, d in zip(p0, p1, p2, p3)))
    return out+[tuple(pts[-1])]


FUN = [dict(path=[(9.0, 11.55, -2.6), (10.6, 11.6, -3.5), (12.3, 11.5, -5.0), (13.6, 11.0, -7.0), (14.35, 9.95, -9.2), (14.8, 8.5, -11.0), (15.05, 7.0, -12.2)], a=1.95, b=1.3, legs=(-4.6, -8.2)),
       dict(path=[(9.0, 11.45, -11.6), (10.4, 11.5, -12.4), (11.9, 11.4, -13.7), (13.0, 10.9, -15.4), (13.65, 9.9, -17.2), (14.05, 8.6, -18.7), (14.25, 7.3, -19.7)], a=1.5, b=1.05, legs=(-13.4, -16.4))]
def funnel(out):
    for i, f in enumerate(FUN):
        A = P(f'Funnel_{i+1}'); A.crease = 40; out.append(A); sg = -1; a, b = f['a'], f['b']; path = [(sg*x, y, z, 1.0) for x, y, z in smooth(f['path'], 4)]; R = duct(path, a, b); n = len(R[0])
        A.loft([r[::-1] for r in R], 'grey', caps=False) if False else A.loft(R, 'grey', caps=False)
        e = Vector(path[-1][:3]); t = (e-Vector(path[-3][:3])).normalized(); at = lambda s, k: tuple(e+t*s)+(k,)
        M_ = duct([at(-.7, 1.02), at(-.25, 1.07), at(.3, 1.08), at(.62, 1.02), at(.62, .93), at(-.2, .9), at(-1.5, .88)][:4], a, b); A.loft(M_, 'black', caps=False)
        s_ = t.cross(Vector((0, 1, 0))).normalized(); u = s_.cross(t).normalized(); rg = lambda s, k: [tuple(e+t*s+s_*(a*k*math.copysign(abs(math.cos(q))**.84, math.cos(q)))+u*(b*k*math.copysign(abs(math.sin(q))**.84, math.sin(q)))) for q in [2*pi*(j+.5)/n for j in range(n)]]
        I = [rg(.62, 1.02), rg(.62, .93), rg(-.2, .9), rg(-1.5, .88)]; A.loft(I, 'black', caps=False); A.add(I[-1], [tuple(range(n))[::-1]], 'black'); A.tube(rg(.32, 1.08), .055, 6, 'black', closed=True)
        for k in run_(-.75, .75, .3): A.beam(tuple(e+t*.45+s_*a*k-u*b*(1-abs(k)**2.6)**.5), tuple(e+t*.45+s_*a*k+u*b*(1-abs(k)**2.6)**.5), .05, .16, 'dark')                          # the grating over its mouth
        for k in (-.4, .4): A.beam(tuple(e+t*.45-s_*a*.86+u*b*k), tuple(e+t*.45+s_*a*.86+u*b*k), .05, .13, 'dark')
        for k in range(3, len(R)-3, 3): c = Vector(path[k][:3]); A.tube([tuple(Vector(q)+(Vector(q)-c).normalized()*.02) for q in R[k]], .035 if k % 2 else .055, 5, 'grey', closed=True)
        for j in range(0, n, 5): A.tube([tuple(Vector(R[k][j])+(Vector(R[k][j])-Vector(path[k][:3])).normalized()*.01) for k in range(2, len(R)-2)], .016, 4, 'grey')
        # a flared collar where it leaves her side; the walk along its back with its rail; the legs that hold it off her
        c = Vector(path[0][:3]); d = (Vector(path[3][:3])-c).normalized(); w = lambda y, z: XW(z, y)
        k = min(range(len(path)), key=lambda q: abs(abs(path[q][0])-(XW(path[q][2], 11.5)+.12))); A.tube([tuple(Vector(q)+(Vector(q)-Vector(path[k][:3])).normalized()*.06) for q in R[k]], .11, 8, 'grey', closed=True); A.tube([tuple(Vector(q)+(Vector(q)-Vector(path[k+1][:3])).normalized()*.03) for q in R[k+1]], .05, 6, 'grey', closed=True)
        Y = [Vector(path[q][:3]) for q in range(k+2, len(path)-4, 2)]; top = lambda c_: c_+Vector((0, b+.02, 0)); L_, R2 = [], []
        for q in range(len(Y)): d = (Y[min(q+1, len(Y)-1)]-Y[max(0, q-1)]); d.y = 0; d.normalize(); sx = Vector((d.z, 0, -d.x)); L_.append(top(Y[q])+sx*.75); R2.append(top(Y[q])-sx*.75)
        for S in (L_, R2): A.tube([tuple(q+Vector((0, .95, 0))) for q in S], .018, 5, 'rail'); A.tube([tuple(q+Vector((0, .5, 0))) for q in S], .014, 4, 'rail'); [A.rod(tuple(q-Vector((0, .15, 0))), tuple(q+Vector((0, .95, 0))), .018, 5, 'rail') for q in S]
        for q in range(len(Y)-1): [A.beam(tuple(L_[q].lerp(L_[q+1], h)+Vector((0, .05, 0))), tuple(R2[q].lerp(R2[q+1], h)+Vector((0, .05, 0))), .05, .03, 'dark') for h in (.0, .33, .66)]
        for z0 in f['legs']:
            c = min((Vector(q[:3]) for q in path), key=lambda q: abs(q.z-z0)); lo = c-Vector((0, b-.05, 0))
            for dz in (-.9, .9): f_ = Vector((sg*(XW(z0+dz+1.0, 5.2)-.02), 5.0, z0+dz+1.0)); A.beam(tuple(lo+Vector((0, 0, dz*.4))), tuple(f_), .16, .16, 'grey'); A.beam(tuple(lo+Vector((0, 0, dz*.4))), (sg*(XW(z0+dz, 8)-.02), 8.6, z0+dz), .12, .12, 'grey')
            c1, c2 = [lo.lerp(Vector((sg*(XW(z0+dz+1.0, 5.2)), 5.0, z0+dz+1.0)), .5) for dz in (-.9, .9)]; A.beam(tuple(c1), tuple(c2), .08, .1, 'grey'); A.box(1.5, .16, 1.7, lo.x, lo.y+.02, lo.z, .03, 'grey')
        # the spray and drain pipes that run round with it
        for dx, r in ((.32, .1), (.62, .07)): A.tube([(q[0], q[1]-b*.55-dx*.2, q[2]+(a+dx)*(.55 if k_ > 8 else 1.0)) for k_, q in enumerate(path[2:-4:2])], r, 8, 'grey') if False else None


# ---- her wireless masts, two a side, let down over the water for flying ------------------------------------------------------------------------------------------
_lift('akagi42', 'wireless_masts', wireless_masts=[("w = XW(z, 17.5)", "w = XW(z, 11)"), ("l = 11.6", "l = 10.6"), ("y0 = FDY(z)-1.15", "y0 = FDY(z)-1.0")])


# ---- the openings between her guns: her boats on their deck ------------------------------------------------------------------------------------------------------
def recesses(out):
    B = P('Recesses'); out.append(B)
    for sg in (1, -1):
        for a, b, l0, l1, d in OPEN[sg]:
            m = (a+b)/2; y0, y1 = LV[l0](m)+(.04 if not l0 else 0), LV[l1](m); xo = min(XW(z, y) for z in (a, m, b) for y in (y0, y1)); xi = xo-d; X = 'x+' if sg > 0 else 'x-'
            if d > 2:
                # the boat deck across it, out over her main deck's edge on slanted struts; a cutter in its davits and another on chocks
                xe = 11.6; o = side([(xi, a+.02), (xe, a+.02), (xe, b-.02), (xi, b-.02)], sg); deck_plate(B, o, BD, .1, 'deck'); lines_on(B, [(sg*(xe-.08), z) for z in ((a+.1, b-.1) if sg > 0 else (b-.1, a+.1))], BD, every=1.5)
                for z in run_(a+.6, b-.6, 1.9): B.beam((sg*(xe-.25), BD-.12, z), (sg*(L.half(z, MY(z))-.15), MY(z)+.02, z), .1, .14, 'grey'); B.beam((sg*(xe-.3), BD-.2, z), (sg*(XW(z, 5)-.4), BD-.2, z), .08, .2, 'grey')
                for i, z in enumerate(run_(a+1.0, b-1.0, 1.75)):
                    for y in (y0, BD): (B.door(sg*xi, y+.12, z, X, .7, 1.55) if (i+(y > 5)) % 3 == 1 else B.port(sg*xi, y+1.35, z, X, .15))
                for y in (BD-.4, y1-.3): B.tube([(sg*(xi+.12), y, a+.1), (sg*(xi+.12), y, b-.1)], .05, 6, 'grey')
                zc = m; ln = min(9.0, b-a-.9); x = 11.9; v = BD+1.05; B.whaleboat(sg*x, v+.35, zc, ln, 2.2, 1.0, yaw=0, cover=True, gripes=(-ln*.28, ln*.28))
                for e in (-ln*.34, ln*.34): xb = 10.6; B.lathe([(.24, 0), (.24, .1), (.15, .28), (.12, 1.1), (0, 1.1)], sg*xb, BD, zc+e, 'y', 14, 'grey'); B.tube([(sg*xb, BD+.5, zc+e), (sg*xb, BD+1.5, zc+e), (sg*(xb+.2), BD+2.15, zc+e), (sg*(xb+.75), BD+2.5, zc+e), (sg*(xb+1.3), BD+2.45, zc+e*.96)], .09, 10, 'grey'); B.cube(.13, .24, .13, sg*(xb+1.3), BD+2.3, zc+e*.96, 'dark'); [B.rod((sg*(xb+1.3+q), BD+2.25, zc+e*.96), (sg*(xb+1.3+q), v+1.0, zc+e*.96), .013, 4, 'rail') for q in (-.05, .05)]
                if b-a > 10: cradle(B, sg*9.0, BD, zc, ln-1.2, .4); B.whaleboat(sg*9.0, BD+.85, zc, ln-.6, 1.9, .9, yaw=0, cover=False, gripes=(-2.0, 2.0))
                hosereel(B, sg*(xi+.42), BD, b-.8, sg*pi/2, .32, .46); B.locker(sg*(xi+.32), y0, a+1.6, 1.3, .9, .45, sg*pi/2, 'grey'); mushroom(B, sg*(xo-.4), y0, b-.9, .26, .8); B.stairs((sg*(xi+.6), y0, a+1.0), (sg*(xi+.6), BD, a+3.0), .6) if False else B.rungs(sg*xi, y0+.2, BD+1.0, b-1.8, X, .42, .33, .1)
            else:
                lines_on(B, side([(XW(z, y0)-.1, z) for z in (a+.1, m, b-.1)], sg), y0, every=1.4); [B.port(sg*xi, y0+1.3, z, X, .15) for z in run_(a+.8, b-.8, 1.3)]
                for z in run_(a+1.4, b-1.4, 2.0): B.locker(sg*(xi+.24), y0, z, 1.0, .7, .4, sg*pi/2, 'grey')


# ---- her stern: the open deck under the after end of her flight deck ----------------------------------------------------------------------------------------------------
QD = 5.35                                                                              # the raised stage over her quarterdeck
def after_deck(out):
    F = P('After_Deck'); out.append(F); Q = P('Stern_Pillars'); Q.crease = 40; out.append(Q); u = lambda x, z: MD(x, z); z = HB-.01; v = MY(HB)
    with F.at(T(0, 0, z) @ RY(pi)):                                                      # the roller door in her after wall, the things on the wall either side
        for x in (-1.75, 1.75): F.beam((x, v, .06), (x, v+3.1, .06), .16, .12, 'grey')
        F.beam((-1.8, v+3.15, .1), (1.8, v+3.15, .1), .34, .22, 'grey'); [F.cube(3.36, .2, .05, 0, v+.14+.24*k, .03, 'grey') for k in range(13)]
        for y in (6.3, 9.0, 11.2): F.tube([(-XW(HB, y), y, .02), (XW(HB, y), y, .02)], .035, 5, 'grey')
        for q in (1, -1):
            for x_, y in ((3.6, v+.12), (6.4, v+.12), (3.2, 9.12), (6.2, 9.12)): F.door(q*x_, y, 0, 'z+', .74, 1.62)
            for x_, y in ((2.7, 5.0), (4.7, 5.0), (5.5, 5.0), (1.0, 8.0), (2.6, 8.0), (4.4, 8.0), (6.2, 8.0), (1.6, 10.2), (4.7, 10.2), (.9, 12.4), (2.9, 12.4), (4.9, 12.4), (6.8, 12.4)): F.port(q*x_, y, 0, 'z+', .16)
            F.push(T(q*5.4, 7.2, 0)); F.box(1.3, .9, .12, 0, 0, .04, .03, 'grey'); [F.cube(1.12, .05, .05, 0, -.34+.115*k, .115, 'dark') for k in range(7)]; F.pop(); F.rungs(q*7.2, v+.3, 8.9, 0, 'z+', .4, .33, .12); F.rungs(q*7.5, 9.2, 13.6, 0, 'z+', .4, .33, .12); F.tube([(q*.35, 7.0, .07), (q*.35, 13.4, .07)], .055, 6, 'grey')
            F.lathe([(.5, .3), (.5, 2.4), (.4, 2.5), (.4, 2.44), (0, 2.44)], q*7.4, 10.0-.0, .0, 'z', 20, 'grey') if False else None
    w = 8.0; deck_plate(F, [(w, z), (w, z-1.1), (-w, z-1.1), (-w, z)][::-1], 9.0, .08, 'dark'); lines_on(F, [(-w+.05, z-1.05), (w-.05, z-1.05)], 9.0, every=1.6); [F.beam((x, 8.92, z-1.0), (x, 8.0, z-.02), .07, .1, 'grey') for x in run_(-w+.3, w-.3, 1.9)]
    for sg in (1, -1):
        zz = -82.4; x = ME(zz)-.7; column(Q, (sg*x, u(x, zz)-.03, zz), (sg*(x+2.3), U(zz)-.9, zz), .7, 1.35, 1.6)               # the pair of great legs that carry her deck's end, their struts
        a = Vector((sg*(x+1.7), 11.2, zz)); Q.beam(tuple(a), (sg*(E(sg, zz)-1.1), U(zz)-.25, zz), .16, .22, 'grey'); Q.beam((sg*(x+1.2), 9.2, zz), (sg*(x-2.4), U(zz)-.3, zz), .16, .22, 'grey'); Q.beam((sg*(x+1.5), 9.4, zz+.6), (sg*(XW(HB, 13)-.6), U(HB)-.5, -72.5), .16, .24, 'grey'); Q.beam((sg*(x+1.9), 11.0, zz-.5), (sg*(x+2.6), U(-88)-.35, -88.0), .14, .2, 'grey')
        Q.beam((sg*(XW(HB, 11)-.1), 11.6, HB-.05), (sg*(XW(HB, 13)-.1), U(HB)-.4, HB-3.2), .16, .26, 'grey'); Q.rod((sg*(x+.9), 7.6, zz+.4), (sg*(XW(HB, 9)-.4), 9.1, HB-1.0), .06, 7, 'grey') if False else None
        lines_on(F, side([(ME(z_)-.12, z_) for z_ in [-89.0, -88.2, -87.0]+run_(-85.6, HB, 2.0)], sg), lambda x, z: MD(x, z)-.01, every=1.7)
        for z_, w_, r, hh in ((-70.4, 5.6, .3, .9), (-80.0, 4.4, .28, .85)): mushroom(F, sg*w_, u(w_, z_), z_, r, hh)
        hosereel(F, sg*4.4, u(4, -69.6), -69.6, 0, .38, .56); bitt(F, sg*(ME(-78.6)-.75), u(5, -78.6), -78.6, -sg*.2, .15, .52, .8); bitt(F, sg*3.0, u(3, -87.4), -87.4, sg*.5, .14, .5, .76); chock(F, sg*(ME(-86)-.24), u(4, -86), -86.0, sg*.45, 1.0, .4); chock(F, sg*(ME(-75)-.22), u(6, -75), -75.0, sg*.15, 1.0, .4)
        F.stairs((sg*3.3, u(3, -80.4), -80.2), (sg*3.3, QD, -81.9), .62)
    # the raised stage right aft: its rounded plate on pierced posts, its rail, what stands on it
    o = [(4.3, -81.8), (4.3, -86.2)]+[(4.3*math.cos(t), -86.2-2.5*math.sin(t)) for t in [pi/2*i/7 for i in range(1, 8)]]; f = o+[(-x, z_) for x, z_ in o[-2::-1]]; deck_plate(F, f[::-1], QD, .12, 'deck'); lines_on(F, f[::-1], QD, every=1.4); F.wall(f[::-1], QD-.42, QD-.1, .05, 'grey')
    for x, z_ in ((3.9, -82.4), (3.9, -85.6), (2.9, -88.0), (1.2, -88.45)):
        for q in (1, -1):
            y0 = u(x, z_); F.box(.42, QD-.12-y0, .16, q*x, (QD-.12+y0)/2, z_, .02, 'grey'); [F.lathe([(.11, -.09), (.11, .09), (0, .09)], q*x, lerp(y0, QD, t), z_, 'z', 12, 'dark') for t in (.26, .5, .74)]
            F.front([(q*(x-.2), QD-.12), (q*(x-1.1), QD-.12), (q*(x-.2), QD-1.0)][::-q], .08, z_, mat='grey')
    hatch(F, 0, QD, -83.4, .9, 1.2); F.lathe([(.7, -.03), (.7, .06), (.54, .12), (.4, .28), (.35, .62), (.4, .82), (.54, .94), (.54, 1.04), (.42, 1.1), (0, 1.12)], 0, QD, -86.0, 'y', 28, 'grey'); F.locker(2.6, QD, -84.0, 1.3, .8, .45, pi/2, 'grey'); F.locker(-2.6, QD, -84.0, 1.3, .8, .45, -pi/2, 'grey')
    for sg in (1, -1): F.push(T(sg*1.9, QD, -87.2) @ RY(-sg*.5)); F.lathe([(.33, -.5), (.35, -.45), (.35, .45), (.33, .5), (0, .51)], 0, .5, 0, 'z', 18, 'grey'); F.lathe([(0, -.51), (.33, -.5)], 0, .5, 0, 'z', 18, 'grey'); [F.beam((-.36, .1, k), (.36, .1, k), .08, .18, 'grey') for k in (-.3, .3)]; F.pop()                  # her smoke floats
    z = -88.9; b = u(0, z); F.tube([(.3, b, z), (.3, b+5.4, z-1.2)], .045, 8, 'grey'); F.lathe([(.08, 0), (.08, .08), (0, .12)], .3, b+5.4, z-1.2, 'y', 10, 'grey'); F.lathe([(.16, 0), (.16, .28), (0, .34)], 0, 2.1, -89.9, '-z', 14, 'glass')
    F.lathe([(.5, 0), (.5, .06), (.36, .12), (.3, .5), (.38, .66), (0, .7)], 0, u(0, -80.2), -80.2, 'y', 22, 'grey')


def boats(out):
    B = P('Boats'); out.append(B)
    for x, z, L_, W_, k in ((1.95, -75.0, 9.6, 2.7, 'bee'), (-1.95, -75.0, 9.6, 2.7, 'launch')):
        y = MD(x, z); v = y+.5; cradle(B, x, y, z, L_-.4, .5)
        if k == 'bee': seabee(B, x, v, z, L_, W_, 1.45)
        else: us.launch(B, x, v, z, L_, W_, 1.4, cover=True)
    for sg in (1, -1):                                                              # her cutters and sampans along her main deck abreast her after hangar
        for z, l, w, c in ((-60.4, 8.6, 2.1, True), (-49.6, 8.0, 2.0, False)):
            x = sg*(L.half(z, MY(z))-1.1); y = MY(z); cradle(B, x, y, z, l-1.0, .45); B.whaleboat(x, y+.9, z, l, w, .95, yaw=sg*(-.055 if z < -55 else 0), cover=c, gripes=(-2.2, 2.2))
            for e in (-l*.36, l*.36): xb = L.half(z+e, MY(z+e))-.16; B.tube([(sg*xb, y, z+e), (sg*xb, y+2.6, z+e), (sg*(xb-.12), y+3.0, z+e), (sg*(xb-.55), y+3.2, z+e), (sg*(xb-.95), y+3.1, z+e)], .085, 9, 'grey'); [B.rod((sg*(xb-.95+q), y+3.0, z+e), (sg*(xb-.95+q), y+1.9, z+e*.98+0), .012, 4, 'rail') for q in (-.05, .05)]


PARTS = [underwater, on_side, hangar_walls, wall_fittings, flight_deck, deck_edges, bridge, bridge_gear, forecastle, gallery, tubs, sponsons, funnel, wireless_masts, recesses, after_deck, boats]


# ---- (Remodeled) she is built from ryujo_up.py now, off the owner's pictures; what is above stays for the ships that borrow her old makers -----------------
if any(os.path.basename(a).split('.')[0] == 'ryujo' for a in __import__('sys').argv[1:]):
    del FIT
    from ryujo_hull import L, STATIONS, STERN, F0, T0
    from ryujo_up import build, SEATS, KINDS, SHEET, VIEWS
