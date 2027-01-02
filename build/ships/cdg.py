# FS Charles de Gaulle (Remodeled)
"""Steel Currents: Naval Battles. FS Charles de Gaulle (R91), laid out over the owner's four pictures of her (2 Jan 2027): a flight deck flung far out to port, two lifts to starboard abaft an island that stands well forward, a fold running up her bow, ledges along
her waterline, chutes and gun tubs under her deck's edge, a square stern with its lower corners cut away. Her lines and her deck's edge are cdg_lines.py's, her island cdg_up.py's. No tractors on her deck: the owner's word. Metres: x to port, z ahead of her middle, y over her water."""
from supercv import *
from cdg_lines import L, FD, PE, SE, PO, SO
from cdg_up import island, solid, BOX, slab, rail, two, block, loft, LAMPS

ZE, HY = 130.75, 7.0
LFT = [(-23.3, -1.5, 7.3, 11.0), (-23.2, -70.7, 7.3, 11.3)]                                 # her lifts: their middles, half as broad, half as long
B = Big(L, FD, PE, SE, PO, SO, LFT, HY, ZE); S2 = (1, -1)
TUBS = [(1, 2.3, 6.5, 27.6, 34.0), (1, -50.35, -46.25, 25.4, 30.5), (1, -82.9, -78.6, 22.4, 27.7), (-1, 27.0, 31.0, 26.6, 30.9), (-1, 61.9, 66.4, 26.0, 31.0), (-1, -101.0, -96.5, 27.0, 31.3)]
YT = 13.2
SA = [(s*(xo-1.85), YT+.02, (z0+z1)/2, s*pi/2) for s, z0, z1, xi, xo in TUBS]


def sadral(b, g):
    "six Mistrals in two racks of three, one either side of a slim post, the sight and its box between them"
    ty = 1.42; b.lathe([(.78, -.02), (.78, .05), (.6, .09), (.34, .3), (.3, .8), (.36, .84), (.36, .98), (0, .98)], ax='y', seg=36, mat='grey'); b.bolts(16, .7, 0, .05, 0, r=.02); b.box(.34, .7, .4, 0, 1.2, -.02, .05, 'grey'); b.box(.3, .5, .34, 0, .55, -.45, .03, 'grey')
    g.lathe([(.11, -.62), (.11, .62)], 0, ty, 0, 'x', 16, 'grey')
    for s in (1, -1):
        g.box(.1, .92, .62, s*.27, ty+.06, 0, .03, 'grey'); g.box(.34, .05, .7, s*.47, ty+.44, 0, .01, 'grey')
        for j in range(3): y = ty+.3-.23*j; g.lathe([(0, -.96), (.07, -.96), (.085, -.93), (.085, .88), (.1, .9), (.1, .97), (.078, .98), (.078, .93), (0, .93)], s*.48, y, 0, 'z', 18, 'smooth'); [g.ring(.088, .012, s*.48, y, z, 'z', 18, 4, 'dark') for z in (-.6, .35)]; g.beam((s*.3, y, -.1), (s*.42, y, -.1), .05, .3, 'grey')
    g.box(.3, .34, .5, 0, ty+.5, .12, .04, 'grey'); g.lathe([(.11, 0), (.11, .08), (.08, .1), (0, .1)], -.05, ty+.52, .37, 'z', 16, 'dark'); g.lathe([(.05, 0), (.05, .05), (0, .05)], .09, ty+.42, .37, 'z', 12, 'dark')
    return ty, 0.0


KINDS = {'sad': (sadral, 6)}; SEATS = [('sad', f'Sadral_{i+1}', *q) for i, q in enumerate(SA)]; SHEET = None
VIEWS = {'bow': ((130, 50, 260), (0, 10, 40), 34), 'quarter': ((-150, 50, -250), (0, 10, -40), 34), 'port': ((400, 40, 0), (0, 14, 0), 40), 'stbd': ((-400, 40, 0), (0, 14, 0), 40), 'island': ((40, 42, 90), (-18, 34, 36), 36), 'islandsb': ((-80, 42, 90), (-18, 34, 36), 36), 'islandaft': ((20, 46, -30), (-18, 36, 34), 36), 'stern': ((50, 16, -200), (0, 8, -128), 34), 'sbside': ((-120, 12, 40), (-20, 10, 20), 36)}


def build():
    out = []; H = P('Hull'); L.shell(H); H.crease = 30; out.append(H); doors(out); B.flight_deck(out, 129.9); port_side(out); stbd_side(out); ledges(out); stern(out); bow(out); edge_gear(out); under(out); island(out)
    return out, stand(out, SEATS, KINDS, crease_by={'sad': 32})


