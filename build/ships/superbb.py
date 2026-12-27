"""Steel Currents: Naval Battles. The upperworks the two super battleships share, the Tillman and the Oregon: the Iowas' own of 1945, raised on a longer hull. A conning tower with her bridge wrapped round
its head, the long narrow deckhouse behind it with two galleries of light guns, the tapered tower up from its roof; two funnels under raked hoods; the after director's tower; and their gunhouses, four
24-inch in one, two 18-inch in the other.

Everything is drawn where the Tillman has it (z forward from the middle of her length, x to port, y over her water-line); `shift` moves a block to where the Oregon has hers. How the parts lie is off detailed
models of the two ships cut level by level; what they look like is off the Navy's photographs of the Iowas."""
from usn_late import *
from usn_dome import *
import usn_decks as uv
from usn_decks import nose, crosstree, yard, pole_mast, round_funnel, floats, boat_covered
from pt import surf, window
from parts import anchor, bilge_keel, rudder
from fine import put

L1, L2, L3, L4, L5 = 8.02, 10.5, 12.88, 15.3, 17.72                                    # her superstructure deck, the light guns' deck on it, the deck round her bridge's foot, the gallery over it, the long roof
M = mirror
LAMPS = []


def shift(parts, dy=0.0, dz=0.0):
    for p in parts: p.V = [Vector(v)+Vector((0, dy, dz)) for v in p.V]
    return parts


# ---- her guns -------------------------------------------------------------------------------------------------------------------------------------------------------------
def turret24(b, g):
    """The Tillman's 24-inch/50 quadruple: an Iowa's house of flat plates drawn half as broad again, a rounded rear, the rangefinder's hoods standing out of its flanks, a ladder up its face between every two guns."""
    h = House(b, [(-8.75, 6.3), (.6, 7.6), (5.75, 6.5)], 5.75, 3.35, 3.35, under=1.9, point=1.55, bow=True); ringplate(b, 6.75); H = h.H
    h.dress(straps=(-5.4, -2.2, 1.9), rungs=(-6.2, 3.0), floats=(), sights=((1.2, 2.2), (.1, 1.2)), doors=(-7.6,), hatches=((3.4, -4.0), (5.2, -7.0)), vents=((4.4, -6.0), (1.4, -8.8)), scopes=((1.58, 1.9), (4.8, 1.8), (6.2, -.6)), joints=(1.2, -2.0, -5.2, -7.9), arms=(-7.4, 2.2, 2.0))
    h.ports(g, (-4.74, -1.58, 1.58, 4.74), 1.5, 20.49, 1.42); v1 = (H-.3)/math.cos(h.lean)
    for x in (-6.05, -3.16, 0, 3.16, 6.05): [b.tube([h.front(x+e, .06, .1), h.front(x+e, v1, .1)], .02, 5, 'rail') for e in (-.17, .17)]; [b.rod(h.front(x-.17, .25+.31*k, .1), h.front(x+.17, .25+.31*k, .1), .013, 4, 'rail') for k in range(int((v1-.3)/.31))]
    for q in (1, -1): b.box(1.1, .36, 1.0, q*2.2, H+.22, -.9, .06, 'grey'); b.cube(.6, .13, .02, q*2.2, H+.28, -.39, 'glass'); put(b, T(q*3.1, 1.6, -9.72) @ RY(pi-q*.24), lambda p: (p.box(2.3, .8, .34, 0, 0, .12, .04, 'grey'), p.box(2.1, .2, .3, 0, .46, .12, .06, 'canvas'), [p.cube(.04, .78, .05, e, 0, .3, 'grey') for e in (-.8, 0, .8)]))
    return 1.5, 0.0


def turret24f(b, g):
    """The same with her men's floats lashed on its roof, eight of them in two rows: the superfiring pair."""
    t = turret24(b, g); [us.raft_flat(b, x, 3.35+.28, z, 1.4, 2.5, .18) for x in (-3.9, -1.3, 1.3, 3.9) for z in (-3.0, -6.0)]; return t


def turret18(b, g):
    """The Oregon's 18-inch/48 twin: narrow in the face and widest abreast its trunnions, tall, its rear cut off square, two ladders up its face, a hooded sight either side."""
    h = House(b, [(-9.1, 4.3), (.85, 5.72), (5.7, 3.12)], 5.7, 4.75, 3.45, under=1.7, point=.75, bow=True); ringplate(b, 6.05); H = h.H
    h.dress(straps=(-6.0, -2.8, 2.6), rungs=(-6.9, -.6), floats=((-4.4, 1.75),), sights=((.9, 2.35), (2.1, 1.5)), doors=(-8.0,), hatches=((2.0, -3.4), (3.0, -7.2)), vents=((3.2, -5.6), (1.1, -8.4)), scopes=((1.75, 3.6), (3.6, .8), (4.3, -.9)), joints=(1.2, -2.2, -5.0, -7.9), arms=(-7.9, 2.35, 1.5))
    h.ports(g, (-1.75, 1.75), 1.56, 21.97, 1.3); v1 = (H-.3)/math.cos(h.lean)
    for x in (-.55, .55): [b.tube([h.front(x+e, .06, .1), h.front(x+e, v1, .1)], .02, 5, 'rail') for e in (-.17, .17)]; [b.rod(h.front(x-.17, .25+.31*k, .1), h.front(x+.17, .25+.31*k, .1), .013, 4, 'rail') for k in range(int((v1-.3)/.31))]
    b.box(1.2, .36, 1.0, 0, H+.22, .4, .06, 'grey'); b.cube(.66, .13, .02, 0, H+.28, .91, 'glass'); [us.raft_flat(b, q*1.35, H+.28, -5.2, 1.4, 2.5, .18) for q in (1, -1)]; return 1.56, 0.0


def turret18t(b, g): return turret18(b, g)
KINDS = {'t610q': (turret24, 4), 't610qf': (turret24f, 4), 't457t': (turret18, 2), **{k: uf.KINDS[k] for k in ('s54f', 'bof4', 'oer1', 'oer2')}}


