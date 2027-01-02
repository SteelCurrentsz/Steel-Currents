"""Steel Currents: Naval Battles. The carrier Shokaku as she came out of dock in the summer of 1942, before the Eastern Solomons and
Santa Cruz: a flight deck laid over two hangars on a long flared hull, a tall narrow island out over her starboard side -- a deckhouse,
a second one set back on it, a compass bridge glazed round behind its own bulwark, an air look-out over that and the frame of her Type 21
radar over all -- a lattice mast abaft it, two funnels turned out and down over the water, eight 12.7 cm twins on sponsons, eighteen
triple 25 mm.

Drawn for the game off photographs of her and of her sister Zuikaku, and of detailed models of the two of them from every side. Her
sizes, her lifts and what guns she had are as published. Her lines are in shokaku_lines.py; what is made as the Soryu's comes from
soryu.py, on her own numbers. The game lays her planking, her lifts and her hangar's insides itself. Metres: x to port, z ahead of
her middle, y over her waterline."""
import os, random, re
from ijn import *
from hullform import FT
from shokaku_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import ijn as jn, fine as fn, ijn_fine
from marine import windows
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *
from fine import Line, screen, framed, plated, louvre, knee, steam, tread, big_glasses, open_boat, motor_boat, wire_reel, cage, gun_tub, grid, web, cupola, lamp110, lattice, radar21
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
FD = 14.773; FDY = table([(-120, FD), (120, FD)]); ZA, ZF = -117.0, 116.5
ES = table([(-117, 10.2), (-110.5, 13.8), (18, 14.6), (22, 16.0), (55.5, 16.0), (60.5, 13.8), (79, 12.2), (97, 10.8), (116.5, 9.6)]); EP = table([(-117, 10.2), (-110.5, 13.8), (-60, 14.6), (40, 14.6), (55, 13.7), (79, 12.2), (97, 10.8), (116.5, 9.6)])
def E(sg, z): return (EP if sg > 0 else ES)(z)
LIFTS = [(7.0, 37.2, 52.8), (6.5, -23.5, -10.5), (6.5, -87.5, -73.5)]                      # half-breadth, from and to
KN = [-110.5, -60, 18, 22, 40, 55, 55.5, 60.5, 79, 97]
U = lambda z: FDY(z)-.45; GAL = lambda z: 12.5
HF, HB = 93.0, -98.0                                                                  # where her hangars' walls end
XT = table([(-98, 10.4), (-90, 11.6), (-76, 12.6), (-60, 13.05), (-30, 13.2), (38, 13.2), (50, 12.6), (62, 11.5), (80, 10.3), (93, 9.0)])
def XW(z, v): return min(XT(z), L.half(z, UPY(z))-.45)
def XH(z, v): return L.half(z, v) if v <= UPY(z) else XW(z, v)

HAG = {1: [(14.5, 77.0), (15.6, 57.0), (16.6, -56.0), (16.5, -70.4)], -1: [(14.5, 77.0), (15.7, 60.6), (16.6, -38.5), (16.6, -53.0)]}; HY, HR = 10.45, 2.95; SMOKED = {(-1, 2), (-1, 3)}
A25 = {1: [12.6, 4.6, -12.4, -20.4, -28.4, -36.4], -1: [27.2, 20.4, -66.6, -73.6, -86.6, -93.6]}; TR = 1.75; BOWG = [(-2.6, 118.2), (2.6, 118.2)]; BY = 12.75
SIGHT = {1: [-1.6, -6.4], -1: [-78.4, -82.0]}; LAMPED = [(1, 20.6)]; DIRS = []
MASTS = {1: [-45.4, -82.6], -1: [-29.6, -61.0]}
def tubx(sg, z): return E(sg, z)+1.55
def GO(sg, z):
    """How far out the walk goes: drawn in behind the platforms of her guns, out past her island."""
    d = min(abs(z-b) for _, b in HAG[sg]); k = max(0, min(1, (d-HR-.1)/.9)); return lerp(max(E(sg, z)-.6, XW(z, 9)+.8), E(sg, z)+1.0, k)
XI, ZI = -13.9, 40.0; BR = FD+.034                                                       # her island: its middle line, the axis of its radar; its deck
S1, S2, S3 = BR+2.35, BR+4.4, BR+6.75                                                     # its stages: the roof of its lower house, the compass bridge's floor, the look-out's over it
ONFD = [(XI+.35, 51.6), (XI+.9, 26.0)]; QG = [(-2.9, -122.6), (2.9, -122.6)]; QD = 10.15; QZ = (-126.4, -107.4)
KINDS = {**jn.KINDS, **ijn_fine.KINDS}; KINDS['h127s1'] = KINDS['h127sf']; SEATS = []; LAMPS = []                       # her 12.7 cm twins are her main battery
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(HAG[sg]): SEATS.append(('h127s1' if (sg, i) in SMOKED else 'h127m', f'High_{s}{i+1}', sg*x, HY+.05, z, sg*pi/2))
for i, (x, z) in enumerate(BOWG): SEATS.append(('aa25t', f'Triple25_B{i+1}', x, BY+.03, z, 0))
for i, (x, z) in enumerate(ONFD): SEATS.append(('aa25t', f'Triple25_I{i+1}', x, BR+.03, z, -1.2 if i else -.6))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(A25[sg]): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*tubx(sg, z), GAL(z)+.13, z, sg*1.57))
for i, (x, z) in enumerate(QG): SEATS.append(('aa25t', f'Triple25_Q{i+1}', x, QD+.03, z, pi))
SHEET = {'main': ['h127m', 'h127s1'], 'piece': 'main', 'pieces': {'h127s1': 'main1'}, 'reach': {'h127s1': 4.72}, 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her eighteen Type 96 25 mm triples: a pair at her bow and a pair at her stern, one before her', 'island and one abaft it, and six along each edge of her flight deck.'])]}
FIT = dict(seed=92, dense=1.2, bridges=('Island', 'Compass_Bridge', 'Air_Lookout'))
VIEWS = {'bow': ((-66, 32, 176), (0, 7, 62), 32), 'bowp': ((74, 30, 172), (0, 7, 60), 32), 'quarter': ((-80, 30, -186), (0, 7, -62), 32), 'quarterp': ((80, 30, -186), (0, 7, -62), 32), 'port': ((292, 16, 0), (0, 6, 0), 47), 'stbd': ((-292, 16, 0), (0, 6, 0), 47), 'top': ((0, 316, 0), (0, 0, .01), 44),
         'island': ((-32, 25, 56), (-14.4, 19, 41), 38), 'islandp': ((3, 24, 55), (-14, 19, 40.5), 38), 'islanda': ((-31, 25, 20), (-14.6, 18.6, 38), 40), 'bridge': ((-20, 23.4, 53), (-14, 20.4, 43), 40), 'islandtop': ((-6, 31, 42), (-14, 21, 40), 42), 'islands': ((-38, 12, 46), (-15, 15, 40), 44), 'islandq': ((-1, 22, 22), (-14.4, 18.5, 37), 42),
         'funnel': ((-42, 16, 26), (-15, 10, 6), 40), 'funnela': ((-40, 11, -20), (-15, 10, 3), 42), 'guns': ((-38, 16, 88), (-13, 10.6, 68), 40), 'gunsp': ((38, 16, 86), (14, 10.6, 66), 40), 'side': ((38, 12, 24), (13, 9.6, 2), 44), 'sides': ((-40, 13, -26), (-13, 10, -50), 44), 'fcsl': ((17, 15.4, 142), (0, 11, 114), 40), 'edge': ((32, 21, -2), (13, 13, -20), 40),
         'stern': ((30, 15, -156), (0, 9.6, -110), 38), 'sterns': ((-32, 9, -140), (0, 9.4, -106), 40), 'under': ((34, -15, -140), (0, -4, -100), 34), 'ahead': ((0, 18, 204), (0, 10, 70), 20)}
_lift('bearn', 'on', 'sc', 'dr', 'run_', 'strake', 'arch', 'ladder', 'fuze_box', 'plating'); _lift('nagato', 'one_anchor'); _lift('akagi42', 'column', 'cup', 'loop_'); _lift('ryujo', 'duct', 'smooth')


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'h127m': 34, 'h127s1': 34, 'aa25t': 34})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(6.2, -58.0, -6.4, 6.83, -83.4, -6.1, ((-81.4, 3.6, 7.0), (-70.0, 5.2, 7.4)), 7.2), q(3.2, -69.0, -7.4, 3.33, -95.3, -6.6, ((-93.3, 1.3, 3.8), (-82.5, 2.2, 4.6)), 7.4)])
    rudder(K, [(-8.9, -112.2), (-6.6, -110.4), (-3.6, -110.2), (-.9, -110.6)], [(-8.9, -115.6), (-6.4, -117.4), (-.9, -117.2)], .62); K.lathe([(.5, -3.0), (.5, -.2)], 0, 0, -113.0, 'y', 20, 'hull')                # her main rudder aft; ahead of it, between her inner screws, the lesser one
    rudder(K, [(-8.7, -101.2), (-6.8, -99.8), (-5.0, -99.7), (-3.4, -99.9)], [(-8.7, -103.4), (-6.6, -104.6), (-3.4, -104.5)], .5)
    bilge_keel(K, L, -44, 44, y=lambda z: -7.9+.8*(z/44)**2, d=1.0)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------
