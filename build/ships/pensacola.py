"""Steel Currents: Naval Battles. USS Pensacola (CA-24) as she fought from Midway to
Tassafaronga in 1942: ten 8-inch, a twin under a triple at each end, her tall tripods,
the CXAM's great mattress over her foretop, a pair of quadruple 1.1-inch on her bridge
wings and another on her fantail.

Off the Navy's booklet of general plans for her of August 1941 (see pensacola_lines.py)
and the photographs of her of 28 September and December 1942. Positions are read off the
plans: frames (Z), feet of half-breadth, feet over her base line (y). Her 36-inch
searchlights are the game's own (shared/lampSeats.js), and so are her catapults' girders."""
from common import *
from hullform import number, FT
from pensacola_lines import L, STATIONS, STERN
from parts import onside, anchor, bilge_keel, rudder
import usn_cruiser as us
import guns as light
from usn_cruiser import *

Z, y = L.z, L.y
P.port_seg = 12
MD = lambda x, z: L.deck(x, z)                                  # her main deck, her weather deck from end to end
ME = lambda z: L.edge(z)
SDF, COMM, EMER, NAV, PHT, RCR, MGP, LOOK, FCB, FCT = (y(h) for h in (47.0, 55.0, 65.0, 73.3, 81.1, 89.6, 105.8, 122.5, 126.6, 137.6))
SD, GAL, SLP, DP8, DP5, AFT = (y(h) for h in (43.2, 53.9, 66.7, 61.7, 72.2, 46.6))     # her superstructure deck aft and what stands over it


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))


KINDS = {**{k: us.KINDS[k] for k in ('t203p2', 't203p3', 's25', 'aa11')}, 'aa1': light.KINDS['aa1']}
SEATS = [('t203p2', 'Turret_1', 0, y(44.3), Z(23.1), 0), ('t203p3', 'Turret_2', 0, y(57.2), Z(33.55), 0), ('t203p3', 'Turret_3', 0, y(47.7), Z(108.95), pi), ('t203p2', 'Turret_4', 0, y(36.5), Z(119.35), pi)]
F5 = [(24.1, 44.1, COMM), (24.1, 51.35, COMM), (18.7, 83.2, SD), (22.0, 89.1, SD)]
Q11 = [(16.7, 46.5, NAV), (8.9, 133.0, y(37.1))]
OE = [(8.2, 44.05, MGP, 1.1), (9.9, 45.75, MGP, 1.9), (10.0, 99.1, DP5, 1.3), (6.7, 103.2, DP5, 2.4)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, d) in enumerate(F5): SEATS.append(('s25', f'Five_{s}{i+1}', sg*w*FT, d+.03, Z(f), sg*(.4, 2.0, .7, 2.3)[i]))
    for i, (w, f, d) in enumerate(Q11): SEATS.append(('aa11', f'Quad_{s}{i+1}', sg*w*FT, d+.03, Z(f), sg*(1.2, 2.3)[i]))
    for i, (w, f, d, a) in enumerate(OE): SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', sg*w*FT, d+.03, Z(f), sg*a))
SHEET = {'main': ['t203p2', 't203p3'], 'sec': ['s25'], 'aa': [
    ('aa11', '1.1"/75 quad', 28, .4, 2800, 'quad', (-.26, 1.57), ["Four quads: one in a tub on each of her bridge's wings, a pair on her fantail."]),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Eight single Oerlikons in place of her half-inch machine guns: four half', 'way up her foremast, four round her after anti-aircraft director.'])]}
FIT = dict(seed=24, dense=1.4, bridges=('Bridge', 'Fire_Control'))
VIEWS = {'bow': ((60, 24, 135), (0, 6, 25), 32), 'quarter': ((-62, 26, -135), (0, 6, -25), 32), 'port': ((230, 14, 0), (0, 13, 0), 44), 'stbd': ((-230, 14, 0), (0, 13, 0), 44), 'top': ((0, 240, 0), (0, 0, .01), 43),
         'bridge': ((28, 28, 62), (0, 17, 27), 38), 'bridgeaft': ((-30, 30, 0), (0, 16, 25), 40), 'fcsl': ((16, 15, 92), (0, 7, 62), 40), 'waist': ((32, 22, 30), (0, 8, 4), 44), 'waist2': ((-32, 22, -36), (0, 8, -10), 44),
         'after': ((26, 26, -66), (0, 11, -38), 42), 'after2': ((-24, 24, -14), (0, 11, -36), 44), 'stern': ((20, 14, -108), (0, 3, -76), 38), 'under': ((34, -14, -112), (0, -3, -62), 34), 'mast': ((26, 38, 50), (0, 32, 28), 40), 'bowlow': ((30, 2.5, 112), (0, 4, 70), 34), 'bulb': ((26, -5, 106), (0, -1, 74), 34)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, paint=lambda z: 'deck' if z > Z(10) else 'wood'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); forward(out); bridge(out); foremast(out); amidships(out); block(out); after(out); mainmast(out); boats(out); fantail(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203p2': 30, 't203p3': 30})


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    bilge_keel(K, L, Z(104), Z(46), y=lambda z: y(lerp(6.2, 4.4, min(1, max(0, (z-Z(104))/22)))), d=.78)
    # her four shafts, their bossings and struts: the outer pair out at frame 119, the inner under her counter
    for sg in (1, -1):
        for x0, f0, x1, h0, f1, h1, arms in ((22.4, 113.5, 22.6, 8.9, 124.0, 7.35, ((122.35, 14.0, 25.0),)), (9.0, 121.5, 10.4, 8.3, 134.0, 7.0, ((132.1, 3.2, 14.6), (127.6, 5.8, 14.2)))):
            A, B = Vector((sg*x0*FT, y(h0), Z(f0))), Vector((sg*x1*FT, y(h1), Z(f1))); d = B-A; u = d.normalized(); at = lambda f: A+d*((f-f0)/(f1-f0))
            K.tube([A, B], .24, 16, 'hull'); q = (119.6 if x1 > 15 else 124.2); K.tube([at(f0)+Vector((0, .1, 0)), at(q-1.6), at(q), at(q+.9)], .43, 18, 'hull')
            for f, i, o in arms:
                c = at(f); K.tube([c-u*.82, c-u*.64, c+u*.64, c+u*.82], .41, 18, 'hull')
                for X in (i, o):
                    e = Vector((sg*X*FT, 0, c.z+.1)); e.y = next((v for v in [c.y+.02*k for k in range(500)] if L.half(e.z, v) > X*FT), c.y+2.5)+.2; foil(K, c, e, .95, .16)
    rudder(K, [(y(6.3), Z(136.35)), (y(12), Z(136.15)), (y(18.6), Z(136.1))], [(y(6.3), Z(139.5)), (y(8), Z(140.0)), (y(13), Z(140.1)), (y(18.6), Z(139.9))], .6)
    K.lathe([(.42, y(17.6)), (.42, y(21))], 0, 0, Z(138.0), 'y', 20, 'hull')


# ---- on her side --------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    for sg in (1, -1): F.tube([(sg*(x+.012), v+.01, z) for x, v, z in L.top], .055, 6, 'grey')
    F.tube([(0, y(h), L.z(L.stem(h))+.015) for h in (2.4, 4, 8, 13, 18, 22, 26.7, 32.4, 38, 43.2, 47.6)], .07, 8, 'hull')
    for sg in (1, -1):
        # her belt's upper and lower edges, the doubled strakes over her machinery, her degaussing cable under the deck edge
        for h, a, b in ((30.8, 96, 46), (28.3, 116, 20)): zs = [lerp(Z(a), Z(b), i/26) for i in range(27)]; F.tube([(sg*(L.half(z, y(h))+.012), y(h), z) for z in zs], .05, 5, 'grey')
        zs = [lerp(Z(141.6), Z(-2.4), i/90) for i in range(91)]; v = lambda z: L.sheer(z)-.42; F.tube([(sg*(L.half(z, v(z))+.045), v(z), z) for z in zs], .05, 6, 'grey'); [F.cube(.06, .22, .05, sg*(L.half(z, v(z))+.03), v(z), z, 'grey') for z in zs[2::5]]
        for fs, h in (((4, 6.5, 9, 11.2, 13.5, 16, 18.5, 21, 28, 30.4, 32.6, 34.8, 37.2, 39.6, 42, 44.6, 47.4, 50, 53, 58, 62, 66, 70, 74, 77, 80, 83, 86, 89.6, 93, 97, 100.6, 104, 107, 110.4, 113, 116, 119, 122, 125, 127.6, 130, 133, 135.8, 138.4, 140.4), 31.6), ((14, 19, 24, 29, 34, 39, 44, 99, 103, 108, 113, 118, 123, 128, 132), 23.6)):
            for f in fs: side_port(F, L, sg, Z(f), y(h)+(L.sheer(Z(f))-y(35.1))*(.86 if h > 30 else .5))
        for f, h in ((38, 23), (50, 24.6), (57, 23.4), (64, 24.6), (71, 23.6), (78, 25), (85, 23.6), (92, 24.6), (101, 21.8), (111, 21), (121, 22), (131, 24)):
            x, a, b = onside(L, Z(f), y(h)); F.push(T(sg*(x-.02), y(h), Z(f)) @ RY(sg*(pi/2-a))); F.lathe([(.16, 0), (.16, .07), (.11, .07), (.11, .01), (0, .01)], seg=14, mat='hull'); F.pop()
        for f in (12.4, 48.7, 71.8, 95.0, 128.8):
            z = Z(f); v, h1 = y(24.5), MD(99, z)-.1
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        # boat booms swung back along her side, propeller guards aft
        for f0, f1 in ((45.5, 36.5), (139.4, 129.6)):
            v = MD(99, Z((f0+f1)/2))-.75; q = [(sg*(L.half(z, v)+.18), v, z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q, .1, 9, 'wood'); [F.cube(.34, .1, .14, q[k][0]-sg*.12, v-.12, q[k][2], 'grey') for k in (0, 3, 6)]
        g = [(120.2, -.1), (122.0, .7), (124.0, 1.45), (125.2, 1.62), (126.4, 1.45), (127.6, .8), (128.6, -.1)]; v = y(25.6); q = [(sg*(L.half(Z(f), v)+o), v, Z(f)) for f, o in g]; F.tube(q, .1, 8, 'grey'); F.tube([(a, b-.36, c) for a, b, c in q], .07, 7, 'grey')
        for f, o in ((122.0, .7), (123.4, 1.25), (125.2, 1.62), (127, 1.15)): z = Z(f); F.beam((sg*(L.half(z, v)-.1), v-.02, z), (sg*(L.half(z, v)+o), v-.02, z), .1, .12, 'grey'); F.rod((sg*(L.half(z, v+1.2)-.05), v+1.2, z), (sg*(L.half(z, v)+o*.95), v, z), .05, 6, 'grey')
        # accommodation ladders housed abreast her fore funnel, the leadsmen's platforms by her bridge
        z = Z(50.9); x = sg*(ME(z)+.55); v = MD(99, z)-.02; F.box(1.1, .07, 1.45, x, v, z, .02, 'grey'); F.stairs((sg*(ME(z)+.42), y(24.6), Z(56.0)), (sg*(ME(z)+.42), v, z-.72), .72); F.box(1.0, .07, 1.0, sg*(ME(Z(56.4))+.5), y(24.5), Z(56.5), .02, 'grey')
        for q_ in (-.6, .6): F.rod((sg*(ME(z)-.05), v-.95, z+q_), (sg*(ME(z)+1.0), v-.05, z+q_), .035, 6, 'grey')
        lines_on(F, [(x+sg*.5, z-.65), (x+sg*.5, z+.65)], v, every=1.3)
        z = Z(35.6); x = sg*(ME(z)+.5); v = MD(99, z); F.box(1.0, .06, 1.1, x, v, z, .015, 'dark'); lines_on(F, [(x-sg*.45, z-.5), (x+sg*.45, z-.5), (x+sg*.45, z+.5), (x-sg*.45, z+.5)], v, every=1.0); [F.rod((sg*(ME(z)-.12), v-.8, z+q_), (x+sg*.4, v-.05, z+q_), .03, 5, 'grey') for q_ in (-.45, .45)]
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '24', Z(7.6), y(38.6), .92); number(N_, L, '24', Z(134.6), y(26.6), .8)


# ---- her forecastle -------------------------------------------------------------------------------------------------------
def at_edge(f): z = Z(f); return ME(z), math.atan2(ME(z-.5)-ME(z+.5), 1.0)


def deck_gear(F, chocks, bitts, vents):
    for sg in (1, -1):
        for f in chocks: e, a = at_edge(f); chock(F, sg*(e-.22), MD(e-.2, Z(f)), Z(f), -sg*a, 1.05, .42)
        for f in bitts: e, a = at_edge(f); bitt(F, sg*(e-.95), MD(e-.9, Z(f)), Z(f), -sg*a, .18, .62, .9)
        for f, w, r, hh in vents: mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)


def edge_lines(F, f0, f1, step=1.45):
    n = max(2, round(abs(f1-f0)*1.2192/step))
    for sg in (1, -1): lines_on(F, [(sg*(ME(Z(f))-.1), Z(f)) for f in [lerp(f0, f1, i/n) for i in range(n+1)]], lambda x, z: MD(x, z)-.01, every=2.0)


def barbette(p, f, y0, y1, r=9.4*FT):
    z = Z(f); p.lathe([(r, y0), (r, y1-.18), (r+.07, y1-.16), (r+.07, y1-.05), (r-.12, y1-.02), (0, y1-.02)], 0, 0, z, 'y', 64, 'grey')
    for k in range(24): a = 2*pi*k/24; p.push(T(0, 0, z) @ RY(a)); p.cube(.07, .05, .05, 0, y1-.24, r+.02, 'grey'); p.pop()


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(3.0), y(39.8), 1.0)
    for sg in (1, -1):
        # chains from the hawse pipes over the wildcats, down their pipes
        h, w = (sg*1.05, Z(2.6)), (sg*.98, Z(8.0)); n = 12
        F.cable([(lerp(h[0], w[0], i/n), MD(lerp(h[0], w[0], i/n), lerp(h[1], w[1], i/n))+.09, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*.72, MD(0, Z(7.6))+.35, Z(7.7)), (sg*.5, MD(0, Z(7.4))+.1, Z(7.35))], .065)
        F.lathe([(.42, 0), (.42, .12), (.3, .22), (.19, .22), (.19, .02), (0, .02)], sg*1.05, MD(1.1, Z(2.2)), Z(2.2), 'y', 20, 'grey'); F.lathe([(.26, 0), (.26, .16), (.18, .2), (.12, .2), (.12, .02), (0, .02)], sg*.5, MD(.4, Z(7.3)), Z(7.3), 'y', 16, 'grey')
        for f in (4.2, 6.0): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.36, .28, .7, xx, MD(1, z)+.16, z, .04, 'grey'); F.beam((xx, MD(1, z)+.28, z), (xx, MD(1, z)+.54, z-.3), .06, .06, 'dark'); F.beam((xx, MD(1, z)+.03, z-.35), (xx*.99, MD(1, z)+.03, z-1.5), .1, .05, 'dark')
        x, z = sg*1.04, Z(8.55); v = MD(1.0, z); F.lathe([(.86, -.03), (.86, .06), (.7, .1), (.6, .22), (.42, .32), (.37, .66), (.44, .88), (.62, 1.0), (.62, 1.12), (.5, 1.2), (0, 1.22)], x, v, z, 'y', 30, 'grey')
        for k in range(8): a = 2*pi*k/8; F.beam((x+.4*math.cos(a), v+.32, z+.4*math.sin(a)), (x+.46*math.cos(a), v+.88, z+.46*math.sin(a)), .06, .06, 'grey'); F.cube(.13, .08, .13, x+.57*math.cos(a), v+1.06, z+.57*math.sin(a), 'dark', RY(-a))
        for f_, w_ in ((8.55, 2.35),): F.lathe([(.14, 0), (.12, .74), (0, .76)], sg*w_, MD(w_, Z(f_)), Z(f_), 'y', 12, 'grey'); F.handwheel(.26, sg*w_, MD(w_, Z(f_))+.86, Z(f_), ax='y', mat='dark', knob=False)
        # breakwater, stayed from forward
        n = 8; q = [(sg*ME(Z(10))*.985*i/n, Z(10.0+.55*(i/n)**1.6)) for i in range(n+1)]; tp = lambda x: .95-.4*(abs(x)/4.1)**2
        F.wall(q if sg < 0 else q[::-1], lambda x, z: MD(x, z)-.03, lambda x, z: MD(x, z)+tp(x), .045); F.tube([(x, MD(x, z)+tp(x), z) for x, z in q], .04, 6, 'grey'); [F.side([(q[i][1]-.05, MD(q[i][0], q[i][1])-.02), (q[i][1]-.72, MD(q[i][0], q[i][1])-.02), (q[i][1]-.05, MD(q[i][0], q[i][1])+tp(q[i][0])*.86)], .04, q[i][0], mat='grey') for i in range(1, 8, 2)]
        hosereel(F, sg*2.4, MD(2.4, Z(14.2)), Z(14.2), sg*.2, .42, .7); vent_goose(F, sg*1.4, MD(1.4, Z(12.0)), Z(12.0), .85, .14, pi); netbasket(F, sg*(ME(Z(17.6))-.62), MD(5, Z(17.6)), Z(17.6), 3.4, .72, .7, -sg*at_edge(17.6)[1])
        paravane(F, sg*5.3, MD(5.3, Z(30.4)), Z(30.4), -sg*.12); raft_rack(F, sg*(ME(Z(25.4))-1.35), MD(5, Z(25.4)), Z(25.4), sg*(pi/2+.12), 1.2) if False else None
        ready_box(F, sg*3.9, MD(3.9, Z(28.6)), Z(28.6), 1.2, .9, .55, sg*.4)
        # a derrick for the paravanes against her house
        z = Z(31.4); X = 4.55; F.lathe([(.3, 0), (.3, .06), (.16, .12), (.14, .5), (0, .5)], sg*X, MD(X, z), z, 'y', 14, 'grey'); F.tube([(sg*X, MD(X, z)+.5, z), (sg*(X+1.6), MD(X, z)+5.4, z+1.0)], .11, 9, 'grey')
    deck_gear(F, (-2.4, 2.0, 5.6, 16.0, 26.2, 33.0, 40.6), (12.0, 27.2, 41.6), ((11.4, 4.0, .28, .85), (15.6, 9.5, .3, .95), (18.4, 5.0, .26, .8), (30.0, 18.4, .28, .85)))
    edge_lines(F, -3.1, 49.4); lines_on(F, [(a, Z(-3.15)) for a in (-.55, .55)], lambda x, z: MD(x, z)-.01)
    hatch(F, 0, MD(0, Z(12.2)), Z(12.2), 1.05, 1.4); hatch(F, 1.9, MD(1.9, Z(16.6)), Z(16.6), .85, 1.15); hatch(F, -1.9, MD(1.9, Z(16.6)), Z(16.6), .85, 1.15); hatch(F, 0, MD(0, Z(18.6)), Z(18.6), 1.2, 1.6); hatch(F, 0, MD(0, Z(5.2)), Z(5.2), .7, .9)
    F.tube([(0, MD(0, Z(-2.9))-.02, Z(-2.9)), (0, MD(0, Z(-2.9))+4.6, Z(-3.0))], .045, 8, 'grey'); F.lathe([(.07, 0), (.07, .07), (0, .11)], 0, MD(0, Z(-2.9))+4.6, Z(-3.0), 'y', 10, 'grey')
    F.tube([(0, MD(0, Z(-3.4)), Z(-3.5)), (0, MD(0, Z(-3.4))+.85, Z(-3.6)), (0, MD(0, Z(-3.4))+1.25, Z(-3.85)), (0, MD(0, Z(-3.4))+1.3, Z(-4.15))], .06, 8, 'grey'); F.lathe([(.16, -.06), (.16, .06), (0, .06)], 0, MD(0, Z(-3.4))+1.18, Z(-4.15), 'x', 14, 'dark')
    barbette(F, 23.1, MD(0, Z(23.1))-.35, y(44.3)); barbette(F, 33.55, COMM-.1, y(57.2))


