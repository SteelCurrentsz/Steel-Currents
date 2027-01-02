"""Steel Currents: Naval Battles. The carrier Soryu as she sailed for Pearl Harbor and Midway: a cruiser's long fine hull with two low
hangars on it, a flight deck of 217 m laid over them, a small island out over her starboard side -- three stages of rounded plate, a
compass bridge glazed round its face, an open bridge over it, the drum of her high-angle director at its after end -- two broad
funnels turned out and down over the water abaft it, six 12.7 cm twins on sponsons, fourteen 25 mm twins.

Drawn for the game off photographs of her on her trials in January 1938 and at Kure, and of a detailed model of her from every
side, her island before and after paint. Her sizes, her lifts and what guns she had are as published. Her lines are in
soryu_lines.py; what is made as the Ryujo's and the Akagi's comes from their files. The game lays her planking, her lifts and
her hangar's insides itself. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, random, re
from ijn import *
from hullform import FT
from soryu_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn, fine as fn, ijn_fine
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *
from fine import Line, screen, framed, plated, louvre, knee, steam, tread, big_glasses, open_boat, motor_boat, wire_reel, cage, gun_tub, grid, web, cupola, lamp110, lattice
from dd_fine import walled, vent
import dd_fine as ddf

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; ZB = L.zb; MY = L.main_y; FY = L.upper_y
def UPY(z): return FY(z) if z >= ZB else MY(z)


def _lift(name, *fns, **new):
    """The small makers another ship's file already has, on these lines."""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name+'.py')).read()
    for f in fns:
        m = re.search(r'^def '+f+r'\(.*?(?=^\S|\Z)', t, re.S | re.M); s = m.group(0)
        for a, b in new.get(f, ()): assert a in s, (f, a); s = s.replace(a, b)
        exec(compile(s, name+'.py: '+f, 'exec'), globals())


# ---- her flight deck: how high it runs, how broad to port and to starboard; her sides under it ------------------------------------------------
FD = 12.75; FDY = table([(-112, FD), (112, FD)]); ZA, ZF = -110.6, 104.8
ES = table([(-110.6, 9.3), (-104.4, 13.0), (15, 13.0), (18.4, 15.4), (46.6, 15.4), (51.2, 11.9), (62, 11.4), (104.8, 8.0)]); EP = table([(-110.6, 9.3), (-104.4, 13.0), (36, 13.0), (50, 11.9), (62, 11.0), (104.8, 8.0)])
def E(sg, z): return (EP if sg > 0 else ES)(z)
LIFTS = [(8.0, 30.4, 42.4), (6.5, -25.9, -13.9), (5.9, -80.25, -69.75)]                     # half-breadth, from and to
KN = [-104.4, 15, 18.4, 36, 46.6, 50, 51.2, 62]
U = lambda z: FDY(z)-.45; GAL = lambda z: 10.55
HF, HB = 87.0, -86.0                                                                  # where her hangars' walls end
XT = table([(-86, 8.2), (-80, 8.7), (-60, 9.3), (-30, 9.55), (40, 9.55), (56, 9.0), (70, 7.9), (87, 6.3)])
def XW(z, v): return min(XT(z), L.half(z, UPY(z))-.45)
def XH(z, v): return L.half(z, v) if v <= UPY(z) else XW(z, v)

HAG = {1: [(14.6, 53.0), (14.9, -43.3), (14.9, -62.6)], -1: [(14.2, 66.4), (14.6, 53.2), (15.0, -63.2)]}; HY, HR = 8.55, 2.95
A25 = {1: [36.3, 30.2, 24.1, -7.6, -15.6, -22.6], -1: [-27.0, -36.2, -46.3, -76.4, -83.2]}; TR = 1.5; BOWG = [(-3.3, 106.6), (0.0, 106.6), (3.3, 106.6)]; BY = 10.75
SIGHT = {1: [17.6, -30.2], -1: [-20.4, -70.2]}; LAMPED = [(1, 4.6)]; DIRS = []
MASTS = {1: [-34.6, -71.4], -1: [-53.4, -90.4]}
def tubx(sg, z): return E(sg, z)+1.42
def GO(sg, z):
    """How far out the walk goes: drawn in behind the platforms of her guns, out past her island."""
    d = min(abs(z-b) for _, b in HAG[sg]); k = max(0, min(1, (d-HR-.1)/.9)); return lerp(max(E(sg, z)-.6, XW(z, 9)+.8), E(sg, z)+1.0, k)
KINDS = {**jn.KINDS, **ijn_fine.KINDS}; KINDS['h127s1'] = KINDS['h127sf']; SEATS = []; LAMPS = []                       # her 12.7 cm twins are her main battery
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(HAG[sg]): SEATS.append(('h127s1' if (sg < 0 and i == 2) else 'h127m', f'High_{s}{i+1}', sg*x, HY+.05, z, sg*pi/2))
for i, (x, z) in enumerate(BOWG): SEATS.append(('aa25d', f'Twin25_B{i+1}', x, BY+.03, z, 0))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(A25[sg]): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*tubx(sg, z), GAL(z)+.13, z, sg*1.57))
SHEET = {'main': ['h127m', 'h127s1'], 'piece': 'main', 'pieces': {'h127s1': 'main1'}, 'reach': {'h127s1': 4.72}, 'names': ['P1', 'P2', 'P3', 'S1', 'S2', 'S3'], 'aa': [
    ('aa25d', '25 mm Type 96 twin', 25, .24, 3000, 'aa25d', (-.17, 1.4), ['Her fourteen Type 96 25 mm twins: three on the platform before her flight deck, six', 'along the edge of it to port and five to starboard.'])]}
FIT = dict(seed=91, dense=1.2, bridges=('Island', 'Compass_Bridge', 'Open_Bridge'))
XI, ZI = -13.05, 33.0; BR = FD+.034                                                       # her island: its middle line, the axis of its director; its deck
VIEWS = {'bow': ((-60, 28, 156), (0, 6, 52), 32), 'bowp': ((66, 26, 152), (0, 6, 52), 32), 'quarter': ((-72, 26, -164), (0, 6, -52), 32), 'quarterp': ((72, 26, -164), (0, 6, -52), 32), 'port': ((262, 14, 0), (0, 5, 0), 46), 'stbd': ((-262, 14, 0), (0, 5, 0), 46), 'top': ((0, 280, 0), (0, 0, .01), 44),
         'island': ((-29, 23, 47), (-13, 16.5, 34), 38), 'islandp': ((2, 21, 45), (-13, 17, 33.5), 38), 'islanda': ((-24, 23, 18), (-13, 16.5, 32), 40), 'bridge': ((-19, 20.4, 45), (-13, 17.6, 36), 40), 'islandtop': ((-6, 28, 36), (-13, 18, 34), 40), 'islands': ((-34, 9, 38), (-13, 13, 31), 42),
         'funnel': ((-36, 14, 22), (-13, 8, 6), 40), 'funnela': ((-34, 9, -14), (-13, 8, 4), 42), 'guns': ((-34, 14, 78), (-12, 9, 58), 40), 'gunsp': ((34, 14, 66), (13, 9, 46), 40), 'side': ((34, 10, -28), (11, 8, -50), 44), 'sides': ((-34, 11, -34), (-11, 8, -58), 44), 'fcsl': ((15, 13, 126), (0, 9, 102), 40), 'edge': ((30, 19, -2), (12, 11, -20), 40),
         'stern': ((26, 12, -138), (0, 8, -98), 38), 'sterns': ((-28, 7, -122), (0, 8, -94), 40), 'under': ((30, -13, -122), (0, -3, -88), 34), 'ahead': ((0, 16, 180), (0, 9, 60), 20)}
_lift('bearn', 'on', 'sc', 'dr', 'run_', 'strake', 'arch', 'ladder', 'fuze_box', 'plating'); _lift('nagato', 'one_anchor'); _lift('akagi42', 'column', 'cup', 'loop_', 'isl'); _lift('ryujo', 'duct', 'smooth')


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'h127m': 34, 'h127s1': 34})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(6.0, -56.0, -4.9, 6.5, -82.0, -4.7, ((-80.2, 3.4, 6.2), (-69.0, 4.8, 6.6)), 6.2), q(3.0, -66.0, -5.8, 3.0, -91.0, -5.0, ((-89.2, 1.2, 3.4), (-79.0, 2.0, 4.0)), 6.6)])
    for sg in (1, -1):                                                              # her two rudders, splayed a little under the run of her stern
        with K.at(T(sg*2.0, 0, 0) @ RZ(sg*.16)): rudder(K, [(-6.7, -95.4), (-4.8, -94.9), (-2.8, -94.7), (-.8, -94.8)], [(-6.7, -98.6), (-4.4, -99.9), (-.8, -100.2)], .5); K.lathe([(.38, -2.2), (.38, .6)], 0, 0, -96.4, 'y', 20, 'hull')
    bilge_keel(K, L, -40, 38, y=lambda z: -6.3+.7*(z/40)**2, d=.85)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------
