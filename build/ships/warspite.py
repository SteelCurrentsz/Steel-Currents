"""Steel Currents: Naval Battles. HMS Warspite as she was in 1943, rebuilt from the keel up six years before: eight 15-inch
in four twins, eight 6-inch in the ports of her battery, eight 4-inch high-angle guns in four twins, four eight-barrelled
pom-poms and twenty-five Oerlikons, her block of a bridge, one funnel, her hangar with her boats on its roof and the catapult
laid across the well abaft it.

*Measured* off the Office of Naval Intelligence's side view and plan of her (ONI 201, to scale, her heights printed on it) and
off the side view, the plan of her midships and the plan of her bridge in the sheets of a 1:350 kit of her (Academy, 2011).
*Looked at*: that kit's building stages for how each house stands on the next, and a stranger's model of her on Sketchfab for
her bow and her decks. *Worked out*: her sections (warspite_lines.py) and the fittings of her walls. Her kit is her navy's
(royalnavy.py). Metres: z from her middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
import warspite_lines as ln
from warspite_lines import L, STATIONS, STERN, DR, SKEG, F as FR, G, Zf
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import guns as light
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, wall_at, capstan, shield
from kgv import dct, hacs4, starfish, ladder, raft_wall, panes, front, both, slab, crane_rn, X_
from renown import breakwater

K_ = Deck(L, .018); MD, ME = K_.MD, K_.ME
Z = lambda a: Zf(G(a))                                                                     # a place given in the Iron Duke's feet abaft her fore perpendicular
Y = lambda h: h*FT-DR*FT
zz_ = lambda a, b, n: [lerp(a, b, i/n) for i in range(n+1)]
EDGE = [(-44.05, 0), (-44.0, 4.2), (-43.4, 4.95), *[(z, 4.95+(z+43.4)*.6348) for z in (-42.6, -41, -39, -37, -35, -33.4, -32.6)], (-31.9, 12.22), (-31.0, 12.65), (-13, 12.65), (-11.4, 12.85), (-9.8, 13.7), (-8.2, 14.25), (-5.2, 14.25), (-1, 13.6), (3.2, 13.15), (5, 12.95), (14, 12.7), (23.9, 12.35), (24.8, 11.9), (30.2, 11.5), (31.5, 11.0), (32.6, 10.1), (34, 9.75), (46, 9.6), (60, 9.5), (62, 9.55), (66, 9.4), (70, 9.0), (74, 8.25), (78, 7.3), (82, 6.1), (86, 4.75), (89, 3.55), (91.4, 2.4), (92.7, 1.65), (93.7, 1.0), (94.3, .62), (94.7, .28), (94.9, .05)]
FE = table(EDGE); FH = table([(-45, 6.98), (40, 6.98), (60, 7.2), (80, 7.75), (95, 8.3)])
def fc(x, z): w = max(FE(z), .3); return FH(z)+.02*w*max(0, 1-(x/w)**2)                     # her forecastle deck, which runs back to X turret
def qd(x, z): return MD(x, z)                                                             # her upper deck, and her quarterdeck, which is the same one
def on(x, z): return fc(x, z) if z > -44 and abs(x) <= FE(z)+.02 else qd(x, z)
bk.on = on
S, BD1, PF, BK = 9.7, 9.9, 12.5, 13.7                      # shelter deck; the deck round her hangar; the platforms of her fore pom-poms; her boat deck
HP, AB, CP = 17.8, 20.4, 23.0                              # the wide platform round her tower, the admiral's bridge, the compass platform
AD, FTOP, FM, ST = 13.7, 23.75, 14.1, 31.4                  # her after house; her funnel's lip; her foremast and its starfish

# ---- her mountings ------------------------------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'aa1': light.KINDS['aa1']}
TT = [('A', 52.0, 7.85, 0), ('B', 37.8, 11.15, 0), ('X', -46.0, 8.95, pi), ('Y', -60.4, 5.95, pi)]
CS = [5.7, 13.5, 21.2, 29.0]; PORTS = [(z-2.1, z+2.1) for z in CS]
SEATS = [('bl15mu' if n == 'B' else 'bl15m', f'Turret_{n}', 0, y, z, r) for n, z, y, r in TT]+[('aa1', 'Oer_Q1', 0, qd(0, -88.4)+.03, -88.4, pi)]
HA = [(11.1, 8.0), (12.6, -8.2)]; PM = [(7.75, 4.5, PF), (8.6, -3.7, BK)]
OE = [(6.7, 40.4, None), (5.5, 31.2, S), (6.4, 26.0, S), (8.0, 19.0, S), (6.2, -17.6, None), (6.0, -23.0, None), (6.0, -26.0, None), (6.4, -38.1, None), (8.7, -42.3, None), (3.3, -83.4, None)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(CS): SEATS.append(('bl6c', f'Case_{s}{4-i}', sg*(FE(z)-1.2), qd(FE(z)-1.2, z)+.02, z, sg*(pi/2 if i < 3 else 1.2)))
    for i, (x, z) in enumerate(HA): SEATS.append(('qf4', f'Four_{s}{i+1}', sg*x, fc(x, z)+.02, z, sg*pi/2))
    for i, (x, z, y) in enumerate(PM): SEATS.append(('pom8', f'Pom_{s}{i+1}', sg*x, y+.22, z, sg*pi/2))
    for i, (x, z, y) in enumerate(OE): SEATS.append(('aa1', f'Oer_{s}{i+1:02d}', sg*x, (y if y else on(x, z))+.03, z, sg*pi/2))
    for t in 'BX': n, z, y, r = TT['ABXY'.index(t)]; SEATS.append(('aa1', f'Oer_{t}_{s}', sg*1.95, y+2.8, z-(1 if r == 0 else -1)*3.4, sg*pi/2))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl15m', 'bl15mu'], 'sec': ['bl6c'], 'names': ['A', 'B', 'X', 'Y'], 'on': {'Oer_B_P': 'B', 'Oer_B_S': 'B', 'Oer_X_P': 'X', 'Oer_X_S': 'X'}, 'aa': [
    ('qf4', '4" QF Mk XVI twin', 102, 3.0, 5000, 'dp', (-.175, 1.40), ['Her four twin 4-inch high-angle mountings on her forecastle deck, two a side of her funnel and her hangar.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ['Her four eight-barrelled pom-poms: two a side, on the platforms abreast her funnel and on her boat deck.']),
    ('aa1', '20 mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her twenty-five single Oerlikons: on the roofs of B and X turrets, which carry them round, about her bridge', 'and in the well for her aeroplanes, by X turret and on her quarterdeck.'])]}
VIEWS = {'plan': ((-900, 14, 0), (0, 16, 0), 8.4), 'bow': ((84, 32, 158), (0, 8, 26), 32), 'quarter': ((-86, 36, -160), (0, 8, -28), 32), 'port': ((290, 18, 0), (0, 13, 0), 42), 'stbd': ((-290, 18, 0), (0, 13, 0), 42), 'top': ((0, 330, 0), (0, 0, .01), 36), 'bridge': ((32, 30, 66), (0, 16, 22), 40), 'brsd': ((42, 20, 24), (0, 17, 20), 42), 'brbk': ((-30, 34, -10), (0, 18, 16), 42), 'brfr': ((5, 21, 70), (0, 17, 28), 32),
         'mid': ((46, 30, -6), (0, 10, -4), 44), 'mid2': ((-42, 32, -36), (0, 10, -8), 44), 'after': ((32, 26, -72), (0, 9, -38), 40), 'side': ((62, 10, 10), (12, 6, 4), 48), 'under': ((38, -14, -124), (0, -4, -78), 34), 'fcsl': ((24, 22, 104), (0, 7, 70), 42), 'stern': ((26, 14, -130), (0, 4, -84), 36), 'fun': ((26, 32, -14), (0, 17, 3), 44), 'tops': ((20, 40, 40), (0, 28, 15), 34), 'well': ((26, 24, -46), (0, 8, -20), 46), 'nose': ((20, 9, 118), (0, 3, 86), 40)}
LAMPS = [(3.1, 20.45, 6.7, 1)]
FIT = {}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, across=12, camber=.018, paint=lambda z: 'wood'); H.crease = 34; out.append(H)
    underwater(out); forward(out); battery(out); sides(out); forecastle(out); barbettes(out); shelter(out); tower(out); bridge(out); foremast(out); funnel(out); block(out); boats(out); cranes(out); catapult(out); after(out); mainmast(out); quarterdeck(out); sternwalk(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl15m': 28, 'bl15mu': 28, 'bl6c': 30, 'qf4': 30, 'pom8': 30, 'aa1': 35})


# ---- below her waterline ------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); k = ln.KH; m = len(SKEG)
    K_.screws(K, [(13.4, G(481), 7.5, 17.6, G(541.4), 10.2, ((G(539.0), 4.7, 15.8),), 17.6), (5.5, G(513), 9.1, 7.1, G(566.6), 9.6, ((G(562.4), 1.5, 8.7),), 14.4)])
    P_ = [(Zf(f), Y(h)) for f, h in SKEG]; o = P_+[(Z(a), Y(h*k)) for a, h in ((571, 15.6), (562, 15.0), (551, 13.4), (539, 11.6), (522, 8.6), (503.5, 4.4), (486, 1.4))]            # her deadwood: a thin blade down to her keel's line, cut up abaft it
    for q in (1, -1): K.add([(q*(.02 if j < m else .34), y, z) for j, (z, y) in enumerate(o)], [tuple(range(len(o)))[::1 if q < 0 else -1]], 'hull')
    K.tube([(0, y, z) for z, y in P_], .06, 8, 'hull')
    for q in (1, -1): rudder(K, [(Y(1.4), Z(577.0)), (Y(4.6), Z(574.6)), (Y(15.4), Z(574.2))], [(Y(1.4), Z(586.6)), (Y(5), Z(590.4)), (Y(15.4), Z(590.8))], .64, x=q*1.82); K.lathe([(.37, Y(15.2)), (.37, Y(19.0))], q*1.82, 0, Z(581), 'y', 20, 'hull')
    bilge_keel(K, L, -34, 40, y=lambda z: Y(4.4)+.0011*abs(z)**1.55, d=.75)


# ---- her forecastle: its deck, its side over her upper deck, the ports of her battery in it ----------------------------------------------
def strips(p, zz, edge, h, mat, n=12):
    V = [(edge(z)*(2*j/n-1), 0, z) for z in zz for j in range(n+1)]; V = [(x, h(x, z), z) for x, _, z in V]; m = n+1; p.add(V, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j)[::-1] for i in range(len(zz)-1) for j in range(n)], mat)


SHR = lambda z: K_.L.sheer(z)
def fwall(F, z0, z1, lo, hi, sg, n=None):
    """A length of her forecastle's side between two heights: from her own edge right forward, flared out; let in upon her upper deck abaft that."""
    cut = sorted({z0, z1, *[z for z, _ in EDGE if z0 < z < z1]}); zz = [cut[0]]
    for a, b in zip(cut, cut[1:]): k = max(1, int((b-a)/.9)); zz += [lerp(a, b, (i+1)/k) for i in range(k)]
    V = []
    for z in zz:
        b = min(FE(z), ME(z)) if z > 58 else FE(z); u, v, y0, y1 = lo(z), hi(z), SHR(z)-.03, FH(z)
        for y in (u, v): V.append((sg*lerp(b, FE(z), max(0, min(1, (y-y0)/(y1-y0)))), y, z))
    F_ = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(zz)-1)]; F.add(V, F_ if sg < 0 else [f[::-1] for f in F_], 'grey')