# ---- her deckhouses forward, two decks of them, the guns' platforms out over her sides ----------------------------------------------------------
def egg(fc, w0=24.1, a=2.75, b=8.3, t0=0.0, t1=pi, n=12, r=0.0):
    """The bulge round a five-inch gun, aft to forward: half-breadth feet, frame. `r` feet in from its edge."""
    return [(w0+(b-r)*math.sin(t)*(1-.06*math.sin(2*t)**2), fc+(a-r/4)*math.cos(t)) for t in [lerp(t0, t1, i/n) for i in range(n+1)]]


GUNS = egg(51.35, t1=2.72)+egg(44.1, t0=.42)                    # the edge of her forward five-inch guns' platform
COMM_ = [(11.7, 54.2)]+GUNS+[(21.5, 40.6), (21.5, 35.0), (8.0, 28.8)]
HA = [(21.2, 46.1), (21.4, 35.2), (7.0, 29.05)]
HB = [(12.6, 52.2), (12.6, 49.6), (21.2, 49.6), (21.3, 35.25), (7.1, 29.0)]


def forward(out):
    A = P('Deckhouse_Forward'); out.append(A); md = lambda x, z: MD(x, z)-.06
    A.prism(M(HA), md, SDF-.02, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(HA)], .045, 5, 'grey', closed=True)
    # the deck over it, carried aft over the gangway to the fore funnel's casing
    deck_plate(A, M([(12.6, 52.3), (12.6, 50.1), (21.7, 50.1), (21.7, 46.0)]), SDF, .12, 'wood')
    A.prism(M(HB), SDF-.01, COMM-.02, 'grey', top=False, bottom=False); A.tube([(x*1.002, SDF+.02, z) for x, z in M(HB)], .05, 5, 'grey', closed=True); deck_plate(A, M(COMM_), COMM, .14, 'wood')
    q, r = O(HA), O(HB)
    for sg in (1, -1):
        s = 'x+' if sg > 0 else 'x-'; o = (sg,)
        ports(A, q[0], q[1], SDF-.85, (.12, .24, .4, .52, .66, .78, .9), .17, o); doors(A, q[0], q[1], MD(6.4, Z(42))+.3, (.06, .6), .72, 1.65, o); ports(A, q[1], q[2], SDF-.85, (.2, .45, .7, .92), .17, o); doors(A, q[1], q[2], MD(5, Z(33))+.32, (.33,), .72, 1.65, o)
        ports(A, r[2], r[3], COMM-.9, (.05, .13, .21, .3, .39, .47, .55, .63, .71, .8, .88, .96), .18, o); ports(A, r[3], r[4], COMM-.9, (.12, .32, .55, .78), .18, o); doors(A, r[0], r[1], SDF+.18, (.45,), .7, 1.65, o)
        for zz in (Z(48.0), Z(42.0)): A.beam((sg*(21.3*FT+.01), SDF+.1, zz), (sg*(21.3*FT+.01), COMM-.2, zz), .03, .1, 'grey')
        # the platform's shield, a coaming inside, knees off the house, the lattice that carries it down to her deck
        b = O(GUNS); b = [(sg*x, z) for x, z in b]; shield(A, b if sg > 0 else b[::-1], COMM-.34, COMM+1.26, every=1.35)
        e = O([(24.1, 54.2), (11.7, 54.2)]); lines_on(A, [(sg*x, z) for x, z in e], COMM, every=1.8); lines_on(A, [(sg*x*.99, z) for x, z in O([(21.5, 40.6), (21.5, 35), (8, 28.8)])], COMM, every=1.8)
        for fc in (51.35, 44.1):
            for k in range(-3, 4):
                f = fc+k*.72; w = 24.1+8.3*math.sqrt(max(0, 1-(k*.72/2.75)**2)); w0 = 21.2 if f < 49.5 else 12.6; bracket(A, (sg*w0*FT, Z(f)), (sg*(w-.5)*FT, Z(f)), COMM-.14, .95 if w0 > 15 else 1.35, .06)
            A.lathe([(1.55, -.14), (1.0, -.5), (.55, -.62), (0, -.62)], sg*24.1*FT, COMM, Z(fc), 'y', 28, 'grey')
            for f in (fc-1.35, fc+1.35):
                z = Z(f); x = min(26.6*FT, ME(z)-.35); pillar(A, sg*x, MD(x, z), COMM-.14, z, .1)
            a_, b_ = Z(fc-1.35), Z(fc+1.35); x = min(26.6*FT, ME(b_)-.35); A.rod((sg*x, MD(x, a_)+.3, a_), (sg*x, COMM-.4, b_), .035, 5, 'grey'); A.rod((sg*x, MD(x, b_)+.3, b_), (sg*x, COMM-.4, a_), .035, 5, 'grey')
        # stairs: from her main deck up to the gangway, on to the guns
        A.stairs((sg*17.6*FT, MD(5.4, Z(53)), Z(52.6)), (sg*17.6*FT, SDF, Z(50.2)), .75); A.stairs((sg*16.2*FT, SDF, Z(49.9)), (sg*16.2*FT, COMM, Z(51.6)), .01) if False else A.rungs(sg*12.6*FT, SDF+.3, COMM+.05, Z(51.6), s, .44, .33, .12)
        lines_on(A, [(sg*21.55*FT, Z(46.3)), (sg*21.55*FT, Z(50.0)), (sg*(17.6*FT+.5), Z(50.0))], SDF, every=1.7); lines_on(A, [(sg*(17.6*FT-.5), Z(50.0)), (sg*12.7*FT, Z(50.0))], SDF, every=1.2)
        for f in (47.0, 49.7): pillar(A, sg*20.8*FT, MD(6.3, Z(f)), SDF-.12, Z(f), .09)
        # what stands about the guns: ready lockers, hoists, a loading machine, the great rafts hung under the sponson
        for w, f, a in ((13.2, 47.0, sg*pi/2), (14.0, 53.5, 0), (13.6, 42.4, sg*.6), (17.8, 40.0, sg*.7), (19.0, 47.8, 0)): ready_box(A, sg*w*FT, COMM, Z(f), 1.5, 1.0, .62, a)
        for w, f in ((18.6, 46.2), (18.6, 49.4)): A.lathe([(.34, 0), (.34, .06), (.26, .1), (.26, .62), (.32, .66), (.32, .76), (0, .78)], sg*w*FT, COMM, Z(f), 'y', 20, 'grey')
        for fc in (51.35, 44.1): A.lathe([(1.12, 0), (1.12, .03), (0, .03)], sg*24.1*FT, COMM, Z(fc), 'y', 36, 'grey')
        with A.at(T(sg*(28.9*FT), y(45.6), Z(47.75)) @ RY(pi/2) @ RX(pi/2)): raft_flat(A, 0, 0, 0, 2.5, 4.1, .27); raft_flat(A, 0, .05, 0, 1.6, 3.1, .22)
        for q_ in (-1.1, 1.1): A.beam((sg*27.4*FT, y(43.8), Z(47.75)+q_), (sg*29.6*FT, y(43.6), Z(47.75)+q_), .08, .1, 'grey'); A.rod((sg*28.7*FT, y(47.6), Z(47.75)+q_), (sg*28.4*FT, COMM-.3, Z(47.75)+q_), .02, 5, 'dark'); A.tube([(sg*27.4*FT, MD(8.3, Z(47.75)), Z(47.75)+q_), (sg*27.4*FT, y(43.9), Z(47.75)+q_)], .06, 7, 'grey')
        # life buoys on their racks, the ladder to the platform forward, a hose reel, three-pounders' pads
        A.ring(.36, .07, sg*(21.5*FT+.05), COMM+.62, Z(37.2), 'x', 20, 6, 'canvas'); hosereel(A, sg*19.4*FT, COMM, Z(36.0), sg*pi/2, .36, .55); A.lathe([(.45, 0), (.45, .1), (.3, .14), (0, .14)], sg*17.4*FT, COMM, Z(38.6), 'y', 20, 'grey'); A.rungs(sg*lerp(21.3, 7.1, .5)*FT, MD(4.4, Z(32))+.4, COMM, Z(32.1), sg*wallspot(q[1], q[2], .5)[2] if False else s, .01, 9, .1) if False else None
        mushroom(A, sg*5.5*FT, COMM, Z(29.9), .24, .7)
    A.door(0, MD(0, Z(29))+.34, Z(29.04), 'z+', .74, 1.65); [A.port(k*1.35, SDF-.85, Z(29.04)+.005, 'z+', .17) for k in (-1, 1)]; [A.port(k*1.2, COMM-.9, Z(29.0)+.005, 'z+', .18) for k in (-1, 0, 1)]; [A.door(k*3.2, MD(3.2, Z(46.1))+.28, Z(46.1), 'z-', .74, 1.65) for k in (-1, 1)]
    lines_on(A, [(x, Z(28.85)) for x in (-2.4, 0, 2.4)], COMM, every=1.6); lines_on(A, [(-12.4*FT, Z(52.2)), (12.4*FT, Z(52.2))], COMM, every=2) if False else None
    lines_on(A, [(x, Z(54.15)) for x in (-3.5, 0, 3.5)], COMM, every=1.75)
    # the pocket of deck abaft the house, between the guns, stands on the narrow house and on posts
    for sg in (1, -1): [pillar(A, sg*w*FT, SDF if f < 52.2 else y(46.3), COMM-.14, Z(f), .08) for w, f in ((11.0, 53.8),)]


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------------
HC = [(8.4, 45.7), (12.0, 45.2), (12.0, 43.2), (9.6, 42.6), (8.6, 41.5), (3.4, 40.05)]
EM = [(12.9, 48.2), (12.9, 43.2), (9.7, 42.75), (5.0, 40.45), (3.5, 39.75)]
CT = [(7.2, 46.0), (7.2, 43.0), (9.3, 42.9), (7.4, 41.7), (4.9, 40.55), (3.3, 39.95)]
TUB = (16.7*FT, Z(46.5), 6.9*FT)
NAV_ = [(25.9, 50.1), (25.9, 47.4), (23.0, 45.4), (14.7, 44.4), (8.9, 42.6), (3.0, 39.8)]
PH = [(6.8, 48.5), (6.8, 43.1), (8.4, 43.1), (8.4, 42.5), (2.9, 39.95)]
PT_ = [(9.6, 47.3), (9.6, 42.1), (5.2, 41.0), (5.0, 39.6), (2.4, 38.85)]