DR = [(-1, z-10.3, z+10.3, HY, 15.4) for _, z, _, _ in LFT]
def doors(out):
    ps = [((-30, y0-3, z0-9), (-8, y1+3, z1+9), [((0, y0, 0), (0, 1, 0)), ((0, y1, 0), (0, 1, 0)), ((0, 0, z0), (0, 0, 1)), ((0, 0, z1), (0, 0, 1))]) for _, z0, z1, y0, y1 in DR]
    cut(out[0], lambda c: any(c.x < -10 and z0 < c.z < z1 and y0 < c.y < y1 for _, z0, z1, y0, y1 in DR), ps); A = P('Lift_Doors'); A.crease = 28; out.append(A)
    for _, z0, z1, y0, y1 in DR:
        x = -B.hx((z0+z1)/2, 10); A.tube([(x-.05, y0, z0), (x-.05, y1, z0), (x-.05, y1, z1), (x-.05, y0, z1)], .14, 6, 'grey')
        # the louvred shutter run up into its box over the door, and the brown columns her lift rides on
        solid(A, [(x+.1, y1-.1, z0), (x-.55, y1-.1, z0), (x-.55, 16.7, z0), (x+.1, 16.7, z0), (x+.1, y1-.1, z1), (x-.55, y1-.1, z1), (x-.55, 16.7, z1), (x+.1, 16.7, z1)], BOX, 'grey'); [A.beam((x-.56, y, z0), (x-.56, y, z1), .1, .16, 'grey') for y in (15.5, 15.85, 16.2, 16.55)]; solid(A, [(x+.25, 13.3, z0), (x+.05, 13.3, z0), (x+.05, y1, z0), (x+.25, y1, z0), (x+.25, 13.3, z1), (x+.05, 13.3, z1), (x+.05, y1, z1), (x+.25, y1, z1)], BOX, 'grey'); [A.beam((x-.02, y, z0+.1), (x-.02, y, z1-.1), .09, .16, 'grey') for y in [13.45+.34*i for i in range(6)]]
        for z in (z0-.75, z1+.75):
            A.box(.7, 11.4, .9, x-.3, 11.0, z, .05, 'canvas'); [A.box(.18, .5, .6, x-.68, 5.9+.9*i, z, .03, 'dark') for i in range(12)]


def skin(p, sg, rows, caps=(True, True), mat='grey'):
    "plating hung on her side: each row, aft to forward, the points from where it leaves her to under her deck; None is her own side there; a third figure shifts a point along her"
    R = [[(sg*((B.hx(z, q[1])-.14) if q[0] is None else q[0]), q[1], z+(q[2] if len(q) > 2 else 0)) for q in pts] for z, pts in sorted(rows, key=lambda r: r[0])]; n, m = len(R), len(R[0]); f = (lambda q: q) if sg > 0 else (lambda q: q[::-1])
    p.add([v for r in R for v in r], [f((i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j)) for i in range(n-1) for j in range(m-1)], mat)
    for r, k, c in ((R[0], 1, caps[0]), (R[-1], -1, caps[1])):
        if c: w = r+[(sg*(B.hx(r[-1][2], r[-1][1])-.14), r[-1][1], r[-1][2])]; p.add(w, [f(tuple(range(m+1))[::-1])[::k]], mat)
    return R


def tub(A, s, z0, z1, xi, xo, y=YT):
    "a launcher's tub let in under her deck's edge: a floor with a plate screen round it, cheeks that sweep up to the deck"
    xo_ = xo-.1; solid(A, [(s*(xi-4), y-.9, z0), (s*xo, y-.55, z0), (s*xo, y, z0), (s*(xi-4), y, z0), (s*(xi-4), y-.9, z1), (s*xo, y-.55, z1), (s*xo, y, z1), (s*(xi-4), y, z1)], BOX, 'grey')
    A.add([(s*xi, y+.01, z0+.1), (s*xo_, y+.01, z0+.1), (s*xo_, y+.01, z1-.1), (s*xi, y+.01, z1-.1)], [(0, 1, 2, 3)[::-s]], 'deck'); two(A, [(s*xo, y-.55, z0), (s*xo, y-.55, z1), (s*xo, y+.75, z1), (s*xo, y+.75, z0)], [(0, 1, 2, 3)], 'grey', .08); A.tube([(s*xo, y+.76, z0), (s*xo, y+.76, z1)], .05, 6, 'grey')
    c = [(xi-3, y-.5), (xo, y-.5), (xo, y+.75), (lerp(xi, xo, .5), y+.78), (xi+1.0, y+1.5), (xi+.85, y+2.2), (xi+.8, 16.75)]+[(xi-3, 16.75)]
    for z in (z0, z1): n = len(c); solid(A, [(s*x, v, z-.07) for x, v in c]+[(s*x, v, z+.07) for x, v in c], [tuple(range(n)), tuple(range(n, 2*n))], 'grey'); A.tube([(s*x, v, z) for x, v in c[1:-1]], .075, 6, 'grey')
    A.add([(s*(xi+.02), y, z0), (s*(xi+.02), y, z1), (s*(xi+.02), 16.75, z1), (s*(xi+.02), 16.75, z0)], [(0, 1, 2, 3)[::s]], 'dark')


