"""Steel Currents: Naval Battles. The battleship Arkhangelsk: HMS Royal Sovereign as she was lent to the Soviet Navy in
May 1944. Eight 15-inch in four twins, eight 6-inch in her battery, four twin 4-inch, two eight-barrelled pom-poms and two
quadruple .5-inch, on the hull of 1916 with its bulges, a tripod foremast under a windowed foretop, one tall capped funnel.

Where her turrets, her masts, her funnel, her decks and her battery stand and how high is off the plan of her at forty
feet to the inch in Warships To-day (1936); how her bridge, her foretop, her platforms and her decks looked in the war
is off a photograph taken of her from the air; what neither shows is the game's. Metres: x to port, z ahead of her middle,
y over her waterline. Her searchlights are the game's own (shared/lampSeats.js)."""
from rsov import *
import rsov as rs
import roma as ro, doria as do, algerie as al
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_, windscreen, voicepipes, stand_box, wall_gear, tower_gear, plated
from usn_cruiser import pole, yard_on
from usn import carley
from hullform import FT
from arkhangelsk_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME; fr = L.f; hf = lambda v: (v+T0)/FT; ZB = L.zb; FC = L.upper_y; FM = L.main_y
def FCD(x, z): return FC(z)+.013*12.5*max(0, 1-(x/13.5)**2)                              # her forecastle deck, where her battery carries it
def U(x, z): return MD(x, z) if z > ZB or z < -39.2 else FCD(x, z)
def Q(x, z): return MD(x, z) if z < ZB else L.main_y(z)                                 # and her upper deck
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey, lit = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey, al.lit))
SD, B1, B2, B3, B4 = 9.3, 12.1, 14.9, 17.75, 20.45                                      # her shelter deck, the levels of her bridge
FP, FR_, FD_ = 31.7, 34.3, 36.0                                                         # her foretop's floor, its roof, the director's foot
MF, MZ, FZ, CZ = 14.7, -20.9, 4.57, 23.7                                                # her foremast, her mainmast, her funnel, her conning tower
TT = [(49.85, 8.3), (35.1, 11.35), (-39.75, 7.92), (-54.45, 5.85)]; BR = 4.72
C1 = [(12.2, 8.8), (12.2, .9), (12.3, -7.0), (11.9, -16.0)]; CY = 4.42
H4 = [(10.5, 3.4, 1.3), (10.5, -11.4, 1.9)]; PP = (6.7, 12.35, -4.0)
KINDS = rs.KINDS
SEATS = [('t381r', f'Turret_{n}', 0, v, z, 0 if i < 2 else pi) for i, (n, (z, v)) in enumerate(zip('ABXY', TT))]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(C1): SEATS.append(('c152r', f'Casemate_{s}{i+1}', sg*x, CY, z, sg*(.36 if i < 3 else 2.72)))
    for i, (x, z, a) in enumerate(H4): SEATS.append(('h102r', f'Four_{s}{i+1}', sg*x, SD+.16, z, sg*a))
    SEATS.append(('pp8r', f'Pompom_{s}', sg*PP[0], PP[1], PP[2], sg*1.2))
SEATS += [('mg12r', 'Vickers_B', 0, TT[1][1]+2.64, TT[1][0]-3.45, 0), ('mg12r', 'Vickers_X', 0, TT[2][1]+2.64, TT[2][0]+3.45, pi)]
SHEET = {'main': ['t381r'], 'names': ['A', 'B', 'X', 'Y'], 'sec': ['c152r'], 'on': {'Vickers_B': 'B', 'Vickers_X': 'X'}, 'aa': [
    ('h102r', '4" QF Mk XVI twin', 102, 3.0, 5000, 'dp', (-.175, 1.4), ['Her four twin 4-inch, two a side on her shelter deck.'], 'dp'),
    ('pp8r', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pom', (-.17, 1.4), ['Her two eight-barrelled pom-poms, on their stages abaft her funnel.']),
    ('mg12r', '0.5" Vickers Mk III quad', 12.7, .08, 1500, 'mg', (-.17, 1.4), ['And her two quadruple .5-inch Vickers, on the roofs of B and X.'])]}
FIT = dict(seed=17, dense=1.3, bridges=('Bridge', 'Foretop', 'Shelter_House'))
VIEWS = {'break': ((33, 9, 38), (11, 5, 20), 34), 'port': ((262, 18, 0), (0, 12, 0), 43), 'top': ((0, 270, 0), (0, 0, .01), 42), 'bow': ((-68, 30, 150), (0, 9, 30), 32), 'photo': ((-46, 52, 128), (0, 10, 10), 36), 'quarter': ((74, 34, -158), (0, 7, -30), 32), 'bridge': ((-28, 25, 48), (0, 16, 16), 42), 'bridgeaft': ((29, 31, -12), (0, 15, 8), 44), 'foretop': ((-15, 37, 36), (0, 32, 14.5), 34), 'ahead': ((0, 21, 80), (0, 18, 14), 32),
         'waist': ((36, 25, -34), (2, 9, -10), 44), 'battery': ((-34, 9, 22), (-10, 6, -2), 40), 'funnel': ((25, 28, 30), (0, 17, 3), 44), 'after': ((-28, 22, -62), (0, 10, -32), 42), 'mast': ((22, 27, -2), (0, 17, -22), 44), 'fcsl': ((22, 19, 102), (0, 7, 68), 42), 'stern': ((-26, 13, -122), (0, 3, -80), 40), 'under': ((-32, -15, -114), (0, -4, -72), 34), 'guns': ((23, 19, 72), (0, 10, 42), 36), 'aft': ((21, 16, -76), (0, 7, -46), 42)}
LAMPS = [('sl_gb44', sg*3.75, 15.75, -2.35, sg) for sg in (1, -1)]+[('sl_gb20', sg*5.0, B3+.07, 9.9, sg) for sg in (1, -1)]


D1C = [(5.7, -38.8), (9.6, -32.4), (9.6, -26.3), (11.7, -23.6), (12.2, -19.4), (13.5, -17.2), (13.6, -6.0), (13.6, 6.0), (13.55, 15.6), (12.7, 18.0), (11.75, 20.4), (11.5, ZB-.02)]
def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -36 else 'grey'); dk([(x, FC(z), z) for x, z in D1C[::-1]], lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t381r': 28, 'c152r': 30, 'h102r': 34})


def louvre(A, s, x, y, z, w, h=1.0, n=7):
    A.push(T(s*x, y, z) @ RY(s*pi/2)); A.box(w, h, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.18, .04, .06, 0, -h*.4+h*.8/(n-1)*k, .09, 'dark') for k in range(n)]; A.pop()


# ---- under water ---------------------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(5.7, -50.0, -6.3, 6.4, -71.9, -5.86, ((-70.3, 3.6, 7.2),), 24.0), q(2.3, -60.0, -6.4, 2.7, -79.3, -5.86, ((-77.8, .9, 3.6),), 24.0)])
    rudder(K, [(-8.5, -81.0), (-7.2, -80.8), (-6.0, -81.2), (-5.5, -84.0), (-3.4, -84.4)], [(-8.45, -87.0), (-6.6, -88.7), (-4.6, -88.9), (-3.4, -88.6), (-3.2, -88.0)], .86); rudder(K, [(-8.5, -75.2), (-7.4, -74.8), (-6.2, -75.2)], [(-8.45, -78.1), (-7.4, -78.7), (-6.2, -78.4)], .55); K.lathe([(.36, -6.4), (.36, -4.6)], 0, 0, -76.4, 'y', 18, 'hull')
    bilge_keel(K, L, -26, 30, y=lambda z: -7.6+.5*((z-2)/28)**2, d=.7)