def bridge(out):
    B = P('Bridge'); out.append(B); h = O(HC); house(B, M(HC), COMM, EMER-.02)
    ports(B, h[1], h[2], COMM+2.0, (.25, .75), .17); doors(B, h[1], h[2], COMM+.18, (.5,)) if False else doors(B, h[2], h[3], COMM+.18, (.5,), .66, 1.6); ports(B, h[4], h[5], COMM+2.0, (.2, .5, .8), .17); [B.port(x, COMM+2.0, h[5][1]+.005, 'z+', .17) for x in (-.6, .6)]; [B.door(x, COMM+.18, h[0][1], 'z-', .7, 1.65) for x in (-1.5, 1.5)]
    # her emergency platform, the windshield round it, the clipping room and the conning tower on it
    deck_plate(B, M(EM), EMER, .1); shields(B, M(EM[:3])[:], EMER-.1, EMER+1.15, holes=[], closed=False) if False else None
    for sg in (1, -1):
        c = [(sg*x, z) for x, z in O([(5.0, 48.2), (12.9, 48.2), (12.9, 43.2), (9.7, 42.8)])]; shield(B, c if sg > 0 else c[::-1], EMER-.1, EMER+1.15)
        for f in (47.4, 45.6, 44.0): bracket(B, (sg*(8.4 if f > 45.4 else 12.0)*FT, Z(f)), (sg*12.8*FT, Z(f)), EMER-.1, .6)
        for f, w in ((47.8, 12.2), (47.8, 5.0)): pillar(B, sg*w*FT, COMM, EMER-.1, Z(f), .08)
        B.stairs((sg*10.4*FT, COMM, Z(48.8)), (sg*10.4*FT, EMER, Z(46.9)), .66) if False else B.rungs(sg*12.0*FT, COMM+.3, EMER+1.1, Z(44.6), 'x+' if sg > 0 else 'x-', .42, .33, .12) if False else None
        B.stairs((sg*10.2*FT, EMER, Z(45.0)), (sg*10.2*FT, NAV, Z(47.3)), .66); ready_box(B, sg*10.6*FT, EMER, Z(43.8), .9, .8, .5, sg*pi/2)
    B.stairs((-2.2, COMM, Z(48.6)), (-2.2, EMER, Z(46.5)), .7) if False else B.stairs((0, COMM, Z(49.6)), (0, EMER, Z(48.2)), .8)
    c = O(CT); house(B, M(CT), EMER, NAV-.02); [B.door(x, EMER+.16, c[0][1], 'z-', .7, 1.65) for x in (-1.2, 1.2)]; ports(B, c[0], c[1], EMER+1.6, (.5,), .17)
    for a, b, ts in ((c[2], c[3], (.5,)), (c[3], c[4], (.25, .75)), (c[4], c[5], (.25, .75))):          # the conning tower's sight ports, hooded
        for t in ts:
            x, z, w = wallspot(a, b, t)
            for sg in (1, -1): B.push(T(sg*x, EMER+1.62, z) @ RY(sg*w)); B.box(.46, .2, .1, 0, 0, .03, .02, 'grey'); B.cube(.34, .07, .02, 0, 0, .09, 'glass'); B.pop()
    [(B.box(.46, .2, .1, x, EMER+1.62, c[5][1]+.03, .02, 'grey'), B.cube(.34, .07, .02, x, EMER+1.62, c[5][1]+.09, 'glass')) for x in (-.62, 0, .62)]
    # her navigating bridge: its deck with the 1.1-inch tubs let into its wings, the pilothouse and the chart house
    tubs = [(sg*TUB[0], TUB[1], TUB[2]-.02) for sg in (1, -1)]; o = M(NAV_); deck_plate(B, o, NAV, .12)
    ends = [(sg*8.2*FT, Z(42.3), 1.35) for sg in (1, -1)]+[(0, Z(39.8), 2.2)]
    shields(B, o, NAV-.12, NAV+1.22, holes=tubs+ends+[(0, Z(50.1), 1.7)])
    for sg in (1, -1):
        x, z, r = sg*TUB[0], TUB[1], TUB[2]; g = D(70); m = D(205) if sg > 0 else D(155); tub(B, x, NAV+.02, z, r, 1.28, m+g/2, m+2*pi-g/2, 36, .16)
        B.lathe([(r*.97, -.14), (1.5, -.9), (.8, -1.2), (0, -1.2)], x, NAV, z, 'y', 32, 'grey')
        for k in range(9): t = m+g/2+(k+.5)*(2*pi-g)/9; B.locker(x+(r-.22)*math.sin(t), NAV+.58, z-(r-.22)*math.cos(t), .66, .62, .2, math.atan2(-math.sin(t), math.cos(t)), 'grey')
        for f, w in ((49.8, 25.0), (47.6, 25.0), (49.8, 16.0)): pillar(B, sg*w*FT, COMM, NAV-.12, Z(f), .1)
        for f, w0, w1 in ((49.4, 12.9, 25.4), (44.0, 9.3, 13.4)): bracket(B, (sg*w0*FT*(.55 if f > 49 else 1), Z(min(f, 46.0) if f < 49 else 48.1)), (sg*w1*FT, Z(f if f < 49 else 48.1)), NAV-.12, .9)
        A_, C_ = (sg*25.0*FT, Z(49.8)), (sg*16.0*FT, Z(49.8)); B.rod((A_[0], COMM+.4, A_[1]), (C_[0], NAV-.5, C_[1]), .035, 5, 'grey'); B.rod((C_[0], COMM+.4, C_[1]), (A_[0], NAV-.5, A_[1]), .035, 5, 'grey')
        flagbag(B, sg*17.0*FT, NAV, Z(49.6), 2.7); pelorus(B, sg*24.2*FT, NAV, Z(48.0)); signal12(B, sg*23.9*FT, NAV+.0, Z(49.4), sg*2.0, 1.25); signal12(B, sg*11.8*FT, NAV, Z(43.9), sg*.6, 1.2); lookout(B, sg*10.4*FT, NAV, Z(48.9), sg*2.2)
        B.stairs((sg*8.7*FT, NAV, Z(44.2)), (sg*8.7*FT, PHT, Z(46.5)), .64)
    q = O(PH); house(B, M(PH), NAV, PHT-.02)
    for a, b, ts in ((q[3], q[4], (.1, .29, .48, .67, .86)), (q[2], q[3], (.5,))):               # square windows round the pilothouse
        for t in ts:
            x, z, w = wallspot(a, b, t)
            for sg in (1, -1): B.push(T(sg*x, NAV+1.58, z) @ RY(sg*w)); B.cube(.43, .52, .02, 0, 0, .012, 'glass'); [B.beam((e*.24, -.29, .02), (e*.24, .29, .02), .04, .05, 'grey') for e in (-1, 1)]; [B.beam((-.24, e*.28, .02), (.24, e*.28, .02), .05, .04, 'grey') for e in (-1, 1)]; B.pop()
    for x in (-.58, 0, .58): B.cube(.43, .52, .02, x, NAV+1.58, q[4][1]+.012, 'glass'); [B.beam((x+e*.24, NAV+1.29, q[4][1]+.02), (x+e*.24, NAV+1.87, q[4][1]+.02), .04, .05, 'grey') for e in (-1, 1)]; [B.beam((x-.24, NAV+1.58+e*.28, q[4][1]+.02), (x+.24, NAV+1.58+e*.28, q[4][1]+.02), .05, .04, 'grey') for e in (-1, 1)]
    ports(B, q[0], q[1], NAV+1.65, (.2, .45, .85), .17); doors(B, q[0], q[1], NAV+.16, (.66,)); [B.door(x, NAV+.16, q[0][1], 'z-', .68, 1.65) for x in (-1.1, 1.1)]; B.port(0, NAV+1.65, q[0][1]-.005, 'z-', .17)
    B.lathe([(.2, 0), (.2, .05), (.15, .1), (.14, .95), (.24, 1.05), (.26, 1.2), (.16, 1.38), (0, 1.42)], 0, NAV, Z(49.4), 'y', 20, 'grey')
    # over it: the radio control room, the 1.1-inch directors in their little tubs, the sky lookouts, the director before all
    o = M(PT_); deck_plate(B, o, PHT, .1); shields(B, o, PHT-.1, PHT+1.14, holes=[(sg*8.7*FT, Z(47.4), .8) for sg in (1, -1)])
    for sg in (1, -1):
        x, z = sg*7.6*FT, Z(44.7); tub(B, x, PHT+.75, z, .98, 1.02, n=22, floor=.08); B.lathe([(.4, 0), (.4, .68), (0, .68)], x, PHT, z, 'y', 18, 'grey'); mk51(B, x, PHT+.75, z, sg*1.4); lookout(B, sg*8.0*FT, PHT, Z(42.9), sg*.9)
        for f, w0, w1 in ((46.4, 6.8, 9.5), (43.6, 6.8, 9.5)): bracket(B, (sg*w0*FT, Z(f)), (sg*w1*FT, Z(f)), PHT-.1, .55)
    bracket(B, (0, Z(39.95)), (0, Z(38.95)), PHT-.1, .8); [bracket(B, (sg*1.0, Z(39.95)), (sg*1.0, Z(39.2)), PHT-.1, .7) for sg in (1, -1)]
    R = [(3.2, 48.4), (3.2, 48.1), (5.7, 48.0), (5.7, 46.0)]; h = O(R); deck_plate(B, M([(4.0, 48.7), (6.0, 48.2), (6.0, 47.0)]), PHT, .1); house(B, M(R), PHT, RCR-.02); ports(B, h[2], h[3], PHT+1.7, (.3, .7), .17); B.door(.9, PHT+.14, h[3][1], 'z+', .66, 1.6); B.port(-.8, PHT+1.7, h[3][1]+.005, 'z+', .17); rails(B, M([(5.5, 47.9), (5.5, 46.1)]), RCR, every=1.5); B.rungs(-1.0*FT*3, PHT+.3, RCR+.1, h[3][1], 'z+', .4, .33, .1)
    # the direction finder's loop on that roof
    B.lathe([(.2, 0), (.2, .05), (.1, .1), (.1, .5), (0, .5)], 0, RCR, Z(47.3), 'y', 14, 'grey')
    for r_ in (0, pi/2): B.push(T(0, RCR+1.2, Z(47.3)) @ RY(r_)); B.ring(.62, .04, 0, 0, 0, 'z', 26, 7, 'grey'); B.pop()
    dir19(B, 0, PHT, Z(40.25))


