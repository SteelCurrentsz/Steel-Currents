"""Steel Currents: Naval Battles. USS Evarts (DE-5), the first of the short-hulled destroyer escorts, as she was in August 1944: two
3-inch/50s forward, one over the other, and one aft, a quadruple 1.1-inch over the after house, nine Oerlikons in their tubs, her
Hedgehog on her forecastle, eight K-guns and two tracks on her quarterdeck, a pole mast with her air and surface search on it.

Her hull is worked up in metres (evarts_lines.py). Where every gun and tub stands, her funnel's raked cap and her bridge are off
the photograph of her a blimp of ZP-11 took east of Boston on 19 August 1944 (NH 107099); how her houses are laid out in plan, off
a detailed model of the class cut level by level. Metres: +z her bow, +x to port, her water-line at nought."""
import usn_fine as uf, usn as us, usn_std as ust
from usn_std import *
from usn_battleship import PED, RING
import usn_decks as uv
from usn_decks import nose
from parts import anchor
from evarts_lines import L, STATIONS, STERN, f_
M = mirror; K = Deck(L, .02); MD = K.MD
P.port_seg = 12; P.door_seg = 2

D1, D2, D3 = 5.72, 7.95, 10.05
G1, G2, G3 = 33.0, 24.7, -26.9                                              # her three 3-inch
QZ = -18.5; HH = 28.95
OER = [(0, D2, 21.6, 0), (3.3, D1+.0, 15.1, 1.2), (-3.3, D1+.0, 15.1, -1.2), (3.05, 5.83, -.55, 1.4), (-3.05, 5.83, -.55, -1.4), (3.05, 5.02, -4.75, 1.6), (-3.05, 5.02, -4.75, -1.6), (3.1, 4.62, -11.15, 1.7), (-3.1, 4.62, -11.15, -1.7)]
OER[1] = (4.2, D2-.55, 16.4, 1.2); OER[2] = (-4.2, D2-.55, 16.4, -1.2)
KG = [(-3.85, -21.0), (3.85, -21.0), (-3.85, -24.0), (3.85, -24.0), (-3.6, -30.2), (3.6, -30.2), (-3.35, -33.2), (3.35, -33.2)]


def hedgehog(b, g):
    """The Mark 10 projector: its bed on the deck, four cradles of six spigots each leaned a little more than the last, two dozen bombs with their ring tails on them, the blast plate stood up behind."""
    b.box(1.86, .1, 2.0, 0, .05, -.05, .02, 'grey'); [b.beam((x, .12, -1.0), (x, .12, .95), .08, .12, 'grey') for x in (-.86, .86)]; rows = [(-.68, D_(62)), (-.24, D_(57)), (.2, D_(52)), (.64, D_(47))]
    for z, e in rows:
        b.beam((-.9, .34, z), (.9, .34, z), .16, .16, 'grey'); [b.side([(z-.16, .1), (z+.16, .1), (z+.07, .42), (z-.07, .42)], .05, x, mat='grey') for x in (-.88, -.3, .3, .88)]
        for i in range(6):
            x = -.75+.3*i; a = (i-2.5)*.03
            with g.at(T(x, .42, z) @ RZ(-a) @ RX(-e)):
                g.lathe([(0, .0), (.022, .0), (.022, .3), (.03, .32), (.034, .62), (.09, .7), (.089, 1.02), (.075, 1.1), (.045, 1.16), (0, 1.18)], ax='z', seg=12, mat='dark'); g.lathe([(.088, .3), (.088, .46), (.08, .46), (.08, .3)], ax='z', seg=12, mat='dark'); [g.cube(.16 if q else .012, .012 if q else .16, .14, 0, 0, .38, 'dark') for q in (0, 1)]
            b.cyl(.05, .1, x, .4, z, 'y', 10, .01, 'grey')
    b.side([(-1.16, .06), (-1.1, .06), (-1.52, 1.9), (-1.58, 1.9)], 2.1, 0, mat='grey'); [b.side([(-1.14, .06), (-1.75, .06), (-1.5, 1.5)][::-1], .05, x, mat='grey') for x in (-.9, 0, .9)]; b.box(.3, .4, .24, 1.12, .3, -.7, .03, 'grey')
    return .42, 0.0


D_ = lambda a: a*pi/180
KINDS = {'m76s': (ust.three50s, 1), 'aa11': (uf.quad11f, 4), 'oer1': uf.KINDS['oer1'], 'hhog': (hedgehog, 24)}
SEATS = [('m76s', 'Mount_31', 0, MD(0, G1)+.16, G1, 0), ('m76s', 'Mount_32', 0, D1+.05, G2, 0), ('m76s', 'Mount_33', 0, 4.62, G3, pi), ('aa11', 'Quad_1', 0, 5.02+PED+.05, QZ, pi), ('hhog', 'Hedgehog', 0, MD(0, HH)+.03, HH, 0)]
SEATS += [('oer1', f'Oerlikon_{i+1}', x, v+.04, z, a) for i, (x, v, z, a) in enumerate(OER)]
SHEET = {'main': ['m76s'], 'names': ['31', '32', '33'], 'train': 2.4, 'aa': [
    ('aa11', '1.1"/75 quad', 28, .4, 2700, 'quad', (-.26, 1.57), ['Her quadruple 1.1-inch, on her after house over No.33.']),
    ('oer1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Nine single Oerlikons: one before her bridge, a pair out from its sides, six in tubs along her waist.'])]}
FIT = dict(seed=5, dense=1.3, bridges=('Bridge', 'Open_Bridge'), no=())
VIEWS = {'bow': ((28, 14, 66), (0, 5, 26), 34), 'quarter': ((-26, 16, -68), (0, 4, -24), 34), 'port': ((84, 12, 0), (0, 5, 0), 56), 'stbd': ((-84, 12, 0), (0, 5, 0), 56), 'top': ((0, 100, 0), (0, 0, .01), 50),
         'bridge': ((13, 14, 34), (0, 8.6, 17), 40), 'bridgea': ((-12, 15, 0), (0, 9, 14), 42), 'fcsl': ((9, 10, 46), (0, 4.6, 31), 42), 'waist': ((15, 11, 6), (0, 6, -3), 46), 'waists': ((-15, 10, -16), (0, 6, -3), 46), 'aft': ((13, 11, -14), (0, 5, -22), 46), 'stern': ((8, 8, -52), (0, 3.4, -38), 40),
         'nav': ((0, 15.5, 29), (0, 10.4, 17), 34), 'mast': ((20, 20, 26), (0, 18, 10.6), 44), 'under': ((20, -7, -50), (0, -1, -34), 36), 'blimp': ((-52, 44, -34), (0, 4, 2), 44)}