OUTF = [(66, .45, 1.9), (54, .9, 2.0), (38, .5, 1.8), (24, .9, 2.1), (9, .45, 1.8), (-6, 1.3, 2.2), (-18, .5, 1.8), (-28, 1.4, 2.1), (-40, .5, 1.8), (-52, .9, 2.0)]
def busyh(sg, z, r=0): return any(abs(z-b) < 2.6+r for _, b in HAG[sg])
_lift('soryu42', 'on_side', on_side=[("(76, 60.4, 48, 34, 21, 8, -4.6, -16, -33, -56, -74)", "(92, 84, 68, 48, 34, 16, 8, -8, -16, -33, -46, -64, -88)"), ("(F0-18, 70, 38, 12, -14, -40, -66, zl+14)", "(F0-20, 88, 62, 38, 12, -14, -40, -66, -88, zl+16)"),
    ("S(F0-9, zl+9, lambda z: 3.3, .02)", "S(F0-9, zl+9, lambda z: 3.3, .02); S(F0-8, zl+8, lambda z: 5.0, .02)"), ("if i % 7 not in (2, 5) and zl+14 < z < F0-10: sc(F, sg, z-1.1, 2.55, .15, HL)", "if i % 7 not in (2, 5) and zl+14 < z < F0-10: sc(F, sg, z-1.1, 2.55, .15, HL)\n            if i % 8 not in (3, 6) and zl+12 < z < F0-8: sc(F, sg, z-.6, 4.4, .16, HL)"), ("((-30.0, -21.6), (19.0, 27.4))", "((-34.0, -25.0), (44.0, 53.0))")])
GUARD = (-81.4, -85.4, -93.4, -97.2); BOOM = (34, 12)


# ---- the walls of her hangars ------------------------------------------------------------------------------------------------------------------------
LV = [lambda z: UPY(z)-.04, lambda z: 10.1, lambda z: 11.3, GAL, lambda z: U(z)+.03]
# openings in them: (aft end, fore end, from which level, to which, how deep)
OPEN = {1: [(29.6, 39.6, 0, 3, 2.6), (-48.4, -39.4, 0, 3, 2.6), (-96.4, -87.4, 0, 3, 2.2)], -1: [(-26.6, -17.4, 0, 3, 2.6), (82.0, 88.0, 1, 2, 1.0)]}
_lift('akagi42', 'hangar_walls', hangar_walls=[("|{84, 89}", "|{50, 62, 80, -60, -76, -90}")])
def busy(sg, z, v, r=.9):
    """Whether something of hers stands on her side there."""
    m = [q for _, b in HAG[sg] for q in ((b-HR-.1, b+HR+.1, HY-1.0, HY+3.2), (b-1.7, b+1.7, 0, HY))]+[(a-.4, b+.4, LV[l0](a)-.3, LV[l1](a)+.3) for a, b, l0, l1, _ in OPEN[sg]]+([(a, b, 8.4, 14.2) for a, b in FSPAN] if sg < 0 else [])+([(37, 54, 8, 13)] if sg < 0 else []); return any(a-r < z < b+r and c-r*.5 < v < d+r*.5 for a, b, c, d in m)
FSPAN = [(-6.4, 4.8), (5.4, 16.6)]
TRZ = [(-94, .9), (-84.4, 1.1), (-77.6, .8), (-63.4, .9), (-46.2, .8), (-33.6, 1.1), (-24, .9), (-14.8, 1.2), (-8.6, .8), (.6, 1.1), (8.6, .9), (18.4, 1.2), (24.2, .9), (28.4, .8), (45.4, 1.1), (50.6, .9), (66.4, .8), (71, 1.0), (84.2, .9), (89.6, .7)]
PIPES = (-91, -80.6, -65.8, -61.4, -44, -31, -21.2, -11.4, 1.6, 15.2, 22.6, 43.2, 53, 68.8, 81.4, 91)
_lift('soryu42', 'wall_fittings', 'busyh')


# ---- her flight deck and its edges ----------------------------------------------------------------------------------------------------------------------
SHEAVE = (-107, -99.6, -90.2, -76.6, -63.4, -49.6, -41.0, -24.2, -9.2, 1.4, 8.6, 17.0, 48.6, 66.4, 71.4, 86, 98)
def leg_at(sg, z, r=2.9): return any(abs(z-b) < r for _, b in HAG[sg]) or (sg < 0 and 22 < z < 56)
_lift('ryujo', 'flight_deck', 'deck_edges', flight_deck=[("(-7.5, -5.0, -2.5, 0, 2.5, 5.0, 7.5)", "(-9.6, -6.4, -3.2, 0, 3.2, 6.4, 9.6)"), ("XW(z, 13)", "XW(z, 11)")], deck_edges=[("run_(ZA+2, 53, 2.6)", "run_(ZA+2, ZF-2, 2.6)"), ("(-78, -71, -64.8, -56.6, -44, -36, -29.6, -21.2, 47.6)", "SHEAVE"), ("f0, f1 = -88.4, -70.4", "f0, f1 = NETS"), ("z = -84.2; x = E(sg, z); w = 4.0", "z = WINGZ; x = E(sg, z); w = 4.4"), ("(sg*(8.0), 11.2, -82.4)", "(sg*(x-2.6), FDY(z)-2.4, z)"), ("((ZF, 1, .5), (ZA, -1, .7))", "((ZF, 1, .45), (ZA, -1, .6))")])
NETS = (-108.4, -98.0); WINGZ = -112.0
_lift('soryu42', 'deck_beams', deck_beams=[("(-5.4, -2.7, 0, 2.7, 5.4)", "(-7.2, -3.6, 0, 3.6, 7.2)"), ("8.4); Q.beam", "9.6); Q.beam")])
PILLARS = [(112.6, 113.8, 4.6, 6.2, .75, 1.05), (103.6, 103.6, 6.4, 7.8, .65, .95), (-106.0, -106.0, 0, 0, .9, 1.1), (-113.0, -108.4, 7.2, 9.2, .75, 1.5)]