def port_side(out):
    "her port side under the deck's overhang: a wedge forward whose underside slopes up to a knee, a great square box abaft it, a long slant with four chutes folded down it, then a sheer plate to her stern"
    A = P('Port_Side'); A.crease = 20; out.append(A); N = None; e = lambda z, o=1.0: PO(z)+o
    F = [(57.0, 10.5, 34.6, 15.95), (45, 10.05, 36.3, 15.45), (30, 9.5, 35.1, 14.85), (20, 9.1, 33.2, 14.0), (10, 8.75, 31.6, 13.25), (3, 8.45, 31.0, 12.75), (-5.2, 8.15, 30.5, 12.2)]
    skin(A, 1, [(z, [(N, y), (min(x, e(z, .9)), v), (e(z), 16.75)]) for z, y, x, v in F], (True, False))
    h = B.hx(57, 10.5)-.14; A.add([(17.2, 16.3, 70.9), (B.hx(70.9, 15.5)-.2, 15.4, 70.9), (h, 10.5, 57.0), (34.6, 15.95, 57.0), (e(57), 16.75, 57.0), (35.0, 16.75, 60.4)], [(0, 2, 3), (0, 3, 5), (3, 4, 5), (0, 1, 2)], 'grey')
    skin(A, 1, [(-4.7, [(N, 7.05), (30.5, 8.8), (32.4, 16.75)]), (-14.0, [(N, 7.0), (30.45, 8.7), (32.2, 16.75)])])
    G = [(-13.9, 7.4, 27.9, 12.3), (-25, 7.2, 27.45, 12.0), (-51, 7.0, 26.5, 11.9), (-70, 7.0, 24.8, 10.95), (-82, 7.0, 22.8, 9.9), (-88, 7.3, 22.2, 9.4)]; skin(A, 1, [(z, [(N, y), (x, v), (e(z), 16.75)]) for z, y, x, v in G])
    X = lambda z, y: lerp(B.hx(z, yl(z)), PO(z)-.15, (y-yl(z))/(16.75-yl(z))); yl = lambda z: lerp(7.7, 5.55, (-85.6-z)/45.1)
    skin(A, 1, [(z, [(N, yl(z)), (X(z, 11.5), 11.5), (X(z, 16.75), 16.75)]) for z in (-85.6, -95, -105, -115, -123, -130.7)])
    # the white lip her angled deck ends on, rounded over from corner to corner
    a, b = Vector((17.2, 0, 69.9)), Vector((35.2, 0, 60.2)); u = (b-a).normalized(); q = Vector((u.z, 0, -u.x)); q = q if q.z > 0 else -q; pr = [(-.25, FD+.0), (.15, FD-.02), (.6, FD-.2), (.86, FD-.6), (.86, FD-1.1), (.45, FD-1.55), (-.25, FD-1.7)]
    R = [[tuple(v+q*o+Vector((0, y, 0))) for o, y in pr] for v in (a, b)]; A.add(R[0]+R[1], [(j, j+1, 7+j+1, 7+j)[::-1] for j in range(6)], 'smooth'); [A.add(r, [tuple(range(7))[::k]], 'smooth') for r, k in ((R[0], 1), (R[1], -1))]
    for t in TUBS: tub(A, *t) if t[0] > 0 else None
    # the landing over the forward tub and the ladder under it
    slab(A, [(29.5, -4.3), (32.4, -4.3), (33.9, -.5), (33.9, 4.3), (29.5, 5.6)], 16.78, .2, False); rail(A, [(32.3, -4.2), (33.8, -.5), (33.8, 4.2), (31.9, 5.0)], 16.78, h=1.0, every=.7)
    for s in S2: A.beam((33.0, 16.6, -1.6+s*.8), (33.0, 12.3, -3.6+s*.8), .14, .24, 'grey') if 0 else A.beam((31.6+s*.55, 16.6, 1.6), (31.6+s*.55, 12.9, -3.2), .1, .26, 'grey')
    for i in range(1, 9): A.box(1.1, .05, .34, 31.6, 16.6-3.7*i/9, 1.6-4.8*i/9, .01, 'grey')
    # four boxed chutes, each down the slant and then straight inboard under it to her side
    for z, tx, ty, kx, ky in ((-25.9, 28.9, 14.0, 27.9, 11.65), (-52.0, 27.9, 14.0, 26.95, 11.6), (-71.0, 26.4, 13.6, 25.2, 10.55), (-82.5, 24.6, 12.4, 23.2, 9.5)):
        K = [Vector(v) for v in ((tx, ty, z), (kx+.1, ky+.35, z), (17.3, 6.95, z))]
        for a_, b_ in zip(K, K[1:]): A.beam(tuple(a_), tuple(b_), .85, 1.35, 'grey')
        for a_, b_, n in ((K[0], K[1], 1), (K[1], K[2], 5)):
            d = (b_-a_).normalized()*.06
            for i in range(n+1): v = a_.lerp(b_, i/n); A.beam(tuple(v-d), tuple(v+d), .95, 1.45, 'grey')
        A.beam((tx-.2, ty+.2, z), (tx-1.6, ty+.2, z), .5, .9, 'grey')
    # the domed stand in its recess with a louvred wall behind it, the block under her quarter, the fin, the light girder her deck's edge stands on
    tub(A, 1, -96.3, -88.0, 20.4, 27.0, YT-.85); [A.beam((20.5, y, -95.4), (20.5, y, -89.0), .14, .2, 'grey') for y in [12.9+.34*i for i in range(7)]]; rail(A, [(26.8, -96.2), (26.8, -88.1)], YT-.25, h=.75, every=.7)
    A.lathe([(.75, 0), (.75, 1.3), (1.05, 1.35), (1.05, 2.5)]+[(1.05*math.cos(a), 2.5+1.05*math.sin(a)) for a in [pi/2*i/8 for i in range(1, 8)]]+[(0, 3.55)], 24.9, YT-.87, -91.6, 'y', 36, 'smooth')
    solid(A, [(16.0, 8.6, -110.6), (20.6, 8.8, -110.6), (20.9, 11.5, -110.6), (16.0, 11.5, -110.6), (16.0, 8.4, -101.2), (20.6, 8.8, -101.2), (20.9, 11.5, -101.2), (16.0, 11.5, -101.2)], BOX, 'grey')
    A.add([(X(z, y)+.03, y, z) for z, y in ((-109.5, 11.5), (-104.8, 11.5), (-104.8, 14.7), (-109.5, 14.7))], [(0, 1, 2, 3)], 'dark'); [A.beam((X(a[0], a[1])+.03, a[1], a[0]), (X(b[0], b[1])+.03, b[1], b[0]), .12, .12, 'grey') for a, b in (((-109.5, 11.5), (-109.5, 14.7)), ((-109.5, 14.7), (-104.8, 14.7)), ((-104.8, 14.7), (-104.8, 11.5)))]
    f = lambda z: [(X(z, 15.0)+.9, 15.0, z), (X(z, 10.5)-.1, 10.5, z), (X(z, 15.0)-.3, 15.0, z)]; solid(A, f(-121.0)+f(-119.9), [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], 'grey')
    q = B.edge(1, -130.2, -84.4, 6); V = [(x+o, y, z) for x, z in q for o, y in ((.14, 16.78), (.14, 15.0), (-1.6, 14.9), (-2.2, 16.78))]; m = len(q); A.add(V, [(4*i+j, 4*(i+1)+j, 4*(i+1)+(j+1) % 4, 4*i+(j+1) % 4)[::-1] for i in range(m-1) for j in range(4)]+[(0, 1, 2, 3), tuple(4*m-1-i for i in range(4))], 'smooth')
    # a doorway in her side by the ledge, and another aft of it
    for z in (38.4, 1.3): x = B.hx(z, 6.3); A.tube([(x+.03, 4.9, z-.95), (x+.03, 7.97, z-.95), (x+.03, 7.97, z+1), (x+.03, 4.9, z+1)], .06, 5, 'dark'); A.box(.04, 2.6, 1.9, x+.01, 6.4, z, .01, 'grey')