# ---- on her side: her belt's edge, the ledge of her bulges, her scuttles ---------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, L.z(L.stem(v/FT))) for v in (1.2, 3.0, 5.0, 7.0, 9.0, 11, 13, 14.6, 16.0)]], .1, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), FC(z)+.018, z) for z in [lerp(ZB, 91.6, i/90) for i in range(91)]], .06, 6, 'grey'); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.018, z) for z in [lerp(ZB, -93.0, i/130) for i in range(131)]], .06, 6, 'grey')
        strake(F, sg, ZB+.1, 90.5, lambda z: FC(z)-.4, .034, 80); strake(F, sg, ZB, 90, lambda z: lo(z)-.02, .03, 80); strake(F, sg, -91, 86, lambda z: 2.62, .046, 150); strake(F, sg, -74, ZB-.2, lambda z: lo(z)-.36, .028, 90)
        for i in range(44):
            z = -88+4.05*i
            if z > 86: break
            for a, b in (((FC(z)-.42, lo(z)+.05),) if z > ZB+.5 else ())+((lo(z)-.08 if z > ZB else lo(z)-.38, 2.66), (2.58, .3)): z_ = z+(2.0 if b < 2 else 0); F.tube([(sg*(L.half(z_, v)+.004), v, z_) for v in [lerp(a, b, k/5) for k in range(6)]], .017, 5, 'grey')
        for z in (77, 58, 41, 27, 10, -11, -29, -46, -63, -80):                                                                             # rungs up her side
            v = .7; h1 = (FC(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .38
        for z in (85.4, 82.6, 79.6, 76.4, 73, 70.2, 67, 64.4, 61, 58.6, 55.4, 52.4, 49.6, 46, 43, 40.4, 37, 34.2, 31, 28.4, 25.4): scuttle(F, sg, z, FC(z)-1.15, .17)
        for z in (83, 79, 74.4, 71.6, 68.4, 65, 62.2, 59, 56, 53.4, 50): scuttle(F, sg, z, lo(z)-.75, .16)
        for z in (-44, -47.4, -50.6, -54, -57, -60.4, -63.4, -66.8, -70, -73.2, -76.4, -79.4, -82.6, -85.6, -88.4): scuttle(F, sg, z, lo(z)-1.0, .17)
        for z in (-66, -69, -72.4, -75.6, -79, -82): scuttle(F, sg, z, lo(z)-3.0, .15)
        for z in (64, 47, 29, 13, -4, -20, -36, -53, -71): t = FC(z) if z > ZB else lo(z); F.tube([(sg*(L.half(z, t-.5)-.05), t-.5, z)]+[(sg*(L.half(z, v)+.065), v, z) for v in [lerp(t-.6, 1.6 if abs(z) < 40 else .9, k/6) for k in range(7)]], .05, 6, 'grey')
        one_anchor(F, sg, 85.4, FC(85.4)-1.75, 1.3)
        q = [(sg*(L.half(z, 5.6)+.22), 5.6, z) for z in [lerp(47, 33, i/7) for i in range(8)]]; F.tube(q, .13, 10, 'wood'); [F.cube(.38, .1, .16, a-sg*.12, b-.17, c, 'grey') for a, b, c in q[::3]]                                                 # her boat boom
        z0, z1 = -50.6, -44.4; x, v = sg*(ME(-47.5)+.5), lo(-47.5)-.55; F.stairs((x, v-.05, z0), (x, v+.02, z1), .85); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.45, v-.13, e), .08, .1, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]
    one_anchor(F, -1, 80.6, FC(80.6)-1.85, 1.2)


# ---- her battery: each gun in its bay under the forecastle deck -------------------------------------------------------------------------------------------------------
def bay(xg, zg, xo): i = xg-1.12; return [(xo, zg-1.12), (i, zg+1.12), (i, zg+1.5), (lerp(i, xo, .45), zg+3.1), (lerp(i, xo, .82), zg+4.8), (xo, zg+6.2)]
XO = 13.12
W1 = [(4.9, -38.4), (9.1, -32.0), (9.1, -26.0), (10.4, -24.2), (10.5, -20.9), (10.65, -17.6), (11.0, -17.15), (XO-.1, -14.85)]+bay(*C1[2], XO)+bay(*C1[1], XO)+bay(*C1[0], XO)+[(13.05, 16.2)]
def battery(out):
    A = P('Battery'); out.append(A); o = mirror(W1); A.prism(o, lambda x, z: L.main_y(z)-.08, lambda x, z: FC(z)+.0, 'grey', top=False, bottom=False)
    zz = [ZB+.02, 21.0, 19.0, 17.4, 16.2]; X0, X1 = L.half(ZB, L.main_y(ZB)), 11.5; t = lambda z: max(0, (ZB-z)/(ZB-16.2)); e = lambda z: next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(D1C, D1C[1:]) if a[1] <= min(z, D1C[-1][1]) <= b[1])-.03
    for sg in (1, -1):
        skin(A, sg, [(lerp(X0, 13.05, t(z)**.8), L.main_y(z)-.08, z) for z in zz], [(min(e(z), 13.06), FC(z)+.01, z) for z in zz], n=4)
        A.tube([(sg*x, FC(z)-.02, z) for x, z in D1C], .085, 6, 'grey'); A.tube([(sg*(x+.02), L.main_y(z)+.05, z) for x, z in W1[1:]], .05, 5, 'grey'); A.tube([(sg*(x+.02), FC(z)-.4, z) for x, z in W1[1:]], .03, 5, 'grey')
        for x, z in C1: A.lathe([(1.45, L.main_y(z)-.1-CY), (1.45, -.03), (1.3, .02), (0, .02)], sg*x, CY, z, 'y', 40, 'grey'); A.lathe([(0, -.02), (1.34, -.02), (1.34, .06), (0, .06)], sg*x, FC(z)-.08, z, 'y', 36, 'grey')
        for z in (15.0, 7.0, -.9, -14.4, -25.0): x = 13.3 if z > -20 else 9.3; A.beam((sg*(x-.1), L.main_y(z), z), (sg*(x+.0), FC(z)-.08, z), .14, .14, 'grey') if z > -20 else None                       # stanchions under the deck's edge
        for z in (-21, -28.5, -34.0): bitt(A, sg*(L.half(z, 4.2)-.6), L.main_y(z), z, 0, .15, .46, .76)
        for z in (-33.0, -24.0, -13.0, -1.8, 6.0, 14.0): A.lathe([(.11, 0), (.11, .06), (.055, .1), (.055, .24), (0, .26)], sg*(L.half(z, 4.2)-.22), L.main_y(z), z, 'y', 8, 'grey')
    for i, (a, b) in enumerate(zip(W1, W1[1:])):
        l = math.dist(a, b)
        if i in (0, 1, 3, 4): lit(A, a, b, 5.75, 1.9)
    doors(A, W1[1], W1[2], 4.42, (.5,), .74, 1.7); doors(A, W1[3], W1[4], 4.42, (.62,), .74, 1.7); rng = random.Random(5); [wall_gear(A, a, b, 4.45, 6.6, [(.5, .12)], rng) for a, b in (W1[1:3], W1[3:5])]
    W = P('Lifelines'); out.append(W)
    for sg in (1, -1): lines_on(W, side([(x-.12, z) for x, z in D1C if z > -31.5], sg), lambda x, z: FCD(x, z)-.02, every=2.0); lines_on(W, [(sg*(L.half(z, 4.2)-.12), z) for z in [lerp(-38, 15.9, i/30) for i in range(31)]], lambda x, z: L.main_y(z), every=2.2)
    for sg in (1, -1): A.stairs((sg*7.6, Q(7.6, -40.2), -37.2), (sg*7.6, FCD(7.6, -34.0), -34.4), .85)


