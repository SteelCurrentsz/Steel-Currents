"""HMS Iron Duke, as she was at the end of the Great War: ten 13.5-inch in five twins on her centreline, twelve 6-inch, ten of
them in ports under her forecastle deck and two on it, two 3-inch high-angle guns, four submerged tubes.
Measured off her own yard's plans of her as fitted (a quarter of an inch to the foot: the profile, the upper, forecastle and
shelter decks with every platform of her bridges, thirteen sections), drawn in 1914 and corrected in red to 1921: what is in
black and in red is here, the aeroplane platforms on her turrets, put on them later in green, are not. From photographs: her
foretop, the faces of her turrets, the fittings of her walls. Her torpedo nets, landed in 1916, are left off.
`a` is always feet abaft her fore perpendicular, `h` feet over her keel, `w` feet off her middle."""
from common import *
from hullform import FT
import ironduke_lines as ln
from ironduke_lines import L, STATIONS, STERN, DR, MD as MH, STEP, SKEG, f as FR
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, launch
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
from royalnavy import *
import random
import royalnavy as rn
import bismarck as bk
from bismarck import fit, footband, knees, shield
from kgv import starfish, ladder, raft_wall, both, X_

K_ = Deck(L, .02); MD, ME = K_.MD, K_.ME
Z = lambda a: (308.3-a)*FT
A_ = lambda z: 308.3-z/FT
Y = lambda h: (h-DR)*FT
q_ = lambda pts: [(w*FT, Z(a)) for w, a in pts]                                             # (w, a) in feet, aft to forward: a port side outline

# ---- the edges of her decks: her forecastle's, her quarterdeck's; how high they lie --------------------------------------------------
_F = table([(6.5, .15), (7, .9), (8.2, 2.0), (10, 3.2), (13, 5.4), (17, 8), (23.5, 11.2), (30, 13.6), (40, 16.7), (50, 19.4), (57, 21.2), (66, 21.8), (75, 22.1), (100, 22.8), (123, 23.3), (131, 23.8), (135, 24.9), (139, 26.9), (144, 28.8), (149, 29.7), (156, 30.1), (161, 30.5), (165, 31.8), (169, 33.8), (173, 35.5), (177, 36.6), (182, 37.2), (195, 38.2), (215, 39.6), (235, 40.8), (249, 41.5), (251, 41.2), (254, 39.2), (258, 37.2), (262, 36.7), (279, 35.8), (280.6, 35.3), (282, 34.6), *[(a, 34.6-.5644*(a-282)) for a in (286, 292, 300, 308, 316, 322)], (327, 9.2), (331.5, 4.5), (332.3, 0)])
_Q = table([(486.3, 38.9), (488.5, 38.0), (491, 36.2), (494, 34.0), (497, 32.5), (500, 31.7), (504, 31.3), (512, 31.0), (536, 30.2), (541, 29.2), (550, 26.7), (560, 24.1), (570, 21.4), (580, 18.3), (590, 14.9), (598, 11.6), (604, 8.4), (608, 5.5), (610.5, 2.8), (611.6, .8), (612, .0)])
FE = lambda z: _F(A_(z))*FT
QE = lambda z: _Q(A_(z))*FT
_fh = table([(6.5, 55.0), (20, 54.2), (60, 53.2), (100, 52.5), (150, 52.0), (260, 52.0), (333, 52.2)])
FH = lambda z: Y(_fh(A_(z)))
def fc(x, z): w = max(FE(z), .3); return FH(z)+.021*w*max(0, 1-(x/w)**2)                  # her forecastle deck
def qd(x, z): return MD(x, z)                                                            # her upper deck, and her quarterdeck, which is the same one
def on(x, z): return fc(x, z) if A_(z) < 332 and abs(x) <= FE(z)+.02 else qd(x, z)
bk.on = on
SD, CD, S1, S2, S3, S4 = Y(59.4), Y(68.9), Y(77.0), Y(85.4), Y(94.6), Y(102.4)              # shelter deck, conning tower platform, sea cabin, chart house, compass, primary control
AD, AH = Y(52.4), Y(65.4)                                                                # her after house's two decks

# ---- her mountings ------------------------------------------------------------------------------------------------------------------
KINDS = rn.KINDS
TT = [('A', 150.8, 55.1, 0), ('B', 194.6, 64.5, 0), ('Q', 357.7, 48.4, pi), ('X', 459.5, 57.0, pi), ('Y', 503.5, 47.8, pi)]
CS = [(37.4, 247.6), (36.0, 220.8), (34.2, 194.6), (29.9, 170.4), (24.8, 144.6)]              # her battery, from aft: the pedestals
PORTS = [(a+7.0, a-7.0) for _, a in CS]
SEATS = [('bl135', f'Turret_{n}', 0, Y(h), Z(a), r) for n, a, h, r in TT]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, a) in enumerate(CS): SEATS.append(('bl6c', f'Case_{s}{5-i}', sg*w*FT, qd(w*FT, Z(a))+.02, Z(a), sg*(pi/2 if i < 4 else 1.25)))
    SEATS.append(('bl6c', f'Case_{s}6', sg*36.6*FT, FH(Z(256.6))+.05, Z(256.6), sg*pi/2)); SEATS.append(('ha3', f'HA_{s}', sg*9*FT, AH+.06, Z(415.7), sg*pi/2))
SEATS.sort(key=lambda s: s[1])
SHEET = {'main': ['bl135'], 'sec': ['bl6c'], 'names': ['A', 'B', 'Q', 'X', 'Y'], 'on': {}, 'aa': [
    ('ha3', 'QF 3" 20 cwt', 76, 3.0, 5000, 'aa', (-.087, 1.40), ['Her two 3-inch high-angle guns, side by side on her after superstructure.'], 'dp')]}
VIEWS = {'plan': ((-900, 14, 0), (0, 13, 0), 12.4), 'bow': ((78, 32, 150), (0, 8, 24), 32), 'quarter': ((-80, 36, -152), (0, 8, -26), 32), 'port': ((250, 18, 0), (0, 14, 0), 45), 'stbd': ((-250, 18, 0), (0, 14, 0), 45), 'top': ((0, 420, 0), (0, 0, .01), 27),
         'bridge': ((30, 30, 60), (0, 16, 24), 40), 'bridgeb': ((-34, 34, -14), (0, 17, 20), 40), 'nav': ((16, 27, 48), (0, 20, 24), 36), 'mid': ((40, 26, -12), (0, 9, 2), 44), 'after': ((34, 26, -66), (0, 9, -36), 40), 'fore': ((26, 20, 90), (0, 6, 62), 44),
         'stern': ((22, 12, -122), (0, 4, -86), 40), 'under': ((34, -10, -112), (0, -4, -72), 34), 'case': ((38, 12, 62), (9, 6, 34), 36), 'nose': ((20, 9, 118), (0, 3, 82), 40), 'tops': ((22, 42, 44), (0, 34, 18), 34)}
