"""Steel Currents: Naval Battles. USS North Carolina (BB-55) as she left Puget Sound in September
1944: nine 16-inch/45 in three triples, twenty 5-inch in ten twins, fifteen quadruple Bofors and
thirty-six Oerlikons, her tower and two funnels, two catapults and the crane at her stern.

Her levels, her tower, her directors' heights, her skegs, screws and rudders are off the Navy's
outboard profile of her class (4 May 1937, National Archives 31491079); how her decks and her
guns lie across her off a plan of her in 1942 (navsource.net 015595); what the war put on her,
her bridge wings, her Bofors, her radars and her masts, off the yard's photographs of 24
September 1944 (BuShips 72482 and its fellows) and one from the air in 1946 (navsource.net
015512). Positions are frames (Z), feet of half-breadth, feet over her base line (y). Her big
searchlights are the game's own (shared/lampSeats.js), and so are her catapults' girders."""
from common import *
from hullform import number, FT
from northcarolina_lines import L, STATIONS, STERN
from parts import anchor, bilge_keel, rudder
import usn_cruiser as us
import usn_battleship as bb
import guns as light
from usn_cruiser import *
from usn_battleship import *
from decks import *

Z, y = L.z, L.y
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .018
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
S1, S2, S3, S4, S5 = (y(h) for h in (57.4, 65.1, 72.8, 80.2, 88.9))                   # her superstructure deck, the second, the navigating bridge, the deck over it, her open bridge
A2, A3, A4 = y(65.5), y(73.9), y(81.7)                                              # her after superstructure's levels
LP, TQ, U1, U2 = y(73.7), y(84.6), y(107.4), y(122.2)                              # the lamps' and side directors' platform, her tower's quads, the tower's two galleries


def turret45(b, g):
    """The 16-inch/45 triple: the same house as the Iowas', guns five calibres shorter."""
    return turret16(b, g, 16.35)