def bitt(p, x, y, z, a, r, h, d):
    with p.at(T(x, y, z) @ RY(a)): p.box(d*.9, .08, d*2.1, 0, .04, 0, .02, 'grey'); [p.lathe([(r, 0), (r, h*.8), (r*1.25, h*.86), (r*1.25, h), (0, h+.03)], 0, .06, e*d*.62, 'y', 14, 'grey') for e in (-1, 1)]


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 72.0, 82.6
    for sg in (1, -1):
        xc, xh = sg*1.75, sg*2.5; n = 26; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.2, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.15, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.56, zc+.72)], .1); F.cable([(xc-sg*.75, U(xc, zc)+.48, zc+.1), (xc-sg*.86, U(xc, zc)+.2, zc-1.0), (xc-sg*.44, U(xc, zc)+.16, zc-1.9)], .1)
        F.lathe([(.7, 0), (.7, .18), (.54, .34), (.4, .34), (.38, .02), (0, .02)], xh, U(xh, zh), zh+.15, 'y', 26, 'grey')
        for t in (.26, .58): x, z = f(t); F.box(.56, .32, 1.1, x, U(x, z)+.18, z, .04, 'grey'); F.beam((x, U(x, z)+.32, z), (x, U(x, z)+.72, z-.46), .09, .09, 'dark')
        for x, z, k in ((xc, zc, .95), (sg*3.9, 67.2, .6)):
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.3, -.05), (1.3, .08), (1.1, .14), (.92, .3), (.68, .5), (.62, .95), (.74, 1.3), (.94, 1.42), (.96, 1.5), (.96, 1.82), (.86, 1.9), (0, 1.94))], x, v, z, 'y', 36, 'grey'); [F.box(.2*k, .16*k, .05, x+.96*k*math.sin(a), v+1.66*k, z+.96*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(8): a = 2*pi*i/8; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.06, .2), (.8, .44), (.68, .8), (.74, 1.12), (.91, 1.38))], .055*k, 5, 'dark')
            F.bolts(16, 1.18*k, x, v+.08*k, z, r=.026)
        for x, z, r, h, w in ((1.2, 88.0, .28, .7, 0), (2.9, 79.0, .34, .8, 1), (3.9, 75.4, .34, .8, 0), (5.2, 70.6, .36, .85, 0), (5.9, 66.0, .38, .9, 1), (2.6, 65.6, .34, .8, 0), (7.4, 60.6, .38, .9, 0), (7.9, 56.8, .36, .85, 1), (8.4, 45.0, .38, .9, 0), (9.0, 41.0, .36, .85, 1), (9.6, 33.6, .36, .85, 0), (9.9, 28.4, .38, .9, 0)): fungo(F, sg*x, U(x, z), z, r, h, bool(w))
        for x, z, w, l in ((4.6, 73.0, .9, 1.3), (6.6, 63.4, .95, 1.4), (7.6, 47.4, 1.0, 1.4), (8.2, 38.2, 1.0, 1.4), (9.0, 30.6, .95, 1.3)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, a in ((4.8, 77.2, .3), (7.2, 58.6, .25), (9.6, 43.0, pi/2), (10.4, 26.2, pi/2)): hosereel(F, sg*x, U(x, z), z, sg*a, .44, .68)
        cable_drum(F, sg*5.0, U(5.0, 61.6), 61.4, 0, .6, .95); us.paravane(F, sg*8.7, U(8.7, 50)+.45, 52.0, pi); F.locker(sg*2.4, U(2.4, 78), 77.6, 1.3, .85, .6, .2*sg, 'grey'); F.locker(sg*2.2, U(2.2, 59), 60.2, 1.4, .85, .6, 0, 'grey')
        q = side([(8.3, 57.0), (5.6, 60.4), (2.8, 63.0), (.02, 64.4)], sg); hh = .85; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .06); F.tube([(a, U(a, b)+hh, b) for a, b in q], .05, 6, 'grey')                              # her breakwater, its knees behind
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.03)); F.side([(0, 0), (0, hh-.05), (-.1, hh-.05), (-.7, .06), (-.7, 0)], .04, 0, mat='grey'); F.pop()
        F.tube([(sg*10.2, U(10.2, 40)+.55, 45.6), (sg*10.5, U(10.5, 30)+.55, 28.6)], .13, 10, 'wood'); [F.box(.3, .5, .2, sg*lerp(10.2, 10.5, t), U(10.3, 38)+.22, lerp(45.6, 28.6, t), .02, 'grey') for t in (.08, .5, .92)]                                     # a spare spar on its crutches
    for z, w, l in ((84.6, .8, 1.0), (76.4, .9, 1.2), (69.0, 1.0, 1.4), (58.2, 1.2, 1.5)): hatch(F, 0, U(0, z), z, w, l)
    v = U(0, 80.4); F.lathe([(.76, 0), (.76, .1), (.52, .2), (.48, .48), (0, .48)], 0, v, 80.4, 'y', 24, 'grey'); F.box(.94, .7, .76, 0, v+.8, 80.4, .05, 'grey'); [F.cyl(.18, .16, q*.55, v+.82, 80.4, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(90.4), fr(86.6), 1.5); K_.lines(F, fr(82.0), fr(ZB+.3), 1.75); K_.gear(F, tuple(fr(z) for z in (87.0, 74.0, 63.0, 48.0, 34.0)), tuple(fr(z) for z in (70.0, 54.0, 40.0)), (), nets=(), rafts=())
    b = U(0, 90.2); F.tube([(.26, b, 90.2), (.26, b+5.4, 90.5)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .09), (0, .14)], .26, b+5.4, 90.5, 'y', 10, 'grey'); [F.rod((.26+q*.6, b, 89.2), (.26, b+2.8, 90.35), .03, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her guns, her four-inch guns' seats, her pom-poms' stages -------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = BR
    for i, (z, y1) in enumerate(TT):
        b = (U(0, z) if i < 2 else Q(0, z))-.06; v1 = y1-.55; A.lathe([(r, b-.35), (r, v1-.12), (r+.07, v1-.09), (r+.07, v1-.02), (r-.12, v1), (0, v1)], 0, 0, z, 'y', 84, 'grey'); A.ring(r+.02, .05, 0, b+.06, z, 'y', 84, 5, 'grey')
        A.lathe([(4.2, v1-.02), (4.2, v1+.1), (0, v1+.1)], 0, 0, z, 'y', 72, 'dark')
        [A.beam(((r+.005)*math.sin(a), b+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), v1-.14, z+(r+.005)*math.cos(a)), .2, .02, 'grey') for a in [2*pi*(k+.5)/16 for k in range(16)]]
        with A.at(T(0, 0, z) @ RY(0 if i < 2 else pi)):
            for s in (1, -1):
                if i == 1:
                    for a in (.26, .62, .98): A.push(RY(s*a)); A.box(.9, 2.4, .18, 0, b+1.75, r+.07, .06, 'grey'); A.pop()                                        # the lockers stood round B's
                if i in (1, 2): A.push(RY(s*1.35)); A.rungs(0, b+.4, v1-.1, r, 'z+', .38, .33, .11); A.pop()
                A.push(RY(s*(1.75 if i in (1, 2) else 1.2))); A.tube([(-1.0, b+.95, r+.03), (0, b+.9, r+.22), (1.0, b+.95, r+.03)], .14, 9, 'canvas'); A.pop()
    G = P('Gun_Seats'); out.append(G)
    for s in (1, -1):
        for x, z, _ in H4:
            G.lathe([(1.95, SD-.02), (1.95, SD+.07), (1.85, SD+.11), (0, SD+.13)], s*x, 0, z, 'y', 46, 'grey'); [ready_box(G, s*x-s*2.75, SD, z+e, 1.1, .85, .5, -s*pi/2) for e in (-1.5, 1.5)]
        x, y, z = PP; round_(G, s*x, z, [(1.5, SD-.02), (1.5, SD+.12), (1.3, SD+.25), (1.25, y-.75), (2.75, y-.14), (2.8, y-.1), (2.8, y), (0, y)], 54, beads=((1.28, SD+1.5), (2.8, y-.05))); shield(G, ring_of(s*x, z, 2.74, 0, 2*pi, 42)[:42], y-.1, y+.98, closed=True, every=1.05)
        [G.beam((s*x+1.27*math.sin(a), y-1.1, z+1.27*math.cos(a)), (s*x+2.6*math.sin(a), y-.16, z+2.6*math.cos(a)), .07, .16, 'grey') for a in [2*pi*(k+.5)/12 for k in range(12)]]
        with G.at(T(s*x, 0, z) @ RY(s*2.5)): G.door(0, SD+.16, 1.3, 'z+', .62, 1.5); G.rungs(.0, SD+2.0, y+.9, 2.62, 'z+', .36, .33, .14)
        [ready_box(G, s*x+2.35*math.sin(a), y, z+2.35*math.cos(a), .9, .75, .42, a) for a in (s*-1.2, s*-2.0, 3.0)]


# ---- the house her shelter deck lies on ---------------------------------------------------------------------------------------------------------------------------------------
HS = [(3.6, -31.4), (5.1, -30.2), (5.5, -24.6), (7.4, -21.6), (7.7, -18.0), (7.7, -4.0), (7.7, 12.0), (6.6, 16.8), (5.5, 20.6), (4.7, 27.0), (4.4, 30.3)]
DS = [(3.8, -31.7), (5.35, -30.4), (5.8, -24.8), (9.4, -21.4), (12.3, -17.4), (12.75, -14.6), (12.75, 6.6), (11.8, 9.4), (8.6, 13.2), (7.0, 17.2), (5.8, 20.8), (4.95, 27.1), (4.55, 30.5)]
def shelter(out):
    A = P('Shelter_House'); out.append(A); rng = random.Random(16); storey(A, HS, FC(0)-.02, SD-.13, {1: (.5,), 3: (.5,), 5: (.2, .55, .85), 6: (.3, .8), 8: (.4,)}, 8.45, rng, 1.8, .02, foot=FCD); deck_plate(A, mirror(DS), SD, .13)
    W = P('Shelter_Rails'); out.append(W)
    for s in (1, -1):
        for z in (-16.4, -11.4, -6.2, -1.2, 3.4, 7.2): A.tube([(s*12.45, FCD(12.4, z), z), (s*12.45, SD-.13, z)], .1, 10, 'grey'); A.lathe([(.22, 0), (.22, .04), (.1, .1)], s*12.45, FCD(12.4, z), z, 'y', 12, 'grey'); A.beam((s*7.7, SD-.24, z), (s*12.6, SD-.2, z), .1, .2, 'grey')
        for z, w in ((-13.0, 1.7), (-8.4, 1.7), (1.6, 1.7), (8.6, 1.5)): louvre(A, s, 7.72, 8.0, z, w)
        lines_on(W, side([(x-.1, z) for x, z in DS[2:]], s), SD, every=1.7); lines_on(W, side([(3.7, -31.55), (5.2, -30.3), (5.65, -24.9)], s), SD, every=1.5)
        A.stairs((s*11.6, FCD(11.6, -21.6), -21.8), (s*11.0, SD, -18.8), .8)
        A.stairs((s*9.3, FCD(9.3, 16.6), 16.6), (s*9.3, SD, 12.9), .8); [A.rungs(s*7.72, FC(0)+.3, SD-.2, z, 'x+' if s > 0 else 'x-', .4, .33, .11) for z in (-2.4, 10.6)]
        for x, z, r, h in ((4.9, -27.0, .36, .9), (6.6, -20.4, .38, .95), (8.9, -15.4, .36, .9), (9.2, -5.6, .36, .85), (8.2, 7.4, .38, .95), (6.2, 13.8, .34, .8), (3.9, 28.8, .34, .8), (3.6, -25.0, .36, .9)): fungo(A, s*x, SD, z, r, h)
        cowl(A, s*4.6, SD, -1.0, 0, .4, 2.2); cowl(A, s*5.2, SD, 9.0, 0, .36, 2.0); hosereel(A, s*8.7, SD, -17.4, s*pi/2, .42, .65); hosereel(A, s*7.4, SD, 11.4, s*1.0, .42, .65); hatch(A, s*9.2, SD, -7.6, .95, 1.4); A.locker(s*4.2, SD, 29.0, 1.0, .75, .5, s*.2, 'grey')
        for z in (-26.4, 24.6): x = 5.52 if z < 0 else 5.12; A.push(T(s*x, 8.05, z) @ RY(s*pi/2)); A.tube([(1.35*math.cos(a), .52*math.sin(a), .16) for a in [2*pi*i/20 for i in range(20)]], .17, 8, 'canvas', closed=True); A.pop()                                # a float lashed up on the wall
    lines_on(W, [(-3.7, -31.55), (3.7, -31.55)], SD, every=1.5)


# ---- her conning tower and the hood that turns on it ---------------------------------------------------------------------------------------------------------------------------------
def conning_tower(out):
    A = P('Conning_Tower'); out.append(A); y1 = 13.3; o = [(1.35, 20.5), (2.7, 21.6), (2.95, 23.0), (2.6, 24.4), (1.15, 27.0)]; A.prism(mirror(o), SD-.02, y1, 'grey', bottom=False); [A.tube([(x*1.004, y, z*1.0+.0) for x, z in mirror(o)], .035, 5, 'grey', closed=True) for y in (SD+.08, y1-.06, y1-1.5)]
    for a, b in zip(o, o[1:]): ports_(A, a, b, y1-.85)
    A.door(0, SD+.14, 20.49, 'z-', .72, 1.7); [A.rungs(q*.9, SD+.3, y1, 20.49, 'z-', .34, .33, .11) for q in (1,)]; [A.tube([(q*2.98, y, 22.4), (q*3.12, y, 22.4), (q*3.12, y, 23.4), (q*2.98, y, 23.4)], .016, 4, 'rail') for q in (-1, 1) for y in (10.2, 10.7, 11.2)]
    c = CZ; A.lathe([(2.05, y1-.02), (2.05, y1+.16), (1.9, y1+.24), (1.9, y1+.5), (1.95, y1+.56), (1.55, y1+2.35), (1.42, y1+2.5), (0, y1+2.56)], 0, 0, c, 'y', 48, 'grey'); A.bolts(26, 1.98, 0, y1+.16, c, r=.024); A.ring(1.76, .024, 0, y1+1.4, c, 'y', 48, 5, 'grey')
    for q in (-1, 1): A.box(.3, .42, .2, q*.38, y1+1.75, c+1.6, .03, 'grey', RX(-.2)); A.cube(.18, .28, .03, q*.38, y1+1.76, c+1.72, 'black')
    A.box(8.6, .82, .95, 0, y1+2.75, c-.55, .1, 'grey'); [A.box(.5, .5, .16, q*3.95, y1+2.78, c-.02, .03, 'grey') for q in (-1, 1)]; [A.cube(.34, .32, .03, q*3.95, y1+2.78, c+.075, 'glass') for q in (-1, 1)]; [A.beam((q*1.2, y1+1.9, c-.5), (q*2.9, y1+2.36, c-.55), .1, .18, 'grey') for q in (-1, 1)]


def ports_(A, a, b, y):
    l = math.dist(a, b)
    for sg in (1, -1):
        x, z = (a[0]+b[0])/2, (a[1]+b[1])/2; w = math.atan2(-(b[1]-a[1]), b[0]-a[0]); n = Vector((b[1]-a[1], 0, a[0]-b[0])).normalized()
        with A.at(T(sg*x, y, z) @ RY(sg*math.atan2(n.x, n.z))): [(A.box(.56, .2, .12, e*.42, 0, .01, .03, 'grey'), A.cube(.4, .07, .03, e*.42, 0, .08, 'black')) for e in ((-1, 1) if l > 1.7 else (0,))]


# ---- her bridge: four levels round the foot of her foremast ------------------------------------------------------------------------------------------------------------------------------
G1 = [(4.6, 8.7), (5.3, 9.6), (5.3, 14.6), (4.6, 16.8), (3.0, 18.4), (1.2, 18.9)]
G2 = [(4.3, 9.0), (4.7, 9.8), (4.7, 14.4), (4.1, 16.6), (2.7, 18.0), (1.0, 18.5)]
PW = [(4.6, 8.4), (7.6, 9.0), (7.9, 11.2), (7.2, 13.6), (5.4, 15.4), (4.8, 17.2), (3.2, 18.8), (1.2, 19.4)]                              # her signal deck, its wings
G3 = [(4.0, 9.2), (4.9, 10.0), (4.9, 11.4), (4.9, 14.6), (4.3, 16.8), (2.9, 18.4), (1.1, 19.0)]
G4 = [(3.4, 9.4), (4.3, 10.2), (4.3, 14.4), (3.7, 16.3), (2.5, 17.6), (.9, 18.1)]
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 32; rng = random.Random(44); storey(B, G1, SD, B1, {2: (.3, .75),}, SD+1.95, rng, 1.5, .12); storey(B, G2, B1, B2-.13, {2: (.5,)}, B1+1.75, rng, 1.4, .02)
    f = whole(PW); deck_plate(B, mirror(PW), B2, .13); shield(B, f, B2-.13, B2+1.12, every=1.05); plated(B, f, B2-.09, B2+1.08, 1.3); lines_on(B, [(-4.5, 8.5), (4.5, 8.5)], B2, every=1.3)
    for s in (1, -1):
        for z in (9.6, 11.2, 12.8): bracket(B, (s*4.72, z), (s*(7.3 if z < 12 else 7.0), z), B2-.13, 1.5, .055)
        for (x, z), (a, b) in (((4.9, 16.8), (4.0, 16.6)), ((3.3, 18.5), (2.6, 17.9))): bracket(B, (s*a, b), (s*x, z), B2-.13, .9, .05)
        lines_on(B, side([(4.5, 8.85), (5.15, 9.7), (5.15, 14.6), (4.5, 16.7), (2.95, 18.25), (1.1, 18.75)], s), B1, every=1.3)
        signal12(B, s*7.2, B2, 10.0, s*pi/2); pelorus(B, s*6.8, B2, 12.4); flagbag(B, s*5.9, B2, 9.4, 1.2); glasses(B, s*5.2, B2, 15.4, s*1.0); glasses(B, s*3.4, B2, 18.2, s*.5); voicepipes(B, s*5.2, B2, 13.2, s*pi/2, 3); B.locker(s*5.6, B2, 14.2, .9, .8, .45, s*.9, 'grey'); sight(B, s*6.9, B2, 11.2, s*1.6)
        x = s*7.95; B.box(.2, .32, .56, x, B2+.7, 11.4, .02, 'dark'); B.lathe([(.08, 0), (.08, .16), (0, .2)], x+s*.03, B2+.62, 11.6, 'y', 12, 'glass')
        for z, y0, y1, X in ((13.6, SD, B1, 5.32), (11.4, B1, B2-.1, 4.72)): B.rungs(s*X, y0+.2, y1, z, 'x+' if s > 0 else 'x-', .4, .33, .11)
    # the compass bridge: a wall, a band of windows all round the front, a pale sloped roof like a turtle's back
    o = mirror(G3); B.prism(o, B2-.02, B3+.9, 'grey', top=False, bottom=False); [B.tube([(x*1.003, y, z) for x, z in o], .035, 5, 'grey', closed=True) for y in (B2+.08, B3-.05, B3+.88)]; w = whole(G3)
    windows(B, [q for q in w if q[1] > 11.3], B3+1.31, .7, .56, .82, .14); hi = B3+1.72; B.prism(mirror([(x-.03, z) for x, z in G3]), B3+.86, B3+.9, 'grey', bottom=False)
    for a, b in zip(o, o[1:]+o[:1]):
        if a[1] < 11.5 and b[1] < 11.5: B.wall([a, b], B3+.86, hi, .06, 'grey')
    k_ = lambda q, s, dz: (q[0]*s, (q[1]-13.6)*s+13.6+dz); e0, e1 = [k_(q, 1.045, 0) for q in o], [k_(q, .84, -.1) for q in o]; n = len(o); B.prism(e0, hi-.02, hi+.06, 'grey'); B.add([(x, hi+.06, z) for x, z in e0]+[(x, B4-.1, z) for x, z in e1], [(i, (i+1) % n, n+(i+1) % n, n+i)[::-1] for i in range(n)], 'grey'); B.prism(e1, B4-.12, B4-.1, 'grey')
    [B.tube([(a[0], hi+.07, a[1]), (b[0], B4-.09, b[1])], .03, 5, 'grey') for a, b in zip(e0, e1)]; B.tube([(x, B4-.09, z) for x, z in e1], .035, 5, 'grey', closed=True)
    for s in (1, -1):
        for z in (10.8, 12.6): B.port(s*4.9, B2+1.75, z, 'x+' if s > 0 else 'x-', .16)
        lit(B, G3[4], G3[5], B2+1.75, 1.2, .16, (s,)); B.door(s*4.9, B2+.12, 13.9, 'x+' if s > 0 else 'x-', .66, 1.6)
        # the lamps' little wings by her compass bridge
        x, z = 4.6, 9.9; o_ = ring_of(s*5.0, z, 1.05, 0, 2*pi, 22)[:22]; B.prism(o_, B3-.02, B3+.06, 'grey'); shield(B, o_, B3-.02, B3+.62, closed=True, every=1.0); [B.rod((s*(5.0+.6), B3-.02, z+e), (s*4.9, B3-1.2, z+e*.6), .05, 6, 'grey') for e in (-.5, .5)]
    # the open bridge over it, slatted screens round it
    y = B4; f = whole(G4); deck_plate(B, mirror(G4), y, .1); shield(B, f, y-.1, y+1.2, every=1.0); [B.tube([(x*1.012, y+h, z+.02) for x, z in f if z > 11], .035, 5, 'grey') for h in (.3, .6, .9)]; windscreen(B, [q for q in f if q[1] > 14], y+1.2); lines_on(B, [(-3.3, 9.5), (3.3, 9.5)], y, every=1.1)
    pelorus(B, 0, y, 16.9); [glasses(B, s*3.6, y, 13.6, s*1.2) for s in (1, -1)]; [glasses(B, s*2.6, y, 16.4, s*.6) for s in (1, -1)]; [voicepipes(B, s*1.2, y, 17.3, 0, 3) for s in (1, -1)]; [sight(B, s*3.6, y, 11.6, s*1.7) for s in (1, -1)]; [stand_box(B, s*2.2, y, 11.0, pi, 1) for s in (1, -1)]; B.box(1.6, .9, .5, 0, y+.45, 17.35, .04, 'grey'); B.cube(1.3, .02, .36, 0, y+.92, 17.35, 'white')


# ---- her tripod foremast and what it carries --------------------------------------------------------------------------------------------------------------------------------------------------
TF = [(1.7, 11.9), (2.9, 12.6), (3.0, 15.6), (2.2, 17.4), (.8, 18.3)]
def foretop(out):
    M = P('Foremast'); out.append(M); z = MF; pole(M, (0, B4-.2, z), (0, FP-.2, z), lambda y: .74); [M.ring(.75, .03, 0, y, z, 'y', 28, 5, 'grey') for y in (22.6, 24.6, 26.4)]; M.rungs(0, B4+.2, 27.4, z-.74, 'z-', .38, .33, .11)
    J = Vector((0, 29.8, 13.4))
    for s in (1, -1): A = Vector((s*4.9, SD, 8.1)); M.tube([A, J+Vector((s*.2, 0, 0))], .36, 16, 'grey'); M.lathe([(.75, 0), (.75, .12), (.46, .35)], s*4.9, SD, 8.1, 'y', 22, 'grey'); [M.ring(.37, .03, *A.lerp(J, t), 'y', 18, 5, 'grey') for t in (.62, .74, .86)]
    # the look-outs' brackets, the star-shaped stage with the drum on it
    for s in (1, -1): y = 24.7; o = ring_of(s*2.05, z+.2, .75, 0, 2*pi, 18)[:18]; M.prism(o, y-.08, y, 'grey'); lines_on(M, o+o[:1], y, h=.95, wires=2, every=.8); glasses(M, s*2.1, y, z+.4, s*1.0); M.beam((s*.7, y-1.1, z), (s*1.9, y-.1, z+.1), .1, .3, 'grey')
    y = 27.7; o = mirror([(1.2, 11.7), (2.9, 12.3), (2.3, 14.8), (1.5, 17.2), (.5, 17.7)]); M.prism(o, y-.1, y, 'grey'); M.prism(o, y-.001, y+.001, 'deck', bottom=False); lines_on(M, o+o[:1], y, h=.95, wires=3, every=1.0); m = len(o); c = (0, y-2.4, 14.5)
    M.add([(x, y-.1, z_) for x, z_ in o]+[(.74*math.sin(math.atan2(x, z_-14.7)), y-2.5, 14.7+.74*math.cos(math.atan2(x, z_-14.7))) for x, z_ in o], [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)], 'grey')
    round_(M, 0, 15.4, [(1.62, y), (1.62, y+.1), (1.55, y+.14), (1.55, y+2.0), (1.62, y+2.04), (1.62, y+2.12), (0, y+2.12)], 40, beads=((1.56, y+.7), (1.56, y+1.35))); [M.box(.42, .26, .1, 1.56*math.sin(a), y+1.68, 15.4+1.56*math.cos(a), .02, 'grey', RY(a)) for a in (-1.5, -1.0, -.5, 0, .5, 1.0, 1.5)]; [M.cube(.32, .16, .03, 1.62*math.sin(a), y+1.68, 15.4+1.62*math.cos(a), 'black', RY(a)) for a in (-1.5, -1.0, -.5, 0, .5, 1.0, 1.5)]; M.door(0, y+.16, 13.86, 'z-', .56, 1.4)
    B = P('Foretop'); out.append(B); B.crease = 32; o = mirror(TF); f = whole(TF); y = FP; B.prism(o, y-.12, y, 'grey', top=False)
    # her starfish: two broad brackets out to the yards, plated under
    for s in (1, -1):
        T3 = [(s*2.6, 12.0), (s*2.6, 16.2), (s*6.4, 13.3), (s*6.4, 12.7)]; B.prism(T3 if s < 0 else T3[::-1], y-.5, y-.36, 'grey'); B.add([(s*2.3, y-.5, 12.4), (s*2.3, y-.5, 15.6), (s*.7, y-2.3, 14.6), (s*.7, y-2.3, 13.6), (s*6.2, y-.5, 13.0)], [(0, 3, 4), (1, 4, 2), (3, 2, 4), (4, 3, 0), (2, 4, 1), (4, 2, 3)], 'grey')
        B.tube([(s*6.2, y-.42, 13.0), (s*9.6, y-.1, 13.0)], .09, 8, 'grey'); [B.lathe([(.05, 0), (.04, .4), (.09, .44), (.09, .64), (0, .68)], s*x, y-.2, 13.0, 'y', 8, 'dark') for x in (7.6, 9.4)]; B.rod((s*9.4, y-.12, 13.0), (s*9.4, y-.7, 13.0), .02, 5, 'dark')
        [B.rod((s*x, y-.45, 13.0), (s*(3.2+.3*x), B4+1.0, 9.6), .008, 3, 'rail') for x in (4.4, 5.4, 6.6, 7.8)]
    B.add([(x, y-.12, z_) for x, z_ in o]+[(.75*math.sin(math.atan2(x, z_-14.7)), y-1.9, 14.7+.75*math.cos(math.atan2(x, z_-14.7))) for x, z_ in o], [(i, (i+1) % len(o), len(o)+(i+1) % len(o), len(o)+i) for i in range(len(o))], 'grey')
    B.prism(o, y-.02, y+1.2, 'grey', top=False, bottom=False); [B.tube([(x*1.004, y+h, z_) for x, z_ in o], .03, 5, 'grey', closed=True) for h in (.05, .6, 1.2)]; windows(B, f, y+1.6, .66, .52, .8, .12); B.prism(o, y+1.16, y+1.2, 'grey', bottom=False)
    hi = y+2.0; o1 = [(x*1.05, (z_-15)*1.05+15) for x, z_ in o]; o2 = [(x*.7, (z_-15)*.7+15) for x, z_ in o]; m = len(o); B.prism(o1, hi-.02, hi+.06, 'grey'); B.add([(x, hi+.06, z_) for x, z_ in o1]+[(x, FR_, z_) for x, z_ in o2], [(i, (i+1) % m, m+(i+1) % m, m+i)[::-1] for i in range(m)], 'grey'); B.prism(o2, FR_-.02, FR_, 'grey'); a, b = o[0], o[-1]; B.wall([a, b], y+1.18, hi, .06, 'grey')
    B.door(0, y+.1, 11.89, 'z-', .6, 1.05)
    # the director over it: its drum, its box, the rangefinder through it, the twin troughs of its radar on top
    c = 14.6; B.lathe([(1.2, FR_-.05), (1.2, FR_+.1), (1.02, FR_+.2), (.98, FD_-.3), (1.35, FD_-.05), (1.35, FD_), (0, FD_)], 0, 0, c, 'y', 34, 'grey'); y = FD_
    B.side([(c-1.4, y), (c+1.35, y), (c+1.15, y+1.75), (c-1.2, y+1.75)], 2.3, 0, mat='grey'); B.box(2.5, .08, 2.7, 0, y+1.78, c-.02, .02, 'grey'); [B.box(.5, .36, .14, q*.62, y+1.15, c+1.27, .03, 'grey') for q in (-1, 0, 1)]; [B.cube(.36, .2, .03, q*.62, y+1.15, c+1.36, 'glass') for q in (-1, 0, 1)]; B.cube(2.2, .05, .3, 0, y+1.4, c+1.32, 'grey')
    for q in (-1, 1): B.lathe([(.3, 0), (.3, .1), (.22, .14), (.2, 1.45), (.27, 1.5), (.27, 1.95), (0, 1.97)], q*1.15, y+.95, c-.1, 'x' if q > 0 else '-x', 20, 'grey'); B.cube(.26, .22, .03, q*2.85, y+.95, c+.18, 'glass'); B.door(q*1.16, y+.1, c-.75, 'x+' if q > 0 else 'x-', .5, 1.3); B.beam((q*.9, y+1.8, c), (q*.9, y+2.35, c), .08, .08, 'grey')
    for h in (2.4, 2.95):                                                                                                                       # each trough a half-round of slats
        for k in range(7): a = lerp(-1.35, 1.35, k/6); B.tube([(-1.9, y+h+.25*math.sin(a), c+.25-.25*math.cos(a)), (1.9, y+h+.25*math.sin(a), c+.25-.25*math.cos(a))], .016, 5, 'dark')
        for x in (-1.9, -.95, 0, .95, 1.9): B.tube([(x, y+h+.25*math.sin(a), c+.25-.25*math.cos(a)) for a in [lerp(-1.35, 1.35, i/8) for i in range(9)]], .022, 5, 'dark')
        B.rod((-1.8, y+h, c+.3), (1.8, y+h, c+.3), .025, 6, 'brass')
    B.beam((-.9, y+2.35, c), (.9, y+2.35, c), .1, .1, 'grey'); [B.rod((q*.9, y+2.35, c), (q*.9, y+3.0, c+.02), .035, 6, 'grey') for q in (-1, 1)]
    # her topmast abaft it, the birdcage of a direction finder at its head
    pole(M, (0, FP-1.6, 12.5), (0, 44.6, 12.5), lambda v: lerp(.2, .07, (v-30)/14.6)); yard_on(M, 40.2, 12.5, 2.4, .045, drops=(.5, .9)); b0 = 43.0; [M.ring(.75, .025, 0, v, 12.5, 'y', 20, 5, 'grey') for v in (b0, b0+1.5)]; [M.rod((.75*math.sin(a), b0, 12.5+.75*math.cos(a)), (.75*math.sin(a), b0+1.5, 12.5+.75*math.cos(a)), .02, 5, 'grey') for a in [2*pi*k/8 for k in range(8)]]; [M.rod((0, b0-.7, 12.5), (.74*math.sin(a), b0, 12.5+.74*math.cos(a)), .022, 5, 'grey') for a in [2*pi*k/4 for k in range(4)]]