# ---- her forecastle, the platform of her bow guns --------------------------------------------------------------------------------------------------------
_lift('soryu42', 'rnd', 'capstan', 'forecastle', 'bow_guns', forecastle=[("q*3.6, 10.0,", "q*3.6, 12.0,"), ("U(HF) > 11.7", "U(HF) > 13.7"), ("(.8, 11.4), (2.4, 11.4), (5.0, 11.4)", "(.8, 13.3), (2.4, 13.3), (5.0, 13.3), (7.2, 13.3), (7.2, v+1.5)"), ("T(q*4.7, 9.0, z)", "T(q*4.7, 11.1, z)"), ("9.9, .08, 'dark'", "11.9, .08, 'dark'"), ("9.9, every=1.4", "11.9, every=1.4"), ("9.82, .6", "11.82, .6"), ("(e-23.6, 2.0, .3, .9))", "(e-23.6, 2.0, .3, .9), (e-29.4, 5.8, .32, .95), (e-32.2, 3.4, .3, .9))"), ("e-22.6): bitt", "e-22.6, e-31.0): bitt"), ("HF-5.0", "HF-4.0")],
    bow_guns=[("108.4, 5.25", "120.4, 5.0"), ("[(3.4, 107.0), (3.6, 103.6), (1.5, 107.4)]", "[(3.4, 118.9), (3.8, 115.2), (1.5, 119.4)]"), ("ME(107)", "ME(118.9)"), ("MD(2.5, 107)", "MD(2.5, 118.9)"), ("+.3, 107.0)", "+.3, 118.9)"), ("(sg*3.6, v-.6, 103.6)", "(sg*3.8, v-.6, 115.2)"), ("(sg*3.6, MD(3.6, 103.6)+.3, 103.6)", "(sg*3.8, MD(3.8, 115.2)+.3, 115.2)"), ("v-.6, 107.0)", "v-.6, 118.9)"), ("((4.6, 104.9), (1.65, 105.4))", "((4.3, 116.0), (.9, 116.2))"), ("x, z = 0, 109.5", "x, z = 0, 121.5")])


# ---- the walk along her flight deck, her light guns in their tubs, the platforms of her 12.7 cm, the houses between them --------------------------------------
def gone(sg, z): return sg < 0 and (any(a-.3 < z < b+.3 for a, b in FSPAN) or 38.2 < z < 52.6)                 # where her funnels come out no walk runs
_lift('ryujo', 'gallery', gallery=[("([(HB+.4, HF)] if sg > 0 else [(HB+.4, -17.6), (-.4, HF)])", "WALK[sg]"), ("{-27.0, -22.0}", "{55.5, 60.5, 22, 18}"), ("or -28 < z < -21: continue\n                k = i % 5", "or gone(sg, z): continue\n                k = i % 5"), ("z > 53.8 or -28 < z < -21", "gone(sg, z)"), ("XW(a, 12)", "XW(a, 11)"), ("ladder(A, (sg*(g_-.45), y, z-.9), (sg*(g_-.45), FDY(z)-.12, z+.45), .54)", "ladder(A, (sg*(g_-.45), y, z-.7), (sg*(g_-.45), FDY(z)-.12, z+.45), .54)")])
WALK = {1: [(HB+.4, 87.0)], -1: [(HB+.4, FSPAN[0][0]-.5), (FSPAN[1][1]+.5, 87.0)]}
_lift('soryu42', 'tubs', 'sponsons', 'bays', sponsons=[("y1 = 3.6;", "y1 = 5.2;")])
BAYS = [(-1, 64.0, 73.6, 10.7), (1, 60.4, 73.6, 10.7), (1, -67.0, -59.4, 11.2), (-1, -49.6, -41.9, 11.2)]


# ---- her two funnels, turned out and down over the water to starboard ------------------------------------------------------------------------------------------
_P = [(11.4, 11.3, 4.4), (13.0, 11.95, 4.1), (14.7, 12.45, 3.6), (16.3, 12.35, 2.8), (17.6, 11.6, 2.0), (18.3, 10.0, 1.3), (18.75, 8.45, .8), (19.2, 6.9, .3)]
FUN = [dict(path=[(x, y, z+9.6) for x, y, z in _P], a=3.75, b=1.5), dict(path=[(x, y, z-2.2) for x, y, z in _P], a=3.75, b=1.5)]
_lift('soryu42', 'funnel', funnel=[("(-1.7, 1.7)", "(-2.0, 2.0)"), ("top(k, -1.7, .08), top(k, 1.7, .08)", "top(k, -2.0, .08), top(k, 2.0, .08)")])


# ---- her island -----------------------------------------------------------------------------------------------------------------------------------------
_lift('soryu42', 'round_')
A1 = round_(1.8, -8.2, 6.4, 1.45, .8); A2 = round_(1.72, -5.2, 4.3, 1.4, .8)
FL = [(2.15, 3.3), (1.85, 4.7), (.95, 5.55), (-1.0, 5.55), (-2.1, 4.7), (-2.55, 3.3)]                       # the flats round its face: port side forward and across to starboard
RING = [(2.15, -5.0), *FL, (-2.55, -5.2), (-1.7, -6.5), (1.3, -6.5)]                                  # the compass bridge's floor, its wings run aft round the house
TOPF = [(2.3, -2.9), (2.3, 3.4), (1.98, 4.88), (1.0, 5.8), (-1.05, 5.8), (-2.25, 4.88), (-2.72, 3.4), (-2.72, -3.1), (-1.5, -4.4), (1.2, -4.4)]
def rail_at(B, o, y, every=.8, h=.98): lines_on(B, o, y, h=h, every=every)