def build():
    out = []; H = P('Hull'); r = L.shell(H, STATIONS, STERN, rows=22); H.crease = 40; out.append(H); r[-1](r[0], lambda z: 'deck') if callable(r[-1]) else None
    underwater(out); sides(out); forecastle(out); foredeck(out); bridge(out); open_bridge(out); foremast(out); waist(out); funnel(out); boat(out); lookout_tub(out); after_house(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS)


def underwater(out):
    k = P('Keel'); k.crease = 40; out.append(k); bilge_keel(k, L, -14, 14, y=lambda z: -2.15, d=.42); rudder(k, [(-2.66, -39.5), (-1.7, -39.45), (-.8, -39.4)], [(-2.62, -41.1), (-1.7, -41.25), (-.8, -41.25)], .24); k.lathe([(.2, -1.0), (.2, -.4)], 0, 0, -39.95, 'y', 16, 'hull')
    k.loft([[(a, h, z) for a, h in ((w*.7, y0), (w, y0+.06), (w, y1))]+[(-a, h, z) for a, h in ((w, y1), (w, y0+.06), (w*.7, y0))] for z, y0, y1, w in ((-20, -2.68, -2.5, .24), (-27, -2.66, -2.0, .22), (-33, -2.5, -1.4, .18), (-37.6, -1.9, -.9, .1))], 'hull')
    for sg in (1, -1):
        a, b = Vector((sg*2.0, -1.5, -24.0)), Vector((sg*2.38, -1.63, -36.2)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); k.tube([tuple(a), tuple(b)], .11, 14, 'hull'); k.tube([tuple(c(-24)+Vector((0, .3, 0))), tuple(c(-25.4)), tuple(c(-26.6)), tuple(c(-27.2))], .22, 16, 'hull')
        for z in (-35.7, -30.6):
            q = c(z); k.tube([tuple(q-u*.45), tuple(q-u*.36), tuple(q+u*.36), tuple(q+u*.45)], .21, 16, 'hull')
            for X in (1.35, 2.95): e = Vector((sg*X, 0, z+.1)); e.y = next((v for v in [q.y+.02*j for j in range(200)] if L.half(e.z, v) > X), q.y+1.4)+.12; foil(k, q, e, .5, .08)
    k.lathe([(.02, 0), (.34, .1), (.42, .4), (.42, .95), (.3, 1.2)], 0, -4.0, 22.0, 'y', 20, 'hull')                                            # her sound gear's dome


def sides(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); F.tube([(0, v, z+.02) for v, z in ((-1.4, 41.8), (0, 42.1), (1.5, 42.55), (3, 43.1), (4.4, 43.65), (5.5, 44.1))], .05, 8, 'hull'); sh = lambda z: MD(L.edge(z), z)
    for sg in (1, -1):
        for a, b, n in ((-43.9, 43.8, 60),): F.tube([(sg*(L.edge(z)+.008), sh(z)+.008, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .035, 6, 'grey')
        for z, u in ((36, 1.5), (33.4, 1.5), (31.4, 1.5), (29, 1.5), (27, 1.45), (24.6, 1.45), (22, 1.4), (19.6, 1.3), (17, 1.2), (14.6, 1.1), (-17.4, 1.05), (-20, 1.05), (-25.6, 1.0), (-28.6, 1.0), (-31, 1.0)): side_port(F, L, sg, z, sh(z)-u)
        for z in (38.5, 21, -8, -27):
            v = .5
            while v < sh(z)-.25: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.19), (sg*(x+.1), v, z-.19), (sg*(x+.1), v, z+.19), (sg*(x-.02), v, z+.19)], .015, 4, 'rail'); v += .34
        for k in range(9): z = 26-6.6*k; h = sh(z); F.tube([(sg*(L.half(z, h-.35)-.04), h-.35, z), (sg*(L.half(z, h-.4)+.07), h-.4, z), (sg*(L.half(z, h-1.1)+.06), h-1.1, z)], .04, 6, 'grey')
        F.tube([(sg*(L.half(z, sh(z)-.7)+.03), sh(z)-.7, z) for z in [lerp(-34, 34, i/40) for i in range(41)]], .035, 5, 'grey')                                         # her degaussing cable
        q = [(sg*(L.half(z, 1.7)+.12), 1.7, z) for z in [lerp(-13, -3, i/6) for i in range(7)]]; F.tube(q, .1, 9, 'wood')
        # the bulwark at the break abreast of her bridge's after end, stepping down to the rail
        z0, z1, z2 = 11.0, 10.2, -1.8; o = [(z0, MD(5.2, z0)), (z0, 5.45), (z1, 5.45), (8.2, 3.8), (z2+.5, 3.45), (z2, 3.3), (z2, MD(5.2, z2))]; X = lambda z: L.edge(z)-.05
        F.add([(sg*X(z), v, z) for z, v in o], [tuple(range(7))[::-1] if sg > 0 else tuple(range(7))], 'grey'); F.add([(sg*(X(z)-.03), v, z) for z, v in o], [tuple(range(7)) if sg > 0 else tuple(range(7))[::-1]], 'grey'); F.tube([(sg*X(z), v, z) for z, v in o[1:6]], .03, 5, 'grey'); [F.front([(sg*(X(z)-.03), MD(5, z)), (sg*(X(z)-.5), MD(5, z)), (sg*(X(z)-.03), v)], .035, z, mat='grey') for z, v in ((7.0, 3.6), (4.6, 3.5), (2.2, 3.4), (0, 3.35))]
    anchor(F, L, 40.4, 3.7, .62)


def edge(z, o=.09): return L.edge(z)-o
def gun_tub(p, z, y, R, h, gap=None, x=0, n=12, lk=True, every=1.1):
    """A 3-inch's or a quad's round screen on its deck, its ready rounds in racks round the inside."""
    a, d = gap or (pi, .0); shield(p, ring_of(x, z, R, a+d/2, a+2*pi-d/2, 40), y-.1, y+h, closed=d == 0, every=every)
    for i in range(n if lk else 0):
        t = a+d/2+.35+(2*pi-d-.7)*i/(n-1); c, s = math.cos(t), math.sin(t); p.push(T(x+(R-.2)*c, y, z+(R-.2)*s) @ RY(-t-pi/2)); p.box(.5, .74, .26, 0, .4, 0, .03, 'grey'); [p.cyl(.05, .1, -.15+.1*j, .8, 0, 'y', 8, .008, 'brass') for j in range(4)]; p.pop()