# ---- below her waterline ----------------------------------------------------------------------------------------------------------------------------------------------------
def underwater(out, L, g, k=1.0):
    """Her two deep fins with a shaft out of the end of each, the outer pair of shafts on their struts, two rudders behind the inner screws."""
    K = P('Keel'); K.crease = 40; out.append(K); zz = [-54, -60, -66, -70, -75, -80, -86, -92, -97, -101, -104.4, -106.6, -108.2, -109.4]; xs = table([(-109.4, 4.3), (-100, 4.5), (-86, 4.9), (-66, 5.4), (-54, 5.7)])
    foot = table([(-109.4, -6.9), (-108.2, -9.6), (-106.6, -11.2), (-104.4, -11.9), (-100, -12.05), (-72, -12.05), (-60, -11.9), (-54, -11.4)]); wt = table([(-109.4, .3), (-104, .95), (-92, 1.9), (-80, 2.4), (-66, 2.6), (-54, 1.6)]); wb = table([(-109.4, .14), (-104, .34), (-92, .8), (-80, 1.3), (-66, 1.8), (-54, .8)]); up = lambda z: L.y(L.k(L.f(z)))+1.7
    for sg in (1, -1):
        skeg(K, L, lambda z: xs(z)*k, [(z, g(foot(z)), up(z), wb(z), wt(z)) for z in zz], sg); x = sg*4.3*k; y = g(-8.6); K.lathe([(.2, 5.0), (.62, 3.0), (.74, .6), (.7, -1.2), (.52, -2.6), (.46, -2.9), (0, -2.9)], x, y, -109.6, 'z', 28, 'hull')
        a, b = Vector((sg*8.7*k, g(-7.3), -72)), Vector((sg*8.9*k, g(-7.9), -101.6)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .32, 18, 'hull'); K.tube([tuple(c(-72)+Vector((0, .7, 2))), tuple(c(-77)), tuple(c(-81)), tuple(c(-82.4))], .6, 20, 'hull')
        for z in (-99.0, -88.6):
            q = c(z); K.tube([tuple(q-u*1.3), tuple(q-u*1.0), tuple(q+u*1.0), tuple(q+u*1.3)], .6, 20, 'hull')
            for X in (5.0, 10.6): e = Vector((sg*X*k, 0, z+.3)); e.y = next((v for v in [q.y+.05*i for i in range(400)] if L.half(e.z, v) > X*k), q.y+3)+.25; foil(K, q, e, 1.5, .22)
        rudder(K, [(g(-10.7), -116.6), (g(-7), -116.0), (g(-3.4), -115.6)], [(g(-10.7), -121.2), (g(-7), -122.6), (g(-3.0), -123.4)], 1.0, x=sg*4.3*k); K.lathe([(.62, -2.6), (.62, .3)], sg*4.3*k, g(-1.9), -118.3, 'y', 22, 'hull')
    bilge_keel(K, L, -44, 46, y=lambda z: g(-10.0), d=1.1)


# ---- her superstructure deck ----------------------------------------------------------------------------------------------------------------------------------------------------
def house1(out, MD, runs, seats, lip, name='Superstructure'):
    """The long low house her five-inch stand on. `runs`: its port half, aft to forward; `lip`: the deck over it; `seats`: her upper five-inch."""
    A = P(name); out.append(A); A.prism(M(runs), lambda x, z: MD(x, z)-.06, L1-.1, 'grey', top=False, bottom=False); deck_plate(A, M(lip), L1, .12); W = Wall(A, runs, L1-2.42, L1-.12); n = 0
    for a, b in zip(runs, runs[1:]):
        l = math.dist(a, b)
        if abs(a[0]-b[0]) < .8 and l > 5:
            for q in range(max(1, int(l/9))): z = lerp(a[1], b[1], (q+.5)/max(1, int(l/9))); W.door(W.z(z+(.7 if q % 2 else -.7)))
    W.fill(24, ('pipes', 'hose', 'jbox', 'stow', 'spares', 'lamp', 'buoy', 'duct'), .35, .7); W.ports(1.35, 2.0, .17); W.plates(2.2); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(runs)], .05, 5, 'grey')
    for sg in (1, -1):
        for x, z in seats: bb.ring_(A, sg*x, L1-.02, z)
        for a, b in zip(lip, lip[1:]):                                                 # the brackets where her deck stands out past its walls
            if abs(a[0]-b[0]) < .3 and abs(a[1]-b[1]) > 3:
                for i in range(1, int(abs(a[1]-b[1])/2.4)+1): z = a[1]+(b[1]-a[1])*i/(int(abs(a[1]-b[1])/2.4)+1); w = next((lerp(c[0], d[0], (z-c[1])/(d[1]-c[1])) for c, d in zip(runs, runs[1:]) if d[1] > c[1] and c[1] <= z <= d[1]), a[0]); knee(A, (sg*w, z), (sg*(a[0]-.02), z), L1-.12, min(1.4, .5+(a[0]-w)*.35), .05, a[0]-w > 1) if a[0]-w > .25 else None
    return A


def gallery(A, sg, x0, x1, z0, z1, y, guns, h=1.2, kn=2.4, foot=True, kind=True):
    """A splinter-screened gallery for a row of light guns, standing out from x0 to x1 on its knees; guns: their z."""
    deck_plate(A, side([(x0, z0), (x1-.3, z0), (x1, z0+.3), (x1, z1-.3), (x1-.3, z1), (x0, z1)], sg), y, .1); q = [(x0+.7, z0+.05), (x1-.35, z0+.05), (x1-.05, z0+.35), (x1-.05, z1-.35), (x1-.35, z1-.05), (x0+.7, z1-.05)]; screen(A, side(q, sg), y-.1, y+h, every=1.0)
    n = max(2, round((z1-z0)/kn))
    if foot: [knee(A, (sg*x0, lerp(z0+.25, z1-.25, i/n)), (sg*(x1-.08), lerp(z0+.25, z1-.25, i/n)), y-.1, min(2.0, .5+.36*(x1-x0)), .06, True) for i in range(n+1)]
    for z in guns: oerlikon_seat(A, sg*lerp(x0, x1, .62) if kind is True else sg*kind, y, z)
    for a, b in zip(guns, guns[1:]): put(A, T(sg*(x1-.34), y+.02, (a+b)/2) @ RY(sg*pi/2), lambda p: (p.box(1.1, .8, .42, 0, .42, 0, .03, 'grey'), p.box(1.14, .05, .46, 0, .84, 0, .01, 'grey')))


def post(A, x, y0, y1, z, r=.1): pillar(A, x, y0, y1, z, r)


