"""Steel Currents: Naval Battles. USS Nevada (BB-36) as she fought in 1944: raised from the mud
of Pearl Harbor and rebuilt at Puget Sound, ten 14-inch in a triple and a twin at either end,
sixteen 5-inch in eight twins, eight quadruple Bofors, her Oerlikons, one funnel with its
raked cap between two tripods, one catapult and the crane on her fantail.

Her hull, her decks and the places of everything on them are off the Navy's booklet of
general plans of her as rebuilt (BuShips 150825) and the profile of 1946; what no plan shows
is off her photographs of 1944 and the camouflage drawing for her of that October. Positions
are frames (Z, four feet apart), feet of half-breadth, feet over her keel (y). Her big
searchlights are the game's own (shared/lampSeats.js), and so is her catapult's girder."""
from common import *
from hullform import number, FT
from nevada_lines import L, STATIONS, STERN, MAIN, UPPER
from parts import anchor, bilge_keel, rudder
import usn_cruiser as us
import usn_battleship as bb
import usn_old
import guns as light
from usn_cruiser import *
from usn_battleship import *
from usn_old import control_top
from decks import *

Z, y = L.z, L.y
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .02
pw = lambda *q: (lambda f: q[0][1] if f <= q[0][0] else q[-1][1] if f >= q[-1][0] else next(lerp(a[1], b[1], (f-a[0])/(b[0]-a[0])) for a, b in zip(q, q[1:]) if a[0] <= f <= b[0]))
# her forecastle deck's edge, with the two steps in it each side of her bow, and the foot of the side under it
FCU = pw((1.6, 0), (1.63, .8), (1.7, 1.55), (1.9, 2.6), (2.6, 5.0), (4, 8.9), (6, 12.8), (8, 15.8), (9.8, 18.2), (12, 21.2), (13.6, 23.2), (22.6, 25.7), (25.2, 30.8), (31.7, 32.5), (35.4, 40.5), (39, 42.2), (44.4, 44.0), (50.5, 45.0), (56, 45.8), (61, 46.3), (78, 46.3), (85.4, 46.2))
FCB = pw((17, 21.3), (23.0, 23.3), (25.4, 29.2), (28.8, 30.5), (33.0, 30.5), (34.6, 36.4), (36, 37.6), (39, 39.7))
UPH = table(UPPER); FE = 85.4


class Fore:
    """Her forecastle deck, where the deck fittings ask of a hull: its edge, its height, her side down from it."""
    def __init__(s): s.z, s.f = L.z, L.f
    def __getattr__(s, k): return getattr(L, k)
    def d(s, f): return UPH(f)
    def sheer(s, z): return y(UPH(L.f(z)))
    def edge(s, z): return FCU(L.f(z))*FT
    def low(s, f): return L.edge(Z(f)) if f <= 17 or f >= 39 else min(FCB(f)*FT, L.edge(Z(f)))
    def half(s, z, v):
        f = L.f(z); a, b = L.sheer(z), s.sheer(z)
        return L.half(z, v) if v <= a else s.rise(max(f, 2.16), s.low(max(f, 2.16)), s.edge(z), b-a, min(1, (v-a)/(b-a)))
    def rise(s, f, x0, x1, h, t):
        """Her side over her main deck: off with the flare of the plating under it, where the two are one, and out to her deck's edge."""
        z = Z(f); e = L.sheer(z); k = max(0, 1-abs(L.edge(z)-x0)/.3)*max(0, L.half(z, e-.02)-L.half(z, e-.6))/.58*h; k = min(k, x1-x0) if x1 > x0 else 0; w = 1 if k else 0
        return x0+k*t+(x1-x0-k)*t*t if w else lerp(x0, x1, t)
    def deck(s, x, z, cam=CAM): w = s.edge(z) or .01; return s.sheer(z)+cam*w*max(0, 1-(x/w)**2)