# ---- her funnel: tall and plain, a cap that slants up to its fore side ------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    A = P('Funnel'); out.append(A); N = 60; a, b = 2.15, 3.62; z = FZ; ring = lambda y, k=0.0: [(x*(1+k/a), y, z+q*(1+k/b)) for x, q in oval(a, b, N, .3)]; y0, yr = SD, 22.4
    A.loft([ring(y0-.02, .4), ring(y0+1.15, .4), ring(y0+1.5, .0)], 'grey', caps=False); A.tube(ring(y0+.06, .42), .04, 5, 'grey', closed=True); A.tube(ring(y0+1.15, .41), .035, 5, 'grey', closed=True); lv = [y0+1.5+(yr-y0-1.5)*i/7 for i in range(8)]; A.loft([ring(y) for y in lv], 'grey', caps=False); [A.tube(ring(y, .006), .026, 5, 'grey', closed=True) for y in lv[1:-1]]
    [A.tube([p for p in (ring(y0+1.5, .006)[i], ring(yr, .006)[i])], .018, 4, 'grey') for i in range(0, N, 5)]; A.loft([ring(yr-.12, .02), ring(yr-.05, .16), ring(yr+.1, .16), ring(yr+.16, .02)], 'grey', caps=False)
    top = lambda q: yr+1.0+1.5*((q-z+b)/(2*b))**.8; o = ring(yr+.1); hood = [[(x, lerp(yr+.1, top(q), t), q) for x, _, q in o] for t in (0, .5, 1)]; A.loft(hood, 'black', caps=False); inn = [[(x*.965, y, z+(q-z)*.975) for x, y, q in r] for r in ([(x, yr-1.5, q) for x, _, q in o], hood[2])]; A.loft(inn[::-1], 'black', caps=False); A.tube(hood[2], .05, 6, 'black', closed=True); A.prism([(x*.96, z+(q-z)*.97) for x, _, q in o], yr-1.52, yr-1.5, 'black', bottom=False)
    for q in (-2.4, -1.2, 0, 1.2, 2.4): w = a*math.sqrt(max(0, 1-(q/b)**2)); A.tube([(-w*.96, top(z+q)-.05, z+q), (w*.96, top(z+q)-.05, z+q)], .035, 5, 'black')
    for x, q, h, r in ((.55, b+.2, 24.9, .13), (-.55, b+.2, 24.9, .13), (0, b+.2, 23.6, .1), (.6, -b-.2, 23.6, .14), (-.6, -b-.2, 23.6, .14), (0, -b-.22, 22.0, .1)):                                                     # her steam pipes, up its two ends
        A.tube([(x, y0+.6, z+q+(.35 if q > 0 else -.35)), (x, y0+1.7, z+q), (x, h, z+q)], r, 10, 'grey'); A.lathe([(r*1.4, 0), (r*1.4, .16), (r*.8, .16), (r*.8, .05), (0, .05)], x, h, z+q, 'y', 12, 'dark'); [A.box(.34, .06, .3, x, v, z+q*.98, .01, 'grey') for v in (12.6, 15.4, 18.2, 21.0)]
    for s in (1, -1):
        A.rungs(s*(a+.0), y0+1.8, yr, z-1.4, 'x+' if s > 0 else 'x-', .4, .33, .14); siren(A, s*1.1, 20.6, z+b-.25, s)
        louvre(A, s, a+.42, y0+.62, z, 3.0, .7, 5)