def island(out):
    """Its two houses, one on the other: rounded shells of riveted plate, belts at each deck, its doors and scuttles, what is lashed and piped on them; the low step before them; the broad floor of the compass bridge on its knees."""
    B = P('Island'); B.crease = 34; out.append(B); B.push(T(XI, 0, ZI)); L1, L2 = Line(A1), Line(A2); r_ = random.Random(5)
    B.wall(A1+[A1[0]], BR, S1-.06, .05); [B.tube([(x, y, z) for x, z in outset(A1, .02, True)], r, 6, 'grey', closed=True) for y, r in ((BR+.05, .05), (S1-.1, .07))]; fn.seams(B, L1, BR, S1-.12, 1.05, laps=(BR+1.15,), skip=lambda t, y: False)
    o1 = outset(A1, .14, True); B.prism(o1, S1-.07, S1-.002, 'grey', top=False); B.prism(o1, S1-.002, S1, 'deck', bottom=False); tread(B, round_(1.6, -7.8, -5.4, .3, .6), S1, .46)
    B.wall(A2+[A2[0]], S1, S2-.1, .05); [B.tube([(x, y, z) for x, z in outset(A2, .02, True)], r, 6, 'grey', closed=True) for y, r in ((S1+.05, .05), (S2-.18, .06))]; fn.seams(B, L2, S1, S2-.16, 1.05, laps=((S1+S2)/2,))
    for s in (1, -1):
        X = 'x+' if s > 0 else 'x-'
        for z in ((-7.0, -3.4, -1.1, 2.0, 4.3) if s > 0 else (-6.8, -.6, 1.3, 3.2, 4.4)): B.port(s*1.82, BR+1.55, z, X, .15)
        for z in (-3.6, -1.7, .3, 1.6, 2.7): B.port(s*1.74, S1+1.3, z, X, .14)
        for z, h in ((-5.2 if s > 0 else -2.6, 1.64), (.7 if s > 0 else 2.4, 1.64)): B.door(s*1.82, BR+.13, z, X, .72, h); lamp_(B, s*1.82, BR+1.98, z, s*pi/2); B.box(.1, .05, .9, s*1.9, BR+1.95, z, .01, 'grey')
        B.door(s*1.74, S1+.1, -2.65, X, .68, 1.52)
        for z, r in ((-4.2, .06), (-4.38, .035), (3.4, .05), (3.56, .03)): steam(B, [(s*1.92, BR+.05, z), (s*1.92, S1-.12, z)] if z < 0 else [(s*1.92, BR+.05, z), (s*1.92, S1-.12, z), (s*1.83, S1+.1, z), (s*1.83, S2-.2, z)], r, .1, 1.0, sec=8)
        for z, w in ((-6.1 if s > 0 else -5.2, .8), (2.9 if s > 0 else .3, .62)):
            with B.at(T(s*1.82, BR+1.0, z) @ RY(s*pi/2)): louvre(B, w, .55)
        for z, k in ((-1.9, 0), (4.95, 1)):
            with B.at(T(s*1.82, BR+1.05, z) @ RY(s*pi/2)): jbox(B, 0, 0, 0, 0, .34, .44, .7) if k == 0 else valve(B, 0, 0, 0, 0, .15, .6, .8)
        extinguisher(B, s*1.83, BR+.75, -.2 if s > 0 else -3.5, s*pi/2); extinguisher(B, s*1.75, S1+.7, -.7, s*pi/2)
        # the lashings slung along the second house to hang its splinter mats by: a rope looped from hook to hook under the bridge's floor, the mats rolled up in it
        zz = [-4.2+.95*i for i in range(9)]; [B.lathe([(.03, 0), (.03, .1), (0, .11)], s*1.73, S2-.35, z, 'x' if s > 0 else '-x', 8, 'grey') for z in zz]
        for a, b in zip(zz, zz[1:]): d = r_.uniform(.5, .66); B.tube([(s*1.84, S2-.35, a), (s*1.86, S2-.35-d*.8, a+.2), (s*1.87, S2-.35-d, (a+b)/2), (s*1.86, S2-.35-d*.8, b-.2), (s*1.84, S2-.35, b)], .03, 5, 'canvas')
    for f in (-1, 0, 1): t = L2.L/2+f*1.05; B.push(L2.frame(t, S1+1.3, .03)); B.port(0, 0, 0, 'z+', .14); B.pop(); t = L1.L/2+f*1.25; B.push(L1.frame(t, BR+1.55, .03)); B.port(0, 0, 0, 'z+', .15); B.pop()
    B.push(T(0, 0, -8.22) @ RY(pi)); B.door(-.55, BR+.13, 0, 'z+', .7, 1.62); B.port(.75, BR+1.55, 0, 'z+', .15); lamp_(B, -.55, BR+1.98, .02, 0); B.pop()
    # her low step before it: a plated box with a lid, lockers built on it, steps up to the roof
    w = [(1.5, 6.2), (1.5, 8.0), (1.0, 8.6), (-1.0, 8.6), (-1.5, 8.0), (-1.5, 6.2)]; v = BR+1.2; B.wall(w, BR, v, .05); B.prism(w, v-.05, v, 'deck'); B.tube([(x, v-.02, z) for x, z in w], .045, 6, 'grey'); fn.seams(B, Line(w), BR, v-.05, .8); rail_at(B, [(x*.95, z-.04) for x, z in w], v, .7)
    B.door(1.53, BR+.1, 7.2, 'x+', .6, .95); B.rungs(-.6, BR+.2, v-.1, 8.62, 'z+', .36, .3, .11); B.stairs((.75, v, 7.6), (.75, S1, 6.2), .6); hosereel(B, -2.0, BR, 7.0, -pi/2, .28, .42)
    # built on inboard: the shelter over the ladder down, sloped at its head; a hose, lockers, a boatswain's bench
    q = [(1.78, -3.0), (2.55, -3.0), (2.55, -1.6), (1.78, -1.6)]; B.prism(q, BR, BR+.62, 'grey'); B.add([(1.8, BR+.62, -3.0), (2.55, BR+.62, -3.0), (2.55, BR+.62, -1.6), (1.8, BR+.62, -1.6), (1.8, BR+1.85, -3.0), (1.8, BR+1.85, -1.6)], [(1, 4, 5, 2), (0, 4, 1), (3, 2, 5)], 'grey'); B.tube([(1.82, BR+1.86, -3.0), (2.56, BR+.63, -3.0), (2.56, BR+.63, -1.6), (1.82, BR+1.86, -1.6)], .03, 5, 'grey')
    hosereel(B, 2.2, BR, -6.3, pi/2, .28, .42); B.locker(2.14, BR, 1.9, 1.2, .8, .45, pi/2, 'grey'); B.locker(2.14, BR, 5.4, .9, .7, .42, pi/2, 'grey'); hosereel(B, -2.2, BR, -1.5, -pi/2, .28, .42); B.locker(-2.14, BR, .4, 1.2, .8, .45, -pi/2, 'grey')
    # the roof of the lower house: rail all round it, the round stage of a look-out hung off its starboard after corner, glasses, a pelorus, a flag locker, the ladder up to the bridge
    r = outset(A1, .08, True); n = len(r)//2; lines_on(B, [p for i, p in enumerate(r) if i % 3 == 0 or i in (n-1, n)], S1, every=.8)
    c = (-2.35, -6.9); B.lathe([(.12, -1.5), (.25, -1.4), (.86, -.35), (.92, -.2), (.92, 0), (.88, 0), (.88, -.03), (0, -.03)], c[0], S1, c[1], 'y', 28, 'grey'); lines_on(B, [(c[0]+.86*math.cos(a), c[1]+.86*math.sin(a)) for a in [lerp(pi*.35, pi*1.72, i/12) for i in range(13)]], S1, every=.5); big_glasses(B, *[c[0]-.1, S1, c[1]], -2.0, .1)
    pelorus(B, -.7, S1, -7.3); B.locker(-.4, S1, -5.55, 1.4, .85, .42, 0, 'grey'); voicepipes(B, .1, S1, -7.8, pi, 2, 1.0); B.stairs((1.0, S1, -8.0), (1.0, S2, -6.55), .55); big_glasses(B, -.9, S1, 5.3, -.5, .1); lamp60(B, 1.1, S1, 5.1, .7); voicepipes(B, 0, S1, 5.9, 0, 2, 1.0)
    # the floor of the compass bridge out on its knees, bellied in under its face
    B.prism(RING[::-1], S2-.1, S2-.002, 'grey', top=False); B.prism(RING[::-1], S2-.002, S2, 'deck', bottom=False); B.tube([(x, S2-.05, z) for x, z in RING], .05, 6, 'grey', closed=True); tread(B, [(x*.9, z*.95) for x, z in RING], S2, .5, inside=lambda x, z: z < -3.9)
    for z in (-4.4, -3.2, -2.0, -.8, .4, 1.6, 2.8): knee(B, (1.7, z), (2.12, z), S2-.1, .5, .045, False, .08); knee(B, (-1.7, z), (-2.5, z), S2-.1, .7, .045, True, .1)
    for x, z, e, f in ((1.35, 3.75, 1.75, 4.65), (.6, 4.2, .85, 5.48), (-.6, 4.2, -.9, 5.48), (-1.35, 3.75, -1.95, 4.65), (.8, -5.1, .9, -6.4), (-.8, -5.1, -1.2, -6.4)): knee(B, (x, z), (e, f), S2-.1, .7, .045, False, .1)
    B.pop()


