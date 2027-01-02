"""(Remodeled) Steel Currents: Naval Battles. The battleship Arkhangelsk: HMS Royal Sovereign as she was lent to the Soviet Navy in
May 1944. Eight 15-inch in four twins, eight 6-inch in her battery, four twin 4-inch, two eight-barrelled pom-poms and two
quadruple .5-inch, on the hull of 1916 with its bulges, a tripod foremast under a windowed foretop, one tall capped funnel.

Where her turrets, her masts, her funnel, her decks and her battery stand and how high is off the plan of her at forty
feet to the inch in Warships To-day (1936); how her bridge, her foretop, her platforms and her decks looked in the war
is off a photograph taken of her from the air; what neither shows is the game's. Metres: x to port, z ahead of her middle,
y over her waterline. Her searchlights are the game's own (shared/lampSeats.js)."""
from rsov import *
import rsov as rs
import arkhangelsk_up as up
import guns as light, rndd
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
SD = up.SD                                                                              # her shelter deck
TT = [(49.85, 8.3), (35.1, 11.35), (-39.75, 7.92), (-54.45, 5.85)]; BR = 4.72
C1 = [(12.2, 1.2, .36), (12.3, -6.5, .36), (12.1, -15.1, 2.78), (11.9, -23.0, 2.72)]; CY = 4.42                # the four six-inch left to her a side: two that fire forward, two aft
H4, PP = up.H4, up.PP
def turret381s(b, g):
    "B's and X's gunhouse: the stage on its roof for the four-barrelled pom-pom, two low rings for her Oerlikons, lockers between"
    r = rs.turret381(b, g); y, z = 3.62, -4.5; b.lathe([(1.5, 2.45), (1.5, y-.5), (2.5, y-.1), (2.55, y-.06), (2.55, y), (0, y)], 0, 0, z, 'y', 52, 'grey'); lines_on(b, [(2.45*math.sin(a), z+2.45*math.cos(a)) for a in [-2.2+4.4*i/18 for i in range(19)]], y, h=.95, wires=2, every=1.0)
    for q in (-1, 1): b.lathe([(1.15, 2.0), (1.15, 2.86), (1.1, 2.9), (0, 2.9)], q*2.35, 0, -.9, 'y', 40, 'grey'); [b.box(.8, .9, .6, q*x, 2.85, v, .03, 'grey') for x, v in ((.75, .2), (3.3, -2.6), (.7, -1.6))]
    b.box(1.7, 1.5, .1, 0, y+.75, z-1.95, .03, 'grey')
    return r
KINDS = {**rs.KINDS, 't381s': (turret381s, 2), 'pom4': rndd.KINDS['pom4'], 'aa1': light.KINDS['aa1']}
SEATS = [('t381s' if n in 'BX' else 't381r', f'Turret_{n}', 0, v, z, 0 if i < 2 else pi) for i, (n, (z, v)) in enumerate(zip('ABXY', TT))]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(C1): SEATS.append(('c152r', f'Casemate_{s}{i+1}', sg*x, CY, z, sg*a))
    for i, (x, z, a) in enumerate(H4): SEATS.append(('h102r', f'Four_{s}{i+1}', sg*x, SD+.16, z, sg*a))
    SEATS.append(('pp8r', f'Pompom_{s}', sg*PP[0], PP[1], PP[2], sg*pi/2))
    for i, (x, y, z) in enumerate(up.OE): SEATS.append(('aa1', f'Oer_{s}{i+1}', sg*x, y if y else U(x, z)+.03, z, sg*pi/2))
    for n in 'BX': z, v = TT['ABXY'.index(n)]; SEATS.append(('aa1', f'Oer_{n}_{s}', sg*2.35, v+2.93, z+(-.9 if n == 'B' else .9), sg*pi/2))