def turret45q(b, g):
    """The same with a quadruple Bofors' tub on the after end of its roof, as her third has."""
    return turret16q(b, g, 16.35)


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def S(half, sg): return side(O(half), sg)
def nose(w, f0, f1, n=8, c=0.0): return [(c+(w-c)*math.cos(t), f0-(f0-f1)*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]      # rounded in from w feet at f0 to her centreline at f1
rr = lambda *a, **k: rr_(Z, *a, **k)


KINDS = {'t406c45': (turret45, 3), 't406c45q': (turret45q, 3), **{k: us.KINDS[k] for k in ('s38t', 'aa4')}, 'aa1': light.KINDS['aa1']}
TT = [(45.3, y(54.0)), (62.7, y(62.2)), (138.4, y(54.4))]
UPP, LOW = [(30.8, 86.8, 0), (30.8, 100.4, .2), (30.8, 113.6, pi)], [(44.4, 93.6, .1), (44.4, 106.9, pi)]        # her five-inch: on her superstructure deck, on her main deck
QR = 9.0; QD = [(16.8, 88.9, TQ, 1.3), (16.6, 106.4, LP, 1.6), (14.4, 123.6, A3, 2.1), (25.6, 77.6, y(58.6), .9), (33.4, 59.6, None, .9), (35.4, 131.6, None, 2.2), (16.6, 174.6, None, 2.7)]
OE = [(6.2, 3.4, None, .3), (9.6, 9.2, None, .5), (12.6, 14.0, None, .7), (37.6, 66.6, None, 1.1), (41.2, 68.9, None, 1.2), (30.6, 72.4, S1, 1.0), (36.4, 82.6, S1, 1.4), (36.4, 80.2, S1, 1.3),
      (37.0, 141.4, None, 1.7), (35.2, 144.0, None, 1.8), (48.4, 99.6, None, 1.5), (48.4, 101.8, None, 1.6), (39.0, 123.4, None, 1.7), (42.0, 120.8, None, 1.6), (13.6, 78.0, S4, 1.0), (28.4, 147.4, None, 1.9), (26.4, 150.2, None, 2.0), (10.0, 126.9, A4, 2.4)]
at = lambda w, f, v: MD(w*FT, Z(f)) if v is None else v
SEATS = [('t406c45q' if i == 2 else 't406c45', f'Turret_{i+1}', 0, v, Z(f), pi if i == 2 else 0) for i, (f, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, a) in enumerate(UPP): SEATS.append(('s38t', f'Five_{s}{i+1}', sg*w*FT, S1+RING, Z(f), sg*a if a < 3 else a))
    for i, (w, f, a) in enumerate(LOW): SEATS.append(('s38t', f'Five_{s}{i+4}', sg*w*FT, MD(w*FT, Z(f))+RING, Z(f), sg*a if a < 3 else a))
    for i, (w, f, v, a) in enumerate(QD): SEATS.append(('aa4', f'Bofors_{s}{i+1}', sg*w*FT, at(w, f, v)+PED+.05, Z(f), sg*a))
    for i, (w, f, v, a) in enumerate(OE): SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', sg*w*FT, at(w, f, v)+.03, Z(f), sg*a))
SEATS += [('aa4', 'Bofors_T3', 0, TT[2][1]+2.99+.42+.35, Z(TT[2][0])+7.45, 0)]

SHEET = {'main': ['t406c45', 't406c45q'], 'sec': ['s38t'], 'names': ['No.1', 'No.2', 'No.3'], 'on': {'Bofors_T3': 'No.3'}, 'aa': [
    ('aa4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her fifteen quads: seven a side, from abreast No.2 to her stern, and one on No.3\'s roof, which goes round with it.']),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Thirty-six single Oerlikons.'])]}
FIT = dict(seed=55, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Open_Bridge', 'Tower', 'After_Control'))
VIEWS = {'bow': ((76, 30, 168), (0, 8, 26), 32), 'quarter': ((-80, 32, -168), (0, 8, -24), 32), 'port': ((296, 18, 0), (0, 11, 0), 44), 'stbd': ((-296, 18, 0), (0, 11, 0), 44), 'top': ((0, 306, 0), (0, 0, .01), 43),
         'bridge': ((40, 32, 66), (0, 17, 12), 36), 'bridgeaft': ((-42, 36, -34), (0, 17, 2), 40), 'fcsl': ((26, 22, 116), (0, 7, 76), 42), 'waist': ((48, 24, -26), (0, 10, -14), 46), 'waist2': ((-48, 24, 16), (0, 11, -8), 46),
         'after': ((34, 28, -82), (0, 12, -42), 40), 'quarterdeck': ((-34, 28, -124), (0, 6, -78), 44), 'stern': ((28, 16, -146), (0, 4, -104), 40), 'under': ((44, -16, -142), (0, -4, -88), 36), 'mast': ((34, 46, 42), (0, 34, 2), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=36, camber=CAM, across=12, paint=lambda z: 'deck' if z > Z(10.2) else 'wood'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); main_house(out); bridge(out); nav_bridge(out); open_bridge(out); tower_(out); funnels(out); lamps_deck(out); masts(out); after(out); guns_about(out); waist(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406c45': 30, 't406c45q': 30, 's38t': 30})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); xs = 13.4
    foot = table([(130, .0), (160.6, .0), (162.0, .5), (163.2, 2.2), (163.9, 5.0), (164.2, 7.4)]); wt = table([(130, 4.0), (138, 6.0), (148, 6.0), (155, 4.6), (160, 2.9), (164.2, .7)]); wb = table([(130, 3.4), (138, 2.6), (150, 1.6), (160, .8), (164.2, .4)])
    for sg in (1, -1):
        R = []
        for f in (130, 133, 137, 141, 145, 149, 152.5, 155.5, 158, 160, 161.4, 162.6, 163.5, 164.2):
            z = Z(f); h0 = foot(f); top = L.k(f)+2.4; hh = [h0+(top-h0)*t for t in (0, .03, .12, .3, .5, .7, .86, 1)]; w = [lerp(wb(f), wt(f), (max(0, h-h0)/max(.1, top-h0))**1.5) for h in hh]; w[0] *= .72
            q = [(sg*xs*FT+a*FT, y(h), z) for a, h in zip(w, hh)]; R.append(q+[(sg*xs*FT-a*FT, y(h), z) for a, h in reversed(list(zip(w, hh)))])
        K.loft(R, 'hull'); K.lathe([(.12, 0), (.34, .5), (.5, 2.4), (.56, 6), (.56, 8.6), (.44, 9.0), (0, 9.05)], sg*xs*FT, y(8.8), Z(156.8), '-z', 24, 'hull'); K.lathe([(.25, 0), (.25, .7), (0, .7)], sg*xs*FT, y(8.8), Z(164.2), '-z', 18, 'hull')
        # her twin rudders, each behind an inboard screw
        x = sg*xs*FT; rudder(K, [(y(1.0), Z(168.3)), (y(11), Z(167.7)), (y(20.6), Z(167.2))], [(y(1.0), Z(171.7)), (y(11), Z(172.2)), (y(22.6), Z(172.8))], .84, x=x); K.lathe([(.48, y(20.6)), (.48, y(25.6))], x, 0, Z(169.6), 'y', 20, 'hull')
    K_.screws(K, [(30.6, 143.4, 9.6, 33.4, 157.0, 8.9, ((155.4, 27.6, 34.6),), 3.4)])
    bilge_keel(K, L, Z(120), Z(58), y=lambda z: y(3.4+1.6*max(0, (Z(70)-z)*-1/15)**1.5 if z > Z(70) else 3.4), d=.95)


# ---- on her side ----------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y(h), Z(L.stem(h))+.02) for h in (1.6, 3, 8, 14, 20, 27, 34, 39, 43.6, 48, 52, 57, 61)], .085, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(Z(179.2), Z(-1.5), i/110) for i in range(111)]], .06, 6, 'grey')
        def scuttle(f, h, r=.16):
            z, v = Z(f), y(h); x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()
        for f in range(12, 174, 4):
            if f % 12 or f < 60: scuttle(f+.4, L.d(f)-5.2)
        for f in range(16, 40, 4): scuttle(f+1.4, L.d(f)-13.2, .15)
        for f in (13.8, 55.0, 91.0, 123.0, 150.2):
            z = Z(f); v = y(36.0); h1 = y(L.d(f)-1.1)
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for f in range(22, 172, 10): z = Z(f); h = L.d(f); F.tube([(sg*(L.half(z, y(h-1.9))-.05), y(h-1.9), z), (sg*(L.half(z, y(h-1.9))+.1), y(h-2.1), z), (sg*(L.half(z, y(h-5))+.09), y(h-5), z)], .06, 6, 'grey')
        for f0, f1 in ((82.0, 74.5), (118.0, 110.5)): v = lambda z: L.sheer(z)-.9; q_ = [(sg*(L.half(z, v(z))+.2), v(z), z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q_, .14, 10, 'wood'); [F.cube(.4, .12, .16, q_[k][0]-sg*.12, q_[k][1]-.16, q_[k][2], 'grey') for k in (0, 3, 6)]
        z0, z1 = Z(135.6), Z(129.8); z = (z0+z1)/2; x, v = sg*(ME(z0)+.5), L.sheer(z)-.5; F.stairs((x, v-.05, z0), (x+sg*.5, v+.02, z1), .9); [F.beam((sg*(ME(e)-.3), v-.2, e), (sg*(ME(e)+.96), v-.16, e), .09, .11, 'grey') for e in (z0+.4, z, z1-.4)]; F.box(1.0, .08, 1.3, sg*(ME(Z(129.2))+.45), L.sheer(Z(129.2)), Z(129.0), .02, 'grey')
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '55', Z(9.2), y(49.4), 1.2, lift=.03); number(N_, L, '55', Z(168.6), y(44.0), .95)


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(5.0), y(52.8), 1.2)
    for sg in (1, -1):
        h, w = (sg*1.15, Z(7.4)), (sg*1.3, Z(28.4)); n = 24
        F.cable([(lerp(h[0], w[0], i/n), MD(1, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*1.34, MD(0, Z(29.8))+.5, Z(29.7))], .082)
        F.lathe([(.55, 0), (.55, .16), (.38, .28), (.25, .28), (.25, .02), (0, .02)], h[0], MD(1, Z(7.2)), Z(7.2), 'y', 22, 'grey')
        for f in (11.6, 16.6, 22.4): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .32, .95, xx, MD(1, z)+.18, z, .04, 'grey'); F.beam((xx, MD(1, z)+.3, z), (xx, MD(1, z)+.62, z-.38), .08, .08, 'dark')
        for x, z, k in ((sg*1.42, Z(30.4), 1.2), (sg*3.1, Z(33.0), .7)):
            v = MD(x, z); s = k; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28))], x, v, z, 'y', 32, 'grey')
            for i in range(8): a = 2*pi*i/8; F.beam((x+.41*s*math.cos(a), v+.3*s, z+.41*s*math.sin(a)), (x+.46*s*math.cos(a), v+.9*s, z+.46*s*math.sin(a)), .07, .07, 'grey')
        n = 30; q_ = [(lerp(h[0], w[0], t), lerp(h[1]+.6, w[1]-1.6, t)) for t in [i/n for i in range(n+1)]]; F.add([(x+e, MD(x+e, z)+.016, z) for x, z in q_ for e in (-.72, .72)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'dark'); [F.tube([(x+e, MD(x+e, z)+.016, z) for x, z in q_], .025, 4, 'grey') for e in (-.72, .72)]
        for x, f in ((.7, 32.4), (3.6, 30.6)): F.lathe([(.13, 0), (.1, .78), (0, .8)], sg*x, MD(x, Z(f)), Z(f), 'y', 12, 'grey'); F.handwheel(.28, sg*x, MD(x, Z(f))+.9, Z(f), ax='y', mat='dark', knob=False)
        for i in (0, 1, 2): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(F, x, MD(x, z), z)
        for i in (1, 2): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); g = D(120); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); light_shield(F, ring_of(x, z, 1.45, a0, a0+2*pi-g, 18), MD)
        ready_box(F, sg*5.6*FT, MD(1.7, Z(6.0)), Z(5.6), 1.2, .85, .5, pi); ready_box(F, sg*8.0*FT, MD(2.4, Z(12.0)), Z(11.8), 1.2, .85, .5, 0); paravane(F, sg*6.4, MD(6.4, Z(33.6))+.5, Z(33.4), pi)
        for f, ww, r, hh in ((24.0, 3.8, .4, 1.0), (27.6, 5.4, .36, 1.0), (40.6, 8.2, .5, 1.15), (52.0, 10.0, .45, 1.1), (56.0, 6.6, .4, 1.05), (71.0, 10.6, .5, 1.15)): mushroom(F, sg*ww, MD(ww, Z(f)), Z(f), r, hh)
        hatch(F, sg*5.8, MD(5.8, Z(54.4)), Z(54.6), 1.0, 1.4); hosereel(F, sg*7.6, MD(7.6, Z(49.4)), Z(49.4), sg*pi/2, .44, .7); F.locker(sg*7.4, MD(7.4, Z(43.6)), Z(43.6), 1.5, .95, .7, sg*pi/2, 'grey')
    q = [(27.0*math.cos(t)*FT, Z(40.2-4.9*math.sin(t)**.85)) for t in [pi*i/22 for i in range(23)]]; F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+.95, .06); F.tube([(a, MD(a, b)+.95, b) for a, b in q], .05, 6, 'grey')
    for a, b in q[1:-1:2]: F.push(T(a, MD(a, b), b-.05)); F.side([(0, 0), (0, .88), (-.12, .88), (-.8, .06), (-.8, 0)], .05, 0, mat='grey'); F.pop()
    e = O([(9.0, 5.8), (8.6, 3.0), (7.0, 1.0), (4.6, -.2)]); light_shield(F, e+[(0, Z(-.5))]+[(-a, b) for a, b in e[::-1]], MD, 1.2)
    for x, f, w, l in ((0, 4.6, .9, 1.0), (0, 9.6, .95, 1.2), (3.0, 20.0, .95, 1.2), (0, 26.4, .95, 1.2), (-2.6, 34.6, 1.0, 1.4)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    F.beam((-ME(Z(10.2))+.3, MD(5, Z(10.2))+.01, Z(10.2)), (0, MD(0, Z(10.2))+.012, Z(10.2)), .16, .03, 'grey'); F.beam((0, MD(0, Z(10.2))+.012, Z(10.2)), (ME(Z(10.2))-.3, MD(5, Z(10.2))+.01, Z(10.2)), .16, .03, 'grey')
    K_.lines(F, 57.0, .2, 1.8); K_.lines(F, 64.0, 62.0, 1.6); K_.gear(F, (8.6, 19.0, 32.4, 47.0), (12.6, 24.8, 41.0), (), nets=(28.6, 50.8), rafts=(44.6, 53.6))
    a, b = Z(-1.6), MD(0, Z(-1.5)); F.tube([(0, b, a), (0, b+6.0, a+.25)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+6.0, a+.25, 'y', 10, 'grey'); [F.rod((s_*.95, b, a-1.6), (0, b+2.6, a+.1), .04, 6, 'grey') for s_ in (1, -1)]
    K_.barbette(F, TT[0][0], TT[0][1], 5.67); K_.barbette(F, TT[1][0], TT[1][1], 5.67)
    for sg in (1, -1): F.push(T(0, 0, Z(TT[1][0])) @ RY(sg*1.8)); F.rungs(0, MD(0, Z(62))+.3, TT[1][1]-.3, 5.68, 'z+', .42, .33, .11); F.pop()


# ---- her superstructure, deck by deck -------------------------------------------------------------------------------------
H0 = [(8.6, 129.4), (38.6, 115.9), (39.0, 109.6), (34.4, 109.4), (34.4, 104.4), (39.0, 104.2), (38.6, 96.2), (34.2, 96.0), (34.2, 91.2), (37.6, 91.0), (35.0, 71.6), (19.6, 65.6), (18.8, 65.4)]
D1 = [(9.0, 129.8), (39.4, 116.1), (39.8, 109.2), (36.4, 108.6), (35.2, 107.2), (35.2, 106.6), (36.4, 105.2), (39.8, 104.6), (39.4, 96.0), (36.2, 95.2), (35.0, 94.0), (35.0, 93.2), (36.2, 92.0), (38.4, 91.4), (35.8, 71.4), (20.0, 65.2)]
F1 = [(16.2, 97.4), (16.2, 77.4), (12.8, 75.2)]                                      # her bridge block's port side, aft to forward; the drum before it rounds it off
DR = [(9.6, 75.4)]+nose(9.6, 74.6, 71.2)                                            # the armoured drum at the front of it
D2 = [(9.0, 98.6), (26.4, 98.4), (26.4, 94.2), (16.9, 93.8), (16.9, 82.6), (20.4, 81.6), (20.4, 77.4), (13.4, 74.6)]


def main_house(out):
    A = P('Deckhouse_Main'); out.append(A); q = K_.block(A, H0, S1-.03); deck_plate(A, M(D1), S1, .11); q = O(H0); v = y(54.6); d = lambda f: MD(11, Z(f))+.2
    dress(A, q, v, door=((0, .3), (0, .75), (1, .5), (5, .3), (5, .7), (9, .16), (9, .5), (9, .84), (10, .55)), sill=d(100), every=2.9, r=.17); [A.door(s*1.3, MD(1, Z(65.4))+.2, Z(65.4), 'z+', .74, 1.6) for s in (1, -1)]; A.door(0, MD(0, Z(129.4))+.2, Z(129.4), 'z-', .74, 1.6)
    A.tube([(x, S1-.115, z) for x, z in M(D1)], .035, 5, 'grey', closed=True)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for w, f, _ in LOW: ring_(A, sg*w*FT, MD(w*FT, Z(f)), Z(f)); A.lathe([(2.75, -.12), (2.75, .05), (0, .05)], sg*w*FT, MD(w*FT, Z(f)), Z(f), 'y', 48, 'grey')
        for w, f, _ in UPP: ring_(A, sg*w*FT, S1, Z(f))
        for f0, f1, w in ((99.4, 97.0, 41.0), (78.6, 76.2, 38.4), (121.8, 119.6, 34.6)): A.stairs((sg*w*FT, MD(12, Z(f0)), Z(f0)), (sg*w*FT, S1, Z(f1)), .74); A.prism(S([(w-6, f1+.1), (w+1.3, f1+.1), (w+1.3, f1-.9), (w-6, f1-.9)], sg), S1-.11, S1-.012, 'grey')
        for f in (113.6, 111.0, 100.6, 98.4, 88.4, 86.0, 83.6, 81.0): bracket(A, (sg*(38.4 if f > 95 else 36.4)*FT, Z(f)), (sg*(39.4 if f > 95 else 37.4)*FT, Z(f)), S1-.11, .5, .06)
        raft_rack(A, sg*37.6*FT, MD(11.2, Z(85.4)), Z(85.4), sg*pi/2, 1.2, 1.4, 2.4); raft_rack(A, sg*39.0*FT, MD(11.7, Z(112.6)), Z(112.4), sg*pi/2, 1.2, 1.4, 2.4)
        for f, w, l in ((88.6, 38.4, 1.6), (114.8, 40.2, 1.5)): z = Z(f); A.locker(sg*w*FT, MD(w*FT, z), z, l, 1.0, .6, sg*pi/2, 'grey')
        for f, w in ((103.0, 40.4), (81.4, 37.6)): hosereel(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), sg*pi/2, .44, .7)
        for f, w, r, hh in ((117.8, 40.0, .45, 1.1), (126.4, 27.0, .5, 1.15), (73.6, 42.0, .5, 1.15), (76.0, 45.0, .4, 1.0)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        for f, w, r, hh in ((82.2, 24.6, .42, .95), (84.0, 20.8, .36, .9), (71.6, 25.6, .42, 1.0), (118.0, 24.0, .45, 1.0), (93.6, 27.8, .4, .95), (107.2, 27.4, .4, .95)): mushroom(A, sg*w*FT, S1, Z(f), r, hh)
        hatch(A, sg*22.6*FT, S1, Z(69.6), 1.0, 1.4); hatch(A, sg*20.6*FT, S1, Z(121.0), 1.0, 1.4)
        for f, w, l in ((90.4, 33.6, 1.5), (97.0, 33.8, 1.4), (110.0, 33.6, 1.5)): A.locker(sg*w*FT, S1, Z(f), l, .95, .55, sg*pi/2, 'grey')
        # the light guns on it, forward and abreast her bridge
        for i in (5, 6, 7): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(A, x, S1, z)
        s = O([(26.0, 74.2), (32.2, 74.0), (34.2, 73.0), (32.6, 71.0), (26.2, 70.2), (25.0, 71.0)]); light_shield(A, side(s, sg), S1, 1.2); ready_box(A, sg*26.6*FT, S1, Z(72.4), 1.2, .85, .5, sg*pi/2)
        s = O([(32.0, 84.0), (36.6, 84.0), (38.6, 83.4), (38.4, 79.6), (36.4, 78.8), (32.0, 78.8)]); p_ = side([(35.8*FT, Z(84.0))]+s[1:5]+[(35.0*FT, Z(78.8))], sg); deck_plate(A, p_, S1+.012, .11); light_shield(A, side(s, sg), S1, 1.2); [bracket(A, (sg*36.2*FT, Z(f)), (sg*38.3*FT, Z(f)), S1-.1, .8, .06) for f in (83.2, 81.4, 79.8)]; ready_box(A, sg*32.6*FT, S1, Z(81.4), 1.2, .85, .5, sg*pi/2)
    holes = [(sg*w*FT, Z(f), r*FT) for sg in (1, -1) for w, f, r in [(u[0], u[1], 9.4) for u in UPP]+[(41, 97.0, 3), (38.4, 76.2, 3.2), (34.6, 119.6, 3.2), (36.6, 81.4, 10.4), (30.6, 72.4, 8.4), (25.6, 77.6, 9.0)]]+[(0, Z(65.2), 5.6)]
    rails(A, [(x*.99, z) for x, z in M(D1)], S1, holes=holes, every=1.8)


def bridge(out):
    """Her bridge block from her superstructure deck to her navigating bridge: plain high walls, two rows of scuttles, floats slung on it, the armoured drum rounding its front."""
    B = P('Bridge'); out.append(B); o = mirror(O(F1+DR)); B.prism(o, S1-.02, S3-.02, 'grey', top=False, bottom=False); [B.tube([(x*1.002, v, z) for x, z in o], .035, 5, 'grey', closed=True) for v in (S1+.05, S2, S3-.04)]; q = O(F1)
    dress(B, q, S1+1.42, door=((0, .1), (0, .46), (0, .82), (1, .5)), sill=S1+.15, every=2.4, r=.17); dress(B, q, S2+1.42, door=((0, .2), (0, .62), (0, .9)), sill=S2+.15, every=2.0, r=.17)
    [deck_plate(B, S([(15.9, 98.4), (26.4, 98.4), (26.4, 94.2), (16.9, 93.8), (16.9, 82.6), (20.4, 81.6), (20.4, 77.4), (13.4, 74.6), (11.6, 75.6), (15.9, 77.6)], sg), S2, .1) for sg in (1, -1)]
    # shuttered ports in the drum's face
    dr = O(DR)
    for v in (y(77.4), y(70.4)):
        for a in (.36, 1.05):
            for sg in (1, -1):
                x, z = sg*9.6*FT*math.sin(a), Z(74.6)+(Z(71.2)-Z(74.6))*math.cos(a); n = math.atan2(math.sin(a)/9.6/FT, math.cos(a)/(Z(71.2)-Z(74.6))); B.push(T(x, v, z) @ RY(sg*abs(n))); B.box(.56, .5, .08, 0, 0, .02, .02, 'grey'); B.cube(.36, .3, .03, 0, 0, .065, 'dark'); B.cube(.62, .05, .16, 0, .3, .08, 'grey'); B.pop()
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        lines_on(B, S([(16.8, 90.6), (16.7, 82.7), (20.2, 81.5), (20.2, 77.6), (13.4, 74.8)], sg), S2, every=1.5)
        for f in (97.6, 95.0): bracket(B, (sg*16.2*FT, Z(f)), (sg*25.8*FT, Z(f)), S2-.1, 1.7, .06)
        for f in (81.0, 79.4, 77.8): bracket(B, (sg*16.2*FT, Z(f)), (sg*20.2*FT, Z(f)), S2-.1, .9, .05)
        s = O([(16.4, 93.8), (24.4, 94.0), (26.2, 94.8), (26.2, 97.8), (24.6, 98.4), (16.4, 98.4)]); light_shield(B, side(s[1:5], sg), S2, 1.2); B.locker(sg*22.6*FT, S2, Z(96.4), 1.5, .95, .6, sg*pi/2, 'grey'); lookout(B, sg*25.0*FT, S2, Z(96.4), sg*pi/2); ready_box(B, sg*18.2*FT, S2, Z(96.2), 1.2, .85, .5, sg*pi/2)
        for f, v, w in ((89.0, S2-1.25, 1.35), (91.2, S2+1.25, 1.7), (88.4, S2+1.25, 1.7), (80.6, S2+1.35, 1.5)):                              # her floats, slung flat on her bridge's side as the photographs have them
            x = sg*(16.2*FT+.3); B.push(T(x, v, Z(f)) @ RZ(-sg*pi/2)); raft_flat(B, 0, 0, 0, w, 2.7, .19); B.pop(); [B.beam((sg*16.1*FT, v-w/2-.04, Z(f)+e), (sg*(16.2*FT+.55), v-w/2-.04, Z(f)+e), .06, .09, 'grey') for e in (-.9, .9)]
        B.stairs((sg*18.8*FT, S1, Z(92.8)), (sg*18.8*FT, S2, Z(95.2)), .62); B.rungs(sg*16.2*FT, S2+.3, S3+.1, Z(84.4), X, .42, .33, .11)
        for f, w in ((88.0, 18.6),): B.locker(sg*w*FT, S1, Z(f)-1.2, 1.4, .95, .55, sg*pi/2, 'grey')
        signal12(B, sg*19.2*FT, S2, Z(80.4), sg*pi/2, 1.25); hosereel(B, sg*18.0*FT, S1, Z(81.0), sg*pi/2, .4, .6)


N3 = [(16.6, 97.6), (16.6, 77.2), (13.0, 74.8)]
W3 = [(16.2, 94.8), (20.6, 94.8), (20.6, 83.2), (19.4, 82.2), (16.2, 81.8)]          # the long boxed galleries either side of her tower's foot


def big_ports(B, F_, v, step=.94, r=.2):
    """The row of big round ports that lights her pilothouse, each with its brow."""
    for (ax, az), (bx, bz) in zip(F_, F_[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/step)); w = math.atan2(bz-az, -(bx-ax))
        for i in range(n): t = (i+.5)/n; B.push(T(lerp(ax, bx, t), v, lerp(az, bz, t)) @ RY(w)); B.port(0, 0, 0, 'z+', r); B.tube([(r*1.5*math.cos(a), r*1.5*math.sin(a), .035) for a in [pi*k/8 for k in range(9)]], .022, 4, 'grey'); B.pop()


def nav_bridge(out):
    """Her navigating bridge: the row of square windows right round under the deck above, the boxed galleries abreast her tower."""
    B = P('Navigating_Bridge'); out.append(B); k = O(DR); f3 = O(F1)+k; B.prism(mirror(f3), S3-.03, S4-.1, 'grey', top=False, bottom=False); B.tube([(x*1.002, S3+.04, z) for x, z in mirror(f3)], .035, 5, 'grey', closed=True)
    deck_plate(B, [(x*.995, z) for x, z in mirror(f3)], S3, .06)                                       # her pilothouse's own floor
    b = O([(16.2, 96.6), (16.2, 77.4), (12.8, 75.2), (9.9, 75.4)]); [big_ports(B, [(sg*x, z) for x, z in (b if sg > 0 else b[::-1])], S3+1.62) for sg in (1, -1)]
    [B.door(s*2.4, S3+.15, Z(97.4), 'z-', .7, 1.6) for s in (1, -1)]
    for sg in (1, -1):
        g = S(W3, sg); deck_plate(B, g, S3, .11); shield(B, S([(20.6, 94.8), (20.6, 83.2), (19.4, 82.2), (16.3, 81.8)], sg), S3-.11, S3+1.4, every=1.3); shield(B, S([(16.3, 94.8), (20.6, 94.8)], sg), S3-.11, S3+1.4, every=1.3)
        [bracket(B, (sg*16.2*FT, Z(f)), (sg*20.4*FT, Z(f)), S3-.11, 1.1, .06) for f in (94.2, 91.8, 89.4, 87.0, 84.6)]; flagbag(B, sg*17.8*FT, S3, Z(93.6), 1.7); signal12(B, sg*19.4*FT, S3, Z(84.6), sg*pi/2, 1.25); lookout(B, sg*18.8*FT, S3, Z(87.0), sg*pi/2); pelorus(B, sg*19.0*FT, S3, Z(90.0))


D4 = [(16.6, 97.8), (20.8, 95.0), (20.8, 82.6), (17.0, 81.6), (17.0, 77.2), (13.4, 74.9), (10.2, 75.0)]
CT = [(8.6, 90.0), (8.6, 80.4)]+nose(8.6, 79.6, 76.6)                               # the round-fronted house over her pilothouse


def open_bridge(out):
    """The deck over her windows, the round-fronted armoured house on it with its rows of scuttles, and her open bridge over that, the forward heavy anti-aircraft director in the middle of it."""
    B = P('Open_Bridge'); out.append(B); o = O(D4)+O(nose(10.2, 74.6, 70.6)); deck_plate(B, mirror(o), S4, .12); B.prism(mirror(O(DR)), S4-.01, S4+.16, 'grey', bottom=False); s = o[2:]
    for sg in (1, -1): shield(B, S([(20.8, 95.0), (20.8, 82.6), (17.0, 81.6)], sg), S4-.12, S4+1.56, every=1.3); lines_on(B, S([(16.8, 81.4), (16.8, 77.4), (13.2, 75.1), (10.2, 75.0)], sg), S4, every=1.3); shield(B, S([(16.4, 97.7), (20.8, 95.0)], sg), S4-.12, S4+1.56, every=1.3)
    lines_on(B, [(x*.98, z) for x, z in O(nose(10.2, 74.6, 70.6))]+[(-x*.98, z) for x, z in reversed(O(nose(10.2, 74.6, 70.6))[:-1])], S4, every=1.2); lines_on(B, M([(16.3, 97.7), (0.1, 97.7)])[:2], S4, every=1.4); lines_on(B, [(-x, z) for x, z in O([(16.3, 97.7), (.1, 97.7)])], S4, every=1.4)
    h = O(CT); B.prism(mirror(h), S4-.02, S5-.1, 'grey', top=False, bottom=False); [B.tube([(x*1.003, v, z) for x, z in mirror(h)], .035, 5, 'grey', closed=True) for v in (S4+.05, S4+1.32, S5-.14)]
    a, b = h[0], h[1]; [B.door(s_*1.3, S4+.15, Z(90.0), 'z-', .7, 1.55) for s_ in (1, -1)]
    for sg in (1, -1):                                                          # the round-fronted bays either side of it, carried up flush with her open bridge's screen
        by = [(8.4, 88.4), (12.9, 88.4), (12.9, 83.0)]+[(8.4+4.5*math.cos(t), 83.0-2.5*math.sin(t)) for t in [pi*k/16 for k in range(1, 9)]]; g = S(by, sg); B.prism(g, S4-.02, S5-.1, 'grey', top=False, bottom=False); e = g[1:] if sg > 0 else g[:-1]; X = 'x+' if sg > 0 else 'x-'
        for v, r in ((S4+.62, .05), (S5-.16, .035)): B.tube([(x, v, z) for x, z in e], r, 5, 'grey')
        c = O(by[1:3]); [B.port(sg*12.9*FT, S4+1.95, Z(f), X, .19) for f in (87.6, 86.2, 83.4)]; B.door(sg*12.9*FT, S4+.15, Z(84.8), X, .7, 1.6)
        for a in (.2, .62, 1.05, 1.42):
            for v, on in ((S4+1.95, 1), (S4+1.2, 0)):
                B.push(T(sg*(8.4+4.5*math.cos(a))*FT, v, Z(83.0)+2.5*1.2192*math.sin(a)) @ RY(sg*math.atan2(math.cos(a)/(4.5*FT), math.sin(a)/(2.5*1.2192)))); B.port(0, 0, 0, 'z+', .19) if on else B.lathe([(.2, -.01), (.2, .03), (.17, .05), (0, .05)], 0, 0, 0, 'z', 18, 'grey'); B.pop()
    for v in (S4+.85, S4+1.95):
        for i in range(-2, 3): a = i*.34; x, z = 8.6*FT*math.sin(a), Z(79.6)+3.0*1.2192*math.cos(a); B.push(T(x, v, z) @ RY(math.atan2(math.sin(a)/(8.6*FT), math.cos(a)/(3.0*1.2192)))); B.port(0, 0, -.01, 'z+', .17); B.pop()
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; oerlikon_seat(B, sg*OE[14][0]*FT, S4, Z(OE[14][1])); ready_box(B, sg*10.8*FT, S4, Z(80.6), 1.1, .85, .5, sg*pi/2)
        lookout(B, sg*18.8*FT, S4, Z(84.0), sg*pi/2); lookout(B, sg*18.8*FT, S4, Z(85.6), sg*pi/2); flagbag(B, sg*17.6*FT, S4, Z(93.4), 1.8); [bracket(B, (sg*16.2*FT, Z(f)), (sg*20.6*FT, Z(f)), S4-.12, 1.1, .06) for f in (94.0, 91.6, 89.2, 86.8, 84.4)]; B.rungs(sg*8.6*FT, S4+.3, S5+.1, Z(88.2), X, .42, .33, .11)
    # her open bridge
    w = [(7.0, 91.6), (13.6, 90.8), (13.6, 82.0), (12.4, 80.4), (10.6, 78.6), (7.6, 76.6), (3.6, 75.6)]; q = O(w); deck_plate(B, mirror(q), S5, .12); s = q[1:]; full = s+[(-x, z) for x, z in reversed(s)]; shield(B, full, S5-.12, S5+1.2, every=1.2)
    fl = q[3:]; fl = fl+[(-x, z) for x, z in reversed(fl)]
    for (ax, az), (bx, bz) in zip(fl, fl[1:]):                                       # the wind's deflector on her screen
        l = math.dist((ax, az), (bx, bz)); nx, nz = (bz-az)/l, -(bx-ax)/l; V_ = [(ax, S5+1.02, az), (bx, S5+1.02, bz), (bx+nx*.42, S5+1.44, bz+nz*.42), (ax+nx*.42, S5+1.44, az+nz*.42)]; B.add(V_+[(a-nx*.03, b+.03, c-nz*.03) for a, b, c in V_], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7)], 'grey'); n = max(1, round(l/.8)); [B.beam((lerp(ax, bx, (i+.5)/n)+nx*.02, S5+.92, lerp(az, bz, (i+.5)/n)+nz*.02), (lerp(ax, bx, (i+.5)/n)+nx*.39, S5+1.39, lerp(az, bz, (i+.5)/n)+nz*.39), .03, .07, 'grey') for i in range(n)]; B.tube([V_[3], V_[2]], .022, 5, 'grey')
    for sg in (1, -1):
        [bracket(B, (sg*8.6*FT, Z(f)), (sg*13.2*FT, Z(f)), S5-.12, 1.1, .06) for f in (90.2, 89.0)]; x, z = sg*10.4*FT, Z(87.6); B.lathe([(.62, 0), (.56, .1), (.5, 1.0), (.95, 1.3)], x, S5, z, 'y', 26, 'grey'); tub(B, x, S5+1.3, z, 1.05, 1.0, n=24, floor=.1); mk51(B, x, S5+1.38, z, sg*1.2); lookout(B, sg*11.8*FT, S5, Z(82.6), sg*1.3); lookout(B, sg*11.8*FT, S5, Z(84.4), sg*pi/2); lookout(B, sg*9.2*FT, S5, Z(79.0), sg*.8); pelorus(B, sg*4.4*FT, S5, Z(77.0))
    DF = y(102.7)-1.2; zd = Z(80.6); tube_house(B, zd, S5, DF, 4.9*FT, rings=(S5+1.5,), door=2.6, rungs=-2.3, ports_=((1.2, S5+2.2), (-1.2, S5+2.2))); mk37(B, 0, DF, zd); mk22(B, -1.85, DF+3.95, zd-.1); B.beam((-.95, DF+3.97, zd-.35), (-1.85, DF+3.97, zd-.3), .09, .09, 'grey')