# ---- her fore tripod --------------------------------------------------------------------------------------------------------------------------------------
def pole(p, a, b, r, n=18):
    A, B = Vector(a), Vector(b); at = lambda v: A+(B-A)*((v-A.y)/(B.y-A.y)); k = max(2, round((B.y-A.y)/2.5))
    p.loft([[tuple(at(v)+Vector((r(v)*math.cos(2*pi*j/n), 0, r(v)*math.sin(2*pi*j/n)))) for j in range(n)] for v in [lerp(A.y, B.y, i/k) for i in range(k+1)]], 'grey'); return at


def yard_on(p, v, z, hy, r=.075, drops=(.3, .46, .62, .78)):
    p.tube([(-hy, v+.05, z), (-hy*.5, v+.02, z), (0, v, z), (hy*.5, v+.02, z), (hy, v+.05, z)], r, 9, 'grey')
    for q in (-1, 1):
        p.tube([(q*.2, v-.08, z), (q*.4, v-.55, z-.05), (q*hy*.6, v-.48, z-.05), (q*hy*.96, v+.02, z)], .012, 4, 'rail'); [p.rod((q*hy*t, v+.03, z), (q*hy*t, v-.5+.4*max(0, t-.6)*2, z-.05), .009, 3, 'rail') for t in (.25, .45, .65, .85)]
        p.lathe([(.09, -.03), (.09, .05), (.06, .06), (.06, .24), (.08, .25), (.08, .29), (0, .33)], q*hy*.96, v+.1, z, 'y', 12, 'grey')
        for t in drops: p.box(.06, .14, .06, q*hy*t, v-.12, z, .01, 'dark')


def leg_rungs(p, at, r, v0, v1, dz=-1):
    v = v0
    while v < v1: q = at(v); R = r(v); p.tube([(q.x-.18, v, q.z+dz*R*.6), (q.x-.18, v, q.z+dz*(R+.13)), (q.x+.18, v, q.z+dz*(R+.13)), (q.x+.18, v, q.z+dz*R*.6)], .013, 4, 'rail'); v += .36


FM = lambda h: lerp(42.95, 45.25, (h-39)/91)                    # her foremast's middle, its legs behind
FL = lambda h: (lerp(20.5, 3.3, (h-38)/92), lerp(50.0, 46.7, (h-38)/92))


