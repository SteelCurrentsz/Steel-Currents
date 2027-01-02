"""Steel Currents: Naval Battles. HMS Leviathan's upperworks (Remodeled), traced off the owner's five pictures of her (Jan 2027): one camera
each was solved for them off where her stem, stern, masts and screws stand, and the places and heights below were read through them. Two long
low houses, a 6-inch over each end of them; a faceted bridge tower with a flared windbreak round its open top, the main director and the
missile-age dishes on their pedestals behind it; two upright slab-sided funnels under raked caps; two lattice masts, black in their middle;
a plated after tower with a boxed long-range aerial on its head. Plain plate all through. Outlines run up her port side. Metres."""
from common import *
from scharnhorst_up import at_, deck_, plate_, rail_, ladder, steps, ringbuoy, oval_, whip
from hannover_up import M_, chest, reel
from traced import body as body_, plate3
from beowulf_up import eye, along, barred, pane, mush, sight, wallspot, locker_

D1, D2, DC, DK = 9.1, 11.5, 11.45, 13.8                     # her low house's deck, the step on it, the 6-inch's over B, the crane house's
WB, WT, RF, BK = 17.95, 20.35, 21.35, 21.75                 # the wheelhouse's foot and head, the open bridge's floor, the block's roof behind it
H1, H2, H3, HX, HL = 11.15, 13.65, 16.0, 11.0, 8.35         # abaft: the gun deck's house, the funnel's, the mast's, the 6-inch's over X, the lowest
ZF, ZA = 18.15, -5.5                                        # the middles of her two funnels
S2_ = (1, -1); LAMPS = []; MD = None
on = lambda x, z: MD(abs(x), z)


def house_(p, q, y0, y1, top='deck', whole=True, lip=.1, edge=True):
    "a plain house: one wall round it, a dark foot where it stands on her weather deck, a flush lid with a rounded edge"
    o = mirror(q) if whole else q; f = (lambda x, z: on(x, z)-.06) if y0 is None else y0-.03
    p.prism(o, f, y1-.01, 'grey', bottom=False, top=False); p.prism(o, y1-.02, y1, top, bottom=False)
    if edge: p.tube(at_(o, y1-.03), .055, 7, 'grey', closed=True)
    p.tube(at_(o, (lambda x, z: on(x, z)+.07) if y0 is None else y0+.04), .05, 6, 'dark' if y0 is None else 'grey', closed=True); return o
def part(q, s): return [(s*x, z) for x, z in (q if s > 0 else q[::-1])]
def round_(x, z, r, a0, a1, n=12): return [(x+r*math.sin(t), z+r*math.cos(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]
def mesh(p, a, b, t, w, y0, y1, s=1):
    "a screened air opening: a dark hole behind a diamond net"
    x, z, q = wallspot(a, b, t); h = y1-y0; n = max(2, round(w/.17)); m = max(2, round(h/.17))
    with p.at(T(s*x, (y0+y1)/2, z) @ RY(s*q)):
        p.cube(w, h, .03, 0, 0, .01, 'black'); p.tube([(c*w/2, d*h/2, .03) for c, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .035, 6, 'grey', closed=True); st = w/n
        for i in range(-m, n+1):                                                                # both sets of slants, clipped to the frame
            for k in (1, -1):
                u0, u1 = i*st, i*st+h; c0, c1 = max(0, u0), min(w, u1)
                if c1-c0 < .03: continue
                f = lambda u: (k*(u-w/2), u-u0-h/2, .035); p.rod(f(c0), f(c1), .012, 4, 'grey')
def rungs_on(p, a, b, t, y0, y1, s=1):
    x, z, q = wallspot(a, b, t); p.push(T(s*x, 0, z) @ RY(s*q)); p.rungs(0, y0, y1, .0, 'z+', .42, .31, .13); p.pop()
def door_on(p, a, b, t, y, s=1, w=.66, h=1.6):
    x, z, q = wallspot(a, b, t); p.push(T(s*x, 0, z) @ RY(s*q)); p.door(0, y, 0, 'z+', w, h); p.pop()
def bars_(p, a, b, t, y, s=1):
    "three long openings one over another beside a door, their rims proud: how the pictures draw her louvres"
    x, z, q = wallspot(a, b, t)
    with p.at(T(s*x, y, z) @ RY(s*q)): [p.tube([(c*.28, v+d*.15, .01) for c, d in ((-.7, -1), (.7, -1), (1, -.5), (1, .5), (.7, 1), (-.7, 1), (-1, .5), (-1, -.5))], .03, 5, 'grey', closed=True) for v in (-.42, 0, .42)]
def canister(p, x, y, z, l=1.25, r=.29):
    "a raft in its drum: two ribbed halves, the bands round it, its cradle"
    p.lathe([(0, -l/2), (r*.55, -l/2+.02), (r, -l/2+.17), (r, -.2), (r*1.05, -.18), (r*1.05, -.1), (r, -.08), (r, .08), (r*1.05, .1), (r*1.05, .18), (r, .2), (r, l/2-.17), (r*.55, l/2-.02), (0, l/2)], x, y, z, 'z', 22, 'grey')
def dish(p, x, y, z, r, yaw=0.0, tilt=0.0, mat='grey'):
    "a shallow round mirror, its rim, its back, the horn on a stalk before it"
    with p.at(T(x, y, z) @ RY(yaw) @ RX(-tilt)):
        p.lathe([(0, .0), (r*.35, .02), (r*.7, .1), (r, .26), (r+.035, .27), (r+.035, .21), (r*.7, .03), (r*.3, -.08), (0, -.1)], 0, 0, 0, 'z', 40, mat); p.ring(r+.01, .03, 0, 0, .25, 'z', 40, 6, 'grey')
        p.rod((0, 0, .0), (0, 0, r*.95), .025, 6, 'white'); p.lathe([(.06, 0), (.06, .12), (0, .13)], 0, 0, r*.9, 'z', 10, 'white')
def small_director(p, x, y, z, yaw=0.0, h=.9, r=.98):
    "the light guns' director: a six-sided coned foot, a boxed head on a yoke, its dish ahead"
    with p.at(T(x, y, z) @ RY(yaw)):
        hx = lambda k: [(k*math.cos(pi/3*i+pi/6), k*math.sin(pi/3*i+pi/6)) for i in range(6)]
        if h > .3: body_(p, [[(a, v, b) for a, b in hx(k)] for v, k in ((-.02, 1.25), (h*.97, .78), (h, .74))]); p.lathe([(.7, 0), (.7, .06), (.5, .1), (0, .1)], 0, h, 0, 'y', 30, 'grey')
        else: p.lathe([(.8, -.01), (.8, .1), (.6, .14), (0, .14)], 0, 0, 0, 'y', 34, 'grey'); h = .06
        p.lathe([(.42, h+.06), (.36, h+.5), (.3, h+.55)], 0, 0, 0, 'y', 24, 'grey'); c = h+1.12
        p.box(.72, .5, .8, 0, c-.35, -.1, .05, 'grey'); p.box(.95, .4, .55, 0, c+.1, -.12, .05, 'grey'); p.box(.6, .22, .9, 0, c+.42, -.2, .04, 'grey')
        for e in S2_: p.box(.1, .8, .34, e*.52, c-.1, .1, .03, 'grey'); p.lathe([(.1, 0), (.1, .5), (.13, .52), (.13, .58), (0, .6)], e*.3, c+.42, -.1, 'z', 14, 'grey'); p.tube([(e*.52, c-.4, -.4), (e*.62, c-.2, -.75), (e*.5, c+.3, -.75), (e*.3, c+.4, -.6)], .03, 6, 'grey'); p.cyl(.16, .12, e*.6, c, .1, 'x', 18, .02, 'grey')
        for k in range(3): p.cube(.14, .1, .02, -.26+.26*k, c+.1, .165, 'dark')
        dish(p, 0, c+.0, .42, r, 0, .06)
def lamp_(p, x, y, z, yaw=0.0, r=.34, arm=True):
    "a signal lamp in its fork"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r*.75, -r*1.1), (r, -r*.9), (r, r*.7), (r*1.06, r*.72), (r*1.06, r*.86), (r*.94, r*.88), (r*.94, r*.75), (0, r*.75)], 0, r*2.1, 0, 'z', 24, 'dark'); p.lathe([(0, 0), (r*.5, .0), (r*.75, .03)], 0, r*2.1, -r*1.14, 'z', 22, 'dark'); p.lathe([(r*.93, 0), (0, .03)], 0, r*2.1, r*.76, 'z', 22, 'glass'); p.lathe([(r*.3, 0), (r*.3, r*.25), (r*.16, r*.3), (r*.16, r*.45), (0, r*.45)], 0, r*3.1, -.02, 'y', 12, 'dark')
        for e in S2_: p.beam((e*r*1.12, r*.55, 0), (e*r*1.12, r*2.15, 0), .05, .09, 'dark')
        p.beam((-r*1.14, r*.55, 0), (r*1.14, r*.55, 0), .08, .06, 'dark'); p.lathe([(r*.45, -.01), (r*.3, .05), (r*.2, r*.55), (0, r*.55)], 0, 0, 0, 'y', 14, 'dark')
def tripod_gun(p, x, y, z, yaw=0.0):
    "a machine gun on its three-legged stand on the deck"
    with p.at(T(x, y, z) @ RY(yaw)): [p.rod((0, .72, 0), (.4*math.sin(a), .02, .4*math.cos(a)), .03, 6, 'dark') for a in (0, 2.1, -2.1)]; p.box(.12, .14, .62, 0, .84, .02, .02, 'dark'); p.cyl(.03, .8, 0, .86, .68, 'z', 10, .005, 'dark'); p.box(.2, .18, .26, .16, .84, 0, .02, 'dark'); p.rod((-.1, .84, -.3), (.1, .84, -.46), .02, 5, 'dark')


# ---- her two low houses, the crane house across the fore one, the boxes the 6-inch stand on ---------------------------------------------------
LOWF = [(6.0, -1.5), (6.0, 13.5), (9.35, 13.55), (9.05, 18.5), (9.0, 26.5), (8.8, 29.3), (8.65, 35.7), (8.0, 40.5), (4.5, 45.9), (3.4, 46.3)]
STEP = [(5.4, 18.5), (9.02, 18.5), (8.98, 26.1), (5.6, 28.6)]
CH = [(3.9, 31.0), (4.75, 35.2), (4.75, 39.3), (2.35, 43.9)]
CRANE = [(2.3, 13.5), (9.37, 13.5), (9.06, 18.55), (5.6, 19.5), (2.3, 19.5)]
BOXF, BOXA = (7.3, 11.55, 3.5, 9.3, 9.0), (5.2, 10.0, -29.95, -23.3, 8.45)
def rafts_flat(p, a, b, ts, y, s, w=1.5, h=2.1):
    "floater nets stood up on a wall: a fat grey oval ring, a brown lattice within"
    for t in ts:
        x, z, q = wallspot(a, b, t); r = .2; k = w/2-r; m = h/2-k-r
        with p.at(T(s*x, y, z) @ RY(s*q)):
            o = [(k*math.cos(u), m+k*math.sin(u), .24) for u in [pi*i/12 for i in range(13)]]+[(-k*math.cos(u), -m-k*math.sin(u), .24) for u in [pi*i/12 for i in range(13)]]; p.tube(o, r, 11, 'grey', closed=True)
            for i in range(-3, 4): e = i*.15; l = m+math.sqrt(max(0, k*k-e*e)); p.rod((e, -l, .24), (e, l, .24), .022, 5, 'wood')
            for i in range(-4, 5): v = i*.2; l = k if abs(v) < m else math.sqrt(max(0, k*k-(abs(v)-m)**2)); p.rod((-l, v, .24), (l, v, .24), .022, 5, 'wood')
            for v in (-m-k*.7, -.3, .3, m+k*.7): p.tube([(d*(k+r+.02), v, .0) for d in (-1,)]+[(-(k+r+.02), v, .44), (k+r+.02, v, .44), (k+r+.02, v, 0)], .018, 4, 'rail') if abs(v) < 1 else None