# ---- her tower -----------------------------------------------------------------------------------------------------------------
ZT = Z(87.4); RT = table([(88.9, 9.3), (107.4, 7.9), (122.2, 6.8), (139.5, 5.7)])


def tower_(out):
    """Her fire-control tower: a round tapering trunk, a quad boxed out on either side at its foot, two galleries, the heavy guns' director on its top."""
    B = P('Tower'); out.append(B); n = 48; ring = lambda h, o=0.0: [((RT(h)*FT+o)*math.cos(2*pi*i/n), y(h), ZT+(RT(h)*FT+o)*math.sin(2*pi*i/n)) for i in range(n)]
    B.loft([ring(h) for h in (80.4, 88.9, 95, 101, 107.4, 115, 122.2, 130, 137.0)], 'grey', caps=False); [B.tube(ring(h, .006), .03, 5, 'grey', closed=True) for h in (95, 101, 113, 117.6, 130)]; q = lambda h, a, o=0.0: (RT(h)*FT+o, a)
    for h, aa in ((92.6, (.5, -.5, 1.2, -1.2, 2.0, -2.0)), (99.0, (.3, -.3, .9, -.9, 1.5, -1.5)), (111.6, (.35, -.35, 1.0, -1.0)), (118.2, (.35, -.35, 1.0, -1.0, 1.7, -1.7))):
        for a in aa: B.push(T(0, y(h), ZT) @ RY(a)); B.port(0, 0, RT(h)*FT-.01, 'z+', .16); B.pop()
    for h, a in ((89.0, pi*.94), (107.6, pi*.9), (122.4, pi*.85)): B.push(T(0, y(h)+.16, ZT) @ RY(a)); B.door(0, 0, RT(h+3)*FT-.005, 'z+', .64, 1.5); B.pop()
    for sg in (1, -1):
        for k in range(int((122-90)*FT/.36)): h = 90+k*.36/FT; r = RT(h)*FT; B.push(T(0, y(h), ZT) @ RY(sg*2.2)); B.tube([(-.2, 0, r-.02), (-.2, 0, r+.13), (.2, 0, r+.13), (.2, 0, r-.02)], .015, 4, 'rail'); B.pop()
        # the quad abreast its foot: the magazine boxed out under it, its tub
        w, f, v, _ = QD[0]; x, z = sg*w*FT, Z(f); R = QR*FT; bx = S([(6.0, 91.0), (19.4, 91.0), (19.4, 86.8), (6.0, 86.8)], sg); B.prism(bx, S4+.01, v-.1, 'grey', top=False, bottom=False)
        tb = side([(4.0*FT, z-R), (14.6*FT, z-R)]+[(w*FT+R*math.sin(t), z-R*math.cos(t)) for t in [pi*(i+2)/22 for i in range(0, 19)]]+[(14.6*FT, z+R), (4.0*FT, z+R)], sg); deck_plate(B, tb, v, .12); shield(B, tb[1:-1], v-.12, v+1.5, every=1.35); seat4(B, x, v, z); lockers(B, x, v, z, R, 8, .5 if sg > 0 else -.5, 2.7 if sg > 0 else -2.7, .7, .62); [bracket(B, (sg*19.3*FT, z+e), (sg*(w*FT+math.sqrt(R*R-e*e)-.1), z+e), v-.12, .9, .06) for e in (-1.4, 0, 1.4)]
    # the lower gallery, and the air defence gallery under the director, each on its cone of plating
    for v, h, r0, ro, sh in ((U1, 107.4, RT(104)*FT, 3.75, 1.2), (U2, 122.2, RT(119)*FT, 4.05, 1.36)):
        B.lathe([(r0, -1.05), (ro-.15, -.16), (ro, -.12), (ro, 0), (0, 0)], 0, v, ZT, 'y', n, 'grey'); B.lathe([(ro-.03, .004), (0, .004)], 0, v, ZT, 'y', n, 'deck'); shield(B, ring_of(0, ZT, ro, n=40), v-.12, v+sh, closed=True, every=1.2)
        for a in (.45, -.45, 1.2, -1.2, 2.0, -2.0): lookout(B, (ro-.55)*math.sin(a), v, ZT+(ro-.55)*math.cos(a), a) if v == U2 or abs(a) > 1 else None
    for sg in (1, -1): signal12(B, sg*3.2, U1, ZT-.9, sg*pi/2, 1.25); B.box(.8, .05, .6, sg*(RT(114)*FT+.32), y(114), ZT, .01, 'grey'); B.lathe([(.08, 0), (.08, .2), (.15, .3), (.15, .95), (.1, 1.05), (0, 1.08)], sg*(RT(114)*FT+.36), y(114)+.03, ZT, 'y', 16, 'brass')
    # the after end of the upper gallery run out to her foremast's foot
    e = [(1.9, ZT-3.2), (1.7, ZT-5.4), (-1.7, ZT-5.4), (-1.9, ZT-3.2)]; deck_plate(B, e[::-1], U2-.013, .11); lines_on(B, [e[0], e[1], e[2], e[3]], U2, every=1.2); [B.rod((s*1.4, U2-.12, ZT-5.1), (s*1.0, y(113.4), ZT-RT(113.4)*FT*.86), .09, 8, 'grey') for s in (1, -1)]
    vd = y(142.6)-.84; tower(B, [(y(136.9), RT(136.9)*FT, ZT), (y(137.6), 1.56, ZT), (vd-.05, 1.5, ZT)]); mk38(B, 0, vd, ZT)
    # the short-range search sets' troughs out on the upper gallery's rail
    for s in (1, -1): B.beam((s*3.95, U2+1.1, ZT+.7), (s*5.3, U2+1.35, ZT+.9), .1, .12, 'grey'); B.box(.5, .7, .12, s*5.4, U2+1.6, ZT+.95, .03, 'grey'); [B.rod((s*5.4-.3, U2+1.35+.25*k, ZT+1.05), (s*5.4+.3, U2+1.35+.25*k, ZT+1.05), .015, 4, 'rail') for k in range(3)]


