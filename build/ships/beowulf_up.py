"""Steel Currents: Naval Battles. KMS Beowulf's upperworks (Remodeled), traced off the owner's five pictures of her: one camera each was solved for them together off
her masts, directors and ends, and the places and heights below were read through them. The plain wedge of a block before her bridge with a row of small square windows
under its roof, an armoured director on that; the flat-fronted tower that leans in as it goes up, two bridges across its foot, a lamp's round stage on its face, the
deep faceted foretop and the tall hood over it; a pole mast close abaft; ball directors on fat stalks; one broad funnel in a pale collar with its mouth raked aft,
lamps in scoops at its sides; the barrel-roofed hangar, a track on a drum before it; a tripod, an eight-sided house and the after director. Plain plate all through.
Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from scharnhorst_up import at_, deck_, plate_, rail_, stack, oval_, hoop, ladder, steps, ringbuoy, boom, launch, solid
from kurfurst_up import arc, box_
from hannover_up import both, M_, X_, beads, smooth, chest, reel, boxes, jalousie, pane as pane_
from raider_up import gig, chocks
from traced import glazed, body, plate3
P.port_mat = 'grey'

D0, D1, D2, D3 = 7.35, 10.5, 13.35, 15.25                               # the raised decks fore and aft, the long house's, the walk round her block, the block's roof
W1, W2, TF, TR = 17.8, 20.1, 28.65, 30.0                                # her two bridges, the floor and the rim of her foretop
FZ, FA, FB, FL = -.28, 2.72, 4.55, 18.95                                # her funnel: its middle, half broad, half long, the collar's height
ZM, ZF = -32.6, 15.3                                                    # her two masts
S2_ = (1, -1); LAMPS = []; MD = None; GUNS = {}                         # (beowulf.py hands over her weather deck and her guns)
_spot = wallspot
def wallspot(a, b, t):
    "a place on a wall of her port side and the bearing it faces: outward whichever way the wall was given"
    x, z, w = _spot(a, b, t); return (x, z, w) if math.sin(w) >= 0 else (x, z, w+pi)
def eye(p, x, y, z, w, r=.17):
    "a scuttle: a dark round light in a thin rim"
    p.push(T(x, y, z) @ RY(w)); p.lathe([(r, 0), (r, .02), (0, .02)], 0, 0, 0, 'z', 18, 'black'); p.ring(r+.012, .022, 0, 0, .012, 'z', 22, 5, 'grey'); p.pop()
def along(p, q, y, ts, r=.17):
    "scuttles along a wall, at shares of its length, both sides"
    for t in ts:
        x, z, w = wallspot(q[0], q[1], t); [eye(p, s*x, y, z, s*w, r) for s in S2_]
def cutter(p, x, y, z, L_=11.4, W_=2.9, H_=1.5):
    "one of her launches: white sides with a strake, a dark foot, brown decks; a round-topped cabin amidships, a rail round her foredeck, two cowls and a mast laid down"
    n, m = 24, 8
    def at(t, u): k = max(0, t); j = max(0, -t); return W_/2*(1-.98*k**2.5)*(1-.22*j**3)*(math.sin(pi/2*min(1, 1.05*u))**.6 if u else .03), lerp(.45*k**4, H_*(1+.3*k*k+.06*j*j), u), t*L_/2-.06*L_*(1-u)*k**3
    with p.at(T(x, y, z)):
        R = [[at(-1+2*i/n, j/m) for j in range(m+1)] for i in range(n+1)]; w = m+1; lo = 3
        for s in S2_:
            V = [(s*a, b, c) for r in R for a, b, c in r]; q = lambda i, j: (i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j)[::s]; p.add(V, [q(i, j) for i in range(n) for j in range(lo, m)], 'white'); p.add(V, [q(i, j) for i in range(n) for j in range(lo)], 'dark'); p.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .075, 7, 'lino'); p.tube([(s*(r[-3][0]+.012), r[-3][1], r[-3][2]) for r in R], .025, 5, 'white'); [eye(p, s*(at(t, .74)[0]+.01), at(t, .74)[1], at(t, .74)[2], s*(pi/2-.35*t*t*2), .1) for t in (.3, .62)]
        p.add(list(R[0])+[(-a, b, c) for a, b, c in R[0]], [(j+1, j, w+j, w+j+1) for j in range(m)], 'white'); D = [(s*r[-1][0], r[-1][1]-.03, r[-1][2]) for r in R for s in S2_]; p.add(D, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'lino')
        # the cabin, its roof rounded; the well abaft it under a low coaming
        a, b = -.14, .13; w0, w1 = at(a, 1)[0]*.74, at(b, 1)[0]*.72; S = lambda w_, z_: [(w_*math.copysign(abs(math.cos(t))**.55, math.cos(t)), H_*.93+1.02*math.sin(t)**.6 if 0 < t < pi else H_*.93, z_) for t in [pi*i/14 for i in range(15)]]; body(p, [S(w0, a*L_/2), S(w1, b*L_/2)], 'lino'); [p.box(.05, .34, .46, s*(lerp(w0, w1, v)-.01), H_+.5, lerp(a, b, v)*L_/2, .02, 'black') for s in S2_ for v in (.32, .72)]; [p.tube([(s*lerp(w0, w1, v)*.72, H_+1.02, lerp(a, b, v)*L_/2) for v in (.1, .9)], .02, 5, 'white') for s in S2_]
        q = mirror([(at(-.72, 1)[0]*.72, -.72*L_/2), (at(-.2, 1)[0]*.72, -.2*L_/2)]); p.wall(q+q[:1], H_*.95, H_+.2, .05, 'lino'); p.prism(q, H_*.95, H_+.02, 'dark')
        q = [(s*at(t, 1)[0]*.86, at(t, 1)[1], at(t, 1)[2]) for s, t in ((1, .3), (1, .5), (1, .68), (1, .8), (-1, .8), (-1, .68), (-1, .5), (-1, .3))]; p.tube([(q[0][0], q[0][1]+.05, q[0][2]-.3)]+[(a, b+.55, c) for a, b, c in q]+[(q[-1][0], q[-1][1]+.05, q[-1][2]-.3)], .025, 5, 'white'); [p.rod((a, b, c), (a, b+.55, c), .02, 5, 'white') for a, b, c in q]
        [(p.lathe([(.07, 0), (.07, .25), (.15, .32), (.16, .44), (.08, .5), (0, .5)], e, H_+.04, .2*L_/2, 'y', 14, 'white')) for e in (-.42, .42)]
def pane(p, x, y, z, w, a, b, disc=False): pane_(p, x, y, z, w, a, b, disc, 'black')
def wall(p, q, y0, y1, mat='grey', lid=False, foot=True):
    "a house's plain walls round a whole outline, an eased strip at the foot"
    p.prism(q, y0, y1, mat, bottom=False, top=lid)
    if foot: p.tube(at_(q, (lambda x, z: y0(x, z)+.1) if callable(y0) else y0+.05), .055, 6, 'dark' if callable(y0) else 'grey', closed=True)
def whole(q): return mirror([(0, q[0][1])]+q+[(0, q[-1][1])]) if abs(q[0][0]) > 1e-6 and abs(q[-1][0]) > 1e-6 else mirror(q)
def vent(p, a, b, t0, t1, y0, y1, n, s):
    "a bank of broad pale slats one over another, dark between, standing off a wall"
    x0, z0, w = wallspot(a, b, t0); x1, z1, _ = wallspot(a, b, t1); l = math.dist((x0, z0), (x1, z1)); h = y1-y0
    with p.at(T(s*(x0+x1)/2, (y0+y1)/2, (z0+z1)/2) @ RY(s*w)):
        p.cube(l, h, .05, 0, 0, .0, 'dark')
        for i in range(n): v = -h/2+h*(i+.5)/n; p.side([(0, v-h/n*.02), (.2, v-h/n*.02), (.2, v+h/n*.14), (.02, v+h/n*.42), (0, v+h/n*.42)], l, 0, mat='smooth')
        [p.cube(.04, h, .1, e, 0, .05, 'grey') for e in [lerp(-l/2+.02, l/2-.02, i/14) for i in range(15)]]
def barred(p, a, b, t, w, y0, y1, s):
    "a small tall grating let into a wall, its bars both ways"
    x, z, q = wallspot(a, b, t); h = y1-y0; nx, ny = max(3, round(w/.16)), max(4, round(h/.17))
    with p.at(T(s*x, (y0+y1)/2, z) @ RY(s*q)): p.cube(w, h, .04, 0, 0, 0, 'black'); [p.cube(.035, h, .07, lerp(-w/2, w/2, i/nx), 0, .01, 'grey') for i in range(nx+1)]; [p.cube(w, .035, .07, 0, lerp(-h/2, h/2, i/ny), .01, 'grey') for i in range(ny+1)]; p.tube([(c*w/2, d*h/2, .03) for c, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .035, 6, 'grey', closed=True)
def trunks(p, a, b, ts, y, s):
    "pairs of little hooded air boxes low on a wall"
    for t in ts: x, z, q = wallspot(a, b, t); p.push(T(s*x, y, z) @ RY(s*q)); p.side([(-.02, 0), (.1, 0), (.34, .5), (.34, .72), (-.02, .78)], .5, 0, mat='grey'); p.pop()
def sight(p, x, y, z, yaw=0.0, k=1.0):
    "a night aiming post: a pillar, twin glasses in a cradle, a hooded box behind them"
    with p.at(T(x, y, z) @ RY(yaw) @ Matrix.Scale(k, 4)): p.lathe([(.3, 0), (.3, .06), (.17, .12), (.13, .9), (.2, .95), (.2, 1.05), (0, 1.05)], ax='y', seg=18, mat='grey'); p.box(.62, .3, .42, 0, 1.22, 0, .05, 'grey'); [p.lathe([(.1, 0), (.1, .34), (.08, .36), (0, .36)], e, 1.3, .12, 'z', 14, 'dark') for e in (-.19, .19)]; p.box(.3, .24, .22, 0, 1.47, -.12, .04, 'grey')
def floats(p, x, y, z, n=3, yaw=0.0):
    "life-rafts lashed down in a heap: pairs of fat pale rings one on another, a dark net across each, two lashings over all"
    with p.at(T(x, y, z) @ RY(yaw)):
        for i in range(n):
            for e in (-.72, .72):
                a, b, c = .78, .56, .24; q = [(u*(a-c)+c*math.cos(t), v*(b-c)+c*math.sin(t)) for u, v, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 3*pi/2)) for t in [t0+pi/2*k/3 for k in range(4)]]; p.tube([(u, .18+.33*i, e+v) for u, v in q], .17, 9, 'smooth', closed=True)
                if i == n-1: p.prism([(u*.8, e+v*.75) for u, v in ((.7, .5), (.7, -.5), (-.7, -.5), (-.7, .5))], .1+.33*i, .14+.33*i, 'dark')
        for e in (-.95, -.45, .45, .95): p.tube([(-.98, 0, e), (-.97, .33*n, e), (-.7, .33*n+.05, e), (.7, .33*n+.05, e), (.97, .33*n, e), (.98, 0, e)], .025, 5, 'canvas')
def locker_(p, x, y, z, w=1.9, h=1.0, l=1.0, yaw=0.0):
    "a tall ready locker, its lid sloped and dull"
    with p.at(T(x, y, z) @ RY(yaw)): p.side([(-l/2, 0), (l/2, 0), (l/2, h*.86), (-l/2, h)], w, 0, mat='grey'); p.push(T(0, h*.95, 0) @ RX(h*.14/l)); p.box(w+.1, .07, l+.12, 0, 0, 0, .02, 'deck'); p.pop(); [p.cube(.05, .1, .05, e*w*.3, h*.72, l/2+.02, 'dark') for e in (-1, 1)]
def screen_(p, q, y0, y1, flare=.0, c=None, ribs=True, mat='grey'):
    "a round gun stand's plate wall with a rolled lip and stays inside"
    plate_(p, q, y0, y1, th=.07)
    if ribs and c:
        g = 0.0
        for a, b in zip(q, q[1:]):
            g += math.dist(a, b)
            if g > 1.05: g = 0; v = Vector((c[0]-b[0], c[1]-b[1])).normalized(); plate3(p, [(b[0]+v.x*.04, y1-.1, b[1]+v.y*.04), (b[0]+v.x*.4, c[2], b[1]+v.y*.4), (b[0]+v.x*.04, c[2], b[1]+v.y*.04)], .05)
def seat_(p, x, y, z, r=1.05): p.lathe([(r, 0), (r, .05), (0, .05)], x, y, z, 'y', 40, 'grey')


# ---- the raised deck before her block and abaft her after house, a tub for a fourfold 2 cm at each shoulder ----------------------------------
SIDE = [(7.55, 28.9), (7.75, 20), (7.85, 7.55)]                                                                   # the wall of the long house
FORE = [(7.6, 36.0), (7.2, 39.5), (5.15, 42.0), (4.15, 44.95), (1.75, 45.0)]
AFT = [(6.3, -38.7), (6.9, -40.6), (7.0, -44.6), (6.55, -47.4), (4.65, -50.7), (2.3, -50.8)]
def raised(out):
    A = P('Raised_Decks'); out.append(A); A.crease = 30; on = MD; foot = lambda x, z: on(x, z)-.06
    for o, z0, c, sg in (([(7.6, 28.6)]+FORE, 28.6, (6.75, 37.55), 1), ([(6.3, -38.0)]+AFT, -38.0, (5.15, -45.35), -1)):
        m = whole(o); wall(A, m, foot, D0-.1); deck_(A, m, D0, .14, 'wood'); r = 2.0 if sg > 0 else 1.9
        for s in S2_:
            # the shoulder: a fat half round that carries the tub up out of the side
            A.lathe([(r, on(7, c[1])-.1), (r, D0), (r, D0+1.0), (r-.07, D0+1.0), (r-.07, D0+.0), (0, D0+.0)], s*c[0], 0, c[1], 'y', 64, 'grey') if sg > 0 or 1 else None
            A.lathe([(r-.08, .006), (0, .006)], s*c[0], D0, c[1], 'y', 48, 'wood'); A.ring(r-.035, .06, s*c[0], D0+1.0, c[1], 'y', 64, 7, 'grey'); seat_(A, s*c[0], D0, c[1], .95)
            for i in range(10): t = 2*pi*i/10+.2; u, v = s*math.sin(t), math.cos(t); plate3(A, [(s*c[0]+u*(r-.08), D0+.9, c[1]+v*(r-.08)), (s*c[0]+u*(r-.42), D0, c[1]+v*(r-.42)), (s*c[0]+u*(r-.08), D0, c[1]+v*(r-.08))], .05)
            q = [(x-.12 if x > 2 else x, z) for x, z in o[1:]]; cut = [p_ for p_ in q if math.dist(p_, c) > r+.1]
            if sg > 0: rail_(A, M_([(7.5, 29.6), (7.5, 35.2)], s), D0, 1.0, 1.7); rail_(A, M_([(5.05, 41.9), (4.05, 44.85)], s), D0, 1.0, 1.5)
            else: rail_(A, M_([(6.8, -40.5), (6.85, -43.2)], s), D0, 1.0, 1.4); rail_(A, M_([(6.0, -47.9), (4.6, -50.55), (2.6, -50.7)], s), D0, 1.0, 1.6)
            k = [(5.35, 35.5, 1.1), (4.25, 37.5, .2), (4.3, 39.2, -.2)] if sg > 0 else [(2.3, -46.6, .3), (3.3, -43.6, .9)]
            for x, z, w in k: locker_(A, s*x, D0, z, 1.7, .95, .95, s*(w+pi/2) if sg > 0 else s*w)
            if sg > 0:
                ladder(A, s*7.57, on(7, 31.2)+.1, D0, 31.2, X_(s)); ladder(A, s*wallspot(FORE[1], FORE[2], .78)[0], on(5, 42)+.1, D0, wallspot(FORE[1], FORE[2], .78)[1]+.05, X_(s)) if False else None
                along(A, [(7.55, 28.6), (7.6, 36)], 6.25, (.1, .42, .78)) if s > 0 else None; A.door(s*4.68, on(4, 43.4)+.1, 43.45, X_(s), .7, 1.6); trunks(A, (7.6, 36.0), (7.55, 28.6), (.52, .6), 5.6, s); None
                x, z = 2.05, 38.9; floats(A, s*x, D0, z, 4); A.box(1.5, .16, 1.0, s*2.3, D0+.07, 42.9, .03, 'dark'); A.box(1.2, .2, .74, s*2.3, D0+.1, 42.9, .04, 'grey')
            else:
                for z in (-41.9, -43.0, -48.6): eye(A, s*(6.95 if z > -46 else 5.9), 6.2, z, s*(pi/2 if z > -46 else pi/2+.55), .17)
                steps(A, (s*8.2, on(8, -46.0)+.05, -45.2), (s*6.95, D0, -41.6), .7); deck_(A, M_([(6.95, -40.6), (7.7, -40.6), (7.7, -42.0), (7.05, -42.0)], s), D0-.01, .1, 'deck'); [A.box(1.15, .75, 1.0, s*x, on(7, z)+.45, z, .12, 'grey') for x, z in ((7.5, -39.3), (7.9, -42.0), (7.7, -48.0))]; [A.box(1.2, .2, 1.05, s*x, on(7, z)+.1, z, .03, 'dark') for x, z in ((7.5, -39.3), (7.9, -42.0), (7.7, -48.0))]
                A.door(s*5.1, on(5, -50)+.1, -49.95, X_(s), .7, 1.6); reel(A, s*5.9, on(6, -51.5), -51.6, .62, 1.3, 'x')


# ---- the long house down her side, a screened stand for a gun let out of it at two places ---------------------------------------------------------
def long_house(out):
    A = P('Long_House'); out.append(A); A.crease = 30; on = MD; foot = lambda x, z: on(x, z)-.06
    o = [(3.9, 34.35), (5.75, 31.6), (7.5, 28.9)]+SIDE[1:]+[(4.95, 3.5), (3.2, 3.42)]; m = whole(o); wall(A, m, foot, D1-.1); deck_(A, m, D1, .16, 'deck'); deck_(A, [(x, z) for x, z in whole([(3.9, 34.3), (5.75, 31.55), (7.45, 28.9), (7.65, 19.0)])], D1+.012, .02, 'lino')
    bw = [(4.55, 33.3), (6.3, 30.9)]; SA = [(6.3, 31.0), (7.6, 31.15), (8.35, 30.75), (8.5, 30.0), (8.1, 28.4), (7.62, 27.0)]; SB = [(7.62, 23.95), (8.6, 23.95), (9.75, 23.35), (10.2, 22.4), (10.0, 20.9), (9.2, 19.55), (7.75, 19.25)]
    for s in S2_:
        # a low bulwark along the walk, out round each stand and home again
        plate_(A, M_(bw, s), D1-.14, D1+.95, th=.07); plate_(A, M_([(7.6, 27.0), (7.68, 23.95)], s), D1-.14, D1+.95, th=.07)
        for st, c in ((SA, (6.9, 29.35)), (SB, (8.3, 21.75))):
            q = smooth(st, 2, 70); screen_(A, M_(q, s), D1-.5, D1+1.15, c=(s*c[0], c[1], D1)); f = M_(q+([(6.4, 27.0)] if c[1] > 25 else [(7.0, 19.3), (7.0, 23.9)]), s); k = lambda t, v: [(s*(7.5+(abs(x)-7.5)*t), v, c[1]+(z-c[1])*(.72+.28*t)) for x, z in f]; A.loft([k(.12, D1-1.35), k(.9, D1-.56), k(1, D1-.5)], 'grey', caps=True); A.prism(f, D1-.1, D1+.012, 'lino'); seat_(A, s*c[0], D1, c[1], .9)
        rail_(A, M_([(7.65, 19.0), (7.73, 7.7), (4.95, 3.7)], s), D1, 1.0, 1.75)
        # her wall: two rows of scuttles, gratings, air boxes, pipes, the two great banks of slats at its after end
        W = ((7.55, 28.9), (7.75, 20)); V = ((7.75, 20), (7.85, 7.55)); fw = ((3.9, 34.35), (7.5, 28.9)); X = ((7.85, 7.55), (4.95, 3.5))
        if s > 0: along(A, W, 9.2, (.06, .3, .55, .8)); along(A, W, 6.0, (.2, .55, .82)); along(A, V, 9.2, (.06, .3, .62, .88)) ; along(A, V, 6.1, (.1, .32)); along(A, fw, 8.9, (.22, .6)); along(A, X, 9.3, (.2, .55)); along(A, X, 6.4, (.72,))
        for a, t, w in ((fw, .8, .9), (W, .62, .75), (V, .17, .75), (V, .46, .8), (V, .72, .75), (V, .84, .75), (X, .42, .7), (X, .8, .7)): barred(A, *a, t, w, 8.75, 10.05, s)
        for t0, t1 in ((.42, .66), (.72, .96)): vent(A, *V, t0, t1, 4.95, 7.0, 6, s)
        trunks(A, *W, (.34, .4, .7, .76), 6.35, s);  [A.tube([(s*(x+.05), on(8, z)+.1, z), (s*(x+.05), D1-.15, z)], .05, 6, 'grey') for x, z in ((7.6, 27.4), (7.66, 24.6), (7.8, 14.9), (7.83, 12.9), (7.86, 7.6))]
        A.tube([(s*7.9, 5.9, 18.9), (s*7.9, 5.9, 15.4)], .045, 6, 'grey'); [A.rod((s*7.78, 5.9, z), (s*7.9, 5.9, z), .03, 5, 'grey') for z in (18.9, 17.2, 15.4)]; [A.tube([(s*7.85, 4.75, z), (s*8.1, 4.75, z), (s*8.1, 5.5, z), (s*7.85, 5.75, z)], .05, 7, 'grey') for z in (13.6, 13.1, 12.6)]
        for x, z, w in ((5.9, 25.6, .1), (5.9, 23.9, 0)): locker_(A, s*x, D1, z, 1.5, 1.05, 1.2, s*(pi/2+w))
        locker_(A, s*5.5, D1, 30.6, 1.7, .9, .9, s*.9); ladder(A, s*wallspot(*X, .93)[0], on(6, 4)+.1, D1, wallspot(*X, .93)[1]-.02, X_(s)) if False else None
        box_(A, s*5.2, D1, 13.0, .6, .9, .5)
        x, z = 6.15, 16.1; stalk_(A, s, x, z)
        # the fork her launch lies in, and the launch
        cutter(A, s*4.75, D1+.75, 9.3); [(A.beam((s*3.75, D1+.06, z), (s*5.75, D1+.06, z), .12, .12, 'grey'), [(A.beam((s*(4.75+e*.95), D1+.06, z), (s*(4.75+e*.95), D1+1.2, z), .12, .2, 'grey'), A.beam((s*(4.75+e*.95), D1+.9, z), (s*(4.75+e*.95), D1+.06, z-.9), .08, .08, 'grey')) for e in (-1, 1)]) for z in (12.4, 9.6, 6.4)]
def stalk_(p, s, x, z):
    "a flak director in a great ball on a fat round stalk: a girdle under it, seams over its crown, the slot its glasses look out of"
    R, c = 2.1, 14.8; r = 1.42
    p.lathe([(r, D1-3.35), (r, 11.9), (r+.04, 11.95), (r+.06, 12.35), (r+.33, 13.0), (r+.38, 13.6)]+[(R*math.cos(t), c+R*math.sin(t)) for t in [lerp(-.56, pi/2, i/24) for i in range(25)]], s*x, 0, z, 'y', 64, 'grey'); p.lathe([(0, D1-3.9), (r*.72, D1-3.8), (r, D1-3.35)], s*x, 0, z, 'y', 64, 'grey')
    p.lathe([(R-.03, -.04), (R+.035, -.03), (R+.035, .03), (R-.03, .04)], s*x, c, z, 'y', 64, 'grey'); [p.tube([(s*x+(R+.008)*math.cos(t)*math.sin(a), c+(R+.008)*math.sin(t), z+(R+.008)*math.cos(t)*math.cos(a)) for t in [lerp(.03, 1.42, i/10) for i in range(11)]], .018, 4, 'grey') for a in (.9, 2.25, -.9, -2.25)]
    p.lathe([(.22, 0), (.22, .12), (.12, .16), (.12, .5), (.2, .54), (.2, .68), (0, .72)], s*x, c+R-.02, z, 'y', 18, 'grey'); eye(p, s*(x+r+.01), 10.9, z, s*pi/2, .2)
    for q in (1, -1):
        # a hollow cut in the crown each side, a stub of the finder out of it
        with p.at(T(s*x, c+.72, z) @ RY(s*pi/2*q)): p.loft([[(a, b, math.sqrt(max(.01, R*R-a*a-(b+.72)**2))+.015) for a, b in [(k*.95*math.cos(t), -.3+k*.62*math.sin(t)**.8) for t in [pi*i/16 for i in range(17)]]] for k in (1, .6, .1)], 'deck', caps=False); p.lathe([(.27, R-.5), (.27, R+.12), (.33, R+.16), (.33, R+.5), (.24, R+.54), (0, R+.54)], 0, -.1, 0, 'z', 24, 'grey'); p.lathe([(.14, 0), (.14, .05), (0, .05)], .42, -.16, R*.96, 'z', 16, 'dark')


# ---- the wedge of a block before her bridge, the walk along it, an armoured director on its roof ------------------------------------------------------
ROOF = [(0, 36.7), (2.35, 36.65), (3.9, 34.4), (2.05, 33.3), (2.3, 28.0), (2.35, 24.2)]
WALK = [(3.9, 34.3), (4.85, 33.1), (4.95, 27.8), (5.7, 26.8), (5.85, 25.2), (6.95, 24.0), (7.0, 20.7), (5.75, 19.8)]
def block(out):
    B = P('Bridge_Block'); out.append(B); B.crease = 24; zz = lambda q, k: [(x, z) for x, z in q]
    # the front leans out a little going up: a narrow flat face, a wider one cut back each side of it
    lo = [(0, 36.35), (1.75, 36.3), (3.75, 34.6), (4.6, 33.2), (4.7, 24.2), (0, 24.2)]; hi = [(0, 36.7), (2.35, 36.65), (3.9, 34.4), (4.6, 33.2), (4.7, 24.2), (0, 24.2)]; R = lambda y: [(lerp(a[0], b[0], (y-D0)/(D3-D0)), y, lerp(a[1], b[1], (y-D0)/(D3-D0))) for a, b in zip(mirror(lo), mirror(hi))]
    ys, yh = 14.42, 14.85; B.loft([R(D0-.05), R(D2)], 'grey', caps=False); B.tube(R(D0+.05), .055, 6, 'dark', closed=True); S_ = [(0, 36.66), (2.3, 36.6), (3.88, 34.4)]
    B.loft([R(D2), R(D3-.03)], 'grey', caps=False); q = R(14.62); zf = lambda a, b, t: wallspot((q[a][0], q[a][2]), (q[b][0], q[b][2]), t)
    [pane(B, e, 14.62, 36.69, 0, .38, .36, False) for e in [lerp(-1.95, 1.95, k/6) for k in range(7)]]
    for s in S2_:
        for t in (.24, .74): x, z, w = wallspot((3.88, 34.42), (2.33, 36.64), t); pane(B, s*x, 14.62, z, s*w, .5, .42, False)
    for s in S2_: B.wall(M_([(3.9, 34.4), (2.05, 33.3), (2.3, 28.0), (2.35, 24.2)], s), D2-.02, D3-.02, .1); [(B.push(T(s*wallspot(ROOF[3], ROOF[4], t)[0], 14.75, wallspot(ROOF[3], ROOF[4], t)[1]) @ RY(s*pi/2)), B.cube(.62, .11, .04, 0, 0, .05, 'black'), B.pop()) for t in (.45, .75)]
    m = mirror(ROOF); deck_(B, m, D3, .1, 'grey'); [B.tube(at_(R(v) and [(a, c) for a, _, c in R(v)], v), .028, 5, 'grey', closed=True) for v in (9.55, 11.35, 13.35)]
    f0 = [(1.75, 36.3), (0, 36.35)]; c0 = [(3.8, 34.52), (2.1, 36.45)]; along(B, [(3.78, 34.55), (1.95, 36.45)], 12.45, (.28, .78)); along(B, [(3.76, 34.58), (1.85, 36.38)], 8.9, (.25, .8)); [eye(B, x, v, lerp(36.33, 36.62, (v-D0)/(D3-D0))+.01, 0, .17) for x in (-1.25, -.42, .42, 1.25) for v in (12.45, 8.9)]
    for s in S2_:
        x, z, w = wallspot((3.85, 34.45), (2.1, 36.5), .36); B.push(T(s*x, 0, z) @ RY(s*w)); B.cube(.62, 6.3, .03, 0, 10.7, .0, 'dark'); B.rungs(0, D0+.2, 13.8, .03, 'z+', .44, .33, .1); B.pop(); eye(B, s*.9 if s > 0 else -.9, 10.9, 36.5, 0, .08)
        # the walk round her block at its upper deck, its bulwark stepped out round the lower tub
        w_ = smooth(WALK, 1, 60); deck_(B, M_([(3.9, 34.3)]+w_[1:]+[(2.0, 19.8), (2.0, 33.2)], s), D2, .12, 'lino'); plate_(B, M_(w_, s), D2-.45, D2+1.05, th=.07); B.box(.06, .34, 1.9, s*5.75, D2+.35, 26.0, .02, 'red'); B.box(.5, .34, .34, s*5.95, D2+.3, 24.75, .05, 'grey')
        sight(B, s*4.1, D2, 31.3, s*.9); sight(B, s*4.0, D2, 28.7, s*1.2, 1.05); sight(B, s*5.0, D2, 24.8, s*1.3, 1.1)
        # the house the walk stands on
        h = [(4.6, 33.1), (4.7, 27.9), (5.45, 26.9), (5.6, 25.4), (5.7, 14.2), (3.2, 14.2), (3.2, 24.2)]; B.prism(M_(h, s), D1-.02, D2-.1, 'grey', bottom=False, top=False); deck_(B, M_([(5.7, 19.9), (5.7, 14.2), (2.4, 14.2), (2.4, 19.9)], s), D2, .12, 'lino'); rail_(B, M_([(5.6, 19.6), (5.6, 14.3), (2.5, 14.3)], s), D2, 1.0, 1.35)
        [eye(B, s*(4.66 if z > 27 else 5.58), v, z, s*pi/2, r) for z, v, r in ((32.2, 12.1, .18), (30.1, 12.05, .18), (24.3, 11.7, .18), (22.4, 11.75, .11), (20.6, 11.6, .18), (18.9, 11.6, .17))]; B.door(s*5.72, D1+.05, 17.3, X_(s), .72, 1.7); B.box(.05, .4, .6, s*5.72, 11.6, 21.6, .02, 'canvas')
        B.lathe([(1.0, 12.2), (2.0, 13.0), (2.05, D2-.1)], s*6.0, 0, 22.3, 'y', 48, 'grey')
        for x, z in ((1.3, 34.6), (.55, 33.0), (1.5, 32.0), (1.0, 30.9)): B.box(.3, .32, .3, s*x, D3+.16, z, .04, 'grey'); B.cube(.2, .18, .03, s*x, D3+.2, z+.16, 'black')
    # the thin ring before the director and the white sheet about its foot
    B.prism([(1.9*math.sin(t)*1.15, 30.3+1.25*math.cos(t)) for t in [lerp(-1.25, 1.25, i/20) for i in range(21)]], D3, D3+.03, 'smooth')
    director_(B, D3, 28.05, 1)
def director_(p, y, z, f, k=1.0, hl=2.25, hw=1.85, h0=1.05, h1=3.55):
    "her armoured director: a banded drum, a plain house on it with its front rounded and its back cut to corners, a flat lid, the finder's ends out of a boss each side, a mushroom on top"
    p.lathe([(hw+.1, 0), (hw+.1, .1), (hw-.02, .16), (hw-.02, .45), (hw+.03, .48), (hw+.03, .6), (hw-.02, .63), (hw-.02, h0)], 0, y, z, 'y', 64, 'grey'); fr_ = [(hw*math.cos(t)**.8, f*(hl-1.3+1.3*math.sin(t))) for t in [pi/2*i/4 for i in range(1, 4)]]
    o = [(0, -f*hl), (hw*.62, -f*hl), (hw*1.06, -f*(hl-1.0)), (hw, f*(hl-1.3))]+fr_+[(0, f*hl)]; lv = lambda q, v: [(x*q, v, z+c*q) for x, c in mirror(o)]; body(p, [lv(.84, y+h0-.05), lv(1, y+h0+.28), lv(1, y+h1-.08), lv(.985, y+h1), lv(.9, y+h1+.1), lv(.3, y+h1+.26)]); p.tube(lv(1.006, y+h1-.06), .03, 5, 'grey', closed=True); v = y+h0+(h1-h0)*.47
    p.lathe([(.16, 0), (.16, .42), (.34, .48), (.34, .62), (.22, .72), (0, .74)], 0, y+h1+.2, z, 'y', 24, 'grey')
    for s in S2_:
        p.lathe([(.62, hw-.25), (.62, hw+.05), (.55, hw+.1), (.34, hw+.16), (.3, hw+.22), (.3, hw+1.25), (.38, hw+1.3), (.38, hw+1.95), (.3, hw+2.0), (0, hw+2.0)], 0, v, z, 'x' if s > 0 else '-x', 28, 'grey'); [p.lathe([(.11, 0), (.11, .85), (.13, .87), (.13, 1.1), (0, 1.1)], s*(hw+1.62), v+e, z+f*.25, 'z' if f > 0 else '-z', 14, 'dark' if 0 else 'grey') for e in (-.16, .16)]; [p.lathe([(.1, 0), (.1, .03), (0, .03)], s*(hw+1.62), v+e, z+f*1.36, 'z' if f > 0 else '-z', 12, 'black') for e in (-.16, .16)]
    ladder(p, .55, y+h0+.3, y+h1, z-f*hl, 'z-' if f > 0 else 'z+')


# ---- her two bridges and the tower -------------------------------------------------------------------------------------------------------------
T_ = lambda y: table([(D2, (3.35, 2.05, 17.6, 24.25)), (W1, (3.1, 2.05, 18.2, 24.25)), (21.3, (2.8, 1.95, 19.3, 24.25)), (24.0, (2.32, 1.55, 19.6, 24.25)), (27.0, (2.1, 1.3, 19.8, 24.3)), (TF, (2.05, 1.25, 19.85, 24.3))])(y) if False else tuple(table([(a, b[i]) for a, b in TT_])(y) for i in range(4))
TT_ = [(D2, (3.3, 2.85, 17.6, 24.25)), (W1, (3.05, 2.6, 18.2, 24.25)), (21.3, (2.74, 2.3, 19.2, 24.25)), (24.0, (2.33, 1.95, 19.55, 24.25)), (27.0, (2.06, 1.68, 19.8, 24.3)), (TF+.2, (2.02, 1.65, 19.85, 24.3))]
def sect(y, d=0.0):
    "her tower cut at y: half broad, half the flat of its face, its back, its front; the corners between face and side rounded"
    w, f, a, b = T_(y); q = [(0, a-d), (w*.72+d, a-d), (w+d, a+.35-d), (w+d, b-.45)]; n = 6; q += [(f+(w-f)*math.cos(t)+d, b-.45+.45*math.sin(t)+d*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]; return [(x, y, z) for x, z in mirror(q+[(0, b+d)])]
def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 26; B.loft([sect(v) for v in (D2-.05, 15.5, W1, 19.5, 21.3, 22.7, 24.0, 25.5, 27.0, TF+.2)], 'grey', caps=False); B.tube(sect(D2+.05, .0), .05, 6, 'grey', closed=True); [B.tube(sect(v, .012), .024, 4, 'grey', closed=True) for v in (22.75, 23.5, 24.7, 25.55, 26.65, 27.75)]; ring = lambda v: [(a, c) for a, _, c in sect(v)]
    def at(y, t, s, side_=True):
        "a place on the tower's wall at y: t along the side from its back (0) to the corner (1), or across the face"
        w, f, a, b = T_(y)
        return (s*(w+.01), y, lerp(a+.35, b-.45, t), s*pi/2) if side_ else (t, y, b+.01, 0)
    def port_(y, t, s, sd=True, r=.2): x, v, z, w = at(y, t, s, sd); B.push(T(x, v, z) @ RY(w)); B.lathe([(r+.15, 0), (r+.15, .02), (r+.07, .05), (r, .05), (r, .015), (0, .015)], 0, 0, 0, 'z', 24, 'grey'); B.lathe([(r, .0), (r, .02), (0, .02)], 0, 0, 0, 'z', 20, 'black'); B.pop()
    for s in S2_:
        port_(23.9, .78, s); port_(23.95, .12, s); port_(21.9, .5, s, r=.17); port_(16.15, .45, s); port_(16.3, .1, s); ladder(B, s*.7, W2, 27.6, T_(24)[2]-.02, 'z-') if s < 0 else None
        for y, x in ((16.35, .48), (16.2, 1.7), (25.7, .55), (25.72, 1.2)): port_(y, s*x, s, False, .18)
        # square lights at the upper bridge: two in the face each side of her middle, two in her side by its door
        for x in (.5, 1.45): pane(B, s*x, 21.66, 24.27, 0, .5, .5, x < 1); B.box(.62, .62, .1, s*x, 20.85, 24.28, .03, 'grey')
        for t in (.16, .36): x, v, z, w = at(21.75, t, s); pane(B, x, v, z, w, .55, .5); B.box(.1, .6, .6, x+s*.02, 20.95, z, .03, 'grey')
        x, v, z, w = at(21.0, .66, s); B.door(x, W2+.06, z, X_(s), .72, 1.7); B.lathe([(.2, 0), (.2, .3), (.3, .34), (.3, .52), (0, .6)], x, 21.7, lerp(19.5, 23.3, .9), 'x' if s > 0 else '-x', 20, 'grey')
        for x in (.45, 1.3, 1.95): pane(B, s*x, 18.98, 24.27 if x < 1.9 else 24.24, 0, .5, .46, x < 1)
    [B.cube(.34, .2, .05, e, 22.95, 24.28, 'dark') for e in [lerp(-1.35, 1.35, i/6) for i in range(7)]]; B.box(3.1, .07, .1, 0, 23.12, 24.3, .02, 'grey')
    bridges(B); stage(B); foretop(B); hood(B); foremast(B)
LOW = [(2.05, 24.2), (4.7, 24.65), (5.9, 24.6), (6.65, 24.0), (6.85, 23.0), (6.7, 20.6), (6.6, 18.5)]
UPR = [(1.75, 24.25), (3.1, 24.6), (3.95, 24.4), (4.5, 23.75), (4.7, 22.5), (5.0, 20.55)]
TUB = [(2.9, 24.15), (4.4, 24.7), (6.0, 24.55), (7.1, 23.6), (7.5, 22.3), (7.3, 21.1), (6.45, 19.95), (4.9, 19.45), (3.3, 19.4)]
def bridges(B):
    low, upr, tub_ = smooth(LOW, 2, 80), smooth(UPR, 2, 80), smooth(TUB, 2, 80)
    for s in S2_:
        # the sight's tub under the wing: a round-ended screen, its underside drawn in on a cone
        y = 14.95; f = tub_+[(3.0, 21.5)]; deck_(B, M_(f, s), y, .1, 'lino'); plate_(B, M_(tub_, s), y-.25, y+1.15, th=.08); k = lambda q, v: [(s*(4.6+(x-4.6)*q), v, 22.0+(z-22.0)*q) for x, z in f]; B.loft([k(.62, 13.3), k(.95, 14.5), k(.99, y-.2)], 'grey', caps=False); sight(B, s*5.9, y, 22.2, s*1.2, 1.25)
        # the lower bridge: a broad wing, its plate screen, a low glazed house against the tower with a roof jutting over it
        g = low+[(3.0, 18.5), (2.6, 24.1)]; deck_(B, M_(g, s), W1, .12, 'deck'); plate_(B, M_(low, s), W1-.4, W1+1.1, th=.09); B.tube(at_(M_(low, s), W1+1.1), .075, 7, 'dark')
        h = [(2.1, 24.05), (5.0, 24.05), (5.25, 23.85), (5.25, 20.9), (3.0, 20.9)]; glazed(B, M_(h[:4], s), W1, 18.72, 19.42, 19.9, pitch=.72, inside=(s*3.5, 22), th=.08, mull=.12); B.wall(M_([(2.1, 23.9), (5.1, 23.9), (5.1, 21.0)], s), 18.68, 19.45, .02, 'glass'); B.wall(M_([(5.25, 20.9), (3.0, 20.9)], s), W1, 19.9, .08); B.prism(M_([(2.0, 24.45), (5.45, 24.45), (5.6, 24.1), (5.6, 20.7), (2.9, 20.7)], s), 19.9, 19.98, 'grey')
        B.door(s*5.28, W1+.05, 21.5, X_(s), .68, 1.6); B.box(.07, .36, 1.5, s*6.72, W1+.2, 21.6, .02, 'red'); B.box(.5, .46, .4, s*6.95, W1+.15, 20.55, .05, 'grey'); x, z, w = 6.63, 18.95, pi/2
        B.push(T(s*6.66, W1+.75, 18.9) @ RY(s*w)); [B.cube(.03, 1.35, .05, lerp(-.5, .5, i/7), 0, .05, 'grey') for i in range(8)]; [B.cube(1.0, .03, .05, 0, lerp(-.65, .65, i/9), .05, 'grey') for i in range(10)]; B.cube(1.02, 1.36, .02, 0, 0, .0, 'canvas'); B.pop()
        rail_(B, M_([(6.5, 18.45), (3.3, 18.45)], s), W1, 1.0, 1.1); sight(B, s*5.9, W1, 23.0, s*.9); sight(B, s*5.8, W1, 19.7, s*1.5, .9)
        # the upper bridge: a smaller wing over it with a pale rolled band round its screen
        g = upr+[(2.5, 20.5), (1.8, 24.0)]; deck_(B, M_(g, s), W2, .12, 'deck'); plate_(B, M_(upr, s), W2-.35, W2+1.25, th=.09); q = [(x+.09*(x > 2.5), z+.05) for x, z in upr]; B.tube(at_(M_(q, s), W2+.62), 1, mat='grey', sq=(.12, .46)); [B.tube(at_(M_(q, s), W2+v), .06, 7, 'grey') for v in (.4, .85)]
        for x, z in ((4.1, 20.9), (3.55, 23.6)): sight(B, s*x, W2, z, s*1.1, .9)
        # the wing runs out aft to a stand turned out to her quarter, a pale band round that too
        st = [(4.9, 20.5), (5.25, 20.55), (6.35, 19.45), (6.2, 18.95), (5.1, 17.85), (4.65, 17.95), (3.1, 19.3)]; post = M_(st, s); B.prism(post, 19.55, W2+.02, 'grey'); deck_(B, post, W2+.05, .1, 'deck'); plate_(B, M_(st[:6], s), 19.55, W2+1.2, th=.08); [B.tube(at_(M_([(x+.05, z) for x, z in st[:6]], s), W2+v), .055, 7, 'grey') for v in (.45, .95)]; k = lambda q, v: [(4.9+(x-4.9)*q if 0 else s*(4.9+(x-4.9)*q), v, 19.2+(z-19.2)*q) for x, z in st]; B.loft([k(.45, 18.85), k(1, 19.56)], 'grey', caps=True)
        rail_(B, M_(st[1:5], s), W2+1.2, .55, .7); box_(B, s*5.3, W2+.05, 19.3, .5, 1.25, .5); B.beam((s*4.3, W2-.2, 19.1), (s*3.2, W1+.4, 18.8), .1, .14, 'grey')
        # the gallery round her back to the mast's foot: plated before, railed behind
        gq = [(6.0, 19.2), (4.9, 18.2), (3.6, 16.9), (1.5, 14.35)]; deck_(B, M_(gq+[(0, 14.35), (0, 18.4)], s), 18.75, .14, 'deck'); plate_(B, M_(gq[1:3], s), 18.4, 19.9, th=.07); rail_(B, M_(gq[2:]+[(0, 14.35)], s), 18.75, 1.0, .85); [B.beam((s*x, 18.6, z), (s*x*.55, 16.6, z+1.1), .09, .14, 'grey') for x, z in ((2.2, 15.1), (3.5, 16.95))]; box_(B, s*1.25, 18.75, 15.6, .5, 1.5, .5)
    # a girder screen closes the two wings before the tower
    for y, h, z in ((W1, 1.1, 24.32), (W2, 1.25, 24.33)): B.box(4.3, .08, .3, 0, y-.02, z, .02, 'grey') if y == W1 else None
def stage(B):
    "the lamp's stage on her face: a round floor on a deep flat bracket, its plate screen pierced under the rim"
    y = 24.5; c, r = 26.6, 2.05; o = [(1.42, 24.1), (1.95, 25.6)]+[(r*math.cos(t), c+r*math.sin(t)) for t in [lerp(-.1, pi/2, i/16) for i in range(17)]]; m = mirror([(0, 24.1)]+o); deck_(B, m, y, .12, 'deck'); k = lambda q, v: [(x*q, v, 24.0+(z-24.0)*q) for x, z in m]; B.loft([k(.55, 23.35), k(.93, y-.34), k(1.05, y-.3), k(1.05, y-.12)], 'grey', caps=False); plate_(B, both(o), y-.1, y+1.25, th=.08, )
    for a, b in zip(both(o), both(o)[1:]):
        l, M = math.dist(a, b), T((a[0]+b[0])/2, y+1.1, (a[1]+b[1])/2) @ RY(math.atan2(-(b[1]-a[1]), b[0]-a[0])); B.push(M); B.cube(min(.12, l*.5), .1, .1, 0, 0, 0, 'dark'); B.pop()
    LAMPS.append((0, y+.02, 26.5)); [B.beam((s*.9, 23.35, 24.2), (s*1.25, y-.3, 27.4), .09, .2, 'grey') for s in S2_]
    for s in S2_: B.tube([(s*1.6, 24.05, 25.2), (s*4.4, 24.05, 26.9)], .07, 8, 'grey'); B.rod((s*4.3, 24.05, 26.85), (s*2.0, 28.4, 24.9), .015, 4, 'rail')
def foretop(B):
    "the deep faceted top: a broad flat face, its corners cut away twice, its sides straight, a railed tail run aft to the mast"
    o = [(0, 25.45), (1.55, 25.4), (3.2, 23.15), (3.45, 20.2), (2.6, 16.5)]; lo = [(0, 25.3), (1.5, 25.25), (3.05, 23.1), (3.3, 20.2), (2.5, 16.6)]; m = mirror(o+[(0, 16.5)]); l2 = mirror(lo+[(0, 16.6)]); R = lambda q, y: [(x, y, z) for x, z in q]
    B.prism(l2, TF-.02, TF+.1, 'grey'); B.prism([(x*.97, 20+(z-20)*.97) for x, z in m], TF+.1, TF+.13, 'lino', bottom=False); n = 5
    for s in S2_:
        a, b = [(s*x, z) for x, z in lo], [(s*x, z) for x, z in o]
        for d, sg in ((0, 1), (.07, -1)):
            V = [(x-s*(d if x else 0)*1.0, TF, z-d*(.8 if i < 3 else 0)) for i, (x, z) in enumerate(a)]+[(x-s*(d if x else 0), TR-.02*max(0, 0), z-d*(.8 if i < 3 else 0)) for i, (x, z) in enumerate(b)]; B.add(V, [((i, i+1, n+i+1, n+i) if s*sg > 0 else (n+i, n+i+1, i+1, i)) for i in range(n-1)], 'grey')
        B.tube(at_(b, TR), .085, 7, 'dark'); [B.beam((s*x*.97, TF+.1, z-.06), (s*x*.97, TR-.05, z-.06), .07, .07, 'grey') for x, z in ((1.55, 25.35), (2.4, 24.2), (3.2, 23.1), (3.35, 21.6), (3.45, 20.2), (3.0, 18.2))]
        # its tail: a lattice gallery drawn in to the mast
        g = [(2.55, 16.6), (1.55, 15.0), (1.5, 13.95)]; rail_(B, M_(g+[(0, 13.95)], s), TF, 1.35, .6); deck_(B, M_(g+[(0, 13.95), (0, 16.6)], s), TF, .08, 'deck'); [B.beam((s*x, TF-.1, z), (s*x*.8, TF-1.0, z+1.9), .07, .1, 'grey') for x, z in ((1.5, 14.3), (2.1, 15.9))]; B.beam((s*1.6, TF-.95, 19.9), (s*1.25, TF-.1, 14.1), .09, .14, 'grey')
        for x, z, a_ in ((1.2, 24.6, 0), (2.35, 23.0, .7), (2.75, 20.9, 1.4), (2.5, 18.4, 1.8)): sight(B, s*x, TF+.1, z, s*a_, .85)
    # the low round house on it, flat-topped, two hooded sights on its crown
    h = [(0, 24.55), (1.1, 24.5), (2.1, 23.2), (2.15, 20.6), (1.75, 18.0), (0, 17.9)]; q = mirror(smooth(h, 2, 70)); B.prism(q, TF+.1, 30.85, 'grey', bottom=False, top=False); deck_(B, q, 30.92, .09, 'deck')
    for s in S2_:
        [(B.push(T(s*x, 30.35, z) @ RY(s*a)), B.cube(.5, .1, .05, 0, 0, 0, 'black'), B.pop()) for x, z, a in ((.5, 24.56, 0), (1.66, 23.9, .72), (2.16, 22.3, pi/2), (2.16, 21.0, pi/2))]; ladder(B, s*1.96, TF+.2, 30.9, 19.35, X_(s))
        B.box(.7, .55, .5, s*2.35, TF+.4, 19.6, .05, 'grey'); [cab_(B, s*.9, 30.92, z, 0 if z > 21 else pi) for z in (23.65, 18.75)]
    # the yard slung under the top, braced round as the one on her mainmast is
    A, C = Vector((-4.5, TF-.22, 26.4)), Vector((6.8, TF-.3, 16.5)); B.tube([A, A.lerp(C, .5), C], .085, 9, 'grey'); [B.rod(tuple(A.lerp(C, t)), tuple(A.lerp(C, t)-Vector((0, .5, 0))), .016, 4, 'rail') for t in (.02, .09, .16, .78, .85, .92, .99)]; [B.rod(tuple(A.lerp(C, a)-Vector((0, .5, 0))), tuple(A.lerp(C, b)-Vector((0, .5, 0))), .016, 4, 'rail') for a, b in ((.02, .16), (.78, .99))]
def cab_(B, x, y, z, yaw): B.push(T(x, y, z) @ RY(yaw)); B.side([(-.55, 0), (.5, 0), (.2, .78), (-.35, .78)], .8, 0, mat='grey'); [B.cube(.1, .5, .04, e, .4, .37, 'black') for e in (-.18, .18)]; B.pop()
def hood(B):
    "her great hood: a tall round-fronted tower turned on the top's house, the finder's long arms through a box each side of it, a radar's mattress held before, a small lattice and a flat cap on its crown"
    y, z = 30.92, 21.55; o = [(0, -1.45), (1.05, -1.45), (1.38, -1.05), (1.45, .2), (1.3, 1.05)]+[(1.3*math.cos(t), 1.05+.95*math.sin(t)) for t in [pi/2*i/10 for i in range(1, 10)]]+[(0, 2.0)]; lv = lambda q, v: [(x*q, v, z+c*q) for x, c in mirror(o)]
    body(B, [lv(1.04, y-.02), lv(1.04, y+.12), lv(1, y+.16), lv(1, 35.3), lv(.98, 35.38), lv(.4, 35.44)]); [B.tube(lv(1.004, v), .028, 5, 'grey', closed=True) for v in (33.28, 35.28)]; B.rungs(.55, 31.2, 35.3, z-1.46, 'z-', .4, .33, .14)
    for s in S2_:
        B.box(1.15, 1.85, 1.5, s*1.75, 32.35, z+.1, .22, 'grey'); B.box(.5, 1.0, 1.1, s*2.45, 32.35, z+.1, .14, 'grey'); x0 = 2.6; B.lathe([(.38, 0), (.38, .3), (.32, .36), (.32, 1.3), (.35, 1.32), (.35, 1.4), (.32, 1.42), (.32, 3.0), (.37, 3.04), (.37, 3.55), (.3, 3.65), (0, 3.65)], s*x0, 32.5, z+.1, 'x' if s > 0 else '-x', 28, 'grey')
        for e in (-.17, .17): B.lathe([(.12, 0), (.12, .62), (.14, .64), (.14, .8), (0, .8)], s*(x0+3.1+e), 32.5, z+.38, 'z', 14, 'grey'); B.lathe([(.1, 0), (.1, .02), (0, .02)], s*(x0+3.1+e), 32.5, z+1.18, 'z', 12, 'black'); B.lathe([(.1, 0), (.1, .4), (0, .4)], s*(x0+.35+e), 32.5, z+.4, 'z', 12, 'grey')
        for v in (33.08, 31.95): B.tube([(s*2.3, v, z+.55), (s*(x0+3.2), v-.02, z+.55)], .025, 5, 'rail'); B.tube([(s*2.3, v, z-.35), (s*(x0+3.2), v-.02, z-.35)], .025, 5, 'rail'); [B.rod((s*x, v, z-.35), (s*x, v, z+.55), .02, 4, 'rail') for x in (3.2, 4.2, 5.2, x0+3.2)]
        [B.rod((s*x, 33.08, z+.55), (s*x, 31.95, z+.55), .02, 4, 'rail') for x in (3.4, 5.6)]
    # the mattress: a dark board in a pale frame of bays, its lattice and stays behind it
    w, a, b, c = 1.85, 33.0, 35.05, z+2.55; B.box(2*w, b-a, .08, 0, (a+b)/2, c, .01, 'dark'); [B.cube(.07, b-a, .05, lerp(-w, w, i/6), (a+b)/2, c+.06, 'grey') for i in range(7)]; [B.cube(2*w, .07, .05, 0, lerp(a, b, i/3), c+.06, 'grey') for i in range(4)]
    for x in (-w, -.7, .7, w): B.beam((x, a, c-.35), (x, b, c-.35), .05, .05, 'grey'); [B.beam((x, v, c-.35), (x, v, c), .04, .04, 'grey') for v in (a, (a+b)/2, b)]; B.rod((x, a, c-.35), (x, (a+b)/2, c), .02, 4, 'grey')
    for v in (a, (a+b)/2, b): B.beam((-w, v, c-.35), (w, v, c-.35), .05, .05, 'grey')
    [B.beam((s*.75, v, z+1.7), (s*.75, v, c-.35), .08, .1, 'grey') for s in S2_ for v in (33.4, 34.6)]
    zz = z+.1; h = 35.42; P4 = [(s*.42, t*.42) for s, t in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; [B.rod((x*1.15, h, zz+c_*1.15), (x, 37.1, zz+c_), .035, 6, 'grey') for x, c_ in P4]; [B.tube([(x*q, v, zz+c_*q) for x, c_ in P4], .025, 5, 'grey', closed=True) for v, q in ((36.25, 1.07), (36.95, 1.0))]; [B.rod((P4[i][0]*1.15, h, zz+P4[i][1]*1.15), (P4[(i+1) % 4][0]*1.07, 36.25, zz+P4[(i+1) % 4][1]*1.07), .018, 4, 'grey') for i in range(4)]
    B.lathe([(0, 37.1), (.5, 37.1), (.78, 37.14), (.8, 37.2), (.6, 37.28), (.18, 37.32), (.18, 37.55), (.24, 37.6), (.24, 37.78), (0, 37.82)], 0, 0, zz, 'y', 36, 'grey'); [B.box(.2, .2, .2, x*.8, v, zz+c_*.8, .05, 'canvas') for x, c_ in P4 for v in (36.5, 36.85)]; B.tube([(.0, 37.15, zz-.5), (0, 37.15, zz-1.25), (0, 37.0, zz-1.3)], .025, 5, 'grey'); B.rod((0, 36.95, zz-1.28), (0, 35.9, zz-1.28), .05, 6, 'grey')
    [B.lathe([(.22, 0), (.22, .34), (.27, .36), (.27, .5), (0, .52)], x, 35.4, z+c_, 'y', 18, 'grey') for x, c_ in ((.8, 1.2), (-.85, .9))]; B.rod((-.6, 35.4, z-1.1), (-.6, 36.7, z-1.2), .08, 8, 'grey')
def foremast(B):
    "a pole close abaft her tower, its steps up the back of it, a light yard high up and a short second pole strapped to its head"
    at = lambda v: Vector((0, v, ZF+.02*(18-v)*.3)); rr = lambda v: lerp(.3, .12, (v-13)/25); ys = [lerp(D2, 38.1, i/14) for i in range(15)]; B.loft([[tuple(at(v)+Vector((rr(v)*math.cos(t), 0, rr(v)*math.sin(t)))) for t in [-2*pi*j/18 for j in range(18)]] for v in ys], 'grey', caps=True); B.lathe([(.55, 0), (.55, .12), (.4, .3), (.33, .7), (0, .7)], 0, D2, ZF, 'y', 24, 'grey')
    z = at(37).z-.2; B.tube([(0, 36.0, z), (0, 40.15, z-.03)], .07, 9, 'grey'); [B.lathe([(rr(v)+.05, -.06), (rr(v)+.05, .06)], 0, v, at(v).z, 'y', 18, 'grey') for v in (36.3, 37.6)]
    v = 36.95; zy = at(v).z+.15; B.tube([(-2.9, v, zy), (0, v, zy), (2.9, v, zy)], .065, 9, 'grey'); [B.rod((s*2.85, v, zy), (0, 38.0, zy-.1), .014, 4, 'rail') for s in S2_]; B.tube([(lerp(-2.8, 2.8, i/16), v-.5*(1-(2*i/16-1)**2), zy) for i in range(17)], .012, 4, 'rail')
    for i in range(62): v = D2+1.1+.33*i; c = at(v); B.rod((-.17, v, c.z-rr(v)-.02), (-.17, v, c.z-rr(v)-.2), .02, 4, 'rail'); B.rod((-.17, v, c.z-rr(v)-.2), (.17, v, c.z-rr(v)-.2), .022, 4, 'rail'); B.rod((.17, v, c.z-rr(v)-.02), (.17, v, c.z-rr(v)-.2), .02, 4, 'rail')
    for v in (20.2, 24.5): B.beam((0, v, ZF), (0, v, T_(v)[2]), .09, .12, 'grey')


# ---- her funnel ----------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    A = P('Funnel'); out.append(A); A.crease = 34; z, a, b = FZ, FA, FB; on = MD
    # the air house it rises from, its great banks of slats, and her uptake's foot
    o = [(3.3, 3.4), (3.3, -4.55), (2.55, -4.95)]; wall(A, whole([(3.3, 3.45)]+o[1:]), D0-.1, D1+.35, foot=False); deck_(A, whole([(3.3, 3.45)]+o[1:]), D1+.4, .1, 'grey')
    for s in S2_: vent(A, (3.3, 3.3), (3.3, -4.5), .03, .97, 7.6, 10.2, 7, s)
    sq = .1; S = lambda rows, mat='grey', n=96: stack(A, rows, z, mat, sq=sq, n=n, caps=False); S([(D0, a-.1, b-.1, 0), (D1+.35, a-.1, b-.1, 0), (D1+.4, a+.02, b+.02, 0), (D1+.7, a, b, 0)]+[(v, a, b, 0) for v in (12, 14, 16, 18, FL-.25)]); [hoop(A, a+.01, b+.01, z, v, .028, sq) for v in (12.6, 15.0, 16.35, 18.2)]
    for i, (x, c) in enumerate(oval_(a+.004, b+.004, z, sq, 30)): A.beam((x, D1+.5, c), (x, FL-.3, c), .03, .03, 'grey')
    # the pale collar: a thin wide brim drawn up to a shallow cone, a rail round it, the row of short vents on it
    S([(FL-.28, a, b, 0), (FL-.16, a+.2, b+.22, 0), (FL-.02, a+.3, b+.34, 0), (FL+.06, a+.31, b+.35, 0), (FL+.12, a+.25, b+.29, 0), (FL+.5, a-.45, b-.45, 0)], 'white'); rq = [(x, c) for x, c in oval_(a+.24, b+.28, z, sq, 40)]; rail_(A, rq, FL+.12, .42, 1.3, closed=True)
    ia, ib, yf, ya = 2.05, 3.85, 21.5, 20.15; cz = z-.08; top = lambda c: lerp(ya, yf, (c-(cz-ib))/(2*ib)); n = 84; E = lambda k, dy, flat_=None: [(x, (flat_ if flat_ is not None else top(c)+dy), c) for x, c in oval_(ia+k, ib+k, cz, .1, n)]
    mid = lambda t, k=0.0: [(x, lerp(FL+.3, top(c), t), c) for x, c in oval_(ia+k, ib+k, cz, .1, n)]; A.loft([mid(0), mid(.84)], 'white', caps=False); A.loft([mid(.84), mid(1)], 'dark', caps=False); A.tube(mid(.55, .008), .025, 4, 'white', closed=True); A.loft([mid(1), E(.05, .05), E(-.06, .08), E(-.12, -.05), E(-.12, -.9), E(-.14, 0, FL-1.2)], 'dark', caps=False); A.add(E(-.13, 0, FL-1.15), [tuple(range(n))[::-1], tuple(range(n))], 'black'); A.tube(E(.02, .06), .055, 7, 'dark', closed=True)
    for e in (-2.4, -1.15, .1, 1.35, 2.55): ww = ia*math.sqrt(max(.05, 1-(e/ib)**2))-.1; A.beam((-ww, top(cz+e)-.35, cz+e), (ww, top(cz+e)-.35, cz+e), .07, .45, 'dark'); A.tube([(-ww, top(cz+e)+.05, cz+e), (0, top(cz+e)+.42, cz+e), (ww, top(cz+e)+.05, cz+e)], .025, 5, 'dark')
    A.beam((0, top(cz-ib+.2)-.35, cz-ib+.15), (0, top(cz+ib-.2)-.35, cz+ib-.15), .07, .45, 'dark')
    A.tube([(0, top(c)+.42, c) for c in (cz-2.4, cz+2.55)], .025, 5, 'dark')
    m = 40; q = oval_(ia+.3, ib+.4, cz, .1, m)
    for i, (x, c) in enumerate(q):
        if abs(x) < 1.35 and c < cz or (c > cz+ib*.72 and i % 3): continue
        A.lathe([(.16, FL+.2), (.16, FL+.95), (.19, FL+.97), (.19, FL+1.02), (.13, FL+1.02), (.13, FL+.5), (0, FL+.5)], x, 0, c, 'y', 16, 'white')
    A.push(T(.0, 0, z+b-.02)); A.cube(.62, 7.6, .03, .35, 14.9, .0, 'dark'); A.rungs(.35, D1+.6, FL-.3, 0, 'z+', .46, .33, .16); A.pop(); ladder(A, -.9, FL+.3, top(cz+ib)-.1, cz+ib-.06, 'z+')
    for s in S2_:
        A.push(T(s*(a*.86), 0, z+b*.52) @ RY(s*.95)); A.rungs(0, D1+.6, FL-.3, 0, 'z+', .42, .33, .13); A.pop()
        niche(A, s, z); LAMPS.append((s*3.95, 13.25, z))
        # the platforms at her quarters for the 2 cm twins, each in a deep round screen hung on ribs
        x, c = GUNS['aa20z'][1][:2]; y = 12.85; r = 1.92; A.lathe([(0, y-.1), (r, y-.1), (r, y), (0, y)], s*x, 0, c, 'y', 52, 'grey'); A.lathe([(r-.1, y+.008), (0, y+.008)], s*x, 0, c, 'y', 40, 'deck'); scr = [(s*(x+u), c+v) for u, v in arc(0, 0, r, math.radians(-8), math.radians(222), 40)]; screen_(A, scr, y-.25, y+1.1, c=(s*x, c, y)); seat_(A, s*x, y, c, .8)
        for t in (.45, 1.0, 1.55, 2.1, 2.65, 3.2): u, v = math.sin(t), math.cos(t); plate3(A, [(s*(x+u*r*.96), y-.12, c+v*r*.96), (s*(x+u*.35), y-.12, c+v*.35), (s*(x-.1+u*.35), y-1.7, c+.45+v*.35)], .05)
        # the jib she hoists her launches with, its heel on a post at the funnel's fore corner, its guard plates
        H = Vector((s*3.55, 12.75, 5.0)); A.lathe([(.5, D1), (.5, D1+.2), (.38, D1+.3), (.38, 12.4), (.52, 12.5), (.52, 12.9), (0, 12.95)], s*3.55, 0, 5.0, 'y', 28, 'grey'); N = Vector((s*3.95, 15.95, 14.9)); ax = [H.lerp(N, i/8) for i in range(9)]; A.tube(ax, .2, 14, 'grey'); A.lathe([(.27, -.15), (.27, .15)], *H, 'x', 18, 'grey'); A.box(.3, .4, .4, *N, .06, 'grey')
        for e in (-.18, .18): A.prism([(s*3.2+.0, 5.0)], 0, 1) if False else None; plate3(A, [(s*3.3+e, v, 4.75+w) for v, w in ((13.2, -.35), (13.0, .35), (15.2, .55), (16.2, .15), (16.2, -.25))], .07)
        A.tube([(s*3.3, 16.2, 4.7), (s*3.3, 16.55, 5.2), (s*3.3, 16.5, 6.1)], .07, 8, 'grey'); A.lathe([(.24, -.07), (.24, .07), (0, .07)], s*3.3, 16.35, 6.15, 'x', 20, 'grey'); A.lathe([(.24, -.07), (.24, .07), (0, -.07)], s*3.3, 16.35, 6.15, 'x', 20, 'grey'); A.tube([(s*3.3, 16.35, 6.3), tuple(N)], .02, 4, 'rail'); A.beam((s*3.3, 14.6, 4.6), (s*2.0, 14.6, 4.1), .1, .16, 'grey')
        rail_(A, [(s*(a*.2), z-b-.55), (s*a*.55, z-b-.35)], 17.1, .9, .5) if s > 0 else None
    # the siren's gallery abaft it, under the collar
    g = [(1.1, -4.7), (1.1, -5.75), (-1.1, -5.75), (-1.1, -4.7)]; deck_(A, [(1.1, -4.6)]+g[1:3]+[(-1.1, -4.6)], 16.5, .08, 'deck'); rail_(A, g, 16.5, 1.0, .7); [A.beam((s*.9, 16.4, -5.6), (s*.9, 15.3, -4.8), .07, .1, 'grey') for s in S2_]; [(A.rod((e, 16.5, -5.2), (e, 17.6, -5.2), .06, 8, 'grey'), A.lathe([(.05, 0), (.09, .3), (.2, .6), (.17, .58), (.04, .2)], e, 17.6, -5.2, '-z', 16, 'wood')) for e in (-.3, .3)]


def niche(A, s, z):
    "a lamp's berth in her funnel's side: a tall arched hood with a thick lip, standing out of the casing, a deep round bowl under it"
    x, y, r, n = 3.8, 13.95, 2.18, 30; A.lathe([(0, y-2.35)]+[(r*math.sin(t)**.8, y-.1-2.25*math.cos(t)) for t in [pi/2*(i+.5)/14 for i in range(14)]]+[(r, y), (r+.05, y+.05), (r-.06, y+.08), (r-.1, y-.05), (r-.12, y-.7), (0, y-.7)], s*x, 0, z, 'y', 56, 'grey')
    H = lambda u, k, d: [(s*u, y-.15+d+(3.55*k-d)*math.sin(t)**.9 if 0 < t < pi else y-.15, z+(r*k-d)*math.cos(t)) for t in [pi*i/n for i in range(n+1)]]; R = [H(1.9, .9, 0), H(3.3, .97, 0), H(3.98, 1, 0), H(4.06, 1, .06), H(4.06, 1, .2), H(3.98, 1, .26), H(3.3, .97, .2), H(2.35, .9, .2)]; w = n+1; A.add([v for q in R for v in q], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j)[::-s]) for i in range(len(R)-1) for j in range(n)], 'grey')


# ---- the low deck about her funnel: boats, the track on its drum, the crane ------------------------------------------------------------------------------
WELL = [(7.0, 3.5), (5.45, 1.9), (5.6, -2.5), (6.1, -12.0), (6.1, -18.1)]
def waist(out):
    A = P('Waist_Deck'); out.append(A); A.crease = 30; on = MD; m = whole([(4.95, 3.6), (5.5, 1.9), (5.55, -2.5), (6.15, -11.5), (6.15, -18.0)]); wall(A, m, lambda x, z: on(x, z)-.06, D0-.1); deck_(A, m, D0, .14, 'deck'); E = ((5.5, 1.9), (6.15, -11.5)); G = ((6.15, -11.5), (6.15, -18.0))
    for s in S2_:
        rail_(A, M_([(5.05, 3.3), (5.4, 1.9), (5.45, -2.5), (6.03, -11.5), (6.03, -17.8)], s), D0, 1.0, 1.7); vent(A, (5.53, .6), (5.55, -2.5), 0, .9, 5.0, 6.95, 6, s); trunks(A, *E, (.12,), 6.2, s); trunks(A, *G, (.2, .8), 6.2, s)
        for z in (1.3, -12.3, -16.9): ladder(A, s*(5.52 if z > 0 else 6.17), on(6, z)+.1, D0, z, X_(s))
        along(A, [(6.1, -11), (6.15, -18)], 5.95, (.1, .5)) if s > 0 else None
    # the drum her catapult turns on, its railed crown
    x, z = 1.9, -15.0; A.lathe([(1.95, D0-.02), (1.95, 10.7), (2.1, 10.75), (2.1, 10.9), (0, 10.9)], x, 0, z, 'y', 60, 'grey'); A.lathe([(2.02, D0), (2.02, D0+.12)], x, 0, z, 'y', 60, 'dark'); A.push(T(x, 0, z) @ RY(1.85)); A.cube(.6, 3.5, .03, 0, 9.15, 1.94, 'dark'); A.rungs(0, D0+.2, 11.1, 1.95, 'z+', .44, .33, .11); A.pop()
    rail_(A, arc(x, z, 2.0, math.radians(20), math.radians(330), 30), 10.9, .95, 1.0); A.lathe([(.95, 10.9), (.95, 11.1), (.7, 11.2), (.7, 12.14), (0, 12.14)], x, 0, z, 'y', 40, 'grey'); A.box(1.3, .4, 1.5, x, 11.92, z, .06, 'grey'); track(A, x, z)
    for s in S2_: deck_(A, M_([(3.95, -12.9), (4.9, -13.2), (4.9, -16.8), (3.9, -17.2)], s), 10.87, .1, 'deck') if s > 0 else None
    A.tube([(3.45, 11.3, -12.4), (3.45, 11.3, -17.6)], .2, 12, 'grey'); [A.lathe([(.26, -.1), (.26, .1)], 3.45, 11.3, z_, 'z', 16, 'dark') for z_ in (-13.0, -16.6)]; [A.beam((3.45, 10.9, z_), (3.45, 11.3, z_), .1, .1, 'grey') for z_ in (-13.6, -16.0)]
    # a launch to starboard, one pulling boat in another to port
    cutter(A, -3.9, D0+1.3, -8.9, 10.8, 2.7, 1.5); [A.beam((-3.9+e, D0+.05, z_), (-3.9+e*.7, D0+1.6, z_), .12, .16, 'grey') for e in (-.95, .95) for z_ in (-12.0, -9.2, -6.2)]
    for i, x_ in enumerate((3.0, 4.45)): gig(A, x_, D0+.55, -8.5-.3*i, 6.4, 1.5, .62); chocks(A, x_, D0+.02, -8.5-.3*i, 6.4, 1.5, .3)
    crane_(out)
    for s in S2_: box_(A, s*4.9, D0, -4.2, .9, .7, .7); mush(A, s*4.6, D0, .2)
def mush(p, x, y, z, k=1.0): p.lathe([(.26*k, 0), (.24*k, .7*k), (.42*k, .78*k), (.44*k, .92*k), (.3*k, 1.06*k), (0, 1.1*k)], x, y, z, 'y', 22, 'grey')
def track(A, x, z):
    "the catapult's girder: a deep plated box with a row of holes, its rails, the two lattice struts of its car"
    y0, y1, za, zf = 12.16, 12.96, z-7.6, z+6.9
    for e in (-1, 1): plate3(A, [(x+e*.62, y0+.25, za), (x+e*.62, y0, za+.7), (x+e*.62, y0, zf-.4), (x+e*.62, y0+.2, zf), (x+e*.62, y1, zf), (x+e*.62, y1, za)], .07); A.beam((x+e*.62, y1+.03, za), (x+e*.62, y1+.03, zf), .2, .09, 'grey'); A.beam((x+e*.62, y0+.06, za+.7), (x+e*.62, y0+.06, zf-.4), .16, .08, 'grey')
    for e in (-1, 1): [(A.push(T(x+e*.66, y1-.22, c) @ RY(e*pi/2)), A.lathe([(.11, 0), (.11, .01), (0, .01)], 0, 0, 0, 'z', 14, 'black'), A.pop()) for c in [lerp(za+.6, zf-.6, i/15) for i in range(16)]]
    for i in range(13): c = lerp(za+.4, zf-.4, i/12); A.beam((x-.62, y1-.1, c), (x+.62, y1-.1, c), .08, .1, 'grey'); A.beam((x-.62, y0+.06, min(max(c, za+.8), zf-.5)), (x+.62, y0+.06, min(max(c, za+.8), zf-.5)), .07, .08, 'grey')
    A.lathe([(.3, -.62), (.3, .62)], x, y0+.42, za+.25, 'x', 18, 'dark'); A.lathe([(.26, -.62), (.26, .62)], x, y0+.45, zf-.22, 'x', 18, 'dark')
def crane_(out):
    "her aircraft crane, to starboard by the hangar: a post with a sheave at its head, a cranked plate jib lying forward from it"
    C = P('Crane'); out.append(C); C.crease = 30; x, z = -7.45, -25.4; on = MD; C.lathe([(.72, on(7, z)-.05), (.72, 9.6), (.55, 9.9), (.42, 12.1), (.5, 12.2), (.5, 12.4), (0, 12.45)], x, 0, z, 'y', 32, 'grey'); [C.box(1.3, .25, .8, x+.5, v, z, .05, 'grey') for v in (7.0, 9.2)]
    C.push(T(0, -.75, 0)); C.box(.7, .5, .7, x, 13.35, z, .06, 'grey'); [C.lathe([(.55, -.05), (.6, -.02), (.6, .02), (.55, .05), (.2, .04), (.2, -.04), (.55, -.05)], x+e, 14.0, z+.05, 'x', 28, 'grey') for e in (-.2, .2)]; [C.beam((x+e*.36, 13.5, z), (x+e*.36, 14.05, z+.05), .08, .3, 'grey') for e in (-1, 1)]; C.lathe([(.14, -.42), (.14, .42), (0, .42)], x, 14.0, z+.05, 'x', 14, 'grey'); C.pop()
    pts = [Vector(v) for v in ((x, 10.35, z+.75), (x+.35, 11.2, -21.2), (x+.95, 12.55, -16.0), (x+1.05, 12.6, -15.0), (x+1.5, 11.6, -12.3), (x+1.9, 10.5, -10.0))]; boom(C, pts, [.3, .5, .62, .62, .46, .22], .8); [C.beam((x, 10.3, z), tuple(pts[0]), .5, .5, 'grey') for _ in (0,)]; C.box(1.5, .8, 1.1, x, 10.35, z+.35, .06, 'grey')
    for e in (-.2, 0, .2): C.tube([(x+e, 13.8, z+.1), (pts[2].x+e, pts[2].y+.75, pts[2].z), tuple(pts[-1]+Vector((e*.4, .35, 0)))], .016, 4, 'rail')
    t = pts[-1]; [C.lathe([(.32, -.05), (.32, .05), (0, .05)], t.x+e, t.y+.1, t.z, 'x', 20, 'dark') for e in (-.15, .15)]; C.rod(tuple(t), (t.x, D0+1.6, t.z+.1), .02, 4, 'rail'); C.box(.24, .4, .2, t.x, D0+1.5, t.z+.1, .04, 'dark')


# ---- the hangar ------------------------------------------------------------------------------------------------------------------------------------
HX, HA, HF = 6.2, -31.9, -18.0
def hangar(out):
    A = P('Hangar'); out.append(A); A.crease = 30; on = MD; y = 10.75; m = [(HX, HF), (HX, HA), (-HX, HA), (-HX, HF)]; wall(A, m, lambda x, z: on(x, z)-.06, y-.1); deck_(A, [(x*1.03, z+(.12 if z > -20 else 0)) for x, z in m], y, .1, 'deck')
    # the barrel of its roof: canvas-pale plates on a low kerb, a seam across it where the two leaves meet
    w, h = 5.5, 1.0; n = 26; pr = lambda k, d=0.0: [(k*w*math.copysign(abs(math.cos(t))**.8, math.cos(t)), y+.28+d+h*max(0, math.sin(t))**.8) for t in [pi*i/n for i in range(n+1)]]; R = [[(a, b, c) for a, b in pr(1)] for c in (HA+.02, HF-.25)]; q = pr(1); za, zf = HA+.05, HF-.2
    V = [(a, b, c) for c in (za, zf) for a, b in q]; A.add(V, [(i, i+1, n+2+i, n+1+i)[::-1] if 0 else (n+1+i, n+2+i, i+1, i) for i in range(n)], 'smooth'); body(A, [[(a, b, c) for a, b in q+[(-w, y-.02), (w, y-.02)]] for c in (za+.0, za+.06)]); body(A, [[(a, b, c) for a, b in q+[(-w, y-.02), (w, y-.02)]] for c in (zf-.06, zf)]); [A.beam((s*w, y+.14, za), (s*w, y+.14, zf), .08, .3, 'grey') for s in S2_]
    for c, r, mt in ((zf, .07, 'grey'), (za+.05, .07, 'grey'), (lerp(za, zf, .47), .05, 'dark')): A.tube([(a, b+.01, c) for a, b in q], r, 6, mt)
    for c in [lerp(za, zf, i/9) for i in range(1, 9)]: A.tube([(a, b+.006, c) for a, b in q], .018, 4, 'smooth')
    for s in S2_:
        rail_(A, M_([(HX+.06, HF), (HX+.06, HA+.2)], s), y, .62, 1.55); W = ((HX, HF), (HX, HA))
        for t0, t1 in ((.1, .3), (.4, .6), (.7, .9)): vent(A, *W, t0, t1, 9.35, 10.3, 3, s)
        [(A.box(.12, .62, .6, s*(HX+.05), 6.9, lerp(HF, HA, t), .03, 'smooth'), A.box(.04, .46, .44, s*(HX+.12), 6.9, lerp(HF, HA, t), .02, 'grey')) for t in (.05, .2, .28, .69, .76)]; A.tube([(s*(HX+.05), 8.1, -26.4), (s*(HX+.05), 8.05, -31.8)], .04, 6, 'grey')
        x, v, z = s*7.15, on(7, -23.3), -23.3; A.box(.5, .08, 4.2, x, v+.55, z, .02, 'grey'); [A.beam((x+e*.2, v, z+f), (x, v+.52, z+f), .05, .05, 'grey') for e in (-1, 1) for f in (-1.7, 1.7)]; ladder(A, s*5.5, D0+.2, y, HF+.02, 'z+'); rail_(A, M_([(HX, HF+.1), (2.6, HF+.1)], s), y, 1.0, 1.1)
    # the shutter in its face
    A.box(7.6, 3.1, .1, 0, 9.05, HF+.06, .02, 'grey'); [A.cube(7.5, .03, .14, 0, 7.7+.3*i, HF+.06, 'grey') for i in range(10)]


# ---- her after house: the stands at its shoulders, the eight-sided drum, the after director ---------------------------------------------------------------
AH = [(6.2, -31.8), (6.35, -33), (6.3, -38.7), (3.05, -42.7)]
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 28; on = MD; m = whole(AH); wall(A, m, lambda x, z: on(x, z)-.06, D1+.2); y = D1+.3; deck_(A, m, y, .14, 'lino')
    ST = [(6.3, -30.9), (7.35, -31.0), (7.85, -31.7), (8.0, -33.2), (7.85, -34.5), (6.95, -35.45), (6.3, -35.6)]
    for s in S2_:
        q = smooth(ST, 2, 80); x, z = GUNS['aa37m'][2][:2]; screen_(A, M_(q, s), y-.6, y+.85, c=(s*x, z, y)); f = M_(q, s); k = lambda t, v: [(s*(6.3+(abs(a)-6.3)*t), v, z+(b-z)*(.72+.28*t)) for a, b in f]; A.loft([k(.1, y-1.5), k(.9, y-.66), k(1, y-.6)], 'grey', caps=True); A.prism(f, y-.06, y+.01, 'lino'); seat_(A, s*x, y, z, .9);
        plate_(A, M_([(6.35, -35.6), (6.3, -38.7), (4.85, -40.5)], s), y-.1, y+.55, th=.07); pts = M_([(4.85, -40.5), (3.05, -42.7)], s); plate_(A, pts, y-.1, lambda a, b: y+1.45, th=.07)
        for t in (.1, .36, .62, .88): a_, b_ = [lerp(pts[0][i], pts[1][i], t) for i in (0, 1)]; A.beam((a_*.94, y, b_+.35), (a_*.985, y+1.35, b_+.06), .05, .07, 'grey')
        along(A, [(6.3, -33), (6.3, -38.7)], 9.6, (.05, .35, .62, .9)) if s > 0 else None; along(A, [(6.3, -38.7), (3.05, -42.7)], 9.4, (.62, .85)) if s > 0 else None; [A.box(.1, .75, .6, s*6.32, 8.0, z, .03, 'dark') for z in (-32.6, -37.0)]; trunks(A, (6.3, -33), (6.3, -38.7), (.93,), 6.3, s)
        for i in range(3): c = -35.4-.36*i; A.lathe([(.15, 0), (.15, 1.45), (.07, 1.62), (.07, 1.75), (0, 1.75)], s*6.6, on(6.6, c)+.05, c, 'y', 14, 'dark')
        A.beam((s*6.72, on(6.6, -35.7)+.8, -35.2), (s*6.72, on(6.6, -35.7)+.8, -36.3), .05, .08, 'grey')
        x_, z_, w = wallspot((6.3, -38.7), (3.05, -42.7), .32); A.push(T(s*x_, D0+.05, z_) @ RY(s*w)); A.door(0, 0, 0, 'z+', .72, 1.65); A.pop()
        for x, z, a in ((4.9, -32.5, .2), (4.5, -35.6, 1.2)): locker_(A, s*x, y, z, 1.5, 1.05, .9, s*a)
        sight(A, s*5.1, y, -38.2, s*1.6, 1.0); sight(A, s*3.5, y, -40.6, s*2.6, 1.0)
    plate_(A, [(3.05, -42.7), (-3.05, -42.7)], y-.1, y+1.45, th=.07); [A.beam((e, y, -42.35), (e, y+1.35, -42.64), .05, .07, 'grey') for e in (-2.2, -1.1, 0, 1.1, 2.2)]; [eye(A, e, 9.2, -42.72, pi, .18) for e in (-1.9, 1.9)]; A.door(0, D0+.05, -42.71, 'z-', .74, 1.7)
    o = [(0, -34.95), (1.35, -35.0), (2.2, -36.3), (2.3, -38.6), (1.75, -40.6), (.75, -41.55), (0, -41.6)]; q = mirror(smooth(o, 1, 70)); wall(A, q, y, 13.0); deck_(A, q, 13.05, .08, 'deck'); [(A.push(T(s*x, 12.5, z) @ RY(s*w)), A.cube(.55, .12, .05, 0, 0, .02, 'black'), A.pop()) for s in S2_ for x, z, w in ((2.28, -37.2, pi/2), (2.06, -39.5, pi/2+.27), (1.28, -41.08, pi/2+.8))]; ladder(A, 2.0, y+.1, 13.0, -35.95, 'x+'); A.box(.05, .4, .55, 2.3, 11.9, -37.6, .02, 'canvas')
    director_(A, 13.05, -38.5, -1, hl=2.25, hw=1.72, h0=.95, h1=3.15)


# ---- her mainmast ----------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    N = P('Mainmast'); out.append(N); N.crease = 34; y0 = D1+.3; N.lathe([(.7, y0), (.7, y0+.15), (.58, y0+.35), (.54, 20.0), (.62, 20.05), (.62, 21.6), (.5, 21.7)], 0, 0, ZM, 'y', 30, 'grey'); N.lathe([(.5, 21.7), (.44, 24.0), (.27, 34.0), (.2, 39.9), (.26, 39.95), (.26, 40.1), (.06, 40.15), (.05, 42.2), (0, 42.25)], 0, 0, ZM, 'y', 30, 'dark')
    for s in S2_: N.tube([(s*2.35, y0, -36.0 if 0 else -35.3), (s*.3, 20.1, ZM-.35)], .25, 14, 'grey'); N.lathe([(.45, 0), (.45, .1), (.28, .3)], s*2.35, y0, -35.3, 'y', 20, 'grey')
    N.push(T(0, 0, ZM+.56)); N.cube(.5, 9.0, .03, 0, 15.4, .02, 'dark'); N.rungs(0, y0+.3, 21.5, 0, 'z+', .42, .33, .14); N.pop(); N.rungs(0, 21.9, 39.5, ZM-.4, 'z-', .34, .36, .14)
    # the lamps' platform: round-ended, drawn to a beak before the mast, on a trussed underside
    y = 20.35; o = [(0, -31.0), (.45, -31.0), (1.7, -31.9), (2.9, -33.5), (3.1, -35.4), (2.55, -36.9), (1.3, -37.55), (0, -37.7)]; q = mirror(smooth(o, 2, 70)); deck_(N, q, y, .16, 'deck'); k = lambda f, v: [(x*f, v, -33.6+(z+33.6)*f) for x, z in q]; N.tube(k(.62, y-.95), .07, 6, 'grey', closed=True); K0, K1 = k(.95, y-.12), k(.62, y-.95); [N.beam(K0[i], K1[i], .06, .09, 'grey') for i in range(0, len(q), 2)]; [N.beam((s*.3, y-1.5, ZM-.2), (s*1.9, y-.3, -36.6), .1, .14, 'grey') for s in S2_]
    rail_(N, [(x*.97, -34+(z+34)*.97) for x, z in q if z < -31.5] if 0 else both([(x*.97, -34+(z+34)*.97) for x, z in smooth(o, 2, 70) if x > .5][::-1]) if 0 else [(x*.97, -34+(z+34)*.97) for x, z in q][1:-1], y, 1.0, .8)
    for s in S2_: LAMPS.append((s*1.75, y+.02, -35.4)); N.lathe([(.85, 0), (.85, .06), (0, .06)], s*1.75, y, -35.4, 'y', 36, 'grey'); N.tube([(s*.4, y+.3, -31.9), (s*3.7, y+.35, -27.6)], .08, 9, 'grey')
    # a ringed loop aerial under the spread, the great spread itself: two spars out aft and a third across their ends
    N.ring(.62, .06, 0, 24.3, ZM-1.05, 'x', 30, 7, 'grey'); N.rod((0, 23.7, ZM-1.05), (0, 24.9, ZM-1.05), .035, 6, 'grey'); N.rod((0, 24.3, ZM-1.65), (0, 24.3, ZM-.3), .035, 6, 'grey')
    h = Vector((0, 26.1, ZM-.45)); N.box(.4, .5, .5, 0, 26.1, ZM-.35, .06, 'grey'); E = [Vector((s*8.15, 34.55, -42.3)) for s in S2_]; [N.loft([[tuple(c+Vector((r*math.cos(t), r*math.sin(t), 0))) for t in [2*pi*i/12 for i in range(12)]] for c, r in ((h, .14), (h.lerp(e, .5), .13), (e, .07))], 'dark', caps=True) for e in E]; N.tube([E[0]+Vector((.25, 0, 0)), E[1]-Vector((.25, 0, 0))], .08, 9, 'dark'); N.tube([h, Vector((0, 29.6, -37.6))], .07, 8, 'dark'); [N.rod(tuple(h.lerp(e, .38)), (0, 29.6, -37.6), .018, 4, 'rail') for e in E]
    # her yards: a long one athwart and two shorter slung under it with their rows of droppers, the cage above
    for a, b, r in (((-6.45, 32.25, -29.6), (4.5, 31.9, -35.7), .085), ((-4.5, 31.75, -30.9), (7.5, 31.2, -36.7), .085)):
        a, b = Vector(a), Vector(b); N.tube([a, a.lerp(b, .5), b], r, 9, 'dark'); d = Vector((0, .85, 0))
        for t0, t1 in ((.0, .26), (.66, 1)): q = [a.lerp(b, lerp(t0, t1, i/5)) for i in range(6)]; [N.rod(tuple(c), tuple(c-d), .018, 4, 'dark') for c in q]; N.rod(tuple(q[0]-d), tuple(q[-1]-d), .018, 4, 'dark')
        t = -a.x/(b.x-a.x); c = a.lerp(b, t); N.beam((0, c.y, ZM), tuple(c), .22, .26, 'dark')
    c = [(x*math.cos(.5)+z*math.sin(.5), ZM-.35+z*math.cos(.5)-x*math.sin(.5)) for x, z in ((1.0, .8), (1.0, -.8), (-1.0, -.8), (-1.0, .8))]; deck_(N, c, 32.35, .06, 'dark'); rail_(N, c+c[:1], 32.35, .85, .7); N.tube([(0, 37.6, ZM), (0, 37.7, ZM-1.0), (0, 36.6, ZM-1.0)], .035, 6, 'dark')