U_ = Fore(); K_ = Deck(L, CAM); KU = Deck(U_, CAM); MD, ME = K_.MD, K_.ME; UD, UE = KU.MD, KU.ME
S2, S3, S4, S5, S6, S7 = (y(h) for h in (61.6, 70.0, 77.8, 84.6, 91.8, 98.6))                 # superstructure deck, signal bridge, the forward forties' level, navigating bridge, air defence, main battery control
A4, A5 = y(76.8), y(83.8)                                                                      # after control, the after lamps


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def rr(*a, **k): return rr_(Z, *a, **k)
def ring(w, f, r, a0, a1, n=16): return [(w+r*math.sin(t), f+r/4*math.cos(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]      # feet: round a gun from its after side, outboard first


KINDS = {**{k: us.KINDS[k] for k in ('t356c3', 't356c2', 's38t', 'aa4')}, 'aa1': light.KINDS['aa1']}
TT = [(34.5, y(58.8)), (45.4, y(68.9)), (101.5, y(60.5)), (112.6, y(50.5))]
FIVE = [(38.8, 56.8, None, 0), (39.0, 64.6, S2, 0), (39.0, 75.4, S2, pi), (38.8, 83.2, None, pi)]
QR = 9.4; QD = [(0, 56.4, S4, 0), (18.9, 59.6, S3, 1.2), (34.3, 70.0, y(70.6), pi/2), (20.4, 83.4, S3, 2.0), (0, 89.8, S3, pi)]
OE = [(0, 5.6, 'u', 0), (0, 9.0, 'u', 0), (22.7, 46.6, 'u', 1.0), (27.5, 48.7, 'u', 1.5), (22.8, 50.7, S2, 1.5), (22.8, 52.8, S2, 1.5), (22.8, 54.7, S2, 1.6), (9.4, 53.0, S3, .7), (46.8, 69.0, S2, 1.5), (46.8, 70.9, S2, 1.6),
      (31.6, 87.4, 'm8', 1.9), (11.8, 89.7, S2, 1.7), (11.8, 91.8, S2, 1.9), (11.8, 94.7, S2, 2.5), (43.2, 88.0, 'm', 1.5), (43.0, 90.2, 'm', 1.6), (30.6, 98.4, 'm', 1.5), (30.6, 100.2, 'm', 1.6), (30.6, 102.0, 'm', 1.7), (25.0, 123.6, 'm', 2.0), (12.6, 141.3, 'm9', 2.6)]
def at(w, f, v): return UD(w*FT, Z(f)) if v in (None, 'u') else MD(w*FT, Z(f)) if v == 'm' else MD(w*FT, Z(f))+2.55 if v == 'm8' else MD(w*FT, Z(f))+.12 if v == 'm9' else v


SEATS = [('t356c3', 'Turret_1', 0, TT[0][1], Z(TT[0][0]), 0), ('t356c2', 'Turret_2', 0, TT[1][1], Z(TT[1][0]), 0), ('t356c2', 'Turret_3', 0, TT[2][1], Z(TT[2][0]), pi), ('t356c3', 'Turret_4', 0, TT[3][1], Z(TT[3][0]), pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, v, a) in enumerate(FIVE): SEATS.append(('s38t', f'Five_{s}{i+1}', sg*w*FT, at(w, f, v)+RING, Z(f), a))
    for i, (w, f, v, a) in enumerate(QD):
        if w or sg > 0: SEATS.append(('aa4', f'Bofors_{s}{i+1}' if w else f'Bofors_{"F" if i == 0 else "A"}', sg*w*FT, v+PED+.05, Z(f), sg*a if w else a))
    for i, (w, f, v, a) in enumerate(OE):
        if w or sg > 0: SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', sg*w*FT, at(w, f, v)+.03, Z(f), sg*a))

SHEET = {'main': ['t356c3', 't356c2'], 'sec': ['s38t'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'train': 2.5, 'aa': [
    ('aa4', '40mm Bofors quad', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her eight quadruple Bofors: four round her bridge, two abreast her funnel\'s after side, two by her mainmast.']),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Forty single Oerlikons, from her eyes to her fantail.'])]}
FIT = dict(seed=36, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Fire_Control', 'After_Control'))
VIEWS = {'bow': ((60, 24, 138), (0, 7, 22), 34), 'quarter': ((-62, 26, -140), (0, 7, -22), 34), 'port': ((236, 16, 0), (0, 12, 0), 44), 'stbd': ((-236, 16, 0), (0, 12, 0), 44), 'top': ((0, 246, 0), (0, 0, .01), 43),
         'bridge': ((32, 28, 52), (0, 17, 11), 38), 'bridgeaft': ((-34, 30, -26), (0, 16, 2), 40), 'fcsl': ((22, 19, 96), (0, 6, 60), 42), 'waist': ((40, 18, -4), (0, 10, -2), 48), 'waist2': ((-40, 20, 22), (0, 11, 4), 46),
         'after': ((30, 24, -58), (0, 11, -22), 40), 'quarterdeck': ((-28, 24, -88), (0, 6, -56), 44), 'stern': ((24, 13, -110), (0, 3, -80), 38), 'under': ((38, -14, -112), (0, -5, -66), 34), 'mast': ((24, 38, 32), (0, 30, 8), 40), 'bow2': ((20, 8, 116), (0, 5, 78), 36)}
LAMPS = []


def build():
    out = []; H = P('Hull')
    # her main deck is teak abaft the break; ahead of it only the plated ledges show, where her side steps in
    L.shell(H, STATIONS, STERN, rows=36, camber=CAM, across=12, paint=lambda z: 'grey' if z > Z(FE)+.6 else 'wood'); H.crease = 40; out.append(H)
    foreside(out); underwater(out); sides(out); forecastle(out); main_house(out); super_house(out); bridge(out); nav_bridge(out); control(out); funnel(out); masts(out)
    after_house(out); after(out); boats(out); waist(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t356c3': 30, 't356c2': 30, 's38t': 30})


# ---- her forecastle's side, over her main deck ------------------------------------------------------------------------------
def foreside(out):
    H = P('Forecastle_Side'); H.solid = True; H.crease = 14; out.append(H); F_ = [1.6, 1.63, 1.7, 1.9, 2.6, 3.3, 4, 5, 6, 7, 8, 9.8, 12, 13.6, 15.3, 17, 18.5, 20, 21.5, 22.6, 23.0, 24.2, 25.2, 25.4, 27, 28.8, 30.3, 31.7, 33.0, 34.0, 34.6, 35.4, 36, 37.5, 39, 41.5, 44.4]+[44.4+(FE-44.4)*i/22 for i in range(1, 23)]
    foot = lambda f: 2.15+(f-1.6)*(10-2.15)/(10-1.6) if f < 10 else f; n = 7; m = 14; V = []; W = n+1
    for f in F_:
        b = foot(f); zb, zt = Z(b), Z(f); xb, xt = (U_.low(b) if f > 1.6 else .02), max(.02, FCU(f)*FT); yb, yt = L.sheer(zb)-.04, U_.sheer(zt)
        V += [(U_.rise(max(b, 2.16), xb, xt, yt-yb, i/n)+.012*(1-i/n), lerp(yb, yt, i/n), lerp(zb, zt, i/n)) for i in range(W)]
    for sg in (1, -1):
        v = [(sg*a, b, c) for a, b, c in V]; Q = [(i*W+j, i*W+j+1, (i+1)*W+j+1, (i+1)*W+j) for i in range(len(F_)-1) for j in range(n)]; H.add(v, Q if sg > 0 else [q[::-1] for q in Q], 'hull')
    a = V[:W]; H.add([(sg*p[0], p[1], p[2]) for p in a for sg in (1, -1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'hull')                     # the flat of her stem
    D_ = [((-1+2*j/m)*max(.02, FCU(f)*FT), 0, Z(f)) for f in F_ for j in range(m+1)]; D_ = [(x, UD(x, z), z) for x, _, z in D_]; k = m+1
    H.add(D_, [(i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j) for i in range(len(F_)-1) for j in range(m)], 'wood')
    # her side comes down in a curve abaft the break, and the bulkhead across her under it
    for sg in (1, -1):
        c = [(FE, UPH(FE)), (85.8, 50.6), (86.15, 49.0), (86.45, 47.6), (86.9, 46.0), (87.6, 44.72)]; pts = [(ME(Z(f)), y(h), Z(f)) for f, h in c]; lo = [(ME(Z(f)), L.sheer(Z(f))-.02, Z(f)) for f, _ in c]; N = len(c)
        for th, w in ((0, 'hull'), (.09, 'grey')): v = [(sg*(a-th), b, z) for a, b, z in lo+pts]; Q = [(i, N+i, N+i+1, i+1) for i in range(N-1)]; H.add(v, Q if (sg > 0) == (th == 0) else [q[::-1] for q in Q], w)
        H.tube([(sg*(a-.045), b, z) for a, b, z in pts], .06, 6, 'grey')
    e = FCU(FE)*FT; n = 12; z = Z(FE); H.add([(lerp(-e, e, i/n), MD(lerp(-e, e, i/n), z)-.05, z) for i in range(n+1)]+[(lerp(-e, e, i/n), UD(lerp(-e, e, i/n), z), z) for i in range(n+1)], [(i, n+1+i, n+2+i, i+1) for i in range(n)], 'grey')


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    K_.screws(K, [(18.2, 118.4, 6.9, 15.8, 134.5, 6.9, ((127.6, 10.6, 21.0), (133.0, 7.6, 15.4)), 3.4)])
    rudder(K, [(y(.9), Z(137.6)), (y(11), Z(137.7)), (y(13.6), Z(138.2)), (y(17.2), Z(138.9))], [(y(.9), Z(142.9)), (y(9), Z(143.4)), (y(14), Z(143.3)), (y(19.0), Z(142.6))], .62); K.lathe([(.42, y(15.6)), (.42, y(19.4))], 0, 0, Z(139.4), 'y', 20, 'hull')
    bilge_keel(K, L, Z(94), Z(52), y=lambda z: y(3.0+1.6*max(0, (abs(z-Z(73))-19)/7)**1.5), d=.7)


# ---- on her side ----------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y(h), L.z(L.stem(h))+.02) for h in (4, 8, 13, 18, 24, 30, 36, 40, 44, 46.6)]+[(0, y(54.2), Z(1.6)+.02)], .08, 8, 'hull')
    for sg in (1, -1):
        f_ = [1.9+(FE-1.9)*i/90 for i in range(91)]+[1.6, 1.63, 1.7, 22.6, 25.2, 31.7, 35.4]; F.tube([(sg*(FCU(f)*FT+.014), U_.sheer(Z(f))+.014, Z(f)) for f in sorted(f_)], .055, 6, 'grey')                              # her waterway bars
        F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(Z(143.6), Z(87.6), i/50) for i in range(51)]], .055, 6, 'grey')
        X = 'x+' if sg > 0 else 'x-'
        def scuttle(f, h, r=.17):
            z, v = Z(f), y(h); x = U_.half(z, v); dz = U_.half(z+.2, v)-U_.half(z-.2, v); dy = U_.half(z, v+.15)-U_.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()
        for f in (7.4, 9.6, 11.6, 14.6, 16.4, 18.6, 20.4, 28.6, 38.8, 40.8, 43.2, 45.4, 48, 50.2, 52.6, 59.6, 62.0, 64.4, 67.2, 69.6, 72.4, 74.8, 77.2, 79.6, 81.8, 84.0): scuttle(f, UPH(f)-4.4)
        # where her old casemates were plated up in the two steps of her bow: a framed panel, four scuttles in each
        for f0, f1 in ((24.1, 27.1), (33.5, 36.5)):
            for i in range(4): f = lerp(f0, f1, (i+.5)/4); scuttle(f, UPH(f)-4.4)
            pt = lambda f, d: (sg*(U_.half(Z(f), y(UPH(f)-d))+.012), y(UPH(f)-d), Z(f)); n = 10
            F.tube([pt(lerp(f0, f1, i/n), 2.9) for i in range(n+1)]+[pt(f1, 4.4)]+[pt(lerp(f1, f0, i/n), 6.0) for i in range(n+1)]+[pt(f0, 4.4)], .03, 5, 'grey', closed=True)
        for f in range(26, 128, 6):
            if not (86 < f < 88): scuttle(f+.5, L.d(f)-4.6, .16)
        for f in (12.4, 47, 66, 92, 118):                                        # rungs up her side
            z = Z(f); S_ = U_ if f < FE else L; v = y(39.0); h1 = S_.sheer(z)-.35
            while v < h1: x = S_.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for f in list(range(40, 84, 7))+list(range(90, 138, 7)): S_ = U_ if f < FE else L; z = Z(f); h = S_.d(f); F.tube([(sg*(S_.half(z, y(h-1.9))-.05), y(h-1.9), z), (sg*(S_.half(z, y(h-1.9))+.1), y(h-2.1), z), (sg*(S_.half(z, y(h-6))+.09), y(h-6), z)], .055, 6, 'grey')
        # the boom she oils at sea with, housed along her forecastle's side; the leadsman's platform turned up
        v = lambda z: U_.sheer(z)-.55; q_ = [(sg*(U_.half(z, v(z))+.24), v(z), z) for z in [lerp(Z(58), Z(46.5), i/6) for i in range(7)]]; F.tube(q_, .15, 10, 'wood'); [F.cube(.44, .1, .14, q_[k][0]-sg*.14, q_[k][1]-.17, q_[k][2], 'grey') for k in (0, 3, 6)]
        z = Z(44.4); F.box(.09, 1.7, 1.0, sg*(UE(z)+.1), UD(9, z)+.86, z, .02, 'grey')
        # the walkway her side carries outboard of her handling rooms, on its brackets
        o = side(O([(46.3, 78.5), (49.6, 76.4), (49.6, 61.6), (46.3, 60.2)]), sg); vw = UD(FCU(70)*FT, Z(70))-.02; deck_plate(F, o, vw, .09); lines_on(F, [(a, b) for a, b in side(O([(46.6, 78.3), (49.4, 76.3), (49.4, 61.7), (46.6, 60.4)]), sg)], vw, every=1.6)
        for f in (61.8, 64.2, 66.6, 69, 71.4, 73.8, 76.2): bracket(F, (sg*46.2*FT, Z(f)), (sg*49.4*FT, Z(f)), vw-.09, 1.2, .05)
        # her accommodation ladder triced up along her quarter, its platform
        z0, z1 = Z(107.0), Z(102.6); x, v = sg*(ME(Z(105))+.5), L.sheer(Z(105))-.5; F.stairs((x, v-.05, z0), (x, v+.02, z1), .84); [F.beam((sg*(ME(e)-.3), v-.2, e), (x+sg*.44, v-.16, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]; F.box(1.0, .08, 1.3, sg*(ME(Z(102))+.45), L.sheer(Z(102)), Z(101.8), .02, 'grey')
        # a lifebuoy in its rack ready to let go, aft
        z = Z(124.6); F.push(T(sg*(ME(z)+.12), L.sheer(z)-.55, z) @ RY(sg*pi/2)); F.ring(.36, .07, 0, 0, .06, ax='z', seg=18, sec=6, mat='canvas'); [F.beam((a, .5, 0), (a, -.5, 0), .05, .06, 'grey') for a in (-.3, .3)]; F.pop()
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, U_, '36', Z(10.4), y(47.4), .95, lift=.04); number(N_, L, '36', Z(135.0), y(41.4), .62)


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, U_, Z(6.0), y(48.4), 1.15)
    for sg in (1, -1):
        h, w = (sg*2.0, Z(6.6)), (sg*2.55, Z(22.0)); n = 24
        F.cable([(lerp(h[0], w[0], i/n), UD(2, lerp(h[1], w[1], i/n))+.12, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*2.5, UD(2, Z(23.6))+.5, Z(23.5))], .082)
        F.lathe([(.55, 0), (.55, .16), (.38, .28), (.25, .28), (.25, .02), (0, .02)], h[0], UD(2, h[1]), h[1], 'y', 22, 'grey')
        for f in (10.0, 13.4, 17.6): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.46, .32, .95, xx, UD(2, z)+.18, z, .04, 'grey'); F.beam((xx, UD(2, z)+.3, z), (xx, UD(2, z)+.62, z-.38), .08, .08, 'dark')
        x, z = sg*2.55, Z(24.2); v = UD(x, z); s = 1.15; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28))], x, v, z, 'y', 32, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.41*s*math.cos(a), v+.3*s, z+.41*s*math.sin(a)), (x+.46*s*math.cos(a), v+.9*s, z+.46*s*math.sin(a)), .07, .07, 'grey')
        F.box(2.3, .05, 16.2, sg*2.3, UD(2.3, Z(15.4))+.012, Z(15.4), .02, 'dark')                                                   # the plating her chains run on
        for x, f in ((1.0, 24.9), (3.9, 24.6)): F.lathe([(.13, 0), (.1, .78), (0, .8)], sg*x, UD(x, Z(f)), Z(f), 'y', 12, 'grey'); F.handwheel(.28, sg*x, UD(x, Z(f))+.9, Z(f), ax='y', mat='dark', knob=False)
        # her deck winches, the skylights by them
        x, z = sg*15.6*FT, Z(28.2); v = UD(x, z); F.box(1.5, .5, 1.5, x, v+.27, z, .04, 'grey'); F.box(.7, .7, .9, x-sg*.3, v+.8, z, .05, 'grey'); F.cyl(.26, 2.3, x+sg*.35, v+.86, z, 'z', 16, .02, 'grey'); [F.lathe([(.38, 0), (.38, .06), (.26, .08)], x+sg*.35, v+.86, z+e*1.16, 'z' if e > 0 else '-z', 16, 'grey') for e in (-1, 1)]
        F.box(.95, .3, 1.1, sg*8.4*FT, UD(2.6, Z(26.5))+.15, Z(26.5), .05, 'grey'); [F.cube(.34, .02, .8, sg*8.4*FT+e, UD(2.6, Z(26.5))+.31, Z(26.5), 'glass') for e in (-.22, .22)]
        # paravanes in their cradles, the davit they are swung out with
        paravane(F, sg*13.4*FT, UD(4, Z(38.4))+.55, Z(38.6), pi); x, z = sg*(UE(Z(36.0))-1.0), Z(36.0); v = UD(x, z); F.lathe([(.22, 0), (.22, .1), (.13, .24), (.12, 1.4), (0, 1.4)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+1.2, z), (x, v+2.7, z), (x+sg*.3, v+3.3, z), (x+sg*1.7, v+3.75, z)], .085, 10, 'grey'); F.rod((x+sg*1.6, v+3.7, z), (x+sg*1.6, v+2.4, z), .014, 4, 'rail')
        for f, ww, r, hh in ((15.0, 0, .42, 1.05), (12.0, 0, .32, .95), (19.4, 0, .42, 1.1), (43.4, 26.0, .46, 1.15), (31.2, 20.0, .4, 1.05)): mushroom(F, sg*ww*FT, UD(ww*FT, Z(f)), Z(f), r, hh) if ww or sg > 0 else None
        hatch(F, sg*12.4*FT, UD(3.7, Z(41.3)), Z(41.3), .95, 1.5)
        # the light guns by her second barbette: their tubs, cut to her deck, the boxes and lockers behind them
        o = side(O([(18.6, 45.0), (21.6, 44.9), (30.2, 47.0), (31.4, 48.6), (30.6, 49.8), (27.4, 50.1)]), sg); light_shield(F, o, UD, 1.25)
        for i in (2, 3): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(F, x, UD(x, z), z)
        ready_box(F, sg*18.6*FT, UD(6, Z(47.8)), Z(47.6), 1.2, .85, .5, sg*.6); ready_box(F, sg*20.9*FT, UD(6, Z(49.0)), Z(48.9), 1.2, .85, .5, sg*.6)
    for i in (0, 1): x, z = 0, Z(OE[i][1]); oerlikon_seat(F, x, UD(0, z), z)
    ready_box(F, 0, UD(0, Z(3.9)), Z(3.9), 1.2, .85, .5, 0); ready_box(F, 0, UD(0, Z(11.0)), Z(10.9), 1.1, .8, .5, pi)
    e = [(5.4, 10.4), (6.2, 8.6), (6.0, 5.6), (4.6, 3.6), (2.4, 2.8)]; e = O(e)+[(0, Z(2.66))]+[(-a, b) for a, b in O(e)[::-1]]; light_shield(F, e, UD, 1.15)                    # the screen round the guns in her eyes
    q = [(27.0*FT, Z(33.4)), (18.0*FT, Z(29.6)), (9.6*FT, Z(28.6)), (0, Z(28.3))]; q = q[:-1]+[(0, q[-1][1])]+[(-a, b) for a, b in q[:-1][::-1]]
    for x, f, w, l in ((0, 17.4, .95, 1.5), (0, 13.6, .8, .9), (0, 21.4, .8, .9)): hatch(F, x, UD(x, Z(f)), Z(f), w, l)
    KU.lines(F, 3.4, 13.4, 1.6); KU.lines(F, 14.0, 22.4, 1.6); KU.lines(F, 25.6, 31.4, 1.6); KU.lines(F, 35.8, 51.0, 1.7)
    KU.gear(F, (8.2, 14.6, 20.6, 28.6, 38.8), (17.4, 30.8, 46.6), (), nets=(37.2,), rafts=())
    a, b = Z(2.0), UD(0, Z(2.2)); F.tube([(0, b, a), (0, b+5.4, a+.3)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+5.4, a+.3, 'y', 10, 'grey')
    KU.barbette(F, 34.5, TT[0][1], 4.78); KU.barbette(F, 45.4, TT[1][1], 4.66)
    for sg in (1, -1): F.push(T(0, 0, Z(45.4)) @ RY(sg*1.25)); F.rungs(0, UD(0, Z(45.4))+.3, TT[1][1]-.3, 4.67, 'z+', .42, .33, .11); F.door(0, UD(4, Z(45.4))+.2, 4.62, 'z+', .7, 1.6) if False else None; F.pop()


# ---- her deckhouses: on her forecastle deck, and on her superstructure deck over it --------------------------------------------------------------
H1 = [(12.6, 95.2), (12.6, 85.4), (26.2, 85.3), (27.0, 82.7), (34.4, 80.5), (34.4, 77.7), (45.9, 77.7), (45.9, 62.8), (34.2, 62.8), (34.0, 60.6), (25.6, 58.0), (25.6, 50.2), (12.8, 47.7)]
D2 = [(6.6, 96.6), (12.6, 96.2), (15.6, 95.0), (16.0, 93.4), (16.0, 88.6), (13.4, 87.9), (13.4, 85.6), (26.9, 85.5), (27.2, 82.3), (34.8, 79.9), (34.8, 78.3), (45.0, 78.2), (46.4, 76.4), (46.8, 73.4), (50.0, 72.4), (50.6, 70.0), (50.0, 67.7), (46.8, 66.7), (46.4, 63.0), (45.0, 61.9), (34.6, 61.6), (34.2, 60.5), (26.0, 57.8), (26.0, 52.6), (27.8, 51.5), (26.0, 50.1), (13.4, 47.5)]
H2F = [(9.1, 65.1), (9.1, 63.1), (21.6, 63.1), (21.6, 58.0), (16.9, 58.0), (16.9, 55.5), (11.3, 55.5), (11.3, 53.2), (7.4, 51.6)]
D3F = [(9.6, 66.3), (27.0, 66.3), (28.4, 65.4), (28.0, 64.4), (26.8, 64.0), (15.6, 63.4)]+ring(18.9, 59.6, QR, .72, pi-.62, 14)+[(18.4, 57.2), (18.4, 55.0), (13.0, 55.0), (13.0, 53.6), (10.8, 52.4), (6.4, 52.0)]


def main_house(out):
    """The house on her forecastle deck, its sides run out over her handling rooms to her own side; and abaft the break, on her main deck."""
    A = P('Deckhouse_Main'); out.append(A); q = O(H1); fwd = q[1:]; ov = mirror(fwd); A.prism(ov, lambda x, z: UD(x, z)-.06, S2-.03, 'grey', bottom=False, top=False); A.tube([(x*1.002, UD(x, z)+.04, z) for x, z in ov], .05, 5, 'grey', closed=True)
    aft = mirror(q[:2]); A.prism(aft, lambda x, z: MD(x, z)-.06, S2-.03, 'grey', bottom=False, top=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in aft], .05, 5, 'grey', closed=True)
    deck_plate(A, M(D2), S2, .1); v = S2-1.15; b = UD(8, Z(70))+.2
    dress(A, fwd, v, door=((0, .5), (1, .5), (2, .35), (3, .6), (5, .3), (5, .72), (7, .4), (8, .5), (9, .16), (9, .6), (10, .4)), sill=b, every=2.4)
    dress(A, q[:2], y(48.6), door=((0, .2), (0, .7)), sill=MD(4, Z(90))+.2); dress(A, q[:2], v, every=2.2)
    for z_, s_ in ((95.2, 'z-'),): [A.door(s*1.9, MD(1, Z(z_))+.2, Z(z_), s_, .72, 1.62) for s in (1, -1)]
    z = Z(FE); [A.door(s*w*FT, MD(w*FT, z)+.2, z, 'z-', .72, 1.62) for s in (1, -1) for w in (17.0, 24.5, 35.0)]; [A.port(s*w*FT, y(50.4), z-.004, 'z-', .17) for s in (1, -1) for w in (21.0, 29.0, 32.0, 39.0, 42.4)]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for w, f, v_, a in FIVE: ring_(A, sg*w*FT, at(w, f, v_), Z(f))
        A.stairs((sg*30.4*FT, UD(9, Z(82.2)), Z(82.2)), (sg*30.4*FT, S2, Z(79.8)), .72) if False else None
        A.stairs((sg*30.2*FT, UD(9, Z(56.4)), Z(56.2)), (sg*30.2*FT, S2, Z(58.7)), .72); A.stairs((sg*21.0*FT, MD(6, Z(88.6)), Z(88.6)), (sg*21.0*FT, UD(6, Z(85.6)), Z(85.6)), .74)
        for f in (56.6, 54.2, 51.6): bracket(A, (sg*25.6*FT, Z(f)), (sg*(26.0 if f > 52 else 27.4)*FT, Z(f)), S2-.1, .3, .05)
        for f in (71.8, 70.0, 68.2): bracket(A, (sg*45.9*FT, Z(f)), (sg*50.0*FT, Z(f)), S2-.1, 1.3, .06)
        raft_rack(A, sg*25.7*FT, UD(8, Z(54.6)), Z(54.8), sg*pi/2, 1.2, 1.4, 2.4); hosereel(A, sg*28.6*FT, UD(8, Z(52.2)), Z(52.2), sg*pi/2, .42, .7); mushroom(A, sg*33.6*FT, UD(10, Z(52.8)), Z(52.8), .5, 1.2); A.locker(sg*35.6*FT, UD(10, Z(50.4)), Z(50.4), 1.5, .95, .6, sg*pi/2, 'grey')
        mushroom(A, sg*32.0*FT, UD(9, Z(84.2)), Z(84.4), .46, 1.1); hatch(A, sg*31.0*FT, MD(9, Z(93.4)), Z(93.6), 1.0, 1.5)
        # the gallery at her forecastle's after end over the break: its light gun, its lockers
        g = side(O([(26.2, 85.3), (26.2, 85.0), (37.0, 85.4), (37.0, 88.6), (35.0, 89.6), (28.8, 89.6), (26.4, 88.4), (26.4, 85.4)][2:]), sg); v8 = at(31.6, 87.4, 'm8'); deck_plate(A, g, v8, .1); x, z = sg*31.6*FT, Z(87.4); oerlikon_seat(A, x, v8, z); light_shield(A, side(O([(37.0, 85.6), (37.0, 88.6), (35.0, 89.6), (28.8, 89.6), (26.4, 88.4)]), sg)[::1] if sg > 0 else side(O([(37.0, 85.6), (37.0, 88.6), (35.0, 89.6), (28.8, 89.6), (26.4, 88.4)]), sg), v8, 1.15); ready_box(A, sg*28.2*FT, v8, Z(86.2), 1.1, .85, .5, sg*pi/2)
        for w, f in ((28.0, 89.0), (35.8, 88.9)): pillar(A, sg*w*FT, MD(w*FT, Z(f))-.02, v8-.1, Z(f), .075)
        # the after guns' tubs on her superstructure deck's end, their legs
        for w, f in ((11.0, 95.7),): pillar(A, sg*w*FT, MD(w*FT, Z(f))-.02, S2-.1, Z(f), .1); bracket(A, (sg*12.6*FT, Z(94.0)), (sg*15.6*FT, Z(94.0)), S2-.1, .9, .05)
        for f in (92.6, 90.8, 89.0): bracket(A, (sg*12.6*FT, Z(f)), (sg*15.8*FT, Z(f)), S2-.1, .9, .05)