SILL, LINT = .5, 1.98
def forward(out):
    F = P('Forecastle_Side'); out.append(F); F.crease = 32; lo = lambda z: SHR(z)-.05; hi = FH; sl, li = lambda z: SHR(z)+SILL, lambda z: SHR(z)+LINT
    ds = sorted({z for z, _ in EDGE}|set(zz_(-31, 60, 40))|set(zz_(60, 94, 20))|set(zz_(-43.4, -31.9, 8))); strips(F, [z for z in ds if z <= 82.0]+[82.0], FE, fc, 'wood'); strips(F, [82.0]+[z for z in ds if z > 82.0], FE, fc, 'deck')
    ze = sorted({z for z, _ in EDGE if z > -44.02}|set(zz_(-43.4, 94, 170)))
    for sg in (1, -1):
        e = 94.9
        for a, b in PORTS[::-1]: fwall(F, b, e, lo, hi, sg); fwall(F, a, b, lo, sl, sg); fwall(F, a, b, li, hi, sg); e = a
        fwall(F, -44.0, e, lo, hi, sg); F.add([(0, SHR(-44)-.05, -44.0), (sg*4.2, SHR(-44)-.05, -44.0), (sg*4.2, FH(-44), -44.0), (0, FH(-44), -44.0)], [(0, 1, 2, 3)[::-sg]], 'grey')
        F.tube([(sg*(FE(z)+.012), FH(z)+.01, z) for z in ze], .05, 6, 'grey'); F.tube([(sg*(FE(z)-.3), fc(FE(z)-.3, z)+.045, z) for z in ze if -43 < z < 92], 1, mat='grey', sq=(.06, .09)); F.tube([(sg*(ME(z)+.015), SHR(z)+.012, z) for z in zz_(-96.6, 94, 190)], .05, 6, 'grey')
        for a, b in PORTS:                                                                        # sills and lintels, cheeks, the lids' leaves folded up under the lintel
            zz = zz_(a, b, 8)
            for f, d in ((sl, -.09), (li, .09)): F.tube([(sg*(FE(z)+.03), f(z)+d, z) for z in zz], 1, mat='grey', sq=(.2, .2))
            for z, s in ((a, -1), (b, 1)): x = FE(z); F.beam((sg*x, sl(z)-.05, z), (sg*x, li(z)+.05, z), .16, .16, 'grey'); F.add([(sg*x, sl(z)-.05, z), (sg*x, li(z)+.05, z), (sg*(x-1.5), li(z)+.05, z+s*.45), (sg*(x-1.5), sl(z)-.05, z+s*.45)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        side_ = lambda zs, v: [scuttle_lid(F, sg*FE(z), v(z), z, sg*(pi/2-math.atan2(FE(z-.3)-FE(z+.3), .6)), .19) for z in zs]
        side_(zz_(34.4, 58, 9)+zz_(64, 90, 10), lambda z: FH(z)-.82); side_([-29.4, -27.4, -24.8, -22.4, -18.4, -16.0, -13.6, -9.0, -4.6, -1.8, 1.2, 9.6, 17.4, 25.2], lambda z: SHR(z)+1.55)
        for z in (-26.2, -14.8, 33.2, 40.0, 56.0): x = FE(z); F.push(T(sg*x, on(x+.3, z)+.12, z) @ RY(sg*(pi/2-math.atan2(FE(z-.3)-FE(z+.3), .6)))); F.door(0, 0, 0, 'z+', .72, 1.55); F.pop()
        w = [(5.6, -42.4), (12.0, -32.3)]; fit(F, [(FE(z), z) for _, z in w], lambda x, z: qd(x, z), FH(-40)-.1, [(0, .08, 's'), (0, .2, 'd'), (0, .32, 's'), (0, .44, 'g'), (0, .56, 's'), (0, .68, 'd'), (0, .8, 's'), (0, .92, 's')], sg=(sg,))


def battery(out):
    """What is seen through the ports: her upper deck runs on behind them, a bulkhead, the screens between gun and gun."""
    B = P('Battery'); out.append(B)
    for sg in (1, -1):
        pts = [(sg*(FE(z)-3.9), z) for z in zz_(2.4, 32.4, 26)]; B.wall(pts if sg > 0 else pts[::-1], lambda x, z: qd(x, z)-.05, lambda x, z: fc(x, z)-.04, .05)
        for z in (2.4, 9.6, 17.35, 25.1, 32.4): w = FE(z)-.06; B.slab(*sorted((sg*(w-3.9), sg*w)), qd(w, z)-.05, FH(z), z-.03, z+.03, 'grey')
        for z in CS: x = FE(z)-1.2; B.lathe([(.8, -.02), (.8, .02), (0, .02)], sg*x, qd(x, z), z, 'y', 36, 'grey'); ready_box(B, sg*(FE(z)-3.5), qd(8, z), z-1.0, 1.3, .9, .5, sg*pi/2)


# ---- on her side ------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); stem = lambda y: L.z(L.stem((y-L.base)/FT)); yb = SHR(94)
    F.tube([(0, y, stem(y)+.02) for y in zz_(Y(1), yb, 34)], .1, 8, 'hull'); F.tube([(0, y, lerp(stem(yb)+.02, 94.88, min(1, max(0, (y-yb)/.8)))) for y in zz_(yb-.1, 8.32, 12)], .13, 10, 'grey')
    for sg in (1, -1):
        for z0, z1, n, v in ((-94, -50, 20, 3.55), (-46, 36, 32, 3.6), (40, 90, 20, 3.75)): [side_port(F, L, sg, z, v, .16) for z in zz_(z0, z1, n-1)]
        # the edge of her bulge's top, the seams across it, the lip along the head of her armour
        F.tube([(sg*(L.half(z, 2.52)+.02), 2.52, z) for z in zz_(-60, 62, 90)], 1, mat='grey', sq=(.08, .08)); F.tube([(sg*(L.half(z, .6)+.012), .6, z) for z in zz_(-66, 70, 90)], .03, 5, 'grey')
        for z in range(-56, 60, 8): F.tube([(sg*(L.half(z, v)+.006), v, z) for v in (.7, 1.3, 1.9, 2.45)], .02, 4, 'grey')
        for z in (78, 44, -36, -72): [F.tube([(sg*(L.half(z, v)-.02), v, z-.2), (sg*(L.half(z, v)+.11), v, z-.2), (sg*(L.half(z, v)+.11), v, z+.2), (sg*(L.half(z, v)-.02), v, z+.2)], .017, 4, 'rail') for v in zz_(.9 if abs(z) > 60 else 2.7, SHR(z)-.35, 9 if abs(z) > 60 else 5)]
        for z in range(-84, 88, 12): F.tube([(sg*(L.half(z, 4.1)-.05), 4.1, z), (sg*(L.half(z, 4.0)+.1), 4.0, z), (sg*(L.half(z, 2.7)+.1), 2.7, z)], .05, 6, 'grey')
        for z in (-3.0, -30.0, 34.6): F.beam((sg*(ME(z)+.1), SHR(z)-.15, z), (sg*(L.half(z, 2.6)+.12), 2.65, z), .24, .45, 'grey')
        z0, z1 = -66.0, -73.5; v = SHR(z0); F.stairs((sg*(L.half(z1, 1.2)+.7), 1.2, z1), (sg*(ME(z0)+.7), v-.05, z0), .75); o = side([(ME(z0)-.02, z0-.2), (ME(z0)+1.2, z0-.2), (ME(z0)+1.2, z0+1.3), (ME(z0)-.02, z0+1.3)], sg); deck_plate(F, o, v+.02, .07); lines_on(F, [(sg*(ME(z0)+1.15), z0), (sg*(ME(z0)+1.15), z0+1.25)], v, every=1.0)            # her accommodation ladder
        F.tube([(sg*(ME(z)+.22), 3.95, z) for z in zz_(-14, -28, 8)], .13, 10, 'wood'); [F.cube(.42, .12, .14, sg*(ME(z)+.1), 3.78, z, 'grey') for z in (-15.5, -21, -26.5)]                         # her boat boom
        # her anchors in their hawses, two to starboard and one to port
        b_ = lambda zz, yy: lerp(min(FE(zz), ME(zz)), FE(zz), max(0, min(1, (yy-SHR(zz))/(FH(zz)-SHR(zz)))))
        for z in ((88.6,) if sg > 0 else (89.2, 84.6)):
            y = FH(z)-.95; x = b_(z, y); W = math.atan2(b_(z-.6, y)-b_(z+.6, y), 1.2); B = math.atan2(b_(z, y+.6)-b_(z, y-.9), 1.5)
            with F.at(T(sg*(x+.08), y, z) @ RY(sg*(pi/2-W)) @ RX(B)):
                F.lathe([(.72, -.24), (.88, -.1), (.88, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.65, .2), .3, .28, 'dark'); F.box(1.8, .42, .36, 0, -1.72, .22, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.66), (.42, -1.66), (.37, -.8), (.24, -.45), (.09, -.8)], .3, q*.7, mat='dark')


# ---- her forecastle deck ----------------------------------------------------------------------------------------------------------------
def bitts_(F, x, y, z, yaw=0.0, k=1.0):
    with F.at(T(x, y, z) @ RY(yaw)): F.box(.62*k, .07, 1.9*k, 0, .035, 0, .02, 'grey'); [F.lathe([(.27*k, .05), (.27*k, .12), (.21*k, .17), (.2*k, .74), (.28*k, .8), (.28*k, .88), (0, .92)], 0, 0, e*.55*k, 'y', 18, 'grey') for e in (1, -1)]


def fairlead_(F, x, y, z, yaw):
    with F.at(T(x, y, z) @ RY(yaw)): F.box(.42, .1, 1.5, 0, .05, 0, .02, 'grey'); [F.lathe([(.13, .08), (.13, .3), (.17, .34), (0, .38)], 0, 0, e, 'y', 14, 'grey') for e in (-.3, .3)]; [F.box(.3, .3, .22, 0, .2, e, .06, 'grey') for e in (-.64, .64)]


def oer_tub(p, sg, x, z, v, r=1.35, h=1.0, a=1.75):
    """The round screen of a single Oerlikon, open inboard."""
    p.lathe([(r-.04, -.01), (r-.04, .02), (0, .02)], sg*x, v+.004, z, 'y', 32, 'deck'); p.lathe([(.55, 0), (.55, .04), (0, .04)], sg*x, v, z, 'y', 24, 'grey')
    shield(p, [(sg*x+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(-a, a, i/16) if sg > 0 else pi+lerp(-a, a, i/16) for i in range(17)]], v-.03, v+h, every=1.0)
    p.locker(sg*(x-r-.35), v+.4, z, .9, .7, .4, sg*pi/2, 'grey') if False else None


def forecastle(out):
    F = P('Forecastle'); out.append(F); y = fc
    # three cables from the hawse pipes over their plates to the holders and down
    for x0, z0, x1, z1, dx, dz in ((2.1, 87.6, 1.95, 71.6, 2.55, 73.6), (-2.1, 88.2, -1.6, 71.6, -.75, 73.6), (-3.2, 83.6, -3.3, 69.7, -2.6, 73.4)):
        at = lambda t: (lerp(x0, x1, t), lerp(z0, z1, t)); n = 44; zp = lambda t: (at(t)[0], fc(*at(t))+.14, at(t)[1]); F.cable([zp(i/n) for i in range(n+1)], .1); F.lathe([(.95, -.02), (1.0, .08), (.8, .2), (.56, .2), (.5, .02), (0, .02)], x0, y(x0, z0+.6), z0+.6, 'y', 28, 'grey')
        F.lathe([(r, h) for r, h in ((1.0, -.03), (1.0, .08), (.8, .14), (.6, .3), (.46, .42), (.42, .78), (.5, 1.0), (.7, 1.1), (.7, 1.22), (.5, 1.34), (0, 1.36))], x1, fc(x1, z1), z1, 'y', 32, 'grey'); F.lathe([(.62, 0), (.62, .3), (.5, .42), (.34, .42), (.34, .04), (0, .04)], dx, y(dx, dz), dz, 'y', 26, 'grey')
        a = [at(t) for t in (0, .33, .66, .97)]; F.add([(p[0]+.5, fc(*p)+.02, p[1]) for p in a]+[(p[0]-.5, fc(*p)+.02, p[1]) for p in a[::-1]], [tuple(range(8))[::-1]], 'deck'); [F.box(.5, .32, .95, at(t)[0], fc(*at(t))+.17, at(t)[1], .04, 'grey') for t in (.25, .5)]
    capstan(F, 0, 76.6, .8); hatch(F, 0, y(0, 80.4), 80.4, 1.3, 1.5); hatch(F, 0, y(0, 68.2), 68.2, 1.0, 1.3); hatch(F, 0, y(0, 61.0), 61.0, 1.0, 1.2); hatch(F, 0, y(0, 44.6), 44.0, 1.0, 1.2); bitts_(F, 0, y(0, 83.4), 83.4)
    for sg in (1, -1):
        [bitts_(F, sg*x, y(x, z), z, 0, .95) for x, z in ((5.4, 79.6), (7.4, 63.0), (8.6, 47.8))]; breakwater(F, [(FE(59.2)-.2, 59.2), (2.4, 66.4), (0, 66.4)], lambda z: .95, sg); oer_tub(F, sg, 6.7, 40.4, on(6.7, 40.4))
        for x, z, r, h in ((5.4, 60.4, .3, .8), (3.4, 62.4, .28, .75), (6.0, 66.0, .26, .7), (4.2, 77.8, .26, .7), (4.6, 82.6, .26, .7), (1.4, 62.0, .28, .8), (5.6, 56.6, .3, .8), (7.6, 52.8, .34, .9), (6.4, 45.4, .3, .85), (7.9, 43.6, .32, .85), (8.7, 38.2, .32, .85), (8.4, 34.8, .32, .85), (10.4, 28.8, .32, .85), (10.6, 22.4, .32, .85)): mushroom(F, sg*x, y(x, z), z, r*.85, h)
        for x, z, a in ((4.4, 57.6, 0), (3.9, 70.0, 0), (8.2, 55.0, pi/2), (7.4, 46.6, 0), (8.6, 36.4, pi/2), (10.9, 25.6, pi/2), (11.4, 17.6, pi/2)): ready_box(F, sg*x, y(x, z), z, 1.1, .85, .5, sg*a)
        for x, z in ((3.0, 59.4), (8.2, 44.8), (10.4, 13.0)): hosereel(F, sg*x, y(x, z), z, sg*pi/2, .34, .5)
        cable_drum(F, sg*6.4, y(6.4, 62.0), 62.0, sg*.6, .5, .8); paravane_(F, sg*8.4, y(8.4, 48)+.62, 51.0, 0.0); x, z = sg*(FE(74.6)-.6), 74.6; v = fc(x, z)
        F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.8, v+3.35, z), (x+sg*1.4, v+3.2, z)], .08, 9, 'grey')
        lines_on(F, [(sg*(FE(z)-.13), z) for z in zz_(33.4, 94.0, 40)], lambda x, z: fc(x, z)-.01, every=1.8); lines_on(F, [(sg*(FE(z)-.13), z) for z in zz_(10.6, 32.6, 14)], lambda x, z: fc(x, z)-.01, every=1.8)
        [fairlead_(F, sg*(FE(z)-(.5 if z > 90 else .24)), fc(FE(z), z), z, sg*math.atan2(FE(z-.5)-FE(z+.5), 1)) for z in (92.2, 80.8, 70.6, 57.4)]
        F.tube([(sg*(FE(z)-.75), FH(z)+.42, z) for z in zz_(44, 57, 8)], .15, 10, 'wood'); [F.cube(.36, .42, .2, sg*(FE(z)-.75), FH(z)+.18, z, 'grey') for z in (45.4, 50.4, 55.6)]
    a, b = 94.2, y(0, 94.2); F.tube([(0, b, a), (0, b+6.4, a+.05)], .06, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.6, a+.02), .025, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+6.4, a+.05, 'y', 12, 'grey')


