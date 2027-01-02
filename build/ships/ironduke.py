"""(Remodeled) HMS Iron Duke as the owner's large pictures show her (2 Jan 2027), rebuilt for a second war: ten 13.5-inch in five twins on her centreline, twelve
6-inch, ten of them in round bays under her forecastle deck and two over them, eight 4-inch high-angle guns in four shielded twins, eight-barrelled pom-poms riding on the roofs of B and X,
four-barrelled ones on her bridge wings and by her after house, quadruple machine guns. Her upperworks are in ironduke_up.py, traced through a camera solved for each picture.
Her hull, her decks' edges and the places of her turrets are off her own yard's plans of her as fitted (a quarter of an inch to the foot), which the pictures agree with.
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
import random, sys
import royalnavy as rn
import bismarck as bk
import guns as light, rndd
import ironduke_up as up, traced as tr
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
def QE(z):
    a = A_(z); u = _Q(a)*FT
    if a < 512 or a > 611.9: return u
    v = L.half(z, Y(MH))+.004; return lerp(u, v, min(1, (a-512)/26))
_fh = table([(6.5, 55.0), (20, 54.2), (60, 53.2), (100, 52.5), (150, 52.0), (260, 52.0), (333, 52.2)])
FH = lambda z: Y(_fh(A_(z)))
def fc(x, z): w = max(FE(z), .3); return FH(z)+.021*w*max(0, 1-(x/w)**2)                  # her forecastle deck
def qd(x, z): return MD(x, z)                                                            # her upper deck, and her quarterdeck, which is the same one
def on(x, z): return fc(x, z) if A_(z) < 332 and abs(x) <= FE(z)+.02 else qd(x, z)
bk.on = on
SD, CD, S1, S2, S3, S4 = Y(59.4), Y(68.9), Y(77.0), Y(85.4), Y(94.6), Y(102.4)              # shelter deck, conning tower platform, sea cabin, chart house, compass, primary control
AD, AH = Y(52.4), Y(65.4)                                                                # her after house's two decks

# ---- her mountings ------------------------------------------------------------------------------------------------------------------
KINDS = {**rn.KINDS, 'pom4': rndd.KINDS['pom4'], 'aa1': light.KINDS['aa1'], 'bl135r': (up.turret_top(rn.KINDS['bl135'][0]), 2)}
TT = [('A', 150.8, 55.1, 0), ('B', 194.6, 64.5, 0), ('Q', 357.7, 48.4, pi), ('X', 459.5, 57.0, pi), ('Y', 503.5, 47.8, pi)]
CS = [(37.4, 247.6), (36.0, 220.8), (34.2, 194.6), (29.9, 170.4), (24.8, 144.6)]              # her battery, from aft: the pedestals
UP6 = (11.3, 15.84); HA4 = [(9.5, 18.6), (8.35, 10.4)]
BAYS = [(Z(a)+(2.9 if i == 0 else 3.7), Z(a)-(2.5 if i == 0 else 1.85)) for i, (_, a) in enumerate(CS)]      # (fore end, after end) of the bay each gun stands in
SEATS = [('bl135r' if n in 'BX' else 'bl135', f'Turret_{n}', 0, Y(h), Z(a), r) for n, a, h, r in TT]
for n, a, h, r in TT:
    if n in 'BX': SEATS.append(('pom8', f'Pom_{n}', 0, Y(h)+3.13, Z(a)-(1.55 if r == 0 else -1.55), r))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, a) in enumerate(CS): SEATS.append(('bl6c', f'Case_{s}{5-i}', sg*w*FT, qd(w*FT, Z(a))+.02, Z(a), sg*(.16 if i else pi-.2)))
    SEATS.append(('bl6c', f'Case_{s}6', sg*UP6[0], FH(UP6[1])+.16, UP6[1], sg*(pi-.25)))
    for i, ((x, z), y) in enumerate(zip(HA4, (up.SD, up.H2))): SEATS.append(('qf4', f'Four_{s}{i+1}', sg*x, y+.06, z, sg*(.3 if i == 0 else 1.9)))
    SEATS += [('pom4', f'Pom_{s}1', sg*3.1, up.W1+.01, 15.6, sg*pi/2), ('pom4', f'Pom_{s}2', sg*up.GT[0], 7.19, up.GT[1], sg*pi/2)]
    SEATS += [('vick05', f'MG_{s}1', sg*10.15, fc(10.15, 30.6)+.02, 30.6, sg*pi/2), ('vick05', f'MG_{s}2', sg*2.9, up.AU+.06, -34.5, sg*2.2), ('aa1', f'Oer_{s}', sg*3.35, up.GS+.02, 17.6, sg*pi/2)]
SEATS.append(('aa1', 'Oer_C', 0, 15.3, 23.9, 0)); SEATS.append(('aa1', 'Oer_M', 0, 18.35, -33.1, pi))
SEATS.sort(key=lambda s: s[1]); KINDS = {k: ((up.grey_(v[0]), v[1]) if k in ('bl135', 'bl135r', 'bl6c', 'qf4', 'pom8', 'pom4', 'vick05', 'aa1') else v) for k, v in KINDS.items()}
SHEET = {'main': ['bl135', 'bl135r'], 'sec': ['bl6c'], 'names': ['A', 'B', 'Q', 'X', 'Y'], 'on': {'Pom_B': 'B', 'Pom_X': 'X'}, 'aa': [
    ('qf4', '4" QF Mk XVI twin', 102, 3.0, 5000, 'dp', (-.175, 1.40), ['Her eight 4-inch high-angle guns, in four shielded twins, two a side abreast her bridge and her funnel.'], 'dp'),
    ('pom8', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pompom', (-.17, 1.40), ['Two eight-barrelled pom-poms, on platforms over the roofs of B and X turrets, which carry them round.']),
    ('pom4', '2-pdr Mk VII quad', 40, .6, 3000, 'pom', (-.17, 1.40), ['Four four-barrelled ones: on the wings of her bridge and in the round tubs by her after house.']),
    ('vick05', '0.5 in Vickers Mk III', 13, .15, 1400, 'mg', (-.17, 1.40), ['Her quadruple half-inch machine guns, two a side.']),
    ('aa1', '20 mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her single light guns: by her wheelhouse, over her conning tower and at her mainmast.'])]}
VIEWS = {'plan': ((-900, 14, 0), (0, 13, 0), 12.4), 'bow': ((78, 32, 150), (0, 8, 24), 32), 'quarter': ((-80, 36, -152), (0, 8, -26), 32), 'port': ((250, 18, 0), (0, 14, 0), 45), 'stbd': ((-250, 18, 0), (0, 14, 0), 45), 'top': ((0, 420, 0), (0, 0, .01), 27),
         'bridge': ((30, 30, 60), (0, 16, 24), 40), 'bridgeb': ((-34, 34, -14), (0, 17, 20), 40), 'nav': ((16, 27, 48), (0, 20, 24), 36), 'mid': ((40, 26, -12), (0, 9, 2), 44), 'after': ((34, 26, -66), (0, 9, -36), 40), 'fore': ((26, 20, 90), (0, 6, 62), 44),
         'stern': ((22, 12, -122), (0, 4, -86), 40), 'under': ((34, -10, -112), (0, -4, -72), 34), 'case': ((38, 12, 62), (9, 6, 34), 36), 'nose': ((20, 9, 118), (0, 3, 82), 40), 'tops': ((22, 42, 44), (0, 34, 18), 34)}
# her big searchlights are the game's own (shared/lampSeats.js), set on these
LAMPS = [(6.05, 12.72, 17.75, 1), (5.0, 12.62, 15.75, 1), (4.1, 17.92, 8.62, 1), (.98, 17.56, -29.6, 1)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, across=12, camber=.02, paint=lambda z: 'wood'); H.crease = 40; trim(H, Y(MH), Z(STEP)); out.append(H)
    up.SEA = sys.modules[__name__]; underwater(out); quarter(out); forward(out); sides(out); battery(out); forecastle(out); barbettes(out); up.shelter(out, UP6, HA4[1]); up.conning(out); up.bridge(out); up.foremast(out); up.funnel(out); up.boats(out); up.after(out); up.mainmast(out); up.decks(out, L, ME, QE, Z(STEP)); up.sternwalk(out, QE, L); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'bl135': 28, 'bl135r': 28, 'bl6c': 30, 'pom8': 30, 'vick05': 32, 'aa1': 35})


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
    for q in (1, -1): up.rudder_(K, q*5.8*FT)
    bilge_keel(K, L, Z(452), Z(178), y=lambda z: Y(4.6)+.0011*abs(z)**1.55, d=.75)


# ---- her quarterdeck's side, let in on her main deck abaft X turret -------------------------------------------------------------------
QZ = [Z(a) for a in (STEP, 488.5, 491, 494, 497, 500, 504, 512, 520, 528, 536, 541, 545, 550, 555, 560, 565, 570, 575, 580, 585, 590, 594, 598, 601, 604, 606, 608, 609.5, 610.7, 611.6, 612)]
QH = lambda z: K_.L.sheer(z)
def port_(p, x, y, z, w, r=.17): p.push(T(x, y, z) @ RY(w)); p.port(0, 0, 0, 'z+', r); p.pop()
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
        zs = [Z(a) for a in (540, 548, 556)]; S.tube([(sg*(max(L.half(z, y0), QE(z) if A_(z) < 611 else 0)+.01), y0, z) for z in zs], .04, 6, 'grey')
        rng = random.Random(3)
        for a in (506, 511.5, 519, 526, 531.5, 543, 549, 554.6, 562, 567, 573.4, 579, 584.6, 590.4): z = Z(a); W = math.atan2(QE(z-.3)-QE(z+.3), .6); port_(S, sg*QE(z), Y(41.4), z, sg*(pi/2-W), .2)
        for a in (507.5, 532.5): z = Z(a); S.push(T(sg*QE(z), 0, z) @ RY(sg*(pi/2-math.atan2(QE(z-.3)-QE(z+.3), .6)))); S.rungs(0, Y(MH)+.15, QH(z)-.05, 0, 'z+', .5, .34, .1); S.pop()
        x = 10.4; S.lathe([(.45, 0), (.45, .5), (.52, .55), (.5, .72), (0, .8)], sg*x, y0, -58.3, 'y', 26, 'grey')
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
        marks = [(A_(f), A_(b)) for f, b in BAYS[::-1]]; e = 135                                 # (fore end, after end) of each bay, from forward
        for a, b in marks:
            if a > e: fwall(F, Z(a), Z(e), lo, hi, sg)
            fwall(F, Z(b), Z(a), lambda z: FH(z)-.3, hi, sg); e = b
        fwall(F, Z(262), Z(e), lo, hi, sg); fwall(F, Z(281), Z(262), lo, hi, sg); fwall(F, Z(327), Z(281), lo, hi, sg, 40); fwall(F, Z(332.3), Z(327), lo, hi, sg, 8)
        zz = [Z(a) for a in [*far[:-1], *[lerp(135, 332.2, i/150) for i in range(151)]]]; F.tube([(sg*(FE(z)+.012), FH(z)+.01, z) for z in zz], .05, 6, 'grey'); F.tube([(sg*(FE(z)-.3), fc(FE(z)-.3, z)+.045, z) for z in zz[6:140]], 1, mat='grey', sq=(.06, .09))
        F.tube([(sg*(ME(z)+.015), K_.L.sheer(z)+.012, z) for z in [Z(lerp(102, STEP-.2, i/170)) for i in range(171)]], .05, 6, 'grey')
        # scuttles, the doors in the slanting screens abaft
        for z in (88.1, 84.2, 82.1, 79.4, 77.0, 75.5, 70.6, 69.0, 67.5, 65.1, 62.4, 59.7, 56.9, 54.2): W = math.atan2(FE(z-.3)-FE(z+.3), .6); port_(F, sg*FE(z), FH(z)-.86, z, sg*(pi/2-W), .2)
        o = [(FE(Z(a)), Z(a)) for a in (326, 283)]; [port_(F, sg*lerp(o[0][0], o[1][0], t), Y(48.4), lerp(o[0][1], o[1][1], t), sg*wa) for wa in (pi/2-math.atan2(o[1][0]-o[0][0], o[0][1]-o[1][1])*-1,) for t in (.12, .3, .5, .8)]
        o = [(FE(Z(a)), Z(a)) for a in (280, 263)]; None


def battery(out):
    """Her five bays a side: in each the gun's round shield stands on a low drum let into the edge of her upper deck, under the lip of her forecastle deck; the wall is stepped in round it."""
    B = P('Battery'); out.append(B); B.crease = 30; lo, hi = (lambda x, z: qd(x, z)-.05), (lambda x, z: fc(x, z)-.05)
    for sg in (1, -1):
        for i, ((w, a), (zf, zb)) in enumerate(zip(CS, BAYS)):
            x, z = w*FT, Z(a); d = x-1.62; e = lambda q: FE(q)-.03; o = [(e(zf), zf), (max(d, e(zf)-1.9), zf-.05), (d, zf-.9), (d, zb+.35), (d+.5, zb), (e(zb), zb)]
            p = [(sg*a_, b_) for a_, b_ in o]; B.wall(p if sg < 0 else p[::-1], lo, hi, .07); B.wall(p[::-1] if sg < 0 else p, lo, hi, .07)
            for a_, b_ in (o[0], o[-1]): B.beam((sg*(a_+.0), lo(a_, b_), b_), (sg*(a_+.0), hi(a_, b_), b_), .12, .12, 'grey')
            # the drum: round outboard, run back into the wall either hand
            y0, y1 = qd(x, z)-.03, qd(x, z)+.66; r = 1.72; h = [(x+r*math.cos(t), z+r*math.sin(t)) for t in [lerp(-pi/2, pi/2, k/18) for k in range(19)]]; q = [(d-.05, z-r)]+h+[(d-.05, z+r)]; q = [(min(u, max(ME(v), FE(v))+.03), v) for u, v in q]; q = side(q, sg); q = q if up.area_(q) > 0 else q[::-1]
            B.prism(q, y0, y1, 'grey', bottom=False); B.tube([(u, y1, v) for u, v in q], .035, 6, 'grey', closed=True); B.ring(1.5, .05, sg*x, hi(x, z)-.06, z, 'y', 40, 5, 'grey')
            # the lip's underside over the bay, its frames
            n = 8; zz = [lerp(zb, zf, k/n) for k in range(n+1)]; B.add([(sg*u, FH(v)-.31 if u > d+.1 else FH(v)-.1, v) for v in zz for u in (d-.1, FE(v)-.0)], [f if sg < 0 else f[::-1] for f in [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(n)]], 'grey')
            B.door(0, 0, 0, 'z+', .0, .0) if 0 else None
            for v in (zf-1.3, zf-2.6) if i else (): B.tube([(sg*(FE(v)-.2), qd(FE(v), v)-.02, v), (sg*(FE(v)-.2), FH(v)-.3, v)], .045, 8, 'grey')


