"""Steel Currents: Naval Battles. The carrier Taiho as she was commissioned in March 1944: the one armoured carrier Japan finished, her
sides plated right up to her flight deck and her bow shut in under it, a big four-storeyed island swelling out over her starboard side
with her funnel leaning away from it over the water, six 10 cm twins on deep cupped sponsons, seventeen triple 25 mm.

Drawn for the game off the plans and the detailed models of her, and off the photographs of the Junyo, whose island was of the same
design. Her sizes, her lifts and what guns she had are as published. Her lines are in taiho_lines.py, her island in taiho_island.py;
what is made as the Soryu's comes from soryu.py, on her own numbers. The game lays her planking, her lifts and her hangar's insides
itself. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, random, re
from ijn import *
from hullform import FT
from taiho_lines import L, STATIONS, STERN, F0, T0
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
UP_ = table([(-140, 5.75), (84, 5.75), (92, 6.3), (102, 8.6), (112, 11.4), (118, 12.4), (140, 12.45)])                   # her side is whole up to her flight deck: this is only where what hangs on it begins
def UPY(z): return UP_(z) if z >= ZB else MY(z)


def _lift(name, *fns, **new):
    """The small makers another ship's file already has, on these lines."""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name+'.py')).read()
    for f in fns:
        m = re.search(r'^def '+f+r'\(.*?(?=^\S|\Z)', t, re.S | re.M); s = m.group(0)
        for a, b in new.get(f, ()): assert a in s, (f, a); s = s.replace(a, b)
        exec(compile(s, name+'.py: '+f, 'exec'), globals())


# ---- her flight deck: how high it runs, how broad to port and to starboard; her sides under it ------------------------------------------------
FD = 12.9; FDY = table([(-131, FD), (131, FD)]); ZA, ZF = -127.2, 130.0
EP = table([(-127.2, 10.9), (-120, 16.4), (34, 16.4), (58, 14.7), (90, 11.9), (118, 9.1), (124.4, 8.4), (130.0, 5.2)]); ES = table([(-127.2, 6.0), (-120, 10.6), (-14, 13.0), (-4, 17.6), (38, 17.6), (44, 15.2), (49, 13.8), (60, 13.2), (90, 11.4), (118, 8.8), (124.4, 8.2), (130.0, 5.2)])
def E(sg, z): return (EP if sg > 0 else ES)(z)
LIFTS = [(7.0, 68.2, 82.6), (7.0, -96.8, -82.4)]                                         # half-breadth, from and to
KN = [-120, -14, -9, -4, 38, 41, 44, 49, 58, 60, 90, 118, 124.4]
U = lambda z: FDY(z)-.45; GAL = lambda z: 10.95
HF, HB = 86.0, ZB+.02                                                                 # as far as things are hung on her sides forward; the wall over her after deck
def XW(z, v): return L.half(z, min(v, FY(z)) if z >= ZB else min(v, MY(z)))
def XH(z, v): return XW(z, v)

HAG = {1: [(17.75, 39.5), (17.0, 57.2), (18.5, -59.7)], -1: [(17.0, 57.2), (16.0, -42.9), (15.6, -66.4)]}; HY, HR = 8.75, 3.9
A25 = {1: [-87.9, -79.7, -42.3, -35.4, -28.2, 2.8, 10.5, 19.7], -1: [27.0, 34.4, -17.4, -24.5, -86.5, -94.0]}; TR = 2.0
SIGHT = {1: [27.0, -22.4, -73.8], -1: [40.4, -11.2, -80.4]}; LAMPED = [(1, -11.4)]; DIRS = []
MASTS = {1: [-51.7, -16.6], -1: [-58.7, -31.4]}
def tubx(sg, z): return E(sg, z)+(1.75 if sg > 0 else 2.0 if z < 0 else 2.9)
def GO(sg, z):
    """How far out the walk goes: drawn in behind the platforms of her guns."""
    d = min(abs(z-b) for _, b in HAG[sg]); k = max(0, min(1, (d-HR-.4)/.9)); return lerp(max(E(sg, z)-.6, XW(z, 9)+.8), E(sg, z)+1.05, k)