def foremast(out):
    M_ = P('Foremast'); out.append(M_); r = table([(y(39), .43), (y(80), .4), (y(127), .32)]); at = pole(M_, (0, y(38.4), Z(FM(38.4))), (0, y(127), Z(FM(127))), r, 20); legs = []
    for sg in (1, -1):
        w0, f0 = FL(37.2); w1, f1 = FL(127); rl = table([(y(37), .4), (y(127), .3)]); al = pole(M_, (sg*w0*FT, y(37.2), Z(f0)), (sg*w1*FT, y(127), Z(f1)), rl, 18); legs.append(al); M_.lathe([(.7, 0), (.7, .06), (.5, .12), (.44, .3), (0, .3)], sg*w0*FT, MD(w0*FT, Z(f0)), Z(f0), 'y', 22, 'grey')
        for h in (60, 88, 98, 114): c = al(y(h)); M_.lathe([(rl(y(h))+.03, -.1), (rl(y(h))+.035, .1), (0, .1)], *c, 'y', 18, 'grey')
    for h in (60, 70, 88, 98, 114): c = at(y(h)); M_.lathe([(r(y(h))+.03, -.1), (r(y(h))+.035, .1), (0, .1)], *c, 'y', 20, 'grey')
    for h in (96.5, 115.5):                                       # struts between her three legs
        a, b, c = at(y(h)), legs[0](y(h)), legs[1](y(h)); [M_.tube([tuple(u), tuple(v)], .11, 9, 'grey') for u, v in ((a, b), (a, c), (b, c))]
    leg_rungs(M_, at, r, PHT+1.4, MGP-.3); leg_rungs(M_, at, r, MGP+.3, FCB-.4)
    # the 24-inch signal searchlights' platforms on her after legs
    v = y(92.8)
    for sg in (1, -1):
        c = legs[0 if sg > 0 else 1](v); x, z = sg*7.0*FT, Z(46.6); q = [(x+.95*math.sin(t), z+.95*math.cos(t)) for t in [2*pi*k/20 for k in range(20)]]; M_.prism(q, v-.07, v, 'grey', top=False); M_.prism(q, v-.001, v+.001, 'deck', bottom=False); rails(M_, q, v, holes=[(sg*2.0*FT, z, 1.0)], h=.95, wires=2, every=1.2)
        M_.beam((c.x, v-.12, c.z), (x, v-.1, z), .5, .1, 'grey'); M_.rod((c.x, v-1.3, legs[0 if sg > 0 else 1](v-1.3).z), (x, v-.1, z+.3), .06, 7, 'grey'); M_.beam((x, v-.05, z), (0, v-.05, z), .7, .06, 'dark'); light24(M_, x, v, z, sg*pi/2)
    lines_on(M_, [(-1.2, Z(46.6)-.33), (1.2, Z(46.6)-.33)], v, h=.95, wires=2, every=1.2)
    # her machine guns' platform, half way up: the shield, a rangefinder in its bow, knees out from the legs
    o = [(7.0, 47.55), (13.2, 46.05), (13.2, 45.3), (11.8, 43.3), (6.2, 42.25), (3.6, 41.75), (1.6, 41.35)]; q = M(o); deck_plate(M_, q, MGP, .1); shield(M_, q, MGP-.1, MGP+1.2, closed=True, every=1.5)
    for sg in (1, -1):
        c = legs[0 if sg > 0 else 1]
        for w, f in ((12.6, 45.7), (10.8, 43.3)): M_.rod(tuple(c(MGP-2.6)), (sg*w*FT, MGP-.12, Z(f)), .07, 8, 'grey')
        M_.rod(tuple(at(MGP-2.6)), (sg*5.0*FT, MGP-.12, Z(42.4)), .08, 8, 'grey'); M_.rod(tuple(at(MGP-1.6)), (sg*11.0*FT, MGP-.12, Z(44.6)), .06, 7, 'grey')
        for w, f in ((8.2, 44.05), (9.9, 45.75)): M_.lathe([(.5, 0), (.5, .03), (0, .03)], sg*w*FT, MGP, Z(f), 'y', 24, 'grey')
        ready_box(M_, sg*3.6*FT, MGP, Z(43.6), .8, .7, .4, sg*.5); ready_box(M_, sg*4.6*FT, MGP, Z(47.0), .9, .7, .4, 0)
    x, v, z = 0, MGP, Z(42.35); M_.lathe([(.4, 0), (.4, .06), (.2, .12), (.18, .95), (.3, 1.0), (0, 1.0)], x, v, z, 'y', 18, 'grey'); M_.cyl(.17, 3.6, x, v+1.25, z, 'x', 18, .02, 'grey'); [M_.cyl(.22, .4, s*1.65, v+1.25, z, 'x', 18, .02, 'grey') for s in (-1, 1)]; [M_.cube(.22, .16, .02, s*1.65, v+1.25, z+.225, 'glass') for s in (-1, 1)]; M_.box(.7, .4, .5, 0, v+1.25, z-.05, .04, 'grey')
    # her foretop: the lookouts' cone, the fire control station's drum, a gallery, the director in its own drum over that, the FC's trough
    zc = Z(45.45); R = 6.5*FT; T_ = P('Fire_Control'); out.append(T_)
    T_.lathe([(0, LOOK-.45), (.9, LOOK-.4), (1.35, LOOK), (R-.03, FCB+.1), (R, FCB+.2), (R, FCT-.08), (R-.06, FCT), (0, FCT)], 0, 0, zc, 'y', 48, 'grey')
    for v, rr in ((FCB+.18, R+.02), (FCB+1.0, R+.012), (FCT-.7, R+.012)): T_.tube([(rr*math.sin(t), v, zc+rr*math.cos(t)) for t in [2*pi*k/48 for k in range(48)]], .03, 5, 'grey', closed=True)
    for k in range(18):                                           # its windows under their eyebrow, right round but aft
        t = 2*pi*k/18
        if abs(t-pi) > .5: T_.push(T(0, FCB+1.72, zc) @ RY(t)); T_.cube(.5, .46, .02, 0, 0, R+.004, 'glass'); T_.beam((-.29, 0, R+.02), (-.29, .0001, R+.02), .05, .5, 'grey') if False else T_.cube(.05, .56, .05, .335, 0, R+.0, 'grey'); T_.cube(.66, .05, .2, 0, .33, R+.08, 'grey'); T_.pop()
    for k in range(9): t = lerp(D(-100), D(100), k/8); T_.push(T(0, LOOK+.62, zc) @ RY(t)); T_.port(0, 0, 1.63, 0, .15) if False else T_.cube(.36, .26, .05, 0, 0, 1.62, 'glass', RX(.52)); T_.pop()
    G = 7.6*FT; g = [(G*math.sin(t), zc+G*math.cos(t)) for t in [2*pi*k/36 for k in range(36)]]; T_.prism(g, FCT-.06, FCT, 'grey', top=False); T_.prism(g, FCT, FCT+.002, 'deck', bottom=False); shield(T_, g[::-1], FCT-.02, FCT+1.02, closed=True, every=1.6)
    d1 = FCT+3.35; T_.lathe([(1.25, FCT), (1.25, FCT+.55), (1.42, FCT+.62), (1.42, d1-.3), (1.36, d1-.1), (1.2, d1), (0, d1+.04)], 0, 0, zc, 'y', 40, 'grey'); [T_.tube([(1.43*math.sin(t), v, zc+1.43*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .022, 4, 'grey', closed=True) for v in (FCT+.7, FCT+2.0, d1-.35)]
    T_.box(1.15, 1.1, 1.2, 0, FCT+2.0, zc+1.65, .06, 'grey'); T_.cube(.8, .34, .02, 0, FCT+2.1, zc+2.26, 'glass'); [T_.cube(.02, .3, .4, s*.585, FCT+2.1, zc+1.75, 'glass') for s in (-1, 1)]; T_.cyl(.17, 3.7, 0, FCT+1.6, zc+.35, 'x', 16, .02, 'grey'); [T_.cyl(.22, .4, s*1.7, FCT+1.6, zc+.35, 'x', 16, .02, 'grey') for s in (-1, 1)]
    T_.rungs(0, FCT+.3, d1, zc-1.42, 'z-', .4, .33, .1); [T_.lathe([(.14, 0), (.14, .18), (.1, .22), (0, .24)], s*.6, d1-.02, zc-.55, 'y', 12, 'grey') for s in (-1, 1)]
    for s in (-1, 1): T_.beam((s*.7, d1-.05, zc-.1), (s*.7, d1+.62, zc-.02), .1, .12, 'grey'); T_.beam((s*.7, d1-.02, zc+.5), (s*.7, d1+.5, zc), .07, .07, 'grey')
    radar_mk3(T_, 0, d1+.72, zc-.05, 3.6, .95)
    # her signal yard behind it; the topmast, its stays, and the CXAM on its head
    zt = Z(47.95); yard_on(M_, y(130.5), zt+.28, 6.0); M_.beam((-1.0, y(130.2), zc-R+.05), (-.6, y(130.2), zt+.3), .1, .1, 'grey'); M_.beam((1.0, y(130.2), zc-R+.05), (.6, y(130.2), zt+.3), .1, .1, 'grey')
    tm = pole(M_, (0, y(126.4), zt), (0, y(157.4), zt), table([(y(126), .2), (y(157), .15)]), 14); [M_.box(.5, .26, abs(zc-R-zt)+.3, 0, y(h), (zc-R+zt)/2, .03, 'grey') for h in (127.8, 137.2)]; leg_rungs(M_, tm, lambda v: .18, y(128), y(152))
    v = y(152.6); q = [(.85*math.sin(t), zt+.85*math.cos(t)) for t in [2*pi*k/12 for k in range(12)]]; M_.prism(q, v-.05, v, 'dark'); rails(M_, q, v, h=.95, wires=2, every=1.0); [M_.rod((.12*a, v-1.0, zt+.12*b), (.7*a, v-.05, zt+.7*b), .03, 5, 'grey') for a in (-1, 1) for b in (-1, 1)]
    [M_.rod((s*.1, y(151), zt), (s*1.5, FCT+1.0, zc-1.7), .016, 4, 'rail') for s in (-1, 1)]; radar_sk(M_, 0, y(157.3), zt, 4.4)


def light24(p, x, y0, z, yaw):
    """A 24-inch signal searchlight on its yoke."""
    with p.at(T(x, y0, z) @ RY(yaw)):
        p.lathe([(.34, 0), (.34, .06), (.2, .1), (.17, .5), (.24, .55), (0, .55)], ax='y', seg=20, mat='grey')
        for q in (-1, 1): p.beam((q*.12, .55, 0), (q*.4, .72, 0), .07, .12, 'grey'); p.beam((q*.4, .7, 0), (q*.4, 1.12, 0), .05, .12, 'grey'); p.cyl(.07, .08, q*.39, 1.08, 0, 'x', 12, .01, 'dark')
        p.lathe([(0, -.32), (.16, -.31), (.3, -.22), (.33, -.08), (.33, .24), (.35, .25), (.35, .3), (.31, .3), (.31, .22), (0, .2)], 0, 1.08, 0, 'z', 26, 'grey'); p.lathe([(.305, .0), (0, .0)], 0, 1.08, .24, 'z', 26, 'glass'); [p.cube(.6, .02, .03, 0, 1.08+.12*k, .28, 'grey') for k in (-1, 0, 1)]; p.box(.16, .12, .3, 0, 1.46, 0, .02, 'grey')


# ---- amidships: her funnels, the gangway between her catapults ----------------------------------------------------------------------------------------------------
S1, S2 = Z(55.2), Z(79.1); RK = .0806


def amidships(out):
    A = P('Deckhouse_Midships'); out.append(A); md = lambda x, z: MD(x, z)-.05; t1 = y(46.3)
    # the fore funnel's casing with her airplanes' wings stowed in its after end, steel to waist height and wire mesh above
    h = [(12.5, 61.0), (12.5, 49.0)]; q = O(h); A.prism(M(h), md, t1-.02, 'grey', top=False, bottom=False); A.tube([(x*1.004, MD(x, z)+.04, z) for x, z in M(h)], .045, 5, 'grey', closed=True); deck_plate(A, M([(12.8, 61.3), (12.8, 52.25)]), t1, .1, 'deck')
    for sg in (1, -1):
        s = 'x+' if sg > 0 else 'x-'; X = sg*12.5*FT
        for f in (57.4, 55.2, 53.0): louvre(A, X, MD(3.8, Z(f))+1.75, Z(f), s, 1.9, 1.5, 11, .1)
        A.door(X, MD(3.8, Z(50.2))+.26, Z(50.2), s, .72, 1.65); A.door(sg*1.9, MD(1.9, Z(61))+.26, Z(61.0), 'z-', 1.5, 2.1); A.door(X, MD(3.8, Z(59.8))+.26, Z(59.8), s, .72, 1.65); [A.door(sg*1.4, MD(1.4, Z(49))+.26, Z(49.0), 'z+', .7, 1.65)]
        lines_on(A, [(sg*12.5*FT, Z(52.5)), (sg*12.5*FT, Z(61.1)), (0, Z(61.1))], t1, every=1.8)
        # airplane floats and wings lashed on the casing's roof, vent trunks by the turntables, lockers, the stairs aft
        ready_box(A, sg*2.8, t1, Z(60.2), 1.5, .8, .6, 0); mushroom(A, sg*3.2, t1, Z(52.9), .26, .7)
        for f, w in ((71.0, 14.2), (62.6, 13.4)): z = Z(f); x = sg*w*FT; A.box(1.15, 1.7, .9, x, MD(4.2, z)+.82, z, .05, 'grey'); louvre(A, x, MD(4.2, z)+1.0, z+.45, 'z+', .85, .9, 7, .08); mushroom(A, sg*(w+4)*FT, MD(5.2, z-1.6), z-1.6, .3, .9)
        A.locker(sg*18.2*FT, MD(5.6, Z(60.2))+.02, Z(60.2), 1.8, .9, .7, sg*pi/2); hosereel(A, sg*10.8*FT, MD(3.3, Z(66.6)), Z(66.6), pi/2, .42, .7)
        # the catapult's silo: aircraft spares below, its turning ring over
        r = 5.95*FT; x = 23.3*FT; z = Z(63.0); top = y(43.4)
        A.lathe([(r, MD(x, z)-.12), (r, top-.12), (r+.09, top-.09), (r+.09, top), (r-.1, top+.04), (0, top+.04)], sg*x, 0, z, 'y', 48, 'grey'); [A.tube([(sg*x+(r+.01)*math.cos(t), v, z+(r+.01)*math.sin(t)) for t in [2*pi*k/40 for k in range(40)]], .03, 5, 'grey', closed=True) for v in (MD(x, z)+.12, y(40))]
        A.lathe([(r*.92, top+.03), (r*.92, top+.2), (r*.84, top+.24), (r*.62, top+.24), (r*.62, top+.06), (0, top+.06)], sg*x, 0, z, 'y', 48, 'grey'); A.bolts(28, r*.73, sg*x, top+.24, z, r=.035)
        A.push(T(sg*x, MD(x, z)+.28, z) @ RY(-sg*pi/2)); A.door(0, 0, r-.03, 'z+', .7, 1.55); A.pop(); [A.port(sg*(x+math.sin(t)*r), y(40.6), z+math.cos(t)*r, sg*t, .16) for t in (.5, 2.6, 4.0, 5.5)]
    # airplane mains: two spare floats on the casing's after end, the deck's hatches between
    hatch(A, 0, MD(0, Z(63.4)), Z(63.4), 1.5, 2.0); hatch(A, 0, MD(0, Z(68.6)), Z(68.6), 1.6, 2.2)
    for sg in (1, -1): A.lathe([(0, -3.9), (.1, -3.8), (.3, -2.8), (.42, -1.2), (.46, .2), (.42, 1.6), (.26, 2.7), (.08, 3.1), (0, 3.15)], sg*1.0, t1+.62, Z(59.0)+.7, 'z', 16, 'grey') if False else None
    # the smaller deck house round the after funnel's foot is the superstructure deck's own (block); the stacks themselves:
    K = P('Stacks'); out.append(K); hl, hw = 2.7, 1.93
    for n_, z, yb, y0, y1, hl, hw in ((0, S1, t1, y(47.9), y(87.7), 2.7, 1.93), (1, S2, SD, y(47.9), y(85.0), 2.68, 1.87)):
        oval_skirt(K, z, hl, hw, 3.25, 2.5, yb-.04, yb+(1.05 if n_ == 0 else 1.0), y0+.75); zc = stack(K, z, hl, hw, y0-.2, y1, RK, .55 if n_ else .4, 1.05)
        for v in (y(58), y(68), y(78)): K.tube([(x*1.004, v, zc(v)+q*1.004) for x, q in oval(hw, hl, 40, .35)], .03, 5, 'grey', closed=True)
        for x, e, rr, up in (((0, -1, .16, .35), (.6, -1, .09, .1), (-.6, -1, .09, .1), (.55, 1, .11, .1), (-.55, 1, .11, .1)) if n_ else ((0, -1, .24, -.9), (.62, -1, .11, .1), (-.62, -1, .11, .1), (0, 1, .11, .1))):
            off = hl*math.sqrt(1-(x/hw)**2)*(.99 if x else 1)+rr+.06; q = [(x, v, zc(v)+e*off) for v in (yb+.9, y1-1.4, y1+up)]; K.tube(q, rr, 13, 'grey'); K.ring(rr+.015, .025, *q[-1], 'y', 16, 5, 'grey'); K.lathe([(rr*.8, 0), (0, .001)], q[-1][0], q[-1][1]+.002, q[-1][2], 'y', 13, 'black')
            for t in (.2, .45, .7, .9): v = lerp(y0, y1, t); K.cube(rr*1.3, .06, .34, x, v, zc(v)+e*(off-rr-.05), 'grey')
        # the walk round it a quarter of the way down, its rail; stays
        v = y1-2.5; O_ = [(a*1.3, zc(v)+b*1.18) for a, b in oval(hw, hl, 40, .35)]; I_ = [(a*1.01, zc(v)+b*1.01) for a, b in oval(hw, hl, 40, .35)]
        K.add([(x, v, z_) for x, z_ in O_+I_]+[(x, v-.04, z_) for x, z_ in O_+I_], [f for i in range(40) for f in ((i, 40+i, 40+(i+1) % 40, (i+1) % 40), (80+i, 80+(i+1) % 40, 120+(i+1) % 40, 120+i), (i, (i+1) % 40, 80+(i+1) % 40, 80+i))], 'dark'); [K.tube([(x*.985, v+vv, z_) for x, z_ in O_], .015, 4, 'rail', closed=True) for vv in (.45, .85)]
        for i in range(0, 40, 4): (a, b), (c, d) = O_[i], I_[i]; K.rod((a*.985, v, b), (a*.985, v+.87, b), .018, 4, 'rail'); K.rod((a*.97, v-.03, b), (c, v-.5, d), .025, 4, 'grey')
        for sx in (-1, 1):
            for e in (1, -1): a = Vector((sx*hw*.72, y1-1.5, zc(y1-1.5)+e*hl*.62)); b = Vector((sx*(3.5 if n_ == 0 else 5.4), yb+.02, z+e*(4.4 if n_ == 0 else 3.9))); K.rod(tuple(a), tuple(b), .014, 4, 'rail'); K.lathe([(.05, -.2), (.05, .2)], *a.lerp(b, .9), 'y', 6, 'dark')
        if n_ == 0:                                               # the cowl over the fore funnel's fore lip, turning its smoke off her bridge
            v0 = y1-.25; R = []; k = 16
            for j in range(9):
                t = j/8; ph = t*D(78); row = []
                for i in range(k+1): a = lerp(D(4), D(176), i/k); row.append((hw*1.05*math.cos(a), v0+1.75*math.sin(ph)*math.sin(a)**.55, zc(v0)+hl*.35*(1 if math.sin(a) > 0 else 0)+(hl*.71)*math.sin(a)*math.cos(ph)**.7))
                R.append(row)
            w = k+1; V = [q for r_ in R for q in r_]; F = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(8) for j in range(k)]; K.add(V+[(x*.975, v-.03, z_-.04) for x, v, z_ in V], [f[::-1] for f in F]+[tuple(q+len(V) for q in f) for f in F], 'grey'); K.tube(R[-1], .045, 6, 'grey'); K.tube(R[0], .04, 6, 'grey')
    v = y(74); z = S1-RK*(v-y(47.7))+2.7; K.box(1.3, .07, .62, 0, v, z+.36, .015, 'grey'); [K.lathe([(.06, 0), (.06, .16), (.11, .2), (.11, .66), (.07, .7), (0, .72)], q*.4, v+.04, z+.42, 'y', 12, 'brass') for q in (-1, 1)]; [K.beam((q*.5, v-.7, z), (q*.55, v-.05, z+.6), .05, .06, 'grey') for q in (-1, 1)]


# ---- her superstructure deck: her sides built up under it, five-inch on it, the second conning station's house -------------------------------------------------------------
def block(out):
    A = P('Superstructure_Aft'); out.append(A); md = lambda x, z: MD(x, z)-.05; f0, f1 = 91.9, 73.4
    zs = [lerp(Z(f0), Z(f1), i/16) for i in range(17)]; X = lambda z: ME(z)-.02
    bA, bF = egg(89.1, 22.0, 2.7, 9.9, .5, 2.25, 10), egg(83.2, 18.7, 2.7, 11.7, .75, 2.2, 8)
    edge = [(29.6, 92.05)]+[p for p in bA if p[0] > 29.6]+[p for p in bF if p[0] > 29.75]+[(29.8, 79.5), (29.85, 72.9), (28.6, 72.0)]; edge.sort(key=lambda p: -p[1]); deck_plate(A, M(edge), SD, .14, 'wood')
    c = [(15.6, 92.3), (15.6, 86.2), (12.6, 85.4), (12.6, 71.9)]; q = O(c); A.prism(M(c), md, SD-.13, 'grey', top=False, bottom=False)
    for sg in (1, -1):
        s = 'x+' if sg > 0 else 'x-'; o = (sg,)
        # the shops outboard: her side carried up, its ports and cargo door; their inner wall and ends
        b = [(sg*X(z), z) for z in zs]; b = b if sg > 0 else b[::-1]; A.wall(b, lambda x, z: MD(99, z)-.06, SD-.1, .05); A.tube([(x, SD-.12, z) for x, z in b], .05, 6, 'grey')
        i = [(sg*19.6*FT, Z(f0)), (sg*19.6*FT, Z(f1))]; A.wall(i[::-1] if sg > 0 else i, lambda x, z: MD(x, z)-.05, SD-.13, .05)
        for f, e in ((f0, -1), (f1, 1)): z = Z(f); u = [(sg*19.6*FT, z), (sg*X(z), z)]; A.wall(u if (sg > 0) == (e < 0) else u[::-1], lambda x, z: MD(x, z)-.05, SD-.13, .05); A.door(sg*24.6*FT, MD(7.4, z)+.28, z+e*.026, 'z+' if e > 0 else 'z-', .76, 1.7); A.port(sg*21.4*FT, y(40.6), z+e*.03, 'z+' if e > 0 else 'z-', .17)
        for f in (90.6, 89.2, 87.8, 86.4, 82.0, 80.4, 78.9, 77.4, 76.0, 74.6): z = Z(f); A.port(sg*(X(z)+.026), y(40.4), z, sg*(pi/2-math.atan2(X(z-.5)-X(z+.5), 1)), .18)
        z = Z(84.2); x = sg*(X(z)+.035); A.box(.05, 1.75, 1.35, x, y(39.6), z, .02, 'grey'); A.cube(.03, 1.55, .03, x+sg*.03, y(39.6), z, 'dark'); [A.cube(.06, .1, .22, x+sg*.03, y(39.6)+k, z+e*.6, 'dark') for k in (-.55, .55) for e in (-1, 1)]
        doors(A, q[0], q[1], MD(5, Z(89))+.28, (.4,), .72, 1.6, o); doors(A, q[2], q[3], MD(4, Z(79))+.28, (.2, .55, .85), .72, 1.6, o)
        # the bulwark swept down to her rail at each end of it
        for z0, d in ((Z(f0), -1), (Z(f1), 1)):
            n = 9; w = [(z0+d*2.6*(k/n), lerp(SD-.12, MD(99, z0)+.02, 1-(1-k/n)**2.2)) for k in range(n+1)]; g = [(sg*X(z), z) for z, _ in w]; t = {round(z, 4): h for z, h in w}; g = g if (d > 0) == (sg > 0) else g[::-1]; A.wall(g, lambda x, z: MD(99, z)-.05, lambda x, z: t[round(z, 4)], .04); A.tube([(x, t[round(z, 4)], z) for x, z in g], .05, 6, 'grey')
        # splinter shields round her after five-inch, knees under the bulges, ready lockers and hoists
        for eg, r in ((egg(89.1, 22.0, 2.7, 9.9, .25, 2.55, 12), 0), (egg(83.2, 18.7, 2.7, 11.7, .5, 2.95, 14), 0)): g = [(sg*x, z) for x, z in O(eg)]; shield(A, g if sg > 0 else g[::-1], SD-.02, SD+1.24, every=1.3)
        for f, w in ((90.6, 30.7), (89.1, 31.8), (87.6, 30.7), (84.2, 30.0), (82.6, 30.0)): z = Z(f); bracket(A, (sg*(X(z)+.02), z), (sg*max(w*FT-.1, X(z)+.12), z), SD-.13, .75)
        for w, f in ((22.0, 89.1), (18.7, 83.2)): A.lathe([(1.12, 0), (1.12, .03), (0, .03)], sg*w*FT, SD, Z(f), 'y', 36, 'grey')
        for w, f, a in ((13.6, 90.4, sg*pi/2), (13.6, 88.0, sg*pi/2), (13.4, 85.4, sg*pi/2), (12.8, 80.9, sg*.9), (24.2, 80.0, 0), (15.2, 77.0, 0)): ready_box(A, sg*w*FT, SD, Z(f), 1.5, 1.0, .62, a)
        for w, f in ((17.4, 86.3), (25.8, 86.2)): A.lathe([(.34, 0), (.34, .06), (.26, .1), (.26, .62), (.32, .66), (.32, .76), (0, .78)], sg*w*FT, SD, Z(f), 'y', 20, 'grey')
        lines_on(A, [(sg*29.6*FT, Z(f)) for f in (80.4, 78.6, 76.8, 75, 73.1)]+[(sg*28.4*FT, Z(72.1)), (sg*(11.0*FT+.5), Z(72.1))], SD, every=1.8); lines_on(A, [(sg*(11.0*FT-.5), Z(72.1)), (0, Z(72.1))], SD, every=1.8)
        lines_on(A, [(sg*29.3*FT, Z(91.95)), (sg*(21*FT+.5), Z(91.95))], SD, every=1.6); lines_on(A, [(sg*(21*FT-.5), Z(91.95)), (sg*13.2*FT, Z(91.95))], SD, every=1.6)
        A.stairs((sg*11.0*FT, MD(3.4, Z(69.4)), Z(69.6)), (sg*11.0*FT, SD, Z(71.95)), .7); A.stairs((sg*21*FT, MD(6, Z(94.6)), Z(94.4)), (sg*21*FT, SD, Z(92.1)), .75)
        for f in (72.3,): [pillar(A, sg*w*FT, MD(w*FT, Z(f)), SD-.14, Z(f), .09) for w in (28.0, 21.0)]
        mushroom(A, sg*8.4*FT, SD, Z(74.2), .28, .85); mushroom(A, sg*22.6*FT, SD, Z(75.4), .28, .85); hosereel(A, sg*11.4*FT, SD, Z(82.0), pi/2, .4, .65); netbasket(A, sg*(29.4*FT-.55), SD+.02, Z(77.4), 2.6, .62, .66); raft_rack(A, sg*10.3*FT, SD, Z(86.4), sg*pi/2, 1.2) if False else None
        with A.at(T(sg*24.6*FT, SD+.26, Z(76.8))): raft_flat(A, 0, 0, 0, 2.0, 3.4, .22); raft_flat(A, 0, .4, 0, 2.0, 3.4, .22); [A.cube(2.0, .08, .1, 0, -.22, e, 'grey') for e in (-1.1, 1.1)]
    [A.door(x, MD(1, Z(92.3))+.28, Z(92.3), 'z-', .74, 1.65) for x in (-2.6, 2.6)]; [A.port(x, y(40.6), Z(92.3)-.005, 'z-', .17) for x in (-1.2, 1.2)]; [A.door(x, MD(1, Z(71.9))+.28, Z(71.9), 'z+', .74, 1.65) for x in (-2.2, 2.2)]; [A.port(x, y(40.6), Z(71.9)+.005, 'z+', .17) for x in (-1.0, 1.0)]
    # the house on it: pump room below, the radio transmitter room and second conning station above, a gallery round between
    R = [(9.9, 88.0), (9.9, 83.0)]; h = O(R); house(A, M(R), SD, GAL-.02); ports(A, h[0], h[1], SD+1.9, (.2, .5, .8), .17); doors(A, h[0], h[1], SD+.16, (.35,)); [A.port(x, SD+1.9, h[1][1]+.005, 'z+', .17) for x in (-1.6, 1.6)]; A.door(0, SD+.16, h[1][1], 'z+', .72, 1.65)
    g = [(3.4, 90.0), (5.6, 88.9), (12.4, 88.7), (13.0, 88.2), (13.0, 82.2), (12.4, 81.7)]; o = M(g); deck_plate(A, o, GAL, .1); shields(A, o, GAL-.1, GAL+1.15, holes=[(sg*12.0*FT, Z(82.4), .55) for sg in (1, -1)]+[(0, S2, 3.05)])
    R = [(9.9, 87.9), (9.9, 82.9)]; h = O(R); house(A, M(R), GAL, SLP-.02); ports(A, h[0], h[1], GAL+1.9, (.12, .3), .17); doors(A, h[0], h[1], GAL+.16, (.5,)); A.door(-1.6, GAL+.16, h[0][1], 'z-', .7, 1.65)
    for a, b in ((.66, .0), (.78, .0), (.9, .0)):                   # her second conning station's sight ports
        x, z, w = wallspot(h[0], h[1], a)
        for sg in (1, -1): A.push(T(sg*x, GAL+2.2, z) @ RY(sg*w)); A.cube(.4, .34, .02, 0, 0, .012, 'glass'); [A.beam((-.23, e*.19, .02), (.23, e*.19, .02), .05, .04, 'grey') for e in (-1, 1)]; A.pop()
    for k in range(-3, 4): A.cube(.5, .36, .02, k*.72, GAL+2.2, h[1][1]+.012, 'glass'); [A.beam((k*.72-.28, GAL+2.2+e*.2, h[1][1]+.02), (k*.72+.28, GAL+2.2+e*.2, h[1][1]+.02), .05, .04, 'grey') for e in (-1, 1)]
    for sg in (1, -1):
        for f in (87.6, 85.5, 83.4): bracket(A, (sg*9.9*FT, Z(f)), (sg*12.9*FT, Z(f)), GAL-.1, .7)
        for f in (87.4, 83.4): pillar(A, sg*12.4*FT, SD, GAL-.1, Z(f), .07) if f > 85 else None
        A.rungs(sg*3.0, SD+.3, GAL+.05, Z(83.0), 'z+', .42, .33, .1); A.rungs(sg*9.9*FT, GAL+.3, SLP+.05, Z(84.0), 'x+' if sg > 0 else 'x-', .42, .33, .1); pelorus(A, sg*11.6*FT, GAL, Z(83.2)); hosereel(A, sg*11.4*FT, GAL, Z(86.6), pi/2, .3, .45)
    # her searchlights' platform on its roof, a lobe at each corner
    C = [(11.3, 88.0, 3.75*FT), (9.2, 82.3, 3.75*FT)]; o = M([(3.0, 88.9), (9.9, 88.7), (10.4, 87.6), (10.4, 82.6), (8.4, 81.75)]); deck_plate(A, o, SLP, .1); H = [(sg*w*FT, Z(f), r) for sg in (1, -1) for w, f, r in C]
    shields(A, o, SLP-.1, SLP+1.08, holes=H+[(sg*10.4*FT, Z(84.0), .5) for sg in (1, -1)])
    for x, z, r in H:
        c = ring_of(x, z, r, n=24); A.prism(c, SLP-.102, SLP+.004, 'grey', top=False); A.prism(c, SLP+.003, SLP+.005, 'deck', bottom=False); shields(A, c, SLP-.104, SLP+1.08, holes=[(0, Z(85.2), 3.72 if abs(z-Z(88)) < 1 else 3.75)], every=1.6); A.lathe([(r*.97, -.1), (.5, -.95), (.2, -1.1), (0, -1.1)], x, SLP, z, 'y', 24, 'grey')
        A.lathe([(.55, .0), (.55, .035), (0, .035)], x, SLP, z, 'y', 24, 'grey') if False else None
    for x in (-1.0, 0, 1.0): A.lathe([(.12, 0), (.12, .1), (.07, .14), (.1, .22), (.07, .3), (.1, .38), (.07, .46), (.09, .56), (0, .6)], x, SLP, Z(86.2), 'y', 12, 'dark')
    [mushroom(A, x, SLP, Z(84.4), .22, .6) for x in (-1.3, 1.3)]
    # her boat and airplane crane on its tripod before the after funnel
    king_crane(A, 0, SD, Z(75.4), H=8.35, L=18.6, yaw=0, elev=D(60), foot=.55, drum=False)
    for sg in (1, -1): A.tube([(sg*.2, y(69.4), Z(75.55)), (sg*9.6*FT, SD, Z(80.2))], .17, 12, 'grey'); A.lathe([(.36, 0), (.36, .05), (.24, .12), (0, .12)], sg*9.6*FT, SD, Z(80.2), 'y', 16, 'grey')


# ---- abaft it: the boats' deck, the after tripod with its directors, the house round her after barbette --------------------------------------------------------------------------
AL = lambda h: (lerp(11.8, 3.6, (h-35.3)/36.9), lerp(102.8, 101.75, (h-35.3)/36.9))


def after(out):
    A = P('Deckhouse_Aft'); out.append(A); md = lambda x, z: MD(x, z)-.05
    h = [(8.0, 113.1), (23.6, 105.95), (23.6, 104.1)]; q = O(h); A.prism(M(h), md, AFT-.02, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(h)], .045, 5, 'grey', closed=True); d = [(8.3, 113.35), (24.0, 106.05), (24.0, 103.9)]; deck_plate(A, M(d), AFT, .12, 'wood')
    h2 = [(8.1, 104.2), (8.1, 100.0), (11.9, 100.0), (11.9, 97.0)]; r = O(h2); A.prism(M(h2), md, SD-.12, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(h2)], .045, 5, 'grey', closed=True)
    e = [(16.0, 103.95), (13.4, 100.2), (13.4, 92.0)]; deck_plate(A, M(e), SD-.002, .12, 'wood')
    for sg in (1, -1):
        o = (sg,); s = 'x+' if sg > 0 else 'x-'
        ports(A, q[0], q[1], AFT-.85, (.1, .3, .5, .7, .9), .17, o); doors(A, q[0], q[1], MD(4, Z(110))+.3, (.42,), .72, 1.65, o); ports(A, q[1], q[2], AFT-.85, (.5,), .17, o); doors(A, r[0], r[1], MD(3, Z(102))+.28, (.5,), .72, 1.65, o); ports(A, r[2], r[3], SD-1.0, (.3, .7), .17, o); A.door(sg*18.0*FT, MD(5.5, Z(104.1))+.28, Z(104.1), 'z+', .74, 1.65); A.port(sg*14.0*FT, AFT-.95, Z(104.1)+.005, 'z+', .17); A.port(sg*21.4*FT, AFT-.95, Z(104.1)+.005, 'z+', .17)
        lines_on(A, [(sg*x*.99, z) for x, z in O(d)], AFT, every=1.8); lines_on(A, [(sg*23.8*FT, Z(103.95)), (sg*16.6*FT, Z(103.95))], AFT, every=1.7)
        lines_on(A, [(sg*x*.99, z) for x, z in O(e)[:2]]+[(sg*13.2*FT, Z(f)) for f in (98, 96, 94, 92.2)], SD, every=1.9)
        for f in (95.6, 93.6): pillar(A, sg*12.6*FT, MD(3.9, Z(f)), SD-.12, Z(f), .09)
        for f in (102.8, 101.2): bracket(A, (sg*8.1*FT, Z(f)), (sg*(15.0 if f > 102 else 13.6)*FT, Z(f)), SD-.12, .9)
        A.rungs(sg*11.4*FT, SD+.2, AFT+.1, Z(104.1), 'z+', .5, .33, .1); ready_box(A, sg*4.4*FT, SD, Z(102.4), 1.4, 1.0, .62, sg*pi/2); paravane(A, sg*20.2*FT, MD(6.1, Z(113.6)), Z(113.0), sg*.36); raft_rack(A, sg*(23.6*FT+.02), MD(7.3, Z(104.9))+.0, Z(104.95), sg*pi/2, 1.35, 1.45, 2.0) if False else None
        z = Z(108.6); X_, Z_, w = wallspot(q[0], q[1], .62); A.push(T(sg*X_, AFT-1.1, Z_) @ RY(sg*w)); A.push(T(0, 0, .42) @ RX(pi/2)); raft_flat(A, 0, 0, 0, 3.0, 1.55, .2); A.pop(); [A.beam((k, -.8, 0), (k, -.8, .7), .08, .08, 'grey') for k in (-.8, .8)]; A.pop()
        mushroom(A, sg*16.2*FT, AFT, Z(107.6), .28, .8); hosereel(A, sg*20.6*FT, AFT, Z(105.3), 0, .4, .65)
    A.door(0, MD(0, Z(113.1))+.28, Z(113.1), 'z-', .74, 1.65); [A.port(x, AFT-.85, Z(113.1)-.005, 'z-', .17) for x in (-1.5, 1.5)]; [A.door(x, MD(1, Z(97))+.28, Z(97.0), 'z+', .74, 1.65) for x in (-2.4, 2.4)]; [A.port(x, SD-1.0, Z(97.0)+.005, 'z+', .17) for x in (-.9, .9)]
    lines_on(A, [(x, Z(113.25)) for x in (-2.4, 0, 2.4)], AFT, every=1.6); barbette(A, 108.95, AFT-.1, y(47.7)); barbette(A, 119.35, MD(0, Z(119.35))-.3, y(36.5))


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); ty = y(71.8); r = table([(y(36), .4), (ty, .34)]); at = pole(M_, (0, SD-.1, Z(98.25)), (0, ty, Z(98.95)), r, 20)
    M_.lathe([(.62, 0), (.62, .06), (.46, .12), (.42, .28), (0, .28)], 0, SD, Z(98.25), 'y', 22, 'grey'); legs = []
    for sg in (1, -1):
        w0, f0 = AL(34.6); w1, f1 = AL(71.8); rl = table([(y(34), .38), (ty, .3)]); al = pole(M_, (sg*w0*FT, y(34.6), Z(f0)), (sg*w1*FT, ty, Z(f1)), rl, 18); legs.append(al); M_.lathe([(.66, 0), (.66, .06), (.48, .12), (.42, .3), (0, .3)], sg*w0*FT, MD(w0*FT, Z(f0)), Z(f0), 'y', 22, 'grey')
    for h in (52.5,): a, b, c = at(y(h)), legs[0](y(h)), legs[1](y(h)); [M_.tube([tuple(u), tuple(v)], .1, 9, 'grey') for u, v in ((a, b), (a, c), (b, c))]
    leg_rungs(M_, at, r, SD+.4, DP8-.3, 1)
    # the after main battery director's platform, the plotting room before it
    o = [(3.6, 103.5), (10.4, 101.4), (10.6, 98.2)]; q = M(o); deck_plate(M_, q, DP8, .1); shields(M_, q, DP8-.1, DP8+1.12, holes=[(0, Z(98.2), .7)])
    for sg in (1, -1):
        l = legs[0 if sg > 0 else 1]
        for w, f in ((9.6, 101.2), (4.0, 103.1)): M_.rod(tuple(l(DP8-2.2)), (sg*w*FT, DP8-.1, Z(f)), .07, 8, 'grey')
        M_.rod(tuple(at(DP8-2.4)), (sg*8.6*FT, DP8-.1, Z(98.6)), .07, 8, 'grey')
    h = [(4.6, 100.9), (9.0, 98.9)]; c = O(h); M_.prism(M(h), DP8, DP5-.1, 'grey', top=False, bottom=False); ports(M_, c[0], c[1], DP8+1.8, (.3, .7), .17); doors(M_, c[0], c[1], DP8+.14, (.5,), .66, 1.6) if False else None; M_.door(1.3, DP8+.14, c[1][1], 'z+', .68, 1.6); M_.port(-1.2, DP8+1.8, c[1][1]+.005, 'z+', .17); M_.port(0, DP8+1.8, c[0][1]-.005, 'z-', .17)
    x, z = 0, Z(102.35); M_.lathe([(.75, 0), (.75, .1), (.6, .15), (.55, .55), (.85, .62), (.85, 1.35), (.78, 1.45), (0, 1.48)], x, DP8, z, 'y', 28, 'grey'); [M_.cyl(.07, .5, s*.4, DP8+1.1, z-.75, 'z', 12, .01, 'dark') for s in (-1, 1)]; M_.box(1.1, .3, .4, 0, DP8+1.12, z-.75, .03, 'grey')
    # over it her after anti-aircraft director, a gun in a tub at each corner of its platform
    C = [(6.7, 103.2, 3.9*FT), (10.0, 99.1, 3.9*FT)]; o = [(3.0, 104.15), (6.7, 104.17), (10.35, 103.0), (13.7, 99.4), (12.6, 98.3), (10.0, 98.12)]; q = M(o); deck_plate(M_, q, DP5, .1); shield(M_, q, DP5-.1, DP5+1.15, closed=True, every=1.5)
    for sg in (1, -1):
        for w, f, _ in C: M_.lathe([(.5, 0), (.5, .03), (0, .03)], sg*w*FT, DP5, Z(f), 'y', 24, 'grey')
        l = legs[0 if sg > 0 else 1]; [M_.rod(tuple(l(DP5-2.0)), (sg*w*FT, DP5-.1, Z(f)), .07, 8, 'grey') for w, f in ((6.6, 103.6), (9.8, 101.8))]; [M_.rod((sg*8.9*FT, DP5-1.7, Z(98.95)), (sg*12.6*FT, DP5-.1, Z(f)), .06, 7, 'grey') for f in (99.6, 98.6)]
        ready_box(M_, sg*7.6*FT, DP5, Z(101.3), .9, .7, .42, sg*1.2); lookout(M_, sg*3.0*FT, DP5, Z(103.6), sg*2.7)
    M_.lathe([(.82, 0), (.82, .98), (0, .98)], 0, DP5, Z(100.75), 'y', 28, 'grey') if False else None; mk33(M_, 0, DP5+.95, Z(100.9), -1); M_.rungs(-1.9, DP8+.3, DP5+.05, Z(98.9), 'z+', .4, .33, .1)
    # her pole mainmast abaft the second conning station: yard, gaff, a crow's platform, the boat boom's rest
    f = lambda h: 88.62+(h-43.2)*.0255; rp = table([(SD, .24), (y(92), .19), (y(127), .08)]); ap = pole(M_, (0, SD-.05, Z(f(43.2))), (0, y(127), Z(f(127))), rp, 14); leg_rungs(M_, ap, rp, SLP+.4, y(122)); M_.lathe([(.4, 0), (.4, .05), (.28, .1), (0, .1)], 0, SD, Z(f(43.2)), 'y', 16, 'grey')
    c = ap(y(117)); yard_on(M_, c.y, c.z-.12, 3.5, .06); c = ap(y(92.4)); o_ = mirror([(.7, c.z-.8), (.7, c.z+.35)]); deck_plate(M_, o_, c.y, .06, 'dark'); rails(M_, o_, c.y, h=.95, wires=2, every=1.0); [M_.rod((0, c.y-1.0, c.z), (s*.6, c.y-.05, c.z-.7), .03, 5, 'grey') for s in (-1, 1)]
    g0, g1 = ap(y(96.5)), ap(y(104)); M_.tube([(0, g0.y, g0.z-.15), (0, g1.y+.6, g1.z-4.4)], .06, 8, 'grey'); M_.rod((0, ap(y(110)).y, ap(y(110)).z), (0, g1.y+.55, g1.z-4.2), .012, 4, 'rail'); M_.lathe([(.07, 0), (.07, .08), (0, .13)], *ap(y(127)), 'y', 10, 'grey')
    for s in (-1, 1): M_.rod((s*.05, y(114), ap(y(114)).z), (s*9.8*FT, SLP+1.0, Z(87.2)), .014, 4, 'rail'); M_.rod((s*.05, y(114), ap(y(114)).z), (s*13.2*FT, SD+.1, Z(93.4)), .014, 4, 'rail')


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------------------------------
def cradle(p, x, z, y0, y1, w):
    p.front([(x-w*.5, y0), (x+w*.5, y0), (x+w*.56, y1+.5), (x+w*.44, y1+.3), (x+w*.24, y1+.08), (x, y1), (x-w*.24, y1+.08), (x-w*.44, y1+.3), (x-w*.56, y1+.5)], .12, z, mat='grey')


