"""Steel Currents: Naval Battles. USS Montana (BB-67), laid down on paper and never on the
slip: twelve 16-inch in four triples, twenty 5-inch of fifty-four calibres in ten twins,
eighteen quadruple Bofors and forty Oerlikons, two funnels, two catapults and a crane aft.

Everything is off the Navy's general arrangement of her class (1941): its outlines of every
deck, bridge and platform, its inboard profile, its sections (see montana_lines.py for her
hull). The quads on her main deck stand where its draughtsman pencilled them in; her
Oerlikons, which the sheet leaves out, stand as the Iowas carried theirs. Positions are
frames (Z), feet of half-breadth, feet over her base line (y). Her big searchlights are the
game's own (shared/lampSeats.js), and so are her catapults' girders."""
from common import *
from hullform import number, FT
from montana_lines import L, STATIONS, STERN
from parts import anchor, bilge_keel
import usn_cruiser as us
import usn_battleship as bb
import guns as light
from usn_cruiser import *
from usn_battleship import *
from decks import *
from decks import nose_ as nose

Z, y = L.z, L.y
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .018
K_ = Deck(L, CAM); MD, ME, at_edge = K_.MD, K_.ME, K_.at_edge
S1, S2, FB, NB, PH = (y(h) for h in (63.5, 71.0, 78.5, 86.0, 93.5))                     # first superstructure deck, second level, flag bridge, navigating bridge, pilothouse top; her after levels stand at the same heights
U1, U2, U3, U4 = (y(h) for h in (101.0, 107.5, 116.0, 134.0))                           # up her tower: the lamps' platform, the rangefinder's, secondary conning, the air defence station


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def rr(*a, **k): return rr_(Z, *a, **k)
def tr(z0, z1, w, **k): return tear(Z(z0), Z(z1), w*FT, **k)
def arc(w, f, r, a0, a1, n=20, clip=99.0): return [(min(clip, w+r*math.sin(t)), f+r/4*math.cos(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]      # feet: round a circle from its after side, outboard first


KINDS = {**{k: us.KINDS[k] for k in ('t406c3', 't406c3f', 's54t', 'aa4')}, 'aa1': light.KINDS['aa1']}
TT = [(48.0, y(59.2)), (65.9, y(67.8)), (149.1, y(67.4)), (167.4, y(60.6))]
LOW, UPP = [(46.4, 83.9, 0), (46.4, 107.2, 0), (46.4, 130.1, pi)], [(36.2, 95.5, 0), (36.2, 118.4, pi)]
Q3Z, Q4Z = 131.5, 126.3
QD = [(20.6, 29.0, None, .45), (42.0, 58.4, None, .9), (18.7, 84.4, FB, .9), (18.4, 93.9, NB, 1.4), (18.0, Q4Z, S2, pi/2), (16.8, Q3Z, S1, 1.9), (48.4, 155.9, None, 2.0), (45.0, 183.8, None, 2.3), (14.4, 198.2, None, 2.7)]
QR = [8.6, 9.2, 8.5, 9.3, 9.0, 8.5, 9.0, 9.0, 9.3]
OE = [(4.3, -2.7, None, .3), (13.8, 22.4, None, .6), (31.4, 71.6, S1, 1.0), (31.4, 74.2, S1, 1.2), (31.4, 76.8, S1, pi/2), (31.4, 79.4, S1, pi/2),
      (54.6, 72.8, None, 1.2), (55.4, 75.4, None, 1.3), (55.8, 94.0, None, pi/2), (55.8, 96.6, None, pi/2), (55.8, 99.2, None, pi/2), (55.8, 114.6, None, pi/2), (55.8, 117.2, None, pi/2), (55.8, 119.8, None, pi/2), (55.8, 122.4, None, pi/2),
      (55.6, 137.6, None, 1.8), (55.6, 140.2, None, 1.8), (55.6, 142.8, None, 1.8), (30.0, 186.9, None, 2.4), (32.6, 189.4, None, 2.4)]
SEATS = [('t406c3', 'Turret_1', 0, TT[0][1], Z(TT[0][0]), 0), ('t406c3', 'Turret_2', 0, TT[1][1], Z(TT[1][0]), 0), ('t406c3f', 'Turret_3', 0, TT[2][1], Z(TT[2][0]), pi), ('t406c3', 'Turret_4', 0, TT[3][1], Z(TT[3][0]), pi)]
at = lambda w, f, v: MD(w*FT, Z(f)) if v is None else v
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(LOW): SEATS.append(('s54t', f'Five_{s}{i+1}', sg*w*FT, MD(w*FT, Z(f))+RING, Z(f), sg*a if a < 3 else a))
    for i, (w, f, a) in enumerate(UPP): SEATS.append(('s54t', f'Five_{s}{i+4}', sg*w*FT, S1+RING, Z(f), sg*a if a < 3 else a))
    for i, (w, f, v, a) in enumerate(QD): SEATS.append(('aa4', f'Bofors_{s}{i+1}', sg*w*FT, at(w, f, v)+PED+.05, Z(f), sg*a))
    for i, (w, f, v, a) in enumerate(OE): SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', sg*w*FT, at(w, f, v)+.03, Z(f), sg*a))

SHEET = {'main': ['t406c3', 't406c3f'], 'sec': ['s54t'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [
    ('aa4', '40mm Bofors', 40, .24, 3600, 'quad', (-.26, 1.57), ['Her eighteen quads, nine a side.']),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Forty single Oerlikons, from her eyes to her quarterdeck.'])]}
FIT = dict(seed=67, dense=1.2, bridges=('Bridge', 'Navigating_Bridge', 'Pilothouse_Top', 'After_Control'))
VIEWS = {'bow': ((96, 36, 206), (0, 8, 34), 32), 'quarter': ((-100, 40, -212), (0, 8, -34), 32), 'port': ((372, 22, 0), (0, 12, 0), 44), 'stbd': ((-372, 22, 0), (0, 12, 0), 44), 'top': ((0, 386, 0), (0, 0, .01), 43),
         'bridge': ((46, 36, 82), (0, 19, 20), 34), 'bridgeaft': ((-46, 40, -26), (0, 18, 12), 38), 'fcsl': ((26, 24, 142), (0, 8, 100), 40), 'waist': ((56, 26, -34), (0, 11, -10), 44), 'waist2': ((-54, 24, 34), (0, 11, 4), 44),
         'after': ((38, 30, -88), (0, 13, -40), 38), 'quarterdeck': ((-38, 34, -132), (0, 7, -88), 42), 'stern': ((30, 20, -172), (0, 6, -128), 38), 'under': ((48, -20, -168), (0, -6, -98), 34), 'mast': ((36, 44, 52), (0, 32, 12), 38),
         'bow2': ((22, 8, 170), (0, 5, 128), 34), 'funnels': ((52, 30, 6), (0, 20, -8), 40), 'towr': ((-28, 38, 58), (0, 27, 18), 36), 'aftsup': ((-28, 28, -70), (0, 14, -36), 40), 'side': ((60, 6, 30), (17, 0, 0), 44)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=CAM, across=12, paint=lambda z: 'wood' if z < Z(21.6) else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); main_house(out); first_house(out); second_house(out); flag_bridge(out); nav_bridge(out); pilot_top(out); tower_(out); conning(out); funnels(out); masts(out)
    after_main(out); after_decks(out); after(out); boats(out); guns_about(out); waist(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406c3': 30, 't406c3f': 30, 's54t': 30})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    # her two skegs, the tunnel between them; an inboard shaft out of the end of each
    q = lambda *a: table(list(a)); foot = q((148, 0), (199.0, 0), (200.2, 2.2), (201.2, 6.0), (202.0, 9.0))
    I0, I1 = q((148, 20), (154, 16.8), (160, 14.4), (170, 12.6), (186, 11.5), (196, 11.6), (202, 12.2)), q((148, 17), (154, 14.4), (160, 12.4), (170, 11.0), (186, 9.7), (196, 10.4), (202, 12.1))
    O0, O1 = q((148, 40), (154, 36.4), (160, 32.6), (166, 28.6), (172, 24.2), (178, 19.8), (186, 15.4), (192, 14.0), (198, 13.0), (202, 12.6)), q((148, 47), (154, 42), (160, 38), (166, 34.4), (174, 32.6), (182, 31.6), (188, 28.0), (193, 21.5), (198, 16.2), (201, 13.6), (202, 12.9))
    for sg in (1, -1):
        R = []
        for f in (148, 150, 153, 157, 161, 165, 169, 173, 177, 181, 185, 188, 191, 194, 196.5, 198.5, 199.6, 200.5, 201.3, 202.0):
            z = Z(f); h0 = foot(f); top = max(L.k(f)+(.05 if f < 151 else .5), h0+.3); u = [0, .03, .1, .25, .45, .65, .85, 1]; g = 1 if f > 156 else (f-148)/8
            a = [(lerp(I0(f), I1(f), t), h0+(top-h0)*t) for t in u]; b = [(lerp(O0(f), O1(f), t**1.15), h0+(top-h0)*t) for t in u]
            a[0] = (a[0][0]+.25*g, h0+.02); b[0] = (b[0][0]-.25*g, h0+.02); R.append([(sg*w*FT, y(h), z) for w, h in a]+[(sg*w*FT, y(h), z) for w, h in reversed(b)])
        K.loft(R, 'hull')
        K.lathe([(.12, 0), (.4, .7), (.58, 2.6), (.66, 6.4), (.68, 9.6), (.62, 11.2), (.46, 11.3), (0, 11.3)], sg*12.4*FT, y(10.7), Z(193.6), '-z', 24, 'hull'); K.lathe([(.29, 0), (.29, .9), (0, .9)], sg*12.4*FT, y(10.7), Z(202.6), '-z', 18, 'hull')
    K_.screws(K, [(35.4, 181.6, 13.0, 34.4, 197.4, 10.7, ((195.6, 26.5, 38.0),), 4.4)])
    for sg in (1, -1): x = sg*9.2*FT; rudder(K, [(y(.8), Z(207.7)), (y(12), Z(206.8)), (y(22.6), Z(206.0))], [(y(.8), Z(211.1)), (y(12), Z(211.7)), (y(25.0), Z(212.3))], .9, x=x); K.lathe([(.55, y(22.6)), (.55, y(27.0))], x, 0, Z(208.5), 'y', 20, 'hull')
    bilge_keel(K, L, Z(146), Z(74), y=lambda z: y(3.4+1.8*max(0, (Z(88)-z)*-1/18)**1.5 if z > Z(88) else 3.4+1.2*max(0, (Z(134)-z)/16)**1.5), d=1.0)


# ---- on her side ----------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y(h), L.z(L.stem(h))+.02) for h in (4, 8, 13, 18, 24, 30, 36, 40, 44, 48, 53, 58, 63, 67)], .09, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(Z(222.6), Z(-5.6), i/110) for i in range(111)]], .06, 6, 'grey')                              # her waterway bar
        for f in (17.4, 44, 90.4, 125.6, 160, 192):                                        # rungs up her side
            z = Z(f); v = y(47.4 if 46 < f < 176 else 38.0); h1 = y(L.d(f)-1.2)
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for f0, f1 in ((44.4, 33.0), (194.4, 182.4)):                               # her fifty-foot boat booms housed along her sheer
            v = lambda z: y(L.d(L.f(z))-3.2); q_ = [(sg*(L.half(z, v(z))+.24), v(z), z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q_, .16, 10, 'wood'); [F.cube(.44, .12, .16, q_[k][0]-sg*.14, q_[k][1]-.18, q_[k][2], 'grey') for k in (0, 3, 6)]
        for f in range(26, 214, 11): z = Z(f); h = L.d(f); F.tube([(sg*(L.half(z, y(h-1.9))-.05), y(h-1.9), z), (sg*(L.half(z, y(h-1.9))+.1), y(h-2.1), z), (sg*(L.half(z, y(h-5))+.09), y(h-5), z)], .06, 6, 'grey')
        # her accommodation ladders triced up along her side, forward and aft
        for f0, f1 in ((68.2, 62.4), (157.0, 151.2)):
            z0, z1 = Z(f0), Z(f1); z = (z0+z1)/2; x, v = sg*(ME(z)+.55), y(L.d(f1)-1.4); F.stairs((x, v-.05, z0), (x, v+.02, z1), .9); [F.beam((sg*(ME(e)-.3), v-.2, e), (x+sg*.46, v-.16, e), .09, .11, 'grey') for e in (z0+.4, z, z1-.4)]; F.box(1.0, .08, 1.3, sg*(ME(Z(f1-.6))+.45), y(L.d(f1)), Z(f1-.6), .02, 'grey')
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '67', Z(11.5), y(52.0), 1.25); number(N_, L, '67', Z(209.0), y(49.0), 1.0)


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(-2.6), y(59.6), 1.3)
    for sg in (1, -1):
        h, w = (sg*1.05, Z(1.0)), (sg*1.15, Z(21.0)); n = 22
        F.cable([(lerp(h[0], w[0], i/n), MD(1, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*1.2, MD(0, Z(22.6))+.5, Z(22.5))], .09)
        F.lathe([(.58, 0), (.58, .16), (.4, .28), (.26, .28), (.26, .02), (0, .02)], h[0], MD(1, Z(.6)), Z(.6), 'y', 22, 'grey')
        for f in (5.6, 10.4, 15.6): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .32, .95, xx, MD(1, z)+.18, z, .04, 'grey'); F.beam((xx, MD(1, z)+.3, z), (xx, MD(1, z)+.62, z-.38), .08, .08, 'dark')
        for x, z, k in ((sg*3.8*FT, Z(23.6), 1.3), (sg*12.2*FT, Z(23.6), .76)):               # windlass heads, the capstans outboard of them
            v = MD(x, z); s = k; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28))], x, v, z, 'y', 32, 'grey')
            for i in range(8): a = 2*pi*i/8; F.beam((x+.41*s*math.cos(a), v+.3*s, z+.41*s*math.sin(a)), (x+.46*s*math.cos(a), v+.9*s, z+.46*s*math.sin(a)), .07, .07, 'grey')
        F.box(2.6, .05, 4.0, sg*4.4*FT, MD(1.4, Z(23.4))+.01, Z(23.4), .02, 'dark')
        for x, f in ((2.0, 26.6), (4.9, 26.0)): F.lathe([(.13, 0), (.1, .78), (0, .8)], sg*x, MD(x, Z(f)), Z(f), 'y', 12, 'grey'); F.handwheel(.28, sg*x, MD(x, Z(f))+.9, Z(f), ax='y', mat='dark', knob=False)
        x, z = sg*OE[0][0]*FT, Z(OE[0][1]); oerlikon_seat(F, x, MD(x, z), z); ready_box(F, sg*4.8*FT, MD(1.4, Z(.2)), Z(-1.2), 1.2, .85, .5, pi)
        x, z = sg*OE[1][0]*FT, Z(OE[1][1]); oerlikon_seat(F, x, MD(x, z), z); g = D(80); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); light_shield(F, ring_of(x, z, 1.5, a0, a0+2*pi-g, 20), MD); ready_box(F, sg*9.6*FT, MD(2.8, Z(21.0)), Z(20.8), 1.2, .85, .5, 0)
        x, z = sg*13.0*FT, Z(32.6); tub(F, x, MD(x, z)+.35, z, .95, 1.1, n=18, floor=.36); mk51(F, x, MD(x, z)+.35, z, sg*.5)                          # the quads' light director
        for f, ww, r, hh in ((38.7, 14.6, .5, 1.1), (30.4, 1.6, .36, 1.0), (35.6, 24.0, .4, 1.05), (43.0, 27.0, .5, 1.15)): mushroom(F, sg*ww*FT, MD(ww*FT, Z(f)), Z(f), r, hh)
    q = [(23.2*FT, Z(44.4)), (17.6*FT, Z(43.2)), (12.2*FT, Z(41.9)), (6.2*FT, Z(40.9)), (0, Z(40.55))]; q = q[:-1]+[(-a, b) for a, b in q[::-1]]; F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+1.1, .06); F.tube([(a, MD(a, b)+1.1, b) for a, b in q], .05, 6, 'grey')      # her breakwater, its knees behind
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.2, .5, .8): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, MD(x, z), z-.05)); F.side([(0, 0), (0, 1.02), (-.12, 1.02), (-.85, .06), (-.85, 0)], .05, 0, mat='grey'); F.pop()
    e = [(ME(Z(f))*.985, Z(f)) for f in (-.6, -1.8, -3.0, -4.0, -4.9, -5.6, -6.1)]; e = e+[(0, Z(-6.5))]+[(-a, b) for a, b in e[::-1]]; light_shield(F, e, MD, 1.2)
    F.wall([(-2.9, Z(-.4)), (-.75, Z(-.4))], lambda a, b: MD(a, b)-.03, lambda a, b: MD(a, b)+1.2, .04); F.wall([(.75, Z(-.4)), (2.9, Z(-.4))], lambda a, b: MD(a, b)-.03, lambda a, b: MD(a, b)+1.2, .04)
    for x, f, w, l in ((0, 6.0, .95, 1.2), (0, 12.6, .95, 1.2), (0, 18.6, .95, 1.2), (1.1, 30.0, .95, 1.3), (-1.1, 30.0, .95, 1.3), (0, 36.8, 1.0, 1.4), (2.6, 38.4, 1.0, 1.4), (-2.6, 38.4, 1.0, 1.4)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    for q in (-1, 1): F.beam((0, MD(0, Z(21.5))+.012, Z(21.5)), (q*(ME(Z(21.5))-.3), MD(8, Z(21.5))+.01, Z(21.5)), .16, .03, 'grey')
    K_.lines(F, 66.0, -.2, 1.8); K_.gear(F, (2.0, 8.4, 24.6, 34.6, 47.4), (4.6, 28.0, 52.4), (), nets=(17.0, 49.0), rafts=(39.0, 54.0))
    a, b = Z(-5.9), MD(0, Z(-5.8))+1.15; F.tube([(0, b, a), (0, b+5.2, a+.25)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+5.2, a+.25, 'y', 10, 'grey')
    K_.barbette(F, 48.0, TT[0][1], 5.95, 5.75)


# ---- her superstructure, deck by deck -------------------------------------------------------------------------------------
P5 = lambda f, a0, a1, n=30: arc(35.0, f, 13.6, a0, a1, n, 44.6)                       # the platform an upper five-inch stands on
H0 = [(12, 103.1), (12, 100.05), (20.6, 100), (20.6, 98.1), (12, 98.05), (12, 95.2), (30.5, 95.1), (30.5, 92.25), (34, 92.2), (34, 68.9), (27.6, 66)]
D1 = [(12.6, 103.3), (12.6, 100.3), (21.2, 100.25), (21.2, 97.4)]+P5(95.5, -1.0, pi*.98)[1:-1]+[(34.8, 91.9), (34.6, 68.7), (28.2, 65.8)]
H1 = [(2.4, 103.5), (8.4, 102.5), (8.4, 100.05), (20.6, 100), (20.6, 98.1), (8.4, 98.05), (8.4, 95.05), (20.7, 95), (20.7, 81.4), (16.2, 79.4)]
D2 = [(2.6, 103.7), (9.0, 102.7), (9.0, 100.25), (21.2, 100.2), (21.2, 81.2), (16.6, 79.2)]
D3 = [(2.6, 103.7), (8.8, 102.7), (8.8, 100.0), (20.9, 99.9), (20.9, 90.6), (25.6, 90.55), (25.6, 88.75), (20.9, 88.7), (20.9, 81.2), (15.4, 79.3), (13.4, 79.0)]+[(13.4*math.cos(t), 78.1-2.7*math.sin(t)) for t in [pi/2*i/9 for i in range(1, 9)]]+[(0, 75.4)]
H3 = [(2.4, 103.5), (8.1, 102.5), (8.1, 88.9), (12.9, 88.0), (12.9, 87.3), (9.2, 86.3), (9.2, 81.0)]
D4 = [(2.6, 103.7), (8.8, 102.7), (8.8, 100.0), (20.8, 99.9), (20.8, 97.75), (14.8, 97.7), (14.8, 84.2), (10.2, 81.4), (9.2, 79.7)]
H4 = [(2.4, 103.4), (8.1, 102.4), (8.1, 90.0), (9.0, 87.0), (9.0, 83.8), (3.8, 81.2)]
D5 = [(8.4, 97.3), (11.4, 97.2), (11.4, 88.0), (9.8, 87.0), (9.4, 83.7), (4.1, 80.9)]


def main_house(out):
    A = P('Deckhouse_Main'); out.append(A); q = K_.block(A, H0, S1-.03); deck_plate(A, M(D1), S1, .11); v = y(60.0); d = lambda f: MD(10, Z(f))+.22; X = lambda sg: 'x+' if sg > 0 else 'x-'
    dress(A, O(H0), v, door=((0, .5), (4, .5), (6, .5), (8, .08), (8, .34), (8, .62), (8, .9), (9, .55)), sill=d(90), every=3.0, r=.18); [A.door(s*2.4, MD(2, Z(103.1))+.22, Z(103.1), 'z-', .72, 1.62) for s in (1, -1)]
    K_.barbette(A, 65.9, TT[1][1], 6.1, 5.9)
    for s in (1, -1): A.stairs((s*25.6*FT, MD(7.6, Z(63.6)), Z(63.4)), (s*25.6*FT, S1, Z(65.9)), .74)
    for sg in (1, -1):
        w, f, _ = UPP[0]; o = side(rr(30.6, 43.5, 97.7, 93.6), sg); A.prism(o, lambda x, z: MD(x, z)-.06, S1-.012, 'grey', bottom=False, top=False); A.tube([(a*1.001, MD(a, b)+.04, b) for a, b in o], .05, 5, 'grey', closed=True); ring_(A, sg*w*FT, S1, Z(f))      # her upper mount's handling room
        A.door(sg*37*FT, MD(11, Z(97.7))+.2, Z(97.7), 'z-', .7, 1.58); A.door(sg*38.6*FT, MD(11, Z(93.6))+.2, Z(93.6), 'z+', .7, 1.58); A.port(sg*(43.5*FT+.004), v, Z(95.6), X(sg), .18)
        for t in (-.5, .1, .7, 1.4, 2.1, 2.7): bracket(A, ((sg*(35+(8.0 if math.sin(t) > -.2 else 5)*math.sin(t)))*FT, Z(95.5+1.9*math.cos(t))), (sg*min(44.2, 35+13.2*math.sin(t))*FT, Z(95.5+3.3*math.cos(t))), S1-.11, 1.1, .06)
        A.stairs((sg*36.8*FT, MD(11, Z(86.6)), Z(86.6)), (sg*36.8*FT, S1, Z(89.4)), .74); deck_plate(A, side(O([(34.5, 92.2), (38.6, 92.2), (38.6, 89.4), (34.5, 89.4)]), sg), S1-.005, .1); lines_on(A, [(sg*38.4*FT, Z(92.0)), (sg*38.4*FT, Z(89.6))], S1, every=1.3)
        for f in (71.0, 74.6, 78.2, 82, 86): bracket(A, (sg*33.9*FT, Z(f)), (sg*34.5*FT, Z(f)), S1-.11, .4, .05)
        raft_rack(A, sg*34.1*FT, MD(10.4, Z(78.6)), Z(78.6), sg*pi/2, 1.2, 1.4, 2.4); raft_rack(A, sg*34.1*FT, MD(10.4, Z(73.4)), Z(73.4), sg*pi/2, 1.2, 1.4, 2.4)
        for f, w, r, hh in ((100.6, 27.0, .5, 1.15), (102.4, 18.0, .45, 1.1), (90.8, 38.8, .4, 1.0), (68.0, 38.0, .5, 1.1), (61.4, 24.0, .5, 1.15), (105.0, 9.0, .4, 1.0)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        for f, w, l, hh in ((89.6, 35.4, 1.4, .95), (99.0, 22.0, 1.5, 1.0)): z = Z(f); A.locker(sg*w*FT, MD(w*FT, z), z, l, hh, .6, sg*pi/2, 'grey')
        for f, w in ((81.0, 34.9), (70.2, 34.9), (101.8, 13.0)): hosereel(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), sg*pi/2, .44, .7)
        hatch(A, sg*42.0*FT, MD(12.8, Z(77.4)), Z(77.4), 1.0, 1.5); hatch(A, sg*20*FT, MD(6, Z(60.2)), Z(60.2), 1.0, 1.5); hatch(A, sg*43*FT, MD(13, Z(100.6)), Z(100.6), 1.0, 1.4)
    holes = [(sg*w*FT, Z(f), r*FT) for sg in (1, -1) for w, f, r in ((36.8, 88.6, 5.0), (25.6, 65.9, 2.4))]+[(0, Z(65.9), 6.4)]
    rails(A, [(x*.99, z) for x, z in M(D1)], S1, holes=holes, every=1.8)


def first_house(out):
    B = P('Deckhouse_First'); out.append(B); house(B, M(H1), S1, S2-.03, lip=.03); deck_plate(B, M(D2), S2, .1); q = O(H1); v = S1+1.4
    dress(B, q, v, door=((2, .5), (4, .5), (6, .5), (7, .2), (7, .55), (7, .88), (8, .5)), sill=S1+.15); [B.door(s*3.4*FT, S1+.15, Z(79.4), 'z+', .68, 1.55) for s in (1, -1)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; B.port(sg*(20.6*FT+.004), v, Z(99.05), X, .17)
        B.stairs((sg*14.8*FT, S1, Z(95.6)), (sg*14.8*FT, S2, Z(98.0)), .66); raft_rack(B, sg*20.8*FT, S1, Z(85.4), sg*pi/2, 1.2, 1.4, 2.4); raft_rack(B, sg*20.8*FT, S1, Z(90.0), sg*pi/2, 1.2, 1.4, 2.4)
        for f, w, l in ((83.0, 21.6, 1.3), (93.0, 21.6, 1.3)): B.locker(sg*w*FT, S1, Z(f), l, .95, .55, sg*pi/2, 'grey')
        for f, w in ((79.0, 26.0), (88.0, 28.6), (101.6, 11.0)): mushroom(B, sg*w*FT, S1, Z(f), .42, .95)
        hosereel(B, sg*22.0*FT, S1, Z(87.8), sg*pi/2, .4, .6); hatch(B, sg*27.6*FT, S1, Z(83.6), .95, 1.3)
        # her Oerlikons on the first deck, a screen before them, their boxes behind
        for i in (2, 3, 4, 5): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(B, x, S1, z); ready_box(B, sg*27.0*FT, S1, z, 1.3, .85, .5, sg*pi/2)
        light_shield(B, side(O([(27.6, 80.8), (33.4, 80.8), (34.4, 80.4), (34.4, 70.5), (33.6, 70.0), (28.4, 69.9)]), sg), S1, 1.2)
    rails(B, [(x*.985, z) for x, z in M(D2)], S2, holes=[(0, Z(78.6), 5.2)], every=1.8)


def second_house(out):
    B = P('Deckhouse_Second'); out.append(B); h2 = H1[:-2]+[(20.7, 82.2), (15.8, 79.5)]; house(B, M(h2), S2, FB-.03, lip=.03); deck_plate(B, M(D3), FB, .11); v = S2+1.4; dress(B, O(h2), v, door=((2, .5), (4, .5), (6, .5)), sill=S2+.15)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; B.port(sg*(20.6*FT+.004), v, Z(99.05), X, .17); B.stairs((sg*14.8*FT, S2, Z(98.0)), (sg*14.8*FT, FB, Z(95.6)), .66)
        for f in (90.3, 89.0): bracket(B, (sg*20.7*FT, Z(f)), (sg*25.4*FT, Z(f)), FB-.11, 1.1, .06)
        for t in (.45, 1.0): bracket(B, (sg*10.0*math.cos(t)*FT, Z(78.1-2.0*math.sin(t))), (sg*13.2*math.cos(t)*FT, Z(78.1-2.62*math.sin(t))), FB-.11, .9, .06)
        pillar(B, sg*13.0*FT, S2, FB-.12, Z(79.6), .08)


# ---- her bridges ------------------------------------------------------------------------------------------------------------
def flag_bridge(out):
    B = P('Bridge'); out.append(B); h = O(H3); house(B, M(H3), FB, NB-.03, lip=.03); v = FB+1.4; dress(B, h, v, door=((1, .3), (1, .8), (3, .5)), sill=FB+.15, skip=(5,)); d4 = O(D4); deck_plate(B, M(D4), NB, .12)
    a, b = h[5], h[6]; doors(B, a, b, FB+.15, (.16, .86), .7, 1.6); ports(B, a, b, v, (.32, .46, .6, .73), .17); [B.port(s*w*FT, v, Z(81.0)+.005, 'z+', .17) for s in (1, -1) for w in (2.4, 6.0)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; o = side(O([(8.0, 99.85), (20.5, 99.8), (20.5, 97.95), (8.0, 97.9)]), sg); B.prism(o, FB, NB-.1, 'grey', top=False, bottom=False); B.tube([(a, FB+.04, b) for a, b in o], .045, 5, 'grey', closed=True); B.port(sg*(20.5*FT+.004), v, Z(98.9), X, .17); B.door(sg*17.6*FT, FB+.15, Z(97.9), 'z+', .66, 1.55); B.door(sg*17.6*FT, FB+.15, Z(99.85), 'z-', .66, 1.55)
        # splinter shields round her signalmen's deck, the flag bags let down into its edge, the quad's tub on it
        f3 = O(D3); shield(B, side(f3[5:8], sg), FB-.11, FB+1.2, every=1.25); lines_on(B, [(sg*x*.985, z) for x, z in (f3[3], O([(20.9, 90.7)])[0])], FB, every=1.6); flagbag(B, sg*22.6*FT, FB, Z(89.7), 1.5)
        shield(B, side(f3[9:], sg), FB-.11, FB+1.28, every=1.25); lines_on(B, [(sg*x*.985, z) for x, z in O([(20.9, 88.6), (20.9, 86.5)])], FB, every=1.4)
        w, f, vq, _ = QD[2]; wing_quad(B, sg*w*FT, Z(f), vq, QR[2]*FT, (-pi/2, D(44)), 9)
        for e in (-1.4, 0, 1.4): bracket(B, (sg*20.7*FT, Z(f)+e), (sg*(w*FT+math.sqrt((QR[2]*FT)**2-e*e)-.05), Z(f)+e), vq-.11, 1.1, .07)
        pelorus(B, sg*19.0*FT, FB, Z(81.4)); signal12(B, sg*18.8*FT, FB, Z(91.4), sg*pi/2, 1.3); signal12(B, sg*18.8*FT, FB, Z(94.4), sg*pi/2, 1.3); lookout(B, sg*15.6*FT, FB, Z(80.6), sg*.8)
        B.locker(sg*9.6*FT, FB, Z(92.4), 1.5, .95, .6, sg*pi/2, 'grey'); B.stairs((sg*11.8*FT, FB, Z(95.0)), (sg*11.8*FT, NB, Z(97.4)), .64)
        for w_, f in ((14.2, 96.8), (14.2, 91.0), (14.2, 86.6), (10.4, 81.8)): pillar(B, sg*w_*FT, FB, NB-.12, Z(f), .075)


def nav_bridge(out):
    B = P('Navigating_Bridge'); out.append(B); h = O(H4); house(B, M(H4), NB, PH-.03, lip=.03); v = NB+1.4; dress(B, h, v, door=((1, .28), (1, .62)), sill=NB+.15, skip=(2, 3, 4)); a, b = h[2], h[3]; doors(B, a, b, NB+.15, (.3,), .7, 1.6); ports(B, a, b, v, (.7,), .17); a, b = h[3], h[4]; doors(B, a, b, NB+.15, (.72,), .7, 1.6); ports(B, a, b, v, (.2, .45), .17)
    def window(x, z, w, wd=.98): B.push(T(x, NB+1.78, z) @ RY(w)); B.cube(wd, .76, .04, 0, 0, .012, 'grey'); B.cube(wd-.14, .62, .03, 0, 0, .026, 'glass'); B.cube(wd+.06, .05, .18, 0, .44, .07, 'grey'); B.pop()
    a, b = h[4], h[5]
    for t in (.12, .37, .63, .88): x, z, w = wallspot(a, b, t); [window(sg*x, z, sg*w, .82) for sg in (1, -1)]
    [window(x*FT, Z(81.2), 0, .7) for x in (-2.6, 0, 2.6)]
    # the wind screen round her open bridge: plated to a man's chest, glass in frames over that, up to the conning tower's sides
    o = O(D4); s = o[6:]
    for sg in (1, -1):
        q = side(s, sg); shield(B, q, NB-.12, NB+1.3, every=1.2); g = q[1:] if sg > 0 else q[:-1]; B.tube([(x*.995, NB+1.98, z) for x, z in g], .035, 6, 'grey')
        for (ax, az), (bx, bz) in zip(g, g[1:]):
            l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/1.05)); yaw = math.atan2(bz-az, -(bx-ax))
            for i in range(n+1):
                e = (lerp(ax, bx, i/n)*.995, lerp(az, bz, i/n)); B.tube([(e[0], NB+1.28, e[1]), (e[0], NB+1.98, e[1])], .03, 5, 'grey')
                if i < n: x, z = lerp(ax, bx, (i+.5)/n)*.995, lerp(az, bz, (i+.5)/n); B.push(T(x, NB+1.64, z) @ RY(yaw)); B.cube(l/n-.1, .56, .025, 0, 0, 0, 'glass'); B.cube(l/n-.02, .05, .05, 0, -.31, 0, 'grey'); B.pop()
        X = 'x+' if sg > 0 else 'x-'; o5 = side(O([(8.0, 99.85), (20.5, 99.8), (20.5, 97.95), (8.0, 97.9)]), sg); B.prism(o5, NB+.001, PH-.12, 'grey', top=False, bottom=False); B.tube([(a, NB+.04, b) for a, b in o5], .045, 5, 'grey', closed=True); B.port(sg*(20.5*FT+.004), v, Z(98.9), X, .17); B.door(sg*15*FT, NB+.15, Z(97.9), 'z+', .66, 1.55)
        w, f, vq, _ = QD[3]; wing_quad(B, sg*w*FT, Z(f), vq, QR[3]*FT, (-pi/2, D(40)), 11, cone=1.5)
        x, z = sg*w*FT, Z(f); B.lathe([(QR[3]*FT*.36, -(NB-FB)), (QR[3]*FT*.36, -1.4)], x, NB, z, 'y', 30, 'grey'); B.push(T(x, FB+.15, z) @ RY(sg*pi*.8)); B.door(0, 0, QR[3]*FT*.36, 'z+', .62, 1.5); B.pop()
        lines_on(B, [(sg*x*.985, z) for x, z in (o[4], o[5], (14.8*FT, Z(96.4)))], NB, every=1.4); pelorus(B, sg*12.4*FT, NB, Z(84.6)); pelorus(B, sg*8.4*FT, NB, Z(80.6)); lookout(B, sg*12.8*FT, NB, Z(86.8), sg*pi/2); lookout(B, sg*12.8*FT, NB, Z(89.2), sg*pi/2); target(B, sg*11.4*FT, NB, Z(83.0), sg*.7)
        B.stairs((sg*10.6*FT, NB, Z(94.4)), (sg*10.6*FT, PH, Z(96.8)), .6)
        for w_, f in ((15.6, 96.2), (11.0, 91.0), (11.0, 88.4)): pillar(B, sg*w_*FT, NB, PH-.12, Z(f), .075)


def heavy(p, x, v, z, q):
    """One of her five-inch guns' directors, the height finder's peel on its q side."""
    mk37(p, x, v, z); mk22(p, x+q*1.85, v+3.95, z-.1); p.beam((x+q*.95, v+3.97, z-.35), (x+q*1.85, v+3.97, z-.3), .09, .09, 'grey')


def target(p, x, v, z, yaw):
    """A target designator: a pedestal with its glasses in a yoke."""
    p.lathe([(.26, 0), (.26, .05), (.15, .1), (.13, .95), (.2, 1.0), (.2, 1.06), (0, 1.06)], x, v, z, 'y', 18, 'grey')
    with p.at(T(x, v+1.24, z) @ RY(yaw)): p.box(.42, .16, .3, 0, 0, 0, .03, 'grey'); [p.cyl(.05, .42, q*.09, .1, .06, 'z', 12, .01, 'dark') for q in (-1, 1)]; p.tube([(-.24, 0, -.1), (-.24, .05, -.34), (.24, .05, -.34), (.24, 0, -.1)], .018, 5, 'grey')


def pilot_top(out):
    """Her pilothouse's roof: the lamps' wings, the directors' tubs, the four heavy anti-aircraft directors' tubes begin here."""
    B = P('Pilothouse_Top'); out.append(B); o = O(D5); deck_plate(B, M(D5), PH, .12); DF = y(101.6); v = PH+1.4
    tube_house(B, Z(84.1), PH, DF, 4.6*FT, rings=(PH+1.6,), door=2.4, rungs=-2.2, ports_=((pi/2, PH+1.7), (-pi/2, PH+1.7))); heavy(B, 0, DF, Z(84.1), -1)
    for sg in (1, -1):
        a = side(O([(7.6, 101.35)]+arc(22.4, 100.2, 4.5, -.1, pi+.1, 14)+[(7.6, 99.05)]), sg); deck_plate(B, a, PH+.004, .12); w = O(arc(22.4, 100.2, 4.5, 0, pi, 14)); shield(B, side(w, sg), PH-.12, PH+.62, every=1.2); lines_on(B, [(sg*8.8*FT, Z(101.25)), (sg*22.0*FT, Z(101.25))], PH, every=1.6); LAMPS.append((sg*22.4*FT, PH+.02, Z(100.2), sg))
        a = side(O([(7.6, 97.05)]+arc(17.4, 95.95, 4.3, 0, pi, 14)+[(7.6, 94.9)]), sg); deck_plate(B, a, PH+.008, .12); shield(B, side(O(arc(17.4, 95.95, 4.3, .2, pi, 14)), sg), PH-.12, PH+.62, every=1.2); LAMPS.append((sg*17.4*FT, PH+.02, Z(95.95), sg)); lines_on(B, [(sg*17.0*FT, Z(94.95)), (sg*11.5*FT, Z(94.9))], PH, every=1.4)
        for f in (101.0, 99.4): B.rod((sg*22.4*FT, PH-.12, Z(f)), (sg*8.2*FT, NB+.3, Z(f)), .07, 6, 'grey')
        B.rod((sg*19.0*FT, PH-.12, Z(95.95)), (sg*14.6*FT, NB+.1, Z(95.95)), .07, 6, 'grey')
        x, z = sg*17.5*FT, Z(98.05); tube_house(B, z, NB+.3, DF, 4.5*FT, rings=(PH+1.6,), door=None, rungs=sg*2.4, ports_=((sg*pi/2, PH+1.9),), x=x); B.push(T(x, PH+.15, z) @ RY(sg*-1.2)); B.door(0, 0, 4.5*FT-.005, 'z+', .6, 1.45); B.pop(); heavy(B, x, DF, z, sg)
        for f in (91.5, 87.5): x, z = sg*13.4*FT, Z(f); tub(B, x, PH+.012, z, 1.12, 1.12, n=24, floor=.13); mk51(B, x, PH, z, sg*1.2); bracket(B, (sg*11.0*FT, z), (sg*16.8*FT, z), PH-.12, 1.0, .06)
        lines_on(B, [(sg*11.2*FT, Z(90.4)), (sg*11.2*FT, Z(88.6))], PH, every=1.2); lines_on(B, [(sg*11.2*FT, Z(94.4)), (sg*11.2*FT, Z(92.6))], PH, every=1.2); lines_on(B, [(sg*9.7*FT, Z(86.4)), (sg*9.2*FT, Z(83.7)), (sg*4.0*FT, Z(81.0)), (0, Z(81.0))], PH, every=1.4)
        B.box(.5, .42, .7, sg*9.0*FT, PH+.62, Z(85.4), .03, 'dark'); B.cube(.1, .3, .4, sg*(9.0*FT+.22), PH+.62, Z(85.2), 'glass'); B.locker(sg*7.6*FT, PH, Z(88.8), 1.3, .85, .5, sg*pi/2, 'grey')       # her side lights


def tower_(out):
    """Her tower: the square trunk behind her pilothouse, its platforms, secondary conning, the air defence station and the main battery's director on top."""
    B = P('Tower'); out.append(B); X = lambda sg: 'x+' if sg > 0 else 'x-'; zt = Z(91.95)
    def box(w, f0, f1, v0, v1, r=1.5, top=True): q = side(rr(-w, w, f0, f1, r, 5), 1); B.prism(q, v0, v1, 'grey', bottom=False, top=False); B.tube([(a, v0+.04, b) for a, b in q], .04, 5, 'grey', closed=True); B.prism(q, v1-.001, v1, 'deck', bottom=False) if top else None; return q
    q0 = box(7.3, 94.3, 89.6, PH-.02, U1); q1 = box(6.7, 94.05, 90.0, U1-.02, U3); q2 = box(6.2, 93.95, 90.4, U3-.02, U4-.1)
    for v0, w, f in ((PH, 7.3, 89.6), (U1, 6.7, 90.0), (y(108.8), 6.7, 90.0), (U3, 6.2, 90.4), (y(125.0), 6.2, 90.4)):
        for sg in (1, -1): [B.port(sg*(w*FT+.004), v0+1.45, Z(e), X(sg), .16) for e in (91.3, 92.9)]
        if v0 != U3: [B.port(a, v0+1.5, Z(f)+.005, 'z+', .16) for a in (-1.1, 1.1)]
    for sg in (1, -1): B.door(sg*1.0, PH+.15, Z(94.3), 'z-', .66, 1.55); B.door(sg*7.3*FT, PH+.15, Z(90.6), X(sg), .66, 1.55); B.door(sg*6.7*FT, U1+.15, Z(93.4), X(sg), .62, 1.5); B.rungs(sg*6.7*FT, U1+.3, U3-.2, Z(92.2), X(sg), .42, .33, .11); B.rungs(sg*6.2*FT, U3+.3, U4-.2, Z(92.2), X(sg), .42, .33, .11)
    [B.tube([(a*1.004, v, zt+(b-zt)*1.004) for a, b in q], .03, 5, 'grey', closed=True) for q, v in ((q0, U1-.03), (q1, y(108.0)), (q2, y(125.0)))]
    # the first level over her pilothouse: a platform before her tower, a lamp on a wing either side behind it
    pf = [(6.4, 90.0), (5.6, 88.6), (3.4, 86.9), (0, 86.5)]; deck_plate(B, M(pf), U1, .1); lines_on(B, [(a*.96, b) for a, b in M(pf)], U1, h=1.0, every=1.2); B.lathe([(.34, PH-U1), (.34, -.4), (.8, -.1)], 0, U1, Z(87.7), 'y', 24, 'grey')
    deck_plate(B, M([(9.0, 95.0), (9.0, 93.7)]), U1+.004, .1)
    for sg in (1, -1): x, z = sg*9.5*FT, Z(94.3); deck_plate(B, ring_of(x, z, .84, n=26), U1+.008, .1); lines_on(B, [(a, b) for a, b in ring_of(x, z, .8, .3 if sg > 0 else -.3, (pi-.3)*(1 if sg > 0 else -1), 9)], U1, h=.9, wires=2, every=1.0); light36(B, x, U1, z, sg*pi/2, .1, .34); bracket(B, (sg*7.2*FT, z), (sg*11.6*FT, z), U1-.1, 1.0, .06)
    # over that her rangefinder of twelve feet and the radar plotters' shack behind it
    pr = [(8.2, 90.6), (8.2, 89.6), (6.4, 88.9), (5.2, 87.4), (3.4, 86.5), (0, 86.1)]; deck_plate(B, M(pr), U2, .1); shield(B, M(pr[1:]), U2-.1, U2+1.1, every=1.2); rangefinder(B, 0, U2, Z(88.1), 3.8, 0, .75); house(B, M([(7.6, 90.3), (7.6, 89.75)]), U2, U2+2.0, lip=.02)
    for sg in (1, -1): bracket(B, (sg*3.0*FT, Z(90.0)), (sg*3.0*FT, Z(86.7)), U2-.1, 1.5, .07); bracket(B, (sg*6.0*FT, Z(90.0)), (sg*6.0*FT, Z(88.8)), U2-.1, .9, .06)
    # her secondary conning station, bowed out before the tower, its slits; the direction finder's loop on an arm
    sc = [(6.6, 91.2), (8.2, 90.6), (8.4, 89.8), (7.2, 89.0), (4.6, 88.6), (0, 88.5)]; cw = [(6.2, 90.9), (7.7, 90.4), (7.9, 89.8), (6.8, 89.15), (4.4, 88.8), (0, 88.7)]; deck_plate(B, M(sc), U3, .12); B.prism(M(cw), U3, y(122.6), 'grey', bottom=False); B.tube([(a, y(122.6), b) for a, b in M(cw)], .04, 5, 'grey', closed=True); lv = O(cw)
    for a, b in zip(lv[1:], lv[2:]):
        l = math.dist(a, b)
        for t in ((.3, .72) if l > 1 else (.5,)): x, z, w = wallspot(a, b, t); [(B.push(T(sg*x, U3+1.5, z) @ RY(sg*w)), B.box(.52, .2, .1, 0, 0, .02, .02, 'grey'), B.cube(.42, .1, .03, 0, 0, .075, 'black'), B.pop()) for sg in (1, -1)]
    for sg in (1, -1): bracket(B, (sg*5.8*FT, Z(90.4)), (sg*6.2*FT, Z(89.0)), U3-.12, 1.2, .06); bracket(B, (sg*2.0*FT, Z(90.0)), (sg*2.0*FT, Z(88.7)), U3-.12, 1.4, .06)
    zr = Z(87.9); B.beam((0, U3-.1, Z(88.6)), (0, U3-.1, zr), .2, .12, 'grey'); B.rod((0, U3-1.3, Z(89.9)), (0, U3-.14, zr), .05, 6, 'grey'); B.lathe([(.12, 0), (.1, .5), (.14, .55), (.14, .7), (0, .7)], 0, U3-.06, zr, 'y', 14, 'grey'); B.ring(.46, .035, 0, U3+1.12, zr, 'x', 30, 6, 'grey'); B.ring(.46, .035, 0, U3+1.12, zr, 'z', 30, 6, 'grey')
    # battle lookouts' slits under her top; the signal yard; the bell
    for a, w in ((0, 0), (.9, 0), (-.9, 0)): B.box(.42, .16, .1, a, y(127.6), Z(90.4)+.02, .02, 'grey'); B.cube(.34, .08, .03, a, y(127.6), Z(90.4)+.075, 'black')
    B.lathe([(.0, .0), (.1, .0), (.13, .32), (.24, .44), (.27, .52), (.2, .52), (0, .5)], 0, PH-1.2, Z(80.7), 'y', 18, 'brass'); B.rod((0, PH-.7, Z(80.7)), (0, PH-.12, Z(80.85)), .03, 6, 'dark')
    for sg, h, r in ((1, .95, .15), (-1, .7, .12)): B.box(.8, .05, .6, sg*(6.2*FT+.35), y(121), Z(93.4), .01, 'grey'); B.lathe([(.08, 0), (.08, .2), (r, .3), (r, h), (r*.7, h+.12), (0, h+.14)], sg*(6.2*FT+.4), y(121)+.02, Z(93.4), 'y', 16, 'brass')
    # her air defence station: its shield, its lookouts, the coned foot of her main battery's director through the middle
    ad = [(4.4, 95.2), (8.3, 94.2), (8.3, 89.4), (5.8, 88.5)]; deck_plate(B, M(ad), U4, .12); shield(B, M(ad), U4-.12, U4+1.37, every=1.2, closed=True); vd = y(147.6)-.84
    B.loft([[(r*math.cos(2*pi*i/44), w, zt+r*math.sin(2*pi*i/44)) for i in range(44)] for w, r in ((U4, 1.92), (y(144.6), 1.62), (y(145.6), 1.5), (vd-.05, 1.5))], 'grey'); mk38(B, 0, vd, zt); B.push(T(0, 0, zt) @ RY(2.6)); B.door(0, U4+.15, 1.87, 'z+', .62, 1.5); B.pop(); B.push(T(0, 0, zt) @ RY(-2.5)); B.rungs(0, U4+.3, vd-.1, 1.8, 'z+', .42, .33, .11); B.pop()
    for sg in (1, -1):
        for w, f, a_ in ((6.3, 89.6, .5), (6.7, 91.4, 1.3), (6.6, 93.4, 1.9)): lookout(B, sg*w*FT, U4, Z(f), sg*a_)
        target(B, sg*3.6*FT, U4, Z(89.0), sg*.2); [bracket(B, (sg*6.1*FT, Z(f)), (sg*8.1*FT, Z(f)), U4-.12, .8, .05) for f in (93.4, 91.0)]; bracket(B, (sg*3.6*FT, Z(90.4)), (sg*3.8*FT, Z(88.7)), U4-.12, 1.0, .05); bracket(B, (sg*3.0*FT, Z(93.9)), (sg*3.2*FT, Z(95.0)), U4-.12, .8, .05)
    v = y(129.6); us.yard_on(B, v, Z(90.3)+.1, 7.9, .1); [B.rod((q*4.4, v, Z(90.3)+.1), (q*6.0*FT, v-2.6, Z(90.6)), .05, 6, 'grey') for q in (-1, 1)]; [B.rod((q*4.4, v, Z(90.3)+.1), (q*6.1*FT, v+.5, Z(92.8)), .045, 6, 'grey') for q in (-1, 1)]


def conning(out):
    C = P('Conning_Tower'); out.append(C); zc = Z(78.4); oval_tower(C, zc, [(v, w*FT, l*FT) for v, w, l in ((S1-.05, 11.8, 8.7), (S2, 11.4, 8.4), (y(75.0), 10.8, 8.0), (FB, 9.2, 7.2), (NB, 9.0, 7.0), (y(89.6), 8.9, 6.9), (y(90.4), 8.5, 6.5), (y(90.8), 7.8, 5.9))], [(FB, 9.05*FT, 7.05*FT), (NB-.3, 8.9*FT, 6.9*FT)], y(90.8), e=.94, decks=(S1, S2, NB))
    lines_on(C, [(7.4*FT*math.cos(t), zc+5.6*FT*math.sin(t)) for t in [2*pi*i/16 for i in range(17)]], y(90.8), h=.9, wires=2, every=1.5)


# ---- her funnels --------------------------------------------------------------------------------------------------------------
def funnels(out):
    for nm, f0, f1, base, v1, lid, w in (('Funnel_Forward', 103.3, 97.1, PH-.02, y(115.4), (y(119.4), y(123.2)), 7.9), ('Funnel_After', 123.6, 117.5, S2-.02, y(111.2), (y(115.2), y(119.0)), 7.95)):
        A = P(nm); out.append(A); c = tr(f0, f1, w, m=.6, a=.86); A.prism(mirror(c), base, v1, 'grey', bottom=False, top=False); f = lambda t: lerp(f0, f1, t); smoke_cap(A, Z(f0), Z(f1), w*FT, v1, lid, Z(f(.72)), Z(f(.44)), 1.72, 2.35)
        vs = [base+.06]+[v for v in (NB, PH, U1, y(108.5)) if v > base+.5 and v < v1-1]+[v1]; [A.tube([(x*1.004, v, z) for x, z in mirror(c)], .045, 5, 'grey', closed=True) for v in vs]
        # the walkway round her cap, its rail; the gratings of her fans, the pipes up her after side
        vl = v1-.05; zm = (Z(f0)+Z(f1))/2; o = [(x*1.1+(0 if x < .01 else .1), zm+(z-zm)*1.11) for x, z in c]; deck_plate(A, mirror(o), vl, .07, 'dark'); lines_on(A, [(x*.985, zm+(z-zm)*.985) for x, z in mirror(o)]+[(o[0][0]*.985, zm+(o[0][1]-zm)*.985)], vl, h=.95, wires=2, every=1.5)
        for t in (.2, .4, .6, .8): z = Z(f(t)); x = next(lerp(a[0], b[0], (z-a[1])/max(1e-9, b[1]-a[1])) for a, b in zip(c, c[1:]) if a[1] <= z <= b[1]); [A.rod((s*x*1.1+s*.02, vl-.06, z), (s*x, vl-.75, z), .035, 5, 'grey') for s in (1, -1)]
        zs = lambda t: Z(f(t)); W = lambda z: next(lerp(a[0], b[0], (z-a[1])/max(1e-9, b[1]-a[1])) for a, b in zip(c, c[1:]) if a[1] <= z <= b[1])
        for sg in (1, -1):
            for t0, t1, h0, h1 in ((.44, .58, 95.6, 100.2), (.62, .76, 95.6, 100.2)) if nm.endswith('ward') else ((.44, .58, 80.0, 85.0), (.62, .76, 80.0, 85.0), (.44, .58, 87.6, 92.0), (.62, .76, 87.6, 92.0)): a, b = zs(t0), zs(t1); intake(A, (W(a)+.01, a), (W(b)+.01, b), y(h0), y(h1), 2, 2, (sg,))
            for t, r in ((.13, .13), (.2, .1), (.27, .12)): z = zs(t); x = W(z)+r*.7; A.tube([(sg*x, base+.5, z), (sg*x, v1-.9, z), (sg*(x-.05), v1+.5, z)], r, 9, 'grey'); [A.cube(.14, .06, r*2+.12, sg*(x-r*.6), v, z, 'grey') for v in [lerp(base+1.4, v1-1.4, k/4) for k in range(5)]]
            A.rungs(sg*W(zs(.36)), base+.5, vl-.1, zs(.36), 'x+' if sg > 0 else 'x-', .42, .34, .11)
    # her after one's lamps, on a platform bowed out round its fore side
    C = out[-1]; vl = y(103.0); half = [(7.6, 119.6), (12.0, 119.3)]+arc(12.0, 118.1, 4.4, .05, pi-.4, 12)+[(9.0, 116.6), (0, 116.4)]; deck_plate(C, M(half), vl, .1); shield(C, M(half[1:-1]), vl-.1, vl+.62, every=1.25)
    for sg in (1, -1): LAMPS.append((sg*12.0*FT, vl+.02, Z(118.1), sg)); [C.rod((sg*w*FT, vl-.1, Z(f)), (sg*(x-.05), vl-2.0, Z(e)), .06, 6, 'grey') for w, f, e in ((13.6, 118.7, 119.6), (12.6, 117.4, 118.5)) for x in [next(lerp(a[0], b[0], (Z(e)-a[1])/max(1e-9, b[1]-a[1])) for a, b in zip(c, c[1:]) if a[1] <= Z(e) <= b[1])]]


# ---- her masts -------------------------------------------------------------------------------------------------------------------
YF, ZF, YA, ZA = y(155.4), Z(98.7), y(121.4), Z(116.5)


def masts(out):
    M_ = P('Foremast'); out.append(M_); b = y(121.4); pole(M_, (0, b, ZF), (0, YF, ZF), table([(b, .3), (y(140), .25), (YF, .2)])); M_.lathe([(.5, 0), (.5, .06), (.34, .1), (.34, .2), (0, .2)], 0, y(122.6), ZF, 'y', 22, 'grey')
    for q in (-1, 1): M_.tube([(q*1.3, y(131.6), Z(93.9)), (q*.14, y(141), ZF-.05)], .1, 9, 'grey'); M_.tube([(q*1.7, y(119.6), Z(100.9)), (q*.14, y(136), ZF-.1)], .1, 9, 'grey')
    o = ring_of(0, ZF, 1.05, n=22); deck_plate(M_, o, YF+.05, .07, 'dark'); lines_on(M_, [(x*.95, ZF+(z-ZF)*.95) for x, z in o+[o[0]]], YF+.05, h=.9, wires=2, every=1.1); [M_.rod((.9*math.cos(a), YF, ZF+.9*math.sin(a)), (0, YF-1.3, ZF), .035, 5, 'grey') for a in (.8, 2.4, 3.9, 5.5)]; radar_sk(M_, 0, YF+.06, ZF)
    v = y(145.0); us.yard_on(M_, v, ZF-.34, 4.4, .085); [M_.rod((q*2.8, v, ZF-.34), (0, v-1.6, ZF), .045, 6, 'grey') for q in (-1, 1)]; M_.rungs(0, y(123.6), YF-.2, ZF-.24, 'z-', .4, .34, .1)
    N = P('Mainmast'); out.append(N); b = y(111.6); pole(N, (0, b-3.4, ZA), (0, YA, ZA), table([(b-3.4, .24), (YA, .18)]), 14); [N.beam((q*.5, w, Z(117.6)), (0, w, ZA), .14, .16, 'grey') for q in (-1, 1) for w in (b-3.2, b-.4)]; N.lathe([(.2, -.5), (.75, -.06), (.8, 0), (0, 0)], 0, YA, ZA, 'y', 24, 'grey'); o = ring_of(0, ZA, .82, n=20); lines_on(N, [(x*.95, ZA+(z-ZA)*.95) for x, z in o+[o[0]]], YA, h=.85, wires=2, every=1.0); radar_sg(N, 0, YA, ZA, 1.0)
    # the wireless spreader on two struts out over her after funnel's stern side, the gaff
    v = y(117.0); zs = Z(127.4); us.yard_on(N, v, zs, 5.9, .08, (.3, .6, .85)); [N.rod((q*5.4, v, zs), (q*1.2, y(115.0), Z(123.0)), .06, 6, 'grey') for q in (-1, 1)]; [N.rod((q*.6, v, zs), (q*.7, y(115.6), Z(123.0)), .06, 6, 'grey') for q in (-1, 1)]; N.tube([(0, y(118.2), Z(122.4)), (0, y(122.0), Z(127.0))], .07, 8, 'grey')


# ---- her after superstructure ------------------------------------------------------------------------------------------------------
A0 = [(11.8, 145.2), (11.8, 137.75), (18.2, 137.7), (18.2, 129.3), (11.8, 129.25), (11.8, 123.1), (18.0, 123.05)]+arc(18.0, 121.6, 5.8, 0, pi, 14)[1:-1]+[(18.0, 120.1), (11.8, 120.05), (11.8, 115.2)]
E1 = [(12.4, 145.0), (12.4, 138.1), (18.8, 138.0), (18.8, 129.0), (12.4, 128.9), (12.4, 123.5), (24.2, 123.4), (24.2, 122.0), (33.0, 121.8)]+P5(118.4, .0, pi+.95, 34)+[(22.6, 115.9)]
G1 = [(7.4, 139.7), (7.4, 129.2), (8.4, 128.7), (8.4, 117.6)]
E2 = [(7.9, 140.0), (7.9, 137.1), (11.8, 137.0), (11.8, 128.3), (17.6, 128.2), (23.6, 125.0), (23.6, 121.0), (22.2, 120.1), (9.0, 120.0), (9.0, 117.2)]
G2 = [(7.2, 139.7), (7.2, 129.7)]
E3 = [(7.8, 140.0), (7.8, 129.3)]


def after_main(out):
    A = P('After_House'); out.append(A); K_.block(A, A0, S1-.03); deck_plate(A, M(E1), S1, .11); o = O(A0); v = y(60.0); d = MD(4, Z(130))+.2; X = lambda sg: 'x+' if sg > 0 else 'x-'
    dress(A, o, v, door=((0, .3), (0, .75), (4, .5), (1, .5), (3, .5)), sill=d, every=2.8, skip=tuple(range(6, 22))); a, b = o[-2], o[-1]; doors(A, a, b, d, (.25, .8), .7, 1.6); ports(A, a, b, v, (.45, .6), .17); [A.door(s*1.8, MD(2, Z(115.2))+.2, Z(115.2), 'z+', .72, 1.62) for s in (1, -1)]
    for sg in (1, -1):
        w, f, _ = UPP[1]; q = side(rr(29.8, 43.2, 121.0, 116.7), sg); A.prism(q, lambda x, z: MD(x, z)-.06, S1-.012, 'grey', bottom=False, top=False); A.tube([(a*1.001, MD(a, b)+.04, b) for a, b in q], .05, 5, 'grey', closed=True); ring_(A, sg*w*FT, S1, Z(f)); A.door(sg*36.4*FT, MD(11, Z(121))+.2, Z(121.0), 'z-', .7, 1.58); A.door(sg*36.4*FT, MD(11, Z(116.7))+.2, Z(116.7), 'z+', .7, 1.58); A.port(sg*(43.2*FT+.004), v, Z(118.8), X(sg), .18)
        for t in (.3, 1.0, 1.6, 2.2, 2.9, 3.6): bracket(A, ((sg*(35+(7.6 if math.sin(t) > 0 else 5)*math.sin(t)))*FT, Z(118.4+1.9*math.cos(t))), (sg*min(44.2, 35+13.2*math.sin(t))*FT, Z(118.4+3.3*math.cos(t))), S1-.11, 1.1, .06)
        A.push(T(sg*18.0*FT, d, Z(121.6)) @ RY(sg*1.9)); A.door(0, 0, 5.8*FT-.005, 'z+', .66, 1.55); A.pop(); A.port(sg*23.8*FT, v, Z(121.6), X(sg), .16)
        raft_rack(A, sg*18.4*FT, MD(5.6, Z(133.4)), Z(133.4), sg*pi/2, 1.2, 1.4, 2.4); A.stairs((sg*14.8*FT, MD(4.5, Z(126.0)), Z(126.2)), (sg*14.8*FT, S1, Z(123.6)), .72); A.stairs((sg*15.0*FT, MD(4.5, Z(141.4)), Z(141.0)), (sg*15.0*FT, S1, Z(138.3)), .72)
        for f, w, r, hh in ((125.0, 26.0, .5, 1.15), (138.6, 24.0, .5, 1.15), (142.6, 20.0, .45, 1.05), (113.4, 9.0, .5, 1.1), (112.4, 20.0, .4, 1.0)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        A.locker(sg*13.0*FT, MD(4, Z(143.6)), Z(143.6), 1.6, 1.0, .6, sg*pi/2, 'grey'); hosereel(A, sg*19.2*FT, MD(6, Z(130.4)), Z(130.4), sg*pi/2, .44, .7); hatch(A, sg*20.0*FT, MD(6, Z(145.6)), Z(145.6), 1.0, 1.4); hatch(A, sg*21.0*FT, MD(6, Z(114.0)), Z(113.6), 1.0, 1.4)
        w, f, vq, _ = QD[5]; wing_quad(A, sg*w*FT, Z(f), vq, QR[5]*FT, (-1.9, D(42)), 9)
        for e in (-1.4, 0, 1.4): bracket(A, (sg*18.2*FT, Z(f)+e), (sg*(w*FT+math.sqrt((QR[5]*FT)**2-e*e)-.05), Z(f)+e), vq-.11, 1.2, .07)
    K_.barbette(A, 149.1, TT[2][1], 6.1, 5.9); K_.barbette(A, 167.4, TT[3][1], 5.95, 5.75)
    holes = [(sg*w*FT, Z(f), r*FT) for sg in (1, -1) for w, f, r in ((16.8, Q3Z, 8.7), (14.8, 123.5, 2.6), (15.0, 138.1, 2.6))]+[(0, Z(149.1), 6.4)]; rails(A, [(x*.99, z) for x, z in M(E1)], S1, holes=holes, every=1.8)


def after_decks(out):
    B = P('After_Decks'); out.append(B); house(B, M(G1), S1, S2-.03, lip=.03); deck_plate(B, M(E2), S2, .1); q = O(G1); dress(B, q, S1+1.4, door=((0, .2), (0, .6), (0, .92), (2, .2), (2, .85)), sill=S1+.15); [B.door(s*1.2, S1+.15, Z(139.7), 'z-', .68, 1.55) for s in (1, -1)]
    house(B, M(G2), S2, FB-.03, lip=.03); deck_plate(B, M(E3), FB, .1); q = O(G2); dress(B, q, S2+1.4, door=((0, .25), (0, .7)), sill=S2+.15); B.door(0, S2+.15, Z(129.7), 'z+', .68, 1.55); lines_on(B, [(a*.97, b) for a, b in O([(7.8, 137.0)])+O([(7.8, 139.9)])[:1]+[(-a, b) for a, b in O([(7.8, 139.9), (7.8, 137.0)])]], FB, every=1.4)
    for sg in (1, -1):
        w, f, vq, _ = QD[4]; x, z = sg*w*FT, Z(f); wing_quad(B, x, z, vq, QR[4]*FT, (-2.0, D(42)), 10, cone=1.4)
        B.lathe([(QR[4]*FT*.36, MD(x, z)-.1-S2), (QR[4]*FT*.36, -1.3)], x, S2, z, 'y', 30, 'grey'); B.push(T(x, MD(x, z)+.2, z) @ RY(sg*2.2)); B.door(0, 0, QR[4]*FT*.36, 'z+', .64, 1.5); B.pop()
        # the boat crane's king post, its machinery under it, its boom topped up over the boats
        X = 'x+' if sg > 0 else 'x-'; zk = Z(121.7); xk = sg*18.0*FT; o = side(O([(17.0, 123.0)]+arc(18.0, 121.7, 5.2, 0, pi, 14)+[(8.6, 120.4), (8.6, 123.0)]), sg); B.prism(o, S1, S2-.1, 'grey', top=False, bottom=False); B.tube([(a, S1+.04, b) for a, b in o], .045, 5, 'grey', closed=True); B.door(sg*13.0*FT, S1+.15, Z(120.4), 'z+', .66, 1.5)
        top = y(97.4); pole(B, (xk, S2-.05, zk), (xk, top, zk), table([(S2, .42), (y(84), .38), (top, .26)]), 22); B.lathe([(.7, 0), (.7, .1), (.5, .2), (.5, .5), (0, .5)], xk, S2, zk, 'y', 24, 'grey'); B.lathe([(.3, 0), (.36, .1), (.36, .3), (0, .36)], xk, top, zk, 'y', 18, 'grey')
        A_, B_ = Vector((xk, y(75.2), zk+.55)), Vector((xk, y(95.4), Z(108.6))); n = 6; B.loft([[tuple(A_+(B_-A_)*t+Vector((r*math.cos(2*pi*j/14), r*math.sin(2*pi*j/14)*.86, r*math.sin(2*pi*j/14)*-.5))) for j in range(14)] for t, r in ((0, .16), (.12, .26), (.5, .3), (.88, .24), (1, .15))], 'grey'); B.box(.5, .7, .5, xk, y(75.2), zk+.42, .05, 'grey')
        for e in (-.14, .14): B.rod((xk+e, top+.1, zk+.2), (xk+e, B_.y+.12, B_.z-.2), .022, 5, 'rail'); B.rod((xk+e*.5, B_.y-.1, B_.z), (xk+e*.5, y(82.0), B_.z), .016, 4, 'rail')
        B.cyl(.24, .5, xk, top+.1, zk+.2, 'x', 18, .02, 'dark'); B.cyl(.22, .42, xk, B_.y, B_.z, 'x', 18, .02, 'dark'); B.box(.4, .6, .3, xk, y(81.4), B_.z, .05, 'dark'); B.rungs(xk, S2+.5, top-.2, zk-.36, 'z-', .4, .34, .11); B.box(.9, .7, 1.0, sg*12.6*FT, S2+.38, zk, .06, 'grey'); B.cyl(.3, .8, sg*12.6*FT, S2+.5, zk+.7, 'x', 18, .02, 'dark')
        B.stairs((sg*10.0*FT, S2, Z(133.8)), (sg*10.0*FT, FB, Z(136.2)), .6); B.rungs(sg*(7.4*FT), S1+.2, S2-.1, Z(133.0), X, .42, .33, .11)
        for f in (136.4, 134.0, 131.0): bracket(B, (sg*7.4*FT, Z(f)), (sg*11.6*FT, Z(f)), S2-.1, .9, .06)
    holes = [(sg*w*FT, Z(f), r*FT) for sg in (1, -1) for w, f, r in ((18.0, Q4Z, 9.2),)]; rails(B, [(x*.985, z) for x, z in M(E2)], S2, holes=holes+[(0, Z(117.4), 3.2)], every=1.7)


def after(out):
    B = P('After_Control'); out.append(B); a4 = y(86.0); zt = Z(131.2); n = 40
    se = lambda t, e: math.copysign(abs(t)**e, t); rg = lambda v, w, l, e: [(w*FT*se(math.cos(2*pi*i/n), e), v, zt+l*FT*se(math.sin(2*pi*i/n), e)) for i in range(n)]
    B.loft([rg(FB-.02, 7.0, 6.6, .45), rg(a4, 6.5, 6.1, .5), rg(y(97.6), 5.5, 5.4, .8), rg(y(98.6), 4.95, 4.95, 1), rg(y(100.7)-.89, 4.95, 4.95, 1)], 'grey'); mk38(B, 0, y(100.7)-.84, zt, -1); [B.tube([(a*1.004, b, zt+(c-zt)*1.004) for a, b, c in rg(v, w, l, e)], .04, 5, 'grey', closed=True) for v, w, l, e in ((FB+.05, 6.97, 6.57, .45), (a4, 6.5, 6.1, .5))]
    [B.port(s*.9, FB+1.45, zt+6.4*FT, 'z+', .16) for s in (1, -1)]; B.door(0, FB+.15, zt-6.5*FT, 'z-', .66, 1.55)
    # her after air defence station with its light directors, slits for the lookouts under the director
    ad = [(5.2, 134.7), (8.9, 133.7), (8.9, 130.4), (6.4, 129.7)]; deck_plate(B, M(ad), a4, .12); shield(B, M(ad), a4-.12, a4+1.45, every=1.2)
    for sg in (1, -1):
        x, z = sg*10.6*FT, Z(129.9); tub(B, x, a4+.012, z, 1.0, 1.12, n=24, floor=.13); mk51(B, x, a4, z, sg*pi/2); bracket(B, (sg*6.0*FT, z-.2), (sg*13.4*FT, z), a4-.12, 1.1, .06); x, z = sg*9.0*FT, Z(135.2); tub(B, x, FB+.012, z, 1.05, 1.12, n=24, floor=.12); mk51(B, x, FB, z, sg*2.0); bracket(B, (sg*7.2*FT, z), (sg*12.2*FT, z), FB-.12, .9, .06)
        lookout(B, sg*7.4*FT, a4, Z(131.4), sg*pi/2); lookout(B, sg*6.6*FT, a4, Z(133.6), sg*2.4); target(B, sg*3.0*FT, a4, Z(134.2), pi)
        for f in (133.6, 132.0): bracket(B, (sg*6.6*FT, Z(f)), (sg*8.8*FT, Z(f)), a4-.12, .8, .05)
        for t in (-.9, 0, .9): B.push(T(sg*5.95*FT, y(91.6), zt+t) @ RY(sg*pi/2)); B.box(.42, .16, .1, 0, 0, .0, .02, 'grey'); B.cube(.34, .08, .03, 0, 0, .06, 'black'); B.pop()
        B.rungs(sg*6.5*FT, FB+.3, a4+.2, Z(132.2), 'x+' if sg > 0 else 'x-', .42, .33, .11)
    # her after heavy anti-aircraft director low on its tube; the compass platform on its bracket behind her after funnel
    z = Z(138.3); v = y(85.4); tube_house(B, z, FB, v, 4.6*FT, rings=(FB+1.1,), door=.6, rungs=-.7); heavy(B, 0, v, z, 1)
    w = [(3.0, 129.4)]+[(3.0*math.cos(t), 127.0-.9*math.sin(t)) for t in [pi/2*i/6 for i in range(6)]]+[(0, 126.1)]; deck_plate(B, M(w), FB+.004, .1); lines_on(B, [(a*.95, b) for a, b in M(w)], FB, every=1.2); [bracket(B, (s*2.0*FT, Z(129.7)), (s*2.0*FT, Z(126.8)), FB-.1, 1.6, .06) for s in (1, -1)]
    zc = Z(126.9); B.lathe([(.3, 0), (.3, .06), (.2, .12), (.19, .95), (.3, 1.05), (.33, 1.22), (.2, 1.42), (0, 1.46)], 0, FB, zc, 'y', 22, 'grey'); [B.lathe([(0, -.15), (.11, -.1), (.15, 0), (.11, .1), (0, .15)], s_*.44, FB+1.15, zc, 'y', 12, 'dark') for s_ in (-1, 1)]


# ---- her boats -----------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    # the skid beams between her superstructures, three nests of boats on them: a fifty-foot launch with a forty-foot boat in it
    for f in (106.6, 110.0, 113.4):
        z = Z(f); B.beam((-24*FT, S1-.2, z), (24*FT, S1-.2, z), .3, .36, 'grey'); [B.beam((x*FT, MD(x*FT, z)-.05, z), (x*FT, S1-.36, z), .22, .22, 'grey') for x in (-23.4, -8.6, 8.6, 23.4)]; [B.beam((s*23.4*FT, S1-1.3, z), (s*20.0*FT, S1-.36, z), .1, .1, 'grey') for s in (1, -1)]
    for x, bow in ((0, 0), (17.6, 0), (-17.6, 0)):
        z = Z(109.5); B.push(T(x*FT, S1, z)); us.launch(B, 0, .55, 0, 15.2, 3.6, 1.75); us.launch(B, 0, 1.75, -.5, 12.2, 2.9, 1.5, cabin=x == 0, cover=x != 0); B.pop()
        for e in (-4.0, 0, 4.0): B.side([(z+e-.13, S1-.02), (z+e+.13, S1-.02), (z+e+.13, S1+1.0), (z+e-.13, S1+1.0)], 2.1, x*FT, mat='wood'); [B.beam((x*FT+s*.9, S1+.5, z+e), (x*FT+s*1.75, S1+1.25, z+e), .1, .14, 'wood') for s in (1, -1)]
    for sg in (1, -1):
        for f, w, l, bb_, h, kind in ((109.7, 29.4, 12.2, 3.3, 1.6, 'cover'), (131.2, 28.0, 10.7, 3.0, 1.5, 'cabin')):
            x, z = sg*w*FT, Z(f); v = MD(x, z); us.launch(B, x, v+.6, z, l, bb_, h, cover=kind == 'cover', cabin=kind == 'cabin')
            for e in (-l*.27, l*.24): B.side([(z+e-.13, v-.02), (z+e+.13, v-.02), (z+e+.13, v+.86), (z+e-.13, v+.86)], 1.9, x, mat='wood'); [B.rod((x+s*bb_*.47, v+.6+h*.8, z+e), (x+s*bb_*.62, v+.02, z+e), .02, 4, 'rail') for s in (1, -1)]
        x, z = sg*47.6*FT, Z(119.0); v = MD(x, z)+.62; B.whaleboat(x, v, z, 9.1, 2.4, 1.1, yaw=0, cover=sg < 0, gripes=(-2.7, 2.7)); [B.side([(z+e-.12, v-.62), (z+e+.12, v-.62), (z+e+.12, v+.18), (z+e-.12, v+.18)], 1.5, x, mat='wood') for e in (-2.2, 2.2)]


# ---- the tubs of her other guns ------------------------------------------------------------------------------------------------------
def guns_about(out):
    A = P('Gun_Tubs'); out.append(A)
    for sg in (1, -1):
        for i, gap, dr in ((0, (-pi/2, D(32)), None), (1, (-pi/2, D(32)), (30.4, 57.8)), (6, (-pi/2, D(32)), (47.4, 151.6)), (7, (-pi/2, D(32)), (46.4, 179.2)), (8, (-2.4, D(34)), None)):
            w, f, v, _ = QD[i]; x, z = sg*w*FT, Z(f); vq = MD(x, z); deck_quad(A, x, z, vq, QR[i]*FT, gap, vq-.6)
            if dr: a, b = sg*dr[0]*FT, Z(dr[1]); vv = MD(a, b)+.5; tub(A, a, vv, b, 1.1, 1.12, n=22, floor=.52); mk51(A, a, vv, b, sg*(1.0 if f < 100 else 2.0))
        # the mounts on her main deck, each on its ring
        for w, f, _ in LOW: x, z = sg*w*FT, Z(f); ring_(A, x, MD(x, z), z); A.tube([(x+2.36*math.sin(t), MD(x+2.36*math.sin(t), z)+.03, z+2.36*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .045, 5, 'grey', closed=True); A.lathe([(2.32, -.6), (2.32, .02)], x, MD(x, z), z, 'y', 48, 'grey')
        # her Oerlikons in the open, behind screens along her rail
        for ids, f0, f1, w0 in (((6, 7), 76.8, 71.4, 49.6), ((8, 9, 10), 100.6, 92.6, 50.4), ((11, 12, 13, 14), 123.8, 113.2, 52.4), ((15, 16, 17), 144.2, 136.2, 50.4)):
            e = lambda f: ME(Z(f))/FT-.75; s = O([(w0, f0), (e(f0)-1.0, f0), (e(f0-.3), f0-.4)]+[(e(f), f) for f in [lerp(f0-1, f1+1, k/4) for k in range(5)]]+[(e(f1+.3), f1+.4), (e(f1)-1.0, f1), (w0, f1)]); light_shield(A, side(s, sg), MD, 1.2)
            for i in ids: x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(A, x, MD(x, z), z); ready_box(A, sg*(w0+.6)*FT, MD(w0*FT, z), z, 1.3, .85, .5, sg*pi/2) if ids[0] != 11 else None
            if ids[0] == 11: [ready_box(A, sg*44.4*FT, MD(13.4, Z(f)), Z(f), 1.3, .85, .5, sg*pi/2) for f in (113.9, 123.6)]


# ---- her waist -------------------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((91.6, 77.6), (112.4, 101.6), (135.4, 124.8), (180.4, 145.2)): K_.lines(F, a, b, 1.8)
    K_.gear(F, (66.6, 79.0, 104.0, 112.0, 128.0, 145.0, 162.0, 171.6), (70.4, 102.4, 111.4, 134.6, 147.2, 166.0, 174.6), (), nets=(90.2, 149.8), rafts=(109.0, 160.0, 169.2))
    for sg in (1, -1):
        for f, w in ((110.6, 41.0), (125.6, 40.0), (87.4, 40.4), (146.6, 40.0)): mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), .45, 1.05)
        x, z = sg*36.6*FT, Z(171.6); v = MD(x, z); F.box(1.7, .12, 2.6, x, v+.06, z, .03, 'grey'); F.cyl(.42, 2.4, x, v+.72, z, 'x', 22, .03, 'dark'); [F.cyl(.6, .12, x+q*.72, v+.72, z, 'x', 24, .02, 'grey') for q in (-1, 1)]; F.box(.9, .9, .8, x, v+.6, z-1.0, .06, 'grey'); [F.lathe([(.3, 0), (.24, .2), (.24, .4), (.32, .6), (0, .62)], x+q*1.2, v+.72, z, 'x' if q > 0 else '-x', 18, 'grey') for q in (-1, 1)]      # her winches
        for f, w in ((162.0, 28.6),): hatch(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), 1.0, 1.5)
        five_drill(F, sg*2.4, MD(2.4, Z(156.4)), Z(157.4))


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for i in (18, 19): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(F, x, MD(x, z), z)
        light_shield(F, side(O([(27.0, 191.2), (34.6, 190.9), (36.2, 189.8), (35.6, 188.0), (33.2, 185.6), (30.4, 185.1), (26.0, 185.4)]), sg), MD, 1.2); [ready_box(F, sg*w*FT, MD(7.6, Z(f)), Z(f), 1.3, .85, .5, sg*2.4) for w, f in ((25.4, 187.2), (27.0, 189.6))]
        # her catapults' turntables; the light director between the quads right aft
        x, z = sg*26.8*FT, Z(212.0); v = MD(x, z); F.lathe([(1.75, -.1), (1.75, .1), (1.6, .14), (1.6, .2), (0, .2)], x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.68, x, v+.1, z, r=.03)
        for f, w, r, hh in ((176.4, 22.0, .55, 1.2), (182.8, 14.0, .5, 1.1), (192.0, 12.4, .4, 1.0), (203.6, 5.4, .4, 1.0), (206.6, 14.0, .4, 1.0), (178.4, 34.0, .5, 1.1)): mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        hatch(F, sg*7.0*FT, MD(2, Z(186.6)), Z(186.8), 1.0, 1.5); hatch(F, sg*22.0*FT, MD(6.6, Z(180.6)), Z(180.8), 1.0, 1.4); hatch(F, sg*11.0*FT, MD(3.2, Z(204.6)), Z(204.8), .95, 1.3); bitt(F, sg*15.2*FT, MD(4.4, Z(219.6)), Z(220.8), -sg*.75, .18, .64, .92)
    x, z = 0, Z(192.6); vv = MD(0, z)+.5; tub(F, x, vv, z, 1.3, 1.12, n=24, floor=.52); mk51(F, x, vv, z, pi); hatch(F, 0, MD(0, Z(179.0)), Z(179.0), 1.0, 1.4); hatch(F, 1.4, MD(1, Z(217.3)), Z(216.9), 1.2, 1.2)
    x, z = 3.4*FT, Z(188.9); F.lathe([(.62, 0), (.62, .12), (.36, .26), (.36, .86), (.62, .98), (.62, 1.1), (0, 1.12)], x, MD(1, z), z, 'y', 26, 'grey')
    F.box(1.9, .06, 3.0, 0, MD(0, Z(200.0))+.02, Z(208.4), .02, 'grey')
    K_.lines(F, 201.4, 180.4, 1.8); K_.gear(F, (182.0, 191.8, 200.8), (196.4,), (), nets=(187.0,), rafts=(193.6,))
    stern_crane(F, 0, MD(0, Z(221.4))+.05, Z(221.4), 0.0, 6.9, 9.0)
    o = [(ME(Z(f))-.12, Z(f)) for f in (218.8, 220.2, 221.4, 222.4, 223.2)]; lines_on(F, o+[(0, Z(223.62))]+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.5)
    a = Z(223.5); F.tube([(0, MD(0, a), a), (0, MD(0, a)+5.6, a-1.1)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, MD(0, a)+5.6, a-1.1, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); vf, va = y(145.0)+.05, y(117.0)+.05; zf, za = ZF-.4, Z(127.4)
    for q in (-1, 1):
        for x0, x1 in ((3.9, 5.3), (2.4, 3.3)):
            A, B = Vector((q*x0, vf, zf)), Vector((q*x1, va, za)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.6*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.6*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.14, YF-.4, ZF), (q*1.9, U4+1.3, Z(94.6)), .016, 4, 'rail'); w.rod((q*.1, YF-.5, ZF), (q*1.6, y(116.6), Z(102.4)), .016, 4, 'rail')
        for t in (.45, .55, .65, .75): w.rod((q*7.9*t, y(129.6)-.1, Z(90.3)+.1), (q*(4.4+2.4*(t-.45)), FB+.95, Z(89.9)), .008, 3, 'rail')