def super_house(out):
    """On her superstructure deck: the house under her bridge, the rooms that carry the quads abreast her funnel, the light guns' galleries."""
    B = P('Deckhouse_First'); out.append(B); v = S2+1.45; house(B, M(H2F), S2, S3-.03, lip=.03); q = O(H2F)
    dress(B, q, v, door=((0, .5), (1, .5), (2, .3), (2, .74), (5, .4), (6, .5), (7, .3)), sill=S2+.15, every=2.3); deck_plate(B, M(D3F), S3, .1)
    [B.door(s*1.4, S2+.15, Z(65.1), 'z-', .7, 1.58) for s in (1, -1)]; [B.port(s*3.6*FT, v, Z(51.6)+.005, 'z+', .17) for s in (1, -1)]
    # the light director before them on its drum
    zt = Z(53.4); B.lathe([(1.05, 0), (1.05, y(74.6)-S3)], 0, S3, zt, 'y', 28, 'grey'); tub(B, 0, y(74.6), zt, 1.15, 1.1, n=24, floor=.06); mk51(B, 0, y(74.6), zt, 0); B.push(T(0, 0, zt) @ RY(2.2)); B.rungs(0, S3+.2, y(74.6)-.1, 1.05, 'z+', .4, .33, .1); B.pop()
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        # her forward gallery of Oerlikons
        light_shield(B, side(O([(26.0, 57.6), (26.0, 52.6), (27.8, 51.5), (26.0, 50.1), (13.4, 47.6)]), sg), S2, 1.2)
        for i in (4, 5, 6): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(B, x, S2, z); ready_box(B, sg*13.2*FT, S2, z-.3, 1.1, .85, .5, sg*pi/2) if i < 6 else None
        tub(B, sg*22.8*FT, S2+.25, Z(56.7), .92, 1.05, n=20, floor=.26); mk51(B, sg*22.8*FT, S2+.25, Z(56.7), sg*1.2); ready_box(B, sg*17.2*FT, S2, Z(50.0), 1.2, .85, .5, sg*.8)
        i = 7; x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(B, x, S3, z); light_shield(B, side(O([(13.0, 55.0), (13.0, 53.6), (10.8, 52.4), (6.4, 52.0)]), sg), S3, 1.2)
        # the rooms abreast her funnel, a quad on each, a gallery outboard
        o = side(O([(27.8, 70.9), (39.0, 70.9), (39.0, 67.9), (33.0, 67.9), (33.0, 69.4), (27.8, 69.4)]), sg); vq = QD[2][2]; B.prism(o, S2-.02, vq-.1, 'grey', bottom=False, top=False); B.tube([(a, S2+.04, b_) for a, b_ in o], .045, 5, 'grey', closed=True); B.door(sg*36.2*FT, S2+.15, Z(67.9), 'z+', .7, 1.55); B.port(sg*31.0*FT, v, Z(70.9)-.004, 'z-', .17); B.port(sg*36.0*FT, v, Z(70.9)-.004, 'z-', .17); B.port(sg*(39.0*FT+.004), v, Z(69.4), X, .17)
        x, z = sg*QD[2][0]*FT, Z(QD[2][1]); wing_quad(B, x, z, vq-.02, QR*FT, (-pi/2 if sg > 0 else pi/2, D(44)) if False else (-pi/2, D(44)), n=11, h=1.45)
        for a in (.35, 1.1, 2.0, 2.75): e = 2.55; B.rod((x+sg*e*math.sin(a), vq-.12, z-e*math.cos(a)), (sg*(39.0 if .6 < a < 2.4 else 35.0)*FT-sg*.02, vq-1.7, z-(1.0 if .6 < a < 2.4 else 1.1)*math.cos(a)*(1 if .6 < a < 2.4 else 1)), .06, 7, 'grey')
        light_shield(B, side(O([(46.6, 73.4), (50.0, 72.4), (50.6, 70.0), (50.0, 67.7), (46.6, 66.7)]), sg), S2, 1.2)
        for i in (8, 9): x_, z_ = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(B, x_, S2, z_)
        ready_box(B, sg*41.2*FT, S2, Z(71.6), 1.2, .85, .5, sg*.2); ready_box(B, sg*41.2*FT, S2, Z(67.6), 1.2, .85, .5, sg*2.9); B.rungs(sg*30.4*FT, S2+.2, vq+.1, Z(69.4), 'z+', .42, .33, .11)
        # the quads abreast her bridge, each on a drum of plating off the house's roof
        x, z = sg*QD[1][0]*FT, Z(QD[1][1]); g = D(52); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); R = QR*FT; shield(B, ring_of(x, z, R, a0, a0+2*pi-g, 38), S3-.1, S3+1.45, every=1.4); lockers(B, x, S3, z, R, 11, a0+.1, a0+2*pi-g-.1, .7, .62); seat4(B, x, S3, z)
        for f in (61.4, 59.6, 57.8): bracket(B, (sg*21.6*FT, Z(f)), (sg*27.4*FT, Z(f)), S3-.1, 1.5, .07)
        B.stairs((sg*24.0*FT, S2, Z(66.4)), (sg*24.0*FT, S3, Z(64.2)), .66) if False else B.stairs((sg*14.4*FT, S2, Z(66.8)), (sg*14.4*FT, S3, Z(64.6)), .66); B.stairs((sg*20.0*FT, S2, Z(54.9)), (sg*16.4*FT, S3, Z(55.1)), .6) if False else None
        raft_rack(B, sg*21.7*FT, S2, Z(60.6), sg*pi/2, 1.2, 1.4, 2.4); hosereel(B, sg*28.8*FT, S2, Z(62.4), sg*pi/2, .42, .65); mushroom(B, sg*29.6*FT, S2, Z(59.0)-.4, .42, 1.0); hatch(B, sg*28.0*FT, S2, Z(73.4), .95, 1.4); mushroom(B, sg*24.0*FT, S2, Z(74.6), .44, 1.1)
        for f, w in ((66.0, 27.0), (64.6, 27.8)): pillar(B, sg*w*FT, S2, S3-.1, Z(f), .08)
        K_n = side(O([(28.0, 78.0), (33.0, 78.0), (33.0, 76.4), (28.0, 76.4)]), sg); house(B, K_n, S2, S2+1.5, lip=.02); louvre(B, sg*30.5*FT, S2+.75, Z(76.4), 'z+', 1.0, .8)
    holes = [(sg*w*FT, Z(f), r*FT) for sg in (1, -1) for w, f, r in ((39.0, 64.6, 9.3), (39.0, 75.4, 9.3), (49.4, 70.0, 11.6), (26.0, 54.4, 13.6), (13.4, 47.6, 3.6), (21.0, 48.6, 8.0), (13.4, 86.9, 3.4), (30.2, 58.9, 2.4), (20.4, 83.4, 9.8), (14, 92.0, 16.2), (10.0, 96.4, 7.4))]
    rails(B, [(x*.99, z) for x, z in M(D2)], S2, holes=holes, every=1.8)
    five_drill(B, -26.0*FT, S2, Z(75.0))