def boats(out):
    W = P('Boats'); out.append(W)
    # on her superstructure deck's after part: two thirty-five-foot motor boats, a whaleboat between
    for sg in (1, -1):
        x, z = sg*7.9*FT, Z(96.2); launch(W, x, SD+.42, z, 10.65, 2.65, 1.4, cabin=True); [cradle(W, x, z+e, SD-.01, SD+.44, 1.9) for e in (-2.6, 2.2)]
    W.whaleboat(0, SD+.42, Z(94.6), 7.6, 1.95, 1.05, cover=True, gripes=(-2.0, 2.0)); [cradle(W, 0, Z(94.6)+e, SD-.01, SD+.44, 1.4) for e in (-2.0, 2.0)]
    # her launches on the main deck beside them: a forty-footer to port, a thirty-six to starboard
    for sg, L_, B_, H_, f in ((1, 12.2, 3.35, 1.7, 97.7), (-1, 11.0, 3.05, 1.6, 98.0)):
        x, z = sg*20.8*FT, Z(f); v = MD(6.3, z)+.42; launch(W, x, v, z, L_, B_, H_, cover=sg > 0); [cradle(W, x, z+e, MD(6.3, z+e)-.02, v+.02, 2.3) for e in (-3.0, 2.8)]
        # over the side of each a whaleboat at her davits, griped in to a spar
        Lw, Bw = (7.92, 2.24) if sg > 0 else (9.14, 2.3); z = Z(97.2); x = ME(z)+1.55; v = y(37.2); W.whaleboat(sg*x, v, z, Lw, Bw, 1.08, cover=False, gripes=(-2.0, 2.0))
        for e in (-3.05, 3.05):
            b = z+e; X = ME(b)-.32; yd = MD(X, b); H2 = v+2.75; W.lathe([(.32, 0), (.32, .08), (.2, .18), (.18, .7), (0, .7)], sg*X, yd, b, 'y', 18, 'grey')
            q = [(X, yd+.1)]+[(lerp(X, x, 1-math.cos(k)), H2-1.8+1.8*math.sin(k)) for k in [pi/2*i/10 for i in range(11)]]; W.tube([(sg*p_, q_, b) for p_, q_ in q], .125, 14, 'grey')
            W.box(.16, .36, .16, sg*x, H2-.33, b, .02, 'dark'); W.box(.16, .3, .16, sg*x, v+1.6, b, .02, 'dark'); [W.rod((sg*x+k, H2-.45, b), (sg*x+k, v+1.7, b), .012, 4, 'dark') for k in (-.05, .05)]; W.rod((sg*x, v+1.5, b), (sg*x, v+1.05, b), .022, 5, 'dark'); W.rod((sg*x, H2-.1, b), (sg*(ME(b)-.4), yd+.4, b-1.2 if e < 0 else b+1.2), .012, 4, 'rail')
        W.rod((sg*x, H2-.12, z-3.05), (sg*x, H2-.12, z+3.05), .014, 4, 'rail'); W.tube([(sg*(ME(z)+.22), v+.75, z-3.05), (sg*(ME(z)+.22), v+.75, z+3.05)], .09, 9, 'wood'); [W.rod((sg*(ME(z+e)-.2), MD(8.7, z)+.9, z+e), (sg*(ME(z)+.22), v+.75, z+e), .03, 5, 'grey') for e in (-3.05, 3.05)]


