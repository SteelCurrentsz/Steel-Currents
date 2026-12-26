"""Steel Currents: Naval Battles. USS Puerto Rico (CB-5), ordered with the Alaskas in 1940 and
never laid down: twelve 12-inch in four triples, sixteen 5-inch in eight twins, eight
quadruple Bofors, two funnels, two catapults and a crane aft.

She is the General Board's own cruiser of twelve 12-inch, preliminary design CA2-D of
18 January 1940 (Navy photograph S-511-6): every turret, mount, funnel, director, boat,
crane and catapult stands where that sheet stands it, on the decks it draws. What a
preliminary sheet leaves blank is filled in as the Navy finished the Alaskas in 1944, off its
photographs of the Guam: the round tower, the closed bridge with its rounded front, the
radars, quadruple Bofors for the 1.1-inch. Positions are frames (Z), feet of half-breadth,
feet over her base line (y). Her big searchlights are the
game's own (shared/lampSeats.js), and so are her catapults' girders."""
from common import *
from hullform import number, FT
from puertorico_lines import L, STATIONS, STERN, S as FS, D_ as HS
from parts import anchor, bilge_keel
import usn_cruiser as us
import usn_battleship as bb
from usn_cruiser import *
from usn_battleship import *
from decks import *

Z, y = L.z, L.y
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .018
K_ = Deck(L, CAM); MD, ME, at_edge = K_.MD, K_.ME, K_.at_edge
S1, S2, S3, S4, S5 = (y(h) for h in (56.5, 64.8, 73.4, 81.2, 89.4))                      # her superstructure deck, second level, signal bridge, navigating bridge, pilothouse top
P1, P2, P3 = (y(h) for h in (97.6, 106.0, 119.0))                                        # round her tower: lookouts, secondary conning, the air defence station


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def rr(*a, **k): return rr_(Z, *a, **k)
def tr(z0, z1, w, **k): return tear(Z(z0), Z(z1), w*FT, **k)
def arc(w, f, r, a0, a1, n=20, clip=99.0): return [(min(clip, w+r*math.sin(t)), f+r/4*math.cos(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]      # feet: round a circle from its after side, outboard first
def bow(w, f, d, n=10): return [(w*math.cos(t) if i < n else 0.0, f-d*math.sin(t)) for i, t in enumerate([pi/2*i/n for i in range(n+1)])]            # a rounded front, `d` frames deep
def tail(w, f, d, n=10): return [(w*math.sin(t) if i else 0.0, f+d*math.cos(t)) for i, t in enumerate([pi/2*i/n for i in range(n+1)])]              # and a rounded after end


KINDS = {k: us.KINDS[k] for k in ('t305c3', 's38t', 'aa4')}
TT = [(50.3, y(52.2)), (64.3, y(60.6)), (149.0, y(60.4)), (163.1, y(52.0))]
FIVE = [(38.4, 91.0, 0), (40.0, 106.2, 0), (40.0, 122.0, pi)]; FF, FA = 74.5, 138.6
QR = 8.6; QD = [(13.2, 34.5, None, .45), (19.6, 88.2, S4, 1.2), (16.4, 132.6, S2, 2.0), (28.0, 178.0, None, 2.3)]
SEATS = [('t305c3', 'Turret_1', 0, TT[0][1], Z(TT[0][0]), 0), ('t305c3', 'Turret_2', 0, TT[1][1], Z(TT[1][0]), 0), ('t305c3', 'Turret_3', 0, TT[2][1], Z(TT[2][0]), pi), ('t305c3', 'Turret_4', 0, TT[3][1], Z(TT[3][0]), pi),
         ('s38t', 'Five_F', 0, S2+RING, Z(FF), 0), ('s38t', 'Five_A', 0, S2+RING, Z(FA), pi)]
at = lambda w, f, v: MD(w*FT, Z(f)) if v is None else v
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(FIVE): SEATS.append(('s38t', f'Five_{s}{i+1}', sg*w*FT, S1+RING, Z(f), sg*a if a < 3 else a))
    for i, (w, f, v, a) in enumerate(QD): SEATS.append(('aa4', f'Bofors_{s}{i+1}', sg*w*FT, at(w, f, v)+PED+.05, Z(f), sg*a))

SHEET = {'main': ['t305c3'], 'sec': ['s38t'], 'names': ['A', 'B', 'C', 'D'], 'train': 2.5, 'aa': [
    ('aa4', '40mm Bofors quad', 40, .24, 3600, 'quad', (-.26, 1.57), ['Her eight quadruple Bofors: forecastle, bridge, after superstructure, quarterdeck.'])]}
FIT = dict(seed=5, dense=1.2, bridges=('Bridge', 'Navigating_Bridge', 'Pilothouse_Top', 'After_Control'))
VIEWS = {'bow': ((88, 34, 196), (0, 8, 34), 32), 'quarter': ((-94, 38, -200), (0, 8, -34), 32), 'port': ((352, 20, 0), (0, 11, 0), 44), 'stbd': ((-352, 20, 0), (0, 11, 0), 44), 'top': ((0, 366, 0), (0, 0, .01), 43),
         'bridge': ((42, 34, 76), (0, 17, 20), 34), 'bridgeaft': ((-42, 38, -26), (0, 17, 12), 38), 'fcsl': ((26, 22, 136), (0, 7, 96), 40), 'waist': ((52, 24, -30), (0, 10, -8), 44), 'waist2': ((-50, 22, 34), (0, 10, 4), 44),
         'after': ((36, 28, -84), (0, 12, -38), 38), 'quarterdeck': ((-36, 32, -126), (0, 6, -84), 42), 'stern': ((30, 20, -164), (0, 6, -120), 38), 'under': ((46, -18, -160), (0, -5, -94), 34), 'mast': ((34, 40, 50), (0, 30, 14), 38),
         'bow2': ((22, 9, 162), (0, 5, 122), 34), 'funnels': ((50, 28, 6), (0, 18, -6), 40), 'towr': ((-26, 34, 56), (0, 24, 20), 36), 'aftsup': ((-28, 26, -66), (0, 13, -32), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=42, camber=CAM, across=12, paint=lambda z: 'wood' if z < Z(20.8) else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); main_house(out); fore_houses(out); bridge(out); pilot_top(out); tower_(out); conning(out); funnels(out); masts(out)
    after_house(out); after(out); boats(out); waist(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t305c3': 30, 's38t': 30})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); f_, w_ = 1/FS, .864                         # her two skegs, as the Bureau gave the big ships of these years, an inboard shaft out of the end of each
    q = lambda *a, k=1.0: table([(f*f_, v*k) for f, v in a]); foot = q((148, 0), (199.0, 0), (200.2, 2.2), (201.2, 6.0), (202.0, 9.0), k=HS)
    I0, I1 = q((148, 20), (154, 16.8), (160, 14.4), (170, 12.6), (186, 11.5), (196, 11.6), (202, 12.2), k=w_), q((148, 17), (154, 14.4), (160, 12.4), (170, 11.0), (186, 9.7), (196, 10.4), (202, 12.1), k=w_)
    O0, O1 = q((148, 40), (154, 36.4), (160, 32.6), (166, 28.6), (172, 24.2), (178, 19.8), (186, 15.4), (192, 14.0), (198, 13.0), (202, 12.6), k=w_), q((148, 47), (154, 42), (160, 38), (166, 34.4), (174, 32.6), (182, 31.6), (188, 28.0), (193, 21.5), (198, 16.2), (201, 13.6), (202, 12.9), k=w_)
    for sg in (1, -1):
        R = []
        for g_ in (148, 150, 153, 157, 161, 165, 169, 173, 177, 181, 185, 188, 191, 194, 196.5, 198.5, 199.6, 200.5, 201.3, 202.0):
            f = g_*f_; z = Z(f); h0 = foot(f); top = max(L.k(f)+(.05 if g_ < 151 else .5), h0+.3); u = [0, .03, .1, .25, .45, .65, .85, 1]; g = 1 if g_ > 156 else (g_-148)/8
            a = [(lerp(I0(f), I1(f), t), h0+(top-h0)*t) for t in u]; b = [(lerp(O0(f), O1(f), t**1.15), h0+(top-h0)*t) for t in u]
            a[0] = (a[0][0]+.25*g, h0+.02); b[0] = (b[0][0]-.25*g, h0+.02); R.append([(sg*w*FT, y(h), z) for w, h in a]+[(sg*w*FT, y(h), z) for w, h in reversed(b)])
        K.loft(R, 'hull')
        x, v = sg*12.4*w_*FT, y(10.7*HS); K.lathe([(.11, 0), (.35, .6), (.52, 2.4), (.6, 6.0), (.61, 9.0), (.56, 10.6), (.42, 10.7), (0, 10.7)], x, v, Z(193.6*f_), '-z', 24, 'hull'); K.lathe([(.27, 0), (.27, .9), (0, .9)], x, v, Z(202.6*f_)+.1, '-z', 18, 'hull')
    K_.screws(K, [(30.4, 174.0, 11.6, 29.6, 189.0, 9.3, ((187.3, 22.6, 33.0),), 4.2)])
    for sg in (1, -1): x = sg*8.2*FT; rudder(K, [(y(.8), Z(198.8)), (y(10.4), Z(198.0)), (y(19.6), Z(197.4))], [(y(.8), Z(201.9)), (y(10.4), Z(202.6)), (y(21.6), Z(203.2))], .82, x=x); K.lathe([(.5, y(19.6)), (.5, y(23.8))], x, 0, Z(199.6), 'y', 20, 'hull')
    bilge_keel(K, L, Z(140), Z(71), y=lambda z: y(3.0+1.6*max(0, (Z(84)-z)*-1/17)**1.5 if z > Z(84) else 3.0+1.1*max(0, (Z(128)-z)/15)**1.5), d=.95)


# ---- on her side ----------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y(h), L.z(L.stem(h))+.02) for h in (4, 8, 12, 17, 22, 28, 33, 38, 43, 48, 53, 57, 59.5)], .085, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(Z(213), Z(-1.7), i/110) for i in range(111)]], .06, 6, 'grey')
        for f in (16.6, 43, 86, 114, 146, 186):
            z = Z(f); v = y(42.6 if 46 < f < 170 else 34.0); h1 = y(L.d(f)-1.2)
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for f0, f1 in ((42.4, 31.0), (190.4, 178.8)):                               # her boat booms housed along her sheer
            v = lambda z: y(L.d(L.f(z))-3.0); q_ = [(sg*(L.half(z, v(z))+.24), v(z), z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q_, .15, 10, 'wood'); [F.cube(.44, .12, .16, q_[k][0]-sg*.14, q_[k][1]-.17, q_[k][2], 'grey') for k in (0, 3, 6)]
        for f in range(24, 206, 11): z = Z(f); h = L.d(f); F.tube([(sg*(L.half(z, y(h-1.9))-.05), y(h-1.9), z), (sg*(L.half(z, y(h-1.9))+.1), y(h-2.1), z), (sg*(L.half(z, y(h-5))+.09), y(h-5), z)], .06, 6, 'grey')
        for f0, f1 in ((69.0, 63.4), (148.6, 143.0)):
            z0, z1 = Z(f0), Z(f1); z = (z0+z1)/2; x, v = sg*(ME(z)+.55), y(L.d(f1)-1.4); F.stairs((x, v-.05, z0), (x, v+.02, z1), .9); [F.beam((sg*(ME(e)-.3), v-.2, e), (x+sg*.46, v-.16, e), .09, .11, 'grey') for e in (z0+.4, z, z1-.4)]; F.box(1.0, .08, 1.3, sg*(ME(Z(f1-.6))+.45), y(L.d(f1)), Z(f1-.6), .02, 'grey')
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '5', Z(10.5), y(46.5), 1.2); number(N_, L, '5', Z(203.0), y(45.6), 1.0)


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(.6), y(53.6), 1.2)
    for sg in (1, -1):
        h, w = (sg*.95, Z(3.6)), (sg*1.1, Z(20.2)); n = 20
        F.cable([(lerp(h[0], w[0], i/n), MD(1, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*1.15, MD(0, Z(21.8))+.5, Z(21.7))], .085)
        F.lathe([(.55, 0), (.55, .16), (.38, .28), (.25, .28), (.25, .02), (0, .02)], h[0], MD(1, Z(3.2)), Z(3.2), 'y', 22, 'grey')
        for f in (7.6, 11.6, 15.8): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.44, .32, .95, xx, MD(1, z)+.18, z, .04, 'grey'); F.beam((xx, MD(1, z)+.3, z), (xx, MD(1, z)+.62, z-.38), .08, .08, 'dark')
        for x, z, k in ((sg*3.7*FT, Z(22.8), 1.25), (sg*10.6*FT, Z(22.4), .72)):
            v = MD(x, z); s = k; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28))], x, v, z, 'y', 32, 'grey')
            for i in range(8): a = 2*pi*i/8; F.beam((x+.41*s*math.cos(a), v+.3*s, z+.41*s*math.sin(a)), (x+.46*s*math.cos(a), v+.9*s, z+.46*s*math.sin(a)), .07, .07, 'grey')
        F.box(2.5, .05, 3.8, sg*4.3*FT, MD(1.4, Z(22.6))+.01, Z(22.6), .02, 'dark')
        for x, f in ((1.9, 25.4), (4.2, 24.8)): F.lathe([(.13, 0), (.1, .78), (0, .8)], sg*x, MD(x, Z(f)), Z(f), 'y', 12, 'grey'); F.handwheel(.28, sg*x, MD(x, Z(f))+.9, Z(f), ax='y', mat='dark', knob=False)
        w, f, _, _ = QD[0]; x, z = sg*w*FT, Z(f); v = MD(x, z); deck_quad(F, x, z, v, QR*FT, (-pi/2, D(38)), v-.6)
        x, z = sg*18.8*FT, Z(38.7); v = MD(x, z)+.5; tub(F, x, v, z, 1.1, 1.12, n=22, floor=.52); mk51(F, x, v, z, sg*.6)
        for f, ww, r, hh in ((29.2, 12.0, .42, 1.05), (29.4, 1.6, .34, .95), (41.6, 24.0, .5, 1.1), (56.4, 26.0, .5, 1.15), (58.6, 33.0, .42, 1.0)): mushroom(F, sg*ww*FT, MD(ww*FT, Z(f)), Z(f), r, hh)
    q = [(22.6*FT, Z(42.0)), (17.0*FT, Z(41.0)), (11.6*FT, Z(39.9)), (6.0*FT, Z(39.0)), (0, Z(38.7))]; q = q[:-1]+[(-a, b) for a, b in q[::-1]]; F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+1.05, .06); F.tube([(a, MD(a, b)+1.05, b) for a, b in q], .05, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.2, .5, .8): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, MD(x, z), z-.05)); F.side([(0, 0), (0, .98), (-.12, .98), (-.82, .06), (-.82, 0)], .05, 0, mat='grey'); F.pop()
    for x, f, w, l in ((0, 8.4, .95, 1.2), (0, 13.6, .95, 1.2), (0, 18.0, .95, 1.2), (1.1, 28.2, .95, 1.3), (-1.1, 28.2, .95, 1.3), (0, 34.4, 1.0, 1.4), (2.6, 43.4, 1.0, 1.4), (-2.6, 43.4, 1.0, 1.4)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    for q in (-1, 1): F.beam((0, MD(0, Z(20.7))+.012, Z(20.7)), (q*(ME(Z(20.7))-.3), MD(8, Z(20.7))+.01, Z(20.7)), .16, .03, 'grey')
    K_.lines(F, 72.0, 2.4, 1.8); K_.gear(F, (5.0, 13.6, 25.0, 36.6, 48.0, 60.0), (8.0, 28.0, 52.0), (), nets=(17.4, 45.0, 66.0), rafts=(56.0, 63.0))
    e = [(ME(Z(f))-.12, Z(f)) for f in (2.4, 1.0, 0, -.8, -1.5, -1.9)]; lines_on(F, e+[(0, Z(-2.15))]+[(-a, b) for a, b in e[::-1]], lambda x, z: MD(x, z)-.01, every=1.4)
    a, b = Z(-1.7), MD(0, Z(-1.6)); F.tube([(0, b, a), (0, b+6.0, a+.3)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+6.0, a+.3, 'y', 10, 'grey')
    K_.barbette(F, TT[0][0], TT[0][1], 4.62, 4.5)


# ---- the long house on her main deck ----------------------------------------------------------------------------
H0 = [(7.3, 139.9), (33.4, 128.9), (33.0, 106.0), (31.1, 83.2), (8.0, 73.3)]
D1 = [(7.9, 140.3), (34.0, 129.2)]+arc(40.0, 122.0, 10.4, -.6, pi+.6, 26)+[(33.8, 112.0)]+arc(40.0, 106.2, 10.4, -.63, pi+.63, 26)+arc(38.4, 91.0, 10.4, -.6, pi+.62, 26)+[(31.7, 82.9), (8.6, 72.9)]
def tubs_out(*ids): return [(sg*QD[i][0]*FT, Z(QD[i][1]), (QR+.3)*FT) for sg in (1, -1) for i in ids]


def main_house(out):
    A = P('Deckhouse_Main'); out.append(A); q = K_.block(A, H0, S1-.03); deck_plate(A, M(D1), S1, .11); v = y(53.6); d = lambda f: MD(10, Z(f))+.2; X = lambda sg: 'x+' if sg > 0 else 'x-'; o = O(H0)
    dress(A, o, v, door=((0, .3), (0, .72), (3, .4), (3, .8)), sill=d(100), every=3.0, r=.18, skip=(1, 2)); [A.door(s*1.2, MD(1, Z(73.3))+.2, Z(73.3), 'z+', .7, 1.6) for s in (1, -1)]; [A.door(s*1.2, MD(1, Z(139.9))+.2, Z(139.9), 'z-', .7, 1.6) for s in (1, -1)]
    K_.barbette(A, TT[1][0], TT[1][1], 4.75, 4.55)
    for i, ts in ((1, (.12, .2, .88)), (2, (.12, .42, .5, .9))): ports(A, o[i], o[i+1], v, ts, .18)
    for i, t in ((1, .5), (2, .55)): doors(A, o[i], o[i+1], d(100), (t,), .7, 1.6)
    for sg in (1, -1):
        for w, f, _ in FIVE:                                               # each mount's handling room under it, the knees that carry its platform
            o_ = side(rr(30.0, 46.4, f+2.0, f-2.0), sg); A.prism(o_, lambda x, z: MD(x, z)-.06, S1-.012, 'grey', bottom=False, top=False); A.tube([(a, MD(a, b)+.04, b) for a, b in o_], .05, 5, 'grey', closed=True); ring_(A, sg*w*FT, S1, Z(f))
            A.door(sg*36.6*FT, MD(11, Z(f+2))+.2, Z(f+2.0), 'z-', .7, 1.58); A.door(sg*36.6*FT, MD(11, Z(f-2))+.2, Z(f-2.0), 'z+', .7, 1.58); A.port(sg*(46.4*FT+.004), v, Z(f), X(sg), .18)
            for t in (-.15, .45, .95, 1.55, 2.15, 2.7, 3.3): c, s_ = math.cos(t), math.sin(t); r0 = min(6.4/max(.05, abs(s_)), 8.0/max(.05, abs(c))); bracket(A, (sg*(w+(r0-.1)*s_)*FT, Z(f+(r0-.1)/4*c)), (sg*(w+10.2*s_)*FT, Z(f+10.2/4*c)), S1-.11, .9, .06)
        for f0, f1 in ((116.6, 113.4), (99.6, 96.6)): z = Z(f0); A.stairs((sg*36.0*FT, MD(11, z), z), (sg*36.0*FT, S1, Z(f1)), .74); deck_plate(A, side(O([(33.4, f1), (37.6, f1), (37.6, f1-2.4), (33.0, f1-2.4)]), sg), S1-.005, .1); lines_on(A, [(sg*37.4*FT, Z(f1)), (sg*37.4*FT, Z(f1-2.3)), (sg*34.0*FT, Z(f1-2.35))], S1, every=1.3)
        for f in (78.6, 87.2, 125.6): raft_rack(A, sg*(33.6 if f > 100 else lerp(8.0, 31.1, (f-73.3)/9.9) if f < 83 else 31.8)*FT, MD(10, Z(f)), Z(f), sg*(pi/2 if f > 83 else .5), 1.2, 1.4, 2.4) if f > 83 else None
        for f, w, r, hh in ((76.0, 30.0, .5, 1.15), (72.6, 20.0, .45, 1.1), (100.8, 43.0, .4, 1.0), (133.6, 36.0, .5, 1.15), (138.0, 24.0, .45, 1.1), (128.2, 44.0, .4, 1.0)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        for f, w, l, hh in ((101.6, 34.6, 1.4, .95), (118.0, 35.0, 1.4, .95), (84.6, 33.2, 1.2, .9)): A.locker(sg*w*FT, MD(w*FT, Z(f)), Z(f), l, hh, .6, sg*pi/2, 'grey')
        for f, w in ((86.0, 32.4), (111.4, 34.2)): hosereel(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), sg*pi/2, .44, .7)
        hatch(A, sg*42.0*FT, MD(12.8, Z(98.4)), Z(98.4), 1.0, 1.4); hatch(A, sg*42.0*FT, MD(12.8, Z(130.6)), Z(130.6), 1.0, 1.4); hatch(A, sg*24*FT, MD(7, Z(70.4)), Z(70.4), 1.0, 1.5)
        z = Z(76.4); mushroom(A, sg*11.4*FT, S1, Z(78.4), .4, .95); mushroom(A, sg*26.4*FT, S1, Z(86.6), .42, 1.0); mushroom(A, sg*28.0*FT, S1, Z(125.6), .42, 1.0); hatch(A, sg*27.0*FT, S1, Z(82.6), .95, 1.3); hatch(A, sg*20.4*FT, S1, Z(130.0), .95, 1.3)
    holes = [(sg*36.0*FT, Z(f), 1.5) for sg in (1, -1) for f in (113.4, 96.6)]; rails(A, [(x*.99, z) for x, z in M(D1)], S1, holes=holes, every=1.8)


# ---- her forward superstructure, deck by deck ----------------------------------------------------------------------
H1 = [(3, 101.4), (9.6, 101.0), (9.6, 93.2), (14.5, 92.4), (14.5, 83.0), (8.4, 78.8), (8.4, 74.7)]+bow(8.4, 74.65, 2.1)[1:]
D2 = [(3.2, 101.9), (12.0, 101.6), (12.0, 99.0), (24.6, 98.9), (24.6, 93.8), (19.6, 93.7), (19.6, 82.8), (13.0, 78.6), (10.3, 76.2)]+bow(10.3, 74.6, 2.55)
H2 = [(3, 101.2), (9.2, 100.9), (9.2, 93.2), (12.6, 92.4), (12.6, 84.0), (8.6, 81.5), (4.6, 81.2)]
D3 = [(3.2, 101.7), (11.5, 101.3), (11.5, 99.0), (22.6, 98.9), (22.6, 93.8), (18.0, 93.7), (18.0, 84.0), (16.0, 82.0)]+bow(15.4, 81.5, 3.7)
H3 = [(3, 101.2), (8.7, 100.9), (8.7, 93.2), (11.2, 92.4), (11.2, 84.6), (8.2, 82.5), (4.8, 82.1)]
D4 = [(3.2, 101.7), (10.6, 101.4), (10.6, 100.0), (21.6, 99.9)]+arc(21.6, 98.9, 4.0, .0, pi/2, 6)[1:]+[(25.6, 94.0)]+[(21.6+4.0*math.cos(t), 94.0-1.0*math.sin(t)) for t in [pi/2*i/6 for i in range(1, 7)]]+[(15.8, 92.9), (15.8, 84.0)]+bow(15.8, 83.4, 4.0)
H4 = [(3, 101.0), (8.2, 100.8), (8.2, 93.4), (10.6, 92.6), (10.6, 85.0)]+bow(10.6, 84.6, 2.65, 7)
D5 = [(8.4, 97.0), (13.4, 96.8), (13.4, 85.2)]+bow(13.4, 84.6, 3.75)


def fore_houses(out):
    B = P('Deckhouse_First'); out.append(B); house(B, M(H1), S1, S2-.03, lip=.03); deck_plate(B, M(D2), S2, .1); v = S1+1.4; dress(B, O(H1)[:7], v, door=((1, .4), (3, .25), (3, .7), (5, .5)), sill=S1+.15)
    C = P('Deckhouse_Second'); out.append(C); house(C, M(H2), S2, S3-.03, lip=.03); deck_plate(C, M(D3), S3, .11); w_ = S2+1.4; dress(C, O(H2)[:-1], w_, door=((1, .4), (3, .25), (3, .72)), sill=S2+.15); ring_(B, 0, S2, Z(FF)); [C.door(s*2.2*FT*2, S2+.15, Z(81.35), 'z+', .66, 1.5) for s in (1, -1)] if False else None
    for sg in (1, -1):
        # the tube of her port or starboard five-inch director, from the superstructure deck up through its platforms
        x, z = sg*17.0*FT, Z(96.4); B.lathe([(4.5*FT, 0), (4.5*FT, S2-.1-S1)], x, S1, z, 'y', 40, 'grey'); C.lathe([(4.5*FT, 0), (4.5*FT, S3-.11-S2)], x, S2, z, 'y', 40, 'grey'); B.push(T(x, S1+.15, z) @ RY(sg*1.4)); B.door(0, 0, 4.5*FT-.005, 'z+', .62, 1.45); B.pop(); C.push(T(x, S2+.15, z) @ RY(sg*2.6)); C.door(0, 0, 4.5*FT-.005, 'z+', .62, 1.45); C.pop()
        for w0, w1, f in ((14.6, 19.3, 90.6), (14.6, 19.3, 87.4), (14.6, 19.3, 84.4)): bracket(B, (sg*w0*FT, Z(f)), (sg*w1*FT, Z(f)), S2-.1, 1.0, .06)
        for w0, w1, f in ((12.7, 17.8, 90.6), (12.7, 17.8, 87.4), (12.7, 17.8, 84.8)): bracket(C, (sg*w0*FT, Z(f)), (sg*w1*FT, Z(f)), S3-.11, 1.1, .06)
        for w, f in ((23.4, 98.0), (23.4, 94.6)): pillar(B, sg*w*FT, S1, S2-.1, Z(f), .085); pillar(C, sg*(w-1.6)*FT, S2, S3-.11, Z(f), .08)
        B.stairs((sg*17.6*FT, S1, Z(89.6)), (sg*17.6*FT, S2, Z(87.2)), .66); C.stairs((sg*15.8*FT, S2, Z(86.4)), (sg*15.8*FT, S3, Z(88.8)), .64)
        raft_rack(B, sg*14.6*FT, S1, Z(84.6), sg*pi/2, 1.2, 1.4, 2.4); raft_rack(C, sg*12.7*FT, S2, Z(91.0), sg*pi/2, 1.2, 1.4, 2.2)
        for f, w, l in ((94.4, 27.8, 1.3), (89.0, 25.4, 1.2)): B.locker(sg*w*FT, S1, Z(f), l, .95, .55, sg*pi/2, 'grey')
        hosereel(B, sg*15.8*FT, S1, Z(91.6), sg*pi/2, .4, .6); mushroom(C, sg*11.4*FT, S2, Z(80.4), .36, .85); mushroom(C, sg*10.6*FT, S2, Z(99.8), .36, .85); C.locker(sg*18.2*FT, S2, Z(92.4), 1.2, .9, .5, 0, 'grey')
    rails(B, [(x*.985, z) for x, z in M(D2)], S2, holes=[(sg*17.6*FT, Z(87.2), 1.2) for sg in (1, -1)], every=1.7)


def bridge(out):
    # the signal bridge
    B = P('Bridge'); out.append(B); h = O(H3); house(B, M(H3), S3, S4-.03, lip=.03); v = S3+1.4; dress(B, h[:-1], v, door=((1, .4), (3, .3), (3, .75)), sill=S3+.15); deck_plate(B, M(D4), S4, .12); d3 = O(D3)
    N = P('Navigating_Bridge'); out.append(N); h4 = O(H4); house(N, M(H4), S4, S5-.03, lip=.03); vn = S4+1.4; dress(N, h4[:4], vn, door=((1, .4),), sill=S4+.15); doors(N, h4[3], h4[4], S4+.15, (.3,), .7, 1.6); ports(N, h4[3], h4[4], vn, (.52, .64), .17)
    # her pilothouse's windows round its front, a visor over them
    def window(x, z, w, wd): N.push(T(x, S4+1.72, z) @ RY(w)); N.cube(wd, .8, .04, 0, 0, .012, 'grey'); N.cube(wd-.12, .66, .03, 0, 0, .026, 'glass'); N.box(.13, .09, .08, 0, -.47, .04, .015, 'grey'); N.beam((0, -.44, .06), (wd*.22, .1, .055), .016, .014, 'dark'); N.pop()
    f4 = h4[4:]
    for a, b in [((h4[3][0], lerp(h4[3][1], h4[4][1], .72)), h4[4])]+list(zip(f4, f4[1:])): l = math.dist(a, b); x, z, w = wallspot(a, b, .5); [window(q*x, z, q*w, min(.92, l-.05)) for q in (1, -1)]
    vis = [h4[3]]+f4; vis = vis+[(-a, b) for a, b in vis[-2::-1]]; zc = Z(86); ov = [(a+.3*(a/max(1e-6, math.hypot(a, b-zc))), b+.3*((b-zc)/max(1e-6, math.hypot(a, b-zc)))) for a, b in vis]
    n = len(vis); V = [(a, S4+2.2, b) for a, b in vis]+[(a, S4+2.15, b) for a, b in ov]+[(a, S4+2.17, b) for a, b in vis]+[(a, S4+2.12, b) for a, b in ov]
    N.add(V, [(i+1, i, n+i, n+i+1) for i in range(n-1)]+[(2*n+i, 2*n+i+1, 3*n+i+1, 3*n+i) for i in range(n-1)]+[(n+i+1, n+i, 3*n+i, 3*n+i+1) for i in range(n-1)], 'grey'); N.tube([(a*1.003, S4+1.12, b) for a, b in vis], .028, 5, 'grey')
    d4 = O(D4); fr = d4[-13:]
    for sg in (1, -1):
        # splinter plating round both bridges' fronts, rails round their after ends, the flag bags in the edge
        s3 = d3[5:]; shield(B, side(s3, sg), S3-.11, S3+1.28, every=1.25); lines_on(B, [(sg*x*.985, z) for x, z in d3[1:6]], S3, every=1.5); flagbag(B, sg*20.4*FT, S3, Z(92.9), 1.5)
        shield(N, side(fr[1:], sg), S4-.12, S4+1.3, every=1.2); lines_on(N, [(sg*x*.985, z) for x, z in d4[1:12]], S4, every=1.4)
        w, f, vq, _ = QD[1]; wing_quad(N, sg*w*FT, Z(f), vq, QR*FT, (-pi/2, D(44)), 10, cone=1.5); x, z = sg*w*FT, Z(f); R = QR*FT*.36; N.lathe([(R, S3-S4), (R, -1.4)], x, S4, z, 'y', 30, 'grey') if False else None; N.lathe([(R, S1-S4), (R, -1.4)], x, S4, z, 'y', 30, 'grey')
        x, z = sg*17.0*FT, Z(96.4); B.lathe([(4.5*FT, 0), (4.5*FT, S4-.12-S3)], x, S3, z, 'y', 40, 'grey'); B.push(T(x, S3+.15, z) @ RY(sg*1.4)); B.door(0, 0, 4.5*FT-.005, 'z+', .62, 1.45); B.pop(); tube_house(N, z, S4, y(93.4), 4.5*FT, rings=(S4+1.8,), door=sg*2.2, rungs=sg*1.0, ports_=((sg*pi/2, S4+1.7),), x=x); mk37(N, x, y(93.4), z); mk22(N, x+sg*1.85, y(93.4)+3.95, z-.1); N.beam((x+sg*.95, y(93.4)+3.97, z-.35), (x+sg*1.85, y(93.4)+3.97, z-.3), .09, .09, 'grey')
        LAMPS.append((sg*21.8*FT, S4+.02, Z(98.8), sg)); xx, zz = sg*21.8*FT, Z(94.1); tub(N, xx, S4+.012, zz, 1.05, 1.12, n=22, floor=.13); mk51(N, xx, S4, zz, sg*1.1)
        for w_, f in ((22.6, 98.6), (22.6, 94.4)): B.rod((sg*w_*FT, S4-.12, Z(f)), (sg*20.6*FT, S3-.05, Z(lerp(96.4, f, .8))), .07, 6, 'grey')
        for w0, w1, f in ((11.3, 15.6, 91.0), (11.3, 15.6, 87.0), (11.3, 15.6, 85.0)): bracket(B, (sg*w0*FT, Z(f)), (sg*w1*FT, Z(f)), S4-.12, .9, .06)
        for t in (.5, 1.05): bracket(B, (sg*9.6*math.cos(t)*FT, Z(82.6-1.4*math.sin(t))), (sg*15.5*math.cos(t)*FT, Z(83.4-3.9*math.sin(t))), S4-.12, .9, .06)
        pelorus(B, sg*16.4*FT, S3, Z(85.2)); signal12(B, sg*16.2*FT, S3, Z(91.8), sg*pi/2, 1.3); signal12(B, sg*13.6*FT, S3, Z(80.6), sg*.7, 1.3); lookout(B, sg*10.4*FT, S3, Z(79.8), sg*.5); B.stairs((sg*13.6*FT, S3, Z(89.8)), (sg*13.6*FT, S4, Z(92.2)), .62)
        pelorus(N, sg*13.4*FT, S4, Z(83.8)); lookout(N, sg*11.6*FT, S4, Z(81.9), sg*.8); lookout(N, sg*7.4*FT, S4, Z(80.8), sg*.4); signal12(N, sg*14.0*FT, S4, Z(91.8), sg*pi/2, 1.25); N.stairs((sg*12.2*FT, S4, Z(86.8)), (sg*12.2*FT, S5, Z(89.2)), .6)
        for w_, f in ((14.4, 91.2), (13.8, 82.4), (7.6, 79.9)): pillar(B, sg*w_*FT, S3, S4-.12, Z(f), .075)
    pelorus(N, 0, S4, Z(80.6)) if False else None


def conning(out):
    C = P('Conning_Tower'); out.append(C); zc = Z(80.4); oval_tower(C, zc, [(v, w*FT, l*FT) for v, w, l in ((S1-.05, 7.6, 6.2), (S2, 7.2, 5.9), (y(69), 6.8, 5.5), (S3, 6.4, 5.2), (S4+.03, 6.3, 5.1), (S4+.32, 6.0, 4.8), (S4+.42, 5.4, 4.3))], [(S3, 6.35*FT, 5.15*FT)], S4+.42, e=.94, decks=(S1, S2))


def target(p, x, v, z, yaw):
    """A target designator: a pedestal with its glasses in a yoke."""
    p.lathe([(.26, 0), (.26, .05), (.15, .1), (.13, .95), (.2, 1.0), (.2, 1.06), (0, 1.06)], x, v, z, 'y', 18, 'grey')
    with p.at(T(x, v+1.24, z) @ RY(yaw)): p.box(.42, .16, .3, 0, 0, 0, .03, 'grey'); [p.cyl(.05, .42, q*.09, .1, .06, 'z', 12, .01, 'dark') for q in (-1, 1)]; p.tube([(-.24, 0, -.1), (-.24, .05, -.34), (.24, .05, -.34), (.24, 0, -.1)], .018, 5, 'grey')


def pilot_top(out):
    B = P('Pilothouse_Top'); out.append(B); o = O(D5); deck_plate(B, M(D5), S5, .12); DF = y(102.7); z = Z(83.0)
    fr = o[2:]; q = fr+[(-a, b) for a, b in fr[-2::-1]]; shield(B, q, S5-.12, S5+1.3, every=1.2)
    tube_house(B, z, S5, DF, 4.6*FT, rings=(S5+1.8,), door=2.6, rungs=-2.3, ports_=((pi/2, S5+1.9), (-pi/2, S5+1.9))); mk37(B, 0, DF, z); mk22(B, -1.85, DF+3.95, z-.1); B.beam((-.95, DF+3.97, z-.35), (-1.85, DF+3.97, z-.3), .09, .09, 'grey')
    for sg in (1, -1):
        lines_on(B, [(sg*13.2*FT, Z(85.4)), (sg*13.2*FT, Z(88.2))], S5, every=1.4); lines_on(B, [(sg*13.2*FT, Z(90.4)), (sg*13.2*FT, Z(96.6)), (sg*8.6*FT, Z(96.8))], S5, every=1.4); target(B, sg*8.8*FT, S5, Z(82.6), sg*.5); lookout(B, sg*11.0*FT, S5, Z(84.4), sg*1.0); pelorus(B, sg*6.4*FT, S5, Z(81.9))
        B.box(.5, .42, .7, sg*12.6*FT, S5+.62, Z(91.4), .03, 'dark'); B.cube(.1, .3, .4, sg*(12.6*FT+.22), S5+.62, Z(91.2), 'glass'); B.locker(sg*10.6*FT, S5, Z(93.6), 1.2, .85, .5, sg*pi/2, 'grey')
        for f in (95.6, 92.0): bracket(B, (sg*(8.3 if f > 93 else 10.7)*FT, Z(f)), (sg*13.2*FT, Z(f)), S5-.12, .9, .06)


# ---- her tower --------------------------------------------------------------------------------------------------------
ZT = Z(88.6)


def tower_(out):
    """Round, as the Alaskas' was: a tapering trunk with the lookouts', the secondary conning and the air defence stations round it, the main battery's director on its head."""
    B = P('Tower'); out.append(B); h = lambda v: v-S5; r = table([(S5, 2.75), (P1, 2.55), (P2, 2.4), (P3, 2.2)]); ry = lambda a, v, dy=0: (r(v)*math.sin(a), ZT+r(v)*math.cos(a))
    B.lathe([(2.95, 0), (2.8, .3)]+[(r(v), h(v)) for v in (P1, P2, P3-.1)], 0, S5, ZT, 'y', 48, 'grey')
    for v in (S5+.35, y(93.4), P1-.35, y(101.6), P2-.5, y(112.6), P3-.8): B.tube([(r(v)*1.004*math.sin(t), v, ZT+r(v)*1.004*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .028, 4, 'grey', closed=True)
    def fit(a, v, fn): B.push(T(0, 0, ZT) @ RY(a)); fn(r(v)-.01); B.pop()
    for a in (.8, -.8, 1.9, -1.9, 2.7, -2.7): [fit(a, v, lambda R, v=v: B.port(0, v, R, 'z+', .15)) for v in (S5+1.5, P1+1.5, y(110.4))]
    for a, v in ((1.35, S5), (-1.35, S5), (2.3, P1), (-2.3, P1), (2.2, P2), (-2.2, P2)): fit(a, v+1, lambda R, v=v: B.door(0, v+.15, R-.03, 'z+', .62, 1.5))
    for a in (2.45, -2.45): B.push(T(0, 0, ZT) @ RY(a)); [B.rungs(0, v0, v1, r((v0+v1)/2)-.02, 'z+', .42, .33, .11) for v0, v1 in ((S5+.4, P1-.1), (P1+.3, P2-.2), (P2+.3, P3-.2))]; B.pop()
    # the lookouts' gallery
    a0 = 2.2; ring = lambda R, a, n=30: [(R*math.sin(t), ZT+R*math.cos(t)) for t in [lerp(a, -a, i/n) for i in range(n+1)]]
    deck_plate(B, ring(3.95, a0)+[ry(-a0, P1)]+ring(2.4, a0, 16)[::-1][1:-1]+[ry(a0, P1)], P1, .1); shield(B, ring(3.93, a0), P1-.1, P1+1.2, every=1.2); [lookout(B, 3.3*math.sin(t), P1, ZT+3.3*math.cos(t), t) for t in (.5, -.5, 1.15, -1.15, 1.75, -1.75)]
    for t in (0, .7, -.7, 1.4, -1.4, 2.1, -2.1): bracket(B, (2.55*math.sin(t), ZT+2.55*math.cos(t)), (3.85*math.sin(t), ZT+3.85*math.cos(t)), P1-.1, 1.1, .06)
    # her secondary conning station: an armoured band with its slits, a gallery round it, the short rangefinder on its roof
    b0 = 1.5; q = ring(3.1, b0, 22); B.prism(q+[ry(-b0, P2), ry(b0, P2)], P2+.001, y(112.6), 'grey', bottom=False); B.tube([(a, y(112.6), b) for a, b in q], .035, 5, 'grey'); deck_plate(B, ring(4.05, 2.0)+[ry(-2.0, P2), ry(2.0, P2)], P2, .11)
    for t in [D(20*k) for k in range(-4, 5)]: B.push(T(3.1*math.sin(t), P2+1.5, ZT+3.1*math.cos(t)) @ RY(t)); B.box(.6, .2, .1, 0, 0, .02, .02, 'grey'); B.cube(.48, .1, .03, 0, 0, .075, 'black'); B.pop()
    lines_on(B, ring(3.95, 1.98, 16), P2, h=.95, wires=3, every=1.3); [bracket(B, (2.42*math.sin(t), ZT+2.42*math.cos(t)), (3.95*math.sin(t), ZT+3.95*math.cos(t)), P2-.11, 1.3, .06) for t in (0, .65, -.65, 1.3, -1.3, 1.9, -1.9)]
    rangefinder(B, 0, y(112.6), ZT+2.45, 3.0, 0, .55)
    # her air defence station, her main battery's director through the middle of it
    deck_plate(B, ring_of(0, ZT, 3.7, n=40), P3, .12); shield(B, ring_of(0, ZT, 3.7, n=40), P3-.12, P3+1.35, every=1.2, closed=True); vd = y(127.6); B.lathe([(1.9, 0), (1.62, 1.3), (1.32, vd-P3-.3), (1.32, vd-P3-.04)], 0, P3, ZT, 'y', 44, 'grey'); mk34(B, 0, vd, ZT)
    for t in [2*pi*k/12 for k in range(12)]: bracket(B, (2.2*math.sin(t), ZT+2.2*math.cos(t)), (3.6*math.sin(t), ZT+3.6*math.cos(t)), P3-.12, 1.1, .055)
    for t in (.55, -.55, 1.3, -1.3, 2.2, -2.2): lookout(B, 3.05*math.sin(t), P3, ZT+3.05*math.cos(t), t)
    for t in (.95, -.95): target(B, 2.9*math.sin(t), P3, ZT+2.9*math.cos(t), t)
    B.push(T(0, 0, ZT) @ RY(2.9)); B.door(0, P3+.15, 1.72, 'z+', .6, 1.45); B.pop()
    v = y(115.4); us.yard_on(B, v, ZT+2.35, 7.2, .1); [B.rod((q*4.2, v, ZT+2.35), (q*1.7, v-1.7, ZT+1.6), .05, 6, 'grey') for q in (-1, 1)]; [B.beam((q*.6, v, ZT+2.0), (q*.6, v, ZT+2.4), .12, .14, 'grey') for q in (-1, 1)]
    for sg, hh, rr0 in ((1, .95, .15), (-1, .7, .12)): B.box(.8, .05, .6, sg*2.75, y(109), ZT-.9, .01, 'grey'); B.lathe([(.08, 0), (.08, .2), (rr0, .3), (rr0, hh), (rr0*.7, hh+.12), (0, hh+.14)], sg*2.85, y(109)+.02, ZT-.9, 'y', 16, 'brass')


# ---- her funnels --------------------------------------------------------------------------------------------------------------
FN = (('Funnel_Forward', 101.0, 94.3, S5-.02), ('Funnel_After', 121.9, 115.3, S2-.02))


def funnels(out):
    v1, lid, w = y(105.2), (y(107.4), y(112.2)), 7.3
    for nm, f0, f1, base in FN:
        A = P(nm); out.append(A); c = tr(f0, f1, w, m=.6, a=.86); A.prism(mirror(c), base, v1, 'grey', bottom=False, top=False); f = lambda t: lerp(f0, f1, t); smoke_cap(A, Z(f0), Z(f1), w*FT, v1, lid, Z(f(.72)), Z(f(.44)), 1.6, 2.5)
        vs = [base+.06]+[v for v in (S3, S4, S5, y(97.4)) if v > base+.5 and v < v1-1]+[v1]; [A.tube([(x*1.004, v, z) for x, z in mirror(c)], .045, 5, 'grey', closed=True) for v in vs]
        W = lambda z: next(lerp(a[0], b[0], (z-a[1])/max(1e-9, b[1]-a[1])) for a, b in zip(c, c[1:]) if a[1] <= z <= b[1]); zs = lambda t: Z(f(t))
        vl = v1-.05; zm = (Z(f0)+Z(f1))/2; o = [(x*1.1+(0 if x < .01 else .1), zm+(z-zm)*1.1) for x, z in c]; deck_plate(A, mirror(o), vl, .07, 'dark'); lines_on(A, [(x*.985, zm+(z-zm)*.985) for x, z in mirror(o)]+[(o[0][0]*.985, zm+(o[0][1]-zm)*.985)], vl, h=.95, wires=2, every=1.5)
        for t in (.2, .4, .6, .8): z = zs(t); x = W(z); [A.rod((s*x*1.1+s*.02, vl-.06, z), (s*x, vl-.75, z), .035, 5, 'grey') for s in (1, -1)]
        for sg in (1, -1):
            for t0, t1, h0, h1 in (((.44, .58, 91.2, 95.0), (.62, .76, 91.2, 95.0)) if nm.endswith('ward') else ((.44, .58, 76.0, 80.4), (.62, .76, 76.0, 80.4), (.44, .58, 83.4, 87.6), (.62, .76, 83.4, 87.6))): a, b = zs(t0), zs(t1); intake(A, (W(a)+.01, a), (W(b)+.01, b), y(h0), y(h1), 2, 2, (sg,))
            for t, r in ((.13, .13), (.2, .1), (.27, .12)): z = zs(t); x = W(z)+r*.7; A.tube([(sg*x, base+.5, z), (sg*x, v1-.9, z), (sg*(x-.05), v1+.5, z)], r, 9, 'grey'); [A.cube(.14, .06, r*2+.12, sg*(x-r*.6), v, z, 'grey') for v in [lerp(base+1.0, v1-1.4, k/4) for k in range(5)]]
            A.rungs(sg*W(zs(.36)), base+.5, vl-.1, zs(.36), 'x+' if sg > 0 else 'x-', .42, .34, .11)
    C = out[-1]; vl = y(95.6); half = [(6.8, 118.7), (11.4, 118.4)]+arc(11.4, 117.2, 4.4, .05, pi-.4, 12)+[(8.6, 115.8), (0, 114.6)]; deck_plate(C, M(half), vl, .1); shield(C, M(half[1:-1]), vl-.1, vl+.62, every=1.25)
    for sg in (1, -1): LAMPS.append((sg*11.4*FT, vl+.02, Z(117.2), sg)); [C.rod((sg*w_*FT, vl-.1, Z(f)), (sg*(W(Z(e))-.05), vl-2.0, Z(e)), .06, 6, 'grey') for w_, f, e in ((13.0, 117.8, 118.4), (12.2, 116.6, 117.4))]


# ---- her masts -------------------------------------------------------------------------------------------------------------------
YF, ZF, YA, ZA = y(151.0), Z(92.6), y(131.0), Z(123.4)


def masts(out):
    N = P('Foremast'); out.append(N); pole(N, (0, S5-.05, ZF), (0, YF, ZF), table([(S5, .34), (y(125), .28), (YF, .2)])); N.lathe([(.56, 0), (.56, .06), (.38, .1), (.38, .2), (0, .2)], 0, S5, ZF, 'y', 22, 'grey')
    for v in (P1+.9, P2+.9, P3-.6): N.beam((0, v, ZF), (0, v, ZT-2.2), .16, .2, 'grey'); N.lathe([(.4, -.14), (.4, .14), (0, .14)], 0, v, ZF, 'y', 20, 'grey')
    for q in (-1, 1): N.tube([(q*1.2, P3+.1, ZT-3.3), (q*.14, y(135), ZF+.05)], .09, 9, 'grey')
    o = ring_of(0, ZF, 1.05, n=22); deck_plate(N, o, YF+.05, .07, 'dark'); lines_on(N, [(x*.95, ZF+(z-ZF)*.95) for x, z in o+[o[0]]], YF+.05, h=.9, wires=2, every=1.1); [N.rod((.9*math.cos(a), YF, ZF+.9*math.sin(a)), (0, YF-1.3, ZF), .035, 5, 'grey') for a in (.8, 2.4, 3.9, 5.5)]; radar_sk(N, 0, YF+.06, ZF)
    v = y(141.0); us.yard_on(N, v, ZF-.34, 4.6, .085); [N.rod((q*2.8, v, ZF-.34), (0, v-1.6, ZF), .045, 6, 'grey') for q in (-1, 1)]; N.rungs(0, S5+.5, YF-.2, ZF-.3, 'z-', .4, .34, .1)
    A = P('Mainmast'); out.append(A); pole(A, (0, S4-.05, ZA), (0, YA, ZA), table([(S4, .3), (y(110), .26), (YA, .17)]), 16); A.lathe([(.5, 0), (.5, .06), (.36, .1), (.36, .2), (0, .2)], 0, S4, ZA, 'y', 22, 'grey')
    for q in (-1, 1): A.tube([(q*1.7, S4-.03, Z(125.0)), (q*.12, y(106), ZA-.05)], .11, 9, 'grey'); A.lathe([(.3, 0), (.3, .05), (.2, .1), (0, .1)], q*1.7, S4, Z(125.0), 'y', 14, 'grey')
    A.lathe([(.2, -.5), (.75, -.06), (.8, 0), (0, 0)], 0, YA, ZA, 'y', 24, 'grey'); o = ring_of(0, ZA, .82, n=20); lines_on(A, [(x*.95, ZA+(z-ZA)*.95) for x, z in o+[o[0]]], YA, h=.85, wires=2, every=1.0); radar_sg(A, 0, YA, ZA, 1.0)
    v = y(117.0); us.yard_on(A, v, ZA-.36, 5.4, .08, (.3, .6, .85)); [A.rod((q*3.3, v, ZA-.36), (0, v-1.6, ZA), .05, 6, 'grey') for q in (-1, 1)]; A.tube([(0, y(119.6), ZA-.2), (0, y(124.6), ZA-3.6)], .065, 8, 'grey'); A.rungs(0, S4+.5, YA-.3, ZA-.27, 'z-', .4, .34, .1)


# ---- her after superstructure ------------------------------------------------------------------------------------------------------
G1 = tail(8.4, 138.5, 2.1)+[(8.4, 103.2), (6.0, 102.5)]
E2 = tail(10.2, 138.5, 2.5)+[(10.2, 122.4), (24.4, 122.2), (24.4, 113.0), (10.2, 112.8), (10.2, 102.9), (6.6, 102.0)]
G2 = [(5.6, 135.8), (6.9, 135.4), (6.9, 121.4), (4.0, 120.8)]; E3 = [(6.0, 136.2), (7.7, 135.7), (7.7, 121.6), (4.6, 120.9)]
G3 = [(5.6, 131.5), (6.9, 131.2), (6.9, 121.4), (4.0, 120.8)]; E4 = [(7.4, 132.0), (10.4, 131.2), (10.4, 124.6), (7.4, 121.8), (4.6, 120.9)]


def after_house(out):
    B = P('After_House'); out.append(B); house(B, M(G1), S1, S2-.03, lip=.03); deck_plate(B, M(E2), S2, .1); g = O(G1)[10:]; dress(B, g, S1+1.4, door=((0, .2), (0, .48), (0, .82)), sill=S1+.15, least=1.2); B.door(0, S1+.15, Z(140.6)+.02, 'z-', .66, 1.5); ring_(B, 0, S2, Z(FA)); K_.barbette(B, TT[2][0], TT[2][1], 4.75, 4.55); K_.barbette(B, TT[3][0], TT[3][1], 4.62, 4.5)
    house(B, M(G2), S2, S3-.03, lip=.03); deck_plate(B, M(E3), S3, .1); dress(B, O(G2), S2+1.4, door=((1, .3), (1, .72)), sill=S2+.15, skip=(0, 2)); B.door(0, S2+.15, Z(135.8), 'z-', .66, 1.5)
    house(B, M(G3), S3, S4-.03, lip=.03); deck_plate(B, M(E4), S4, .1); dress(B, O(G3), S3+1.4, door=((1, .3),), sill=S3+.15, skip=(0, 2))
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; w, f, vq, _ = QD[2]; x, z = sg*w*FT, Z(f); wing_quad(B, x, z, vq, QR*FT, (-pi/2-.3, D(46)), 10, cone=1.4); R = QR*FT*.38; B.lathe([(R, S1-S2), (R, -1.3)], x, S2, z, 'y', 30, 'grey'); B.push(T(x, S1+.15, z) @ RY(sg*2.2)); B.door(0, 0, R-.005, 'z+', .62, 1.45); B.pop(); deck_plate(B, side(O([(9.8, 134.0), (9.8, 131.2), (8.0, 131.2), (8.0, 134.0)]), sg), S2-.004, .1)
        # her boat cranes on their houses, booms stowed forward over the boats
        o = side(rr(9.0, 23.8, 119.7, 115.5), sg); B.prism(o, S1, S2-.1, 'grey', top=False, bottom=False); B.tube([(a, S1+.04, b) for a, b in o], .045, 5, 'grey', closed=True); B.door(sg*16.0*FT, S1+.15, Z(115.5), 'z+', .7, 1.5); B.door(sg*16.0*FT, S1+.15, Z(119.7), 'z-', .7, 1.5); B.port(sg*(23.8*FT+.004), S1+1.4, Z(117.6), X, .17)
        xk, zk = sg*17.9*FT, Z(117.6); top = y(94.0); pole(B, (xk, S2-.05, zk), (xk, top, zk), table([(S2, .42), (y(82), .37), (top, .26)]), 22); B.lathe([(.95, 0), (.95, .12), (.6, .22), (.6, .5), (0, .5)], xk, S2, zk, 'y', 28, 'grey'); B.lathe([(.3, 0), (.36, .1), (.36, .3), (0, .36)], xk, top, zk, 'y', 18, 'grey')
        A_, B_ = Vector((xk, y(70.8), zk+.55)), Vector((xk, y(86.6), Z(105.0))); B.loft([[tuple(A_+(B_-A_)*t+Vector((r*math.cos(2*pi*j/14), r*math.sin(2*pi*j/14)*.92, r*math.sin(2*pi*j/14)*-.36))) for j in range(14)] for t, r in ((0, .16), (.12, .26), (.5, .3), (.88, .24), (1, .15))], 'grey'); B.box(.5, .7, .5, xk, y(70.8), zk+.42, .05, 'grey')
        for e in (-.14, .14): B.rod((xk+e, top+.1, zk+.2), (xk+e, B_.y+.12, B_.z-.2), .022, 5, 'rail'); B.rod((xk+e*.5, B_.y-.1, B_.z), (xk+e*.5, y(76.6), B_.z), .016, 4, 'rail')
        B.cyl(.24, .5, xk, top+.1, zk+.2, 'x', 18, .02, 'dark'); B.cyl(.22, .42, xk, B_.y, B_.z, 'x', 18, .02, 'dark'); B.box(.4, .6, .3, xk, y(76.0), B_.z, .05, 'dark'); B.rungs(xk, S2+.6, top-.2, zk-.36, 'z-', .4, .34, .11); B.box(.9, .7, 1.0, sg*12.4*FT, S2+.38, Z(119.4), .06, 'grey'); B.cyl(.3, .8, sg*12.4*FT, S2+.5, Z(118.6), 'x', 18, .02, 'dark')
        B.stairs((sg*9.6*FT, S1, Z(110.8)), (sg*9.6*FT, S2, Z(108.4)), .6) if False else None; B.stairs((sg*11.6*FT, S1, Z(125.4)), (sg*11.6*FT, S2, Z(123.0)), .64); B.rungs(sg*6.9*FT, S2+.2, S3-.1, Z(125.4), X, .42, .33, .11); B.rungs(sg*6.9*FT, S3+.2, S4-.1, Z(128.8), X, .42, .33, .11)
        for f in (130.4, 127.6, 125.2): bracket(B, (sg*6.9*FT, Z(f)), (sg*10.2*FT, Z(f)), S4-.1, .9, .06)
        raft_rack(B, sg*8.5*FT, S1, Z(128.4), sg*pi/2, 1.2, 1.4, 2.4); mushroom(B, sg*12.4*FT, S1, Z(137.2), .4, .95); mushroom(B, sg*9.0*FT, S2, Z(104.6), .34, .8); B.locker(sg*9.0*FT, S2, Z(109.6), 1.3, .85, .5, sg*pi/2, 'grey'); hosereel(B, sg*9.2*FT, S1, Z(121.6), sg*pi/2, .4, .6)
        x, z = sg*9.4*FT, Z(129.4); tub(B, x, S4+.012, z, 1.0, 1.12, n=24, floor=.13); mk51(B, x, S4, z, sg*2.0)
    rails(B, [(x*.985, z) for x, z in M(E2)], S2, holes=tubs_out(2)+[(sg*11.6*FT, Z(123.0), 1.1) for sg in (1, -1)], every=1.7)
    for sg in (1, -1): lines_on(B, [(sg*7.5*FT, Z(121.8)), (sg*7.5*FT, Z(135.6)), (sg*5.8*FT, Z(136.0))], S3, every=1.5); lines_on(B, [(sg*7.6*FT, Z(122.2)), (sg*10.2*FT, Z(124.8)), (sg*10.2*FT, Z(128.2))], S4, every=1.4); lines_on(B, [(sg*8.6*FT, Z(131.6)), (sg*7.2*FT, Z(131.8)), (0, Z(131.85))], S4, every=1.4)


def after(out):
    B = P('After_Control'); out.append(B); zt = Z(127.2); v = y(99.0)
    B.lathe([(1.75, 0), (1.6, .3), (1.45, 2.6), (1.32, v-S4-.35), (1.45, v-S4-.2), (1.45, v-S4-.04)], 0, S4, zt, 'y', 44, 'grey'); mk34(B, 0, v, zt, -1); [B.tube([(r*math.sin(t), w, zt+r*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .028, 4, 'grey', closed=True) for w, r in ((S4+1.4, 1.54), (S4+2.6, 1.46), (S4+4.2, 1.38))]
    B.push(T(0, S4+.15, zt) @ RY(2.6)); B.door(0, 0, 1.62, 'z+', .6, 1.45); B.pop(); B.push(T(0, 0, zt) @ RY(-1.8)); B.rungs(0, S4+.4, v-.2, 1.42, 'z+', .4, .33, .14); B.pop(); [(B.push(T(0, 0, zt) @ RY(a)), B.port(0, S4+3.4, 1.42, 'z+', .15), B.pop()) for a in (pi/2, -pi/2, pi)]
    z = Z(133.6); d = y(86.4); tube_house(B, z, S3, d, 4.5*FT, rings=(S3+1.7,), door=.7, rungs=-.8, ports_=((pi/2, S3+1.8), (-pi/2, S3+1.8))); mk37(B, 0, d, z); mk22(B, 1.85, d+3.95, z-.1); B.beam((.95, d+3.97, z-.35), (1.85, d+3.97, z-.3), .09, .09, 'grey')


# ---- her boats -----------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    for sg in (1, -1):
        x, z = sg*18.4*FT, Z(107.6); B.push(T(x, S1, z)); us.launch(B, 0, .55, 0, 15.2, 3.6, 1.75); us.launch(B, 0, 1.75, -.5, 12.2, 2.9, 1.5, cover=True); B.pop()      # a fifty-foot launch, a forty-foot one in it
        for e in (-4.0, 0, 4.0): B.side([(z+e-.13, S1-.02), (z+e+.13, S1-.02), (z+e+.13, S1+1.0), (z+e-.13, S1+1.0)], 2.1, x, mat='wood'); [B.beam((x+s*.9, S1+.5, z+e), (x+s*1.75, S1+1.25, z+e), .1, .14, 'wood') for s in (1, -1)]
        for w, f, l, b_, h, kind, dk in ((18.2, 125.6, 10.4, 3.0, 1.5, 'cabin', S1), (44.6, 114.0, 10.7, 3.0, 1.5, 'cover', None)):
            if w == 18.2: f = 125.9; w = 21.6
            x, z = sg*w*FT, Z(f); v = MD(x, z) if dk is None else dk; us.launch(B, x, v+.6, z, l, b_, h, cover=kind == 'cover', cabin=kind == 'cabin')
            for e in (-l*.27, l*.24): B.side([(z+e-.13, v-.02), (z+e+.13, v-.02), (z+e+.13, v+.86), (z+e-.13, v+.86)], 1.9, x, mat='wood'); [B.rod((x+s*b_*.47, v+.6+h*.8, z+e), (x+s*b_*.62, v+.02, z+e), .02, 4, 'rail') for s in (1, -1)]
        x, z = sg*45.4*FT, Z(80.6); v = MD(x, z)+.62; B.whaleboat(x, v, z, 7.9, 2.2, 1.05, yaw=0, cover=sg < 0, gripes=(-2.3, 2.3)); [B.side([(z+e-.12, v-.62), (z+e+.12, v-.62), (z+e+.12, v+.18), (z+e-.12, v+.18)], 1.4, x, mat='wood') for e in (-1.9, 1.9)]


# ---- her waist and her quarterdeck -------------------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((88.4, 72.0), (103.4, 93.6), (119.2, 108.8), (176.0, 124.8)): K_.lines(F, a, b, 1.8)
    K_.gear(F, (74.0, 99.0, 112.0, 128.4, 142.0, 156.0, 170.0), (70.0, 101.6, 126.4, 147.0, 160.6, 172.8), (), nets=(76.4, 131.4, 152.0), rafts=(137.0, 145.2, 157.6, 166.0))
    for sg in (1, -1):
        for f, w in ((142.4, 34.0), (153.6, 30.0), (156.4, 41.0), (170.0, 33.0)): mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), .45, 1.05)
        x, z = sg*36.0*FT, Z(165.6); v = MD(x, z); F.box(1.7, .12, 2.6, x, v+.06, z, .03, 'grey'); F.cyl(.42, 2.4, x, v+.72, z, 'x', 22, .03, 'dark'); [F.cyl(.6, .12, x+q*.72, v+.72, z, 'x', 24, .02, 'grey') for q in (-1, 1)]; F.box(.9, .9, .8, x, v+.6, z-1.0, .06, 'grey'); [F.lathe([(.3, 0), (.24, .2), (.24, .4), (.32, .6), (0, .62)], x+q*1.2, v+.72, z, 'x' if q > 0 else '-x', 18, 'grey') for q in (-1, 1)]
        for f, w in ((158.4, 28.6), (147.0, 27.0)): hatch(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), 1.0, 1.5)
        x, z = sg*12.4, Z(150.6); five_drill(F, x, MD(x, z), z)


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        w, f, _, _ = QD[3]; x, z = sg*w*FT, Z(f); v = MD(x, z); deck_quad(F, x, z, v, QR*FT, (-pi/2, D(38)), v-.6); x, z = sg*30.0*FT, Z(173.2); v = MD(x, z)+.5; tub(F, x, v, z, 1.1, 1.12, n=22, floor=.52); mk51(F, x, v, z, sg*2.2)
        x, z = sg*23.4*FT, Z(201.8); v = MD(x, z); F.lathe([(1.75, -.1), (1.75, .1), (1.6, .14), (1.6, .2), (0, .2)], x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.68, x, v+.1, z, r=.03)      # her catapults' turntables: the girders are the game's own
        for f, w, r, hh in ((171.4, 12.0, .55, 1.2), (180.4, 9.0, .5, 1.1), (187.0, 13.6, .4, 1.0), (195.4, 5.4, .4, 1.0), (185.4, 34.0, .5, 1.1)): mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        hatch(F, sg*7.0*FT, MD(2, Z(183.6)), Z(183.6), 1.0, 1.5); hatch(F, sg*19.0*FT, MD(6, Z(187.0)), Z(187.4), 1.0, 1.4); hatch(F, sg*8.6*FT, MD(2.6, Z(200.0)), Z(200.0), .95, 1.3); bitt(F, sg*12.6*FT, MD(3.8, Z(209.8)), Z(210.6), -sg*.75, .18, .64, .92)
    hatch(F, 0, MD(0, Z(176.4)), Z(176.4), 1.0, 1.4); hatch(F, 1.4, MD(1, Z(207.4)), Z(207.0), 1.2, 1.2); x, z = 3.4*FT, Z(191.6); F.lathe([(.62, 0), (.62, .12), (.36, .26), (.36, .86), (.62, .98), (.62, 1.1), (0, 1.12)], x, MD(1, z), z, 'y', 26, 'grey'); F.box(1.8, .06, 2.8, 0, MD(0, Z(192.0))+.02, Z(204.0), .02, 'grey')
    K_.lines(F, 192.0, 176.0, 1.8); K_.gear(F, (184.0, 193.0), (188.6,), (), nets=(181.0,), rafts=())
    stern_crane(F, 0, MD(0, Z(211.4))+.05, Z(211.4), 0.0, 6.9, 9.0)
    o = [(ME(Z(f))-.12, Z(f)) for f in (192.0, 195.0, 198.0, 201.0, 204.0, 207.0, 209.4, 211.2, 212.6, 213.5)]; lines_on(F, o+[(0, Z(213.95))]+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.7)
    a = Z(213.8); F.tube([(0, MD(0, a), a), (0, MD(0, a)+5.6, a-1.1)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, MD(0, a)+5.6, a-1.1, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); vf, va = y(141.0)+.05, y(117.0)+.05; zf, za = ZF-.4, ZA-.36
    for q in (-1, 1):
        for x0, x1 in ((4.1, 4.9), (2.5, 3.1)):
            A, B = Vector((q*x0, vf, zf)), Vector((q*x1, va, za)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.6*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.6*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.14, YF-.4, ZF), (q*2.0, P3+1.3, ZT-3.0), .016, 4, 'rail'); w.rod((q*.1, YF-.5, ZF), (q*1.9, y(105.2), Z(97.0)), .016, 4, 'rail')
        for t in (.5, .6, .7, .8): w.rod((q*7.2*t, y(115.4)-.1, ZT+2.35), (q*(18.6*FT+1.6*(t-.65)*4), S3+.95, Z(92.9)), .008, 3, 'rail')