# ---- on her side ------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); stem = lambda y: L.z(L.stem((y-L.base)/FT))
    F.tube([(0, y, stem(y)+.02) for y in [lerp(Y(1), Y(45), i/34) for i in range(35)]], .1, 8, 'hull'); F.tube([(0, y, Z(6.5)+.06) for y in [lerp(Y(44.9), FH(Z(6.5)), i/6) for i in range(7)]], .13, 10, 'grey')
    SH = K_.L.sheer
    for sg in (1, -1):
        [side_port(F, L, sg, z, 4.0, .17) for z in (87.6, 85.6, 84.2, 81.2, 78.3, 75.5, 72.2, 67.0, 64.4, 62.2, 60.7, 59.2, 57.5, 55.8, 54.4)]; [side_port(F, L, sg, z, 1.55, .17) for z in (-76.4, -79.6, -82.6, -85.2, -87.3)]
        # her belt: its lips, its butts, its ends
        for h, a0, a1 in ((24.4, 60, 560),): F.tube([(sg*(L.half(Z(a), Y(h))+.005), Y(h), Z(a)) for a in [lerp(a0, a1, i/150) for i in range(151)]], 1, mat='grey' if h > 28.5 else 'hull', sq=(.05, .05))
        for a in (): F.tube([(sg*(L.half(Z(a), Y(h))+.004), Y(h), Z(a)) for h in (30, 33.5, 37)], .018, 4, 'grey')
        for a in (118, 472):                                                     # rungs up her side
            v = Y(30.5); z = Z(a); top_ = SH(z) if a < 486 else Y(MH)
            while v < top_-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for a in (262, 430): z = Z(a); F.tube([(sg*(L.half(z, Y(42.4))-.05), Y(42.4), z), (sg*(L.half(z, Y(42))+.1), Y(42), z), (sg*(L.half(z, Y(35))+.1), Y(35), z)], .05, 6, 'grey')
        for a in (331,): z = Z(a); F.beam((sg*(L.half(z, Y(42))+.1), Y(43), z), (sg*(L.half(z, Y(31))+.12), Y(31), z), .26, .5, 'grey')
        # her torpedo tubes' sluice doors
        for a in (118, 543): z, y = Z(a), Y(16.2); W = math.atan2(L.half(z-.6, y)-L.half(z+.6, y), 1.2); F.push(T(sg*(L.half(z, y)+.02), y, z) @ RY(sg*(pi/2-W))); F.lathe([(.46, -.2), (.46, .05), (.38, .08), (0, .08)], 0, 0, 0, 'z', 24, 'hull'); F.ring(.42, .03, 0, 0, .06, 'z', 24, 5, 'hull'); F.pop()
        z0 = Z(470); F.tube([(sg*(FE(z)-.42 if A_(z) < 330 else ME(z)-.5), (FH(z) if A_(z) < 330 else qd(ME(z)-.5, z))+.5, z) for z in [lerp(6.5, -12.5, i/8) for i in range(9)]], .13, 10, 'grey') if 0 else F.tube([(sg*(ME(z)-.42), qd(ME(z)-.42, z)+.5, z) for z in [lerp(5.0, -13.0, i/10) for i in range(11)]], .13, 10, 'grey'); [F.beam((sg*(ME(z)-.42), qd(ME(z), z), z), (sg*(ME(z)-.42), qd(ME(z), z)+.4, z), .1, .14, 'grey') for z in (4.4, -2.0, -6.6, -12.0)]      # a boom laid along her deck's edge
        # her anchors home in their hawses, two to starboard and one to port
        for z in ((87.55,) if sg > 0 else (87.55, 83.3)):
            y = 6.1; b_ = lambda zz, yy: lerp(min(FE(zz), ME(zz)), FE(zz), max(0, min(1, (yy-SH(zz))/(FH(zz)-SH(zz))))) if yy > SH(zz) else L.half(zz, yy); x = b_(z, y); w = math.atan2(b_(z-.6, y)-b_(z+.6, y), 1.2); v = math.atan2(b_(z, y+.6)-b_(z, y-.9), 1.5); tr.anchored(F, T(sg*(x-.02), y, z) @ RY(sg*(pi/2-w)) @ RX(v), -sg*.75)