# ---- the block under her bridge ---------------------------------------------------------------------------------------------------------------------------------------------------
B2 = [(2.45, 8.9), (2.45, 20.1), (6.9, 20.2), (6.9, 31.0), (8.3, 32.3), (8.3, 35.2), (5.0, 40.2)]
NS = nose(3.3, 41.0, 45.3, 10)
D3 = [(2.45, 13.4), (6.9, 13.4), (7.1, 13.7), (7.1, 31.0), (8.4, 32.2), (8.4, 35.3), (5.1, 40.3)]
QF = [(6.85, 33.35, L3+.34, .9), (6.9, 27.4, L4+.2, 1.4)]                                      # her forward quads: x, z, floor, bearing


def fore_house(out):
    A = P('Bridge_Block'); out.append(A); o = B2+[(3.3, 40.9)]+NS; A.prism(M(o), L1-.02, L3-.1, 'grey', top=False, bottom=False); W = Wall(A, B2, L1, L3-.12); W.door(W.z(22.0), W.z(29.6), W.z(37.6), W.z(16.4)); W.ladder(W.z(25.4)); W.put(W.z(33.8), L1+1.8, hung_float, 1.5, 2.6, w=2.8)
    W.fill(41, ('stow', 'pipes', 'hose', 'jbox', 'spares', 'duct', 'lamp'), .3, .8); W.ports(1.4, 2.1, .17); W.ports(3.4, 2.1, .17); W.plates(2.4)
    A.tube([(x*1.004, L2+.1, z+.01) for x, z in o], .03, 5, 'grey'); A.tube([(-x*1.004, L2+.1, z+.01) for x, z in o], .03, 5, 'grey')
    deck_plate(A, M(D3+[(3.4, 41.0)]+[(x*1.04, z+.08) for x, z in NS]), L3, .12)
    for i, sg in enumerate((1, -1)):
        x, z, v, _ = QF[0]; quad_pit(A, sg*x, z, v, 2.76, (-pi/2, D(44)), base=L3-.75, n=9, knees=(.5, 1.0, 1.57, 2.1, 2.6)); g = [(7.0, 21.3), (7.0, 30.4)]; lines_on(A, side([(7.0, 21.2), (7.0, 30.3)], sg), L3, every=1.5); lines_on(A, side([(8.2, 35.5), (5.0, 40.3), (3.5, 41.0)], sg), L3, every=1.3)
        gallery(A, sg, 6.95, 8.75, 14.2, 20.9, L3+.02, (19.2, 16.0), kind=7.3); [post(A, sg*x_, L1, L3-.12, z_) for x_, z_ in ((6.6, 14.0), (6.6, 17.2))]; [A.beam((sg*2.5, L3-.24, z_), (sg*7.0, L3-.24, z_), .1, .24, 'grey') for z_ in (13.8, 15.4, 17.0, 18.6)]
        stair(A, (sg*4.7, L1, 11.0), (sg*4.7, L3, 13.45), .7); flagbag(A, sg*4.2, L3, 38.0, 1.9); signal12(A, sg*4.6, L3, 39.4, sg*.8, 1.25); ready_box(A, sg*5.6, L3, 30.0, 1.2, .85, .5, sg*pi/2); mushroom(A, sg*4.2, L3, 23.6, .34, .9); us.hosereel(A, sg*3.4, L3, 26.4, sg*pi/2, .4, .7)
        raft_flat(A, sg*9.6, L1+.3, 29.0, 1.5, 2.6, .19); raft_flat(A, sg*9.4, L1+.3, 37.6, 1.5, 2.6, .19); [mushroom(A, sg*x_, L1, z_, r, h) for x_, z_, r, h in ((9.4, 41.0, .5, 1.1), (4.6, 47.0, .42, 1.0), (9.2, 24.4, .4, 1.0))]


H4 = [(2.35, 8.6), (2.35, 36.9)]
def long_house(out):
    """The narrow house from her fore funnel to her bridge, the gallery half way up it, its roof on beams."""
    A = P('Long_House'); out.append(A); A.prism(M(H4), L3-.02, L5-.1, 'grey', top=False, bottom=False); W = Wall(A, H4, L3, L4-.1); W.door(W.z(12.2), W.z(22.4), W.z(32.0)); W.fill(43, ('stow', 'pipes', 'hose', 'jbox', 'spares', 'lamp', 'buoy'), .35, .7); W.ports(1.35, 1.9, .16); W.plates(2.0)
    V = Wall(A, H4, L4, L5-.1); V.door(V.z(14.8), V.z(24.6), V.z(34.2)); V.fill(47, ('stow', 'pipes', 'hose', 'jbox', 'spares', 'lamp'), .35, .7); V.ports(1.35, 1.9, .16); V.plates(2.0)
    roof = [(4.35, 7.6), (4.35, 36.8)]; deck_plate(A, M(roof), L5, .1)
    for sg in (1, -1):
        deck_plate(A, side([(2.3, 8.6), (4.7, 8.6), (4.95, 8.9), (4.95, 36.9), (2.3, 36.9)], sg), L4, .08); [knee(A, (sg*2.35, z), (sg*4.9, z), L4-.08, 1.0, .05, True) for z in [9.4+2.35*i for i in range(12)]]
        lines_on(A, side([(4.88, 8.8), (4.88, 24.2)], sg), L4, every=1.5); lines_on(A, side([(4.88, 30.6), (4.88, 36.6)], sg), L4, every=1.5); [A.beam((sg*2.36, L5-.2, z), (sg*4.3, L5-.2, z), .06, .2, 'grey') for z in [8.2+1.3*i for i in range(22)]]
        x, z, v, _ = QF[1]; quad_pit(A, sg*x, z, v, 2.76, (-pi/2, D(44)), n=9, knees=(.5, 1.0, 1.57, 2.1, 2.6)); A.lathe([(.9, L3), (.9, v-.6), (1.6, v-.12)], sg*x, 0, z, 'y', 30, 'grey'); [A.beam((sg*4.9, v-.22, z+e), (sg*6.2, v-.22, z+e), .1, .22, 'grey') for e in (-1.4, 1.4)]
        lines_on(A, side([(4.28, 36.6), (4.28, 14.8)], sg), L5, every=1.5); stair(A, (sg*3.7, L3, 9.4), (sg*3.7, L4, 11.6), .6)
        # what stands about on the long roof
        signal12(A, sg*3.6, L5, 31.0, sg*pi/2, 1.25); [us.mushroom(A, sg*3.3, L5, z, .3, .8) for z in (27.8, 18.4)]; A.locker(sg*3.7, L5, 28.8, 1.6, .95, .55, sg*pi/2, 'grey'); A.locker(sg*3.7, L5, 16.6, 1.4, .95, .55, sg*pi/2, 'grey'); put(A, T(sg*3.5, L5, 25.9), lambda p: (p.lathe([(.3, 0), (.24, .1), (.09, .7), (.09, 1.5), (0, 1.5)], 0, 0, 0, 'y', 16, 'grey'), p.ring(.42, .05, 0, 1.95, 0, 'z', 24, 8, 'grey')))
        [whip9(A, sg*4.25, L5, z, 8.5) for z in (35.8, 13.2)]


