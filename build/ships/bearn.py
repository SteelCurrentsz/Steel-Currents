"""Steel Currents: Naval Battles. The carrier Béarn as she was in the winter of 1939-40: a battleship's
hull carried up to a flight deck, a tall island standing out over her starboard side on the great
rounded chamber where her funnel's smoke was cooled, eight 155 mm in drums at her corners, six 75 mm
high-angle guns, eight single 37 mm and six twin 13.2 mm along her galleries.

Off the photographs taken of her: Le Havre in July 1928, her starboard side from close by, on a big
glass plate, where every platform of her island, the grilles, the pillars at her bow and the boats can
be counted and measured against her men; her whole side in 1935, as she came out of her refit; and
from the air, her deck and her port side. Her sizes, her lifts and what guns she had are as published.
Her lines are in bearn_lines.py. Metres: x to port, z ahead of her middle, y over her waterline. The
game lays her flight deck's planking, her lifts and her hangar's insides itself."""
from marine import *
from hullform import FT
from bearn_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import marine as mn
from usn_battleship import side
from usn_cruiser import raft_flat
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; Z = lambda f: F0-f; hf = lambda v: (v+T0)/FT
FD, GAL, AD, SHELF, UP, QT, AS = 16.4, 14.45, 11.8, 8.85, 7.7, 4.6, 12.4          # flight deck; the walk along it; the deck of her 75 mm forward; the shelf of her 155 mm; her upper deck; quarterdeck; the after sponsons
KF, KA, SL = Z(20), Z(160), .0787                                                  # where her flight deck begins to slope down to its ends, and how steeply
def FDY(z): return FD-SL*max(0, z-KF, KA-z)
E_ = [(-1.3, 2.6), (1, 3.7), (5, 5.8), (12, 8.6), (20, 10.3), (60.3, 10.3), (61.6, 13.3), (152, 13.3), (180.3, 6.4)]
E = table(E_)                                                                      # her flight deck's half-breadth at a frame
F_A, F_B = -1.3, 180.3
LIFTS = [(6.0, 46.6, 54.6), (7.5, 91.5, 101.5), (7.5, 133.5, 148.5)]                 # half-breadth, frames
def W(z): return L.half(z, 7.0)                                                     # her side, carried straight up
def IN(z): return min(W(z)-.95, 12.35)                                              # the wall of the walk
def G(z): return max(W(z)+2.1, E(fr(z))+.9)                                         # its outer edge
XC = -17.55; BR = FD+.02                                                            # the middle line of her island; its deck

KINDS = mn.KINDS
SEATS = []
M155 = [(8.4, 33.5, SHELF, .25), (9.5, 40.9, SHELF, .25), (5.55, 163.6, QT, 2.6), (3.4, 171.2, QT, 2.9)]
M75 = [(12.35, 50.4, AD, 1.2), (12.45, 57.0, AD, 1.2), (11.85, 163.2, AS, 1.9)]
M37 = {1: [109.5, 118.6, 131.0, 147.0], -1: [109.5, 118.6, 131.0, 147.0]}
def tubx(z): return G(z)+.62
M13 = {1: [(None, 71.0, GAL, 1.4), (None, 101.0, GAL, 1.6), (12.95, 157.0, AS, 1.7)], -1: [(-1, 95.9, BR, 1.9), (None, 103.0, GAL, 1.6), (12.95, 157.0, AS, 1.7)]}
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, f, v, a) in enumerate(M155): SEATS.append(('d155f', f'Drum_{s}{i+1}', sg*x, v+.03, Z(f), sg*a))
    for i, (x, f, v, a) in enumerate(M75): SEATS.append(('h75f', f'Seventyfive_{s}{i+1}', sg*x, v+.03, Z(f), sg*a))
    for i, f in enumerate(M37[sg]): SEATS.append(('aa37s', f'Single37_{s}{i+1}', sg*tubx(Z(f)), GAL+.53, Z(f), sg*1.57))
    for i, (x, f, v, a) in enumerate(M13[sg]): SEATS.append(('aa13t', f'Twin13_{s}{i+1}', -20.45 if x == -1 else sg*(x or tubx(Z(f))), v+(.53 if x is None else .03), Z(f), sg*a))

SHEET = {'main': ['d155f'], 'piece': 'main', 'sec': ['h75f'], 'names': ['P1', 'P2', 'P3', 'P4', 'S1', 'S2', 'S3', 'S4'], 'aa': [
    ('aa37s', '37 mm/50 Modèle 1925', 37, .8, 3000, 'aa37', (-.26, 1.4), ['Her eight single 37 mm, in tubs along her galleries.']),
    ('aa13t', '13.2 mm Hotchkiss twin', 13.2, .12, 1500, 'aa13', (-.17, 1.5), ['Six twin 13.2 mm Hotchkiss: along her galleries, abaft her island and at her quarters.'])]}
FIT = dict(seed=41, dense=1.2, bridges=('Island', 'Bridge', 'Open_Bridge'))
VIEWS = {'bow': ((-86, 24, 168), (0, 8, 58), 32), 'bowp': ((76, 26, 168), (0, 8, 60), 32), 'quarter': ((-86, 32, -170), (0, 8, -58), 32), 'port': ((240, 18, 0), (0, 10, 0), 44), 'stbd': ((-240, 18, 0), (0, 12, 0), 44), 'top': ((0, 268, 0), (0, 0, .01), 42),
         'island': ((-56, 30, 50), (XC, 22, 12), 42), 'islandp': ((22, 34, 44), (XC, 23, 14), 42), 'islanda': ((-50, 32, -26), (XC, 22, 10), 42), 'chamber': ((-58, 9, 38), (-18, 9, 12), 42), 'bridge': ((-34, 27, 40), (XC, 23, 21), 36), 'bridgetop': ((-32, 38, 34), (XC, 27, 19), 36),
         'fcsl': ((22, 13, 104), (0, 9, 66), 46), 'guns': ((-40, 15, 72), (-9, 10, 50), 42), 'gunsp': ((40, 18, 24), (11, 11, 42), 44), 'side': ((46, 12, -10), (13, 9, -34), 50), 'sides': ((-46, 12, -8), (-13, 9, -30), 50), 'stern': ((30, 16, -124), (0, 8, -80), 38), 'sterns': ((-34, 9, -112), (-3, 8, -78), 40), 'under': ((36, -14, -116), (0, -3, -70), 34)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32); H.crease = 40; out.append(H); dk(top, lambda z: 'wood' if z > 60 else 'deck'); dk(low, lambda z: 'wood')
    LAMPS.clear()
    underwater(out); on_side(out); flight_deck(out); forecastle(out); fore_house(out); upperworks(out); gallery(out); chamber(out); island(out); bridge(out); open_bridge(out); funnel(out); mast_(out); cranes(out); boats(out); after_guns(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'d155f': 30})


def skin(p, sg, lo, hi, mat='grey', n=1, th=.05):
    """Plating stretched between a foot and a head line, both (x to her side, y, z) running aft: its outside, and its back."""
    m = len(lo); V, F = [], []
    for d in (0, th):
        o = len(V); V += [(sg*(lerp(a[0], b[0], k/n)-d), lerp(a[1], b[1], k/n), lerp(a[2], b[2], k/n)) for k in range(n+1) for a, b in zip(lo, hi)]
        for k in range(n):
            for i in range(m-1): q = (o+k*m+i, o+k*m+i+1, o+(k+1)*m+i+1, o+(k+1)*m+i); F.append(q[::-1] if (sg > 0) == (not d) else q)
    p.add(V, F, mat)


def on(sg, z, v, X):
    """A place on her side or a wall that follows it: `X(z, v)` its half-breadth; its outside is +z."""
    dz = (X(z+.4, v)-X(z-.4, v))/.8; dy = (X(z, v+.2)-X(z, v-.2))/.4; return T(sg*X(z, v), v, z) @ RY(sg*(pi/2-math.atan(dz))) @ RX(math.atan(dy))