SEATS += [('pom4', f'Pom_{n}', 0, TT[i][1]+3.63, TT[i][0]+(-4.3 if n == 'B' else 4.3), 0 if n == 'B' else pi) for n, i in (('B', 1), ('X', 2))]
SEATS.sort(key=lambda q: q[1])
SHEET = {'main': ['t381r', 't381s'], 'names': ['A', 'B', 'X', 'Y'], 'sec': ['c152r'], 'on': {**{f'Pom_{n}': n for n in 'BX'}, **{f'Oer_{n}_{q}': n for n in 'BX' for q in 'PS'}}, 'aa': [
    ('h102r', '4" QF Mk XVI twin', 102, 3.0, 5000, 'dp', (-.175, 1.4), ['Her four twin 4-inch, two a side on her shelter deck.'], 'dp'),
    ('pp8r', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pom', (-.17, 1.4), ['Her two eight-barrelled pom-poms, on their stages abaft her funnel.']),
    ('pom4', '2-pdr Mk VIII quadruple', 40, .35, 3600, 'pom', (-.17, 1.4), ['Her two four-barrelled pom-poms, on their stages over B and X turrets, which carry them round.']),
    ('aa1', '20 mm Oerlikon', 20, .12, 1800, 'oer', (-.17, 1.48), ['Her eighteen single Oerlikons: on B and X turrets, down her shelter deck and round her bridge and mainmast.'])]}
VIEWS = {'break': ((33, 9, 38), (11, 5, 20), 34), 'port': ((262, 18, 0), (0, 12, 0), 43), 'top': ((0, 270, 0), (0, 0, .01), 42), 'bow': ((-68, 30, 150), (0, 9, 30), 32), 'photo': ((-46, 52, 128), (0, 10, 10), 36), 'quarter': ((74, 34, -158), (0, 7, -30), 32), 'bridge': ((-28, 25, 48), (0, 16, 16), 42), 'bridgeaft': ((29, 31, -12), (0, 15, 8), 44), 'foretop': ((-15, 37, 36), (0, 32, 14.5), 34), 'ahead': ((0, 21, 80), (0, 18, 14), 32),
         'waist': ((36, 25, -34), (2, 9, -10), 44), 'battery': ((-34, 9, 22), (-10, 6, -2), 40), 'funnel': ((25, 28, 30), (0, 17, 3), 44), 'after': ((-28, 22, -62), (0, 10, -32), 42), 'mast': ((22, 27, -2), (0, 17, -22), 44), 'fcsl': ((22, 19, 102), (0, 7, 68), 42), 'stern': ((-26, 13, -122), (0, 3, -80), 40), 'under': ((-32, -15, -114), (0, -4, -72), 34), 'guns': ((23, 19, 72), (0, 10, 42), 36), 'aft': ((21, 16, -76), (0, 7, -46), 42)}
LAMPS = up.LAMPS


D1C = [(5.7, -38.8), (9.4, -33.0), (9.9, -30.5), (11.0, -28.6), (12.6, -26.2), (13.25, -23.9), (13.5, -21.5), (13.6, -17.0), (13.6, 6.0), (13.55, 15.6), (13.3, 17.2), (12.75, 19.2), (12.2, 21.0), (11.87, ZB-.01)]
def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -24.5 else 'grey'); dk([(x, FC(z), z) for x, z in D1C[::-1]], lambda z: 'wood')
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
def bay_(xg, zg, xo): return [(x, 2*zg-z) for x, z in bay(xg, zg, xo)[::-1]]
XO = 13.12
W1 = [(4.9, -38.4), (9.1, -32.4), (9.3, -29.9), (10.45, -28.2), (10.6, -24.6), (11.0, -24.15), (XO-.1, -21.85)]+bay_(*C1[2][:2], XO)+bay(*C1[1][:2], XO)+bay(*C1[0][:2], XO)+[(XO, 10.0), (13.02, 10.6), (12.75, 11.1), (12.3, 11.4), (12.25, 14.2), (XO-.05, 14.6), (13.05, 16.2)]
def battery(out):
    A = P('Battery'); out.append(A); o = mirror(W1); A.prism(o, lambda x, z: L.main_y(z)-.08, lambda x, z: FC(z)+.0, 'grey', top=False, bottom=False)
    zz = [ZB+.02, 21.0, 19.0, 17.4, 16.2]; X0, X1 = L.half(ZB, L.main_y(ZB)), 11.5; t = lambda z: max(0, (ZB-z)/(ZB-16.2)); e = lambda z: next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(D1C, D1C[1:]) if a[1] <= min(z, D1C[-1][1]) <= b[1])-.03
    for sg in (1, -1):
        C_ = []                                                                                     # her side carried in to the battery off the hull's own section, so nothing gapes where the two meet
        for z in [lerp(ZB+.03, 16.2, i/10) for i in range(11)]:
            q = t(z)**.8; C_.append([(sg*lerp(L.half(ZB+.02, lerp(L.main_y(ZB), FC(ZB), k/8))+.005, lerp(13.05, min(e(z), 13.06), k/8), q), lerp(L.main_y(z)-.08, FC(z)+.01, k/8), z) for k in range(9)]); C_[-1].append((C_[-1][-1][0]-sg*.9, FC(z)-.03, z))
        m = 10; A.add([v for c in C_ for v in c], [(a*m+k, a*m+k+1, (a+1)*m+k+1, (a+1)*m+k)[::-sg] for a in range(10) for k in range(9)], 'grey')
        for x, z, a in C1[:3]:                                                                      # the low screen swept round each gun's foot
            h = 1 if a < 1 else -1; y = L.main_y(z)-.06; q = [(13.28, z-h*2.3), (13.28, z-h*.2)]+[(13.28-1.5*(1-math.cos(b)), z-h*.2+h*2.0*math.sin(b)) for b in [pi/2*i/8 for i in range(1, 9)]]; q = [(sg*a_, b_) for a_, b_ in q]; A.wall(q, y, y+.95, .06, 'grey'); A.tube([(a_, y+.95, b_) for a_, b_ in q], .05, 6, 'grey')
        A.tube([(sg*x, FC(z)-.02, z) for x, z in D1C], .085, 6, 'grey'); A.tube([(sg*(x+.02), L.main_y(z)+.05, z) for x, z in W1[1:]], .05, 5, 'grey'); A.tube([(sg*(x+.02), FC(z)-.4, z) for x, z in W1[1:]], .03, 5, 'grey')
        for x, z, _ in C1: A.lathe([(1.45, L.main_y(z)-.1-CY), (1.45, -.03), (1.3, .02), (0, .02)], sg*x, CY, z, 'y', 40, 'grey'); A.lathe([(0, -.02), (1.34, -.02), (1.34, .06), (0, .06)], sg*x, FC(z)-.08, z, 'y', 36, 'grey')
        for z in (-21, -28.5, -34.0): bitt(A, sg*(L.half(z, 4.2)-.6), L.main_y(z), z, 0, .15, .46, .76)
        for z in (-33.0, -24.0, -13.0, -1.8, 6.0, 14.0): A.lathe([(.11, 0), (.11, .06), (.055, .1), (.055, .24), (0, .26)], sg*(L.half(z, 4.2)-.22), L.main_y(z), z, 'y', 8, 'grey')
    for i, (a, b) in enumerate(zip(W1, W1[1:])):
        l = math.dist(a, b)
        if i in (0, 1, 3, 4): lit(A, a, b, 5.75, 1.9)
    doors(A, W1[1], W1[2], 4.42, (.5,), .74, 1.7); doors(A, W1[3], W1[4], 4.42, (.62,), .74, 1.7)
    W = P('Lifelines'); out.append(W)
    for sg in (1, -1): lines_on(W, side([(x-.12, z) for x, z in D1C if z > -31.5], sg), lambda x, z: FCD(x, z)-.02, every=2.0); lines_on(W, [(sg*(L.half(z, 4.2)-.12), z) for z in [lerp(-38, -25.5, i/12) for i in range(13)]], lambda x, z: L.main_y(z), every=2.2)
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
        with A.at(T(0, 0, z) @ RY(0 if i < 2 else pi)):
            for s in (1, -1):
                if i == 1:
                    for a in (.26, .62, .98): A.push(RY(s*a)); A.box(.9, 2.4, .18, 0, b+1.75, r+.07, .06, 'grey'); A.pop()                                        # the lockers stood round B's
                if i in (1, 2): A.push(RY(s*1.35)); A.rungs(0, b+.4, v1-.1, r, 'z+', .38, .33, .11); A.pop()
                A.push(RY(s*(1.75 if i in (1, 2) else 1.2))); A.tube([(-1.0, b+.95, r+.03), (0, b+.9, r+.22), (1.0, b+.95, r+.03)], .14, 9, 'canvas'); A.pop()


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


up.MD = lambda x, z: U(x, z)
shelter, conning_tower, bridge, foretop, funnel, waist, after_control, rigging = up.shelter, up.conning_tower, up.bridge, up.foretop, up.funnel, up.waist, up.after_control, up.rigging


PARTS = [underwater, on_side, battery, forecastle, barbettes, shelter, conning_tower, bridge, foretop, funnel, waist, after_control, quarterdeck, rigging]