# ---- the armoured rings under her turrets --------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 4.66
    for n, z, h, _ in TT:
        y = h-.17; b = (qd if n in 'XY' else on)(0, z)-.15; A.lathe([(R, b-.3), (R, y-.12), (R+.04, y-.1), (R+.04, y-.03), (R-.08, y), (0, y)], 0, 0, z, 'y', 88, 'grey'); A.lathe([(R+.05, b-.3), (R+.05, b+.42), (R, b+.44)], 0, 0, z, 'y', 88, 'dark')
        for k in range(8): t = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(t), b, z+(R+.004)*math.sin(t)), ((R+.004)*math.cos(t), y-.12, z+(R+.004)*math.sin(t)), .16, .02, 'grey')
        if y-b < 2: continue
        A.ring(R+.02, .026, 0, lerp(b, y, .55), z, 'y', 80, 4, 'grey')
        with A.at(T(0, 0, z) @ RY(pi if n == 'X' else 0)):
            for s in (1, -1):
                A.push(RY(s*1.2)); A.rungs(0, b+.4, y-.3, R, 'z+', .42, .33, .11); A.pop(); [trunk(A, R, b, y-.9, s*a, .62, .5) for a in (.35, .8)]


# ---- her shelter deck, B turret's ring standing in the fore end of it ----------------------------------------------------------------------------
SW = [(9.3, 16.4), (5.15, 38.2)]; SD = [(9.65, 16.2), (9.65, 17.2), (5.4, 38.5)]


