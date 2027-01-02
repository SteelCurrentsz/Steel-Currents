"""Steel Currents: Naval Battles. KMS Hildebrand's upperworks (Remodeled), traced off the owner's five pictures of her: one camera each was solved for them together, and
the places and heights below were read through them. A tall plain block behind Bruno with a red gallery round its top, the curved bridge with its slit windows over that
and the open bridge over her, a flat-roofed conning house with a director on its after end, and a stout tower behind carrying a bridge of its own, two covered finders in
deep tubs, two 5.5 cm stands, two pale galleries round its back and a pointed foretop; two funnels with raked dark caps, each in a long house with white shoulders; boats
on a deck over her waist; the after control on a house with swept screens. Plain plate all through. What she has in common with the Hagen is in raider_up.py and in
hagen_up.py. Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole
from scharnhorst_up import at_, deck_, plate_, rail_, oval_, stack, hoop, ladder, ringbuoy, solid
from kurfurst_up import arc, eye, along, louvre
from hannover_up import both, X_, M_, beads, reel, chest, boxes, smooth, motorboat
from hagen_up import round_, netted, screen, even, stadium, mast, catapult, knees
from traced import glazed, body
from raider_up import S2_, dome, side_house, funnel, crane, boat_deck, gig, chocks, davits, stalk, finder, framed, mattress

LAMPS = []; MD = None; GUNS = {}                                       # (hildebrand.py hands over her weather deck and her guns)
DL, DT, DB, DW, DX = 7.35, 11.9, 11.95, 15.0, 17.55                   # the deck of the low house, the top of her long side house, the red gallery, the open bridge, the conning house's roof
DH, DA, DU = 10.5, 7.45, 10.6                                          # the roof of her long houses and her boat deck, the walk round the after house, its upper deck
FF, FA = (6.0, 3.3, 4.95), (-23.1, 3.0, 4.52)                          # each funnel's middle, half broad, half long
ZM = -29.35
foot = lambda x, z: MD(x, z)-.06


# ---- the low house round Bruno, the long side house abaft it ------------------------------------------------------------------------------
LOW = [(6.7, 28.5), (6.6, 36.0), (6.15, 44.7), (3.55, 50.5), (0, 50.9)]
def lower(out):
    A = P('Superstructure_Deck'); out.append(A); A.crease = 30; W = mirror([(0, 28.4)]+LOW); A.prism(W, foot, DL-.1, 'grey', bottom=False, top=False); deck_(A, W, DL, .16, 'wood'); A.tube(at_(W, lambda x, z: MD(x, z)+.05), .05, 6, 'grey', closed=True)
    for s in S2_:
        # the stand for the 3 cm grown out of its side, railed; a plate round its bow
        x, z = GUNS['aa30q'][1][:2]; A.lathe([(1.5, foot(x, z)), (1.5, DL-.5), (1.72, DL-.16), (1.72, DL), (0, DL)], s*x, 0, z, 'y', 52, 'grey'); A.lathe([(1.66, DL), (0, DL+.012)], s*x, 0, z, 'y', 52, 'wood'); rail_(A, M_(arc(x, z, 1.6, math.radians(-8), math.radians(172), 26), s), DL, 1.0, .9)
        rail_(A, M_([(6.5, 36.2), (6.1, 44.6), (3.5, 50.35), (.2, 50.75)], s), DL, 1.0, 1.5); rail_(A, M_([(6.56, 32.4), (6.62, 29.6)], s), DL, 1.0, 1.4)
        along(A, LOW[1:4], 6.55, (.12, .33, .62, .86)) if s > 0 else None; A.door(s*6.39, MD(6.5, 40.3)+.08, 40.3, X_(s), .72, 1.4); ringbuoy(A, s*6.38, 6.5, 41.9, 'x')
        for x_, z_, a in ((5.2, 31.0, .1), (4.8, 47.1, .5), (4.3, 36.4, 0)): chest(A, s*x_, DL, z_, a*s, 1.2, .75, .8)
        with A.at(T(s*6.68, 0, 30.4) @ RY(s*pi/2)): A.rungs(0, MD(7, 30)+.2, DL-.2, .02, 'z+', .5, .3, .14)
        # the long side house: one plain wall from her bridge to her fore funnel's house, its beading, its scuttles
        x1 = 7.12; A.wall(M_([(x1, 29.45), (x1, 6.8)][::-1] if s > 0 else [(x1, 29.45), (x1, 6.8)], s), lambda a, b: foot(a, b), DT-.08, .1)
        for v, zf, za in ((DL, 28.4, 6.9), (9.1, 29.3, 12.0), (10.2, 29.3, 12.0), (11.25, 21.5, 11.0)): A.tube([(s*(x1+.02), v, zf), (s*(x1+.02), v, za)], .024, 5, 'grey')
        for v, zz in ((10.85, (22.9, 16.2, 15.3, 14.3, 13.4, 12.5)), (8.5, (28.6, 26.7, 23.9, 22.0, 20.1, 15.3, 13.4)), (6.4, (28.7, 26.8))): [eye(A, s*x1, v, z_, s*pi/2, .16) for z_ in zz]
        for z_ in (24.9, 23.9, 22.0): A.box(.05, .55, .42, s*(x1+.03), 6.4, z_, .05, 'black'); A.tube([(s*(x1+.05), 6.4+b*.3, z_+a*.23) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .025, 5, 'grey', closed=True)
        ladder(A, s*x1, MD(7, 23)+.3, DT-2.4, 23.0, X_(s)); A.door(s*x1, MD(7, 12.6)+.1, 12.9, X_(s), .76, 1.7); A.lathe([(.12, 0), (.16, .12), (0, .2)], s*x1, 6.5, 25.9, X_(s)[0] if s > 0 else '-x', 14, 'bronze')
        for z_ in (19.9, 11.2):                                         # spare barrels in their clips
            for v in (5.95, 6.25): A.rod((s*(x1+.16), v, z_-1.2), (s*(x1+.16), v, z_+1.2), .085, 9, 'dark'); [A.ring(.11, .03, s*(x1+.16), v, z_+e, 'z', 12, 5, 'grey') for e in (-.95, -.3, .3, .95)]
        for a in (16.3, 17.0): A.tube([(s*(x1+.1), 6.0, a), (s*(x1+.1), 7.3, a), (s*(x1+.22), 7.5, a), (s*(x1+.3), 7.35, a)], .05, 7, 'canvas')
    deck_(A, mirror([(0, 29.4), (7.2, 29.4), (7.2, 6.85), (0, 6.85)]), DT, .14, 'wood')
    for s in S2_:
        # the tray slung outboard abaft the block: on one broad bracket, netted all along, a round basket at its after end
        q = [(7.15, 28.55), (8.35, 28.55), (8.5, 27.8), (8.5, 23.5)]+[(7.75+.75*math.cos(t), 23.5-.9*math.sin(t)) for t in [pi*i/12 for i in range(1, 13)]]; f = M_(q, s); deck_(A, f, 11.55, .1, 'deck'); netted(A, f[1:], 11.6, 12.55); netted(A, f[3:], 12.55, 12.95, 1)
        for z_ in (27.9, 25.9, 24.0): solid(A, [(s*7.12, 11.46, z_-.04), (s*8.4, 11.46, z_-.04), (s*7.12, 10.0, z_-.04), (s*7.12, 11.46, z_+.04), (s*8.4, 11.46, z_+.04), (s*7.12, 10.0, z_+.04)], [(0, 1, 2), (3, 5, 4), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)])
        A.box(.9, .7, .8, s*7.55, 10.7, 28.0, .05, 'grey')
        # the stand for her 5.5 cm twin: a deep shield in flats, its floor on a flared apron and a trunk below it
        x, z = GUNS['aa55'][0][:2]; o = [(7.1, 20.75), (7.65, 20.7), (8.75, 19.3), (9.05, 18.6), (9.05, 16.9), (8.75, 16.15), (7.65, 15.1), (7.1, 15.0)]; g = lambda k, v: [(s*(7.1+(a-7.1)*k), v, 17.8+(b-17.8)*(.55+.45*k)) for a, b in o]
        body(A, [g(.02, 10.5), g(.55, 10.72), g(.92, 11.0), g(1, 11.3)]); A.prism(M_(o, s), 11.28, 11.62, 'grey'); A.prism(M_([(7.1+(a-7.1)*.98, b) for a, b in o], s), 11.61, 11.64, 'wood'); plate_(A, M_(o[:3], s), 11.3, lambda a, b: 12.55 if b < 20 else 12.75, th=.08); plate_(A, M_(o[2:-2], s), 11.3, 12.5, th=.08); plate_(A, M_(o[-3:], s), 11.3, lambda a, b: 12.5 if b > 16 else 13.0, th=.08)
        A.lathe([(1.2, 11.6), (1.2, 11.72), (0, 11.72)], s*x, 0, z, 'y', 40, 'grey'); A.box(.9, 1.6, 1.5, s*7.35, 9.95, 18.2, .05, 'grey')
        boxes(A, s*6.45, DT, 12.1, 3); [chest(A, s*6.45, DT, z_, pi/2, 1.3, .8, .75) for z_ in (14.95, 13.55)]; chest(A, s*5.75, DT, 13.3, pi/2, 1.1, .7, .6)
        dome(A, s*7.3, 9.3, 14.45, 9.55, 1.94, 1.52); A.lathe([(.2, 8.5), (1.0, 8.75), (1.52, 9.35)], s*7.3, 0, 9.55, 'y', 52, 'grey')


# ---- her bridge: the block, the curved bridge on it, the conning house over that ---------------------------------------------------------------------------
NOSE = [(7.55, 28.3), (7.05, 29.6), (3.15, 34.05), (0, 34.3)]
CURVE = [(6.45, 29.7), (5.7, 30.75), (4.55, 31.6), (3.1, 32.2), (1.55, 32.5), (0, 32.6)]
OPEN = [(6.2, 29.75), (5.3, 30.6), (4.2, 31.25), (2.9, 31.7), (1.4, 31.95), (0, 32.0)]
SIDE = [(6.2, 29.75), (6.15, 27.75), (6.0, 27.2), (5.6, 26.85), (5.62, 26.7), (5.5, 25.1), (5.3, 24.75), (4.82, 24.5), (4.85, 24.35), (4.75, 23.65), (4.5, 23.3), (4.2, 19.55)]
PALE = [(4.09, 19.5), (3.75, 16.6), (3.25, 14.0), (2.6, 12.4)]                                       # the pale screens back along the tower
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; lo = mirror([(0, 29.2), (7.1, 29.2)]+NOSE[1:]); up_ = mirror([(0, 28.25)]+NOSE); YT = 12.85
    B.prism(lo, DL-.06, DB, 'grey', bottom=False, top=False); B.tube(at_(lo, DL+.05), .05, 6, 'dark', closed=True); beads(B, [(x*1.002, z+.004) for x, z in lo], (8.6, 9.75, 10.85), .02); B.prism(up_, DB-.2, DB-.03, 'grey'); deck_(B, up_, DB, .12, 'lino')
    q = [(7.1, 28.27)]+NOSE; B.wall([(-x, z) for x, z in q]+[(x, z) for x, z in q[::-1][1:]], DB-.1, lambda x, z: YT, .1); B.tube(at_(both(q), YT), .065, 7, 'dark')
    for s in S2_:
        a, b = NOSE[1], NOSE[2]; [(B.push(T(s*(wallspot(a, b, t)[0]), (DB+YT)/2, wallspot(a, b, t)[1]) @ RY(s*wallspot(a, b, t)[2])), B.box(.07, .8, .16, 0, 0, -.16, .02, 'grey'), B.pop()) for t in [(i+.5)/7 for i in range(7)]]; [B.box(.07, .8, .16, s*x, (DB+YT)/2, 34.0, .02, 'grey') for x in (.7, 2.0)]; B.box(.16, .8, .07, s*7.25, (DB+YT)/2, 28.9, .02, 'grey')
        along(B, NOSE[1:3], 10.35, (.16, .6)) if s > 0 else None; along(B, NOSE[1:3], 8.15, (.5, .16)) if s > 0 else None; along(B, NOSE[2:], 10.35, (.5,)) if s > 0 else None; along(B, NOSE[2:], 8.15, (.5,)) if s > 0 else None
        x, z, w_ = wallspot(NOSE[1], NOSE[2], .13)
        with B.at(T(s*x, 0, z) @ RY(s*w_)): B.rungs(0, DL+.3, 11.2, .02, 'z+', .5, .3, .13)
        x, z, w_ = wallspot(NOSE[1], NOSE[2], .93)
        with B.at(T(s*x, 0, z) @ RY(s*w_)): B.tube([(-.1, DL+.1, .08), (-.1, 9.3, .08), (.3, 9.75, .08), (.5, 10.3, .05)], .04, 6, 'grey')
        for x, z in ((6.3, 29.95), (4.9, 31.5), (2.5, 33.3)): B.lathe([(.12, 0), (.08, .1), (.07, .62), (.13, .66), (.13, .8), (0, .84)], s*x, DB, z, 'y', 14, 'grey')
    # the bridge itself, hollow behind its slits; over them a shoulder laid back to the open bridge's screen
    Y0, ys, yh, Y1 = DB-.02, 13.22, 13.56, 14.75; cv = even(smooth(CURVE, 2, 60), .95); glazed(B, both(cv), Y0, ys, yh, Y1, pitch=.95, inside=(0, 28), th=.12, mull=.17, blank=[i for i in range(2*len(cv)-2) if (i if i < len(cv)-1 else 2*len(cv)-3-i) % 2]); gl = [(x-.16 if x > .01 else 0, z-.16) for x, z in cv]; B.wall(round_(gl[::-1]), ys-.04, yh+.04, .03, 'glass')
    B.tube(at_([(x*1.004, z+.005) for x, z in both(cv)], 14.1), .026, 5, 'grey'); ow = even(smooth(OPEN, 2, 60), .95); n = min(len(cv), len(ow)); f = lambda q, m: [(lambda t: (lerp(q[int(t)][0], q[min(len(q)-1, int(t)+1)][0], t % 1), lerp(q[int(t)][1], q[min(len(q)-1, int(t)+1)][1], t % 1)))((len(q)-1)*i/(m-1)) for i in range(m)]
    B.loft([[(x, v, z) for x, z in mirror([(0, 27)]+f(q, 14)[:-1]+[(0, q[-1][1])])] for q, v in ((cv, 14.73), (ow, 15.06))], 'grey', caps=True); B.tube(at_(both(cv), 14.74), .05, 7, 'grey')
    for s in S2_: B.wall(M_([(6.45, 29.7), (5.3, 28.6)], s) if s > 0 else M_([(5.3, 28.6), (6.45, 29.7)], s), Y0, 15.0, .1); eye(B, s*5.9, 13.6, 29.17, s*(pi-.8), .12)
    B.prism(mirror([(0, 28.4), (5.25, 28.5), (6.4, 29.66), (0, 29.7)]), 14.68, 15.04, 'grey'); B.wall([(-5.3, 28.6), (5.3, 28.6)], Y0, DW-.1, .1); fl = mirror([(0, 12.4)]+PALE[::-1]+SIDE[::-1][1:-1]+ow); deck_(B, fl, DW, .1, 'wood'); red = mirror([(0, 22.9)]+SIDE[::-1][1:-1]+ow); B.prism([(x*.985, z) for x, z in red], DW, DW+.012, 'lino', bottom=False)
    # its screen: round her front, then in three laps back along her side, each tucked in abaft; the pale ones on past the tower
    w = both(ow); B.wall(w if w[0][0] < 0 else w[::-1], DW-.02, 16.0, .09); B.tube(at_(w, 16.0), .06, 7, 'dark')
    for s in S2_:
        plate_(B, M_(SIDE[:5], s), DW-.12, 15.98, th=.08); plate_(B, M_(SIDE[5-1:9], s), DW-.12, 15.95, th=.08); plate_(B, M_(SIDE[8:], s), DW-.12, 15.95, th=.08)
        pl = M_(PALE, s); B.wall(pl if s < 0 else pl[::-1], DW-.1, lambda x, z: 15.9, .08, 'canvas'); B.tube(at_(pl, 15.9), .05, 6, 'grey'); B.tube(at_(pl, DW-.1), .045, 6, 'grey')
        for x, z in ((5.35, 27.5), (5.1, 25.9), (4.1, 30.5), (1.9, 31.35)): B.lathe([(.16, 0), (.11, .1), (.1, .75), (.2, .82), (.2, 1.0), (0, 1.05)], s*x, DW, z, 'y', 16, 'grey'); B.box(.62, .4, .42, s*x, DW+1.15, z, .06, 'grey'); B.lathe([(.1, 0), (.1, .5), (0, .5)], s*x, DW+1.3, z+.15, 'z', 12, 'grey')
        B.box(.55, .7, .5, s*5.3, DW+.35, 26.6, .05, 'grey'); B.lathe([(.13, 0), (.13, .8), (.24, .85), (.24, 1.02), (0, 1.1)], s*4.1, DW, 23.3, 'y', 16, 'canvas'); B.box(.95, .03, .7, s*4.4, DW+.03, 29.4, .01, 'canvas')
    # the house under it, abaft the curved bridge: in two lengths, the after one stepped in; on to the tower's sides
    HO = [(0, 12.2), (2.5, 12.3), (3.15, 14.0), (3.65, 16.6), (3.98, 19.5), (4.33, 19.6), (5.38, 28.65), (0, 28.65)]; B.prism(mirror(HO), DT-.02, DW-.05, 'grey', bottom=False); B.tube(at_(mirror(HO), DT+.06), .05, 6, 'grey', closed=True)
    for s in S2_:
        for t, v in ((.12, 13.4), (.36, 13.5), (.52, 13.5), (.8, 13.5)): x, z, w_ = wallspot((4.33, 19.6), (5.38, 28.65), t); eye(B, s*x, v, z, s*w_, .17)
        x, z, w_ = wallspot((4.33, 19.6), (5.38, 28.65), .17); B.push(T(s*x, 14.0, z) @ RY(s*w_)); B.box(.5, .45, .08, 0, 0, .02, .03, 'dark'); B.pop(); eye(B, s*3.82, 13.3, 18.0, s*(pi/2-.12), .17); eye(B, s*3.4, 13.3, 15.3, s*(pi/2-.2), .17)
        x, z, w_ = wallspot((4.33, 19.6), (5.38, 28.65), .93); B.push(T(s*x, 14.72, z) @ RY(s*w_)); B.box(1.3, .28, .06, -.3, 0, .05, .02, 'red'); B.box(.3, .24, .12, .55, 0, .06, .03, 'canvas'); B.pop(); B.tube([(s*5.32, 14.3, 28.0), (s*4.36, 14.3, 19.7)], .024, 5, 'grey')
        x, z, w_ = wallspot((4.33, 19.6), (5.38, 28.65), .7); B.door(s*x, DT+.05, z, X_(s), .74, 1.7)
    # the conning house: a flat grey roof, slits under its edge, a pale wedge along either shoulder, a ladder up its side
    CH = [(0, 31.3), (1.3, 31.15), (2.5, 30.75), (2.95, 28.4), (3.22, 26.3), (3.05, 25.3), (2.45, 24.0), (1.5, 23.05), (0, 22.8)]; c = mirror(CH[::-1]); rf = lambda x, z: lerp(DX-.12, DX+.18, (31.3-z)/8.5); B.prism(c, DW-.02, rf, 'grey', bottom=False, top=False); B.prism(c, lambda x, z: rf(x, z)-.01, lambda x, z: rf(x, z)+.02, 'slate', bottom=False); B.tube(at_(c, rf), .05, 6, 'grey', closed=True); B.tube(at_(c, DW+.06), .05, 6, 'grey', closed=True)
    for s in S2_:
        for a, b, t in ((CH[1], CH[2], .5), (CH[2], CH[3], .35), (CH[3], CH[4], .55)): x, z, w_ = wallspot(b, a, t); B.push(T(s*x, 16.95, z) @ RY(s*w_)); B.cube(.5, .13, .05, 0, 0, .01, 'black'); B.tube([(-.28, .1, .04), (.28, .1, .04), (.28, -.1, .04), (-.28, -.1, .04)], .03, 5, 'grey', closed=True); B.pop()
        V = []
        for z, xo, h in ((29.9, 2.25, .03), (29.4, 2.4, .3), (25.3, 2.72, .3), (25.05, 2.7, .03)): V.append([(s*(xo-.6), rf(0, z), z), (s*xo, rf(0, z), z), (s*(xo-.05), rf(0, z)+h*.35, z), (s*(xo-.6), rf(0, z)+h, z)])
        body(B, V); B.push(T(s*2.3, rf(0, 27.6)+.24, 27.6) @ RZ(-s*.3)); B.cube(.1, .05, .5, 0, 0, 0, 'black'); B.pop()
        x, z, w_ = wallspot(CH[4], CH[3], .15)
        with B.at(T(s*x, 0, z) @ RY(s*w_)): B.rungs(0, DW+.2, 17.5, .02, 'z+', .5, .3, .14)
        for x, z in ((1.6, 30.3), (1.3, 27.9), (1.1, 26.6), (.5, 29.5)): B.lathe([(.1, 0), (.08, .08), (.07, .24), (0, .26)], s*x, rf(0, z), z, 'y', 12, 'grey'); B.box(.22, .18, .2, s*x, rf(0, z)+.32, z, .03, 'grey'); B.cube(.12, .08, .03, s*x, rf(0, z)+.33, z+.1, 'black')
        x, z, w_ = wallspot(CH[3], CH[2], .55); B.push(T(s*x, DW+.9, z) @ RY(s*w_)); [B.box(.42, 1.25, .09, e, 0, .05, .03, 'canvas') for e in (-.5, 0, .5)]; [B.beam((-.75, v, .12), (.75, v, .12), .06, .04, 'grey') for v in (-.35, .35)]; B.pop()
    fdirector(B)


def fdirector(B):
    "the director abaft her conning house: a low drum, a plain many-sided box with its roof hipped up to one side, the finder's arms out of a boss each side, its ends boxed"
    z = 24.3; y = 17.72; B.lathe([(1.4, 0), (1.4, .2), (1.55, .28), (1.55, .42), (1.35, .48), (1.35, .6)], 0, y, z, 'y', 52, 'grey')
    o = [(0, 25.96), (.82, 25.96), (1.7, 25.05), (1.74, 23.6), (.95, 22.72), (0, 22.66)]; m = mirror(o[::-1]); lv = lambda v, k: [(x*k, v, z+(c-z)*k) for x, c in m]
    body(B, [lv(18.2, .84), lv(18.3, .97), lv(18.42, 1), lv(20.3, 1), lv(20.4, .965), lv(20.62, .55)]); B.tube(lv(20.31, 1.003), .03, 5, 'grey', closed=True); B.tube(lv(18.42, 1.003), .03, 5, 'grey', closed=True); B.lathe([(.16, 0), (.16, .32), (.34, .36), (.34, .46), (.2, .6), (0, .62)], 0, 20.55, 24.4, 'y', 24, 'grey')
    for s in S2_:
        B.lathe([(.62, 1.35), (.62, 1.78), (.5, 1.84), (.3, 1.9), (.3, 3.0), (.36, 3.03), (.36, 3.6), (0, 3.62)], 0, 19.4, 23.7, 'x' if s > 0 else '-x', 34, 'grey'); B.box(.85, .66, .62, s*3.6, 19.4, 23.7, .06, 'grey'); [B.lathe([(.16, 0), (.16, .2), (.12, .22), (0, .22)], s*3.72, 19.4, 23.7+e*.31, 'z' if e > 0 else '-z', 16, 'dark') for e in S2_]; B.tube([(s*2.0, 19.0, 24.0), (s*3.0, 18.85, 24.05), (s*3.9, 19.0, 24.05)], .03, 5, 'rail')
        eye(B, s*1.28, 19.3, 25.5, s*.76, .12)
    B.rungs(.35, 18.6, 20.3, 25.97, 'z+', .36, .3, .1)


# ---- her tower --------------------------------------------------------------------------------------------------------------------------------
TZF = lambda v: table([(15, 21.1), (18, 20.95), (21.4, 20.5), (24.4, 19.5), (27.9, 18.95)])(v)
TZA = lambda v: table([(15, 12.0), (21, 12.3), (24.4, 12.72), (27.9, 13.0)])(v)
TW = lambda v: table([(15, 2.88), (21, 2.7), (22.4, 2.6), (24.4, 2.16), (27.9, 2.04)])(v)
def tring(v, k=0.0): return stadium(TW(v)+k, TZA(v)-k, TZF(v)+k, 18, .9)
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 24; lv = (DW-.02, 17, 19, 21.4, 22.5, 23.5, 24.45, 26.4, 27.9); B.loft([at_(tring(v), v) for v in lv][::-1] if False else [at_(tring(v), v) for v in lv], 'grey', caps=False); B.tube(at_(tring(DW+.05, .01), DW+.06), .05, 6, 'grey', closed=True)
    for v in (17.0, 18.7, 20.6, 25.3, 26.2): B.tube(at_(tring(v, .008), v), .024, 4, 'grey', closed=True)
    # the collar round its front under the foretop
    c = [(x, z) for x, z in tring(27, .14) if z > 15.8]; c = sorted(c, key=lambda p: math.atan2(p[1]-15.8, p[0])); B.wall(c[::-1], 26.55, 27.8, .12); B.tube(at_(c, 26.56), .04, 6, 'grey')
    for s in S2_:
        X = lambda v, d=0: s*(TW(v)+d)
        for z, v in ((16.9, 18.7), (16.2, 20.0), (13.9, 20.9), (15.4, 17.1), (13.3, 23.0), (17.1, 27.1), (14.1, 27.1), (15.9, 26.0), (14.2, 25.75)): eye(B, X(v), v, z, s*pi/2, .17)
        B.door(X(15.9), DW+.03, 14.6, X_(s), .74, 1.75); B.box(.12, 1.5, 1.15, X(17, .04), 15.95, 18.4, .03, 'canvas'); B.tube([(X(15.5, .05), 15.1, 15.9), (X(20, .05), 20.9, 15.9)], .035, 5, 'grey'); [B.lathe([(.2, 0), (.24, .1), (.14, .3), (0, .32)], X(v, .0), v, z, X_(s)[0] if s > 0 else '-x', 16, 'canvas') for v, z in ((17.6, 17.4), (20.9, 15.1))]
        # the knuckled plates under the tubs
        for z in (18.4, 17.3, 16.2): solid(B, [(s*(2.6), 21.25, z-.04), (s*4.1, 21.25, z-.04), (s*(2.68), 19.9, z-.04), (s*2.6, 21.25, z+.04), (s*4.1, 21.25, z+.04), (s*2.68, 19.9, z+.04)], [(0, 1, 2), (3, 5, 4), (0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 5, 3)])
    for i in range(18): v = 15.3+.33*i; B.rungs(0, v, v+.34, TZF(v)-.0, 'z+', .42, .33, .14) if False else None
    for zf, v0, v1, a in ((lambda v: TZF(v), 15.3, 21.0, 1), (lambda v: TZA(v), 15.3, 21.3, -1)):
        n = int((v1-v0)/.33)
        for i in range(n+1): v = lerp(v0, v1, i/n); z = zf(v); B.tube([(-.22, v, z), (-.22, v, z+a*.16), (.22, v, z+a*.16), (.22, v, z)], .024, 5, 'grey')
    tbridge(B); stands(B); galleries(B); foretop(B); B.push(T(0, 0, 15.45) @ Matrix.Diagonal((1, 1, .88, 1)) @ T(0, 0, -15.45)); finder(B, 30.25, 15.45, 17.9, pole=True, half=5.4, fwd=1); B.pop()
    B.lathe([(.1, 0), (.07, .1), (.05, .7), (.13, .74), (.13, .94), (.05, .98), (.03, 1.55), (0, 1.6)], 0, 32.85, 15.4, 'y', 14, 'grey'); [B.rod((0, 33.9, 15.4), (s*.5, 32.82, 14.6), .025, 5, 'grey') for s in S2_]


WALK = [(0, 22.75), (1.2, 22.6), (2.3, 22.05), (3.1, 21.15), (3.5, 20.1)]
TUB = (5.35, 17.35, 2.15)
def tbridge(B):
    "the bridge across her tower's front: a narrow walk behind a screen, a wall with small square windows, over it a pale angular screen round an open platform; out of the walk a deep round tub each side"
    y0 = 21.55; x0, z0, r = TUB; w = smooth(WALK, 2, 50); f = mirror([(0, 16.5), (3.5, 16.5), (3.5, 20.1)]+w[::-1][1:]); k = lambda q, c: [(x*c, 17.5+(z-17.5)*c) for x, z in q]; B.loft([at_(k(f, .8), 20.75), at_(k(f, .95), 21.2), at_(k(f, 1), 21.5)], 'grey', caps=False); deck_(B, f, y0+.05, .1, 'deck')
    sc = round_(w); B.wall(sc if sc[0][0] < 0 else sc[::-1], 21.5, 22.85, .09); B.tube(at_(sc, 22.85), .065, 7, 'dark'); B.tube(at_(sc, 21.52), .04, 6, 'grey')
    IN = even([(0, 22.2), (1.05, 22.12), (1.9, 21.35), (2.65, 19.9)], .74); gz = both(IN[::-1]); glazed(B, gz, y0, 23.05, 23.5, 24.72, pitch=.74, inside=(0, 18), th=.1, mull=.11); B.wall(round_([(x-.13 if x > .01 else 0, z-.14) for x, z in IN]), 23.0, 23.55, .03, 'glass')
    for s in S2_: B.wall(M_([(2.65, 19.9), (2.72, 17.0)], s)[::1 if s > 0 else -1], y0, 24.72, .1)
    up = [(0, 22.4), (1.18, 22.38), (2.62, 20.0), (2.75, 18.9)]; u = mirror([(0, 17.6), (2.75, 17.6)]+up[::-1]); deck_(B, u, 24.78, .12, 'deck'); o = both(up[::-1]); B.wall(o if o[0][0] < 0 else o[::-1], 24.66, 25.68, .09, 'canvas'); B.tube(at_(o, 25.68), .05, 6, 'grey'); B.tube(at_(o, 24.68), .05, 6, 'grey')
    for s in S2_:
        [B.box(.06, .8, .1, s*x, 25.2, z, .02, 'grey') for x, z in ((2.45, 20.1), (1.6, 21.4))]; x, z, w_ = wallspot(up[2], up[1], .42); B.push(T(s*x, 25.2, z) @ RY(s*w_)); [B.cube(.6, .1, .05, 0, v, .02, 'dark') for v in (-.14, .14)]; B.pop()
        B.lathe([(.12, 0), (.09, .1), (.08, .8), (.2, .86), (.2, 1.05), (0, 1.1)], s*.9, 21.6, 22.38, 'y', 14, 'grey')
        # the tub: a deep plain screen faired into the walk, its floor rounded up under it; the covered finder on a broad white base
        a = arc(x0, z0, r, math.radians(22), math.radians(172), 28); t = [(3.5, 20.1)]+a+[(2.62, 16.35)]; fl = [(2.3, 19.9)]+t+[(2.3, 16.45)]; deck_(B, M_(fl, s), y0+.05, .1, 'deck'); c = (4.2, 17.4); g = lambda q, k_, v: [(s*(c[0]+(x-c[0])*k_), v, c[1]+(z-c[1])*k_) for x, z in q]; B.loft([g(fl, .72, 21.02), g(fl, .93, 21.16), g(fl, 1, 21.45)], 'grey', caps=True)
        plate_(B, M_(t, s), 21.42, lambda x, z: 22.9 if x > 3.4 else 22.7, th=.08); B.lathe([(1.05, y0), (1.0, 22.45), (1.5, 22.72), (1.56, 22.8), (1.56, 22.92), (1.35, 22.98), (0, 22.98)], s*x0, 0, z0+.5, 'y', 56, 'canvas')
        c_ = T(s*x0, 22.96, z0+.55); B.push(c_ @ Matrix.Diagonal((.78, .8, .78, 1)) @ T(-s*x0, -23.0, -z0-.25))
        prof = [(-1.32, 0), (-1.34, .55), (-1.2, .88), (-.85, 1.1), (-.35, 1.22), (.3, 1.24), (.85, 1.18), (1.2, 1.04), (1.3, .9), (1.34, .1), (1.34, 0)]; R = [[(s*(x0+x), 23.0+v*(1 if abs(x) < 1.1 else .97), z0+.25+zz*(1 if abs(x) < 1.1 else .97)) for zz, v in prof] for x in (-1.16, -1.08, 1.08, 1.16)]; body(B, R, 'canvas')
        for xx in (-.55, .55): B.tube([(s*(x0+xx), 23.0+v+.01, z0+.25+zz*1.012) for zz, v in prof[1:-1]], .035, 6, 'dark')
        for zz, v in ((.55, .62), (-.45, .62)): B.push(T(s*(x0+1.17), 23.0+v, z0+.25+zz) @ RY(s*pi/2)); B.cube(.3, .32, .04, 0, 0, 0, 'glass'); B.tube([(e*.17, h*.18, .02) for e, h in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .025, 5, 'grey', closed=True); B.pop()
        B.push(T(s*(x0-.25), 23.55, z0+1.62)); B.cube(.34, .3, .04, 0, 0, 0, 'glass'); B.tube([(e*.19, h*.17, .02) for e, h in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .025, 5, 'grey', closed=True); B.pop()
        B.lathe([(.2, 1.1), (.2, 1.5), (.27, 1.52), (.27, 1.92), (.2, 1.96), (0, 1.96)], s*(x0+.35), 23.28, z0+.25, '-z', 20, 'canvas')
        B.pop()
        B.tube([(s*3.2, 21.3, 20.9), (s*2.9, 20.5, 21.6)], .03, 5, 'grey')
    B.tube([(0, 23.3, 22.1), (0, 23.3, 24.45)], .05, 8, 'grey'); B.lathe([(0, 0), (.1, .05), (.1, .15), (0, .2)], 0, 23.3, 24.4, 'z', 12, 'grey'); [B.rod((0, 23.3, 24.3), (s*1.2, 22.9, 22.55), .016, 4, 'rail') for s in S2_]; B.tube([(-.55, 20.95, 22.0), (-.9, 20.7, 22.9)], .05, 7, 'grey')


def stands(B):
    "over it the two stands for her 5.5 cm twins, their screens run back to the tower"
    y = 24.5; x0, z0 = GUNS['aa55'][1][:2]
    for s in S2_:
        w = smooth([(2.66, 19.95), (3.55, 19.35), (4.2, 18.35), (4.4, 17.3), (4.12, 16.3), (3.35, 15.6), (2.1, 15.15)], 2, 50); o = M_(w+[(1.6, 15.15), (1.6, 19.95)], s); deck_(B, o, y, .12, 'deck'); k = lambda f, v: [(s*(1.6+(abs(a)-1.6)*f), v, 17.4+(b-17.4)*f) for a, b in o]; B.loft([k(.35, 23.35), k(.85, 23.85), k(.99, 24.3)], 'grey', caps=False)
        plate_(B, M_(w, s), 24.28, lambda x, z: 25.5 if z > 16.3 else lerp(25.85, 25.5, max(0, (z-15.15)/1.15)), th=.08); B.lathe([(1.0, 0), (1.0, .1), (0, .1)], s*x0, y, z0, 'y', 36, 'grey'); [B.box(.5, .7, .5, s*a, y+.35, c, .05, 'grey') for a, c in ((2.55, 15.9), (2.7, 19.0))]; None


def galleries(B):
    "two pale galleries round the tower's back, one over the other"
    for y, q in ((23.55, [(2.2, 16.5), (2.75, 15.9), (2.85, 14.0), (2.45, 12.75), (1.35, 12.0), (0, 11.82)]), (21.5, [(2.66, 16.5), (3.3, 15.9), (3.45, 14.0), (2.9, 12.4), (1.6, 11.48), (0, 11.28)])):
        q = smooth(q, 2, 50); o = mirror([(0, 15.4), (q[0][0], 15.4)]+q[1:]) if False else [(x, z) for x, z in q]+[(-x, z) for x, z in q[::-1][1:]]; deck_(B, o, y, .1, 'deck'); B.wall(o if o[0][0] < 0 else o, y-.06, y+1.0, .07, 'canvas'); B.tube(at_(o, y+1.0), .05, 6, 'grey'); B.tube(at_(o, y-.06), .045, 6, 'grey')
        for s in S2_: [B.beam((s*x*.74, y-.75, 13.6+(z-13.6)*.72), (s*x*.97, y-.1, 13.6+(z-13.6)*.97), .07, .1, 'grey') for x, z in (q[2], q[len(q)//2], q[-3])]; B.tube([(s*1.9, y-.3, 12.3), (s*2.2, y-.8, 11.9)], .05, 6, 'canvas')


TOP = [(0, 21.0), (1.15, 20.75), (2.15, 20.0), (2.85, 19.0), (3.12, 17.95), (3.14, 17.8), (3.4, 17.2), (4.15, 15.6), (4.72, 14.2), (4.66, 13.3), (4.15, 12.4), (3.3, 11.75), (1.6, 11.4), (0, 11.35)]
def foretop(B):
    "her foretop: a pointed planked platform behind a deep plain screen, stepped out at its shoulders, a grey-roofed house in its middle"
    y = 28.05; q = smooth(TOP[:5], 2, 60)+TOP[5:8]+smooth(TOP[7:], 2, 60)[1:]; rim = 29.18; bot = lambda x, z: 27.85 if z > 15 else lerp(27.7, 27.85, max(0, (z-11.5)/3.5))
    o = mirror(q[::-1]); deck_(B, o, y, .1, 'wood'); k = lambda f, v: [(a*f, v, 15.6+(b-15.6)*f) for a, b in o]; B.loft([k(.45, 27.2), k(.82, 27.6), k(.985, 27.84), k(.985, y-.1)], 'grey', caps=True); w = mirror(q); B.wall(w if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(w, w[1:]+w[:1])) < 0 else w[::-1], bot, rim, .1, closed=True); B.tube(at_(w, rim), .065, 8, 'grey', closed=True); B.tube(at_(w, bot), .045, 6, 'grey', closed=True); br = round_([p for p in q if p[1] > 18.6]); B.tube(at_([(x*1.02, z+.05) for x, z in br], 29.02), .06, 6, 'dark')
    for s in S2_:
        B.box(.12, .85, 1.0, s*4.74, 28.45, 13.75, .03, 'canvas'); B.push(T(s*4.82, 28.45, 13.75) @ RY(s*pi/2)); [B.lathe([(.16, 0), (.16, .03), (0, .03)], a, b, 0, 'z', 16, 'grey') for a, b in ((-.15, -.18), (.15, .18))]; B.pop(); B.box(.1, .8, .8, s*1.75, 28.45, 20.45, .03, 'canvas') if False else None
        [B.beam((s*1.95*math.sin(t), 26.5, 15.8+2.6*math.cos(t)), (s*4.4*math.sin(t), 27.7, 15.2+3.4*math.cos(t)), .09, .14, 'grey') for t in (.95, 1.55, 2.15)]
        for x, z in ((3.15, 16.7), (4.1, 13.2), (1.2, 20.0)): B.lathe([(.14, 0), (.1, .1), (.1, .8), (.2, .86), (.2, 1.0), (0, 1.05)], s*x, y, z, 'y', 16, 'grey'); B.box(.7, .32, .4, s*x, y+1.18, z, .05, 'canvas'); B.cyl(.13, .5, s*x, y+1.4, z+.05, 'z', 14, .02, 'canvas')
        B.lathe([(.1, 0), (.085, 3.0), (.05, 6.2), (.07, 6.22), (.07, 6.32), (0, 6.34)], 0, 29.3, 11.8, 'x' if s > 0 else '-x', 12, 'grey'); [B.rod((s*a, 29.3, 11.8), (s*a, 28.85, 11.8), .018, 4, 'rail') for a in (4.9, 5.5, 6.1)]; B.rod((s*4.9, 28.85, 11.8), (s*6.1, 28.85, 11.8), .018, 4, 'rail'); B.rod((s*3.0, 28.9, 11.7), (s*4.6, 29.28, 11.8), .035, 6, 'grey'); B.tube([(s*.15, 29.72, 23.2), (s*1.85, 29.05, 20.2)], .045, 7, 'grey'); B.tube([(s*.1, 29.7, 23.2), (s*.9, 28.4, 20.75)], .04, 7, 'grey')
    B.lathe([(0, 0), (.1, .05), (.1, .15), (0, .2)], 0, 29.62, 23.2, 'y', 12, 'grey')
    h = mirror([(0, 13.15), (2.0, 13.3), (2.05, 13.6), (1.95, 15.2), (1.6, 17.1), (.95, 18.65), (0, 19.45)]); h = mirror(smooth([(0, 13.15), (2.0, 13.3), (2.05, 13.6), (1.95, 15.2), (1.6, 17.1), (.95, 18.65), (0, 19.45)], 2, 50)); y1 = 30.2; B.prism(h, y-.02, y1-.05, 'grey', bottom=False, top=False); B.prism(h, y1-.06, y1, 'slate', bottom=False); B.tube(at_(h, y1-.02), .045, 6, 'grey', closed=True); B.tube(at_(h, y+.05), .045, 6, 'grey', closed=True)
    B.box(2.0, .4, .8, 0, y1+.1, 13.45, .05, 'grey')
    for s in S2_:
        for a, b, t in (((1.95, 15.2), (1.6, 17.1), .35), ((1.6, 17.1), (.95, 18.65), .55)): x, z, w_ = wallspot(a, b, t); B.push(T(s*x, 29.65, z) @ RY(s*w_)); B.cube(.42, .1, .04, 0, 0, .0, 'black'); B.tube([(c*.23, d*.07, .02) for c, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .02, 5, 'grey', closed=True); B.pop()
        eye(B, s*1.8, 29.3, 16.0, s*(pi/2-.18), .12); B.door(s*2.03, y+.03, 13.95, X_(s), .68, 1.7)
        for x, z, k in ((1.2, 17.2, 1), (1.75, 14.0, 1.2), (.6, 18.35, .8)): B.lathe([(.18, 0), (.16, .12), (.16, .3*k), (.26, .34*k), (.26, .48*k), (0, .56*k)], s*x, y1, z, 'y', 18, 'grey')


# ---- her two long houses and the funnels in them -----------------------------------------------------------------------------------------------
def fore_funnel(out):
    A = P('Funnel_Fore'); out.append(A); A.crease = 32; z, a, b = FF; yr = 14.9; za, zf = -5.1, 6.9
    for s in S2_: side_house(A, s, za, zf, None, ye=8.68, yr=DH-.05, y0=4.9, rafts=(5.75, 3.6, 1.45, -.7, -2.85), rake=.95)
    deck_(A, mirror([(0, za+.95), (7.25, za+.95), (7.25, zf-.05), (0, zf-.05)]), DH, .1, 'deck'); A.wall([(-7.2, za+.9), (7.2, za+.9)], foot, DH-.05, .1)
    for s in S2_:
        rail_(A, M_([(7.15, 6.6), (7.15, -4.0)], s), DH, 1.0, 1.8); [boxes(A, s*6.3, DH, c, 2) for c in (2.1, .35, -1.4, -3.1)]; reel(A, s*6.35, DH, 6.1, .8, .9, 'z'); A.box(.95, .5, 1.9, s*6.5, DH+.3, 4.4, .1, 'canvas')
        ladder(A, s*9.12, MD(9, 0)+.3, 8.5, -.15, X_(s)); [eye(A, s*9.1, 6.75, c, s*pi/2, .16) for c in (4.9, 2.9, 1.0, -.8, -2.8)]; A.lathe([(.12, 0), (.16, .12), (0, .2)], s*9.1, 6.75, 1.7, X_(s)[0] if s > 0 else '-x', 14, 'bronze'); A.beam((s*9.25, 8.1, -1.4), (s*9.25, 8.1, -.8), .05, .08, 'canvas')
        # the chambers under the boat deck abaft it, its ladders
        A.box(3.3, 4.4, 3.2, s*6.0, 7.2, -5.7, .05, 'grey'); A.cube(2.4, 1.9, .06, s*6.0, 8.5, -7.31, 'dark'); rail_(A, M_([(4.6, -7.45), (7.4, -7.45)], s), 6.9, .9, .9); A.stairs((s*5.8, MD(6, -9)+.1, -9.5), (s*5.8, DH-.5, -7.4), .8)
    # the louvred house her uptakes come through, and the skirted casing before it
    lv = mirror([(0, -1.35), (4.15, -1.35), (4.4, -1.1), (4.6, 7.6), (0, 7.6)]); y1 = yr; k = lambda f: [(x*f, c) for x, c in lv]; A.loft([at_(lv, DH-.05), at_(k(.965), 13.6), at_(k(.93), y1-.08)], 'grey', caps=False); deck_(A, k(.93), y1, .1, 'deck')
    for s in S2_:
        for i, (z0, z1) in enumerate(((-.75, 1.0), (1.15, 2.05), (2.2, 4.0), (4.15, 5.85), (5.98, 6.75))):
            for v0, v1 in ((12.35, 14.2),)+(((10.85, 12.05),) if i < 3 else ()):
                x = lerp(4.42, 4.57, (((z0+z1)/2)+1.1)/8.7)*lerp(1, .93, ((v0+v1)/2-DH)/4.4)
                with A.at(T(s*(x+.02), (v0+v1)/2, (z0+z1)/2) @ RZ(s*.07) @ RY(s*(pi/2-.025))):
                    l, h = z1-z0, v1-v0; n = round(h/.24); A.cube(l, h, .05, 0, 0, 0, 'dark'); [A.box(l-.04, .12, .2, 0, -h/2+h*(j+.5)/n, .03, .02, 'canvas') for j in range(n)]; A.tube([(p_*l/2, q_*h/2, .03) for p_, q_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .04, 6, 'grey', closed=True)
        rail_(A, M_([(4.1, .9), (4.05, -1.2), (.2, -1.2)], s), yr, 1.0, 1.1); boxes(A, s*3.45, yr, -.75, 2); x, c = GUNS['aa20q'][0][:2]; A.lathe([(.9, 0), (.9, .12), (0, .14)], s*x, yr, c, 'y', 32, 'grey')
    stack(A, [(DT-.02, a+.95, b+1.05, 0), (DT+.42, a+.4, b+.5, 0), (13.0, a+.24, b+.28, 0), (14.28, a+.2, b+.22, 0), (14.3, a+.3, b+.32, 0), (14.44, a+.3, b+.32, 0), (14.46, a+.16, b+.18, 0), (15.3, a+.1, b+.12, 0)], z, sq=.08, n=92, caps=False); hoop(A, a+.93, b+1.03, z, DT+.05, .05, .08); hoop(A, a+.31, b+.33, z, 14.37, .045, .08)
    funnel(A, FF, 15.2, 16.95, (20.5, 18.72, 3.1, 4.7, 5.99), [(-1.2, 8.35, .66), (1.2, 8.1, .66), (-1.25, 5.3, .7), (1.25, 4.9, .7), (0, 2.75, .52), (0, 9.75, .42)], ribs=False, bands=(15.9,))
    for s in S2_:
        with A.at(T(s*(a+.14), 0, 5.4) @ RY(s*pi/2)): A.rungs(0, 15.3, 18.6, .02, 'z+', .42, .33, .16)
        A.box(.25, .9, .5, s*(a-.05), 15.4, 2.9, .04, 'grey'); A.box(.2, .5, .4, s*(a-.3), 15.8, 2.3, .03, 'canvas'); A.box(.08, 1.2, 1.9, s*(a+.28), 13.0, 8.0, .04, 'deck'); [A.beam((s*(a+.34), 13.0+e, 7.1), (s*(a+.34), 13.0+e, 8.9), .05, .06, 'grey') for e in (-.3, .3)]


def after_funnel(out):
    A = P('Funnel_After'); out.append(A); A.crease = 32; z, a, b = FA; yh = 11.3; za, zf = -29.5, -18.5
    for s in S2_: side_house(A, s, za, zf, None, ye=8.68, yr=DH-.05, y0=4.9, rafts=(-22.4, -24.9, -27.6), rake=.42)
    deck_(A, mirror([(0, za+.4), (7.25, za+.4), (7.25, zf), (0, zf)]), DH, .1, 'deck'); [A.wall([(-7.2, c), (7.2, c)], foot, DH-.05, .1) for c in (zf-.05, za+.45)]
    for s in S2_:
        [boxes(A, s*6.35, DH, c, 2) for c in (-26.4, -28.3)]; rail_(A, M_([(7.15, -22.3), (7.15, -29.0), (4.2, -29.0)], s), DH, 1.0, 1.6); ladder(A, s*9.12, MD(9, -26)+.3, 8.5, -26.6, X_(s)); eye(A, s*9.1, 6.3, -27.3, s*pi/2, .2); ringbuoy(A, s*9.2, 5.9, -28.0, 'x'); [A.tube([(s*9.2, 5.5, c), (s*9.2, 6.8, c), (s*9.28, 7.05, c-.15)], .05, 7, 'canvas') for c in (-28.6, -28.85)]
        # a brow stowed along its foot, a coil of netting by it
        [A.beam((s*9.3, v, -19.9), (s*9.3, v, -26.2), .07, .09, 'wood') for v in (5.45, 6.1)]; [A.beam((s*9.3, 5.45, -20.1-.36*i), (s*9.3, 6.1, -20.1-.36*i), .05, .06, 'wood') for i in range(17)]; A.box(.35, .85, .9, s*9.35, 5.7, -19.35, .04, 'wood')
        stalk(A, s*9.65, 6.15, 12.25, -19.95, 1.58); A.beam((s*8.6, 8.4, -19.95), (s*9.65, 8.4, -19.95), 1.6, 2.2, 'grey')
        # the stand for her 5.5 cm twin: a planked round on a stem, a low curb and a rail
        x, c = GUNS['aa55'][2][:2]; A.lathe([(.5, DH), (.5, 10.75), (1.3, 10.85), (1.95, 11.05), (2.0, 11.12), (2.0, yh+.2), (1.9, yh+.2), (1.9, yh)], s*x, 0, c, 'y', 52, 'grey'); A.lathe([(1.9, yh), (0, yh+.01)], s*x, 0, c, 'y', 52, 'wood'); A.lathe([(1.0, yh), (1.0, yh+.1), (0, yh+.1)], s*x, 0, c, 'y', 36, 'grey'); [A.rod((s*(x+1.95*math.sin(t)), yh+.15, c+1.95*math.cos(t)), (s*(x+1.95*math.sin(t)), yh+1.1, c+1.95*math.cos(t)), .028, 5, 'rail') for t in [lerp(.2, 2.9, i/8) for i in range(9)]]
    # the planked deck about her mainmast at the stands' height, a quad on either end of it
    pf = [(0, -31.4), (5.0, -31.4), (5.75, -30.7), (5.8, -29.2), (5.2, -27.6), (4.5, -26.2), (0, -26.2)]; deck_(A, mirror(pf), yh, .16, 'wood'); A.prism(mirror([(0, -31.3), (4.6, -31.3), (4.9, -30.6), (4.9, -27.6), (0, -27.6)]), DH-.05, yh-.1, 'grey', bottom=False, top=False)
    for s in S2_: rail_(A, M_([(4.9, -31.3), (5.65, -30.65), (5.7, -29.25), (5.15, -27.7)], s), yh, 1.0, 1.0); x, c = GUNS['aa30q'][6][:2]; A.lathe([(.62, 0), (.62, .05), (.45, .5), (.45, .55), (0, .55)], s*x, yh, c, 'y', 32, 'dark')
    # her casing, skirted to the house; the lamps' platform about her forward half, on a cone
    stack(A, [(DH-.05, a+1.0, b+1.0, 0), (11.1, a+.45, b+.5, 0), (11.7, a+.12, b+.15, 0), (12.6, a+.04, b+.04, 0), (14.6, a+.02, b+.02, 0)], z, sq=.08, n=92, caps=False); yl = 13.65
    lx, lz = 5.05, -19.95; rim = [(0, -17.2), (2.0, -17.3), (3.6, -18.15)]+arc(lx, lz, 1.35, math.radians(-30), math.radians(160), 22)+[(3.9, -22.3), (3.1, -23.2)]; pl = mirror([(0, -23.2)]+rim[::-1]); deck_(A, pl, yl, .14, 'deck'); k = lambda f, v: [(x*f, v, -20.4+(c+20.4)*f) for x, c in pl]; A.loft([k(.5, yl-3.0), k(.72, yl-1.4), k(.985, yl-.12)], 'grey', caps=False)
    for s in S2_: rail_(A, M_(rim[1:-1], s), yl, 1.0, 1.1); A.lathe([(.8, 0), (.8, .1), (.5, .2), (.5, .25), (0, .25)], s*lx, yl, lz, 'y', 36, 'grey'); LAMPS.append((s*lx, yl+.2, lz, s)); A.lathe([(.4, 0), (.4, 2.75), (.48, 2.8), (.48, 3.0), (.3, 3.12), (0, 3.15)], s*2.95, yl, -18.3, 'y', 26, 'grey')
    funnel(A, FA, 14.5, 16.35, (19.5, 17.95, 2.78, 4.25, -23.22), [(-1.1, -20.7, .64), (1.1, -21.0, .64), (-1.1, -23.5, .62), (1.1, -23.75, .62), (0, -25.9, (1.65, .9))], ribs=True, bands=(15.4,))
    for s in S2_:
        with A.at(T(s*(a+.14), 0, -23.5) @ RY(s*pi/2)): A.rungs(0, yh+.2, 18.2, .02, 'z+', .42, .33, .16)
        A.lathe([(.13, 0), (.13, .8), (.3, .9), (.3, 1.05), (0, 1.1)], s*(a+.15), 14.3, -24.6, 'y', 16, 'grey'); A.tube([(s*(a-.25), 13.3, -25.9), (s*(a-.05), 15.7, -25.9), (s*(a+.3), 16.2, -26.5)], .08, 8, 'grey')


# ---- between them ------------------------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Boat_Deck'); out.append(A); A.crease = 30; y = DH; boat_deck(A, 5.62, y, -18.5, -4.3, gap=-11.5)
    C = P('Cranes'); out.append(C); C.crease = 30
    for s in S2_: crane(C, s, 9.65, -3.5, MD(9.65, -3.5), 10.1, (7.1, 15.1, -13.5), (5.45, 11.25, -18.5)); davits(C, s, 13.3, -1.7, 5.1, MD(13.2, 2), 8.5, 10.9)
    F = P('Boats'); out.append(F); F.crease = 34
    for x, z, l in ((3.6, -7.1, 10.8), (-3.6, -7.1, 10.8), (0, -6.6, 10.4)): motorboat(F, x, y+.55, z, l, 2.9, 1.75, 0); chocks(F, x, y, z, l, 2.6, .3)
    for x in (-4.35, -1.5, 1.5, 4.35): gig(F, x, y+.5, -15.3, 7.9, 2.1, .95); chocks(F, x, y, -15.3, 7.9, 1.7, .25)
    for s in S2_:
        v = MD(11.4, 1.5); gig(F, s*11.3, v+.5, 1.5, 7.9, 2.2, 1.0); chocks(F, s*11.3, v, 1.5, 7.9, 1.7, .3); [F.lathe([(.17, 0), (.24, .2), (.2, .4), (.06, .5), (.06, .62), (0, .64)], s*9.75, v, 2.4-.45*i, 'y', 16, 'red') for i in range(3)]
        for xx in (4.2, 6.9): reel(F, s*xx, MD(6, -17), -17.2, 1.05, 1.5, 'z')
    catapult(out, -11.5, 13.2, 10.2, (5.9, 6.0))


# ---- abaft her after funnel: the after house, the after control, her mainmast ---------------------------------------------------------------------------
AL = [(0, -50.8), (4.45, -50.7), (5.75, -46.1), (5.8, -45.8), (5.85, -29.0), (0, -29.0)]
AU = [(0, -42.9), (1.3, -42.6), (3.8, -41.15), (4.1, -35.7), (4.25, -31.0), (4.25, -29.0), (0, -29.0)]
def after(out):
    A = P('After_House'); out.append(A); A.crease = 28; W = mirror(AL); A.prism(W, foot, DA-.1, 'grey', bottom=False, top=False); deck_(A, W, DA, .16, 'wood'); A.tube(at_(W, lambda x, z: MD(x, z)+.05), .05, 6, 'grey', closed=True); U = mirror(AU); A.prism(U, DA-.05, DU-.1, 'grey', bottom=False, top=False); A.tube(at_(U, DA+.05), .05, 6, 'grey', closed=True)
    # its upper deck: planked out past its walls abaft to a round end, out each side to a 5.5 cm stand; the screens about it
    ends = [(0, -44.9), (1.4, -44.6), (2.6, -43.8), (3.3, -42.9), (3.78, -41.1)]; st = [(3.95, -35.65), (4.75, -35.1), (5.75, -34.4), (6.4, -33.5), (6.6, -32.5), (6.35, -31.7), (5.7, -31.15), (5.0, -31.0)]; d = mirror(ends+st+[(4.2, -30.9), (0, -30.9)]); deck_(A, d, DU, .16, 'wood'); es = smooth(ends, 1, 30)
    for s in S2_:
        sm = smooth(st, 2, 50); q = M_(sm, s); plate_(A, q, DU-.18, lambda x, z: lerp(11.5, 12.05, min(1, max(0, (-z-34.0)/1.6))), th=.08); plate_(A, M_([(3.95, -35.65), (3.78, -41.1)], s), DU-.18, lambda x, z: lerp(12.05, 11.42, (-z-35.65)/5.45), th=.08); plate_(A, M_(es[::-1], s), DU-.18, lambda x, z: 11.42 if z > -43.5 else 11.55, th=.08)
        c0_ = (4.9, -33.0); g = lambda f, v: [(s*(c0_[0]+(abs(x)-c0_[0])*f), v, c0_[1]+(z-c0_[1])*f) for x, z in q]; A.loft([g(.45, 9.95), g(.85, 10.2), g(.985, DU-.15)], 'grey', caps=True); A.tube([(s*5.1, 10.1, -33.3), (s*5.1, DA, -33.3)], .28, 20, 'grey')
        x, c, v = GUNS['aa55'][3]; A.lathe([(1.0, DU), (1.0, v-.02), (0, v-.02)], s*x, 0, c, 'y', 36, 'grey')
        rail_(A, M_([(4.35, -50.55), (5.65, -46.05), (5.72, -45.8), (5.75, -30.2)], s), DA, 1.0, 1.5)
        # along the lower wall: doors, scuttles, lockers, a stair down its cut corner; along the upper the shutter, a float rack, the spare barrels
        for c in (-34.8, -39.2): A.door(s*5.83, MD(5.8, c)+.08, c, X_(s), .8, 1.65)
        [eye(A, s*5.83, 6.6, c, s*pi/2, .16) for c in (-31.5, -37.1, -41.3, -44.2)]; [A.lathe([(.13, 0), (.13, .7), (.06, .8), (.06, .9), (0, .91)], s*6.05, MD(6, -42)+.3, -42.3-.35*i, 'y', 14, 'grey') for i in range(4)]; chest(A, s*6.9, MD(7, -47.4), -47.4, pi/2-.2, 1.2, .8, .9)
        w_ = math.atan2(4.6, 1.3); eye(A, s*5.1, 6.6, -48.4, s*(pi/2+.28), .22)
        with A.at(T(s*5.62, 0, -46.9) @ RY(s*.28)): A.stairs((s*.5, MD(6, -49.5)+.1, -2.3), (s*.5, DA, .2), .7)
        with A.at(T(s*4.55, DA+.5, -48.1) @ RY(s*.28)): A.lathe([(0, -2.25), (.27, -2.25), (.31, -2.1), (.31, 2.1), (.27, 2.25), (0, 2.25)], 0, 0, 0, 'z', 26, 'grey'); [A.box(.5, .32, .12, 0, -.34, c, .02, 'grey') for c in (-1.5, 0, 1.5)]
        ux = lambda c: table([(-41.15, 3.8), (-35.7, 4.1), (-29, 4.25)])(c); sh = lambda c0, c1: T(s*(ux((c0+c1)/2)), 0, (c0+c1)/2) @ RY(s*(pi/2+.055))
        with A.at(sh(-41.0, -39.1)): A.cube(1.9, 1.65, .08, 0, 9.5, .03, 'dark'); [A.box(1.84, .1, .2, 0, 8.78+.19*i, .1, .02, 'canvas') for i in range(8)]
        with A.at(sh(-41.1, -39.9)): A.tube([(a_*.55, 8.05+b_*.5, .2) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .15, 10, 'canvas', closed=True); A.cube(.85, .8, .05, 0, 8.05, .1, 'dark'); [A.beam((e, 7.7, .28), (e, 8.4, .28), .06, .05, 'wood') for e in (-.18, .18)]; A.ring(.25, .07, .75, 8.0, .12, 'z', 18, 7, 'red')
        for c in (-38.2, -36.6):
            with A.at(sh(c-.7, c+.7)): [A.lathe([(.1, -.75), (.1, .75), (0, .75)], 0, v, .2, 'x', 10, 'dark') for v in (8.0, 8.35)]; [A.ring(.12, .03, e, v, .2, 'x', 12, 5, 'canvas') for v in (8.0, 8.35) for e in (-.5, 0, .5)]; A.box(1.3, .3, .5, 0, DA+.16, .35, .04, 'grey')
        [eye(A, s*ux(c), 8.6, c, s*pi/2, .17) for c in (-30.3, -32.4, -34.7)]; A.door(s*ux(-31.4), DA+.03, -31.4, X_(s), .76, 1.65); chest(A, s*3.2, DU, -36.5, pi/2, 1.3, .8, .7); chest(A, s*2.5, DU, -42.3, 0, .8, .7, .6)
        for a, b in ((3.35, -40.2), (2.6, -43.2)): A.lathe([(.16, 0), (.11, .1), (.1, .75), (.2, .82), (.2, 1.0), (0, 1.05)], s*a, DU, b, 'y', 16, 'grey'); A.box(.55, .38, .42, s*a, DU+1.15, b, .05, 'canvas')
    for x, z in ((1.0, -44.2), (1.2, -47.3)): A.box(1.1, .12, 1.3, x, DA+.06, z-.6, .03, 'dark')
    # the after control: a house with a round front, its after face flat, slits under its roof; the director on it
    c0 = [(0, -36.25), (.7, -36.35), (1.55, -37.0), (2.0, -38.0), (2.1, -39.3), (1.85, -41.35), (1.0, -41.75), (0, -41.9)]; c0 = mirror(smooth(c0[::-1], 2, 50)); yc = 13.55; A.prism(c0, DU-.02, yc-.04, 'grey', bottom=False, top=False); A.prism(c0, yc-.05, yc, 'slate', bottom=False); A.tube(at_(c0, yc-.02), .05, 6, 'grey', closed=True); A.tube(at_(c0, DU+.06), .045, 6, 'grey', closed=True)
    for s in S2_:
        for a, b, w in ((2.1, -38.6, pi/2-.08), (2.02, -40.2, pi/2+.12), (1.45, -41.57, pi-.4)): A.push(T(s*a, 12.95, b) @ RY(s*w)); A.cube(.42, .1, .05, 0, 0, 0, 'black'); A.tube([(c*.24, e*.08, .02) for c, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .022, 5, 'grey', closed=True); A.pop()
        [A.lathe([(.2, 0), (.16, .2), (.24, .26), (.2, .45), (0, .5)], s*x, yc, c, 'y', 16, 'grey') for x, c in ((1.4, -41.0), (1.45, -37.3))]
    A.rungs(.9, DU+.2, yc-.1, -41.78, 'z-', .42, .33, .12); finder(A, yc+.05, -38.1, -40.45, pole=True, half=5.25, fwd=-1)
    z = -38.25; A.lathe([(.34, 16.1), (.34, 17.15), (.38, 17.2), (.38, 17.3), (.2, 17.35)], 0, 0, z, 'y', 26, 'grey'); at = pole(A, (0, 17.2, z), (0, 22.35, z+.03), lambda v: lerp(.2, .13, (v-17)/5.4)); framed(A, (-2.1, 21.3, z), (2.1, 21.3, z), .75, .07, 4)
    for i in range(16): c = at(17.4+.27*i); A.rod((0, c.y, c.z+.12), (0, c.y, c.z+.38), .025, 5, 'grey')


def mainmast(out):
    "her mainmast, stepped on a small house against the after funnel"
    N = P('Mainmast'); out.append(N); N.crease = 34; z = ZM; y0, y1 = 11.3, 13.72; h = mirror([(0, -30.7), (1.3, -30.65), (1.5, -30.3), (1.5, -28.9), (3.2, -28.7), (3.4, -28.3), (3.4, -25.9), (0, -25.9)]); N.prism(h, y0, y1-.07, 'grey', bottom=False, top=False); deck_(N, h, y1, .12, 'deck'); N.tube(at_(h, y0+.05), .05, 6, 'grey', closed=True)
    for s in S2_: N.door(s*3.4, y0+.05, -27.2, X_(s), .74, 1.7); N.door(s*1.5, y0+.05, -29.7, X_(s), .7, 1.7); rail_(N, M_([(3.3, -26.1), (3.3, -28.25), (3.0, -28.65), (1.45, -28.9), (1.45, -30.3), (.3, -30.55)], s), y1, 1.0, 1.0); N.box(.3, .5, .3, s*3.5, 12.9, -28.0, .04, 'grey'); N.lathe([(0, 0), (.3, .1), (.08, .4), (.05, .5), (.05, 1.1), (0, 1.1)], s*2.3, y1, -27.2, 'y', 18, 'canvas')
    return mast(N, z, y1-.05, 40.45, 29.15, 38.0, (y1+.15, 21.9, 24.8, 33.7), (19.3, 38.8), 80, (-.35, -.5))
