"""Steel Currents: Naval Battles. HMS Renown's upperworks, traced off the owner's pictures of her (2 Jan 2027): one lens and a camera each were solved
for five of them together off where her guns, masts, funnels and ends stand, and every place and height below was read through them. Her tall tower
with the round nose of its compass platform, three rims of plate stepping down its sides; the finned house and its forked trunk behind, her two
high-angle directors on the arms of it; her tripods; her two capped funnels; the pom-poms in boat-shaped sponsons between them; the boats in her waist
under two kneed cranes; the blocks her 4.5-inch stand on. Plain plate all through. Outlines run up her port side from forward. Metres: z from her
middle, y from her waterline."""
from common import *
from kriegsmarine import barrel
from usn_cruiser import pole
from scharnhorst_up import at_, deck_, rail_, oval_, ladder, solid, boom
from hood_up import plate_, S_, lamp_, post
from warspite_up import vent_
from kurfurst_up import box_
from rodney_up import outside, mir, fil, out_, walls, face_at, hole, crest, sidep, roll_, raft_, ring_, hosereel_, faced_, aerial_, yard_, shallop, chocks, dct_
import guns as small_
import royalnavy as rn
on = None; ME = None; SH = None                                                            # her deck, its edge and her deck's height there, lent by renown.py

S, D2, D3, BD = 9.95, 12.75, 13.35, 15.3                                                   # shelter deck, the deck over it, the one amidships, her boat deck
L3, L2, L1, CP = 17.35, 19.75, 22.25, 23.35                                                # the three galleries of her tower, her compass platform
RT, HB = 25.85, 28.05                                                                      # the roof of the windowed house, the floor of her directors' beam
FM, ST = 17.2, 33.65; MM, MS = -38.9, 26.3                                                 # her masts, the stars on them
FT = 26.0; FU = [(4.3, 4.15), (-12.3, 4.25)]                                                # her funnels: middle, half length
NT = [(60.2, 9.45), (44.6, 12.45), (-78.4, 6.35)]
AD_ = 12.75
X_ = lambda s: 'x+' if s > 0 else 'x-'


def run_at(q, d, y, off=0.0):
    "d metres along a run from its start: a frame whose z looks out of the plate"
    for (a, b), (c, e) in zip(q, q[1:]):
        l = math.dist((a, b), (c, e))
        if d <= l or (c, e) == q[-1]: t = min(1, d/max(l, 1e-6)); return T(lerp(a, c, t), y, lerp(b, e, t)) @ RY(math.atan2(-(e-b), c-a)) @ T(0, 0, off)
        d -= l
def flip(m): return Matrix.Diagonal((-1, 1, 1, 1)) @ m @ Matrix.Diagonal((-1, 1, 1, 1))
def each(p, q, d, y, f, off=0.0):
    "the same thing at the same place on either side of her"
    m = run_at(q, d, y, off)
    for s in S_:
        with p.at(m if s > 0 else flip(m)): f()
def pane(p, w, h, rnd=False):
    "a square of her bridge's glass in a proud frame, some with the round clear-view in it"
    p.cube(w, h, .04, 0, 0, .0, 'glass'); [p.box(w+.1, .05, .07, 0, e*h/2, .02, .012, 'grey') for e in S_]; [p.box(.05, h+.1, .07, e*w/2, 0, .02, .012, 'grey') for e in S_]
    if rnd: p.ring(min(w, h)*.33, .045, 0, 0, .045, 'z', 24, 6, 'grey'); p.lathe([(.07, 0), (.07, .05), (0, .06)], 0, 0, .03, 'z', 12, 'grey')
def knee(p, a, b, c, t=.07):
    "a flat triangle of plate, a, b and c its corners"
    a, b, c = map(Vector, (a, b, c)); n = (b-a).cross(c-a).normalized()*t/2; solid(p, [tuple(v+e*n) for e in (1, -1) for v in (a, b, c)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)])