# ---- her funnels, the platform of her lamps and side directors, her masts ----------------------------------------------------------------------------
F1_, F2_ = 102.2, 112.0


def funnel(p, f, y0, ho):
    """One of her funnels: a tall oval pipe, the ring platform near its top, the hood over its mouth cut down to its after side."""
    zc = Z(f); hw, hl = 6.6*FT, 8.3*FT; n = 44; O_ = oval(hw, hl, n, .3); yp = y(ho); R = lambda k, v, e=0.0: [(x*k, v+e*(q/hl), zc+q*k) for x, q in O_]
    p.loft([R(1, y0-.3), R(1, lerp(y0, yp, .33)), R(1, lerp(y0, yp, .66)), R(1, yp), R(1.02, yp+.3)], 'grey', caps=False); [p.tube(R(1.004, v), .026, 5, 'grey', closed=True) for v in (lerp(y0, yp, .2), lerp(y0, yp, .4), lerp(y0, yp, .6), lerp(y0, yp, .8))]
    top = lambda q: yp+.3+lerp(.55, 2.05, (q/hl+1)/2)                                  # the hood's lip, high forward
    c0 = R(1.02, yp+.3); lip = [(x*1.02, top(q), zc+q*1.02) for x, q in O_]; ro = [(x*1.09, top(q), zc+q*1.09) for x, q in O_]; up = [(a, b+.12, c) for a, b, c in ro]; inn = [(x*.97, top(q)+.12, zc+q*.97) for x, q in O_]; dn = [(x*.95, yp+.2, zc+q*.95) for x, q in O_]
    p.loft([c0, lip, ro, up, inn, dn], 'grey', caps=False); p.add(dn, [tuple(range(n))[::-1]], 'black')
    for t in (-.6, -.2, .2, .6): x = hw*math.sqrt(1-t*t)*.96; p.beam((-x, top(hl*t)-.02, zc+hl*t), (x, top(hl*t)-.02, zc+hl*t), .05, .16, 'dark')
    p.beam((0, top(-hl*.95)-.02, zc-hl*.95), (0, top(hl*.95)-.02, zc+hl*.95), .05, .16, 'dark')
    # the ring platform, its rail, its brackets
    g = [(x*(hw+1.05)/hw, zc+q*(hl+1.05)/hl) for x, q in O_]; deck_plate(p, g[::-1], yp-.2, .08, 'dark'); lines_on(p, [(a*.98, zc+(b-zc)*.98) for a, b in g+[g[0]]], yp-.2, h=1.0, every=1.3)
    for i in range(0, n, 4): x, q = O_[i]; p.rod((x, yp-1.2, zc+q), (g[i][0]*.96, yp-.28, zc+(g[i][1]-zc)*.96), .04, 5, 'grey')
    for t, rr_, tp in ((pi-.4, .14, 1.4), (pi+.05, .1, .7), (pi+.45, .15, 1.6)):
        i = min(range(n), key=lambda j: abs(math.remainder(math.atan2(O_[j][0]/hw, O_[j][1]/hl)-t, 2*pi))); x, q = O_[i]; k = 1+(rr_+.05)/math.hypot(x, q); p.tube([(x*k, y0+.2, zc+q*k), (x*k, yp+tp*.6, zc+q*k), (x*k, yp+tp, zc+q*k-.16)], rr_, 9, 'grey'); [p.cube(rr_*2+.1, .06, rr_*2+.12, x*k, lerp(y0, yp, e), zc+q*k+.02, 'grey') for e in (.15, .4, .65, .88)]
    p.rungs(0, y0+.4, yp-.1, zc+hl, 'z+', .42, .34, .13)
    for s in (1, -1): p.box(.9, .06, .6, s*.75, y(100), zc+hl*.95+.2, .015, 'grey'); p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], s*.75, y(100)+.03, zc+hl*.95+.25, 'y', 14, 'brass')
    [whip9(p, s*(hw+.95), yp-.15, zc+e, 6.4) for s, e in ((1, .5), (-1, .5))]