# ---- her forecastle: No.31 in its screen, the Hedgehog behind it ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); y = MD(0, G1)+.12; o = [(-2.0, 30.75), (-2.15, 32.4), (-1.75, 34.2), (-.75, 35.4), (.75, 35.4), (1.75, 34.2), (2.15, 32.4), (2.0, 30.75)][::-1]; F.prism(o, MD(1.8, 31.0)-.1, y, 'grey', top=False); F.prism(o, y-.002, y, 'deck', bottom=False); shield(F, o, y-.3, y+1.0, every=1.0)
    for sg in (1, -1): [F.locker(sg*1.62, y, z, .9, .8, .36, sg*pi/2, 'grey') for z in (31.6, 32.8)]; F.box(.5, .7, .3, sg*.9, y+.36, 34.9, .03, 'grey')
    # her ground tackle
    for sg in (1, -1):
        h, w = (sg*.55, 40.0), (sg*.62, 37.1); n = 10; F.cable([(lerp(h[0], w[0], i/n), MD(.5, lerp(h[1], w[1], i/n))+.07, lerp(h[1], w[1], i/n)) for i in range(n+1)], .05); F.lathe([(.3, 0), (.3, .04), (.2, .06), (.18, -.06), (0, -.06)], h[0], MD(.5, h[1])+.02, h[1], 'y', 18, 'grey')
        F.lathe([(.46, -.02), (.46, .05), (.36, .1), (.24, .24), (.22, .42), (.3, .56), (.4, .62), (.4, .7), (.3, .76), (0, .78)], w[0], MD(.6, w[1]), w[1], 'y', 24, 'grey')
        bitt(F, sg*1.25, MD(1.2, 38.7), 38.7, .2*sg, .11, .42, .5); bitt(F, sg*2.6, MD(2.6, 31.6), 31.6, .15*sg, .11, .42, .5); [chock(F, sg*(L.edge(z)-.16), MD(2, z), z, sg*.3, .7, .28) for z in (41.6, 36.6, 30.2)]
        lines_on(F, [(sg*edge(z), z) for z in (43.3, 41.4, 39.2, 37, 34.8, 32.4, 30, 27.6)], lambda x, z: MD(x, z)-.01, every=1.45)
        mushroom(F, sg*1.05, MD(1, 36.2), 36.2, .2, .6)
    F.tube([(0, MD(0, 43.6), 43.55), (0, MD(0, 43.6)+3.1, 44.0)], .03, 7, 'grey'); F.tube([(0, MD(0, 42.6), 42.6), (0, MD(0, 43.6)+1.5, 43.75)], .03, 6, 'grey'); hatch(F, 0, MD(0, 38.4), 38.5, .7, .8); hatch(F, -.0, MD(0, 41.5), 41.6, .5, .5); ready_box(F, 0, MD(0, 36.0), 35.9, 1.0, .5, .4)
    # the breakwater before the Hedgehog, its ready bombs in racks on either side
    for sg in (1, -1):
        F.push(T(sg*1.9, MD(1.9, HH), HH-.1)); F.box(.7, .9, 1.7, 0, .47, 0, .03, 'grey'); [F.lathe([(.08, 0), (.08, .1), (0, .13)], -.22+.22*i, .92, -.62+.25*j, 'y', 8, 'dark') for i in range(3) for j in range(6)]; [F.beam((-.36, v, z), (.36, v, z), .03, .04, 'grey') for v in (.3, .7) for z in (-.86, .86)]; F.pop()