def fore_low(out):
    A = P('Superstructure_Deck'); out.append(A); A.crease = 30
    o = mirror(LOWF); A.prism(o, lambda x, z: on(x, z)-.06, D1-.01, 'grey', bottom=False, top=False); A.prism(o, D1-.02, D1, 'deck', bottom=False); A.tube(at_(o, D1-.03), .06, 7, 'grey', closed=True); A.tube(at_(o, lambda x, z: on(x, z)+.07), .05, 6, 'dark', closed=True)
    for s in S2_:
        house_(A, part(STEP, s), D1, D2, whole=False)
        # the crane house: its flush side, rails round its roof, the locker and cowl on it
    house_(A, mirror(CRANE), D1, DK, whole=False)
    for s in S2_:
        q = [(5.75, 19.35), (8.95, 18.45), (9.25, 13.65), (2.6, 13.65)]; rail_(A, [(s*x, z) for x, z in q[:3]], DK, 1.0, 1.3); rail_(A, [(s*9.25, 13.65), (s*7.9, 13.65)], DK, 1.0, 1.2); rail_(A, [(s*5.1, 13.65), (s*2.6, 13.65)], DK, 1.0, 1.2)
        w = [(6.0, 13.5), (9.35, 13.55)]; a, b = (9.37, 13.5), (9.06, 18.55)
        eye(A, s*wallspot(a, b, .32)[0], 12.5, 15.1, s*pi/2); eye(A, s*wallspot(a, b, .1)[0], 10.0, 14.0, s*pi/2); rungs_on(A, a, b, .62, D1-1.0, DK-.1, s); rungs_on(A, a, b, .9, on(9, 18)+.9, D2+.0, s)
        ladder(A, s*7.3, D2+.1, DK, 18.95, 'z+'); bars_(A, (5.6, 19.5), (9.06, 18.55), .35, 12.6, s); locker_(A, s*6.1, DK, 18.5, 1.4, .9, .8, s*.25); locker_(A, s*3.5, DK, 18.9, 1.0, 1.1, .8)
        # along the long wall: two rows of raft drums on ladders, scuttles over and under them, a door, the red locker at the step's head
        a, b = (9.35, 13.55), (9.05, 26.2); x_ = lambda z: wallspot((9.35, 13.55), (9.05, 18.5), (z-13.55)/4.95)[0] if z < 18.5 else lerp(9.05, 9.0, (z-18.5)/8)
        for i in range(7):
            z = lerp(25.2, 14.9, i/6)
            for y in (10.35, 9.35): canister(A, s*(x_(z)+.34), y, z); [A.beam((s*(x_(z)+.0), y-.28, z+e), (s*(x_(z)+.42), y-.28, z+e), .05, .05, 'grey') for e in (-.35, .35)]
            A.push(T(s*x_(z-.85), 0, z-.85)); A.rungs(0, 9.0, 11.35, 0, 'x+' if s > 0 else 'x-', .36, .3, .1) if i < 6 else None; A.pop()
        for z in (24.0, 21.2, 18.1, 15.2): eye(A, s*x_(z), 8.25, z, s*pi/2, .18)
        for z in (19.8, 17.2): eye(A, s*x_(z), 11.1, z, s*pi/2, .15)
        A.door(s*x_(16.0), on(9, 16)+.15, 16.0, 'x+' if s > 0 else 'x-', .8, 1.55); A.box(.42, .95, 1.15, s*9.16, 10.95, 26.3, .06, 'red'); [A.cube(.03, .06, .95, s*9.385, v, 26.3, 'dark') for v in (10.8, 11.1)]
        [chest(A, s*(x_(z)+.5), on(9.6, z), z, s*pi/2, 1.3, .6, .7) for z in (24.2,)]
        # its fore part: scuttles, a spare drum of wire lying on the deck's rim, rails; the whip-thin machine guns abreast the barbette
        along_(A, LOWF[5], LOWF[6], 8.2, (.25, .62), s); along_(A, LOWF[6], LOWF[7], 8.2, (.2, .55, .85), s); along_(A, LOWF[7], LOWF[8], 8.2, (.2, .6), s); bars_(A, LOWF[6], LOWF[7], .38, 8.25, s)
        rail_(A, [(s*8.83, 26.7), (s*8.7, 29.4), (s*8.52, 35.6), (s*7.88, 40.4), (s*4.4, 45.72)], D1, 1.0, 1.4); rail_(A, [(s*5.75, 28.4), (s*8.86, 26.05), (s*8.9, 18.75)], D2, 1.0, 1.4)
        bars_(A, STEP[2], STEP[3], .45, 10.3, s); ladder(A, s*8.0, D1+.1, D2, 26.95, 'z+') if 0 else None; steps(A, (s*6.15, D1, 30.3), (s*6.15, D2, 28.4), .6)
        # abaft her crane house the wall is set well in; screened openings along it, rails over them, lifebuoys
        for z in (11.6, 2.6, 1.0): mesh(A, (6.0, z-.01), (6.0, z+.01), .5, 1.1, 7.65, 8.75, s)
        rail_(A, [(s*5.85, -1.3), (s*5.85, 13.3)], D1, 1.0, 1.4); ringbuoy(A, s*6.0, D1+.55, -.6, 'x'); eye(A, s*6.0, 8.3, 9.9, s*pi/2); A.door(s*6.0, on(6, 8)+.15, 8.6, 'x+' if s > 0 else 'x-', .7, 1.5)
        [eye(A, s*x, y, 13.52, pi, .16) for x, y in ((7.0, 12.4), (8.3, 10.2), (6.8, 8.0))]; mesh(A, (8.9, 13.53), (7.0, 13.5), .5, 1.5, 7.3, 8.9, s) if 0 else mesh2(A, s*8.3, 8.0, 13.5, 1.3, 1.5)
        for (x0, x1, z0, z1, y) in (BOXF, BOXA):
            c = .28; q = [(x0, z0), (x1-c, z0), (x1, z0+c), (x1, z1-c), (x1-c, z1), (x0, z1)]; house_(A, part(q, s), None, y, whole=False)
            rail_(A, [(s*(x1-.15), z0+.2), (s*(x1-.15), z1-.2)], y, .35, 1.5) if y < 8.8 else None
        mesh2(A, s*9.4, 8.05, BOXF[2], 2.6, 1.0); [eye(A, s*BOXA[1], 7.75, z, s*pi/2) for z in (-25.3, -28.4)]; A.door(s*(BOXA[0]+1.2), on(7, -23)+.12, BOXA[3], 'z+', .7, 1.25)
        # the 6-inch crews' crowsfeet: pairs of little goosenecks at each wall's foot
        for x, z in ((9.5, 22.9), (9.5, 22.4), (9.75, 15.6), (9.75, 15.1)): goose(A, s*x, z, .5)