XH = lambda z, v: L.half(z, min(v, 7.0))                                             # her hull and the side carried up over it
def sc(p, sg, z, v, r=.16, X=XH): p.push(on(sg, z, v, X)); p.port(0, 0, 0, 'z+', r); p.pop()
def dr(p, sg, z, v, X, w=.72, h=1.65): p.push(on(sg, z, v, X)); p.door(0, 0, .0, 'z+', w, h); p.pop()
def run_(a, b, step): n = max(1, round(abs(b-a)/step)); return [lerp(a, b, i/n) for i in range(n+1)]
def strake(F, sg, z0, z1, v, r=.05, step=2.5, out=.0, mat='grey', X=XH): F.tube([(sg*(X(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in run_(z0, z1, step)], r, 6, mat)


# ---- below her waterline ------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(6.6, -40.0, -6.0, 7.4, -61.5, -5.9, ((-60.0, 4.2, 7.3), (-51.0, 5.4, 7.6)), 5.5), q(2.9, -53.0, -6.6, 2.9, -72.0, -6.3, ((-70.4, 1.0, 4.2),), 6.5)])
    rudder(K, [(-9.0, -75.6), (-6.5, -75.3), (-4.2, -75.2), (-2.4, -75.3)], [(-9.0, -81.8), (-5.4, -82.6), (-2.0, -82.8)], .75); K.lathe([(.46, -3.4), (.46, -1.4)], 0, 0, -77.4, 'y', 20, 'hull')
    bilge_keel(K, L, -34, 34, y=lambda z: -7.6+.7*(z/36)**2, d=.9)


# ---- on her side ---------------------------------------------------------------------------------------------------------------
TRUNKS = [(84.6, .42, 1.6), (92.5, .8, 1.9), (104, .42, 2.0), (112, 1.5, 2.7), (127, .42, 2.1), (137, .5, 2.2), (148, 1.2, 2.5), (24.5, .4, 2.3), (31.5, .4, 2.3), (43, 1.7, 2.6), (47.5, .45, 2.2), (53.5, .9, 2.6), (64, .4, 2.2)]
def on_side(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F)
    F.tube([(0, h-T0, Z(L.stem(h/FT))+.02) for h in (6.7, 7.8, 9, 10.6, 11.6, 13, 14.6, 16, 17.3)], .08, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), L.sheer_at(z)+.012, z) for z in run_(89.3, Z(28.4), 1.5)], .06, 6, 'grey'); F.tube([(sg*(L.half(z, QT)+.012), QT+.012, z) for z in run_(-71.2, -86.2, 1.0)], .06, 6, 'grey')
        strake(F, sg, 87.6, -80, 2.35, .035, 3); strake(F, sg, 86, -71, lambda z: 5.05, .022, 3); strake(F, sg, 60, -70.8, 7.66, .05, 2.5)                       # the head of her belt, the laps of her plating, the angle where her side is carried up
        for f in run_(6, 158, 4.0): strake_v(F, sg, Z(f)+(.6 if int(f) % 3 else 0), 2.5, 7.4)
        # the rows of her scuttles
        for i in range(60):
            f = 8.6+2.62*i
            if f < 172 and i % 11 != 6 and not (sg < 0 and 66 < f < 98): sc(F, sg, Z(f), 6.35) if f < 160 else None
            if i % 9 != 4 and f < 168: sc(F, sg, Z(f)-1.1, 3.55, .15)
        for i in range(44):
            f = 62.6+2.24*i
            if f < 159 and i % 8 != 5 and not (sg < 0 and f < 98.4): sc(F, sg, Z(f), 9.7)
            if f < 159 and i % 6 != 3 and not (sg < 0 and f < 98.4): sc(F, sg, Z(f)-.7, 12.55)
        for f in (47.4, 49.6, 51.9, 54.6, 57.4, 59.8): sc(F, sg, Z(f), 9.45)
        for f in (161.8, 163.9, 165.6, 167.4, 169.2, 170.8): sc(F, sg, Z(f), 3.3, .15)
        # the discharges of her pumps and condensers: flat trunks up her belt, dark round their mouths
        for f, w, h in TRUNKS:
            z = Z(f); v0, v1 = -.5, h; X = lambda e, v: L.half(z+e, v); R = [[(sg*(X(e, v)+o), v, z+e) for e in (-w/2, 0, w/2)] for v, o in ((v0, .02), (v0+.35, .085), (v1-.1, .085), (v1, .02))]
            F.add([p for r in R for p in r], [(3*i+j, 3*i+j+1, 3*i+j+4, 3*i+j+3)[::-1 if sg > 0 else 1] for i in range(3) for j in range(2)], 'dark'); F.tube([R[0][0], R[1][0], R[2][0], R[2][2], R[1][2], R[0][2]], .035, 5, 'grey')
        # rungs up her side, the pipes down it, her degaussing cable
        for f in (12.6, 60.7, 103.6, 124.6, 150.6): v, h1 = 1.2, (7.2 if f < 30 else 14.2); F.tube([], .01, 4) if False else None; [F.tube([(sg*(XH(Z(f), a)-.02), a, Z(f)-.2), (sg*(XH(Z(f), a)+.11), a, Z(f)-.2), (sg*(XH(Z(f), a)+.11), a, Z(f)+.2), (sg*(XH(Z(f), a)-.02), a, Z(f)+.2)], .016, 4, 'rail') for a in run_(v, h1, .38)]
        for f in (18, 36, 46.2, 62.0, 100.4, 106.4, 121.0, 128.5, 142.6, 155.0): z = Z(f); h = 7.0 if f < 46 else 13.9; F.tube([(sg*(XH(z, h)-.05), h, z), (sg*(XH(z, h)+.11), h-.07, z), (sg*(XH(z, 7)+.11), 7.0, z), (sg*(XH(z, 2.9)+.1), 2.9, z)], .055, 6, 'grey')
        strake(F, sg, 84, -70.6, 7.15, .05, 2.5, .045)
        for f in (26, 44, 70, 105, 118, 133, 146) if sg > 0 else (26, 44, 105, 118, 133, 146): z = Z(f); F.push(on(sg, z, 4.3, XH)); F.box(.26, .5, .16, 0, 0, .03, .04, 'grey'); F.cube(.13, .15, .06, -.05, 0, .11, 'dark'); F.pop()                                           # mooring staples
        # the boom of her paravanes, stowed along her side under the forward guns; a boat boom aft
        for f0, f1, v in ((29.6, 41.8, 6.95), (136, 149, 5.6)):
            q_ = [(sg*(XH(Z(f), v)+.26), v, Z(f)) for f in run_(f0, f1, 1.6)]; F.tube(q_, .13, 10, 'smooth' if f0 < 50 else 'wood'); [F.box(.5, .12, .2, q_[k][0]-sg*.14, v-.17, q_[k][2], .02, 'grey') for k in (1, len(q_)//2, -2)]
            for k in (0, -1): F.lathe([(.17, -.1), (.17, .1), (0, .1)], *q_[k], 'z', 12, 'grey')
        # her accommodation ladder, triced up abaft amidships
        z0, z1 = Z(123.4), Z(115.6); x = sg*(XH(z0, 6)+.55); F.stairs((x, 5.1, z0), (x, 5.75, z1), .82); [F.beam((sg*(XH(z0, 6)-.1), 4.95, e), (x+sg*.46, 5.05, e), .09, .12, 'grey') for e in (z0-.6, (z0+z1)/2, z1+.6)]; F.box(1.05, .08, 1.4, x, 5.95, z1+.9, .02, 'grey')
        # her bowers in their great rounded pipes
        for f, v in ((6.2, 5.35), (10.4, 5.15)): bower(F, sg, Z(f), v, stowed=not (f < 8 and sg < 0))
    z = Z(-.05); F.lathe([(.34, 0), (.34, .5), (.2, .56), (.2, 0)], 0, 7.95, z-.1, 'z', 18, 'grey')


def strake_v(F, sg, z, v0, v1): F.tube([(sg*(XH(z, v)+.0), v, z) for v in run_(v0, v1, .9)], .02, 4, 'grey')


def bower(F, sg, z, v, stowed=True):
    """A bower hove home against the thick rolled lip of its hawse."""
    F.push(on(sg, z, v, XH)); R, r = .95, .36; F.lathe([(R+r*math.cos(a), .06+r*.95*math.sin(a)) for a in [lerp(-.5, pi+.35, i/12) for i in range(13)]], seg=34, mat='grey'); F.lathe([(R-r+.06, .1), (0, .02)], seg=26, mat='black')
    F.beam((0, .15, .1), (0, -1.1, .52), .3, .3, 'dark'); F.side([(.24, -1.62), (.82, -1.55), (.84, -1.05), (.22, -.95)], 1.5, 0, mat='dark')
    for q in (-1, 1): F.plate([(-.27, 0), (.27, 0), (.24, .95), (0, 1.5), (-.24, .95)], .15, m=T(q*.62, -1.3, .66) @ RZ(-q*.16) @ RX(.1), c=.012, mat='dark')
    F.pop()


# ---- her flight deck: its plate (the game takes it up and lays its own over the outline), its edges, what carries its ends ----------------------
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); F = P('Deck_Edges'); out.append(F); Q = P('Deck_Girders'); out.append(Q); U = lambda z: FDY(z)-.42
    def plate(p, y_, mat, inset, grow, upw):
        fs = {f for f, _ in E_}|{20.0, 160.0}
        for _, a, b in LIFTS: fs |= {a-grow*.3, b+grow*.3}
        fs = sorted(fs|set(run_(F_A, F_B, 4.0)))
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((h for h, u, v in LIFTS if u-grow*.3 < c < v+grow*.3), None); ea, eb = E(a+1e-4)-inset, E(b-1e-4)-inset
            for lo, hi in ((-1, 1),) if hole is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, e: k*e if k in (-1, 1) else -(hole+grow) if k == 'a' else hole+grow
                V = [(X(lo, ea), y_(Z(a)), Z(a)), (X(hi, ea), y_(Z(a)), Z(a)), (X(hi, eb), y_(Z(b)), Z(b)), (X(lo, eb), y_(Z(b)), Z(b))]; p.add(V, [(3, 2, 1, 0) if upw else (0, 1, 2, 3)], mat)
    plate(D_, FDY, 'deck', 0, 0, True); plate(Q, U, 'dark', .25, .7, False)
    fs = sorted({f for f, _ in E_}|{20.0, 160.0}|set(run_(F_A, F_B, 3.0)))
    for sg in (1, -1):
        o = [(sg*E(f), Z(f)) for f in fs if not (sg < 0 and 64.2 < f < 97.4)]; cut = [i for i, (x, z) in enumerate(o) if i and o[i-1][1]-z > 20]; parts_ = [o[:cut[0]], o[cut[0]:]] if cut else [o]
        for o in parts_:
            q = o[::-1] if sg > 0 else o; F.wall(q, lambda x, z: U(z)-.1, lambda x, z: FDY(z)-.004, .06, 'grey'); F.tube([(x+sg*.05, FDY(z)-.09, z) for x, z in o], .075, 6, 'grey'); F.tube([(x+sg*.03, U(z)-.05, z) for x, z in o], .05, 5, 'grey')
        for f in run_(3, 178, 2.9):                                      # scuppers, the lamps along her edge
            if sg < 0 and 63.5 < f < 98.4: continue
            x, z = sg*E(f), Z(f); F.cube(.08, .14, .4, x+sg*.03, FDY(z)-.3, z, 'dark'); F.box(.12, .12, .2, x+sg*.1, FDY(z)-.19, z-1.3, .02, 'grey')
        # the nets at her edge forward and aft, triced out on their stanchions
        for f0, f1 in ((14, 60), (154, 176)):
            q_ = run_(f0, f1, 2.4); A = [(sg*(E(f)+.06), FDY(Z(f))-.24, Z(f)) for f in q_]; B = [(sg*(E(f)+1.05), FDY(Z(f))-.02, Z(f)) for f in q_]; [F.rod(a, b, .028, 5, 'grey') for a, b in zip(A, B)]; F.tube(B, .022, 5, 'rail'); [F.tube([tuple(lerp(u, w, t) for u, w in zip(a, b)) for a, b in zip(A, B)], .012, 4, 'rail') for t in (.3, .53, .76)]
            for i in range(len(q_)-1): [F.rod(tuple(lerp(u, w, k/5) for u, w in zip(A[i], A[i+1])), tuple(lerp(u, w, k/5) for u, w in zip(B[i], B[i+1])), .007, 3, 'rail') for k in range(1, 5)]
        # her wireless masts, lowered along her edge for flying
        for f0, f1 in ((22.5, 34.5), (165, 153.6)): a, b = [(sg*(E(f)+.4), FDY(Z(f))-.5, Z(f)) for f in (f0, f1)]; a = (a[0], a[1], a[2]); b = (sg*max(abs(a[0]), abs(b[0])), b[1], b[2]); us.pole(F, a, b, table([(min(a[1], b[1])-9, .16), (max(a[1], b[1])+9, .16)]), 12) if False else F.tube([a, tuple(lerp(u, w, .5) for u, w in zip(a, b)), b], .13, 10, 'grey'); F.box(.5, .5, .6, a[0]-sg*.1, a[1], a[2], .05, 'grey'); [F.beam((sg*(E(lerp(f0, f1, t))-.1), lerp(a[1], b[1], t)-.12, lerp(a[2], b[2], t)), (lerp(a[0], b[0], t)+sg*.2, lerp(a[1], b[1], t)-.12, lerp(a[2], b[2], t)), .08, .12, 'grey') for t in (.35, .7, .97)]
    # her ends: a rounded lip across them
    for f, d in ((F_A, 1), (F_B, -1)):
        w, z = E(f), Z(f); y0 = FDY(z); R = [(y0-.62*(1-math.cos(a)), z+d*.5*math.sin(a)) for a in [pi/2*i/6 for i in range(7)]]; V = [(s*w, y, q) for y, q in R for s in (-1, 1)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]; F.add(V, FF[::1] if d < 0 else [k[::-1] for k in FF], 'grey')
        F.add([(x, y-.04, q-d*.03) for x, y, q in V], FF if d > 0 else [k[::-1] for k in FF], 'grey'); F.tube([(-w, R[-1][0], R[-1][1]), (w, R[-1][0], R[-1][1])], .06, 6, 'grey'); [F.side([(z, y0-.44), (z+d*.44, y0-.55), (z, y0-.95)], .06, lerp(-w+.2, w-.2, i/6), mat='grey') for i in range(7)]
        for sg in (1, -1): F.tube([(sg*w, y, q) for y, q in R], .04, 5, 'grey'); F.side([(z, y0-.95)]+[(q, y) for y, q in R[::-1]], .05, sg*(w-.03), mat='grey')
    # the beams and lattice girders one sees from under her, forward and aft
    for f in run_(1.0, 35, 1.7)+run_(161.6, 179.4, 1.7):
        z = Z(f); u = U(z); a = E(f)-.3; d = .5 if min(abs(f-q) for q in PIL) > .8 else .95; Q.slab(-a, a, u-d, u+.02, z-.03, z+.03, 'grey'); Q.slab(-a, a, u-d-.05, u-d, z-.13, z+.13, 'grey')
    for x in (-7.2, -3.6, 0, 3.6, 7.2):
        for f0, f1 in ((-1, 35.6), (160.8, 180.0)):
            q_ = [f for f in run_(f0, f1, 1.5) if E(f) > abs(x)+.3]; [Q.beam((x, U(Z(a))-.22, Z(a)), (x, U(Z(b))-.22, Z(b)), .06, .42, 'grey') for a, b in zip(q_, q_[1:])]
    for f in run_(37, 60, 2.3):                                           # knees out from her hangar's wall to her deck's edge forward
        for sg in (1, -1): z = Z(f); Q.front([(sg*(HW(f)-.05), U(z)), (sg*(E(f)-.15), U(z)), (sg*(E(f)-.15), U(z)-.25), (sg*(HW(f)-.05), U(z)-1.0)][::sg], .07, z, mat='grey')


# ---- her forecastle, open under the fore end of her flight deck on its pillars --------------------------------------------------------------
PIL = (6.6, 10.8, 16.6, 23.2); PX = {f: ME(Z(f))-1.05 for f in PIL}
def arch(p, a, b, rise, drop, r=.07):
    """A lattice bracket curving from a pillar (a: its place, `drop` under the girder) up to the girder at b: two flanges and the web between."""
    A, B = Vector(a), Vector(b); n = 8; O = [Vector((lerp(A.x, B.x, math.sin(t)), A.y-drop*(1-1)+(-drop)*(math.cos(t)) , lerp(A.z, B.z, math.sin(t)))) for t in [pi/2*i/n for i in range(n+1)]]
    O = [Vector((lerp(A.x, B.x, 1-math.cos(t)), A.y-drop*(1-math.sin(t)), lerp(A.z, B.z, 1-math.cos(t)))) for t in [pi/2*i/n for i in range(n+1)]]; p.tube([tuple(q) for q in O], r, 6, 'grey')
    for k, i in ((.0, 3), (.28, 5)): p.rod((lerp(A.x, B.x, k), A.y, lerp(A.z, B.z, k)), tuple(O[i]), r*.8, 6, 'grey')
    p.rod((A.x, A.y-drop*.5, A.z), tuple(O[3]), r*.7, 6, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); v = lambda x, z: MD(x, z); U = lambda z: FDY(z)-.42
    for sg in (1, -1):
        for i, f in enumerate(PIL):
            x, z = PX[f], Z(f); r = .36; F.tube([(sg*x, v(x, z)-.05, z), (sg*x, U(z)-.9, z)], r, 22, 'grey'); F.lathe([(r+.3, 0), (r+.3, .06), (r+.04, .34)], sg*x, v(x, z)-.01, z, 'y', 22, 'grey'); [F.lathe([(r+.01, 0), (r+.05, .03), (r+.05, .12), (r+.01, .15)], sg*x, h, z, 'y', 22, 'grey') for h in (v(x, z)+2.5, U(z)-1.3)]
            for k in range(8): a = 2*pi*k/8; F.push(T(sg*x, v(x, z), z) @ RY(a)); F.side([(r, 0), (r+.26, 0), (r, .62)], .03, 0, mat='grey'); F.pop()
            F.box(1.1, .1, 1.1, sg*x, U(z)-.94, z, .02, 'grey')
            nx = Z(PIL[i+1]) if i+1 < len(PIL) else Z(28.5); xn = PX[PIL[i+1]] if i+1 < len(PIL) else PX[f]+1.3; t = .5; mid = (sg*lerp(x, xn, t), U((z+nx)/2)-.5, (z+nx)/2)
            arch(F, (sg*x, U(z)-.62, z-.3), mid, 0, 2.3); arch(F, (sg*xn, U(nx)-.62, nx+.3), mid, 0, 2.3) if i+1 < len(PIL) else None
            F.beam((sg*x, U(z)-.5, z), (sg*xn, U(nx)-.5, nx), .1, .6, 'grey'); arch(F, (sg*(x-.3), U(z)-.62, z), (sg*(x*.34), U(z)-.72, z), 0, 2.0, .06)
        x, z = PX[PIL[0]], Z(PIL[0]); arch(F, (sg*x, U(z)-.62, z+.3), (sg*2.0, U(Z(1.2))-.5, Z(1.2)), 0, 2.6); F.tube([(sg*x, v(x, z)+2.6, z+.2), (sg*1.9, U(Z(-.6))-.3, Z(-.6))], .1, 10, 'grey')
        # her chains out of the hawses, over their stoppers to the capstans; the pipes, the wheels that work them
        for fh, xh, fc, xc in ((6.0, 1.5, 15.2, 1.5), (10.2, 2.7, 19.6, 2.3)):
            a, b = (sg*xh, Z(fh)), (sg*xc, Z(fc)+1.05); n = 22; g_ = lambda t: (lerp(a[0], b[0], t), lerp(a[1], b[1], t)); F.cable([(g_(i/n)[0], v(*g_(i/n))+.12, g_(i/n)[1]) for i in range(n+1)]+[(b[0], v(b[0], b[1])+.5, b[1]-.5)], .082); F.lathe([(.58, 0), (.58, .16), (.4, .29), (.26, .29), (.26, .02), (0, .02)], a[0], v(*a), a[1]+.1, 'y', 24, 'grey')
            for t in (.2, .42, .64): x, z = g_(t); F.box(.46, .32, .95, x, v(x, z)+.18, z, .04, 'grey'); F.beam((x, v(x, z)+.3, z), (x, v(x, z)+.62, z-.38), .08, .08, 'dark')
            x, z = sg*xc, Z(fc); h = v(x, z); F.lathe([(.98, -.03), (.98, .08), (.8, .13), (.66, .24), (.48, .38), (.44, .76), (.5, 1.02), (.7, 1.16), (.7, 1.28), (.56, 1.4), (0, 1.42)], x, h, z, 'y', 34, 'grey'); [F.beam((x+.47*math.cos(e), h+.34, z+.47*math.sin(e)), (x+.52*math.cos(e), h+1.0, z+.52*math.sin(e)), .075, .075, 'grey') for e in [2*pi*i/8 for i in range(8)]]
            F.lathe([(.14, 0), (.1, .8), (0, .82)], x+sg*1.35, h, z, 'y', 12, 'grey'); F.handwheel(.27, x+sg*1.35, h+.92, z, ax='y', mat='dark', knob=False)
        for f in (2.4, 5.0, 9.0, 13.6, 19.8, 26.0): z = Z(f); e = ME(z); chock(F, sg*(e-.24), v(e, z), z, sg*math.atan2(ME(z-.4)-ME(z+.4), .8), 1.15, .46)
        for f in (3.6, 11.9, 21.4): z = Z(f); e = ME(z)-1.2; bitt(F, sg*e, v(e, z), z, sg*math.atan2(ME(z-.4)-ME(z+.4), .8), .19, .66, .95)
        lines_on(F, side([(ME(Z(f))-.12, Z(f)) for f in run_(28.0, 1.0, 2.6)], sg), lambda x, z: v(x, z)-.01, every=1.9)
        mushroom(F, sg*3.4, v(3.4, Z(13)), Z(13.2), .4, 1.05); mushroom(F, sg*5.0, v(5, Z(20)), Z(19.6), .42, 1.1); mushroom(F, sg*3.4, v(3, Z(25)), Z(25.4), .44, 1.15); cowl(F, sg*5.6, v(5.6, Z(25)), Z(25.0), 0, .34, 1.7); hosereel(F, sg*6.6, v(6.6, Z(22)), Z(20.4), sg*pi/2, .44, .7); ready_box(F, sg*4.2, v(4, Z(27.6)), Z(27.7), 1.3, .9, .55, 0)
        F.box(1.2, .8, .7, sg*1.9, v(1.9, Z(24))+.41, Z(23.8), .05, 'grey')
    for f, w, l in ((4.2, .9, 1.2), (12.4, .95, 1.4), (17.4, 1.0, 1.5), (22.6, 1.0, 1.4), (26.4, .95, 1.3)): hatch(F, 0, v(0, Z(f)), Z(f), w, l)
    lines_on(F, [(1.0, Z(.6)), (0, Z(.12)), (-1.0, Z(.6))], lambda x, z: v(x, z)-.01, every=1.2)
    z = Z(1.4); F.tube([(0, v(0, z), z), (0, U(Z(1.4))-.6, z)], .055, 8, 'grey')                                                                    # her jackstaff, shipped under the lip
    z = Z(20.8); h = v(0, z); F.box(1.5, 1.3, 1.6, 0, h+.66, z, .06, 'grey'); F.cyl(.36, 1.9, 0, h+1.5, z, 'x', 22, .03, 'dark'); [F.lathe([(.46, -.05), (.46, .05), (0, .05)], q*.98, h+1.5, z, 'x', 20, 'grey') for q in (-1, 1)]           # the winch of her forward lift's stores


# ---- the house under the fore end of her hangar: her 155 mm on their shelves, her 75 mm on the deck over them --------------------------------------------
IW = lambda f: lerp(5.75, 7.1, (f-33.5)/(40.9-33.5))                                    # the wall behind the drums
AO = lambda f: IW(f)+1.95 if f <= 45.7 else W(Z(f))+1.55                                 # the edge of the deck over them
HX, HN = 9.4, 6.9                                                                       # her hangar's wall abreast her 75 mm, and the narrower house before it
HW = lambda f: HN if f < 45.6 else HX
def fore_house(out):
    A = P('Fore_House'); out.append(A); f0, f1, f2 = 28.5, 45.6, 61.5; g_ = lambda f: Z(f); UPv = lambda f: L.sheer_at(Z(f))-.03
    x0, x1 = IW(f0), IW(f1)
    A.front([(-x0, UPv(f0)), (x0, UPv(f0)), (x0, AD-.02), (-x0, AD-.02)], .06, Z(f0), mat='grey')                  # its face
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; wall = lambda z, v: IW(fr(z))+.004
        A.wall(side([(IW(f), Z(f)) for f in (f1, f0)], sg), SHELF-.02, AD-.02, .05)
        # the shelf: its plate, its face to her side, its fore end
        o = [(IW(f)-.05, Z(f)) for f in (f1, f0)]; e = [(W(Z(f))+.0, Z(f)) for f in run_(f0+.4, f1, 1.6)]; q = side([(IW(f1)-.05, Z(f1))]+e[::-1]+[(IW(f0)-.05, Z(f0+.4))], sg)
        for a, b in zip(e, e[1:]): A.prism(side([(IW(fr(b[1]))-.05, b[1]), b, a, (IW(fr(a[1]))-.05, a[1])], sg), SHELF-.08, SHELF, 'deck', bottom=False)
        lo = [(x, UPv(fr(z))-.06, z) for x, z in e]; hi = [(x+.0, SHELF, z) for x, z in e]; skin(A, sg, lo, hi); A.tube([(sg*(x+.01), SHELF-.03, z) for x, _, z in lo], .06, 6, 'grey')
        a, b = IW(f0)-.02, e[0][0]; A.front([(sg*a, UPv(f0)), (sg*b, UPv(f0)), (sg*b, SHELF), (sg*a, SHELF)][::sg], .06, Z(f0+.4), mat='grey'); A.stairs((sg*(b-1.2), UPv(f0), Z(f0)+1.5), (sg*(b-1.2), SHELF, Z(f0)-.3), .7)
        lines_on(A, [(sg*(b-.1), Z(f0+.45)), (sg*(b-1.7), Z(f0+.45))][::1], SHELF, every=1.2)
        for x, f, vv, _ in M155[:2]: A.lathe([(2.3, -.02), (2.3, .014), (0, .014)], sg*x, SHELF, Z(f), 'y', 48, 'grey')
        for f in (30.0, 37.2, 44.6): A.push(on(sg, Z(f), SHELF+.14, wall)); A.door(0, 0, 0, 'z+', .72, 1.6); A.pop()
        for f in (31.4, 35.6, 38.6, 43.2): sc(A, sg, Z(f), 10.75, .17, wall)
        A.tube([(sg*(IW(f)+.01), SHELF+.05, Z(f)) for f in (f0, f1)], .04, 5, 'grey')
        # abaft them her side goes up to the deck of her 75 mm; the bulkhead that closes the shelf, its ladder
        zz = run_(f1, f2, 1.6); lo = [(W(Z(f)), UPv(f)-.02, Z(f)) for f in zz]; hi = [(W(Z(f)), AD-.05, Z(f)) for f in zz]; skin(A, sg, lo, hi)
        a, b = IW(f1), W(Z(f1)); A.front([(sg*a, SHELF-.05), (sg*b, SHELF-.05), (sg*b, AD-.05), (sg*a, AD-.05)][::sg], .06, Z(f1), mat='grey'); A.rungs(sg*(b-.75), SHELF+.3, AD+.05, Z(f1)+.03, 'z+', .42, .33, .11); A.push(T(sg*(a+1.5), SHELF+.14, Z(f1)+.035)); A.door(0, 0, 0, 'z+', .72, 1.6); A.pop()
        # the deck over them, its rail; the sponson its after half swells out into, rounded under
        for a, b in zip(run_(f0, f1, 1.9), run_(f0, f1, 1.9)[1:]): A.prism(side([(-.01, Z(b)), (AO(b), Z(b)), (AO(a), Z(a)), (-.01, Z(a))], sg), AD-.09, AD, 'grey', top=False); A.prism(side([(-.01, Z(b)), (AO(b), Z(b)), (AO(a), Z(a)), (-.01, Z(a))], sg), AD-.001, AD+.002, 'deck', bottom=False)
        sp = [(W(Z(f))+k, f) for f, k in ((61.5, 1.55), (60, 1.55), (57, 1.55), (54, 1.55), (51, 1.55), (48.6, 1.5), (47.1, 1.15), (46.0, .5), (45.62, .02))]; o = side([(x, Z(f)) for x, f in sp], sg)
        for (xa, a), (xb, b) in zip(sp, sp[1:]): q = side([(HX-.12, Z(a)), (xa, Z(a)), (xb, Z(b)), (HX-.12, Z(b))], sg); A.prism(q, AD-.09, AD-.001, 'grey', top=False); A.prism(q, AD-.001, AD+.002, 'deck', bottom=False)
        lo = [(W(Z(f))-.01, 10.05, Z(f)) for x, f in sp[::-1]]; mi = [(lerp(W(Z(f)), x, .72), 10.55, Z(f)) for x, f in sp[::-1]]; hi = [(x, 11.35, Z(f)) for x, f in sp[::-1]]; h2 = [(x, AD, Z(f)) for x, f in sp[::-1]]; [skin(A, sg, p, q_) for p, q_ in ((lo, mi), (mi, hi), (hi, h2))]
        A.tube([(x, AD-.04, z) for x, z in o], .06, 6, 'grey'); lines_on(A, [(x-sg*.08, z) for x, z in o], AD, every=1.5)
        if sg > 0: A.front([(W(Z(f2)), 10.05), (sp[0][0], 11.35), (sp[0][0], AD), (W(Z(f2)), AD)], .05, Z(f2)+.03, mat='grey'); lines_on(A, [(sp[0][0]-.1, Z(f2)+.1), (W(Z(f2))+.1, Z(f2)+.1)], AD, every=1.2)
        lines_on(A, side([(AO(f)-.08, Z(f)) for f in run_(f1, f0, 2.4)], sg), AD, every=1.6); 
        # her hangar's wall over it: doors, ready racks, pipes, ladders up to her flight deck
        A.wall(side([(HX, Z(f2)), (HX, Z(f1)), (HN, Z(f1)), (HN, Z(36))], sg), AD-.02, FD-.4, .05); wh = lambda z, v: HW(fr(z))+.004; A.push(T(sg*8.1, AD+.14, Z(f1)+.035)); A.door(0, 0, 0, 'z+', .72, 1.65); A.pop()
        for f in (38.4, 47.2, 53.8, 60.0): A.push(on(sg, Z(f), AD+.14, wh)); A.door(0, 0, 0, 'z+', .74, 1.65); A.pop()
        for f in (37.2, 39.8, 41.6, 44.4, 48.8, 52.4, 55.4, 58.6): sc(A, sg, Z(f), 14.3, .17, wh)
        for f in (49.8, 51.2, 56.6, 58.0): A.push(on(sg, Z(f), AD, wh)); A.locker(0, 0, .32, 1.25, 1.3, .55, 0, 'grey'); A.pop()
        for h, r in ((15.0, .06), (15.2, .04), (AD+2.75, .04)): [A.tube([(sg*(x+.09), h, Z(a)), (sg*(x+.09), h, Z(b))], r, 6, 'grey') for x, a, b in ((HX, f2, f1+.3), (HN, f1+.1, 36))]
        for f in run_(36.2, 61.2, 2.5): A.beam((sg*(HW(f)+.05), AD+2.9, Z(f)), (sg*(HW(f)+.05), FD-.45, Z(f)), .09, .12, 'grey')
        ladder(A, (sg*10.0, AD, Z(46.6 if sg > 0 else 43.8)), (sg*10.0, FD-.12, Z(43.6 if sg > 0 else 40.8)))
        hosereel(A, sg*(HX+.42), AD, Z(55.4), sg*pi/2, .38, .5); hosereel(A, sg*(HN+.42), AD, Z(42.6), sg*pi/2, .38, .5)
        for x, f, _, _ in M75[:2]: A.lathe([(1.7, -.02), (1.7, .014), (0, .014)], sg*x, AD, Z(f), 'y', 40, 'grey')
        ready_box(A, sg*(W(Z(53.7))+.7), AD, Z(53.7), 1.3, .9, .55, sg*pi/2); ready_box(A, sg*(W(Z(47.4))+.0), AD, Z(47.6), 1.1, .9, .5, .3*sg); fuze_box(A, sg*11.4, AD, Z(53.7))
        # on the open roof of the shelf's house: vents, floats, a boat's anchor davit
        mushroom(A, sg*4.0, AD, Z(30.4), .42, 1.05); mushroom(A, sg*5.6, AD, Z(34.6), .36, .95); cowl(A, sg*2.4, AD, Z(30.2), 0, .36, 1.7); A.box(1.6, 1.0, 1.0, sg*2.6, AD+.51, Z(34.4), .05, 'grey'); raft_flat(A, sg*5.6, AD+.22, Z(32.4), 1.5, 2.6, .19)
    A.front([(-HN, AD-.02), (HN, AD-.02), (HN, FDY(Z(36))-.42), (-HN, FDY(Z(36))-.42)], .06, Z(36), mat='grey')
    lines_on(A, [(-AO(f0)+.1, Z(f0)-.1), (AO(f0)-.1, Z(f0)-.1)][::-1], AD, every=1.6); A.tube([(-AO(f0), AD-.04, Z(f0)), (AO(f0), AD-.04, Z(f0))], .055, 6, 'grey')
    for sg in (1, -1):
        for x in (1.1, 3.7): A.push(T(sg*x, UPv(f0)+.16, Z(f0)+.03)); A.door(0, 0, 0, 'z+', .74, 1.65); A.pop()
        for x in (2.4, 4.7): A.port(sg*x, 10.7, Z(f0)+.03, 'z+', .18)
        for x in (2.0, 5.6): A.push(T(sg*x, AD+.14, Z(36)+.035)); A.door(0, 0, 0, 'z+', .76, 1.65); A.pop()
        for x in (.8, 3.4, 4.6): A.port(sg*x, 14.0, Z(36)+.03, 'z+', .18)
        for x in (2.7, 6.7): A.beam((sg*x, AD, Z(36)+.09), (sg*x, FD-.9, Z(36)+.09), .1, .14, 'grey')
    A.tube([(-x0, AD-.5, Z(f0)+.05), (x0, AD-.5, Z(f0)+.05)], .05, 6, 'grey')


def ladder(p, a, b, w=.6):
    """A sloping ladder up to her flight deck's edge, its rails stopped under it so that nothing stands above."""
    a, b = Vector(a), Vector(b); n = max(2, round((b.y-a.y)/.25))
    for q in (-1, 1):
        o = Vector((q*w/2, 0, 0)); p.beam(tuple(a+o), tuple(b+o), .035, .16, 'grey'); c, d = a+o*1.06, a+(b-a)*.62+o*1.06; p.tube([tuple(c), tuple(c+Vector((0, .82, 0))), tuple(d+Vector((0, .82, 0))), tuple(b+o*1.06)], .018, 5, 'rail'); [p.rod(tuple(c+(d-c)*t), tuple(c+(d-c)*t+Vector((0, .82, 0))), .016, 5, 'rail') for t in (.33, .66, 1)]
    for i in range(1, n): e = a+(b-a)*(i/n); p.cube(w-.04, .03, .2, e.x, e.y, e.z, 'dark')


def fuze_box(p, x, y, z): p.box(.7, .78, .5, x, y+.4, z, .04, 'grey'); p.box(.56, .06, .36, x, y+.82, z, .02, 'dark'); [p.lathe([(.06, 0), (.06, .05), (0, .06)], x+e, y+.85, z, 'y', 10, 'brass') for e in (-.15, .15)]


# ---- her side carried up to the walk along her flight deck ------------------------------------------------------------------------------------------
AFT, FWD = 160.5, 61.5
def upperworks(out):
    B = P('Upperworks'); B.port_seg = 8; out.append(B); U = lambda z: FDY(z)-.42
    for sg in (1, -1):
        q = run_(FWD, AFT, 2.6); skin(B, sg, [(W(Z(f)), UP-.04, Z(f)) for f in q], [(W(Z(f)), GAL-.06, Z(f)) for f in q])
        wn = lambda z, v: IN(z)+.004; a_ = FWD if sg > 0 else 97.6; q = run_(a_, AFT, 2.6); skin(B, sg, [(IN(Z(f)), GAL-.02, Z(f)) for f in q], [(IN(Z(f)), U(Z(f))+.02, Z(f)) for f in q])
        B.tube([(sg*(IN(Z(f))+.012), GAL+.05, Z(f)) for f in q], .04, 5, 'grey')
        for h in (10.95, 8.3): strake(B, sg, Z(FWD if sg > 0 else 98), Z(AFT), h, .022, 3)
        for f in run_(a_+3, AFT-3, 6.0): B.tube([(sg*(W(Z(f))+.0), h, Z(f)) for h in (7.8, 14.2)], .02, 4, 'grey')
        # what hangs on the wall of the walk: doors, scuttles, lockers, hoses, pipes
        n = 0
        for f in run_(a_+1.4, AFT-1.4, 1.75):
            k = n % 7; n += 1
            if k in (0, 4): dr(B, sg, Z(f), GAL+.14, wn, .68, 1.5)
            elif k in (1, 5): sc(B, sg, Z(f), 15.7, .15, wn)
            elif k == 2: B.push(on(sg, Z(f), GAL, wn)); B.locker(0, 0, .26, 1.15, .95, .42, 0, 'grey'); B.pop()
            elif k == 3: B.push(on(sg, Z(f), GAL+.9, wn)); B.box(.5, .42, .2, 0, 0, .09, .03, 'grey'); B.tube([(0, .2, .1), (0, .9, .1)], .025, 5, 'grey'); B.pop()
            else: B.push(on(sg, Z(f), GAL, wn)); hosereel(B, 0, 0, .3, 0, .3, .4); B.pop()
        for h, r in ((GAL+1.32, .035),): B.tube([(sg*(IN(Z(f))+.07), min(h, U(Z(f))-.1), Z(f)) for f in q], r, 5, 'grey')
        # its fore end: the bulkhead between her 75 mm and the walk
        a, b = HX, W(Z(FWD)); zf = Z(FWD)
        if sg > 0: B.front([(a, AD-.05), (b, AD-.05), (b, GAL-.06), (IN(zf), GAL-.06), (IN(zf), FD-.42), (a, FD-.42)], .06, zf, mat='grey')
        else: B.front([(-a, AD-.05), (-a, FD-.42), (-(E(61.7)-.1), FD-.42), (-(E(61.7)-.1), AD-.05)], .06, zf, mat='grey')
        B.push(T(sg*10.9, AD+.14, zf+.035)); B.door(0, 0, 0, 'z+', .74, 1.65); B.pop(); B.port(sg*12.0, 13.5, zf+.03, 'z+', .17); B.rungs(sg*12.65, AD+.3, GAL-.1, zf+.03, 'z+', .4, .33, .11) if sg > 0 else None
        # its after end over the notch where her third pair of 155 mm stands, and the house between them
        zb = Z(AFT); w = W(zb); B.front([(sg*3.2, QT-.03)]+[(sg*(L.half(zb, h)+.004), h) for h in (QT-.03, 5.0, 5.4, 5.8, 6.2, 6.6, 7.0, 7.35)]+[(sg*w, UP), (sg*w, GAL-.06), (sg*IN(zb), GAL-.06), (sg*IN(zb), U(zb)), (sg*3.2, U(zb))][::-sg], .06, zb, mat='grey')
        B.push(T(sg*6.6, QT+.16, zb-.035) @ RY(pi)); B.door(0, 0, 0, 'z+', .74, 1.65); B.pop(); [B.port(sg*x, h, zb-.03, 'z-', .17) for x, h in ((5.0, 6.9), (7.6, 9.8), (5.2, 9.8), (5.6, 14.0))]; B.push(T(sg*6.4, AS+.14, zb-.035) @ RY(pi)); B.door(0, 0, 0, 'z+', .72, 1.6); B.pop()
        B.wall(side([(3.2, Z(167.2)), (3.2, zb)], sg), QT-.03, lambda x, z: U(z), .05); wi = lambda z, v: 3.204
        for f, h in ((161.8, 6.9), (165.8, 6.9), (161.6, 9.8), (163.8, 9.8), (166.0, 9.8), (162.0, 14.3), (165.8, 14.3)): sc(B, sg, Z(f), h, .17, wi)
        for f, h in ((163.8, QT), (164.0, AS)): dr(B, sg, Z(f), h+.14, wi, .72, 1.6)
    z = Z(167.2); B.front([(-3.2, QT-.03), (-3.2, U(z)), (3.2, U(z)), (3.2, QT-.03)], .06, z, mat='grey')
    for x in (-1.7, 1.7): B.push(T(x, QT+.16, z-.035) @ RY(pi)); B.door(0, 0, 0, 'z+', .76, 1.7); B.pop(); [B.port(x*k, h, z-.03, 'z-', .18) for k, h in ((.4, 7.2), (1.5, 7.2), (.6, 10.2), (1.4, 10.2), (.9, 13.4))]
    for h in (QT+2.6, 8.8, 11.8): B.tube([(-3.2, h, z-.04), (3.2, h, z-.04)], .04, 5, 'grey')
    # the lattice her deck's after end leans on: two legs up the back of the house, raking struts out to the last beam
    for sg in (1, -1):
        B.beam((sg*2.6, QT, z-.16), (sg*2.6, U(z)-.1, z-.16), .22, .26, 'grey')
        for y0, f1, r in ((8.6, 178.6, .13), (11.4, 173.4, .1)): B.tube([(sg*2.6, y0, z-.2), (sg*3.4, U(Z(f1))-.5, Z(f1))], r, 10, 'grey')
        B.rod((sg*2.6, 12.6, z-.2), (sg*3.0, lerp(8.6, U(Z(178.6))-.5, .5), lerp(z-.2, Z(178.6), .5)), .07, 8, 'grey'); B.rod((sg*3.05, U(Z(173.4))-.5, Z(173.4)), (sg*3.0, lerp(8.6, U(Z(178.6))-.5, .5), lerp(z-.2, Z(178.6), .5)), .07, 8, 'grey')
    B.rod((-3.0, lerp(8.6, U(Z(178.6))-.5, .5), lerp(z-.2, Z(178.6), .5)), (3.0, lerp(8.6, U(Z(178.6))-.5, .5), lerp(z-.2, Z(178.6), .5)), .07, 8, 'grey')


# ---- the walk along her flight deck, its tubs ---------------------------------------------------------------------------------------------------
DIRS = {1: [66.0, 87.0, 126.0], -1: [114.0, 126.0]}; TUBR = 1.42
def gallery(out):
    A = P('Galleries'); out.append(A); C = P('Gun_Tubs'); out.append(C)
    for sg in (1, -1):
        f0, f1 = (62.2, 154.6) if sg > 0 else (98.0, 154.6); q = run_(f0, f1, 2.0)
        for a, b in zip(q, q[1:]): o = side([(IN(Z(b))-.05, Z(b)), (G(Z(b)), Z(b)), (G(Z(a)), Z(a)), (IN(Z(a))-.05, Z(a))], sg); A.prism(o, GAL-.09, GAL-.001, 'grey', top=False); A.prism(o, GAL-.001, GAL+.002, 'dark', bottom=False)
        A.tube([(sg*G(Z(f)), GAL-.05, Z(f)) for f in q], .06, 6, 'grey'); A.tube([(sg*(G(Z(f))-.02), GAL-.24, Z(f)) for f in q], .035, 5, 'grey')
        tubs = [f for f in M37[sg]]+[f for x, f, _, _ in M13[sg] if x is None]+DIRS[sg]
        # its rail, broken at the tubs
        at = f0
        for c in sorted(tubs)+[f1+TUBR+.05]:
            if c-TUBR-.05-at > .5: lines_on(A, side([(G(Z(f))-.08, Z(f)) for f in run_(c-TUBR-.05, at, 2.0)], sg), GAL, every=1.7)
            at = c+TUBR+.05
        lines_on(A, [(sg*(IN(Z(f0))+.3), Z(f0)-.08), (sg*(G(Z(f0))-.1), Z(f0)-.08)], GAL, every=1.1)
        # the knees that carry it, curved, from her side
        for f in run_(f0+.6, f1-.4, 2.05):
            z = Z(f); w, g_ = W(z)-.02, G(z)-.06; d = 1.9; o = [(sg*w, GAL-.09), (sg*g_, GAL-.09), (sg*g_, GAL-.3)]+[(sg*lerp(g_, w, 1-math.cos(t)), GAL-.3-d*math.sin(t)**1.0*.0-d*(1-math.cos(t))**1.2) for t in [pi/2*k/6 for k in range(1, 7)]]
            A.front(o[::sg], .06, z, mat='grey')
            A.tube([(x, y, z) for x, y in o[2:]], .035, 5, 'grey')
        # the tubs: a box with its corners cut, standing a step up and out over her side, on two deep knees
        for f in tubs:
            z = Z(f); x = tubx(z); r = TUBR; c = .5; o = [(x-r, z-r), (x+r-c, z-r), (x+r, z-r+c), (x+r, z+r-c), (x+r-c, z+r), (x-r, z+r)]; v = GAL+.5; d_ = f in DIRS[sg]; s = side(o, sg); C.prism(s, v-.1, v, 'grey', top=False); C.prism(s, v-.001, v+.002, 'deck', bottom=False)
            shield(C, s, v-.32, v+1.02 if not d_ else v+1.25, every=.9); C.tube([(a, v-.3, b) for a, b in s], .04, 5, 'grey')
            for e in (-r+.25, r-.25): C.front([(sg*(W(z)-.02), v-.1), (sg*(x+r-.3), v-.1), (sg*(x+r-.3), v-.42), (sg*lerp(W(z), x+r, .5), v-1.1), (sg*(W(z)-.02), v-2.7)][::sg], .07, z+e, mat='grey')
            C.tube([(sg*(W(z)-.02), v-2.6, z-r+.25), (sg*lerp(W(z), x+r, .45), v-1.25, z), (sg*(W(z)-.02), v-2.6, z+r-.25)], .05, 6, 'grey')
            C.stairs((sg*(x-r-.62), GAL, z), (sg*(x-r), v, z), .8) if False else C.box(.36, .24, .9, sg*(x-r-.2), GAL+.13, z, .02, 'grey')
            if d_: mn.small_director(C, sg*(x+.05), v+.01, z, sg*pi/2)
            else: C.lathe([(.62, 0), (.62, .03), (0, .03)], sg*x, v, z, 'y', 28, 'grey'); [C.locker(sg*(x+r-.32), v, z+e, .62, .62, .32, -sg*pi/2, 'grey') for e in (-.62, .62)]
        # what is stowed along it: floats, nets, ladders to her flight deck
        for i, f in enumerate(run_(f0+3, f1-3, 3.4)):
            if any(abs(f-t) < TUBR+1.5 for t in tubs): continue
            z = Z(f); k = i % 4
            if k == 0: A.push(T(sg*(G(z)+.22), GAL+.62, z) @ RZ(-sg*pi/2)); raft_flat(A, 0, 0, 0, 1.25, 2.4, .16); A.pop()
            elif k == 1: netbasket(A, sg*(G(z)+.38), GAL-.1, z, 2.3, .6, .7, 0)
            elif k == 2: A.locker(sg*(G(z)-.42), GAL, z, 1.3, .9, .45, sg*pi/2, 'grey')
            else: x = sg*(IN(z)+.95); ladder(A, (sg*(G(z)-.5), GAL, z-1.0), (sg*(G(z)-.5), FDY(z)-.12, z+.45), .56)
        # her searchlights on the quarter: a round stage out from the walk's end
        z = Z(152.0); x = G(z)+1.0; tub(A, sg*x, GAL+.35, z, 1.25, 1.0, n=28, floor=.1, cone=1.0); A.beam((sg*(W(z)-.02), GAL+.1, z), (sg*x, GAL+.1, z), .26, .26, 'grey'); LAMPS.append((sg*x, GAL+.38, z, sg)); [A.rod((sg*(x+.2), GAL-.2, z+e), (sg*W(z), GAL-2.4, z+e), .06, 7, 'grey') for e in (-.6, .6)]


# ---- the chamber under her island where her smoke was cooled: it swells from her side like a second hull ---------------------------------------------
CX = table([(61.5, 13.5), (63, 15.05), (64.5, 16.95), (66, 18.65), (67.5, 20.0), (69, 20.9), (70.5, 21.35), (72, 21.5), (95.8, 21.5), (96.8, 21.3), (97.4, 20.9), (97.7, 20.2)])
CB = table([(61.5, 12.4), (63, 11.2), (64.5, 9.6), (66, 7.9), (67.5, 6.45), (69, 5.35), (70.5, 4.78), (72, 4.6), (96, 4.6), (97.7, 4.8)])
PF, CT_ = 13.8, FD-.02                                                               # the stage before it; its head
def cr(f, top): return min(4.2, (top-CB(f))*.8)
def cham(f, y, top=None):
    """Its half-breadth at a frame and height."""
    top = top or (CT_ if f >= 66 else PF); b, r = CB(f), cr(f, top); x0 = W(Z(f)) if b > UP else L.half(Z(f), b); x0 -= .06; return CX(f) if y >= b+r else x0+(CX(f)-x0)*math.sqrt(max(0, 1-((b+r-y)/r)**2))


def chamber(out):
    C = P('Cooling_Chamber'); C.crease = 32; out.append(C); XS = lambda z, v: cham(fr(z), v)
    def sheet(fs, top):
        V = []; n, m = 14, 5
        for f in fs:
            b, r = CB(f), cr(f, top); ys = [b+r*(1-math.cos(pi/2*j/n)) for j in range(n+1)]+[lerp(b+r, top, j/m) for j in range(1, m+1)]; V += [(-cham(f, y, top), y, Z(f)) for y in ys]
        k = n+m+1; C.add(V, [(i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j) for i in range(len(fs)-1) for j in range(k-1)], 'grey')
    A_ = [61.5, 62.2, 63, 63.7, 64.5, 65.2, 66]; sheet(A_, PF); sheet([66, 66.7, 67.5, 68.2, 69, 69.7, 70.5, 71.2, 72, 75, 79, 83, 87, 91, 95.0, 95.8, 96.3, 96.8, 97.1, 97.4, 97.7], CT_)
    # shut off aft by a flat bulkhead, forward by the one behind the stage
    f = 97.7; ys = [CB(f)+cr(f, CT_)*(1-math.cos(pi/2*j/14)) for j in range(15)]+[CT_]; q = [(-cham(f, y), y) for y in ys]; C.front((q+[(-13.0, CT_), (-13.0, ys[0])]), .06, Z(f)+.02, mat='grey')
    C.front([(-cham(66, PF, CT_), PF-.1), (-cham(66, PF, CT_), CT_), (-9.6, CT_), (-9.6, PF-.1)], .06, Z(66), mat='grey')
    C.tube([(-cham(66, y, CT_), y, Z(66)) for y in (PF, CT_)], .05, 6, 'grey'); C.tube([(-cham(97.7, y), y, Z(97.7)) for y in ys], .045, 6, 'grey')
    # the stage before it, joined to the deck of her 75 mm by a ladder
    o = [(-12.4, Z(66))]+[(-CX(f), Z(f)) for f in A_[::-1]]+[(-12.4, Z(61.5))]; C.prism(o, PF-.08, PF, 'deck'); C.tube([(x, PF-.03, z) for x, z in o[1:-1]], .06, 6, 'grey'); lines_on(C, [(x+.1, z) for x, z in o[1:-1]], PF, every=1.3); C.stairs((-13.6, AD, Z(59.4)), (-13.6, PF, Z(61.4)), .7)
    for x, h in ((-10.9, PF+.14), (-15.2, PF+.14)): C.push(T(x, h, Z(66)+.035)); C.door(0, 0, 0, 'z+', .74, 1.65); C.pop()
    for x in (-13.1, -17.3): C.port(x, 15.5, Z(66)+.03, 'z+', .18)
    ready_box(C, -14.6, PF, Z(64.6), 1.1, .8, .5, 0); mushroom(C, -13.4, PF, Z(63.0), .34, .9); C.wall([(-9.9, Z(61.5)), (-9.9, Z(66))], PF, CT_, .05)
    # the grilles: rows of tall openings between bars, the lowest following the curve of its belly, slats across each
    def grid(f0, f1, n, rows):
        def at(f, y, o=0.0):
            x = cham(f, y); d = (cham(f, y+.05)-cham(f, y-.05))/.1; k = math.hypot(1, d); return (-(x+o/k), y-o*d/k, Z(f))
        for y0, y1, m in rows:
            for i in range(n):
                a, b = f0+(f1-f0)*(i+.07)/n, f0+(f1-f0)*(i+.93)/n; ys = [lerp(y0, y1, j/m) for j in range(m+1)]; V = [at(f, y, .012) for y in ys for f in (a, b)]; C.add(V, [(2*j, 2*j+1, 2*j+3, 2*j+2)[::-1] for j in range(m)], 'black')
                for y in run_(y0+.12, y1-.08, .27): C.tube([at(a, y, .035), at(b, y, .035)], .024, 4, 'dark')
            for i in range(n+1): f = f0+(f1-f0)*i/n; [C.beam(at(f, lerp(y0-.08, y1+.08, j/m), .045), at(f, lerp(y0-.08, y1+.08, (j+1)/m), .045), .1, .1, 'grey') for j in range(m)]
            for y in (y0-.08, y1+.08): C.tube([at(f0, y, .05), at(f1, y, .05)], .055, 5, 'grey')
    R = [(11.15, 13.2, 1), (8.95, 10.95, 1), (6.35, 8.7, 6)]; grid(83.0, 95.4, 11, R); grid(74.8, 79.6, 4, R)
    # flat trunks up its side, scuttles under its head, laps of its plating, eyes, rungs
    for f, y0, y1, w in ((73.4, 11.2, 14.0, .85), (81.3, 11.2, 14.0, .85), (81.3, 14.7, 15.9, .8)): C.push(T(-21.5, 0, Z(f)) @ RY(-pi/2)); C.box(w, y1-y0, .36, 0, (y0+y1)/2, .14, .06, 'grey'); C.cube(w*.7, .05, .3, 0, y0-.03, .16, 'black'); [C.cube(w+.08, .05, .4, 0, h, .15, 'grey') for h in (y0+.3, y1-.3)]; C.pop()
    for f in (67.6, 69.6, 71.6, 76.0, 78.4, 85.0, 87.4, 90.0, 92.4, 94.6): sc(C, -1, Z(f), 15.35, .17, XS)
    for y in (14.35,): C.tube([(-cham(f, y)-.0, y, Z(f)) for f in [66.1]+run_(67, 97.4, 1.0)], .022, 4, 'grey')
    for y in (11.05, 8.82): [C.tube([(-cham(f, y), y, Z(f)) for f in run_(a, b, 1.0)], .02, 4, 'grey') for a, b in ((66.4, 74.4), (80.0, 82.6), (95.8, 97.4))]
    for f in (67.6, 69.8, 73.0, 82.2, 96.2): C.tube([(-cham(f, y), y, Z(f)) for y in run_(CB(f)+.1, 14.3, .4)], .022, 4, 'grey')
    for f in (67.0, 96.6): [C.tube([(-(cham(f, y)-.02), y, Z(f)-.2), (-(cham(f, y)+.12), y, Z(f)-.2), (-(cham(f, y)+.12), y, Z(f)+.2), (-(cham(f, y)-.02), y, Z(f)+.2)], .016, 4, 'rail') for y in run_(9.4, 16.0, .36)]
    C.lathe([(.0, .02), (.5, .02), (.5, .22), (.42, .3), (.42, .1)], -21.5, 14.95, Z(84.2), '-x', 20, 'grey')
    # its aft bulkhead: a door on her walk, louvres
    C.push(T(-14.6, GAL+.14, Z(97.7)-.04) @ RY(pi)); C.door(0, 0, 0, 'z+', .72, 1.6); C.pop(); C.push(T(-18.2, 12.6, Z(97.7)-.02) @ RY(pi)); C.box(2.4, 2.2, .1, 0, 0, .03, .02, 'grey'); [C.cube(2.2, .06, .1, 0, -.95+.21*k, .08, 'dark') for k in range(10)]; C.pop()


# ---- her island: its deck over the chamber, the house her funnel rises from, the galleries round it -----------------------------------------------------
def bow_(w, f0, f1, r=2.6, n=7, k=1.0):
    """A plan rounded forward: from (w, f1) on one side round her fore end at f0 and back; x off its middle line, port first (aft to forward to aft)."""
    a = [(w, f1), (w, f0+r)]+[(w-(w*k)*(1-math.cos(t)), f0+r-r*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]; a = a if k >= 1 else a; return [(XC+x, Z(f)) for x, f in a]+[(XC-x, Z(f)) for x, f in a[::-1] if x > 1e-6]
def flat_(w, f0, f1, r, c): return [(XC+x, Z(f)) for x, f in [(w, f1), (w, f0+r)]+[(w-c*(1-math.cos(t)), f0+r-r*math.sin(t)) for t in [pi/2*i/6 for i in range(1, 7)]]]+[(XC-x, Z(f)) for x, f in ([(w, f1), (w, f0+r)]+[(w-c*(1-math.cos(t)), f0+r-r*math.sin(t)) for t in [pi/2*i/6 for i in range(1, 7)]])[::-1]]
HB = 3.95
def island(out):
    B = P('Island'); out.append(B)
    o = [(-13.32, Z(97.7)), (-13.32, Z(64.0)), (-15.0, Z(63.9))]+[(-15.0-6.5*math.sin(t), Z(63.9+4.4*(1-math.cos(t)))) for t in [pi/2*i/8 for i in range(1, 9)]]+[(-21.5, Z(95.8)), (-21.3, Z(96.8)), (-20.2, Z(97.7))]
    B.prism(o, FD-.14, FD-.004, 'grey', top=False); B.prism(o, FD-.006, BR-.0, 'deck', bottom=False); e = o[1:]; B.tube([(x*1.002, FD-.06, z) for x, z in e], .07, 6, 'grey')
    for f in (64.6, 65.4): B.beam((-13.4, FD-.35, Z(f)), (-19 if f > 65 else -17, FD-.35, Z(f)), .1, .4, 'grey')
    # the house: rounded forward, running aft under her funnel
    h = flat_(2.55, 65.7, 88.2, 1.8, 1.7); y1 = BR+2.24; B.prism(h, BR, y1, 'grey', bottom=False, top=False); B.tube([(x, BR+.05, z) for x, z in h], .04, 5, 'grey', closed=True)
    for sg, X in ((1, 'x+'), (-1, 'x-')):
        for f in (69.2, 76.4, 84.8): B.door(XC+sg*2.55, BR+.13, Z(f), X, .72, 1.62)
        for f in (70.6, 72.2, 74.8, 78.0, 79.6, 82.8, 86.6): B.port(XC+sg*2.55, BR+1.55, Z(f), X, .17)
        for f in (73.6, 81.2, 87.4): B.locker(XC+sg*2.86, BR, Z(f), 1.1, 1.05, .5, sg*pi/2, 'grey')
        hosereel(B, XC+sg*2.95, BR, Z(71.4), sg*pi/2, .32, .42); valve(B, XC+sg*2.62, BR+1.1, Z(77.2), sg*pi/2); extinguisher(B, XC+sg*2.62, BR+1.0, Z(83.8), sg*pi/2); phone(B, XC+sg*2.62, BR+1.3, Z(75.6), sg*pi/2)
        B.tube([(XC+sg*2.63, BR+2.0, Z(67.8)), (XC+sg*2.63, BR+2.0, Z(88))], .035, 5, 'grey')
        # the walk over it each side of her funnel, two of them, on their posts; its rails, lifebuoys, lamps
        for v, fa, w1 in ((BR+2.3, 88.4, HB), (BR+4.6, 87.2, HB-.05)):
            q = [(XC+sg*2.3, Z(fa)), (XC+sg*w1, Z(fa)), (XC+sg*w1, Z(74.0)), (XC+sg*2.3, Z(74.0))]; q = q if sg > 0 else q[::-1]; B.prism(q, v-.07, v-.001, 'grey', top=False); B.prism(q, v-.001, v+.002, 'dark', bottom=False); B.tube([(XC+sg*w1, v-.04, Z(f)) for f in (74.0, fa)], .05, 5, 'grey')
            r_ = [(XC+sg*(w1-.06), Z(fa-.06)), (XC+sg*(w1-.06), Z(75.4))]; lines_on(B, r_ if sg > 0 else r_[::-1], v, every=1.35)
            for f in run_(75.6, fa-.3, 2.5): B.rod((XC+sg*(w1-.06), v-2.3, Z(f)), (XC+sg*(w1-.06), v-.05, Z(f)), .035, 6, 'grey'); bracket(B, (XC+sg*2.35, Z(f)), (XC+sg*w1, Z(f)), v-.07, .5, .05)
        for f in (76.8, 80.0, 83.2, 86.4): v = BR+2.3; B.push(T(XC+sg*(HB+.02), v+.62, Z(f)) @ RY(sg*pi/2)); B.lathe([(.36+.07*math.cos(a), .07*math.sin(a)) for a in [2*pi*i/8 for i in range(9)]], ax='z', seg=22, mat='white'); B.pop()
        B.stairs((XC+sg*3.25, BR, Z(79.6)), (XC+sg*3.25, BR+2.3, Z(77.6)), .62); B.stairs((XC+sg*3.25, BR+2.3, Z(82.6)), (XC+sg*3.25, BR+4.6, Z(80.6)), .62)
    for v, fa, w1 in ((BR+2.3, 88.4, HB), (BR+4.6, 87.2, HB-.05)): B.prism([(XC-2.4, Z(fa)), (XC+2.4, Z(fa)), (XC+2.4, Z(86.9)), (XC-2.4, Z(86.9))], v-.07, v, 'dark') if fa > 87 else None; lines_on(B, [(XC-w1+.08, Z(fa-.06)), (XC+w1-.08, Z(fa-.06))], v, every=1.35)
    B.push(T(XC, BR+.13, Z(88.2)-.004) @ RY(pi)); B.door(-.9, 0, 0, 'z+', .72, 1.62); B.port(.8, 1.4, 0, 'z+', .18); B.pop()
    # rails round her island's deck, open to her flight deck; the floats along them
    q = [(-21.4, Z(75.6)), (-21.4, Z(95.8)), (-21.1, Z(96.9)), (-20.1, Z(97.6)), (-14.4, Z(97.6))]; lines_on(B, q, BR, every=1.5)
    for f in (77.4, 80.4, 83.4, 86.4, 89.4): B.push(T(-21.62, BR+.62, Z(f)) @ RZ(pi/2)); raft_flat(B, 0, 0, 0, 1.15, 2.3, .16); B.pop()
    for x, f, r, hh in ((-14.6, 90.4, .4, 1.05), (-16.4, 91.0, .36, .95), (-14.4, 94.8, .4, 1.0)): mushroom(B, x, BR, Z(f), r, hh)
    cowl(B, -15.2, BR, Z(89.6), pi, .34, 1.7); hatch(B, -16.6, BR, Z(94.4), 1.0, 1.5); ready_box(B, -19.0, BR, Z(97.0), 1.2, .85, .5, pi); ready_box(B, -21.0, BR, Z(93.6), 1.1, .85, .5, pi/2)
    B.lathe([(1.5, 0), (1.5, .02), (0, .02)], -20.45, BR, Z(95.9), 'y', 30, 'grey') if False else None


# ---- her bridges, one over another, their fronts rounded ----------------------------------------------------------------------------------------------------
def plating(p, o, v0, v1, every=1.18, laps=(), n=0):
    """The butts of the plates along a wall, their rivets, the laps between strakes; o as walls run."""
    o = outset(o, .012); L_ = [0]
    for a, b in zip(o, o[1:]): L_.append(L_[-1]+math.dist(a, b))
    def at(t): i = next((i for i in range(len(o)-1) if t <= L_[i+1]+1e-9), len(o)-2); k = (t-L_[i])/max(1e-9, L_[i+1]-L_[i]); (ax, az), (bx, bz) = o[i], o[i+1]; return lerp(ax, bx, k), lerp(az, bz, k), math.atan2(bz-az, -(bx-ax))
    m = max(1, round(L_[-1]/every))
    for i in range(1, m):
        x, z, a = at(L_[-1]*i/m); p.push(T(x, 0, z) @ RY(a)); p.box(.15, v1-v0, .014, 0, (v0+v1)/2, .004, .004, 'grey'); k = max(2, round((v1-v0)/.24)); [p.lathe([(.016, 0), (0, .014)], e, lerp(v0+.08, v1-.08, j/(k-1)), .01, 'z', 5, 'grey') for j in range(k) for e in (-.045, .045)]; p.pop()
    for v in laps: p.tube([(x, v, z) for x, z in o], .02, 4, 'grey')
    return at, L_[-1]


C1, C2, C3, C4 = BR+2.3, BR+4.6, BR+7.3, BR+8.1
def bridge(out):
    B = P('Bridge'); out.append(B)
    # the bulwark round the fore end of her island's deck
    a = flat_(HB, 64.3, 75.4, 3.2, 3.0); shield(B, a, BR-.1, BR+1.32, every=1.0); at, l = plating(B, a, BR-.02, BR+1.28, 1.5)
    for t in (.2, .8): x, z, w = at(l*t); B.push(T(x, BR+.72, z) @ RY(w)); B.box(1.7, .3, .05, 0, 0, .012, .02, 'grey'); B.cube(1.5, .13, .02, 0, 0, .04, 'black'); B.pop()
    for v, w, f0, fa in ((C1, HB, 64.45, 74.8), (C2, HB, 64.6, 75.0)):
        o = flat_(w, f0, fa, 3.2, 3.0); B.prism(o, v-.08, v-.001, 'grey', top=False); B.prism(o, v-.001, v+.002, 'deck', bottom=False); B.tube([(x, v-.05, z) for x, z in o], .05, 5, 'grey')
    # the first: plated up nearly to the deck over it, a slit left all round
    o = flat_(HB, 64.45, 74.8, 3.2, 3.0); shield(B, o, C1-.08, C1+1.95, every=1.05); at, l = plating(B, o, C1, C1+1.9, 1.5, (C1+.95,))
    for t in (.1, .22, .36, .5, .64, .78, .9): x, z, w = at(l*t+.0); B.push(T(x, C1+1.45, z) @ RY(w)); B.port(0, 0, .0, 'z+', .16); B.pop()
    for t in (.16, .3, .43, .57, .7, .84): x, z, w = at(l*t); jbox(B, x, C1+.5, z, w); 
    for t in (.06, .94): x, z, w = at(l*t); B.push(T(x, 0, z) @ RY(w)); B.tube([(0, C1-.05, .07), (0, C1+1.86, .07)], .045, 6, 'grey'); B.box(.2, .06, .14, 0, C1+.7, .04, .01, 'grey'); B.pop()
    [B.beam((x, C1+1.9, z), (x, C2-.06, z), .07, .07, 'grey') for x, z in o[1:-1:2]]; B.wall([(XC+x, Z(74.8)) for x in (2.5, HB)], C1, C2-.08, .05); B.wall([(XC-x, Z(74.8)) for x in (HB, 2.5)], C1, C2-.08, .05)
    h1 = flat_(2.4, 66.3, 73.2, 1.6, 1.5); B.prism(h1, C1, C2-.07, 'grey', bottom=False, top=False)
    # the navigating bridge: shut in forward, windows all round its head, open behind over its bulwark
    fw = flat_(HB, 64.6, 70.4, 3.2, 3.0); bk = flat_(HB, 64.6, 75.0, 3.2, 3.0); B.wall(fw, C2-.08, C3-.06, .05); at, l = plating(B, fw, C2+.04, C2+1.34, 1.5, (C2+.7,));
    for t in (.12, .26, .41, .59, .74, .88): x, z, w = at(l*t); jbox(B, x, C2+.55, z, w, .22, .28, .5)
    mn.windows(B, fw, C2+1.82, .74, .56, .58, .2); [B.tube([(XC+(x-XC)*1.004, v, z+.01) for x, z in fw], .035, 5, 'grey') for v in (C2+.03, C2+1.38, C2+2.3)]
    for sg in (1, -1):
        q = [(XC+sg*HB, Z(75.0)), (XC+sg*HB, Z(70.4))]; q = q if sg > 0 else q[::-1]; shield(B, q, C2-.08, C2+1.34, every=1.0); windscreen(B, q, C2+1.34)
        e = [(XC+sg*2.35, Z(70.4)), (XC+sg*HB, Z(70.4))]; e = e if sg > 0 else e[::-1]; B.wall(e, C2, C3-.06, .05); B.push(T(XC+sg*3.2, C2+.12, Z(70.4)-.03) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.66); B.pop()
        q = [(XC+sg*HB, Z(75.0)), (XC+sg*2.6, Z(75.0))]; lines_on(B, q if sg < 0 else q[::-1], C2, every=1.0) if False else None
        lookout(B, XC+sg*3.4, C2, Z(72.2), sg*pi/2); target_post(B, XC+sg*3.45, C2, Z(73.6), sg*1.4); voicepipes(B, XC+sg*3.6, C2, Z(71.2), sg*pi/2, 3, 1.15); duckboard(B, XC+sg*3.2, C2, Z(72.8), 1.1, 3.4); lamp_(B, XC+sg*3.75, C2+1.4, Z(74.6), sg*pi/2)
        lookout(B, XC+sg*3.3, C1, Z(70.6), sg*pi/2); stand_box(B, XC+sg*3.4, C1, Z(72.6), sg*pi/2, 0)
        B.box(.07, .32, .55, XC+sg*(HB+.06), C2+.7, Z(72.0), .02, 'grey'); B.lathe([(.13, 0), (.13, .05), (0, .06)], XC+sg*(HB+.1), C2+.7, Z(72.0), 'x' if sg > 0 else '-x', 12, 'red' if sg > 0 else 'dark')                     # her sidelights
        for f in (67.8, 69.4): B.beam((XC+sg*HB, BR+1.3, Z(f)), (XC+sg*HB, C1-.08, Z(f)), .08, .08, 'grey')
        for f in (66.6, 68.4, 70.2, 72.0, 73.8): bracket(B, (XC+sg*2.45, Z(f)), (XC+sg*(HB-.1), Z(f)), C2-.08, .55, .05); bracket(B, (XC+sg*2.6, Z(f)), (XC+sg*(HB-.1), Z(f)), C1-.08, .55, .05)
        B.stairs((XC+sg*2.95, C1, Z(74.2)), (XC+sg*2.95, C2, Z(72.2)), .6) if False else None
    B.prism(flat_(2.35, 70.35, 72.7, .02, .02), C2, C3-.06, 'grey', bottom=False, top=False)
    # its roof, standing out over the windows; the house on it
    o = flat_(HB+.32, 64.2, 70.7, 3.4, 3.1); B.prism(o, C3-.06, C3+.02, 'grey'); B.tube([(x, C3-.02, z) for x, z in o], .045, 5, 'grey', closed=True); rail_ = flat_(HB-.0, 64.6, 70.5, 3.2, 3.0); lines_on(B, rail_, C3+.02, every=1.3, h=.85)
    for x, z in rail_[1:-1:3]: B.beam((x, C3-.06, z), (XC+(x-XC)*1.07, C3-.06, z+.1), .06, .08, 'grey')


def open_bridge(out):
    """The bridge on top of it all, open to the sky within its bulwark; her director before the mast."""
    B = P('Open_Bridge'); out.append(B); h = flat_(2.75, 65.9, 72.7, 2.2, 2.0); B.prism(h, C3-.0, C4-.08, 'grey', bottom=False, top=False)
    o = flat_(3.1, 65.4, 72.9, 2.6, 2.3); B.prism(o, C4-.08, C4-.001, 'grey', top=False); B.prism(o, C4-.001, C4+.002, 'deck', bottom=False); shield(B, o, C4-.08, C4+1.32, every=.95); plating(B, o, C4, C4+1.28, 1.4, (C4+.62,)); windscreen(B, o[1:-1], C4+1.32); B.tube([(x, C4-.05, z) for x, z in o], .05, 5, 'grey')
    for sg, X in ((1, 'x+'), (-1, 'x-')):
        [B.port(XC+sg*2.75, C3+.42, Z(f), X, .15) for f in (68.8, 70.2, 71.6)]
        lookout(B, XC+sg*2.35, C4, Z(69.0), sg*1.3); lookout(B, XC+sg*2.35, C4, Z(71.0), sg*pi/2); target_post(B, XC+sg*1.5, C4, Z(66.6), sg*.5); voicepipes(B, XC+sg*2.6, C4, Z(70.0), sg*pi/2, 3, 1.1)
        B.stairs((XC+sg*3.35, C2, Z(74.4)), (XC+sg*3.35, C3-.0, Z(71.0)), .55); B.slab(*sorted((XC+sg*2.9, XC+sg*3.95)), C3-.06, C3, Z(72.6), Z(70.7), 'dark'); B.rungs(XC+sg*2.75, C3+.1, C4+1.2, Z(72.2), X, .4, .32, .12)
    pelorus(B, XC, C4, Z(66.3)); mn.small_director(B, XC, C4+.12, Z(68.2), 0); B.lathe([(1.3, 0), (1.3, .12), (0, .12)], XC, C4, Z(68.2), 'y', 32, 'grey'); duckboard(B, XC, C4, Z(71.5), 3.2, 1.2); stand_box(B, XC, C4, Z(72.3), pi, 0)


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------------------------------
FW_, FL_, FZ = 2.3, 7.0, Z(79.7)
def funnel(out):
    A = P('Funnel'); out.append(A); N = 56; Y0, Y1, Y2 = BR+2.24, BR+13.25, BR+14.9
    ov = lambda k, v, e=0.0: [(XC+x*k+e*x/FW_, v, FZ+q*k+e*q/FL_) for x, q in oval(FW_, FL_, N, .24)]; hs = flat_(2.55, 65.7, 88.2, 1.8, 1.7)
    A.prism(hs, Y0-.02, Y0+.02, 'grey'); A.loft([ov(1, Y0), ov(1, Y1)], 'grey', caps=False)
    for v in (Y0+.06, BR+5.0, BR+7.4, BR+8.9, BR+12.1): A.tube(ov(1, v, .01), .032, 5, 'grey', closed=True)
    A.loft([ov(1, Y1-.05, .02), ov(1, Y1+.1, .42), ov(1, Y1+.55, .44), ov(1, Y2-.25, .1), ov(1, Y2, .02), ov(1, Y2, -.22), ov(1, Y2-1.6, -.26)], 'black', caps=False); A.tube(ov(1, Y1+.1, .43), .05, 6, 'black', closed=True); A.tube(ov(1, Y2, -.1), .07, 6, 'black', closed=True); A.prism([(x, z) for x, _, z in ov(1, 0, -.24)], Y2-1.5, Y2-1.45, 'black')
    for i in range(1, N, 3): a, b, c, d = (ov(1, Y1+.1, .435)[i], ov(1, Y1+.55, .455)[i], ov(1, Y2-.25, .115)[i], ov(1, Y2, .035)[i]); A.tube([a, b, c, d], .028, 4, 'black')
    for i in range(0, N, 4): x, _, z = ov(1, 0, .008)[i]; A.tube([(x, Y0+.1, z), (x, Y1-.1, z)], .016, 4, 'grey')
    for e in run_(-5.6, 5.6, 1.4): A.beam((XC-FW_+.25, Y2-.22, FZ+e), (XC+FW_-.25, Y2-.22, FZ+e), .06, .2, 'dark')
    for x in (-1.1, 0, 1.1): A.beam((XC+x, Y2-.24, FZ-FL_+.4), (XC+x, Y2-.24, FZ+FL_-.4), .05, .16, 'dark')
    for i in range(0, N, 4): x, y, z = ov(1, Y1+.06, .02)[i]; x2, _, z2 = ov(1, Y1, .4)[i]; A.rod((x, y-.75, z), (x2, y+.03, z2), .03, 5, 'grey')
    # the four tall louvres near its head on either side, cut in at her refit
    for sg, X in ((1, 1), (-1, -1)):
        for k in range(4):
            z = Z(77.3+1.5*k); x = XC+sg*(FW_*(1-abs((z-FZ)/FL_)**8*.02)+.0); A.push(T(x, BR+10.45, z) @ RY(sg*pi/2)); A.box(1.12, 2.5, .08, 0, 0, .02, .02, 'grey'); A.cube(.94, 2.3, .02, 0, 0, .062, 'black'); [A.cube(.94, .04, .1, 0, -1.02+.227*j, .09, 'dark', RX(.6)) for j in range(10)]; A.cube(1.24, .06, .2, 0, 1.3, .1, 'grey'); A.pop()
        A.rungs(XC+sg*FW_, Y0+2.5, Y1-.2, Z(82.8), 'x+' if sg > 0 else 'x-', .42, .33, .12); A.rungs(XC+sg*FW_, C3, Y1-.2, Z(75.4), 'x+' if sg > 0 else 'x-', .42, .33, .12)
        # a jackstay under its cap with the painters' eyes; the wireless's lead-in, a lamp
        A.tube([(XC+sg*(FW_+.12), Y1-.75, FZ+e) for e in run_(-5.6, 5.6, 1.4)], .025, 5, 'grey'); [A.rod((XC+sg*(FW_-.02), Y1-.75, FZ+e), (XC+sg*(FW_+.12), Y1-.75, FZ+e), .02, 4, 'grey') for e in run_(-5.6, 5.6, 1.4)]
        for f in (75.0, 84.6): A.box(.3, .4, .5, XC+sg*(FW_+.12), C2+1.6, Z(f), .03, 'grey'); A.tube([(XC+sg*(FW_+.12), C2+1.8, Z(f)), (XC+sg*(FW_+.12), BR+9.2, Z(f))], .025, 5, 'grey')
        for f in (73.9, 85.7): A.push(T(XC+sg*(FW_*.97), C2+.12, Z(f)) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .66, 1.55); A.pop()
    # steam pipes up its fore side, their mouths over the cap; sirens on their stage
    for x, r, tp in ((-1.5, .15, 1.0), (-1.05, .11, .7), (1.05, .11, .7), (1.5, .15, 1.1)):
        z = FZ+FL_+r+.08; A.tube([(XC+x, C2+.4, z), (XC+x, Y1-.6, z), (XC+x, Y1-.1, z+.45), (XC+x, Y2+tp, z+.45)], r, 10, 'grey'); A.lathe([(r+.03, 0), (r+.03, .1), (r, .12)], XC+x, Y2+tp-.1, z+.45, 'y', 12, 'grey'); [A.cube(r*2+.12, .07, .3, XC+x, v, z-.08, 'grey') for v in (BR+6.4, BR+8.9, BR+11.6)]
    for x, r, tp in ((-1.3, .13, .4), (1.3, .13, .5)): z = FZ-FL_-r-.08; A.tube([(XC+x, C1+.4, z), (XC+x, Y1-.6, z), (XC+x, Y1-.1, z-.45), (XC+x, Y2+tp, z-.45)], r, 10, 'grey'); [A.cube(r*2+.12, .07, .3, XC+x, v, z+.08, 'grey') for v in (BR+5, BR+8.9, BR+11.6)]
    for q in (-1, 1): A.lathe([(.1, 0), (.1, .4), (.18, .64), (.18, .74), (0, .74)], XC+q*.35, BR+9.6, FZ+FL_+.35, 'y', 14, 'brass'); A.box(1.2, .08, .6, XC, BR+9.55, FZ+FL_+.28, .02, 'grey')
    # the searchlight's stage on its fore side, a pierced web under it
    v = BR+11.3; zc = Z(71.2); o = [(XC+1.45*math.sin(a), zc+1.45*math.cos(a)) for a in [lerp(-pi*.62, pi*.62, i/18) for i in range(19)]]+[(XC+1.3, FZ+FL_-.35), (XC-1.3, FZ+FL_-.35)]; A.prism(o, v-.1, v, 'grey'); lines_on(A, o[1:18][::-1], v, every=.9, h=.9)
    for q in (-.7, .7): A.side([(FZ+FL_-.2, v-.1), (zc+1.2, v-.1), (zc+1.2, v-.3), (zc+.2, v-1.1), (FZ+FL_-.2, v-2.6)], .06, XC+q, mat='grey'); [A.lathe([(r, 0), (0, .004)], XC+q+(.034 if q > 0 else -.034), h, z, 'x' if q > 0 else '-x', 14, 'black') for r, h, z in ((.2, v-.55, zc+.35), (.24, v-.75, zc-.4), (.2, v-1.4, zc-.75))]
    LAMPS.append((XC, v+.03, zc, 0))


# ---- her mast, stepped in the open bridge ----------------------------------------------------------------------------------------------------------------------
MZ = Z(69.9)
def mast_(out):
    M_ = P('Mast'); out.append(M_); H = BR+27.6; f = lambda v: MZ-.012*(v-C4); us.pole(M_, (XC, C4-.05, MZ), (XC, H, f(H)), table([(C4, .3), (BR+17, .24), (BR+22.8, .15), (H, .07)]), 20); M_.lathe([(.6, 0), (.6, .06), (.36, .14), (.36, .34), (0, .34)], XC, C4, MZ, 'y', 24, 'grey')
    for v in (BR+14.6, BR+17.6, BR+21.4): M_.lathe([(.3, 0), (.34, .03), (.34, .15), (.3, .18)], XC, v, f(v), 'y', 18, 'grey')
    # the lookout's box on its fore side
    v = BR+15.3; z = f(v)+.72; o = [(XC-.5, z-.45), (XC-.62, z), (XC-.4, z+.45), (XC+.4, z+.45), (XC+.62, z), (XC+.5, z-.45)][::-1]; M_.prism(o, v, v+.06, 'grey'); M_.wall(o, v, v+1.35, .04, closed=True); M_.tube([(x, v+1.35, q) for x, q in o], .035, 5, 'grey', closed=True); [M_.rod((XC+q*.4, v, z+.1), (XC, v-.95, f(v)+.2), .04, 6, 'grey') for q in (-1, 1)]
    for v, h, r in ((BR+18.6, 4.3, .1), (BR+22.6, 3.6, .08)):
        z = f(v)+.3; M_.tube([(XC-h, v+.16, z), (XC, v, z), (XC+h, v+.16, z)], r, 9, 'grey'); M_.box(.5, .4, .5, XC, v, z-.12, .04, 'grey')
        for q in (-1, 1): M_.lathe([(.1, 0), (.13, .06), (.13, .36), (.06, .42), (0, .43)], XC+q*(h-.12), v+.2, z, 'y', 12, 'glass'); M_.rod((XC+q*h*.62, v+.1, z), (XC, v+1.7, f(v+1.7)+.12), .015, 4, 'rail'); [M_.cube(.08, .16, .08, XC+q*h*t, v-.05, z, 'dark') for t in (.34, .52, .7, .88)]
        [M_.rod((XC+q*h*t, v+.08, z-.18), (XC+q*h*(t+.18), v+.1, z-.18), .012, 3, 'rail') for q in (-1, 1) for t in (.2, .5)]
    M_.lathe([(.12, 0), (.15, .08), (.15, .3), (.08, .38), (0, .4)], XC, H-.02, f(H), 'y', 12, 'grey'); M_.box(.26, .3, .3, XC, BR+20.0, f(BR+20)+.4, .03, 'grey'); M_.cube(.16, .18, .02, XC, BR+20.0, f(BR+20)+.56, 'glass'); M_.lathe([(.16, 0), (.16, .26), (0, .3)], XC, BR+24.4, f(BR+24.4)+.26, 'y', 12, 'glass')
    for v in run_(C4+1.0, BR+24, .36): M_.tube([(XC-.2, v, f(v)-.12), (XC-.2, v, f(v)-.42), (XC+.2, v, f(v)-.42), (XC+.2, v, f(v)-.12)], .013, 4, 'rail')
    v = BR+12.4; M_.tube([(XC, v, f(v)-.1), (XC, v+1.6, f(v)-3.4)], .05, 8, 'grey') if False else None


# ---- the crane abaft her funnel, the lattice derrick hinged on its back -----------------------------------------------------------------------------------------
def cranes(out):
    C = P('Crane'); out.append(C); x, z = -18.9, Z(92.6); C.lathe([(1.15, 0), (1.15, .1), (.95, .2), (.9, .85), (1.02, .92), (1.02, 1.06), (0, 1.08)], x, BR, z, 'y', 36, 'grey'); C.bolts(22, 1.08, x, BR+.1, z, r=.026)
    top, at = mn.derrick(C, (x, 0, z), [(BR+1.0, z), (BR+5.4, z-.04), (BR+6.9, z-.35), (BR+8.0, z-1.25), (BR+8.6, z-2.6), (BR+8.75, z-5.8), (BR+8.75, z-9.6)], 1.0, .5, .5); e = top[-1]
    C.rod((x, BR+8.5, z-9.6), (x, BR+3.6, z-9.6), .02, 5, 'rail'); C.box(.24, .55, .22, x, BR+3.3, z-9.6, .03, 'dark'); C.tube([(x, BR+3.0, z-9.6), (x, BR+2.7, z-9.6), (x, BR+2.5, z-9.5), (x, BR+2.7, z-9.35)], .04, 6, 'dark')
    lines_on(C, [(x+.2, z-3.2), (x+.2, z-9.0)], BR+8.95, every=1.6, h=.7, wires=2) if False else None
    for q in (-1, 1): C.beam((x+q*.42, BR+1.05, z+.75), (x+q*.3, BR+4.2, z+.2), .12, .16, 'grey'); C.tube([(x+q*.12, BR+1.7, z+1.0), (x+q*.12, BR+6.6, z+.5), (x+q*.12, BR+8.9, z-1.7), (x+q*.12, BR+9.0, z-9.4)], .015, 4, 'rail')
    C.box(1.5, 1.35, 1.5, x, BR+1.75, z+1.75, .06, 'grey'); C.cyl(.34, 1.0, x, BR+2.65, z+1.7, 'x', 20, .03, 'dark'); [C.lathe([(.44, -.04), (.44, .04), (0, .04)], x+q*.54, BR+2.65, z+1.7, 'x', 20, 'grey') for q in (-1, 1)]; [C.beam((x+q*.5, BR+1.07, z+.6), (x+q*.5, BR+1.07, z+2.4), .14, .16, 'grey') for q in (-1, 1)]
    for q, X in ((1, 'x+'), (-1, 'x-')): C.push(T(x+q*.76, BR+1.8, z+1.75) @ RY(q*pi/2)); C.box(.6, .5, .05, 0, .1, .0, .015, 'grey'); C.cube(.44, .3, .02, 0, .14, .035, 'glass'); C.pop()
    # the lattice derrick: two booms meeting at its head, laced; the strut and the wires over it that hold it up
    D_ = P('Derrick'); out.append(D_); zh = FZ-FL_-.1; a = [Vector((XC+q*1.0, BR+9.7, zh)) for q in (-1, 1)]; b = [Vector((XC+q*.16, BR+17.3, zh-7.4)) for q in (-1, 1)]; n = 9; D_.tube([tuple(a[0]+(b[0]-a[0])*t) for t in (0, .5, 1)], .075, 8, 'grey'); D_.tube([tuple(a[1]+(b[1]-a[1])*t) for t in (0, .5, 1)], .075, 8, 'grey')
    for i in range(n): s, t = i/n, (i+1)/n; D_.rod(tuple(a[i % 2]+(b[i % 2]-a[i % 2])*s), tuple(a[1-i % 2]+(b[1-i % 2]-a[1-i % 2])*t), .035, 6, 'grey'); D_.rod(tuple(a[0]+(b[0]-a[0])*t), tuple(a[1]+(b[1]-a[1])*t), .03, 5, 'grey')
    s = Vector((XC, BR+16.6, zh-2.6)); [D_.rod((XC+q*.9, BR+14.6, zh-.35), tuple(s), .06, 8, 'grey') for q in (-1, 1)]; D_.rod(tuple(s), (XC, BR+17.4, zh-7.4), .018, 5, 'rail'); D_.rod(tuple(s), (XC, BR+12.4, zh-.1), .018, 5, 'rail')
    D_.lathe([(.2, -.1), (.2, .1), (0, .1)], XC, BR+17.3, zh-7.45, 'x', 14, 'dark'); D_.rod((XC, BR+17.2, zh-7.6), (XC, BR+13.4, zh-7.6), .016, 5, 'rail'); D_.box(.18, .36, .16, XC, BR+13.2, zh-7.6, .02, 'dark')
    for q in (-1, 1): D_.box(.3, .5, .5, XC+q*1.0, BR+9.7, zh+.05, .04, 'grey'); D_.cyl(.06, .5, XC+q*1.0, BR+9.7, zh-.15, 'x', 10, .01, 'dark')


# ---- her boats, hung along her side under the walk ------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    for sg, rows in ((-1, ((104.8, 11.0, 2.9, 1), (115.6, 9.4, 2.7, 1), (124.8, 8.2, 2.2, 0), (138.2, 8.6, 2.2, 0), (150.2, 7.4, 2.0, 0))), (1, ((94.0, 11.0, 2.9, 1), (106.2, 9.4, 2.7, 1), (124.8, 8.2, 2.2, 0), (138.2, 8.6, 2.2, 0), (150.2, 7.4, 2.0, 0)))):
        for f, L_, B_, motor in rows:
            z = Z(f); x = W(z)+B_/2+.32; v = 9.15 if motor else 9.75; X = sg*x
            if motor: seabee(B, X, v, z, L_, B_, 1.55, 0)
            else: B.whaleboat(X, v, z, L=L_, B=B_, H=1.1, yaw=0, cover=f != 138.2, gripes=(-2.2, 2.2))
            for e in (-L_*.29, L_*.29):
                ze = z+e; w = W(ze)
                B.front([(sg*(w-.02), v-.1), (sg*(x+B_*.36), v-.02), (sg*(x+B_*.36), v-.2), (sg*(w-.02), v-1.45)][::sg], .1, ze, mat='grey'); B.tube([(sg*(w-.02), v-1.4, ze), (sg*(x+B_*.36), v-.17, ze)], .05, 6, 'grey')     # the crutch it sits in, folded out from her side
                B.side([(ze-.14, v-.06), (ze+.14, v-.06), (ze+.12, v+.36), (ze-.12, v+.36)], B_*.62, X, mat='wood')
                B.beam((sg*(w-.02), GAL-.42, ze), (sg*(x+.25), GAL-.42, ze), .16, .3, 'grey'); [B.rod((X+o, GAL-.6, ze), (X+o, v+1.75, ze), .014, 4, 'rail') for o in (-.06, .06)]; B.cube(.18, .34, .2, X, GAL-.74, ze, 'dark'); B.cube(.16, .3, .18, X, v+1.62, ze, 'dark')
                B.tube([(sg*(W(ze)+.03), v-1.5, ze), (sg*(L.half(ze-1.2, 6.2)+.05), 6.2, ze-1.4)], .014, 4, 'rail')                                                       # the guys that turn it


# ---- the sponsons over her quarterdeck: her after 75 mm, the light twins --------------------------------------------------------------------------------------------------
SO = [(3.15, 170.4), (8.4, 170.4), (9.7, 170.25), (10.9, 169.75), (11.9, 168.95), (12.7, 167.9), (13.2, 166.7), (13.45, 165.3), (13.55, 163), (13.7, 160.6), (13.95, 158.8), (13.95, 157.4), (13.7, 156.3), (13.2, 155.45), (12.5, 154.85), (11.9, 154.7)]
def after_guns(out):
    A = P('After_Sponsons'); out.append(A)
    for sg in (1, -1):
        o = side([(x, Z(f)) for x, f in SO], sg)
        inn = lambda f: 3.15 if f > 160.5 else W(Z(f))-.05
        q = sorted({f for _, f in SO}|set(run_(154.7, 170.4, 1.3))|{160.5}); ou = table(sorted((f, x) for x, f in SO if x > 4))
        for a, b in zip(q, q[1:]): p_ = side([(inn(b-1e-3), Z(b)), (ou(b), Z(b)), (ou(a), Z(a)), (inn(a+1e-3), Z(a))], sg); A.prism(p_, AS-.1, AS-.001, 'grey', top=False); A.prism(p_, AS-.001, AS+.002, 'deck', bottom=False)
        e = o[1:] if sg > 0 else o[:-1]; shield(A, e, AS-.12, AS+1.08, every=1.1); lines_on(A, [(sg*3.3, Z(170.35)), (sg*8.7, Z(170.35))] if sg < 0 else [(8.7, Z(170.35)), (3.3, Z(170.35))][::-1], AS, every=1.3)
        # the bowl of plating under its edge, the deep girders it stands out on
        n = len(SO); wx = lambda f: W(Z(f))-.03; K = [(x, f) if x < 3.2 else (max(lerp(8.0, x, .8), wx(f) if f < 160.5 else 3.2), lerp(162.6, f, .84)) for x, f in SO]; K[0] = (3.15, K[1][1]); K[-1] = (wx(156), K[-1][1])
        rows = [[(sg*lerp(k[0], q[0], a), lerp(AS-1.5, AS-.1, b), Z(lerp(k[1], q[1], a))) for k, q in zip(K, SO)] for a, b in ((0, 0), (.42, .16), (.76, .46), (.95, .8), (1.0, 1.0))]; V = [q for r in rows for q in r]; FF = [(r*n+i, r*n+i+1, (r+1)*n+i+1, (r+1)*n+i) for r in range(4) for i in range(n-1)]
        A.add(V, FF if sg > 0 else [f[::-1] for f in FF], 'grey'); A.add([(x*.997, y+.04, z) for x, y, z in V], [f[::-1] for f in FF] if sg > 0 else FF, 'grey'); A.tube(rows[0], .05, 5, 'grey')
        for f in (161.4, 164.2, 167.0): A.front([(sg*3.2, AS-.1), (sg*(ou(f)-1.2), AS-.1), (sg*(ou(f)-2.6), AS-1.45), (sg*3.2, AS-2.2)][::sg], .07, Z(f), mat='grey')
        for f in (156.2, 158.6): A.front([(sg*(W(Z(f))-.03), AS-.1), (sg*(ou(f)-1.0), AS-.1), (sg*lerp(W(Z(f)), ou(f), .42), AS-1.45), (sg*(W(Z(f))-.03), AS-2.9)][::sg], .07, Z(f), mat='grey')
        A.tube([(sg*(W(Z(160.4))-.05), UP+.2, Z(160.6)), (sg*10.2, AS-1.5, Z(163.4))], .14, 12, 'grey')
        x, f, _, _ = M75[2]; A.lathe([(1.7, -.02), (1.7, .014), (0, .014)], sg*x, AS, Z(f), 'y', 40, 'grey'); A.lathe([(.7, -.02), (.7, .014), (0, .014)], sg*12.95, AS, Z(157.0), 'y', 28, 'grey')
        ready_box(A, sg*9.6, AS, Z(161.3), 1.3, .9, .55, pi); ready_box(A, sg*8.6, AS, Z(165.6), 1.2, .9, .55, sg*pi/2); fuze_box(A, sg*9.4, AS, Z(166.9)); hosereel(A, sg*7.0, AS, Z(161.0), pi, .36, .5); A.locker(sg*(W(Z(158))+.32), AS, Z(158.6), 1.1, 1.0, .45, sg*pi/2, 'grey'); mushroom(A, sg*5.4, AS, Z(168.8), .36, .95); A.stairs((sg*(IN(Z(155.6))+1.6), AS, Z(156.9)), (sg*(IN(Z(155.6))+1.6), GAL, Z(154.6)), .66)


# ---- her quarterdeck, low and open under the overhang --------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); e_ = lambda z: L.half(z, QT)
    for sg in (1, -1):
        for x, f, _, _ in M155[2:]: F.lathe([(2.3, -.02), (2.3, .03), (0, .03)], sg*x, QT+MD(x, Z(f))*0, Z(f), 'y', 48, 'grey')
        for f in (161.6, 167.4, 170.0, 173.4): z = Z(f); chock(F, sg*(e_(z)-.24), MD(e_(z), z), z, sg*math.atan2(e_(z-.4)-e_(z+.4), .8), 1.15, .46)
        z = Z(174.2); bitt(F, sg*2.4, MD(2, z), z, sg*.9, .18, .64, .92); bitt(F, sg*(e_(Z(167.6))-1.05), MD(5, Z(167.6)), Z(167.6), sg*.25, .18, .64, .92)
        lines_on(F, side([(e_(Z(f))-.12, Z(f)) for f in (175.9, 175.2, 174.2, 172.8, 171, 169, 167, 165, 163, 160.9)], sg), lambda x, z: MD(x, z)-.01, every=1.6)
        mushroom(F, sg*1.1, MD(1, Z(169)), Z(169.0), .36, .95); F.box(1.0, .8, .7, sg*2.4, MD(2, Z(168))+.41, Z(168.0), .05, 'grey') if False else None
    z = Z(173.6); h = MD(0, z); F.lathe([(.82, -.03), (.82, .07), (.64, .12), (.52, .22), (.4, .34), (.36, .68), (.42, .92), (.6, 1.04), (.6, 1.14), (.48, 1.24), (0, 1.26)], 0, h, z, 'y', 30, 'grey'); [F.beam((.39*math.cos(a), h+.3, z+.39*math.sin(a)), (.44*math.cos(a), h+.9, z+.44*math.sin(a)), .065, .065, 'grey') for a in [2*pi*i/8 for i in range(8)]]
    hatch(F, 0, MD(0, Z(170.6)), Z(170.6), 1.0, 1.4); lines_on(F, [(.9, Z(176.1)), (-.9, Z(176.1))][::-1], lambda x, z: MD(x, z)-.01, every=1.0)
    z = Z(176.0); F.tube([(0, MD(0, z), z), (0, MD(0, z)+4.6, z-1.7)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .08), (0, .12)], 0, MD(0, z)+4.6, z-1.7, 'y', 10, 'grey')


# ---- wires ----------------------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); top = lambda v: (XC, v, MZ-.012*(v-C4))
    for q in (-1, 1):
        for v, x, z, y in ((BR+22.0, 3.3, Z(74.2), C2+1.3), (BR+17.8, 2.9, Z(72.6), C4+1.3), (BR+22.0, 2.6, Z(67.2), C4+1.3)): w.rod(top(v), (XC+q*x, y, z), .015, 4, 'rail')
        for h, t in ((4.3, .5), (4.3, .72), (4.3, .9), (3.6, .6), (3.6, .85)): v = BR+(18.6 if h > 4 else 22.6); w.rod((XC+q*h*t, v, top(v)[2]+.3), (XC+q*(2.2+.8*t), C4+1.2, Z(70.6+t)), .008, 3, 'rail')
        w.rod(top(BR+26.4), (XC+q*2.0, BR+14.9, Z(74.6)), .012, 3, 'rail')
    a = Vector((XC, BR+14.95, FZ-FL_+.3)); b = Vector(top(BR+24.8)); w.tube([tuple(a+(b-a)*(i/8)-Vector((0, 4*.35*(i/8)*(1-i/8), 0))) for i in range(9)], .011, 4, 'rail')