# ---- her bridges ---------------------------------------------------------------------------------------------------
D4 = [(12.6, 65.3), (12.6, 63.0), (14.8, 62.4), (14.8, 59.2), (13.8, 58.6), (14.8, 56.9), (14.8, 55.9), (9.5, 55.8)]+ring(0, 56.4, QR, pi/2+.42, pi, 9)[1:]
D5 = [(12.0, 65.7), (12.0, 62.5), (14.6, 62.0), (14.6, 60.8), (10.8, 59.6), (9.9, 58.4), (7.4, 57.8)]
D6 = [(9.5, 67.0), (9.5, 63.4), (13.4, 62.6), (13.4, 59.3), (10.5, 57.4), (6.0, 57.2)]
D7 = [(9.5, 66.4), (9.5, 64.4), (11.2, 64.0), (7.6, 60.9), (5.6, 59.8), (3.2, 59.2)]


def bridge(out):
    """Her signal bridge and captain's quarters, and over them the forward forties' level."""
    B = P('Bridge'); out.append(B); h3 = [(8.8, 65.2), (8.8, 57.5), (14.4, 57.5), (14.4, 55.8)]; q = O(h3); v = S3+1.4; house(B, mirror(q), S3, S4-.03, lip=.03); dress(B, q, v, door=((0, .2), (0, .62), (2, .5)), sill=S3+.15, every=1.9)
    [B.port(s*w*FT, v, Z(55.8)+.005, 'z+', .17) for s in (1, -1) for w in (3.0, 7.0, 11.0)]; deck_plate(B, M(D4), S4, .1); o4 = O(D4)
    h4 = [(8.7, 65.1), (8.7, 60.6), (8.9, 58.8)]; q4 = O(h4); house(B, mirror(q4), S4, S5-.03, lip=.03); dress(B, q4, S4+1.35, door=((0, .3), (1, .6)), sill=S4+.15, every=1.7, least=1.0)
    # the forward quad on its platform, screened round before her bridge
    R = QR*FT; z = Z(QD[0][1]); f_ = o4[6:]; f_ = f_+[(-a, b) for a, b in reversed(f_) if a > 1e-6]; shield(B, side(O([(13.8, 58.6), (14.8, 56.9)]), 1)+f_+side(O([(13.8, 58.6), (14.8, 56.9)]), -1), S4-.1, S4+1.4, every=1.4); seat4(B, 0, S4, z); lockers(B, 0, S4, z, R, 8, pi*.62, pi*1.38, .7, .62)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; w = side(O(D3F[:6]), sg)
        # flag bags along the after edge of her signal bridge, her signalmen's lamps and glasses
        flagbag(B, sg*21.6*FT, S3, Z(65.7), 2.6); signal12(B, sg*26.0*FT, S3, Z(64.7), sg*pi/2, 1.25); light36(B, sg*24.0*FT, S3, Z(64.3), sg*pi/2, .1, .3); lines_on(B, [(sg*9.8*FT, Z(66.2)), (sg*13.2*FT, Z(66.2))], S3, every=1.3); lines_on(B, [(sg*16.4*FT, Z(66.2)), (sg*26.8*FT, Z(66.2))], S3, every=1.4); light_shield(B, side(O([(26.9, 66.25), (28.4, 65.4), (28.0, 64.4), (26.8, 64.0), (15.8, 63.4)]), sg), S3, 1.2)
        lines_on(B, [(sg*18.3*FT, Z(57.0)), (sg*18.3*FT, Z(55.1)), (sg*13.2*FT, Z(55.1))], S3, every=1.3); pelorus(B, sg*16.4*FT, S3, Z(55.9)) if False else ready_box(B, sg*16.0*FT, S3, Z(55.8), 1.1, .85, .5, 0)
        B.stairs((sg*11.0*FT, S3, Z(64.9)), (sg*11.0*FT, S4, Z(62.8)), .62); B.stairs((sg*10.6*FT, S4, Z(62.6)), (sg*10.6*FT, S5, Z(64.6)), .6)
        for f in (64.6, 62.0, 59.6): bracket(B, (sg*8.8*FT, Z(f)), (sg*(12.4 if f > 63 else 14.6)*FT, Z(f)), S4-.1, 1.0, .06)
        lines_on(B, [(sg*x*.985, z_) for x, z_ in o4[0:5]], S4, every=1.4); lookout(B, sg*12.4*FT, S4, Z(59.8), sg*1.2); lookout(B, sg*12.6*FT, S4, Z(61.0), sg*pi/2); ready_box(B, sg*7.6*FT, S4, Z(58.0), 1.0, .85, .5, 0) if False else None
        # the light directors abreast them, up on their posts from her superstructure's roof
        x, zz, vv = sg*20.6*FT, Z(63.3), y(77.4); B.lathe([(.3, S3-vv), (.3, -.6), (.9, -.08)], x, vv, zz, 'y', 16, 'grey'); tub(B, x, vv, zz, .95, 1.05, n=22, floor=.08); mk51(B, x, vv, zz, sg*pi/2); B.push(T(x, 0, zz) @ RY(-sg*pi/2)); B.rungs(0, S3+.3, vv-.1, .3, 'z+', .36, .33, .1); B.pop()
    B.box(1.1, .75, .55, 0, S3+.4, Z(65.7), .03, 'grey')