def win(p, x, y, z, w, a, b, disc=False):
    "a window: dark glass in a slim proud frame, a clear-view disc on some"
    with p.at(T(x, y, z) @ RY(w)):
        p.cube(a, b, .03, 0, 0, .012, 'black'); p.tube([(c*(a/2+.02), d*(b/2+.02), .025) for c, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .018, 5, 'grey', closed=True)
        if disc: p.ring(min(a, b)*.4, .025, 0, 0, .035, 'z', 26, 5, 'grey'); p.lathe([(.07, .03), (.07, .06), (0, .06)], 0, 0, 0, 'z', 12, 'grey')
def along_(p, a, b, y, ts, s, r=.18):
    for t in ts: x, z, w = wallspot(a, b, t); eye(p, s*x, y, z, s*w, r)
def mesh2(p, x, y, z, w, h):
    "the same screen in a wall that faces aft"
    p.push(T(x, y, z) @ RY(pi)); mesh(p, (.01, 0), (-.01, 0), .5, w, -h/2, h/2) if 0 else None; n = round(w/.2); p.cube(w, h, .03, 0, 0, .01, 'black'); p.tube([(c*w/2, d*h/2, .03) for c, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .035, 6, 'grey', closed=True)
    [p.rod((-w/2+w*i/n, -h/2, .035), (-w/2+w*i/n, h/2, .035), .014, 4, 'grey') for i in range(1, n)]; m = round(h/.2); [p.rod((-w/2, -h/2+h*i/m, .035), (w/2, -h/2+h*i/m, .035), .014, 4, 'grey') for i in range(1, m)]; p.pop()
def goose(p, x, z, h=.55, r=.09): v = on(x, z); k = 1 if x > 0 else -1; p.tube([(x, v-.03, z), (x, v+h*.7, z), (x+k*.06, v+h*.95, z), (x+k*.2, v+h, z), (x+k*.3, v+h*.8, z), (x+k*.31, v+h*.62, z)], r, 9, 'grey')


# ---- the bridge tower ------------------------------------------------------------------------------------------------------------------------------
def fan(z, k): return None
TLO = [(4.1, 22.9), (5.45, 27.2), (5.0, 31.4), (3.75, 35.6), (2.2, 37.9)]          # its foot on the low house
THI = [(4.1, 22.9), (5.45, 27.2), (5.0, 31.4), (3.75, 35.2), (2.3, 36.75)]          # the same walls under the wheelhouse
WH = [(4.6, 27.2), (5.0, 30.6), (4.95, 32.3), (4.55, 36.95), (3.45, 37.6)]          # the wheelhouse
def grow(q, d, hold=1):
    "an outline stood off all round but where it meets the block behind"
    o = outset(q+[(-x, z) for x, z in q[::-1]], d); o = o[:len(q)]; return [q[i] if i < hold else v for i, v in enumerate(o)]
def bridge(out):
    B = P('Tower'); out.append(B); B.crease = 26
    # the tower's own walls, its front leaned back as it goes up; over the weather side the block behind rises to her director platform
    R = [[(x, y, z) for x, z in mirror([(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(TLO, THI)])] for y, t in ((D1-.03, 0), (13.4, .5), (WB+.02, 1))]; body_(B, R)
    for y, t in ((D1+.04, 0), (11.5, .24), (13.55, .5), (16.9, .9)): B.tube([(x*1.001, y, z+.003) for x, z in mirror([(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(TLO, THI)])], .022 if y > 10 else .05, 5, 'grey', closed=True)
    BLK = [(4.1, 22.9), (5.45, 27.2), (5.2, 30.2), (4.4, 30.9)]; o = mirror(BLK); B.prism(o, WB, BK-.01, 'grey', bottom=False, top=False); B.prism(o, BK-.02, BK, 'deck', bottom=False); B.tube(at_(o, BK-.03), .055, 7, 'grey', closed=True)
    for s in S2_:
        # its screen stands up at the after corner with a lamp on it
        plate_(B, [(s*2.3, 22.95), (s*4.06, 22.95), (s*4.72, 25.0)], BK-.03, 23.1, th=.07); lamp_(B, s*4.1, 23.1, 23.3, s*1.2, .36); plate3(B, [(s*4.72, BK, 25.0), (s*4.72, 23.1, 25.0), (s*5.1, BK, 26.2)], .07); rail_(B, [(s*2.2, 23.0), (s*.7, 23.0)], BK, 1.0, 1.1)
        side_wall = (TLO[1], TLO[2]); up = (TLO[0], TLO[1])
        for y, t, q in ((19.9, .25, up), (20.9, .6, up), (17.0, .35, up), (14.1, .75, up), (14.4, .1, side_wall)): mesh(B, q[0], q[1], t, .55, y-.5, y+.45, s)
        [eye(B, s*wallspot(*q, t)[0], y, wallspot(*q, t)[1], s*wallspot(*q, t)[2], .17) for y, t, q in ((15.6, .5, up), (13.3, .2, up), (13.0, .9, up), (13.0, .25, side_wall), (13.1, .05, side_wall), (16.6, .15, side_wall), (18.5, .3, up))]
            # the front: one wall each side cut back, its scuttles one over another
        for y, t in ((16.2, .3), (15.5, .75), (12.7, .35), (12.4, .8)):
            k = (y-D1)/(WB-D1); a, b = [(lerp(c[0], d[0], k), lerp(c[1], d[1], k)) for c, d in zip(TLO[3:5], THI[3:5])]; x, z, w = wallspot(a, b, t); eye(B, s*x, y, z, s*w, .17)
        k = .8; [eye(B, s*x, 16.3, lerp(37.9, 36.75, (16.3-D1)/(WB-D1)), 0, .16) for x in (.8,)]; bars_(B, TLO[1], TLO[2], .55, 16.9, s); bars_(B, TLO[1], TLO[2], .8, 13.0, s)
        # a gallery hung along her side, its plate screen swept up, two signal lamps and a small one over the rim, the white case on its face
        gi = [(5.42, 27.3), (5.02, 31.2), (4.25, 33.9)]; go = [(6.2, 27.3), (6.15, 31.0), (5.75, 33.9), (4.7, 35.0)]
        q = gi[::-1]; fl = [(x*s, z) for x, z in go+[(3.9, 35.1)]+q]; B.prism(fl if s > 0 else fl[::-1], 15.35, 15.45, 'grey'); W = [(s*x, z) for x, z in [(5.45, 27.3)]+go+[(3.95, 35.1)]]; plate_(B, W, 15.3, 16.5, th=.07)
        B.tube([(s*(x+.0), 15.0, z) for x, z in ((5.3, 30.5),)]*1+[(s*6.1, 15.33, 31.0)], .05, 6, 'grey'); lamp_(B, s*6.0, 16.15, 30.7, s*1.4, .2); lamp_(B, s*6.0, 16.3, 28.4, s*1.3, .36)
        B.box(.4, .75, .8, s*6.3, 16.25, 31.7, .03, 'white'); B.box(.38, .95, .55, s*6.34, 16.45, 31.0, .03, 'white'); B.cube(.02, .5, .55, s*6.51, 16.22, 31.72, 'dark')
        # the door in the tower's side over the low house, its screens, steps, the mesh of the intake beside it
        mesh(B, TLO[1], TLO[2], .55, 1.15, D1+.2, D1+2.6, s); rungs_on(B, TLO[1], TLO[2], .28, D1+.1, 11.7, s); door_on(B, TLO[0], TLO[1], .62, D2+.1, s); deck_(B, part([(5.3, 28.9), (6.6, 28.9), (6.6, 32.0), (4.95, 32.0)], s), 11.75, .1); rail_(B, [(s*6.5, 28.9), (s*6.5, 31.9), (s*5.1, 31.9)], 11.75, 1.0, 1.0); B.box(.3, .22, .12, s*5.42, 12.9, 27.9, .03, 'white')
    # the wheelhouse: ten windows across her, one clear-view pane on each cut corner, three more a side; the blank shutter run abaft them
    o = mirror(WH); B.prism(o, WB, WT, 'grey', top=False); [B.tube([(x*1.001, y, z+.002) for x, z in o], r, 6, 'grey', closed=True) for y, r in ((WB+.02, .05), (19.05, .035), (20.28, .04))]
    for i in range(10): win(B, lerp(-3.05, 3.05, i/9), 19.72, WH[4][1]+.0, 0, .42, .72, i in (4,))
    for s in S2_:
        x, z, w = wallspot(WH[3], WH[4], .5); win(B, s*x, 19.72, z, s*w, .72, .72, True)
        for t in (.1, .3, .5): x, z, w = wallspot(WH[3], WH[2], t); win(B, s*x, 19.72, z, s*w, .78, .72)
        plate_(B, [(s*(5.06), 30.7), (s*5.02, 32.3), (s*4.86, 33.95)], 19.08, 20.3, th=.05); [eye(B, s*5.1, 19.75, z, s*pi/2, .17) for z in (33.0, 31.0)] if 0 else [eye(B, s*x, 19.75, z, s*pi/2, .17) for x, z in ((5.0, 33.5), (5.08, 31.1))]
        for y in (19.1, 20.15): B.tube([(s*5.1, y, 30.7), (s*5.06, y, 32.3), (s*4.9, y, 33.9)], .03, 5, 'grey')
        plate3(B, [(s*5.0, 20.3, 30.55), (s*5.0, WB+.0, 30.55), (s*5.43, WB+.02, 27.6), (s*5.35, 20.0, 29.2)], .08)
    B.prism([(1.4, 37.5), (.1, 37.5), (.1, 39.0), (.9, 39.0)][::-1], 18.72, 18.84, 'grey') if 0 else None
    body_(B, [[(x-1.9, y, z) for x, z in ((-.9, 37.55), (.9, 37.55), (.55, zf), (-.55, zf))] for y, zf in ((18.1, 37.7), (18.75, 38.95), (18.85, 38.95))]); [B.tube([(-1.9+e, 18.85, 38.1), (-1.9+e, 19.95, 38.1), (-1.9+e, 19.95, 38.9), (-1.9+e, 18.85, 38.9)], .03, 5, 'white') for e in (-.5, .5)]; B.tube([(-2.4, 19.95, 38.9), (-1.4, 19.95, 38.9)], .03, 5, 'white')
    o = [(2.32, 17.6), (2.32, 22.3)]; house_(B, o, D1, 19.3, 'grey')
    for s in S2_: B.tube([(s*1.2, 15.6, 15.2), (s*2.0, 15.6, 13.9), (s*2.35, 15.45, 13.2), (s*2.5, 15.0, 12.85), (s*2.5, 14.0, 12.8), (s*2.5, D1, 12.8)], .4, 18, 'grey')
    windbreak(B); tops(out)
def windbreak(B):
    "the flared screen round her open bridge: a dark throat, a shelf of little scoops, the plate curled up over it, a ribbed gutter inside its rim"
    base = WH; prof = [(WT-.05, 0.0, 'grey'), (20.72, .42, 'dark'), (20.95, .55, 'grey'), (21.05, .56, 'grey'), (21.72, .74, 'grey'), (22.05, .62, 'grey'), (22.38, .62, 'grey'), (22.42, .5, 'grey'), (22.36, .1, 'grey'), (RF-.02, .04, 'grey')]
    rows = [(y, [(q[0], q[1]) for q in grow(base, d)], m) for y, d, m in prof]
    for (y0, a, _), (y1, b, m) in zip(rows, rows[1:]): A_, C_ = [(x, y0, z) for x, z in mirror(a)], [(x, y1, z) for x, z in mirror(b)]; n = len(A_); B.add(A_+C_, [(i+1, i, n+i, n+i+1) if 0 else (i, i+1, n+i+1, n+i) for i in range(n-1)], m)
    o = mirror(grow(base, .05, 0)); B.prism(o, RF-.03, RF, 'deck', bottom=False); ring = lambda d, y, r: B.tube([(x, y, z) for x, z in mirror(grow(base, d))], r, 7, 'grey')
    ring(.62, 22.4, .045); ring(.55, 20.95, .04); ring(.74, 21.72, .03)
    lo, hi, inn = mirror(grow(base, .57)), mirror(grow(base, .75)), mirror(grow(base, .12)); top = mirror(grow(base, .58))
    for i in range(len(lo)-1):
        l = math.dist(lo[i], lo[i+1]); n = max(1, round(l/.56)); m = max(1, round(l/.72))
        for k in range(n):                                                     # the scoops: a three-cornered dark mouth in each
            p0, p1, pm = [tuple(lerp(lo[i][j], lo[i+1][j], t) for j in (0, 1)) for t in ((k+.12)/n, (k+.72)/n, (k+.42)/n)]; h = tuple(lerp(hi[i][j], hi[i+1][j], (k+.72)/n) for j in (0, 1)); dx, dz = (lo[i+1][1]-lo[i][1])/l*.012, -(lo[i+1][0]-lo[i][0])/l*.012
            V = [(p0[0]+dx, 21.08, p0[1]+dz), (p1[0]+dx, 21.08, p1[1]+dz), (h[0]+dx, 21.68, h[1]+dz)]; B.add(V, [(0, 1, 2)], 'dark'); B.add([(p1[0]+dx, 21.08, p1[1]+dz), (h[0]+dx, 21.68, h[1]+dz), (h[0]+dx*9, 21.68, h[1]+dz*9), (p1[0]+dx*9, 21.08, p1[1]+dz*9)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        for k in range(m+1): a, b = [tuple(lerp(u[i][j], u[i+1][j], k/m) for j in (0, 1)) for u in (inn, top)]; plate3(B, [(a[0], 22.38, a[1]), (b[0], 22.43, b[1]), (b[0], 22.5, b[1]), (a[0], 22.14, a[1])] if 0 else [(a[0], 22.37, a[1]), (b[0], 22.42, b[1]), (b[0], 22.47, b[1]), (a[0], 22.5, a[1])], .035)
def tops(out):
    "what stands on her open bridge and abaft it"
    B = P('Directors'); out.append(B); B.crease = 28
    for s in S2_:
        for x, z, k in ((3.3, 34.9, .8), (2.1, 36.5, .72), (4.1, 32.6, .8)): sight(B, s*x, RF, z, s*(.3 if z > 35 else .8), k)
        for x, z in ((3.0, 36.1), (3.95, 34.0), (3.9, 31.4), (1.1, 36.8)): B.lathe([(.13, 0), (.13, .75), (.24, .8)], s*x, RF, z, 'y', 16, 'grey'); B.lathe([(.15, 0), (.17, .1), (0, .12)], s*x, RF+.78, z, 'y', 18, 'grey'); B.ring(.2, .03, s*x, RF+.9, z, 'y', 22, 6, 'yellow')
        for x, z, a in ((2.6, 35.6, .5), (3.6, 33.1, 1.2), (1.5, 35.9, .1)): B.push(T(s*x, RF, z) @ RY(s*a)); B.lathe([(.12, 0), (.1, .5), (0, .5)], 0, 0, 0, 'y', 12, 'dark'); B.box(.42, .08, .42, 0, .52, 0, .03, 'dark'); B.box(.42, .45, .07, 0, .78, -.2, .03, 'dark'); B.pop()
        for x, z in ((2.9, 31.6), (4.35, 30.6), (4.3, 33.9), (2.2, 34.3)): B.lathe([(.2, 0), (.2, .05), (.08, .1), (.07, .8), (.2, .85), (.2, .95), (.12, 1.0), (0, 1.0)], s*x, RF, z, 'y', 18, 'dark'); B.box(.34, .2, .26, s*x, RF+1.05, z, .04, 'grey')
        B.box(.55, .5, .5, s*2.3, RF+.25, 31.2, .04, 'grey'); B.box(.1, 1.2, 1.0, s*1.9, RF+.6, 36.0, .02, 'grey') if s > 0 else None
    # the main director: a house on a broad oval trunk, its front laid back, a finder's twin glasses in a wing each side
    with B.at(T(0, .32, 33.75)):
        o = lambda w, a, b, n=40: [(w*math.copysign(abs(math.sin(t))**.75, math.sin(t)), (a if math.cos(t) > 0 else b)*abs(math.cos(t))**.75) for t in [2*pi*i/n for i in range(n)]]
        body_(B, [[(x, y, z) for x, z in o(w, a, b)] for y, w, a, b in ((RF-.4, 1.5, 1.75, 1.75), (22.55, 1.5, 1.75, 1.75), (22.62, 1.66, 1.9, 1.85), (22.7, 1.66, 1.9, 1.85))]); eye(B, 1.5, 21.9, -.1, pi/2, .12)
        S0 = [(22.7, 1.85), (24.35, 1.75), (24.95, .55), (25.0, -1.7), (22.7, -1.7)]; B.loft([[(e, y, z) for y, z in S0] for e in (-1.5, 1.5)], 'grey', caps=True); [B.tube([(e, y, z) for y, z in S0], .035, 6, 'grey', closed=True) for e in (-1.5, 1.5)]; [B.tube([(-1.5, y, z), (1.5, y, z)], .035, 6, 'grey') for y, z in S0]
        t = -math.atan2(1.2, .6)
        for e, v, w_, h_ in ((-.95, .5, .5, .9), (0, .5, .55, .8), (.95, .5, .5, .9)): B.push(T(e, lerp(24.35, 24.95, v), lerp(1.75, .55, v)) @ RX(t)); B.box(w_, h_, .05, 0, 0, .0, .015, 'white' if e else 'grey'); B.cube(w_-.14, h_-.16, .02, 0, 0, .03, 'grey' if e else 'dark'); B.pop()
        B.cube(.3, .7, .03, -.95, 23.9, 1.79, 'white'); B.cube(.42, .32, .04, .35, 23.5, 1.81, 'dark'); [eye(B, 1.52, 24.6, z, pi/2, .11) for z in (-.2, -.6, -1.0)]
        for s in S2_:
            B.rungs(s*1.5, 22.8, 24.9, .55, 'x+' if s > 0 else 'x-', .4, .3, .12); body_(B, [[(s*x, y, z) for y, z in ((23.0, -.1), (23.2, .3), (23.75, -.1), (23.75, -1.0), (23.0, -1.0))] for x in (1.45, 2.05, 2.08)])
            B.lathe([(.2, -.4), (.23, -.2), (.23, .2), (.28, .23), (.28, .46), (.22, .47), (.22, .38), (0, .38)], s*1.8, 23.4, .25, 'z', 22, 'grey'); B.lathe([(.2, .4), (0, .41)], s*1.8, 23.4, .25, 'z', 20, 'glass'); B.cyl(.22, .5, s*2.25, 23.4, -.55, 'x', 20, .03, 'grey'); B.lathe([(.27, 0), (.27, .2), (0, .22)], s*2.45, 23.4, -.55, 'x' if s > 0 else '-x', 20, 'canvas')
        # its ranging set: two long ribbed boxes, one stepped over the other, held up between two cheeks; the pierced panel laid back under them
        for s in S2_: body_(B, [[(s*x, y, z) for y, z in ((24.9, -.6), (24.9, .3), (25.9, .35), (27.1, .25), (27.1, -.15), (25.9, -.35))] for x in (1.3, 1.44)]); B.cyl(.22, .16, s*1.5, 25.55, -.05, 'x', 20, .02, 'grey')
        for x, y, z in ((-.68, 26.85, .42), (.68, 26.6, .3)): B.box(1.42, .78, .68, x, y, z, .05, 'grey'); [B.cube(.03, .7, .02, x+e, y, z+.345, 'dark') for e in (-.4, .05, .5)]; B.cube(1.34, .03, .02, x, y-.05, z+.345, 'dark'); [B.rod((x+e, y-.3, z+.2), (x+e*.8, y-.75, z-.1), .03, 5, 'grey') for e in (-.4, 0, .4)]
        B.push(T(0, 25.45, .35) @ RX(-.75)); B.box(1.75, .95, .2, 0, 0, 0, .04, 'grey'); [B.cube(.15, .15, .02, -.66+.33*i, -.28+.28*j, .105, 'black') for i in range(5) for j in range(3) if (i+j) % 3 != 2]; B.pop(); B.box(1.7, .7, .9, 0, 25.25, -.45, .06, 'grey'); B.box(.5, .42, .6, 1.5, 25.6, -.9, .05, 'grey'); rail_(B, [(-1.4, .0), (-1.4, -1.6), (1.4, -1.6), (1.4, .0)], 25.0, .7, 1.0)
    # the tall trunk abaft it, the round stage on its head, the second director with a great lens in each side
    z = 29.15; B.lathe([(1.42, RF-.02), (1.42, BK+.1), (1.3, BK+.15), (1.18, 26.4), (1.4, 26.58), (2.2, 26.66)], 0, 0, z, 'y', 56, 'grey'); B.lathe([(2.22, 26.64), (2.26, 26.68), (2.26, 26.8), (2.2, 26.82)], 0, 0, z, 'y', 56, 'grey'); B.lathe([(2.2, 26.82), (0, 26.82)], 0, 0, z, 'y', 56, 'deck'); [B.ring(1.28, .02, 0, y, z, 'y', 50, 4, 'grey') for y in (22.4, 24.6)]; rail_(B, [(2.1*math.sin(t), z+2.1*math.cos(t)) for t in [2*pi*i/28 for i in range(28)]], 26.82, .95, 1.2, closed=True)
    B.push(T(0, 0, z) @ RY(pi*.86)); B.rungs(0, BK+.1, 26.7, 1.25, 'z+', .4, .3, .14); [B.ring(.38, .018, 0, y, 1.62, 'y', 18, 4, 'rail') for y in (23.6, 24.6, 25.6)]; B.pop()
    with B.at(T(0, 26.82, z)):
        B.lathe([(.95, 0), (.95, .1), (.8, .16), (.78, .42), (0, .42)], 0, 0, 0, 'y', 44, 'grey'); B.box(1.55, 1.65, 1.75, 0, 1.28, -.55, .08, 'grey'); B.box(1.7, .07, 1.95, 0, 2.14, -.52, .03, 'grey'); B.lathe([(.6, 2.16), (.6, 2.24), (.5, 2.28), (0, 2.28)], 0, 0, -.8, 'y', 32, 'grey'); B.box(1.25, .95, .5, 0, 1.0, .6, .08, 'grey'); B.box(1.3, .06, .7, 0, 2.2, .55, .02, 'grey')
        for e in (-.5, 0, .5): B.beam((e, 1.45, .5), (e, 2.18, .5), .05, .06, 'grey')
        for s in S2_:
            B.cube(.02, .55, .85, s*.785, 1.72, -.45, 'dark'); [B.beam((s*.79, 1.42, z), (s*.79, 2.02, z), .03, .05, 'grey') for z in (-.9, -.45, -.02)]; B.cube(.4, .55, .02, s*.35, 1.8, .335, 'dark')
            B.lathe([(0, -.55), (.2, -.5), (.4, -.25), (.56, .05), (.6, .1), (.6, .18), (.55, .2)], s*1.08, 1.25, .95, 'z', 36, 'grey'); B.lathe([(.56, .17), (.42, .27), (.22, .32), (0, .34)], s*1.08, 1.25, .95, 'z', 36, 'white'); B.beam((s*.6, 1.2, .6), (s*1.1, 1.25, .75), .2, .2, 'grey')
        B.tube([(-1.1, .95, 1.1), (-1.05, .55, 1.1), (-.9, .45, 1.1), (.9, .45, 1.1), (1.05, .55, 1.1), (1.1, .95, 1.1)], .045, 7, 'grey'); B.tube([(-.55, .75, .9), (-.5, .62, 1.0), (.5, .62, 1.0), (.55, .75, .9)], .03, 6, 'grey')
        B.lathe([(.3, 0), (.3, .6), (.33, .62), (.33, .7), (.3, .72), (.3, 1.3), (.24, 1.36), (0, 1.36)], .35, 1.75, -1.4, '-z', 26, 'grey'); B.lathe([(.12, 0), (.14, .05), (.14, .8), (0, .85)], .8, .5, -1.1, 'y', 14, 'grey'); B.rungs(.785, .5, 2.1, -1.15, 'x+', .36, .28, .1); B.door(0, .55, -1.43, 'z-', .6, 1.3)
    # the small directors either side on round tubs, a coned foot to each that runs down into her wall
    for s in S2_:
        x, z = s*5.35, 28.45; B.lathe([(1.9, 21.2), (1.9, 20.25), (1.75, 20.05), (1.5, 19.95)], x, 0, z, 'y', 48, 'grey'); body_(B, [[(x+s*a*k-s*(1-k)*.9, y, z+b*k) for a, b in [(1.52*math.cos(t), 1.52*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]]] for y, k in ((20.02, 1), (17.9, .34), (17.85, .2))]); B.lathe([(1.95, 21.2), (0, 21.2)], x, 0, z, 'y', 48, 'deck'); B.ring(1.93, .05, x, 21.18, z, 'y', 48, 7, 'grey')
        rail_(B, [(x+1.84*math.sin(t), z+1.84*math.cos(t)) for t in [s*lerp(-.35, 3.4, i/18) for i in range(19)]], 21.2, .95, 1.15); small_director(B, x, 21.2, z, 0, 1.05, .98)
        # and a pair low down at the corner of the 6-inch's house, each on a stone-smooth cup
        x, z = s*5.5, 34.75; B.lathe([(1.02, 11.0), (1.06, 10.9), (1.0, 10.3), (.85, 9.6), (.68, D1-.02)], x, 0, z, 'y', 44, 'grey'); B.lathe([(1.04, 11.0), (0, 11.0)], x, 0, z, 'y', 44, 'deck'); small_director(B, x, 11.0, z, s*.35, .1, .9)
def sixfore(out):
    "the house under the 6-inch over B"
    C = P('Gun_House'); out.append(C); C.crease = 30; house_(C, CH, D1, DC); q = [(s_x, z) for s_x, z in ((4.6, 36.3), (4.6, 39.25), (2.2, 43.75))]
    for s in S2_:
        rail_(C, [(s*x, z) for x, z in q], DC, 1.0, 1.25); along_(C, CH[1], CH[2], 10.35, (.3,), s); along_(C, CH[2], CH[3], 10.35, (.12, .62), s); bars_(C, CH[1], CH[2], .62, 10.3, s); [tripod_gun(C, s*x, DC, z, s*.7) for x, z in ((4.0, 38.3), (3.7, 39.5))]; C.box(.3, .5, .55, s*4.9, D1+.3, 38.0, .05, 'grey')
        C.box(.7, .55, .04, s*wallspot(CH[2], CH[3], .85)[0], 10.5, wallspot(CH[2], CH[3], .85)[1]+.0, .02, 'grey', RY(s*wallspot(CH[2], CH[3], .85)[2]))


# ---- lattice masts --------------------------------------------------------------------------------------------------------------------------
def lattice(p, rows, legs=.17, br=.055, cross=True):
    "four legs through rows of (height, middle, half-breadth, half-length, stuff above it), a frame at each height, a saltire on every face between"
    c = lambda r: [(a*r[2], r[0], r[1]+b*r[3]) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; h0, h1 = rows[0][0], rows[-1][0]
    for r, q in zip(rows, rows[1:]):
        A, B = c(r), c(q); m = r[4]; k = lerp(legs, legs*.62, (r[0]-h0)/(h1-h0))
        for i in range(4):
            j = (i+1) % 4; p.rod(A[i], B[i], k, 10, m); p.rod(B[i], B[j], br, 6, m); w = math.dist(A[i], A[j]); M0 = tuple((a+b)/2 for a, b in zip(B[i], B[j]))
            if cross and q[0]-r[0] > 1.0: [p.rod(A[v], M0, br*.85, 6, m) for v in (i, j)] if (rows.index(r) % 2) else [p.rod(A[i], B[j], br*.85, 6, m), p.rod(A[j], B[i], br*.85, 6, m)]
def levels(a, b, n, mats):
    "the heights between two measured frames (height, middle, half-breadth, half-length); `mats` [(up to, stuff)]"
    o = []
    for i in range(n+1): t = i/n; y = lerp(a[0], b[0], t); o.append((y, *[lerp(a[j], b[j], t) for j in (1, 2, 3)], next(m for u, m in mats if y < u-.01 or u is mats[-1][0])))
    return o
def birdcage(p, x, y, z, k=1.0, mat='white', up=1):
    "a stacked cone aerial, points up and down"
    p.rod((x, y-.1*up, z), (x, y+1.15*k*up, z), .03, 6, mat); [p.lathe([(0, -.15*k), (.24*k, .02*k), (.24*k, .05*k), (0, .2*k)], x, y+(v*k)*up, z, 'y', 14, mat) for v in (.25, .6, .95)]
def masts(out):
    M = P('Foremast'); out.append(M); M.crease = 30; mats = [(24.6, 'grey'), (34.4, 'dark'), (99, 'grey')]
    rows = levels((BK, 25.25, 1.45, 1.78), (37.1, 25.05, .45, .56), 9, mats); lattice(M, rows)
    for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1)): M.lathe([(.34, 0), (.34, .05), (.24, .08), (.2, .3)], a*1.45, BK, 25.25+b*1.78, 'y', 14, 'grey')
    y = 37.15; deck_(M, mirror([(1.25, 23.6), (1.25, 26.9)]), y, .12); rail_(M, [(1.15, 23.7), (1.15, 26.8), (-1.15, 26.8), (-1.15, 23.7)], y, 1.0, .9, closed=True)
    # the pole with its pegs and cone; the flat bar aerial; cantilever arms fore and aft with cones, one raked up on a stay
    M.tube([(0, 36.2, 24.05), (0, 38.3, 24.15)], .26, 16, 'grey'); M.tube([(0, 38.2, 24.15), (0, 41.3, 24.33)], .11, 10, 'grey'); [M.rod((-.25, v, lerp(24.15, 24.33, (v-38.2)/3.1)), (.25, v, lerp(24.15, 24.33, (v-38.2)/3.1)), .022, 5, 'grey') for v in (38.7, 39.2, 39.7, 40.2, 40.7)]; M.lathe([(.3, 0), (.14, .35), (.14, .5), (.32, .85), (.32, .9), (0, .9)], 0, 40.9, 24.33, 'y', 16, 'grey')
    M.box(1.1, .12, 2.5, 0, 38.45, 26.2, .05, 'grey'); [M.rod((0, y, v), (0, 38.45, v), .07, 8, 'grey') for v in (25.9, 26.6)]; [M.lathe([(.42, -.05), (.42, .05), (.3, .05), (.3, -.05)], .9, y+v, 26.4, 'x', 20, 'grey') for v in (.35, .8)]
    M.beam((0, y-.12, 26.8), (0, y+.0, 29.6), .12, .14, 'grey'); [M.rod((s*.45, y-1.5, 25.6), (0, y-.1, 28.4), .045, 6, 'grey') for s in S2_]; M.box(.35, .3, .5, 0, y-.3, 28.9, .03, 'white'); birdcage(M, 0, y+.1, 28.9, 1.1); birdcage(M, .5, y+.05, 27.3, .7, 'grey')
    M.rod((0, 36.2, 23.9), (0, 39.3, 21.9), .07, 8, 'grey'); M.rod((0, 37.2, 23.8), (0, 38.2, 22.6), .05, 6, 'grey'); birdcage(M, -.7, y, 23.4, .7, 'grey')
    # a yard across her at its foot, its halyards, a shorter one of spars below the grey head
    for v, w, z in ((y-.25, 6.4, 24.6), (32.1, 5.2, 24.2)):
        M.tube([(-w, v+.25, z), (-w*.5, v+.05, z), (0, v, z), (w*.5, v+.05, z), (w, v+.25, z)], .085, 9, 'grey' if v > 34 else 'dark')
        for s in S2_:
            [M.rod((s*.75, v-1.5, z), (s*k, v+.03, z), .045, 6, 'grey' if v > 34 else 'dark') for k in (w*.35, w*.55)]; birdcage(M, s*w*.98, v+.25, z, .8, 'grey'); [M.cyl(.09, .2, s*w*k, v-.22, z, 'y', 10, .02, 'white') for k in (.62, .76)] if v < 34 else None
            [M.rod((s*w*k, v, z), (s*lerp(3.0, 4.9, k), BK+.6, 24.2-.3*i), .014, 4, 'rail') for i, k in enumerate((.45, .6, .75, .9))]
    # the search set on a bracket at the mast's fore side: a strutted stage, its gearbox, a tall hooped mirror
    v = 30.0; deck_(M, mirror([(1.0, 25.8), (1.0, 28.7)]), v, .12); rail_(M, [(.9, 26.5), (.9, 28.6), (-.9, 28.6), (-.9, 26.5)], v, .9, .9); [M.rod((s*.9, v-.1, 28.5), (s*1.05, v-2.6, 26.5), .06, 7, 'dark') for s in S2_]; M.lathe([(.55, 0), (.55, .9), (.42, 1.0), (.3, 1.5), (0, 1.5)], 0, v, 27.5, 'y', 24, 'grey'); M.box(.9, .6, .9, 0, v+.5, 27.5, .06, 'grey'); hoopmirror(M, 0, v+2.55, 27.5, 1.3, 1.15, .32)
    v = 34.55; deck_(M, mirror([(.55, 25.6), (.7, 27.6)]), v, .1); M.rod((0, v, 27.5), (0, v-1.3, 25.8), .06, 7, 'grey'); M.box(1.0, .5, .8, 0, v+.95, 27.0, .08, 'grey'); M.box(.4, .9, .5, 0, v+.45, 27.0, .05, 'grey'); birdcage(M, .0, v-.2, 27.6, .8, 'grey', -1)
    # ---- her mainmast
    N = P('Mainmast'); out.append(N); N.crease = 30; mats = [(18.2, 'grey'), (31.0, 'dark'), (99, 'grey')]
    rows = levels((H2, -12.55, 1.55, 1.95), (31.0, -12.45, .95, .95), 9, mats)+levels((31.0, -12.45, .95, .95), (35.1, -12.4, .62, .85), 2, mats)[1:]; lattice(N, rows)
    for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1)): N.lathe([(.34, 0), (.34, .05), (.24, .08), (.2, .3)], a*1.55, H2, -12.55+b*1.95, 'y', 14, 'grey')
    y = 35.15; deck_(N, mirror([(.95, -13.9), (.95, -10.9)]), y, .1); rail_(N, [(.9, -13.8), (.9, -11.0), (-.9, -11.0), (-.9, -13.8)], y, 1.3, .9, closed=True); N.lathe([(.58, 0), (.58, 1.3), (.5, 1.36), (.2, 1.4), (.17, 2.7), (.1, 2.75), (.09, 5.9), (.05, 6.8), (0, 6.8)], 0, y, -12.0, 'y', 24, 'grey'); N.box(.3, .9, .25, .2, y+2.3, -12.1, .04, 'grey')
    for v in (41.0, 41.9): N.lathe([(.05, -.06), (.28, 0), (.05, .06)], 0, v, -12.0, 'y', 14, 'grey')
    # the folded dipoles on its pole: three rods across her and along, struts between
    for v, w in ((37.9, 2.3), (38.9, 1.9), (39.9, 2.4)): N.rod((-w, v, -12.0), (w, v, -12.0), .04, 6, 'grey'); N.rod((0, v, -12.0-w*.6), (0, v, -12.0+w*.6), .03, 5, 'grey')
    [N.rod((s*k, 37.9, -12.0), (s*k, 39.9, -12.0), .025, 5, 'grey') for s in S2_ for k in (1.3, 1.5)]
    for s in S2_:
        N.beam((s*.8, y-.05, -12.0), (s*3.6, y+.02, -12.0), .1, .12, 'grey'); [N.rod((s*.62, y-1.9, -12.4+e), (s*2.6, y-.1, -12.0), .045, 6, 'grey') for e in (-.7, .7)]; N.tube([(s*2.2, y-.02, -12.0), (s*2.2, y-.5, -12.0), (s*3.55, y-.5, -12.0), (s*3.55, y, -12.0)], .035, 5, 'grey'); birdcage(N, s*3.0, y+.05, -12.0, 1.0, 'grey')
        N.rod((s*.95, 31.0, -12.45), (s*3.0, 32.4, -12.45), .06, 7, 'grey'); N.rod((s*.85, 32.6, -12.45), (s*3.0, 32.4, -12.45), .06, 7, 'grey'); [N.rod((s*3.0, 32.4, -12.45), (s*x, H2+.5, z), .014, 4, 'rail') for x, z in ((3.6, -14.0), (3.7, -11.0))]
    z = -16.9; T4 = [(0, 35.0, -16.2), (1.1, 33.0, z+.5), (0, 31.1, -16.0), (-1.1, 33.0, z+.5)]; N.rod((0, 33.0, -13.2), (0, 33.0, z), .07, 8, 'grey'); [N.rod(p, (0, 33.0, z), .025, 5, 'grey') for p in T4]; N.tube(T4, .035, 6, 'grey', closed=True); [N.rod(p, (0, v, -13.25), .025, 5, 'grey') for p, v in ((T4[0], 34.9), (T4[0], 33.1), (T4[1], 33.0), (T4[2], 31.2), (T4[2], 32.6), (T4[3], 33.0))]; N.rod((0, 31.1, -16.0), (0, 35.0, -16.2), .03, 5, 'grey')
    N.box(.9, .22, .6, 0, 27.0, -14.0, .04, 'grey'); N.box(.34, .7, .34, 0, 26.5, -14.0, .05, 'grey'); N.rod((0, 29.3, -13.4), (0, 29.2, -15.3), .06, 6, 'dark'); birdcage(N, 0, 29.2, -15.3, .9, 'grey')
def hoopmirror(p, x, y, z, w, h, yaw):
    "an orange-peel mirror: tall hooped ribs bowed back, level slats across them, a horn on its arm"
    with p.at(T(x, y, z) @ RY(yaw)):
        f = lambda u, v: (w*u*(1-.3*v*v), h*v, .55*(u*u)+.3*v*v-.3)
        for u in (-1, -.6, -.2, .2, .6, 1): p.tube([f(u, v) for v in [lerp(-1, 1, i/12) for i in range(13)]], .035, 6, 'grey')
        g = [[f(lerp(-1, 1, i/12), lerp(-1, 1, j/12)) for i in range(13)] for j in range(13)]; p.add([(a, b, c+.0) for r in g for a, b, c in r], [q for j in range(12) for i in range(12) for q in [(j*13+i, j*13+i+1, j*13+i+14, j*13+i+13), (j*13+i+13, j*13+i+14, j*13+i+1, j*13+i)]], 'dark')
        for v in [lerp(-1, 1, i/9) for i in range(10)]: p.tube([f(u, v) for u in [lerp(-1, 1, i/12) for i in range(13)]], .02 if abs(v) < 1 else .05, 5, 'grey')
        p.tube([(0, -h*1.0, -.1), (0, -h*.85, .9), (0, -.1, 1.25)], .05, 7, 'grey'); p.box(.34, .26, .3, 0, 0, 1.2, .04, 'grey'); [p.rod((s*.3, -h*1.1, -.1), f(s*.6, .3), .04, 6, 'grey') for s in S2_]; p.box(1.0, .28, .5, 0, -h*1.02, -.2, .05, 'grey')


# ---- her funnels ------------------------------------------------------------------------------------------------------------------------------
HW, HL_ = 2.08, 3.64
def oval(k=0.0, n=72): return [((HW+k)*math.sin(t), (HL_+k)*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]
def funnel(p, zc, y0):
    "an upright oval casing in tall strakes; a knuckle; the cap, raked back ahead and falling away aft; the open mouth black inside, its uptakes' gratings below"
    kn = 24.85; o = oval(); p.prism([(x, zc+z) for x, z in o][::-1] if 0 else [(x, zc+z) for x, z in o], y0, kn, 'grey', bottom=False, top=False)
    def cap(t, d=0.0):
        r = []
        for x, z in oval(d):
            zt = -HL_+(z+HL_)*(1-.285*t); u = (1-z/(HL_+d))/2; top = 27.65-2.2*max(0, u)-.25*math.sin(pi*min(1, max(0, u)))*-1; r.append((x*(1-.02*t), lerp(kn, top, t), zc+zt))
        return r
    A = [cap(i/8) for i in range(9)]; n = len(o); V = [v for r in A for v in r]; I = [cap(1-i/5*.7, -.09-.02*i) for i in range(6)]; W = [v for r in I for v in r]; c = lambda m, k: [q for i in range(m) for j in range(n) for q in [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j)]]
    def skin(V, F, mat, outw):
        a, b, d = [Vector(V[i]) for i in F[0][:3]]; k = (b-a).cross(d-a).dot(Vector((a.x, 0, a.z-zc))) > 0; p.add(V, F if k == outw else [f[::-1] for f in F], mat)
    skin(V, c(8, 0), 'grey', True); skin(W, c(5, 0), 'black', False); p.add(A[-1]+I[0], [q for j in range(n) for q in [(j, (j+1) % n, n+(j+1) % n, n+j), (n+j, n+(j+1) % n, (j+1) % n, j)]], 'grey'); p.tube(A[-1], .06, 8, 'grey', closed=True)
    fl = [(x*.97, zc+z*.965) for x, z in oval(-.18)]; p.prism(fl, kn-.3, kn-.25, 'black', bottom=False); [p.beam((-HW*.9*math.sqrt(1-(e/3.5)**2), kn+.1, zc+e), (HW*.9*math.sqrt(1-(e/3.5)**2), kn+.1, zc+e), .07, .16, 'dark') for e in (-2.4, -1.2, 0, 1.2, 2.3)]
    M0 = lambda t: (lambda c: (c[0], c[1]-.45, c[2]))(cap(1, -.12)[round(t/(2*pi)*72) % 72])
    for k in (.55, 1.0, 1.57, 2.1, 2.6): a, b = M0(k), M0(2*pi-k); p.rod(a, b, .05, 6, 'dark')
    p.rod(M0(0), M0(pi), .06, 6, 'dark')
    for y, r in ((kn, .035), (16.9, .025), (21.0, .025), (y0+.1, .06)): p.tube([(x, y, zc+z) for x, z in oval(.0)], r, 6, 'grey', closed=True)
    for i in range(28):                                                                          # the seams of its strakes
        t = 2*pi*(i+.5)/28; x, z = HW*math.sin(t), HL_*math.cos(t); p.beam((x, y0+.1, zc+z), (x, kn, zc+z), .035, .03, 'grey')
    whip_ = (.3, 26.2); [p.rod((e, 24.0, zc-HL_-.02+d), (e, h, zc-HL_-.02+d), .028, 6, 'grey') for e, d, h in ((1.1, .55, 28.3), (-.7, .12, 28.9))]; [p.tube([(e, 24.6, zc-HL_+.35), (e, 25.9, zc-HL_+.28), (e, 26.15, zc-HL_-.0)], .13, 10, 'dark') for e in (-.45, 0, .45)]; [p.lathe([(.09, 0), (.09, .12), (0, .14)], HW*math.sin(t)*1.0, 24.5, zc+HL_*math.cos(t), 'y', 10, 'grey') for t in (1.2, 1.9, -1.2, -1.9)]
def caged(p, zc, t, y0, y1, hoops, r0=0.0):
    "a ladder up the casing, in hoops"
    x, z = HW*math.sin(t), HL_*math.cos(t); w = math.atan2(x/HW**2, z/HL_**2)
    with p.at(T(x, 0, zc+z) @ RY(w)):
        [p.rod((e, y0, .2), (e, y1, .2), .028, 6, 'grey') for e in (-.22, .22)]; n = round((y1-y0)/.3); [p.rod((-.22, lerp(y0, y1, i/n), .2), (.22, lerp(y0, y1, i/n), .2), .016, 5, 'grey') for i in range(n+1)]; [p.rod((e, v, .2), (e, v, -.03), .025, 5, 'grey') for v in [y0+.3+2.2*i for i in range(int((y1-y0)/2.2)+1)] if v < y1 for e in (-.22, .22)]
        [p.tube([(.42*math.sin(a), v, .5-.42*math.cos(a)) for a in [lerp(.75, 2*pi-.75, i/14) for i in range(15)]], .022, 5, 'grey') for v in hoops]
def funnels(out):
    for zc, nm, y0 in ((ZF, 'Fore_Funnel', D1), (ZA, 'After_Funnel', H2)):
        p = P(nm); out.append(p); p.crease = 34; funnel(p, zc, y0)
        for s in S2_:
            caged(p, zc, s*1.9, DK+.1 if zc > 0 else H2+.1, 22.4, [15.2+1.35*i for i in range(6)]); x, z = HW*math.sin(2.35), HL_*math.cos(2.35); p.tube([(s*(x+.1), y0+5 if zc > 0 else y0+.1, zc+z), (s*(x+.1), 22.4, zc+z)], .09, 9, 'grey')
            p.tube([(s*(HW*math.sin(.55)+.1), y0+6, zc+HL_*math.cos(.55)+.05), (s*(HW*math.sin(.55)+.1), 24.7, zc+HL_*math.cos(.55)+.05)], .05, 7, 'grey')
        if zc > 0:                                                                      # a stage each side of its after end, a yoke of sirens ahead
            for s in S2_: q = [(s*x, z) for x, z in ((1.2, 16.1), (2.5, 15.75), (2.5, 14.75), (.6, 14.45))]; deck_(p, q if s < 0 else q[::-1], 22.5, .1); rail_(p, [(s*2.4, 15.7), (s*2.4, 14.8), (s*.9, 14.55)], 22.5, 1.0, .8)
            siren(p, 0, 24.0, zc+HL_+.05); siren(p, .9, 22.6, zc+HL_*.9)
        else:                                                                           # a railed walk right round it, two fire nozzles on a stalk ahead, the white light's shelf
            wk = lambda d=0.0: [(lambda g: ((HW+g)*math.sin(t), zc+(HL_+g)*math.cos(t)))(max(.03, .42+.55*max(0, math.cos(t))**2-.4*max(0, -math.cos(t))**3-d)) for t in [2*pi*i/72 for i in range(72)]]; o = wk(); i_ = [(x, zc+z) for x, z in oval(-.02)]; n = len(o); y = 22.45
            V = [(x, y, z) for x, z in o+i_]+[(x, y-.14, z) for x, z in o+i_]; F = []
            for j in range(n): k = (j+1) % n; F += [(j, k, n+k, n+j), (2*n+k, 2*n+j, 3*n+j, 3*n+k)]
            a, b, d = [Vector(V[i]) for i in F[0][:3]]; F = F if (b-a).cross(d-a).y > 0 else [f[::-1] for f in F]; p.add(V, F, 'grey'); p.tube([(x, y-.07, z) for x, z in o], .08, 8, 'grey', closed=True); rail_(p, [q for i, q in enumerate(wk(.06)) if i <= 27], y, .95, 1.1); rail_(p, [q for i, q in enumerate(wk(.06)) if i >= 45]+wk(.06)[:1], y, .95, 1.1)
            for j in range(16): t = lerp(-2.1, 2.1, j/15); p.beam((HW*math.sin(t), y-.5, zc+HL_*math.cos(t)), ((HW+.36)*math.sin(t), y-.12, zc+(HL_+.36)*math.cos(t)), .06, .08, 'grey')
            z = zc+HL_+.7; p.rod((.5, y, z), (.5, 24.6, z), .06, 8, 'grey')
            for v in (22.75, 24.3): p.rod((.5, v, z-.5), (.5, v, z+1.0), .05, 7, 'grey'); p.lathe([(.05, 0), (.2, .15), (.2, .19), (.06, .1), (0, .1)], .5, v, z+.95, 'z', 14, 'grey')
            plate3(p, [(1.0, 21.2, zc+HL_-.45), (1.7, 21.2, zc+HL_-.7), (1.6, 20.7, zc+HL_-.7)], .05); siren(p, -.5, 20.4, zc+HL_+.02)
def siren(p, x, y, z): p.box(.3, .16, .4, x, y, z+.1, .03, 'grey'); p.lathe([(.07, 0), (.07, .3), (.1, .34), (.24, .7), (.26, .7), (.2, .5), (0, .45)], x, y+.25, z+.1, 'z', 16, 'grey'); p.rod((x, y, z+.15), (x, y+.25, z+.25), .05, 7, 'grey')


# ---- amidships: cranes, boats, the gun deck and the houses round her after funnel and mainmast --------------------------------------------------------
HF = [(6.95, -14.6), (7.0, -8.0), (6.95, -1.5)]; FH = [(2.9, -25.2), (4.25, -23.4), (4.3, -11.8), (3.3, -1.75)]
def girder(p, a, b, w, h0, h1, n, mat='grey', r=.05):
    "a four-boom lattice jib from a to b"
    a, b = Vector(a), Vector(b); d = (b-a).normalized(); s = Vector((0, 1, 0)).cross(d).normalized(); u = d.cross(s); c = lambda t, i, j: tuple(a+(b-a)*t+s*(w/2*i)+u*(lerp(h0, h1, t)/2*j))
    for i in S2_:
        for j in S2_: p.rod(c(0, i, j), c(1, i, j), r*1.25, 7, mat)
    for k in range(n):
        t0, t1 = k/n, (k+1)/n; e = 1 if k % 2 else -1
        for i in S2_: p.rod(c(t0, i, e), c(t1, i, -e), r*.7, 5, mat); p.rod(c(t1, i, -1), c(t1, i, 1), r*.6, 5, mat)
        for j in S2_: p.rod(c(t0, e, j), c(t1, -e, j), r*.7, 5, mat); p.rod(c(t1, -1, j), c(t1, 1, j), r*.6, 5, mat)
def cranes(out):
    C = P('Cranes'); out.append(C); C.crease = 30
    for s in S2_:
        x, z = s*6.95, 16.2
        C.lathe([(1.45, -.02), (1.45, .1), (1.3, .14), (1.3, .3), (0, .3)], x, DK, z, 'y', 48, 'dark'); C.box(2.3, .22, 2.5, x, DK+.42, z, .05, 'grey')
        for e in S2_: C.beam((x+e*.95, DK+.5, z-1.0), (x+e*.95, DK+3.1, z-.5), .22, .3, 'grey'); C.beam((x+e*.95, DK+.5, z+1.0), (x+e*.95, DK+3.1, z-.1), .18, .24, 'grey'); C.beam((x+e*.95, DK+1.9, z-.75), (x+e*.95, DK+1.9, z+.65), .12, .16, 'grey')
        C.beam((x-.95, DK+3.0, z-.3), (x+.95, DK+3.0, z-.3), .3, .22, 'grey'); [C.lathe([(.5, -.5), (.5, -.44), (.33, -.42), (.33, .42), (.5, .44), (.5, .5), (0, .5)], x+e, DK+1.0, z+f, 'x', 26, 'grey') for e, f in ((.0, .55), (-.1, -.55))]
        C.box(1.5, 1.5, .9, x, DK+2.35, z+.95, .06, 'grey'); C.box(.9, .75, .7, x-.2, DK+3.45, z+1.0, .06, 'grey'); C.box(.5, 1.2, .5, x+s*.7, DK+3.3, z+.2, .05, 'grey'); [C.cube(1.1, .05, .03, x, DK+v, z+1.41, 'dark') for v in (2.1, 2.4, 2.7)]
        # the jib: up from its heel to the elbow's box, then down to the sheave over the boats
        h, e_, tip = (x-s*.1, DK+2.3, z-1.5), (s*5.0, 18.5, 7.3), (s*3.7, 15.2, 2.4)
        girder(C, h, e_, 1.0, .5, 1.1, 9); girder(C, e_, tip, .9, 1.0, .35, 6); C.box(1.15, 1.2, .8, *e_, .05, 'grey', RY(s*.24)) ; [C.lathe([(.5, -.05), (.5, .05), (.42, .05), (.42, -.05)], e_[0]+k, e_[1]+.35, e_[2], 'x', 24, 'grey') for k in (-.25, .25)]; C.beam((x-.6, DK+2.3, z-1.5), (x+.6, DK+2.3, z-1.5), .2, .2, 'grey') ; C.beam((x+.9, DK+2.2, z-.6), (x+.6, DK+2.3, z-1.5), .2, .2, 'grey'); C.beam((x-.9, DK+2.2, z-.6), (x-.6, DK+2.3, z-1.5), .2, .2, 'grey')
        C.lathe([(.28, -.1), (.28, .1), (0, .1)], *tip, 'x', 20, 'dark'); [C.rod((x+k, DK+3.1, z-.3), (e_[0]+k, e_[1]+.85, e_[2]), .018, 4, 'rail') for k in (-.25, .25)]; C.rod(tip, (tip[0], 14.0, tip[2]), .018, 4, 'rail'); C.beam((tip[0], 14.05, tip[2]), (tip[0], 13.75, tip[2]), .16, .1, 'dark')
def cruiser(p, x, y, z, L_=12.2, W_=3.3, yaw=0.0):
    "one of her motor boats: a grey hull with a pale pink foot and a white rubbing strake, teak decks, a long low cabin with a wheel shelter on it, a hooped hood at each door"
    n, m = 30, 9
    def at(t, u):
        k = max(0, t); j = max(0, -t); w = W_/2*(1-.99*k**2.3)*(1-.12*j**2); f = lerp(.5, 1.1, k); return w*max(.012, math.sin(pi/2*min(1, 1.02*u))**f), lerp(.9*k**4.5+.15*j**2, 1.3*(1+.42*k*k+.03*j), u**1.1), t*L_/2-.9*(1-u)*k**3
    sh = lambda t: at(t, 1)
    with p.at(T(x, y, z) @ RY(yaw)):
        T_ = [lerp(-1, 1, i/n) for i in range(n+1)]; R = [[at(t, j/m) for j in range(m+1)] for t in T_]; w = m+1
        for s in S2_:
            V = [(s*a, b, c) for r in R for a, b, c in r]
            for lo, hi, mat in ((0, 4, 'canvas'), (4, m, 'grey')): F = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n) for j in range(lo, hi)]; p.add(V, F if s > 0 else [f[::-1] for f in F], mat)
            p.tube([(s*(sh(t)[0]+.01), sh(t)[1]-.03, sh(t)[2]) for t in T_], .05, 6, 'white'); p.tube([(s*(sh(t)[0]+.01), sh(t)[1]-.14, sh(t)[2]) for t in T_], .03, 5, 'wood')
        r = R[0]; p.add([(a, b, c) for a, b, c in r]+[(-a, b, c) for a, b, c in r], [(j+1, j, w+j, w+j+1) for j in range(m)], 'grey')
        d = [(sh(t)[0]-.03, sh(t)[1]-.06, sh(t)[2]) for t in T_]; V = [q for q in d]+[(-a, b, c) for a, b, c in d]; p.add(V, [(i, i+1, n+2+i, n+1+i)[::-1] for i in range(n)], 'wood')
        top = lambda q: sh(2*q/L_)[1]
        def cab(z0, z1, w0, w1, h, rk=.25, rf=.5): body_(p, [[(s_*a, b, c) for s_, a, b, c in ((1, w0, top(z0)-.1, z0), (1, w0, top(z0)+h*.92, z0+rk*.3), (1, w0*.55, top(z0)+h, z0+rk*.3), (-1, w0*.55, top(z0)+h, z0+rk*.3), (-1, w0, top(z0)+h*.92, z0+rk*.3), (-1, w0, top(z0)-.1, z0))], [(s_*a, b, c) for s_, a, b, c in ((1, w1, top(z1)-.1, z1), (1, w1, top(z0)+h*.92, z1-rf), (1, w1*.55, top(z0)+h, z1-rf), (-1, w1*.55, top(z0)+h, z1-rf), (-1, w1, top(z0)+h*.92, z1-rf), (-1, w1, top(z1)-.1, z1))]], 'white')
        cab(-3.6, -.4, 1.28, 1.3, .62, .2, .05); cab(.7, 3.9, 1.28, .85, .6, .05, .7); cab(-.55, .9, 1.3, 1.3, 1.25, .5, .45)
        for s in S2_:
            [p.cube(.03, .2, .42, s*1.3, top(-2)+.38, v, 'black') for v in (-3.1, -2.5, -1.9, -1.3)]; [p.cube(.03, .16, .4, s*lerp(1.29, .97, (v-.7)/3.2), top(v)+.27, v, 'black') for v in (1.5, 2.2, 2.9)]; p.cube(.03, .4, .5, s*1.315, top(0)+.95, .2, 'black'); p.tube([(s*.9, top(-3.9), -3.95), (s*.9, top(-3.9)+.5, -3.95), (s*.9, top(-3.9)+.5, -5.5), (s*.9, top(-5.5), -5.5)], .025, 5, 'yellow'); p.tube([(s*.75, top(4.2), 4.1), (s*.7, top(4.2)+.35, 4.15), (s*.2, top(5.4)+.3, 5.4)], .025, 5, 'yellow')
        [p.lathe([(.95*k, 0), (.95*k, .05), (.9*k, .06), (.9*k, 0)], 0, top(0)+h_, v, 'z', 24, 'white', a0=0, a1=pi) for v, k, h_ in ((-.5, 1, .4),)] if 0 else None; [p.tube([(1.16*k*math.cos(a), top(0)+.3+.95*k*math.sin(a), v+e*abs(math.cos(a))) for a in [pi*i/12 for i in range(13)]], .06, 7, 'wood') for v, e, k in ((1.15, .5, .95), (-.72, -.35, 1))]; p.cube(1.9, .7, .05, 0, top(0)+.9, -.66, 'wood'); p.ring(.28, .06, .75, top(3)+.63, 3.0, 'y', 18, 7, 'red'); p.box(.9, .05, .9, 0, top(0)+1.27, .1, .02, 'wood'); p.rod((0, top(0)+1.2, -.3), (0, top(0)+2.3, -.45), .025, 5, 'yellow')
        p.rod((0, .25, -L_/2-.25), (0, .3, -L_/2+1.6), .05, 7, 'dark'); [p.add([(0, .0, -L_/2-.2+.0), (0, .55, -L_/2-.05), (0, .55, -L_/2+.35), (0, .0, -L_/2+.3)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'white')]
def boats(out):
    B = P('Boats'); out.append(B); B.crease = 32
    for s in S2_:
        cruiser(B, s*3.6, D1+.72, 5.35)
        for z in (1.6, 5.2, 8.6): body_(B, [[(s*3.6+a, y, z+e) for a, y in ((-1.3, D1), (1.3, D1), (1.15, D1+1.1), (.5, D1+.86), (-.5, D1+.86), (-1.15, D1+1.1))] for e in (-.11, .11)])
        z = -8.7; B.whaleboat(s*5.75, H1+.5, z, L=8.7, B=2.3, H=1.05); [body_(B, [[(s*5.75+a, y, z+v+e) for a, y in ((-.55, H1), (.55, H1), (.75, H1+.8), (.3, H1+.58), (-.3, H1+.58), (-.75, H1+.8))] for e in (-.08, .08)]) for v in (-2.7, 0, 2.7)]
def midships(out):
    A = P('Midships'); out.append(A); A.crease = 30
    o = house_(A, HF, None, H1); house_(A, FH, H1, H2); GP = [(6.9, -13.5), (11.45, -13.5), (11.72, -13.2), (11.72, -3.3), (11.45, -3.0), (6.9, -3.0)]
    for s in S2_:
        house_(A, part(GP, s), None, 8.2, whole=False)
        rafts_flat(A, (6.97, -14.6), (6.97, -1.5), (.14, .36, .655), 9.75, s); [mesh(A, (6.97, z-.01), (6.97, z+.01), .5, .6, 10.0, 10.8, s) for z in (-7.5, -8.5, -11.3)]; [eye(A, s*6.98, 9.0, z, s*pi/2) for z in (-8.0, -4.2)]
        rail_(A, [(s*6.8, -1.65), (s*6.8, -14.4)], H1, 1.0, 1.4) if 0 else rail_(A, [(s*6.8, -1.65), (s*6.8, -2.6)], H1, 1.0, 1.2); rail_(A, [(s*3.4, -1.95), (s*4.15, -11.6)], H2, 1.0, 1.35); rail_(A, [(s*6.8, -13.0), (s*6.8, -14.45), (s*4.6, -14.45)], H1, 1.0, 1.2)
        w = (FH[2], FH[3]); [mesh(A, *w, t, 1.05, 11.75, 13.1, s) for t in (.72, .56, .4)]; rungs_on(A, *w, .22, H1+.1, H2, s); [eye(A, s*wallspot(*w, t)[0], 12.6, wallspot(*w, t)[1], s*wallspot(*w, t)[2]) for t in (.92, .1)]; door_on(A, *w, .84, H1+.1, s)
        # four tiers of raft drums hung on her side under the gun deck
        for i in range(8):
            z = -3.86-1.285*i; [A.beam((s*11.2, 7.95, z+e), (s*11.9, 7.85, z+e), .06, .08, 'grey') for e in (-.45, .45)]; [A.rod((s*11.84, 7.9, z+e), (s*12.44, 4.35, z+e), .045, 6, 'grey') for e in (-.45, .45)]; [A.rod((s*11.35, 4.5, z+e), (s*12.42, 4.5, z+e), .04, 6, 'grey') for e in (-.45, .45)]
            for y, x_o in ((7.45, 12.2), (6.5, 12.4), (5.55, 12.6), (4.6, 12.79)): canister(A, s*x_o, y, z, 1.18, .33)
        for z in (-4.6, -8.15, -11.75): goose(A, s*7.35, z, .5) if 0 else None
        # a drum abreast the mast's foot with a boxed stage round it, a dish director on the stage
        x, z = s*6.9, -15.1; A.lathe([(.55, HL-.02), (.55, 11.9)], s*5.75, 0, z, 'y', 36, 'grey')
        q = [(-1.55, -1.5), (1.55, -1.5), (1.55, 1.35), (.9, 1.7), (-1.55, 1.7)]; body_(A, [[(x+s*a*k, y, z+b*k) for a, b in q] for y, k in ((11.75, .97), (13.55, 1), (13.6, .97))]); A.tube([(x+s*a, 13.56, z+b) for a, b in q], .06, 7, 'grey', closed=True); plate3(A, [(x-s*1.5, 11.9, z+1.5), (x-s*3.4, 11.9, z+1.5), (x-s*3.4, H2, z+1.5), (x-s*1.5, 13.5, z+1.5)], .08); A.prism([(x-s*3.0, z-1.0), (x-s*3.0, z+1.5), (x-s*1.45, z+1.5), (x-s*1.45, z-1.0)][::s], H2-.14, H2-.02, 'deck')
        small_director(A, x, 13.6, z, 0, 1.15, .95); rail_(A, [(x+s*1.45, z+1.2), (x+s*1.45, z-1.4), (x-s*1.45, z-1.4)], 13.58, 1.0, 1.1); [A.beam((s*5.75, 11.85, z+e), (s*7.9, 11.85, z+e), .12, .16, 'grey') for e in (-.8, .8)]


# ---- abaft the mainmast ------------------------------------------------------------------------------------------------------------------------------
LOWA = [(3.3, -39.2), (5.45, -29.9), (6.3, -24.0), (6.3, -14.5)]; XH = [(2.3, -37.3), (3.75, -33.2), (4.6, -26.0)]+round_(4.2, -17.2, .9, pi/2, 0.1, 6); MH = [(2.6, -24.7), (2.6, -17.6)]; AB = [(.9, -30.9), (2.55, -29.2), (2.95, -25.9), (2.5, -24.9)]
def after(out):
    A = P('After_Superstructure'); out.append(A); A.crease = 30
    house_(A, LOWA, None, HL); house_(A, XH, HL, HX); house_(A, MH, H2, H3)
    o = mirror(AB); house_(A, AB, HX, 13.9); plate_(A, o, 13.85, 14.75, closed=False, th=.06)
    for s in S2_:
        along_(A, LOWA[0], LOWA[1], 7.75, (.2, .45, .8), s); w = (XH[1], XH[2]); along_(A, *w, 9.8, (.25, .55, .8), s); along_(A, XH[0], XH[1], 9.85, (.3, .75), s); along_(A, (4.25, -23.4), (4.28, -15.0), 12.4, (.2, .55, .9), s); along_(A, MH[0], MH[1], 15.0, (.15, .78), s); along_(A, AB[1], AB[2], 12.6, (.3, .75), s); along_(A, AB[0], AB[1], 12.6, (.5,), s); along_(A, XH[2], XH[3], 9.9, (.35, .8), s); mesh(A, *MH, .55, .6, 14.3, 15.2, s)
        rungs_on(A, *MH, .36, H2+.1, H3, s); rail_(A, [(s*2.5, -17.7), (s*2.5, -21.2)], H3, 1.0, 1.1); rail_(A, [(s*2.5, -25.1), (s*4.1, -23.5), (s*4.15, -17.0)], H2, 1.0, 1.3)
        rail_(A, [(s*3.15, -39.0), (s*5.3, -29.95)], HL, 1.0, 1.4); rail_(A, [(s*6.2, -23.2), (s*6.2, -16.6)], HL, 1.0, 1.4); rail_(A, [(s*2.15, -37.1), (s*3.6, -33.1), (s*4.45, -26.2)], HX, 1.0, 1.4)
        steps(A, (s*3.55, HX, -29.0), (s*3.55, H2, -25.4), .65); steps(A, (s*5.8, on(6, -31.3), -31.5), (s*5.8, HL, -30.2), .6); [tripod_gun(A, s*x, HX, z, s*2.4) for x, z in ((3.1, -33.9), (2.7, -34.9))]
        for k in range(3): A.lathe([(.3, 0), (.3, .12), (.27, .14), (.27, 1.0), (.3, 1.02), (.3, 1.12), (.2, 1.16), (0, 1.16)], s*5.75, HL, -16.9-.75*k, 'y', 20, 'white' if 0 else 'grey')
        # four long drums racked on the low house's side; a reel, a locker, a capped vent before it; wire reels on the 6-inch's deck
        x, z, q = wallspot(LOWA[0], LOWA[1], .32)
        with A.at(T(s*x, 7.55, z) @ RY(s*q)): [A.cyl(.1, 2.2, 0, v, .16, 'x', 12, .02, 'dark') for v in (-.42, -.18, .06, .3)]; [A.beam((e, -.55, .05), (e, .42, .05), .07, .1, 'grey') for e in (-1.0, 0, 1.0)]
        reel(A, s*2.35, HL, -38.0, .42, 1.0, 'x'); chest(A, s*4.0, HX, -31.5, s*.2, .9, .8, .9); [canister(A, s*2.0, H3+.45+.0, z, 1.3, .32) for z in (-18.6, -20.0)]; [A.beam((s*1.7, H3+.08, z+e), (s*2.3, H3+.08, z+e), .08, .14, 'grey') for z in (-18.6, -20.0) for e in (-.35, .35)]; ringbuoy(A, s*6.3, 7.8, -15.6, 'x')
        chest(A, s*1.5, H2, -16.6, 0, 1.2, 1.3, .8); lamp_(A, s*3.6, H2, -16.0, s*1.2, .3)
    # the after director on its bridge, a round stand, slab cheeks, a dome over and a dish at each hand
    with A.at(T(0, 13.9, -27.6) @ RY(pi)):
        A.lathe([(1.15, 0), (1.15, .12), (.85, .2), (.7, .95), (.98, 1.0), (.98, 1.15), (0, 1.15)], 0, 0, 0, 'y', 40, 'grey'); A.box(1.5, 1.55, 1.5, 0, 1.95, 0, .12, 'grey'); A.lathe([(.78*math.cos(t), .1+.72*math.sin(t)) for t in [pi/2*i/8 for i in range(9)]], 0, 2.72, 0, 'y', 34, 'dark'); A.lathe([(.8, -.05), (.84, .0), (.84, .12), (.78, .14)], 0, 2.72, 0, 'y', 34, 'grey')
        for s in S2_: dish(A, s*1.12, 2.1, .35, .62, s*.0, .05); A.box(.5, .5, .6, s*.95, 2.1, -.05, .06, 'grey'); A.box(.35, .9, .5, s*.8, 1.5, -.7, .05, 'grey')
        A.cube(.5, .4, .03, 0, 2.2, .77, 'dark')
    sight(A, 1.4, 13.9, -29.4, 2.6, .8); sight(A, -1.4, 13.9, -29.4, -2.6, .8)
    # the plated tower: broad at the foot, black from half way up; light arms with cones at the ends near its head; the hoop mirror abaft
    f = lambda y: (lerp(1.95, .82, (y-H2)/(27.0-H2)), lerp(-21.3, -22.75, (y-H2)/(27.0-H2)), lerp(-25.0, -24.2, (y-H2)/(27.0-H2)))
    R = lambda y: (lambda w, a, b: [(w*.72, y, b), (w, y, b+.35), (w, y, a-.45), (w*.62, y, a), (-w*.62, y, a), (-w, y, a-.45), (-w, y, b+.35), (-w*.72, y, b)])(*f(y))
    T_ = P('After_Tower'); out.append(T_); T_.crease = 26; body_(T_, [R(y) for y in (H3-.02, 17.9, 20.2)]); body_(T_, [R(y) for y in (20.2, 23.5, 27.0)], 'dark'); body_(T_, [R(y) for y in (H2, H3)]); [T_.tube(R(y), .03, 5, 'grey' if y < 20.1 else 'dark', closed=True) for y in (17.9, 20.2, 27.0)]
    w, a, b = f(16.4); [eye(T_, s*w, 16.6, -23.0, s*pi/2, .15) for s in S2_]
    for s in S2_:
        y, z = 25.35, -23.5; x0 = f(y)[0]; E = s*7.0
        for v, zz in ((0, -.28), (0, .28), (-.75, 0)): T_.rod((s*x0*.8, y+v, z+zz), (E*.82, y+v*.9, z+zz*.5), .05, 7, 'white')
        for i in range(7): k = lerp(.9, 5.6, i/6); T_.rod((s*k, y, z-.25), (s*k, y, z+.25), .03, 5, 'white'); T_.rod((s*k, y, z), (s*k, y-.72, z), .03, 5, 'white')
        T_.rod((E*.8, y, z), (E, y, z), .06, 8, 'white'); [T_.rod((s*.55, 26.9, z+e), (E*.8, y+.05, z+e*.4), .045, 7, 'white') for e in (-.3, .3)]; birdcage(T_, E, y+.05, z, .9); birdcage(T_, E, y-.05, z, .9, 'white', -1); [T_.rod((s*k, y-.3, z), (s*lerp(2.0, 4.0, (k-2)/4), H2+.4, -24+.2*k), .012, 4, 'rail') for k in (2.4, 3.6, 4.8, 5.8)]
    y = 20.35; deck_(T_, mirror([(.95, -27.3), (1.0, -24.4)]), y, .12); rail_(T_, [(s_*.0+x, z) for s_, x, z in ((1, .9, -24.9), (1, .85, -27.2), (1, -.85, -27.2), (1, -.9, -24.9))], y, .9, .8); body_(T_, [[(x, yy, z) for x, z in ((-w_, -24.0), (w_, -24.0), (w_, zz), (-w_, zz))] for yy, w_, zz in ((y-.1, .9, -27.1), (y-.35, .85, -27.0), (y-2.4, .62, -24.9))]); T_.lathe([(.4, 0), (.4, .8), (.28, .9), (0, .9)], 0, y, -26.3, 'y', 22, 'grey'); hoopmirror(T_, 0, y+2.3, -26.2, 1.25, 1.25, 2.55)
    # the boxed aerial: two long troughs side by side on one pivot, ribbed along, a flat tray on top
    X = P('Long_Range_Aerial'); out.append(X); X.crease = 28; X.lathe([(.62, 26.98), (.5, 27.25), (.34, 27.4), (.34, 27.75), (0, 27.75)], 0, 0, -23.5, 'y', 24, 'grey')
    with X.at(T(0, 28.72, -23.5)):
        for q in S2_:
            sec = [(-.98, q*.06), (-.98, q*.62), (-.78, q*.86), (.78, q*.86), (.98, q*.62), (.98, q*.06)]; body_(X, [[(x, y, z) for y, z in sec] for x in (-4.35, -4.3, 4.3, 4.35)])
            for i in range(10): x = lerp(-4.35, 4.35, i/9); X.tube([(x, y, z+q*.02) for y, z in sec], .05, 6, 'grey')
            for i in range(54): x = lerp(-4.2, 4.2, i/53); X.beam((x, -.74, q*.87), (x, .74, q*.87), .07, .05, 'grey')
            X.tube([(-4.35, 0, q*.91), (4.35, 0, q*.91)], .035, 5, 'grey'); [X.add([(x, -.72, q*.868), (x+.5, -.72, q*.868), (x+.5, .72, q*.868), (x, .72, q*.868)], [(0, 1, 2, 3) if q > 0 else (3, 2, 1, 0)], 'dark') for x in [-4.3+.967*i for i in range(9)]]
        X.box(3.2, .14, .9, 0, 1.05, 0, .04, 'white'); X.box(1.2, .12, .8, 0, 1.17, 0, .03, 'grey'); [X.rod((x, -.9, 0), (x*.25, -1.15, 0), .07, 7, 'grey') for x in (-1.6, 1.6)]