def siren(p, x, y, z, s): p.beam((x, y, z-.1), (x, y, z+.55), .1, .1, 'grey'); p.lathe([(.05, 0), (.07, .25), (.17, .5), (.21, .52), (0, .4)], x, y+.12, z+.4, 'z', 16, 'brass'); p.cyl(.06, .3, x, y-.1, z+.45, 'y', 10, .01, 'brass')


# ---- abaft her funnel: the lamps' tower, her boats, the derrick on her mainmast ------------------------------------------------------------------------------------------------------------------------------
HL = [(1.7, -4.2), (2.3, -3.7), (2.3, -.9), (1.9, -.35)]
def waist(out):
    A = P('Lamp_Tower'); out.append(A); rng = random.Random(23); storey(A, HL, SD, 12.2, {1: (.5,)}, SD+1.9, rng, 1.3, .1); storey(A, [(1.3, -3.9), (1.8, -3.5), (1.8, -1.2), (1.4, -.7)], 12.2, 15.6, {1: (.5,)}, 14.2, rng, 1.2, .02); y = 15.7
    for s in (1, -1):
        o = ring_of(s*3.75, -2.35, 1.35, 0, 2*pi, 26)[:26]; A.prism(o, y-.1, y, 'grey', top=False); A.prism(o, y-.001, y+.001, 'deck', bottom=False); shield(A, o, y-.1, y+.5, closed=True, every=1.0); [A.rod((s*4.3, y-.1, -2.35+e), (s*1.8, y-2.0, -2.35+e*.7), .06, 6, 'grey') for e in (-.7, .7)]; A.beam((s*1.6, y-.06, -2.35), (s*3.4, y-.06, -2.35), 1.4, .08, 'grey')
        A.rungs(s*2.32, SD+.2, 12.2, -1.4, 'x+' if s > 0 else 'x-', .36, .33, .11); A.rungs(s*1.82, 12.4, y+.3, -1.6, 'x+' if s > 0 else 'x-', .36, .33, .11)
    for s in (1, -1):
        raft_flat(A, s*5.4, SD+.22, 4.8, 1.5, 2.6, .16); raft_flat(A, s*5.4, SD+.56, 4.8, 1.5, 2.6, .16); hatch(A, s*4.4, SD, 1.2, .9, 1.2); [ready_box(A, s*7.0, SD, z, 1.1, .85, .5, s*pi/2) for z in (.6, -8.2)]; A.locker(s*3.4, SD, -5.4, 1.2, .9, .6, 0, 'grey'); fungo(A, s*3.6, SD, -7.4, .34, .85)
    A.prism(mirror([(1.5, -4.0), (2.4, -3.6), (2.4, -1.1), (1.5, -.6)]), y-.1, y, 'grey'); lines_on(A, [(-1.4, -3.95), (1.4, -3.95)], y, every=.9); lamp_box(A, y)
    B = P('Boats'); out.append(B); v = SD
    cradle(B, 1.75, v, -12.8, 11.6, .55); us.launch(B, 1.75, v+.5, -12.8, 12.8, 3.0, 1.6, cover=True); cradle(B, -1.75, v, -12.4, 10.2, .55); us.launch(B, -1.75, v+.5, -12.4, 11.4, 2.9, 1.55, cabin=True)
    for s in (1, -1):
        cradle(B, s*5.1, v, -15.4, 8.2, .5); B.whaleboat(s*5.1, v+.45, -15.4, 9.2, 2.4, 1.1, cover=s > 0); raft_flat(B, s*4.4, v+.22, -28.6, 1.4, 2.4, .16); raft_flat(B, s*4.4, v+.56, -28.6, 1.4, 2.4, .16)
    M = P('Mainmast'); out.append(M); z = MZ; pole(M, (0, SD, z), (0, 30.4, z), lambda y: lerp(.62, .5, (y-SD)/21)); M.lathe([(1.0, SD), (1.0, SD+.14), (.68, SD+.45)], 0, 0, z, 'y', 28, 'grey'); M.rungs(0, SD+.4, 29.6, z-.6, 'z-', .38, .33, .1); [M.ring(.6, .03, 0, y, z, 'y', 24, 5, 'grey') for y in (13.2, 17.0, 20.8, 24.6)]
    for h in (22.4, 23.7, 25.0): M.box(.5, .42, .5, 0, h, z+.66, .05, 'grey'); M.lathe([(.2, -.1), (.2, .1), (0, .1)], 0, h-.1, z+1.0, 'x', 16, 'dark')
    a, e = Vector((0, SD+2.2, z+.8)), Vector((0, SD+3.9, -5.6)); M.box(.9, 1.1, .7, 0, SD+2.1, z+.6, .06, 'grey'); N = 10; w = lambda t: .13+.12*math.sin(pi*min(1, .12+t*.88)); [M.tube([tuple(a+(e-a)*(t/N)), tuple(a+(e-a)*((t+1)/N))], (w(t/N)+w((t+1)/N))/2, 14, 'grey') for t in range(N)]; [M.tube([tuple(a+(e-a)*(t-.003)), tuple(a+(e-a)*(t+.003))], w(t)+.04, 14, 'grey') for t in (.05, .3, .55, .8, .975)]                       # her main derrick, laid ahead over her boats
    for q, h in ((-.12, 22.3), (.12, 23.6)): M.rod((q, h, z+1.05), (q, e.y+.25, e.z-.3), .02, 4, 'rail')
    M.lathe([(.28, -.08), (.28, .08), (0, .08)], e.x, e.y, e.z, 'x', 18, 'dark'); [M.rod((q*.08, e.y, e.z), (q*.08, e.y-1.4, e.z), .015, 4, 'rail') for q in (-1, 1)]; M.lathe([(0, 0), (.14, -.06), (.22, -.3), (.14, -.54), (.05, -.6), (.05, -.8), (0, -.8)], 0, e.y-1.35, e.z, 'y', 14, 'dark')
    for s in (1, -1): M.lathe([(.44, 0), (.44, .1), (.28, .2), (.28, .66), (.44, .76), (.44, .86), (0, .88)], s*1.9, SD, z+.2, 'y', 18, 'grey'); M.box(1.0, .8, .9, s*1.9, SD+.4, z+1.7, .05, 'grey')
    # its starfish and the high director's drum over it, the topmast abaft
    y = 30.4; o = mirror([(1.2, z-1.7), (1.8, z-.9), (1.8, z+.9), (1.0, z+1.8)]); M.prism(o, y-.1, y, 'grey'); lines_on(M, o+o[:1], y, h=.95, wires=2, every=1.0); m = len(o); M.add([(x, y-.1, q) for x, q in o]+[(.52*math.sin(math.atan2(x, q-z)), y-1.7, z+.52*math.cos(math.atan2(x, q-z))) for x, q in o], [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)], 'grey')
    for s in (1, -1): T3 = [(s*1.7, z-1.0), (s*1.7, z+1.0), (s*5.2, z+.25), (s*5.2, z-.25)]; M.prism(T3 if s < 0 else T3[::-1], y-.24, y-.12, 'grey'); M.rod((s*.5, y-2.0, z), (s*4.6, y-.24, z), .08, 6, 'grey'); M.tube([(s*5.0, y-.18, z), (s*7.6, y+.1, z)], .07, 8, 'grey'); [M.lathe([(.05, 0), (.04, .4), (.08, .44), (.08, .6), (0, .64)], s*x, y+.0, z, 'y', 8, 'dark') for x in (6.0, 7.4)]
    round_(M, 0, z, [(1.05, y), (1.05, y+.1), (.98, y+.14), (.98, y+1.6), (1.2, y+1.78), (1.24, y+1.86), (1.24, y+1.92), (1.05, y+1.95), (1.05, y+3.2), (1.12, y+3.24), (1.12, y+3.32), (0, y+3.32)], 36, beads=((.99, y+.8), (1.06, y+2.5))); [M.beam((1.06*math.sin(a), y+2.0, z+1.06*math.cos(a)), (1.06*math.sin(a), y+3.2, z+1.06*math.cos(a)), .1, .03, 'grey') for a in [2*pi*k/12 for k in range(12)]]
    pole(M, (0, y-1.2, z-1.5), (0, 44.0, z-1.5), lambda v: lerp(.17, .06, (v-29)/15)); yard_on(M, 38.6, z-1.5, 2.2, .045, drops=(.5, .9)); [M.box(.24, .32, .24, q*.28, v, z-1.5, .03, 'dark') for q in (-1, 1) for v in (36.4, 41.0)]; M.tube([(0, 26.6, z-.5), (0, 29.0, z-3.4)], .055, 6, 'wood'); M.lathe([(.06, 0), (.16, .1), (.16, .3), (.08, .42), (0, .44)], 0, 44.0, z-1.5, 'y', 12, 'dark')