def nav_bridge(out):
    B = P('Navigating_Bridge'); out.append(B); deck_plate(B, M(D5), S5, .1); v = S5+1.45; h = [(9.2, 65.2), (9.2, 60.8), (9.2, 59.9), (8.4, 59.0), (6.4, 58.7)]; q = O(h); house(B, mirror(q), S5, S6-.03, lip=.03)
    doors(B, q[0], q[1], S5+.15, (.3, .74), .7, 1.55); ports(B, q[0], q[1], v, (.1, .5, .9), .17)
    # her pilothouse: windows close together round its face, each under its visor
    F_ = q[1:]; F_ = F_+[(-a, b) for a, b in reversed(F_)]
    for (ax, az), (bx, bz) in zip(F_, F_[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.72)); w = math.atan2(bz-az, -(bx-ax))
        for i in range(n): t = (i+.5)/n; B.push(T(lerp(ax, bx, t), v+.12, lerp(az, bz, t)) @ RY(w)); W = min(.56, l/n-.12); B.cube(W+.1, .66, .04, 0, 0, .012, 'grey'); B.cube(W, .54, .03, 0, 0, .026, 'glass'); B.cube(W+.12, .035, .17, 0, .36, .07, 'grey'); B.beam((-W*.2, -.2, .05), (W*.16, .16, .05), .015, .012, 'dark'); B.pop()
    o = O(D5); s = o[1:]; full = s+[(-x, z) for x, z in reversed(s)]; shield(B, full, S5-.1, S5+1.26, every=1.1); g = o[3:]; g = g+[(-x, z) for x, z in reversed(g)]
    B.tube([(x*.997, S5+1.9, z) for x, z in g], .032, 6, 'grey')                                                           # glass over the screen's fore part
    for (ax, az), (bx, bz) in zip(g, g[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.95)); yaw = math.atan2(bz-az, -(bx-ax))
        for i in range(n): x, z = lerp(ax, bx, (i+.5)/n)*.997, lerp(az, bz, (i+.5)/n); B.push(T(x, S5+1.58, z) @ RY(yaw)); B.cube(l/n-.1, .54, .024, 0, 0, 0, 'glass'); B.cube(l/n-.02, .05, .05, 0, -.3, 0, 'grey'); B.pop(); e = (lerp(ax, bx, i/n)*.997, lerp(az, bz, i/n)); B.tube([(e[0], S5+1.24, e[1]), (e[0], S5+1.9, e[1])], .028, 5, 'grey')
    lines_on(B, [(-12.0*FT*.985, Z(65.6)), (-7.4*FT, Z(65.6))], S5, every=1.3); lines_on(B, [(7.4*FT, Z(65.6)), (12.0*FT*.985, Z(65.6))], S5, every=1.3)
    for sg in (1, -1):
        lines_on(B, [(sg*12.0*FT*.985, Z(64.6)), (sg*12.0*FT*.985, Z(62.7))], S5+1.26, h=.01, wires=1) if False else None
        pelorus(B, sg*13.2*FT, S5, Z(61.4)); [bracket(B, (sg*9.0*FT, Z(f)), (sg*(11.8 if f > 63 else 14.4)*FT, Z(f)), S5-.1, .9, .05) for f in (64.8, 63.2, 61.4)]; signal12(B, sg*10.9*FT, S5, Z(63.6), sg*pi/2, 1.25)
        # the walkway out to her side directors, on its struts
        a, b = Vector((sg*11.6*FT, S5-.06, Z(65.6))), Vector((sg*18.0*FT, y(83.4), Z(69.6))); u = (b-a); n_ = Vector((u.z, 0, -u.x)).normalized()*.42
        B.add([tuple(a+n_), tuple(a-n_), tuple(b-n_), tuple(b+n_), *(tuple(p-Vector((0, .07, 0))) for p in (a+n_, a-n_, b-n_, b+n_))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (1, 5, 6, 2), (0, 4, 5, 1), (3, 2, 6, 7)], 'grey')
        for e in (1, -1): stanchions(B, [tuple(a+n_*e*.95), tuple(b+n_*e*.95)], every=1.5)
        [B.beam(tuple(a+n_*e-Vector((0, .1, 0))), tuple(b+n_*e-Vector((0, .1, 0))), .06, .16, 'grey') for e in (.9, -.9)]
        B.stairs((sg*10.6*FT, S5, Z(63.0)), (sg*10.6*FT, S6, Z(65.0)), .56) if False else B.rungs(sg*9.2*FT, S5+.3, S6+.1, Z(64.7), 'x+' if sg > 0 else 'x-', .42, .33, .11)
    # her side directors, each on its drum over a tall tube and two struts
    for sg in (1, -1):
        x, z, vd = sg*19.6*FT, Z(70.9), y(82.6); B.tube([(x, S2, z), (x, vd-1.0, z)], .42, 20, 'grey'); B.lathe([(.42, -1.5), (1.45, -.5), (1.5, -.3), (1.5, 0), (0, 0)], x, vd, z, 'y', 40, 'grey'); [B.tube([(sg*27.7*FT, S2, Z(f)), (x+sg*.3, vd-1.3, Z(70.9)+(.3 if f < 70 else -.3))], .13, 10, 'grey') for f in (73.1, 68.4)]; B.lathe([(.75, 0), (.75, .06), (.46, .12)], x, S2, z, 'y', 20, 'grey')
        mk37(B, x, vd, z); mk22(B, x+sg*1.85, vd+3.95, z-.1); B.beam((x+sg*.95, vd+3.97, z-.35), (x+sg*1.85, vd+3.97, z-.3), .09, .09, 'grey')
        w = ring_of(x, z, 2.1, n=26); B.prism(w, vd-.42, vd-.34, 'grey', top=False); B.prism(w, vd-.341, vd-.338, 'deck', bottom=False); g_ = D(60); a0 = (-pi/2+g_/2 if sg > 0 else pi/2+g_/2); lines_on(B, ring_of(x, z, 2.02, a0, a0+2*pi-g_, 18), vd-.34, h=.95, wires=2, every=1.3)
        x2, z2, v2 = sg*28.4*FT, Z(69.2), vd-.34; tub(B, x2, v2, z2, 1.0, 1.05, n=22, floor=.08); mk51(B, x2, v2, z2, sg*pi/2); B.prism(side([(19.6*FT+1.6, Z(70.9)-.4), (28.0*FT, z2-.6), (28.0*FT, z2+.6), (19.6*FT+1.4, Z(70.9)+1.2)], sg), v2-.075, v2-.01, 'grey'); B.rod((x2-sg*.3, v2-.08, z2), (x+sg*.35, v2-1.9, z+.2), .06, 7, 'grey')
        B.push(T(x, 0, z) @ RY(-sg*pi/2)); B.rungs(0, S2+.4, vd-1.4, .42, 'z+', .38, .33, .1); B.pop()


