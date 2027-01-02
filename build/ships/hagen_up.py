"""Steel Currents: Naval Battles. KMS Hagen's upperworks (Remodeled), traced off the owner's five pictures of her: one camera each was solved for them together, and the
places and heights below were read through them. A tall plain block behind Bruno with a bulwarked red deck on it, the curved bridge with its row of square windows over that,
a slim tower carrying the admiral's bridge, two stands and the searchlight in a tub, a broad foretop with the director on it; two funnels with raked dark caps, each in a
long house with white shoulders and floats strapped up them; boats on a deck over her waist; a round-ended house aft with the after director. Plain plate all through.
Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole
from scharnhorst_up import at_, deck_, plate_, rail_, oval_, stack, hoop, ladder, ringbuoy, solid
from kurfurst_up import arc, eye, along, louvre
from hannover_up import both, X_, M_, beads, jalousie, reel, chest, boxes, pane, smooth, motorboat, egg
from traced import glazed, body
import raider_up as ru
from raider_up import S2_, dome, side_house, funnel, crane, boat_deck, gig, chocks, davits, stalk, finder, framed, mattress

LAMPS = []; MD = None; GUNS = {}                                       # (hagen.py hands over her weather deck and her guns)
DL, DT, DB, DW, DX = 8.1, 12.8, 12.9, 15.5, 17.2                      # the deck of the low house, the top of her long side house, the red deck on the block, the open bridge, the deck of the box over it
FF, FA = (2.13, 3.45, 5.35), (-32.45, 3.2, 5.05)                       # each funnel's middle, half broad, half long
ZM = -39.3
foot = lambda x, z: MD(x, z)-.06
def round_(q): return both(q[::-1])                                     # an outline given from her middle line out and aft, as one run from side to side round its front


def knees(p, q, y, ts, drop=1.1, out=.95, s=1):
    "three-cornered brackets under an overhang, at shares of a wall's length"
    for t in ts:
        for a, b in zip(q, q[1:]):
            x, z, w = wallspot(a, b, t)
            with p.at(T(s*x, y, z) @ RY(s*w)): p.side([(0, 0), (out, 0), (out, -.12), (0, -drop)], .07, 0, mat='grey')
def netted(p, q, y0, y1, n=3):
    "a light open screen: three rails on close uprights, a wire net between them"
    for j in range(n+1): p.tube(at_(q, lerp(y0, y1, j/n)), .028 if 0 < j < n else .04, 5, 'grey')
    for a, b in zip(q, q[1:]):
        l = math.dist(a, b); m = max(1, round(l/.16)); [p.rod((lerp(a[0], b[0], i/m), y0, lerp(a[1], b[1], i/m)), (lerp(a[0], b[0], i/m), y1, lerp(a[1], b[1], i/m)), .028 if i % 8 == 0 else .012, 4, 'grey') for i in range(m+1)]
def screen(p, q, y0, y1, th=.08, rim=.055, ribs=0, inside=1):
    plate_(p, q, y0, y1, th=th)
    if rim: p.tube(at_(q, y1), rim, 7, 'dark')


# ---- the low house round Bruno, the long side house abaft it ------------------------------------------------------------------------------
LOW = [(7.15, 22.6), (6.55, 26.2), (6.35, 31.0), (6.15, 36.4), (5.85, 40.9), (4.8, 43.9), (2.45, 46.1), (0, 47.3)]
def lower(out):
    A = P('Superstructure_Deck'); out.append(A); A.crease = 30; o = smooth(LOW, 2, 60); W = mirror([(0, 22.5)]+o); A.prism(W, foot, DL-.1, 'grey', bottom=False, top=False); deck_(A, W, DL, .16, 'wood'); A.tube(at_(W, lambda x, z: MD(x, z)+.05), .05, 6, 'grey', closed=True)
    for s in S2_:
        # the stand for the 2 cm grown out of its side, its screen, and the plate screen round its bow
        x, z = GUNS['aa30q'][1][:2]; A.lathe([(1.5, foot(x, z)), (1.5, DL-.5), (1.72, DL-.16), (1.72, DL), (0, DL)], s*x, 0, z, 'y', 52, 'grey'); A.lathe([(1.66, DL), (0, DL+.012)], s*x, 0, z, 'y', 52, 'wood'); rail_(A, M_(arc(x, z, 1.6, math.radians(-8), math.radians(172), 26), s), DL, 1.0, .9)
        q = [(6.0, 38.6), (5.75, 41.0), (4.7, 43.95), (2.4, 46.05), (0, 47.2)]; screen(A, M_(smooth(q, 2, 60), s), DL-.02, DL+.62, .07, .045); rail_(A, M_([(6.25, 36.6), (6.25, 31.2)], s), DL, 1.0, 1.5); rail_(A, M_([(6.5, 26.4), (7.05, 23.1)], s), DL, 1.0, 1.5)
        along(A, LOW[1:4], 7.1, (.1, .62, .85)) if s > 0 else None; along(A, LOW[4:], 7.1, (.12, .3, .52, .74)) if s > 0 else None
        for z_, x_ in ((32.6, 6.29), (41.7, 5.6)): A.door(s*x_, MD(x_, z_)+.1, z_, X_(s), .74, 1.7)
        with A.at(T(s*6.9, 0, 24.9) @ RY(s*(pi/2-.18))): A.rungs(0, MD(7, 25)+.2, DL-.2, .02, 'z+', .5, .3, .14)
        for x_, z_, a in ((5.1, 24.6, .1), (4.3, 34.7, 0), (4.6, 27.3, .3)): chest(A, s*x_, DL, z_, a*s, 1.2, .8, .8)
        ringbuoy(A, s*5.25, 7.0, 43.0, 'x'); 
        # the long side house: one plain wall from her bridge to her fore funnel's house
        x1 = 7.12; A.wall(M_([(x1, 23.95), (x1, -.4)][::-1] if s > 0 else [(x1, 23.95), (x1, -.4)], s), lambda a, b: foot(a, b), DT-.08, .1)
        for v in (DL, 10.1, 11.25): A.tube([(s*(x1+.02), v, 22.7), (s*(x1+.02), v, -.3 if v < 9 else 4.6)], .024, 5, 'grey')
        for z_ in (21.9, 20.2, 19.1, 16.9, 15.9, 8.2, 6.4): eye(A, s*(x1+.0), 7.25, z_, s*pi/2, .15)
        for z_ in (18.35, 17.35, 15.35, 12.3): A.box(.05, .5, .34, s*(x1+.03), 7.25, z_, .05, 'black'); A.tube([(s*(x1+.05), 7.25+b*.27, z_+a*.19) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .025, 5, 'grey', closed=True)
        for z_ in (21.4, 19.3, 16.3, 14.3, 12.5, 7.5, 5.5): eye(A, s*x1, 9.5, z_, s*pi/2, .15)
        for z_ in (8.9, 7.8, 6.8, 5.9, 4.9): eye(A, s*x1, 11.85, z_, s*pi/2, .15)
        ladder(A, s*x1, MD(7, 15)+.3, DT-.2, 15.0, X_(s)); A.door(s*x1, MD(7, 10)+.1, 10.4, X_(s), .76, 1.75); A.door(s*x1, MD(7, 23)+.1, 3.6, X_(s), .76, 1.75) if False else None
        for z_ in (13.6, 9.4):                                          # spare barrels in their clips
            for v in (6.75, 7.05): A.rod((s*(x1+.16), v, z_-1.2), (s*(x1+.16), v, z_+1.2), .085, 9, 'dark'); [A.ring(.11, .03, s*(x1+.16), v, z_+e, 'z', 12, 5, 'grey') for e in (-.95, -.3, .3, .95)]
        # a shutter-sided trunk below the stand, its foot on the wall
        A.box(.75, 1.2, 1.3, s*(x1+.3), 10.85, 11.3, .05, 'grey')
    deck_(A, mirror([(0, 23.2), (7.2, 23.2), (7.2, -.45), (0, -.45)]), DT, .14, 'wood')
    for s in S2_:
        rail_(A, M_([(7.1, 8.4), (7.1, 4.6)], s), DT, 1.0, 1.3)
        # the catwalk slung outboard abaft the block: a tray on brackets, netted all along, a round basket at its after end
        q = [(7.15, 22.7), (8.55, 22.7), (8.75, 21.9), (8.75, 17.2)]+[(7.95+.8*math.cos(t), 17.2-.95*math.sin(t)) for t in [pi*i/12 for i in range(1, 13)]]; f = M_(q, s); deck_(A, f, 12.5, .1, 'deck'); netted(A, f[1:], 12.55, 13.5)
        for z_ in (21.6, 19.4, 17.3): A.side([(7.12, 12.42), (8.6, 12.42), (8.6, 11.5), (7.12, 10.2)], .07, 0, mat='grey') if False else solid(A, [(s*7.12, 12.42, z_-.04), (s*8.6, 12.42, z_-.04), (s*7.12, 11.0, z_-.04), (s*7.12, 12.42, z_+.04), (s*8.6, 12.42, z_+.04), (s*7.12, 11.0, z_+.04)], [(0, 1, 2), (3, 5, 4), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)])
        netted(A, f[3:], 13.5, 13.95, 1)
        # the stand for her 5.5 cm twin: a deep shield in three flats, its floor carried on a flared apron
        x, z = GUNS['aa55'][0][:2]; o = [(7.1, 14.7), (8.35, 14.1), (9.75, 13.0), (10.0, 12.3), (10.0, 10.7), (9.75, 10.0), (8.35, 9.1), (7.1, 8.7)]; g = lambda k, v: [(s*(7.1+(a-7.1)*k), v, 11.7+(b-11.7)*(.55+.45*k)) for a, b in o]
        body(A, [g(.02, 11.55), g(.5, 11.75), g(.9, 12.05), g(1, 12.32)]); A.prism(M_(o, s), 12.3, 12.5, 'grey'); A.prism(M_([(7.1+(a-7.1)*.98, b) for a, b in o], s), 12.49, 12.52, 'wood'); plate_(A, M_(o, s), 12.3, 13.42, th=.09); A.tube(at_(M_(o, s), 13.42), .05, 6, 'grey'); [A.cube(.1, .85, .07, s*(a-.07), 12.95, b, 'grey') for a, b in ((9.9, 12.3), (9.9, 11.5), (9.9, 10.7))]; A.lathe([(1.2, 12.5), (1.2, 12.58), (0, 12.58)], s*x, 0, z, 'y', 40, 'grey')
        A.box(.12, 1.3, 1.4, s*7.1, 12.3, 15.35, .04, 'grey')
        for x_, z_ in ((6.4, 8.0), (6.4, 7.0)): chest(A, s*x_, DT, z_, pi/2, .9, .6, .65)
        boxes(A, s*6.45, DT, 5.3, 3)
        dome(A, s*7.75, 9.9, 15.75, 2.3, 1.96, 1.52); A.lathe([(.2, 9.1), (1.0, 9.35), (1.52, 9.95)], s*7.75, 0, 2.3, 'y', 52, 'grey')
        reel(A, s*6.35, DT, -.0+.75, .62, .7, 'x') if False else None


# ---- her bridge: the block, the curved bridge on it, the box over that ---------------------------------------------------------------------------
NOSE = [(7.8, 22.75), (7.35, 23.95), (3.35, 29.15), (0, 29.25)]
CURVE = [(5.72, 22.3), (5.1, 24.6), (5.2, 26.0), (4.75, 26.95), (3.9, 27.45), (2.8, 27.72), (1.5, 27.86), (0, 27.9)]
def even(q, d):
    "an outline walked in equal steps of about `d`, its ends kept"
    L_ = [0.0]; [L_.append(L_[-1]+math.dist(a, b)) for a, b in zip(q, q[1:])]; n = max(1, round(L_[-1]/d)); o = []
    for i in range(n+1):
        t = L_[-1]*i/n; k = max(0, next((k for k in range(len(q)-1) if L_[k+1] >= t-1e-9), len(q)-2)); f = (t-L_[k])/max(1e-9, L_[k+1]-L_[k]); o.append((lerp(q[k][0], q[k+1][0], f), lerp(q[k][1], q[k+1][1], f)))
    return o
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; lo = mirror([(0, 23.9), (7.33, 23.9)]+NOSE[2:]); up_ = mirror([(0, 22.7), (7.8, 22.7)]+NOSE[1:]); YT = 14.1
    B.prism(lo, DL-.06, DB, 'grey', bottom=False, top=False); B.tube(at_(lo, DL+.05), .05, 6, 'dark', closed=True); beads(B, [(x*1.002, z+.004) for x, z in lo], (9.55, 10.95, 11.95), .03); B.prism(up_, 12.72, DB-.03, 'grey'); deck_(B, up_, DB, .12, 'lino')
    q = [(7.1, 22.72)]+NOSE; B.wall(both(q)[::-1] if False else [(-x, z) for x, z in q]+[(x, z) for x, z in q[::-1][1:]], DB-.1, lambda x, z: YT, .1); B.tube(at_(both(q), YT), .065, 7, 'dark')
    for i in range(1, 8): z = 22.7+.85*i; w = 7.2 if z < 24 else lerp(7.2, 3.3, (z-23.95)/5.2); B.cube(2*w, .012, .025, 0, DB+.003, z, 'grey')
    for s in S2_:
        a, b = NOSE[1], NOSE[2]; [(B.push(T(s*(wallspot(a, b, t)[0]), (DB+YT)/2, wallspot(a, b, t)[1]) @ RY(s*wallspot(a, b, t)[2])), B.box(.07, 1.05, .16, 0, 0, -.16, .02, 'grey'), B.pop()) for t in [(i+.5)/8 for i in range(8)]]; [B.box(.07, 1.05, .16, s*x, (DB+YT)/2, 29.02, .02, 'grey') for x in (.7, 2.0)]; [B.box(.16, 1.05, .07, s*7.55, (DB+YT)/2, z, .02, 'grey') for z in (23.3,)]
        along(B, NOSE[1:3], 11.45, (.16, .52, .84)) if s > 0 else None; along(B, NOSE[1:3], 9.05, (.16, .5)) if s > 0 else None; along(B, NOSE[2:], 9.05, (.5,)) if s > 0 else None
        x, z, w_ = wallspot(NOSE[1], NOSE[2], .13)
        with B.at(T(s*x, 0, z) @ RY(s*w_)): B.rungs(0, DL+.3, 12.6, .02, 'z+', .5, .3, .13)
        for x, z in ((6.3, 24.3), (4.4, 26.95+.9), (2.3, 28.65)): B.lathe([(.14, 0), (.1, .1), (.08, .9), (.15, .95), (.15, 1.12), (0, 1.16)], s*x, DB, z, 'y', 14, 'grey'); B.box(.34, .22, .3, s*x, DB+1.22, z, .04, 'grey')
    # the bridge itself, hollow behind its windows
    Y0, ys, yh, Y1 = DB-.02, 14.82, 15.34, DW-.05; cv = CURVE[:1]+even(smooth(CURVE[1:-1]+[(0, 27.92)], 2, 60), .83); fr = cv[1:]; glazed(B, both(fr), Y0, ys, yh, Y1, pitch=2.0, inside=(0, 24), th=.12, mull=.15); gl = [(x-.16 if x > .01 else 0, z-.16) for x, z in fr]; B.wall(round_(gl), ys-.04, yh+.04, .03, 'glass')
    rear = mirror([(0, 22.9), (5.55, 22.9)]); B.wall([(-5.6, 22.9), (5.6, 22.9)], Y0, Y1, .1)
    for s in S2_: B.wall(M_([(5.72, 22.3), (5.1, 24.6)], s), Y0, Y1, .1); B.door(s*5.5, DB+.02, 23.3, X_(s), .7, 1.7)
    fl = mirror([(0, 22.3)]+cv); B.prism(fl, DW-.1, DW-.01, 'grey'); B.prism(fl, DW-.012, DW, 'lino', bottom=False)
    # the bulwark of the open bridge, its rim dark; along its flank it meets the house behind
    w = both(cv); w = [(x*1.012, 24+(z-24)*1.012) for x, z in w]; B.wall(w if w[0][0] < 0 else w[::-1], DW-.05, 16.5, .1); B.tube(at_(w, DW-.03), .045, 6, 'grey'); B.tube(at_(w, 16.5), .065, 7, 'dark'); [B.box(.9, .02, .6, s*x, DW+.012, z, .005, 'canvas') for s in S2_ for x, z in ((1.0, 23.6), (4.25, 24.2))]
    for s in S2_:
        x, z = GUNS['aa30q'][2][:2]; B.lathe([(.9, 0), (.9, .06), (0, .06)], s*x, DW, z, 'y', 32, 'grey'); [B.box(.55, .75, .5, s*a, DW+.38, c, .05, 'grey') for a, c in ((4.55, 25.5), (4.75, 23.3), (1.7, 26.9))]; [(B.lathe([(.12, 0), (.08, .1), (.08, .8)], s*a, DW, c, 'y', 12, 'grey'), B.box(.36, .2, .3, s*a, DW+.9, c, .04, 'grey')) for a, c in ((.9, 27.3), (2.6, 27.05), (3.8, 26.75))]
    # the house behind: its flanks run back past the tower to the fore funnel
    HO = [(0, 7.0), (4.25, 7.0), (4.75, 9.4), (5.72, 14.2), (5.72, 22.35), (0, 22.35)]; B.prism(mirror(HO), DT-.02, 16.3, 'grey', bottom=False, top=False); B.tube(at_(mirror(HO), DT+.06), .05, 6, 'grey', closed=True); deck_(B, mirror([(0, 7.0), (4.25, 7.0), (4.75, 9.4), (5.72, 14.2), (5.72, 22.35), (0, 22.35)]), 16.35, .12, 'wood')
    for s in S2_:
        for z, v in ((21.3, 14.35), (19.9, 14.2), (18.6, 14.0), (17.3, 14.35), (15.2, 14.1), (21.0, 15.7), (17.6, 15.7)): eye(B, s*5.72, v, z, s*pi/2, .15)
        B.box(.06, .3, 1.15, s*5.76, 15.0, 18.7, .02, 'red'); B.box(.12, .24, .2, s*5.8, 15.0, 17.95, .03, 'canvas'); ringbuoy(B, s*5.8, 13.65, 18.9, 'x'); B.box(.06, 1.35, .6, s*5.75, 13.9, 16.1, .02, 'canvas'); B.door(s*5.72, DT+.05, 15.0, X_(s), .74, 1.75)
        B.lathe([(0, 14.95), (.62, 14.95), (.62, 16.35), (.54, 16.35), (.54, 15.3), (0, 15.3)], s*6.36, 0, 15.0, 'y', 32, 'grey'); eye(B, s*4.55, 14.2, 8.5, s*(pi/2+.1), .15)
        # the walk beside the tower, planked, on brackets, railed
        o = M_([(4.9, 9.5), (6.15, 9.9), (6.5, 11.0), (6.5, 15.2), (5.7, 15.4)], s); rail_(B, M_([(4.85, 9.4), (5.68, 14.2)], s), 16.35, .9, 1.2)
    # the box over it: a grey deck behind a low screen, its two flanks swept back
    ih = mirror([(0, 7.4), (3.7, 7.4), (4.35, 9.2), (5.0, 12.6), (5.0, 16.5), (0, 16.5)]); B.prism([(x*.996, z) for x, z in ih], 16.3, DX-.1, 'grey', bottom=False, top=False); deck_(B, ih, DX, .14, 'wood')
    for s in S2_: rail_(B, M_([(3.65, 7.5), (4.3, 9.2), (4.95, 12.6), (4.95, 16.3)], s), DX, 1.0, 1.1); [eye(B, s*5.0, 16.78, z, s*pi/2, .15) for z in (18.4, 15.0)]; B.box(.5, .9, .5, s*2.6, DX+.45, 12.6, .05, 'grey')
    BX = [(5.0, 16.4), (5.0, 18.0), (4.85, 19.9), (4.4, 21.65), (1.8, 22.2), (0, 22.6)]; bx = mirror([(0, 16.4)]+BX); B.prism(bx, 16.3, DX-.1, 'grey', bottom=False, top=False); deck_(B, bx, DX, .14, 'deck'); r = both(BX[1:]); B.wall(r if r[0][0] < 0 else r[::-1], DX-.1, lambda x, z: 18.1 if z > 19.8 else lerp(17.75, 18.1, (z-16.4)/3.4), .09); B.tube([(x, 18.1 if z > 19.8 else lerp(17.75, 18.1, (z-16.4)/3.4), z) for x, z in r], .05, 6, 'grey'); rail_(B, r, 18.05, .55, 1.3)
    B.lathe([(1.45, 16.2), (1.45, DX), (1.38, DX)], 0, 0, 21.6, 'y', 44, 'grey') if False else None
    for s in S2_:
        x, z = GUNS['aa30q'][3][:2]; B.lathe([(1.15, 15.75), (1.5, 16.15), (1.5, DX-.02), (0, DX)], s*(x+1.05), 0, z, 'y', 44, 'grey'); B.lathe([(.9, 0), (.9, .06), (0, .06)], s*x, DX, z, 'y', 32, 'grey'); [B.box(.7, .9, .6, s*a, v, c, .05, 'grey') for a, v, c in ((1.9, 16.0, 22.75), (3.6, 17.65, 17.3))]
        B.box(1.5, .1, 1.0, s*2.9, 18.2, 21.5, .03, 'grey') if s < 0 else None; B.push(T(s*3.05, DW, 23.2) @ RY(0)); [B.rod((s*(-.32+.0), .0, .0), (s*(-.32), 1.9, -.75), .035, 6, 'grey'), B.rod((s*.32, 0, 0), (s*.32, 1.9, -.75), .035, 6, 'grey')]; [B.cube(.64, .04, .16, 0, .2+.29*i, -.08-.115*i, 'grey') for i in range(6)]; B.pop()
    x, z = GUNS['aa30q'][-1][:2]; B.lathe([(.9, 0), (.9, .5), (0, .5)], 0, DX, z, 'y', 32, 'grey')
    # the lamp's stage before the funnel, planked, on a house of its own
    sg = mirror([(0, 5.6), (5.1, 5.6), (5.5, 7.4), (5.3, 9.3), (4.75, 10.6), (0, 10.6)]); deck_(B, sg, 15.2, .14, 'wood'); [rail_(B, M_([(5.05, 5.9), (5.42, 7.4), (5.22, 9.2), (4.75, 10.5)], s), 15.2, 1.0, 1.0) for s in S2_]; [B.door(s*4.45, DT+.05, 7.9, X_(s), .72, 1.7) for s in S2_]
    for s in S2_: B.lathe([(.4, 0), (.4, .08), (.28, .16), (.28, 1.15), (.4, 1.22), (.4, 1.5), (.2, 1.65), (0, 1.68)], s*4.9, 15.2, 10.0, 'y', 22, 'grey')


# ---- her tower --------------------------------------------------------------------------------------------------------------------------------
def stadium(w, za, zf, n=20, sq=1.0): r = w; return [(w*math.cos(t), zf-r*sq+r*sq*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(w*math.cos(t), za+r*sq+r*sq*math.sin(t)) for t in [pi+pi*i/n for i in range(n+1)]]
AB = [(0, 19.5), (3.2, 19.4), (3.75, 18.7), (4.45, 17.1), (4.45, 15.9), (3.4, 14.3)]                                     # the admiral's bridge at its windows
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 26; t = stadium(1.88, 11.5, 17.95); B.prism(t, 16.3, 24.0, 'grey', bottom=False, top=False); B.tube(at_(t, 16.45), .05, 6, 'grey', closed=True); beads(B, [(x*1.003, z) for x, z in t], (18.3, 19.4, 22.9, 23.6)); u = stadium(1.86, 12.5, 17.9); B.prism(u, 23.9, 26.95, 'grey', bottom=False, top=False); beads(B, [(x*1.004, z) for x, z in u], (25.9,)); deck_(B, t, 24.0, .1, 'deck')
    an = mirror([(0, 9.9), (1.05, 9.95), (1.25, 10.4), (1.25, 12.2), (0, 12.2)]); B.prism(an, 16.3, 24.3, 'grey', bottom=False, top=False); deck_(B, an, 24.35, .1, 'deck'); beads(B, [(x*1.004, z) for x, z in an], (21.6,))
    for s in S2_:
        for z, v in ((15.9, 26.0), (14.1, 26.0), (14.0, 24.6)): eye(B, s*1.86, v, z, s*pi/2, .17)
        for z, v in ((15.6, 23.2), (13.9, 21.9), (16.1, 18.9), (13.2, 18.4)): eye(B, s*1.88, v, z, s*pi/2, .16)
        eye(B, s*1.25, 24.0-.9, 10.9, s*pi/2, .16); eye(B, s*1.25, 20.9, 11.2, s*pi/2, .16); B.door(s*1.88, 16.4, 14.4, X_(s), .74, 1.75); ladder(B, s*1.25, 16.5, 24.1, 10.45, X_(s)); ladder(B, s*1.9, 20.3, 23.8, 16.9, X_(s)); B.box(.4, 1.0, .5, s*2.02, 17.3, 12.4, .04, 'canvas')
        B.tube([(s*1.7, 25.3, 11.9), (s*1.9, 20.6, 8.9)], .07, 8, 'grey')
    admiral(B); stands(B); foretop(B); director_(B); foremast(B)
def admiral(B):
    "the bridge across her tower's front: windows in a wall that leans out over its foot, wings with a quad in a round end, a netted walk about it over the windows and a long band back to the mast"
    y0, ys, yh, y1 = 20.25, 21.5, 22.25, 22.85; A_ = round_(AB); k = lambda q, f: [(x*f, 15.0+(z-15.0)*f) for x, z in q]; f0 = mirror([(0, 13.9), (3.0, 13.9)]+[(x*.84, 15+(z-15)*.86) for x, z in AB[::-1]])
    glazed(B, A_, ys-.25, ys, yh, y1, pitch=.78, inside=(0, 15.5), th=.11, mull=.27, blank=()); gl = [(x-.15 if x > .01 else 0, z-.15) for x, z in AB]; B.wall(round_(gl), ys-.05, yh+.05, .03, 'glass')
    # the apron under the sills, leaning in to the floor, seen from inside as well
    lo = [(x*.84, 15+(z-15)*.86) for x, z in AB]; n = len(A_); P0, P1 = at_(round_(lo), y0), at_(A_, ys-.2); V = P0+P1+[(x*.985, y, 15+(z-15)*.985) for x, y, z in P0]+[(x*.985, y, 15+(z-15)*.985) for x, y, z in P1]
    def fac(a, b, c, d, out=1): u = (Vector(V[b])-Vector(V[a])).cross(Vector(V[d])-Vector(V[a])); m = Vector(V[a])-Vector((0, V[a][1], 14)); return (a, b, c, d) if (u.dot(m) > 0) == (out > 0) else (d, c, b, a)
    B.add(V, [fac(i, i+1, n+i+1, n+i) for i in range(n-1)]+[fac(2*n+i, 2*n+i+1, 3*n+i+1, 3*n+i, -1) for i in range(n-1)], 'grey')
    fl = mirror([(0, 13.9)]+[(3.0, 13.9)]+lo[::-1]); deck_(B, fl, y0, .14, 'deck'); g = [(x*.5, y0-1.1, 15.2+(z-15.2)*.5) for x, z in fl]; B.loft([g, [(x*.97, y0-.13, 15+(z-15)*.97) for x, z in fl]], 'grey', caps=False); B.prism(mirror([(0, 13.9), (3.35, 14.2)]+[(a, b) for a, b in AB[::-1]]), y1-.02, y1+.08, 'deck'); B.tube(at_(A_, y1+.03), .05, 6, 'grey')
    # the walk over the windows, out on brackets, netted; wipers' rails and boxes under it
    wk = [(0, 20.35), (3.6, 20.25), (4.35, 19.2), (5.15, 17.3), (5.15, 15.9)]; B.prism(round_(wk)+[(-AB[4][0], AB[4][1])]+both(AB[:5])[::-1][1:-1]+[(AB[4][0], AB[4][1])], y1+.0, y1+.07, 'deck') if False else None
    for a, b, c, d in zip(wk, wk[1:], AB, AB[1:]):
        for s in S2_: B.prism(M_([a, b, d, c], s), y1, y1+.07, 'deck')
    netted(B, round_(wk), y1+.1, y1+1.0, 2); B.tube(at_(round_(wk), y1+.03), .05, 6, 'grey')
    for s in S2_:
        for (a, b), (c, d) in zip(wk[1:], AB[1:]): B.beam((s*c, y1-.55, d), (s*(a-.06), y1, b-.05), .06, .08, 'grey')
        # the wing: a deep screen sweeping out from the sill to a round end about the quad, then back in; planked, a rail where it opens
        x, z = GUNS['aa20q'][0][:2]; w = arc(x+.05, z+.15, 1.72, math.radians(30), math.radians(168), 24); e = [(2.9, 18.25)]+w+[(3.6, 13.6), (1.8, 13.6), (1.8, 18.0)]; deck_(B, M_(e, s), y0+.02, .16, 'wood'); plate_(B, M_(w, s), y0-.18, y0+1.15, th=.08); B.tube(at_(M_(w, s), y0+1.15), .05, 6, 'grey'); rail_(B, M_([(2.95, 18.25), w[0]], s), y0+.02, 1.1, .8)
        B.lathe([(.75, 0), (.75, .06), (0, .06)], s*x, y0+.02, z, 'y', 30, 'grey'); [B.beam((s*1.85, y0-1.3, c), (s*lerp(4.6, 5.6, (c-13.9)/3.2), y0-.14, c), .1, .14, 'grey') for c in (14.3, 15.7, 17.1)]
        # the band: a tall plain screen back along the tower to the walk before the mast
        bd = [(2.62, 14.7), (2.62, 9.2), (2.2, 8.55)]; rail_(B, M_([w[-1], (3.6, 13.65), (2.7, 13.65)], s), y0+.02, 1.1, .8); plate_(B, M_(bd, s), y0-.2, y0+1.25, th=.08); B.tube(at_(M_(bd, s), y0+1.25), .045, 6, 'grey'); dk = M_([(1.2, 14.7), (2.6, 14.7), (2.58, 9.2), (2.15, 8.5), (0, 8.4), (0, 10.0), (1.2, 10.0)], s); deck_(B, dk, y0, .14, 'deck'); B.box(.34, .34, .3, s*2.6, y0+1.05, 10.3, .03, 'red')
        o = M_([(2.45, 9.9), (4.1, 9.3), (4.2, 6.9), (2.3, 7.2)], s); deck_(B, o, y0-.55, .08, 'deck'); netted(B, o[1:3], y0-.5, y0+.45, 2); netted(B, o[:2], y0-.5, y0+.45, 2); B.tube([(s*4.1, y0-.5, 8.1), (s*2.45, y0-1.7, 9.6)], .05, 7, 'grey')
        ladder(B, s*.9, y0+.1, y1, 18.0, 'z+') if False else None
    B.box(1.7, .7, .5, 0, y0+.55, 18.2, .04, 'dark'); [(B.lathe([(.16, 0), (.1, .12), (.1, .9), (.2, 1.0), (.2, 1.15), (0, 1.2)], x, y0, 18.45, 'y', 16, 'grey')) for x in (-1.9, 1.9)]


def stands(B):
    "over it the two round stands for her quads, their screens tailing aft along the tower, and the searchlight's bowl between them on the tower's nose"
    y = 24.0; x, z = GUNS['aa30q'][4][:2]
    for s in S2_:
        r = 1.95; w = [(1.9, 20.35), (2.7, 20.05)]+arc(x, z, r, math.radians(-15), math.radians(122), 24)+[(4.4, 15.6), (2.35, 13.9), (1.95, 13.6)]; w = smooth(w, 2, 50); o = M_(w+[(1.4, 13.6), (1.4, 20.3)], s); deck_(B, o, y, .2, 'deck'); cx, cz = 3.4, 17.6; k = lambda f, v: [(s*(1.5+(abs(a)-1.5)*f), v, 17+(b-17)*f) for a, b in o]; B.loft([k(.25, y-1.15), k(.78, y-.45), k(.99, y-.18)], 'grey', caps=False)
        plate_(B, M_(w, s), y-.45, y+1.42, th=.08); B.tube(at_(M_(w, s), y+1.42), .05, 6, 'grey'); B.tube(at_(M_(w, s), y-.42), .05, 6, 'grey'); B.lathe([(.9, 0), (.9, .06), (0, .06)], s*x, y, z, 'y', 32, 'grey'); [B.box(.5, .8, .5, s*a, y+.4, c, .05, 'grey') for a, c in ((2.3, 16.6), (3.0, 15.5))]
    yl = 24.5; zl = 20.75; q = [(1.95, 18.4), (1.95, zl)]+[(1.95*math.cos(t), zl+1.95*math.sin(t)) for t in [pi/2*i/16 for i in range(1, 16)]]+[(0, zl+1.95)]; o = mirror([(0, 18.0), (1.95, 18.0)]+q); B.prism(o, 23.55, yl-.1, 'grey', bottom=True, top=False); deck_(B, o, yl, .12, 'deck'); sw = round_([(0, zl+1.95)]+[(1.95*math.cos(t), zl+1.95*math.sin(t)) for t in [pi/2*i/16 for i in range(15, 0, -1)]]+[(1.95, zl), (1.9, 19.2)]); plate_(B, sw, yl-.1, 25.35, th=.08); B.tube(at_(sw, 25.35), .05, 6, 'grey'); k = lambda f, v: [(a*f, v, 18.6+(b-18.6)*f) for a, b in o]; B.loft([k(.45, 22.5), k(.8, 23.1), k(1, 23.47)], 'grey', caps=False); beads(B, [(a*1.004, 20+(b-20)*1.004) for a, b in o], (23.6,), .04); B.lathe([(1.0, 0), (1.0, .45), (.7, .55), (0, .55)], 0, yl, 21.2, 'y', 40, 'grey'); LAMPS.append((0, yl+.55, 21.2, 0))
    ladder(B, .5, yl+.1, 26.9, 17.86, 'z+')
    for s in S2_:
        # the plates that lean from the join of a stand and the lamp's bowl up under the foretop
        for V in ([(1.4, 26.9, 18.35), (1.2, 26.9, 17.5), (1.95, 25.3, 20.55), (1.95, 25.3, 19.4)], [(2.9, 26.75, 16.6), (1.7, 26.75, 16.9), (2.3, 25.35, 20.2), (1.95, 25.35, 19.3)]): q = [(s*a, b, c) for a, b, c in V]; n = (Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[0])).normalized()*.035; solid(B, [tuple(Vector(p)+n) for p in q]+[tuple(Vector(p)-n) for p in q], [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6)])
        B.box(.9, 1.5, 1.1, s*1.9, 24.95, 17.6, .05, 'grey')
        B.lathe([(.16, 0), (.18, .3), (.3, .62), (.36, .66), (.3, .68), (.14, .32), (0, .3)], -.55, 23.9, 22.6, 'z', 22, 'grey') if s > 0 else None
    # the signal spars standing out of them
    for s in S2_: framed(B, (s*6.0, 23.95, 18.2), (s*8.95, 23.95, 19.75), .75, .075, 4); framed(B, (s*.7, 24.3, 22.5), (s*.12, 24.24, 24.25), .0+.5, .05, 3) if s > 0 else None
    B.tube([(0, 23.3, 22.5), (0, 23.3, 24.5)], .05, 7, 'grey'); B.lathe([(0, 0), (.1, .05), (.1, .15), (0, .2)], 0, 23.3, 24.45, 'z', 12, 'grey')


TOP = [(0, 18.95), (1.7, 18.75), (2.55, 18.0), (2.85, 17.0), (3.2, 16.35), (4.1, 15.35), (4.9, 14.4), (5.1, 12.2), (4.95, 9.5)]
def foretop(B):
    "her foretop: a broad planked deck behind a deep plain bulwark that dips abaft its shoulders, a round-fronted house in its middle"
    y = 26.95; q = smooth(TOP, 3, 75); rim = lambda x, z: 28.55 if z > 17.1 else (lerp(28.13, 28.55, (z-16.4)/.7) if z > 16.4 else 28.13); bot = lambda x, z: 26.8 if z > 15 else lerp(26.4, 26.8, max(0, (z-9.5)/5.5)); zo = 9.6
    o = mirror([(0, 10.1), (2.0, 10.1), (2.5, 9.6)]+q[::-1]); deck_(B, o, y, .12, 'wood'); k = lambda f, v: [(a*f, v, 14.2+(b-14.2)*f) for a, b in o]; B.loft([k(.42, 25.7), k(.8, 26.3), k(.985, 26.75), k(.985, y-.1)], 'grey', caps=True); w = round_(q); B.wall(w if w[0][0] < 0 else w[::-1], bot, rim, .1); B.tube(at_(w, rim), .07, 8, 'dark'); B.tube(at_(w, bot), .045, 6, 'grey')
    # ribs inside her bulwark
    for s in S2_:
        for a, b in zip(q[::3], q[1::3]): x, z, h = wallspot(a, b, .5); B.push(T(s*x, 0, z) @ RY(s*h)) if False else None
        d = [(3.0, 27.55), (4.9, 27.55)]; B.box(.16, 1.0, 4.0, s*5.1, 27.05, 12.2, .03, 'grey'); [B.cube(.03, .9, .05, s*5.19, 27.05, z, 'grey') for z in (11.2, 13.2)]; [B.beam((s*1.72*math.sin(t), 25.1, 13.25+1.72*math.cos(t)), (s*4.6*math.sin(t), 26.5, 13.6+4.2*math.cos(t)), .09, .14, 'grey') for t in (.95, 1.55, 2.15)]
        rail_(B, M_([(4.9, 9.55), (2.5, 9.6), (2.0, 10.05), (.3, 10.15)], s), y, 1.05, .8); B.tube([(s*5.0, y-.55, 9.7), (s*4.6, y-1.35, 9.2), (s*2.2, y-.85, 9.0)], .05, 6, 'grey')
        for x, z in [g[:2] for g in GUNS['aa20q'][1:3]]: B.lathe([(.75, 0), (.75, .06), (0, .06)], s*x, y, z, 'y', 30, 'grey')
        framed(B, (s*5.45, 27.0, 10.3), (s*9.3, 26.9, 6.15), .8, .1, 6); B.rod((s*9.2, 26.9, 6.3), (s*9.9, 27.2, 5.6), .025, 5, 'grey')
        B.tube([(s*.25, 28.3, 22.15), (s*1.9, 27.9, 18.7)], .045, 7, 'grey'); B.tube([(s*.1, 28.3, 22.15), (s*.9, 27.0, 18.8)], .045, 7, 'grey')
    B.lathe([(0, 0), (.1, .05), (.1, .15), (0, .2)], 0, 28.2, 22.15, 'y', 12, 'grey')
    h = mirror([(0, 11.6), (2.0, 11.6), (2.4, 12.2), (2.45, 14.5), (2.4, 15.0)]+[(2.4*math.cos(t), 15.0+2.45*math.sin(t)) for t in [pi/2*i/18 for i in range(1, 18)]]+[(0, 17.45)]); y1 = 29.45; B.prism(h, y-.02, y1-.08, 'grey', bottom=False, top=False); deck_(B, h, y1, .1, 'deck'); B.tube(at_(h, y+.05), .045, 6, 'grey', closed=True)
    for s in S2_:
        for a in (.3, .95): B.push(T(s*2.4*math.sin(a), 28.9, 15.0+2.46*math.cos(a)) @ RY(s*a)); B.cube(.42, .1, .04, 0, 0, 0, 'black'); B.tube([(c*.23, d*.07, .02) for c, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .02, 5, 'grey', closed=True); B.pop()
        B.push(T(s*2.45, 28.9, 14.0) @ RY(s*pi/2)); B.cube(.42, .1, .04, 0, 0, 0, 'black'); B.pop(); B.door(s*2.44, y+.03, 13.0, X_(s), .68, 1.7); ladder(B, s*1.2, y+.1, y1, 11.6, 'z-'); rail_(B, M_([(2.35, 12.3), (1.95, 11.7), (.2, 11.7)], s), y1, .9, .8)
        for x, z in ((1.55, 16.1), (2.0, 12.7), (1.0, 12.1)): B.lathe([(.24, 0), (.2, .32), (.28, .38), (.24, .58), (0, .62)], s*x, y1, z, 'y', 18, 'grey')
        for x, z in ((2.2, 17.6), (.9, 18.35)): B.box(.5, .8, .45, s*x, y+.4, z, .05, 'grey')
def director_(B): finder(B, 29.45, 13.85, 16.15)


def foremast(B):
    "the pole mast, stepped on a stage before her funnel and raked a little aft, its two yards, its struts"
    z0 = 7.85; rr = lambda v: lerp(.37, .15, (v-15.2)/23.4); at = pole(B, (0, 15.2, z0), (0, 38.6, z0-.9), rr); B.lathe([(.11, 0), (.11, .18), (.045, .3), (.03, 2.75), (0, 2.8)], 0, 38.5, z0-.9, 'y', 10, 'grey'); [B.lathe([(rr(v)+.06, -.08), (rr(v)+.1, 0), (rr(v)+.06, .08)], 0, v, at(v).z, 'y', 22, 'grey') for v in (21.0, 27.2, 36.0)]
    B.tube([(-1.2, 38.62, z0-.9), (1.2, 38.62, z0-.9)], .04, 7, 'grey')
    for e in (-.17, .17): B.tube([tuple(at(v)+Vector((e, 0, -lerp(.52, .32, (v-16)/22)))) for v in (16.0, 27, 37.0)], .022, 5, 'grey')
    for i in range(63): v = 16.2+.333*i; c = at(v)+Vector((0, 0, -lerp(.52, .32, (v-16)/22))); B.rod((-.17, c.y, c.z), (.17, c.y, c.z), .018, 4, 'grey')
    z = at(36.05).z+.3; framed(B, (-2.32, 36.05, z), (2.32, 36.05, z), .75, .075, 8); B.box(.5, .2, .35, 0, 36.05, z-.15, .04, 'grey'); [B.rod((s*2.3, 36.05, z), (s*3.0, 36.1, z-.3), .022, 5, 'grey') for s in S2_]
    [B.tube([(s*1.0, 36.55, z-.1), (s*2.3, 36.62, z-.5)], .035, 6, 'grey') for s in S2_]
    for s in S2_: [B.tube([(s*1.0, a, 10.0), (s*.2, b, at(b).z+.25)], .085, 9, 'grey') for a, b in ((24.1, 19.7), (21.0, 19.2))]; B.beam((s*1.15, 20.0, 9.6), (s*.25, 20.0, 7.9), .1, .1, 'grey')
    st = mirror([(0, 6.3), (1.2, 6.4), (1.45, 7.2), (1.4, 9.6), (0, 9.6)]); deck_(B, st, 19.35, .1, 'deck'); [netted(B, M_([(1.4, 9.5), (1.42, 7.2), (1.15, 6.4)], s), 19.4, 20.4, 2) for s in S2_]


# ---- her two long houses and the funnels in them -----------------------------------------------------------------------------------------------
def fore_funnel(out):
    A = P('Funnel_Fore'); out.append(A); A.crease = 32; z, a, b = FF; yp = 17.0
    # the long house low on her deck, its white shoulders, the floats up them; its flat roof
    for s in S2_: side_house(A, s, -14.3, -.35, None, rafts=(-1.5, -3.65, -5.8, -7.95, -10.1, -12.25), rake=.55)
    deck_(A, mirror([(0, -13.75), (7.25, -13.75), (7.25, -.4), (0, -.4)]), 11.5, .1, 'deck'); A.wall([(-7.2, -13.8), (7.2, -13.8)], foot, 11.45, .1)
    for s in S2_:
        rail_(A, M_([(7.2, -.8), (7.2, -13.6)], s), 11.5, 1.0, 1.8); [boxes(A, s*6.3, 11.5, c, 2) for c in (-5.6, -7.6, -9.7, -11.7)]; reel(A, s*6.35, 11.5, -.0-1.0, .8, .9, 'z'); A.box(.95, .5, 1.9, s*6.5, 11.78, -3.3, .1, 'canvas')
        ladder(A, s*9.12, MD(9, -9)+.3, 9.3, -8.95, X_(s)); [eye(A, s*9.1, 7.55, c, s*pi/2, .16) for c in (-3.7, -5.0, -7.6, -12.1)]; A.lathe([(.12, 0), (.16, .12), (0, .2)], s*9.1, 7.55, -6.5, X_(s)[0] if s > 0 else '-x', 14, 'bronze'); [A.beam((s*9.25, 8.8, c-.3), (s*9.25, 8.8, c+.3), .05, .08, 'canvas') for c in (-10.6,)]; ringbuoy(A, s*9.2, 6.9, -13.6, 'x'); A.door(s*9.1, MD(9, -2)+.1, -2.1, X_(s), .74, 1.75)
        # the chambers under the boat deck abaft it, and its ladders
        A.box(3.6, 4.6, 3.4, s*6.2, 8.1, -14.6, .05, 'grey'); A.cube(2.6, 1.9, .06, s*6.3, 9.3, -16.31, 'dark'); rail_(A, M_([(5.0, -16.45), (7.6, -16.45)], s), 7.7, .9, .9); A.stairs((s*5.9, MD(6, -17)+.1, -18.6), (s*5.9, 11.0, -16.4), .8)
    # the louvred house her uptakes come through, and the skirted casing before it
    lv = mirror([(0, -6.85), (4.3, -6.85), (4.52, -6.6), (4.75, 1.3), (0, 1.3)]); R = [at_(lv, 11.45), [(x*.97, 14.2, zz) for x, zz in lv], [(x*.94, yp-.1, zz) for x, zz in lv]]; A.loft(R, 'grey', caps=False)
    for s in S2_:
        for i, (z0, z1) in enumerate(((-6.2, -4.25), (-4.1, -3.15), (-3.0, -1.25), (-1.1, .75))):
            for v0, v1 in ((13.7, 15.7),)+(((12.0, 13.45),) if i < 3 else ()):
                x = lerp(4.55, 4.72, (((z0+z1)/2)+6.6)/7.9)*lerp(1, .94, ((v0+v1)/2-11.45)/5.5)
                with A.at(T(s*(x+.02), (v0+v1)/2, (z0+z1)/2) @ RZ(s*.045) @ RY(s*(pi/2-.03))):
                    l, h = z1-z0, v1-v0; n = round(h/.24); A.cube(l, h, .05, 0, 0, 0, 'dark'); [A.box(l-.04, .12, .2, 0, -h/2+h*(j+.5)/n, .03, .02, 'canvas') for j in range(n)]; A.tube([(p_*l/2, q_*h/2, .03) for p_, q_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .04, 6, 'grey', closed=True)
    ck = oval_(a+.75, b+.95, z, .08, 80); ck = [(x, c) for x, c in ck]; stack(A, [(DT-.02, a+1.15, b+1.3, 0), (DT+.45, a+.55, b+.7, 0), (13.6, a+.1, b+.15, 0), (yp-.5, a+.05, b+.05, 0), (yp, a+.02, b+.02, 0)], z, sq=.08, n=92, caps=False); hoop(A, a+1.12, b+1.27, z, DT+.05, .05, .08)
    # the platform round her, grey, its rim curved in under, out to a round stand for a lamp each side before her
    lx, lz = 5.15, 8.85; rim = [(0, 9.3), (2.0, 9.2), (3.5, 9.9)]+arc(lx, lz, 1.35, math.radians(-45), math.radians(128), 20)+[(5.35, 6.2), (5.45, 2.0), (5.3, -3.0), (4.95, -5.2), (4.45, -6.6), (4.1, -6.95), (0, -7.0)]; pl = mirror(rim); deck_(A, pl, yp+.04, .16, 'deck'); k = lambda f, v: [(x*f, v, 1.2+(c-1.2)*f) for x, c in pl]; A.loft([k(.86, yp-.75), k(.96, yp-.4), k(.995, yp-.1)], 'grey', caps=False)
    for s in S2_:
        rail_(A, M_(rim[2:-1], s), yp+.04, 1.0, 1.15); A.lathe([(.8, 0), (.8, .1), (.5, .2), (.5, .25), (0, .25)], s*lx, yp+.04, lz, 'y', 36, 'grey'); LAMPS.append((s*lx, yp+.24, lz, s)); x, c = GUNS['aa20q'][3][:2]; A.lathe([(1.0, yp), (1.0, yp+.28), (0, yp+.3)], s*x, 0, c, 'y', 36, 'grey')
    o = funnel(A, FF, yp, 18.1, (21.9, 20.24, 3.25, 4.95, 2.0), [(-1.35, 5.0, .72), (1.35, 4.6, .72), (-1.35, .9, .72), (1.35, .55, .72), (0, -1.75, (1.2, .62))], ribs=False, bands=(17.55,))
    for s in S2_:
        with A.at(T(s*(a+.14), 0, 3.3) @ RY(s*pi/2)): A.rungs(0, yp+.2, 20.2, .02, 'z+', .42, .33, .16)
        A.box(.25, 1.0, .5, s*(a-.1), 17.75, -1.2, .04, 'grey'); A.box(.2, .5, .4, s*(a-.15), 17.95, -2.0, .03, 'white'); boxes(A, s*3.5, 16.95, -5.8, 1) if False else None


def after_funnel(out):
    A = P('Funnel_After'); out.append(A); A.crease = 32; z, a, b = FA; yh = 12.95
    for s in S2_: side_house(A, s, -38.55, -27.35, None, rafts=(-32.5, -34.95, -37.3), rake=.42)
    deck_(A, mirror([(0, -38.55), (7.25, -38.55), (7.25, -27.35), (0, -27.35)]), 11.5, .1, 'deck'); [A.wall([(-7.2, c), (7.2, c)], foot, 11.45, .1) for c in (-27.4, -38.5)]
    for s in S2_:
        [boxes(A, s*6.35, 11.5, c, 2) for c in (-35.3, -37.3)]; rail_(A, M_([(7.15, -31.2), (7.15, -38.4), (4.2, -38.4)], s), 11.5, 1.0, 1.6); ladder(A, s*9.12, MD(9, -36)+.3, 9.3, -35.6, X_(s)); eye(A, s*9.1, 7.1, -36.3, s*pi/2, .2); ringbuoy(A, s*9.2, 6.55, -37.0, 'x'); [A.tube([(s*9.2, 6.0, c), (s*9.2, 7.4, c), (s*9.28, 7.65, c-.15)], .05, 7, 'canvas') for c in (-37.75, -38.0)]
        # a brow stowed along its foot, a coil of netting by it
        [A.beam((s*9.3, v, -28.5), (s*9.3, v, -35.2), .07, .09, 'wood') for v in (6.05, 6.75)]; [A.beam((s*9.3, 6.05, -28.7-.36*i), (s*9.3, 6.75, -28.7-.36*i), .05, .06, 'wood') for i in range(18)]; A.box(.35, .9, 1.0, s*9.35, 6.3, -27.95, .04, 'wood')
        stalk(A, s*10.28, 7.9, 13.55, -28.75); A.beam((s*9.0, 9.6, -28.75), (s*10.28, 9.6, -28.75), 1.6, 1.2, 'grey')
        # the stand for her after 5.5 cm twin: a planked round on a stem, a low curb and a rail
        x, c = GUNS['aa55'][1][:2]; A.lathe([(.55, 11.4), (.55, 12.2), (1.4, 12.55), (2.05, 12.78), (2.1, 12.85), (2.1, yh+.28), (2.0, yh+.28), (2.0, yh)], s*x, 0, c, 'y', 52, 'grey'); A.lathe([(2.0, yh), (0, yh+.01)], s*x, 0, c, 'y', 52, 'wood'); A.lathe([(1.0, yh), (1.0, yh+.06), (0, yh+.06)], s*x, 0, c, 'y', 36, 'grey'); [A.rod((s*(x+2.05*math.sin(t)), yh+.2, c+2.05*math.cos(t)), (s*(x+2.05*math.sin(t)), yh+1.2, c+2.05*math.cos(t)), .028, 5, 'rail') for t in [lerp(.2, 2.9, i/8) for i in range(9)]]
        louvre(A, s, 9.13, 6.5, 8.7, -30.2, -31.2) if False else None
    # the deck abaft her at the after stand's height, out to a stand for a quad each side
    pf = [(0, -41.2), (4.55, -41.2), (5.9, -40.6), (6.6, -39.3), (6.55, -36.9), (5.2, -35.9), (4.2, -33.5), (0, -33.5)]; deck_(A, mirror(pf), yh, .16, 'wood'); A.prism(mirror([(0, -40.8), (4.3, -40.8), (5.1, -39.8), (5.1, -36.6), (0, -36.6)]), 11.4, yh-.1, 'grey', bottom=False, top=False)
    for s in S2_:
        rail_(A, M_([(1.0, -41.1), (4.5, -41.1), (5.85, -40.5), (6.5, -39.3), (6.45, -37.0), (5.2, -36.0)], s), yh, 1.0, 1.1); x, c = GUNS['aa30q'][5][:2]; A.lathe([(.9, 0), (.9, .06), (0, .06)], s*x, yh, c, 'y', 32, 'grey'); chest(A, s*4.2, yh, -35.7, .2, 1.5, .7, .8); chest(A, s*5.9, yh, -37.2, pi/2, 1.0, .7, .6); A.stairs((s*5.5, 8.15, -42.6), (s*5.5, yh, -40.9), .7)
    # her casing, skirted to the house; the lamp's platform about her forward half
    stack(A, [(11.45, a+.65, b+.75, 0), (12.0, a+.2, b+.25, 0), (12.5, a+.02, b+.02, 0), (15.0, a+.02, b+.02, 0)], z, sq=.08, n=92, caps=False); yl = 15.15
    lx, lz = 6.05, -28.75; rim = [(0, -26.6), (2.4, -26.6), (4.3, -27.3)]+arc(lx, lz, 1.35, math.radians(-35), math.radians(160), 22)+[(4.6, -31.3), (3.3, -32.2)]; pl = mirror([(0, -32.2)]+rim[::-1]); deck_(A, pl, yl, .16, 'deck'); k = lambda f, v: [(x*f, v, -29.6+(c+29.6)*f) for x, c in pl]; A.loft([k(.5, yl-3.2), k(.72, yl-1.5), k(.985, yl-.12)], 'grey', caps=False)
    for s in S2_: rail_(A, M_(rim[1:-1], s), yl, 1.0, 1.1); A.lathe([(.8, 0), (.8, .1), (.5, .2), (.5, .25), (0, .25)], s*lx, yl, lz, 'y', 36, 'grey'); LAMPS.append((s*lx, yl+.2, lz, s)); A.lathe([(.42, 0), (.42, 2.9), (.5, 2.95), (.5, 3.15), (.3, 3.3), (0, 3.32)], s*3.45, yl-.0, -27.5, 'y', 26, 'grey')
    funnel(A, FA, 15.0, 17.3, (21.1, 19.46, 2.95, 4.62, -32.6), [(-1.15, -29.9, .68), (1.15, -30.2, .68), (-1.15, -33.0, .66), (1.15, -33.25, .66), (0, -35.5, (1.75, .95))], ribs=True, bands=(16.2,))
    for s in S2_:
        with A.at(T(s*(a+.14), 0, -32.9) @ RY(s*pi/2)): A.rungs(0, yh+.2, 19.6, .02, 'z+', .42, .33, .16)
        A.lathe([(.13, 0), (.13, .8), (.3, .9), (.3, 1.05), (0, 1.1)], s*(a+.15), 15.3, -34.0, 'y', 16, 'grey'); A.tube([(s*(a-.25), 14.1, -35.6), (s*(a-.05), 16.6, -35.6), (s*(a+.3), 17.1, -36.3)], .08, 8, 'grey')


# ---- between them ------------------------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Boat_Deck'); out.append(A); A.crease = 30; y = 11.45; boat_deck(A, 5.75, y, -27.35, -13.75)
    C = P('Cranes'); out.append(C); C.crease = 30
    for s in S2_: crane(C, s, 10.6, -11.25, MD(10.6, -11.25), 11.0, (7.7, 16.3, -21.65), (5.9, 12.3, -27.3)); davits(C, s, 14.05, -9.6, -2.0, MD(14, -6), 9.3, 11.5)
    F = P('Boats'); out.append(F); F.crease = 34
    for x, z, l in ((3.55, -13.1, 11.2), (-3.55, -13.1, 11.2), (0, -12.4, 10.6)): motorboat(F, x, y+.55, z-.2, l, 2.9, 1.75, 0); chocks(F, x, y, z, l, 2.6, .3)
    for x in (-4.1, -1.38, 1.38, 4.1): gig(F, x, y+.5, -22.9, 8.5, 2.1, .95); chocks(F, x, y, -22.9, 8.5, 1.7, .25)
    for s in S2_:
        v = MD(12, -6); gig(F, s*11.95, v+.55, -5.9, 8.2, 2.2, 1.0); chocks(F, s*11.95, v, -5.9, 8.2, 1.7, .3); [F.lathe([(.17, 0), (.24, .2), (.2, .4), (.06, .5), (.06, .62), (0, .64)], s*9.95, v, -6.2-.45*i, 'y', 16, 'red') for i in range(3)]
        for c, xx in ((0, 5.4), (0, 8.0)): reel(F, s*xx, MD(7, -25.4), -25.5, 1.05, 1.5, 'z')
    catapult(out, -19.7)


def catapult(out, z, xe=9.0, x=11.2, runs=(6.4, 5.9)):
    "the catapult laid athwart her waist, its pale ends, a turntable let into the deck at either end and the rails her planes' trolley runs on"
    K = P('Catapult'); out.append(K)
    def truss(x0, x1, yb, yt, g=.95):
        n = max(3, round(abs(x1-x0)/1.25)); xs = [lerp(x0, x1, i/n) for i in range(n+1)]
        for e in (-g, g):
            K.beam((x0, yt, z+e), (x1, yt, z+e), .13, .13, 'dark'); K.beam((x0, yb, z+e), (x1, yb, z+e), .12, .12, 'dark')
            for i, (a, b) in enumerate(zip(xs, xs[1:])): K.beam((a, yb if i % 2 else yt, z+e), (b, yt if i % 2 else yb, z+e), .07, .07, 'dark')
            [K.beam((a, yb, z+e), (a, yt, z+e), .07, .07, 'dark') for a in xs]
        for i, a in enumerate(xs): K.beam((a, yt, z-g), (a, yt, z+g), .08, .08, 'dark'); K.beam((a, yb, z-g), (a, yb, z+g), .08, .08, 'dark'); K.beam((a, yt, z-g*(-1)**i), (xs[i+1], yt, z+g*(-1)**i), .05, .05, 'dark') if i < n else None
    v = MD(5, z); truss(-xe, xe, v+.14, v+.62)
    for s in S2_:
        for e in (-.95, .95): K.tube([(s*xe, v+.62, z+e), (s*(xe+2.6), v+1.0, z+e*.55)], .07, 8, 'canvas'); K.tube([(s*xe, v+.14, z+e), (s*(xe+2.6), v+.85, z+e*.55)], .06, 8, 'canvas')
        K.tube([(s*xe, v+.62, z-.95), (s*(xe+1.4), v+1.0, z), (s*xe, v+.62, z+.95)], .05, 7, 'canvas'); K.beam((s*(xe+2.6), v+.93, z-.6), (s*(xe+2.6), v+.93, z+.6), .12, .22, 'canvas'); K.rod((s*(xe+1.4), v+1.0, z), (s*(xe+1.4), v+1.5, z), .04, 6, 'canvas')
        w = MD(x, z); K.ring(1.75, .07, s*x, w+.06, z, 'y', 56, 7, 'dark'); K.ring(1.5, .05, s*x, w+.05, z, 'y', 56, 6, 'dark'); K.lathe([(1.5, -.02), (1.5, .04), (0, .05)], s*x, w, z, 'y', 52, 'grey'); [K.beam((s*x-1.4, w+.1, z+e), (s*x+1.4, w+.1, z+e), .1, .1, 'dark') for e in (-.6, .6)]
        # the rails her planes' trolley runs on, sunk in the deck, swinging in to the turntable from each house
        for f in (1, -1):
            for e in (0, .95):
                q = [(s*(x+.1-e-(.0 if f > 0 else 0)-1.25*t**1.6), z+f*(1.7+(runs[0] if f > 0 else runs[1])*t)) for t in [i/16 for i in range(17)]]; K.tube([(a, MD(abs(a), b)+.03, b) for a, b in q], .06, 6, 'dark')


# ---- abaft her after funnel: the two-decked house, the after control, her mainmast ---------------------------------------------------------------------------
AL = [(0, -62.95), (3.1, -62.95), (3.22, -62.85), (5.72, -57.45), (5.78, -57.15), (5.78, -38.6), (0, -38.6)]
AU = [(0, -52.95), (1.6, -52.85), (2.95, -52.0), (3.55, -50.4), (3.6, -38.6), (0, -38.6)]
def after(out):
    A = P('After_House'); out.append(A); A.crease = 28; W = mirror(AL); A.prism(W, foot, 7.95, 'grey', bottom=False, top=False); deck_(A, W, 8.05, .16, 'wood'); A.tube(at_(W, lambda x, z: MD(x, z)+.05), .05, 6, 'grey', closed=True); U = mirror(smooth(AU[::-1], 3, 50)[::-1]); A.prism(U, 8.0, 10.2, 'grey', bottom=False, top=False); deck_(A, U, 10.3, .16, 'wood'); A.tube(at_(U, 8.1), .05, 6, 'grey', closed=True); beads(A, [(x*1.003, -50+(z+50)*1.003) for x, z in U], (9.85,))
    for s in S2_:
        rail_(A, M_([(x*.985, -50+(z+50)*.985) for x, z in AL[1:-1]], s), 8.05, 1.0, 1.6); rail_(A, M_([(x*.975, -46+(z+46)*.985) for x, z in smooth(AU[1:-1], 2, 50)], s), 10.3, 1.0, 1.4)
        # along the lower wall: doors, lockers, paravanes on their cradles, bottles; along the upper, barrels, a pale shutter, buoys
        for c in (-41.6, -43.9, -49.4): A.door(s*5.75, MD(5.7, c)+.08, c, X_(s), .8, 1.7); 
        [eye(A, s*5.78, 7.1, c, s*pi/2, .16) for c in (-46.4, -52.5, -55.0)]; w_ = s*(pi/2+.433); [eye(A, s*lerp(3.22, 5.72, t), 7.1, lerp(-62.85, -57.45, t), w_, .16) for t in (.93, .8, .45, .15)]; A.push(T(s*lerp(3.22, 5.72, .3), 6.95, lerp(-62.85, -57.45, .3)) @ RY(w_-s*pi/2)); ringbuoy(A, s*.06, 0, 0, 'x'); A.pop()
        for c, r_ in ((-47.9, 1.35), (-53.4, 1.35)):
            A.lathe([(0, -r_), (.12, -r_+.12), (.2, -r_+.5), (.2, .4), (.1, r_), (0, r_)], s*6.15, 6.75, c, 'z', 18, 'canvas'); A.beam((s*5.75, 6.55, c-.2), (s*6.2, 6.55, c-.2), .12, .1, 'grey'); [A.cube(.03, .55, .3, s*6.15, 6.75, c-r_+.25, 'canvas'), A.cube(.9, .03, .34, s*6.15, 6.75, c+.15, 'canvas'), A.cube(.06, 1.2, .22, s*6.02, 6.9, c+.1, 'canvas')]
        [A.lathe([(.13, 0), (.13, .75), (.06, .85), (.06, .95), (0, .96)], s*(6.0), MD(6, -45)+.02, -44.5-.3*i, 'y', 14, 'red') for i in range(5)]; chest(A, s*6.9, MD(7, -51), -51.0, pi/2, 1.2, .8, .9); chest(A, s*6.7, MD(7, -56.6), -56.6, pi/2-.1, 1.2, .8, .9); ringbuoy(A, s*4.95, 6.9, -60.0, 'x') if False else None
        # the stair down her cut corner, and the long barrel lying along its rail
        q0, q1 = Vector((s*5.62, 7.95, -58.0)), Vector((s*5.25, MD(5, -60.6)+.1, -60.75)); n_ = Vector((s*.907, 0, -.42))
        for e in (.12, .74): A.beam(tuple(q0+n_*e), tuple(q1+n_*e), .05, .2, 'grey'); A.tube([tuple(q0+n_*e+Vector((0, .9, 0))), tuple(q1+n_*e+Vector((0, .9, 0)))], .022, 5, 'grey'); [A.rod(tuple(q0.lerp(q1, k)+n_*e), tuple(q0.lerp(q1, k)+n_*e+Vector((0, .9, 0))), .018, 4, 'grey') for k in (0, .5, 1)]
        for k in range(8): c = q0.lerp(q1, (k+.6)/8.4); A.beam(tuple(c+n_*.14), tuple(c+n_*.72), .2, .035, 'grey')
        m_ = T(s*3.72, 8.55, -60.25) @ RY(s*.43)
        with A.at(m_): A.lathe([(0, -2.25), (.27, -2.25), (.31, -2.1), (.31, 2.1), (.27, 2.25), (0, 2.25)], 0, 0, 0, 'z', 26, 'grey'); [A.box(.5, .32, .12, 0, -.34, c, .02, 'grey') for c in (-1.5, 0, 1.5)]
        [A.lathe([(.3, 0), (.34, .3), (.34, .95), (.26, 1.15), (.12, 1.2), (0, 1.22)], s*(1.3+.75*i), MD(1, -63), -63.35+.28*i, 'y', 20, 'bronze') for i in range(2)]
        for v in (8.85, 9.2): A.rod((s*3.78, v, -43.9), (s*3.78, v, -46.5), .09, 9, 'dark'); [A.ring(.12, .03, s*3.78, v, c, 'z', 12, 5, 'canvas') for c in (-44.2, -44.9, -45.6, -46.2)]
        A.box(.08, 1.75, 1.75, s*3.66, 9.15, -48.3, .02, 'canvas'); [A.box(.16, .09, 1.7, s*3.72, 8.4+.19*i, -48.3, .02, 'canvas') for i in range(9)]; ringbuoy(A, s*3.72, 9.0, -49.9, 'x'); [eye(A, s*3.6, 9.3, c, s*pi/2, .15) for c in (-41.4, -42.3)]; [A.cube(.06, .07, .7, s*3.63, 9.0+.16*i, -40.5, 'grey') for i in range(4)]; A.box(.9, .35, 1.5, s*4.3, 8.25, -46.8, .04, 'grey')
        boxes(A, s*2.95, 10.3, -43.0, 3); boxes(A, s*2.95, 10.3, -47.6, 3); chest(A, s*1.9, 8.05, -53.9, 0, 1.3, 1.0, .9)
    for x, z in ((-1.5, -54.3), (1.7, -60.4)): A.box(1.1, .12, 1.3, x, 8.11, z, .03, 'dark')
    # the after control: a round-fronted casemate, a swept screen before it, and the director on it
    c0 = mirror([(0, -50.8), (1.15, -50.7), (1.75, -49.9), (2.0, -48.4), (2.0, -46.6), (1.75, -45.5), (1.0, -44.95), (0, -44.85)]); c0 = mirror(smooth([(0, -50.8), (1.15, -50.7), (1.75, -49.9), (2.0, -48.4), (2.0, -46.6), (1.75, -45.5), (1.0, -44.95), (0, -44.85)], 3, 60)); A.prism(c0, 10.3, 12.65, 'grey', bottom=False, top=False); deck_(A, c0, 12.72, .1, 'deck'); A.tube(at_(c0, 10.36), .045, 6, 'grey', closed=True)
    for s in S2_:
        for a, b, w in ((1.55, -50.25, pi-.6), (2.01, -47.6, pi/2), (1.6, -45.25, .7)): A.push(T(s*a, 12.1, b) @ RY(s*w)); A.cube(.4, .09, .05, 0, 0, 0, 'black'); A.pop()
        sc = smooth([(3.35, -46.3), (3.3, -43.4), (2.95, -42.3), (2.2, -41.8), (0, -41.7)], 3, 60); plate_(A, M_(sc, s), 10.28, lambda x, z: 12.45 if z > -43.2 else lerp(11.1, 12.45, max(0, (z+46.3)/3.1)), th=.08); A.lathe([(.85, 9.4), (1.15, 10.15), (1.15, 11.3), (1.05, 11.3), (1.05, 10.45), (0, 10.45)], s*3.75, 0, -45.9, 'y', 36, 'grey'); A.lathe([(.14, 0), (.1, .1), (.1, .7), (.24, .8), (.24, 1.05), (0, 1.1)], s*3.75, 10.45, -45.9, 'y', 16, 'grey'); A.cyl(.2, .6, s*3.75, 11.6, -45.9, 'z', 16, .03, 'canvas'); [A.lathe([(.22, 0), (.18, .3), (.26, .36), (.22, .55), (0, .6)], s*x, 12.72, c, 'y', 16, 'grey') for x, c in ((1.1, -50.1), (1.5, -45.9))]
    finder(A, 12.72, -46.55, -49.1, pole=True, half=5.2, fwd=-1)
    # its pole, and the yard on that
    z = -46.9; A.lathe([(.36, 15.25), (.36, 16.9), (.4, 16.95), (.4, 17.05), (.2, 17.1)], 0, 0, z, 'y', 26, 'grey'); at = pole(A, (0, 17.0, z), (0, 22.6, z-.35), lambda v: lerp(.2, .13, (v-17)/5.6)); framed(A, (-2.15, 21.28, z-.0), (2.15, 21.28, z-.0), .8, .07, 4)
    for i in range(18): c = at(17.1+.27*i); A.rod((0, c.y, c.z+.12), (0, c.y, c.z+.38), .025, 5, 'grey')


def mainmast(out):
    "her mainmast, stepped on a small house against the after funnel: a stout pole, a wide three-cornered stage high on it with the yards run out of its corners"
    N = P('Mainmast'); out.append(N); N.crease = 34; z = ZM; h = mirror([(0, -40.6), (1.25, -40.55), (1.45, -40.2), (1.45, -38.2), (3.1, -38.0), (3.3, -37.6), (3.3, -35.4), (0, -35.4)]); N.prism(h, 12.95, 14.85, 'grey', bottom=False, top=False); deck_(N, h, 14.92, .12, 'deck'); N.tube(at_(h, 13.0), .05, 6, 'grey', closed=True)
    for s in S2_: N.door(s*3.3, 13.0, -36.5, X_(s), .74, 1.7); N.door(s*1.45, 13.0, -39.3, X_(s), .7, 1.7); rail_(N, M_([(3.2, -35.6), (3.2, -37.5), (2.9, -38.0), (1.4, -38.2), (1.4, -40.2), (.3, -40.5)], s), 14.92, 1.0, 1.0); N.box(.3, .5, .3, s*3.4, 14.2, -37.3, .04, 'grey')
    return mast(N, z, 14.9, 43.8, 31.5, 41.1, (15.1, 23.6, 27.0, 36.2), (21.2, 42.0), 88)


def mast(N, z, y0, yt, y, yy, hoops, marks, n, pan=(0, 0)):
    "the pole itself from `y0` up to `yt`, its stage at `y`, its upper yard at `yy`, `n` rungs up its back; marks: the sheave on its front, the lamp under its truck; pan: how far its radar is moved aft and up"
    yb, yl = marks
    r = lambda v: table([(y0, .72), (y-7.5, .6), (y+.5, .48), (y+6.5, .32), (yt, .22)])(v); at = pole(N, (0, y0, z), (0, yt, z-.6), r, 28); [N.lathe([(r(v)+.03, -.1), (r(v)+.09, 0), (r(v)+.03, .1)], 0, v, at(v).z, 'y', 30, 'grey') for v in hoops]; N.lathe([(.22, -.5), (.3, -.45), (.3, -.38), (.22, -.33), (.22, 0), (.33, .05), (.33, .16), (0, .2)], 0, yt, z-.6, 'y', 24, 'grey'); N.tube([(0, yl, z-.35), (.55, yl, z-.3), (.55, yl+.5, z-.3)], .03, 6, 'grey'); N.lathe([(.11, 0), (.11, .55), (0, .6)], .55, yl+.4, z-.3, 'y', 12, 'grey')
    for i in range(n): c = at(y0+.4+.3*i); N.rod((0, c.y, c.z-r(c.y)+.03), (0, c.y+.03, c.z-r(c.y)-.24), .032, 5, 'grey'); N.rod((-.2, c.y+.03, c.z-r(c.y)-.16), (.2, c.y+.03, c.z-r(c.y)-.16), .022, 4, 'grey')
    N.beam((0, yb, z+.5), (0, yb+.3, z+1.35), .09, .12, 'grey'); N.beam((0, yb-.7, z+.55), (0, yb+.25, z+1.3), .07, .09, 'grey'); N.lathe([(.09, -.14), (.09, .14)], 0, yb+.3, z+1.35, 'x', 12, 'grey')
    c = at(y).z; pl = [(0, c+1.35), (1.2, c+1.3), (1.6, c+.55), (1.15, c-1.9), (0, c-2.0)]; deck_(N, mirror(pl[::-1]), y, .12, 'deck')
    for s in S2_:
        q = [(s*.4, y-1.4, c), (s*1.5, y-.1, c+.5)]; N.beam(*q, .1, .16, 'grey'); N.beam((s*.35, y-1.5, c-.3), (s*1.0, y-.1, c-1.7), .1, .16, 'grey'); rail_(N, M_([(.2, c+1.3), (1.15, c+1.25), (1.52, c+.55), (1.1, c-1.85), (.2, c-1.95)], s), y, 1.0, .75)
        N.tube([(s*1.2, y+.05, c+.8), (s*6.15, y+.1, c+.85)], .09, 10, 'grey'); N.tube([(s*1.0, y-.1, c-1.5), (s*4.15, y-.2, c-5.05)], .075, 9, 'grey'); N.tube([(s*1.3, y-.55, c+.8), (s*5.7, y-.55, c+.85), (s*6.15, y+.1, c+.85)], .04, 7, 'grey'); [N.rod((s*a, y+.08, c+.85), (s*a, y-.55, c+.85), .03, 5, 'grey') for a in (2.3, 3.4, 4.5, 5.6)]; N.tube([(s*1.0, y-.6, c-1.6), (s*3.8, y-.75, c-4.65), (s*4.15, y-.2, c-5.05)], .035, 6, 'grey'); N.tube([(s*6.1, y+.1, c+.85), (s*4.1, y-.18, c-5.0)], .018, 4, 'rail')
        N.rod((s*.2, y+11, at(y+7).z), (s*5.9, y+.15, c+.85), .012, 4, 'rail')
    with N.at(T(0, pan[1], -1.7+pan[0])):
        N.lathe([(.3, 0), (.3, .08), (.16, .16), (.16, 1.25), (0, 1.25)], 0, y, c-.1, 'y', 20, 'grey'); N.beam((0, y+1.2, c-.1), (0, y+1.6, c-1.5), .16, .2, 'grey'); N.beam((-2.2, y+1.6, c-1.5), (2.2, y+1.6, c-1.5), .12, .14, 'grey'); [N.beam((a, y+1.6, c-1.5), (a, y+3.4, c-1.55), .07, .07, 'grey') for a in (-1.6, 0, 1.6)]; N.box(.55, .62, .2, .7, y-.42, c-.1, .03, 'grey')
        mattress(N, c-1.3, y+1.62, y+3.46, 2.4, 14, 4, -1)
    t = at(yy).z; framed(N, (-2.05, yy, t+.15), (2.05, yy, t+.15), .6, .07, 6); N.box(.4, .2, .4, 0, yy, t+.05, .04, 'grey')
    return at