def lamp_box(p, y): p.box(1.5, 1.1, 1.2, 0, y+.55, -1.6, .06, 'grey'); [p.cube(.4, .3, .03, q*.4, y+.75, -.985, 'glass') for q in (-1, 1)]


# ---- her after control ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
HX = [(2.2, -30.9), (3.0, -30.2), (3.0, -25.4), (2.2, -24.4)]
def after_control(out):
    B = P('After_Control'); out.append(B); rng = random.Random(33); storey(B, HX, SD, 11.9, {1: (.5,)}, SD+1.85, rng, 1.3, .12); c = -28.0
    round_(B, 0, c, [(1.75, 11.88), (1.75, 12.02), (1.6, 12.12), (1.55, 13.2), (2.0, 13.62), (2.05, 13.66), (2.05, 13.76), (0, 13.76)], 44, beads=((1.6, 12.6), (2.05, 13.7))); q = [(1.98*math.sin(a), c+1.98*math.cos(a)) for a in [2*pi*k/26 for k in range(26)]]; lines_on(B, q+q[:1], 13.76, h=.95, every=1.0)
    y = 13.76; B.lathe([(1.05, y), (1.05, y+.12), (.9, y+.2), (.9, y+.45), (0, y+.45)], 0, 0, c, 'y', 34, 'grey'); B.side([(c-1.3, y+.45), (c+1.25, y+.45), (c+1.1, y+2.0), (c-1.1, y+2.0)], 2.1, 0, mat='grey'); B.box(2.25, .07, 2.4, 0, y+2.03, c, .02, 'grey')
    for q in (-1, 1): B.lathe([(.28, 0), (.28, .1), (.2, .14), (.19, 1.2), (.25, 1.24), (.25, 1.62), (0, 1.64)], q*1.05, y+1.25, c, 'x' if q > 0 else '-x', 20, 'grey'); B.cube(.24, .2, .03, q*2.45, y+1.25, c-.26, 'glass'); B.box(.44, .32, .13, q*.5, y+1.45, c-1.18, .03, 'grey'); B.cube(.32, .18, .03, q*.5, y+1.45, c-1.26, 'glass')
    [B.rod((q*.8, y+2.05, c), (q*.8, y+2.6, c), .035, 6, 'grey') for q in (-1, 1)]; [B.tube([(-1.7, y+2.6+.22*math.sin(a), c-.2+.22*math.cos(a)), (1.7, y+2.6+.22*math.sin(a), c-.2+.22*math.cos(a))], .016, 5, 'dark') for a in [lerp(-1.3, 1.3, k/6) for k in range(7)]]; [B.tube([(x, y+2.6+.22*math.sin(a), c-.2+.22*math.cos(a)) for a in [lerp(-1.3, 1.3, i/8) for i in range(9)]], .02, 5, 'dark') for x in (-1.7, -.85, 0, .85, 1.7)]
    for s in (1, -1): lines_on(B, side([(2.1, -30.75), (2.9, -30.1), (2.9, -25.5), (2.1, -24.55)], s), 11.9, every=1.2); B.rungs(s*3.02, SD+.2, 11.9, -29.4, 'x+' if s > 0 else 'x-', .38, .33, .11); louvre(B, s, 3.02, SD+1.1, -26.4, 1.0, .8); whip9(B, s*2.6, 11.9, -25.2, 6.0); glasses(B, s*2.4, 11.9, -29.8, s*2.4)
    lines_on(B, [(-2.0, -30.75), (2.0, -30.75)], 11.9, every=1.1); lines_on(B, [(-2.0, -24.55), (2.0, -24.55)], 11.9, every=1.1)
    with B.at(T(0, 0, c)): B.door(0, 12.0, 1.62, 'z+', .56, 1.3)


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((8.6, -45.0, .38, .9), (9.0, -49.6, .36, .85), (7.4, -61.0, .38, .9), (6.4, -65.0, .36, .85), (4.6, -70.6, .36, .85), (4.0, -77.0, .34, .8), (2.8, -83.6, .34, .8)): fungo(A, s*x, Q(x, z), z, r, h)
        for x, z, w, l in ((8.0, -47.2, 1.0, 1.4), (7.0, -63.0, 1.0, 1.4), (4.4, -73.6, .95, 1.3), (2.8, -86.0, .8, 1.1)): hatch(A, s*x, Q(x, z), z, w, l)
        hosereel(A, s*7.0, Q(7, -59), -59.0, s*1.4, .42, .65); hosereel(A, s*4.8, Q(4.8, -79.4), -79.4, s*1.3, .42, .65); cable_drum(A, s*2.0, Q(2, -76.0), -76.0, 0, .6, .95); A.locker(s*5.4, Q(5.4, -68.0), -68.0, 1.3, .85, .6, s*pi/2, 'grey'); raft_flat(A, s*7.6, Q(7.6, -56)+.22, -56.2, 1.5, 2.6, .16)
        A.lathe([(a*.75, b*.75) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*1.8, Q(1.8, -83.0), -83.0, 'y', 32, 'grey')
    for z, w, l in ((-66.0, 1.5, 2.0), (-80.4, 1.2, 1.6), (-88.4, .9, 1.2)): hatch(A, 0, Q(0, z), z, w, l)
    cy = Q(0, -71.4); A.box(2.0, 1.1, 2.8, 0, cy+.48, -71.4, .06, 'grey'); A.box(2.1, .08, 2.9, 0, cy+1.08, -71.4, .02, 'grey'); [A.box(.52, .06, 1.05, q*.48, cy+1.14, -71.4+e, .02, 'glass') for q in (-1, 1) for e in (-.65, .65)]
    K_.lines(A, fr(-39.4), fr(-90.6), 1.75); K_.gear(A, tuple(fr(z) for z in (-43.0, -58.0, -74.6, -87.6)), tuple(fr(z) for z in (-52.0, -81.6)), (), nets=(), rafts=())
    v = Q(0, -91.4); A.tube([(.9, v, -91.4), (.9, v+5.8, -93.0)], .055, 8, 'wood'); A.lathe([(.09, 0), (.09, .1), (0, .15)], .9, v+5.8, -93.0, 'y', 10, 'brass'); [A.rod((.9+q*.6, v, -90.5), (.9, v+2.4, -92.05), .03, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w)
    for s in (1, -1):
        for a, b in (((s*9.0, 31.5, 13.0), (s*7.0, 30.4, MZ)), ((s*2.2, 40.1, 12.5), (s*2.0, 38.5, MZ-1.5)), ((s*6.2, 30.3, MZ), (s*2.4, 12.6, -30.4))):
            A, B = Vector(a), Vector(b); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.34*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.34*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        for y, x, z in ((29.0, 11.9, -15.0), (28.8, 11.2, -19.2), (25.6, 8.6, -21.0)): w.rod((s*.4, y, MZ), (s*x, SD+.05, z), .018, 4, 'rail')                                                                                  # her mainmast's shrouds
    w.rod((0, 28.4, MZ-.5), (0, 12.6, -30.6), .018, 4, 'rail')


PARTS = [underwater, on_side, battery, forecastle, barbettes, shelter, conning_tower, bridge, foretop, funnel, waist, after_control, quarterdeck, rigging]