# ---- the 01 level: No.32 on the round fore end of it ------------------------------------------------------------------------------------------------------------
H1 = [(2.7, 7.6), (3.1, 8.6), (3.1, 21.7), (2.45, 24.9), (1.2, 27.0)]
P1 = [(5.0, 11.0), (5.0, 18.9), (3.9, 20.6), (3.5, 22.4)]
def foredeck(out):
    A = P('Fore_House'); out.append(A); y0 = lambda z: MD(3, z); A.prism(M(H1), 2.55, D1-.12, 'grey', top=False, bottom=False)
    A.prism(M(H1), D1-.14, D1-.012, 'grey', bottom=False); A.prism(M(H1), D1-.013, D1-.008, 'deck', bottom=False)
    for o, s in ((H1[1:3], 21), (H1[2:4], 22), (H1[3:], 23)):
        v = min(MD(3, o[0][1]), MD(3, o[1][1])); W = Wall(A, o, v, D1-.14); s == 21 and W.door(W.z(10.2), W.z(17.2)); s == 21 and W.fill(500, ('hose', 'jbox', 'stow', 'pipes', 'buoy', 'lamp'), .4, .6); W.ports(1.75, 1.7); W.plates(1.3)
    B = P('Fore_House_Deck'); out.append(B); R = 2.32; ring = [(R*math.cos(t), G2+R*math.sin(t)*1.0) for t in [lerp(-.35, pi/2, i/14) for i in range(15)]]; half = [(2.75, 7.4), (3.2, 7.6), (3.2, 11.0)]+P1+[(R*math.cos(.35)+.1, 23.6)]+ring[1:]
    half = [q for i, q in enumerate(half) if not i or math.dist(q, half[i-1]) > 1e-3]; deck_plate(B, M(half), D1, .12)
    a = -.42; gun_tub(B, G2, D1, R-.02, 1.15, (-pi/2, 1.35), n=11)
    for sg in (1, -1):
        lines_on(B, [(sg*x, z) for x, z in ((3.15, 8.0), (3.15, 11.05), (4.95, 11.05), (4.95, 18.85))], D1, every=1.35); lines_on(B, [(sg*x, z) for x, z in ((4.95, 18.85), (3.86, 20.6), (3.46, 22.4), (2.4, 23.5))], D1, every=1.1)
        for z in (11.4, 14.0, 16.6, 18.7): x = min(4.9, L.edge(z)-.14); B.tube([(sg*x, MD(x, z), z), (sg*4.86, D1-.1, z)], .055, 8, 'grey'); B.front([(sg*3.08, D1-.12), (sg*4.9, D1-.12), (sg*4.9, D1-.24), (sg*3.08, D1-.62)], .05, z, mat='grey')
        for z0, z1 in ((11.4, 14.0), (16.6, 18.7)): B.rod((sg*(L.edge(z0)-.14), MD(5, z0)+.1, z0), (sg*4.86, D1-.2, z1), .025, 5, 'grey'); B.rod((sg*(L.edge(z1)-.14), MD(5, z1)+.1, z1), (sg*4.86, D1-.2, z0), .025, 5, 'grey')
        [knee(B, (sg*(2.45 if z > 24 else 2.8), z), (sg*(2.2 if z > 24 else 3.3), z), D1-.12, .5, .04, True) for z in (22.6,)]; stair(B, (sg*4.2, MD(4.2, 9.2), 9.0), (sg*4.2, D1, 11.0), .56); netbasket(B, sg*5.25, D1-.75, 13.6, 2.6, .55, .7, 0) if sg > 0 else None
    # the big float in its slide on her starboard side, as the photograph has it; another to port
    for sg in (1, -1): B.push(T(sg*5.2, 4.75, 16.0) @ RZ(-sg*(pi/2-.35))); us.raft_flat(B, 0, 0, 0, 1.5, 2.6, .2); B.pop(); [B.beam((sg*4.8, 5.4, 16+e), (sg*5.3, 4.0, 16+e), .06, .08, 'grey') for e in (-.8, .8)]
    ready_box(B, 1.9, D1, 22.1, .9, .7, .4); ready_box(B, -1.9, D1, 22.1, .9, .7, .4)


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------------------------------------
H2 = [(3.05, 11.0), (3.05, 19.2), (1.9, 20.7)]                                    # the house on the 01 level
H3 = [(2.75, 11.9), (2.75, 17.9)]; H3N = nose(2.75, 17.9, 20.1, 9)                         # her pilothouse
def bridge(out):
    """The two storeys of it: the house on her 01 level, her pilothouse over it rounded at its fore end with its line of ports, a platform round them with the Oerlikon before the bridge and one out to either side."""
    B = P('Bridge'); out.append(B); B.prism(M(H2), D1-.02, D2-.12, 'grey', top=False, bottom=False)
    for o, s in ((H2[:2], 31), (H2[1:], 32)): W = Wall(B, o, D1, D2-.14); s == 31 and W.door(W.z(12.2), W.z(17.8)); s == 31 and W.fill(610, ('jbox', 'stow', 'hose', 'pipes', 'buoy'), .4, .6); W.ports(1.6, 1.5); W.plates(1.3)
    B.port(0, D1+1.6, 20.7, 'z+', .17); [B.port(x, D1+1.6, 20.7, 'z+', .17) for x in (-1.1, 1.1)]; B.push(T(0, D1+.1, 11.0) @ RY(pi)); B.door(-1.0, 0, 0, 'z+', .7, 1.6); [B.port(x, 1.5, 0, 'z+', .16) for x in (.4, 1.6)]; B.pop()
    # her 02 level: the platform, the tub round its fore end, the wings
    half = [(3.1, 10.9), (3.45, 11.2), (3.45, 19.6), (1.1, 23.2)]; deck_plate(B, M(half), D2, .12); s = [(3.45, 17.6), (3.45, 19.6), (1.1, 23.2)]; full = s+[(-x, z) for x, z in reversed(s)]; screen(B, full, D2-.12, D2+1.15, every=.8); [B.locker(sg*2.3, D2, 20.7, .8, .7, .32, sg*1.0, 'grey') for sg in (1, -1)]
    [knee(B, (sg*a, z), (sg*b, z), D2-.12, .45, .04, True) for sg in (1, -1) for z, a, b in ((12.6, 3.05, 3.42), (15, 3.05, 3.42), (18.4, 3.05, 3.42))]; [knee(B, (x*.6, 20.7), (x, 22.9), D2-.12, .9, .05, True) for x in (-.9, 0, .9)]
    for sg in (1, -1):
        X, v, Z_ = 4.2, D2-.55, 16.4; tub(B, sg*X, v, Z_, 1.12, 1.12, n=26, floor=.1, cone=.55); oerlikon_seat(B, sg*X, v, Z_); B.lathe([(.2, D1), (.2, v-.5)], sg*X, 0, Z_, 'y', 14, 'grey'); lines_on(B, [(sg*3.4, 11.25), (sg*3.4, 15.2)], D2, every=1.2); stair(B, (sg*2.0+sg*1.75, D1, 13.6), (sg*3.75, D2, 11.8), .5) if False else stair(B, (sg*4.0, D1, 11.4), (sg*4.0, D2, 13.6), .52)
        deck_plate(B, side([(3.4, 12.9), (4.3, 12.9), (4.3, 14.6), (3.4, 14.6)], sg), D2, .07); signal12(B, sg*3.05, D2, 15.9, sg*pi/2, 1.3)
    # her pilothouse
    B.prism(M(H3+H3N), D2-.02, D3-.12, 'grey', top=False, bottom=False); W = Wall(B, H3, D2, D3-.14); W.door(W.z(13.0), W.z(16.6)); W.ports(1.45, 1.2); W.fill(612, ('jbox', 'buoy', 'stow'), .4, .6); W.plates(1.2); W = Wall(B, H3N[:-1], D2, D3-.14); W.ports(1.45, .82); W.plates(1.1); B.port(0, D2+1.45, 20.1, 'z+', .17)
    B.push(T(0, D2+.1, 11.9) @ RY(pi)); B.door(.9, 0, 0, 'z+', .66, 1.55); B.port(-.8, 1.45, 0, 'z+', .16); B.pop(); B.tube([(1.9, D1+.1, 10.9), (1.9, D3-.1, 11.75)], .07, 8, 'grey')