def shelter(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26; o = both(SW); A.prism(o, lambda x, z: on(x, z)-.06, S-.08, 'grey', bottom=False, top=False); footband(A, o, on); deck_plate(A, both(SD), S, .1, 'wood'); [A.tube([(q*x*1.003, 8.4, z) for x, z in SW], .03, 5, 'grey') for q in (1, -1)]
    fit(A, SW, on, S-.1, [(0, t, w) for t, w in ((.04, 's'), (.1, 'd'), (.17, 's'), (.24, 's'), (.31, 'g'), (.38, 's'), (.45, 'd'), (.52, 's'), (.59, 'h'), (.66, 's'), (.73, 'G'), (.82, 's'), (.89, 'd'), (.96, 's'))]); knees(A, SD[1:], S-.1, .4, 2.1, .4)
    for sg in (1, -1):
        A.door(sg*8.1, on(8, 16.4)+.12, 16.4, 'z-', .7, 1.6); lines_on(A, [(sg*9.5, 16.35), (sg*9.5, 17.2), (sg*5.5, 37.0)], S, every=1.6); lines_on(A, [(sg*7.0, 16.3), (sg*9.5, 16.35)], S, every=1.2)
        for x, z in ((5.5, 31.2), (6.4, 26.0), (8.0, 19.0)): oer_tub(A, sg, x, z, S, r=1.2)
        for x, z, a in ((7.4, 22.4, sg*pi/2), (5.6, 28.8, sg*.2), (5.9, 33.8, sg*.3), (7.9, 16.9, 0)): ready_box(A, sg*x, S, z, 1.0, .85, .5, a)
        for x, z, r, h in ((8.2, 21.4, .3, .85), (5.2, 24.0, .28, .8), (4.4, 32.4, .3, .8), (4.9, 35.2, .28, .8), (7.6, 24.2, .28, .8)): mushroom(A, sg*x, S, z, r, h)
        raft_wall(A, wall_at(A, 8.3, SW, 0, .275, sg) @ T(0, 0, .1), 1.2, 2.3) if False else None
        # an outboard boom stowed along her side under the deck's edge, and a ladder up to it
        a, b = Vector((sg*(9.6+.35), 8.9, 18.0)), Vector((sg*(6.6+.35), 8.9, 33.6)); A.tube([a, b], .13, 10, 'wood'); [A.box(.4, .3, .3, *(a+(b-a)*t-Vector((sg*.12, .16, 0))), .03, 'grey') for t in (.08, .5, .92)]
        A.stairs((sg*8.6, on(8.6, 12.6), 12.4), (sg*8.6, S, 16.0), .72)


# ---- her tower: one great armoured block, its face narrow, its sides spreading aft ---------------------------------------------------------------------
TW = [(6.75, 10.7), (6.75, 17.2), (2.5, 29.3)]; TU = [(6.6, 12.7), (6.75, 13.0), (6.75, 17.2), (2.5, 29.3)]
HPD = [(6.9, 8.9), (8.2, 9.3), (8.2, 18.4), (6.6, 22.2), (5.1, 22.8)]
ABD = [(6.7, 12.6), (7.0, 13.4), (7.0, 17.7), (6.0, 19.7), (4.55, 23.4), (4.2, 28.4), (3.2, 30.2), (2.0, 30.9)]


def tower(out):
    B = P('Tower'); out.append(B); B.crease = 24; o = both(TW); B.prism(o, S-.02, HP-.05, 'grey', bottom=False, top=False); k = both([(6.75, 10.7), (6.75, 16.6)]); B.prism(k, lambda x, z: on(x, z)-.08, S, 'grey', bottom=False, top=False); footband(B, k, on); footband(B, both([(6.75, 16.6), *TW[1:]]), S); u = both(TU); B.prism(u, HP-.06, AB-.05, 'grey', bottom=False, top=False)
    for v in (12.2, 14.75, 17.3, 19.1): [B.tube([(q*x*1.003, v, z) for x, z in (TW if v < HP else TU)], .03, 4, 'grey') for q in (1, -1)]
    # four rows of scuttles down her sides, doors where platforms meet them, the shutters of her plot and her offices
    rows = lambda w, ts, k: [(w, t, k) for t in ts]; side_a, side_b = 0, 1
    fit(B, TW, lambda x, z: on(x, z) if z < 16.4 else S, S+2.4, [(0, .12, 'd'), (0, .3, 's'), (0, .5, 'g'), (0, .7, 's'), (0, .88, 'd')]); fit(B, TW, S, 12.1, rows(1, (.1, .24, .52, .68, .92), 's')+[(1, .38, 'd'), (1, .8, 'd')])
    for v, w in ((12.3, 'g'), (14.85, 'G')): fit(B, TW, v, v+2.4, rows(0, (.14, .4, .66, .9), 's')+rows(1, (.06, .2, .34, .62, .76, .9), 's')+[(1, .48, w)])
    fit(B, TU, HP, AB-.1, rows(1, (.15, .6), 's')+[(1, .36, 'd')]+rows(2, (.16, .34, .52, .7, .88), 's')); [B.port(x, v, 29.3, 'z+', .16) for x in (-1.5, 0, 1.5) for v in (11.4, 13.9, 16.4, 19.3)]
    for sg in (1, -1):
        [B.port(sg*x, v, 10.7, 'z-', .16) for x in (2.6, 5.6) for v in (12.0, 14.6)]; [grille(B, sg*2.6, v, 10.68, pi, 2.6, 1.5, lid=False) for v in (9.3,)]; B.door(sg*5.6, on(5.6, 10.6)+.12, 10.7, 'z-', .7, 1.6)
        raft_wall(B, wall_at(B, 15.9, TW, 0, .5, sg) @ T(0, 0, .02), 1.35, 2.6); raft_wall(B, wall_at(B, 13.4, TW, 1, .55, sg) @ T(0, 0, .02), 1.3, 2.5)
        for z in (11.4, 14.0, 16.8, 19.4, 21.6): x = 6.75 if z < 17.2 else lerp(6.75, 2.5, (z-17.2)/12.1); bracket(B, (sg*x, z), (sg*min(8.1, x+1.5), z), HP-.1, 1.4, .07)
        B.door(sg*2.6, HP+.12, 12.7, 'z-', .68, 1.6); [B.port(sg*x, HP+1.6, 12.7, 'z-', .15) for x in (1.2, 4.0, 5.6)]; B.tube([(sg*4.8, S+.4, 10.62), (sg*4.8, HP-.3, 10.62)], .09, 8, 'grey'); [B.cube(.3, .05, .12, sg*4.8, v, 10.66, 'grey') for v in (11.0, 13.4, 15.8)]; B.rungs(sg*3.8, S+.3, HP-.2, 10.7, 'z-', .42, .33, .12)
        # her signal lockers' vents and the ladder down from the platform
        B.push(wall_at(B, 0, TW, 0, .97, sg)); B.rungs(0, S+.3, HP-.2, 0, 'z+', .42, .33, .12); B.pop(); lamp_(B, *(wall_at(B, S+2.0, TW, 1, .8, sg).to_translation()), sg*1.2)
    # the wide platform round it: screened, her signalling lamps and flag lockers on it
    slab(B, HPD, HP); [shield(B, [(q*x, z) for x, z in HPD], HP-.3, HP+1.15, every=1.1) for q in (1, -1)]; B.prism(both([(1.9, 8.95), (1.9, 10.8)]), HP-1.2, HP-.1, 'grey') if False else None; lines_on(B, [(-6.9, 9.0), (6.9, 9.0)], HP, every=1.3)
    for sg in (1, -1):
        for x, z, a in ((7.4, 19.0, 1.2), (7.5, 11.2, 1.7)): signal12(B, sg*x, HP, z, sg*a, 1.35)
        flagbag(B, sg*4.0, HP, 9.8, 2.0); lookout(B, sg*7.5, HP, 16.4, sg*1.4); target_post(B, sg*6.3, HP, 21.6, sg*1.0); ready_box(B, sg*7.4, HP, 13.8, .85, .8, .42, sg*pi/2); [B.beam((sg*x, HP-.1, 9.2), (sg*x*.98, on(6, 9.2), 9.2), .16, .16, 'grey') for x in (6.7,)]
        # the round tubs of her pom-pom directors at its after corners
        B.lathe([(.8, HP), (.8, HP+.5), (.95, HP+.6), (.95, HP+.66), (0, HP+.66)], sg*7.2, 0, 13.0-3.4+.2, 'y', 26, 'grey') if False else None; pomdir(B, sg*5.6, HP, 11.6, sg*pi/2)


# ---- the admiral's bridge, the compass platform over it, her directors --------------------------------------------------------------------------------
CW = [(2.35, 17.5), (2.35, 28.7), (1.75, 30.3)]
CPD = [(2.5, 17.3), (2.55, 19.5), (3.5, 19.8), (4.6, 20.8), (4.9, 22.6), (4.6, 24.2), (3.6, 25.0), (2.6, 25.2), (2.6, 29.4), (1.95, 30.85)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; slab(B, ABD, AB); f = both(ABD); g = both(TU)
    # its flare: the plates that carry its floor out over the block's face
    for sg in (1, -1):
        up = [(4.4, 25.2), (4.2, 28.4), (3.2, 30.2), (2.0, 30.9), (0, 30.9)]; dn = [(3.94, 25.2), (2.9, 28.2), (2.5, 29.3), (1.8, 29.35), (0, 29.35)]; V = [(sg*x, AB-.08, z) for x, z in up]+[(sg*x, AB-1.05, z) for x, z in dn]; B.add(V, [(i, i+1, 6+i, 5+i)[::sg] for i in range(4)], 'grey')
        shield(B, [(sg*x, z) for x, z in ABD], AB-.3, AB+1.2, every=1.1)
        for z in (14.2, 16.0, 17.8, 20.0, 22.6): x = lerp(7.0, 4.6, max(0, min(1, (z-17.7)/5.7))); y0 = 6.75 if z < 17.2 else lerp(6.75, 2.5, (z-17.2)/12.1); bracket(B, (sg*(y0-.05), z), (sg*(x-.1), z), AB-.1, .9, .06) if x-y0 > .3 else None
    shield(B, [(2.0, 30.9), (-2.0, 30.9)], AB-.3, AB+1.2, every=1.1); lines_on(B, [(-6.65, 12.66), (6.65, 12.66)], AB, every=1.4); [B.tube([(x, AB-.1, z) for x, z in f[:8]], .03, 5, 'grey')]
    # the house on it that carries the compass platform, windows round its face
    o = both(CW); B.prism(o, AB-.01, CP-.05, 'grey', bottom=False, top=False); footband(B, o, AB, .2); fit(B, CW, AB, CP-.1, [(0, t, w) for t, w in ((.06, 's'), (.16, 'd'), (.27, 's'), (.38, 's'), (.5, 'g'), (.6, 's'))]); panes(B, CW, AB+1.72, ((0, 0),), .6, .5); [front(B, 30.3, AB+1.72, (-1.1, 0, 1.1), .7, .5)]
    for sg in (1, -1): [(B.push(wall_at(B, AB+1.72, CW, i, t, sg)), B.box(.74, .62, .05, 0, 0, .01, .02, 'grey'), B.cube(.62, .5, .03, 0, 0, .03, 'glass'), B.cube(.82, .04, .16, 0, .37, .08, 'grey'), B.pop()) for i, t in ((0, .74), (0, .83), (0, .92), (1, .5))]
    slab(B, CPD, CP); [shield(B, [(q*x, z) for x, z in CPD], CP-.3, CP+1.2, every=1.0) for q in (1, -1)]; shield(B, [(1.95, 30.85), (-1.95, 30.85)], CP-.3, CP+1.2, every=1.0); lines_on(B, [(-2.5, 17.35), (2.5, 17.35)], CP, every=1.2)
    for sg in (1, -1):
        for x, z in ((3.4, 20.2), (4.4, 21.6), (4.4, 23.4), (3.4, 24.7)): B.side([(z-.03, CP-.1), (z+.03, CP-.1), (z+.03, CP-1.3), (z-.03, CP-1.3)], .02, sg*2.4, mat='grey') if False else B.beam((sg*x, CP-.12, z), (sg*2.38, CP-1.4, z), .09, .09, 'grey')
        # the wings: a pom-pom director on each, look-outs' seats round it
        pomdir(B, sg*3.75, CP, 22.4, sg*pi/2); [lookout(B, sg*x, CP, z, sg*a) for x, z, a in ((3.1, 24.3, .7), (3.1, 20.3, 2.2))]; target_post(B, sg*1.9, CP, 27.6, sg*1.1); target_post(B, sg*1.9, CP, 24.6, sg*1.4); target_post(B, sg*1.9, CP, 26.0, sg*1.3)
        voicepipes(B, sg*1.35, CP, 29.9, pi-sg*.3, 3); stand_box(B, sg*1.5, CP, 28.6, pi-sg*.8, 0); duckboard(B, sg*1.25, CP, 26.6, 1.0, 3.4); B.rungs(sg*2.35, AB+.3, CP+.9, 18.4, X_(sg), .42, .33, .14)
        ready_box(B, sg*3.6, AB, 24.8, .85, .8, .42, sg*pi/2); lookout(B, sg*3.5, AB, 27.6, sg*1.1); signal12(B, sg*5.2, AB, 21.2, sg*1.3, 1.3); target_post(B, sg*2.8, AB, 29.4, sg*.5); mushroom(B, sg*3.2, AB, 19.4, .24, .7)
        # her two high-angle directors on their round trunks at the after corners
        x, z = sg*5.3, 15.9; B.lathe([(1.02, AB), (1.02, 22.0), (1.14, 22.1), (1.14, 22.3), (0, 22.3)], x, 0, z, 'y', 40, 'grey'); B.lathe([(1.12, AB), (1.12, AB+.22), (1.02, AB+.24)], x, 0, z, 'y', 36, 'dark'); B.ring(1.03, .022, x, 21.3, z, 'y', 40, 4, 'grey'); hacs4(B, x, 22.3, z, 0, 1.5)
        B.push(T(x, 0, z) @ RY(-sg*pi/2)); B.rungs(0, AB+.3, 22.0, 1.02, 'z+', .4, .33, .12); B.pop(); B.push(T(x, 0, z) @ RY(sg*pi*.85)); B.door(0, AB+.1, 1.0, 'z+', .58, 1.45); B.pop()
    B.lathe([(.16, 0), (.16, 1.0), (.26, 1.05), (.26, 1.2), (0, 1.26)], 0, CP, 27.6, 'y', 16, 'grey')
    # her director for the 15-inch on its trunk at the platform's after end, the thirty-foot-high eye of her gunnery
    v = 24.7; B.lathe([(1.7, CP), (1.7, v-.2), (1.6, v-.1), (1.6, v), (0, v)], 0, 0, 20.0, 'y', 48, 'grey'); B.lathe([(1.8, CP), (1.8, CP+.22), (1.7, CP+.24)], 0, 0, 20.0, 'y', 44, 'dark'); dct(B, v+.2, 20.0)
    # the house round the foot of her mast, abaft it all
    h = [(1.5, 12.9), (1.5, 17.4)]; o = both(h); B.prism(o, AB-.01, 23.2, 'grey', bottom=False); deck_plate(B, [(x*1.06, 15.15+(z-15.15)*1.03) for x, z in o], 23.25, .07); footband(B, o, AB, .18); fit(B, h, AB, 23.1, [(0, .2, 's'), (0, .5, 'd'), (0, .8, 's')]); B.door(0, AB+.12, 12.9, 'z-', .64, 1.6)


# ---- her foremast: one heavy pole ------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, 23.2, FM), (0, ST+.05, FM)], .52, 28, 'grey'); M_.lathe([(.85, 0), (.85, .12), (.56, .24), (0, .24)], 0, 23.28, FM, 'y', 28, 'grey'); [M_.ring(.53, .03, 0, v, FM, 'y', 28, 5, 'grey') for v in (25.4, 27.8, 30.0)]
    for q in (1, -1): M_.tube([(q*1.9, AB, 13.4), (q*.45, 27.4, FM-.1)], .14, 14, 'grey'); M_.lathe([(.32, 0), (.32, .08), (.2, .16), (0, .16)], q*1.9, AB, 13.4, 'y', 18, 'grey')
    ladder(M_, lambda v: (0, FM), 23.7, ST-.2, .5, 1); starfish(M_, FM, ST, [(1.4, 10.6), (2.9, 11.8), (3.7, 14.6), (2.6, 17.0), (1.0, 18.0)])
    # the lantern of her surface radar on the mast's head
    M_.lathe([(.75, 0), (.75, 1.0), (1.12, 1.35), (1.12, 1.55), (0, 1.55)], 0, ST, FM+.4, 'y', 32, 'grey'); M_.door(0, ST+.05, FM+.4-.74, 'z-', .5, .85); M_.lathe([(1.0, 1.55), (1.0, 3.4), (.88, 3.75), (.5, 3.98), (0, 4.02)], 0, ST, FM+.4, 'y', 32, 'canvas'); [M_.beam((1.01*math.cos(a), ST+1.55, FM+.4+1.01*math.sin(a)), (1.01*math.cos(a), ST+3.42, FM+.4+1.01*math.sin(a)), .06, .06, 'grey') for a in [2*pi*i/8 for i in range(8)]]; [M_.ring(1.02, .03, 0, ST+v, FM+.4, 'y', 32, 5, 'grey') for v in (1.58, 2.5, 3.4)]
    # her topmast stepped abaft it, its yards, the aerial of her air warning set at its head
    zt = FM-1.55; r = table([(27.4, .2), (36, .15), (44.6, .06)]); pole(M_, (0, 27.4, zt), (0, 44.6, zt), r); [M_.box(.7, .36, 1.7, 0, v, FM-.85, .05, 'grey') for v in (27.8, ST-.2)]; ladder(M_, lambda v: (0, zt), ST+.5, 42.6, .18, -1)
    yard_on(M_, 35.4, zt+.2, 4.2, .09); yard_on(M_, 39.6, zt-.2, 2.8, .06)
    for q in (1, -1): M_.rod((q*2.6, 35.4, zt+.2), (q*.12, 33.2, zt), .03, 6, 'grey')
    v = 37.6; M_.beam((0, v, zt), (0, v, zt+1.25), .1, .1, 'grey'); M_.beam((0, v-.9, zt), (0, v, zt+1.1), .05, .05, 'grey'); M_.lathe([(.16, 0), (.16, .5), (.24, .55), (.24, .7), (0, .76)], 0, v, zt+1.2, 'y', 14, 'dark'); [M_.ring(.42, .03, 0, 41.6, zt-.55, ax, 22, 5, 'dark') for ax in ('x', 'z')]; M_.beam((0, 41.1, zt), (0, 41.1, zt-.6), .05, .05, 'grey')
    for w in (44.0, 44.5): M_.rod((-.95, w, zt), (.95, w, zt), .024, 5, 'dark'); [M_.rod((e, w, zt-.5), (e, w, zt+.5), .018, 4, 'dark') for e in (-.9, -.35, .35, .9)]
    M_.lathe([(.1, 0), (.15, .1), (.1, .26), (0, .3)], 0, 44.6, zt, 'y', 14, 'dark')


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------------------
F0, F1, FW = -.05, 8.05, 2.05


def fun(d=0.0, n=16): w = FW+d; return [(w*math.cos(t), F1-FW+w*math.sin(t)) for t in zz_(0, pi, n)]+[(w*math.cos(t), F0+FW+w*math.sin(t)) for t in zz_(pi, 2*pi, n)]


def funnel(out):
    B = P('Funnel'); out.append(B); B.crease = 30; O = lambda d, v: [(x, v, z) for x, z in fun(d)]; y0 = PF; n = len(fun())
    B.loft([O(.36, y0-.02), O(.36, y0+1.3), O(.04, y0+1.75)], 'grey', caps=False); footband(B, fun(.36), y0); B.tube(O(.37, y0+1.3), .035, 5, 'grey', closed=True)
    B.loft([O(0, y0+1.6), O(0, FTOP-.8), O(.1, FTOP-.7), O(.1, FTOP-.42), O(.2, FTOP-.36), O(.2, FTOP), O(-.12, FTOP), O(-.14, FTOP-2.6)], 'grey', caps=False); c = O(-.13, FTOP-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black'); B.tube(O(.21, FTOP-.08), .05, 6, 'dark', closed=True)
    for v in (16.6, 18.8, 21.8): B.tube(O(.02, v), 1, mat='grey', closed=True, sq=(.16, .06))
    for i in range(1, n, 3): x, z = fun(.006)[i]; B.beam((x, y0+1.8, z), (x, FTOP-.85, z), .07, .02, 'grey')
    B.tube(O(.18, FTOP-1.5), .02, 5, 'rail', closed=True); [B.rod(O(0, FTOP-1.5)[i], O(.18, FTOP-1.5)[i], .015, 4, 'rail') for i in range(0, n, 3)]
    # its cage: bent ribs across the mouth, bars along them
    half = lambda z: math.sqrt(max(.05, FW*FW-(max(0, z-(F1-FW), (F0+FW)-z))**2)); arch = lambda z: .28+.72*math.sin(pi*min(1, max(0, .12+.76*(z-F0)/(F1-F0))))
    for z in zz_(F0+.3, F1-.3, 7): w = half(z); B.tube([(w*math.cos(a), FTOP+arch(z)*math.sin(a), z) for a in zz_(0, pi, 10)], .035, 5, 'dark')
    for x in (-1.1, 0, 1.1): B.tube([(x, FTOP+arch(z)*math.sqrt(max(0, 1-(x/half(z))**2)), z) for z in zz_(F0+(.7 if x else .1), F1-(.7 if x else .1), 14)], .03, 5, 'dark')
    B.cyl(.17, 2.2, 0, FTOP+.4, 1.6, 'y', 14, .01, 'dark'); [B.cyl(.12, 1.8, s*.7, FTOP+.2, 6.4, 'y', 12, .01, 'dark') for s in (1, -1)]
    for s in (1, -1):
        B.rungs(s*FW, y0+2.0, FTOP-.9, 2.4, X_(s), .42, .34, .14); B.port(s*(FW-.02), 22.4, 4.0, X_(s), .22)
        x, z = s*1.35, F0-.05+.5; B.tube([(x, y0+.2, z-.0), (x, FTOP-1.0, z), (x+s*.05, FTOP-.4, z)], .13, 12, 'grey'); [B.beam((x-s*.2, v, z), (x-s*.4, v, z+.4), .06, .06, 'grey') for v in (15.6, 18.6, 21.6)]
        # the pan of her big searchlight, on struts from the funnel and a post from the platform
        X, zz, v = s*3.1, 6.7, 20.45; o = ring_of(X, zz, 1.45, n=30); B.prism(o, v-.1, v, 'grey'); B.lathe([(1.42, 0), (1.42, .006), (0, .006)], X, v, zz, 'y', 30, 'deck'); shield(B, o, v-.12, v+.62, closed=True, every=1.1) if False else B.ring(1.45, .05, X, v+.02, zz, 'y', 32, 6, 'grey')
        B.prism([(s*1.9, zz-1.0), (s*1.9, zz+.5), (X, zz+1.3), (X, zz-1.3)][::s], v-.09, v-.02, 'grey'); [B.rod((X+s*.5, v-.1, zz+e), (s*2.0, v-1.7, zz+e*.6), .055, 7, 'grey') for e in (-.8, .8)]; B.tube([(X, PF, zz), (X, v-.1, zz)], .11, 12, 'grey'); B.lathe([(.26, 0), (.26, .08), (.14, .16)], X, PF, zz, 'y', 14, 'grey')
        for k in range(12): a = 2*pi*k/12; B.rod((X+1.42*math.cos(a), v, zz+1.42*math.sin(a)), (X+1.42*math.cos(a), v+.62, zz+1.42*math.sin(a)), .018, 5, 'rail') if (math.cos(a)*s) > -.5 else None
        B.tube([(X+s*1.42*math.cos(a), v+.62, zz+1.42*math.sin(a)) for a in zz_(-2.0, 2.0, 18)], .02, 5, 'rail')
    v = 18.2; B.lathe([(.07, 0), (.1, .3), (.24, .8), (.26, .84), (.2, .84), (.05, .3)], .55, v+.6, F1+.1, 'z', 16, 'brass'); B.box(1.9, .08, .9, 0, v+.3, F1+.42, .02, 'grey'); [B.beam((e, v+.26, F1+.8), (e*.7, v-.5, F1-.1), .05, .05, 'grey') for e in (-.8, .8)]


# ---- the block round it: her hangar, the houses beside it, the deck round them; her boat deck and the platforms of her pom-poms over all ---------------------------
LW = [(9.75, -12.6), (9.75, -5.6), (8.7, -4.2), (8.7, 10.0)]; LD = [(10.35, -12.8), (10.35, -5.4), (8.95, -3.9), (8.95, 10.2)]
HG = [(5.9, -12.6), (5.9, .4)]; HF = [(7.3, .3), (7.3, 7.8), (5.6, 8.7)]
PFD = [(9.0, .35), (10.6, 1.5), (10.9, 2.7), (10.2, 7.4), (9.3, 8.5)]; BKD = [(4.9, -15.7), (5.95, -13.8), (6.05, -6.8), (10.3, -6.7), (11.5, -5.3), (11.45, -1.7), (9.6, -.5), (7.9, .2)]


def block(out):
    B = P('Hangar'); out.append(B); B.crease = 26; o = both(LW); B.prism(o, lambda x, z: on(x, z)-.06, BD1-.06, 'grey', bottom=False, top=False); footband(B, o, on); slab(B, LD, BD1, 'wood'); [B.tube([(q*x*1.003, 8.5, z) for x, z in LW], .03, 4, 'grey') for q in (1, -1)]
    fit(B, LW, on, BD1-.1, [(0, .12, 's'), (0, .3, 'd'), (0, .5, 's'), (0, .7, 'g'), (0, .9, 's')]+[(2, t, w) for t, w in ((.05, 's'), (.14, 'd'), (.23, 's'), (.32, 's'), (.42, 'G'), (.53, 's'), (.62, 'd'), (.71, 's'), (.8, 's'), (.92, 'g'))]); knees(B, LD[2:], BD1-.1, .3, 2.0, .35)
    for x0, y1 in ((HG, BK), (HF, PF)): o = both(x0); B.prism(o, BD1-.01, y1-.06, 'grey', bottom=False, top=False); footband(B, o, BD1, .2)
    fit(B, HG, BD1, 12.4, [(0, t, w) for t, w in ((.08, 's'), (.18, 'd'), (.3, 's'), (.42, 'g'))]); fit(B, HG, BD1+1.7, BK-.1, [(0, t, 'p') for t in (.1, .24, .38)]); fit(B, HF, BD1, PF-.1, [(0, .1, 's'), (0, .24, 'd'), (0, .4, 's'), (0, .56, 'g'), (0, .72, 's'), (0, .88, 'd'), (1, .5, 's')])
    slab(B, PFD, PF); slab(B, BKD, BK)
    # the shutter of her hangar, in ribs, its guides, the rails that run out to her catapult
    B.box(9.6, 4.6, .16, 0, 7.2+2.3, -12.66, .04, 'grey'); [B.beam((-4.65, 7.35+.3*i, -12.77), (4.65, 7.35+.3*i, -12.77), .06, .05, 'grey') for i in range(15)]; [B.beam((e, 7.1, -12.78), (e, 11.9, -12.78), .2, .18, 'grey') for e in (-4.85, 0, 4.85)]; B.box(10.2, .5, .6, 0, 12.1, -12.86, .06, 'grey')
    for q in (1, -1):                                                              # two pairs of curved rails, one from each half of it
        for e in (-.55, .55): B.tube([(q*(2.4-1.3*t*t)+e, on(1, -13)+.05, lerp(-12.9, -19.0, t)) for t in zz_(0, 1, 10)], 1, mat='dark', sq=(.14, .1))
    for sg in (1, -1):
        # the house under her after pom-pom; a box on the deck's edge abaft it for the crane's gear
        h = [(5.85, -6.2), (10.0, -6.2), (10.6, -5.2), (10.6, -1.7), (9.4, -.6), (5.85, -.6)]; B.prism(side(h, sg), BD1-.01, BK-.06, 'grey', bottom=False, top=False); fit(B, h, BD1, BK-.1, [(0, .3, 's'), (0, .7, 'd'), (2, .2, 's'), (2, .5, 'd'), (2, .8, 's')], sg=(sg,)); B.prism(side([(9.4, -5.5), (10.6, -5.2), (10.6, -1.7), (9.4, -1.4)], sg), 9.2, BD1, 'grey') if False else None
        [B.beam((sg*x, BD1-.1, z), (sg*x, on(x, z)-.02, z), .14, .14, 'grey') for x, z in ((10.2, -12.4), (10.2, -6.4))]
        # brackets of the fore platform, its edge screens, ammunition lockers round the mounting
        for z in (1.8, 3.6, 5.4, 7.2): bracket(B, (sg*7.3, z), (sg*10.2, z), PF-.1, 1.7, .08)
        o = [(sg*x, z) for x, z in PFD]; shield(B, o, PF-.3, PF+1.05, every=1.1); lines_on(B, [(sg*9.0, .4), (sg*2.7, .4)], PF, every=1.3); lines_on(B, [(sg*9.2, 8.45), (sg*3.6, 8.65)], PF, every=1.3)
        shield(B, [(sg*x, z) for x, z in BKD[3:]], BK-.3, BK+1.05, every=1.1); lines_on(B, [(sg*x, z) for x, z in BKD[:3]], BK, every=1.5)
        for x, z, v in PM: B.lathe([(2.55, -.01), (2.55, .16), (2.42, .22), (0, .22)], sg*x, v, z, 'y', 48, 'grey'); B.bolts(28, 2.48, sg*x, v+.2, z, r=.022)
        for x, z, v, a in ((5.0, 7.6, PF, 0), (4.8, 1.2, PF, 0), (9.6, -.95, BK, 0), (5.7, -1.4, BK, sg*pi/2), (5.7, -5.6, BK, sg*pi/2), (8.4, -11.8, BD1, 0), (8.6, 9.2, BD1, sg*pi/2)): ready_box(B, sg*x, v, z, 1.0, .85, .48, a)
        for x, z, v, r, h_ in ((3.6, 3.6, PF, .3, .8), (4.4, 5.4, PF, .3, .8), (3.3, 1.0, PF, .28, .8), (7.0, -7.4, BD1, .32, .9), (8.3, .2, BD1, .3, .85), (8.2, 9.6, BD1, .28, .8)): mushroom(B, sg*x, v, z, r, h_)
        lines_on(B, [(sg*10.25, -12.7), (sg*10.25, -10.9)], BD1, every=1.3); lines_on(B, [(sg*8.85, z) for z in (-3.8, 3.0, 10.1)]+[(sg*7.4, 10.15)], BD1, every=1.6); lines_on(B, [(sg*6.0, -12.72), (sg*10.2, -12.72)], BD1, every=1.3)
        B.rungs(sg*8.1, 7.2, BD1-.1, -12.6, 'z-', .42, .33, .13); B.stairs((sg*8.4, on(8.4, 12.6), 12.7), (sg*8.4, BD1, 10.2), .66) if False else None; carley(B, sg*7.4, BD1+.35, -11.0, 1.4, 2.6)
        for x, z in HA: B.lathe([(1.9, -.02), (1.9, .015), (0, .015)], sg*x, on(x, z), z, 'y', 44, 'deck'); [ready_box(B, sg*(FE(z+e)-.75 if x > 12 else 12.2), on(12, z+e), z+e, 1.0, .85, .48, sg*pi/2) for e in ((-3.4,) if x > 12 else (-3.0,))]
        # the bulge of her forecastle deck round her after 4-inch: knees under it, a rail along it
        for z in (-9.4, -7.6, -5.8, -4.0, -2.2, -.4): bracket(B, (sg*(ME(z)-.4), z), (sg*(FE(z)-.05), z), FH(z)-.1, 1.0, .06) if FE(z) > ME(z) else None


# ---- her boats on the hangar's roof, a cutter either side of her after house ------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    for x, z, l, b, h, kind, yaw in ((4.25, -4.6, 13.2, 2.7, 1.45, 'cabin', 0), (1.55, -9.0, 13.2, 2.7, 1.45, 'cabin', pi), (-1.7, -9.0, 13.0, 3.0, 1.5, 'open', pi), (-4.4, -4.4, 10.4, 2.4, 1.35, 'cabin', pi)):
        launch(B, x, BK+.5, z, l, b, h, yaw, cover=False, cabin=kind == 'cabin')
        with B.at(T(x, 0, z)):
            for e in (-.3, 0, .3): B.box(b*.86, .2, .24, 0, BK+.1, l*e, .02, 'wood'); [B.beam((s*b*.42, BK+.05, l*e), (s*b*.47, BK+.8, l*e), .12, .12, 'wood') for s in (1, -1)]
    for sg in (1, -1):
        x, z, yaw = sg*8.0, -32.2, sg*.6; v = on(8, -32.2)+.62; B.whaleboat(x, v, z, 8.6, 2.1, 1.05, yaw=yaw, cover=True, gripes=(-2.4, 2.4))
        for e in (-2.4, 2.4): B.push(T(x, v, z) @ RY(yaw)); B.box(1.6, .5, .22, 0, -.36, e, .02, 'wood'); B.pop()
        for z_ in (-28.4, -34.6): xx = sg*(FE(z_)-.55); d = on(xx, z_); B.lathe([(.22, 0), (.22, .1), (.14, .3), (.13, .9), (0, .9)], xx, d, z_, 'y', 14, 'grey'); B.tube([(xx, d+.2, z_), (xx, d+2.5, z_), (xx-sg*.15, d+3.0, z_), (xx-sg*.7, d+3.3, z_), (xx-sg*1.7, d+3.3, z_)], .085, 9, 'grey')
    carley(B, 5.0, on(5, -36)+.35, -35.0, 1.4, 2.6) if False else None


def cranes(out):
    for sg, s in ((1, 'Port'), (-1, 'Starboard')):
        C = P(f'Crane_{s}'); out.append(C); C.crease = 28
        with C.at(T(sg*9.0, BD1+.02, -9.7) @ RY(pi)): crane_rn(C, 0, 0, 0, .82)


# ---- her catapult, built across the well ---------------------------------------------------------------------------------------------------------------------
CZ = -20.3


def catapult(out):
    K = P('Catapult_Track'); out.append(K); y = on(0, CZ)-.02; cat_track(K, y, CZ, 14.0, 1.0)
    for sg in (1, -1):
        o = side([(12.6, CZ-2.2), (12.6, CZ+2.2), (14.2, CZ+1.2), (14.2, CZ-1.2)], sg); K.prism(o, y-.5, y-.12, 'grey'); [bracket(K, (sg*12.6, z), (sg*14.0, z), y-.5, 1.3, .08) for z in (CZ-1.5, CZ, CZ+1.5)]
        for x, z in ((6.2, -17.6), (6.0, -23.0), (6.0, -26.0)): oer_tub(K, sg, x, z, on(x, z), r=1.15, h=.95)
        hatch(K, sg*9.6, on(9.6, -24.6), -24.6, 1.2, 1.5); hatch(K, sg*2.6, on(2.6, -24.8), -24.8, 1.1, 1.4); K.box(1.2, .8, .9, sg*3.0, on(3, -22.9)+.4, -22.9, .06, 'grey') if False else None
        for x, z in ((10.8, -15.4), (10.9, -27.4), (3.4, -27.2), (11.0, -23.0)): mushroom(K, sg*x, on(x, z), z, .26, .8)
        for x, z, a in ((8.6, -27.0, 0), (10.9, -17.4, sg*pi/2)): ready_box(K, sg*x, on(x, z), z, 1.0, .85, .48, a)
        lines_on(K, [(sg*(FE(z)-.14), z) for z in zz_(-30.8, -22.8, 5)], lambda x, z: fc(x, z)-.01, every=1.6); lines_on(K, [(sg*(FE(z)-.14), z) for z in zz_(-17.8, -12.0, 4)], lambda x, z: fc(x, z)-.01, every=1.6)


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------------------------
AF = [(1.85, -37.9), (2.6, -34.1), (5.35, -28.2)]


def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; o = both(AF); B.prism(o, lambda x, z: on(x, z)-.06, AD-.06, 'grey', bottom=False, top=False); footband(B, o, on); slab(B, [(2.0, -38.0), (2.8, -34.3), (5.6, -28.1), (5.5, -28.0)][:3], AD); [B.tube([(q*x*1.004, v, z) for x, z in AF], .03, 4, 'grey') for v in (9.3, 11.5) for q in (1, -1)]
    fit(B, AF, on, 9.4, [(1, .1, 's'), (1, .28, 'd'), (1, .48, 's'), (1, .68, 'g'), (1, .88, 's'), (0, .5, 's')]); fit(B, AF, 9.4, 11.6, [(1, t, w) for t, w in ((.12, 's'), (.34, 's'), (.56, 'g'), (.8, 's'))]+[(0, .5, 's')]); fit(B, AF, 11.5, AD-.1, [(1, t, 's') for t in (.15, .4, .65, .88)])
    [B.port(x, v, -28.2, 'z+', .16) for x in (-3.9, -1.5, 1.5, 3.9) for v in (8.7, 10.8, 12.8)]; [B.door(s*2.7, on(2.7, -28)+.12, -28.2, 'z+', .7, 1.6) for s in (1, -1)]; B.door(0, on(0, -38)+.12, -37.9, 'z-', .66, 1.6); B.rungs(0, 9.4, AD-.1, -37.9, 'z-', .42, .33, .12)
    for sg in (1, -1):
        lines_on(B, [(sg*x, z) for x, z in ((2.0, -37.9), (2.75, -34.3), (5.5, -28.15))], AD, every=1.3); lines_on(B, [(sg*5.5, -28.15), (sg*.8, -28.15)], AD, every=1.4); raft_wall(B, wall_at(B, 10.6, AF, 1, .22, sg) @ T(0, 0, .02), 1.3, 2.4)
        pomdir(B, sg*3.9, AD, -29.6, pi-sg*.6); signal12(B, sg*3.1, AD, -32.0, sg*1.7, 1.3); ready_box(B, sg*2.2, AD, -29.2, .85, .8, .42, 0); mushroom(B, sg*2.5, AD, -33.2, .24, .7)
        oer_tub(B, sg, 6.4, -38.1, on(6.4, -38.1), r=1.2); oer_tub(B, sg, 8.7, -42.3, on(8.7, -42.3), r=1.25)
        for x, z, a in ((8.6, -36.6, sg*.6), (3.7, -36.4, sg*.3), (7.4, -28.9, 0)): ready_box(B, sg*x, on(x, z), z, 1.0, .85, .48, a)
        for x, z in ((4.0, -39.6), (9.9, -30.2), (4.8, -33.6)): mushroom(B, sg*x, on(x, z), z, .28, .8)
        lines_on(B, [(sg*(FE(z)-.14), z) for z in (-42.6, -39, -35, -32.2, -31.2)], lambda x, z: fc(x, z)-.01, every=1.5)
    # her after director in its armoured hood on a round trunk, her look-outs' bandstand before it
    z = -35.9; B.lathe([(1.7, AD), (1.7, 14.5), (1.58, 14.6), (1.58, 14.75), (0, 14.75)], 0, 0, z, 'y', 48, 'grey'); B.lathe([(1.8, AD), (1.8, AD+.2), (1.7, AD+.22)], 0, 0, z, 'y', 44, 'dark'); dct(B, 14.95, z, -1, False)
    B.lathe([(.9, AD), (.9, 15.3), (1.25, 15.7), (1.25, 15.8), (0, 15.8)], 0, 0, -32.4, 'y', 32, 'grey'); lines_on(B, [(1.2*math.cos(a), -32.4+1.2*math.sin(a)) for a in [2*pi*i/16 for i in range(17)]], 15.8, h=.95, every=.8); B.rungs(0, AD+.3, 15.6, -31.5, 'z+', .4, .33, .13); signal12(B, 0, 15.8, -32.4, pi, 1.3)


MM = -30.0
def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; r = table([(AD, .28), (20, .25), (29, .17), (36.4, .06)]); pole(M_, (0, AD-.05, MM), (0, 36.4, MM), r); M_.lathe([(.6, 0), (.6, .1), (.34, .2), (0, .2)], 0, AD, MM, 'y', 24, 'grey'); ladder(M_, lambda v: (0, MM), AD+.6, 33, .28, 1)
    for q in (1, -1): M_.tube([(q*2.4, AD, -28.6), (q*.2, 20.6, MM+.1)], .1, 12, 'grey'); M_.lathe([(.26, 0), (.26, .08), (.16, .14), (0, .14)], q*2.4, AD, -28.6, 'y', 16, 'grey')
    yard_on(M_, 27.0, MM-.3, 3.0, .065); yard_on(M_, 33.2, MM-.16, 1.4, .045); v = 19.2; M_.beam((0, v, MM), (0, v, MM-1.3), .1, .1, 'grey'); M_.beam((0, v-1.0, MM), (0, v, MM-1.2), .06, .06, 'grey'); M_.lathe([(.18, 0), (.18, .4), (.28, .46), (.28, .8), (.2, .95), (0, 1.0)], 0, v, MM-1.2, 'y', 16, 'dark')
    for w in (35.8, 36.3): M_.rod((-.9, w, MM), (.9, w, MM), .022, 5, 'dark'); [M_.rod((e, w, MM-.45), (e, w, MM+.45), .016, 4, 'dark') for e in (-.85, -.3, .3, .85)]
    M_.lathe([(.09, 0), (.13, .08), (0, .18)], 0, 36.4, MM, 'y', 12, 'dark')


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q); y = qd
    for sg in (1, -1):
        for x, z, r, h in ((10.6, -47.6, .32, .85), (7.4, -50.6, .3, .85), (9.4, -55.0, .32, .85), (7.2, -57.8, .3, .8), (8.8, -62.6, .3, .8), (5.4, -68.0, .3, .8), (7.2, -70.6, .3, .8), (4.6, -76.4, .28, .8), (3.8, -80.0, .28, .7), (2.2, -91.0, .24, .7)): mushroom(Q, sg*x, y(x, z), z, r, h)
        for x, z, a in ((9.6, -51.4, sg*.2), (7.6, -65.0, 0), (5.6, -73.8, 0), (2.6, -85.8, 0)): ready_box(Q, sg*x, y(x, z), z, 1.1, .85, .5, a)
        for x, z in ((6.8, -53.4), (3.0, -72.6), (2.8, -79.0)): hatch(Q, sg*x, y(x, z), z, 1.0, 1.4)
        oer_tub(Q, sg, 3.3, -83.4, y(3.3, -83.4), r=1.2, h=.95); [bitts_(Q, sg*(ME(z)-1.2), y(ME(z)-1.2, z), z, -sg*a, .95) for z, a in ((-58, .1), (-86, .3))]; hosereel(Q, sg*8.0, y(8, -60), -59.6, sg*pi/2, .34, .5); cable_drum(Q, sg*5.6, y(5.6, -78), -71.8+2.0, sg*.3, .5, .8) if False else None
        x, z = sg*(ME(-78)-.7), -78.0; v = y(x, z); Q.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); Q.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.9, v+3.3, z), (x+sg*1.4, v+3.2, z)], .085, 9, 'grey')
        lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz_(-95.2, -44.4, 34)], lambda x, z: qd(x, z)-.01, every=1.8); lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz_(-43.4, 1.0, 26) if ME(z) > FE(z)+.6], lambda x, z: qd(x, z)-.01, every=1.8)
        lines_on(Q, [(sg*(ME(z)-.14), z) for z in zz_(33.6, 57.0, 14)], lambda x, z: qd(x, z)-.01, every=1.8); [fairlead_(Q, sg*(ME(z)-.24), qd(ME(z), z), z, -sg*math.atan2(ME(z+.5)-ME(z-.5), 1)) for z in (-52, -70, -90)]
    Q.lathe([(1.25, -.01), (1.25, .02), (0, .02)], 0, y(0, -88.4)+.004, -88.4, 'y', 32, 'deck'); shield(Q, [(1.3*math.cos(t), -88.4+1.3*math.sin(t)) for t in zz_(pi*.85, pi*2.15, 18)], y(0, -88.4)-.03, y(0, -88.4)+.95, every=1.0)
    capstan(Q, 0, -75.6, .8); hatch(Q, 0, y(0, -70.0), -70.4, 1.3, 1.6); hatch(Q, 0, y(0, -81.0), -80.6, 1.2, 1.5)
    a, b = -95.6, y(0, -95.6); Q.tube([(0, b, a), (0, b+6.8, a-.3)], .06, 8, 'grey'); [Q.rod((q*.45, b, a+1.4), (0, b+3.0, a-.12), .028, 5, 'grey') for q in (1, -1)]; Q.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+6.8, a-.3, 'y', 12, 'grey')