# ---- her bridge, round the head of the conning tower ---------------------------------------------------------------------------------------------------------------------------------
PH = [(5.2, 36.85), (5.6, 40.4), (4.6, 43.7), (2.2, 45.9)]; CZ = 41.4


def bridge(out):
    B = P('Bridge'); out.append(B); full = PH+[(-x, z) for x, z in reversed(PH)]; ln = Line(full); y0 = L4-.05; h = .92; sill = L4+1.12
    deck_plate(B, M(PH), y0+.02, .14); B.wall([(2.3, 36.85)]+full+[(-2.3, 36.85)], y0-.12, sill-.03, .06); framed(B, ln, sill, h, .8, mull=.1, visor=.24, wipe=2); B.wall([(2.3, 36.85)]+full+[(-2.3, 36.85)], sill+h, L5-.06, .06); [B.wall(q, sill-.06, L5-.1, .06) for q in ([(2.3, 36.85), (5.2, 36.85)], [(-5.2, 36.85), (-2.3, 36.85)])]
    B.prism([(x*.94, 36.95+(z-36.85)*.965) for x, z in full], y0+.03, y0+.05, 'dark', bottom=False)
    lip = [(x*1.03, 36.8+(z-36.85)*1.02) for x, z in PH]; deck_plate(B, M(lip), L5+.005, .12); o = [(x*1.015, 36.85+(z-36.85)*1.01) for x, z in full]; screen(B, o, L5-.1, L5+1.5, every=.9); ln2 = Line(o)
    # the deflector that throws the wind up over the heads of the people on her open bridge
    n = 30; q = [ln2.at(ln2.L*lerp(.12, .88, i/n)) for i in range(n+1)]; nn = []
    for i in range(n+1): a, b = q[max(0, i-1)], q[min(n, i+1)]; d = Vector((b[0]-a[0], 0, b[1]-a[1])).normalized(); m = Vector((d.z, 0, -d.x)); nn.append(m if m.dot(Vector((q[i][0], 0, q[i][1]-39))) > 0 else -m)
    for i in range(0, n, 2): p, m = q[i], nn[i]; B.beam((p[0]+m.x*.03, L5+1.05, p[1]+m.z*.03), (p[0]+m.x*.4, L5+1.52, p[1]+m.z*.4), .04, .05, 'grey')
    B.tube([(p[0]+m.x*.42, L5+1.54, p[1]+m.z*.42) for p, m in zip(q, nn)], .04, 5, 'grey')
    for a, b, m, k in zip(q, q[1:], nn, nn[1:]): B.add([(a[0]+m.x*.05, L5+1.08, a[1]+m.z*.05), (b[0]+k.x*.05, L5+1.08, b[1]+k.z*.05), (b[0]+k.x*.42, L5+1.54, b[1]+k.z*.42), (a[0]+m.x*.42, L5+1.54, a[1]+m.z*.42)], [(0, 1, 2, 3)], 'grey'); B.add([(a[0]+m.x*.05, L5+1.05, a[1]+m.z*.05), (b[0]+k.x*.05, L5+1.05, b[1]+k.z*.05), (b[0]+k.x*.42, L5+1.51, b[1]+k.z*.42), (a[0]+m.x*.42, L5+1.51, a[1]+m.z*.42)], [(3, 2, 1, 0)], 'grey')
    for t in (.1, .26, .42, .58, .74, .9): put(B, ln.frame(ln.L*t, L4+.5, .03), lid, .5, .36, .05, ((1, 0),), -1)
    for sg in (1, -1):
        [knee(B, (sg*x0, z), (sg*x1, z), y0-.12, d, .06, True) for z, x0, x1, d in ((37.4, 2.4, 5.1, 1.2), (39.0, 3.4, 5.3, 1.1), (40.6, 3.4, 5.4, 1.1))]; [knee(B, (sg*a, 44.6-a*.25), (sg*a*1.3, 45.6-a*.35), y0-.12, .8, .06, False) for a in (.9, 2.2)]
        pelorus(B, sg*4.6, L5, 41.0); lookout(B, sg*4.9, L5, 39.4, sg*pi/2); lookout(B, sg*3.4, L5, 43.9, sg*.6); signal12(B, sg*4.5, L5, 37.7, sg*pi/2, 1.25); B.locker(sg*3.4, L5, 37.4, 1.4, .8, .4, pi, 'grey'); [B.tube([(sg*(1.3+.14*k), L5, 44.5), (sg*(1.3+.14*k), L5+1.05, 44.5), (sg*(1.3+.14*k), L5+1.18, 44.62)], .03, 6, 'brass') for k in (0, 1)]; put(B, T(sg*5.44, L5+.75, 38.6) @ RY(sg*pi/2), lambda p: (p.lathe([(.05, -.25), (.05, .25)], 0, 0, .08, 'x', 8, 'grey'), p.box(1.6, .3, .26, 0, 0, .2, .04, 'grey')))
    C = P('Conning_Tower'); out.append(C); lv = [(L3-.1, 2.85, 2.75), (L5, 2.85, 2.75), (19.5, 2.85, 2.75), (19.86, 2.78, 2.68), (19.9, 2.6, 2.5), (19.91, 1.9, 1.8)]; bb.oval_tower(C, CZ, lv, [(L5-.1, 2.85, 2.75)], 19.9, .92, 56, ()); bb.armour_dress(C, CZ, lv[:-1], (L5+.3,), .92, (40, 86, 132, 178), (112,))
    C.lathe([(1.0, 0), (1.0, .4), (.92, .48), (0, .5)], 0, 19.9, CZ-.6, 'y', 30, 'grey'); [put(C, T(x, 19.91, z) @ RX(-pi/2), lid, .7, .7, .09, ((1, .15), (1, -.15)), -1) for x, z in ((1.6, CZ-.5), (-1.6, CZ-.5), (0, CZ+1.9))]; C.rail([(2.5*math.cos(t), 19.9, CZ+2.4*math.sin(t)) for t in [lerp(pi*.92, pi*2.08, i/16) for i in range(17)]], .85, 2, 1.1)
    A = P('Forward_Director'); out.append(A); tube_house(A, 33.4, L5, 20.75, 1.5, rings=(L5+.6, L5+1.9), door=pi-.5, rungs=2.2, ports_=((.9, L5+1.4), (-.9, L5+1.4))); mk37f(A, 0, 20.75, 33.4, 12, 1)


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
TZ = 22.7; TG, TT = 32.75, 36.7