def control(out):
    """Her forward air defence station, main battery control over it, and her forward director on its tower."""
    B = P('Fire_Control'); out.append(B); deck_plate(B, M(D6), S6, .1); o = O(D6); s = o[1:]; shield(B, s+[(-x, z) for x, z in reversed(s)], S6-.1, S6+1.3, every=1.1); v = S6+1.4
    h = [(6.0, 65.6), (6.0, 59.8), (3.8, 58.9)]; q = O(h); house(B, mirror(q), S6, S7-.03, lip=.03); dress(B, q, v, door=((0, .16), (0, .6)), sill=S6+.15, every=1.6, least=.9); [B.port(s_*.55, v, Z(58.9)+.005, 'z+', .15) for s_ in (1, -1)]
    # the flared deflector round her air defence station's face, as her photographs show it
    f = o[3:]; f = f+[(-x, z) for x, z in reversed(f)]
    for (ax, az), (bx, bz) in zip(f, f[1:]):
        l = math.dist((ax, az), (bx, bz)); nx, nz = (bz-az)/l, -(bx-ax)/l; V_ = [(ax, S6+1.12, az), (bx, S6+1.12, bz), (bx+nx*.5, S6+1.62, bz+nz*.5), (ax+nx*.5, S6+1.62, az+nz*.5)]; B.add(V_+[(a-nx*.03, b+.03, c-nz*.03) for a, b, c in V_], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7)], 'grey'); n = max(1, round(l/.8)); [B.beam((lerp(ax, bx, (i+.5)/n)+nx*.02, S6+1.0, lerp(az, bz, (i+.5)/n)+nz*.02), (lerp(ax, bx, (i+.5)/n)+nx*.46, S6+1.56, lerp(az, bz, (i+.5)/n)+nz*.46), .03, .08, 'grey') for i in range(n)]; B.tube([V_[3], V_[2]], .025, 5, 'grey')
    lines_on(B, [(9.4*FT, Z(63.6)), (9.4*FT, Z(66.9)), (6.0*FT, Z(66.9))], S6, every=1.4); lines_on(B, [(-9.4*FT, Z(63.6)), (-9.4*FT, Z(66.9)), (-6.0*FT, Z(66.9))], S6, every=1.4)
    d7 = M(D7); deck_plate(B, d7, S7, .1); o7 = O(D7); s = o7[1:]; shield(B, s+[(-x, z) for x, z in reversed(s)], S7-.1, S7+1.25, every=1.1)
    for sg in (1, -1):
        for f_, a in ((60.2, .6), (61.6, 1.2)): lookout(B, sg*10.6*FT, S6, Z(f_), sg*a)
        for f_, a in ((63.3, 1.5), (62.3, 1.0)): lookout(B, sg*8.6*FT, S7, Z(f_), sg*a)
        [bracket(B, (sg*6.0*FT, Z(f_)), (sg*(9.2 if f_ > 63 else 13.0)*FT, Z(f_)), S6-.1, .9, .05) for f_ in (65.6, 62.0, 60.0)]; [bracket(B, (sg*6.0*FT, Z(f_)), (sg*9.0*FT, Z(f_)), S7-.1, .8, .05) for f_ in (65.0, 63.4)]; pelorus(B, sg*3.4*FT, S6, Z(58.1)); B.rungs(sg*6.0*FT, S6+.3, S7+.1, Z(64.6), 'x+' if sg > 0 else 'x-', .4, .33, .11)
        # her battle lanterns, her wind instruments out on their arms
        B.rod((sg*11.0*FT, S7+1.2, Z(64.0)), (sg*13.4*FT, S7+2.0, Z(64.2)), .03, 6, 'grey'); B.lathe([(.05, 0), (.05, .4), (.12, .42), (.12, .48), (0, .5)], sg*13.4*FT, S7+1.95, Z(64.2), 'y', 10, 'dark')
    vd = y(107.0); zd = Z(61.0); tube_house(B, zd, S7, vd, 4.55*FT, rings=(S7+1.2,), door=pi*.9, rungs=2.2, ports_=((.7, S7+1.5), (-.7, S7+1.5))); mk37(B, 0, vd, zd); mk22(B, -1.85, vd+3.95, zd-.1); B.beam((-.95, vd+3.97, zd-.35), (-1.85, vd+3.97, zd-.3), .09, .09, 'grey')


# ---- her funnel and her tripods -----------------------------------------------------------------------------------------------
YF, YA = y(125.0), y(94.2); ZF, ZA = Z(64.8), Z(79.2)


def funnel(out):
    A = P('Funnel'); out.append(A); hw, hl = 7.9*FT, (72.35-66.7)/2*1.2192; zc = Z(69.52); o = [(x, zc+q) for x, q in oval(hw, hl, 44, .3)]; T0 = y(104.4); A.prism(o, S2-.03, T0, 'grey', bottom=False, top=False); A.prism(o, T0-.001, T0+.001, 'grey', bottom=False)
    for v in (S2+.05, S3+.2, S4+.3, y(85.6), y(92.4), y(98.6), T0-.03): A.tube([(x*1.004, v, zc+(z-zc)*1.004) for x, z in o], .035 if v < T0-.1 else .07, 5, 'grey', closed=True)
    zs = stack(A, Z(70.55), 6.6*FT, 6.2*FT, T0-.02, y(124.6), .06, 1.55, cap=.75, sq=.2)
    skirt(A, [(x, z) for x, z in o if x > 0], T0+.02, .0) if False else None; lines_on(A, [(x*.93, zc+(z-zc)*.93) for x, z in o+[o[0]]], T0, h=.95, wires=2, every=1.35)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; intake(A, (hw, zc-1.6), (hw, zc+1.6), y(73.0), y(79.6), 3, 2, (sg,)); intake(A, (hw, zc-1.3), (hw, zc+1.3), y(93.4), y(97.4), 3, 1, (sg,))
        A.rungs(sg*hw, S2+.3, T0+.2, zc-2.1, X, .42, .34, .13)
        for e, r in ((2.05, .11), (-2.5, .13)): zz = zc+e; w = hw*.94; A.tube([(sg*(w+r), S2+.2, zz), (sg*(w+r), T0-.6, zz), (sg*(w-.35), T0+.4, zz*1.0), (sg*(w-.45), y(121.0), zz-.35)], r, 9, 'grey'); [A.cube(.14, .06, r*2+.12, sg*(w+.03), y(h), zz, 'grey') for h in (66, 74, 82, 90, 98)]
        A.tube([(sg*.5, T0, Z(72.0)), (sg*.5, y(121.4), Z(72.62)), (sg*.5, y(123.0), Z(72.7))], .12, 9, 'grey')
        B_ = side([(1.2, Z(66.5)), (1.2, Z(65.9)), (4.2*FT, Z(65.9)), (4.2*FT, Z(66.5))], sg)
    A.lathe([(.09, 0), (.09, .3), (.16, .42), (.2, .95), (.13, 1.1), (0, 1.12)], .85, T0+.9, Z(67.5), 'y', 14, 'brass'); A.lathe([(.07, 0), (.07, .3), (.12, .4), (.15, .8), (.1, .92), (0, .94)], -.85, T0+.9, Z(67.5), 'y', 14, 'brass'); [A.rod((s*.85, T0, Z(67.5)), (s*.85, T0+.95, Z(67.5)), .05, 7, 'grey') for s in (1, -1)]


def outrigger(M_, v, z, hy, r):
    """The latticed arm either side of a control top that carries her halyards."""
    for q in (-1, 1):
        t = (q*hy, v, z); [M_.rod((q*r*.75, v, z+e*r*.68), t, .05, 7, 'grey') for e in (-1, 1)]; M_.rod((q*r*.9, v-1.5, z), (q*(hy-.6), v-.06, z), .045, 6, 'grey'); M_.rod((q*r, v+.02, z), t, .035, 5, 'grey')
        for k in (.3, .55, .78): a = lerp(r*.75, hy, k); w = (1-k)*r*.68; M_.rod((q*a, v, z-w), (q*a, v, z+w), .03, 5, 'grey'); M_.rod((q*a, v, z), (q*a, lerp(v-1.5, v, k), z), .028, 5, 'grey')
        for k in (.42, .62, .8, .95): M_.box(.06, .14, .06, q*lerp(r, hy, k), v-.12, z, .01, 'dark')
        M_.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (.08, .29), (0, .33)], q*hy*.98, v+.05, z, 'y', 12, 'glass'); M_.lathe([(.04, 0), (.04, .6), (.07, .62), (.07, .8), (0, .84)], q*hy*.72, v+.03, z, 'y', 9, 'dark')


def masts(out):
    M_ = P('Foremast'); out.append(M_); top = Vector((0, YF+.1, ZF))
    legs = [((0, S7-.05, Z(63.95)), (0, YF+.1, Z(64.6)), .4), ((8.0*FT*2.06, S2, Z(68.9)), (1.45*FT, YF+.1, Z(65.2)), .4), ((-8.0*FT*2.06, S2, Z(68.9)), (-1.45*FT, YF+.1, Z(65.2)), .4)]
    for a, b, r in legs: M_.tube([a, tuple(Vector(a).lerp(Vector(b), .5)), b], r, 20, 'grey'); [M_.lathe([(r+.03, -.06), (r+.03, .06)], *Vector(a).lerp(Vector(b), t), 'y', 20, 'grey') for t in ((.25, .5, .75) if a[0] else (.5,))]; a[0] and M_.lathe([(r+.3, 0), (r+.3, .05), (r+.04, .16)], *a, 'y', 22, 'grey')
    M_.rungs(0, S7+.3, YF-.2, Z(64.3)+.42, 'z+', .4, .34, .1)
    # her searchlights on their platform behind it
    vl = y(110.2); half = [(4.6, 68.8), (7.0, 68.9), (9.6, 68.6), (11.4, 67.7), (9.8, 66.75), (7.6, 66.4), (3.2, 65.6), (1.6, 64.9)]; o = O(half); deck_plate(M_, mirror(o), vl, .09); s = o[:6]; shield(M_, s, vl-.09, vl+.75, every=1.1); shield(M_, side(s, -1), vl-.09, vl+.75, every=1.1); lines_on(M_, [(4.4*FT, Z(68.75)), (-4.4*FT, Z(68.75))], vl, h=.95, wires=2, every=1.2)
    for sg in (1, -1): LAMPS.append((sg*7.8*FT, vl+.02, Z(67.7), sg)); [M_.rod((sg*w*FT, vl-.09, Z(f)), (sg*3.4*FT, vl-2.0, Z(66.6)), .055, 7, 'grey') for w, f in ((9.6, 67.2), (8.0, 68.6))]; lines_on(M_, [(sg*a*.98, b) for a, b in o[5:8]], vl, h=.95, wires=2, every=1.2)
    control_top(M_, 0, YF, ZF, 1.95); outrigger(M_, YF+1.55, ZF, 7.6, 1.95); us.radar_mk3(M_, 0, YF+4.3, ZF+.1)
    # the platform that stands out abaft it: the air search set, and the surface set on its pole
    vp = YF+3.98; p_ = mirror([(1.5, ZF-1.5), (1.75, Z(66.6)), (1.2, Z(68.9)), (.5, Z(70.0))]); deck_plate(M_, p_[::1], vp, .09, 'dark'); lines_on(M_, [(a*.94, b) for a, b in [(1.7, Z(66.4)), (1.2, Z(68.9)), (.5, Z(69.9)), (-.5, Z(69.9)), (-1.2, Z(68.9)), (-1.7, Z(66.4))]], vp, h=.9, wires=2, every=1.0)
    for sg in (1, -1): M_.rod((sg*1.1, vp-.09, Z(68.7)), (sg*1.35, YF+1.6, ZF-1.35), .06, 7, 'grey'); M_.beam((sg*1.0, vp-.12, ZF-1.2), (sg*.5, vp-.12, Z(69.8)), .07, .14, 'grey')
    radar_sk(M_, 0, vp+.02, Z(67.3), 4.5); zp = Z(69.45); pole(M_, (0, vp, zp), (0, y(166.2), zp), table([(vp, .17), (y(166.2), .1)])); radar_sg(M_, 0, y(166.2), zp, 0); [M_.rod((sg*.5, vp, zp+.9), (0, vp+3.0, zp), .035, 5, 'grey') for sg in (1, -1)]
    v = vp+.5
    while v < y(165.0): M_.tube([(-.17, v, zp-.1), (-.17, v, zp-.26), (.17, v, zp-.26), (.17, v, zp-.1)], .013, 4, 'rail'); v += .36
    # her mainmast: the same again, shorter
    N = P('Mainmast'); out.append(N)
    for a, b, r in (((0, S2, Z(79.9)), (0, YA+.1, Z(79.5)), .36), ((8.8*FT, S2, Z(76.7)), (1.35*FT, YA+.1, Z(78.75)), .36), ((-8.8*FT, S2, Z(76.7)), (-1.35*FT, YA+.1, Z(78.75)), .36)): N.tube([a, tuple(Vector(a).lerp(Vector(b), .5)), b], r, 20, 'grey'); N.lathe([(r+.26, 0), (r+.26, .05), (r+.04, .15)], *a, 'y', 22, 'grey')
    control_top(N, 0, YA, ZA, 1.95, yaw=pi); outrigger(N, YA+1.55, ZA, 7.6, 1.95); us.radar_mk3(N, 0, YA+4.3, ZA)
    vp = YA+3.98; p_ = mirror([(1.5, ZA+1.3), (1.15, Z(77.4)), (.6, Z(76.7))]); deck_plate(N, p_[::-1], vp, .09, 'dark'); lines_on(N, [(1.35, ZA+1.75), (1.1, Z(77.4)), (.55, Z(76.75)), (-.55, Z(76.75)), (-1.1, Z(77.4)), (-1.35, ZA+1.75)], vp, h=.9, wires=2, every=1.0); [N.rod((sg*.8, vp-.09, Z(77.2)), (sg*1.35, YA+1.6, ZA+1.35), .055, 7, 'grey') for sg in (1, -1)]
    zp = Z(77.3); pole(N, (0, vp, zp), (0, y(138.4), zp), table([(vp, .19), (y(138.4), .1)])); [N.rod((sg*.6, vp, zp+e), (0, y(126.0), zp), .05, 6, 'grey') for sg in (1, -1) for e in (.4,)]; N.rod((0, vp, zp-.7), (0, y(126.0), zp), .05, 6, 'grey'); radar_sg(N, 0, y(138.4), zp, 2.6)
    N.rod((0, y(118.0), zp-.1), (0, y(121.0), Z(80.4)), .05, 7, 'grey'); N.rod((0, y(128), zp), (0, y(120.8), Z(80.2)), .013, 4, 'rail')                                 # her gaff