def compass_bridge(out):
    """The compass bridge: its bulwark carried round the whole floor, windows on top of it forward, the wings open aft with their glasses, the house behind with the plot in it, what they steered and flew her by inside."""
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); B.push(T(XI, 0, ZI)); y0, h = S2+1.16, .86; top = S3-.1; zs = -.6
    g = [(2.15, zs), *FL, (-2.55, zs)]; G = Line(g); B.wall(g, S2-.02, y0, .05); B.wall(g, y0+h, top, .05); framed(B, G, y0, h, .72, t0=.9, t1=G.L-.9, mull=.1, visor=.2, wipe=2, deep=.055); B.wall([g[0], G.at(.9)], y0, y0+h, .05); B.wall([G.at(G.L-.9), g[-1]], y0, y0+h, .05)
    plated(B, outset(g, .012), S2, y0-.04, .8); [B.tube([(x, y, z) for x, z in outset(g, .02)], r, 5, 'grey') for y, r in ((y0-.04, .035), (y0+h+.03, .03), (S2+.06, .03), (top-.04, .03))]; [B.tube([(x*1.004, S2, z), (x*1.004, top, z)], .032, 6, 'grey') for x, z in g]
    # the wings: the same bulwark with its lip, run round the after end, a gate left to port for the ladder
    a_ = [(-2.55, zs-.02), (-2.55, -5.2), (-1.7, -6.5), (.4, -6.5)]; b_ = [(2.15, -4.6), (2.15, zs-.02)]; screen(B, a_, S2-.05, y0+.06, .7, gusset=.14); screen(B, b_, S2-.05, y0+.06, .7, gusset=.14)
    lines_on(B, [(1.36, -6.35), (2.08, -5.0)], S2, every=.7)
    for x, z, a in ((-2.0, -2.0, -1.6), (-2.0, -3.6, -1.8), (-1.75, -5.2, -2.5), (-.4, -5.95, 3.0)): big_glasses(B, x, S2, z, a, .14)
    for z in (-1.6, -3.1): big_glasses(B, 1.72, S2, z, 1.6, .12)
    # the house in the middle of it, and on through the roof as the trunk of the radar's pedestal
    w, za, zf = 1.3, -4.1, zs; o = [(w, za), (w, zf), (-w, zf), (-w, za)]; o = [(w, -2.4)]+o[1:]+[o[0], (w, -2.4)]; B.wall(o, S2, top, .05); LH = Line(o); fn.seams(B, LH, S2, top, .85, laps=(S2+1.1,)); B.door(w+.02, S2+.08, -2.0, 'x+', .66, 1.6); B.door(-w-.02, S2+.08, -3.0, 'x-', .66, 1.6)
    for s in (1, -1): B.port(s*(w+.03), S2+1.45, -1.05 if s > 0 else -1.6, 'x+' if s > 0 else 'x-', .13); B.port(s*(w+.03), S2+1.45, -3.6 if s > 0 else -3.85, 'x+' if s > 0 else 'x-', .13); lamp_(B, s*(w+.02), S2+1.85, -2.5, s*pi/2); steam(B, [(s*(w+.1), S2, -3.2 if s > 0 else -2.2), (s*(w+.1), top, -3.2 if s > 0 else -2.2)], .045, .1, .9, sec=8)
    B.push(T(0, 0, za-.02) @ RY(pi)); B.port(0, S2+1.45, 0, 'z+', .13); B.rungs(-.8, S2+.2, top, 0, 'z+', .36, .3, .12); jbox(B, .75, S2+1.1, .02, 0, .32, .42, .6); B.pop()
    for x, z in ((2.1, -2.8), (-2.5, -3.0), (-2.5, -1.7)): B.tube([(x, y0, z), (x, top, z)], .045, 7, 'grey')                                   # what holds the deck up over the open wings
    for sg, x in ((1, 2.1), (-1, -2.5)): B.wall([(sg*(w+.0), zs), (x, zs)][::sg], S2, top, .05); 
    for sg in (1, -1):
        with B.at(T(sg*1.72 if sg > 0 else -1.9, 0, zs-.03) @ RY(pi)): B.door(0, S2+.08, 0, 'z+', .56, 1.55)
    # inside
    from takao_bridge import compass_stand_
    compass_stand_(B, 0, S2, 3.4); voicepipes(B, -.1, S2, 5.0, 0, 4, 1.0); stand_box(B, 1.35, S2, 3.0, 1.2, 1); stand_box(B, -1.65, S2, 3.0, -1.4, 0); big_glasses(B, .95, S2, 4.6, .5, .1); big_glasses(B, -1.2, S2, 4.6, -.5, .1); B.locker(1.8, S2, .6, 1.4, .9, .4, pi/2, 'grey'); B.locker(-2.15, S2, .6, 1.4, .9, .4, -pi/2, 'grey'); B.box(1.3, .08, .8, 0, S2+.95, .3, .02, 'grey'); [B.rod((x, S2, z), (x, S2+.95, z), .025, 5, 'grey') for x in (-.55, .55) for z in (0, .6)]
    # her side lights; the booms of her signal halyards out to starboard
    for s, x in ((1, 2.18), (-1, -2.58)): B.box(.32, .035, .7, x+s*.14, S2+.5, .4, .01, 'grey'); B.cube(.03, .36, .7, x+s*.02, S2+.7, .4, 'black'); B.lathe([(.08, 0), (.1, .03), (.1, .2), (.05, .26), (0, .27)], x+s*.16, S2+.52, .55, 'y', 12, 'red' if s > 0 else 'dark')
    for z, l in ((2.4, 5.4),):
        a, b = Vector((-2.6, S3-.35, z)), Vector((-2.6-l, S3-.9, z-.6)); B.tube([tuple(a), tuple(b)], .05, 8, 'grey'); [B.rod((-2.6, y, z+d), tuple(a.lerp(b, t)), .032, 6, 'grey') for y, d, t in ((S3-.35, 1.0, .5), (S3-.35, -1.1, .5), (S3-1.7, 0, .5))]
        for t in (.45, .6, .75, .95): c = a.lerp(b, t); B.cube(.05, .12, .05, c.x, c.y-.09, c.z, 'dark'); fn.stay(B, tuple(c-Vector((0, .15, 0))), (-2.9-2.2*t, S1-1.2, z-2.4*t), .009)
    B.pop()