def tower(out, old=True):
    B = P('Tower'); out.append(B)
    def ring(v, w, zf, za, c=.5): return [(x, v, z) for x, z in M([(w*.84-c*.6, za), (w*.84, za+c), (w, zf-c), (w-c, zf)])]
    A_ = [(L5, 2.14, 25.75, 19.5), (22.5, 1.98, 25.55, 19.95), (27.6, 1.8, 25.35, 20.45), (TG, 1.66, 25.15, 20.9)]; B.loft([ring(*q) for q in A_], 'grey', caps=False); f = [table([(q[0], q[k]) for q in A_]) for k in (1, 2, 3)]
    for v in (L5+.1, 19.9, 22.2, 24.6, 27.0, 29.4, 31.6): B.tube([(x*1.004, y_, TZ+(z-TZ)*1.004) for x, y_, z in ring(v, f[0](v), f[1](v), f[2](v))], .022, 4, 'grey', closed=True)
    W_ = lambda v, z: f[0](v)*lerp(.84, 1, max(0, min(1, (z-f[2](v)-.5)/(f[1](v)-f[2](v)-1.0))))
    for sg in (1, -1):
        for z in (24.0, 22.6, 21.2):
            for v0, v1 in ((L5+.2, 22.1), (22.3, 26.9), (27.1, 32.6)): B.beam((sg*(W_(v0, z)+.006), v0, z), (sg*(W_(v1, z)+.006), v1, z), .012, .12, 'grey'); [put(B, T(sg*(W_(lerp(v0, v1, k/7), z)+.012), lerp(v0, v1, k/7), z+e) @ RY(sg*pi/2), stud, 0, 0, 0) for k in range(1, 7) for e in (-.035, .035)]
        for v, zz in ((19.4, (24.4, 21.8)), (24.0, (24.2, 21.6)), (28.6, (24.0, 22.0)), (31.0, (23.8,))): [put(B, T(sg*(W_(v, z)+.004), v, z) @ RY(sg*pi/2), P.port, 0, 0, 0, "z+", .15) for z in zz]
        for v, z in ((21.0, 23.4), (26.2, 22.0), (30.0, 22.6)): put(B, T(sg*W_(v, z), v, z) @ RY(sg*pi/2), jboxes, 3, int(v))
        cage(B, T(sg*1.94, 0, 21.0) @ RY(sg*pi/2) @ RX(.03), L5+.3, 32.4); steam(B, [(sg*2.02, L5+.2, 20.0), (sg*1.76, 25, 20.5), (sg*1.56, 31.9, 21.1)], .07, .3, 1.6, sec=7); [B.tube([(sg*(W_(v, 24.7)+.05), v, 24.7-.1*(v-18)/14*3+e) for v in (L5+.2, 23, 28, 32.4)], .03, 5, 'dark') for e in (0, .12)]
        put(B, T(sg*2.02, L5+.12, 22.9) @ RY(sg*pi/2), P.door, 0, 0, 0, 'z+', .66, 1.55)
        # a searchlight's stage and a lookout's on each flank, half way up
        q = side([(1.6, 20.6), (3.3, 20.9), (3.95, 21.9), (3.95, 22.9), (3.3, 23.9), (1.7, 24.2)], sg); deck_plate(B, q, 23.4, .09, 'dark'); lines_on(B, side([(1.9, 20.72), (3.26, 21.0), (3.86, 21.95), (3.86, 22.85), (3.26, 23.8), (1.95, 24.1)], sg), 23.4, every=1.1); [knee(B, (sg*1.9, z), (sg*3.8, z), 23.31, 1.5, .06, True) for z in (21.6, 23.1)]; LAMPS.append((sg*3.0, 23.42, 22.4, sg))
        q = side([(1.5, 23.4), (2.9, 23.6), (2.9, 24.9), (1.5, 25.2)], sg); deck_plate(B, q, 29.0, .07, 'dark'); lines_on(B, side([(1.7, 23.45), (2.84, 23.65), (2.84, 24.85), (1.6, 25.15)], sg), 29.0, every=1.0); knee(B, (sg*1.7, 24.2), (sg*2.8, 24.2), 28.93, .9, .05); lookout(B, sg*2.3, 29.0, 24.3, sg*pi/2)
    # her face: a stage for her range light and bell, windows of her sea cabin
    deck_plate(B, M([(1.2, 25.2), (1.2, 26.7), (.8, 27.1)]), 27.2, .07, 'dark'); lines_on(B, M([(1.15, 25.4), (1.15, 26.65), (.78, 27.0)]), 27.2, every=1.0); [knee(B, (s*.9, 25.3), (s*.9, 26.8), 27.13, 1.0, .05) for s in (1, -1)]; B.door(0, 27.3, 25.38, 'z+', .62, 1.5); lookout(B, 0, 27.2, 26.4, 0); B.door(.0, L5+.12, 25.74, 'z+', .66, 1.55); [B.port(s*.85, 21.6, 25.6, 'z+', .15) for s in (1, -1)]
    B.tube([(0, 25.0, 25.4), (0, 25.0, 25.95)], .03, 5, 'grey'); B.lathe([(.05, 0), (.1, -.05), (.15, -.3), (.22, -.42), (.2, -.42)], 0, 24.95, 25.95, 'y', 16, 'brass')
    # the air defence station: a broad screened walk all round, brought to a point aft where her mast goes by
    g = [(1.5, 17.7), (3.1, 18.0), (4.0, 20.6), (4.1, 24.0), (3.3, 26.3), (1.6, 27.4)]; deck_plate(B, M(g), TG, .14); q = [(x*.985, TZ+(z-TZ)*.985) for x, z in M(g)]; screen(B, q, TG-.12, TG+1.4, every=.95, closed=True, deflect=False)
    for sg in (1, -1): [knee(B, (sg*1.7, z), (sg*w, z), TG-.14, 1.4, .07, True) for z, w in ((19.0, 3.3), (21.0, 3.95), (23.0, 4.0), (25.0, 3.7))]
    [knee(B, (x, 25.2), (x*.9, 27.2), TG-.14, 1.3, .06, True) for x in (-.8, .8)]; L_ = Line([p for p in q])
    for t in (.12, .24, .36, .5, .64, .76, .88): x, z = L_.at(L_.L*t); a = math.atan2(x, z-TZ); lookout(B, x*.86, TG, TZ+(z-TZ)*.86, a)
    for sg in (1, -1): [B.tube([(sg*(1.0+.14*k), TG, 26.4), (sg*(1.0+.14*k), TG+1.05, 26.4), (sg*(1.0+.14*k), TG+1.18, 26.52)], .03, 6, 'brass') for k in (0, 1)]; B.locker(sg*2.4, TG, 19.4, 1.2, .8, .4, sg*pi/2, 'grey')
    bb.tower(B, [(TG-.02, 1.72, TZ), (TG+.5, 1.66, TZ), (TT-.3, 1.4, TZ), (TT, 1.55, TZ), (TT+.05, 1.55, TZ)]); B.door(0, TG+.12, TZ-1.66, 'z-', .62, 1.5); B.port(0, TG+2.2, TZ+1.55, 'z+', .13); [B.tube([(r*math.cos(t), v, TZ+r*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]], .024, 4, 'grey', closed=True) for v, r in ((TG+1.6, 1.58), (TG+2.9, 1.47))]
    o = ring_of(0, TZ, 2.15, n=30); deck_plate(B, o, TT-.02, .08, 'dark'); lines_on(B, [(x*.97, TZ+(z-TZ)*.97) for x, z in o+[o[0]]], TT-.02, h=.9, every=1.2); mk38f(B, 0, TT+.05, TZ)
    [(B.beam((s*3.9, TG+1.1, 24.2), (s*4.9, TG+1.5, 24.6), .1, .12, 'grey'), B.box(.5, .7, .12, s*5.0, TG+1.75, 24.65, .03, 'grey'), whip9(B, s*3.9, TG+1.3, 20.2, 5.4)) for s in (1, -1)]