# her thirty-six-inch searchlights are the game's own (shared/lampSeats.js), set on these
LAMPS = [(16.0*FT, S1, Z(266.0), 1), (13.0*FT, Y(78.4), Z(332.0), 1), (13.6*FT, Y(78.4), Z(326.0), 1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood'); H.crease = 40; trim(H, Y(MH), Z(STEP)); out.append(H)
    underwater(out); quarter(out); forward(out); sides(out); battery(out); forecastle(out); barbettes(out); shelter(out); conning(out); bridges(out); foremast(out); funnels(out); lamps_(out); boats(out); waist(out); after(out); mainmast(out); sternwalk(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl135': 28, 'bl6c': 30, 'ha3': 32})


def trim(p, y, z):
    """Take off a hull what stands above y abaft z."""
    F, M, V = [], [], p.V; new = {}
    def at(i, j):
        k = (min(i, j), max(i, j))
        if k not in new: a, b = V[k[0]], V[k[1]]; t = (y-a[1])/(b[1]-a[1]); V.append(tuple(a[n]+(b[n]-a[n])*t for n in range(3))); new[k] = len(V)-1
        return new[k]
    for f, m in zip(p.F, p.M):
        if max(V[i][2] for i in f) > z+1e-4 or max(V[i][1] for i in f) <= y+1e-6: F.append(f); M.append(m); continue
        r = []
        for i, j in zip(f, f[1:]+f[:1]):
            u, w = V[i][1] <= y, V[j][1] <= y
            if u: r.append(i)
            if u != w: r.append(at(i, j))
        if len(r) > 2: F.append(tuple(r)); M.append(m)
    p.F[:], p.M[:] = F, M


def strips(p, zz, edge, h, mat, n=10, down=False):
    """A cambered deck laid between two edges: edge(z) its half-breadth, h(x, z) its height."""
    V = [(edge(z)*(2*j/n-1), 0, z) for z in zz for j in range(n+1)]; V = [(x, h(x, z), z) for x, _, z in V]; m = n+1
    F = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(len(zz)-1) for j in range(n)]; p.add(V, F if down else [f[::-1] for f in F], mat if isinstance(mat, str) else 'wood')


# ---- below her waterline ------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); sk = SKEG; m = len(sk)
    K_.screws(K, [(13.2, FR(481), 7.4, 17.3, FR(541.4), 10.0, ((FR(539.0), 4.6, 15.6),), 17.0), (5.4, FR(513), 9.0, 7.0, FR(566.6), 9.4, ((FR(562.4), 1.4, 8.6),), 14.0)])
    # her deadwood: a thin blade down to her keel's line, cut up abaft it
    P_ = [(Z(a), Y(h)) for a, h in sk]; T_ = [(Z(a), Y(h)) for a, h in ((571, 15.6), (562, 15.0), (551, 13.4), (539, 11.6), (522, 8.6), (503.5, 4.4), (486, 1.4))]; o = P_+T_
    for q in (1, -1): K.add([(q*(.02 if j < m else .34), y, z) for j, (z, y) in enumerate(o)], [tuple(range(len(o)))[::1 if q < 0 else -1]], 'hull')
    K.tube([(0, y, z) for z, y in P_], .06, 8, 'hull')
    for q in (1, -1): rudder(K, [(Y(1.4), Z(577.0)), (Y(4.6), Z(574.6)), (Y(15.2), Z(574.2))], [(Y(1.4), Z(586.6)), (Y(5), Z(590.4)), (Y(15.2), Z(590.8))], .62, x=q*5.8*FT); K.lathe([(.36, Y(15.0)), (.36, Y(18.4))], q*5.8*FT, 0, Z(581), 'y', 20, 'hull')
    bilge_keel(K, L, Z(420), Z(190), y=lambda z: Y(4.6)+.0011*abs(z)**1.55, d=.75)


# ---- her quarterdeck's side, let in on her main deck abaft X turret -------------------------------------------------------------------
QZ = [Z(a) for a in (STEP, 488.5, 491, 494, 497, 500, 504, 512, 520, 528, 536, 541, 545, 550, 555, 560, 565, 570, 575, 580, 585, 590, 594, 598, 601, 604, 606, 608, 609.5, 610.7, 611.6, 612)]
QH = lambda z: K_.L.sheer(z)
def quarter(out):
    S = P('Quarterdeck_Side'); out.append(S); S.crease = 40; y0 = Y(MH)
    strips(S, QZ[::-1], QE, qd, 'wood')
    hh = [Y(MH)-.02, lerp(Y(MH), Y(44.2), .33), lerp(Y(MH), Y(44.2), .66), None]
    for sg in (1, -1):
        V = [(sg*min(QE(z), QE(z)), (h if h is not None else QH(z)), z) for z in QZ for h in hh]; m = 4
        F = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(len(QZ)-1) for j in range(m-1)]; S.add(V, F if sg < 0 else [f[::-1] for f in F], 'grey')
        S.tube([(sg*(QE(z)+.012), QH(z)+.012, z) for z in QZ], .05, 6, 'grey'); S.tube([(sg*(QE(z)-.3), qd(QE(z)-.3, z)+.045, z) for z in QZ[1:-5]], 1, mat='grey', sq=(.06, .09))
        # the shelf of her main deck, bare along her side where the quarterdeck is narrower
        zz = [Z(a) for a in (STEP, 488.5, 491, 494, 497, 500, 504, 512, 520, 528, 534, 539)]; e = lambda z: max(L.half(z, y0), QE(z)+.02)
        S.add([v for z in zz for v in ((sg*(QE(z)-.1), y0-.004, z), (sg*e(z), y0-.004, z))], [(2*i, 2*i+1, 2*i+3, 2*i+2)[::sg] for i in range(len(zz)-1)], 'deck'); S.tube([(sg*(e(z)+.01), y0, z) for z in zz], .05, 6, 'grey')
        zs = [Z(a) for a in (540, 548, 556, 564, 572, 580, 588, 596, 602, 606, 609, 611, 612.6, 613.4)]; S.tube([(sg*(max(L.half(z, y0), QE(z) if A_(z) < 611 else 0)+.01), y0, z) for z in zs], .04, 6, 'grey')
        rng = random.Random(3)
        for a in (506, 511.5, 519, 526, 531.5, 543, 549, 554.6, 562, 567, 573.4, 579, 584.6, 590.4): z = Z(a); W = math.atan2(QE(z-.3)-QE(z+.3), .6); scuttle_lid(S, sg*QE(z), Y(41.4), z, sg*(pi/2-W), .2)
        for a in (522.6, 558.4): z = Z(a); S.push(T(sg*QE(z), Y(MH)+.1, z) @ RY(sg*(pi/2-math.atan2(QE(z-.3)-QE(z+.3), .6)))); S.door(0, 0, 0, 'z+', .74, 1.6); S.pop()
    # the close of the step itself: her side turned in to meet the quarterdeck
    z = Z(STEP); n = 8
    for sg in (1, -1): S.add([(sg*x, y, z) for x, y in ((QE(z)-.3, y0-.05), (ME(z), y0-.05), (ME(z), QH(z)), (QE(z)-.3, QH(z)))], [(0, 1, 2, 3)[::-sg]], 'grey')


# ---- the side of her forecastle, over her upper deck; the ports of her battery in it ---------------------------------------------------------
def fwall(F, z0, z1, lo, hi, sg, n=None):
    """A length of her forecastle's side between two heights (functions of z)."""
    n = n or max(1, int(abs(z1-z0)/.9)); zz = [lerp(z0, z1, i/n) for i in range(n+1)]; V = []
    for z in zz:
        b = min(FE(z), ME(z)) if z > Z(92) else FE(z); u, v, y0, y1 = lo(z), hi(z), K_.L.sheer(z)-.03, FH(z)
        for y in (u, v): V.append((sg*lerp(b, FE(z), max(0, min(1, (y-y0)/(y1-y0)))), y, z))
    F_ = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; F.add(V, F_ if sg > 0 else [f[::-1] for f in F_], 'grey')


def forward(out):
    F = P('Forecastle_Side'); out.append(F); F.crease = 38; lo = lambda z: K_.L.sheer(z)-.03; hi = FH; s0, s1 = lambda z: Y(45.7), lambda z: Y(50.7); far = [6.5, 7, 7.6, 8.4, 9.4, 11, 13, 17, 23.5, 30, 40, 50, 57, 66, 75, 85, 92, 100, 111, 123, 131, 135]
    dz = [Z(a) for a in (6.5, 7, 8.2, 10, 13, 17, 23.5, 30, 40, 50, 57, 66, 75, 87, 100, 112, 123, 131, 135, 139, 144, 149, 156, 161, 165, 169, 173, 177, 182, 189, 195, 205, 215, 225, 235, 242, 249, 251, 254, 258, 262, 271, 280, 283, 290, 298, 306, 314, 321, 327, 331.5, 332.3)]
    strips(F, [z for z in dz if z >= Z(17)][::-1], FE, fc, 'deck'); strips(F, [z for z in dz if z <= Z(17)][::-1], FE, fc, 'wood')
    for sg in (1, -1):
        for a, b in zip(far, far[1:]): fwall(F, Z(b), Z(a), lo, hi, sg, 1 if b < 24 else None)
        marks = [(b, a) for a, b in PORTS[::-1]]; e = 135                                         # (fore end, after end) of each port, from forward
        for a, b in marks:
            if a > e: fwall(F, Z(a), Z(e), lo, hi, sg)
            fwall(F, Z(b), Z(a), lo, s0, sg); fwall(F, Z(b), Z(a), s1, hi, sg); e = b
        fwall(F, Z(262), Z(e), lo, hi, sg); fwall(F, Z(281), Z(262), lo, hi, sg); fwall(F, Z(327), Z(281), lo, hi, sg, 40); fwall(F, Z(332.3), Z(327), lo, hi, sg, 8)
        zz = [Z(a) for a in [*far[:-1], *[lerp(135, 332.2, i/150) for i in range(151)]]]; F.tube([(sg*(FE(z)+.012), FH(z)+.01, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(FE(z)-.3), fc(FE(z)-.3, z)+.045, z) for z in zz[6:140]], 1, mat='grey', sq=(.06, .09))
        F.tube([(sg*(ME(z)+.015), K_.L.sheer(z)+.012, z) for z in [Z(lerp(8, STEP-.2, i/170)) for i in range(171)]], .05, 6, 'grey')
        # the frames of her ports: thick sills over and under, the cheeks, the lids let down on the sill below
        for a, b in marks:
            zz = [Z(lerp(b, a, i/8)) for i in range(9)]
            for y, t in ((Y(45.7)-.09, .2), (Y(50.7)+.09, .2)): F.tube([(sg*(FE(z)+.03), y, z) for z in zz], 1, mat='grey', sq=(.2, t))
            for z, s in ((Z(a), -1), (Z(b), 1)): x = FE(z); F.beam((sg*x, Y(45.6), z), (sg*x, Y(50.8), z), .16, .16, 'grey'); F.add([(sg*(x+.0), Y(45.5), z), (sg*(x+.0), Y(50.9), z), (sg*(x-1.6), Y(50.9), z+s*.5), (sg*(x-1.6), Y(45.5), z+s*.5)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
            for t in (.09, .91):                                             # the lids' end leaves, hinged at the upper sill, folded up under it clear of the gun
                z = Z(lerp(b, a, t)); x = FE(z); F.push(T(sg*(x-.32), Y(50.45), z) @ RY(sg*pi/2) @ RX(1.42)); F.box(.68, .05, 1.0, 0, 0, -.1, .015, 'grey'); [F.beam((e, .05, -.56), (e, .05, .36), .05, .05, 'grey') for e in (-.22, .22)]; F.pop()
        # scuttles, the doors in the slanting screens abaft
        for a in (15, 29.4, 46, 54, 62, 70.6, 79.6, 88, 97, 106, 115, 123.6, 131): z = Z(a); W = math.atan2(FE(z-.3)-FE(z+.3), .6); scuttle_lid(F, sg*FE(z), FH(z)-.86, z, sg*(pi/2-W), .2)
        o = [(FE(Z(a)), Z(a)) for a in (326, 283)]; fit(F, o, lambda x, z: qd(x, z), Y(51.5), [(0, .06, 'd'), (0, .15, 's'), (0, .23, 'g'), (0, .32, 's'), (0, .42, 'd'), (0, .5, 's'), (0, .58, 'G'), (0, .68, 's'), (0, .77, 'd'), (0, .86, 's'), (0, .94, 's')], sg=(sg,))
        o = [(FE(Z(a)), Z(a)) for a in (280, 263)]; fit(F, o, lambda x, z: qd(x, z), Y(51.5), [(0, .2, 's'), (0, .45, 's'), (0, .7, 's')], sg=(sg,))


def battery(out):
    """What is seen through the ports: her upper deck runs on behind them, a bulkhead, the men's screens between gun and gun."""
    B = P('Battery'); out.append(B)
    for sg in (1, -1):
        zz = [Z(lerp(262, 134, i/40)) for i in range(41)]; pts = [(sg*max(.5, FE(z)-3.9), z) for z in zz]; B.wall(pts if sg > 0 else pts[::-1], lambda x, z: qd(x, z)-.05, lambda x, z: fc(x, z)-.04, .05)
        for a in (260, 234.2, 207.7, 182.5, 157.5, 136): z = Z(a); w = FE(z)-.06; B.slab(*sorted((sg*(w-3.9), sg*w)), qd(w, z)-.05, FH(z), z-.03, z+.03, 'grey')
        for w, a in CS: B.lathe([(.8, -.02), (.8, .02), (0, .02)], sg*w*FT, qd(w*FT, Z(a)), Z(a), 'y', 36, 'grey'); ready_box(B, sg*(FE(Z(a))-3.5), qd(8, Z(a)), Z(a-2.6), 1.3, .9, .5, sg*pi/2)


# ---- on her side ------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(Y(1), Y(45), i/34) for i in range(35)]], .1, 8, 'hull'); F.tube([(0, y, Z(6.5)+.0) for y in [lerp(Y(44.9), Y(55), i/6) for i in range(7)]], .1, 8, 'grey')
    SH = K_.L.sheer
    for sg in (1, -1):
        for a0, a1, n, h in ((16, 130, 17, 40.6), (138, 300, 21, 40.6), (306, 480, 22, 40.6), (492, 600, 13, 32.8)): [side_port(F, L, sg, Z(a), Y(h), .17) for a in [lerp(a0, a1, i/(n-1)) for i in range(n)]]
        # her belt: its lips, its butts, its ends
        for h, a0, a1 in ((37.0, 28, 590), (24.4, 60, 560)): F.tube([(sg*(L.half(Z(a), Y(h))+.02), Y(h), Z(a)) for a in [lerp(a0, a1, i/150) for i in range(151)]], 1, mat='grey', sq=(.07, .07))
        for a in range(72, 548, 16): F.tube([(sg*(L.half(Z(a), Y(h))+.004), Y(h), Z(a)) for h in (30, 33.5, 37)], .018, 4, 'grey')
        for a in (52, 150, 262, 372, 472, 566):                                                     # rungs up her side
            v = Y(30.5); z = Z(a); top_ = SH(z) if a < 486 else Y(MH)
            while v < top_-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for a in range(90, 480, 34): z = Z(a); F.tube([(sg*(L.half(z, Y(42.4))-.05), Y(42.4), z), (sg*(L.half(z, Y(42))+.1), Y(42), z), (sg*(L.half(z, Y(35))+.1), Y(35), z)], .05, 6, 'grey')
        for a in (296, 420): z = Z(a); F.beam((sg*(L.half(z, Y(42))+.1), Y(43), z), (sg*(L.half(z, Y(31))+.12), Y(31), z), .26, .5, 'grey')
        # her torpedo tubes' sluice doors
        for a in (118, 543): z, y = Z(a), Y(16.2); W = math.atan2(L.half(z-.6, y)-L.half(z+.6, y), 1.2); F.push(T(sg*(L.half(z, y)+.02), y, z) @ RY(sg*(pi/2-W))); F.lathe([(.46, -.2), (.46, .05), (.38, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.42, .03, 0, 0, .06, 'z', 24, 5, 'hull'); F.pop()
        # her accommodation ladders, abreast Y turret
        z0, z1 = Z(508), Z(530); v = Y(MH)+.0; F.stairs((sg*(L.half(z1, Y(30))+.7), Y(30.6), z1), (sg*(QE(z0)+.75), QH(z0)-.05, z0), .75); o = side([(QE(z0)-.02, z0-.2), (QE(z0)+1.25, z0-.2), (QE(z0)+1.25, z0+1.3), (QE(z0)-.02, z0+1.3)], sg); deck_plate(F, o, QH(z0), .07); lines_on(F, [(sg*(QE(z0)+1.2), z0+.0), (sg*(QE(z0)+1.2), z0+1.25)], QH(z0), every=1.0)
        F.tube([(sg*(L.half(Z(a), Y(40))+.24), Y(40), Z(a)) for a in [lerp(290, 344, i/8) for i in range(9)]], .13, 10, 'wood'); [F.cube(.4, .12, .14, sg*(L.half(Z(a), Y(40))+.1), Y(39.4), Z(a), 'grey') for a in (296, 317, 338)]          # her boat boom
        # her stockless anchors: two to starboard, one to port, hove up under her forecastle deck
        for a in ((24.0,) if sg > 0 else (22.0, 36.0)):
            z, y = Z(a), Y(49.4); b_ = lambda zz, yy: lerp(min(FE(zz), ME(zz)), FE(zz), max(0, min(1, (yy-SH(zz))/(FH(zz)-SH(zz))))); x = b_(z, y); W = math.atan2(b_(z-.6, y)-b_(z+.6, y), 1.2); B = math.atan2(b_(z, y+.6)-b_(z, y-.9), 1.5)
            with F.at(T(sg*(x+.08), y, z) @ RY(sg*(pi/2-W)) @ RX(B)):
                F.lathe([(.72, -.24), (.88, -.1), (.88, .05), (.7, .15), (.6, .02), (.6, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.6, 0), (0, 0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .12), (0, -1.65, .2), .3, .28, 'dark'); F.box(1.8, .42, .36, 0, -1.72, .22, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.66), (.42, -1.66), (.37, -.8), (.24, -.45), (.09, -.8)], .3, q*.7, mat='dark')


# ---- her forecastle deck ----------------------------------------------------------------------------------------------------------------
def bitts_(F, x, y, z, yaw=0.0, k=1.0):
    with F.at(T(x, y, z) @ RY(yaw)): F.box(.62*k, .07, 1.9*k, 0, .035, 0, .02, 'grey'); [F.lathe([(.27*k, .05), (.27*k, .12), (.21*k, .17), (.2*k, .74), (.28*k, .8), (.28*k, .88), (0, .92)], 0, 0, e*.55*k, 'y', 18, 'grey') for e in (1, -1)]


def forecastle(out):
    F = P('Forecastle'); out.append(F); y = lambda w, a: fc(w*FT, Z(a))
    # three cables, from the hawse pipes over their ribbed plates to the cable holders and down
    for w0, a0, w1, a1, dw, da in ((7.2, 26, 6.6, 86, 8.4, 79.5), (-7.4, 26, -5.4, 86, -2.4, 79.5), (-11.2, 40, -11.2, 92, -8.9, 79.5)):
        at = lambda t: (lerp(w0, w1, t)*FT, Z(lerp(a0, a1, t))); n = 46; zp = lambda t: (at(t)[0], fc(*at(t))+.14, at(t)[1]); F.cable([zp(i/n) for i in range(n+1)], .1)
        F.lathe([(.95, -.02), (1.0, .08), (.8, .2), (.56, .2), (.5, .02), (0, .02)], *(w0*FT, y(w0, a0-2), Z(a0-2)), 'y', 28, 'grey')
        x, z = w1*FT, Z(a1+.2); v = fc(x, z); F.lathe([(r, h) for r, h in ((1.0, -.03), (1.0, .08), (.8, .14), (.6, .3), (.46, .42), (.42, .78), (.5, 1.0), (.7, 1.1), (.7, 1.22), (.5, 1.34), (0, 1.36))], x, v, z, 'y', 32, 'grey')
        F.lathe([(.62, 0), (.62, .3), (.5, .42), (.34, .42), (.34, .04), (0, .04)], dw*FT, y(dw, da), Z(da), 'y', 26, 'grey'); s = 1 if dw*FT > x else -1; F.cable([(lerp(x+s*.5, dw*FT-s*.3, i/8), v+.45-.05*i, lerp(z+.3, Z(da)-.2, i/8)) for i in range(9)], .1)
        a = [at(t) for t in (0, .33, .66, .97)]; F.add([(p[0]+.5, fc(*p)+.02, p[1]) for p in a]+[(p[0]-.5, fc(*p)+.02, p[1]) for p in a[::-1]], [tuple(range(8))[::-1]], 'deck')
        for t in (.25, .5): p = at(t); F.box(.5, .32, .95, p[0], fc(*p)+.17, p[1], .04, 'grey')
    v = y(0, 69.4); F.lathe([(1.0, -.03), (1.0, .08), (.7, .16), (.46, .36), (.42, .8), (.5, 1.06), (.86, 1.16), (.86, 1.4), (.6, 1.5), (0, 1.52)], 0, v, Z(69.4), 'y', 34, 'grey')
    [F.lathe([(.18, 0), (.18, .1), (.12, .16), (.11, .5), (.17, .56), (0, .6)], e*2.6*FT, y(3, a), Z(a), 'y', 14, 'grey') for e in (1, -1) for a in (66, 73)]
    hatch(F, 0, y(0, 57), Z(57), 1.3, 1.5); hatch(F, 0, y(0, 93.6), Z(93.6), .95, 1.3); hatch(F, 0, y(0, 113), Z(113), .8, 1.0); hatch(F, 0, y(0, 126), Z(126), 1.0, 1.2); hatch(F, 0, y(0, 176.6), Z(176.6), 1.1, 1.3)
    bitts_(F, 0, y(0, 50.4), Z(50.4), 0, 1.0)
    for sg in (1, -1):
        for w, a, r in ((19.4, 61, 0), (28.4, 157.4, 0), (22.6, 129, 0)): bitts_(F, sg*w*FT, y(w, a), Z(a), 0, .95 if a > 60 else 1.0)
        # her breakwater, swept back from her middle to her deck's edge before A turret
        q = [(23.0, 125.0), (8.4, 109.8), (0, 109.8)]; top = lambda x, z: fc(x, z)+.95; pt = [(sg*w*FT, Z(a)) for w, a in q]; F.wall(pt if sg > 0 else pt[::-1], lambda x, z: fc(x, z)-.05, top, .05); F.tube([(x, top(x, z), z) for x, z in pt], .05, 6, 'grey')
        for k in range(7): x, z = [lerp(pt[0][i], pt[1][i], (k+.5)/7) for i in (0, 1)]; F.beam((x, fc(x, z)+.88, z), (x-sg*.55, fc(x, z)+.02, z-.6), .05, .1, 'grey')
        for w, a, r, h in ((18.2, 118.6, .3, .8), (11.4, 116.6, .28, .75), (9.4, 121.4, .3, .8), (20.4, 104.6, .26, .7), (14.6, 73.6, .26, .7), (16.8, 45.6, .26, .7), (4.6, 121.0, .28, .8), (17.8, 138.6, .3, .8), (24.0, 176.4, .34, .9), (20.2, 180.2, .3, .85), (25.4, 186.0, .3, .85), (32.4, 190.6, .32, .85), (34.6, 203.0, .32, .85), (30.4, 212.0, .32, .85), (34.8, 226.2, .32, .85), (33.0, 243.0, .32, .85)): mushroom(F, sg*w*FT, y(w, a), Z(a), r*.85, h)
        for w, a, r in ((13.8, 133.6, 0), (12.8, 101.6, 0), (27.4, 150.0, pi/2), (24.6, 184.0, 0), (30.6, 197.4, pi/2), (34.0, 214.6, pi/2)): ready_box(F, sg*w*FT, y(w, a), Z(a), 1.1, .85, .5, sg*r)
        for w, a in ((9.0, 119.8), (27.6, 206.0)): hosereel(F, sg*w*FT, y(w, a), Z(a), 0, .34, .5)
        cable_drum(F, sg*17.6*FT, y(17.6, 119.8), Z(108.6), sg*.6, .5, .8)
        x, z = sg*(FE(Z(70))-.6), Z(70); v = fc(x, z)                                               # a davit for her fish
        F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.6, z), (x+sg*.2, v+3.1, z), (x+sg*.8, v+3.35, z), (x+sg*1.4, v+3.2, z)], .08, 9, 'grey')
        paravane_(F, sg*31.4*FT, y(31, 166)+.62, Z(170.4), 0.0)
        # her sounding booms, spars lashed along the edge of her deck
        F.tube([(sg*(FE(z)-.75), FH(z)+.42, z) for z in [Z(lerp(200, 247, i/8)) for i in range(9)]], .15, 10, 'wood'); [F.cube(.36, .42, .2, sg*(FE(Z(a))-.75), FH(Z(a))+.18, Z(a), 'grey') for a in (204, 223, 242)]
        zz = [Z(lerp(9, 250, i/110)) for i in range(111)]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.8)
        zz = [Z(lerp(283, 326, i/12)) for i in range(13)]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.6)
        for a in (14, 58, 82, 126): z = Z(a); fairlead_(F, sg*(FE(z)-(.55 if a == 14 else .24)), fc(FE(z), z), z, sg*math.atan2(FE(z-.5)-FE(z+.5), 1))
    a, b = Z(8.2), y(0, 8.2); F.tube([(0, b, a), (0, b+7.0, a+.05)], .06, 8, 'grey'); [F.rod((q*.4, b, a-1.0), (0, b+2.6, a+.02), .025, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+7.0, a+.05, 'y', 12, 'grey')


def fairlead_(F, x, y, z, yaw):
    with F.at(T(x, y, z) @ RY(yaw)): F.box(.42, .1, 1.5, 0, .05, 0, .02, 'grey'); [F.lathe([(.13, .08), (.13, .3), (.17, .34), (0, .38)], 0, 0, e, 'y', 14, 'grey') for e in (-.3, .3)]; [F.box(.3, .3, .22, 0, .2, e, .06, 'grey') for e in (-.64, .64)]


# ---- the armoured rings under her turrets --------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); R = 14.35*FT
    for n, a, h, _ in TT:
        z, y = Z(a), Y(h)-.11; b = on(0, z)-.15; A.lathe([(R, b-.3), (R, y-.12), (R+.04, y-.1), (R+.04, y-.03), (R-.08, y), (0, y)], 0, 0, z, 'y', 88, 'grey'); A.lathe([(R+.05, b-.3), (R+.05, b+.42), (R, b+.44)], 0, 0, z, 'y', 88, 'dark')
        for k in range(8): t = 2*pi*(k+.5)/8; A.beam(((R+.004)*math.cos(t), b, z+(R+.004)*math.sin(t)), ((R+.004)*math.cos(t), y-.12, z+(R+.004)*math.sin(t)), .16, .02, 'grey')
        if y-b < 2: continue
        A.ring(R+.02, .026, 0, lerp(b, y, .55), z, 'y', 80, 4, 'grey')
        with A.at(T(0, 0, z)):
            for s in (1, -1):
                for t in (.7, 1.3): A.push(RY(s*t+(pi if n == 'X' else 0))); A.rungs(0, b+.4, y-.3, R, 'z+', .42, .33, .11) if t > 1 else A.box(.6, 1.1, .3, 0, b+.9, R+.12, .04, 'grey'); A.pop()


# ---- her fore superstructure: the long house under her shelter deck -----------------------------------------------------------------------------
H1 = [(11.0, 250.5), (35.4, 250.5), (35.2, 240.0), (34.2, 230.0), (17.6, 199.6), (13.2, 196.4)]
D1 = [(8.6, 263.6), (36.6, 263.6), (37.6, 252.6), (36.4, 229.4), (18.8, 197.8), (13.6, 194.8)]
G1 = [(8.8, 264.0), (17.0, 263.4), (18.6, 252.0), (14.4, 246.0), (10.4, 238.6), (10.4, 236.0)]
CP = [(8.6, 267.2), (13.6, 265.6), (14.8, 262.0), (22.6, 258.0), (23.0, 249.4), (10.9, 238.6), (10.6, 232.0)]


def shelter(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26; h1 = q_(H1); o = both(h1); A.prism(o, lambda x, z: on(x, z)-.06, SD-.08, 'grey', bottom=False, top=False); footband(A, o, on); d = q_(D1); deck_plate(A, both(d), SD, .1, 'wood')
    fit(A, h1, on, SD-.1, [(0, .1, 'd'), (0, .22, 's'), (0, .34, 'G'), (0, .5, 's'), (0, .62, 'd'), (0, .76, 's'), (0, .9, 's'), (1, .3, 's'), (1, .7, 'd'), (2, .25, 's'), (2, .6, 'g'), (2, .85, 's'), (3, .06, 's'), (3, .16, 'd'), (3, .25, 's'), (3, .34, 's'), (3, .43, 'g'), (3, .52, 's'), (3, .61, 'd'), (3, .7, 's'), (3, .79, 'g'), (3, .88, 's'), (3, .95, 's')])
    knees(A, h1[1:5], SD-.1, .55, 1.9, .5); rails(A, d[1:], SD, closed=False, every=1.5); rails(A, [(-x, z) for x, z in d[1:]], SD, closed=False, every=1.5)
    for sg in (1, -1):
        # abaft: the open bay for her upper 6-inch, the pillars that carry the deck over it
        for w, a in ((35.6, 262.6), (27, 262.6), (18, 262.6), (22, 256)): pillar(A, sg*w*FT, on(w*FT, Z(a)), SD-.1, Z(a), .08)
        A.lathe([(.86, -.03), (.86, .045), (0, .045)], sg*36.6*FT, FH(Z(256.6)), Z(256.6), 'y', 40, 'grey'); [ready_box(A, sg*w*FT, on(w*FT, Z(a)), Z(a), 1.2, .9, .5, r) for w, a, r in ((29.0, 261.2, 0), (27.0, 252.6, 0))]
        # her deck widened in a bow over each 6-inch beneath it
        ob = side([(37.4*FT, Z(263.0)), (40.4*FT, Z(259.4)), (41.8*FT, Z(255.0)), (40.6*FT, Z(250.6)), (37.0*FT, Z(247.2))], sg); A.prism(ob, SD-.1, SD-.002, 'grey')
        # coaling derricks, stowed along the slanting edge
        a_, b_ = Vector((sg*35.0*FT, SD+.35, Z(228))), Vector((sg*19.2*FT, SD+.35, Z(199.6))); A.tube([a_, b_], .16, 12, 'grey'); [A.box(.4, .3, .4, *(a_+(b_-a_)*t-Vector((0, .2, 0))), .04, 'grey') for t in (.08, .5, .92)]
        for w, a, r in ((30.4, 257.2, 0), (31.0, 242.0, pi/2), (26.6, 226.0, 0), (22.0, 212.6, 0)): ready_box(A, sg*w*FT, SD, Z(a), 1.1, .85, .5, r)
        for w, a in ((33.2, 236.0), (25.0, 220.0), (28.6, 232.4), (20.4, 206.4), (24.0, 246.0)): mushroom(A, sg*w*FT, SD, Z(a), .27, .8)
        A.stairs((sg*24.0*FT, on(24*FT, Z(268)), Z(270.4)), (sg*24.0*FT, SD, Z(263.8)), .75)
        for w, a in ((19.8, 221.6),): flagbag(A, sg*w*FT, SD, Z(a), 1.6); lookout(A, sg*17.2*FT, SD, Z(203.4), sg*.5)
        A.lathe([(.3, 0), (.3, .06), (.12, .12), (.1, 1.0), (0, 1.0)], sg*30.4*FT, SD, Z(222.6), 'y', 16, 'grey'); semaphore(A, sg*30.4*FT, SD+1.0, Z(222.6), sg*pi/2)
    # the bridge house on it: her navigating officer's cabins, the signal house, the screen round her conning tower
    g = q_(G1); o = both(g); A.prism(o, SD-.02, CD-.08, 'grey', bottom=False, top=False); footband(A, o, SD); c = q_(CP); deck_plate(A, both(c), CD, .1, 'wood')
    fit(A, g, SD, CD-.1, [(0, .5, 'd'), (1, .12, 's'), (1, .32, 'd'), (1, .54, 's'), (1, .76, 'g'), (2, .3, 'p'), (2, .72, 'd'), (3, .25, 's'), (3, .7, 's')]); knees(A, g[1:4], CD-.1, 1.0, 1.6, .7)
    for v, w, a in ((SD+1.8, 12, 0),): pass
    for sg in (1, -1):
        for w, a in ((21.6, 257.2), (21.8, 250.4), (13.8, 265.0)): pillar(A, sg*w*FT, SD, CD-.1, Z(a), .07)
        shield(A, [(sg*x, z) for x, z in c[2:6]], CD-.3, CD+1.15, every=1.1); rails(A, [(sg*x, z) for x, z in c[:3]], CD, closed=False, every=1.2)
        A.stairs((sg*10.6*FT, SD, Z(270.8)), (sg*10.6*FT, CD, Z(265.8)), .65); ready_box(A, sg*20.6*FT, CD, Z(256.6), 1.0, .8, .45, 0); lamp24(A, sg*19.6*FT, CD, Z(252.6), sg*1.4)
        target_post(A, sg*12.6*FT, CD, Z(242.0), sg*.9); signal12(A, sg*17.4*FT, CD, Z(247.6), sg*1.0, 1.3)


def semaphore(p, x, y, z, yaw):
    """A semaphore on its post, its two arms down."""
    with p.at(T(x, y, z) @ RY(yaw)): p.rod((0, 0, 0), (0, 2.6, 0), .05, 8, 'grey'); p.box(.2, .3, .16, 0, 2.5, 0, .03, 'dark'); p.side([(.08, 2.5), (.2, 2.5), (.3, 1.2), (.1, 1.2)], .02, .06, mat='grey'); p.side([(-.08, 2.5), (-.2, 2.5), (-.3, 1.2), (-.1, 1.2)], .02, -.06, mat='grey')


def lamp24(p, x, y, z, yaw):
    """A twenty-four inch signalling projector on its pedestal."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.34, 0), (.34, .05), (.14, .1), (.12, .85), (.2, .92), (0, .92)], ax='y', seg=18, mat='grey'); [p.beam((q*.38, .92, 0), (q*.38, 1.44, 0), .05, .1, 'grey') for q in (1, -1)]; p.beam((-.38, .94, 0), (.38, .94, 0), .08, .12, 'grey')
        p.lathe([(0, -.38), (.28, -.35), (.34, -.24), (.34, .3), (.37, .31), (.37, .37), (.31, .37), (.31, .3), (0, .3)], 0, 1.4, 0, 'z', 26, 'grey'); p.lathe([(.31, .315), (0, .315)], 0, 1.4, 0, 'z', 26, 'glass'); [p.cube(.6, .02, .02, 0, 1.4+e, .335, 'dark') for e in (-.2, -.1, 0, .1, .2)]


# ---- her conning tower ---------------------------------------------------------------------------------------------------------------------
def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 28; zc = Z(228.3); k = [(5.0, 238.8), (10.5, 233.6), (10.5, 224.6), (5.0, 217.8)]; o = lambda e=1.0: [(x*e, zc+(z-zc)*e) for x, z in both(q_(k))]
    C.prism(o(), fc(0, zc)-.1, Y(76.2), 'grey', bottom=False); C.prism(o(.96), Y(76.2)-.01, Y(76.7), 'grey', bottom=False); C.tube([(x, Y(76.2), z) for x, z in o()], .05, 6, 'grey', closed=True); footband(C, o(), SD)
    n = len(o()); q = o()
    for i in range(n):
        (ax, az), (bx, bz) = q[i], q[(i+1) % n]; l = math.dist((ax, az), (bx, bz)); W = math.atan2(bz-az, -(bx-ax)); m = (ax+bx)/2, (az+bz)/2; nr = (math.sin(W), math.cos(W)); s = 1 if (m[0]*nr[0]+(m[1]-zc)*nr[1]) > 0 else -1; W = W if s > 0 else W+pi
        C.push(T(m[0], Y(73.4), m[1]) @ RY(W)); C.box(l*.72, .3, .1, 0, 0, .0, .03, 'grey'); C.cube(l*.62, .1, .03, 0, 0, .055, 'black'); [C.bolt(e*l*.42, 1.0-.0, .0, .035, ax='z', mat='grey') for e in (-1, -.5, 0, .5, 1)]; C.pop()
    C.door(0, CD+.1, Z(238.8), 'z-', .66, 1.6); [C.rungs(e*FT, CD+.4, Y(76.6), Z(238.8), 'z-', .4, .32, .11) for e in (3.6,)]
    # the revolving hood on its roof, its rangefinder through it
    z = Z(229.6); C.lathe([(5.6*FT, Y(76.6)), (5.6*FT, Y(78.4)), (5.3*FT, Y(78.6)), (4.9*FT, Y(80.6)), (4.0*FT, Y(81.6)), (0, Y(82.0))], 0, 0, z, 'y', 44, 'grey'); C.bolts(24, 5.45*FT, 0, Y(78.5), z, r=.026)
    for t in (-.6, 0, .6): C.push(T(5.12*FT*math.sin(t), Y(79.6), z+5.12*FT*math.cos(t)) @ RY(t)); C.box(.56, .26, .1, 0, 0, 0, .03, 'grey'); C.cube(.42, .11, .03, 0, 0, .055, 'black'); C.pop()
    C.cyl(.16, 3.9, 0, Y(79.8), z, 'x', 18, .02, 'grey'); [C.box(.28, .28, .12, e*1.75, Y(79.8), z+.18, .03, 'grey') for e in (1, -1)]


# ---- her bridges: platform over platform round the legs of her foremast ------------------------------------------------------------------------
MZ = Z(248.8)
P1 = [(9.4, 263.0), (15.0, 262.0), (15.0, 253.6), (12.8, 246.6), (7.0, 241.6), (0, 241.6)]                    # the captain's sea cabin, searchlights on wings
P2 = [(6.8, 263.6), (9.4, 261.0), (16.6, 255.6), (16.6, 249.8), (12.6, 244.6), (8.2, 241.4), (0, 241.4)]           # the chart house
P3 = [(7.2, 255.0), (12.2, 252.8), (12.2, 246.4), (8.4, 231.8), (0, 231.8)]                                      # the compass platform


def bridges(out):
    B = P('Bridge'); out.append(B); B.crease = 26
    def deck(h, half, mat='wood', screen=True, gap=1):
        o = q_(half); deck_plate(B, both(o), h, .1, mat); k = o[gap:]; pts = k+[(-x, z) for x, z in k[::-1] if x > .01]
        if screen: shield(B, pts, h-.28, h+1.2, every=1.05)
        [rails(B, [(s*x, z) for x, z in o[:gap+1]], h, closed=False, every=1.0) for s in (1, -1)]; return o
    def house(h0, h1, half, plan): o = q_(half); c = both(o); B.prism(c, h0-.01, h1-.09, 'grey', bottom=False, top=False); footband(B, c, h0); fit(B, o, h0, h1-.12, plan)
    # Admiral's sea cabin on the conning tower's platform; the captain's on the next; the chart house over that
    house(CD, S1, [(7.8, 261.4), (8.6, 259.4), (8.6, 245.0), (5.6, 242.4), (0, 242.4)], [(0, .5, 's'), (1, .16, 'd'), (1, .42, 's'), (1, .66, 's'), (1, .88, 's'), (2, .5, 's'), (3, .4, 's')])
    deck(S1, P1); house(S1, S2, [(6.6, 258.6), (7.2, 257.0), (7.2, 246.2), (4.6, 243.8), (0, 243.8)], [(0, .5, 's'), (1, .2, 'd'), (1, .5, 's'), (1, .8, 's'), (3, .35, 'p')])
    deck(S2, P2); house(S2, S3, [(6.4, 256.4), (7.0, 255.0), (7.0, 246.6), (4.8, 244.0), (0, 244.0)], [(0, .5, 's'), (1, .24, 'd'), (1, .7, 'p')])
    deck(S3, P3, gap=0); p3 = q_(P3)
    for v, xs in ((S3+.84, (-1.9, -1.15, -.4, .4, 1.15, 1.9)),): [B.cube(.6, .3, .02, e, v+.42, p3[-2][1]+.0, 'glass') for e in xs]; B.tube([(p3[2][0], v+.6, p3[2][1]), (p3[3][0], v+.6, p3[3][1]), (-p3[3][0], v+.6, p3[3][1]), (-p3[2][0], v+.6, p3[2][1])], .03, 6, 'grey'); [B.rod((e, v, p3[-2][1]), (e, v+.6, p3[-2][1]), .02, 5, 'grey') for e in (-2.3, -1.5, -.76, 0, .76, 1.5, 2.3)]          # a glazed wind screen
    # on the compass platform: binnacles, the helmsman's voicepipes, an open chart table; the hut round the mast
    binnacle(B, 0, S3, Z(239.4)); binnacle(B, 1.7, S3, Z(241.2)); voicepipes(B, 1.5, S3, Z(233.6), 0.0, 4); voicepipes(B, -1.5, S3, Z(233.6), 0.0, 4); B.box(1.1, .95, .7, -1.6, S3+.48, Z(240.6), .04, 'grey')
    house(S3, S4, [(4.0, 254.0), (4.6, 252.8), (4.6, 246.0), (0, 246.0)], [(1, .28, 'd'), (1, .72, 'p'), (2, .5, 'p')])
    for sg in (1, -1):
        lookout(B, sg*3.1, S3, Z(248.0), sg*.9); pillar(B, sg*7.4*FT, S2, S3-.1, Z(233.4+1.2) if False else Z(243.0), .07)
        for w0, w1, h0, h1, a0, a1 in ((6.6, 8.0, S3-3.2, S3-.1, 243.6, 233.0),): B.rod((sg*w0*FT, h0, Z(a0)), (sg*w1*FT, h1, Z(a1)), .07, 8, 'grey'); B.rod((sg*w0*FT, h0+1.0, Z(a0)), (sg*w1*FT*.99, h1, Z(a1+5)), .055, 8, 'grey')
        # the wings for her searchlights: round platforms out either side of the sea cabin's deck, their stanchions, a lamp on each
        x, z = sg*16.0*FT, Z(266.0); B.lathe([(0, S1-.1), (1.45, S1-.1), (1.5, S1-.06), (1.5, S1), (0, S1)], x, 0, z, 'y', 36, 'grey'); rails(B, ring_of(x, z, 1.44, 0, 2*pi, 22)[:-1], S1, closed=True, every=1.0)
        for t in (.6, 2.2, 3.8, 5.4): B.rod((x+1.2*math.cos(t), S1-.1, z+1.2*math.sin(t)), (sg*13.4*FT+.5*math.cos(t), CD, Z(265.0)+.5*math.sin(t)), .05, 7, 'grey')
        lamp24(B, sg*13.0*FT, S2, Z(252.6), sg*1.4); lamp24(B, sg*11.6*FT, S1, Z(251.0), sg*1.2); ready_box(B, sg*10.2*FT, S1, Z(258.0), .9, .8, .45, 0); flagbag(B, sg*11.6*FT, S2, Z(257.6), 1.2)
        for h0, h1, w0, w1, a in ((CD, S1, 13.8, 13.8, 254.4), (CD, S1, 12.4, 12.0, 247.6), (S1, S2, 14.0, 15.4, 254.6), (S1, S2, 12.2, 12.0, 246.6), (S2, S3, 11.4, 11.4, 251.6), (S2, S3, 11.2, 11.2, 246.8)): B.rod((sg*w0*FT, h0, Z(a)), (sg*w1*FT, h1-.1, Z(a)), .06, 8, 'grey')
        B.stairs((sg*10.6*FT, CD, Z(263.6)), (sg*10.6*FT, S1, Z(259.0)), .6); B.stairs((sg*9.4*FT, S1, Z(262.6)), (sg*8.4*FT, S2, Z(258.4)), .55); B.stairs((sg*8.6*FT, S2, Z(258.8)), (sg*8.6*FT, S3, Z(254.4)), .55)


def binnacle(p, x, y, z):
    with p.at(T(x, y, z)): p.lathe([(.3, 0), (.3, .05), (.2, .1), (.17, .8), (.26, .86), (.26, 1.0), (.2, 1.2), (.1, 1.32), (0, 1.34)], ax='y', seg=20, mat='grey'); [p.sphere_(.1, q*.38, .95, 0) if hasattr(p, 'sphere_') else p.lathe([(0, -.11), (.08, -.08), (.11, 0), (.08, .08), (0, .11)], q*.36, .95, 0, 'y', 12, 'dark') for q in (1, -1)]


# ---- her foremast: a tripod, its two struts raking aft -------------------------------------------------------------------------------------------
TOP = Y(136.0)
def strut(q, h): t = (h-52)/(136-52); return (q*lerp(9.6, 1.7, t)*FT, Y(h), Z(lerp(267.6, 251.6, t)))


def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, fc(0, MZ), MZ), (0, TOP+.6, MZ)], .37, 26, 'grey'); M_.lathe([(.75, 0), (.75, .12), (.5, .24), (0, .24)], 0, fc(0, MZ), MZ, 'y', 28, 'grey')
    for q in (1, -1): M_.tube([strut(q, 52.2), strut(q, 136)], .3, 20, 'grey'); a = strut(q, 52.4); M_.lathe([(.56, 0), (.56, .1), (.38, .2), (0, .2)], a[0], on(a[0], a[2]), a[2], 'y', 22, 'grey')
    ladder(M_, lambda v: (0, MZ), S4, TOP-.3, .37, 1)
    # primary control, a hut round the mast over the compass platform; higher, the 6-inch guns' spotting place
    def hut(h0, h1, w, a0, a1, win):
        o = [(w*FT, Z(a0)), (w*FT, Z(a1+2.2)), (w*FT*.6, Z(a1))]; c = both(o); deck_plate(M_, [(x*1.14, MZ+(z-MZ)*1.1) for x, z in c], h0, .1); M_.prism(c, h0-.01, h1, 'grey', bottom=False, top=False); M_.prism([(x*1.06, MZ+(z-MZ)*1.05) for x, z in c], h1-.02, h1+.08, 'grey'); footband(M_, c, h0); fr = o; W_ = h1-.62
        for i in range(2):
            (ax, az), (bx, bz) = o[i], o[i+1]; n = max(2, int(math.dist(o[i], o[i+1])/.78))
            for k in range(n):
                x, z, b = wallspot((ax, az), (bx, bz), (k+.5)/n)
                for s in (1, -1): M_.push(T(s*x, W_, z) @ RY(s*b)); M_.box(.6, .56, .05, 0, 0, .0, .02, 'grey'); M_.cube(.48, .42, .03, 0, 0, .02, 'glass'); M_.pop()
        for e in (-.62, 0, .62): M_.box(.56, .56, .05, e*w*FT*.6*1.05, W_, o[-1][1]+.0, .02, 'grey'); M_.cube(.44, .42, .03, e*w*FT*.6*1.05, W_, o[-1][1]+.02, 'glass')
        for s in (1, -1): M_.push(T(0, h0-.1, MZ) @ RY(s*.9)); M_.side([(.3, 0), (w*FT*1.1, 0), (w*FT*1.1, -.12), (.36, -1.5)], .07, 0, mat='grey'); M_.pop()
        M_.door(0, h0+.05, o[0][1], 'z-', .62, 1.5); rails(M_, [(x*1.12, MZ+(z-MZ)*1.08) for x, z in c], h0, closed=True, every=1.0) if win else None; return c
    hut(S4, Y(110.4), 6.4, 254.4, 240.6, False); M_.cyl(.13, 2.75, 0, Y(112.6), Z(246.0), 'x', 16, .02, 'grey'); M_.lathe([(.3, 0), (.16, .1), (.14, .5), (0, .5)], 0, Y(110.8), Z(246.0), 'y', 16, 'grey')                     # its nine-foot rangefinder
    hut(Y(117.6), Y(124.6), 5.0, 255.4, 243.2, False)
    # her foretop: a star of girders, the round spotting top on it, the rangefinder's cab before it, the director over all
    y = TOP; zt = MZ+.55; st = both(q_([(3.4, 260.6), (6.4, 258.0), (8.0, 252.6), (8.0, 243.0), (5.2, 237.2)])); deck_plate(M_, st, y, .1, 'deck')
    for t in (0, .62, 1.25, 1.9, 2.52, pi, -.62, -1.25, -1.9, -2.52): c, s = math.sin(t), math.cos(t); M_.push(T(0, y-.1, MZ) @ RY(t)); M_.side([(.3, 0), (3.0, 0), (3.0, -.14), (.36, -2.3)], .07, 0, mat='grey'); M_.pop()
    M_.lathe([(1.78, y-.02), (1.78, y+1.15), (1.84, y+1.16), (1.84, y+1.22), (1.7, y+1.22)], 0, 0, zt, 'y', 44, 'grey'); M_.lathe([(1.7, y+1.22), (1.7, y)], 0, 0, zt, 'y', 44, 'grey'); [M_.rod((1.74*math.cos(t), y+1.2, zt+1.74*math.sin(t)), (1.74*math.cos(t), y+2.1, zt+1.74*math.sin(t)), .03, 6, 'grey') for t in [2*pi*i/14 for i in range(14)]]
    M_.lathe([(1.74, y+1.24), (1.74, y+2.02)], 0, 0, zt, 'y', 44, 'glass'); M_.lathe([(1.88, y+2.0), (1.94, y+2.06), (1.94, y+2.12), (1.5, y+2.3), (0, y+2.34)], 0, 0, zt, 'y', 44, 'grey')
    M_.lathe([(1.2, y+2.2), (1.2, y+3.7), (1.26, y+3.72), (1.26, y+3.8), (1.0, y+4.0), (0, y+4.06)], 0, 0, zt, 'y', 40, 'grey'); M_.ring(1.22, .025, 0, y+3.0, zt, 'y', 40, 4, 'grey'); [(M_.push(T(0, y+3.3, zt) @ RY(t)), M_.box(.5, .3, .08, 0, 0, 1.2, .02, 'grey'), M_.cube(.36, .16, .02, 0, 0, 1.25, 'black'), M_.pop()) for t in (0, .7, -.7)]
    rails(M_, ring_of(0, zt, 1.86, 0, 2*pi, 24)[:-1], y+2.14, closed=True, every=1.0); lines_on(M_, st+[st[0]], y, h=1.0, every=1.0); M_.box(1.5, 1.7, 1.1, 0, y+.85, Z(257.4), .05, 'grey'); M_.box(1.6, .08, 1.2, 0, y+1.74, Z(257.4), .02, 'grey'); [M_.cube(.4, .3, .03, e, y+1.3, Z(257.4)-.56, 'glass') for e in (-.42, .42)]
    ladder(M_, lambda v: (0, zt), y+.3, y+3.9, 1.8 if False else 1.22, -1)
    # the range clock on its face; her topmast abaft, its yards
    M_.push(T(0, y-1.3, Z(243.6))); M_.lathe([(0, 0), (.62, 0), (.66, .04), (.62, .08), (0, .08)], 0, 0, 0, 'z', 28, 'grey'); M_.lathe([(.55, .085), (0, .085)], 0, 0, 0, 'z', 28, 'white'); M_.beam((0, 0, .1), (.2, .36, .1), .05, .02, 'black'); M_.beam((0, 0, .1), (-.3, .1, .1), .05, .02, 'black'); M_.pop()
    z = Z(254.6); r = table([(TOP-2.4, .17), (TOP+4, .13), (Y(176), .05)]); pole(M_, (0, TOP-2.4, z), (0, Y(176), z), r); [M_.box(.6, .3, 2.0, 0, v, (z+MZ)/2, .05, 'grey') for v in (TOP-2.1,)]; yard_on(M_, Y(130), Z(253.2), 6.4, .09); yard_on(M_, Y(160), z-.2, 3.4, .06); M_.lathe([(.1, 0), (.14, .08), (0, .18)], 0, Y(176), z, 'y', 12, 'dark')


# ---- her two funnels -------------------------------------------------------------------------------------------------------------------------
F1, F2 = Z(273.8), Z(323.2)


def funnel_(B, z, r, b0, h0, case, top):
    n = 56; C = lambda e, h: [((r+e)*math.cos(t), h, z+(r+e)*math.sin(t)) for t in [2*pi*i/n for i in range(n)]]
    B.loft([C(0, h0-.1), C(0, top-.75), C(.05, top-.7), C(.05, top-.5), C(.28, top-.42), C(.28, top-.36), C(.06, top-.3), C(.06, top), C(-.06, top), C(-.1, top-2.6)], 'grey', caps=False); c = C(-.09, top-2.5); B.add(c, [tuple(range(n))[::-1]], 'black'); B.add(c, [tuple(range(n))], 'black')
    for h in [lerp(h0+1.6, top-2.2, i/4) for i in range(5)]: B.tube(C(.012, h), 1, mat='grey', closed=True, sq=(.12, .05))
    for i in range(0, n, 7): a, b = C(.004, h0)[i], C(.004, top-.8)[i]; B.beam(a, b, .07, .02, 'grey')
    for x in (-.62, 0, .62):                                                                 # its cage
        w = r*math.sqrt(1-x*x); B.tube([(x*r, top+.85*math.sin(t)*math.sqrt(1-x*x), z+w*math.cos(t)) for t in [pi*j/12 for j in range(13)]], .03, 5, 'dark'); B.tube([(w*math.cos(t), top+.85*math.sin(t)*math.sqrt(1-x*x), z+x*r) for t in [pi*j/12 for j in range(13)]], .03, 5, 'dark')
    B.tube(C(.18, top-1.6), .02, 5, 'rail', closed=True); [B.rod(C(0, top-1.6)[i], C(.18, top-1.6)[i], .015, 4, 'rail') for i in range(0, n, 4)]
    for q in (1, -1): B.push(T(0, 0, z) @ RY(q*1.1)); B.rungs(0, h0+.5, top-.8, r, 'z+', .42, .34, .13); B.pop()


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 32; top = Y(107.0)
    # the fore one's casing: round before, square against the bridge abaft... its flat side to the shelter deck
    n = 22; fore = [(8.6*FT*math.cos(t), F1-.1-8.4*FT*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]; o = fore[::-1]+[(8.6*FT, Z(263.0)), (-8.6*FT, Z(263.0))]
    B.prism(o, on(0, F1)-.1, Y(60.6), 'grey', bottom=False); footband(B, o, on); B.tube([(x, Y(60.6), z) for x, z in o], .045, 6, 'grey', closed=True); C = lambda e, h: [((6.9*FT+e)*math.cos(t), h, F1+(6.9*FT+e)*math.sin(t)) for t in [2*pi*i/48 for i in range(48)]]; B.loft([C(.42, Y(60.5)), C(.4, Y(60.9)), C(.02, Y(62.2))], 'grey', caps=False)
    funnel_(B, F1, 6.9*FT, 0, Y(60.4), None, top)
    c = [(8.9*FT*math.cos(t), F2+8.9*FT*math.sin(t)) for t in [2*pi*i/48 for i in range(48)]]; B.prism(c, qd(0, F2)-.1, Y(59.6), 'grey', bottom=False); B.tube([(x, Y(59.6), z) for x, z in c], .045, 6, 'grey', closed=True); footband(B, c, qd)
    C = lambda e, h: [((6.7*FT+e)*math.cos(t), h, F2+(6.7*FT+e)*math.sin(t)) for t in [2*pi*i/48 for i in range(48)]]; B.loft([C(.5, Y(59.5)), C(.46, Y(59.9)), C(.02, Y(61.4))], 'grey', caps=False); funnel_(B, F2, 6.7*FT, 0, Y(59.4), None, top)
    for z, r, ts, h in ((F1, 6.9*FT, (2.55, -2.55, 2.0, -2.0), 100), (F2, 6.7*FT, (.55, -.55, 2.7, -2.7), 98)):                 # steam pipes up their sides
        for t in ts: x, zz = (r+.24)*math.sin(t), z+(r+.24)*math.cos(t); hh = Y(h-(6 if abs(t) > 2.3 else 0)); B.tube([(x, Y(61), zz), (x, hh, zz)], .13, 12, 'grey'); B.lathe([(.13, 0), (.19, .14), (.19, .36), (.13, .38)], x, hh-.05, zz, 'y', 14, 'grey'); [B.cube(.3, .07, .3, x, Y(v), zz, 'grey') for v in (68, 78, 88)]
    for s in (1, -1):
        fit(B, [(8.6*FT, F1), (8.6*FT, Z(263.4))], on, Y(60), [(0, .4, 'g')], sg=(s,)); B.push(T(0, 0, F2) @ RY(s*1.9)); B.door(0, qd(0, F2)+.1, 8.9*FT-.02, 'z+', .66, 1.55); B.pop()
        # the round bands of colour the squadron wore are left off
    for s in (1, -1):                                                                          # her sirens on the fore funnel
        B.box(.8, .08, .8, s*1.0, Y(94), F1+6.9*FT+.38, .02, 'grey'); B.lathe([(.09, 0), (.12, .3), (.3, .85), (.32, .9), (.24, .9), (.06, .3)], s*1.0, Y(94)+.1, F1+6.9*FT+.4, 'y', 16, 'brass')


# ---- the searchlight platforms round her after funnel --------------------------------------------------------------------------------------------
def lamps_(out):
    B = P('Searchlight_Platforms'); out.append(B); B.crease = 28; v = Y(78.4); w = Y(71.6)
    half = q_([(0, 334.6), (5.6, 334.6), (15.6, 334.6), (17.4, 332.0), (17.0, 326.4), (13.8, 323.4), (13.0, 318.6), (8.2, 318.6)]); r = 6.7*FT+.03; arc = lambda t0, t1, n=12: [(r*math.sin(t), F2+r*math.cos(t)) for t in [lerp(t0, t1, i/n) for i in range(n+1)]]
    for sg in (1, -1):
        o = half+arc(.98, pi)[0:]; o = [(max(x, 0), z) for x, z in o]; pol = side(o, sg); deck_plate(B, pol, v, .1); shield(B, [(sg*x, z) for x, z in half[1:7]], v-.25, v+1.1, every=1.05); rails(B, [(0, half[0][1]), (sg*half[1][0], half[1][1])], v, closed=False, every=1.0)
        # the control box under it, its struts down to her deck
        b = q_([(8.4, 333.4), (14.6, 333.4), (14.6, 324.2), (8.4, 324.2)]); B.prism(side(b, sg), w, v-.1, 'grey'); fit(B, b, w, v-.2, [(1, .3, 'p'), (1, .7, 'p'), (2, .5, 'p'), (0, .5, 'p')], sg=(sg,)); [B.tube([(sg*x*.97, (qd if A_(z) > 332 else on)(x*.97, z), z), (sg*x*.97, w, z)], .1, 10, 'grey') for x, z in b[1:3]]
        a, c, d_, e = [(sg*x*.97, z) for x, z in b]; f = lambda p, h: (p[0], h, p[1]); lo = Y(53)
        for p, k in ((c, d_), (e, d_)): p = p if p is not e else (sg*8.8*FT, Z(324.2)); B.rod(f(p, lo+.3), f(k, w-.2), .05, 7, 'grey'); B.rod(f(k, lo+.3), f(p, w-.2), .05, 7, 'grey')
        ready_box(B, sg*8.6*FT, v, Z(333.2), .8, .8, .42, 0); B.rungs(sg*12.0*FT, Y(53), v, Z(333.5), 'z-', .42, .33, .12)


# ---- her boats, on her forecastle deck between the funnels and beside them; her derrick -----------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); lay = lambda w0, a0, w1, a1: ((w0+w1)/2*FT, Z((a0+a1)/2), math.atan2((w1-w0)*FT, (a0-a1)*FT), math.hypot((w1-w0)*FT, (a0-a1)*FT))
    for w0, a0, w1, a1, b, h, kind in ((8.6, 306, 21.6, 262.6+7, 2.75, 1.6, 'steam'), (-8.6, 307, -21.0, 270, 2.75, 1.6, 'steam'), (15.6, 309, 29.0, 272.5, 3.0, 1.45, 'open'), (-16.6, 309.6, -29.6, 273.6, 2.7, 1.5, 'steam')):
        x, z, yaw, l = lay(w0, a0, w1, a1); y = on(x, z)+.5; launch(B, x, y, z, l, b, h, yaw, cover=False, cabin=kind == 'steam')
        with B.at(T(x, 0, z) @ RY(yaw)):
            for e in (-.3, 0, .3): B.box(b*.86, .22, .24, 0, y-.42, l*e, .02, 'wood'); [B.beam((s*b*.42, y-.5, l*e), (s*b*.47, y+.4, l*e), .12, .12, 'wood') for s in (1, -1)]
            if kind == 'steam': B.lathe([(.19, 0), (.19, 1.5), (.23, 1.54), (.23, 1.62), (.16, 1.62), (.16, 1.2)], 0, y+h+.3, l*.1, 'y', 16, 'brass' if abs(w0) < 10 else 'grey')
    for sg in (1, -1):
        # a cutter at her davits abreast the bridge, turned out over her side; whalers turned in along the slanting edge
        x, z = sg*46.6*FT, Z(249.4); v = SD+.75; B.whaleboat(x, v, z, 9.75, 2.6, 1.15, cover=False, gripes=(-2.6, 2.6))
        for a in (260.4, 238.2): zz = Z(a); xx = sg*36.4*FT; B.lathe([(.28, 0), (.28, .1), (.18, .3), (.16, .9), (0, .9)], xx, SD, zz, 'y', 14, 'grey'); B.tube([(xx, SD+.2, zz), (xx, v+2.2, zz), (xx+sg*.25, v+2.9, zz), (xx+sg*.9, v+3.4, zz), (xx+sg*1.9, v+3.6, zz), (x, v+3.4, zz)], .11, 10, 'grey'); B.cube(.14, .26, .14, x, v+3.2, zz, 'dark'); B.rod((x, v+3.1, zz), (x, v+1.3, zz+(1 if a > 250 else -1)*.3), .014, 4, 'rail')
        for w0, a0, w1, a1, l in ((23.6, 308.6, 35.0, 285.6, 8.2), (12.6, 329.0, 22.4, 309.6, 7.6)):
            x, z, yaw, _ = lay(sg*(w0-3.4), a0, sg*(w1-3.4), a1); y = on(x, z)+.62; B.whaleboat(x, y, z, l, 2.0, 1.0, yaw=yaw, cover=False, gripes=()) if w0 > 20 else None
            if w0 < 20: continue
            for e in (-2.7, 2.7):
                c, s = math.cos(yaw), math.sin(yaw); bx, bz = x+s*e, z+c*e; nx, nz = c*sg*(1 if c > 0 else -1), -s*sg*(1 if c > 0 else -1); px, pz = bx+nx*1.35, bz+nz*1.35; px, pz = (px, pz) if abs(px) < FE(pz)-.1 else (sg*(FE(pz)-.15), pz); d = on(px, pz); B.box(1.6, .5, .2, bx, y-.36, bz, .02, 'wood', RY(yaw)); B.lathe([(.22, 0), (.22, .1), (.14, .3), (.13, .9), (0, .9)], px, d, pz, 'y', 14, 'grey'); B.tube([(px, d+.2, pz), (px, d+2.5, pz), (px-nx*.15, d+3.0, pz-nz*.15), (px-nx*.7, d+3.3, pz-nz*.7), (bx, d+3.35, bz)], .085, 9, 'grey')
    # the derrick post, her main derrick laid over the boats to the bridge, its winches
    z = Z(308.4); y0 = on(0, z); B.tube([(0, y0-.1, z), (0, Y(105.4), z)], .5, 30, 'grey'); B.lathe([(.58, 0), (.58, .2), (.5, .28), (.3, .4), (0, .44)], 0, Y(105.4), z, 'y', 28, 'grey'); B.lathe([(.86, 0), (.86, .14), (.6, .3), (0, .3)], 0, y0, z, 'y', 28, 'grey'); [B.rungs(0, y0+.5, Y(104), z-.5, 'z-', .42, .33, .12)]
    a, b = Vector((0, Y(63.2), z+.85)), Vector((0, Y(71.8), Z(262.0))); a.x, b.x = .4, 2.9; b = Vector((8.2*FT+.62, Y(69.6), Z(258.6+9.0))); u = (b-a); B.cyl(.3, .7, 0, Y(62.8), z+.62, 'y', 20, .03, 'grey'); B.box(.9, .3, .7, 0, Y(61.6), z+.62, .04, 'grey'); pts = [a+u*t for t in (0, .05, .5, .95, 1)]; [B.tube([p, q], r, 18, 'grey') for p, q, r in ((pts[0], pts[1], .18), (pts[1], pts[3], .24), (pts[3], pts[4], .16))]; [B.tube([a+u*(t-.008), a+u*(t+.008)], .28, 18, 'grey') for t in (.06, .35, .65, .94)]
    for e, h in ((-.1, 100), (.1, 96)): B.rod((e, Y(h), z+.5), tuple(b+Vector((e, .2, 0))), .016, 4, 'rail'); B.cyl(.2, .36, 0, Y(h), z+.6, 'x', 16, .02, 'dark')
    for k, a_ in enumerate((92, 87, 82)): B.lathe([(0, -.2), (.2, -.1), (.24, 0), (.2, .1), (0, .2)], 0, Y(a_), z+.62, 'z', 18, 'grey') if False else None
    for q in (1, -1): winch(B, q*1.75, on(1.8, Z(300)), Z(300.4), 0); mushroom(B, q*1.9, on(1.9, Z(314)), Z(313.2), .28, .8); trunk_v(B, q*3.6, on(3.6, Z(312)), Z(311.6), 1.9, 3.6, 1.7); trunk_v(B, q*4.1, on(4, Z(283)), Z(284.6), 1.8, 1.7, 1.7)


def winch(p, x, y, z, yaw):
    with p.at(T(x, y, z) @ RY(yaw)): p.box(1.3, .16, 1.3, 0, .08, 0, .03, 'grey'); [p.side([(-.5, .16), (.5, .16), (.3, .9), (-.3, .9)], .07, e, mat='grey') for e in (-.5, .5)]; p.cyl(.24, .94, 0, .62, 0, 'x', 20, .02, 'dark'); p.cyl(.16, 1.5, 0, .5, .4, 'x', 16, .02, 'grey'); [p.lathe([(.2, -.12), (.14, 0), (.2, .12), (0, .13)], e, .62, 0, 'x', 16, 'dark') for e in (-.72, .72)]


def trunk_v(p, x, y, z, w, l, h):
    """A boiler room's vent: a box with its louvres, a coaming round the top."""
    p.box(w, h, l, x, y+h/2, z, .04, 'grey'); p.box(w+.14, .1, l+.14, x, y+h, z, .03, 'grey'); [p.beam((x-w*.42, y+h+.06, z-l/2+l*(i+.5)/6), (x+w*.42, y+h+.06, z-l/2+l*(i+.5)/6), .05, .05, 'dark') for i in range(6)]
    for s in (1, -1): [p.beam((x+s*(w/2+.02), y+.35+.24*k, z-l*.38), (x+s*(w/2+.02), y+.35+.24*k, z+l*.38), .04, .07, 'dark') for k in range(4)]


# ---- her upper deck amidships, round Q turret -----------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Upper_Deck'); out.append(F); y = lambda w, a: qd(w*FT, Z(a))
    for sg in (1, -1):
        zz = [Z(lerp(252, 485.6, i/110)) for i in range(111)]; e = [max(ME(z)-.14, 0) for z in zz]; rails(F, [(sg*x, z) for x, z in zip(e, zz) if x > FE(z)+.4 or A_(z) > 332], lambda x, z: qd(x, z)-.01, closed=False, every=1.8)
        zz = QZ[1:-3]; rails(F, [(sg*(QE(z)-.13), z) for z in zz], lambda x, z: qd(x, z)-.01, closed=False, every=1.8, holes=[(sg*QE(Z(506)), Z(506), .9)])
        for w, a, r, h in ((38.6, 292, .32, .85), (30.4, 318, .34, .9), (39.0, 330, .32, .85), (24.6, 342, .34, .9), (36.4, 352, .32, .85), (22.4, 374, .55, 1.0), (38.6, 384, .32, .85), (28.8, 396, .32, .85), (22.0, 402, .32, .85), (36.0, 420, .32, .85), (33.6, 446, .3, .8), (35.4, 468, .3, .8), (24.0, 474, .3, .8), (20.6, 482, .3, .85), (24.6, 512, .3, .8), (10.6, 519, .3, .8), (12.6, 566, .3, .8), (17.4, 544, .26, .7)): mushroom(F, sg*w*FT, y(w, a), Z(a), r*.85, h)
        for w, a in ((29.0, 327.6), (30.6, 348.0), (17.8, 377.0), (24.0, 392.6), (27.6, 471.6), (27.0, 448.4), (4.6, 594.4), (4.6, 575.0)): skylight(F, sg*w*FT, y(w, a), Z(a), 1.4, 1.6 if a < 500 else 1.8)
        for w, a in ((16.8, 344.0), (13.4, 483.0)): hatch(F, sg*w*FT, y(w, a), Z(a), .95, 1.4)
        for w, a, r in ((34.0, 366.6, 0), (30.6, 408.0, 0), (39.4, 341.0, pi/2), (38.6, 400.4, pi/2), (31.4, 458.0, 0), (19.6, 490.0, 0), (18.0, 520.0, 0)): ready_box(F, sg*w*FT, y(w, a), Z(a), 1.2, .9, .55, sg*r)
        bitts_(F, sg*(ME(Z(376))-1.6), y(38, 376), Z(376), 0, .95); bitts_(F, sg*(ME(Z(470))-1.5), y(36, 470), Z(470), 0, .95); bitts_(F, sg*(QE(Z(582))-.9), y(15, 582), Z(582), -sg*.32, .95)
        for a in (290, 352, 420, 478): z = Z(a); fairlead_(F, sg*(ME(z)-.24), qd(ME(z), z), z, 0)
        for a in (300, 322, 344, 366, 388, 410, 432):                                                # the tripods the awnings are spread on
            z = Z(a); x = sg*(ME(z)-1.5); v = qd(x, z); F.rod((x, v, z), (x, v+2.0, z), .035, 6, 'rail'); [F.rod((x+sg*.0, v+1.5, z), (x-sg*.6, v, z+k), .02, 5, 'rail') for k in (-.5, .5)]
        hosereel(F, sg*36.8*FT, y(36, 336), Z(334), sg*pi/2, .34, .5); hosereel(F, sg*34.0*FT, y(34, 436), Z(438.6), sg*pi/2, .34, .5)
        F.tube([(sg*(ME(Z(a))-.8), qd(ME(Z(a))-.8, Z(a))+.36, Z(a)) for a in [lerp(268, 292, i/5) for i in range(6)]], .12, 9, 'wood') if sg > 0 else None
        # the sockets of the davits for the ladders on her quarter, the davits laid down on deck clear of Y's guns; a lifebuoy at the rail right aft
        x, z = sg*(QE(Z(515))-.7), Z(515); v = qd(x, z); F.lathe([(.2, 0), (.2, .08), (.13, .3), (.13, .62), (.1, .64), (0, .6)], x, v, z, 'y', 14, 'grey'); F.tube([(x-sg*.55, v+.2, z+.6), (x-sg*.55, v+.2, z-1.9), (x-sg*.75, v+.2, z-2.4), (x-sg*1.5, v+.2, z-2.8), (x-sg*2.1, v+.2, z-2.8)], .085, 9, 'grey'); [F.cube(.4, .12, .16, x-sg*.55, v+.06, z+e, 'wood') for e in (.3, -1.6)]
        z = Z(580.4); F.push(T(sg*(QE(z)+.1), qd(QE(z), z)+.3, z) @ RY(sg*1.25)); F.lathe([(.5+.1*math.cos(2*pi*k/8), .1+.1*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=24, mat='canvas'); F.pop()
        # the ready-use lockers under Q's guns
        F.box(1.1, .8, 3.0, sg*21.6*FT, y(21, 366)+.4, Z(362), .05, 'grey') if False else None
    v = y(0, 536.6); F.lathe([(.9, -.03), (.9, .08), (.62, .16), (.42, .34), (.38, .74), (.46, .98), (.8, 1.08), (.8, 1.3), (.55, 1.4), (0, 1.42)], 0, v, Z(536.6), 'y', 34, 'grey')
    hatch(F, 0, y(0, 527.6), Z(527.6), 1.6, .95); hatch(F, 0, y(0, 555), Z(555), 1.4, 1.2); hatch(F, 0, y(0, 480.6), Z(481.2), 1.0, .9); skylight(F, 0, y(0, 389), Z(389), 1.8, 2.6); F.lathe([(.4, 0), (.4, .08), (.3, .14), (.28, .6), (.42, .66), (0, .72)], 0, y(0, 608), Z(607.4), 'y', 22, 'grey')
    a, b = Z(608.6), y(0, 608.6); F.tube([(0, b, a), (0, b+7.6, a-.35)], .06, 8, 'grey'); [F.rod((q*.45, b, a+1.4), (0, b+3.0, a-.12), .028, 5, 'grey') for q in (1, -1)]; F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+7.6, a-.35, 'y', 12, 'grey')


def skylight(p, x, y, z, w, l):
    p.box(w, .34, l, x, y+.17, z, .03, 'grey'); [p.add([(x, y+.62, z-l/2), (x, y+.62, z+l/2), (x+s*w/2, y+.34, z+l/2), (x+s*w/2, y+.34, z-l/2)], [(0, 1, 2, 3)[::-s]], 'grey') for s in (1, -1)]; [p.add([(x-w/2, y+.34, z+e*l/2), (x+w/2, y+.34, z+e*l/2), (x, y+.62, z+e*l/2)], [(0, 1, 2)[::e]], 'grey') for e in (1, -1)]
    a = math.atan2(.28, w/2)
    for s in (1, -1): [(p.push(T(x+s*w/4, y+.485, z+l*(k-.5)/2) @ RZ(-s*a)), p.box(w*.38, .04, l*.34, 0, .02, 0, .01, 'grey'), p.cube(w*.28, .02, l*.26, 0, .045, 0, 'glass'), p.pop()) for k in (0, 1)]


# ---- her after superstructure ----------------------------------------------------------------------------------------------------------------------
E1 = [(12.6, 467.6), (28.4, 437.6), (28.4, 426.4), (17.6, 404.8)]
E2 = [(5.8, 433.4), (15.8, 415.6), (16.6, 405.6)]
EP = [(6.6, 435.2), (17.6, 416.4), (18.4, 404.6)]


def after(out):
    A = P('After_Superstructure'); out.append(A); A.crease = 26; e = q_(E1); o = both(e); A.prism(o, lambda x, z: qd(x, z)-.06, AD-.08, 'grey', bottom=False, top=False); footband(A, o, qd); deck_plate(A, both([(x+.12*(x > 5), z) for x, z in e]), AD, .1, 'wood')
    fit(A, e, qd, AD-.1, [(0, .14, 'd'), (0, .28, 's'), (0, .42, 'g'), (0, .56, 's'), (0, .7, 'd'), (0, .85, 's'), (1, .25, 's'), (1, .75, 's'), (2, .12, 's'), (2, .28, 'd'), (2, .44, 's'), (2, .6, 'g'), (2, .74, 's'), (2, .9, 's')]); [A.port(w*FT, qd(0, Z(404.8))+1.5, Z(404.8), 'z+', .17) for w in (-13, -8, 8, 13)]; A.door(0, qd(0, Z(404.8))+.1, Z(404.8), 'z+', .8, 1.65)
    g = q_(E2); o = both(g); A.prism(o, AD-.02, AH-.08, 'grey', bottom=False, top=False); footband(A, o, AD); p = q_(EP); deck_plate(A, both(p), AH, .1, 'wood'); fit(A, g, AD, AH-.5, [(0, .16, 'd'), (0, .36, 's'), (0, .56, 's'), (0, .76, 'g'), (0, .92, 's'), (1, .3, 's'), (1, .7, 'd')]); fit(A, g, AD+2.0, AH, [(0, .3, 'p'), (0, .6, 'p'), (1, .5, 'p')]); knees(A, g, AH-.1, .55, 1.5, .5); [A.port(w*FT, AD+v, Z(405.6), 'z+', .17) for w in (-11, -4, 4, 11) for v in (1.5, 3.2)]
    A.wall([(p[0][0], p[0][1]), (p[1][0], p[1][1]), (p[2][0], p[2][1]), (-p[2][0], p[2][1]), (-p[1][0], p[1][1]), (-p[0][0], p[0][1])], AH-.3, AH+1.1, .04); A.tube([(x, AH+1.1, z) for x, z in p]+[(-x, z_) and (-x, AH+1.1, z_) for x, z_ in p[::-1]], .04, 6, 'grey'); [A.beam((s*lerp(a[0], b[0], t), AH, lerp(a[1], b[1], t)), (s*lerp(a[0], b[0], t), AH+1.05, lerp(a[1], b[1], t)), .05, .06, 'grey') for a, b in zip(p, p[1:]) for t in (.15, .4, .65, .9) for s in (1, -1)]
    rails(A, [(-p[0][0], p[0][1]), (p[0][0], p[0][1])], AH, closed=False, every=1.0)
    # the after control tower, armoured, with its hood and its own rangefinder; lamps either hand
    z = Z(426.8); A.lathe([(4.8*FT, AD), (4.8*FT, Y(72.8)), (4.6*FT, Y(73.4)), (0, Y(73.6))], 0, 0, z, 'y', 44, 'grey'); A.ring(4.82*FT, .03, 0, Y(69.4), z, 'y', 44, 4, 'grey'); [(A.push(T(0, Y(71.6), z) @ RY(t)), A.box(.66, .28, .1, 0, 0, 4.76*FT, .03, 'grey'), A.cube(.5, .1, .03, 0, 0, 4.76*FT+.055, 'black'), A.pop()) for t in (0, .9, -.9, 1.8, -1.8, pi)]; A.lathe([(2.6*FT, Y(73.4)), (2.6*FT, Y(75.2)), (2.0*FT, Y(76.0)), (0, Y(76.2))], 0, 0, z, 'y', 32, 'grey')
    A.push(T(0, 0, z) @ RY(pi)); A.door(0, AH+.1, 4.8*FT-.02, 'z+', .62, 1.5); A.pop()
    for sg in (1, -1):
        lamp24(A, sg*7.6*FT, AH, Z(428.2), sg*1.8); A.lathe([(.85, -.02), (.85, .06), (0, .06)], sg*9*FT, AH, Z(415.7), 'y', 40, 'grey'); [ready_box(A, sg*w*FT, AH, Z(a), .9, .8, .45, r) for w, a, r in ((14.8, 406.6, 0), (3.6, 420.4, 0), (4.4, 406.4, 0))]
        rails(A, [(sg*x, z) for x, z in e[:1]+e[1:]], AD, closed=False, every=1.6); [mushroom(A, sg*w*FT, AD, Z(a), .28, .8) for w, a in ((25.0, 432.0), (22.6, 424.0), (17.0, 444.0), (20.4, 414.4))]; [ready_box(A, sg*w*FT, AD, Z(a), 1.1, .85, .5, r) for w, a, r in ((21.0, 440.4, .5), (25.6, 428.4, pi/2))]
        A.stairs((sg*19.6*FT, qd(19*FT, Z(462)), Z(463.4)), (sg*19.6*FT, AD, Z(455.4)), .7); A.stairs((sg*12.6*FT, AD, Z(438.0)), (sg*12.0*FT, AH, Z(426.4)), .6) if False else A.rungs(sg*3.6*FT, AD+.3, AH+.9, Z(433.4)+.06, 'z-', .42, .33, .12)
        # carley floats leant on her after house
        for a in (411.6, 408.4): pass
        o2 = [(17.6*FT, Z(404.8)), (28.4*FT, Z(426.4))]; x, zz, W = wallspot(q_([(28.4, 426.4), (17.6, 404.8)])[0], q_([(28.4, 426.4), (17.6, 404.8)])[1], .36); A.push(T(sg*(x+.05), qd(x, zz)+.1, zz) @ RY(sg*W)); A.pop()
        x, zz = sg*20.2*FT, Z(418.0); B_ = A; B_.whaleboat(sg*23.0*FT, AD+.6, Z(431.0), 7.2, 1.9, .95, yaw=0, cover=True, gripes=()) if False else None


# ---- her mainmast ----------------------------------------------------------------------------------------------------------------------------------
MM = Z(411.0)
def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; r = table([(AH, .24), (Y(86), .22), (Y(122), .15), (Y(158), .05)]); pole(M_, (0, AH-.05, MM), (0, Y(158), MM), r); M_.lathe([(.5, 0), (.5, .1), (.3, .2), (0, .2)], 0, AH, MM, 'y', 24, 'grey'); ladder(M_, lambda v: (0, MM), AH+1.8, Y(84), .24, -1)
    y = Y(84.6); o = both(q_([(5.0, 416.0), (5.0, 407.0), (3.4, 405.4)])); deck_plate(M_, o, y, .09); lines_on(M_, o+[o[0]], y, h=1.05, every=.9); [(M_.push(T(0, y-.09, MM) @ RY(t)), M_.side([(.2, 0), (1.5, 0), (1.5, -.1), (.24, -1.5)], .06, 0, mat='grey'), M_.pop()) for t in (.8, -.8, 2.3, -2.3)]; [lamp24(M_, q*.95, y, MM+.0, q*1.6) for q in (1, -1)]
    yard_on(M_, Y(84), MM+.35, 3.4, .07); yard_on(M_, Y(124), MM+.2, 3.6, .06); M_.lathe([(.09, 0), (.13, .08), (0, .18)], 0, Y(158), MM, 'y', 12, 'dark')
    for q in (1, -1): M_.rod((q*.15, Y(120), MM), (q*17.0*FT, AH+.1, Z(414)), .014, 4, 'rail'); M_.rod((q*.15, Y(120), MM), (q*20*FT, AD+.1, Z(424)), .014, 4, 'rail')


# ---- the admiral's walk, round her stern ---------------------------------------------------------------------------------------------------------------
def sternwalk(out):
    W = P('Stern_Walk'); out.append(W); W.crease = 30; y0, y1 = Y(36.9), Y(42.6)
    I = [(12.4, 598.6), (9.4, 603.0), (6.4, 607.4), (3.2, 610.4), (0, 612.0)]; O = [(16.2, 599.2), (14.8, 604.6), (11.6, 610.4), (7.0, 615.8), (3.0, 618.6), (0, 619.2)]; i_, o_ = q_(I), q_(O)
    pol = o_[::-1]; pol = o_[::-1]+i_; full = [(-x, z) for x, z in o_[:-1]]+o_[::-1]                                   # round her stern from starboard to port
    for y, th, m in ((y0, .1, 'wood'), (y1, .07, 'grey')):
        for sg in (1, -1): deck_plate(W, side(i_[::-1]+o_, sg)[::-1] if False else [(sg*x, z) for x, z in (i_+o_[::-1])][::sg], y, th, m)
    pts = [(x, z) for x, z in full]; W.tube([(x, y0+1.0, z) for x, z in pts], .04, 6, 'grey'); W.tube([(x, y0+.1, z) for x, z in pts], .03, 6, 'grey'); W.tube([(x, y1-.02, z) for x, z in pts], .045, 6, 'grey')
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.34)); at = lambda t, y: (lerp(ax, bx, t), y, lerp(az, bz, t))
        for k in range(n): W.rod(at(k/n, y0+.1), at((k+1)/n, y0+1.0), .013, 4, 'rail'); W.rod(at((k+1)/n, y0+.1), at(k/n, y0+1.0), .013, 4, 'rail')
        for t in (0, .5): W.rod(at(t, y0), at(t, y1), .035, 7, 'grey')
    for sg in (1, -1):
        for w, a, w1, a1 in ((15.0, 600.0, 9.4, 600.4), (11.6, 608.4, 6.2, 604.6), (5.0, 616.0, 2.6, 610.6)): z1 = Z(a1); W.rod((sg*w*FT, y0-.1, Z(a)), (sg*max(.2, L.half(z1, Y(32.4))-.05), Y(32.4), z1), .06, 8, 'grey')
        x, z = sg*QE(Z(603)), Z(603); W.push(T(x, y0+.05, z) @ RY(sg*(pi/2+.62))); W.door(0, 0, .0, 'z+', .72, 1.6); W.pop()


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f = Z(254.6)
    for q in (1, -1):
        for a, b in ((3.2, 3.4), (1.6, 1.7)): span((q*a, Y(160), f-.2), (q*b, Y(124), MM+.2), 1.4)
        for t in (.46, .62, .78, .92): w.rod((q*6.4*t, Y(130), Z(253.2)), (q*(2.6+3.2*(t-.4)), S2+1.0, Z(258.0)), .008, 3, 'rail')
        w.rod((q*.12, Y(170), f), (q*8*FT, TOP+.1, Z(252.6)), .014, 4, 'rail'); w.rod((q*1.6, Y(132), Z(250.6)), (q*35.8*FT, SD+.1, Z(262.0)), .018, 4, 'rail'); w.rod((q*1.6, Y(132), Z(250.6)), (q*36.4*FT, SD+.1, Z(253.0)), .018, 4, 'rail')
        span((q*3.4, Y(124), MM+.2), (q*7.2*FT, qd(2, Z(600))+1.1, Z(602.0)), 1.0)
        for z, c in ((F1, 6.9*FT), (F2, 6.7*FT)):
            for e in (-1, 1): a = z+e*7.0; w.rod((q*c*.75, Y(103), z+e*c*.66), (q*min(9.4, (FE(a) if A_(a) < 326 else 9.6)-.5), (on(8, a) if A_(a) < 326 else qd(9, a))+.05, a) if not (z == F1 and e > 0) else (q*9.0, SD+.05, Z(258)), .012, 3, 'rail')
    span((.5, Y(174), f), (.6, fc(0, Z(10))+5.4, Z(8.6)), 1.6)