# ---- her after superstructure ------------------------------------------------------------------------------------------------------
def after_house(out):
    B = P('After_House'); out.append(B); h = [(6.2, 92.0), (6.2, 76.4)]; q = O(h); house(B, mirror(q), S2, S3-.03, lip=.03); dress(B, q, S2+1.45, door=((0, .12), (0, .4), (0, .62), (0, .9)), sill=S2+.15, every=1.7); [B.door(s*.9, S2+.15, Z(92.0), 'z-', .7, 1.58) for s in (1,)]; [B.port(s*1.0, S2+1.45, Z(76.4)+.005, 'z+', .16) for s in (1, -1)]
    d = [(6.4, 92.1), (6.4, 87.5), (9.2, 87.4), (9.2, 77.0), (3.0, 76.9), (2.6, 74.9), (1.6, 74.3)]; deck_plate(B, M(d), S3, .1); od = O(d)
    # the quad on her centreline aft
    z = Z(QD[4][1]); R = QR*FT; w = ring_of(0, z, R, n=44); deck_plate(B, w, S3+.012, .13); g = D(56); shield(B, ring_of(0, z, R, pi+g/2, 3*pi-g/2, 40), S3-.12, S3+1.45, every=1.4); lockers(B, 0, S3+.012, z, R, 11, pi+g/2+.1, 3*pi-g/2-.1, .7, .62); seat4(B, 0, S3+.005, z)
    for a in (.5, 1.2, 1.95, 2.65): [bracket(B, (sg*6.1*FT, z-1.0*math.cos(a)*2.2), (sg*R*.95*math.sin(a), z-R*.95*math.cos(a)), S3-.12, 1.3, .06) for sg in (1, -1) if R*.95*math.sin(a) > 6.1*FT]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        # the rooms the quads abreast her mainmast stand on
        o = side(O([(13.8, 85.0), (26.6, 85.0), (26.6, 82.0), (24.4, 81.0), (13.8, 81.0)]), sg); B.prism(o, S2-.02, S3-.1, 'grey', bottom=False, top=False); B.tube([(a, S2+.04, b) for a, b in o], .045, 5, 'grey', closed=True); B.door(sg*13.8*FT, S2+.15, Z(83.0), 'x-' if sg > 0 else 'x+', .7, 1.55); B.door(sg*20*FT, S2+.15, Z(81.0), 'z+', .7, 1.55); B.port(sg*(26.6*FT+.004), S2+1.45, Z(83.6), X, .17); [B.port(sg*w_*FT, S2+1.45, Z(85.0)-.004, 'z-', .17) for w_ in (17.4, 22.8)]
        x, z = sg*QD[3][0]*FT, Z(QD[3][1]); wing_quad(B, x, z, S3-.02, QR*FT, (-pi/2, D(48)), n=11, h=1.45); B.prism(side(O([(9.2, 84.2), (12.2, 84.2), (12.2, 82.6), (9.2, 82.6)]), sg), S3-.1, S3-.012, 'grey', top=False); B.prism(side(O([(9.2, 84.2), (12.2, 84.2), (12.2, 82.6), (9.2, 82.6)]), sg), S3-.013, S3-.01, 'deck', bottom=False)
        for a in (.4, pi/2, 2.75): bracket(B, (sg*(26.6 if a == pi/2 else 21.6)*FT, z-(0 if a == pi/2 else 1.7)*math.copysign(1, math.cos(a))), (x+sg*QR*FT*.96*math.sin(a), z-QR*FT*.96*math.cos(a)), S3-.14, 1.2, .06)
        lines_on(B, [(sg*9.0*FT, Z(87.2)), (sg*9.0*FT, Z(84.4))], S3, every=1.3); lines_on(B, [(sg*9.0*FT, Z(82.4)), (sg*9.0*FT, Z(77.2)), (sg*3.0*FT, Z(77.1)), (sg*2.5*FT, Z(74.9)), (sg*1.5*FT, Z(74.45))], S3, every=1.4); [bracket(B, (sg*6.2*FT, Z(f)), (sg*9.0*FT, Z(f)), S3-.1, .7, .05) for f in (86.4, 80.6, 78.4)]
        # the galleries of light guns either side her after house and at its end
        light_shield(B, side(O([(6.8, 96.6), (12.6, 96.2), (15.6, 95.0), (16.0, 93.4), (16.0, 88.6), (13.4, 87.9)]), sg), S2, 1.2)
        for i in (11, 12, 13): x_, z_ = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(B, x_, S2, z_)
        for f in (88.9, 93.0): ready_box(B, sg*7.8*FT, S2, Z(f), 1.1, .85, .5, sg*pi/2)
        B.stairs((sg*8.0*FT, S2, Z(77.6)), (sg*8.0*FT, S3, Z(79.9)), .56) if False else B.rungs(sg*6.2*FT, S2+.3, S3+.1, Z(86.8), X, .42, .33, .11); B.stairs((sg*17.4*FT, S2, Z(77.2)), (sg*11.0*FT, S3, Z(77.4)), .6) if False else None
        t_ = side(O([(9.6, 79.2), (14.8, 79.2), (14.8, 76.6), (9.6, 76.6)]), sg); house(B, t_, S2, S2+1.55, lip=.02); louvre(B, sg*12.2*FT, S2+.8, Z(76.6), 'z+', 1.1, .9)
        # her net floats, stowed on edge along her after house
        netbasket(B, sg*7.6*FT, S3, Z(80.2), 2.6, .6, .7, 0)
    lines_on(B, [(-6.4*FT, Z(96.55)), (6.4*FT, Z(96.55))], S2, every=1.4)
    B.lathe([(.3, 0), (.3, .06), (.2, .12), (.19, .95), (.3, 1.05), (.33, 1.22), (.2, 1.42), (0, 1.46)], 0, S3, Z(75.1), 'y', 22, 'grey'); [B.lathe([(0, -.15), (.11, -.1), (.15, 0), (.11, .1), (0, .15)], s_*.44, S3+1.15, Z(75.1), 'y', 12, 'dark') for s_ in (-1, 1)]


def after(out):
    B = P('After_Control'); out.append(B); h = [(6.0, 86.6), (6.0, 77.1)]; q = O(h); house(B, mirror(q), S3+.0, A4-.03, lip=.03); dress(B, q, S3+1.3, door=((0, .2), (0, .7)), sill=S3+.15, every=1.7)
    d = [(3.6, 87.6), (6.4, 87.0), (6.4, 84.5), (10.4, 83.1), (10.4, 80.2), (14.8, 79.9), (14.8, 78.0), (10.4, 77.9), (10.4, 77.1), (6.0, 76.8)]; deck_plate(B, M(d), A4, .1); od = O(d); s = od[:9]; shield(B, s, A4-.1, A4+1.28, every=1.1); shield(B, side(s, -1), A4-.1, A4+1.28, every=1.1); lines_on(B, [(3.5*FT, Z(87.55)), (-3.5*FT, Z(87.55))], A4, every=1.2)
    c = [(9.8, 79.9), (9.8, 77.6), (5.6, 77.2)]; qc = O(c); house(B, mirror(qc), A4, A5-.03, lip=.03); doors(B, (9.8*FT, Z(79.9)), (9.8*FT, Z(77.6)), A4+.15, (.3,), .66, 1.5)
    for (ax, az), (bx, bz) in zip(qc[0:2]+[], qc[1:]+[]):                                 # the slits her second conning station looks out by
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.9)); w = math.atan2(bz-az, -(bx-ax))
        for i in range(n):
            t = (i+.5)/n
            if l > 2.5 and t < .5: continue
            for sg in (1, -1): B.push(T(sg*lerp(ax, bx, t), A4+1.5, lerp(az, bz, t)) @ RY(sg*w)); B.box(.6, .22, .1, 0, 0, .02, .02, 'grey'); B.cube(.48, .1, .03, 0, 0, .075, 'black'); B.pop()
    for x in (-.9, 0, .9): B.push(T(x, A4+1.5, Z(77.2))); B.box(.6, .22, .1, 0, 0, .02, .02, 'grey'); B.cube(.48, .1, .03, 0, 0, .075, 'black'); B.pop()
    # her after lamps over it, one out on either beam
    half = [(6.0, 80.55), (11.0, 80.55), (14.6, 80.1), (16.2, 79.2), (15.2, 78.2), (12.0, 77.75), (6.0, 77.7)]; o = O(half); deck_plate(B, mirror(o), A5, .09); shield(B, mirror(o), A5-.09, A5+.95, every=1.1, closed=True)
    for sg in (1, -1):
        LAMPS.append((sg*12.4*FT, A5+.02, Z(79.15), sg)); [bracket(B, (sg*9.8*FT, Z(f)), (sg*15.6*FT, Z(f)), A5-.09, 1.1, .06) for f in (79.6, 78.6)]
        lookout(B, sg*8.2*FT, A4, Z(82.6), sg*2.0); lookout(B, sg*8.2*FT, A4, Z(81.4), sg*pi/2); [bracket(B, (sg*6.0*FT, Z(f)), (sg*(10.2 if f > 80 else 14.6)*FT, Z(f)), A4-.1, 1.0, .05) for f in (82.4, 81.0, 79.4, 78.4)]; pelorus(B, sg*12.8*FT, A4, Z(79.0)); B.rungs(sg*6.0*FT, S3+.3, A4+.1, Z(84.9), 'x+' if sg > 0 else 'x-', .42, .33, .11)
    # her after director and the light one behind it
    vd, zd = y(80.6), Z(83.4); B.lathe([(1.62, A4-vd), (1.62, -.2), (1.56, 0), (0, 0)], 0, vd, zd, 'y', 44, 'grey'); mk37(B, 0, vd, zd); mk22(B, 1.85, vd+3.95, zd-.1); B.beam((.95, vd+3.97, zd-.35), (1.85, vd+3.97, zd-.3), .09, .09, 'grey')
    zt = Z(86.5); tub(B, 0, A4+.5, zt, 1.0, 1.05, n=22, floor=.52); mk51(B, 0, A4+.5, zt, pi)