def locker_(p, x, y, z, w, h, l, yw=0.0):
    "a ready-use locker with a sloped lid"
    with p.at(T(x, y, z) @ RY(yw)): solid(p, [(-w/2, 0, -l/2), (w/2, 0, -l/2), (w/2, 0, l/2), (-w/2, 0, l/2), (-w/2, h, -l/2), (w/2, h, -l/2), (w/2, h*.78, l/2), (-w/2, h*.78, l/2)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); p.box(w*.3, .05, .04, 0, h*.6, l/2+.02, .01, 'dark')
def fruit(p, m):
    "a bundle of painted bottles hung on a wall, as she has by every door"
    with p.at(m): [p.lathe([(0, -.09), (.08, -.05), (.09, 0), (.08, .05), (0, .09)], x, y, .09, 'z', 10, 'brass') for x, y in ((0, .42), (-.1, .26), (.1, .26), (-.1, .09), (.1, .09), (-.1, -.09), (.1, -.09), (-.09, -.26), (.09, -.26))]
def raftpile(p, x, y, z, l, w, n, yw):
    "big oval rafts piled one on another, a slatted floor in the topmost"
    with p.at(T(x, y, z) @ RY(yw)):
        r = .24; a, b = l/2-r, w/2-r; o = [((b)*math.cos(t), e*(a-b)+b*math.sin(t)) for e, g in ((1, 0), (-1, pi)) for t in [g+pi*i/10 for i in range(11)]]
        for k in range(n):
            v = r+.03+k*.46; p.tube([(u, v, q) for u, q in o], r, 12, 'grey', closed=True)
            for i in range(0, 22, 2): d = Vector((o[(i+1) % 22][0]-o[i-1][0], 0, o[(i+1) % 22][1]-o[i-1][1])); p.push(T(o[i][0], v, o[i][1]) @ RY(math.atan2(d.x, d.z))); p.ring(r+.012, .022, 0, 0, 0, 'z', 12, 4, 'dark'); p.pop()
        v = r+(n-1)*.46; oi = [(u*(b-.16)/b, q*(a-.16)/a) for u, q in o]; p.prism(oi, v-.04, v+.05, 'wood'); m = int(l/.22); [p.cube(2*b*min(1, math.sqrt(max(.05, 1-max(0, abs(q)-(a-b))**2/b**2)))-.3, .03, .07, 0, v+.07, q, 'dark') for q in [lerp(-a+.3, a-.3, i/m) for i in range(m+1)]]
def tubgun(p, x, y, z, r=1.5, h=1.15):
    "a round tub with a light gun in it: a gutter cut round its foot, lockers hung outside"
    p.lathe([(r, .32), (r, h), (r+.04, h+.03), (r-.05, h+.04), (r-.06, .32)], x, y, z, 'y', 44, 'grey'); p.lathe([(r+.03, 0), (r+.03, .05), (0, .05)], x, y, z, 'y', 40, 'deck')
    for i in range(9): a = 2*pi*i/9; p.push(T(x, y, z) @ RY(a)); p.box(.55, .36, .06, 0, .17, r-.03, .01, 'grey'); p.pop()
    for a in (.9, 2.4, 3.9): p.push(T(x, y, z) @ RY(a)); p.box(.8, .5, .5, 0, .62, r+.24, .04, 'grey'); p.pop()
def rungs_(p, m, y0, y1): p.push(m); p.rungs(0, y0, y1, 0, 'z+', .42, .32, .13); p.pop()


# ---- her shelter deck, the blocks her 4.5-inch stand on, the open side amidships -------------------------------------------------------------------------
zs = lambda a, b, n: [lerp(a, b, i/n) for i in range(n+1)]
ZO, ZC, ZD, ZW, ZA = -2.3, -15.0, -19.1, -31.0, -36.5                                      # where her side opens, her crane's block from and to, the waist's deck to, her after block
WF = lambda: [(0, 46.6), (4.9, 46.6)]+[(ME(z)-.04, z) for z in zs(33.8, ZO, 14)]
WA = lambda: [(ME(z)-.04, z) for z in zs(ZA, -50.2, 6)]+[(9.95, -50.6), (9.1, -55.4), (5.2, -63.6), (2.2, -69.4), (1.1, -71.0), (0, -71.0)]
def shelter(out, sheer):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26; lo = lambda x, z: sheer(x, z)-.06
    q = WF(); A.prism(mir(q), lo, S-.1, 'grey', bottom=False, top=False); deck_(A, mir(q), S, .11, 'wood'); w = WA(); A.prism(mir(w), lo, S-.1, 'grey', bottom=False, top=False); deck_(A, mir(w), S, .11, 'wood')
    for s in S_:
        for o in ([(8.0, ZO+.05), (ME(4)-.12, ZO+.05), (ME(18)-.12, 18.9), (8.3, 18.9)], [(7.7, -50.1), (ME(-50)-.12, -50.1), (ME(-37)-.12, ZA-.05), (7.7, ZA-.05)]): A.prism(sidep(o, s), S-.01, S+.012, 'deck', bottom=False)
        # rails along its edge, none abreast the 4.5-inch
        rail_(A, [(s*(x-.15), z) for x, z in q[1:] if z > 19.0], S, every=1.7); rail_(A, [(s*(x-.15), z) for x, z in w if -69.4 <= z <= -50.6], S, every=1.5); rail_(A, [(s*12.6, ZO+.1), (s*8.4, ZO+.1)], S, every=1.4)
        # the inner wall of the open side and the shelf her whaler hangs over
        A.prism(sidep([(10.9, ZC+.02), (10.9, ZO-.02), (6.0, ZO-.02), (6.0, ZC+.02)], s), S-.34, S, 'grey'); A.prism(sidep([(10.82, ZC+.02), (10.82, ZO-.02), (6.0, ZO-.02), (6.0, ZC+.02)], s), S-.01, S+.01, 'deck', bottom=False); rail_(A, [(s*10.8, ZO-.4), (s*10.8, ZC+.2)], S, every=1.5)
        A.wall([(s*9.4, ZO), (s*9.4, ZC)], lambda x, z: sheer(x, z)-.05, lambda x, z: S-.3, .08)
        for z in (-4.6, -9.2, -12.6): hole(A, T(s*9.45, 8.9, z) @ RY(s*pi/2), .17)
        for z in (-3.4, -6.6, -9.8, -13.0): A.beam((s*10.7, sheer(10.7, z), z), (s*10.7, S-.3, z), .13, .13, 'grey')
        A.door(s*9.44, sheer(9.4, -11)+.1, -10.9, X_(s), .7, 1.5); locker_(A, s*11.9, sheer(11.9, -4.4), -4.0, .7, .9, .7, s*pi/2); [A.lathe([(.28, 0), (.28, .62), (.34, .66), (.34, .78), (0, .8)], s*11.5, sheer(11.5, -6), z, 'y', 20, 'grey') for z in (-7.4, -8.5)]; A.cyl(.42, .12, s*12.3, sheer(12, -3)+.55, -3.4, 'x', 22, .03, 'dark')
        A.wall([(s*(ME(z)-.05), z) for z in zs(ZO, ZC, 6)], lambda x, z: sheer(x, z)-.05, lambda x, z: sheer(x, z)+.42, .07); A.tube([(s*(ME(z)-.05), sheer(13, z)+.44, z) for z in zs(ZO, ZC, 6)], .06, 6, 'grey')
        # the block under her crane
        b = [(8.9, ZC), (ME(ZC)-.04, ZC), (ME(ZD)-.04, ZD), (8.9, ZD)]; A.prism(sidep(b, s), lo, 11.0, 'grey', bottom=False); [hole(A, T(s*(ME(-17)-.04), 8.6, z) @ RY(s*pi/2), .15) for z in (-16.9,)]; A.door(s*12.2, sheer(12, ZC)+.1, ZC, 'z+', .7, 1.55); A.rungs(s*9.6, S+.1, 10.9, ZC, 'z+', .42, .32, .12)
        # the platform that stands out over her side abaft it, its underside drawn in to her plating
        y = 8.5; e = [(13.3, ZD-.02), (14.9, ZD-1.3), (14.9, -28.5), (13.4, -30.0)]
        f = lambda k, v: [(s*lerp(13.2, x, k), v, z) for x, z in e]; A.loft([[(s*(ME(z)-.06), 5.6, z) for x, z in [(0, -20.2), (0, -21.3), (0, -27.9), (0, -29.2)]], f(1, 8.05), f(1, y)], 'grey', caps=False); A.tube(f(1, y), .06, 6, 'grey'); deck_(A, sidep([(13.25, -19.05), (13.3, ZD-.02), (14.88, ZD-1.3), (14.88, -28.5), (13.4, -29.98), (13.25, -29.98)], s), y, .1)
        rail_(A, sidep([(13.3, ZD-.2), (14.78, ZD-1.35), (14.78, -28.45), (13.35, -29.9), (10.9, -29.95)], s), y, every=1.35)
        hx = [(7.6, -22.4), (8.6, -21.5), (11.6, -22.6), (12.0, -24.0), (12.0, -25.6), (9.9, -29.4), (7.6, -29.4)]; A.prism(sidep(hx, s), y-.02, 9.55, 'grey', bottom=False, top=False); deck_(A, sidep(hx, s), 9.57, .08)
        tubgun(A, s*10.0, 9.57, -24.5); tubgun(A, s*8.9, 9.57, -27.7, 1.45)
        for z in (-22.9, -27.0): A.lathe([(.62, 0), (.62, .12), (.5, .2), (0, .2)], s*13.3, y, z, 'y', 26, 'grey')
        A.ring(.34, .07, s*14.72, y+.55, -25.1, 'x', 24, 8, 'white'); locker_(A, s*12.9, y, -25.1, .9, .7, .6, s*pi/2); locker_(A, s*13.9, y, -28.6, .8, .7, .55, s*pi/2)
        # a step down to the teak abaft it; the piece of bulwark there with its arched gear, rafts piled behind it
        A.stairs((s*11.0, sheer(11, -32.6), -32.6), (s*11.0, y, -31.0), .8); A.wall([(s*(ME(-31)-.05), -30.7), (s*(ME(-35)-.05), -35.5)], lambda x, z: sheer(x, z)-.06, lambda x, z: sheer(x, z)+.95, .08); A.tube([(s*(ME(-33)+.05), sheer(13, -33)+.1+.72*math.sin(t), -33.4+1.15*math.cos(t)) for t in zs(0, pi, 14)], .06, 8, 'grey')
        raftpile(A, s*11.6, sheer(11.6, -34), -33.9, 4.3, 2.2, 3, 0); net_(A, s*9.6, sheer(9.6, -32), -32.6)
        # light over the after block's fore end, rungs, the row of lockers forward of the guns
        A.door(s*11.6, sheer(11.6, ZA)+.1, ZA, 'z+', .68, 1.5)
        for z in (20.2, 21.6, 23.0, 24.4): box_(A, s*7.3, S, z, .55, .7, .55)
        for z in (11.2, 9.9, 4.4, 3.1, -1.0): locker_(A, s*7.35, S, z, .8, .8, .7, s*pi/2)
        for z in (-38.4, -41.6, -43.2, -46.0, -48.2): vent_(A, s*6.35, S, z, .26, .95)
        # the platform and stairs abaft her after 4.5-inch, down to the quarterdeck
        pl = [(ME(-50.2)-.1, -50.3), (12.0, -54.9), (9.25, -54.9), (9.95, -50.7)]; A.prism(sidep([pl[0], pl[1], pl[2], pl[3]], s), lambda x, z: sheer(x, z-5)-.08, 7.5, 'grey', bottom=False, top=False); deck_(A, sidep(pl, s), 7.58, .09); A.stairs((s*10.7, 7.58, -54.4), (s*10.0, S, -51.1), .72); A.stairs((s*10.3, sheer(10, -58.2), -58.4), (s*10.3, 7.58, -55.1), .72); rail_(A, sidep([(12.4, -50.4), (11.85, -54.8), (10.8, -54.8)], s), 7.58, every=1.2)
        cage(A, s*(ME(-51.3)+.15), 6.6, -51.4, s)
    # what lies along that deck: rafts, tubs, hooded boxes, the round screen of her after pom-pom
        raftpile(A, s*7.3, S, -57.2, 4.1, 2.3, 4, s*.42); tubgun(A, s*4.5, S, -60.6, 1.45, 1.0); hut_(A, s*6.9, S, -53.9, 1.0, 1.1, 1.3)
        hut2(A, s*7.0, S, -40.3, 1.5, 3.6); raftpile(A, s*9.3, S, 30.2, 4.2, 2.4, 3, s*.35); tubgun(A, s*9.0, S, 25.4, 1.35, 1.0); hut2(A, s*7.7, S, 20.1, 1.4, 1.8); [vent_(A, s*x, S, z, .3, .9) for x, z in ((7.0, 33.0), (8.0, 28.0), (6.9, 27.2), (5.7, 39.4), (6.3, 36.6), (9.8, 22.6), (4.6, -66.2), (3.2, -68.6), (8.3, -52.8))]
        shallop(A, s*6.1, S+.35, 34.2, 8.2, 1.9, .85, s*-.32, 'cutter'); chocks(A, s*6.1, 34.2, s*-.32, 8.2, 1.9, S, S+.35, .85)
        q2 = fil([(3.6, -65.2), (3.45, -67.2), (2.3, -69.0), (.0, -69.9)], {1: 1.0, 2: 1.0}); A.wall(sidep(q2, s), lambda x, z: S-.02, lambda x, z: S+1.0, .07); A.tube(at_(sidep(q2, s), S+1.0), .045, 6, 'grey')
        # on the walls of her after deckhouse: her name in brass, coils of rope, a long boom, bollards' boxes at its foot
        q3 = [(9.1, -55.4), (5.2, -63.6), (2.2, -69.4)]; side_things(A, q3, s, sheer)
        for d, y in ((1.3, 8.6), (2.6, 8.6), (4.0, 8.6), (9.1, 8.9), (11.4, 8.8), (2.0, 6.6), (10.8, 6.9), (13.9, 7.4)): m = run_at(q3, d, y); hole(A, m if s > 0 else flip(m), .16)
        for z in (41.0, 37.4): m = face_at(s, (4.9, 46.6), (ME(33.8)-.04, 33.8), (46.6-z)/12.8, 8.7); hole(A, m, .17)
        m = face_at(s, (4.9, 46.6), (ME(33.8)-.04, 33.8), .3, 7.6); A.push(m); A.rungs(0, .1, 2.2, 0, 'z+', .5, .33, .14); [A.cyl(.1, 5.0, 3.6, 2.05+.0, .2, 'x', 12, .02, 'grey')]; A.pop()
        m = face_at(s, (4.9, 46.6), (ME(33.8)-.04, 33.8), .62, 0); A.push(m); A.lathe([(.1, 7.3), (.5, 7.5), (.52, 8.9), (.36, 9.25), (.1, 9.35)], 0, 0, .6, 'y', 24, 'canvas'); A.pop()
    for v in (8.7,): [A.tube([(s*(x*1.001), v, z) for x, z in q_ if x > 1], .03, 4, 'grey') for s in S_ for q_ in (WF(),)]


def net_(p, x, y, z): p.lathe([(.1, .08), (.5, .22), (.52, 1.5), (.36, 1.84), (.1, 1.92)], x, y, z, 'y', 26, 'canvas'); [p.ring(.525, .018, x, y+.3+.2*i, z, 'y', 24, 4, 'wood') for i in range(7)]; p.tube([(x-.12, y+1.9, z), (x-.05, y+2.15, z), (x+.05, y+2.15, z), (x+.12, y+1.9, z)], .03, 5, 'wood')
def hut_(p, x, y, z, w, h, l): p.box(w*.8, h, l*.8, x, y+h/2, z, .05, 'grey'); p.box(w*1.35, .2, l*1.3, x, y+h+.12, z, .08, 'grey')
def hut2(p, x, y, z, w, l):
    "a low locker with a slatted window all round under a broad sloping lid"
    p.box(w, .55, l, x, y+.27, z, .03, 'grey'); p.box(w-.16, .42, l-.16, x, y+.74, z, .01, 'dark'); [p.box(.09, .46, .09, x+e*(w/2-.07), y+.76, z+f*(l/2-.07), .01, 'grey') for e in S_ for f in (-1, -.33, .33, 1)]; c = 1 if x > 0 else -1
    solid(p, [(x-w*.62, y+1.1, z-l*.56), (x+w*.62, y+1.1, z-l*.56), (x+w*.62, y+1.1, z+l*.56), (x-w*.62, y+1.1, z+l*.56)]+[(x+e*w*.62, y+1.18+(.2 if e*c < 0 else 0), z+f*l*.56) for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); p.box(w-.1, .16, l-.1, x, y+1.03, z, .01, 'grey')
def cage(p, x, y, z, s):
    "her smoke floats in their open cage on her side"
    for a in (-.8, .8):
        for b in (0, .55): p.rod((x+s*b, y, z+a), (x+s*b, y+1.6, z+a), .03, 5, 'rail')
    for v in (0, .8, 1.6): p.tube([(x, y+v, z-.8), (x+s*.55, y+v, z-.8), (x+s*.55, y+v, z+.8), (x, y+v, z+.8)], .028, 5, 'rail')
    for v, a in ((.4, -.38), (.4, .38), (1.2, -.38), (1.2, .38)): p.lathe([(0, -.24), (.2, -.14), (.24, 0), (.2, .14), (0, .24)], x+s*.28, y+v, z+a, 'x', 18, 'wood')
LET = {'R': [[(0, 0), (0, 1), (.5, 1), (.6, .78), (.5, .52), (0, .52)], [(.28, .52), (.6, 0)]], 'E': [[(.55, 1), (0, 1), (0, 0), (.55, 0)], [(0, .52), (.45, .52)]], 'N': [[(0, 0), (0, 1), (.6, 0), (.6, 1)]], 'O': [[(.0, .2), (0, .8), (.15, 1), (.45, 1), (.6, .8), (.6, .2), (.45, 0), (.15, 0), (0, .2)]], 'W': [[(0, 1), (.15, 0), (.32, .7), (.5, 0), (.65, 1)]]}
def side_things(p, q, s, sheer):
    m = run_at(q, 6.1, 8.35); m = m if s > 0 else flip(m)
    with p.at(m):
        for i, c in enumerate('RENOWN'):                                                # read from forward to aft on her port side, aft to forward to starboard
            x0 = -1.45+.5*i
            for st in LET[c]: p.tube([(x0+.52*a*.62, b*.42, .035) for a, b in st], .028, 5, 'brass')
    for d in (10.6, 12.5):
        m = run_at(q, d, 8.75)
        with p.at(m if s > 0 else flip(m)):
            for v in (0, -.2, -.4, -.6): p.tube([(x, v-.14*math.sin(pi*(x+.62)/1.24)**.5 if abs(x) < .619 else v, .09) for x in zs(-.62, .62, 12)], .038, 6, 'wood')
            [p.box(.07, .9, .1, e*.62, -.3, .04, .02, 'grey') for e in S_]
    a, b = run_at(q, 5.6, 7.55, .22), run_at(q, 14.0, 7.55, .22); pa, pb = a.translation, b.translation; pa, pb = [(s*v.x, v.y, v.z) for v in (pa, pb)]; p.tube([pa, pb], .085, 10, 'grey'); [p.ring(.11, .03, *[lerp(pa[i], pb[i], t) for i in range(3)], 'z', 14, 5, 'grey') for t in (.03, .3, .6, .97)]
    for d, w in ((8.0, 2.0), (13.2, 1.9)):
        m = run_at(q, d, 0, .28)
        with p.at(m if s > 0 else flip(m)): y = sheer(4, -64); p.box(w, .1, .5, 0, y+.55, .05, .03, 'grey'); [p.box(.09, .55, .4, e*w*.42, y+.27, .02, .02, 'grey') for e in S_]
    m = run_at(q, 4.6, 0, .6)
    with p.at(m if s > 0 else flip(m)): y = sheer(6, -60)+.25; p.lathe([(.1, .0), (.5, .15), (.53, 1.5), (.4, 1.8), (.12, 1.92)], 0, y, 0, 'y', 26, 'canvas'); [p.ring(.535, .02, 0, y+.25+.2*i, 0, 'y', 24, 4, 'wood') for i in range(7)]


# ---- the rings under her turrets -------------------------------------------------------------------------------------------------------------------------
def barbettes(out, sheer):
    A = P('Barbettes'); out.append(A); A.crease = 30; R = 4.9
    for k, (z, y) in enumerate(NT):
        f = 1 if z > 0 else -1; b = sheer(0, z)-.1; A.lathe([(R, b), (R, y-.17), (R+.04, y-.15), (R+.04, y-.02), (R-.3, y), (0, y)], 0, 0, z, 'y', 84, 'grey'); A.lathe([(R+.1, b), (R+.1, b+.22), (R, b+.26)], 0, 0, z, 'y', 84, 'grey')
        tall = y-b > 4; hi = y-(1.0 if tall else .5)
        for a in ((.45, .95, 1.5, -.45, -.95, -1.5) if tall else (.55, 1.15, 1.9, -.55, -1.15, -1.9)):       # square trunks up it, mushroom vents round its foot
            A.push(T(0, 0, z) @ RY(a+(0 if f > 0 else pi)))
            if tall: A.box(.55, hi-b-abs(a)*.7, .5, 0, b+(hi-b-abs(a)*.7)/2, R+.16, .05, 'grey'); A.box(.66, .1, .6, 0, hi-abs(a)*.7, R+.18, .03, 'grey')
            else: vent_(A, 0, b+.1, R+.55, .28, .95)
            A.pop()
        for a in (.2, -.25, .75): A.push(T(0, 0, z) @ RY(a)); hole(A, T(0, b+1.6, R), .14) if not tall else hole(A, T(0, b+3.0, R), .15); A.pop()
        if tall: A.push(T(0, 0, z) @ RY(1.2)); A.rungs(0, b+.3, y-.4, R, 'z+', .42, .32, .12); A.pop()


# ---- the deck over her shelter deck forward, what stands on it between her tower and her fore funnel --------------------------------------------------------
H2 = [(4.0, 23.9), (4.55, 18.4), (5.3, 13.2), (6.55, 12.6), (6.65, 9.9), (6.65, .6)]
def second(out):
    B = P('Second_Deck'); out.append(B); B.crease = 26; B.prism(mir(H2), S-.02, D2-.08, 'grey', bottom=False, top=False); deck_(B, mir(H2), D2, .09)
    for s in S_:
        B.lathe([(1.5, D2-1.1), (1.62, D2-.3), (1.62, D2), (0, D2)], s*5.9, 0, 11.3, 'y', 40, 'grey'); B.lathe([(1.6, D2+.012), (0, D2+.012)], s*5.9, 0, 11.3, 'y', 40, 'deck'); rail_(B, [(s*5.9+1.55*s*math.sin(t), 11.3+1.55*math.cos(t)) for t in zs(.3, 2.9, 12)], D2, every=.9)
        rail_(B, sidep([(4.45, 18.4), (5.15, 13.6)], s), D2, every=1.3); B.rungs(s*4.75, S+.2, D2+.9, 17.0, X_(s), .42, .32, .18); rail_(B, sidep([(4.1, 22.8), (4.4, 18.9)], s), D2, every=1.3)
        for a, b, ts, y in ((H2[1], H2[2], (.25, .7), 11.7), (H2[3], H2[4], (.5,), 11.6), (H2[4], H2[5], (.12, .35, .58, .82), 11.55)):
            for t in ts: hole(B, face_at(s, a, b, t, y), .17)
        for t in (.2, .62): fruit(B, face_at(s, H2[4], H2[5], t, 10.9))
        for t, w in ((.1, .35), (.5, .6), (.3, .5)): B.push(face_at(s, H2[4], H2[5], t, 12.15)); B.box(w+.3, .06, .5, 0, 0, .25, .02, 'grey'); B.pop()
        # the block either side of her funnel's foot: a flat roof with a light gun, rails round it
        k = [(1.5, 7.5), (3.4, 7.7), (6.6, 8.35), (6.6, .65), (1.5, .65)]; B.prism(sidep(k, s), D2-.02, 15.6, 'grey', bottom=False, top=False); deck_(B, sidep(k, s), 15.68, .09); rail_(B, sidep([(3.3, 7.6), (6.5, 8.2), (6.5, .75), (2.4, .75)], s), 15.68, every=1.3); B.lathe([(.75, 0), (.75, .3), (.6, .38), (0, .38)], s*5.1, 15.68, 4.1, 'y', 30, 'grey')
        # the great lamp's round platform on its post, a deep screen round it; between the two the light guns' platform with plates at its sides
        x, z = 3.15, 7.55; B.lathe([(.4, 17.35), (1.3, 17.75), (1.5, 17.85), (1.5, 19.0), (1.55, 19.03), (1.45, 19.05), (1.44, 17.95), (0, 17.95)], s*x, 0, z, 'y', 48, 'grey'); B.lathe([(1.43, 17.96), (0, 17.97)], s*x, 0, z, 'y', 36, 'deck'); B.cyl(.34, 17.5-D2, s*3.3, (17.5+D2)/2, 7.5, 'y', 24, .0, 'grey'); B.lathe([(.55, 0), (.55, .1), (.36, .18)], s*3.3, D2, 7.5, 'y', 22, 'grey')
        o = [(0, 12.2), (1.1, 12.1), (2.5, 11.6), (3.1, 10.6), (3.1, 9.3), (1.9, 8.4), (0, 8.4)]; deck_(B, sidep(o, s), 16.45, .1); rail_(B, sidep(fil([(.9, 12.1), (2.4, 11.6), (3.0, 10.7), (3.0, 10.0)], {1: .6, 2: .5}), s), 16.45, every=.9); plate_(B, sidep([(3.1, 9.9), (3.05, 9.2), (2.6, 8.4)], s), 16.3, 18.0); plate_(B, sidep([(2.95, 11.1), (3.1, 10.2), (3.1, 9.9)], s), 16.3, 17.2)
        B.beam((s*2.3, D2, 10.9), (s*2.3, 16.35, 10.9), .14, .14, 'grey'); knee(B, (s*2.0, 16.35, 9.0), (s*3.1, 16.35, 9.0), (s*2.0, 15.0, 9.0)); knee(B, (s*2.3, 16.35, 10.9), (s*2.3, 16.35, 12.0), (s*2.3, 15.2, 10.9)); B.push(T(s*3.15, 0, 9.55) @ RY(s*pi/2)); B.rungs(0, D2+.2, 17.0, 0, 'z+', .45, .33, .12); B.pop()
        # trunks, lockers and vents about the funnel's foot
        for x, z, w, h, l in ((4.9, 9.6, .8, 1.1, .7), (3.6, 9.9, .9, 1.4, .9), (4.2, 15.9, .8, .9, 1.1), (3.2, 20.6, .9, 1.0, .9), (2.9, 13.0, .7, .9, .7)): locker_(B, s*x, D2, z, w, h, l, s*pi/2)
        for x, z, r, h in ((3.9, 13.4, .3, 1.7), (4.6, 14.6, .28, 1.15), (2.6, 9.2, .3, 1.3), (5.6, 9.3, .26, .9), (4.0, 17.4, .24, .9)): vent_(B, s*x, D2, z, r, h)
        # her lower guns' round platform at the tower's after corner, the walk from it inboard
        x, z, v = 5.35, 21.7, 15.15; B.lathe([(.25, v-1.25), (.9, v-.45), (1.6, v-.12), (1.62, v), (0, v)], s*x, 0, z, 'y', 44, 'grey'); B.lathe([(1.58, v+.005), (0, v+.01)], s*x, 0, z, 'y', 36, 'deck'); rail_(B, [(s*(x+1.55*math.sin(t)), z+1.55*math.cos(t)) for t in zs(.5, 3.6, 14)], v, every=.95)
        o = [(4.4, 23.7), (5.3, 23.3), (5.2, 20.3), (4.3, 18.9), (3.0, 18.9), (3.0, 23.7)]; deck_(B, sidep(o, s), v, .1); rail_(B, sidep([(4.9, 20.0), (4.25, 19.0), (3.1, 18.95)], s), v, every=1.0); B.rod((s*5.5, D2, 21.5), (s*5.5, v-1.2, 21.5), .11, 12, 'grey')
    # the lower part of the tower's back: a house with the gallery over it, two steel-capped trunks abaft it
    B.prism(mir([(3.1, 23.9), (3.1, 18.9), (2.2, 17.9)]), D2-.02, L3-.06, 'grey', bottom=False); [B.door(s*3.1, D2+.1, 21.4, X_(s), .7, 1.6) for s in S_]; [hole(B, T(s*3.12, 14.3, z) @ RY(s*pi/2), .16) for s in S_ for z in (20.2, 23.0)]
    for s in S_: B.lathe([(.62, D2), (.62, 15.75)], s*.95, 0, 16.4, 'y', 30, 'grey'); B.box(1.6, .5, 1.7, s*.95, 16.0, 16.4, .05, 'grey')
    # an open-sided store between mast and funnel, nets in it; the cut-off vent drum and the radar office behind the mast
    o = [(1.6, 15.1), (1.6, 10.9)]; B.prism(mir(o), 15.0, 15.25, 'grey'); B.prism(mir(o), D2, 13.45, 'grey', bottom=False); [B.beam((s*1.5, 13.4, z), (s*1.5, 15.05, z), .11, .11, 'grey') for s in S_ for z in (15.0, 13.6, 12.2, 11.0)]; B.prism(mir([(1.42, 14.95), (1.42, 11.05)]), 13.4, 15.0, 'dark')
    B.prism([(.62*math.cos(t), 13.0+.62*math.sin(t)) for t in zs(0, 2*pi, 30)[:-1]], 15.2, lambda x, z: 17.9+.28*(13.0-z), 'grey', bottom=False)
    w = 1.62; z0, z1 = 13.65, 16.55; B.box(.5, 1.4, .5, 0, 16.6, 15.1, .05, 'grey'); [B.beam((s*1.0, 15.2, z), (s*1.0, 17.5, z), .2, .2, 'grey') for s in S_ for z in (14.1,)]
    solid(B, [(-w, 17.35, z0), (w, 17.35, z0), (w, 17.35, z1), (-w, 17.35, z1), (-w, 20.2, z0), (w, 20.2, z0), (w, 20.2, z1), (-w, 20.2, z1)], [(0, 1, 2, 3), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); o = [(-w-.06, z0-.06), (w+.06, z0-.06), (w+.06, z1+.06), (-w-.06, z1+.06)]; solid(B, [(x, 20.18, z) for x, z in o]+[(x, 20.3, z) for x, z in o]+[(0, 20.62, z0-.06), (0, 20.62, z1+.06)], [(0, 1, 2, 3), (1, 2, 6, 5), (3, 0, 4, 7), (4, 8, 9, 7), (5, 6, 9, 8), (0, 1, 5, 8, 4), (2, 3, 7, 9, 6)])
    for s in S_:
        for z in (z0+.1, z1-.5): knee(B, (s*w, 17.36, z), (s*.5, 17.36, z), (s*.5, 16.4, z), .1)
        for z, v in ((z0, 19.9), (z0, 18.0)): B.tube([(s*1.5, v+.18, z), (s*1.2, v, z-2.6), (s*1.5, v-.3, z)], .035, 6, 'grey')                       # the spreaders of her aerials' trunks
        B.lathe([(.14, 0), (.14, .3), (.24, .36), (.24, .55), (0, .58)], s*.8, 20.45, 15.4, 'y', 14, 'grey')


# ---- her tower ---------------------------------------------------------------------------------------------------------------------------------------------
T0 = [(0, 36.95), (1.25, 36.85), (2.05, 36.1), (2.3, 34.9), (4.75, 30.3), (5.1, 27.6), (5.1, 23.8)]
N0 = [(0, 37.95), (1.1, 37.72), (1.92, 36.9), (2.1, 35.7), (2.1, 32.7)]
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 26; lo = fil(T0, {1: .5, 2: .8, 3: .6, 4: 1.3, 5: 1.2}); B.prism(mir(lo), S-.02, L3, 'grey', bottom=False, top=False)
    nose = [(x, z) for x, z in lo if z > 34.75]; B.prism(mir(nose+[(2.3, 33.0)]), L3-.02, 20.0, 'grey', bottom=False, top=False)
    core = [(2.3, 34.8), (2.6, 33.0), (2.6, 24.0), (2.45, 22.2)]; B.prism(mir(core), L3-.02, 20.9, 'grey', bottom=False, top=False); B.prism(mir([(2.45, 32.9), (2.6, 31.6), (2.6, 24.0), (2.45, 22.2)]), 20.8, L1, 'grey', bottom=False, top=False)
    # the first gallery: her side plate carried on up to a man's chest, aft round the back in a point; a light gun's square tub and the red flag locker outside it
    g3 = lo[:]; g3 = [(x, z) for x, z in lo if z < 34.8]; aft = [(5.1, 21.9), (1.8, 16.3)]; deck_(B, mir([(2.3, 34.8)]+g3+aft), L3, .12)
    for s in S_:
        plate_(B, sidep([(2.3, 34.8)]+g3+aft, s), L3-.1, 18.65, th=.08); rail_(B, [(s*1.8, 16.35), (0, 16.35)], L3, every=1.1) if s > 0 else rail_(B, [(0, 16.35), (-1.8, 16.35)], L3, every=1.1)
        for z in (21.4, 19.2): knee(B, (s*3.1, L3-.1, z), (s*(4.9 if z > 20 else 3.4), L3-.1, z), (s*3.1, 15.9, z))
        bx = [(5.0, 28.5), (6.35, 27.7), (6.35, 25.4), (5.0, 24.9)]; B.prism(sidep(bx, s), 16.95, 17.05, 'grey'); plate_(B, sidep(bx, s), 16.95, 18.6, th=.07); deck_(B, sidep(bx, s), L3+.02, .07)
        with B.at(T(s*5.4, 17.75, 29.35) @ RY(s*(pi/2-.12))): B.box(1.35, 1.3, .5, 0, 0, .25, .02, 'red'); [B.box(1.38, .05, .53, 0, v, .25, .01, 'red') for v in (-.2, .22)]; [B.box(.05, 1.3, .53, v, 0, .25, .01, 'red') for v in (-.66, 0, .66)]
        lamp_(B, s*3.9, L3, 31.0, s*1.3, .3); lamp_(B, s*3.35, L3, 32.3, s*1.0, .22); lamp_(B, s*4.35, L3, 20.9, s*1.6, .36); lamp_(B, s*4.9, L3+.2, 23.2, s*1.4, .2)
        fruit(B, T(s*2.62, 18.4, 30.3) @ RY(s*pi/2)); fruit(B, T(s*2.62, 18.4, 23.0) @ RY(s*pi/2)); B.door(s*2.6, L3+.06, 28.4, X_(s), .7, 1.6); [hole(B, T(s*2.62, 18.95, z) @ RY(s*pi/2), .17) for z in (31.6, 29.4, 26.4, 24.4)]
        locker_(B, s*3.4, L3, 26.2, .9, .8, .6, s*pi/2)
    B.prism(mir([(1.15, 20.7), (1.15, 18.0)]), L3-.02, 19.7, 'grey', bottom=False); B.prism(mir([(1.22, 20.75), (1.22, 17.93)]), 19.7, 19.82, 'grey'); B.door(0, L3+.05, 18.0, 'z-', .7, 1.6); rail_(B, [(1.1, 20.6), (1.1, 18.1), (-1.1, 18.1), (-1.1, 20.6)], 19.82, every=1.1)
    B.stairs((1.9, L3, 19.2), (1.9, L2, 21.3), .6)
    # the second gallery with a small round tub forward and the tall tub on its post
    g2 = fil([(2.15, 35.7), (2.75, 33.8), (3.0, 31.8), (3.0, 31.3), (3.55, 31.15), (4.0, 30.4), (3.55, 29.5), (3.0, 29.3), (3.15, 26.2), (3.2, 23.0), (2.6, 21.2), (0, 20.9)], {1: .6, 4: .4, 5: .5, 6: .4, 9: .7, 10: .6}); deck_(B, mir([(2.2, 34.8)]+[v for v in g2 if v[1] < 34.7]), L2, .1)
    for s in S_:
        plate_(B, sidep(g2, s), L2-.1, 20.85, th=.07); lower = [(x, z) for x, z in g2 if z < 34.6]
        x, z = 4.0, 24.4; B.lathe([(.35, 19.55), (1.2, 19.72), (1.42, 19.85), (1.42, 21.9), (1.52, 21.95), (1.5, 22.02), (1.36, 22.0), (1.35, 20.75), (0, 20.75)], s*x, 0, z, 'y', 48, 'grey'); B.lathe([(1.34, 20.76), (0, 20.77)], s*x, 0, z, 'y', 32, 'deck'); B.cyl(.3, 2.3, s*x, 18.5, z, 'y', 22, 0, 'grey'); B.lathe([(.5, 0), (.5, .08), (.32, .16)], s*x, L3, z, 'y', 20, 'grey')
        B.lathe([(.12, 0), (.12, .7), (.3, .8), (.3, 1.05), (.1, 1.1), (0, 1.3)], s*x, 20.77, z, 'y', 20, 'grey'); [B.beam((s*x+e, 21.9, z-.3), (s*x+e*1.2, 22.15, z+1.5), .07, .1, 'grey') for e in (-.3, .3)]; B.box(.9, .5, .7, s*x, 21.75, z-.3, .1, 'grey'); [B.tube([(s*x+e, 22.0, z+.2), (s*x+e*2.2, 22.75, z-1.4)], .035, 6, 'grey') for e in (-.25, .25)]
        # a long black glass laid across the little tub, scuttles in the wall behind
        B.tube([(s*3.6, L2, 30.4), (s*3.6, 20.9, 30.4)], .1, 10, 'grey'); [B.cyl(r, l, s*3.6, 21.1, 30.4+e, 'z', 18, .02, 'black') for r, l, e in ((.11, 2.9, 0), (.15, .7, 1.5), (.13, .5, -1.4))]; B.box(.3, .3, .5, s*3.6, 20.98, 30.2, .05, 'grey')
        for z in (31.0, 28.6, 25.4, 23.4): hole(B, T(s*2.63, 21.35, z) @ RY(s*pi/2), .18)
        B.door(s*2.6, L2+.05, 27.0, X_(s), .68, 1.6)
        knee(B, (s*3.0, L2-.1, 27.6), (s*2.6, L2-.1, 27.6), (s*2.6, 18.9, 27.6))
    # the third, a plain deep screen stepping out half-way aft
    g1 = [(2.1, 33.6), (2.6, 32.1), (2.65, 29.5), (3.1, 29.2), (3.25, 25.7)]; deck_(B, mir([(2.05, 33.7)]+g1[1:]+[(3.25, 23.4), (2.5, 21.8)]), L1, .11)
    for s in S_:
        plate_(B, sidep(g1, s), L1-.1, 23.95, th=.07); plate_(B, sidep([(3.28, 25.75), (3.28, 23.4)], s), L1-.1, 24.3, th=.07); B.box(.06, 1.5, 1.1, s*3.2, 23.2, 28.5, .02, 'grey')
        pelorus(B, s*1.9, L1, 30.2); locker_(B, s*2.5, L1, 27.6, .7, .8, .6, s*pi/2)
        for z, yw in ((31.0, 1.0), (27.2, 1.4), (26.2, 1.6)): glass_(B, s*2.85 if z < 29 else s*2.25, L1, z, s*yw)
        [B.box(.12, .1, .3, s*3.3, 24.0 if z > 25.7 else 24.35, z, .03, 'brass') for z in (27.3, 26.3, 24.4)]
    # rungs up its flat side, scuttles row by row
    for s in S_:
        rungs_(B, face_at(s, T0[3], T0[4], .42, 0), S+.3, 18.5)
        for y, k in ((18.6, 0), (16.2, 1), (14.2, 1), (11.9, 1)): hole(B, run_at(lo, .75, y) if s > 0 else flip(run_at(lo, .75, y)), .17) if k else None; [hole(B, face_at(s, T0[3], T0[4], t, y), .17) for t in ((.15, .72) if k else ())]; [hole(B, face_at(s, T0[5], T0[6], t, y-.1), .17) for t in ((.2, .78) if k and y != 16.2 else ())]; hole(B, face_at(s, T0[4], T0[5], .5, y-.05), .17) if k else None
        for y in (13.1, 15.6): B.tube([(s*x*1.001, y, z) for x, z in lo], .022, 4, 'grey')
        B.push(face_at(s, T0[4], T0[5], .3, 13.75)); B.box(2.0, .07, .7, 0, 0, .35, .02, 'grey'); B.pop()
        B.tube([face_at(s, T0[3], T0[4], .9, 11.9, .25).translation[:], (s*5.35, 12.35, 22.5)], .09, 10, 'grey')
    nosewalk(B); house(B)


def pelorus(p, x, y, z): p.lathe([(.22, 0), (.22, .06), (.12, .12), (.1, .9), (.2, 1.02), (.22, 1.14), (.12, 1.24), (0, 1.26)], x, y, z, 'y', 20, 'grey'); p.cyl(.05, .5, x, y+1.33, z, 'z', 10, .01, 'dark')
def glass_(p, x, y, z, yw):
    "a look-out's big binoculars on a stalk"
    p.lathe([(.18, 0), (.18, .05), (.06, .1), (.06, 1.2), (0, 1.2)], x, y, z, 'y', 14, 'grey'); p.push(T(x, y+1.3, z) @ RY(yw)); [(p.cyl(.07, .5, e, 0, .05, 'z', 12, .01, 'dark'), p.cyl(.09, .1, e, 0, .32, 'z', 12, .01, 'grey')) for e in (-.1, .1)]; p.box(.24, .1, .2, 0, 0, -.05, .03, 'grey'); p.pop()
def nosewalk(B):
    "the round nose: its foot rolled under, the lower bridge's square lights, a row of narrow slits over them, the open compass platform in the head of it"
    n = fil(N0, {1: .7, 2: .8, 3: .7}); f = lambda d: (lambda q: fil([(0, q[0][1])]+q[1:], {1: .7, 2: .8, 3: .7}))(out_(N0, d)); tn = fil([(0, 36.97), (1.25, 36.87), (2.05, 36.1), (2.3, 34.9), (2.3, 32.7)], {1: .7, 2: .8, 3: .7})
    b = lambda t: [(lerp(a[0], c[0], t), lerp(a[1], c[1], t)) for a, c in zip(tn, n)]; row = lambda q, y: (q, y); a0, a1 = 21.3, 22.42
    walls(B, [(b(0), 19.85), (b(.5), 19.95), (b(.85), 20.2), (b(1), 20.55), (n, a0)]); walls(B, [(n, a1), (n, 24.75), (f(.06), 24.9), (f(.06), 25.0), (f(-.05), 25.0), (f(-.06), CP)])
    L_ = sum(math.dist(a, c) for a, c in zip(n, n[1:])); cuts = [(.42, .3, 1), (.98, .3, 0), (1.58, .32, 1), (3.35, .36, 0)]                       # where the lights are along the run, half their breadth, round clear-views
    d = 0.0
    def strip(d0, d1):                                                                  # the plate between two lights, hollow behind it
        pts = [d0]+[c for c in acc if d0 < c < d1]+[d1]; V = []
        for c in pts: m = run_at(n, c, 0); V.append(m.translation)
        for s in S_:
            lo_, hi_ = [(s*v.x, a0-.01, v.z) for v in V], [(s*v.x, a1+.01, v.z) for v in V]; k = len(V); fc = [(i, i+1, k+i+1, k+i) for i in range(k-1)]; B.add(lo_+hi_, [q if s > 0 else q[::-1] for q in fc], 'grey'); c = lambda v: (v[0]*.965, v[1], v[2]-.05); B.add([c(v) for v in lo_+hi_], [q[::-1] if s > 0 else q for q in fc], 'grey')
    acc = []; t = 0
    for a, c in zip(n, n[1:]): t += math.dist(a, c); acc.append(t)
    e = 0.0
    for c, h, r in cuts: strip(e, c-h); e = c+h
    strip(e, L_)
    for c, h, r in cuts:
        for s in S_:
            m = run_at(n, c, (a0+a1)/2+.02, -.05); B.push(m if s > 0 else flip(m)); pane(B, 2*h, .78, r); [B.box(2*h+.02, .2, .07, 0, q*.5, .03, .01, 'grey') for q in S_]; B.pop()
    for c in (.35, 1.0, 1.65, 2.35, 3.1, 3.9): each(B, n, c, 23.55, lambda: (B.cube(.12, .4, .05, 0, 0, .01, 'black'), B.box(.2, .05, .12, 0, .24, .04, .01, 'grey')))
    crest(B, 0, 20.95, 37.95); B.tube([(s*x*1.003, 22.55, z+.01) for s in (1,) for x, z in n], .03, 5, 'grey'); B.tube([(-x*1.003, 22.55, z+.01) for x, z in n], .03, 5, 'grey')
    # the lower bridge behind the glass: a dark floor, wheel and table; her compass platform: teak, a deep screen, the black wind baffle round its front
    i_ = [(x*.94, z-.1) for x, z in n]; B.prism(mir(i_), 20.5, 20.56, 'deck'); B.prism(mir(i_), 22.95, 23.02, 'grey'); B.wall([(2.0, 32.75), (-2.0, 32.75)], lambda *_: 20.5, lambda *_: 24.95, .07); B.tube([(2.0, 24.95, 32.75), (-2.0, 24.95, 32.75)], .05, 6, 'grey'); B.prism(mir(i_[:-1]+[(1.95, 32.8)]), CP-.06, CP, 'wood')
    B.lathe([(.2, 0), (.2, .9), (.27, .95), (.27, 1.1), (0, 1.15)], 0, 20.56, 36.4, 'y', 18, 'brass'); B.box(1.1, .9, .6, -1.0, 21.0, 34.0, .03, 'wood')
    bf = [(x, z) for x, z in fil(out_(N0, -.42), {1: .6, 2: .6, 3: .5}) if z > 35.2]; w = [(-x, z) for x, z in bf[::-1] if x > 1e-6]+bf
    k = len(w); B.add([(x, 24.4, z) for x, z in w]+[(x*1.03, 25.25, z+.04) for x, z in w], [(i, i+1, k+i+1, k+i) for i in range(k-1)], 'dark'); B.add([(x*.98, 24.4, z-.02) for x, z in w]+[(x*1.01, 25.25, z+.02) for x, z in w], [(k+i, k+i+1, i+1, i) for i in range(k-1)], 'dark'); B.tube([(x*1.03, 25.26, z+.04) for x, z in w], .025, 5, 'grey')
    for i in range(1, k-1, max(1, k//8)): x, z = w[i]; B.beam((x, 23.9, z), (x*1.03, 25.25, z+.04), .05, .07, 'grey')
    B.lathe([(.24, 0), (.24, .06), (.16, .12), (.16, .85), (.25, .95), (.25, 1.12), (.12, 1.28), (0, 1.3)], .0, CP, 36.4, 'y', 22, 'brass'); B.box(1.3, .9, .7, .75, CP+.45, 34.6, .03, 'grey'); B.box(1.4, .05, .8, .75, CP+.93, 34.6, .02, 'wood'); B.box(.5, 1.0, .5, -1.2, CP+.5, 34.1, .04, 'grey'); [pelorus(B, s*1.45, CP, 35.6) for s in S_]
    for s in S_: [B.lathe([(.05, 0), (.05, 1.0), (.11, 1.18), (.13, 1.22), (0, 1.14)], s*x, CP, z, 'y', 14, 'brass') for x, z in ((.5, 37.0), (.8, 36.85), (1.5, 34.6))]; [B.box(.1, .1, .3, s*2.0, 25.05, z, .03, 'brass') for z in (34.9, 33.8)]; fruit(B, T(s*1.3, 23.95, 32.82)); B.box(.5, .7, .12, s*.5, 24.1, 32.85, .03, 'grey')
    # the signal lantern's bracket before her face
    for x in (-.55, .55): B.beam((x, 23.05, 37.9), (x*.8, 23.05, 40.0), .09, .09, 'grey'); B.beam((x, 22.45, 37.9), (x*.8, 23.0, 39.5), .07, .07, 'grey'); knee(B, (x, 23.05, 37.85), (x, 23.05, 38.5), (x, 22.5, 37.85))
    for y in (23.05, 24.45): B.tube([(-.44, y, 40.0), (.44, y, 40.0), (.44, y, 39.35), (-.44, y, 39.35)], .03, 5, 'rail', closed=True)
    [B.rod((x, 23.05, z), (x, 24.45, z), .028, 5, 'rail') for x in (-.44, .44) for z in (40.0, 39.35)]; B.lathe([(.18, 0), (.18, .1), (.13, .14), (.13, .5), (.17, .54), (0, .6)], 0, 23.1, 39.65, 'y', 18, 'white')


HW = [(0, 26.15), (2.55, 23.4), (2.75, 22.0), (2.3, 21.6)]
def house(B):
    "the house that looks out over it all: three flats to a side, a window in each, its roof railed; the plated walk round its back"
    o = mir(HW); B.prism(o, L1-.1, RT-.08, 'grey', bottom=False, top=False); deck_(B, o, RT, .09); [B.tube([(s*x, y, z) for x, z in HW], .025, 5, 'grey') for s in S_ for y in (24.55,)]
    for s in S_:
        for t, r in ((.3, 0), (.55, 1), (.78, 0)) if s > 0 else ((.22, 0), (.45, 0), (.74, 0)): B.push(face_at(s, HW[0], HW[1], t, 25.25)); pane(B, .56, .5, r); B.pop()
        for t in (.28, .74): B.push(face_at(s, HW[1], HW[2], t, 25.25)); pane(B, .46, .5); B.pop()
        rungs_(B, face_at(s, HW[0], HW[1], .42, 0), L1+.3, RT) if s > 0 else None; rail_(B, sidep([(0, 26.0), (2.45, 23.35), (2.62, 22.05)], s), RT, every=.85); hole(B, T(s*1.4, 24.9, 21.6) @ RY(pi), .17); fruit(B, face_at(s, HW[0], HW[1], .16, 23.9)); B.push(face_at(s, HW[0], HW[1], .25, 23.9)); B.box(.45, .4, .2, .5, -.1, .1, .03, 'grey'); B.pop()
        q = [(3.3, 23.5), (3.3, 21.4), (2.9, 20.5), (0, 20.35)]; plate_(B, sidep(q, s), 23.35, 24.85, th=.07); [B.box(.12, .1, .3, s*3.3, 24.92, z, .03, 'brass') for z in (23.0, 21.9)]
    deck_(B, mir([(3.3, 23.5), (3.3, 21.4), (2.9, 20.5)]), 23.5, .1); B.prism(mir([(2.55, 22.2), (2.4, 20.9)]), L2-.05, 23.45, 'grey', bottom=False); B.door(.8, 23.55, 21.6, 'z-', .68, 1.6); B.box(1.5, 1.2, .8, 1.0, 21.2, 20.55, .04, 'grey'); [hole(B, T(s*1.3, 22.3, 20.9) @ RY(pi), .17) for s in S_]
    # the forked trunk: two round legs leaning out to the ends of a cross beam, a doorway between them with a ladder in it
    z = 22.65
    for s in S_:
        R = lambda x, v, a, b: [(s*(x+a*math.cos(t)), v, z+b*math.sin(t)) for t in [2*pi*i/32 for i in range(32)]]
        r = [R(1.5, RT-.02, .62, .9), R(1.75, 26.6, .68, .95), R(2.5, 27.6, .85, 1.0), R(3.05, HB+.05, 1.0, 1.02), R(3.1, 28.25, 1.0, 1.02)]; B.loft(r if s > 0 else [k[::-1] for k in r], 'grey')
        B.rungs(s*.55, RT+.2, HB-.1, z+.3, 'z+', .5, .33, .1) if s > 0 else None
    B.box(3.1, .62, 1.5, 0, 28.05, z, .05, 'grey'); B.prism(mir([(3.9, z+1.0), (4.15, z+.5), (4.15, z-.9), (3.9, z-1.1)]), HB, 28.55, 'grey'); deck_(B, mir([(1.9, z+1.0), (1.9, z-1.1)]), 28.6, .08)
    rail_(B, [(-1.35, z+1.0), (1.35, z+1.0)], 28.6, every=.9); rail_(B, [(1.35, z-1.05), (-1.35, z-1.05)], 28.6, every=.9)
    for s in S_: ha_(B, s*2.85, 28.5, z, s)
    # a tall ladder mast before it with its stays
    zl = 25.15; [B.tube([(e*.24, RT, zl), (e*.14, 30.9, zl+.1)], .035, 6, 'grey') for e in S_]; [B.rod((-.24+.1*i/16, RT+.3*i+.1, zl+.006*i), (.24-.1*i/16, RT+.3*i+.1, zl+.006*i), .016, 4, 'rail') for i in range(17)]; B.tube([(0, 30.8, zl+.1), (.1, 28.6, 23.6)], .03, 6, 'grey'); B.tube([(0, 30.6, zl+.1), (1.9, RT, 23.5)], .035, 6, 'grey'); B.lathe([(.1, 0), (.18, .1), (.18, .35), (0, .4)], 0, 30.85, zl+.1, 'y', 14, 'grey')
    dctower(B)
def ha_(p, x, y, z, s):
    "her high-angle director: a bowl on a short neck, a round wall with a flat-sided bay behind, glasses out of its front, long trays of wire over it"
    with p.at(T(x, y, z)):
        p.lathe([(.62, -.1), (.72, .15), (1.12, .45), (1.3, .85), (1.33, 1.6), (1.42, 1.66), (1.42, 1.8), (1.28, 1.82), (1.27, 1.35), (0, 1.3)], 0, 0, 0, 'y', 52, 'grey'); p.lathe([(1.345, 1.02), (1.345, 1.08)], 0, 0, 0, 'y', 52, 'grey')
        solid(p, [(-.95, .2, -.7), (.95, .2, -.7), (1.15, .2, -1.35), (-1.15, .2, -1.35), (-1.3, 1.75, -.3), (1.3, 1.75, -.3), (1.15, 1.75, -1.55), (-1.15, 1.75, -1.55)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        for q in S_:
            p.lathe([(.3, 0), (.3, .2), (.2, .26), (.2, .32)], q*.95, 1.05, .9, 'z', 20, 'grey'); p.cyl(.14, .22, q*.95, 1.05, 1.28, 'z', 16, .02, 'white'); p.cyl(.12, .85, q*.95, 1.05, 1.75, 'z', 16, .02, 'dark')
            p.cyl(.2, .3, q*1.25, 1.2, -1.0, 'x', 16, .02, 'grey'); p.box(.22, .5, .3, q*.5, .6, 1.12, .04, 'grey'); p.beam((q*1.0, 1.7, -.9), (q*1.15, 2.5, -.5), .06, .06, 'grey'); p.beam((q*1.0, 1.7, .5), (q*1.15, 2.5, -.3), .05, .05, 'grey')
        p.box(.8, .35, .6, 0, 1.6, .35, .05, 'grey'); p.cyl(.16, .7, .35, 1.85, .2, 'z', 14, .02, 'dark'); p.box(.5, .4, .4, -.45, 1.75, -.2, .05, 'grey'); tray(p, 0, 2.55, -.4, 2.9, 1.5)
def tray(p, x, y, z, w, d, a=.12):
    "a double tray of her gunnery set: two long frames of ribs, hung close with wire"
    with p.at(T(x, y, z) @ RX(-a)):
        for v, e in ((0, 0), (.42, -.1)):
            for c in (-d/2, 0, d/2): p.tube([(-w/2, v+(.14 if c else 0), c+e), (w/2, v+(.14 if c else 0), c+e)], .035, 5, 'rail')
            [p.box(w, .03, .16, 0, v+(.15 if c else .0), c+e, .01, 'grey') for c in (-d/2, 0, d/2)]; n = int(w/.17); [p.tube([(u, v+.16, -d/2+e), (u, v, e), (u, v+.16, d/2+e)], .028, 4, 'grey') for u in [lerp(-w/2, w/2, i/n) for i in range(n+1)]]
            [p.beam((u, v-.05, -d/2+e), (u, v-.05, d/2+e), .05, .07, 'grey') for u in (-w*.4, 0, w*.4)]
        [p.beam((u, -.05, 0), (u, .45, -.1), .05, .05, 'grey') for u in (-w*.4, 0, w*.4)]
def dctower(B):
    "her main director on its round trunk: a brim, a square body with a round back, a raked hood forward with two curved shutters, a tall box behind, the tray over all"
    z = 30.15; B.lathe([(1.62, L1), (1.62, 24.95), (1.75, 25.0), (2.0, 25.05), (2.0, 25.14), (1.7, 25.2), (1.55, 25.3), (1.5, 25.6), (0, 25.6)], 0, 0, z, 'y', 56, 'grey'); [B.lathe([(1.99, 25.145), (1.72, 25.2)], 0, 0, z, 'y', 48, 'deck')]; hole(B, T(1.2, 24.5, z+1.09) @ RY(.83), .14)
    with B.at(T(0, 25.45, z)):
        n = 12; bk = [(1.42*math.cos(t), -.35-1.35*math.sin(t)) for t in zs(0, pi, 2*n)]; o = lambda w, f, c, k=1: [(w, f-c), (w-c, f), (-w+c, f), (-w, f-c)][::-1]
        sec = lambda w, f, c: [(-w+c, f), (w-c, f), (w, f-c)]+[(x*w/1.42, q) for x, q in bk]+[(-w, f-c)]; R = lambda q, v: [(x, v, c) for x, c in q][::-1]
        B.loft([R(sec(1.25, 1.35, .3), 0), R(sec(1.42, 1.62, .35), .45), R(sec(1.42, 1.72, .35), 2.0)], 'grey')
        sec2 = lambda f: [(-1.0, f), (1.0, f), (1.34, f-.3)]+[(x*.96, q) for x, q in bk]+[(-1.34, f-.3)]; B.loft([R(sec2(1.68), 1.98), R(sec2(1.1), 2.5), R(sec2(.35), 2.86), R(sec2(.3), 2.9)], 'grey'); solid(B, [(-1.05, 2.0, 2.0), (1.05, 2.0, 2.0), (1.05, 2.28, 2.05), (-1.05, 2.28, 2.05), (-1.05, 1.95, 1.55), (1.05, 1.95, 1.55), (1.05, 2.45, 1.3), (-1.05, 2.45, 1.3)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        for q in (-.42, .22): B.tube([(q, 1.25, 1.76), (q, 1.7, 1.8), (q, 2.05, 2.06)], 1, mat='black', sq=(.17, .05)); [B.tube([(q+e, 1.2, 1.75), (q+e, 1.72, 1.82), (q+e, 2.1, 2.1), (q+e, 2.32, 2.02)], .045, 6, 'grey') for e in (-.2, .2)]
        bx = [(-.95, .3), (.95, .3), (1.2, .05)]+[(x*.86, q) for x, q in bk]+[(-1.2, .05)]; B.loft([R(bx, 2.85), R(bx, 3.38), R([(x*.96, q*.96) for x, q in bx], 3.44)], 'grey'); [B.cube(w, .22, .05, x, 3.15, .3, 'black') for x, w in ((-.6, .2), (.7, .36))]; [B.lathe([(.05, 0), (.05, .05), (0, .05)], x, v, .3, 'z', 8, 'dark') for x, v in ((-.3, 2.98), (0, 3.2), (.25, 2.95), (-.75, 2.98), (.1, 3.02))]; B.cube(.04, .1, .3, 1.24, 3.15, -.4, 'dark')
        B.box(1.0, 1.05, 1.2, 0, 1.0, -2.05, .05, 'grey'); solid(B, [(-.5, 1.5, -2.65), (.5, 1.5, -2.65), (.5, 1.5, -1.5), (-.5, 1.5, -1.5), (.5, 1.85, -1.5), (-.5, 1.85, -1.5)], [(0, 1, 2, 3), (0, 1, 4, 5), (1, 2, 4), (0, 3, 5), (2, 3, 5, 4)]); [B.tube([(s*.52, .55, -2.5), (s*.52, 1.5, -2.1)], .07, 7, 'dark') for s in S_]
        B.rungs(1.42, .2, 1.9, -.5, 'x+', .4, .3, .09); [B.beam((s*.75, 3.4, e), (s*.95, 4.05, e*.3-.2), .05, .05, 'grey') for s in S_ for e in (-.9, .1)]; tray(B, 0, 4.1, -.35, 2.6, 1.3, -.1)


# ---- her foremast: a pole and two struts, the office and the lantern on its star, the upper pole stepped abaft ------------------------------------------------
def foremast(out):
    M = P('Foremast'); out.append(M); M.crease = 28; M.tube([(0, D2, FM), (0, ST, FM)], .36, 28, 'grey'); ladder(M, 0, L3+2.6, ST-.4, FM+.36, 'z+')
    a0, a1 = (3.45, D2, 14.2), (.3, 30.3, 16.35)
    for s in S_: M.tube([(s*a0[0], a0[1], a0[2]), (s*a1[0], a1[1], a1[2])], .25, 24, 'grey'); M.lathe([(.5, 0), (.5, .1), (.28, .22)], s*a0[0], D2, a0[2], 'y', 22, 'grey')
    knee(M, (0, 22.9, FM-.4), (0, 22.9, 15.5), (0, 21.5, FM-.4), .1)
    # the web between them up to the star, two round holes through it; the little railed walk across
    for s in S_: solid(M, [(s*.34, 29.3, FM), (s*.34, 29.9, 15.75), (s*.34, ST-.3, 15.75), (s*.34, ST-.3, FM), (s*.42, 29.3, FM), (s*.42, 29.9, 15.75), (s*.42, ST-.3, 15.75), (s*.42, ST-.3, FM)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); [(M.lathe([(.3, 0), (.3, .03), (0, .03)], s*.42, y, 16.45, 'x' if s > 0 else '-x', 22, 'black'), M.ring(.32, .035, s*.44, y, 16.45, 'x', 22, 5, 'grey')) for y in (32.45, 31.45)]
    M.box(.8, 3.2, .08, 0, 31.6, 15.76, .02, 'grey'); o = [(-.75, 18.1), (.75, 18.1), (.75, 15.3), (-.75, 15.3)]; deck_(M, o, 30.75, .07); rail_(M, o, 30.75, every=1.0, closed=True); [knee(M, (s*.4, 30.7, z), (s*.74, 30.7, z), (s*.4, 30.1, z)) for s in S_ for z in (17.7, 15.7)]
    s_ = [(0, 19.4), (1.3, 19.1), (1.75, 18.0), (1.9, 16.4), (5.3, 15.5), (5.3, 15.3), (1.5, 15.2), (.9, 14.2), (0, 13.95)]; deck_(M, mir(s_), ST, .09); M.loft([[(x*.2, ST-1.05, 17+(z-17)*.25) for x, z in mir(s_)][::-1], [(x*.6 if x < 3 else x*.6, ST-.35, 17+(z-17)*.75) for x, z in mir(s_)][::-1], [(x, ST-.08, z) for x, z in mir(s_)][::-1]], 'grey', caps=False)
    for s in S_: rail_(M, sidep([(1.2, 19.05), (1.7, 18.0), (1.8, 16.3), (1.4, 15.3), (.8, 14.35), (0, 14.1)], s), ST, every=.9); lamplet(M, s*5.1, ST, 15.4); lamplet(M, s*1.5, ST+.2, 18.9); knee(M, (s*1.0, ST, 18.9), (s*1.9, ST, 18.9), (s*1.0, ST+1.5, 18.6))
    o8 = lambda r, y: [(r*math.cos(t+pi/8), y, 17.95+r*math.sin(t+pi/8)) for t in [-k*pi/4 for k in range(8)]]; M.loft([o8(1.18, ST), o8(1.18, 36.15), o8(1.1, 36.5)], 'grey'); M.door(1.09, ST+.05, 17.95, 'x+', .6, 1.6); [M.cube(.05, .3, .1, s*1.1, 35.8, 18.2, 'dark') for s in S_]
    M.lathe([(1.15, 36.1), (1.72, 36.3), (1.72, 36.42), (1.25, 36.44), (1.25, 36.85), (1.2, 36.9), (1.2, 38.25), (1.34, 38.3), (1.34, 38.4), (.5, 38.62), (0, 38.64)], 0, 0, 17.95, 'y', 52, 'grey')
    for i in range(18): a = 2*pi*i/18; M.push(T(0, 0, 17.95) @ RY(a)); M.box(.2, 1.4, .08, 0, 37.58, 1.28, .02, 'grey'); M.cube(.2, 1.3, .02, .22, 37.58, 1.215, 'dark'); M.pop()
    [M.rod((1.68*math.cos(a), 36.4, 17.95+1.68*math.sin(a)), (1.68*math.cos(a), 37.35, 17.95+1.68*math.sin(a)), .022, 4, 'rail') for a in [2*pi*i/12 for i in range(12)]]; [M.ring(1.68, .02, 0, y, 17.95, 'y', 40, 4, 'rail') for y in (36.9, 37.35)]; [knee(M, (s*1.1, 36.3, 17.95+e), (s*1.68, 36.3, 17.95+e), (s*1.1, 35.6, 17.95+e)) for s in S_ for e in (-.5, .5)]
    # the upper pole, the lamps' bracket on it, the yard, the crow's nest and the gaff, her air warning aerials at the truck
    zt = 16.2; M.tube([(0, ST, zt), (0, 38.6, zt), (0, 44.9, zt)], .24, 20, 'grey'); ladder(M, 0, ST+.3, 42.6, zt-.24, 'z-')
    for s in S_: M.tube([(0, 40.15, zt), (s*1.9, 39.85, zt), (0, 39.3, zt)], .045, 7, 'grey'); lamplet(M, s*2.0, 39.5, zt)
    yard_(M, 41.95, zt+.3, 4.9, .13); [M.tube([(s*3.4, 42.1, zt+.3), (s*5.95, 42.1, zt+.3)], .05, 7, 'grey') for s in S_]; [M.rod((s*5.95, 41.2, zt+.3), (s*5.95, 43.0, zt+.3), .025, 5, 'rail') for s in S_]
    nest(M, zt, 42.75, 1.15); M.tube([(0, 42.9, zt-1.3), (0, 44.2, zt-3.9)], .055, 8, 'grey'); M.rod((0, 44.2, zt-3.9), (0, 44.6, zt-.2), .012, 4, 'rail'); M.cyl(.16, 1.2, 0, 44.3, zt-.5, 'y', 14, .02, 'grey')
    pole(M, (0, 44.0, zt-.55), (0, 50.6, zt-.55), lambda y: .06); aerial_(M, zt-.55, 48.4, 50.3)
def lamplet(M, x, y, z): M.lathe([(.16, 0), (.16, .06), (.09, .1), (.09, .55), (.17, .6), (.17, .66), (0, .7)], x, y, z, 'y', 14, 'white'); [M.rod((x+a, y, z+b), (x+a, y+.66, z+b), .012, 4, 'rail') for a, b in ((.15, 0), (-.15, 0), (0, .15), (0, -.15))]
def nest(M, zt, y, h):
    o = mir([(.55, zt+.35), (.75, zt-.3), (.7, zt-1.3), (.35, zt-1.5)]); M.loft([[(x*.4, y-.65, zt-.2+(c-zt+.2)*.35) for x, c in o][::-1], [(x, y, c) for x, c in o][::-1]], 'grey'); [M.tube(at_(o, y+h*k/3), .025, 5, 'rail', closed=True) for k in (1, 2, 3)]; [M.rod((x, y, c), (x, y+h, c), .025, 5, 'rail') for x, c in o]; lamplet(M, .45, y+.05, zt-1.0); lamplet(M, -.9, y+.1, zt+.2)


# ---- her two funnels ----------------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 30
    for k, (z, l) in enumerate(FU):
        O = lambda d, v, n=64: [(x, v, c) for x, c in oval_(2.08+d, l+d, z, .0, n)]; n = 64; b = D2 if k == 0 else BD
        B.loft([O(.0, b-.05), O(0, FT-.85), O(.0, FT-.5)], 'grey', caps=False); B.loft([O(.004, FT-1.0), O(.02, FT-.38)], 'dark', caps=False)
        # the cap: a broad flat lip standing out, a dark well with its cross plates in it, the cage of hoops over
        B.loft([O(.01, FT-.42), O(.34, FT-.16), O(.36, FT-.06), O(.3, FT), O(.1, FT+.1), O(-.1, FT+.1), O(-.14, FT-.3), O(-.16, FT-2.6), O(-.06, FT-2.6), O(.01, FT-.42)], 'dark', caps=False); B.add(O(-.15, FT-2.5), [tuple(range(n))[::-1]], 'black')
        for e in (-.9, 0, .9): B.box(.07, 2.2, l*1.65 if e == 0 else l*1.45, e, FT-1.3, z, .01, 'dark')
        for e in (-.5, 0, .5): B.box(3.3, 2.2, .07, 0, FT-1.3, z+e*l, .01, 'dark')
        C = lambda s_, v: [(x*s_, v, z+(c-z)*s_) for x, _, c in O(-.05, 0)]; [B.tube(C(c_, FT+v_), .035, 5, 'dark', closed=True) for c_, v_ in ((.98, .38), (.83, .57), (.66, .72), (.4, .83))]; q0, q1, q2 = C(1, FT+.1), C(.98, FT+.38), C(.66, FT+.72)
        for i in range(0, n, 4): B.tube([q0[i], q1[i], q2[i]], .022, 4, 'dark'); B.rod(q2[i], (0, FT+.86, z+(q2[i][2]-z)*.62), .022, 4, 'dark')
        B.rod((0, FT+.86, z-l*.45), (0, FT+.86, z+l*.45), .03, 5, 'dark')
        for v in (22.4, 17.95): B.tube(O(.015, v), .03, 5, 'grey', closed=True)
        for s in S_:
            c = z-l*.55; x = 2.08*math.sqrt(1-.55**2)+.02; B.push(T(s*(x+.02), FT-1.35, c) @ RY(s*(pi/2+.33))); B.lathe([(.24, 0), (.24, .06), (.17, .07), (.17, .02), (0, .02)], 0, 0, 0, 'z', 20, 'dark'); B.pop()
        for s in S_:
            a = .62; x, c = 2.08*math.cos(a), l*math.sin(a)
            for f_ in (1,): B.push(T(s*(x+.02), 0, z+c) @ RY(s*(pi/2-math.atan2(math.sin(a)*2.08, math.cos(a)*l)))); B.rungs(0, b+3.2, FT-.7, 0, 'z+', .4, .32, .13); B.pop()
        # the long pointed brackets for her aerials fore and aft under the lip
        for e, r in ((1, 2.0), (-1, .9)) if k == 0 else ((1, .9), (-1, .9)):
            p0 = z+e*l; solid(B, [(-.2, FT-.75, p0-.1*e), (.2, FT-.75, p0-.1*e), (0, FT-.72, p0+e*r), (-.2, FT-1.15 if r > 1 else FT-.95, p0-.1*e), (.2, FT-1.15 if r > 1 else FT-.95, p0-.1*e), (0, FT-.8, p0+e*r)], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)])
    z, l = FU[0]; f0 = z+l
    # pipes up the front of the first, its siren walk with the horns; tall thin pipes standing out of its cap
    for x, h in ((-.55, 25.2), (.0, 22.6), (.55, 25.2)): c = z+l*math.sqrt(1-(x/2.08)**2)+.14; B.tube([(x, D2, c), (x, h, c)], .13, 12, 'grey')
    o = fil([(1.95, 7.0), (1.75, 8.3), (.9, 9.5), (0, 9.7)], {1: .5, 2: .5}); q = o+[(-x, c) for x, c in o[-2::-1]]; i_ = [(x, c) for x, c in [(1.75, 7.0), (1.2, 7.8), (.0, 8.4), (-1.2, 7.8), (-1.75, 7.0)]]; deck_(B, q+i_[::-1], 22.0, .08); rail_(B, q, 22.0, every=.8); [knee(B, (s*a, 21.95, c), (s*b_, 21.95, d), (s*a, 21.0, c)) for s in S_ for a, c, b_, d in ((1.0, 8.0, 1.2, 9.2), (1.75, 7.1, 1.95, 7.3))]
    for x, y in ((-.3, 23.4), (.3, 23.9)): B.tube([(x, 22.0, 9.1), (x, y, 9.1)], .07, 9, 'grey'); B.lathe([(.07, 0), (.1, .25), (.24, .7), (.2, .72), (.05, .3)], x, y, 9.1, 'z', 18, 'brass' if x > 0 else 'grey'); B.box(.3, .3, .3, x, y, 9.05, .05, 'grey')
    for s in S_: B.tube([(s*1.9, 18.0, 8.4), (s*2.3, 20.6, 9.3), (s*1.3, 21.5, 9.3), (s*.5, 21.6, 8.7)], .045, 7, 'grey')
    for x, c, h, r in ((.3, 7.3, 27.35, .16), (-.35, 7.0, 27.3, .16), (.0, 6.1, 27.7, .07), (.1, 4.6, 27.4, .5), (-.5, 5.2, 27.1, .12)): B.tube([(x, FT-2.0, c), (x, h, c)], r, 18, 'dark'); B.lathe([(r*.85, 0), (0, .01)], x, h-.05, c, 'y', 16, 'black')


# ---- between her funnels: the pom-poms in their sponsons, the houses and light guns ---------------------------------------------------------------------------
def block(out):
    B = P('Midships'); out.append(B); B.crease = 26
    w = [(1.6, .7), (4.8, .7), (4.8, -4.0), (6.6, -4.6), (6.6, -20.2)]; B.prism(mir(w), lambda x, z: on(x, z)-.06, D3-.1, 'grey', bottom=False, top=False); B.prism(mir([(1.6, .7), (4.8, .7), (4.8, -4.0), (5.6, -5.0), (5.6, -14.4)]), D3-.12, BD-.1, 'grey', bottom=False, top=False)
    lob = [(4.0, -4.6)]+[(5.05+1.75*math.sin(t), -7.7+1.95*math.cos(t)) for t in zs(-.1, 2.35, 12)]+[(5.15+1.95*math.sin(t), -13.0+1.9*math.cos(t)) for t in zs(.75, pi/2, 6)]+[(7.1, -19.0), (6.75, -20.35)]
    B.prism(mir([(6.6, -14.35), (6.6, -20.2)]), D3-.09, BD-.1, 'grey', bottom=False, top=False); deck_(B, mir([(6.55, -4.7), (6.55, -14.4)]), D3-.01, .08); deck_(B, mir(lob), BD, .12); md = [(4.9, -4.1), (6.9, -4.4), (7.6, -5.6), (7.6, -7.4), (8.15, -8.4), (8.15, -12.0), (7.3, -13.2), (7.0, -14.6), (5.5, -14.6)]
    deck_(B, mir([(4.88, .62), (4.88, -4.4)]), BD-.01, .1)
    for s in S_:
        deck_(B, sidep(md, s), D3, .11); rail_(B, sidep(md[1:-1], s), D3, every=1.2); rail_(B, sidep(lob[1:-1], s), BD, every=1.3)
        for x, z in ((7.3, -5.9), (7.8, -11.8), (7.8, -9.0), (7.0, -13.6)): knee(B, (s*6.6, D3-.1, z), (s*(x-.1), D3-.1, z), (s*6.6, D3-1.2, z))
        for z in (-7.2, -10.4, -13.6): hole(B, T(s*6.62, 12.1, z) @ RY(s*pi/2), .18)
        for z in (-5.2, -8.3, -11.2): hole(B, T(s*6.62, 10.9, z-.6) @ RY(s*pi/2), .17)
        B.door(s*6.6, S+.06, -13.9, X_(s), .7, 1.55); B.push(T(s*5.62, 0, -10.0) @ RY(s*pi/2)); B.rungs(0, D3+.2, BD, 0, 'z+', .5, .33, .12); B.pop(); fruit(B, T(s*5.62, 14.2, -14.2) @ RY(s*pi/2)); B.push(T(s*5.62, 14.0, -12.7) @ RY(s*pi/2)); B.box(.9, .9, .5, 0, 0, .25, .03, 'grey'); B.pop()
        for x, z, v in ((7.3, -10.8, D3), (6.1, -13.0, BD)): B.lathe([(.62, 0), (.62, .12), (.5, .2), (0, .2)], s*x, v, z, 'y', 26, 'grey')
        for z in (-9.0, -10.2, -14.4, -15.4, -16.4): box_(B, s*5.9, BD, z, .6, .75, .8)
        locker_(B, s*7.0, D3, -5.6, .9, .9, .8, s*.5); locker_(B, s*7.6, D3, -12.3, .7, .8, .7, s*pi/2)
        # the sponson of her pom-pom: a boat of plate on a round trunk, rolled under to it
        q = fil([(4.9, 1.6), (7.3, 1.05), (8.8, .0), (8.8, -4.1), (7.3, -5.45), (4.9, -6.0)], {1: .9, 2: .6, 3: .6, 4: .9}); cx, cz = 7.1, -2.3; y0, y1 = 15.2, 16.25; RR = lambda k, v, j=1.0: [(s*lerp(cx, x, k), v, lerp(cz, z, k*j)) for x, z in q+[(4.9, -4.0), (4.9, 0)]]
        rs = [RR(.55, 14.45), RR(.82, 14.62), RR(.97, 15.0), RR(1, 15.3)]; B.loft([r[::-1] for r in rs] if s > 0 else rs, 'grey'); B.prism([(x, z) for x, _, z in RR(.56, 0)], 14.42, 14.52, 'grey'); deck_(B, sidep(q+[(4.9, -4.0), (4.9, 0)], s), y0+.12, .06)
        tp = lambda x, z: y1+.35*min(1, max(0, (abs(z-cz)-2.3)/1.4)); B.wall(sidep(q, s), lambda *_: 15.1, tp, .07); B.tube([(x, tp(x, z), z) for x, z in sidep(q, s)], .05, 6, 'grey')
        B.lathe([(.98, S), (.98, 14.0), (1.25, 14.35), (1.9, 14.55), (.9, 14.55)], s*cx, 0, cz, 'y', 48, 'grey'); B.lathe([(1.1, S), (1.1, S+.16), (1.0, S+.22)], s*cx, 0, cz, 'y', 40, 'grey'); B.door(s*cx, S+.1, cz+.97, 'z+', .6, 1.5); B.tube([(s*(cx+.75), S, cz+.75), (s*(cx+.75), 14.3, cz+.75)], .06, 8, 'grey')
        B.lathe([(1.5, 0), (1.5, .6), (0, .6)], s*cx, y0+.12, cz, 'y', 44, 'grey')
        locker_(B, s*5.5, S, -3.3, .9, 1.0, .9, s*pi/2); vent_(B, s*5.6, S, -.6, .28, 1.0)
    # the house abaft the fore funnel, a gun on its roof; the boats' store before the after one under its pitched roof
    o = [(2.0, .1), (2.0, -2.9)]; B.prism(mir(o), BD-.02, 17.35, 'grey', bottom=False, top=False); deck_(B, mir(o), 17.42, .09); rail_(B, [(1.9, 0), (1.9, -2.8), (-1.9, -2.8), (-1.9, 0)], 17.42, every=1.0, closed=True); B.stairs((1.5, BD, -4.2), (1.5, 17.42, -3.0), .55); fruit(B, T(2.02, 16.3, -2.3) @ RY(pi/2)); [B.door(s*2.0, BD+.06, -1.0, X_(s), .66, 1.55) for s in S_]; B.lathe([(.62, 0), (.62, .1), (0, .1)], 0, 17.42, -1.4, 'y', 24, 'grey')
    w = 2.0; z0, z1 = -7.5, -4.6; solid(B, [(-w, BD, z0), (w, BD, z0), (w, BD, z1), (-w, BD, z1), (-w, 17.0, z0), (w, 17.0, z0), (w, 17.0, z1), (-w, 17.0, z1)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); w += .15; z0 -= .15; z1 += .15
    solid(B, [(-w, 16.85, z0), (w, 16.85, z0), (w, 16.85, z1), (-w, 16.85, z1), (-w, 17.05, z0), (w, 17.05, z0), (w, 17.05, z1), (-w, 17.05, z1), (0, 17.75, z0), (0, 17.75, z1)], [(0, 1, 2, 3), (1, 2, 6, 5), (3, 0, 4, 7), (4, 8, 9, 7), (5, 6, 9, 8), (0, 1, 5, 8, 4), (2, 3, 7, 9, 6)])
    # the wall that looks out over her waist: doors, lights, the brackets that carry the boat athwart her
    y = on(0, -20)
    for s in S_: B.door(s*2.6, 8.55, -20.2, 'z-', .7, 1.6); [hole(B, T(s*x, v, -20.2) @ RY(pi), .17) for x, v in ((1.3, 10.6), (4.4, 10.6), (3.0, 13.6), (5.0, 13.6), (1.0, 13.6))]; B.beam((s*2.3, BD-.1, -19.9), (s*2.3, BD-.1, -22.0), .18, .24, 'grey'); knee(B, (s*2.3, BD-.2, -20.2), (s*2.3, BD-.2, -21.9), (s*2.3, BD-1.9, -20.2), .09)
    # the steel deck of the waist, under her boats from side to side
    deck_(B, mir([(13.35, -19.0), (13.35, -29.9), (11.6, -30.95)]), 8.5, .12); B.wall([(11.5, -30.9), (-11.5, -30.9)], lambda x, z: on(x, z)-.05, lambda *_: 8.45, .07); [B.beam((x, on(5, -25), z), (x, 8.4, z), .2, .2, 'grey') for x in (-9, -4.5, 0, 4.5, 9) for z in (-22, -26)]
    [rail_(B, [(s*10.2, -30.85), (s*6.6, -30.85)], 8.5, every=1.3) for s in S_]


# ---- her boats and cranes ------------------------------------------------------------------------------------------------------------------------------------
def barge(p, x, y, z, L_, W_, H_, yaw=0.0, wheel=True):
    """one of her power boats: grey below, a teak rail, white cabins with square lights fore and aft of an open well, a white box over the engine"""
    n, m = 30, 8; B = W_/2
    def at(t, u): k = max(0, t); j = max(0, -t); return B*(1-.98*k**2.7)*(1-.16*j**2)*(math.sin(pi/2*min(1, 1.1*u))**.55 if u else .04), lerp(.5*k**4*H_, H_*(1+.26*k*k), u), t*L_/2-.06*L_*(1-u)*k**3
    with p.at(T(x, y, z) @ RY(yaw)):
        R = [[at(-1+2*i/n, j/m) for j in range(m+1)] for i in range(n+1)]; w = m+1; V = [q for r in R for q in r]
        for s in S_:
            p.add([(s*a, b, c) for a, b, c in V], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(m)], 'grey'); p.tube([(s*(r[-1][0]+.01), r[-1][1], r[-1][2]) for r in R], .06, 6, 'lino'); p.tube([(s*(r[-2][0]+.012), r[-2][1], r[-2][2]) for r in R], .018, 4, 'brass')
        p.add(list(R[0])+[(-a, b, c) for a, b, c in R[0]], [(j, j+1, w+j+1, w+j) for j in range(m)], 'grey'); hw = lambda t: at(t, 1)[0]; hh = lambda t: at(t, 1)[1]
        p.add([(s*hw(t)*.985, hh(t)-.03, t*L_/2) for t in zs(-1, .985, 30) for s in S_], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(30)], 'wood')
        def cabin(a, b, h, k=.8, rk=.25, lights=3, rb=.1):
            ts = zs(a, b, 8); o = lambda q, v, da, db: [(hw(t)*q, v(t), lerp(a*L_/2+da, b*L_/2-db, i/8)) for i, t in enumerate(ts)]+[(-hw(t)*q, v(t), lerp(a*L_/2+da, b*L_/2-db, i/8)) for i, t in reversed(list(enumerate(ts)))]
            p.loft([o(k, lambda t: hh(t)-.05, 0, 0), o(k*.95, lambda t: hh(a)+h*.84, rb, rk), o(k*.86, lambda t: hh(a)+h, rb+.12, rk+.25), o(k*.4, lambda t: hh(a)+h+.07, rb+.2, rk+.5)], 'white')
            for s in S_:
                for i in range(lights): t = lerp(a, b, (i+.7)/(lights+.4)); d = .02; p.push(T(s*(hw(t)*(k*.972)+d), hh(t)+h*.5, t*L_/2) @ RY(s*(pi/2-math.atan2(hw(t-.02)-hw(t+.02), .02*L_)))); p.cube(.52, h*.3, .03, 0, 0, .0, 'glass'); p.box(.58, .03, .05, 0, h*.17, 0, .008, 'white'); p.pop()
                p.tube([(s*hw(t)*(k*.9), hh(a)+h+.07, t*L_/2) for t in zs(a+.03, b-.06, 5)], .018, 4, 'brass')
        cabin(-.8, -.2, 1.0, .88, .1, 5); cabin(.15, .74, .8, .88, .7, 4, .2); cabin(-.18, .0, 1.2, .9, .15, 1)
        c = .08*L_/2; p.box(hw(0)*1.5, .5, .06, 0, hh(0)+.32, .15*L_/2, .02, 'wood'); p.cube(hw(.08)*1.45, .05, .14*L_/2, 0, hh(0)+.0, c, 'wood'); [p.box(.06, .55, .15*L_/2, s*hw(.08)*.78, hh(0)+.25, c, .02, 'wood') for s in S_]; p.tube([(hw(.15)*.7*math.cos(a), hh(0)+.3+.62*math.sin(a), .15*L_/2) for a in zs(0, pi, 10)], .05, 6, 'white')
        if wheel: solid(p, [(-hw(-.1)*.55, hh(0)+1.1, -.19*L_/2), (hw(-.1)*.55, hh(0)+1.1, -.19*L_/2), (hw(-.1)*.5, hh(0)+1.1, -.02*L_/2), (-hw(-.1)*.5, hh(0)+1.1, -.02*L_/2), (-hw(-.1)*.5, hh(0)+1.85, -.17*L_/2), (hw(-.1)*.5, hh(0)+1.85, -.17*L_/2), (hw(-.1)*.44, hh(0)+1.85, -.06*L_/2), (-hw(-.1)*.44, hh(0)+1.85, -.06*L_/2)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 'white'); p.box(hw(-.1)*.95, .28, .05, 0, hh(0)+1.95, -.17*L_/2, .02, 'wood'); [p.box(.05, .28, .1*L_/2, s*hw(-.1)*.47, hh(0)+1.95, -.115*L_/2, .02, 'wood') for s in S_]
        for t in (-.55, .05): p.lathe([(.05, 0), (.05, .22), (.12, .3), (.12, .4), (0, .42)], .3, hh(t)+.95, t*L_/2, 'y', 12, 'white')
        p.ring(.3, .065, 0, hh(.45)+.78, .42*L_/2, 'y', 20, 7, 'red'); [p.tube([(s*hw(t)*.9, hh(t)+.28, t*L_/2) for t in zs(.74, .94, 4)], .018, 4, 'brass') for s in S_]; p.lathe([(.06, 0), (.06, .3), (.13, .36), (0, .4)], 0, hh(.9), .9*L_/2, 'y', 10, 'brass')
        p.box(1.0, .1, .3, 0, hh(-.85)+.3, (-.84)*L_/2, .03, 'wood'); p.cube(.05, .8, .6, 0, -.1, -.9*L_/2+.1, 'grey')
def skid(p, x, z, yaw, L_, W_, y0, y1, H_):
    "two tall trestles under a boat, arms up to her bilges"
    with p.at(T(x, 0, z) @ RY(yaw)):
        for e in (-.27, .25): p.box(W_*.95, .22, .24, 0, y1-.02, e*L_, .02, 'grey'); [p.beam((q*W_*.4, y0, e*L_), (q*W_*.4, y1, e*L_), .15, .15, 'grey') for q in S_]; [p.beam((q*W_*.42, y1-.05, e*L_), (q*W_*.52, y1+H_*.6, e*L_), .1, .14, 'grey') for q in S_]; p.beam((-W_*.4, y0+.1, e*L_), (W_*.4, y1-.15, e*L_), .07, .07, 'grey') if y1-y0 > 1 else None
def boats(out):
    B = P('Boats'); out.append(B); B.crease = 32; W = 8.5
    for s in S_:
        x, z = s*3.9, -12.2; barge(B, x, BD+.42, z, 13.7, 2.9, 1.45, s*.03); skid(B, x, z, s*.03, 13.7, 2.9, BD, BD+.42, 1.45)
        x, z = s*11.6, -8.9; k = 10.7; shallop(B, x, k, z, 9.7, 2.15, .95, 0, 'cutter')                                  # the whaler griped in over her open side
        for e in (-3.3, 3.3): B.tube([(s*10.6, S, z+e), (s*10.6, S+.5, z+e), (s*11.0, k+.02, z+e), (s*12.2, k+.1, z+e)], .09, 9, 'grey'); B.tube([(s*12.45, k+.75, z+e), (s*12.2, k+.1, z+e)], .07, 8, 'grey'); B.box(1.3, .16, .2, s*11.55, k+.0, z+e, .03, 'grey')
    barge(B, .0, BD+.25, -21.75, 8.6, 2.5, 1.35, pi/2, False); [B.box(.2, .3, 2.0, s*2.3, BD+.12, -21.6, .03, 'grey') for s in S_]                                           # one athwart her over the edge of her boat deck
    for x, z, l, w, h, yw, kd, k in ((-1.9, -27.3, 13.6, 3.1, 1.5, -.03, 'b', 11.15), (2.2, -26.2, 10.4, 2.5, 1.25, .03, 'b', 10.95), (7.0, -25.4, 9.8, 2.4, 1.1, -.03, 'canvas', 10.75), (4.75, -26.3, 9.6, 2.2, 1.0, 0, 'cutter', 10.75), (-5.9, -26.3, 9.6, 2.3, 1.05, .03, 'cutter', 10.75)):
        barge(B, x, k, z, l, w, h, yw, x < 0) if kd == 'b' else shallop(B, x, k, z, l, w, h, yw, kd); skid(B, x, z, yw, l, w, W, k, h)
def cranes(out):
    for s, nm in ((1, 'Port'), (-1, 'Starboard')):
        C = P(f'Crane_{nm}'); out.append(C); C.crease = 28; x, z, v = s*11.95, -17.05, 11.0; C.lathe([(1.9, v-.06), (2.25, v), (2.25, v+.12), (0, v+.12)], x, 0, z, 'y', 48, 'grey'); C.lathe([(2.24, v+.5), (2.3, v+.5), (2.3, v+.58), (2.24, v+.58)], x, 0, z, 'y', 44, 'grey'); rail_(C, [(x+2.2*math.sin(t), z+2.2*math.cos(t)) for t in zs(0, 2*pi, 28)], v+.12, h=1.05, every=1.15); C.lathe([(1.5, v+.1), (1.5, v+.4), (1.3, v+.5), (0, v+.5)], x, 0, z, 'y', 40, 'grey')
        # the frame: two uprights and two long rakers to the sheaves at its head, the winch house and the man's cab between them
        hd, pv = Vector((x+s*.35, 17.75, -15.35)), Vector((x+s*.1, 14.3, -18.75))
        for e in (-.62, .62):
            E = Vector((e, 0, 0)); C.beam((x+e, v+.4, -15.5), tuple(hd+E), .24, .3, 'grey'); C.beam(tuple(hd+E), (x+e, v+.4, -18.7), .26, .36, 'grey'); C.beam((x+e, v+.45, -15.5), (x+e*1.0, 14.2, -18.0), .12, .14, 'grey'); C.beam((x+e, 13.2, -15.45), (x+e, 13.2, -17.1), .1, .14, 'grey')
            C.beam((x+e*1.2, 12.7, -18.6), tuple(pv+E), .22, .3, 'grey')
        C.cyl(.16, 1.7, hd.x, hd.y+.05, hd.z, 'x', 16, .02, 'grey'); [C.lathe([(.44, -.08), (.55, -.07), (.55, .07), (.44, .08), (.44, -.08)], hd.x+e, hd.y+.05, hd.z, 'x', 30, 'grey') for e in (-.3, 0, .3)]; [C.box(.06, 1.0, .1, hd.x+e, hd.y+.05, hd.z, .01, 'grey') for e in (-.3, 0, .3)]; [C.box(.06, .1, 1.0, hd.x+e, hd.y+.05, hd.z, .01, 'grey') for e in (-.3, 0, .3)]
        C.box(1.0, 2.3, 1.1, x, 12.6, -16.2, .05, 'grey'); C.box(.8, .5, .06, x, 13.2, -16.78, .02, 'glass'); C.cyl(.42, 1.0, x, 12.1, -17.6, 'x', 26, .03, 'dark'); [C.lathe([(0, -.04), (.56, -.04), (.56, .04), (0, .04)], x+e, 12.1, -17.6, 'x', 26, 'grey') for e in (-.52, .52)]; C.lathe([(0, -.5), (.35, -.5), (.35, .5), (0, .5)], x, 14.6, -16.1, 'x', 20, 'grey')
        for e in (-.5, .5): C.lathe([(.76, -.09), (.9, -.08), (.9, .08), (.76, .09), (.76, -.09)], pv.x+e*.6, pv.y, pv.z, 'x', 36, 'grey'); C.lathe([(0, -.1), (.22, -.1), (.22, .1), (0, .1)], pv.x+e*.6, pv.y, pv.z, 'x', 18, 'grey'); [C.beam((pv.x+e*.6, pv.y-.8*math.cos(a), pv.z-.8*math.sin(a)), (pv.x+e*.6, pv.y+.8*math.cos(a), pv.z+.8*math.sin(a)), .1, .13, 'grey') for a in (0, pi/3, 2*pi/3)]
        # the jib: a lattice up to its knee and down again, resting over her boats
        kn, tp = Vector((s*9.0, 17.75, -28.75)), Vector((s*7.6, 11.95, -37.4)); dp = lambda t: .28+1.05*(t/.57 if t < .57 else 1-(t-.57)/.43)**.8 if 0 < t < 1 else .28; wd = lambda t: .32+.22*math.sin(pi*t)
        cen = lambda t: pv+(kn-pv)*(t/.57) if t < .57 else kn+(tp-kn)*((t-.57)/.43); N = 15; ts = zs(0, .57, 8)+zs(.57, 1, 7)[1:]
        up = lambda t: Vector((0, 1, -.0)); K = lambda t, q, e: tuple(cen(t)+Vector((q*wd(t), (dp(t) if e > 0 else 0)-.25, 0)))
        for q in S_:
            for e in S_: C.tube([K(t, q, e) for t in ts], 1, mat='grey', sq=(.13, .16))
            for i, (a, b) in enumerate(zip(ts, ts[1:])): C.beam(K(b, q, -1), K(b, q, 1), .075, .075, 'grey'); C.beam(K(a, q, -1 if i % 2 else 1), K(b, q, 1 if i % 2 else -1), .07, .07, 'grey')
            C.beam(K(.57, q, -1), tuple(Vector(K(.57, q, 1))+Vector((0, .5, 0))), .17, .2, 'grey'); C.rod(tuple(hd+Vector((q*.2, .5, 0))), tuple(Vector(K(.57, q*.6, 1))+Vector((0, .5, 0))), .018, 4, 'rail'); C.rod(tuple(Vector(K(.57, q*.6, 1))+Vector((0, .5, 0))), tuple(tp+Vector((q*.12, .35, .2))), .018, 4, 'rail')
        for i, (a, b) in enumerate(zip(ts, ts[1:])): [C.beam(K(b, 1, e), K(b, -1, e), .07, .07, 'grey') for e in S_]; C.beam(K(a, 1 if i % 2 else -1, 1), K(b, -1 if i % 2 else 1, 1), .055, .055, 'grey')
        C.lathe([(0, -.12), (.38, -.12), (.38, .12), (0, .12)], tp.x, tp.y, tp.z, 'x', 26, 'grey'); C.lathe([(0, -.2), (.3, -.2), (.3, .2), (0, .2)], kn.x, kn.y+1.5, kn.z, 'x', 22, 'grey'); C.rod((tp.x, tp.y-.3, tp.z), (tp.x, tp.y-.75, tp.z), .03, 6, 'dark')
        for e in (-.55, .55): C.beam((tp.x+e, S, tp.z+.1), (tp.x+e*.55, tp.y-.3, tp.z+.1), .12, .12, 'grey')                                   # the crutch it lies in
        C.beam((tp.x-.5, S+.9, tp.z+.1), (tp.x+.5, S+.9, tp.z+.1), .08, .08, 'grey'); C.beam((tp.x-.4, tp.y-.33, tp.z+.1), (tp.x+.4, tp.y-.33, tp.z+.1), .14, .14, 'grey')


# ---- her after superstructure --------------------------------------------------------------------------------------------------------------------------------
AF = [(5.75, -35.9), (5.75, -54.0), (4.2, -55.4)]
def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; f = lambda q: [(q[0][0], q[0][1])]+q[1:]; B.prism(mir(AF), S-.02, AD_-.08, 'grey', bottom=False, top=False); deck_(B, mir(AF), AD_, .09)
    for s in S_:
        for a, b in ((5.65, -38.7), (5.65, -43.0)), ((5.65, -43.0), (5.65, -53.9)), ((5.65, -53.9), (4.2, -55.3)): rail_(B, [(s*a[0] if isinstance(a, tuple) else s*a, a[1]), (s*b[0], b[1])], AD_, every=1.4)
        for x0, z0, z1 in ((6.6, -41.9, -44.7), (6.6, -47.8, -50.0), (6.6, -51.0, -53.2)): o = [(5.7, z0+.5), (x0, z0), (x0, z1), (5.7, z1-.5)]; deck_(B, sidep(o, s), AD_+.005, .09); rail_(B, sidep(o, s), AD_, every=1.0); [knee(B, (s*5.75, AD_-.1, z), (s*(x0-.1), AD_-.1, z), (s*5.75, AD_-1.0, z)) for z in (z0-.3, z1+.3)]
        for z in (-37.6, -41.0, -45.4, -48.6, -51.6): hole(B, T(s*5.77, 11.9, z) @ RY(s*pi/2), .17)
        for z in (-39.6, -43.4, -47.0, -50.4): hole(B, T(s*5.77, 11.0, z) @ RY(s*pi/2), .16) if z != -43.4 else B.door(s*5.75, S+.06, z, X_(s), .68, 1.55)
        B.push(T(s*5.78, 0, -45.9) @ RY(s*pi/2)); B.rungs(0, S+.2, AD_+.9, 0, 'z+', .48, .33, .14); B.pop(); B.ring(.26, .045, s*5.84, 11.35, -42.3, 'x', 18, 6, 'canvas'); raft_(B, T(s*5.78, 12.6, -38.3) @ RY(s*pi/2), 2.1, 1.25)
        # her after high-angle directors on round posts at its fore corners
        x, z = s*3.3, -37.4; B.lathe([(.85, AD_), (.85, 15.95), (1.0, 16.05), (1.0, 16.3), (.7, 16.45)], x, 0, z, 'y', 40, 'grey'); B.lathe([(1.0, AD_), (1.0, AD_+.14), (.86, AD_+.2)], x, 0, z, 'y', 36, 'grey'); [B.ring(.86, .025, x, v, z, 'y', 36, 5, 'grey') for v in (14.4, 15.3)]; B.push(T(x, 0, z) @ RY(pi-s*.6)); B.rungs(0, AD_+.3, 15.9, .85, 'z+', .4, .32, .12); B.pop(); B.door(x, AD_+.06, z-.84, 'z-', .58, 1.5); ha2(B, x, 16.4, z, s)
        for x, z, w, h, l in ((4.9, -43.3, .7, .8, .9), (4.9, -47.4, .7, .8, .8), (4.7, -52.0, .8, .8, .7), (2.6, -47.2, .9, .9, .8), (2.4, -41.6, .8, .9, .7)): locker_(B, s*x, AD_, z, w, h, l, s*pi/2)
        for x, z in ((4.9, -40.2), (4.9, -41.3), (4.4, -48.6), (4.9, -50.9), (2.5, -50.6)): vent_(B, s*x, AD_, z, .26, .95)
        # the round lobes abaft it, each with its gun
        x, z = 4.35, -56.3; B.lathe([(1.65, S-.02), (1.65, 11.75), (1.72, 11.8), (1.72, 11.9), (0, 11.9)], s*x, 0, z, 'y', 44, 'grey'); B.lathe([(1.68, 11.905), (0, 11.91)], s*x, 0, z, 'y', 36, 'deck'); rail_(B, [(s*x+1.62*math.sin(t), z+1.62*math.cos(t)) for t in (zs(.6, 3.9, 14) if s > 0 else zs(-.6, -3.9, 14))], 11.9, every=.95); B.lathe([(.7, 0), (.7, .12), (0, .14)], s*x, 11.9, z, 'y', 26, 'grey')
        B.door(s*2.2, S+.06, -55.4, 'z-', .68, 1.55)
    # under her mainmast a tall box, the taller one behind it with the round director's tub on its head
    bx = lambda w, z0, z1, y0, y1, cap=.06: (B.prism(mir([(w, z1), (w, z0)]), y0-.02, y1, 'grey', bottom=False), B.prism(mir([(w+cap, z1+cap), (w+cap, z0-cap)]), y1-.08, y1+.04, 'grey')); bx(1.95, -42.3, -38.0, AD_, 16.45)
    solid(B, [(-1.95, 16.45, -42.3), (1.95, 16.45, -42.3), (1.95, 16.45, -38.0), (-1.95, 16.45, -38.0), (-1.2, 16.8, -42.0), (1.2, 16.8, -42.0), (1.2, 16.8, -38.3), (-1.2, 16.8, -38.3)], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); bx(1.32, -45.75, -43.1, AD_, 16.2); B.box(1.0, 3.9, .5, 0, 14.7, -42.85, .03, 'grey')
    for s in S_: [B.beam((s*1.97, 13.0+v, -39.0), (s*1.97, 13.0+v, -41.2), .05, .08, 'grey') for v in (0, .95)]; B.box(.06, .9, 2.1, s*1.96, 13.5, -40.1, .01, 'dark'); B.box(.7, .08, 2.9, s*2.2, 14.1, -40.1, .02, 'grey'); hole(B, T(s*1.34, 15.2, -44.4) @ RY(s*pi/2), .17); fruit(B, T(s*1.34, 14.1, -45.2) @ RY(s*pi/2)); B.rungs(s*1.0, AD_+.2, 16.1, -45.77, 'z-', .4, .32, .12) if s > 0 else None
    B.lathe([(1.15, 16.2), (1.15, 17.35), (1.32, 17.5), (1.32, 17.6), (1.22, 17.62), (1.08, 17.4), (1.07, 17.0), (0, 17.0)], 0, 0, -44.45, 'y', 48, 'grey'); B.lathe([(.35, 0), (.35, .5), (.2, .6), (.2, 1.0), (0, 1.0)], 0, 17.0, -44.45, 'y', 22, 'grey'); B.box(.5, .4, .5, 0, 18.05, -44.45, .06, 'grey'); [B.tube([(e*.16, 18.1, -44.4), (e*.42, 19.15, -46.0)], .035, 6, 'grey') for e in S_]; [B.rod((-.16-.26*t, 18.1+1.05*t, -44.4-1.6*t), (.16+.26*t, 18.1+1.05*t, -44.4-1.6*t), .02, 4, 'rail') for t in zs(.15, .95, 6)]; [B.cyl(.1, .5, e, 17.9, -44.1, 'z', 12, .02, 'dark') for e in (-.3, .3)]
    tubgun(B, 0, AD_, -48.3, 1.55, 1.3)
    # the great scoop over her after engine room: a round-backed trunk, its lip swept up and cut away aft
    z = -52.6; n = 40; O = lambda rx, rz, v, top=None: [(rx*math.cos(t), v if top is None else top(z+rz*math.sin(t)), z+rz*math.sin(t)) for t in [-2*pi*i/n for i in range(n)]]; tp = lambda c: lerp(15.1, 16.65, min(1, max(0, (c-z+1.6)/2.6))**.7)
    B.loft([O(1.2, 1.5, AD_-.02), O(1.2, 1.5, 13.9), O(1.32, 1.68, 14.5), O(1.55, 1.95, 14.95), O(1.72, 2.15, 0, tp), O(1.64, 2.07, 0, tp), O(1.45, 1.85, 14.8)], 'grey', caps=False); B.add(O(1.5, 1.9, 14.86), [tuple(range(n))], 'deck'); B.tube(O(1.68, 2.11, 0, tp), .05, 6, 'grey', closed=True); B.box(1.0, 2.8, 1.1, 0, 14.1, z+1.9, .06, 'grey'); [B.box(.7, .7, .6, x, 15.3, z-.7, .05, 'grey') for x in (-.5, .5)]; B.box(.1, 1.1, .9, 1.2, 13.4, z-.2, .02, 'grey'); [fruit(B, T(s*1.14, 13.4, z-.6) @ RY(s*pi/2)) for s in S_]
    # her after director on a tall round trunk: a fat cone of plate, a thick round-ended finder right across its brow
    z = -57.45; B.lathe([(1.02, S-.02), (1.02, 12.6), (1.2, 13.05), (1.72, 13.5), (1.86, 13.68), (1.9, 13.85), (1.8, 13.95), (1.8, 14.1)], 0, 0, z, 'y', 56, 'grey'); B.lathe([(1.12, S), (1.12, S+.12), (1.02, S+.16)], 0, 0, z, 'y', 52, 'grey'); B.door(0, S+.06, z-1.02, 'z-', .6, 1.5)
    n = 44; R = lambda r, v, d=0, c=9: [(r*math.sin(t), v, z+d-min(r*math.cos(t), c)) for t in [-2*pi*i/n for i in range(n)]]; B.loft([R(1.78, 14.05), R(1.66, 14.6), R(1.36, 15.25, .15), R(1.05, 15.6, .25), R(.7, 15.78, .3), R(.3, 15.82, .3)], 'grey')
    L_ = 2.75; B.loft([[(x, 15.1+rr*math.cos(t), z-.75+rr*1.05*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]] for x, rr in ((-L_-.14, .28), (-L_-.05, .4), (-L_+.1, .46), (-.9, .5), (.9, .5), (L_-.1, .46), (L_+.05, .4), (L_+.14, .28))], 'grey'); [(B.lathe([(.22, 0), (.22, .05), (.15, .06), (.15, .02), (0, .02)], s*(L_-.35), 15.1, z-.75-.47, '-z', 20, 'black'), B.ring(.23, .03, s*(L_-.35), 15.1, z-1.25, 'z', 20, 5, 'grey')) for s in S_]; B.box(.5, .5, .5, .9, 15.35, z-1.0, .08, 'grey'); B.box(.5, .35, .1, -.3, 14.55, z-1.68, .03, 'dark')
    B.push(T(0, 0, z) @ RY(pi*.72)); B.rungs(0, S+.3, 12.9, 1.02, 'z+', .42, .33, .12); B.pop()
    # the last house before the pom-pom
    o = [(1.9, -59.0), (2.35, -59.6), (2.35, -61.6), (1.9, -62.1)]; B.prism(mir(o), S-.02, 12.55, 'grey', bottom=False, top=False); deck_(B, mir(o), 12.63, .09); [rail_(B, sidep([(2.25, -59.3), (2.25, -61.5), (1.8, -62.0)], s), 12.63, every=.9) for s in S_]; rail_(B, [(1.8, -62.0), (-1.8, -62.0)], 12.63, every=1.0); B.lathe([(.55, 0), (.55, .1), (0, .1)], 0, 12.63, -60.6, 'y', 24, 'grey'); [B.door(s*1.0, S+.06, -62.1, 'z-', .66, 1.55) for s in S_]; [fruit(B, T(s*1.9, 11.3, -62.13) @ RY(pi)) for s in S_]; [B.box(.2, .5, .7, s*2.45, 11.4, -60.6, .03, 'grey') for s in S_]; [locker_(B, s*1.7, 12.63, -59.5, .8, .7, .7, 0) for s in S_]
    B.lathe([(1.5, S-.02), (1.3, S+.8), (1.5, S+.93), (0, S+.93)], 0, 0, -65.9, 'y', 48, 'grey')
def ha2(p, x, y, z, s):
    "the after pair: round canvas-hooded pots, a cap ring at the brow, the trays on top looking up and aft"
    with p.at(T(x, y, z)):
        p.lathe([(.7, 0), (.85, .1), (1.25, .35), (1.38, .8), (1.36, 1.35), (1.15, 1.9), (.85, 2.15), (0, 2.25)], 0, 0, 0, 'y', 48, 'grey')
        for v, r in ((.5, 1.31), (.95, 1.395), (1.35, 1.37), (1.7, 1.25)): p.ring(r, .03, 0, v, 0, 'y', 44, 5, 'grey')
        for q in S_: p.lathe([(.24, 0), (.24, .5), (.3, .52), (.3, .8), (0, .82)], q*1.05, .95, .25, 'x' if q > 0 else '-x', 20, 'grey'); p.cyl(.12, .7, q*.45, 1.0, -1.55, 'z', 14, .02, 'dark'); p.lathe([(.2, 0), (.2, .25), (0, .25)], q*.45, 1.0, -1.2, '-z', 16, 'white'); p.beam((q*.7, 1.8, .3), (q*.8, 2.55, .2), .05, .05, 'grey')
        tray(p, 0, 2.6, 0, 2.3, 1.3, -.22)


# ---- her mainmast -------------------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); out.append(M); M.crease = 28; M.tube([(0, 16.4, MM), (0, MS, MM)], .33, 24, 'grey'); [(M.tube([(s*3.05, AD_, -42.3), (s*.25, 25.2, -39.3)], .23, 20, 'grey'), M.lathe([(.45, 0), (.45, .1), (.28, .2)], s*3.05, AD_, -42.3, 'y', 20, 'grey')) for s in S_]; ladder(M, 0, 16.9, MS-.3, MM+.33, 'z+')
    for s in S_: M.tube([(s*1.55, 19.2, -40.6), (0, 21.6, MM)], .05, 8, 'grey')
    solid(M, [(-.3, 23.2, MM+.1), (.3, 23.2, MM+.1), (.3, MS-.2, MM+.1), (-.3, MS-.2, MM+.1), (-.36, 23.8, -39.9), (.36, 23.8, -39.9), (.36, MS-.2, -40.0), (-.36, MS-.2, -40.0)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    o = mir([(1.1, -36.5), (1.5, -37.2), (1.5, -40.4), (1.0, -41.4)]); deck_(M, o, MS, .08); rail_(M, o, MS, every=.9, closed=True)
    for s in S_: M.tube([(s*.3, 24.9, MM), (s*3.0, 25.95, MM-.2), (s*3.0, 26.2, MM-.2)], .08, 8, 'grey'); M.tube([(0, 26.25, MM-.2), (s*4.3, 26.4, MM-.2)], .065, 8, 'grey'); lamplet(M, s*3.4, 26.4, MM-.2); M.box(.3, .6, .4, s*4.45, 26.6, MM-.2, .05, 'grey') if s < 0 else None
    zt = MM-.35; M.tube([(0, MS, zt), (0, 35.9, zt)], .2, 20, 'grey'); ladder(M, 0, MS+.4, 34.2, zt-.2, 'z-'); yard_(M, 32.35, zt+.3, 4.15, .1); nest(M, zt, 34.35, 1.1); pole(M, (0, 35.2, zt-.35), (0, 40.7, zt-.35), lambda y: .05); aerial_(M, zt-.35, 38.7, 40.4); M.tube([(0, 23.6, MM-.9), (0, 24.1, -41.9)], .05, 8, 'grey'); M.tube([(0, 35.6, zt), (0, 36.5, zt+.35)], .07, 8, 'grey')


# ---- forecastle and quarterdeck: what the pictures have there ---------------------------------------------------------------------------------------------------
def buoy(p, x, y, z): p.ring(.34, .065, x, y+.52, z, 'x', 22, 7, 'white')
def bitts(p, x, y, z, yw=0.0, w=.95):
    with p.at(T(x, y, z) @ RY(yw)): p.box(.62, .1, w*2.0, 0, .05, 0, .03, 'grey'); [p.lathe([(.25, 0), (.24, .1), (.22, .6), (.3, .66), (.3, .78), (0, .8)], 0, .08, e*w*.55, 'y', 22, 'grey') for e in S_]
def breakwater(F, q, hh, sheer):
    for s in S_:
        o = sidep(q, s); F.wall(o, lambda x, z: sheer(x, z)-.05, lambda x, z: sheer(x, z)+hh(x), .06); F.tube([(x, sheer(x, z)+hh(x), z) for x, z in o], .05, 6, 'grey')
        for t in zs(.06, .96, 12): (a, b), (c, d) = o; x, z = lerp(a, c, t), lerp(b, d, t); knee(F, (x, sheer(x, z), z), (x, sheer(x, z), z-.8), (x, sheer(x, z)+hh(x)*.92, z), .06)
def forecastle(out, sheer):
    F = P('Forecastle'); out.append(F); F.crease = 30
    # three cables on iron strips from their pipes to the capstans, the slips and compressors on them
    for (x0, z0), (x1, z1) in (((2.9, 108.4), (2.0, 84.2)), ((-2.9, 108.6), (-1.95, 84.2)), ((-4.3, 103.4), (-4.4, 84.6))):
        n = 36; F.cable([(lerp(x0, x1, i/n), sheer(2.6, lerp(z0, z1, i/n))+.13, lerp(z0, z1, i/n)) for i in range(n+1)], .1); g = lambda e, z: lerp(x0, x1, (z0-z)/(z0-z1))+e
        for z in (z0-5.2, z0-11.5, z0-17.5): x = g(0, z); F.box(.5, .3, 1.0, x, sheer(x, z)+.2, z, .05, 'grey'); F.beam((x, sheer(x, z)+.3, z), (x+.1, sheer(x, z)+.62, z-.4), .08, .08, 'dark')
        y = sheer(x0, z0); F.loft([[(x0+rr*math.cos(t)*(1.0), y+v, z0+.3+rr*1.9*math.sin(t)) for t in [-2*pi*i/28 for i in range(28)]] for rr, v in ((.95, -.02), (.9, .16), (.66, .24), (.5, .12), (.46, .02))], 'grey', caps=False); F.add([(x0+.5*math.cos(t), y+.03, z0+.3+.95*math.sin(t)) for t in [2*pi*i/24 for i in range(24)]], [tuple(range(24))[::-1]], 'black')
        v = sheer(x1, z1); F.lathe([(.85, 0), (.85, .1), (.5, .2), (.42, .55), (.5, .95), (.78, 1.05), (.8, 1.2), (.6, 1.3), (0, 1.34)], x1, v, z1-1.2, 'y', 36, 'grey'); [F.beam((x1+.4*math.cos(a), v+.2, z1-1.2+.4*math.sin(a)), (x1+.45*math.cos(a), v+1.0, z1-1.2+.45*math.sin(a)), .08, .1, 'grey') for a in [2*pi*i/8 for i in range(8)]]; F.box(1.1, .5, .8, x1, v+.25, z1-3.0, .06, 'grey'); F.lathe([(.42, 0), (.42, .22), (.25, .32), (.25, .05), (0, .05)], x1+.5*(1 if x1 > 0 else -1), v, z1-2.3, 'y', 22, 'grey')
    v = sheer(0, 89); F.lathe([(.8, 0), (.8, .1), (.5, .2), (.4, .6), (.62, .8), (.62, .95), (0, 1.0)], 0, v, 89.0, 'y', 34, 'grey'); F.box(1.9, .08, 2.2, 0, v+.03, 89.0, .03, 'grey')
    for z, l in ((99.8, 4.2), (94.3, 2.2)): F.box(.9 if l > 3 else 1.1, .28, l, 0, sheer(0, z)+.14, z, .06, 'grey')
    for x, z in ((0, 97.0), (.35, 95.9)): vent_(F, x, sheer(0, z), z, .17, 1.45)
    for s in S_:
        for z in (110.8, 101.4, 80.2, 69.6): x = ME(z)-1.15; bitts(F, s*x, sheer(x, z), z, s*.1, .85 if z > 105 else 1.0)
        x = ME(114.6)-.85; F.box(.5, .5, 2.2, s*x, sheer(x, 114.6)+.2, 114.6, .15, 'grey'); [F.lathe([(.15, 0), (.13, .3), (.2, .36), (0, .4)], s*(x-.05), sheer(x, z), z, 'y', 14, 'grey') for z in (116.6, 117.4)]; F.cube(.52, .24, 1.1, s*x, sheer(x, 114.6)+.28, 114.6, 'dark')
        for z in (113.0, 106.5, 90.5, 75.0): buoy(F, s*(ME(z)-.16), sheer(ME(z), z), z)
        x = ME(104.6)-.5; F.cyl(.55, .1, s*x, sheer(x, 104.6)+.7, 104.6, 'z', 26, .03, 'grey'); [F.beam((s*x+e, sheer(x, 104), 104.6), (s*x+e*.3, sheer(x, 104)+.7, 104.6), .07, .07, 'grey') for e in (-.4, .4)]
        for x, z in ((6.6, 71.0), (7.6, 66.0), (6.4, 76.4), (8.6, 58.4), (8.2, 52.4), (6.6, 51.0), (9.4, 46.6)): vent_(F, s*x, sheer(x, z), z, .27, .95)
        for x, z, a in ((7.4, 53.6, .3), (6.4, 54.6, .2)): locker_(F, s*x, sheer(x, z), z, 1.0, .8, .7, s*a)
        with F.at(T(s*6.0, sheer(6, 51.8), 51.9)): F.cyl(.34, 1.3, 0, .6, 0, 'x', 20, .03, 'dark'); [F.lathe([(0, -.04), (.5, -.04), (.5, .04), (0, .04)], e, .6, 0, 'x', 22, 'grey') for e in (-.65, .65)]; [F.beam((e, 0, q), (e, .6, 0), .07, .07, 'grey') for e in (-.72, .72) for q in (-.35, .35)]
        x = ME(44)-1.2; raftlet(F, s*x, sheer(x, 46.0), 46.0); [F.box(.8, .3, 1.9, s*(ME(z)-1.1), sheer(ME(z)-1.1, z)+.2, z, .1, 'grey') for z in (50.6, 41.0)]
    breakwater(F, [(.02, 73.4), (ME(63.6)-.25, 63.6)], lambda x: lerp(1.35, .5, abs(x)/11.3), sheer)
    a, b = 120.1, sheer(0, 119.8); F.tube([(0, b, a), (0, b+8.0, a+.5)], .055, 8, 'grey'); F.rod((.0, b, a-1.9), (0, b+2.1, a+.1), .03, 5, 'grey'); F.lathe([(.09, 0), (.13, .08), (0, .16)], 0, b+8.0, a+.5, 'y', 12, 'grey'); lamplet(F, 0, b+2.3, a+.25)
    for s in S_: rail_(F, [(s*(ME(z)-.16), z) for z in zs(119.2, 34.2, 60)], lambda x, z: sheer(x, z), every=2.0)
def raftlet(p, x, y, z): p.box(.9, .12, 1.8, x, y+.2, z, .04, 'grey'); p.cyl(.3, 1.7, x, y+.45, z, 'z', 18, .12, 'grey')
def quarterdeck(out, sheer):
    Q = P('Quarterdeck'); out.append(Q); Q.crease = 30
    for s in S_:
        for z in (-63.5, -99.4): x = ME(z)-1.0; bitts(Q, s*x, sheer(x, z), z, -s*.12)
        for z in (-60.5, -86.6, -107.0): buoy(Q, s*(ME(z)-.16), sheer(ME(z), z), z)
        for x, z in ((8.8, -59.6), (8.1, -60.9), (5.9, -80.8), (5.6, -75.4)): vent_(Q, s*x, sheer(x, z), z, .27, .85)
        for z in (-69.0, -78.6): x = ME(z)-.35; Q.tube([(s*x, sheer(x, z)+1.25*math.sin(t), z+1.3*math.cos(t)) for t in zs(0, pi, 16)], .05, 7, 'grey')                # arched guards at her rail
        for x, z in ((1.25, -86.3), (1.25, -90.9)):                                                                          # low skylights under gratings either side of her guns
            v = sheer(x, z); Q.box(.95, .2, 4.1, s*x*1.5, v+.1, z, .03, 'grey'); [Q.box(.8, .05, .16, s*x*1.5, v+.22, z-1.8+.4*i, .01, 'grey') for i in range(10)]
        Q.box(.5, .34, 1.7, s*2.9, sheer(2.9, -87.0)+.17, -87.0, .05, 'grey')
        for x, z in ((3.2, -109.6), (2.4, -112.6)): v = sheer(x, z); Q.lathe([(.12, 0), (.12, .08), (.3, .1), (.3, .14), (0, .16)], s*x, v, z, 'y', 16, 'dark')
        with Q.at(T(s*(ME(-112.4)-.45), sheer(3, -112.4), -112.4) @ RY(-s*.2)): Q.box(.6, .1, 1.9, 0, .05, 0, .03, 'grey'); [Q.lathe([(.2, 0), (.17, .28), (.24, .34), (0, .4)], 0, .08, e, 'y', 16, 'grey') for e in (-.6, .6)]
        rail_(Q, [(s*(ME(z)-.16), z) for z in zs(-52.4, -119.0, 48)], lambda x, z: sheer(x, z), every=1.9)
    for x, z, h in ((-.5, -97.4, 1.0), (.3, -98.5, .75), (-1.2, -97.0, .9), (.8, -106.8, .8), (-.6, -111.6, .5)): vent_(Q, x, sheer(0, z), z, .28, h)
    v = sheer(0, -93.9); Q.box(1.7, .1, 1.7, 0, v+.05, -93.9, .03, 'grey'); Q.lathe([(.66, .1), (.5, .2), (.42, .5), (.62, .7), (.62, .82), (0, .86)], 0, v, -93.9, 'y', 34, 'grey')
    # the cable of her stern anchor, the anchor housed on her stern
    Q.cable([(.3, sheer(0, z)+.12, z) for z in zs(-112.6, -118.4, 18)], .09); Q.box(.6, .3, 1.1, .3, sheer(0, -115.4)+.2, -115.4, .05, 'dark')
    with Q.at(T(0, 2.6, -121.15) @ RX(-.06)): Q.beam((0, .5, 0), (0, -1.5, -.12), .24, .22, 'grey'); Q.box(1.5, .34, .34, 0, -1.55, -.14, .06, 'grey'); [Q.side([(-.05, -1.5), (-.36, -1.5), (-.32, -.7), (-.2, -.42), (-.08, -.7)], .24, q*.58, mat='grey') for q in S_]
    a, b = -119.6, sheer(0, -119.4); Q.tube([(0, b, a), (0, b+8.0, a-1.0)], .07, 9, 'grey'); [Q.rod((s*.7, b, a+1.5), (0, b+3.4, a-.4), .035, 6, 'grey') for s in S_]; Q.lathe([(.1, 0), (.14, .08), (0, .16)], 0, b+8.0, a-1.0, 'y', 12, 'grey')
    rail_(Q, [(-2.0, -119.3), (-.9, -120.3), (.9, -120.3), (2.0, -119.3)], lambda x, z: sheer(0, -119), every=1.2)


# ---- her side: bare plate, one row of scuttles, the square lights by her boats, soil pipes, her bower anchors -----------------------------------------------------
def sides(out, L, DR_, stem):
    F = P('Hull_Fittings'); out.append(F); F.tube([(0, y, stem(y)+.02) for y in zs(-7.4, 9.7, 24)], .1, 8, 'hull'); up = zs(-51.6, 120.4, 120); lo = zs(-120.4, -51.65, 60)
    for s in S_:
        for zz in (up, lo): F.tube([(s*(ME(z)+.015), SH(z)+.012, z) for z in zz], .06, 6, 'grey'); F.tube([(s*(ME(z)-.32), on(ME(z)-.32, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        def sidem(z, v, off=.0): x = L.half(z, v); return T(s*(x+off), v, z) @ RY(s*(pi/2-math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1.0))) @ RX(-math.atan2(L.half(z, v+.3)-L.half(z, v-.3), .6)*-1)
        for z in [113, 106, 101, 95.6, 90, 85, 79, 73.4, 68, 62.4, 57, 51, 46, 40.2, 35, 29, 23.4, 18, 12, 6.4, 1, -4.6, -7.4, -11.5, -14.4, -20.8, -23.8, -26.3, -28.6, -33.4, -36, -39.4, -43, -47, -51.2]: hole(F, sidem(z, 5.65+max(0, SH(z)-7.35)*.7), .15)
        for z in (-56, -61.4, -67, -72.6, -79, -85, -90.4, -96, -102, -107.6, -112): hole(F, sidem(z, 3.7), .15)
        for z in (-16.5, -19.3): F.push(sidem(z, 4.9)); F.cube(.95, .55, .05, 0, 0, .0, 'black'); F.box(1.0, .06, .12, 0, -.34, .05, .01, 'white'); F.box(1.0, .05, .1, 0, .31, .04, .01, 'grey'); F.pop()
        for z, h in ((92, 4.2), (60, 3.4), (33, 3.2), (9, 3.2), (-9.8, 3.2), (-23, 3.2), (-32.6, 3.2), (-46, 3.0), (-56, 2.8), (-63, 2.6), (-72, 2.4), (-81, 2.3), (-92, 2.2)): F.tube([(s*(L.half(z, v)+.07), v, z) for v in zs(h, .75, 5)], 1, mat='grey', sq=(.24, .12))
        # the boom along her side
        o = [(ME(z)+.35, 6.5, z) for z in (-2.6, -10.0)]; F.tube([(s*a, b, c) for a, b, c in o], .09, 10, 'grey'); [F.beam((s*(ME(z)-.05), 6.4, z), (s*(ME(z)+.4), 6.4, z), .1, .1, 'grey') for z in (-3.4, -9.2)]
        o = [(ME(z)+.3, 6.4, z) for z in (21.5, 27.2)]; F.tube([(s*a, b, c) for a, b, c in o], .09, 10, 'grey'); F.tube([(s*((ME(-2.2) if v > 7 else L.half(-2.2, v))+.16), v, -2.2) for v in (8.3, 7.1, 6, 5, 4, 3.2, 2.5, 1.8, 1.1)], 1, mat='grey', sq=(.42, .34)); F.box(.5, .5, .7, s*(ME(-2.2)+.1), 8.3, -2.2, .06, 'grey'); F.tube([(s*(ME(z)+.3), 8.95, z) for z in (9.0, 15.4)], .09, 10, 'grey'); [F.beam((s*(ME(z)-.05), 8.85, z), (s*(ME(z)+.35), 8.85, z), .1, .1, 'grey') for z in (9.6, 14.8)]
        # her bower anchors, close up under the rail
        z = 110.4; v = SH(z)-.75; x = L.half(z, v)
        with F.at(T(s*(x+.06), v, z) @ RY(s*(pi/2-math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2))) @ RX(math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3))):
            F.lathe([(.5, -.2), (.6, -.06), (.58, .05), (.4, .1), (.36, 0), (0, 0)], 0, .2, 0, 'z', 24, 'grey'); F.beam((0, .2, .12), (0, -.95, .2), .26, .24, 'grey'); F.box(1.9, .36, .34, 0, -1.0, .24, .06, 'grey'); [F.side([(.08, -.95), (.42, -.95), (.38, -.1), (.26, .25), (.1, -.1)], .3, q*.72, mat='grey') for q in S_]


# ---- her rigging -------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.4, r=.013, n=8, ins=True):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in ((.05, .95) if ins else ()): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c)); w.lathe([(0, -.24), (.05, -.18), (.03, -.08), (.05, 0), (.03, .08), (.05, .18), (0, .24)], ax='z', seg=7, mat='dark'); w.pop()
    zf, zm = 16.5, -38.95
    for s in S_:
        for a, b in ((4.8, 4.0), (2.4, 2.1)): span((s*a, 41.85, zf), (s*b, 32.3, zm), 1.2, n=12)                                 # her main aerials from yard to yard, their tails down to her funnels' brackets
        span((s*3.0, 37.6, -8.5), (s*.1, FT-.75, -7.2), .2); span((s*3.4, 40.2, 6.0), (s*.1, FT-.75, 10.3), .2)
        for k, t in enumerate((.3, .45, .6, .78, .95)): span((s*4.9*t, 41.8, zf), (s*(1.9+.9*k/2), L3+1.1, 18.6+.7*k), 0, .009, 2, False)
        for k, t in enumerate((.35, .6, .9)): span((s*4.1*t, 32.2, zm), (s*(2.6+1.0*k), AD_+1.0, -46.4-1.2*k), 0, .009, 2, False)
        span((s*.15, 42.3, 16.2), (s*1.7, ST+.9, 18.4), 0, .013, 2, False); span((s*.15, 42.4, 16.2), (s*1.7, ST+.9, 15.4), 0, .013, 2, False); span((s*.15, 34.0, zm-.3), (s*1.45, MS+.9, -37.3), 0, .012, 2, False); span((s*.15, 34.0, zm-.3), (s*1.0, MS+.9, -41.2), 0, .012, 2, False)
        span((s*.35, 32.9, FM), (s*6.4, D2+.05, 9.2), 0, .014, 2, False); span((s*.3, 25.6, MM), (s*6.4, 8.55, -30.2), 0, .014, 2, False); span((s*5.2, ST-.05, 15.4), (s*4.2, D2+1.0, 15.2), 0, .009, 2, False)
        for z, y0, x in ((FU[0][0], 15.7, 6.3), (FU[1][0], BD, 6.6)): [span((s*1.5, FT-.9, z+e*2.8), (s*x, y0+.05, z+e*(3.3 if z > 0 else 5.5)), 0, .012, 2, False) for e in S_]
    span((0, 44.1, 12.4), (0, 21.0, 15.2), 0, .009, 2, False); span((0, 24.0, -41.8), (0, 17.8, -43.6), 0, .009, 2, False)
    span((0, 44.6, 16.3), (0, 31.3, 25.3), 0, .01, 2, False)


# ---- her guns as the pictures have them: white canvas on her 15-inch, the gear on B's roof, all in one grey -------------------------------------------------------
def guns(K):
    def plain(f):
        def h(b, g):
            t = f(b, g)
            for p in (b, g):
                if 'slate' in p.mats: k, c = p.mats.index('slate'), p.mats.index('grey'); p.M[:] = [c if m == k else m for m in p.M]
            return t
        return h
    def canvas_(g, x, ty, z0, z1, *_, **__):
        "the long white bag from her port down to her gun, slack and wrinkled, higher than the gun where it starts"
        n, k = 36, 16; R = []; z0 = z0-.42; z1 = z0+3.0
        for i in range(k+1):
            t = i/k; e = (1-t)**1.25; w, h, c = lerp(.53, .71, e), lerp(.53, 1.02, e), ty+.46*(1-t)**1.6-.1*math.sin(pi*t)
            R.append([(x+w*math.cos(a)*(1+.022*math.sin(5*a+t*11)+.012*math.sin(17*t+3*a)), c+h*math.sin(a)*(1+.018*math.sin(4*a-t*13)), lerp(z0, z1, t)-.35*(1-t)*math.sin(a)) for a in [-2*pi*j/n for j in range(n)]])
        g.loft(R, 'white')
    def fifteen(nm, roof=None):
        f = lambda b, g: rn.turret15m(b, g, 3.75 if nm != 'bl15m' else False, rafts=False, zc=-5.1 if nm != 'bl15m' else -5.7)
        def h(b, g):
            o, rn.boot = rn.boot, canvas_
            try: t = f(b, g)
            finally: rn.boot = o
            if roof: roof(b)
            return t
        return plain(h)
    def b_roof(b):
        "the pom-pom's round stand on B, tall bent shields behind it, the long hood across her rear, a slatted hut, lockers"
        y = 2.9; b.lathe([(1.45, y-.1), (1.45, y+.1), (0, y+.1)], 0, 0, -2.3, 'y', 48, 'grey')
        for s in S_: q = [(s*.55, -4.25), (s*1.45, -4.0), (s*1.95, -3.2), (s*1.95, -2.5)]; plate_(b, q, y-.06, y+1.9); b.tube(at_(q, y+1.9), .03, 5, 'grey')
        hut_(b, -1.2, y-.05, 1.0, .95, .8, .9); locker_(b, 2.0, y-.08, -.6, .7, .6, .6, .4)
    def four5(b, g):
        """her 4.5-inch as the pictures have them: a round house under a low dome, its face a flat cut back over the crown with two slots up it, a dark gutter
        round its foot"""
        ty, tz, L = .8, .15, 5.06; R_ = 2.1; n = 80; cut = lambda y: 1.86-1.0*max(0, y-.5)**1.3; wd = 1.02
        pr = [(2.1, .05), (2.1, .82), (2.04, 1.06), (1.88, 1.28), (1.6, 1.47), (1.2, 1.61), (.75, 1.69), (.3, 1.72)]
        ring = lambda r, y: [(r*math.sin(a), y, min(r*math.cos(a), cut(y))) for a in [2*pi*i/n for i in range(n)]]
        rows = [ring(r, y) for r, y in pr]; b.loft(rows, 'grey'); b.lathe([(0, -.45), (2.3, -.45), (2.3, .04), (2.24, .1), (0, .1)], ax='y', seg=64, mat='grey'); b.ring(2.115, .05, 0, .17, 0, 'y', 64, 6, 'dark')
        for r, y in pr[1:6:2]: b.tube([(x*1.002, y, z+.003) for x, y, z in ring(r, y)], .014, 4, 'grey', closed=True)
        for a in (.95, 1.9, 2.75, -.95, -1.9, -2.75): b.tube([(r*math.sin(a)*1.004, y, r*math.cos(a)*1.004) for r, y in pr], .014, 4, 'grey')
        for x in (-.5, .5):
            ys = [.4, .6, .85, 1.1, 1.35, 1.58]; w = .2; b.add([(x+e*w, y, cut(y)+.018) for y in ys for e in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(5)], 'black')
            for e in S_: b.tube([(x+e*(w+.03), y, cut(y)+.03) for y in ys], 1, mat='grey', sq=(.07, .12))
            b.tube([(x-.24, 1.6, cut(1.58)+.03), (x+.24, 1.6, cut(1.58)+.03)], .05, 6, 'grey')
            g.cyl(.2, .5, x, ty, 1.55, 'z', 22, .03, 'dark'); g.lathe([(0, 1.5), (.19, 1.5), (.19, 2.0), (.15, 2.1), (0, 2.1)], x, ty, tz, 'z', 22, 'grey'); barrel(g, x, ty, tz, [(.15, 1.75), (.145, 2.3), (.125, 2.36), (.115, 3.1), (.095, 3.2), (.082, L-.12), (.088, L-.05)], .0565, L, 24)
        for s in S_:
            b.push(RY(s*1.02)); b.box(.46, .34, .08, 0, .62, 2.1, .02, 'grey'); b.cube(.3, .2, .03, 0, .62, 2.15, 'black'); b.pop(); b.push(RY(s*2.3)); b.box(.62, .74, .07, 0, .56, 2.09, .03, 'grey'); b.pop(); b.lathe([(.24, 0), (.24, .07), (.16, .1), (0, .11)], s*.85, 1.5, -.75, 'y', 20, 'grey')
        b.lathe([(.3, 1.66), (.3, 1.76), (.22, 1.79), (0, 1.8)], 0, 0, -.1, 'y', 24, 'grey'); return ty, tz
    def twin20(b, g):
        "two twenties on one powered mounting: a round stand, a block either side of the guns with its face laid back"
        ty, tz = 1.15, .0; b.lathe([(.62, 0), (.62, .08), (.55, .12), (.5, .55), (.56, .62), (.56, .7), (0, .7)], ax='y', seg=32, mat='grey')
        for s in S_:
            V = [(s*.24, .62, .5), (s*.78, .62, .5), (s*.78, .62, -.75), (s*.24, .62, -.75), (s*.24, 1.1, .62), (s*.78, 1.1, .62), (s*.78, 1.55, -.2), (s*.24, 1.55, -.2), (s*.78, 1.45, -.75), (s*.24, 1.45, -.75)]
            solid(b, V, [(0, 1, 2, 3), (0, 1, 5, 4), (4, 5, 6, 7), (7, 6, 8, 9), (1, 2, 8, 6, 5), (0, 3, 9, 7, 4), (2, 3, 9, 8)]); b.box(.34, .05, .3, s*.5, .75, .6, .02, 'grey')
        b.box(.46, .3, .5, 0, .85, -.35, .04, 'grey'); g.cyl(.07, .5, 0, ty, 0, 'x', 14, .01, 'dark')
        for s in S_: x = s*.12; g.box(.1, .16, .95, x, ty, -.1, .02, 'dark'); g.cyl(.16, .12, x+s*.02, ty+.2, .0, 'x', 20, .02, 'dark'); barrel(g, x, ty, tz, [(.045, .35), (.042, .8), (.026, .85), (.022, 1.5)], .011, 1.6, 12)
        g.box(.05, .22, .05, 0, ty+.2, .1, .01, 'dark'); g.ring(.09, .012, 0, ty+.36, .1, 'z', 16, 4, 'dark'); return ty, tz
    def single20(b, g):
        "a single twenty: its cone, white drum, the two shield plates"
        return K['aa1'][0](b, g) if 'aa1' in K else small_.KINDS['aa1'][0](b, g)
    return {'bl15m': (outside(fifteen('bl15m')), 2), 'bl15mu': (outside(fifteen('bl15mu', b_roof)), 2), 'bl15mw': (outside(fifteen('bl15mw')), 2), 'qf45': (outside(four5), 2), 'pom8': (plain(K['pom8'][0]), 8), 'oer2': (twin20, 2), 'aa1': (plain(single20), 1)}