def funnels(out):
    A = P('Funnel_Forward'); out.append(A); B = P('Funnel_After'); out.append(B)
    # her uptakes' casing up through her superstructure deck, the second level's house round it
    q = O([(9.6, 117.0), (9.6, 97.5)]); house(A, mirror(q), S1, S2-.03, lip=.03); dress(A, q, S1+1.4, door=((0, .08), (0, .3), (0, .56), (0, .9)), sill=S1+.15, every=2.3, r=.17); deck_plate(A, M([(10.2, 117.4), (12.6, 116.6), (12.6, 97.6), (10.0, 97.45)]), S2, .1)
    for sg in (1, -1): lines_on(A, S([(12.4, 116.5), (12.4, 109.6)], sg), S2, every=1.5); intake(A, (9.62*FT, Z(114.6)), (9.62*FT, Z(110.6)), S1+1.9, S2-.2, 5, 1, (sg,)); intake(A, (9.62*FT, Z(104.6)), (9.62*FT, Z(100.4)), S1+1.9, S2-.2, 5, 1, (sg,))
    for p, f, h0, ho in ((A, F1_, S2, 109.4), (B, F2_, S2, 109.0)):
        zc = Z(f); o = [(x*1.22, zc+q_*1.16) for x, q_ in oval(6.6*FT, 8.3*FT, 40, .3)]; v = LP-.1 if f < 105 else y(72.4); p.prism(o, h0-.02, v, 'grey', bottom=False, top=False); p.prism(o, v-.001, v, 'grey', bottom=False); [p.tube([(x*1.003, w, zc+(z-zc)*1.003) for x, z in o], .035, 5, 'grey', closed=True) for w in (h0+.05, v)]; funnel(p, f, v, ho)
        for sg in (1, -1): intake(p, (6.6*FT*1.225, zc-1.7), (6.6*FT*1.225, zc+1.7), h0+.7, v-.35, 4, 1, (sg,))