XI, BR = -15.7, FD+.034                                                                  # her island: its middle line; its deck
QG = [(-4.0, -128.3), (4.0, -128.3)]; QD = 9.95; QZ = (-131.2, -119.4); IG = (-17.0, 44.7); IY = FD-.35
SPL = (-21.0, 15.5)                                                                     # the great lamp's stage, out from the island's foot
KINDS = {**jn.KINDS, **ijn_fine.KINDS}; SEATS = []; LAMPS = []
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(HAG[sg]): SEATS.append(('t100', f'High_{s}{i+1}', sg*x, HY+.05, z, sg*pi/2))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(A25[sg]): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*tubx(sg, z), GAL(z)+.13, z, sg*1.57))
SEATS.append(('aa25t', 'Triple25_I1', IG[0], IY+.03, IG[1], -.9))
for i, (x, z) in enumerate(QG): SEATS.append(('aa25t', f'Triple25_Q{i+1}', x, QD+.03, z, pi))
SHEET = {'main': ['t100'], 'piece': 'main', 'names': ['P1', 'P2', 'P3', 'S1', 'S2', 'S3'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her seventeen Type 96 25 mm triples: eight along the port edge of her flight deck, six along the', 'starboard, one before her island and a pair at her stern.'])]}
FIT = dict(seed=93, dense=1.2, bridges=('Island', 'Compass_Bridge', 'Air_Lookout'))
VIEWS = {'bow': ((-70, 32, 190), (0, 5, 70), 32), 'bowp': ((74, 26, 190), (0, 5, 70), 32), 'quarter': ((-84, 30, -194), (0, 5, -66), 32), 'quarterp': ((80, 26, -196), (0, 5, -66), 32), 'port': ((296, 16, 0), (0, 6, 0), 47), 'stbd': ((-296, 16, 0), (0, 6, 0), 47), 'top': ((0, 320, 0), (0, 0, .01), 44),
         'island': ((-46, 27, 62), (-16, 19, 24), 40), 'islandp': ((14, 25, 60), (-15, 18, 24), 38), 'islanda': ((-44, 28, -26), (-16, 19, 10), 40), 'bridge': ((-26, 23.6, 50), (-15.6, 19.4, 30), 34), 'bridgep': ((-4, 22, 48), (-15.4, 18.6, 31), 36), 'islandtop': ((-2, 38, 36), (-16, 21, 18), 42), 'islands': ((-58, 14, 22), (-18, 16, 18), 44), 'islandq': ((8, 25, -22), (-15.8, 18, 9), 42), 'islandi': ((14, 18, 16), (-15, 18, 16), 46),
         'funnel': ((-46, 30, 34), (-20, 26, 12), 38), 'funnela': ((-44, 22, -8), (-20, 24, 12), 42), 'guns': ((-40, 15, 78), (-14, 8.6, 57), 40), 'gunsp': ((40, 14, 72), (15, 8.6, 48), 40), 'side': ((42, 11, 26), (15, 9, 4), 44), 'sides': ((-42, 11, -30), (-13, 8, -52), 44), 'fcsl': ((-24, 14, 156), (0, 8, 118), 40), 'chin': ((22, 2, 152), (0, 8, 120), 40), 'edge': ((36, 20, -20), (15, 11, -40), 40),
         'stern': ((32, 14, -168), (0, 8, -118), 38), 'sterns': ((-34, 10, -152), (0, 8.4, -114), 40), 'under': ((36, -15, -150), (0, -4, -106), 34), 'ahead': ((0, 16, 220), (0, 8, 80), 20)}
_lift('bearn', 'on', 'sc', 'dr', 'run_', 'strake', 'arch', 'ladder', 'fuze_box', 'plating'); _lift('nagato', 'one_anchor'); _lift('akagi42', 'column', 'cup', 'loop_')


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(low, lambda z: 'deck')                # what would be her upper deck is her flight deck's own underside
    LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t100': 34, 'aa25t': 34})


# ---- below her waterline -----------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(7.0, -58.0, -6.3, 7.71, -85.8, -5.89, ((-83.8, 4.3, 7.9), (-72.0, 5.9, 8.3)), 7.2), q(3.4, -70.0, -7.4, 3.57, -97.0, -6.47, ((-95.0, 1.5, 4.0), (-84.0, 2.4, 4.9)), 7.3)])
    rudder(K, [(-9.3, -112.6), (-8.4, -110.6), (-6.6, -110.4), (-5.9, -112.2), (-5.2, -114.2), (-1.6, -114.4)], [(-9.3, -116.6), (-7.8, -118.5), (-3.0, -118.6), (-1.6, -118.0)], .62); K.lathe([(.5, -3.4), (.5, .6)], 0, 0, -115.6, 'y', 20, 'hull')                # her main rudder, its balance low down before the stock; the lesser one on the end of her keel
    rudder(K, [(-9.4, -98.2), (-8, -98.0), (-5.6, -98.0), (-4.0, -98.2)], [(-9.4, -101.0), (-8.6, -102.0), (-4.0, -102.3)], .5)
    bilge_keel(K, L, -46, 46, y=lambda z: -7.9+.8*(z/46)**2, d=1.0)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------
OUTF = [(76, .45, 1.9), (62, .9, 2.0), (46, .5, 1.8), (30, .9, 2.1), (12, .45, 1.8), (-6, 1.3, 2.2), (-19, .5, 1.8), (-29, 1.4, 2.1), (-41, .5, 1.8), (-53, .9, 2.0), (-68, .5, 1.8)]
def busyh(sg, z, r=0): return any(abs(z-b) < 2.6+r for _, b in HAG[sg])
_lift('soryu42', 'on_side', on_side=[("(76, 60.4, 48, 34, 21, 8, -4.6, -16, -33, -56, -74)", "(92, 72, 66, 48, 31, 16, 6, -8, -20, -33, -48, -54, -72, -91)"), ("(F0-18, 70, 38, 12, -14, -40, -66, zl+14)", "(F0-22, 90, 64, 38, 12, -14, -40, -66, -90, zl+16)"), ("UPY(z)-1.6, m+.75", "UPY(z)-1.6, m+4.4"),
    ("S(F0-9, zl+9, lambda z: 3.3, .02)", "S(F0-9, zl+9, lambda z: 3.3, .02); S(80, -73.6, lambda z: 2.66, .05); S(F0-8, zl+8, lambda z: 5.0, .02)"), ("if i % 7 not in (2, 5) and zl+14 < z < F0-10: sc(F, sg, z-1.1, 2.55, .15, HL)", "if i % 7 not in (2, 5) and zl+14 < z < F0-10 and not -75 < z < 82: sc(F, sg, z-1.1, 2.55, .15, HL)"), ("((-30.0, -21.6), (19.0, 27.4))", "((-34.0, -25.0),)"),
    ("run_(ZB, ZB-7.0, .7)", "run_(ZB, ZB-1.5, .25)"), ("/6.9)))", "/1.48)))"), ("UPY(F0-2)-1.25", "9.05"), ("L.stem((yc+T0)/FT)+.1", "L.stem((yc+T0)/FT)+.4"), ("one_anchor(F, sg, F0-15.2, UPY(F0-15)-2.3, 1.2)", "one_anchor(F, sg, 120.9, 5.3, 1.15)"), ("v = UPY(F0-1); F.lathe", "v = 2.0; F.lathe") , ("0, v-.2, F0-.3, 'z', 18, 'grey')", "0, v, F0-5.72, 'z', 18, 'grey')")])
GUARD = (-83.8, -88.0, -95.0, -99.2); BOOM = (76, 62)
ISL = (-9.0, 50.0)                                                                      # where her side swells out to carry her island

LV = [lambda z: UPY(z)-.04, lambda z: 7.4, lambda z: 9.1, GAL, lambda z: U(z)+.03]
def busy(sg, z, v, r=.9):
    """Whether something of hers stands on her side there."""
    m = [q for _, b in HAG[sg] for q in ((b-HR-.6, b+HR+.6, HY-.9, HY+3.2), (b-2.7, b+2.7, 0, HY))]+([(ISL[0], ISL[1], 0, 14)] if sg < 0 else []); return any(a-r < z < b+r and c-r*.5 < v < d+r*.5 for a, b, c, d in m)
TRZ = [(-98, .9), (-90.6, 1.1), (-76.4, .8), (-70, 1.0), (-49.4, .9), (-38.6, .8), (-31.6, 1.1), (-25.6, .9), (-7.4, 1.2), (-1.8, .8), (6.6, 1.1), (15.2, .9), (23.4, 1.2), (31, .9), (48.6, 1.1), (64.4, .9), (70.4, .8), (76.6, 1.0)]
PIPES = (-94.4, -83.6, -55, -46.6, -33.8, -14.4, -4.4, 8.4, 17.6, 25.4, 50.8, 67.2, 79.8)
_lift('soryu42', 'wall_fittings')


def bow(out):
    """Her shut-in bow: the plating that flares out from her side to the edge of her flight deck and across under its fore end, the shuttered openings in it, louvres, eyes, rungs."""
    B = P('Bow'); B.crease = 42; out.append(B); y1, y2 = U(0)-2.6, U(0)+.22; n = 9; f = lambda t: t**1.7
    for sg in (1, -1):
        zz = run_(62.0, ZF, 2.0); D_ = [(E(sg, z)-.06, z) for z in zz]+[(E(sg, ZF)*(1-k/4), ZF) for k in range(1, 5)]
        zs = F0-L.stem((y1+T0)/FT); hz = [min(z, zs-1.6*(1 if z < ZF-.1 else 1)) for z in zz]+[lerp(min(ZF, zs-1.6), zs, k/4) for k in range(1, 5)]
        R = []
        for (x, z), h in zip(D_, hz):
            row = []
            for i in range(n+1):
                t = i/n; v = lerp(y1, y2, t); hx = L.half(min(h, F0-L.stem((v+T0)/FT)-.02), v) if h < zs-.01 else 0; w = min(1, max(0, (z-62)/8)); a = f(t); row.append((sg*max(hx, lerp(hx, x, a)), v, lerp(h, z, a) if x > 0 else max(lerp(h, z, a), F0-L.stem((v+T0)/FT)+.1)))
            R.append(row)
        grid(B, R, 'hull' if False else 'grey', flip=sg < 0)
        for i in (3, 6): B.tube([(r[i][0]+sg*.01, r[i][1], r[i][2]) for r in R[2:-2]], .02, 4, 'grey')
        for r in R[3:-5:2]: B.tube([(p[0]+sg*.008, p[1], p[2]) for p in r], .016, 4, 'grey')
        # the openings into her forecastle, their shutters slid back; the fan room's louvres; rungs, eyes to moor by
        for z, v, w, h in ((99.1, 8.55, 2.3, 1.8), (103.8, 8.55, 2.2, 1.8), (123.2, 8.6, 1.5, 1.3)):
            with B.at(on(sg, z, v, XW)):
                B.cube(w, h, .04, 0, 0, .05, 'black'); B.box(w+.24, .13, .2, 0, h/2+.06, .06, .02, 'grey'); B.box(w+.24, .13, .2, 0, -h/2-.06, .06, .02, 'grey'); [B.box(.13, h, .2, q*(w/2+.06), 0, .06, .02, 'grey') for q in (-1, 1)]; [B.cube(.05, h, .05, w*q, 0, .1, 'grey') for q in (-.17, .17)]; B.tube([(-w/2+.05, -h*.1, .12), (w/2-.05, -h*.1, .12)], .03, 5, 'rail')
        with B.at(on(sg, 83.2, 10.4, XW)): B.box(4.3, 2.0, .16, 0, 0, .02, .03, 'grey'); [louvre(B.push(T(q, 0, .1)) or B, 1.9, 1.7) and None or B.pop() for q in (-1.02, 1.02)]
        for z in (96.4, 106.4, 117.6): [B.tube([(sg*(XW(z, a)-.02), a, z-.2), (sg*(XW(z, a)+.13), a, z-.2), (sg*(XW(z, a)+.13), a, z+.2), (sg*(XW(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(4.2, 9.6, .36)]
        for z in (88.4, 91.2, 94.0, 109.0, 111.8, 114.6): sc(B, sg, z, 8.7, .16, XW)
        for z in (86.6, 89.4, 92.2, 95.0, 98.2, 107.8): sc(B, sg, z, 6.35, .16, XW)
        for z in (110.4, 116.2): B.push(on(sg, z, 6.6, XW)); B.lathe([(.42, -.05), (.46, .08), (.3, .12), (.24, .02), (0, .0)], 0, 0, 0, 'z', 22, 'grey'); B.cube(.3, .3, .02, 0, 0, .03, 'black'); B.pop()
        S = lambda z0, z1, v, r: strake(B, sg, z0, z1, v, r, 2.4, .0, 'grey', XW); S(124, HF, lambda z: 7.4, .02); S(122, HF, lambda z: 9.75, .02)


# ---- where her side swells out to carry her island ---------------------------------------------------------------------------------------------------------
TUN = (13.2, 27.0, 6.9, 9.35)                                                          # the long opening in it with a boat stowed inside: from, to, floor, head
def swell(z, v):
    s = lambda t: (lambda q: q*q*(3-2*q))(max(0, min(1, t))); k = s((z-ISL[0])/9)*s((ISL[1]-z)/13); t = max(0, min(1, (v-4.4)/(U(z)-4.4))); return lerp(XW(z, v), max(XW(z, v), E(-1, z)-.12), k*(1-(1-t)**1.9)**.9)


def island_sponson(out):
    A = P('Island_Sponson'); A.crease = 40; out.append(A); za, zb, y0, y1 = TUN; Z = sorted(set(run_(ISL[0], za, 1.5)+run_(za, zb, 1.38)+run_(zb, ISL[1], 1.5))); V = sorted(set(run_(4.4, y0, .5)+run_(y0, y1, .8)+run_(y1, U(0)+.02, .62))); pt = lambda z, v, o=.012: (-(swell(z, v)+o), v, z)
    ok = lambda i, j: not (za-.01 <= Z[i] and Z[i+1] <= zb+.01 and y0-.01 <= V[j] and V[j+1] <= y1+.01)
    n = len(V); A.add([pt(z, v) for z in Z for v in V], [(i*n+j, i*n+j+1, i*n+n+j+1, i*n+n+j)[::-1] for i in range(len(Z)-1) for j in range(n-1) if ok(i, j)], 'grey')
    for v in (5.6, 6.6, 9.7, 11.0): A.tube([pt(z, v, .02) for z in Z], .018, 4, 'grey')                              # laps and butts
    for z in Z[1:-1:2]: A.tube([pt(z, v, .02) for v in V if not (za < z < zb and v < y1)], .014, 4, 'grey')
    A.tube([pt(z, U(z)-.02, .04) for z in Z], .06, 6, 'grey'); A.tube([pt(z, 4.5, .02) for z in Z], .045, 5, 'grey')
    # the opening: its frame, floor, back wall and head, a boat on chocks in it, its rail
    xo = lambda z, v: swell(z, v); xi = 13.0; A.prism([(-xo(z, y0)+.02, z) for z in run_(za, zb, 1.4)]+[(-xi, zb), (-xi, za)], y0-.08, y0, 'dark'); A.add([(-xi, y0, za), (-xi, y0, zb), (-xi, y1, zb), (-xi, y1, za)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); A.add([(-xi, y1, za), (-xi, y1, zb), (-xo(zb, y1), y1, zb), (-xo(za, y1), y1, za)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    for z in (za, zb): A.add([(-xi, y0, z), (-xo(z, y0), y0, z), (-xo(z, y1), y1, z), (-xi, y1, z)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
    A.tube([pt(z, v, .03) for z, v in [(z, y0) for z in run_(za, zb, 1.4)]+[(zb, (y0+y1)/2)]+[(z, y1) for z in run_(za, zb, 1.4)[::-1]]+[(za, (y0+y1)/2)]], .085, 7, 'grey', closed=True)
    for z in run_(za+1.0, zb-1.0, 2.3): A.port(-xi, y0+1.5, z, 'x-', .15); A.tube([(-xi-.02, y0, z+1.1), (-xi-.02, y1, z+1.1)], .02, 4, 'grey')
    for z in (za+1.9, zb-1.6): A.door(-xi, y0+.1, z, 'x-', .7, 1.55)
    b = P('Island_Boat'); b.crease = 34; out.append(b); x = -(xo((za+zb)/2, y0)-.3); m = (za+zb)/2; fn.chocks(b, x, y0, m, 9.0, 2.2, .9); open_boat(b, x, y0+.48, m, 9.0, 2.2, .9, 0, cover=True)
    lines_on(A, [(-xo(z, y0)+.12, z) for z in (zb-.2, zb-1.6)], y0, every=1.0); lines_on(A, [(-xo(z, y0)+.12, z) for z in (za+1.6, za+.2)], y0, every=1.0)
    for z in (-5.6, -3.4, -1.2, 1.0, 5.4, 7.6, 9.8, 29.6, 31.4, 37.6, 40.2, 42.4, 45.0): A.push(T(*pt(z, 10.35, .0)) @ RY(-pi/2-math.atan2(swell(z+.4, 10.35)-swell(z-.4, 10.35), .8))); A.port(0, 0, .0, 'z+', .16); A.pop()
    for z in (-4.4, 2.0, 7.0, 10.6, 31.0, 38.8, 43.6): A.push(T(*pt(z, 7.6, .0)) @ RY(-pi/2-math.atan2(swell(z+.4, 7.6)-swell(z-.4, 7.6), .8)) @ RX(.18)); A.port(0, 0, .0, 'z+', .16); A.pop()
    for z in (3.4, 11.6, 29.0): A.tube([(-(swell(z, v)+.09), v, z) for v in run_(1.2, 12.2, .8)], .07, 7, 'grey'); A.tube([(-(swell(z+.24, v)+.06), v, z+.24) for v in run_(2.6, 12.2, .8)], .04, 6, 'grey')
    for z in (4.4, 36.2): [A.tube([(-(swell(z, a)-.02), a, z-.2), (-(swell(z, a)+.13), a, z-.2), (-(swell(z, a)+.13), a, z+.2), (-(swell(z, a)-.02), a, z+.2)], .016, 4, 'rail') for a in run_(2.0, 12.0, .37)]
    # the walk along its foot to her tubs forward, and the stage of the seventeenth triple before the island
    x, z = IG; v = IY; R = 2.05; A.lathe([(.5, -2.5), (.6, -2.36), (R-.1, -.42), (R, -.3), (R, 0), (0, 0)], x, v, z, 'y', 40, 'grey'); A.lathe([(R-.06, .004), (0, .006)], x, v, z, 'y', 40, 'deck'); o = [(x+(R-.03)*math.cos(a), z+(R-.03)*math.sin(a)) for a in [lerp(.95, 2*pi-1.15, i/26) for i in range(27)]]; screen(A, o[::-1], v-.05, v+1.1, .6, gusset=.12)
    A.lathe([(.98, 0), (.98, .028), (.86, .036), (0, .02)], x, v, z, 'y', 32, 'grey'); [A.push(T(x, v, z) @ RY(a)) and (A.locker(0, 0, R-.36, .6, .5, .26, pi, 'grey'), A.pop()) for a in (-2.6, .5)]


# ---- her flight deck and its edges ----------------------------------------------------------------------------------------------------------------------
SHEAVE = (-111, -100.6, -91, -76.6, -63.4, -53.6, -47.0, -31.8, -19.2, -7.4, 6.6, 15.0, 23.6, 46.6, 66.4, 88)
def leg_at(sg, z, r=2.9): return any(abs(z-b) < r+1 for _, b in HAG[sg]) or (sg < 0 and ISL[0] < z < ISL[1])
_lift('ryujo', 'flight_deck', 'deck_edges', flight_deck=[("(-7.5, -5.0, -2.5, 0, 2.5, 5.0, 7.5)", "(-9.6, -6.4, -3.2, 0, 3.2, 6.4, 9.6)"), ("XW(z, 13)", "XW(z, 11)"), ("a = E(1, z)-.3", "a = min(E(1, z), E(-1, z))-.3")], deck_edges=[("run_(ZA+2, 53, 2.6)", "run_(ZA+2, ZF-2, 2.6)"), ("(-78, -71, -64.8, -56.6, -44, -36, -29.6, -21.2, 47.6)", "SHEAVE"), ("f0, f1 = -88.4, -70.4", "f0, f1 = NETS"), ("z = -84.2; x = E(sg, z); w = 4.0", "z = WINGZ; x = E(sg, z); w = 4.6"), ("(sg*(8.0), 11.2, -82.4)", "(sg*(x-2.6), FDY(z)-1.7, z)"), ("((ZF, 1, .5), (ZA, -1, .7))", "((ZF, 1, .5), (ZA, -1, .6))")])
NETS = (-117.4, -104.6); WINGZ = -119.0


# ---- the walk along her flight deck, her light guns in their tubs, the cupped sponsons of her 10 cm, the houses between them ----------------------------------
def gone(sg, z): return sg < 0 and ISL[0]+4 < z < 24.4                                   # inside the island's swell no walk runs
_lift('ryujo', 'gallery', gallery=[("([(HB+.4, HF)] if sg > 0 else [(HB+.4, -17.6), (-.4, HF)])", "WALK[sg]"), ("{-27.0, -22.0}", "{-14, -9, 38, 41, 44, 49, 58, 60}"), ("or -28 < z < -21: continue\n                k = i % 5", "or gone(sg, z): continue\n                k = i % 5"), ("z > 53.8 or -28 < z < -21", "gone(sg, z) or sg < 0 and ISL[0]+3 < z < ISL[1]-4"), ("wn = lambda z: XW(z, 12)-.04", "wn = lambda z: (swell(z, 10.9) if sg < 0 else XW(z, 12))-.04"), ("XW(a, 12)", "XW(a, 11)"), ("ladder(A, (sg*(g_-.45), y, z-.9), (sg*(g_-.45), FDY(z)-.12, z+.45), .54)", "ladder(A, (sg*(g_-.45), y, z-.7), (sg*(g_-.45), FDY(z)-.12, z+.45), .54)")])
WALK = {1: [(HB+.6, 75.0)], -1: [(HB+.6, ISL[0]+1.5), (25.0, 75.0)]}
_lift('soryu42', 'tubs', 'bays', tubs=[("XW(z, 9)+.05, depth=1.7", "(XW(z, 9) if sg > 0 or z < 0 else swell(z, 10))+.05, depth=1.7"), ("XW(z, 9)+.05, bench", "(XW(z, 9) if sg > 0 or z < 0 else swell(z, 10))+.05, bench")])
BAYS = [(1, -100.6, -92.4, 9.7), (1, -70.4, -65.4, 9.7), (1, 63.6, 73.2, 9.7), (-1, 64.0, 73.6, 9.7), (-1, -78.0, -72.0, 9.7), (-1, -60.6, -48.6, 9.7), (1, 29.6, 34.0, 9.7), (-1, -37.4, -30.0, 9.7)]


def columns(out):
    """What her tubs stand on: a single great pipe under each, slanting in to a foot on her side, a stay across it, a web to her side at its head."""
    A = P('Tub_Columns'); A.crease = 38; out.append(A)
    for sg in (1, -1):
        for z, r in [(z, .3) for z in A25[sg]]+[(z, .2) for z in SIGHT[sg]]:
            x = tubx(sg, z)-(0 if r > .25 else .25); hv = GAL(z)-.1; yv = 4.2 if r > .25 else 5.0; w = (lambda q, v: swell(q, v)) if sg < 0 else XW; a, b = Vector((sg*(w(z, yv)-.05), yv, z)), Vector((sg*x, hv, z)); A.tube([tuple(a), tuple(b)], r, 14, 'grey'); A.lathe([(r*2.0, -.02), (r*2.0, .07), (r*1.3, .22)], *a, 'x' if sg > 0 else '-x', 20, 'grey'); A.lathe([(r*1.0, -.05), (r*1.7, .3)], sg*x, hv-.1, z, 'y', 18, 'grey')
            d = (b-a).normalized(); [A.tube([tuple(a.lerp(b, t)-d*.035), tuple(a.lerp(b, t)+d*.035)], r+.05, 14, 'grey') for t in (.3, .62)]; c = a.lerp(b, .55)
            if r > .25: [A.tube([tuple(c), (sg*(w(z+e, 8.0)-.03), 8.0, z+e)], .075, 7, 'grey') for e in (-1.5, 1.5)]


def sponsons(out):
    """The platforms of her 10 cm: four-sided, narrowing outboard, a high splinter screen round each, and under each a deep cup drawn in to a point on her side."""
    A = P('Sponsons'); A.crease = 38; out.append(A); B = P('Sponson_Gear'); out.append(B); v = HY
    for sg in (1, -1):
        for i, (x, z) in enumerate(HAG[sg]):
            w = XW(z, v)-.05; xo = x+2.6; e = E(sg, z); o = [(w, z-4.5), (min(e, x-.4), z-4.2), (xo-1.0, z-2.75), (xo-.35, z-2.45), (xo, z-1.9), (xo, z+1.9), (xo-.35, z+2.45), (xo-1.0, z+2.75), (min(e, x-.4), z+4.2), (w, z+4.5)]; s = side(o, sg); A.prism(s, v-.1, v-.002, 'grey', top=False); A.prism(s, v-.002, v, 'deck', bottom=False); A.tube([(a, v-.05, b) for a, b in s], .06, 6, 'grey')
            screen(A, s, v-.55, v+1.35, .8, gusset=.18); A.prism(s, v-.56, v-.5, 'grey', top=False); A.tube([(a, v-.54, b) for a, b in s], .05, 6, 'grey')
            # the cup: rings from the platform's belly down and in to her side
            yb = 3.5; n, m = 11, 22; R = []
            for k in range(n+1):
                t = k/n; y = lerp(v-.5, yb, t); h = 3.1*math.sqrt(max(0, 1-t**2.3)); rch = (1-t)**1.15*.94+.02*(1-t); ring = []
                for j in range(m+1):
                    q = pi*j/m; zz = z-h*math.copysign(abs(math.cos(q))**.8, math.cos(q)); hx = XW(zz, y); ring.append((sg*(hx-.06+(xo-.3-hx)*rch*math.sin(q)**.62), y, zz))
                R.append(ring)
            grid(A, R, 'grey', flip=sg < 0)
            for k in (3, 6): A.tube([(a+sg*.012, b, c) for a, b, c in R[k]], .03, 5, 'grey')
            for j in (4, 8, 11, 14, 18): A.tube([(R[k][j][0]+sg*.012, R[k][j][1], R[k][j][2]) for k in range(n)], .022, 4, 'grey')
            for q in (-1, 1): knee(A, (sg*(XW(z, 8)-.03), z+q*3.7), (sg*(e-.1), z+q*3.7), v-.56, 1.7, .06, True, .16)
            # on it: the ring the gun turns on, its pattern of treads, doors to her magazine's hoists, lockers of ready rounds, the ladders
            B.lathe([(2.0, 0), (2.0, .03), (1.75, .05), (0, .05)], sg*x, v, z, 'y', 44, 'grey'); B.bolts(28, 1.88, sg*x, v+.04, z, r=.024); tread(A, side([(w+.2, z-4.1), (min(e, x-.4), z-3.9), (xo-.4, z-2.2), (xo-.4, z+2.2), (min(e, x-.4), z+3.9), (w+.2, z+4.1)], sg), v, .55, inside=lambda p, q: (p-sg*x)**2+(q-z)**2 > 4.2)
            for d in (-1, 1):
                dr(B, sg, z+d*2.6, v+.1, XW, .72, 1.6); B.push(on(sg, z+d*1.3, v, XW)); B.locker(0, 0, .28, 1.3, 1.1, .5, 0, 'grey'); B.pop(); fuze_box(B, sg*(x-2.2), v, z+d*2.9)
                ladder(B, (sg*(w+.6), v, z+d*3.2), (sg*(w+.6), GAL(z)+.05, z+d*4.5), .56)
            B.push(on(sg, z, v+2.0, XW)); lamp_(B, 0, 0, 0, 0); B.pop(); phone(B, sg*XW(z+1.9, v), v+1.3, z+1.95, sg*pi/2); extinguisher(B, sg*XW(z-1.9, v), v+.7, z-1.95, sg*pi/2); hosereel(B, sg*(w+.45), v, z-.2, sg*pi/2, .28, .42)


# ---- her wireless masts, let down over the water for flying; her stern -------------------------------------------------------------------------------------------
_lift('akagi42', 'wireless_masts', wireless_masts=[("w = XW(z, 17.5)", "w = XW(z, 10)"), ("l = 11.6", "l = 12.2"), ("y0 = FDY(z)-1.15", "y0 = FDY(z)-1.0"), ("y0-3.4)", "y0-2.6)"), ("y0-3.6,", "y0-2.6,")])
_lift('soryu42', 'capstan', 'after_deck', 'boats', after_deck=[("(UPY(HB+1), 9.4)", "(8.4, 9.75)"), ("(3.4, 9.5), (6.4, 9.5)", "(3.4, 9.85), (6.4, 9.85), (9.4, v+.12)"), ("(5.5, 10.7), (7.4, 10.7), (3.2, 8.2), (5.0, 8.2)", "(5.5, 11.2), (7.6, 11.2), (9.4, 11.2), (10.4, 8.4)"), ("(1.1, 10.7), (2.4, 10.7), (4.6, 10.7)", "(1.1, 11.2), (2.4, 11.2), (4.6, 11.2)"), ("T(q*6.5, 8.2, 0)", "T(q*8.2, 8.2, 0)"), ("y9 = 9.4", "y9 = 9.75"), ("hw = 5.3", "hw = 7.3"), ("((4.6, zf-1.0), (4.5, za+6.4), (2.6, za+2.2))", "((6.4, zf-1.0), (5.4, za+6.4), (2.4, za+3.2))"), ("sg*2.6, QD, za+4.2", "sg*3.4, QD, zf+1.2"), ("sg*4.2, QD, zf-2.6", "sg*6.4, QD, za+5.6"), ("sg*4.2, QD, zf-4.6", "sg*1.5, QD, za+4.4"), ("T(sg*1.5, QD, za+1.4)", "T(sg*1.5, QD, za+1.6)"), ("(sg*3.6, u(3.6, zf+2.6), zf+2.6), (sg*3.6, QD, zf+.1)", "(sg*5.4, u(5.4, zf+3.0), zf+3.0), (sg*5.4, QD, zf+.1)"), ("lines_on(F, f, QD, every=1.4)", "lines_on(F, [(hw, zf), (hw, za+4.4)], QD, every=1.4); lines_on(F, [(-hw, za+4.4), (-hw, zf)], QD, every=1.4)"), ("hatch(F, 0, QD, zf-3.4, .9, 1.2)", "None")])
QBOATS = [(1.75, -111.6, 12.0, 3.0, 1.5, 'motor'), (-1.75, -111.6, 12.0, 3.0, 1.5, 'motor'), (5.6, -111.2, 9.6, 2.4, 1.0, 'cover'), (-5.6, -111.2, 9.6, 2.4, 1.0, 'power')]


def stern_house(out):
    """What holds the after end of her flight deck: the pair of great plated legs with an arch across, the house of her gun crews hung between them, the stage's screen round her two after triples."""
    A = P('Stern_House'); A.crease = 38; out.append(A); za, zf = QZ; hw = 7.3; o = [(hw, za+4.2), (hw, za+3.4), (3.0, za+.08), (-3.0, za+.08), (-hw, za+3.4), (-hw, za+4.2)]; screen(A, o, QD-.04, QD+1.0, .8, gusset=.14)
    for x, z in QG: A.lathe([(.98, 0), (.98, .028), (.86, .036), (0, .02)], x, QD, z, 'y', 32, 'grey')
    sight95(A, 0, QD, za+2.8, pi); z0, z1 = -121.6, -120.4; yt = U(-121)-.45
    for sg in (1, -1):
        y0 = MD(8.3, -121)-.05; R = [[(sg*(x+dx), y, z) for dx, z in ((0, z0), (w, z0), (w, z1), (0, z1))][::sg] for y, x, w in ((y0, 7.9, 1.5), (y0+.5, 8.1, 1.1), (yt-1.6, 8.1, 1.1), (yt-.5, 7.4, 2.1), (yt, 6.2, 4.4))]; A.loft(R, 'grey', caps=True); [A.tube([(sg*(8.1+a), y, z) for a, z in ((0, z0), (1.1, z0), (1.1, z1), (0, z1))], .035, 5, 'grey', closed=True) for y in (y0+1.4, y0+2.6, y0+3.6)]
        A.rungs(sg*8.65, y0+.6, yt-.7, z1+.01, 'z+', .38, .34, .12); chk = None
    a = 10.0; A.slab(-a, a, yt, U(-121)+.02, z0, z1, 'grey')
    # the house: its walls, doors to the stage, scuttles, louvres, lockers along it
    q = [(6.2, -124.6), (6.2, -120.5), (-6.2, -120.5), (-6.2, -124.6)]; A.prism(q, QD, U(-122)+.02, 'grey', bottom=True, top=False); L_ = Line(q+[q[0]]); fn.seams(A, L_, QD, U(-122)-.05, 1.2, laps=(QD+1.2,)); [A.tube([(x, y, z) for x, z in q], .045, 6, 'grey', closed=True) for y in (QD+.05, U(-122)-.06)]
    A.push(T(0, 0, -124.62) @ RY(pi)); [A.door(e, QD+.1, 0, 'z+', .7, 1.6) for e in (-3.6, 0, 3.6)]; [A.port(e, QD+1.4, 0, 'z+', .16) for e in (-5.2, -2.2, -1.2, 1.2, 2.2, 5.2)]; [lamp_(A, e, QD+1.92, 0, 0) for e in (-3.6, 3.6)]; A.pop()
    for s in (1, -1): [A.port(s*6.2, QD+1.4, z, 'x+' if s > 0 else 'x-', .16) for z in (-123.8, -122.6)]; A.push(T(s*6.2, QD+1.2, -121.4) @ RY(s*pi/2)); louvre(A, .9, 1.0); A.pop(); hosereel(A, s*5.6, QD, -124.95, pi, .28, .42)
    for x in (-5.6, 5.6): column(A, x, U(-118)-.5, MD(x, -106.5), -106.5, .28) if False else None
    for z in run_(ZB-4.5, -118.5, 4.6): b = min(E(1, z), E(-1, z))-.4; A.beam((-b, U(z)-.7, z), (b, U(z)-.7, z), .3, .5, 'grey')
    for sg in (1, -1):
        for z in (-108.2, -114.6): y = MD(ME(z)-.5, z) if False else MY(z); x = L.half(z, y)-.45; A.lathe([(.36, 0), (.36, .06), (.22, .14), (.19, .22), (.19, U(z)-.95-y)], sg*x, y, z, 'y', 18, 'grey'); knee(A, (sg*x, z), (sg*(x-1.3), z), U(z)-.95, 1.0, .06, True, .12)


from taiho_island import island_parts
PARTS = [underwater, on_side, wall_fittings, bow, island_sponson, flight_deck, deck_edges, gallery, tubs, columns, sponsons, bays, *island_parts, wireless_masts, after_deck, stern_house, boats]
