"""Steel Currents: Naval Battles. HMS Warspite's upperworks and the battery in her side, traced off the owner's four pictures of her (2 Jan 2027): one lens and a camera each were solved
for them together off where her guns, masts, funnel and ends stand, and the places and heights below were read through them. Her side stepped out at each 6-inch, the gun in a full-height
drum in the nook of the step; the tall flat-faced tower with a hard line down either side of its front; the admiral's bridge hung out round its head, the compass platform on a narrow
house over that; the heavy director, the pole mast and its star; one broad funnel. Plain plate all through. Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole, yard_on
from scharnhorst_up import at_, body, deck_, rail_, sweep, oval_, stack, hoop, ladder, steps, solid, boom
from kurfurst_up import eye, along, arc, box_, louvre
from hood_up import plate_, both, S_, light, float_, post, launch_, lamp_, oval3
import kitship
def _port(s, x, y, z, side_, r=.16):
    "her scuttles as the pictures have them: a plain brass rim round dark glass"
    with s.at(T(x, y, z) @ RY(kitship.SIDES[side_] if isinstance(side_, str) else side_)): s.lathe([(r+.07, -.03), (r+.07, .03), (r+.045, .05), (r, .05), (r, .012)], seg=24, mat='brass'); s.lathe([(r, .013), (0, .013)], seg=20, mat='black')
for c in [v for v in vars(kitship).values() if isinstance(v, type) and 'port' in vars(v)]: c.port = _port
MD = FE = FH = ME = None                                                                  # her decks and edges, lent by warspite.py

S, BD1, PF, BK = 10.0, 10.0, 12.5, 13.7                                                     # shelter deck; the deck round her hangar; her fore pom-poms' platforms; her boat deck
HP, AB, CP = 17.8, 20.35, 23.75                                                             # the lamp platform round her tower, the admiral's bridge, the compass platform
AD, FTOP, FM, ST = 14.0, 23.85, 14.3, 32.0                                                  # her after house; her funnel's lip; her foremast and its star
MM, MT = -29.9, 32.6


def panes_(p, a, b, y, n, w, h, c=(0, 24), mat='black'):
    "windows side by side along a straight of wall, both sides of her"
    dx, dz = b[0]-a[0], b[1]-a[1]; k = (-dz, dx); m = ((a[0]+b[0])/2-c[0], (a[1]+b[1])/2-c[1]); k = k if k[0]*m[0]+k[1]*m[1] > 0 else (dz, -dx); yw = math.atan2(*k)
    for i in range(n):
        t = (i+.5)/n
        for s in (S_ if abs(a[0]+b[0]) > 1e-3 else (1,)): p.push(T(s*lerp(a[0], b[0], t), y, lerp(a[1], b[1], t)) @ RY(s*yw)); light(p, w, h, mat); p.pop()
def line(p, q, y, r=.022): [p.tube([(s*x, y, z) for x, z in q], r, 4, 'grey') for s in S_]


# ---- her battery: the side steps out at each gun, which stands in the nook ------------------------------------------------------------------------------
GUNS = [(9.75, 28.5, 0), (11.75, 20.9, .03), (12.2, 13.0, .24), (12.5, 5.2, .38)]                      # a drum's middle, the bearing it lies on, from forward
WALL = [(8.93, 32.0), (8.82, 30.4), (8.95, 29.4), (9.2, 28.9), (9.1, 28.1), (9.55, 27.7), (10.3, 27.62), (10.62, 27.35), (10.76, 26.9), (10.85, 25.6), (10.98, 24.0), (11.2, 22.8), (11.25, 21.5), (11.1, 20.9), (11.12, 20.3), (11.5, 19.98), (12.25, 19.98), (12.55, 19.7), (12.66, 19.2), (12.66, 17.4), (12.6, 16.0), (12.3, 14.9), (11.85, 13.9),
        (11.6, 13.0), (11.58, 12.4), (11.95, 12.08), (12.8, 12.1), (13.16, 11.8), (13.3, 11.2), (13.28, 10.0), (12.95, 8.7), (12.4, 7.2), (11.95, 5.9), (11.85, 5.0), (11.9, 4.55), (12.3, 4.28), (13.2, 4.3), (13.55, 4.0), (13.7, 3.4), (13.68, 2.2)]
def battery(out):
    B = P('Battery'); out.append(B); B.crease = 34; zz = sorted({z for z in [2.2+i*(32-2.2)/60 for i in range(61)]})
    for s in S_:
        q = [(s*x, z) for x, z in WALL]; V = [(x, MD(x, z)-.06, z) for x, z in q]+[(x, FH(z)-.06, z) for x, z in q]; n = len(q); B.add(V, [((i, i+1, n+i+1, n+i) if s < 0 else (i, n+i, n+i+1, i+1)) for i in range(n-1)], 'grey')
        # the deck's edge carried over them, its underside, a thin lip
        V = [(s*(FE(z)-e), FH(z)-h, z) for z in zz for e, h in ((0, 0), (0, .13), (2.6, .13))]; F = [f for i in range(len(zz)-1) for k in (0, 1) for f in ((3*i+k, 3*i+k+1, 3*i+k+4, 3*i+k+3),)]; B.add(V, [f if s > 0 else f[::-1] for f in F], 'grey'); B.add(V, [f[::-1] if s > 0 else f for f in F if f[0] % 3 == 1], 'grey')
        for x, z, _ in GUNS: B.lathe([(1.08, -.04), (1.08, .05), (0, .05)], s*x, MD(x, z), z, 'y', 40, 'grey')
        # the splinter plate before the foremost, a shelf let out from her side under each of the rest
        a = [(8.6, 32.5), (9.9, 30.6), (11.9, 28.5)]; B.wall([(s*x, z) for x, z in a], lambda x, z: MD(x, z)-.05, lambda x, z: MD(x, z)+.08+.55*max(0, (z-28.5)/4), .05); B.tube([(s*x, MD(x, z)+.08+.55*max(0, (z-28.5)/4), z) for x, z in a], .04, 6, 'grey')
        for z in (20.9, 12.6, 4.6):
            o = [(ME(z+1.9)-.4, z+1.9), (ME(z+1.9)+.02, z+1.9), (ME(z)+.62, z+.95), (ME(z)+.62, z-1.1), (ME(z-2.2)+.02, z-2.2), (ME(z-2.2)-.4, z-2.2)]; y = MD(13, z)-.08; B.prism(side(o, s), y-.1, y, 'grey'); B.tube(at_([(s*x, c) for x, c in o[1:-1]], y-.05), .05, 6, 'grey')
        # a square trunk down her side by the third gun
        z = 10.5; fe, me = FE(z), ME(z); q = [((fe+.3, FH(z)+.95), (fe-.05, FH(z)+.95)), ((fe+.3, 5.15), (fe-.05, 4.7)), ((me+.32, 4.7), (me-.1, 4.3)), ((me+.32, 2.8), (me-.1, 2.5)), ((15.4, 1.0), (15.1, .7))]
        for (a, b), (c, d) in zip(q, q[1:]): solid(B, [(s*x, y, z+e) for e in (-.3, .3) for x, y in (a, b, d, c)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])


def casemate(b, g):
    "the 6-inch of her battery: a plain drum the whole height of the port, banded, the gun out through the face of it"
    ty, tz, L = 1.25, .05, 4.85; R = .95
    b.lathe([(0, 0), (R+.05, 0), (R+.05, .12), (R, .16), (R, .62), (R+.03, .64), (R+.03, .7), (R, .72), (R, 1.72), (R+.03, 1.74), (R+.03, 1.82), (R, 1.84), (R, 2.0), (0, 2.0)], ax='y', seg=44, mat='grey')
    for q in S_: b.push(RY(q*.55)); b.box(.26, .44, .06, 0, 1.3, R-.0, .02, 'grey'); b.cube(.14, .24, .02, 0, 1.34, R+.035, 'black'); b.pop()
    b.box(.72, .9, .3, 0, ty, R-.1, .06, 'grey'); b.cube(.5, .62, .03, 0, ty, R+.06, 'dark')
    g.cyl(.27, .7, 0, ty, .45, 'z', 24, .03, 'grey')
    g.lathe([(.0, .2), (.25, .2), (.25, 1.35), (.21, 1.42), (.2, 2.3), (.165, 2.36), (.11, L-.3), (.13, L-.22), (.13, L), (.076, L), (.076, L-.5), (0, L-.5)], 0, ty, tz, 'z', 26, 'grey'); g.lathe([(.075, L-.49), (0, L-.49)], 0, ty, tz, 'z', 20, 'black')
    return ty, tz


# ---- her shelter deck -----------------------------------------------------------------------------------------------------------------------
SW = [(9.0, 16.0), (5.25, 38.2)]
def tub_(p, x, y, z, r=1.25, h=1.05, flat=0):
    "a single gun's round screen, plain, its inboard side open"
    s = 1 if x >= 0 else -1; q = [(x+s*r*math.sin(t), z+r*math.cos(t)) for t in [lerp(-.25, pi+.25, i/22) for i in range(23)]]; plate_(p, q, y-.02, y+h); p.lathe([(r, -.01), (r, .03), (0, .03)], x, y, z, 'y', 36, 'grey')
def vent_(p, x, y, z, r=.24, h=.7): p.lathe([(r*.85, 0), (r*.85, h*.5), (r, h*.55), (r, h), (0, h)], x, y, z, 'y', 22, 'grey')
def turned(p, x, z, yw, y0, y1, w=.62, d=.42):
    "a square trunk against a wall, its head turned over"
    with p.at(T(x, 0, z) @ RY(yw)): p.box(w, y1-y0, d, 0, (y0+y1)/2, d/2, .04, 'grey'); p.lathe([(d*.72, -w/2), (d*.72, w/2), (0, w/2)], -0.0, y1-.02, d*.62, 'x', 22, 'grey'); p.lathe([(0, -w/2), (d*.72, -w/2)], 0, y1-.02, d*.62, 'x', 22, 'grey')
SHELTER_TUBS = [(6.35, 26.2), (7.9, 18.9)]
def shelter(out, ring=4.66):
    A = P('Shelter_Deck'); out.append(A); A.crease = 28; o = both(SW); A.prism(o, lambda x, z: MD(x, z, 1)-.06, S-.06, 'grey', bottom=False, top=False); deck_(A, both([(x+.06, z) for x, z in SW]), S, .12, 'deck')
    yw = pi/2-math.atan2(3.75, 22.2)+math.atan2(3.75, 22.2)*2-0.0; yw = math.atan2(22.2, 3.75)                    # the way her wall looks
    M_ = lambda s, t, y, off=0.0: T(s*lerp(9.0, 5.25, t), y, lerp(16.0, 38.2, t)) @ RY(s*yw) @ T(0, 0, off); gd = lambda t: MD(lerp(9, 5.25, t), lerp(16, 38.2, t), 1)
    for s in S_:
        rail_(A, [(s*8.95, 16.1), (s*6.05, 33.2)], S, h=.95, every=2.2); rail_(A, [(s*3.3, 16.1), (s*8.9, 16.1)], S, every=1.6)
        for x, z in SHELTER_TUBS: tub_(A, s*x, S, z)
        for t in (.23, .3, .37, .5, .57): 
            with A.at(M_(s, t, 8.15)): A.port(0, 0, 0, 'z+', .2)
        with A.at(M_(s, .14, 9.25)): light(A, .42, .42)
        for t in (.44, .78):                                                                 # canvas rolled and lashed under the edge
            with A.at(M_(s, t, 9.3, .3)): A.cyl(.27, 2.6, 0, 0, 0, 'x', 20, .05, 'canvas'); [A.ring(.29, .03, e, 0, 0, 'x', 18, 5, 'wood') for e in (-.8, 0, .8)]; [A.box(.1, .12, .4, e, -.22, -.12, .01, 'grey') for e in (-.9, .9)]
        with A.at(M_(s, .27, 7.75, .26)): A.tube([(-5.2, .3, 0), (5.0, -.1, 0)], .13, 12, 'wood'); [A.box(.16, .5, .3, e, .05, -.12, .02, 'grey') for e in (-4.6, 0, 4.6)]
        x, z = lerp(9, 5.25, .63), lerp(16, 38.2, .63); turned(A, s*x, z, s*yw, MD(x, z, 1)-.03, 9.1, .6, .36)
        with A.at(M_(s, .8, gd(.8)+.12)): A.door(0, 0, 0, 'z+', .8, 1.75)
        with A.at(M_(s, .6, gd(.6)+.35, .3)): A.box(2.9, .75, .55, 0, 0, 0, .03, 'grey')
        box_(A, s*3.3, S, 30.9, 1.5, 1.45, 1.3); A.box(.06, .5, .7, s*8.6, S+.3, 21.6, .01, 'grey') if False else None; vent_(A, s*7.35, S, 22.4, .22, .9)
        with A.at(T(s*4.9, S, 33.2) @ RY(s*.9)): A.box(1.3, 1.0, 1.1, 0, .5, 0, .05, 'grey'); A.lathe([(0, -.68), (.65, -.68), (.65, .68), (0, .68)], 0, 1.0, 0, 'x', 24, 'grey')
        # her small crane on the forecastle's edge, its jib laid in
        x, z = s*(FE(33.1)-.35), 33.1; y = FH(z); A.beam((x, y-.02, z), (x, y+3.0, z), .2, .2, 'grey'); A.rod((x, y+1.9, z), (x-s*1.7, y+2.1, z+5.0), .07, 8, 'grey'); A.rod((x, y+3.0, z), (x-s*.6, y+2.0, z+1.8), .05, 7, 'grey')


# ---- her tower --------------------------------------------------------------------------------------------------------------------------------
TW = [(6.6, 11.8), (6.45, 14.2), (5.6, 21.6), (2.3, 29.25)]; W1 = (S, AB-.45)
HPD = [(7.3, 9.3), (8.05, 10.3), (8.2, 13.0), (8.2, 17.4), (7.95, 19.2), (7.3, 20.6), (6.4, 21.4), (5.55, 21.75)]
def onw(s, a, b, t, y, off=0.0):
    "a place on the straight of wall from a to b, looking out"
    return T(s*lerp(a[0], b[0], t), y, lerp(a[1], b[1], t)) @ RY(s*(lambda q: q if q > 0 else q+pi)(math.atan2(b[1]-a[1], a[0]-b[0]))) @ T(0, 0, off)
def raft_(p, h, w):
    "a big float on end against a wall: a fat lashed ring round a netted floor"
    r = w/2-.26; o = [(r*math.cos(t), e*(h/2-w/2)+r*math.sin(t), .3) for e, a in ((1, 0), (-1, pi)) for t in [a+pi*i/10 for i in range(11)]]; p.tube(o, .27, 12, 'dark', closed=True)
    for q in o[::2]: p.push(T(*q)); p.pop()
    p.box(w-.95, h-.95, .08, 0, 0, .28, .03, 'gun'); [p.cube(w-.95, .03, .03, 0, -h/2+.55+.22*i, .34, 'dark') for i in range(int((h-1.0)/.22))]
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 24; o = both(TW); B.prism(o, S-.06, AB-.3, 'grey', bottom=False, top=False); B.prism(both([(6.6, 11.8), (6.45, 14.2), (6.2, 16.3)]), lambda x, z: MD(x, z, 1)-.06, S, 'grey', bottom=False, top=False)
    for y in (12.55, 15.05, 17.35): line(B, [(x*1.002, z) for x, z in TW], y); B.tube([(-2.3, y, 29.26), (2.3, y, 29.26)], .022, 4, 'grey')
    F_, K, A_, E_ = TW[3], TW[2], TW[1], TW[0]
    for s in S_:
        for y in (16.95, 14.5):                                                              # brass-rimmed scuttles, row by row as the pictures have them
            for x in (1.5,) + ((.0,) if s > 0 and y > 17 and False else ()): B.port(s*x, y, 29.25, 'z+', .2)
            for t in (.16, .5, .76, .93):
                with B.at(onw(s, F_, K, t, y+.02)): B.port(0, 0, 0, 'z+', .2)
        for t in (.14, .48, .73, .92):
            with B.at(onw(s, F_, K, t, 12.0)): B.port(0, 0, 0, 'z+', .2)
        for t in (.52, .8):
            with B.at(onw(s, F_, K, t, 19.45)): B.port(0, 0, 0, 'z+', .2)
        for t in (.12, .3, .62):
            with B.at(onw(s, K, A_, t, 15.0)): B.port(0, 0, 0, 'z+', .18)
        for t in (.42, .56, .74, .9):
            with B.at(onw(s, K, A_, t, 12.6)): B.port(0, 0, 0, 'z+', .18)
        with B.at(onw(s, E_, A_, .4, 16.6)): B.port(0, 0, 0, 'z+', .18)
        # the hood of her lookouts' slits round the head of it, five slits in its edge
        h = [(2.34, 29.34), (3.78, 26.0)]; V = [(0, 19.9, 29.55), (s*2.36, 19.9, 29.55), (s*3.95, 19.9, 26.0), (0, 17.95, 29.4), (s*2.36, 17.95, 29.4), (s*3.86, 17.95, 26.0)]; B.add(V, [f if s > 0 else f[::-1] for f in ((1, 0, 3, 4), (2, 1, 4, 5))], 'grey'); B.add([(s*3.95, 19.9, 26.0), (s*3.86, 17.95, 26.0), (s*3.68, 17.95, 26.0), (s*3.68, 19.9, 26.0)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); B.tube([(0, 17.95, 29.4), (s*2.36, 17.95, 29.4), (s*3.86, 17.95, 26.0), (s*3.95, 19.9, 26.0)], .035, 6, 'grey')
        for x in (.62, 1.75): B.cube(.72, .13, .03, s*x, 19.45, 29.54, 'white')
        for t, w in ((.25, .95), (.72, .95)):
            with B.at(onw(s, (2.36, 29.52), (3.92, 26.0), t, 19.4)): B.cube(w, .13, .03, 0, 0, .02, 'white')
        with B.at(onw(s, K, A_, .8, 14.1)): raft_(B, 3.7, 1.85)
        with B.at(onw(s, E_, A_, .0, 15.4)): None
        with B.at(onw(s, F_, K, .72, 0)): B.rungs(0, S+.2, S+.3, 0, 'z+', .42, .33, .12) if False else None
        with B.at(onw(s, K, A_, .08, 0)): B.rungs(0, S+.2, 13.3, 0, 'z+', .42, .33, .14); B.box(.3, .42, .3, .1, 13.6, .18, .03, 'grey')
        with B.at(onw(s, K, A_, .22, S+.1)): B.door(0, 0, 0, 'z+', .8, 1.7)
        with B.at(onw(s, F_, K, .6, S)): B.box(.42, 3.2, .32, 0, 1.6, .2, .04, 'grey'); B.tube([(0, 3.1, .2), (-.02, 3.5, .22), (-.3, 3.75, .24), (-.62, 3.6, .26)], .2, 14, 'grey')
        with B.at(onw(s, F_, K, .68, 13.25)): light(B, .55, .22); B.box(.5, .22, .05, .6, .03, .02, .01, 'grey')
        with B.at(onw(s, K, A_, .0, 19.0)): B.box(1.5, .5, .55, -.2, -.1, .3, .04, 'white') if False else B.box(1.6, .48, .6, -.5, -.15, .32, .03, 'grey')
        for z in (12.9,): B.push(T(s*3.4, 15.0, 11.78) @ RY(pi)); raft_(B, 3.3, 1.8); B.pop()
        B.port(s*5.6, 16.6, 11.8, 'z-', .18); B.door(s*1.6, S+.12, 11.8, 'z-', .72, 1.7); B.box(.6, 1.0, .5, s*6.95, S+2.3, 10.9, .1, 'grey') if False else None
    # the lamp platform: a boat-shaped bulge under its fore part, a plain screen round it, a stair down from its after edge
    full = both(HPD); deck_(B, both([(x-.1, z+(.1 if z < 10 else -.1)) for x, z in HPD]), HP, .25, 'deck'); n = len(HPD)
    for s in S_:
        q = [(s*x, z) for x, z in HPD]; plate_(B, q, HP-.3, HP+1.12); b_ = [(lerp(6.3, x, .78) if z > 12 else x, z-.25*(z > 19)) for x, z in HPD]; lo = [(s*lerp(6.0-.095*(z-14)*1.0, x, .45), HP-1.05*min(1, max(0, (z-10.0)/5.5))-.3, z-.3*(z > 19)) for x, z in HPD]; up = [(x, HP-.31, z) for x, z in q]
        B.add(up+lo, [((i, i+1, n+i+1, n+i) if s < 0 else (i, n+i, n+i+1, i+1)) for i in range(n-1)], 'grey'); B.add(up+lo, [((i, i+1, n+i+1, n+i) if s > 0 else (i, n+i, n+i+1, i+1)) for i in range(n-1)], 'grey')
        rail_(B, [(s*1.1, 9.35), (s*5.1, 9.35)], HP); plate_(B, [(s*7.3, 9.3), (s*6.4, 9.3)], HP-.3, HP+1.12); steps(B, (s*5.8, PF, 5.4), (s*5.8, HP, 9.25), .8)
        for z in (16.4, 11.7): lamp_(B, s*6.55, HP, z, s*pi/2, .36)
        # the big light between them
        lamp_(B, s*6.5, HP-.1, 14.0, s*pi/2, .74) if False else None
        B.box(2.6, 4.2, 2.9, s*3.7, HP+2.1, 13.2, .05, 'grey'); B.cube(2.75, .07, 3.05, s*3.7, HP+4.22, 13.2, 'grey'); B.beam((s*6.3, HP-.3, 9.6), (s*6.3, BK, 9.6), .16, .16, 'grey') if False else None


# ---- the admiral's bridge, the compass platform over it, her directors ------------------------------------------------------------------------------------
ABD = [(5.6, 16.9), (6.45, 17.5), (6.6, 19.6), (6.35, 22.6), (5.55, 25.2), (3.95, 27.6), (2.75, 30.0)]
CPX = [(2.85, 19.0), (2.85, 27.25)]; CPF = [(2.85, 27.25), (4.05, 27.9), (2.4, 30.45)]
AT = 21.8; CT = 24.85
def lipped(p, q, y0, y1, h, mat='grey'):
    "the rounded heavy lip round the head of a screen: it stands out from the plate under it"
    d = lambda e: [(x+e*n[0], z+e*n[1]) for (x, z), n in zip(q, NN)]; NN = []
    for i in range(len(q)):
        a, b = q[max(0, i-1)], q[min(len(q)-1, i+1)]; v = (-(b[1]-a[1]), b[0]-a[0]); l = math.hypot(*v) or 1; v = (v[0]/l, v[1]/l); NN.append(v if v[0]*q[i][0]+v[1]*(q[i][1]-24) > 0 else (-v[0], -v[1]))
    R = [[(x, y, z) for x, z in d(e)] for e, y in ((.0, y1-h-.16), (.12, y1-h), (.14, y1-.14), (.1, y1-.02), (.0, y1), (-.06, y1-.02))]; n = len(q)
    V = [v for r in R for v in r]; F = [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i) for k in range(len(R)-1) for i in range(n-1)]; c = 0
    def out_(f):
        a, b, e = (Vector(V[i]) for i in f[:3]); i = f[0] % n; k = f[0]//n; m = (b-a).cross(e-b); N = Vector((NN[i][0]*(1 if k < 4 else 0), .0 if 1 <= k < 3 else (-1 if k < 1 else 1), NN[i][1]*(1 if k < 4 else 0))); return f if m.dot(N) > 0 else f[::-1]
    p.add(V, [out_(f) for f in F], mat)
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 26; o = both([(x-.1, z-.1) for x, z in ABD]); B.prism(o, AB-.33, AB-.01, 'grey'); B.prism(o, AB-.02, AB, 'deck', bottom=False); q = both(ABD)
    B.wall(q, AB-.36, AT, .07); B.tube(at_(q, AT), .045, 7, 'grey'); lipped(B, both([(4.62, 26.6), (3.95, 27.6), (2.75, 30.0)]), AB, AT+.02, .5)
    V = [(x, AB-.35, z) for x, z in ((-3.95, 27.6), (-2.75, 30.0), (2.75, 30.0), (3.95, 27.6))]+[(x, AB-.64, z) for x, z in ((-3.3, 26.9), (-2.25, 29.2), (2.25, 29.2), (3.3, 26.9))]; solid(B, V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (0, 1, 2, 3)])
    for s in S_:
        for x, z in ((5.9, 24.0), (6.45, 21.6), (6.5, 18.6)): B.beam((s*(x-.2), AB-.36, z), (s*(lerp(5.6, 2.3, (z-21.6)/7.65) if z > 21.6 else 5.9), AB-.95, z), .07, .07, 'grey')
        rail_(B, [(s*.6, 16.95), (s*5.5, 16.95)], AB)
        # windows along the inside of its fore screen, a low sloped hood over the man at each fore corner
        a, b, c = (2.55, 29.8), (3.75, 27.5), (4.2, 26.7); [B.beam((s*lerp(a[0], b[0], t), AT, lerp(a[1], b[1], t)), (s*lerp(a[0], b[0], t), AT+.42, lerp(a[1], b[1], t)), .07, .07, 'grey') for t in (0, .33, .66, 1)]; B.beam((s*c[0], AT, c[1]), (s*c[0], AT+.42, c[1]), .07, .07, 'grey'); B.tube([(0, AT+.42, 29.8), (s*a[0], AT+.42, a[1]), (s*b[0], AT+.42, b[1]), (s*c[0], AT+.42, c[1])], .05, 6, 'grey')
        B.add([(s*a[0], AT, a[1]), (s*b[0], AT, b[1]), (s*b[0], AT+.4, b[1]), (s*a[0], AT+.4, a[1]), (0, AT, 29.78), (0, AT+.4, 29.78), (s*c[0], AT, c[1]), (s*c[0], AT+.4, c[1])], [(0, 1, 2, 3), (3, 2, 1, 0), (0, 4, 5, 3), (3, 5, 4, 0), (1, 6, 7, 2), (2, 7, 6, 1)], 'glass'); [B.beam((s*x, AT, 29.8), (s*x, AT+.42, 29.8), .07, .07, 'grey') for x in (.42, 1.25, 2.0)]
        V = [(s*2.62, AT+.45, 29.72), (s*3.82, AT+.45, 27.5), (s*4.25, AT+.45, 26.65), (s*1.7, AT+.8, 28.9), (s*2.9, AT+.84, 27.2), (s*3.0, AT+.45, 26.5), (s*1.6, AT+.45, 28.8)]; solid(B, V, [(0, 1, 4, 3), (1, 2, 4), (2, 5, 4), (5, 6, 3, 4), (6, 0, 3), (0, 6, 5, 2, 1)])
        B.add([(x, AT+.45, z) for x, z in ((0, 29.82), (s*2.62, 29.72), (s*1.7, 28.9), (0, 28.95))], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        # a flat-topped hut on either wing, a locker before it, the round box abaft
        h = [(2.8, 20.7), (4.5, 20.7), (5.05, 22.2), (4.85, 24.1), (3.7, 24.6), (2.8, 24.6)]; B.prism(side(h, s), AB-.01, 21.95, 'grey', bottom=False); B.tube(at_([(s*x, z) for x, z in h[1:]], 21.93), .05, 6, 'grey'); box_(B, s*4.15, AB, 25.35, 1.1, 1.35, .9)
        B.lathe([(.95, AB), (.95, 21.35), (.98, 21.4), (.9, 21.5), (.3, 21.62), (0, 21.64)], s*4.6, 0, 18.5, 'y', 36, 'grey'); B.box(.24, .3, .05, s*5.3, 21.0, 19.15, .02, 'dark') if False else None
        # the twin round tub for her close-range directors, let out of the house over the hut
        r = .78; y0, y1 = 22.25, 23.5
        for x, z in ((3.55, 25.55), (3.95, 24.05)): B.lathe([(r, y0), (r, y1), (r-.06, y1+.01), (r-.06, y0+.25), (0, y0+.25)], s*x, 0, z, 'y', 36, 'grey'); B.lathe([(0, y0), (r, y0)], s*x, 0, z, 'y', 36, 'grey'); B.lathe([(.16, y0+.2), (.1, y1+.1), (.22, y1+.15), (.22, y1+.35), (0, y1+.36)], s*x, 0, z, 'y', 14, 'grey')
        B.prism(side([(2.8, 21.2), (4.0, 21.4), (4.45, 22.3), (4.35, 23.4), (3.3, 25.9), (2.8, 25.9)], s), y0-.02, y1-.05, 'grey'); B.tube(at_([(s*2.85, 21.2), (s*4.0, 21.4), (s*4.45, 22.3), (s*4.5, 23.5)], y1-.02), .05, 6, 'grey')
    # the house under the compass platform: narrow forward, out to the platform's own side abaft
    u = [(2.8, 18.95), (2.8, 26.9), (1.7, 27.1), (1.7, 29.7)]; B.prism(both(u), AB-.01, CP-.1, 'grey', bottom=False)
    for s in S_:
        for i in range(4): y = 22.95-.2*i; B.tube([(s*1.78, y, 29.2), (s*1.78, y, 27.3+.12*i), (s*(1.95+.16*i), y-.02, 27.06), (s*(2.0+.16*i), y-.25, 27.0), (s*(2.0+.16*i), AB+.3, 27.0)], .05, 7, 'dark')
        for z in (26.4, 23.6, 20.1): eye(B, s*2.8, 21.35 if z > 21 else 22.6, z, s*pi/2, .22)
    # the compass platform itself: a flat front, splayed cheeks, then one straight screen aft
    f = both(CPX+CPF[1:]); B.prism(both([(x-.1, z-.1) for x, z in CPX+CPF[1:]]), CP-.25, CP-.01, 'grey'); B.prism(f, CP-.02, CP, 'deck', bottom=False); w = both(CPX+CPF); w = [v for i, v in enumerate(w) if i == 0 or math.dist(v, w[i-1]) > 1e-3]; B.wall(w, CP-.28, CT, .07); B.tube(at_(w, CT), .045, 7, 'grey'); lipped(B, both(CPF[1:]), CP, CT+.02, .5)
    for s in S_:
        line(B, CPX, 23.6, .02) if s > 0 else None; B.beam((s*3.98, CP-.28, 27.86), (s*3.98, CT, 27.86), .1, .1, 'grey')
        for z in (26.3, 25.3, 23.2, 21.8): B.lathe([(.09, CP), (.06, CP+1.2), (.2, CP+1.24), (.2, CP+1.32), (0, CP+1.34)], s*2.45, 0, z, 'y', 12, 'grey'); B.box(.3, .2, .34, s*2.45, CP+1.45, z, .04, 'grey')
        B.tube([(s*2.3, CP, 26.9), (s*2.3, CT+.55, 26.9), (s*2.15, CT+.8, 26.9), (s*1.85, CT+.9, 26.9), (s*1.55, CT+.8, 26.9), (s*1.4, CT+.55, 26.9), (s*1.4, CP, 26.9)], .06, 8, 'grey'); steps(B, (s*2.2, AB, 15.9), (s*2.2, CP-.15, 18.9), .7)
        B.box(.7, 1.05, .5, s*1.5, CP+.52, 29.7, .03, 'grey')
    B.lathe([(.22, CP), (.18, CP+.9), (.3, CP+1.0), (.3, CP+1.15), (0, CP+1.2)], 0, 0, 29.3, 'y', 18, 'brass'); B.box(1.1, .9, .7, 0, CP+.45, 28.0, .03, 'wood')
    for x in (-2.0, -1.0): B.beam((x, CP-.25, 30.4), (-1.5, CP-.2, 32.1), .09, .1, 'grey'); B.beam((x, CP-1.3, 29.7), (-1.5, CP-.3, 32.1), .09, .1, 'grey')            # the aerial out before it, on its bracket
    B.rod((-1.5, CP-.3, 32.0), (-1.5, CP+1.9, 32.0), .03, 6, 'grey'); [B.tube([(-1.5+.5*math.cos(t+a), CP+y, 32.0+.5*math.sin(t+a)) for a in (0,) for y in (.25, 1.35)], .022, 5, 'rail') for t in [k*pi/3 for k in range(6)]]; [B.ring(.5, .02, -1.5, CP+y, 32.0, 'y', 18, 5, 'rail') for y in (.25, 1.35)]
    # the block the mast stands against, and the trunk of her 15-inch director before it
    D = P('Directors'); out.append(D); D.crease = 30; D.prism(both([(1.55, 14.9), (1.55, 18.9)]), AB-.01, 25.75, 'grey', bottom=False); D.tube(at_(both([(1.55, 14.9), (1.55, 18.9)]), 25.73), .05, 6, 'grey', closed=True)
    for s in S_: eye(D, s*1.55, 25.0, 16.6, s*pi/2, .24); eye(D, s*1.55, 23.6, 15.9, s*pi/2, .2); D.door(s*1.55, AB+.1, 16.9, 'x+' if s > 0 else 'x-', .7, 1.7) if False else None
    dz = 20.2; D.lathe([(1.4, CP), (1.4, 26.2), (1.5, 26.35), (1.5, 26.5), (0, 26.5)], 0, 0, dz, 'y', 48, 'grey')
    with D.at(T(0, 26.5, dz)):
        D.loft([oval3(1.6, 1.85, .2, -.02), oval3(1.85, 2.1, .2, .12), oval3(1.85, 2.1, .2, .3)], 'grey')
        g = [(-1.75, .28), (2.1, .28), (2.1, .75), (1.95, 1.25), (1.55, 1.62), (.4, 1.72), (.3, 2.45), (-1.5, 2.45), (-1.75, 2.2)]; D.loft([[(x, y, (z if abs(x) < 1.3 else z-.12*(1 if z > 0 else -1))) for z, y in g] for x in (-1.42, -1.3, 1.3, 1.42)], 'grey')
        for x in (-.75, .0, .75): D.push(T(x, 1.28, 1.95) @ RX(-.5)); D.lathe([(.2, -.05), (.2, .12), (.15, .14), (0, .12)], ax='z', seg=18, mat='grey'); D.lathe([(.14, .13), (0, .13)], ax='z', seg=18, mat='dark'); D.pop()
        for x in (-.85, .1, .8): D.cube(.45, .36, .03, x, 2.08, .33, 'dark' if x else 'glass')
        for s in S_: D.box(.95, 1.25, 1.3, s*1.85, .8, -1.1, .06, 'grey'); D.cube(.03, .7, .7, s*2.34, .9, -1.1, 'dark'); D.beam((s*2.36, .55, -1.4), (s*2.36, 1.25, -.8), .05, .12, 'grey'); D.rungs(s*1.42, .3, 2.3, .2, 'x+' if s > 0 else 'x-', .4, .32, .12)
        for y, z, hw in ((3.6, .0, 2.25), (.85, 2.45, 2.0)):                                    # the two troughs of her gunnery radar
            n = 10; c = [(.36*math.cos(t), .36*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]; 
            V = [(x, y+b, z-a) for x in (-hw, hw) for a, b in c]; solid(D, V, [(i, i+1, n+2+i, n+1+i) for i in range(n)]+[tuple(range(n+1)), tuple(range(n+1, 2*n+2)), (0, n, 2*n+1, n+1)]); D.tube([(x, y+b, z) for x, b in ((-hw, -.36), (hw, -.36), (hw, .36), (-hw, .36))], .04, 6, 'grey', closed=True); [D.cube(2*hw-.1, .025, .03, 0, y+e, z+.015, 'dark') for e in (-.18, 0, .18)]
            for i in range(8): x = lerp(-hw, hw, i/7); D.beam((x, y-.36, z), (x, y+.36, z), .035, .05, 'grey')
        for s in S_: D.beam((s*1.0, 2.4, -.5), (s*1.2, 3.35, -.2), .09, .09, 'grey'); D.beam((s*1.0, 2.4, .3), (s*1.2, 3.35, -.1), .07, .07, 'grey'); D.beam((s*1.1, .7, 1.95), (s*1.1, .8, 2.2), .1, .16, 'grey')
    for s in S_: hadt(D, s*5.1, HP, 15.9, s)


def hadt(p, x, y, z, s):
    "a high-angle director: the trunk flared out to a round pan, a many-sided tub, the rangefinder's fat arms, a rack of rolled canvas over all"
    p.lathe([(.82, y), (.82, y+2.5), (1.35, y+4.25), (1.42, y+4.45), (1.42, y+4.6), (0, y+4.6)], x, 0, z, 'y', 44, 'grey')
    with p.at(T(x, y+4.6, z) @ RY(0)):
        o = lambda r, v, a=pi/8: [(r*math.cos(t+a), v, r*math.sin(t+a)) for t in [k*pi/4 for k in range(8)]]; p.loft([o(1.1, 0), o(1.5, .35), o(1.5, 1.15), o(1.3, 1.22)], 'grey')
        for q in S_: p.lathe([(.36, 0), (.36, .55), (.2, .66), (.2, 1.35), (.27, 1.4), (.27, 1.75), (0, 1.75)], q*1.25, .72, .25, 'x' if q > 0 else '-x', 22, 'grey')
        for q in (-.5, .5): p.box(.42, .5, .2, q, 1.35, 1.1, .05, 'grey'); p.cube(.26, .26, .02, q, 1.4, 1.21, 'dark')
        p.box(1.5, .5, 1.3, 0, 1.4, -.2, .06, 'grey')
        for q in S_: [p.beam((q*.95, 1.1, e), (q*.95, 2.05, e), .06, .06, 'grey') for e in (-.8, .6)]; p.beam((q*.95, 2.0, -1.0), (q*.95, 2.0, .9), .07, .07, 'grey')
        for e in (-.75, -.25, .25, .7): p.cyl(.22, 2.3, 0, 2.2, e, 'x', 18, .05, 'grey')


# ---- her foremast: one pole, a star on its head, a lantern on that -------------------------------------------------------------------------------------------
def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, HP, FM), (0, 25.6, FM), (0, ST, FM)], .5, 30, 'grey')
    o = both([(2.5, 11.1), (3.4, 13.4), (6.0, 16.2), (1.6, 17.6)]); deck_(M_, o, ST, .12, 'deck'); M_.prism(o, ST-.17, ST-.11, 'grey')
    for s in S_:                                                                            # deep plates under it, run down into the mast
        for (x, z), d in (((5.9, 16.15), 1.55), ((2.45, 11.2), 1.5), ((1.55, 17.5), 1.45)): r = math.dist((x, z), (0, FM)); M_.push(T(0, ST-.12, FM) @ RY(math.atan2(s*x, z-FM))); M_.side([(.3, 0), (r, 0), (r, -.12), (1.0, -d), (.3, -d-.1)], .09, 0, mat='grey'); M_.pop()
        a = [(0, ST-.15, 17.6), (s*1.6, ST-.15, 17.55), (s*5.9, ST-.15, 16.15), (s*3.35, ST-.15, 13.4), (s*2.45, ST-.15, 11.15), (0, ST-.15, 11.15)]; b = [(s*1.0*math.sin(t), ST-1.6, FM+1.0*math.cos(t)) for t in (0, .35, 1.1, 1.7, 2.6, pi)]; F = [f for i in range(5) for f in ((i, i+1, 7+i), (i, 7+i, 6+i))]; M_.add(a+b, F, 'grey'); M_.add(a+b, [f[::-1] for f in F], 'grey')
        M_.add(b+[(0, ST-1.62, FM)], [f for i in range(5) for f in ((i, i+1, 6), (i, 6, i+1))], 'grey'); rail_(M_, [(s*.6, 17.3), (s*2.9, 16.5), (s*3.4, 15.2), (s*2.9, 13.3), (s*2.0, 11.5), (s*.3, 11.5)], ST, h=.95, every=1.3)
        yard_on(M_, 32.95, 12.35, 5.75, .085) if s > 0 else None; [M_.box(.16, .24, .16, s*e, 33.15, 12.35, .03, 'white') for e in (5.35, 5.6)]
    M_.lathe([(.42, 0), (.42, 1.15), (.1, 1.2), (.1, 1.4), (0, 1.4)], 1.35, ST, 16.5, 'y', 20, 'grey')
    z = FM+.5; M_.lathe([(.86, ST), (.8, 34.0), (1.1, 34.15), (1.28, 34.2), (1.28, 34.3), (0, 34.3)], 0, 0, z, 'y', 40, 'grey'); M_.door(.0, ST+.1, z+.82, 'z+', .6, 1.45); [eye(M_, .82*math.sin(a), 33.2, z+.82*math.cos(a), a, .17) for a in (.9, -.9)]
    for k in range(6): a = 2*pi*k/6+.3; M_.beam((.8*math.sin(a), 33.5, z+.8*math.cos(a)), (1.2*math.sin(a), 34.2, z+1.2*math.cos(a)), .05, .06, 'grey')
    rail_(M_, [(1.24*math.cos(t), z+1.24*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]], 34.3, h=.95, every=.78, closed=True); M_.lathe([(.88, 34.3), (.88, 35.25), (.98, 35.3), (.98, 35.4), (0, 35.4)], 0, 0, z, 'y', 36, 'grey')
    for k in range(14): a = 2*pi*k/14; M_.beam((.95*math.cos(a), 35.4, z+.95*math.sin(a)), (.95*math.cos(a), 36.65, z+.95*math.sin(a)), .07, .07, 'grey')
    [M_.ring(.95, .035, 0, y, z, 'y', 36, 6, 'grey') for y in (35.8, 36.35)]; M_.lathe([(0, 36.55), (1.0, 36.55), (1.0, 36.75), (.3, 36.85), (0, 36.85)], 0, 0, z, 'y', 36, 'grey'); M_.lathe([(.2, 35.4), (.2, 36.5)], 0, 0, z, 'y', 16, 'dark'); M_.box(.9, .5, .2, 0, 36.0, z, .05, 'dark')
    for s in S_: M_.tube([(s*.45, 36.8, z), (s*.45, 37.25, z), (s*.55, 37.35, z), (s*.68, 37.25, z)], .05, 7, 'grey')
    # her topmast, stepped on a bracket abaft the pole; the gaff-wise spar of her wireless on a knee
    zt = 12.45; r = table([(28.8, .19), (36, .16), (42.4, .12), (42.6, .06), (48.4, .035)]); pole(M_, (0, 28.7, zt), (0, 48.4, zt), r); M_.side([(FM-.3, 29.2), (11.7, 29.2), (11.7, 28.85), (FM-.35, 27.3)], .62, 0, mat='grey'); M_.box(.5, .3, 1.4, 0, ST-.1, 13.1, .04, 'grey'); ladder(M_, .17, ST+.6, 42.0, zt, 'x+')
    a, b = Vector((1.35, 38.9, 10.2)), Vector((-1.2, 38.9, 14.4)); M_.rod(a, b, .075, 10, 'grey'); M_.rod(a*.9+b*.1-Vector((0, .1, 0)), (0, 37.3, zt), .06, 8, 'grey'); M_.beam((a*.92+b*.08)-Vector((0, .05, 0)), (a*.92+b*.08)-Vector((0, .5, 0)), .05, .05, 'grey'); o = [(-.1, zt+.5), (.95, zt+.3), (.95, zt-.9), (-.1, zt-.7)]; deck_(M_, o, 41.0, .1, 'grey'); rail_(M_, o, 41.0, h=1.0, every=.8, closed=True); M_.beam((.8, 40.95, zt-.4), (0, 39.8, zt), .07, .07, 'grey'); M_.rod((.1, 40.2, zt), (2.3, 42.2, zt-1.2), .05, 8, 'grey')
    for v in (44.1, 46.6): M_.rod((-1.9, v, zt), (1.9, v, zt), .03, 6, 'rail')
    M_.rod((-1.2, 45.3, zt), (1.2, 45.3, zt), .025, 5, 'rail')
    for s in S_:
        [M_.rod((s*e, 44.1, zt), (s*e, 46.6, zt), .028, 5, 'rail') for e in (1.05, 1.3)]
        for a_, b_ in (((s*5.6, 32.95, 12.35), (s*.15, 36.0, zt)), ((s*5.7, ST, 16.1), (s*.2, 40.8, zt))): M_.rod(a_, b_, .018, 4, 'rail')


# ---- her funnel --------------------------------------------------------------------------------------------------------------------------------------
F0, F1, FW = -.1, 8.25, 2.1
def funnel(out):
    B = P('Funnel'); out.append(B); B.crease = 30; c = (F0+F1)/2; hl = (F1-F0)/2
    def O(d, v, n=64):
        w, l = FW+d, hl+d; r = min(w, l)*.98; q = []
        for cx, cz, a0 in ((w-r, l-r, 0), (-(w-r), l-r, pi/2), (-(w-r), -(l-r), pi), (w-r, -(l-r), 3*pi/2)): q += [(cx+r*math.cos(a0+t), v, c+cz+r*math.sin(a0+t)) for t in [pi/2*i/(n//4) for i in range(n//4+1)]]
        return q
    B.loft([O(.62, BK-.1), O(.62, 15.1), O(.5, 15.5), O(.06, 16.1)], 'grey', caps=False); B.tube(O(.63, 15.1), .05, 6, 'grey', closed=True)
    B.loft([O(0, 15.9), O(0, 22.0)], 'grey', caps=False); B.loft([O(0, 22.0), O(0, FTOP-.42), O(.1, FTOP-.36), O(.34, FTOP-.3), O(.36, FTOP-.04), O(.3, FTOP), O(-.08, FTOP), O(-.12, FTOP-2.4)], 'black', caps=False); q = O(-.12, FTOP-2.3); B.add(q, [tuple(range(len(q)))[::-1], tuple(range(len(q)))], 'black')
    for v in (17.3, 19.5, 22.0): B.tube(O(.02, v), .05, 6, 'grey', closed=True)
    q = O(.03, 23.1); L_ = len(q); [B.lathe([(0, 0), (.1, .03), (.13, .16), (.09, .26), (0, .28)], q[i][0], 22.95, q[i][2], 'y', 12, 'grey') for i in range(2, L_, 5)]
    # thin pipes up its sides in pairs; a raised rim and its wire cage over the mouth
    for s in S_:
        for z in (6.9, 5.3, 3.9, 2.5, 1.1):
            for e in (-.14, .14): x = s*(FW+.05); B.tube([(x, 15.9, z+e), (x, 22.0, z+e)], .045, 6, 'grey'); B.tube([(x, 22.0, z+e), (x, FTOP-.5, z+e)], .045, 6, 'black')
        B.rungs(s*FW, 16.2, FTOP-.6, .2+1.9, 'x+' if s > 0 else 'x-', .42, .34, .12)
    up = O(-.25, FTOP+.55); B.tube(up, .035, 6, 'dark', closed=True); [B.rod(O(-.02, FTOP)[i], up[i], .03, 5, 'dark') for i in range(0, L_, 4)]
    for z in [F0+.9+i*(F1-F0-1.8)/6 for i in range(7)]: h = math.sqrt(max(.05, 1-max(0, (abs(z-c)-(hl-FW))/FW)**2))*(FW-.25); B.tube([(h*math.cos(a), FTOP+.55+.5*math.sin(a), z) for a in [pi*i/10 for i in range(11)]], .03, 5, 'dark')
    B.tube([(0, FTOP+1.05, z) for z in (F0+.9, F1-.9)], .03, 5, 'dark')
    # a curved walk round its fore end below the lip; on each bow the pan of a big light on a stout post
    w = [(x*1.0, z) for x, _, z in O(1.05, 0) if z > F1-2.0]; w = sorted(w, key=lambda p: -math.atan2(p[0], p[1]-(F1-2.2))); iw = [(x, z) for x, _, z in O(-.02, 0) if z > F1-2.0]; iw = sorted(iw, key=lambda p: -math.atan2(p[0], p[1]-(F1-2.2)))
    B.prism(w+iw[::-1], 21.4, 21.5, 'grey'); B.tube(at_(w, 21.45), .07, 7, 'grey'); rail_(B, w, 21.5, h=.95, every=1.5)
    for s in S_:
        x, z, v = s*3.05, 7.75, 18.85; B.lathe([(.38, BK-1.3), (.38, v-1.4), (.5, v-.9), (1.2, v-.32), (1.42, v-.26), (1.42, v-.02), (0, v-.02)], x, 0, z, 'y', 40, 'grey'); B.prism(side([(1.7, 6.2), (3.1, 6.3), (3.1, 9.15), (1.5, 9.0)], s), v-.2, v, 'grey'); B.lathe([(1.42, -.02), (1.42, 0), (0, 0)], x, v, z, 'y', 40, 'deck')
        rail_(B, [(x+1.36*math.sin(t), z+1.36*math.cos(t)) for t in [s*lerp(.3, pi-.1, i/12) for i in range(13)]], v, h=.9, every=.9)
        B.tube([(s*(FW+.1), 16, 8.1), (s*(FW+.05), 21.3, 8.1)], .12, 12, 'grey') if False else None; B.tube([(s*1.2, 15.4, F1+.28), (s*1.2, 21.3, F1+.22)], .15, 14, 'grey')
        B.lathe([(.45, 0), (.5, .1), (.5, .5), (.35, .72), (0, .8)], s*1.1, 15.1, F0-.75, 'y', 26, 'grey')


# ---- the hangar and what stands about it ------------------------------------------------------------------------------------------------------------------------
LW = [(5.4, -13.4), (8.3, -13.2), (8.45, -4.4), (8.8, -4.3), (8.8, -.9), (8.45, -.8), (8.45, 7.0), (7.0, 7.3), (7.0, 11.0)]
LD = [(5.4, -13.7), (9.4, -13.5), (11.35, -11.9), (11.35, -5.2), (10.3, -4.9), (9.95, 1.4), (10.1, 3.0), (10.1, 11.25), (6.7, 11.25)]
HG = [(5.2, -13.35), (5.2, 1.0)]; BKD = [(3.3, -15.6), (5.75, -13.5), (5.35, -5.6), (5.35, 1.2)]
P1 = [(6.0, 9.5), (8.35, 9.8), (9.35, 8.5), (10.75, 6.0), (11.1, 3.6), (10.25, 2.1), (9.0, 1.45), (6.0, 1.45)]; P2 = [(7.3, 1.2), (8.9, .85), (10.1, .05), (11.2, -1.3), (11.7, -2.9), (11.6, -4.5), (10.75, -5.7), (9.6, -6.35), (8.2, -6.65), (5.3, -6.65)]
def block(out):
    B = P('Hangar'); out.append(B); B.crease = 28; o = both(LW); B.prism(o, lambda x, z: MD(x, z, 1)-.06, BD1-.1, 'grey', bottom=False, top=False); deck_(B, both(LD), BD1, .2, 'deck'); h = both(HG); B.prism(h, BD1-.02, BK-.1, 'grey', bottom=False, top=False); deck_(B, both(BKD), BK, .16, 'deck')
    B.prism(both([(5.2, 1.0), (6.3, 1.0), (6.3, 9.6), (5.2, 11.7)]), BD1-.02, PF-.02, 'grey', bottom=False); B.prism(both([(6.25, 1.2), (6.25, 9.5)]), PF-.03, PF, 'deck', bottom=False); B.prism(both([(2.72, 8.6), (2.72, 9.6)]), PF, 15.2, 'grey', bottom=False) if False else None
    for s in S_: box_(B, s*4.6, PF, 2.8, 2.9, 1.3, 2.6); B.cube(3.1, .06, 2.8, s*4.6, PF+1.32, 2.8, 'grey')
    for k in range(13): B.beam((-4.6, 7.5+.34*k, -13.42), (4.6, 7.5+.34*k, -13.42), .05, .05, 'grey')                       # her hangar's ribbed shutter, its guides
    [B.beam((e, 7.0, -13.45), (e, BK-.1, -13.45), .22, .18, 'grey') for e in (-4.85, 0, 4.85)]; B.box(10.0, .5, .5, 0, 12.3, -13.5, .05, 'grey')
    for s in S_:
        q = lambda a: [(s*x, z) for x, z in a]
        # lockers set along the wall under the deck, scuttles over them, stanchions where the deck runs out
        for z, l, w in ((9.4, 1.6, .7), (6.0, 1.5, .8), (2.6, 2.2, .35), (-6.0, 1.6, .9), (-10.2, 2.3, 1.0), (-12.3, 1.4, 1.1)): box_(B, s*((7.0 if z > 7 else 8.45)+w/2), MD(8, z, 1), z, w, 2.0, l)
        for z in (4.6, 3.6, -1.8, -3.4): eye(B, s*(8.45 if z > 0 else 8.8), 9.35, z, s*pi/2, .18)
        for x, z in ((11.2, -5.4), (11.2, -11.7), (9.95, 11.0)): B.beam((s*x, MD(x, z, 1)-.05, z), (s*x, BD1-.1, z), .12, .12, 'grey')
        rail_(B, q([(10.0, 1.2), (10.2, -4.8), (11.28, -5.3), (11.28, -11.85), (9.4, -13.4), (5.5, -13.6)]), BD1, every=2.3)
        x0 = 9.1; B.box(2.0, 2.05, 3.2, s*9.1, BD1+1.0, 9.6, .04, 'grey'); solid(B, [(s*8.05, BD1+2.02, 7.95), (s*10.15, BD1+2.02, 7.95), (s*10.15, BD1+2.02, 11.25), (s*8.05, BD1+2.02, 11.25), (s*8.6, BD1+2.3, 8.2), (s*8.6, BD1+2.3, 11.0)], [(0, 1, 2, 3), (1, 2, 5, 4), (2, 3, 5), (3, 0, 4, 5), (0, 1, 4)])
        plate_(B, q([(10.05, 7.9), (10.05, 3.1), (9.0, 2.9)]), BD1-.1, BD1+1.1); [B.beam((s*10.1, BD1, z), (s*10.1, BD1+1.1, z), .05, .07, 'grey') for z in (7, 5.7, 4.4)]
        # the fore pom-pom's boat-shaped platform on its stout pedestal
        deck_(B, side(P1, s), PF, .14, 'deck'); e = P1[1:-1]; plate_(B, q(e), PF-.15, PF+1.0); lo = [(lerp(7.9, x, .72), BD1+1.15, lerp(5.2, z, .8)) for x, z in e]; n = len(e); V = [(s*x, PF-.13, z) for x, z in e]+[(s*x, y, z) for x, y, z in lo]; F = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; B.add(V, F, 'grey'); B.add(V, [f[::-1] for f in F], 'grey'); B.add([v for v in V[n:]], [tuple(range(n)), tuple(range(n))[::-1]], 'grey')
        f = [(6.2, 8.2), (8.6, 8.0), (9.7, 6.2), (9.9, 4.0), (9.2, 2.6), (6.2, 2.4)]; B.prism(side(f, s), BD1-.02, BD1+1.25, 'grey', bottom=False); plate_(B, q([(8.3, 9.8), (7.2, 9.9), (6.4, 9.6)]), PF-.1, PF+1.25)
        # the after one's deep round-ended house, the screen set out about its head
        g = [(5.2, .6), (8.6, .45), (9.5, -.25), (9.95, -1.3), (9.95, -5.2), (9.3, -6.3), (5.2, -6.4)]; B.prism(side(g, s), BD1-.02, BK-.1, 'grey', bottom=False, top=False); deck_(B, side([(5.2, 1.3)]+P2, s), BK, .16, 'deck'); plate_(B, q(P2[:-1]), BK-.32, BK+1.02)
        box_(B, s*8.1, BK, .1, 1.9, 2.65, 1.75); B.cube(2.02, .06, 1.87, s*8.1, BK+2.68, .1, 'grey'); steps(B, (s*9.5, BD1, 3.3), (s*9.5, BK-.1, .6), .6); B.tube([(s*10.0, BK-.3, -3.4), (s*10.0, BK-1.2, -3.4), (s*10.0, BK-1.5, -4.4), (s*10.0, BD1, -4.5)], .05, 7, 'dark')
        rail_(B, q([(5.4, -6.8), (5.68, -13.45), (3.3, -15.5), (.4, -15.5)]), BK, every=2.0)
        for z in (-9.3, -11.1, -12.5): eye(B, s*5.2, 12.7, z, s*pi/2, .18)
        B.beam((s*3.3, BK-.15, -15.4), (s*3.3, BK-1.9, -13.5), .1, .1, 'grey'); B.beam((s*5.6, BK-.15, -13.5), (s*5.25, BK-1.5, -13.4), .1, .1, 'grey')
        # a stack of floats
        for k in range(6):
            o = [(s*10.0+e*(.42*math.cos(t)), BD1+.3+.44*k, -7.9+f*.75+.42*math.sin(t)) for f, t0 in ((1, 0), (-1, pi)) for e in (1,) for t in [t0+pi*i/8 for i in range(9)]]; B.tube(o, .24, 10, 'dark', closed=True)
        B.box(.5, .1, 1.5, s*10.0, BD1+2.75, -7.9, .02, 'wood')
        # the bulwarks about her 4-inch: flat along her side, turned in at the ends
        for a in ([(10.4, 11.3), (12.0, 11.3), (FE(10.4)-.06, 10.5), (FE(7)-.06, 7.0), (FE(5.3)-.06, 5.4), (11.6, 4.5)], [(11.8, -4.7), (FE(-5)-.15, -4.9), (FE(-6.2)-.06, -6.2), (FE(-7.4)-.06, -7.4), (FE(-8.6)-.06, -8.6), (FE(-11.3)-.06, -11.2), (11.9, -11.9)]): plate_(B, q(a), lambda x, z: FH(z)-.12, lambda x, z: FH(z)+1.02)
        # her boat, slung outside from two bent davits
        x, z = s*15.3, -.9; launch_(B, x, 8.25, z, 9.9, 2.5, 1.15, cabin=False)
        for e in (-3.5, 3.1): a = s*(FE(z+e)-.45); y = FH(z+e); B.lathe([(.3, 0), (.3, .12), (.17, .4), (.16, 1.2), (0, 1.2)], a, y, z+e, 'y', 16, 'grey'); B.tube([(a, y, z+e), (a, y+2.5, z+e), (a+s*.15, y+3.1, z+e), (a+s*.55, y+3.45, z+e), (a+s*1.05, y+3.45, z+e), (a+s*1.5, y+3.15, z+e), (a+s*1.7, y+2.7, z+e)], .12, 12, 'grey'); B.rod((a+s*1.7, y+2.7, z+e), (x, 9.3, z+e), .03, 5, 'rail')


def boats(out):
    B = P('Boats'); out.append(B)
    for x, z, l, b, h, yw, cab in ((4.45, -.6, 10.4, 2.4, 1.15, -.1, 1), (1.95, -8.4, 14.2, 2.9, 1.6, pi-.1, 1), (-1.6, -7.8, 15.2, 3.2, 1.6, pi+.1, 0), (-4.75, -1.4, 10.4, 2.4, 1.15, .1, 1)):
        v = BK+(1.1 if z > -4 else .75 if cab else 1.3); launch_(B, x, v, z, l, b, h, yw, cabin=cab > 0)
        with B.at(T(x, 0, z) @ RY(yw)):
            for e in (-.3, .05, .33): B.box(b*.8, v-BK+.12, .2, 0, (v+BK)/2, l*e, .02, 'grey'); [B.beam((s*b*.36, BK+.05, l*e), (s*b*.5, v+h*.55, l*e), .1, .12, 'grey') for s in S_]
    for s in S_:                                                                             # two pulling boats on her deck beside the after house
        for x, z, l in ((4.75, -35.2, 7.9), (7.0, -35.0, 7.9)):
            y = MD(x, z, 1)+.5; launch_(B, s*x, y, z, l, 1.75, .8, s*.36, cabin=False)
            with B.at(T(s*x, y, z) @ RY(s*.36)): [B.box(1.3, .55, .16, 0, -.26, e, .02, 'grey') for e in (-2.1, 2.1)]


def cranes(out):
    for s, n in ((1, 'Port'), (-1, 'Starboard')):
        C = P(f'Crane_{n}'); out.append(C); C.crease = 28; x, z = s*9.6, -11.1
        with C.at(T(x, BD1, z)):
            C.lathe([(1.35, 0), (1.35, .16), (1.15, .3), (0, .3)], 0, 0, 0, 'y', 40, 'grey'); C.box(1.1, 2.6, 1.3, -s*.1, 1.7, .95, .05, 'grey')
            for q in (-.75, .75): C.beam((q, .3, 1.55), (q, 4.3, 1.1), .2, .2, 'grey'); C.beam((q, .4, -1.35), (q, 3.5, .75), .2, .2, 'grey'); C.beam((q, .4, 1.4), (q, .4, -1.4), .2, .2, 'grey'); C.beam((q, .5, .6), (q, 2.0, -.35), .13, .13, 'grey'); C.beam((q, .5, -.6), (q, 1.9, -.3), .1, .1, 'grey')
            C.cyl(.42, .5, 0, 4.25, 1.05, 'x', 26, .03, 'dark'); C.cyl(.14, 1.7, 0, 4.25, 1.05, 'x', 14, .01, 'grey'); C.cyl(.3, 1.2, 0, 1.25, .1, 'x', 22, .02, 'dark'); C.beam((-.75, 3.45, .8), (.75, 3.45, .8), .14, .14, 'grey')
        a, b = Vector((x, BD1+2.75, z-1.0)), Vector((s*6.35, 17.0, -26.6)); n = 22; d = (b-a).normalized(); rt = d.cross(Vector((0, 1, 0))).normalized(); up = rt.cross(d).normalized(); W = table([(0, .42), (.1, .55), (.8, .5), (1, .3)]); H = table([(0, .2), (.12, .48), (.8, .48), (1, .2)])
        N = lambda i, q, e: tuple(a+(b-a)*(i/n)+rt*(q*W(i/n))+up*(e*H(i/n)))
        for q in S_:
            for e in S_: C.tube([N(i, q, e) for i in range(n+1)], .065, 7, 'grey')
            for i in range(n): C.beam(N(i, q, -1), N(i, q, 1), .05, .05, 'grey'); C.beam(N(i, q, 1 if i % 2 else -1), N(i+1, q, -1 if i % 2 else 1), .045, .045, 'grey')
        for i in range(n+1): [C.beam(N(i, 1, e), N(i, -1, e), .045, .045, 'grey') for e in S_]; C.beam(N(i, 1 if i % 2 else -1, 1), N(i+1, -1 if i % 2 else 1, 1), .04, .04, 'grey') if i < n else None
        C.push(T(*b) @ RY(math.atan2(d.x, d.z))); C.box(.8, .5, 1.6, 0, 0, .3, .04, 'grey'); C.cyl(.5, .16, 0, .45, -.9, 'x', 24, .02, 'dark'); C.pop()
        for q in (-.16, .16): C.rod((x+q, BD1+4.6, z+1.0), tuple(b+Vector((q, .85, .9))), .02, 5, 'rail'); C.rod((x+q, BD1+4.55, z+.9), tuple(a+(b-a)*.72+up*.5+Vector((q, 0, 0))), .018, 5, 'rail')


# ---- her after house -----------------------------------------------------------------------------------------------------------------------------------------
HZ = -36.4
def house(r=0.0): return [(5.0+r, -28.6+r), (2.0+r, -35.2)]+[((1.95+r)*math.cos(t), HZ-(1.95+r)*math.sin(t)) for t in [lerp(.1, pi/2, i/9) for i in range(10)]]
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; h = house(); o = h[:-1]+[(0, h[-1][1])]+[(-x, z) for x, z in h[:-1][::-1]]; B.prism(o, lambda x, z: MD(x, z, 1)-.06, AD-.08, 'grey', bottom=False, top=False); g = house(.06); deck_(B, g[:-1]+[(0, g[-1][1])]+[(-x, z) for x, z in g[:-1][::-1]], AD, .12, 'deck'); a, b = h[0], h[1]
    for s in S_:
        for t, y in ((.14, 13.1), (.92, 12.6), (.62, 9.9), (.78, 9.9), (.66, 11.9)):
            with B.at(onw(s, b, a, 1-t, y)): B.port(0, 0, 0, 'z+', .19)
        with B.at(onw(s, b, a, .52, 12.35)): B.cube(2.5, .75, .04, 0, 0, .02, 'dark'); [B.beam((e, -.37, .05), (e, .37, .05), .05, .05, 'grey') for e in (-1.25, -.8, -.4, 0, .4, .8, 1.25)]; [B.beam((-1.28, e, .05), (1.28, e, .05), .06, .06, 'grey') for e in (-.38, .38)]
        with B.at(onw(s, b, a, .24, 11.2)): light(B, .42, .75, 'grey')
        with B.at(onw(s, b, a, .7, MD(4, -31, 1)+.12)): B.door(0, 0, 0, 'z+', .72, 1.7)
        for t in (.3, .42): x, z = lerp(a[0], b[0], t+.2), lerp(a[1], b[1], t+.2); turned(B, s*x, z, s*math.atan2(a[1]-b[1], -(b[0]-a[0]))*1.0 if False else s*1.14, MD(4, z, 1)-.03, 9.1, .42, .3)
        # a long spar slung up her side
        p, q = Vector((s*5.3, 9.0, -28.9)), Vector((s*2.3, 13.3, -38.2)); B.tube([p, q], .15, 12, 'wood'); [B.tube([p+(q-p)*t, p+(q-p)*(t+.06)], .18, 12, 'grey') for t in (0, .94)]
        with B.at(onw(s, b, a, .9, 9.2)): B.box(.3, .3, .5, 0, 0, .2, .02, 'grey')
        rail_(B, [(s*4.95, -28.7), (s*2.05, -35.0)], AD, every=1.6); rail_(B, [(s*4.9, -28.65), (s*.7, -28.65)], AD, every=1.6)
        box_(B, s*4.2, MD(4, -27.8, 1), -27.85, 1.35, 1.7, 1.3); B.cube(1.0, .6, .03, s*4.2, MD(4, -27.8, 1)+1.1, -27.19, 'dark'); box_(B, s*2.2, MD(4, -27.8, 1), -27.7, 1.9, 2.9, 1.7); B.lathe([(0, -.98), (.85, -.98), (.85, .98), (0, .98)], s*2.2, MD(4, -27.8, 1)+2.9, -27.7, 'x', 26, 'grey')
        for x in (1.1,): box_(B, s*x, AD, -31.2, 1.1, 1.25, 1.2)
        B.tube([(s*4.55, AD, -29.1), (s*4.55, AD+3.3, -29.1)], .1, 10, 'grey'); B.rod((s*4.55, AD+3.3, -29.1), (s*2.6, AD, -30.6), .06, 8, 'grey'); B.rod((s*4.55, AD+3.25, -29.1), (s*3.6, AD, -28.8), .05, 7, 'grey')
    # a deep round tub on its roof, two lamps' posts; the rangefinder in its smooth white hood over a round trunk
    B.lathe([(1.4, AD), (1.4, AD+2.1), (1.33, AD+2.12), (1.33, AD+.6), (0, AD+.6)], .0, 0, -32.9, 'y', 44, 'grey'); B.lathe([(.25, AD+.6), (.18, AD+1.5), (.3, AD+1.6), (.3, AD+1.9), (0, AD+1.95)], 0, 0, -32.9, 'y', 18, 'grey')
    for x, z in ((-1.55, -34.0),): B.beam((x, AD, z), (x, AD+2.5, z), .2, .2, 'grey'); B.box(.5, .5, .35, x, AD+2.5, z, .03, 'grey')
    B.lathe([(1.95, AD-.05), (1.95, AD+1.05), (2.08, AD+1.12), (2.08, AD+1.3), (1.9, AD+1.34), (0, AD+1.34)], 0, 0, HZ, 'y', 52, 'grey'); light(B, .01, .01) if False else None
    with B.at(T(0, AD+1.34, HZ) @ RY(.5)):
        B.loft([[(x*k, v, z*k2-.0) for x, z in oval_(1.6, 1.75, 0, .2, 44)] for v, k, k2 in ((0, 1, 1), (.35, 1.03, 1.03), (.95, 1.0, 1.0), (1.35, .88, .88), (1.6, .66, .66), (1.72, .3, .3))], 'grey')
        B.lathe([(0, -2.75), (.42, -2.75), (.46, -2.7), (.46, 2.7), (.42, 2.75), (0, 2.75)], 0, 1.5, .75, 'x', 30, 'grey')
        for s in S_: B.box(.5, .5, .3, s*2.35, 1.5, 1.1, .06, 'grey'); B.cube(.3, .26, .02, s*2.35, 1.5, 1.26, 'dark'); light(B, .01, .01) if False else None
        for x in (-.6, .6): B.push(T(x, .75, 1.73)); B.lathe([(.14, 0), (.14, .05), (0, .05)], ax='z', seg=16, mat='dark'); B.pop()


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; r = table([(AD, .3), (22, .25), (26.6, .2), (27, .1), (MT, .05)]); pole(M_, (0, AD-.05, MM), (0, MT, MM), r); M_.lathe([(.55, 0), (.55, .1), (.34, .2), (0, .2)], 0, AD, MM, 'y', 24, 'grey'); ladder(M_, .27, AD+.6, 25.4, MM, 'x+')
    yard_on(M_, 23.1, MM+.28, 3.8, .09)
    # a small railed top abaft it on a three-cornered bracket; the two-barred frame of her wireless over that
    y = 25.7; o = both([(.55, MM-1.75), (.75, MM-.1)]); deck_(M_, o, y, .12, 'grey'); [M_.beam((s*.5, y-.1, MM-1.7), (0, y-1.45, MM-.15), .1, .1, 'grey') for s in S_]; rail_(M_, [(.7, MM-.15), (.55, MM-1.7), (-.55, MM-1.7), (-.7, MM-.15)], y, h=1.1, every=.9)
    for v in (28.7, 31.2): M_.rod((-1.9, v, MM), (1.9, v, MM), .035, 6, 'rail')
    for s in S_: M_.rod((s*1.0, 28.7, MM), (s*1.0, 31.2, MM), .035, 6, 'rail'); M_.rod((s*1.25, 28.7, MM), (s*1.25, 31.2, MM), .025, 5, 'rail')
    M_.rod((-1.1, 30.0, MM), (1.1, 30.0, MM), .03, 5, 'rail'); M_.box(.3, .3, .3, .0, 17.9, MM+.4, .04, 'grey')
    for s in S_: M_.rod((s*3.7, 23.1, MM+.28), (s*.1, 24.6, MM), .018, 4, 'rail'); M_.rod((s*3.6, 23.1, MM+.28), (s*4.6, AD+.1, -29.6), .016, 4, 'rail')


def roofed(f, d=-2.1, y=2.72, r=1.35, h=1.35):
    "a turret of hers with the two round tubs of its light guns on the roof"
    def g_(b, g):
        t = f(b, g)
        for s in S_: b.lathe([(r-.06, y-.35), (r, y-.3), (r, y+h-.05), (r+.02, y+h-.02), (r-.04, y+h), (r-.06, y+h-.05), (r-.06, y+.02), (0, y+.02)], s*2.1, 0, d, 'y', 40, 'grey')
        return t
    return g_


def side_gear(F, L):
    "the pipes and trunks down her bulge and her upper strake, set where the pictures have them"
    for s in S_:
        for z in (76, 56, 43.8, 27.5, -4.4, -11.8, -24.0, -39, -45.5):
            a = (2.75, 2.4, 1.9, 1.3, .7); t = 4.7 if z == -11.8 else None; q = [(s*(L.half(z, v)+.07), v, z) for v in ((t,) if t else ())+a]; F.tube(q, .15, 10, 'grey')
        for z in (-27.9, -29.7): F.beam((s*(ME(z)+.1), 5.0, z), (s*(L.half(z, 2.9)+.12), 2.9, z), .42, .3, 'grey')
        F.tube([(s*(FE(z)+.25), 6.5, z) for z in [lerp(60, 48, i/10) for i in range(11)]], .13, 10, 'wood'); [F.box(.5, .2, .16, s*(FE(z)+.1), 6.35, z, .02, 'grey') for z in (59, 54, 49)]


def decks(F):
    "what stands along her forecastle deck's edge and in her well: bitts, pairs of vents, no more than the pictures show"
    for s in S_:
        def bitt(x, z, k=1.0):
            y = MD(x, z, 1); F.box(.6, .08, 1.9, s*x, y+.04, z, .02, 'grey'); [F.lathe([(.27, 0), (.24, .6), (.31, .66), (.31, .78), (0, .82)], s*x, y+.06, z+e, 'y', 20, 'grey') for e in (-.55, .55)]
        for z in (34.4, -10.6, -19.0): bitt(FE(z)-.8, z)
        for z in (30.2, 24.6, 18.4, -26.4, -28.3, -30.2): x = FE(z)-.75; [vent_(F, s*x, MD(x, z, 1)-.02, z+e, .2, .62) for e in ((-.35, .35) if z > -29 and z != 18.4 else (0,))]
        for z in (27.4, 21.9): x = FE(z)-.95; F.cyl(.3, .5, s*x, MD(x, z, 1)+.38, z, 'x', 18, .02, 'dark'); F.box(.5, .3, .5, s*x, MD(x, z, 1)+.12, z, .02, 'grey')
        x, z = FE(-15.4)-.3, -15.4; F.box(.3, 1.5, 1.5, s*x, MD(x, z, 1)+.75, z, .02, 'grey'); [F.cyl(.17, .24, s*(x+.2), MD(x, z, 1)+.4+.45*i, z+e, 'x', 16, .04, 'canvas') for i in range(3) for e in (-.38, .38)]
        x, z = 8.9, -29.0; F.lathe([(.8, -.6), (.8, .6), (0, .6)], s*x, MD(x, z, 1)+.85, z, 'z', 30, 'grey'); F.lathe([(0, -.6), (.8, -.6)], s*x, MD(x, z, 1)+.85, z, 'z', 30, 'grey'); F.box(.9, .3, 1.1, s*x, MD(x, z, 1)+.12, z, .02, 'grey'); bitt(6.4, -27.6)


def track(K, y, z, half):
    "the rails of her catapult across the deck: two slim girders on three-cornered feet, ties between"
    for e in (-.85, .85):
        K.beam((-half, y+.46, z+e), (half, y+.46, z+e), .14, .2, 'grey'); n = 8
        for i in range(n+1): x = lerp(-half+.4, half-.4, i/n); solid(K, [(x+d, v, z+e+w) for d in (-.04, .04) for v, w in ((y, -.34), (y, .34), (y+.4, 0))], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)])
    for i in range(15): x = lerp(-half+.1, half-.1, i/14); K.beam((x, y+.42, z-.85), (x, y+.42, z+.85), .08, .08, 'grey')
    for q in S_: solid(K, [(q*half, y+.56, z-.95), (q*half, y+.56, z+.95), (q*(half+.9), y+.5, z+.2), (q*(half+.9), y+.5, z-.2), (q*half, y+.3, z-.95), (q*half, y+.3, z+.95), (q*(half+.9), y+.3, z+.2), (q*(half+.9), y+.3, z-.2)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])


def quarterboat(Q):
    "a pulling boat hung over either quarter"
    for s in S_:
        z = -51.5; x = s*(ME(z)+.9); y = MD(ME(z), z); launch_(Q, x, y+1.3, z, 8.6, 2.0, .95, s*.03, cabin=False)
        for e in (-3.1, 3.1): a = s*(ME(z+e)-.4); Q.lathe([(.28, 0), (.28, .1), (.15, .35), (.14, 1.0), (0, 1.0)], a, y, z+e, 'y', 16, 'grey'); Q.tube([(a, y, z+e), (a, y+2.3, z+e), (a+s*.15, y+2.85, z+e), (a+s*.6, y+3.1, z+e), (a+s*1.05, y+2.95, z+e), (a+s*1.25, y+2.6, z+e)], .1, 12, 'grey'); Q.rod((a+s*1.25, y+2.6, z+e), (x, y+2.0, z+e), .03, 5, 'rail')