def air_lookout(out):
    """The air look-out over it: a broad floor, its screen in flats with a wind lip, glasses on their pillars all round, the rangefinder, a loop, plotting desks; the drum of the radar's room abaft them ringed by its fins, and the aerial over all."""
    B = P('Air_Lookout'); B.crease = 34; out.append(B); B.push(T(XI, 0, ZI)); f = TOPF; B.prism(f[::-1], S3-.1, S3-.002, 'grey', top=False); B.prism(f[::-1], S3-.002, S3, 'deck', bottom=False); B.tube([(x, S3-.05, z) for x, z in f], .045, 6, 'grey', closed=True); tread(B, [(x*.9, z*.95) for x, z in f], S3, .5, inside=lambda x, z: x*x+(z+1.5)**2 > 3.4)
    for z in (-2.2, -.9, .4, 1.7, 3.0): knee(B, (2.12, z), (2.28, z), S3-.1, .3, .04, False, .06); knee(B, (-2.52, z), (-2.7, z), S3-.1, .3, .04, False, .06)
    s1 = f[:9]; screen(B, s1, S3-.05, S3+1.24, .55, gusset=.14, deflect=False); fn.windscreen(B, outset(f[1:7], .02), S3+1.24, .22, .3, .8) if hasattr(fn, 'windscreen') else None; rail_at(B, [(-1.5, -4.36), (1.2, -4.36), (2.26, -2.95)], S3, .6)
    for x, z, a in ((1.75, .6, 1.5), (1.75, 1.9, 1.4), (1.7, 3.3, 1.0), (.95, 4.65, .4), (-1.0, 4.7, -.4), (-1.95, 3.9, -.9), (-2.15, 2.6, -1.4), (-2.15, 1.3, -1.6), (-2.1, 0, -1.7)): big_glasses(B, x, S3, z, a, .2)
    rf15(B, 0, S3+.3, 3.1, 0, 1.6); B.lathe([(.4, 0), (.4, .06), (.24, .14), (.24, .32)], 0, S3, 3.1, 'y', 20, 'grey'); pelorus(B, .55, S3, 1.7); voicepipes(B, 0, S3, 5.2, 0, 4, 1.0); voicepipes(B, -2.35, S3, .7, -pi/2, 2, 1.0); lamp60(B, -1.4, S3, -2.7, -2.0); lamp60(B, 1.5, S3, -2.3, 2.0)
    loop_(B, -.9, S3, 2.2, .42, 2.5); B.box(.95, .07, .6, -.95, S3+.9, 1.1, .02, 'grey'); [B.rod((-.95+e, S3, 1.1), (-.95+e, S3+.9, 1.1), .025, 5, 'grey') for e in (-.35, .35)]; B.locker(.95, S3, .15, .9, .7, .4, 0, 'grey')
    # the radar's room: a drum on the trunk's head, the hood of a slit round it, brackets like fins out to the ring that a man could walk to clean the aerial from
    z = -1.7; v = S3; B.lathe([(1.32, 0), (1.32, 1.5), (1.24, 1.56), (1.24, 1.66), (0, 1.7)], 0, v, z, 'y', 48, 'grey'); [B.ring(1.33, .025, 0, v+k, z, 'y', 48, 5, 'grey') for k in (.06, .62, 1.18, 1.48)]
    for i in range(10):
        a = 2*pi*(i+.5)/10; B.push(T(0, v, z) @ RY(a)); B.side([(1.3, .72), (1.74, 1.02), (1.74, 1.42), (1.3, 1.42)], .05, 0, mat='grey')
        if i % 2: B.cube(.42, .2, .04, 0, .95, 1.32, 'glass'); B.cube(.5, .04, .1, 0, 1.08, 1.36, 'grey')
        B.pop()
    B.lathe([(1.3, 1.42), (1.78, 1.42), (1.78, 1.47), (1.3, 1.47)], 0, v, z, 'y', 48, 'grey'); B.ring(1.78, .03, 0, v+1.45, z, 'y', 48, 5, 'grey'); rl = [(1.74*math.sin(2*pi*i/20), z+1.74*math.cos(2*pi*i/20)) for i in range(21)]; B.tube([(x, v+2.05, q) for x, q in rl], .016, 5, 'rail'); [B.rod((x, v+1.45, q), (x, v+2.05, q), .016, 4, 'rail') for x, q in rl[:-1:2]]
    B.push(T(0, v, z) @ RY(-1.9)); B.door(0, .06, 1.31, 'z+', .5, 1.2); B.pop(); cage(B, T(0, 0, z) @ RY(pi) @ T(0, 0, 1.36), S3+.1, S3+1.9, .4, .13, hoops=False)
    radar21(B, 0, v+1.68, z, 3.7, 2.15, .5)
    B.pop()