OUTF = [(56, .45, 1.9), (45, .9, 2.0), (30.6, .5, 1.7), (17, .9, 2.0), (4, .45, 1.8), (-9, 1.2, 2.1), (-20, .5, 1.8), (-29, 1.3, 2.0), (-38, .5, 1.8)]
def busyh(sg, z, r=0): return any(abs(z-b) < 2.6+r for _, b in HAG[sg])
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); HL = L.half; top = L.upper_y(F0-1)+T0
    F.tube([(0, h-T0, F0-L.stem(h/FT)+.02) for h in [T0*.66+(top-.6-T0*.66)*i/9 for i in range(10)]], .09, 8, 'hull')
    yc = UPY(F0-2)-1.25; zc = F0-L.stem((yc+T0)/FT)+.1; F.lathe([(.6, 0), (.6, .05), (.48, .09), (.19, .12), (0, .13)], 0, yc, zc, 'z', 32, 'brass'); [F.beam((.23*math.cos(a), yc+.23*math.sin(a), zc+.11), (.54*math.cos(a), yc+.54*math.sin(a), zc+.07), .085, .03, 'brass') for a in [2*pi*i/16 for i in range(16)]]                          # the crest on her stem
    zl = F0-LOA_ if False else -F0
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), FY(z)+.012, z) for z in run_(F0-.5, ZB+.03, 1.6)], .06, 6, 'grey'); F.tube([(sg*(HL(z, MY(z))+.012), MY(z)+.012, z) for z in run_(ZB-.02, zl+3.6, 1.3)+[zl+2.2, zl+1.2, zl+.5]], .06, 6, 'grey')
        S = lambda z0, z1, v, r, st=2.8, o=.0: strake(F, sg, z0, z1, v, r, st, o, 'grey', HL); m = MY(0)
        S(F0-7, zl+7, lambda z: 1.7, .03); S(F0-5, ZB, lambda z: min(UPY(z)-2.4, m), .035); S(F0-4, ZB+1, lambda z: UPY(z)-1.15, .02); S(ZB, zl+4, lambda z: MY(z)-1.0, .02); S(F0-9, zl+9, lambda z: 3.3, .02)                          # the laps of her plating, the rubbing strake at her main deck
        for z in run_(F0-9, zl+9, 4.3): F.tube([(sg*HL(z, v), v, z) for v in run_(1.8, UPY(z)-.1, .9)], .017, 4, 'grey')
        for i in range(int((2*F0-20)/2.35)):                                                      # two rows of scuttles down her side, one abaft the step
            z = F0-9-2.35*i
            if i % 9 != 6 and z > zl+8: sc(F, sg, z, min(UPY(z)-1.6, m+.75) if z > ZB else MY(z)-1.55, .16, HL)
            if i % 7 not in (2, 5) and zl+14 < z < F0-10: sc(F, sg, z-1.1, 2.55, .15, HL)
        for z, w, h in OUTF:                                                     # the discharges of her pumps and condensers, dark round their mouths
            v0, v1 = .2, h; X = lambda e, v: HL(z+e, v); R = [[(sg*(X(e, v)+o), v, z+e) for e in (-w/2, 0, w/2)] for v, o in ((v0, .02), (v0+.35, .085), (v1-.1, .085), (v1, .02))]
            F.add([p for r in R for p in r], [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3)[::-1 if sg > 0 else 1] for i in range(3) for j in range(2)], 'dark'); F.tube([R[0][0], R[1][0], R[2][0], R[2][2], R[1][2], R[0][2]], .032, 5, 'grey')
        for z in (F0*.76, 41.6, -12.2, -52.4, zl*.86): [F.tube([(sg*(HL(z, a)-.02), a, z-.2), (sg*(HL(z, a)+.12), a, z-.2), (sg*(HL(z, a)+.12), a, z+.2), (sg*(HL(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(1.2, UPY(z)-.3, .37)]
        for z in (76, 60.4, 48, 34, 21, 8, -4.6, -16, -33, -56, -74): h = UPY(z)-.5; F.tube([(sg*(HL(z, h)-.05), h, z), (sg*(HL(z, h-.2)+.1), h-.2, z), (sg*(HL(z, 4)+.1), 4.0, z), (sg*(HL(z, 2.6)+.1), 2.6, z)], .05, 6, 'grey')
        for z in (F0-18, 70, 38, 12, -14, -40, -66, zl+14): F.push(on(sg, z, 3.7, HL)); F.box(.25, .48, .15, 0, 0, .03, .04, 'grey'); F.cube(.12, .14, .05, -.05, 0, .1, 'dark'); F.pop()                  # mooring staples
        one_anchor(F, sg, F0-15.2, UPY(F0-15)-2.3, 1.2)
        q_ = [(sg*(HL(z, m-.4)+.25), m-.4, z) for z in run_(BOOM[0], BOOM[1], 1.7)]; F.tube(q_, .12, 10, 'wood'); [F.box(.48, .12, .2, q_[k][0]-sg*.14, m-.56, q_[k][2], .02, 'grey') for k in (1, len(q_)//2, -2)]          # a boat boom along her side
        for z0, z1 in ((-30.0, -21.6), (19.0, 27.4)):                                   # her accommodation ladders, triced up
            x = sg*(HL(z0, 5)+.52); F.stairs((x, m-.1, z0), (x, m+.55, z1), .82); [F.beam((sg*(HL(z0, 5)-.1), m-.22, e), (x+sg*.45, m-.12, e), .09, .12, 'grey') for e in (z0+.6, (z0+z1)/2, z1-.6)]; F.box(1.0, .08, 1.35, x, m+.7, z1+.88, .02, 'grey')
        for z in GUARD: F.tube([(sg*(HL(z+e, 1.2)+o), 1.2, z+e) for e, o in ((-1.0, 0), (-.9, .5), (.9, .5), (1.0, 0))], .065, 7, 'grey')                                # guards over her screws
        # where her upper deck stops: her side swept down to her quarterdeck
        zz = run_(ZB, ZB-7.0, .7); hi = lambda z: lerp(MY(z), FY(ZB), .5+.5*math.cos(pi*min(1, (ZB-z)/6.9))); xo = lambda z, v: lerp(HL(z, MY(z)), L.half(ZB, FY(ZB)), max(0, (v-MY(z))/(FY(ZB)-MY(z))) if z > ZB-.1 else max(0, (v-MY(z))/(FY(ZB)-MY(z)))*.8)
        for d in (0, .05): R = [[(sg*(xo(z, lerp(MY(z), hi(z), t))-d), lerp(MY(z), hi(z), t), z) for t in (0, .33, .67, 1)] for z in zz]; grid(F, R, 'grey', flip=(sg > 0) == (not d))
        F.tube([(sg*(xo(z, hi(z))-.02), hi(z)+.01, z) for z in zz], .06, 6, 'grey')
    v = UPY(F0-1); F.lathe([(.22, 0), (.22, .3), (.12, .34), (.12, 0)], 0, v-.2, F0-.3, 'z', 18, 'grey')
GUARD = (-80.6, -84.2); BOOM = (44, 30)


# ---- the walls of her hangars ------------------------------------------------------------------------------------------------------------------------
LV = [lambda z: UPY(z)-.04, lambda z: 8.35, lambda z: 9.4, GAL, lambda z: U(z)+.03]
# openings in them: (aft end, fore end, from which level, to which, how deep)
OPEN = {1: [(38.6, 47.6, 0, 3, 2.6), (-39.2, -29.6, 0, 3, 2.6), (-85.0, -76.4, 0, 3, 2.2)], -1: [(18.6, 27.4, 0, 3, 2.6), (-58.6, -49.6, 0, 3, 2.6), (69.8, 74.6, 1, 2, 1.0)]}
_lift('akagi42', 'hangar_walls', hangar_walls=[("|{84, 89}", "|{40, 56, 70, -60, -80}")])


def busy(sg, z, v, r=.9):
    """Whether something of hers stands on her side there."""
    m = [q for _, b in HAG[sg] for q in ((b-HR-.1, b+HR+.1, HY-1.0, HY+3.2), (b-1.7, b+1.7, 0, HY))]+[(a-.4, b+.4, LV[l0](a)-.3, LV[l1](a)+.3) for a, b, l0, l1, _ in OPEN[sg]]+([(a, b, 6.6, 12.2) for a, b in FSPAN] if sg < 0 else []); return any(a-r < z < b+r and c-r*.5 < v < d+r*.5 for a, b, c, d in m)
FSPAN = [(-3.4, 6.2), (7.0, 16.6)]
TRZ = [(-81.6, .9), (-73.4, 1.1), (-53.4, .8), (-26.4, 1.0), (-18.8, 1.2), (-11.6, .8), (-2.4, 1.1), (11.4, .9), (21.4, 1.2), (34.4, .8), (62.0, 1.0), (78.4, .9), (83.2, .7)]
PIPES = (-66.8, -47.6, -23.0, -5.6, 14.6, 29.4, 36.6, 58.6, 80.8)


def wall_fittings(out):
    """What stands on her hangars' sides from her upper deck up to the walk: laps and butts, the ventilators' trunks, pipes, doors and what hangs by them, scuttles."""
    B = P('Wall_Fittings'); B.port_seg = 8; out.append(B); C = P('Vent_Trunks'); out.append(C); pl = lambda sg, z, v: on(sg, z, v, XW)
    for sg in (1, -1):
        def lap(v, r, a=HB+.1, b=HF-.1):                                                   # a line along her side, broken where something stands
            run = []
            for z in run_(a, b, 1.3)+[None]:
                y = v(z) if z is not None and callable(v) else v
                if z is None or busy(sg, z, y, .0) or y < UPY(z):
                    if len(run) > 1: B.tube(run, r, 5, 'grey')
                    run = []
                else: run.append((sg*(XW(z, y)+.008), y, z))
        lap(lambda z: UPY(z)+.05, .05)
        for f in LV[1:-2]: y = f(0); lap(y, .03); lap(y-.75, .02)
        for z in run_(HB+2.0, HF-1.8, 2.05):                               # the butts of its plates
            a, b = UPY(z)+.1, GAL(z)-.15
            if not any(busy(sg, z, v, .1) for v in run_(a, b, .8)): B.tube([(sg*XW(z, v), v, z) for v in run_(a, b, 1.1)], .014, 4, 'grey')
        TR_ = [(z, w, UPY(z)+.02, GAL(z)-(.5 if i % 3 else 1.3)) for i, (z, w) in enumerate(TRZ) if not any(busy(sg, z, v, .3) for v in run_(UPY(z)+.2, GAL(z)-.4, .6))]
        for z, w, v0, v1 in TR_:                                                        # the trunks of her hangars' ventilators, their louvred mouths at the head
            d = .34; q = run_(v0, v1, 1.2)
            C.add([(sg*(XW(z, v)+o-.02), v, z+e) for v in q for e, o in ((-w/2, 0), (-w/2, d), (w/2, d), (w/2, 0))], [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4)[::1 if sg < 0 else -1] for i in range(len(q)-1) for j in range(3)], 'grey')
            C.add([(sg*(XW(z, v1)+o-.02), v1, z+e) for e, o in ((-w/2, 0), (-w/2, d), (w/2, d), (w/2, 0))], [(0, 1, 2, 3)[::1 if sg < 0 else -1]], 'grey')
            with C.at(pl(sg, z, v1-.55) @ T(0, 0, d-.02)): louvre(C, w-.2, .7)
            for t in (.2, .55): C.push(pl(sg, z, lerp(v0, v1, t))); C.box(w+.08, .1, .05, 0, 0, d, .012, 'grey'); C.pop()
        PZ = [z for z in PIPES if not any(busy(sg, z, v, .2) for v in run_(UPY(z)+.2, GAL(z)-.2, .6)) and not any(abs(z-t) < w/2+.5 for t, w, *_ in TR_)]
        for z in PZ:
            for e, r in ((0, .06), (.2, .045), (.36, .03)): B.tube([(sg*(XW(z, v)+r+.03), v, z+e) for v in run_(UPY(z), GAL(z)-.05, .9)], r, 7, 'grey')
            for t in (.2, .5, .8): B.push(pl(sg, z+.18, lerp(UPY(z), GAL(z), t))); B.cube(.62, .07, .16, 0, 0, .06, 'grey'); B.pop()
        TK = [(z, w/2+.4) for z, w, *_ in TR_]+[(z+.15, .5) for z in PZ]; n = 0
        for i, z in enumerate(run_(HB+1.6, HF-1.6, 1.55)):                                      # doors, reels, lockers, rungs, floats lashed on, scuttles over and between
            v = UPY(z)
            if any(abs(z-t) < w+.5 for t, w in TK) or busy(sg, z, v+.9, .75): continue
            k = n % 9; n += 1
            if k in (0, 5): dr(B, sg, z, v+.12, XW, .7, 1.58); B.push(pl(sg, z, v+1.85)); lamp_(B, 0, 0, 0, 0); B.pop()
            elif k == 2: B.push(pl(sg, z, v+1.0)); B.push(RX(pi/2)); raft_flat(B, 0, .18, 0, 1.3, 1.5, .15); B.pop(); B.pop()
            elif k == 3: B.push(pl(sg, z, v)); hosereel(B, 0, .02, .4, 0, .28, .42); B.pop()
            elif k == 4: B.push(pl(sg, z, v)); B.locker(0, 0, .26, 1.1, .85, .45, 0, 'grey'); B.pop()
            elif k == 6: [B.tube([(sg*(XW(z, a)-.02), a, z-.2), (sg*(XW(z, a)+.13), a, z-.2), (sg*(XW(z, a)+.13), a, z+.2), (sg*(XW(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(v+.3, GAL(z)-.25, .35)]
            elif k == 7: B.push(pl(sg, z, v+1.05)); jbox(B, 0, 0, 0, 0, .34, .42, .8); B.pop()
            elif k == 8: B.push(pl(sg, z, v+1.0)); valve(B, 0, 0, 0, 0, .15, .6, .9); B.pop()
            else: sc(B, sg, z, v+1.45, .16, XW)
            if k != 6 and not busy(sg, z, GAL(z)-.75, .4) and GAL(z)-.75 > v+2.1: sc(B, sg, z+.3, GAL(z)-.75, .15, XW)


# ---- her flight deck and its edges ----------------------------------------------------------------------------------------------------------------------
SHEAVE = (-101, -88, -74.6, -56, -48.6, -39.8, -11.4, 1.0, 13.4, 49.2, 59.6, 74.6, 88)
def leg_at(sg, z, r=2.9): return any(abs(z-b) < r for _, b in HAG[sg]) or (sg < 0 and 18 < z < 48)
_lift('ryujo', 'flight_deck', 'deck_edges', flight_deck=[("(-7.5, -5.0, -2.5, 0, 2.5, 5.0, 7.5)", "(-8.4, -5.6, -2.8, 0, 2.8, 5.6, 8.4)"), ("XW(z, 13)", "XW(z, 11)")], deck_edges=[("run_(ZA+2, 53, 2.6)", "run_(ZA+2, ZF-2, 2.6)"), ("(-78, -71, -64.8, -56.6, -44, -36, -29.6, -21.2, 47.6)", "SHEAVE"), ("f0, f1 = -88.4, -70.4", "f0, f1 = NETS"), ("z = -84.2; x = E(sg, z); w = 4.0", "z = WINGZ; x = E(sg, z); w = 4.0"), ("(sg*(8.0), 11.2, -82.4)", "(sg*(x-2.6), FDY(z)-2.4, z)"), ("((ZF, 1, .5), (ZA, -1, .7))", "((ZF, 1, .45), (ZA, -1, .6))")])
NETS = (-103.8, -91.0); WINGZ = -100.6


def deck_beams(out):
    """What carries her flight deck past her hangars at both ends: deep cross girders, the pillars under them, their arched heads."""
    Q = P('Deck_Pillars'); Q.crease = 38; out.append(Q)
    for z in run_(HF+1.0, ZF-.4, 1.5): a = min(E(1, z), E(-1, z))-.2; Q.slab(-a, a, U(z)-.5, U(z)+.02, z-.03, z+.03, 'grey'); Q.slab(-a, a, U(z)-.55, U(z)-.5, z-.12, z+.12, 'grey')
    for x in (-5.4, -2.7, 0, 2.7, 5.4): q_ = run_(HF, ZF-.5, 2.0); [Q.beam((x, U(a)-.22, a), (x, U(b)-.22, b), .06, .42, 'grey') for a, b in zip(q_, q_[1:])]
    for z0, z1, x0, x1, w, d in PILLARS:
        for sg in (1, -1):
            if x0 == 0 and sg < 0: continue
            y0 = MD(x0, z0); a, b = Vector((sg*x0, y0-.03, z0)), Vector((sg*x1, U(z1)-.5, z1)); Q.loft([[(p.x+sx*w/2*k, p.y, p.z+sz*d/2*k) for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))][::-1] for p, k in ((a, 1.12), (a.lerp(b, .06), 1.0), (a.lerp(b, .8), 1.0), (a.lerp(b, 1), 1.5))], 'grey', caps=True)
            for t in (.3, .55, .78): c = a.lerp(b, t); Q.box(w+.05, .05, d+.05, c.x, c.y, c.z, .01, 'grey')
            c = a.lerp(b, .5); Q.push(T(c.x, 0, c.z+d/2)); Q.rungs(0, y0+.5, U(z1)-.9, 0, 'z+', .36, .33, .11) if abs(z1-z0) < .3 else None; Q.pop()
    for z in run_(ZA+4, HB-3, 7.0): a = min(E(1, z), 8.4); Q.beam((-a, U(z)-.68, z), (a, U(z)-.68, z), .3, .5, 'grey')
PILLARS = [(101.6, 102.6, 4.3, 5.6, .6, .85), (96.0, 96.0, 5.4, 6.4, .5, .7), (-101.0, -101.0, 0, 0, .8, 1.0), (-103.6, -99.6, 5.4, 7.6, .62, 1.3)]


# ---- her forecastle, the platform of her bow guns --------------------------------------------------------------------------------------------------------
def rnd(w, za, zf, c, n=7): return [(w, za), (w, zf-c)]+[(w-c+c*math.cos(t), zf-c+c*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]


def capstan(F, x, y, z, k=1.0, head=.72):
    F.lathe([(r*k, h*k) for r, h in ((1.0, -.03), (1.0, .08), (.82, .14), (.66, .26), (.5, .4), (.45, .78), (.5, 1.02), (.7, 1.15), (.7, 1.28), (.56, 1.4), (0, 1.42))], x, y, z, 'y', 32, 'grey')
    for i in range(8): a = 2*pi*i/8; F.beam((x+.48*k*math.cos(a), y+.34*k, z+.48*k*math.sin(a)), (x+.53*k*math.cos(a), y+1.0*k, z+.53*k*math.sin(a)), .08*k, .08*k, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); u = lambda x, z: MD(x, z); e = F0
    for sg in (1, -1):
        zh, xh, zc, xc = e-10.6, sg*1.3, e-18.2, sg*1.8; n = 16; f_ = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.0, t)); F.cable([(f_(i/n)[0], u(*f_(i/n))+.11, f_(i/n)[1]) for i in range(n+1)]+[(xc, u(xc, zc)+.46, zc+.55)], .08); F.lathe([(.54, 0), (.54, .16), (.4, .28), (.27, .28), (.27, .02), (0, .02)], xh, u(xh, zh), zh+.1, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f_(t); F.box(.46, .3, .95, x, u(x, z)+.17, z, .04, 'grey'); F.beam((x, u(x, z)+.28, z), (x, u(x, z)+.6, z-.38), .075, .075, 'dark')
        capstan(F, xc, u(xc, zc), zc, .95); F.lathe([(.12, 0), (.1, .76), (0, .78)], xc+sg*1.2, u(xc, zc), zc-.9, 'y', 12, 'grey'); F.handwheel(.27, xc+sg*1.2, u(xc, zc)+.84, zc-.9, ax='y', mat='dark', knob=False)
        for z, w, r, hh in ((e-6.2, 1.5, .26, .8), (e-14.6, 3.2, .3, .9), (e-21.4, 4.4, .32, .95), (e-23.6, 2.0, .3, .9)): mushroom(F, sg*w, u(w, z), z, r, hh)
        wire_reel(F, sg*4.1, u(4.1, e-24.6), e-24.6, 0); F.locker(sg*3.0, u(3, HF+1.2), HF+.9, 1.3, .8, .5, 0, 'grey')
        lines_on(F, side([(ME(z)-.12, z) for z in run_(HF-4, e-1.2, 1.6)], sg), lambda x, z: MD(x, z)-.01, every=1.75)
        for z in (e-12.4, e-22.6): bitt(F, sg*(ME(z)-.72), u(ME(z)-.72, z), z, 0, .14, .5, .72)
        for z in (e-8.0, e-17.6): chock(F, sg*(ME(z)-.24), u(ME(z)-.3, z), z, sg*.2, 1.0, .4)
        q = side([(ME(z)-.1, z) for z in run_(ZB+.2, HF-5.0, 2.4)], sg)                               # the rail along her upper deck, broken where her guns' pillars and her funnels stand
        gap = sorted([(b-1.9, b+1.9) for _, b in HAG[sg]]+([(a-.4, b+.4) for a, b in FSPAN] if sg < 0 else [])); at = ZB+.3
        for a, b in gap+[(HF-5.0, 0)]:
            if a-at > 1: lines_on(F, side([(ME(z)-.1, z) for z in run_(at, a, 2.4)], sg), lambda x, z: MD(x, z)-.01, every=2.0)
            at = b
    K_.gear(F, tuple(fr(z) for z in (e-3.4, e-9.6, e-20.6)), tuple(fr(z) for z in (e-6.8, e-16.6)), (), nets=(), rafts=()); hatch(F, 0, u(0, e-15.0), e-15.0, .95, 1.3); hatch(F, 0, u(0, e-22.4), e-22.4, .9, 1.2); capstan(F, 0, u(0, e-5.2), e-5.2, .72)
    b = u(0, e-2.0); F.tube([(.3, b, e-2.0), (.3, b+3.9, e-1.5)], .048, 8, 'grey'); F.lathe([(.085, 0), (.085, .085), (0, .13)], .3, b+3.9, e-1.5, 'y', 10, 'grey'); [F.rod((.3+q*.55, b, e-2.7), (.3, b+1.8, e-1.8), .026, 5, 'grey') for q in (-1, 1)]
    # her hangars' fore wall: doors, scuttles, louvres, rungs, pipes, a walk across it
    z = HF+.01; v = UPY(z); w = XW(HF, 9)
    for q in (-1, 1):
        F.door(q*1.9, v+.12, z, 'z+', .76, 1.62); F.door(q*3.6, 10.0, z, 'z+', .7, 1.5) if U(HF) > 11.7 else None; [F.port(q*x, y, z, 'z+', .16) for x, y in ((3.1, v+1.5), (4.2, v+1.5), (5.3, v+1.5), (.8, 11.4), (2.4, 11.4), (5.0, 11.4))]
        F.push(T(q*4.7, 9.0, z)); louvre(F, 1.1, .7); F.pop(); F.rungs(q*(w-.45), v+.3, U(HF)-.3, z, 'z+', .4, .33, .12); steam(F, [(q*.5, v, z+.1), (q*.5, U(HF), z+.1)], .07, .2, 1.6); F.push(T(q*2.8, v+1.0, z)); jbox(F, 0, 0, 0, 0, .34, .42, .8); F.pop(); [F.tube([(q*x, v, z), (q*x, U(HF), z)], .016, 4, 'grey') for x in (1.3, 2.5, 4.0, 5.6)]
    deck_plate(F, [(w-.2, z), (w-.2, z+1.0), (-w+.2, z+1.0), (-w+.2, z)], 9.9, .08, 'dark'); lines_on(F, [(w-.25, z+.95), (-w+.25, z+.95)], 9.9, every=1.4); [knee(F, (x, z), (x, z+.95), 9.82, .6, .05) for x in run_(-w+.4, w-.4, 1.7)]


def bow_guns(out):
    """The platform before her flight deck's end with three of her 25 mm twins on it, the drum of their director on its own column ahead of them."""
    A = P('Bow_Platform'); A.crease = 38; out.append(A); za, zf, w = ZF-3.2, 108.4, 5.25; o = rnd(w, za, zf, 1.7); f = whole(o); v = BY
    A.prism(f, v-.1, v-.002, 'grey', top=False); A.prism(f, v-.002, v, 'deck', bottom=False); tread(A, whole(rnd(w-.3, za+.3, zf-.3, 1.5)), v, .55, inside=lambda x, z: all((x-a)**2+(z-b)**2 > 1.1 for a, b in BOWG)); q = whole([p for p in o if p[1] > ZF+.4 or p == o[1]]+[]) if False else whole([(w, ZF+.35)]+o[1:]); screen(A, q, v-.06, v+.95, .7)
    for z in run_(za+.4, zf-.5, 1.1): x = w-.15 if z < zf-1.7 else w-1.7+math.sqrt(max(0, 1.7**2-(z-zf+1.7)**2))-.1; A.slab(-x, x, v-.42, v-.1, z-.03, z+.03, 'grey'); A.slab(-x, x, v-.46, v-.42, z-.09, z+.09, 'grey')
    for x in (-3.9, -1.3, 1.3, 3.9): A.beam((x, v-.28, za), (x, v-.28, zf-.9), .06, .34, 'grey')
    for x, z in BOWG: A.lathe([(.98, 0), (.98, .028), (.86, .036), (0, .02)], x, v, z, 'y', 32, 'grey')
    P_ = [(3.4, 107.0), (3.6, 103.6), (1.5, 107.4)]
    for sg in (1, -1):
        for x, z in P_: y = MD(x, z) if ME(z) > x+.2 else MD(ME(z)-.3, z); xx = min(x, ME(z)-.3); A.lathe([(.32, 0), (.32, .05), (.19, .1), (.16, .16), (.16, v-.46-y)], sg*xx, y, z, 'y', 16, 'grey'); A.front([(sg*xx, v-.45), (sg*(xx-.9), v-.45), (sg*xx, v-1.4)][::sg], .05, z, mat='grey')
        A.beam((sg*min(3.4, ME(107)-.3), MD(2.5, 107)+.3, 107.0), (sg*3.6, v-.6, 103.6), .1, .1, 'grey'); A.beam((sg*3.6, MD(3.6, 103.6)+.3, 103.6), (sg*min(3.4, ME(107)-.3), v-.6, 107.0), .1, .1, 'grey')
        for x, z in ((4.6, 104.9), (1.65, 105.4)): A.locker(sg*x, v, z, .9, .6, .4, 0, 'grey')
    x, z = 0, 109.5; y = MD(0, z); A.lathe([(.5, 0), (.5, .06), (.34, .14), (.3, v-1.2-y), (.62, v-.75-y), (.95, v-.35-y), (.98, v-.2-y), (.98, v+.9-y), (1.0, v+.92-y), (1.0, v+1.0-y), (.7, v+1.12-y), (0, v+1.14-y)], x, y, z, 'y', 40, 'grey'); [A.ring(.985, .02, x, t, z, 'y', 40, 5, 'grey') for t in (v-.05, v+.45)]                          # the director's drum, shut under its lid
    for a in (-.7, 0, .7): A.push(T(x, 0, z) @ RY(a)); A.port(0, v+.62, .97, 'z+', .12); A.pop()
    A.push(T(x, 0, z) @ RY(pi)); A.door(0, v-.12, .97, 'z+', .5, .95); A.rungs(0, y+.4, v-.6, .34, 'z+', .34, .32, .3); A.pop(); A.beam((-.5, v+1.13, z), (.5, v+1.13, z), .05, .05, 'grey')


# ---- the walk along her flight deck -----------------------------------------------------------------------------------------------------------------------
def gone(sg, z): return sg < 0 and any(a-.3 < z < b+.3 for a, b in FSPAN)                 # where her funnels come out no walk runs
_lift('ryujo', 'gallery', gallery=[("([(HB+.4, HF)] if sg > 0 else [(HB+.4, -17.6), (-.4, HF)])", "WALK[sg]"), ("{-27.0, -22.0}", "{51.2, 46.6, 18.4}"), ("or -28 < z < -21: continue\n                k = i % 5", "or gone(sg, z): continue\n                k = i % 5"), ("z > 53.8 or -28 < z < -21", "gone(sg, z)"), ("XW(a, 12)", "XW(a, 11)"), ("ladder(A, (sg*(g_-.45), y, z-.9), (sg*(g_-.45), FDY(z)-.12, z+.45), .54)", "ladder(A, (sg*(g_-.45), y, z-.7), (sg*(g_-.45), FDY(z)-.12, z+.45), .54)")])
WALK = {1: [(HB+.4, 80.0)], -1: [(HB+.4, FSPAN[0][0]-.5), (FSPAN[1][1]+.5, 80.0)]}


def tubs(out):
    """Her light guns in their tubs at the walk's edge, their sights in smaller ones; a searchlight on its stage."""
    for sg in (1, -1):
        C = P('Gun_Tubs_'+('P' if sg > 0 else 'S')); C.crease = 36; out.append(C)
        for z in A25[sg]: gun_tub(C, sg, tubx(sg, z), GAL(z)+.1, z, TR, 1.0, XW(z, 9)+.05, depth=1.7)
        for z in SIGHT[sg]: x = tubx(sg, z)-.25; gun_tub(C, sg, x, GAL(z)+.1, z, 1.08, 1.15, XW(z, 9)+.05, bench=False, frame=False, depth=1.4); sight95(C, sg*x, GAL(z)+.1, z, sg*pi/2)
        for s, z in LAMPED:
            if s != sg: continue
            x = E(sg, z)+1.7; v = GAL(z)+.05; cup(C, sg, x, v, z, 1.65, 1.5, XW(z, 10)); lines_on(C, [(sg*(x+1.57*math.cos(a)), z+1.57*math.sin(a)) for a in [lerp(-2.1, 2.1, i/14) for i in range(15)]][::sg], v, every=.9); LAMPS.append((sg*x, v+.02, z, sg))


# ---- the platforms of her 12.7 cm --------------------------------------------------------------------------------------------------------------------------
def sponsons(out):
    A = P('Sponsons'); A.crease = 38; out.append(A); B = P('Sponson_Gear'); out.append(B); v = HY
    for sg in (1, -1):
        for i, (x, z) in enumerate(HAG[sg]):
            w = XW(z, v)-.05; R = HR; a0 = 1.15; o = [(w, z-R-.25), (x-.6, z-R)]+[(x+R*math.sin(a)*1.0, z-R*math.cos(a)) for a in [pi*k/16 for k in range(1, 16)]]+[(x-.6, z+R), (w, z+R+.25)]; s = side(o, sg); A.prism(s, v-.1, v-.002, 'grey', top=False); A.prism(s, v-.002, v, 'deck', bottom=False); A.tube([(a, v-.05, b) for a, b in s], .055, 6, 'grey')
            screen(A, side(o[1:-1], sg), v-.08, v+1.05, .8)                                                 # its splinter shield, as high as the gun's trunnions want it
            # under it: two deep webs out from her side, ribs across, the pillar's cone and the great strut down to her side
            HL = lambda y, zz: L.half(zz, min(y, UPY(zz)))
            for e in (-1.55, 0, 1.55): kx = x+(R-.35 if e == 0 else R-1.0); lo = v-1.9; A.front([(sg*(w-.05), v-.1), (sg*kx, v-.1), (sg*kx, v-.4), (sg*(x-.4), v-.95), (sg*(HL(UPY(z), z)-.1), UPY(z)-.02), (sg*(w-.05), UPY(z)-.02)][::sg], .07, z+e, mat='grey')
            for k in range(9): a = pi*(k+.5)/9; A.beam((sg*x, v-.24, z), (sg*(x+(R-.06)*math.sin(a)), v-.2, z-(R-.06)*math.cos(a)), .05, .24, 'grey')
            A.lathe([(1.75, v-.1), (1.7, v-.5), (1.1, v-.95), (.5, v-1.35), (0, v-1.4)][::-1], sg*x, 0, z, 'y', 32, 'grey')
            y1 = 3.6; f = Vector((sg*(HL(y1, z)-.05), y1, z)); h = Vector((sg*(x+.2), v-1.15, z)); d = (h-f).normalized(); A.tube([tuple(f), tuple(h)], .34, 16, 'grey'); A.lathe([(.62, 0), (.62, .08), (.4, .2)], *f, 'x' if sg > 0 else '-x', 20, 'grey'); [A.tube([tuple(f.lerp(h, t)-d*.04), tuple(f.lerp(h, t)+d*.04)], .39, 16, 'grey') for t in (.25, .5, .75)]
            B.lathe([(1.95, 0), (1.95, .03), (1.7, .05), (0, .05)], sg*x, v, z, 'y', 44, 'grey'); B.bolts(28, 1.84, sg*x, v+.04, z, r=.024); tread(A, [(sg*(w+.2), z-R+.2), (sg*(x+R-.5), z-R+1.0), (sg*(x+R-.5), z+R-1.0), (sg*(w+.2), z+R-.2)], v, .55, inside=lambda p, q: (p-sg*x)**2+(q-z)**2 > 4.0 and (p-sg*x)**2+(q-z)**2 < (R-.25)**2 or abs(p) < x-1.2 and (p-sg*x)**2+(q-z)**2 > 4.0)
            for d in (-1, 1): dr(B, sg, z+d*2.2, v+.1, XW, .7, 1.56); B.push(on(sg, z+d*.8, v, XW)); B.locker(0, 0, .28, 1.3, 1.1, .5, 0, 'grey'); B.pop(); fuze_box(B, sg*(x-1.9), v, z+d*2.5)
            B.push(on(sg, z, v+2.2, XW)); lamp_(B, 0, 0, 0, 0); B.pop(); phone(B, sg*XW(z+1.5, v), v+1.3, z+1.5, sg*pi/2); extinguisher(B, sg*XW(z-1.5, v), v+.7, z-1.5, sg*pi/2)
            for d in (-1, 1):                                                          # the ladder down to her upper deck, and up to the walk
                if d > 0: B.stairs((sg*(w+.75), UPY(z), z+R+2.9), (sg*(w+.75), v, z+R+.3), .6)
                else: ladder(B, (sg*(w+.55), v, z-R+.35), (sg*(w+.55), GAL(z)+.05, z-R-.95), .56)


def bays(out):
    """The houses that shut in the walk between her guns, flush with her deck's edge: doors, scuttles, a louvre, stiffeners."""
    B = P('Side_Houses'); B.crease = 34; out.append(B)
    for sg, a, b, y0 in BAYS:
        X = lambda z: E(sg, z)-.12; o = [(XW(a, 9)-.02, a), (X(a), a)]+[(X(z), z) for z in run_(a, b, 2.0)[1:-1]]+[(X(b), b), (XW(b, 9)-.02, b)]; s = side(o, sg); y1 = U((a+b)/2)+.02; B.wall(s, y0-.1, y1, .05); B.prism(s, y0-.1, y0-.02, 'grey', top=False); L_ = Line(s); fn.seams(B, L_, y0, y1, 1.1, laps=((y0+y1)/2,)); n = max(2, round((L_.L-1.6)/1.3))
        for i in range(n):
            t = .8+(L_.L-1.6)*(i+.5)/n
            with B.at(L_.frame(t, 0, .03)): (B.door(0, y0+.1, 0, 'z+', .68, 1.52) if i % 4 == 1 else louvre(B.push(T(0, y0+1.3, 0)) or B, .7, .5) if i % 4 == 3 else B.port(0, y0+1.45, 0, 'z+', .16)); B.pop() if i % 4 == 3 else None
        for z in run_(a+.5, b-.5, 1.4): knee(B, (sg*(XW(z, 9)-.03), z), (sg*(X(z)-.03), z), y0-.1, min(1.4, y0-UPY(z)-.3), .05)
BAYS = [(-1, 57.0, 62.6, 8.8), (1, 57.0, 62.4, 9.2), (1, -58.6, -47.2, 9.4), (-1, -74.0, -67.4, 9.4)]


# ---- her two funnels, turned out and down over the water to starboard ------------------------------------------------------------------------------------------
FUN = [dict(path=[(8.6, 9.3, 14.0), (10.4, 10.0, 13.7), (12.2, 10.55, 13.1), (14.0, 10.5, 12.3), (15.5, 9.6, 11.5), (16.5, 8.1, 10.8), (17.0, 6.6, 10.4)], a=3.35, b=1.3),
       dict(path=[(8.6, 9.3, 3.6), (10.4, 10.0, 3.3), (12.2, 10.55, 2.7), (14.0, 10.5, 1.9), (15.5, 9.6, 1.1), (16.5, 8.1, .4), (17.0, 6.6, 0)], a=3.35, b=1.3)]
def funnel(out):
    for i, f in enumerate(FUN):
        A = P(f'Funnel_{i+1}'); A.crease = 40; out.append(A); sg = -1; a, b = f['a'], f['b']; path = [(sg*x, y, z, 1.0) for x, y, z in smooth(f['path'], 5)]; m = len(path); path = [(x, y, z, 1.0) for (x, y, z, _), k in zip(path, range(m))]; R = duct(path, a, b, 48, .42); n = len(R[0]); A.loft(R, 'grey', caps=False)
        e = Vector(path[-1][:3]); t = (e-Vector(path[-3][:3])).normalized(); s_ = t.cross(Vector((0, 1, 0))).normalized(); u = s_.cross(t).normalized(); sg_ = lambda v, p: math.copysign(abs(v)**p, v)
        rg = lambda s, k, g=0: [tuple(e+t*s+s_*((a*k+g)*sg_(math.cos(q), .58))+u*((b*k+g)*sg_(math.sin(q), .58))) for q in [2*pi*(j+.5)/n for j in range(n)]]
        # the black head: a lagged band round the mouth, its hoops and its stiffening bars; the grating over it, dark throat behind
        A.loft([rg(-2.1, 1, .02), rg(-2.0, 1, .07), rg(.12, 1, .07), rg(.16, 1, .02), rg(.12, 1, -.12)], 'black', caps=False); I = [rg(.1, 1, -.12), rg(-.4, 1, -.16), rg(-1.8, .92)]; A.loft(I, 'black', caps=False); A.add(I[-1], [tuple(range(n))[::-1], tuple(range(n))], 'black')
        for s in (-2.0, -1.0, .1): A.tube(rg(s, 1, .09), .05, 6, 'black', closed=True)
        J = [j for j in range(n) if j % 6 == 2]; [A.tube([rg(-2.0, 1, .1)[j], rg(.1, 1, .1)[j]], .04, 5, 'black') for j in J]
        for k in run_(-.88, .88, .11): h = b*(1-abs(k)**3.4)**.29*.96; A.beam(tuple(e+t*.06+s_*a*k-u*h), tuple(e+t*.06+s_*a*k+u*h), .035, .09, 'dark')
        for k in (-.5, 0, .5): h = a*(1-abs(k)**3.4)**.29*.97; A.beam(tuple(e+t*.06-s_*h+u*b*k), tuple(e+t*.06+s_*h+u*b*k), .035, .07, 'dark')
        # hoops and seams of its casing, the collar at its root, the hatch on its back with its rails, the steam pipes laid round its bend
        for k in range(3, m-9, 4): c = Vector(path[k][:3]); A.tube([tuple(Vector(q)+(Vector(q)-c).normalized()*.02) for q in R[k]], .045 if k % 8 == 3 else .03, 5, 'grey', closed=True)
        for j in range(1, n, 6): A.tube([tuple(Vector(R[k][j])+(Vector(R[k][j])-Vector(path[k][:3])).normalized()*.01) for k in range(2, m-9)], .015, 4, 'grey')
        k0 = min(range(m), key=lambda q: abs(abs(path[q][0])-(XW(path[q][2], 9)+.15))); [A.tube([tuple(Vector(q)+(Vector(q)-Vector(path[k0+d][:3])).normalized()*g) for q in R[k0+d]], r, 7, 'grey', closed=True) for d, g, r in ((0, .08, .13), (1, .03, .06))]
        top = lambda k, s, h=.03: tuple(Vector(path[k][:3])+s_*s+Vector((0, 0, 0))+(Vector(path[min(m-1, k+1)][:3])-Vector(path[k-1][:3])).normalized().cross(s_).normalized()*-(b+h)); sgn = 1 if top(m//2, 0)[1] > path[m//2][1] else -1
        top = (lambda f_: (lambda k, s, h=.03: f_(k, s, h)) if sgn > 0 else (lambda k, s, h=.03: f_(k, s, -h-2*b)))(top); q0, q1 = 15, 23
        for s in (-1.7, 1.7): A.tube([top(k, s, .1) for k in range(q0, q1)], .045, 6, 'grey'); A.tube([top(k, s, .8) for k in range(q0, q1)], .018, 5, 'rail'); [A.rod(top(k, s, .05), top(k, s, .8), .017, 5, 'rail') for k in range(q0, q1, 2)]
        for k in range(q0, q1): A.beam(top(k, -1.7, .08), top(k, 1.7, .08), .05, .03, 'grey')
        hatchk = (q0+q1)//2; [A.beam(top(hatchk+d, -.9, .1), top(hatchk+d, .9, .1), .12, .05, 'grey') for d in (-2, 0, 2)]
        for o_, r in ((.24, .13), (.56, .09)): A.tube([tuple(Vector(path[k][:3])-s_*0+(s_*(a+o_) if s_.z > 0 else s_*-(a+o_))+Vector((0, .1, 0))) for k in range(k0, m-5)], r, 9, 'grey')
        # what carries it: a pair of struts from her side with a cross between, wire stays from her deck's edge to its mouth
        for d in (-1.9, 1.9):
            hd = Vector(path[int(m*.72)][:3])+s_*d-u*0; hd = hd+Vector((-sg*.5, -b*.98, 0)); ft = Vector((sg*(L.half(hd.z, 4.6)-.05), 4.6, hd.z)); A.beam(tuple(ft), tuple(hd), .18, .2, 'grey'); A.beam((sg*(L.half(hd.z, UPY(hd.z))-.2), UPY(hd.z), hd.z), tuple(hd+Vector((-sg*1.3, .5, 0))), .14, .16, 'grey'); A.box(.5, .5, .1, *ft, .02, 'grey')
        zz = e.z; h0 = [Vector((sg*(L.half(zz+d, 4.6)-.05), 4.6, zz+d)) for d in (-1.6, 1.6)]
        for d in (-1, 1): fn.stay(A, (sg*(E(sg, e.z+d*4.6)+.02), U(e.z)-.05, e.z+d*4.6), tuple(e-t*.6+s_*d*a*(1 if s_.z > 0 else -1)*.98), .018); fn.stay(A, (sg*L.half(e.z+d*5.2, 4.2), 4.2, e.z+d*5.2), tuple(e-t*.1+s_*d*a*(1 if s_.z > 0 else -1)*.98), .018)


# ---- her island -----------------------------------------------------------------------------------------------------------------------------------------
S1, S2, S3 = BR+2.25, BR+4.2, BR+6.45                                                     # its stages: the first's roof, the compass bridge's floor, the open bridge's
def loc(o): return o
def round_(w, za, zf, c, ca, n=7):
    """A long outline rounded at both ends: from its port side aft, forward, round and back."""
    f = [(w-c+c*math.cos(t), zf-c*1.15+c*1.15*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]; a = [(w-ca+ca*math.sin(t), za+ca-ca*math.cos(t)) for t in [pi/2*i/n for i in range(1, n+1)]]; h = [(w-ca, za)]+a+f; return h+[(-x, z) for x, z in h[::-1]]
A1 = round_(1.72, -5.5, 4.55, 1.5, .9); A2 = round_(1.66, -1.75, 4.45, 1.45, .5)
GL = [(1.8, -.35), (1.8, 3.35), (.95, 4.95), (-1.25, 4.95), (-2.15, 4.15), (-2.15, -.35)]               # the glazed bridge: flats set round its face, broader to starboard
def island(out):
    """Its two lower stages: rounded plate shells one on the other, belts at each deck, the long after stage with its own open deck, doors, scuttles, lockers built on."""
    B = P('Island'); B.crease = 34; out.append(B); B.push(T(XI, 0, ZI)); L1, L2 = Line(A1), Line(A2)
    B.wall(A1+[A1[0]], BR, S1-.06, .05); [B.tube([(x, y, z) for x, z in outset(A1, .02, True)], r, 6, 'grey', closed=True) for y, r in ((BR+.05, .05), (S1-.1, .07))]; fn.seams(B, L1, BR, S1-.12, 1.05, laps=(BR+1.12,), skip=lambda t, y: False)
    o1 = outset(A1, .1, True); B.prism(o1, S1-.07, S1-.002, 'grey', top=False); B.prism(o1, S1-.002, S1, 'deck', bottom=False); tread(B, round_(1.5, -5.2, -1.9, .3, .7), S1, .46)
    B.wall(A2+[A2[0]], S1, S2-.1, .05); [B.tube([(x, y, z) for x, z in outset(A2, .02, True)], r, 6, 'grey', closed=True) for y, r in ((S1+.05, .05), (S2-.16, .06))]; fn.seams(B, L2, S1, S2-.16, 1.05, laps=((S1+S2)/2,))
    at = lambda M, f, y, off=.03: M.frame(M.where(f), y, off)
    for i, z in enumerate((-4.4, -3.3, -.2, .9, 2.2, 3.1)):
        for s in (1, -1):
            if (i, s) in ((3, 1), (1, -1)): continue
            B.port(s*1.74, BR+1.5, z, 'x+' if s > 0 else 'x-', .15)
    for s in (1, -1):
        for z in (-1.0, .4, 1.5, 2.5): B.port(s*1.68, S1+1.25, z, 'x+' if s > 0 else 'x-', .14)
        B.door(s*1.74, BR+.13, .9 if s > 0 else -3.3, 'x+' if s > 0 else 'x-', .72, 1.62)
        for z, r in ((-2.2, .055), (-2.36, .035), (1.75, .045)): steam(B, [(s*1.83, BR+.05, z), (s*1.83, S1-.12, z)] if z < -1.8 else [(s*1.83, BR+.05, z), (s*1.83, S1-.1, z), (s*1.77, S1+.1, z), (s*1.77, S2-.2, z)], r, .1, 1.0, sec=8)
        with B.at(T(s*1.74, BR+1.1, -1.35) @ RY(s*pi/2)): louvre(B, .62, .5)
        with B.at(T(s*1.74, BR+1.0, 3.0) @ RY(s*pi/2)): jbox(B, 0, 0, 0, 0, .34, .44, .7)
        extinguisher(B, s*1.75, BR+.75, 1.55, s*pi/2); lamp_(B, s*1.74, BR+1.85, .35 if s > 0 else -2.75, s*pi/2)
    for f in (-.75, 0, .75): t = L2.L/2+f*1.0; B.push(L2.frame(t, S1+1.25, .03)); B.port(0, 0, 0, 'z+', .14); B.pop(); t = L1.L/2+f*1.25; B.push(L1.frame(t, BR+1.5, .03)); B.port(0, 0, 0, 'z+', .15) if f else B.box(.5, .4, .22, 0, -.2, .06, .03, 'grey'); B.pop()
    # built on its inboard side: the shelter over the ladder down, sloped at its head; hose, reel and lockers by it
    q = [(1.7, -1.1), (2.45, -1.1), (2.45, .15), (1.7, .15)]; B.prism(q, BR, BR+.62, 'grey'); B.add([(1.72, BR+.62, -1.1), (2.45, BR+.62, -1.1), (2.45, BR+.62, .15), (1.72, BR+.62, .15), (1.72, BR+1.85, -1.1), (1.72, BR+1.85, .15)], [(1, 4, 5, 2), (0, 4, 1), (3, 2, 5)], 'grey'); B.tube([(1.74, BR+1.86, -1.1), (2.46, BR+.63, -1.1), (2.46, BR+.63, .15), (1.74, BR+1.86, .15)], .03, 5, 'grey')
    hosereel(B, 2.12, BR, -3.0, pi/2, .28, .42); B.locker(2.05, BR, 2.55, 1.1, .8, .45, pi/2, 'grey'); hosereel(B, -2.12, BR, 1.0, -pi/2, .28, .42); B.locker(-2.05, BR, -4.6, 1.2, .8, .45, -pi/2, 'grey')
    # the open deck on the after stage: rails, a pelorus, glasses, a flag locker, the ladder up
    r = [p for p in outset(A1, .03, True) if p[1] < -1.9]; a, b = [p for p in r if p[0] > 0], [p for p in r if p[0] <= 0]; ln = [(-1.72, -1.9)]+[(-x, z) for x, z in a[::-1]]+a+[(1.72, -1.9)]; lines_on(B, [(x*.97, z*.985) for i, (x, z) in enumerate(ln) if i in (0, 1, len(ln)-1) or i % 3 == 0], S1, every=.75)
    pelorus(B, -.55, S1, -4.75); big_glasses(B, 1.15, S1, -4.1, 2.2, .1); flagbag(B, 0, S1, -2.15, 1.5) if False else B.locker(.95, S1, -2.3, .9, .85, .42, 0, 'grey'); voicepipes(B, .3, S1, -4.95, pi, 2, 1.0); B.stairs((-1.05, S1, -4.35), (-1.05, S2, -2.35), .58)
    with B.at(T(.1, S1+.08, -1.76) @ RY(pi)): B.door(0, 0, 0, 'z+', .66, 1.5); B.port(-1.0, 1.25, 0, 'z+', .13)
    # the broad lip under the compass bridge: a flared skirt on knees all round out from the second stage
    g = GL; f2 = [(1.86, -2.35)]+[(x*1.03, z*1.012) for x, z in g[1:5]]+[(-2.24, .55), (-3.0, .35), (-3.55, -.35), (-3.75, -1.15), (-3.55, -1.95), (-3.0, -2.5), (-2.1, -2.75), (-1.45, -2.45), (-.6, -2.35)]; B.prism(f2, S2-.1, S2-.002, 'grey', top=False); B.prism(f2, S2-.002, S2, 'deck', bottom=False); B.tube([(x, S2-.05, z) for x, z in f2], .05, 6, 'grey', closed=True)
    for z in (-1.9, -1.0, 0, 1.0, 2.0, 3.0): knee(B, (1.63, z), (1.84, z), S2-.1, .5, .045, False, .08); knee(B, (-1.63, z), (-2.18 if z > .4 else -2.7, z), S2-.1, .75, .045, True, .1)
    for x, z in ((.9, 4.2), (0, 4.4), (-.9, 4.25)): knee(B, (x, z), (x*1.15, 4.92), S2-.1, .7, .045, False, .1)
    # her great signal lamp on the stage's round end, the pillar down from it to her deck, the wing for the lamp's man
    x, z = -2.72, -1.2; p0 = Vector((x, S2-.1, z)); B.tube([(x, S2-.1, z), (x+.35, BR+1.6, z), (x+.55, BR, z)], .15, 12, 'grey'); B.lathe([(.32, 0), (.32, .06), (.15, .14)], x+.55, BR, z, 'y', 16, 'grey'); LAMPS.append((XI+x, S2+.03, ZI+z, -1)); B.lathe([(.55, 0), (.55, .05), (0, .05)], x, S2, z, 'y', 24, 'grey')
    lines_on(B, [(-2.16, .5), (-2.95, .3), (-3.48, -.35), (-3.67, -1.15), (-3.48, -1.9), (-2.96, -2.42), (-2.1, -2.66), (-1.45, -2.37)][::-1], S2, every=.75)
    w = [(-3.6, -.7), (-4.2, -.85), (-4.35, -1.25), (-4.15, -1.62), (-3.66, -1.7)]; B.prism(w, S2-.55, S2-.48, 'grey') if False else B.prism(w[::-1], S2-.55, S2-.48, 'grey'); lines_on(B, w[::-1][1:-1] if False else w[1:-1][::-1], S2-.48, h=.85, every=.5); B.beam((-3.6, S2-.5, -1.2), (-4.1, S2-.5, -1.2), .1, .1, 'grey')
    B.pop()


def compass_bridge(out):
    """The compass bridge: its glazed face, the wall behind, the round trunk of the director rising through its after end, and what they steered and flew her by inside."""
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); B.push(T(XI, 0, ZI)); g = GL; G = Line(g); y0, h = S2+1.18, .78; top = S3-.1
    B.wall(g, S2-.02, y0, .05); B.wall(g, y0+h, top, .05); framed(B, G, y0, h, .74, t0=1.5, t1=G.L-2.1, mull=.1, visor=.16, wipe=2, deep=.05); B.wall([g[0], G.at(1.5)], y0, y0+h, .05); B.wall([G.at(G.L-2.1), g[-1]], y0, y0+h, .05)
    plated(B, outset(g, .012), S2, y0-.04, .8); [B.tube([(x, y, z) for x, z in outset(g, .02)], .028, 5, 'grey') for y in (y0-.04, y0+h+.03, S2+.06)]; [B.tube([(x*1.004, S2, z), (x*1.004, top, z)], .035, 6, 'grey') for x, z in g]
    B.wall([(-2.15, -.35), (-1.2, -.35)], S2, top, .05); B.wall([(1.2, -.35), (1.8, -.35)], S2, top, .05)
    with B.at(T(-1.72, S2+.08, -.38) @ RY(pi)): B.door(0, 0, 0, 'z+', .62, 1.6)
    with B.at(T(1.5, S2+1.5, -.38) @ RY(pi)): B.port(0, 0, 0, 'z+', .13)
    # the trunk: a round tower, its windowed look-out at this height, a door, the ladder up its side to the director's landing
    B.lathe([(1.36, S2), (1.36, S2+.95)], 0, 0, 0, 'y', 48, 'grey'); B.lathe([(1.36, S2+1.72), (1.36, S3+.02), (1.3, S3+.06), (1.3, S3+1.28), (1.42, S3+1.42), (1.42, S3+1.62), (0, S3+1.62)], 0, 0, 0, 'y', 48, 'grey'); [B.ring(r, .025, 0, y, 0, 'y', 48, 5, 'grey') for r, y in ((1.37, S2+.06), (1.37, S2+.93), (1.37, S2+1.74), (1.37, S3-.02), (1.31, S3+.6), (1.43, S3+1.52))]
    for i in range(20):
        a = 2*pi*(i+.5)/20
        if math.cos(a) > .3: B.push(RY(a)); B.cube(.46, .8, .05, 0, S2+1.33, 1.33, 'grey'); B.pop(); continue                    # forward it is inside the bridge
        B.push(RY(a)); B.cube(.4, .74, .03, 0, S2+1.33, 1.3, 'glass'); B.cube(.06, .82, .1, .213, S2+1.33, 1.34, 'grey'); B.cube(.44, .04, .09, 0, S2+.97, 1.345, 'grey'); B.cube(.44, .04, .09, 0, S2+1.7, 1.345, 'grey'); B.pop()
    with B.at(RY(pi*.86)): B.door(0, S2+.04, 1.36, 'z+', .5, .86) if False else B.box(.5, .34, .22, 0, S2+.5, 1.4, .03, 'grey')
    cage(B, RY(-pi*.72) @ T(0, 0, 1.34), S2+.1, S3+1.5, .42, .14, hoops=False)
    # inside: the compass on its stand, the wheel's telegraph pipes, a chart table, glasses at the windows, seats
    from takao_bridge import compass_stand_
    compass_stand_(B, -.2, S2, 3.0); voicepipes(B, -.2, S2, 4.5, 0, 3, 1.0); stand_box(B, 1.2, S2, 2.6, 1.2, 1); stand_box(B, -1.55, S2, 2.2, -1.4, 0); big_glasses(B, .75, S2, 3.9, .5, .1); big_glasses(B, -1.2, S2, 4.1, -.5, .1); B.locker(1.45, S2, .9, 1.4, .9, .4, pi/2, 'grey'); B.locker(-1.8, S2, .8, 1.4, .9, .4, -pi/2, 'grey')
    # outboard: her side light in its box, the signal yard's boom raked out with its two struts and halyards
    for s, x in ((1, 1.83), (-1, -2.18)): B.box(.32, .035, .7, s*0+x+s*.14, S2+.55, .2, .01, 'grey'); B.cube(.03, .36, .7, x+s*.02, S2+.75, .2, 'black'); B.lathe([(.08, 0), (.1, .03), (.1, .2), (.05, .26), (0, .27)], x+s*.16, S2+.57, .35, 'y', 12, 'red' if s > 0 else 'dark')
    a, b = Vector((-2.2, S3-.25, 1.5)), Vector((-8.4, S3-1.0, 1.0)); B.tube([tuple(a), tuple(b)], .05, 8, 'grey'); [B.rod((-2.2, y, z), tuple(a.lerp(b, t)), .035, 6, 'grey') for y, z, t in ((S3-.3, 2.7, .5), (S3-.3, .3, .5), (S3-1.6, 1.5, .5))]
    for t in (.42, .56, .7, .84, .97): c = a.lerp(b, t); B.cube(.05, .12, .05, c.x, c.y-.09, c.z, 'dark'); fn.stay(B, tuple(c-Vector((0, .15, 0))), (-2.6-2.9*t, GAL(33)+.15, 1.2-.6*t), .009)
    B.pop()


def open_bridge(out):
    """The open bridge on its roof: a plate screen set in flats, a corner cut out of it for a lamp and a loop, the rangefinder in its own box at the fore end, glasses on their pillars, her director over all."""
    B = P('Open_Bridge'); B.crease = 34; out.append(B); B.push(T(XI, 0, ZI)); f = [(1.9, -.45), (1.9, 3.45), (1.35, 5.05), (-1.3, 5.15), (-2.25, 4.3), (-2.25, -.45)]; B.prism(f, S3-.1, S3-.002, 'grey', top=False); B.prism(f, S3-.002, S3, 'deck', bottom=False); B.tube([(x, S3-.05, z) for x, z in f], .045, 6, 'grey', closed=True); tread(B, [(x*.9, z*.93) for x, z in f], S3, .5, inside=lambda x, z: x*x+z*z > 2.1)
    s1 = [(1.35, .55), (1.86, .95), (1.86, 2.7), (.3, 3.75), (.3, 4.98), (-1.15, 4.98), (-1.15, 4.7), (-1.6, 4.3) if False else (-1.45, 4.66), (-2.22, 3.95), (-2.22, .1), (-1.75, -.5)]; screen(B, s1, S3-.05, S3+1.2, .55, gusset=.13)
    # the lamp's corner to port: a railed stage a little below, its signal lamp, the short pole aerial, a small seat out over the side
    c = [(1.86, 2.75), (1.86, 3.45), (1.3, 5.0), (.38, 5.02)]; lines_on(B, c, S3, h=.95, every=.6); lamp60(B, 1.15, S3, 4.1, .6); B.lathe([(.16, 0), (.16, .05), (.06, .3), (.035, 1.5), (0, 1.52)], .62, S3, 4.55, 'y', 12, 'grey'); [B.rod((.62+.25*math.cos(a), S3, 4.55+.25*math.sin(a)), (.62, S3+.6, 4.55), .02, 5, 'grey') for a in (0, 2.1, 4.2)]
    q = [(1.9, 2.5), (2.4, 2.6), (2.5, 2.95), (2.4, 3.3), (1.9, 3.4)]; B.prism(q, S3-.35, S3-.29, 'grey'); lines_on(B, q[1:-1], S3-.29, h=.85, every=.45); B.beam((1.85, S3-.32, 2.95), (2.4, S3-.32, 2.95), .1, .08, 'grey')
    # her 1.5 m rangefinder up in its box at the fore end
    x, z = -.43, 4.45; B.box(1.3, .5, .95, x, S3+.25, 4.42, .03, 'grey') if False else None; rf15(B, x, S3+.25, z, 0, 1.6); B.lathe([(.4, 0), (.4, .06), (.24, .14), (.24, .28)], x, S3, z, 'y', 20, 'grey')
    # the loop aerial on its pillar, a chart table behind a screen, five pairs of glasses on pillars at the screen, pelorus and voice pipes
    B.lathe([(.26, 0), (.26, .06), (.15, .12), (.15, 1.35), (.3, 1.4), (.3, 1.52), (.05, 1.56), (.045, 2.5)], -.75, S3, 2.55, 'y', 18, 'grey'); [B.tube([(-.75+.5*math.sin(t)*math.cos(w), S3+3.0-.5*math.cos(t), 2.55+.5*math.sin(t)*math.sin(w)) for t in [2*pi*i/28 for i in range(28)]], .035, 6, 'grey', closed=True) for w in (0, pi/2)]
    screen(B, [(-2.15, 1.75), (-1.2, 1.75), (-.95, 1.0)][::-1], S3, S3+1.05, .5, gusset=.1); B.box(.95, .07, .6, -1.62, S3+.85, 1.4, .02, 'grey'); [B.rod((-1.62+e, S3, 1.4), (-1.62+e, S3+.85, 1.4), .025, 5, 'grey') for e in (-.35, .35)]
    for x, z, a in ((1.45, 2.4, 1.2), (1.45, 1.35, 1.5), (-1.85, 3.5, -1.0), (-1.85, .7, -1.6), (-.0, 4.0, .1) if False else (-1.4, 4.15, -.6)): big_glasses(B, x, S3, z, a, .14)
    pelorus(B, .55, S3, 2.6); voicepipes(B, .1, S3, 3.35, 0, 3, 1.0); voicepipes(B, -1.95, S3, 2.6, -pi/2, 2, 1.0); B.locker(1.45, S3, .95 if False else 1.0, .01, .01, .01, 0, 'grey') if False else None; sight95(B, 1.2, S3, .95, 1.5) if False else None
    lamp60(B, 2.28, S3+.35, 1.5, pi/2) if False else B.lathe([(.2, 0), (.24, .06), (.24, .3), (.18, .36), (0, .37)], 1.93, S3+.62, 1.55, 'x', 18, 'grey')
    # her director over the trunk: its landing abaft it with rails, the vane mast stayed off its back
    y = S3+1.62; B.push(T(0, y, 0) @ Matrix.Diagonal((1.0, 1.0, 1.0, 1))); cupola(B, 0, 0, 0, 0, True, 0, 5); B.pop()
    k = [(-1.0, -1.05), (-1.9, -1.0), (-2.1, -1.75), (-1.0, -2.3), (-.45, -1.45)]; B.prism(k[::-1], S3+1.25, S3+1.32, 'grey'); lines_on(B, k[1:-1][::-1], S3+1.32, h=.85, every=.6); knee(B, (-.9, -1.0), (-1.4, -1.75), S3+1.25, .8, .05)
    x, z = 1.05, -2.6; B.tube([(x, S3+.25, z), (x, S3+5.2, z)], .05, 8, 'grey'); [B.rod((x*e, h, -1.25), (x, S3+h2, z), .03, 6, 'grey') for e, h, h2 in ((.2, S3+.35, .3), (1.1, S3+.35, .3), (.2, S3+1.2, 1.25), (1.1, S3+1.2, 1.25))]; [B.lathe([(.1, 0), (.13, .05), (.13, .24), (.1, .3)], x, S3+h, z, 'y', 12, 'grey') for h in (3.7, 4.7)]; B.tube([(x, S3+4.3, z), (x+.9, S3+4.35, z)], .025, 6, 'grey')
    B.pop()


def signal_mast(out):
    """Her signal mast abaft the island at her deck's edge: a lattice foot, a pole, the frame of its yards with the halyards down to the flag lockers."""
    A = P('Signal_Mast'); A.crease = 34; out.append(A); x, z = -16.4, 21.4; y0 = GAL(z)-.1; lattice(A, (x, y0, z), (x, BR+3.6, z), 1.05, .7, 6); H = BR+12.2; A.tube([(x, BR+2.2, z), (x, H, z)], .11, 12, 'grey'); A.prism([(x+a, z+b) for a, b in ((-.95, -1.1), (.95, -1.1), (.95, 1.1), (-.95, 1.1))], BR+3.6, BR+3.66, 'grey'); fn.grating(A, x-.95, x+.95, z-1.1, z+1.1, BR+3.68, .22)
    y = H-1.0; fr_ = [(x-1.1, y, z-2.7), (x-1.1, y, z+2.7), (x+1.1, y, z+2.7), (x+1.1, y, z-2.7)]; A.tube(fr_, .045, 7, 'grey', closed=True); A.beam((x-1.1, y, z), (x+1.1, y, z), .07, .07, 'grey'); [A.rod((x, H-.1, z), p, .02, 5, 'rail') for p in fr_]
    for e in (-2.5, -1.9, -1.3, 1.3, 1.9, 2.5):
        for q in (-1.1, 1.1): A.cube(.05, .12, .05, x+q, y-.08, z+e, 'dark'); fn.stay(A, (x+q, y-.14, z+e), (x+q*.55, BR+1.0, z+e*.32-.2), .009)
    A.lathe([(.1, 0), (.13, .06), (.13, .3), (0, .4)], x, H-.05, z, 'y', 12, 'glass'); A.lathe([(.12, 0), (.15, .08), (.15, .3), (0, .36)], x, BR+8.0, z+.16, 'y', 12, 'glass'); A.tube([(x-.3, H+.45, z), (x+.3, H+.45, z)], .018, 4, 'dark'); A.rod((x, H, z), (x, H+.46, z), .02, 5, 'grey')
    [A.tube([(x-.18, v, z-.08), (x-.18, v, z-.34), (x+.18, v, z-.34), (x+.18, v, z-.08)], .013, 4, 'rail') for v in run_(BR+4.0, H-1.3, .36)]
    for e in (-1.0, .2): flagbag(A, x+1.2, BR-.02, z-1.75+e, 1.0) if False else None
    A.box(1.5, 1.05, 2.4, x+1.75, BR+.5, z-1.8, .05, 'grey') if False else [A.locker(x+1.7, BR, z-.9*k-.9, .8, 1.0, .6, pi/2, 'grey') for k in (0, 1, 2)]; [fn.stay(A, (x, BR+8.4, z), p, .013) for p in ((x+3.4, S3+1.2, z+6.0), (x+2.2, BR+.1, z-4.8), (x-.4, GAL(z)+.1, z+5.2))]
    # the tall drum ahead of the island at her deck's edge: a look-out's tub up on its pillar, the aircraft's lights by it
    x, z = -14.7, 45.4; A.lathe([(.75, 0), (.75, .06), (.5, .16), (.42, 1.6), (.4, 2.4), (.62, 2.75), (.7, 2.9), (.7, 3.75), (.72, 3.8), (.64, 3.8), (.64, 3.0), (0, 3.0)], x, BR, z, 'y', 36, 'grey'); [A.ring(.71, .02, x, BR+h, z, 'y', 36, 5, 'grey') for h in (2.95, 3.35)]; A.tube([(x, BR+3.55, z+.1), (x-.95, BR+3.75, z+.5)], .1, 10, 'dark'); A.push(T(x, BR, z) @ RY(pi)); A.rungs(0, .3, 2.7, .44, 'z+', .34, .32, .12); A.pop()
    x = E(-1, 38); lines_on(A, [(-x+.1, a) for a in run_(20.2, 44.0, 2.2)][::-1] if False else [(-x+.1, a) for a in (44.0, 24.2)], FD, h=.95, every=1.4)


def island_stage(out):
    """What carries the island out from her side: the plated underside of the deck's bulge, the look-out's house hung below the walk, the long stage under it and its knees."""
    A = P('Island_Stage'); A.crease = 36; out.append(A); sg = -1
    for z in run_(19.0, 46.0, 1.8): w, e = XW(z, 11), E(-1, z)-.12; A.front([(sg*(w-.05), U(z)), (sg*e, U(z)), (sg*e, U(z)-.3), (sg*lerp(w, e, .5), U(z)-.75), (sg*(w-.05), U(z)-1.35)][::sg], .06, z, mat='grey')
    for x in (12.2, 14.0): A.beam((sg*x, U(30)-.25, 18.6), (sg*x, U(30)-.25, 46.4), .07, .36, 'grey')
    # the look-out's house: a glazed gallery hung under the walk abreast the bridge
    za, zb = 31.0, 37.6; xo = 16.6; xi = 13.9; y0, y1 = 7.35, GAL(33)-.1; o = [(xi, za), (xo-.5, za), (xo, za+.5), (xo, zb-.9), (xo-.9, zb), (xi, zb)]; s = side(o, sg); A.prism(s, y0-.08, y0, 'grey'); L_ = Line(s); ys = y0+1.15; A.wall(s, y0-.06, ys, .05); framed(A, L_, ys, .85, .72, t0=1.9, t1=L_.L-1.9, mull=.08, visor=0, wipe=0, deep=.05); A.wall(s, ys+.85, y1, .05); [A.wall([L_.at(a), L_.at(b)], ys, ys+.85, .05) for a, b in ((0, 1.9), (L_.L-1.9, L_.L))]; plated(A, outset(s, .012), y0, ys-.03, .85); A.wall([(sg*xi, z) for z in ((zb, za) if sg > 0 else (za, zb))][::-1], y0, y1, .05)
    for z in (za+.4, (za+zb)/2, zb-.5): knee(A, (sg*(L.half(z, 6.4)-.05), z), (sg*(xo-.3), z), y0-.08, 1.6, .07)
    # the long stage at her upper deck's height, and the stairs between
    a, b = 19.4, 30.6; x1 = 14.2; y = 7.35; o = [(XW(a, 8)+.2, a), (x1-.8, a), (x1, a+.8), (x1, b), (XW(b, 8)+.2, b)]; s = side(o, sg); A.prism(s, y-.09, y, 'grey'); lines_on(A, side(o[1:-1], sg), y, every=1.3); [knee(A, (sg*(L.half(z, 6.3)-.05), z), (sg*(x1-.1), z), y-.09, 1.5, .06) for z in run_(a+.6, b-.4, 1.5)]
    A.stairs((sg*15.4, UPY(41)+.1, 41.6), (sg*15.4, y0, 38.2), .62); o2 = [(XW(40, 8)+.2, 37.7), (16.2, 37.7), (16.2, 38.6), (XW(40, 8)+.2, 38.6)]; A.prism(side(o2, sg), y0-.08, y0, 'grey'); o3 = [(L.half(43, 6.8)-.4, 41.0), (16.0, 41.0), (16.0, 45.6), (L.half(43, 6.8)-.4, 45.6)]; A.prism(side(o3, sg), UPY(43)+.02, UPY(43)+.1, 'grey'); lines_on(A, side([(15.92, 41.9), (15.92, 45.5)], sg), UPY(43)+.1, every=1.2); [knee(A, (sg*(L.half(z, 6)-.05), z), (sg*15.9, z), UPY(43)+.02, 1.3, .06) for z in (41.4, 43.3, 45.2)]
    with A.at(T(sg*15.6, GAL(33)+.05, 33.8)): lamp60(A, 0, 0, 0, -pi/2)


# ---- her wireless masts, let down over the water for flying ------------------------------------------------------------------------------------------
_lift('akagi42', 'wireless_masts', wireless_masts=[("w = XW(z, 17.5)", "w = XW(z, 11)"), ("l = 11.6", "l = 10.8"), ("y0 = FDY(z)-1.15", "y0 = FDY(z)-1.0"), ("y0-3.4)", "y0-2.6)"), ("y0-3.6,", "y0-2.6,")])


# ---- the openings in her sides: her boats on the upper deck in them ------------------------------------------------------------------------------------------------------
def recesses(out):
    B = P('Recesses'); out.append(B); C = P('Side_Boats'); C.crease = 34; out.append(C)
    for sg in (1, -1):
        for i, (a, b, l0, l1, d) in enumerate(OPEN[sg]):
            m = (a+b)/2; y0, y1 = LV[l0](m)+(.04 if not l0 else 0), LV[l1](m); xo = min(XW(z, 9) for z in (a, m, b)); xi = xo-d; X = 'x+' if sg > 0 else 'x-'
            if d < 2: lines_on(B, side([(XW(z, y0)-.1, z) for z in (a+.1, m, b-.1)], sg), y0, every=1.3); [B.port(sg*xi, y0+.6, z, X, .14) for z in run_(a+.7, b-.7, 1.2)]; continue
            for k, z in enumerate(run_(a+.8, b-.8, 1.45)): (B.door(sg*xi, y0+.1, z, X, .7, 1.55) if k % 4 == 1 else B.port(sg*xi, y0+1.45, z, X, .15)); B.tube([(sg*(xi+.01), y0, z+.72), (sg*(xi+.01), y1, z+.72)], .016, 4, 'grey')
            for y, r in ((y1-.25, .06), (y1-.42, .04)): B.tube([(sg*(xi+.12), y, a+.1), (sg*(xi+.12), y, b-.1)], r, 6, 'grey')
            ln = min(8.4, b-a-.6); x = xo+.55; fn.chocks(C, sg*x, y0, m, ln, 2.0, .85); open_boat(C, sg*x, y0+.48, m, ln, 2.1, .85, 0, cover=i != 1)
            for e in (-ln*.36, ln*.36): xb = ME(m+e)-.18; yb = MD(xb, m+e); C.tube([(sg*xb, yb, m+e), (sg*xb, yb+1.9, m+e), (sg*(xb-.15), yb+2.5, m+e), (sg*(xb-.55), yb+2.8, m+e), (sg*(xb-1.0), yb+2.72, m+e*.98)], .09, 10, 'grey'); C.lathe([(.2, 0), (.2, .06), (.1, .18)], sg*xb, yb, m+e, 'y', 14, 'grey'); fn.fall(C, (sg*(xb-1.0), yb+2.66, m+e*.98), (sg*x, y0+1.35, m+e*.95))
            hosereel(B, sg*(xi+.45), y0, b-.7, sg*pi/2, .3, .44); B.locker(sg*(xi+.3), y0, a+.8, 1.1, .85, .42, sg*pi/2, 'grey')


# ---- her stern ----------------------------------------------------------------------------------------------------------------------------------------------
QD = 8.05; QZ = (-111.0, -94.6)                                                             # the raised stage over her quarterdeck, from and to
def after_deck(out):
    F = P('After_Deck'); out.append(F); u = lambda x, z: MD(x, z); z = HB-.01; v = MY(HB); e = -F0; w = XW(HB+.1, 9)
    with F.at(T(0, 0, z) @ RY(pi)):                                                      # her after wall: a roller door, doors, scuttles, louvres, pipes, rungs
        for x in (-1.75, 1.75): F.beam((x, v, .06), (x, v+3.1, .06), .16, .12, 'grey')
        F.beam((-1.8, v+3.15, .1), (1.8, v+3.15, .1), .34, .22, 'grey'); [F.cube(3.36, .2, .05, 0, v+.14+.24*k, .03, 'grey') for k in range(13)]
        for y in (UPY(HB+1), 9.4): F.tube([(-w, y, .02), (w, y, .02)], .035, 5, 'grey')
        for q in (1, -1):
            for x_, y in ((3.2, v+.12), (6.2, v+.12), (3.4, 9.5), (6.4, 9.5)): F.door(q*x_, y, 0, 'z+', .74, 1.6)
            for x_, y in ((2.4, v+1.5), (4.4, v+1.5), (5.3, v+1.5), (7.2, v+1.5), (1.1, 10.7), (2.4, 10.7), (4.6, 10.7), (5.5, 10.7), (7.4, 10.7), (3.2, 8.2), (5.0, 8.2)): F.port(q*x_, y, 0, 'z+', .16)
            F.push(T(q*6.5, 8.2, 0)); louvre(F, 1.2, .8); F.pop(); F.rungs(q*(w-.5), v+.3, U(HB)-.3, 0, 'z+', .4, .33, .12); steam(F, [(q*2.1, v, .1), (q*2.1, U(HB), .1)], .07, .2, 1.6); [F.tube([(q*x, v, .01), (q*x, U(HB), .01)], .016, 4, 'grey') for x in (2.7, 4.0, 5.7, 6.9)]
    y9 = 9.4; deck_plate(F, [(w-.1, z), (w-.1, z-1.2), (-w+.1, z-1.2), (-w+.1, z)][::-1], y9, .08, 'dark'); lines_on(F, [(-w+.15, z-1.15), (w-.15, z-1.15)], y9, every=1.5); [knee(F, (x, z), (x, z-1.1), y9-.08, .8, .05) for x in run_(-w+.4, w-.4, 1.8)]
    for sg in (1, -1):
        F.stairs((sg*(w-1.4), v, z-3.6), (sg*(w-1.4), y9, z-.9), .62) if False else F.stairs((sg*(w-1.9), v, z-4.4), (sg*(w-1.9), y9, z-1.25), .62)
        lines_on(F, side([(ME(z_)-.12, z_) for z_ in [e+1.0, e+2.0, e+3.4]+run_(e+5.0, HB-1.0, 2.0)], sg), lambda x, z: MD(x, z)-.01, every=1.7)
        for z_, x_, r, hh in ((HB-3.0, 5.4, .3, .9), (e+15.0, 5.6, .3, .9), (e+8.0, 4.4, .28, .85)): mushroom(F, sg*x_, u(x_, z_), z_, r, hh)
        for z_ in (HB-6.0, e+11.6): bitt(F, sg*(ME(z_)-.8), u(ME(z_)-.8, z_), z_, -sg*.15, .15, .52, .8)
        for z_ in (HB-3.4, e+6.2): chock(F, sg*(ME(z_)-.24), u(ME(z_)-.3, z_), z_, sg*.3, 1.0, .4)
        bitt(F, sg*2.6, u(2.6, e+4.6), e+4.6, sg*.5, .14, .5, .76); wire_reel(F, sg*3.4, u(3.4, e+11.0), e+11.0, 0)
    # the raised stage right aft on its posts: plate, beams, rail; her wire reels, lockers and smoke floats on it
    za, zf = QZ; hw = 5.3; o = [(hw, zf), (hw, za+3.4), (3.0, za), (-3.0, za), (-hw, za+3.4), (-hw, zf)]; f = o[::-1]; F.prism(f, QD-.1, QD-.002, 'grey', top=False); F.prism(f, QD-.002, QD, 'deck', bottom=False); F.tube([(x, QD-.05, z_) for x, z_ in f], .055, 6, 'grey', closed=True); lines_on(F, f, QD, every=1.4); X_ = lambda z_: hw if z_ > za+3.4 else lerp(3.0, hw, (z_-za)/3.4)
    for z_ in run_(za+.5, zf-.5, 1.5): x = X_(z_)-.12; F.slab(-x, x, QD-.52, QD-.1, z_-.03, z_+.03, 'grey'); F.slab(-x, x, QD-.57, QD-.52, z_-.1, z_+.1, 'grey')
    for x in (-3.4, 0, 3.4): F.beam((x, QD-.36, za+1.2), (x, QD-.36, zf-.1), .07, .44, 'grey')
    for sg in (1, -1):
        for x, z_ in ((4.6, zf-1.0), (4.5, za+6.4), (2.6, za+2.2)): x = min(x, ME(z_)-.5); y = u(x, z_); F.lathe([(.34, 0), (.34, .05), (.2, .1), (.17, .16), (.17, QD-.56-y)], sg*x, y, z_, 'y', 16, 'grey')
        wire_reel(F, sg*2.6, QD, za+4.2, 0); F.locker(sg*4.2, QD, zf-2.6, 1.6, .8, .6, sg*pi/2, 'grey'); F.locker(sg*4.2, QD, zf-4.6, 1.6, .8, .6, sg*pi/2, 'grey')
        F.stairs((sg*3.6, u(3.6, zf+2.6), zf+2.6), (sg*3.6, QD, zf+.1), .62)
        F.push(T(sg*1.5, QD, za+1.4) @ RY(-sg*.4)); F.lathe([(0, -.51), (.33, -.5), (.35, -.45), (.35, .45), (.33, .5), (0, .51)], 0, .5, 0, 'z', 18, 'grey'); [F.beam((-.36, .1, k), (.36, .1, k), .08, .18, 'grey') for k in (-.3, .3)]; F.pop()                  # her smoke floats
    hatch(F, 0, QD, zf-3.4, .9, 1.2); hatch(F, 1.5, u(1.5, HB-3.6), HB-3.6, .9, 1.2); capstan(F, 0, u(0, e+7.0), e+7.0, .8); hatch(F, 0, u(0, e+13.6), e+13.6, .9, 1.2)
    b = u(0, e+1.4); F.tube([(.3, b, e+1.4), (.3, b+5.4, e+.2)], .045, 8, 'grey'); F.lathe([(.08, 0), (.08, .08), (0, .12)], .3, b+5.4, e+.2, 'y', 10, 'grey'); F.lathe([(.16, 0), (.16, .28), (0, .34)], 0, 2.4, e+.6, '-z', 14, 'glass')
    F.push(T(0, u(0, e+.6)-1.7, e+.35) @ RY(pi)); F.cube(.13, 1.5, .15, 0, .1, .16, 'dark'); F.beam((-.62, -.35, .18), (0, -.72, .18), .18, .13, 'dark'); F.beam((.62, -.35, .18), (0, -.72, .18), .18, .13, 'dark'); [F.beam((q*.62, -.36, .18), (q*.7, -.06, .2), .24, .06, 'dark') for q in (-1, 1)]; F.lathe([(.4, .02), (.4, .1), (.24, .12), (.24, .02)], 0, .95, 0, 'z', 20, 'grey'); F.pop()                  # her stern anchor in its hawse


def boats(out):
    B = P('Boats'); B.crease = 34; out.append(B)
    for x, z, L_, W_, H_, k in QBOATS:
        y = MD(x, z); fn.chocks(B, x, y, z, L_, W_, H_)
        if k == 'motor': motor_boat(B, x, y+.5, z, 0, L_, W_, H_)
        else: open_boat(B, x, y+.5, z, L_, W_, H_, 0, power=k == 'power', cover=k == 'cover')
QBOATS = [(2.3, -90.4, 0, 0, 0, '')] and [(1.35, -92.2, 10.8, 2.5, 1.35, 'motor'), (-1.5, -92.2, 10.8, 2.6, 1.3, 'power'), (4.6, -91.6, 8.6, 2.2, .9, 'cover'), (-4.7, -91.6, 8.6, 2.2, .9, 'cover')]


PARTS = [underwater, on_side, hangar_walls, wall_fittings, flight_deck, deck_edges, deck_beams, forecastle, bow_guns, gallery, tubs, sponsons, bays, funnel, island, compass_bridge, open_bridge, signal_mast, island_stage, wireless_masts, recesses, after_deck, boats]