# ---- her funnels ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnel(out, name, z0, z1, w, y0, y1, up, fd=1):
    """A funnel: its casing pointed aft, the collar that flares out round its head, the raked struts from it to the gallery, the hood over the uptakes."""
    p = P(name); out.append(p); pl = tear(z0, z1, w, 18, .5, .8); o = M(pl); casing(p, o, y0-.02, y1, 1.45, [lerp(y0, y1, k/6) for k in range(1, 6)]); c = (z0+z1)/2; big = lambda k, d=0: [(x*k, c+(z-c)*(1+(k-1)*w/(z1-z0)*2)) for x, z in o]
    p.loft([[(x, y1-.05, z) for x, z in big(1.0)], [(x, y1+.42, z) for x, z in big(1.24)], [(x, y1+.5, z) for x, z in big(1.24)], [(x, y1+.52, z) for x, z in big(1.0)]], 'grey', caps=False); p.tube([(x, y1+.46, z) for x, z in big(1.245)], .04, 5, 'grey', closed=True)
    a, b, d = big(1.2), big(1.02), big(1.46); gy = y1+1.15; p.prism(big(.96), y1+.4, gy+.3, 'grey', bottom=False, top=False)
    for i in range(1, len(o)-1, 3): p.beam((a[i][0], y1+.5, a[i][1]), (d[i][0]*.97, gy-.05, d[i][1]), .05, .08, 'grey')
    n = len(o); p.add([(x, gy, z) for x, z in d]+[(x, gy, z) for x, z in big(1.0)], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'dark'); p.add([(x, gy-.07, z) for x, z in d]+[(x, gy-.07, z) for x, z in big(1.0)], [(i, (i+1) % n, n+(i+1) % n, n+i)[::-1] for i in range(n)], 'dark'); p.tube([(x, gy-.035, z) for x, z in d], .05, 5, 'grey', closed=True); lines_on(p, [(x*.985, c+(z-c)*.985) for x, z in d+[d[0]]][::2]+[(d[0][0]*.985, c+(d[0][1]-c)*.985)], gy, h=.95, every=1.4)
    z_ = lambda t: lerp(z0, z1, t); top = bb.smoke_cap(p, z0-.12, z1+.12, w*1.03, gy+.25, (gy+1.0, gy+up), z_(.72), z_(.42), w*.6, (z1-z0)*.26)
    Wd = lambda z: next((lerp(q[0], r[0], (z-q[1])/max(1e-9, r[1]-q[1])) for q, r in zip(pl, pl[1:]) if q[1] <= z <= r[1]), 0.0)
    for sg in (1, -1):
        for t, r, e in ((.3, .13, .9), (.36, .1, .4), (.62, .08, .2)): z = z_(t); x = Wd(z)+r+.06; steam(p, [(sg*x, y0+.2, z), (sg*x, y1-.4, z), (sg*(x+.62), y1+.4, z), (sg*(x+.62), gy+1.2+e, z)], r, .4, 2.0, sec=9)
        [put(p, T(sg*(Wd(z_(t))+.02), y0+(y1-y0)*.34, z_(t)) @ RY(sg*pi/2), louvre, 1.3, 1.9, 9) for t in (.44, .62)]; put(p, T(sg*(Wd(z_(.76))+.0), y0+.12, z_(.76)) @ RY(sg*(pi/2-.35)), P.door, 0, 0, 0, 'z+', .66, 1.55); cage(p, T(sg*(Wd(z_(.54))+.0), 0, z_(.54)) @ RY(sg*pi/2), y0+.3, y1-.1, hoops=False)
        whip9(p, sg*w*1.3, gy, z_(.6), 6.0)
    p.rungs(0, y0+.4, y1-.1, z1, 'z+', .42, .34, .13); [p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], s*.45, y1-1.72, z1+.5, 'y', 14, 'brass') for s in (1, -1)]; p.box(1.5, .06, .8, 0, y1-1.75, z1+.42, .015, 'grey'); knee(p, (0, z1), (0, z1+.8), y1-1.78, .7, .05)
    return p, top, Wd