# ---- her forecastle deck ----------------------------------------------------------------------------------------------------------------
def bitts_(F, x, y, z, yaw=0.0, k=1.0):
    with F.at(T(x, y, z) @ RY(yaw)): F.box(.62*k, .07, 1.9*k, 0, .035, 0, .02, 'grey'); [F.lathe([(.27*k, .05), (.27*k, .12), (.21*k, .17), (.2*k, .74), (.28*k, .8), (.28*k, .88), (0, .92)], 0, 0, e*.55*k, 'y', 18, 'grey') for e in (1, -1)]


def forecastle(out):
    F = P('Forecastle'); out.append(F); y = lambda w, a: fc(w*FT, Z(a))
    up.foredeck(F)
    for sg in (1, -1):
        for w, a, r, h in ((13.2, 40, .26, .7), (17.4, 56, .26, .7), (20.1, 75, .26, .7), (21.6, 96, .26, .7), (22.4, 117, .26, .7), (27.6, 150, .28, .75), (36.2, 192, .28, .75), (38.9, 226, .28, .75)): mushroom(F, sg*w*FT, y(w, a), Z(a), r*.85, h)
        for w, a, r in ((13.8, 133.6, 0), (24.6, 184.0, 0)): ready_box(F, sg*w*FT, y(w, a), Z(a), 1.1, .85, .5, sg*r)
        for w, a in ((13.0, 128.0),): hosereel(F, sg*w*FT, y(w, a), Z(a), 0, .34, .5)
        cable_drum(F, sg*17.6*FT, y(17.6, 119.8), Z(108.6), sg*.6, .5, .8)
        zz = [Z(lerp(9, 250, i/110)) for i in range(111)]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.8)
        zz = [Z(lerp(283, 326, i/12)) for i in range(13)]; rails(F, [(sg*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=1.6)
        x, z = .95, 90.3; v = fc(x, z); F.push(T(sg*(x+.1), v, z) @ RY(sg*.5)); F.tube([(0, .02, 1.2), (.06, .2, .75), (.1, .56, .33), (.1, .64, 0), (.1, .56, -.33), (.06, .2, -.75), (0, .02, -1.2)], .13, 10, 'grey'); F.box(.3, .12, 2.5, 0, .03, 0, .04, 'grey'); F.pop()
        x, z = FE(86.9)-.5, 86.9; F.push(T(sg*x, fc(x, z), z) @ RY(sg*.35)); F.box(.3, .12, 1.7, 0, .05, 0, .04, 'grey'); [F.tube([(0, .1, e*.8), (0, .5, e*.75), (0, .66, e*.35)], .11, 9, 'grey') for e in (1, -1)]; F.pop()
        for z in (75.9, 48.2): bitts_(F, sg*(FE(z)-.85), fc(FE(z)-.85, z), z, sg*math.atan2(FE(z-.5)-FE(z+.5), 1), .85)
        for a in (58, 82, 126): z = Z(a); fairlead_(F, sg*(FE(z)-(.55 if a == 14 else .24)), fc(FE(z), z), z, sg*math.atan2(FE(z-.5)-FE(z+.5), 1))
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


def semaphore(p, x, y, z, yaw):
    """A semaphore on its post, its two arms down."""
    with p.at(T(x, y, z) @ RY(yaw)): p.rod((0, 0, 0), (0, 2.6, 0), .05, 8, 'grey'); p.box(.2, .3, .16, 0, 2.5, 0, .03, 'dark'); p.side([(.08, 2.5), (.2, 2.5), (.3, 1.2), (.1, 1.2)], .02, .06, mat='grey'); p.side([(-.08, 2.5), (-.2, 2.5), (-.3, 1.2), (-.1, 1.2)], .02, -.06, mat='grey')


def lamp24(p, x, y, z, yaw):
    """A twenty-four inch signalling projector on its pedestal."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.34, 0), (.34, .05), (.14, .1), (.12, .85), (.2, .92), (0, .92)], ax='y', seg=18, mat='grey'); [p.beam((q*.38, .92, 0), (q*.38, 1.44, 0), .05, .1, 'grey') for q in (1, -1)]; p.beam((-.38, .94, 0), (.38, .94, 0), .08, .12, 'grey')
        p.lathe([(0, -.38), (.28, -.35), (.34, -.24), (.34, .3), (.37, .31), (.37, .37), (.31, .37), (.31, .3), (0, .3)], 0, 1.4, 0, 'z', 26, 'grey'); p.lathe([(.31, .315), (0, .315)], 0, 1.4, 0, 'z', 26, 'glass'); [p.cube(.6, .02, .02, 0, 1.4+e, .335, 'dark') for e in (-.2, -.1, 0, .1, .2)]


def binnacle(p, x, y, z):
    with p.at(T(x, y, z)): p.lathe([(.3, 0), (.3, .05), (.2, .1), (.17, .8), (.26, .86), (.26, 1.0), (.2, 1.2), (.1, 1.32), (0, 1.34)], ax='y', seg=20, mat='grey'); [p.sphere_(.1, q*.38, .95, 0) if hasattr(p, 'sphere_') else p.lathe([(0, -.11), (.08, -.08), (.11, 0), (.08, .08), (0, .11)], q*.36, .95, 0, 'y', 12, 'dark') for q in (1, -1)]


def winch(p, x, y, z, yaw):
    with p.at(T(x, y, z) @ RY(yaw)): p.box(1.3, .16, 1.3, 0, .08, 0, .03, 'grey'); [p.side([(-.5, .16), (.5, .16), (.3, .9), (-.3, .9)], .07, e, mat='grey') for e in (-.5, .5)]; p.cyl(.24, .94, 0, .62, 0, 'x', 20, .02, 'dark'); p.cyl(.16, 1.5, 0, .5, .4, 'x', 16, .02, 'grey'); [p.lathe([(.2, -.12), (.14, 0), (.2, .12), (0, .13)], e, .62, 0, 'x', 16, 'dark') for e in (-.72, .72)]


def trunk_v(p, x, y, z, w, l, h):
    """A boiler room's vent: a box with its louvres, a coaming round the top."""
    p.box(w, h, l, x, y+h/2, z, .04, 'grey'); p.box(w+.14, .1, l+.14, x, y+h, z, .03, 'grey'); [p.beam((x-w*.42, y+h+.06, z-l/2+l*(i+.5)/6), (x+w*.42, y+h+.06, z-l/2+l*(i+.5)/6), .05, .05, 'dark') for i in range(6)]
    for s in (1, -1): [p.beam((x+s*(w/2+.02), y+.35+.24*k, z-l*.38), (x+s*(w/2+.02), y+.35+.24*k, z+l*.38), .04, .07, 'dark') for k in range(4)]


# ---- her upper deck amidships, round Q turret -----------------------------------------------------------------------------------------------------
def skylight(p, x, y, z, w, l):
    p.box(w, .34, l, x, y+.17, z, .03, 'grey'); [p.add([(x, y+.62, z-l/2), (x, y+.62, z+l/2), (x+s*w/2, y+.34, z+l/2), (x+s*w/2, y+.34, z-l/2)], [(0, 1, 2, 3)[::-s]], 'grey') for s in (1, -1)]; [p.add([(x-w/2, y+.34, z+e*l/2), (x+w/2, y+.34, z+e*l/2), (x, y+.62, z+e*l/2)], [(0, 1, 2)[::e]], 'grey') for e in (1, -1)]
    a = math.atan2(.28, w/2)
    for s in (1, -1): [(p.push(T(x+s*w/4, y+.485, z+l*(k-.5)/2) @ RZ(-s*a)), p.box(w*.38, .04, l*.34, 0, .02, 0, .01, 'grey'), p.cube(w*.28, .02, l*.26, 0, .045, 0, 'glass'), p.pop()) for k in (0, 1)]


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    f, m = 14.3, up.MM
    for q in (1, -1):
        for a, b in ((3.6, 2.9), (1.8, 1.4)): span((q*a, 48.0, f), (q*b, 28.66, m), .9)
        for t, x, z in ((.62, 3.1, 18.6), (.72, 3.6, 17.0), (.82, 4.0, 15.6), (.95, 4.3, 14.6), (.5, 2.6, 19.4)): w.rod((q*10*t, 31.0, 16.8), (q*(x+1.2), up.W2+1.4, z-3.4), .01, 3, 'rail')
        for x, z in ((4.3, 17.2), (2.0, 12.7), (.9, 12.2)): w.rod((q*.15, 42.3, f), (q*x, 31.2, z), .014, 4, 'rail')
        w.rod((q*.1, 50.3, f), (q*3.7, 40.95, f+.1), .012, 4, 'rail'); w.rod((q*3.7, 48.0, f), (q*5.7, 41, f+.1), .008, 3, 'rail'); w.rod((q*.4, 31.1, 24.6), (q*.9, fc(0, 91)+2.2, 91.7), .012, 4, 'rail') if q > 0 else None
        for x in (1.2, 2.2, 2.9): w.rod((q*x, 28.6, m), (q*(x*.6+.3), 18.6, m-.6), .008, 3, 'rail')
        span((q*1.6, 28.6, m), (q*.25, qd(0, -90)+7.2, -91.6), .8)
    span((0, 50.3, f), (0, fc(0, 91)+2.4, 91.8), 1.2)