def lattice_mast(out):
    """Her signal mast on its little stage abaft the island: three legs braced to one another, the ladder up, a frame for its yards half way and another at its head, the halyards down, stays."""
    A = P('Signal_Mast'); A.crease = 34; out.append(A); x, z = -15.3, 28.9; y0 = BR; H = BR+13.6; q = [(x-.85, z-.75), (x+.85, z-.75), (x, z+.95)]; hd = Vector((x, BR+9.4, z-.05)); w = [(x-1.25, z-1.2), (x+1.25, z-1.2), (x+1.25, z+1.35), (x-1.25, z+1.35)]
    A.wall(w[::-1]+[w[-1]], BR-.02, BR+.75, .05); A.tube([(a, BR+.75, b) for a, b in w], .035, 5, 'grey', closed=True); fn.seams(A, Line(w[::-1]+[w[-1]]), BR, BR+.72, .8)
    F_ = [Vector((a, y0, b)) for a, b in q]; T_ = [hd+Vector(((a-x)*.12, 0, (b-z)*.12)) for a, b in q]; n = 9; [A.tube([tuple(a), tuple(b)], .075, 9, 'grey') for a, b in zip(F_, T_)]
    for i in range(n):
        s, t = i/n, (i+1)/n
        for k in range(3): m = (k+1) % 3; A.rod(tuple(F_[k].lerp(T_[k], t)), tuple(F_[m].lerp(T_[m], t)), .03, 5, 'grey'); a, b = (k, m) if i % 2 else (m, k); A.rod(tuple(F_[a].lerp(T_[a], s)), tuple(F_[b].lerp(T_[b], t)), .022, 4, 'grey')
    A.tube([(x, BR+8.6, z-.05), (x, H, z-.05)], .1, 12, 'grey'); L_ = F_[0].lerp(F_[1], .5), T_[0].lerp(T_[1], .5)                                     # its ladder up the after face
    for sx in (-.18, .18): A.tube([tuple(L_[0]+Vector((sx, .1, -.12))), tuple(L_[1]+Vector((sx, 0, -.12)))], .02, 5, 'grey')
    for i in range(30): p = L_[0].lerp(L_[1], (i+.6)/30); A.rod((p.x-.18, p.y, p.z-.12), (p.x+.18, p.y, p.z-.12), .013, 4, 'rail')
    for y, dx, dz in ((BR+6.3, 1.0, 2.4), (H-1.5, 1.05, 2.9)):
        k = z-.05; fr_ = [(x-dx, y, k-dz), (x-dx, y, k+dz), (x+dx, y, k+dz), (x+dx, y, k-dz)]; A.tube([(x, y, k-dz-.3), (x-dx, y, k), (x, y, k+dz+.3), (x+dx, y, k)], .045, 7, 'grey', closed=True); A.beam((x-dx, y, k), (x+dx, y, k), .07, .07, 'grey'); A.beam((x, y, k-dz), (x, y, k+dz), .07, .07, 'grey'); [A.rod((x, y+1.1, k), p, .02, 5, 'rail') for p in ((x, y, k-dz-.2), (x, y, k+dz+.2))]
        for e in (-.85, -.62, -.38, .38, .62, .85):
            for s in (-1, 1): a = abs(e); X, Z = x+s*dx*(1-a), k+e*(dz+.3); A.cube(.05, .12, .05, X, y-.08, Z, 'dark'); fn.stay(A, (X, y-.14, Z), (x+s*1.15, BR+.8, z+e*1.2), .009)
    A.lathe([(.1, 0), (.13, .06), (.13, .3), (0, .4)], x, H-.05, z-.05, 'y', 12, 'glass'); A.lathe([(.12, 0), (.15, .08), (.15, .3), (0, .36)], x, BR+9.5, z+.12, 'y', 12, 'glass'); [A.tube([(x-.18, v, z-.15), (x-.18, v, z-.4), (x+.18, v, z-.4), (x+.18, v, z-.15)], .013, 4, 'rail') for v in run_(BR+9.4, H-.4, .36)]; A.tube([(x-.3, H+.45, z-.05), (x+.3, H+.45, z-.05)], .018, 4, 'dark'); A.rod((x, H, z-.05), (x, H+.46, z-.05), .02, 5, 'grey')
    [fn.stay(A, (x, BR+9.3, z), p, .013) for p in ((XI-1.4, S3+1.3, ZI-4.2), (XI+1.1, S3+1.0, ZI-4.3), (x-.9, GAL(z)+.15, z-6.4), (x+3.4, BR+.05, z-7.4))]
    for k in (0, 1): A.locker(x-.6+1.2*k, BR+.02, z-1.75, 1.0, 1.0, .5, 0, 'grey')                                  # flag lockers under the halyards
    # the tubs of the two triples that stand on her flight deck, one before the island and one abaft it
    for x, z in ONFD:
        o = [(x+1.75*math.cos(a), z+1.75*math.sin(a)) for a in [2*pi*i/28 for i in range(28)]]; d = 1 if z > 40 else -1; g = [i for i in range(28) if not 19 < (i if d > 0 else (i+14) % 28) < 23]; g = g[g.index(23 if d > 0 else 9):]+g[:g.index(23 if d > 0 else 9)]; screen(A, [o[i] for i in g][::-1], BR-.02, BR+.86, .6, gusset=.12); A.lathe([(1.72, 0), (1.72, .012), (0, .012)], x, BR-.002, z, 'y', 28, 'deck'); A.lathe([(.98, 0), (.98, .028), (.86, .036), (0, .02)], x, BR, z, 'y', 32, 'grey')
        for a in (1.0, 2.2): A.push(T(x, BR, z) @ RY(a+(0 if d > 0 else pi))); A.locker(0, 0, 1.45, .6, .5, .26, 0, 'grey'); A.pop()
    # her searchlight's rail along the deck's edge, and the round compass platform right forward of them
    for a, b in ((57.0, 54.2), (24.0, 18.6)): lines_on(A, [(-E(-1, z_)+.1, z_) for z_ in run_(b, a, 1.6)][::-1], FD, h=.95, every=1.4)


def island_stage(out):
    """What carries the island out from her side and stands under and outboard of it: knees under the deck's bulge, the tower of her great searchlight with its slits, her high-angle director in its tub, the plotting house hung between them, the stages and stairs that join them."""
    A = P('Island_Stage'); A.crease = 36; out.append(A); sg = -1
    for z in run_(23.0, 55.0, 1.8): w, e = XW(z, 11), E(-1, z)-.12; A.front([(sg*(w-.05), U(z)), (sg*e, U(z)), (sg*e, U(z)-.3), (sg*lerp(w, e, .5), U(z)-.75), (sg*(w-.05), U(z)-1.35)][::sg], .06, z, mat='grey')
    for x in (13.6, 15.0): A.beam((sg*x, U(38)-.25, 22.6), (sg*x, U(38)-.25, 54.8), .07, .36, 'grey')
    # the tower: a drum from her upper deck, two rows of slits, a rolled lip, the lamp's stage on its head
    x, z = -18.0, 50.2; y0 = 9.6; yt = BR+.75; R = 1.4; A.lathe([(.35, -1.5), (.7, -1.25), (R-.02, -.1), (R, 0), (R, yt-y0-.35), (R+.4, yt-y0-.08), (R+.4, yt-y0), (0, yt-y0)], x, y0, z, 'y', 44, 'grey'); [A.ring(R+.01, .028, x, y, z, 'y', 44, 5, 'grey') for y in (y0+.04, y0+1.5, y0+2.75, y0+3.8, yt-.4)]; LAMPS.append((x, yt+.02, z, -1))
    for yk in (y0+2.0, y0+4.2):
        if yk > yt-.8: continue
        for i in range(12):
            a = 2*pi*i/12
            if abs(math.sin(a)-1) > .5 or True: A.push(T(x, yk, z) @ RY(a)); A.cube(.44, .3, .05, 0, 0, R-.005, 'black'); A.box(.56, .05, .12, 0, .2, R+.04, .012, 'grey'); A.box(.56, .04, .08, 0, -.18, R+.03, .01, 'grey'); [A.cube(.04, .36, .07, s*.27, 0, R+.02, 'grey') for s in (-1, 1)]; A.pop()
    lines_on(A, [(x+(R+.33)*math.cos(a), z+(R+.33)*math.sin(a)) for a in [lerp(-2.6, 2.6, i/20)+pi for i in range(21)]][::-1], yt, every=.6); A.push(T(x, 0, z) @ RY(-pi*.15)); A.door(0, y0+.1, R, 'z+', .6, 1.5); A.pop(); A.push(T(x, 0, z) @ RY(pi*.8)); A.rungs(0, y0+.3, yt-.2, R, 'z+', .38, .33, .12); A.pop()
    for d in (-.7, .7): A.front([(sg*(L.half(z, 6.6)-.05), 6.6), (sg*(L.half(z, 6.6)-.05), y0-.1), (sg*18.0, y0-.1), (sg*18.0, y0-.5)][::sg], .09, z+d, mat='grey')
    # her high-angle director: its cupola in a round tub on a cone, a walk back to the island's side
    x, z = -18.3, 41.0; v = FD-.35; cup(A, -1, 18.3, v, z, 2.2, 1.35, XW(z, 11), r0=1.15, n=44); [A.ring(1.24, .035, x, v-k, z, 'y', 44, 5, 'grey') for k in (1.24,)]; A.lathe([(0, -2.15), (.7, -2.1), (1.12, -1.7), (1.15, -1.3)], x, v, z, 'y', 44, 'grey');
    for i in range(16): A.push(T(x, v, z) @ RY(2*pi*i/16)); A.side([(1.2, -1.25), (2.12, -.32), (2.12, -.26), (1.2, -.26)], .03, 0, mat='grey'); A.pop()
    o = [(x+2.17*math.cos(a), z+2.17*math.sin(a)) for a in [lerp(.62, 2*pi-.62, i/30) for i in range(31)]]; screen(A, o[::-1], v-.05, v+.95, .6, gusset=.12); cupola(A, x, v+.02, z, -pi/2, True, 0, 7)
    d_ = [(-15.9, z-1.0), (x+1.7, z-1.0), (x+1.7, z+1.0), (-15.9, z+1.0)]; A.prism(d_, v-.08, v, 'grey')
    # between them the house: ribbed plate, scuttles, its doors to a walk, its roof a stage with rails
    za, zb, xi, xo, y0, y1 = 43.8, 48.1, 14.6, 18.7, 10.5, FD-.5; o = [(xi, za), (xo-.3, za), (xo, za+.3), (xo, zb-.3), (xo-.3, zb), (xi, zb)]; s = side(o, sg); A.wall(s, y0, y1, .05); A.prism(s, y0-.08, y0, 'grey'); A.prism(s, y1-.06, y1, 'grey'); L_ = Line(s); fn.seams(A, L_, y0, y1, .8, laps=(y0+1.8,)); [A.tube([(a, y, b) for a, b in s], .045, 6, 'grey') for y in (y0-.03, y1-.03, y0+.75)]
    for t in run_(2.4, L_.L-2.4, .95): A.push(L_.frame(t, 0, .03)); A.port(0, y0+2.35, 0, 'z+', .15); A.box(.07, y1-y0-.1, .09, .47, (y1-y0)/2+y0, .02, .01, 'grey'); A.pop()
    lines_on(A, side(o[1:-1], sg), y1, every=.9); [knee(A, (sg*(L.half(z_, 7.2)-.05), z_), (sg*(xo-.2), z_), y0-.08, 1.9, .07) for z_ in (za+.4, (za+zb)/2, zb-.4)]
    A.wall([(sg*xi, zb), (sg*xi, za)], y0, y1, .05)
    # the long stage at the height of her upper deck under them, stairs down its length and up to the walk, a davit
    a, b, x1, y = 24.4, 54.0, 17.2, 9.0; X1 = lambda z_: x1 if z_ < 47.6 else x1-.2; o = [(L.half(a, 8.7)-.3, a), (x1-.9, a), (x1, a+.9), (x1, b-.9), (x1-.9, b), (L.half(b, 8.7)-.3, b)]; s = side(o, sg); A.prism(s, y-.09, y, 'grey'); tread(A, side([(15.0, a+.6), (x1-.3, a+.9), (x1-.3, b-1), (15.0, b-.6)], sg), y, .6); lines_on(A, side([(L.half(a, 8.7)-.1, a), (x1-.95, a+.05), (x1-.06, a+.95), (x1-.06, 48.6)], sg), y, every=1.3); [knee(A, (sg*(L.half(z_, 7.0)-.05), z_), (sg*(x1-.1), z_), y-.09, 1.8, .06, True, .12) for z_ in run_(a+.6, b-.6, 1.6)]
    A.stairs((sg*15.6, y, 31.6), (sg*15.6, GAL(35)+.02, 35.2), .62); A.stairs((sg*17.1, GAL(35)+.02, 37.2), (sg*17.1, FD-.36, 39.3), .55); q = [(XW(36, 11)+.1, 34.9), (17.5, 34.9), (17.5, 37.6), (XW(36, 11)+.1, 37.6)]; A.prism(side(q, sg), GAL(35)-.07, GAL(35), 'grey'); lines_on(A, side([(17.44, 35.0), (17.44, 37.0)], sg), GAL(35), every=1.0)
    for z_ in (27.0, 30.2): A.locker(sg*13.9, y, z_, 1.2, .9, .5, -pi/2, 'grey')
    hosereel(A, sg*13.8, y, 33.2, -pi/2, .3, .44); vent(A, sg*16.4, y, 26.6, .34, 1.1) if False else mushroom(A, sg*16.4, y, 26.6, .32, 1.0)