BR = [(2.75, 11.9), (2.75, 17.2), (3.35, 17.4), (3.35, 19.2), (2.5, 19.5)]
LAMPS = [(3.02, D3+.25, 14.3), (-3.02, D3+.25, 14.3)]
def open_bridge(out):
    """Her open bridge on the pilothouse's roof: high plating round its fore end with a wind deflector, the wings' boxes, the sound hut, the chart table, the lookouts' chairs, a lamp to either side aft, the director's tub behind."""
    B = P('Open_Bridge'); out.append(B); N = nose(2.75, 18.4, 20.2, 9)[2:]; o = BR[1:]+N; deck_plate(B, M([(2.75, 11.8)]+o), D3, .12); s = [(3.35, 17.4), (3.35, 19.2), (2.5, 19.5)]+N; full = s+[(-x, z) for x, z in reversed(s[:-1])]; screen(B, full, D3-.12, D3+1.45, every=.7, deflect=True); g = [(x*1.0, z) for x, z in full]; ln = Line(g)
    for i in range(1, 12): t = ln.L*(i+.5)/13; x, z = ln.at(t); B.push(T(x, D3+1.45, z) @ RY(ln.yaw(t))); B.cube(.62, .34, .02, 0, .2, 0, 'glass'); [B.beam((q*.33, 0, 0), (q*.33, .4, 0), .03, .03, 'grey') for q in (-1, 1)]; B.beam((-.34, .4, 0), (.34, .4, 0), .03, .03, 'grey'); B.pop()
    for sg in (1, -1):
        screen(B, side([(2.72, 12.0), (2.72, 17.2)], sg), D3-.12, D3+1.1, every=.85); [knee(B, (sg*2.75, z), (sg*3.3, z), D3-.12, .5, .04, True) for z in (17.7, 18.9)]
        lookout(B, sg*2.9, D3, 18.3, sg*pi/2); lookout(B, sg*1.6, D3, 19.2, sg*.5); x, v, z = LAMPS[0]; v -= .25; o_ = [(2.6, z-1.0), (3.6, z-.8), (3.6, z+.8), (2.6, z+1.0)]; deck_plate(B, side(o_, sg), D3+.22, .1); [knee(B, (sg*2.75, z+e), (sg*3.55, z+e), D3+.12, .8, .05, True) for e in (-.6, .6)]; flagbag(B, sg*2.2, D3, 12.9, 1.2)
    lines_on(B, [(-2.7, 11.95), (2.7, 11.95)], D3, every=1.1); pelorus(B, 0, D3, 19.4)
    # the sound hut, its roof sloped, slits in its front
    h = [(.95, 15.9), (.95, 17.9), (-.95, 17.9), (-.95, 15.9)]; B.prism(h[::-1], D3, D3+1.75, 'grey', bottom=False); B.side([(15.85, D3+1.75), (17.95, D3+1.75), (17.95, D3+1.85), (15.85, D3+2.05)], 2.0, 0, mat='grey'); [B.cube(.42, .2, .02, x, D3+1.35, 17.915, 'glass') for x in (-.55, 0, .55)]; [B.cube(.5, .04, .05, x, D3+1.48, 17.92, 'grey') for x in (-.55, 0, .55)]; B.door(0, D3+.06, 15.9, 'z-', .62, 1.5); B.box(.9, .5, .5, 0, D3+.75, 18.3, .04, 'grey'); uv.voice(B, .7, D3, 18.5); uv.voice(B, -.7, D3, 18.5); [B.tube([(q*.95, D3+.2, 16.3), (q*1.0, D3+1.6, 16.3)], .03, 6, 'grey') for q in (-1, 1)]
    # her range-finder on its stand, in its tub
    B.lathe([(.85, 0), (.85, .6), (1.0, .8), (1.0, .95), (0, .95)], 0, D3, 13.6, 'y', 30, 'grey'); shield(B, ring_of(0, 13.6, 1.02, n=26), D3+.8, D3+1.85, closed=True, every=1.1); B.lathe([(.16, 0), (.12, .1), (.1, .95), (0, .96)], 0, D3+.95, 13.6, 'y', 14, 'grey'); B.lathe([(.12, -1.1), (.12, -.95), (.085, -.9), (.085, .9), (.12, .95), (.12, 1.1), (0, 1.1)], 0, D3+2.05, 13.6, 'x', 16, 'grey'); B.box(.34, .26, .34, 0, D3+2.05, 13.6, .04, 'grey'); B.rungs(0, D3+.1, D3+1.8, 12.6, 'z-', .36, .32, .1)


ZM, YM = 10.5, 27.2
def foremast(out):
    m = P('Foremast'); out.append(m); rake = lambda v: ZM-.045*(v-5.5); y0 = MD(0, ZM)
    m.lathe([(r, v) for v, r in ((y0, .27), (12, .25), (20, .19), (24.2, .14), (YM, .07))], 0, 0, ZM, 'y', 18, 'grey') if False else pole(m, (0, D1-.1, rake(D1)), (0, YM, rake(YM)), table([(D1, .26), (14, .23), (21, .17), (YM, .07)]), 16); m.lathe([(.42, 0), (.42, .05), (.28, .28)], 0, D1, rake(D1), 'y', 18, 'grey'); m.rungs(0, D1+.5, 24.0, ZM-.75, 'z-', .34, .34, .1) if False else [m.tube([(-.17, v, rake(v)-.2), (-.17, v, rake(v)-.36), (.17, v, rake(v)-.36), (.17, v, rake(v)-.2)], .013, 4, 'rail') for v in [D1+.6+.36*k for k in range(48)]]
    # the platform her surface search stands on, before it; her air search on its bracket near the head
    v = 17.2; z = rake(v); deck_plate(m, [(-.7, z+.1), (.7, z+.1), (.7, z+1.5), (-.7, z+1.5)][::-1], v, .06, 'dark'); rails(m, [(-.66, z+.2), (-.66, z+1.46), (.66, z+1.46), (.66, z+.2)][::-1], v, closed=False, every=.7); [m.rod((q*.6, v-.05, z+1.35), (0, v-1.3, z+.15), .035, 6, 'grey') for q in (-1, 1)]
    m.lathe([(.2, 0), (.2, .3), (.34, .36), (.42, .6), (.44, .95), (.36, 1.25), (.2, 1.42), (0, 1.48)], 0, v, z+.85, 'y', 24, 'grey')                                              # the SL's dome
    v = 23.4; z = rake(v); deck_plate(m, ring_of(0, z, .62, n=18), v, .06, 'dark'); rails(m, ring_of(0, z, .58, n=12), v, every=.7); sa(m, 0, v+.9, z+.62)
    for v, h in ((20.3, 3.0), (14.6, 2.5)):
        z = rake(v)-.25; m.tube([(-h, v+.05, z), (0, v, z), (h, v+.05, z)], .055, 8, 'grey'); [m.rod((q*h*.55, v+.03, z), (0, v+.9, rake(v+.9)), .02, 5, 'grey') for q in (-1, 1)]
        for q in (-1, 1): m.lathe([(.05, 0), (.05, .04), (.04, .05), (.04, .17), (.05, .18), (0, .24)], q*h*.97, v+.09, z, 'y', 10, 'glass'); [m.rod((q*h*t, v, z), (q*(2.0+.12*i), D3+1.2, 12.6), .006, 3, 'rail') for i, t in enumerate((.45, .6, .75, .9))]
    m.beam((-.62, 25.6, rake(25.6)), (.62, 25.6, rake(25.6)), .05, .06, 'grey'); [m.box(.1, .42, .1, q*.6, 25.85, rake(25.6), .02, 'grey') for q in (-1, 1)]
    for q in (-1, 1): stay(m, (q*.1, 21.6, rake(21.6)), (q*4.9, MD(5, 8.6)+.1, 7.6)); stay(m, (q*.1, 21.6, rake(21.6)), (q*4.8, D1+.1, 13.6))