def stbd_side(out):
    "her starboard side: the sponson the island stands over, its upper wall flung out over a lower one; the raked panel between her lifts; the box under her quarter"
    A = P('Starboard_Side'); A.crease = 20; out.append(A); N = None; X = lambda *r: [(x, y, z) for x, y, z in r]
    wl = lambda z: lerp(24.2, 23.6, (z-25)/38)
    def wall(rows, outer, caps=(True, True)): skin(A, -1, rows, caps)
    # what stands out over it, and the wall under that, both stepped up over the recess aft
    T_ = [(8.35, 14.6, 13.45), (21.8, 14.6, 13.4), (25.4, 13.2, 11.95), (40, 12.95, 11.9), (63.3, 13.0, 12.05)]; xo = lambda z: lerp(27.2, 26.45, (z-8)/55)
    skin(A, -1, [(z, [(wl(z), y1), (xo(z), y0), (min(xo(z)+.15, SO(z)-.1), 16.75)]) for z, y0, y1 in T_]); skin(A, -1, [(z, [(N, 7.5), (22.9, 7.7), (wl(z), y1)]) for z, y0, y1 in T_])
    for z in (8.35, 63.3): y0, y1 = (14.6, 13.45) if z < 10 else (13.0, 12.05); w = [(-B.hx(z, 7.5)+.14, 7.5, z), (-22.9, 7.7, z), (-wl(z), y1, z), (-xo(z), y0, z), (-min(xo(z)+.15, SO(z)-.1), 16.75, z), (-B.hx(z, 16)+.14, 16.75, z)]; A.add(w, [tuple(range(6))[::1 if z < 10 else -1]], 'grey')
    # the raked panel between her lifts, its lip flaring out to her deck's edge, the small square ports in it
    skin(A, -1, [(-58.3, [(N, 7.2), (21.5, 7.55), (25.3, 14.25), (30.3, 16.7)]), (-13.1, [(N, 7.2), (21.5, 7.55), (25.3, 14.25), (30.3, 16.7)])]); sl = lambda y: 21.5+3.8*(y-7.55)/6.7
    for z, y in ((-56.0, 12.9), (-37.9, 10.9), (-36.0, 11.6), (-15.6, 9.0)): port_(A, -1, sl, y, z)
    # the box under her quarter: its wall, the wall under it with two knees between, the plate its fore end is closed with
    u = lambda z: lerp(29.45, 27.75, (-83.3-z)/31.7); v = lambda z: lerp(26.1, 18.9, (-83.3-z)/31.7)
    R_ = lambda z, t: (z, [(v(z), 11.95), (u(z)-.05, 12.35), (lerp(u(z)-.05, min(u(z)+.1, SO(z)-.1), (t-12.35)/4.4), t)]); za, zb = -101.0, -96.5     # cut back where the launcher stands
    for w_, t in (((-115, -108, za), 16.75), ((za, zb), YT-.1), ((zb, -90, -83.3), 16.75)): skin(A, -1, [R_(z, t) for z in w_])
    for z in (za, zb): two(A, [(-u(z), YT-.15, z), (-25.6, YT-.15, z), (-25.6, 16.75, z), (-u(z)-.05, 16.75, z)], [(0, 1, 2, 3)], 'grey', .06)
    two(A, [(-25.6, YT-.15, za), (-25.6, YT-.15, zb), (-25.6, 16.75, zb), (-25.6, 16.75, za)], [(0, 1, 2, 3)], 'grey', .06); two(A, [(-25.6, YT-.1, za), (-25.6, YT-.1, zb), (-u(zb), YT-.1, zb), (-u(za), YT-.1, za)], [(0, 1, 2, 3)], 'grey', .06)
    skin(A, -1, [(z, [(N, lerp(6.9, 6.2, (-83.3-z)/31.7)), (v(z)-.1, lerp(7.15, 6.3, (-83.3-z)/31.7)), (v(z), 11.95)]) for z in (-115, -105, -95, -83.3)])
    w = lambda z: [(-B.hx(z, 7)+.14, 6.5, z), (-v(z)+.1, lerp(7.15, 6.3, (-83.3-z)/31.7), z), (-v(z), 11.95, z), (-u(z)+.05, 12.35, z), (-min(u(z)+.1, SO(z)-.1), 16.75, z), (-B.hx(z, 16)+.14, 16.75, z)]; A.add(w(-83.3), [tuple(range(6))[::-1]], 'grey'); a = w(-115); b = [(-17.8, y, -117.4) for y in (6.1, 16.75)]
    A.add(a+b, [(1, 2, 7, 6), (2, 3, 4, 7)], 'grey'); A.add([a[1], a[0], b[0]], [(0, 1, 2), (2, 1, 0)], 'grey')
    for z in (-102.5, -107.2): k = [(-v(z)+.1, 6.9), (-v(z), 11.95), (-u(z)+.3, 12.3)]; solid(A, [(x, y, z-.12) for x, y in k]+[(x, y, z+.12) for x, y in k], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], 'grey')
    for z0, z1, y in ((-95.6, -88.0, 10.75), (-104.2, -102.9, 10.7), (-112.4, -111.1, 10.7)): xa = u((z0+z1)/2); i = .25; solid(A, [(-xa+.9, y, z0+i), (-xa+.1, y, z0+i), (-xa+.02, 12.5, z0), (-xa+1.3, 12.5, z0), (-xa+.9, y, z1-i), (-xa+.1, y, z1-i), (-xa+.02, 12.5, z1), (-xa+1.3, 12.5, z1)], BOX, 'grey')
    for z, y in ((-111.7, 14.8), (-90.6, 15.5)): port_(A, -1, lambda y_, z_=z: u(z_)+.08, y, z)
    for t in TUBS: tub(A, *t) if t[0] < 0 else None
    tub(A, -1, -127.2, -123.4, 15.6, 19.5, 14.0)
    # the plate screen along her deck's edge abreast the island
    q = [(-x-.16, z) for x, z in B.edge(-1, 38.4, 67.1, 4)]; two(A, [(x, 16.8, z) for x, z in q]+[(x-.02, 18.33, z) for x, z in q], [(i, i+1, len(q)+i+1, len(q)+i) for i in range(len(q)-1)], 'smooth', .3); [solid(A, [(x+.15, 16.8, z-.15), (x-.15, 16.8, z-.15), (x-.15, 18.33, z-.15), (x+.15, 18.33, z-.15), (x+.15, 16.8, z+.15), (x-.15, 16.8, z+.15), (x-.15, 18.33, z+.15), (x+.15, 18.33, z+.15)], BOX, 'smooth') for x, z in (q[0], q[-1])]
    # in the recess: the shelf with its parapet, the louvred door over it, the low tub under it; the chute up the wall; the shelf forward
    def shelf(z0, z1, x1, y, h, x0=22.4): solid(A, [(-x0, y-1.0, z0), (-x1+.4, y-.6, z0), (-x1, y-.25, z0), (-x0, y-.25, z0), (-x0, y-1.0, z1), (-x1+.4, y-.6, z1), (-x1, y-.25, z1), (-x0, y-.25, z1)], BOX, 'grey'); two(A, [(-x0, y-.25, z0), (-x1, y-.25, z0), (-x1, y-.25, z1), (-x0, y-.25, z1)]+[(-x0, y+h, z0), (-x1, y+h, z0), (-x1, y+h, z1), (-x0, y+h, z1)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], 'grey', .1)
    shelf(12.0, 21.0, 27.1, 10.5, .55); shelf(8.5, 13.7, 27.05, 8.5, .65); A.beam((-23.75, 11.5, 14.4), (-23.75, 11.5, 18.2), 2.3, .5, 'dark') if 0 else A.box(.5, 2.3, 3.7, -23.9, 11.75, 16.3, .05, 'dark'); [A.box(.1, .1, 3.5, -24.18, 10.8+.34*i, 16.3, .02, 'grey') for i in range(7)]
    solid(A, [(-22.5, 7.4, 28.6), (-24.6, 7.4, 28.6), (-25.1, 12.1, 28.6), (-22.5, 12.1, 28.6), (-22.5, 7.4, 30.0), (-24.6, 7.4, 30.0), (-25.1, 12.1, 30.0), (-22.5, 12.1, 30.0)], BOX, 'grey'); [A.beam((-23.9-.1*i, 7.5+1.5*i, 28.5), (-23.9-.1*i, 7.5+1.5*i, 30.1), .12, 1.6, 'grey') for i in range(4)]; [A.box(.5, .25, 1.6, -23.1, 7.55, 19.6+1.9*i, .05, 'grey') for i in range(5)]
    solid(A, [(-16, 6.7, 58.1), (-25.4, 8.2, 58.1), (-25.4, 8.8, 58.1), (-16, 8.8, 58.1), (-14.6, 6.8, 67.2), (-26.9, 8.2, 66.1), (-26.9, 8.8, 66.1), (-14.6, 8.8, 67.2)], BOX, 'grey')
    # her Sylver cells' house forward: sheer walls, a pale deck, four modules laid along its slant, its fore end raked away into her side
    o = [(-12.6, 88.2), (-17.2, 87.7), (-19.6, 87.3), (-25.5, 82.3), (-28.3, 74.7), (-24.95, 70.6), (-25.2, 63.0), (-12.6, 63.0)]; yb = [7.3, 7.6, 7.8, 8.1, 8.1, 6.7, 6.3, 6.0]; n = len(o); i_ = [(-10.5, 5.6, z) for z in (90, 88, 87, 82, 74.6, 70.6, 63, 62)]
    V = [(x, y, z) for (x, z), y in zip(o, yb)]+[(x, 16.3, z) for x, z in o]; A.add(V, [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey'); A.add(V[:n]+i_, [(i, i+1, n+i+1, n+i)[::-1] for i in range(n-1)], 'grey'); A.add(V[n:], [tuple(range(n))], 'smooth'); A.tube(V[n:-1], .06, 6, 'grey')
    Z_ = 97.4; solid(A, [(-19.6, 7.8, 87.3), (-8.0, 7.3, 87.3), (-8.0, 16.25, 87.3), (-19.6, 16.25, 87.3), (-B.hx(Z_, 8.6)+.1, 8.6, Z_), (-7.0, 8.6, Z_), (-8.0, 14.4, 92.5), (-B.hx(92.5, 14.4)+.1, 14.4, 92.5)], BOX, 'grey')
    rail(A, [(-25.1, 64.0), (-24.9, 70.55), (-28.2, 74.7), (-25.45, 82.2), (-19.6, 87.2), (-17.3, 87.6)], 16.3, h=.95, every=.75)
    for c, d, n_ in MODS:
        m = lambda a, b, y=0: (c[0]+d[0]*a+n_[0]*b, 16.34+y, c[1]+d[1]*a+n_[1]*b); BX = lambda a0, a1, b0, b1, y0, y1, mat: solid(A, [m(a0, b0, y0), m(a1, b0, y0), m(a1, b1, y0), m(a0, b1, y0), m(a0, b0, y1), m(a1, b0, y1), m(a1, b1, y1), m(a0, b1, y1)], BOX, mat)
        BX(-1.05, 1.05, -2.0, 2.0, -.06, .07, 'grey'); [BX(-.84, .84, s*.93-.84, s*.93+.84, .07, .17, 'white') for s in S2]
        for s in S2: [A.beam(m(-.84, s*.93+k, .175), m(.84, s*.93+k, .175), .03, .03, 'grey') for k in (-.42, 0, .42)]; A.beam(m(0, s*.93-.84, .175), m(0, s*.93+.84, .175), .03, .03, 'grey')


def port_(A, s, f, y, z, r=.42):
    "a small square port in a plate standing out by f at a height"
    V = [(s*(f(y+b)+.03), y+b, z+a) for a, b in ((-r, -r), (r, -r), (r, r), (-r, r))]; A.add(V, [(0, 1, 2, 3)[::s]], 'black'); A.tube(V, .05, 5, 'grey', closed=True); A.rod((s*(f(y)+.05), y-r, z), (s*(f(y)+.05), y+r, z), .035, 5, 'grey')
def mods():
    d = Vector((2.8, 7.6)).normalized(); n = Vector((d.y, -d.x)); e = Vector((-28.3, 74.7))+n*2.75; return [(e+d*(1.5+2.15*i+(.35 if i > 1 else 0)), d, n) for i in range(4)]
MODS = mods(); CELLS = [(round(c.x+d.x*a+n.x*b, 3), 16.52, round(c.y+d.y*a+n.y*b, 3)) for c, d, n in MODS for a in (-.42, .42) for b in (-1.35, -.51, .51, 1.35)]


def ledges(out):
    "the long ledge on each side a few metres over her water, raked in under, its rail"
    A = P('Ledges'); A.crease = 20; out.append(A)
    for s, za, zb in ((1, -83, 53.3), (-1, -81, 51)):
        zz = [lerp(za, zb, i/24) for i in range(25)]; w = lambda z: 2.5*min(1, (z-za)/1.5+.75, (zb-z)/15+.06)
        R = [[(s*(B.hx(z, 1.5)-.06), 1.5, z), (s*(B.hx(z, 4)+w(z)), 4.0, z), (s*(B.hx(z, 4)+w(z)), 4.95, z), (s*(B.hx(z, 4.95)-.1), 4.97, z)] for z in zz]; A.loft(R, 'hull', caps=True) if s < 0 else A.loft(R[::-1], 'hull', caps=True)
        rail(A, [(s*(B.hx(z, 4)+w(z)-.1), z) for z in zz], 4.95, h=1.0, every=1.1)


def stern(out):
    A = P('Stern'); A.crease = 24; out.append(A); z = -130.75
    # the great box across her, its upper edge raked; the recess under it; the hawse
    rim = [(14.2, 11.9), (14.2, 6.4), (11.0, 3.8), (-11.1, 3.9), (-14.9, 6.3), (-14.9, 11.8)]; fc = [(12.6, 10.75), (12.5, 7.25), (10.8, 5.65), (-10.7, 5.75), (-12.9, 7.35), (-12.9, 10.7)]; solid(A, [(x, y, z+.05) for x, y in rim]+[(x, y, z-1.2) for x, y in fc], [tuple(range(6)), tuple(range(6, 12))]+[(i, (i+1) % 6, 6+(i+1) % 6, 6+i) for i in range(6)], 'hull'); A.box(15.8, .3, .9, .9, 1.3, z-.4, .04, 'hull')
    for x, h in ((-10.5, 1.3),): A.ring(h*.86, .42, x, 9.9, z-1.45, 'z', 40, 12, 'grey'); A.lathe([(h*.8, -1.4), (h*.62, -1.4), (h*.62, -1.1), (0, -1.1)][1:], x, 9.9, z-.05, 'z', 36, 'black'); A.lathe([(h*1.1, 1.15), (h*1.16, 1.5), (h*.7, 1.7)], x, 9.9, z, '-z', 36, 'grey')
    solid(A, [(-2.2, .9, z+.1), (3.8, .9, z+.1), (3.8, 4.6, z+.1), (-2.2, 4.6, z+.1), (-1.6, 1.1, z-.14), (3.2, 1.1, z-.14), (3.2, 4.3, z-.14), (-1.6, 4.3, z-.14)], BOX, 'dark')
    for x in (5.0, 1.9, -1.4, -4.9): A.tube([(x, 6.0, z-.9), (x, 5.2, z-1.05), (x, -3.2, z-1.05)], .27, 12, 'grey'); [A.beam((x, y, z+.1), (x, y, z-1.0), .3, .4, 'grey') for y in (1.4, 4.2)]
    # the platform to port with its dome, the walk round her starboard corner, the brackets under her deck's edge
    solid(A, [(7.3, 12.2, z+.2), (11.7, 12.2, z+.2), (11.7, 13.2, z+.2), (7.3, 13.2, z+.2), (7.3, 12.2, z-2.6), (11.7, 12.2, z-2.6), (11.7, 13.2, z-2.6), (7.3, 13.2, z-2.6)], BOX, 'grey'); two(A, [(7.3, 13.2, z-2.6), (11.7, 13.2, z-2.6), (11.7, 13.55, z-2.6), (7.3, 13.55, z-2.6)], [(0, 1, 2, 3)], 'grey', .1)
    c = [(z+.1, 12.2), (z-2.6, 12.2), (z-2.6, 13.55), (z-1.6, 13.6), (z-.55, 14.5), (z-.35, 16.7), (z+.1, 16.7)]
    for x in (11.75, 7.25): solid(A, [(x-.08, y, q) for q, y in c]+[(x+.08, y, q) for q, y in c], [tuple(range(7)), tuple(range(7, 14))]+[(i, (i+1) % 7, 7+(i+1) % 7, 7+i) for i in range(7)], 'grey')
    A.cube(4.2, 3.0, .05, 9.5, 15.1, z-.0, 'dark')
    A.lathe([(.7, 13.15), (.7, 14.1), (1.35, 14.15), (1.35, 14.3), (.95, 14.3), (.95, 15.55)]+[(.95*math.cos(a), 15.55+.95*math.sin(a)) for a in [pi/2*i/8 for i in range(1, 8)]]+[(0, 16.5)], 9.45, 0, z-1.25, 'y', 34, 'smooth'); rail(A, [(9.45+1.3*math.sin(2*pi*i/12), z-1.25+1.3*math.cos(2*pi*i/12)) for i in range(13)], 14.3, h=.7, every=.5)
    w = [(-10.6, z-.0), (-10.6, z-1.5), (-18.6, z-1.5), (-19.3, z-.6), (-19.3, z+3.6), (-16.6, z+3.6), (-16.6, z)]; slab(A, w, 13.4, .2, False); rail(A, [(-10.7, z-.1)]+[(x, q) for x, q in ((-10.7, z-1.42), (-18.55, z-1.42), (-19.2, z-.55), (-19.2, z+3.5), (-17.0, z+3.5))], 13.4, h=1.0, every=.7)
    for x in (3.4, 1.2, -1.0, -3.2, -5.4, -7.6, -9.8): solid(A, [(x-.07, 14.6, z+.05), (x-.07, 16.0, z-.62), (x-.07, 16.0, z+.05), (x+.07, 14.6, z+.05), (x+.07, 16.0, z-.62), (x+.07, 16.0, z+.05)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], 'grey')
    # her deck's black edge rolled round the stern
    A.tube([(17.9, FD-.75, -129.6), (17.1, FD-.75, -131.1), (-17.2, FD-.75, -131.1), (-18.0, FD-.75, -129.6)], .68, 14, 'black')


def bow(out):
    A = P('Bow_Gear'); A.crease = 28; out.append(A)
    for s in S2:                                                                         # her anchors, housed each in its hawse
        y, z = 7.6, 112.6; x = B.hx(z, y); yaw = math.atan2(B.hx(z-2, y)-B.hx(z+2, y), 4); ln = math.atan2(B.hx(z, y+1)-B.hx(z, y-1), 2)
        with A.at(T(s*x, y, z) @ RY(s*(pi/2-yaw)) @ RX(ln*.8)):
            A.ring(.62, .2, 0, .2, .06, 'z', 30, 8, 'grey'); A.lathe([(.6, 0), (0, 0)], 0, .2, .08, 'z', 30, 'black'); A.box(.34, 1.9, .3, 0, -.4, .3, .05, 'dark'); A.box(1.9, .5, .5, 0, -1.25, .36, .08, 'dark'); [A.beam((e*.85, -1.2, .42), (e*1.1, .05, .5), .34, .2, 'dark') for e in S2]
        for z, y in ((99, 5.9), (76, 5.2), (59, 5.6)): x = B.hx(z, y); A.box(.14, .45, 1.1, s*(x+.02), y, z, .03, 'dark')
    # the five long whips to starboard laid out over her side, two and one and two, each pair on a shelf let in beside her deck
    for (z0, z1), zs in (((91.5, 99.4), (95.0, 97.8)), ((108.6, 113.4), (111.4,)), ((120.4, 127.2), (122.4, 125.0))):
        xs = SO((z0+z1)/2); solid(A, [(-(xs-1.2), 15.4, z0), (-(xs+2.1), 15.4, z0), (-(xs+2.1), 15.65, z0), (-(xs-1.2), 15.65, z0), (-(xs-1.2), 15.4, z1), (-(xs+2.1), 15.4, z1), (-(xs+2.1), 15.65, z1), (-(xs-1.2), 15.65, z1)], BOX, 'grey'); rail(A, [(-(xs+.3), z0+.06), (-(xs+2.05), z0+.06), (-(xs+2.05), z1-.06), (-(xs+.3), z1-.06)], 15.65, h=.35, every=1, wires=1)
        for z in (z0+.3, z1-.3): A.beam((-(xs+1.9), 15.4, z), (-(B.hx(z, 13.2)-.1), 13.2, z), .18, .18, 'grey')
        for z in zs: whip_(A, -(xs+.9), 15.65, z, (-(xs+17.8), 19.6, z+1.2))
    whip_(A, -30.0, FD-.3, -37.4, (-46.0, 20.6, -38.3)); solid(A, [(-29.2, 16.6, -38.6), (-31.3, 16.9, -38.6), (-31.3, 17.75, -38.6), (-29.2, 17.75, -38.6), (-29.2, 16.6, -36.2), (-31.3, 16.9, -36.2), (-31.3, 17.75, -36.2), (-29.2, 17.75, -36.2)], BOX, 'grey')
def whip_(A, x, y, z, tip):
    for e in (-.42, .42): A.box(.5, 1.5, .16, x, y+.75, z+e, .03, 'grey')
    A.lathe([(.5, -.6), (.5, -.5), (.34, -.48), (.34, .48), (.5, .5), (.5, .6), (0, .6)], x, y+1.25, z, 'z', 22, 'grey'); p = Vector((x, y+1.25, z)); q = Vector(tip); d = (q-p).normalized(); k = [tuple(p+(q-p)*t) for t in (0, .5)]; A.tube(k, .15, 8, 'grey'); A.tube([k[1], tuple(q)], .075, 6, 'grey'); A.tube([tuple(p), tuple(p-d*.9)], .24, 10, 'grey')


def edge_gear(out):
    A = P('Edge_Gear'); A.crease = 30; out.append(A)
    lines_on(A, [(x-.25, z) for x, z in B.edge(1, 70.6, 129.2)], FD, h=1.0, every=1.1)
    # the walk under her port edge, with its rail, as far as the white rafts run and on aft
    B.walk(A, 1, -78.5, 58.6, w=1.0, stuff=False)
    for a, b in ((53.4, 58.0), (46.4, 51.0), (38.6, 43.6), (32.6, 36.6), (26.8, 30.2), (20.6, 24.4)): n = round((b-a)/1.15); [A.lathe([(0, -.5), (.25, -.5), (.31, -.44), (.31, .44), (.25, .5), (0, .5)], PO(z)+1.55, FD-1.5, z, 'z', 14, 'white') for z in [a+1.15*i for i in range(n)]]; [A.beam((PO(a-.5)+u, FD-1.79, a-.5), (PO(b)+u, FD-1.79, b), .08, .06, 'grey') for u in (1.35, 1.75)]; [A.beam((PO(z)+.3, FD-1.85, z), (PO(z)+1.9, FD-1.85, z), .08, .08, 'grey') for z in (a, (a+b)/2, b-.3)]
    # the table of the landing mirror out on her port edge
    x, z = 28.3, -22.0; A.box(2.6, .5, 6.4, x+.3, FD-.2, z, .06, 'grey'); A.box(2.2, .16, 4.6, x, FD+.72, z, .05, 'yellow'); [A.box(.3, .6, .3, x+a*.8, FD+.35, z+b*1.9, .03, 'grey') for a in S2 for b in S2]
    for s, zz in ((1, (52, 20, -30, -56)), (-1, (35, -50, -106))):
        for z in zz: mushroom(A, s*(B.X(s, z)+.5), FD-1.85, z, .2, .5) if s > 0 else None


SHAFTS = [((4.1, -6.2, -84), (5.4, -6.5, -111.6))]; RUDDERS = [(5.3, -8.9, -2.2, -114.4, -119.6, .8)]
def under(out): B.underwater(out, SHAFTS, RUDDERS)