# ---- the admiral's walk, round her stern -----------------------------------------------------------------------------------------------------------------------------
def sternwalk(out):
    W = P('Stern_Walk'); out.append(W); W.crease = 30; y0, y1 = 2.35, 4.5; inn = lambda z, v=y0: L.half(z, v)
    zs = [-90.4, -91.6, -92.8, -94.0, -95.0, -95.8, -96.4]; I = [(max(.05, inn(z)-.08), z) for z in zs]+[(0, -96.9)]
    O_ = [(inn(-90.4)+.12, -90.4), (inn(-91.6)+.95, -91.4), (inn(-92.8)+1.2, -93.0), (inn(-94)+1.35, -94.6), (inn(-95)+1.35, -96.0), (1.9, -97.4), (1.0, -98.0), (0, -98.2)]
    O_ = [(max(0, x), z) for x, z in smooth(O_, 4)]; O_[-1] = (0, -98.2)
    for sg in (1, -1):
        o = [(sg*x, z) for x, z in I[::-1]]+[(sg*x, z) for x, z in O_]
        for v, th, m in ((y0, .1, 'wood'), (y1, .07, 'grey')): deck_plate(W, o[::sg], v, th, m)
        W.push(T(sg*(inn(-93.4)+.0), y0+.05, -93.4) @ RY(sg*(pi/2+.6))); W.door(0, 0, 0, 'z+', .72, 1.55); W.pop()
        for x, z in O_[6:20:4]: W.rod((sg*x, y0-.1, z), (sg*max(.1, L.half(min(-90, z+1.0), 1.0)-.05), 1.0, max(-95.4, z+1.0)), .06, 8, 'grey')
    pts = [(-x, z) for x, z in O_[:-1]]+O_[::-1]; W.tube([(x, y0+1.0, z) for x, z in pts], .04, 6, 'grey'); W.tube([(x, y0+.1, z) for x, z in pts], .03, 6, 'grey'); W.tube([(x, y1-.02, z) for x, z in pts], .045, 6, 'grey')
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.34)); at = lambda t, y: (lerp(ax, bx, t), y, lerp(az, bz, t))
        for k in range(n): W.rod(at(k/n, y0+.1), at((k+1)/n, y0+1.0), .013, 4, 'rail'); W.rod(at((k+1)/n, y0+.1), at(k/n, y0+1.0), .013, 4, 'rail')
        W.rod(at(0, y0), at(0, y1), .03, 7, 'grey')


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f = FM-1.55
    for q in (1, -1):
        for a, b in ((3.9, 2.8), (2.4, 1.4)): span((q*a, 35.45, f+.2), (q*b, 27.05, MM-.3), 1.1)
        span((q*2.4, 39.65, f-.2), (q*1.2, 33.25, MM-.16), 1.2)
        for t in (.42, .56, .7, .84): w.rod((q*4.2*t, 35.3, f+.2), (q*(3.4+1.5*(t-.42)), HP+1.0, 9.8), .008, 3, 'rail')
        w.rod((q*.2, 38.6, f), (q*2.9, ST+.05, 12.0), .014, 4, 'rail'); w.rod((q*.45, ST-1.0, FM), (q*7.6, HP+.05, 10.4), .016, 4, 'rail'); w.rod((q*.2, 26.4, MM), (q*11.6, on(11, -30.4)+.05, -30.6), .016, 4, 'rail'); w.rod((q*.2, 26.4, MM), (q*4.9, AD+.05, -28.5), .014, 4, 'rail')
        for e in (-1, 1): w.rod((q*1.9, FTOP-.8, 4.0+e*2.4), (q*8.4, (BK if e < 0 else PF)+.05, 4.0+e*(4.9 if e < 0 else 3.6)), .012, 3, 'rail')
    span((0, 43.6, f), (0, 35.9, MM), 1.4); span((0, 34.8, MM), (0, qd(0, -92)+3.0, -92.6), 1.2); w.rod((0, qd(0, -92.6), -92.6), (0, qd(0, -92.6)+3.1, -92.6), .04, 6, 'grey'); span((.3, 43.0, f), (.4, fc(0, 92)+4.6, 93.6), 1.5)