# ---- her fantail ------------------------------------------------------------------------------------------------------------------------------------------------------------
def fantail(out):
    F = P('Quarterdeck'); out.append(F); v = y(37.1); r = 6.9*FT; z = Z(133.0)
    # the 1.1-inch pair in one shield, their directors in the lobes before them
    for sg in (1, -1):
        x = sg*8.9*FT; c = ring_of(x, z, r, n=32); F.prism(c, MD(0, z)-.35, v, 'grey', top=False, bottom=False); F.prism(c, v-.001, v+.003, 'deck', bottom=False)
        d = (sg*8.3*FT, Z(130.15), 4.1*FT); c2 = ring_of(*d, n=24); F.prism(c2, MD(0, d[1])-.35, v-.004, 'grey', top=False, bottom=False); F.prism(c2, v-.006, v-.002, 'deck', bottom=False); mk51(F, d[0], v, d[1], sg*2.4)
        full = ring_of(x, z, r, n=48); shields(F, full, v-.02, v+1.3, holes=[(0, z, 1.75), (d[0], d[1], d[2])], every=1.5); shields(F, ring_of(*d, n=32), v-.02, v+1.3, holes=[(x, z, r), (0, d[1], 1.45)], every=1.4)
        for k in range(8): t = lerp(D(-60), D(110), k/7); t = t if sg > 0 else -t; F.locker(x+(r-.24)*math.sin(t), v+.6, z-(r-.24)*math.cos(t), .66, .62, .2, math.atan2(-math.sin(t), math.cos(t)), 'grey')
        hatch(F, sg*6.4*FT, MD(1.9, Z(126.2)), Z(126.4), .95, 1.3); hosereel(F, sg*12.6*FT, MD(3.8, Z(127.4)), Z(127.4), sg*.4, .45, .8); netbasket(F, sg*(ME(Z(122.6))-.62), MD(7, Z(122.6)), Z(122.6), 3.2, .72, .7, sg*.05)
        for f, w in ((137.6, 8.6),): pillar(F, sg*w*FT, MD(w*FT, Z(f)), MD(w*FT, Z(f))+1.5, Z(f), .05) if False else None
        F.lathe([(.26, 0), (.26, 1.05), (.18, 1.16), (0, 1.18)], sg*1.3, MD(1.3, Z(140.7)), Z(140.7), 'y', 16, 'grey'); F.lathe([(.26, 0), (.26, 1.05), (.18, 1.16), (0, 1.18)], sg*1.95, MD(1.9, Z(140.4)), Z(140.4), 'y', 16, 'grey')
        e = ME(Z(115.4)); raft_rack(F, sg*(e-1.9), MD(5, Z(115.4)), Z(116.6), sg*(-pi/2), 1.2) if False else None
    F.prism([(1.1, Z(134.2)), (1.1, Z(131.4)), (-1.1, Z(131.4)), (-1.1, Z(134.2))], MD(0, Z(133))-.3, v-.008, 'grey', top=False, bottom=False); F.prism([(1.1, Z(134.2)), (1.1, Z(131.4)), (-1.1, Z(131.4)), (-1.1, Z(134.2))], v-.01, v-.006, 'deck', bottom=False)
    deck_gear(F, (113.6, 121.0, 129.4, 137.4, 141.4), (58.6, 70.0, 102.9, 124.4, 138.6), ((117.4, 17.0, .28, .85), (124.6, 15.5, .3, .9), (128.2, 5.0, .26, .8), (138.8, 5.4, .26, .8), (106.6, 25.6, .26, .8)))
    edge_lines(F, 58.2, 70.6); edge_lines(F, 104.2, 139.8); st = (139.8, 140.7, 141.4, 141.9, 142.15); [lines_on(F, [(sg*(ME(Z(f))-.09), Z(f)) for f in st], lambda a, b: MD(a, b)-.01, every=1.3) for sg in (1, -1)]; w = ME(Z(142.15))-.09; lines_on(F, [(-w, Z(142.16)), (0, Z(142.24)), (w, Z(142.16))], lambda a, b: MD(a, b)-.01, every=1.2)
    for f0, f1 in ((94.8, 100.9),): pass
    hatch(F, 0, MD(0, Z(125.4)), Z(125.6), 1.3, 1.8); hatch(F, 0, MD(0, Z(137.2)), Z(137.2), 1.1, 1.5); hatch(F, 0, MD(0, Z(128.4)), Z(128.4), 1.0, 1.3); F.lathe([(.62, 0), (.62, .05), (.5, .1), (.42, .3), (.4, .7), (.52, .8), (.52, .92), (.44, 1.0), (0, 1.02)], 0, MD(0, Z(139.4)), Z(139.4), 'y', 24, 'grey')
    F.tube([(0, MD(0, Z(141.8))-.02, Z(141.7)), (0, MD(0, Z(141.8))+4.4, Z(142.6))], .05, 8, 'grey'); F.lathe([(.07, 0), (.07, .07), (0, .11)], 0, MD(0, Z(141.8))+4.4, Z(142.6), 'y', 10, 'grey')


# ---- her wireless and stays ---------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); yf, ym = y(130.6), y(117.1); zf, zm = Z(47.95)+.28, Z(90.5)-.12
    for q in (-1, 1):
        for x0, x1 in ((5.0, 3.0), (2.8, 1.6)):
            A, B = Vector((q*x0, yf, zf)), Vector((q*x1, ym, zm)); n = 14; w.tube([A+(B-A)*(i/n)-Vector((0, 4*1.0*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.035, .965): c = A+(B-A)*t-Vector((0, 4*1.0*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        for t in (.4, .5, .6, .7, .8): w.rod((q*6.0*t, yf-.1, zf), (q*(4.0+1.9*(t-.4)*2), NAV+1.0, Z(49.6)), .008, 3, 'rail')
        A, B = Vector((q*2.0, ym, zm)), Vector((q*1.0, DP5+1.15, Z(104.0))); w.tube([A+(B-A)*(i/8)-Vector((0, 4*.3*(i/8)*(1-i/8), 0)) for i in range(9)], .012, 4, 'rail')