def lamps_deck(out):
    """The platform round her forward funnel: her side directors on their coned tubes, two big lamps and a quad a side."""
    A = P('Director_Platform'); out.append(A); zc = Z(F1_); n = 9
    half = [(7.6*FT, Z(109.0)), (14.0*FT, Z(109.2))]+[((16.6+9.2*math.sin(t))*FT, Z(106.4+2.3*math.cos(t))) for t in [pi*i/12 for i in range(1, 8)]]+[(22.2*FT, Z(103.9)), (24.4*FT, Z(103.6)), (25.4*FT, Z(102.6)), (24.4*FT, Z(101.6)), (22.4*FT, Z(101.0)), (22.4*FT, Z(98.8)), (24.4*FT, Z(98.2)), (25.4*FT, Z(97.2)), (24.2*FT, Z(96.2)), (21.6*FT, Z(95.7)), (16.8*FT, Z(95.7)), (16.8*FT, Z(97.6)), (7.6*FT, Z(97.7))]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; g = side(half, sg); deck_plate(A, g, LP, .12)
        s = side(half[2:9], sg); shield(A, s, LP-.12, LP+1.5, every=1.35); w, f, v, _ = QD[1]; x, z = sg*w*FT, Z(f); seat4(A, x, LP, z); lockers(A, x, LP, z, QR*FT, 7, (.7 if sg > 0 else -.7), (2.9 if sg > 0 else -2.9), .7, .62)
        s = side(half[9:22], sg); light_shield(A, s, LP, 1.1)
        x, z = sg*14.9*FT, Z(100.6); b = LP; DF = y(97.6)-1.2; A.lathe([(2.35, 0), (2.3, .1), (1.62, 2.4), (1.5, 2.6)], x, b, z, 'y', 44, 'grey'); tube_house(A, z, b+.5, DF, 1.48, rings=(b+3.6,), door=None, rungs=sg*2.4, ports_=((sg*pi/2, b+4.0),), x=x); mk37(A, x, DF, z); mk22(A, x+sg*1.85, DF+3.95, z-.1); A.beam((x+sg*.95, DF+3.97, z-.35), (x+sg*1.85, DF+3.97, z-.3), .09, .09, 'grey'); A.push(T(x, b+.16, z) @ RY(sg*1.9)); A.door(0, 0, 2.02, 'z+', .62, 1.4); A.pop()
        for f in (102.6, 97.2): LAMPS.append((sg*22.6*FT, LP+.02, Z(f), sg))
        # what holds it up: the trunk to her handling room, struts off her superstructure deck
        for w, f in ((23.6, 102.4), (23.6, 97.4), (21.4, 106.4), (13.6, 97.2), (12.0, 108.6)): pillar(A, sg*w*FT, S1 if w > 12.4 else S2, LP-.12, Z(f), .11)
        A.lathe([(1.3, S1-LP), (1.3, -1.5), (2.6, -.13)], sg*16.6*FT, LP, Z(106.4), 'y', 32, 'grey'); A.push(T(sg*16.6*FT, S1+.15, Z(106.4)) @ RY(sg*pi*.7)); A.door(0, 0, 1.29, 'z+', .64, 1.55); A.pop()
        [A.rod((sg*23.6*FT, LP-2.2, Z(f)), (sg*17.0*FT, LP-.2, Z(f)), .06, 6, 'grey') for f in (102.4, 97.4)]; A.rungs(sg*13.6*FT, S1+.4, LP+.1, Z(97.2)-.1, 'z-', .42, .33, .06)
        lines_on(A, side([half[0], half[1]], sg), LP, every=1.3); lines_on(A, side(half[-3:], sg), LP, every=1.3)


ZF, ZA = ZT-4.9, Z(116.4); YF, YA = y(147.6), y(148.6)