# ---- her wireless masts, let down over the water for flying; the openings in her sides, her boats in them; her stern ------------------------------------------------
_lift('akagi42', 'wireless_masts', wireless_masts=[("w = XW(z, 17.5)", "w = XW(z, 11)"), ("l = 11.6", "l = 12.2"), ("y0 = FDY(z)-1.15", "y0 = FDY(z)-1.0"), ("y0-3.4)", "y0-2.6)"), ("y0-3.6,", "y0-2.6,")])
_lift('soryu42', 'recesses', 'after_deck', 'boats', after_deck=[("(UPY(HB+1), 9.4)", "(UPY(HB+1), 11.4)"), ("(3.4, 9.5), (6.4, 9.5)", "(3.4, 11.55), (6.4, 11.55), (8.6, v+.12)"), ("(1.1, 10.7), (2.4, 10.7), (4.6, 10.7), (5.5, 10.7), (7.4, 10.7), (3.2, 8.2), (5.0, 8.2)", "(1.1, 12.8), (2.4, 12.8), (4.6, 12.8), (5.5, 12.8), (7.4, 12.8), (3.2, 10.2), (5.0, 10.2), (9.3, 12.8), (9.4, 10.2), (8.2, 10.2)"), ("T(q*6.5, 8.2, 0)", "T(q*6.5, 10.2, 0)"), ("y9 = 9.4", "y9 = 11.45"), ("hw = 5.3", "hw = 6.6"), ("((4.6, zf-1.0), (4.5, za+6.4), (2.6, za+2.2))", "((5.8, zf-1.0), (5.6, za+7.4), (2.8, za+2.2))"), ("sg*2.6, QD, za+4.2", "sg*3.2, QD, za+9.6"), ("sg*4.2, QD, zf-2.6", "sg*5.4, QD, zf-2.6"), ("sg*4.2, QD, zf-4.6", "sg*5.4, QD, zf-4.6"), ("T(sg*1.5, QD, za+1.4)", "T(sg*1.2, QD, za+8.6)")])
QBOATS = [(1.5, -103.2, 11.6, 2.8, 1.45, 'motor'), (-1.6, -103.2, 11.6, 2.8, 1.45, 'motor'), (5.6, -103.0, 9.6, 2.4, 1.0, 'cover'), (-5.7, -103.0, 9.6, 2.4, 1.0, 'power')]


def stern_guns(out):
    """The pair of triples at the after end of her quarterdeck's stage: the screen round them, their rings, ready-use lockers."""
    A = P('Stern_Guns'); A.crease = 36; out.append(A); za, zf = QZ; o = [(6.5, za+7.6), (6.5, za+3.4), (3.0, za+.08), (-3.0, za+.08), (-6.5, za+3.4), (-6.5, za+7.6)]; screen(A, o, QD-.04, QD+.95, .8, gusset=.14)
    for x, z in QG: A.lathe([(.98, 0), (.98, .028), (.86, .036), (0, .02)], x, QD, z, 'y', 32, 'grey'); [A.locker(x+(2.6 if x > 0 else -2.6), QD, z+d, .9, .6, .4, pi/2, 'grey') for d in (-.6, 1.6)]
    sight95(A, 0, QD, za+1.6, pi)


PARTS = [underwater, on_side, hangar_walls, wall_fittings, flight_deck, deck_edges, deck_beams, forecastle, bow_guns, gallery, tubs, sponsons, bays, funnel, island, compass_bridge, air_lookout, lattice_mast, island_stage, wireless_masts, recesses, after_deck, stern_guns, boats]