def side_directors(out, z=12.2, x=5.15):
    """Her side directors, each on a four-legged lattice beside her fore funnel, two sights in their pits on the stage about its foot."""
    A = P('Side_Directors'); out.append(A)
    for sg in (1, -1):
        A.push(T(sg*x, 0, 0)); uv.lattice(A, (1.35, 1.6), (1.35, 1.6), L1, L5-.1, 4, .11, z); A.pop(); A.box(2.6, 2.5, 3.0, sg*x, L1+1.24, z, .04, 'grey'); put(A, T(sg*(x+1.31), L1+.12, z) @ RY(sg*pi/2), P.door, 0, 0, 0, 'z+', .66, 1.5)
        q = [(x-2.4, z-3.4), (x-.2, z-4.5), (x+1.2, z-4.3), (x+2.1, z-2.6), (x+2.1, z+2.6), (x+1.2, z+4.3), (x-.2, z+4.5), (x-.8, z+2.4)]; deck_plate(A, side(q, sg), L5+.01, .12)
        for e in (-3.2, 3.2): pit(A, sg*(x+.55), L5+.02, z+e, sg*pi/2, 1.06, 1.15, .9)
        lines_on(A, side([(x+2.0, z-2.2), (x+2.0, z+2.2)], sg), L5, every=1.2); [knee(A, (sg*(x+1.3), z+e), (sg*(x+2.05), z+e), L5-.1, .8, .05) for e in (-1.5, 1.5)]
        tube_house(A, z, L5, 20.4, 1.38, rings=(L5+.5, L5+1.9), door=sg*-2.2, rungs=sg*.9, x=sg*x); mk37f(A, sg*x, 20.4, z, 12, sg)


# ---- between her funnels --------------------------------------------------------------------------------------------------------------------------------------------------------------------
QW = [(6.0, 5.55, L2+.12, 1.3), (6.1, -.45, 12.9, pi/2), (6.0, -6.1, L2+.12, 1.8)]
def waist(out):
    A = P('Waist_House'); out.append(A)
    for sg in (1, -1):
        o = side([(2.75, -8.6), (8.0, -8.6), (8.4, -8.2), (8.4, 8.4), (8.0, 8.8), (2.75, 8.8)], sg); A.prism(o, L1-.02, L2-.1, 'grey', top=False, bottom=False); g = side([(2.7, -8.75), (8.55, -8.75), (8.55, 8.95), (2.7, 8.95)], sg); deck_plate(A, g, L2, .1)
        for i, (x, z, v, _) in enumerate(QW): quad_pit(A, sg*x, z, v, 2.74, (-pi/2, D(44)), base=L2-.02 if i != 1 else None, n=8, h=1.42, knees=(0, .8, 1.57, 2.3, pi) if i == 1 else ())
        A.lathe([(2.05, L2), (2.05, 11.6), (2.68, 12.8)], sg*6.1, 0, -.45, 'y', 40, 'grey'); put(A, T(sg*6.1, L2+.1, -.45) @ RY(sg*.9), P.door, 0, 0, 2.04, 'z+', .62, 1.45)
        gallery(A, sg, 8.4, 12.3, -2.1, 11.0, 9.3, (9.37, 6.13, 2.88, -.37), kind=11.1); [post(A, sg*11.9, 5.5, 9.2, z) for z in (-1.6, 2.6, 6.8, 10.6)]
        stair(A, (sg*3.6, L1, 11.2), (sg*3.6, L2, 9.0), .66)
        [mushroom(A, sg*3.3, L2, z, .32, .9) for z in (2.4, -3.2)]
    W = Wall(A, [(8.4, -8.2), (8.4, 8.4)], L1, L2-.1); W.door(W.z(-4.0), W.z(5.0)); W.fill(53, ('stow', 'pipes', 'hose', 'jbox', 'spares', 'lamp', 'duct'), .3, .7); W.ports(1.3, 2.0); W.plates(2.2)
    # the well between them: her fan rooms' casings, two sights on their tall drums, a pulling boat on its chocks
    for z in (4.6, -4.8): A.prism(M([(1.5, z-1.4), (1.5, z+1.4)]), L1-.02, L1+1.7, 'grey', bottom=False); [put(A, T(s*1.51, L1+.85, z) @ RY(s*pi/2), louvre, 2.0, 1.1, 7) for s in (1, -1)]
    for s, z in ((1, 1.2), (-1, 1.2), (1, -2.2), (-1, -2.2)): pit(A, s*1.55, 14.2, z, s*pi/2, 1.04, 1.15, 6.18)
    deck_plate(A, M([(.6, -2.4), (.6, 1.4)]), 14.2, .06, 'dark')


# ---- abaft her second funnel ----------------------------------------------------------------------------------------------------------------------------------------------------------------------
A1 = 10.72; AZ = -28.0; QA = [(4.6, -21.75, 12.95, 1.8), (4.72, -27.5, A1+.12, 2.3)]
H3 = [(2.3, -38.6), (2.3, -30.9), (5.1, -30.6), (6.4, -24.2), (6.4, -14.7), (2.4, -14.5)]