def masts(out):
    M_ = P('Foremast'); out.append(M_); pole(M_, (0, U2, ZF), (0, YF, ZF), table([(U2, .27), (YF, .2)])); M_.lathe([(.5, 0), (.5, .06), (.34, .1), (.34, .2), (0, .2)], 0, U2, ZF, 'y', 22, 'grey')
    for q in (-1, 1): M_.tube([(q*1.5, U2+.05, ZF+1.2), (q*.16, y(136), ZF)], .085, 9, 'grey')
    # the crosstrees: the big search dish out on their fore end, the pole mast on their after end
    o = [(.55, ZF-1.9), (1.1, ZF-1.2), (1.1, ZF+1.6), (.8, ZF+3.0), (-.8, ZF+3.0), (-1.1, ZF+1.6), (-1.1, ZF-1.2), (-.55, ZF-1.9)]; deck_plate(M_, o, YF+.06, .08, 'dark'); lines_on(M_, [(x*.95, ZF+(z-ZF)*.97) for x, z in o+[o[0]]], YF+.06, h=.9, wires=2, every=1.2)
    for q in (-1, 1): M_.beam((q*.5, YF-.06, ZF-1.8), (q*.62, YF-.06, ZF+2.9), .07, .16, 'grey'); M_.rod((0, YF-2.4, ZF), (q*.55, YF-.1, ZF+2.4), .06, 7, 'grey'); M_.rod((0, YF-1.8, ZF), (q*.5, YF-.1, ZF-1.6), .05, 6, 'grey')
    radar_sk2(M_, 0, YF+.1, ZF+2.1); zp = ZF-1.4; pole(M_, (0, YF+.08, zp), (0, y(168.6), zp), table([(YF, .15), (y(168.6), .09)])); M_.rod((0, YF+.1, zp+1.2), (0, YF+2.6, zp), .035, 5, 'grey'); radar_sg(M_, 0, y(168.6), zp, 0); us.yard_on(M_, y(164.6), zp-.2, 1.9, .05, (.4, .7)); M_.box(.5, .7, .5, 0, y(161.4), zp-.4, .04, 'grey')
    v = U2+1.0; us.yard_on(M_, v, ZF-.6, 7.0, .1); [M_.rod((q*4.2, v, ZF-.6), (q*.2, v-1.9, ZF-.1), .05, 6, 'grey') for q in (-1, 1)]
    for s, k in ((1, .6), (1, .9), (-1, .6), (-1, .9)): M_.lathe([(.05, 0), (.05, .5), (.09, .52), (.09, .7), (0, .74)], s*7.0*k, v+.06, ZF-.6, 'y', 10, 'dark')
    N = P('Mainmast'); out.append(N); b = S2; pole(N, (0, b, ZA), (0, YA, ZA), table([(b, .34), (y(110), .3), (YA, .2)])); N.lathe([(.62, 0), (.62, .06), (.42, .12), (.42, .24), (0, .24)], 0, b, ZA, 'y', 24, 'grey')
    for q in (-1, 1): N.tube([(q*.2, y(92), ZA), (q*2.3, A3, Z(118.9))], .13, 10, 'grey')
    v = y(140.4); us.yard_on(N, v, ZA-.3, 5.6, .085); [N.rod((q*3.2, v, ZA-.3), (0, v-1.6, ZA), .045, 6, 'grey') for q in (-1, 1)]; N.tube([(0, y(132), ZA), (0, y(133), ZA-3.4)], .07, 8, 'grey'); N.rod((0, y(139), ZA), (0, y(132.9), ZA-3.0), .014, 4, 'rail')
    o = ring_of(0, ZA, 1.0, n=22); N.lathe([(.22, -.7), (.92, -.08), (.98, 0), (0, 0)], 0, YA, ZA, 'y', 24, 'grey'); lines_on(N, [(x*.95, ZA+(z-ZA)*.95) for x, z in o+[o[0]]], YA, h=.9, wires=2, every=1.0); N.lathe([(.14, 0), (.12, 1.1), (0, 1.1)], 0, YA, ZA, 'y', 14, 'grey'); radar_sg(N, 0, YA+1.08, ZA, 2.6)
    N.rungs(0, b+.4, YA-.6, ZA-.3, 'z-', .4, .34, .1); M_.rungs(0, U2+.4, YF-.2, ZF-.23, 'z-', .4, .34, .1); M_.rungs(0, YF+.4, y(168), zp-.12, 'z-', .36, .34, .1)


# ---- her after superstructure ------------------------------------------------------------------------------------------------------
HA = [(6.4, 129.2), (10.4, 128.2), (12.4, 126.0), (12.4, 118.6), (8.0, 117.8)]
DA2 = [(6.8, 129.8), (13.6, 128.4), (22.4, 124.8), (22.4, 121.6), (13.6, 118.4), (8.2, 117.6)]
HB = [(5.6, 128.6), (9.4, 127.6), (9.4, 118.8), (6.0, 118.4)]


def after(out):
    B = P('Deckhouse_After'); out.append(B); q = O(HA); house(B, mirror(q), S1, A2-.03, lip=.03); dress(B, q, S1+1.42, door=((0, .5), (2, .2), (2, .66)), sill=S1+.15, every=2.2, r=.17); deck_plate(B, M([(6.9, 129.8), (11.0, 128.6), (13.4, 126.2), (13.4, 118.2), (8.4, 117.5)]), A2, .1); q = O(HA); house(B, mirror(O([(6.0, 128.8), (10.2, 127.8), (11.0, 126.0), (11.0, 118.6), (7.0, 118.0)])), A2, A3-.03, lip=.03)
    q2 = O([(6.0, 128.8), (10.2, 127.8), (11.0, 126.0), (11.0, 118.6), (7.0, 118.0)]); dress(B, q2, A2+1.42, door=((0, .5), (2, .3), (2, .8)), sill=A2+.15, every=2.0, r=.17); lines_on(B, M([(6.8, 129.7), (10.9, 128.5), (13.2, 126.1), (13.2, 118.3)])[:4], A2, every=1.4); lines_on(B, [(-x, z) for x, z in O([(6.8, 129.7), (10.9, 128.5), (13.2, 126.1), (13.2, 118.3)])], A2, every=1.4)
    C = P('After_Control'); out.append(C); R = QR*FT
    for sg in (1, -1):                                                         # the quads either side, out on the third level
        w, f, v, _ = QD[2]; x, z = sg*w*FT, Z(f); tb = side([(4.0*FT, z-R), (w*FT-.6, z-R)]+[(w*FT+R*math.sin(t), z-R*math.cos(t)) for t in [pi*(i+1)/22 for i in range(0, 21)]]+[(w*FT-.6, z+R), (4.0*FT, z+R)], sg); deck_plate(C, tb, A3+.012, .12); shield(C, tb[1:-1], A3-.1, A3+1.52, every=1.35); seat4(C, x, A3+.012, z); lockers(C, x, A3, z, R, 9, .5 if sg > 0 else -.5, 2.9 if sg > 0 else -2.9, .7, .62); C.lathe([(1.25, S1-A3), (1.25, -1.6), (R-.3, -.12)], x, A3, z, 'y', 40, 'grey'); C.push(T(x, S1+.15, z) @ RY(sg*pi*.6)); C.door(0, 0, 1.24, 'z+', .64, 1.55); C.pop()
    deck_plate(C, M([(6.4, 129.4), (10.8, 128.2), (12.0, 126.2), (12.0, 117.8), (6.6, 117.6)]), A3, .11); q = O(HB); house(C, mirror(q), A3, A4-.03, lip=.03); dress(C, q, A3+1.42, door=((1, .24), (1, .7)), sill=A3+.15, every=1.9, r=.17); [C.door(s*.9, A3+.15, Z(128.6), 'z-', .68, 1.55) for s in (1, -1)]
    o4 = O([(7.6, 129.6), (11.8, 128.4), (12.4, 126.0), (11.0, 124.6), (9.8, 123.6), (9.8, 118.4), (6.2, 118.0)]); deck_plate(C, mirror(o4), A4, .11); s = o4[:4]; full = [(-x, z) for x, z in reversed(s)]+s; shield(C, full, A4-.11, A4+1.2, every=1.2); [lines_on(C, [(sg*x*.98, z) for x, z in o4[3:]], A4, every=1.4) for sg in (1, -1)]
    # her after main battery director on its coned tower forward, the heavy anti-aircraft one abaft it
    z = Z(121.2); vd = y(99.7)-.84; tower(C, [(A4-.02, 2.25, z-.1), (y(94.6), 1.62, z), (y(95.6), 1.5, z), (vd-.04, 1.5, z)], n=44); C.tube([(2.27*math.cos(t), A4+.05, z-.1+2.27*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]], .045, 5, 'grey', closed=True); mk38(C, 0, vd, z, -1); C.push(T(0, 0, z-.05) @ RY(pi*.8)); C.door(0, A4+.14, 2.2, 'z+', .62, 1.5); C.pop()
    v = y(94.0)-1.2; z = Z(127.6); tube_house(C, z, A4, v, 4.8*FT, rings=(A4+1.1,), door=.7, rungs=-.8); mk37(C, 0, v, z); mk22(C, 1.85, v+3.95, z-.1); C.beam((.95, v+3.97, z-.35), (1.85, v+3.97, z-.3), .09, .09, 'grey')
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; oerlikon_seat(C, sg*OE[17][0]*FT, A4, Z(OE[17][1])); [bracket(C, (sg*9.4*FT, Z(f)), (sg*12.0*FT, Z(f)), A4-.11, .8, .06) for f in (127.4, 126.2, 125.2)]; lookout(C, sg*8.6*FT, A4, Z(124.4), sg*pi/2); C.rungs(sg*9.4*FT, A3+.3, A4+.1, Z(120.4), X, .42, .33, .11); C.rungs(sg*11.0*FT, A2+.3, A3+.1, Z(119.4), X, .42, .33, .11)
        x = sg*(12.4*FT+.26); B.push(T(x, S1+1.3, Z(120.6)) @ RZ(-sg*pi/2)); raft_flat(B, 0, 0, 0, 1.3, 2.5, .19); B.pop(); B.rungs(sg*12.4*FT, S1+.3, A2+.1, Z(118.9), X, .42, .33, .11); mushroom(B, sg*16.6*FT, S1, Z(127.0), .45, 1.05)
        # her boat cranes: a king post each side of the after house, the boom stowed forward
        us.king_crane(B, sg*18.6*FT, S1, Z(117.4), 9.6, 13.6, -sg*.16, D(34), 2.4)