def sa(p, x, y, z, w=2.6, h=1.5):
    """Her SA air search: three rows of dipoles before a bedspring of wire on an open frame."""
    p.lathe([(.16, -.9), (.16, -.3), (.1, -.24), (.1, .1), (0, .1)], x, y, z, 'y', 14, 'grey')
    with p.at(T(x, y+h/2, z)):
        for q in (-1, -.5, 0, .5, 1): p.beam((q*w/2, -h/2, 0), (q*w/2, h/2, 0), .03, .03, 'grey'); p.beam((-w/2, q*h/2, 0), (w/2, q*h/2, 0), .03, .03, 'grey')
        [p.rod((-w/2, h*(i/10-.5), .0), (w/2, h*(i/10-.5), .0), .008, 3, 'rail') for i in range(1, 10)]; [p.rod((w*(i/16-.5), -h/2, .0), (w*(i/16-.5), h/2, .0), .008, 3, 'rail') for i in range(1, 16)]
        for a in (-1, 0, 1):
            for i in range(5): X = -w/2+w*(i+.5)/5; p.rod((X, a*h/3, 0), (X, a*h/3, .3), .012, 4, 'grey'); p.rod((X-.2, a*h/3, .3), (X+.2, a*h/3, .3), .016, 5, 'grey')