def after(out):
    A = P('After_House'); out.append(A); A.prism(M(H3[2:]), L1-.02, A1-.1, 'grey', top=False, bottom=False); W = Wall(A, H3[2:], L1, A1-.1); W.door(W.z(-28.6), W.z(-17.0)); W.fill(61, ('stow', 'pipes', 'hose', 'jbox', 'spares', 'duct', 'lamp'), .3, .8); W.ports(1.4, 2.0); W.plates(2.2); deck_plate(A, M([(5.25, -30.75), (6.55, -24.2), (6.55, -14.4), (2.6, -14.3)]), A1, .12)
    for sg in (1, -1):
        x, z, v, _ = QA[0]; quad_pit(A, sg*x, z, v, 2.72, (-pi/2-.7, D(44)), n=8, knees=(.4, 1.0, 1.57, 2.2)); A.lathe([(2.05, A1), (2.05, 11.7), (2.66, 12.85)], sg*x, 0, z, 'y', 40, 'grey'); x, z, v, _ = QA[1]; quad_pit(A, sg*x, z, v, 2.72, (-pi/2+.75, D(44)), base=A1-.7, n=8, knees=(.6, 1.2, 1.8, 2.4))
        lines_on(A, side([(6.45, -18.9), (6.45, -14.5), (3.0, -14.4)], sg), A1, every=1.3); stair(A, (sg*4.6, L1, -11.8), (sg*4.6, A1, -14.2), .66); ready_box(A, sg*5.4, A1, -16.4, 1.2, .85, .5, sg*pi/2); mushroom(A, sg*3.4, A1, -17.2, .34, .9)
    # the narrow house her after director stands on, its round screened platform
    C = P('After_Control'); out.append(C); C.prism(M(H3[:2]), L1-.02, L3-.1, 'grey', top=False, bottom=False); V = Wall(C, H3[:2], L1, L3-.1); V.door(V.z(-34.6)); V.fill(67, ('stow', 'pipes', 'hose', 'jbox', 'lamp'), .35, .7); V.ports(1.4, 1.9); V.ports(3.5, 1.9); V.plates(2.0); [C.port(s*1.2, L1+1.5, -38.6, 'z-', .16) for s in (1, -1)]; C.door(0, L1+.12, -38.6, 'z-', .68, 1.55)
    r = [(3.95*math.sin(t), -34.9-3.95*math.cos(t)) for t in [pi/2*i/9 for i in range(10)]]; r[0] = (0.0, r[0][1]); o = r+[(3.95, -32.4), (3.2, -30.6)]; deck_plate(C, M(o), L3, .12); q = [(x*.985, z) for x, z in M(o)]; screen(C, [(x, z) for x, z in q], L3-.1, L3+1.3, every=.95)
    for sg in (1, -1): [knee(C, (sg*2.3, z), (sg*3.9, z), L3-.12, 1.4, .06, True) for z in (-37.0, -35.2, -33.2)]; lookout(C, sg*3.0, L3, -36.8, pi-sg*.7); ready_box(C, sg*3.2, L3, -33.4, 1.0, .85, .45, sg*pi/2)
    tube_house(C, -34.1, L3, 17.0, 1.5, rings=(L3+.6, L3+2.2), door=.5, rungs=-.8, ports_=((pi-.8, L3+1.5), (pi+.8, L3+1.5))); mk37f(C, 0, 17.0, -34.1, 12, 1)
    # the after main battery director's tapered tower, the stage from it to her funnel
    D_ = P('After_Tower'); out.append(D_); at_ = plated_tower(D_, AZ, [(A1-.05, 1.78, -2.4, 2.6, .5), (15.4, 1.74, -2.3, 2.4, .5), (20.3, 1.42, -1.6, 1.6, .5), (20.6, 1.6, -1.75, 1.75, .5)], laps=(12.6, 14.4, 16.4, 18.4))
    for sg in (1, -1):
        cage(D_, T(sg*1.66, 0, AZ-1.0) @ RY(sg*pi/2) @ RX(.03), A1+.2, 20.2, hoops=False); [put(D_, T(sg*w, v, AZ+e) @ RY(sg*pi/2), P.port, 0, 0, 0, "z+", .15) for v, w, e in ((14.0, 1.77, 1.2), (16.8, 1.66, .6), (18.6, 1.55, -.2))]
        deck_plate(D_, side([(1.2, AZ+1.0), (3.6, AZ+1.2), (3.9, AZ+2.0), (3.9, AZ+4.4), (3.4, AZ+5.2), (.0, AZ+5.2), (.0, AZ+2.2), (1.2, AZ+2.1)], sg), 16.4, .1, 'dark'); pit(D_, sg*2.75, 16.42, AZ+3.5, sg*pi/2, 1.04, 1.15, .7); [D_.rod((sg*3.4, 16.3, AZ+z), (sg*1.7, 14.4, AZ+min(z, 2.2)), .07, 7, 'grey') for z in (1.6, 4.8)]; lines_on(D_, side([(.1, AZ+5.1), (1.6, AZ+5.1)], sg), 16.4, every=1.0)
        q = side([(1.0, AZ-1.9), (3.6, AZ-1.6), (4.3, AZ-.7), (4.3, AZ+.5), (1.0, AZ+.8)], sg); deck_plate(D_, q, 18.5, .1, 'dark'); lines_on(D_, side([(1.6, AZ-1.8), (3.55, AZ-1.55), (4.22, AZ-.7), (4.22, AZ+.45), (1.6, AZ+.72)], sg), 18.5, every=1.2); [knee(D_, (sg*1.6, AZ+e), (sg*4.1, AZ+e), 18.4, 1.6, .06, True) for e in (-1.0, .1)]; LAMPS.append((sg*3.2, 18.52, AZ-.55, sg))
    mk38f(D_, 0, 20.62, AZ, -1); D_.door(0, A1+.12, AZ+2.6, 'z+', .64, 1.5)


# ---- her masts, as the Tillman has them ----------------------------------------------------------------------------------------------------------------------------------------------------------
def masts(out, zf=17.0, za=-18.2):
    N = P('Foremast'); out.append(N); top = 41.6; pole_mast(N, L5, zf, top, .36, .22); [N.beam((s*.2, v, zf+.2), (s*.9, v, 20.0+(v-L5)*.09), .1, .16, 'grey') for v in (24.6, 30.0) for s in (1, -1)]; [N.tube([(s*.2, 35.0, zf), (s*1.5, TG+1.4, 18.0)], .09, 8, 'grey') for s in (1, -1)]
    crosstree(N, top, zf, -3.4, 1.7, 1.2, 3.0); us.radar_sk2(N, 0, top+.1, zf); t = 49.6; pole_mast(N, top, zf-1.9, t, .16, .09, False); us.radar_sg(N, 0, t, zf-1.9, 0); yard(N, 38.6, zf-.35, 7.4, .1); yard(N, 46.6, zf-2.0, 2.4, .05, False)
    X = P('Mainmast'); out.append(X); t = 37.0; pole_mast(X, A1, za, t, .42, .2); [X.beam((s*.24, v, za+.2), (s*.5, v, -16.4), .1, .16, 'grey') for v in (15.6, 20.6) for s in (1, -1)]; crosstree(X, t, za, -1.5, 1.7, 1.0, 2.0); radar_sc(X, 0, t+.1, za+.3, .5); pole_mast(X, t, za-1.0, t+4.8, .13, .08, False); us.radar_sg(X, 0, t+4.8, za-1.0, 2.6); yard(X, 33.6, za-.35, 6.2, .09)
    X.tube([(0, 31.0, za), (0, 31.6, za-4.4)], .07, 8, 'grey'); X.rod((0, 34, za), (0, 31.5, za-4.2), .014, 4, 'rail')