# ---- the tubs of her other guns ------------------------------------------------------------------------------------------------------
def guns_about(out):
    A = P('Gun_Tubs'); out.append(A)
    for sg in (1, -1):
        w, f, v, _ = QD[3]; deck_quad(A, sg*w*FT, Z(f), v-.05, QR*FT, (-pi/2-.4, D(36)), S1-.02); w, f, _, _ = QD[4]; x, z = sg*w*FT, Z(f); deck_quad(A, x, z, MD(x, z)-.0, QR*FT, (-pi/2, D(34)), MD(x, z)-.5); w, f, _, _ = QD[5]; x, z = sg*w*FT, Z(f); deck_quad(A, x, z, MD(x, z), QR*FT, (-pi/2, D(34)), MD(x, z)-.5)
        w, f, _, _ = QD[6]; x, z = sg*w*FT, Z(f); v = MD(x, z); deck_quad(A, x, z, v, QR*FT, (-pi/2-.5, D(38)), v-.5)
        # the plating carried up her side under what hangs over her quarter
        R = QR*FT; e_ = lambda a: w*FT+R*math.sin(a)-.02-L.half(z-R*math.cos(a), v-.12); A_ = [pi*i/200 for i in range(201)]; on = [a for a in A_ if e_(a) > 0]; a0, a1 = on[0], on[-1]; rows = []
        for h, k in ((0.0, 1.0), (.7, .9), (1.5, .74), (2.4, .52), (3.2, .27), (3.9, .0)):
            row = []
            for i in range(19): a = lerp(a0, a1, i/18); zm = z-R*(math.cos(a0)+math.cos(a1))/2; zz = zm+(z-R*math.cos(a)-zm)*(.42+.58*k); row.append((sg*(L.half(zz, v-.12-h)-.05+(max(0, e_(a))+.05)*k), v-.12-h, zz))
            rows.append(row)
        grid(A, rows, sg)
        for i in (3, 4, 8, 9, 10, 11, 12, 13, 15, 16): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(A, x, MD(x, z), z)
        for s, rb in (([(34.0, 70.2), (41.4, 70.8), (43.8, 69.6), (43.2, 68.0), (39.4, 65.4), (36.2, 64.8), (32.6, 65.8)], (35.4, 68.6)), ([(44.0, 103.2), (49.8, 103.2), (51.4, 102.4), (51.4, 98.9), (49.8, 98.2), (44.0, 98.2)], (44.8, 100.7)), ([(35.4, 125.2), (40.4, 125.0), (44.8, 121.6), (44.8, 119.8), (43.0, 119.0), (38.8, 119.4)], (38.0, 121.8)), ([(23.4, 152.0), (27.0, 152.0), (29.0, 151.0), (31.2, 147.2), (30.4, 145.8), (27.4, 145.4), (25.0, 145.6)], (24.4, 148.6)), ([(32.0, 145.6), (36.6, 145.4), (39.0, 143.6), (41.0, 141.2), (40.0, 139.8), (36.6, 139.4), (33.6, 140.0)], (33.0, 142.8))):
            q = [(min(a, ME(b)-.22), b) for a, b in O(s)]; light_shield(A, side(q, sg), MD, 1.2); ready_box(A, sg*rb[0]*FT, MD(rb[0]*FT, Z(rb[1])), Z(rb[1]), 1.3, .85, .5, sg*pi/2)
        for x, f, a in ((26.0, 61.4, sg*1.0), (28.4, 133.8, sg*2.0), (10.6, 172.6, sg*2.4)): X_, z = sg*x*FT, Z(f); vv = MD(X_, z)+.4; tub(A, X_, vv, z, 1.05, 1.12, n=22, floor=.44); mk51(A, X_, vv, z, a)


def grid(A, rows, sg):
    V, F_ = [], []; m = len(rows[0])
    for r in rows: V += r
    for i in range(len(rows)-1):
        for j in range(m-1): q = (i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j); F_.append(q if sg > 0 else q[::-1])
    A.add(V, F_, 'grey')


# ---- her waist -------------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); out.append(A)
    for sg in (1, -1):
        x, z = sg*18.0*FT, Z(111.4); v = S1+.62; us.launch(A, x, v, z, 10.4, 2.9, 1.5, cover=True); [A.side([(z+e-.12, S1-.02), (z+e+.12, S1-.02), (z+e+.12, v+.4), (z+e-.12, v+.4)], 2.1, x, mat='wood') for e in (-2.8, 2.6)]
    F = P('Lifelines'); out.append(F); K_.lines(F, 98.0, 96.0, 1.5); K_.lines(F, 91.0, 72.0, 1.8); K_.lines(F, 118.6, 109.6, 1.7); K_.lines(F, 129.0, 125.6, 1.6); K_.lines(F, 145.0, 134.4, 1.7); K_.lines(F, 171.6, 152.6, 1.8)
    K_.gear(F, (64.4, 77.0, 89.0, 111.8, 126.8, 141.0, 158.0), (74.6, 116.8, 143.0, 154.6), (), nets=(80.2, 86.6, 113.6, 137.6), rafts=(127.6, 139.4, 156.4))


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); K_.barbette(F, TT[2][0], TT[2][1], 5.67)
    for sg in (1, -1):
        x, z = sg*25.6*FT, Z(163.6)+.4; v = MD(x, z); F.lathe([(1.75, -.1), (1.75, .1), (1.6, .14), (1.6, .2), (0, .2)], x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.68, x, v+.1, z, r=.03)
        for f, w, r, hh in ((147.6, 9.0, .5, 1.15), (152.6, 14.0, .45, 1.1), (156.6, 6.0, .4, 1.0), (166.0, 8.0, .45, .8), (143.0, 32.0, .45, 1.1), (134.6, 26.4, .5, 1.15)): mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        hatch(F, sg*14.8*FT, MD(4.5, Z(148.6)), Z(148.8), 1.0, 1.5); hatch(F, sg*10.4*FT, MD(3.2, Z(160.6)), Z(160.8), 1.0, 1.5); hatch(F, sg*28.0*FT, MD(8.5, Z(140.2)), Z(140.4), 1.0, 1.4); hosereel(F, sg*18.8*FT, MD(5.7, Z(153.8)), Z(153.6), 0, .5, .9); ready_box(F, sg*7.4*FT, MD(2.2, Z(174.0)), Z(173.8), 1.3, .85, .5, 0)
        bitt(F, sg*24.6*FT, MD(7.5, Z(169.6)), Z(169.4), -sg*.25, .18, .64, .92); vent_goose(F, sg*12.0*FT, MD(3.6, Z(165.4)), Z(165.2), .5, .12, 0); F.locker(sg*9.0*FT, MD(2.7, Z(169.6)), Z(169.6), 1.5, .72, .7, sg*pi/2, 'grey')
    for f, w, l in ((144.6, 1.0, 1.4), (168.6, 1.1, 1.3), (155.0, 1.0, 1.4)): hatch(F, 0, MD(0, Z(f)), Z(f), w, l)
    z = Z(172.0); F.lathe([(.55, 0), (.55, .12), (.32, .24), (.32, .8), (.55, .92), (.55, 1.04), (0, 1.06)], 0, MD(0, z), z, 'y', 24, 'grey')
    lattice_crane(F, 0, MD(0, Z(177.2))+.03, Z(177.2), 0.0, 9.0, 9.6)
    o = [(ME(Z(f))-.12, Z(f)) for f in (177.6, 178.8, 179.6, 180.1)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.6); z = Z(180.0); F.tube([(0, MD(0, z), z), (0, MD(0, z)+5.4, z-1.3)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, MD(0, z)+5.4, z-1.3, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); vf, vm = U2+1.0, y(140.4)
    for q in (-1, 1):
        for x0, x1 in ((6.6, 5.4), (4.2, 3.4)):
            A, B = Vector((q*x0, vf+.05, ZF-.6)), Vector((q*x1, vm, ZA-.3)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.6*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*.6*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.14, y(138), ZA), (q*11.6*FT, A3+.2, Z(119.4)), .016, 4, 'rail'); w.rod((q*.14, y(138), ZA), (q*12.2*FT, S2+.1, Z(110.0)), .016, 4, 'rail'); w.rod((0, YF-.4, ZF), (q*3.6, U2+1.3, ZT-1.2), .014, 4, 'rail')
        for t in (.4, .55, .7, .85): w.rod((q*7.0*t, vf-.05, ZF-.6), (q*(17.6*FT+1.4*(t-.6)), S4+.95, Z(93.6)), .008, 3, 'rail')