# ---- her waist: the houses, the four tubs, the trunks to her engine rooms -----------------------------------------------------------------------------------------------
T1, T2 = 5.83, 5.02
def waist(out):
    A = P('Waist_House'); out.append(A); y0 = 2.5; h = [(2.62, -6.0), (2.62, 1.9), (1.6, 2.1), (1.6, 7.5)]; A.prism(M(h), y0, 4.8, 'grey', top=False, bottom=False); deck_plate(A, M([(2.7, -6.1), (2.7, 2.0), (1.7, 2.2), (1.7, 7.4)]), 4.9, .1)
    for o, s in ((h[:2], 41), (h[2:], 42)): W = Wall(A, o, MD(2, o[0][1]), 4.78); W.door(W.z(-4.6), W.z(.6)) if s == 41 else W.door(W.z(6.2)); W.fill(s*3, ('hose', 'jbox', 'buoy', 'stow'), .4, .6) if s == 41 else None; W.ports(1.55, 1.6); W.plates(1.3)
    B = P('Waist_Tubs'); out.append(B); R = 1.42
    for sg in (1, -1):
        for v, z in ((T1, -.55), (T2, -4.75)):
            x = sg*3.05; tub(B, x, v, z, R, 1.08, a0=(pi if sg > 0 else 0)+.55, a1=(pi if sg > 0 else 0)+2*pi-.55, n=30, floor=.1); oerlikon_seat(B, x, v, z); [B.tube([(x+sg*a, MD(4, z), z+e), (x+sg*a, v-.1, z+e)], .06, 8, 'grey') for a in (-.1, 1.05) for e in (-.85, .85)] if sg*x > 0 else None
            B.rod((x+sg*1.05, MD(4, z)+.1, z-.85), (x+sg*1.05, v-.15, z+.85), .022, 5, 'grey'); B.rod((x+sg*1.05, MD(4, z)+.1, z+.85), (x+sg*1.05, v-.15, z-.85), .022, 5, 'grey'); [B.locker(x+sg*q, v, z+e, .5, .7, .26, sg*pi/2, 'grey') for q, e in ((1.12, 0),)]
        deck_plate(B, side([(1.2, -1.6), (2.6, -1.6), (2.6, .4), (1.2, .4)], sg), T1-.004, .08); [B.tube([(sg*1.25, 4.9, z), (sg*1.25, T1-.05, z)], .05, 8, 'grey') for z in (-1.5, .3)]; stair(B, (sg*1.55, 4.9, -3.4), (sg*1.55, T1, -1.62), .5); lines_on(B, [(sg*1.22, .38), (sg*1.22, -1.0)], T1, every=.9)
        lines_on(B, [(sg*2.66, 2.0), (sg*2.66, 1.0)], 4.9, every=1.0); lines_on(B, [(sg*2.66, -6.05), (sg*2.66, -6.02)], 4.9, every=1.0) if False else None; B.rungs(sg*2.62, MD(2.6, -2.6)+.3, 4.9, -2.65, 'x+' if sg > 0 else 'x-', .4, .33, .1)
        # the intake trunks up either side abaft her bridge, their heads turned aft
        x = sg*2.45; w = .46; Rr = [[(x+a*w, v+(b*.0), z+b*.46) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for v, z in ((MD(2.4, 9.3), 9.4), (6.6, 9.4))]+[[(x-w, 7.55, 8.55), (x+w, 7.55, 8.55), (x+w, 8.35, 9.7), (x-w, 8.35, 9.7)]]; B.loft(Rr, 'grey'); louv = [(x-w*.86, 7.62, 8.62), (x+w*.86, 7.62, 8.62), (x+w*.86, 8.3, 9.6), (x-w*.86, 8.3, 9.6)]; B.add([(a, b+.02, c-.02) for a, b, c in louv], [(0, 1, 2, 3)[::-1]], 'dark'); [B.beam((x-w*.86, lerp(7.62, 8.3, t)+.03, lerp(8.62, 9.6, t)-.03), (x+w*.86, lerp(7.62, 8.3, t)+.03, lerp(8.62, 9.6, t)-.03), .03, .07, 'grey') for t in (.12, .31, .5, .69, .88)]; [B.tube([(x+a*w*1.02, 5.2, 9.4+b*.47) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .03, 5, 'grey', closed=True)]
        mushroom(B, sg*3.6, MD(3.6, 9.9), 8.0, .26, .8); lines_on(B, [(sg*edge(z), z) for z in (-2.0, -4.6, -7.4, -10.4, -13.6, -17)], lambda x, z: MD(x, z)-.01, every=1.45); [ready_box(B, sg*4.6, MD(4.6, z), z, .9, .7, .4, sg*pi/2) for z in (-7.2, -9.4)]
    [mushroom(B, x, 4.9, z, .24, .7) for x, z in ((.7, -5.2), (-.7, -5.2), (0, 6.6))]; hatch(B, 0, MD(0, -8), -8.0, .9, 1.1); hosereel(B, .9, 4.9, -3.0, 0, .3, .5); B.box(1.5, .5, .9, 0, 5.15, -4.0, .05, 'grey')
    B.tube([(1.9, MD(1.9, -8.2), -7.0), (1.9, MD(2, -8)+1.0, -7.0), (1.9, MD(2, -8)+1.0, -9.2), (1.9, MD(2, -8), -9.2)], .06, 7, 'grey')


# ---- her funnel ----------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    """One short fat casing, its cap cut off on a long rake up to its fore side, the diesels' silencers' pipes inside; its whistle and siren on a bracket before it."""
    p = P('Stack'); out.append(p); zc, hw, hl, n = 2.55, 1.2, 1.62, 40; pts = [(hw*math.cos(a), zc+hl*math.sin(a)) for a in [2*pi*i/n for i in range(n)]]; top = lambda z: 9.35+(z-zc+hl)/(2*hl)*1.75; casing(p, pts, 4.88, 8.6, .9, (6.1, 7.4))
    p.loft([[(x, 8.58, z) for x, z in pts], [(x*1.03, 8.7, zc+(z-zc)*1.03) for x, z in pts], [(x*1.0, top(z)-.08, z) for x, z in pts], [(x*1.02, top(z), zc+(z-zc)*1.02) for x, z in pts], [(x*.95, top(z), zc+(z-zc)*.95) for x, z in pts], [(x*.95, top(z)-.7, zc+(z-zc)*.95) for x, z in pts]], 'grey', caps=False); p.add([(x*.96, top(z)-.62, zc+(z-zc)*.96) for x, z in pts], [tuple(range(n))[::-1]], 'black'); p.tube([(x*1.01, top(z), zc+(z-zc)*1.01) for x, z in pts], .045, 6, 'grey', closed=True)
    for x, z in ((.42, zc+.7), (-.42, zc+.7), (.42, zc-.5), (-.42, zc-.5)): p.lathe([(.34, -.75), (.34, -.1), (.3, -.1), (.3, -.75)], x, top(z), z, 'y', 20, 'dark')
    for v in (5.0, 6.1, 7.4): p.tube([(x*1.012, v, zc+(z-zc)*1.012) for x, z in pts], .03, 5, 'grey', closed=True)
    v = 8.0; z = zc+hl; o = [(-.7, z-.25), (.7, z-.25), (.6, z+.75), (-.6, z+.75)][::-1]; deck_plate(p, o, v, .06, 'dark'); rails(p, [(.66, z-.05), (.57, z+.72), (-.57, z+.72), (-.66, z-.05)], v, closed=False, every=.7); [p.rod((q*.5, v-.05, z+.6), (q*.3, v-.85, z-.02), .03, 6, 'grey') for q in (-1, 1)]; steam(p, [(.42, 5.0, z+.12), (.42, v+.1, z+.12), (.42, v+.6, z+.3)], .05, .1, 1.6, sec=8); p.lathe([(.05, 0), (.1, .1), (.1, .4), (.14, .46), (.14, .7), (0, .78)], .42, v+.55, z+.32, 'y', 12, 'brass'); p.lathe([(.05, 0), (.09, .1), (.09, .3), (.2, .55), (0, .56)], -.4, v+.1, z+.36, 'y', 12, 'brass'); p.rungs(-.0, 5.1, v, z+.02, 'z+', .36, .33, .1)
    for q, a in ((1, .9), (-1, .9), (1, 2.3), (-1, 2.3)): x, z_ = q*hw*math.sin(a), zc+hl*math.cos(a); p.tube([(x*1.07, 4.95, z_), (x*1.07, 8.4, z_), (x*1.0, 8.55, z_)], .045, 7, 'grey')


# ---- her whaleboat to starboard, rafts to port ----------------------------------------------------------------------------------------------------------------------------------------
def boat(out):
    A = P('Boat'); out.append(A); z = 5.0; A.whaleboat(-4.15, 4.55, z, yaw=0, cover=True, gripes=(-1.8, 1.8))
    for e in (-2.5, 2.5): y = MD(4.7, z+e); A.tube([(-4.75, y, z+e), (-4.78, 6.7, z+e), (-4.7, 7.05, z+e), (-4.4, 7.2, z+e), (-4.1, 7.1, z+e)], .075, 9, 'grey'); A.lathe([(.2, 0), (.2, .05), (.1, .2)], -4.75, y, z+e, 'y', 14, 'grey'); A.rod((-4.12, 7.05, z+e*.98), (-4.15, 5.3, z+e*.9), .018, 4, 'rail'); A.box(.12, .22, .1, -4.12, 6.75, z+e, .02, 'dark'); A.tube([(-4.72, y+.9, z+e), (-4.72, y+.9, z+e+.16)], .07, 8, 'grey')
    [A.side([(z+e-.05, MD(4, z)), (z+e+.05, MD(4, z)), (z+e+.05, 4.85), (z+e-.05, 4.85)], 1.3, -4.15, mat='wood') for e in (-1.7, 1.7)]
    for zz in (6.2, 3.6): A.push(T(4.35, 4.1, zz) @ RZ(-.95)); us.raft_flat(A, 0, 0, 0, 1.4, 2.3, .19); A.pop(); [A.beam((4.95, MD(4.9, zz)+.1, zz+e), (3.95, 4.75, zz+e), .06, .07, 'grey') for e in (-.7, .7)]; [A.beam((3.95, MD(3.9, zz), zz+e), (3.95, 4.75, zz+e), .06, .06, 'grey') for e in (-.7, .7)]


# ---- the two tubs and the director's between them ----------------------------------------------------------------------------------------------------------------------------------------
def lookout_tub(out):
    A = P('After_Tubs'); out.append(A); y0 = MD(1, -11); v = 4.62; h = M([(2.25, -12.3), (2.25, -10.0)]); A.prism(h, y0-.1, v-.14, 'grey', top=False, bottom=False); deck_plate(A, M([(2.35, -12.4), (2.35, -9.9)]), v-.02, .12)
    for sg in (1, -1):
        A.front([(sg*2.24, y0+.9), (sg*2.24, v-.14), (sg*4.2, v-.14), (sg*4.2, v-.3), (sg*2.9, y0+.4), (sg*2.24, y0+.4)], 2.2, -11.15, mat='grey'); tub(A, sg*3.1, v, -11.15, 1.5, 1.08, a0=(pi if sg > 0 else 0)+.6, a1=(pi if sg > 0 else 0)+2*pi-.6, n=30, floor=.1); oerlikon_seat(A, sg*3.1, v, -11.15); W = Wall(A, [(2.25, -12.3), (2.25, -10.0)], MD(2, -11), v-.16) if sg > 0 else None; A.rungs(sg*2.25, y0+.3, v, -12.0, 'x+' if sg > 0 else 'x-', .36, .33, .1)
    [A.door(x, y0+.1, z, s, .62, 1.4) for x, z, s in ((.8, -10.0, 'z+'), (-.8, -12.3, 'z-'))]; A.port(-.9, y0+1.4, -10.0, 'z+', .16)
    A.lathe([(.78, v), (.78, 6.3), (1.18, 6.72), (1.18, 6.85), (0, 6.85)], 0, 0, -11.15, 'y', 34, 'grey'); shield(A, ring_of(0, -11.15, 1.2, n=30), 6.72, 7.95, closed=True, every=1.1); us.mk51(A, 0, 6.86, -11.15, pi); A.push(T(0, 0, -11.15) @ RY(pi/2)); A.rungs(0, v+.2, 7.9, 1.18, 'z+', .36, .33, .08); A.pop(); A.push(T(0, v+.08, -11.15)); A.door(0, 0, .75, 'z+', .56, 1.3); A.pop()
    # her small after mast: a whip on a tripod
    z = -8.7; t = 7.6; [A.tube([(x, MD(1, z), z+e), (0, t, z)], .05, 7, 'grey') for x, e in ((.75, .5), (-.75, .5), (0, -.8))]; A.tube([(0, t-.1, z), (0, t+2.2, z), (0, t+4.8, z-.1)], .035, 6, 'grey'); A.lathe([(.12, 0), (.12, .2), (.06, .3), (0, .3)], 0, t-.1, z, 'y', 12, 'grey')


# ---- her after house: the quad over No.33 ---------------------------------------------------------------------------------------------------------------------------------------------------
AH = 4.55
def after_house(out):
    A = P('After_House'); out.append(A); h = [(2.65, -30.0), (2.65, -15.7)]; A.prism(M(h), 2.3, AH-.12, 'grey', top=False, bottom=False); deck_plate(A, M([(2.75, -30.1), (2.75, -15.6)]), AH, .12)
    W = Wall(A, h, MD(2.6, -22), AH-.14); W.door(W.z(-17.0), W.z(-22.4), W.z(-28.4)); W.fill(701, ('hose', 'jbox', 'stow', 'pipes', 'buoy', 'lamp'), .4, .6); W.ports(1.4, 1.7); W.plates(1.3)
    [A.door(x, MD(1, -30)+.08, -30.0, 'z-', .66, 1.5) for x in (-1.6, 1.6)]; [A.port(x, MD(1, -30)+1.4, -30.0, 'z-', .16) for x in (-.7, .7)]; A.door(1.4, MD(1, -15.7)+.08, -15.7, 'z+', .66, 1.5); A.port(-1.2, MD(1, -15.7)+1.4, -15.7, 'z+', .16)
    B = P('After_Guns'); out.append(B); R = 2.55; v = 5.02; B.lathe([(R-.06, AH-.02), (R-.06, v-.1)], 0, 0, QZ, 'y', 44, 'grey'); deck_plate(B, ring_of(0, QZ, R, n=44), v, .12); gun_tub(B, QZ, v, R, 1.3, (0, .75), n=12); us.quad_seat(B, 0, v, QZ) if hasattr(us, 'quad_seat') else B.lathe([(1.0, v-.02), (1.0, v+PED), (0, v+PED)], 0, 0, QZ, 'y', 32, 'grey'); B.stairs((2.85, AH-.0, -21.6), (2.0, v, -20.3), .5) if False else stair(B, (0, AH, -22.4), (0, v, -20.95), .6)
    # No.33's screen, open at its fore end
    o = [(1.35, -23.2), (2.62, -26.4), (2.62, -27.8), (1.9, -29.5), (.8, -29.95)]; s = [(-x, z) for x, z in o][::1]+list(reversed(o)); s = [(-x, z) for x, z in s]; screen(B, s[::-1], AH-.1, AH+1.05, every=.9); B.lathe([(.9, AH-.01), (.9, AH+.06), (0, AH+.06)], 0, 0, G3, 'y', 30, 'grey')
    for sg in (1, -1): [B.locker(sg*x, AH, z, .8, .7, .36, sg*(pi/2-.3), 'grey') for x, z in ((1.75, -24.9), (2.25, -26.8))]; lines_on(B, [(sg*2.7, -21.6), (sg*2.7, -24.4)], AH, every=1.3); B.push(T(sg*2.95, 3.65, -19.6) @ RZ(-sg*(pi/2-.12))); us.raft_flat(B, 0, 0, 0, 1.25, 2.2, .17); B.pop(); mushroom(B, sg*2.2, AH, -22.6, .2, .55)


# ---- her quarterdeck: the K-guns, their loaders, the tracks ----------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Depth_Charges'); out.append(F); y = lambda x, z: MD(abs(x), z)
    for x, z in KG: sg = 1 if x > 0 else -1; us.k_gun(F, x, y(x, z), z, sg); us.k_rack(F, sg*(abs(x)-(.0 if z < -28 else -.0))-sg*.0, y(x, z), z-1.35 if z > -28 else z+1.4, sg, 2)
    for sg in (1, -1):
        us.dc_track(F, sg*.95, y(1, -41), -43.75, L=6.9, n=11, tip=.1)
        us.dc_track(F, sg*2.35, y(2.3, -39), -41.3, L=4.2, n=6, tip=.06)                                                                        # the spare charges beside them
        bitt(F, sg*3.1, y(3, -36.6), -36.8, sg*-.1, .11, .42, .5); chock(F, sg*(L.edge(-38.4)-.16), y(3.5, -38.4), -38.4, sg*-.12, .7, .28); lines_on(F, [(sg*edge(z), z) for z in (-17, -20, -23, -26, -29, -32, -35, -38, -41, -43.6)], lambda x, z: MD(x, z)-.01, every=1.45); F.lathe([(.28, 0), (.28, 1.15), (.2, 1.28), (0, 1.3)], sg*2.95, y(3, -42.9), -43.0, 'y', 18, 'grey'); F.beam((sg*2.6, y(3, -43)+.7, -43.3), (sg*3.3, y(3, -43)+.7, -43.3), .05, .06, 'grey')
        F.box(.5, .1, 1.3, sg*3.75, y(3.7, -40)-.0, -40.0, .02, 'grey') if False else None; mushroom(F, sg*2.6, y(2.6, -32), -31.4, .2, .6)
    hatch(F, 0, y(0, -33.4), -33.4, .9, 1.1); hatch(F, 1.3, y(1, -35.8), -35.6, .6, .6); ready_box(F, 0, y(0, -31.2), -31.0, 1.1, .7, .5); F.tube([(0, y(0, -43.9), -43.9), (0, y(0, -43.9)+2.6, -44.2)], .03, 7, 'grey')
    q = [(1.45, -43.95), (3.1, -43.85)]; [lines_on(F, [(s*x, z) for x, z in q], lambda x, z: MD(x, z)-.01, every=1.4) for s in (1, -1)]


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1): wire(w, (q*2.9, 20.3, 9.6), (q*.55, 7.95, -11.0), .5)
    stay(w, (0, 21.6, 10.0), (0, D3+2.0, 16.2)); stay(w, (0, 21.6, 9.6), (0, 10.4, 3.8))