def boats(out):
    B = P('Boats'); out.append(B)
    for sg in (1, -1):
        x, z = sg*20.6*FT, Z(94.2); v = MD(x, z)+.72; B.whaleboat(x, v, z, 7.92, 2.24, 1.05, yaw=0, cover=sg < 0, gripes=(-2.3, 2.3)); [B.side([(z+e-.12, v-.72), (z+e+.12, v-.72), (z+e+.12, v+.18), (z+e-.12, v+.18)], 1.5, x, mat='wood') for e in (-1.9, 1.9)]
        # the kingpost and its boom by the break of her forecastle
        x, z = sg*33.6*FT, Z(88.9); v = MD(x, z); h = y(76.0); B.lathe([(.4, 0), (.4, .08), (.24, .2), (.2, h-v-.5), (.16, h-v), (0, h-v)], x, v, z, 'y', 18, 'grey'); B.lathe([(.26, 0), (.26, .18), (0, .2)], x, h-.2, z, 'y', 14, 'dark'); a = Vector((x, v+1.1, z-.2)); e = Vector((sg*25.0*FT, v+1.7, Z(98.6))); B.tube([a, a.lerp(e, .5), e], .12, 10, 'grey'); B.rod((x, h-.1, z), e, .016, 4, 'rail'); B.rod(tuple(e), (e.x, v+.05, e.z), .06, 7, 'grey')
        for q in (-1.3, 1.3): B.rod((x, h-.4, z), (x+sg*.0+q, S3-.4 if False else v+.05, z+1.9 if q > 0 else z-1.9), .014, 4, 'rail') if False else None
        # punts and rafts lashed to her after house and her deck
        us.raft_flat(B, sg*17.6*FT, MD(5, Z(90))+.24, Z(89.6), 1.7, 3.0, .2); us.raft_flat(B, sg*17.6*FT, MD(5, Z(90))+.66, Z(89.6), 1.7, 3.0, .2)


# ---- her waist and her quarterdeck -------------------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F); K_.lines(F, 92.6, 96.8, 1.7); K_.lines(F, 104.2, 121.6, 1.7); K_.lines(F, 125.8, 139.6, 1.6); KU.lines(F, 78.6, 85.0, 1.6) if False else None
    KU.lines(F, 52.0, 60.0, 1.6); K_.gear(F, (95.4, 107.4, 118.6, 129.4, 137.0), (97.6, 109.6, 125.2, 134.4), (), nets=(115.0, 121.0), rafts=())
    for sg in (1, -1):
        # the light guns along her waist behind their screens
        o = side(O([(38.6, 91.6), (45.0, 91.6), (45.4, 90.6), (45.6, 87.8)]), sg); light_shield(F, o, MD, 1.25); [oerlikon_seat(F, sg*OE[i][0]*FT, MD(OE[i][0]*FT, Z(OE[i][1])), Z(OE[i][1])) for i in (14, 15)]; [ready_box(F, sg*38.2*FT, MD(11.6, Z(f)), Z(f), 1.2, .85, .5, sg*pi/2) for f in (88.2, 90.0)]
        o = side(O([(27.4, 103.2), (30.4, 103.6), (33.2, 103.4), (34.0, 102.8), (34.0, 97.8), (33.2, 97.1), (30.4, 96.9), (27.4, 97.3)]), sg); light_shield(F, o, MD, 1.25); [oerlikon_seat(F, sg*OE[i][0]*FT, MD(OE[i][0]*FT, Z(OE[i][1])), Z(OE[i][1])) for i in (16, 17, 18)]; [ready_box(F, sg*26.4*FT, MD(8, Z(f)), Z(f), 1.2, .85, .5, sg*pi/2) for f in (99.2, 101.4)]
        x, z = sg*21.6*FT, Z(105.0); v = MD(x, z); F.box(1.6, .5, 1.6, x, v+.27, z, .04, 'grey'); F.box(.7, .7, .9, x-sg*.3, v+.8, z, .05, 'grey'); F.cyl(.26, 2.5, x+sg*.35, v+.86, z, 'z', 16, .02, 'grey'); [F.lathe([(.38, 0), (.38, .06), (.26, .08)], x+sg*.35, v+.86, z+e*1.26, 'z' if e > 0 else '-z', 16, 'grey') for e in (-1, 1)]
        for f, w, r, hh in ((105.7, 11.6, .5, 1.2), (119.8, 13.4, .5, 1.15), (122.8, 14.0, .42, 1.0), (96.6, 9.0, .42, 1.1), (108.6, 26.0, .45, 1.1), (97.4, 38.0, .45, 1.1)): mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        hatch(F, sg*18.0*FT, MD(5.4, Z(98.6)), Z(98.8), 1.0, 1.7, open_=False); hatch(F, sg*7.4*FT, MD(2.2, Z(123.8)), Z(123.8), .95, 1.7); hosereel(F, sg*36.6*FT, MD(11, Z(94.6)), Z(94.6), sg*pi/2, .44, .7); F.locker(sg*24.0*FT, MD(7, Z(110.6)), Z(110.6), 1.7, 1.0, .6, sg*pi/2, 'grey'); F.locker(sg*37.0*FT, MD(11, Z(106.6)), Z(106.8), 1.5, .95, .6, sg*pi/2, 'grey')
        F.box(1.2, .9, .8, sg*18.4*FT, MD(5.6, Z(114.8))+.46, Z(114.8), .04, 'grey')
    K_.barbette(F, 101.5, TT[2][1], 4.66); K_.barbette(F, 112.6, TT[3][1], 4.78); [(F.push(T(0, 0, Z(101.5)) @ RY(s*1.9)), F.rungs(0, MD(4, Z(101.5))+.3, TT[2][1]-.3, 4.67, 'z+', .42, .33, .11), F.pop()) for s in (1, -1)]


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        i = 19; x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(F, x, MD(x, z), z); light_shield(F, side(O([(20.4, 124.8), (25.0, 125.1), (29.4, 124.4), (30.6, 123.4), (29.6, 122.4), (25.4, 121.4)]), sg), MD, 1.2); ready_box(F, sg*21.4*FT, MD(6.4, Z(122.4)), Z(122.4), 1.2, .85, .5, sg*2.4)
        i = 20; x, z = sg*OE[i][0]*FT, Z(OE[i][1]); v = at(*OE[i][:3]); F.lathe([(1.5, -.55), (1.5, 0), (0, 0)], x, v, z, 'y', 32, 'grey'); F.lathe([(1.45, .003), (0, .003)], x, v, z, 'y', 32, 'deck'); oerlikon_seat(F, x, v, z); g = D(100); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); light_shield(F, ring_of(x, z, 1.5, a0, a0+2*pi-g, 22), v, 1.15); ready_box(F, sg*5.6*FT, MD(1.7, Z(140.0)), Z(140.0), 1.1, .85, .5, 0); bracket(F, (sg*(ME(z)-.1), z), (x+sg*1.35, z), v-.3, .8, .06) if ME(z) < abs(x)+1.3 else None
        for f, w, r, hh in ((128.4, 10.0, .42, 1.0), (136.4, 6.4, .36, .95)): mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        bitt(F, sg*8.4*FT, MD(2.5, Z(139.0)), Z(138.6), -sg*.5, .17, .6, .85); F.box(1.3, .95, .7, sg*13.0*FT, MD(4, Z(132.6))+.49, Z(132.6), .04, 'grey')
    # the turntable of her catapult
    x, z = 0, Z(131.6); v = MD(0, z); F.lathe([(1.75, -.1), (1.75, .1), (1.6, .14), (1.6, .2), (0, .2)], x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.68, x, v+.1, z, r=.03); hatch(F, 0, MD(0, Z(119.2)), Z(119.4), .9, 1.0)
    # its jib swung out over her quarter: laid forward it went through the tail of the scout on her catapult
    stern_crane(F, 0, MD(0, Z(142.6))+.05, Z(142.6), 2.2, 5.4, 8.6)
    o = [(ME(Z(f))-.12, Z(f)) for f in (143.0, 143.7, 144.1)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.4)
    a = Z(143.9); F.tube([(0, MD(0, a), a), (0, MD(0, a)+4.8, a-.9)], .055, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, MD(0, a)+4.8, a-.9, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); vf, va = YF+1.6, YA+1.6
    for q in (-1, 1):
        for x0, x1 in ((6.4, 6.4), (4.0, 4.0)):
            A, B = Vector((q*x0, vf, ZF)), Vector((q*x1, va, ZA)); n = 10; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.35*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.07, .93): c = A+(B-A)*t-Vector((0, 4*.35*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        for t in (.42, .56, .7, .84): w.rod((q*7.6*t, vf-.1, ZF), (q*(5.6+1.2*t), S3+.98, Z(65.9)), .008, 3, 'rail')
        for t in (.5, .7, .9): w.rod((q*7.6*t, va-.1, ZA), (q*(2.0+t), A5+.9, Z(78.0)), .008, 3, 'rail') if False else None
        w.rod((q*1.6, YF+.6, ZF+1.0), (q*11.0*FT, S7+1.2, Z(63.8)), .016, 4, 'rail')
