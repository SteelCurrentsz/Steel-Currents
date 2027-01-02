"""Steel Currents: Naval Battles. The Littorio's upperworks, laid out over three pictures of her the
owner supplied: each picture's lens was worked out from points of known place, and what stands here
was then measured in two or three of them at once. Her long house, the gun platforms, the two-storeyed
bridge before her round tower, the tower's own storeys with their rangefinders' boxes, both masts,
both funnels with their slanted mouths, the lookouts' bridge between them, the after tower, her
boats and the crane over her stern. Metres: x to port, z ahead of her middle, y over her waterline.

`put(...)` gives the walls of both sides off her port half (aft to forward); `scr` is a screen."""
from regia import *
import regia as rg
from kriegsmarine import smooth, cowl, cradle, seabee
from usn_cruiser import pole, yard_on
from marine import windows
from decks import *
import random

HC, HF = 10.0, 10.7                                                   # the roofs of her long house, and of its fore end under her tower
FA, FB, FD, FP = 12.75, 14.35, 13.35, 16.3                            # the floors: her 37s' platform, the lamps' shelf round her tower, the director's round tub, the deck before her bridge
Y1, Y2, YT = 18.05, 20.15, 22.15                                     # her bridge: the lower wings' deck, the upper wings', the roof
TX = 11.7                                                             # the middle of her tower
U = None                                                              # her weather deck, handed over by roma.py
def hers(**k): globals().update(k)
def psh(p, m): p.push(m)                                              # a push that answers nothing, for a row of things strung on `or`
def circ(r, x=0.0, z=0.0, n=48): return [(x+r*math.sin(a), z+r*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]
def egg(w, zc, f, a, n=44, sq=0.0):                                  # a rounded outline, f ahead of zc and a abaft it, as a whole
    o = []
    for i in range(n): t = 2*pi*i/n; c = math.cos(t); o.append((w*math.sin(t), zc+c*(f if c > 0 else a)))
    return o
def walls(p, o, y0, y1, mat='grey', whole_=False): p.prism(o if whole_ else mirror(o), y0, y1, mat, top=False, bottom=False)
def solid_(p, o, y0, y1, whole_=False, top='deck', mat='grey'): q = o if whole_ else mirror(o); p.prism(q, y0, y1, mat, top=False); p.prism(q, y1, y1+.001, top, bottom=False)
def edge_(p, o, y, r=.034, k=1.003): p.tube([(x*k, y, z) for x, z in o], r, 5, 'grey', closed=True)
def scr(p, q, y0, y1, every=1.35, closed=False): shield(p, q, y0, y1, closed=closed, every=every*.8); plated(p, q, y0+.05, y1-.06, every, closed)
def fillet(p, o, y, d=.16, mat='grey'): p.prism(o, y-d, y, mat, top=False); p.prism(o, y, y+.001, 'deck', bottom=False); edge_(p, o, y-.02, .04)
def slit(p, x, y, z, a, w=.42, h=.2):                                # a look-out's slit: a dark bar in its frame
    with p.at(T(x, y, z) @ RY(a)): p.cube(w, h, .03, 0, 0, .012, 'black'); p.tube([(-w/2, -h/2, .03), (w/2, -h/2, .03), (w/2, h/2, .03), (-w/2, h/2, .03)], .018, 4, 'grey', closed=True)
def on_wall(o, t):                                                    # a place along an outline and the way the wall faces there
    L_ = [0]
    for a, b in zip(o, o[1:]): L_.append(L_[-1]+math.dist(a, b))
    d = t*L_[-1]; i = max(j for j in range(len(o)-1) if L_[j] <= d+1e-9); u = (d-L_[i])/(L_[i+1]-L_[i]); a, b = o[i], o[i+1]; return lerp(a[0], b[0], u), lerp(a[1], b[1], u), math.atan2(b[1]-a[1], -(b[0]-a[0]))
def seam(p, o, ts, y0, y1, w=.05, sides=(1, -1)):                    # the upright butts of a wall's plates
    for t in ts:
        x, z, a = on_wall(o, t)
        for s in sides: p.push(T(s*x, 0, z) @ RY(s*a)); p.cube(w, y1-y0, .016, 0, (y0+y1)/2, .004, 'grey'); p.pop()
def reel(p, x, y, z, r=.62, w=1.5, yaw=0.0):                         # a great drum of wire or hemp in its stand
    with p.at(T(x, y, z) @ RY(yaw)):
        p.cyl(r*.86, w, 0, r+.16, 0, 'x', 26, .02, 'wood'); [p.ring(r*.875, .03, -w/2+w*(k+.5)/9, r+.16, 0, 'x', 24, 4, 'wood') for k in range(9)]
        for q in (-1, 1):
            p.cyl(r, .07, q*(w/2+.03), r+.16, 0, 'x', 28, .012, 'grey'); [p.cyl(.1, .03, q*(w/2+.08), r+.16+r*.55*math.cos(a), r*.55*math.sin(a), 'x', 10, .004, 'dark') for a in [2*pi*k/6 for k in range(6)]]; p.lathe([(.12, 0), (.12, .14), (0, .16)], q*(w/2+.05), r+.16, 0, 'x' if q > 0 else '-x', 12, 'grey')
            for e in (-1, 1): p.beam((q*(w/2+.13), 0, e*r*.8), (q*(w/2+.13), r+.16, 0), .07, .08, 'grey')
            p.beam((q*(w/2+.13), .04, -r*.86), (q*(w/2+.13), .04, r*.86), .08, .08, 'grey')
def trestle(p, x, y, z, yaw=0.0, w=2.3, h=1.0):                      # a boat's crutch: two splayed frames with a hollow of wood on them
    with p.at(T(x, y, z) @ RY(yaw)):
        for q in (-1, 1):
            a, b, c, d = (q*.12, 0), (q*.16, h*.52), (q*w*.44, h), (q*w*.5, 0); [p.beam((u[0], u[1], 0), (v[0], v[1], 0), .09, .08, 'grey') for u, v in ((a, b), (b, c), (c, d), (a, d))]; p.beam((b[0]*.6, b[1]+.07, 0), (c[0]*1.03, c[1]+.07, 0), .1, .18, 'wood'); p.rod((d[0], .05, 0), (d[0]-q*.1, .05, .5), .03, 5, 'grey'); p.rod((c[0], c[1]-.1, 0), (d[0]-q*.1, .05, .5), .025, 5, 'grey')
def drum_(p, x, y, z, r=.44, h=.9): p.lathe([(r, 0), (r, h*.3), (r+.03, h*.33), (r+.03, h*.38), (r, h*.41), (r, h*.86), (r*.9, h*.94), (r*.3, h), (0, h)], x, y, z, 'y', 24, 'grey'); p.ring(r+.01, .025, x, y+.04, z, 'y', 24, 4, 'grey')
def louvred(p, x, y, z, w, h, d, yaw=0.0):                           # a deck box with louvres in its sides
    with p.at(T(x, y, z) @ RY(yaw)):
        p.box(w, h, d, 0, h/2+.06, 0, .03, 'grey'); p.box(w+.12, .05, d+.12, 0, h+.09, 0, .015, 'deck'); [p.cube(w*.8, .03, .03, 0, .2+h*.66*k/3, q*(d/2+.005), 'dark') for k in range(4) for q in (-1, 1)]; [p.cube(.05, .1, .05, a*w*.42, .03, b*d*.4, 'dark') for a in (-1, 1) for b in (-1, 1)]


# ---- the long house all her upperworks stand on ----------------------------------------------------------------------------------------------
H1 = [(3.4, -53.4), (3.4, -45.5), (4.9, -45.1), (5.9, -44.1), (6.0, -40.0), (6.9, -32.2), (6.7, -30.6), (6.7, -22.6), (7.4, -16.0), (8.2, -10.2), (8.2, -3.0), (7.6, 2.0), (6.9, 5.0)]
H2 = [(6.9, 5.0), (6.0, 7.8), (5.55, 10.0), (5.6, 12.6), (6.0, 14.3), (2.9, 16.7)]                                   # its fore end, a little higher
def house_(out):
    A = P('Deckhouse'); out.append(A); o = mirror(H1); A.prism(o, lambda x, z: U(x, z)-.06, HC-.05, 'grey', top=False, bottom=False); deck_plate(A, o, HC, .1); rng = random.Random(21); f = mirror(H2); A.prism(f, lambda x, z: U(x, z)-.06 if z > 5.1 else HC-.1, HF-.05, 'grey', top=False, bottom=False); deck_plate(A, f, HF, .1)
    for q, yy in ((o, (lambda x, z: U(x, z)+.1, lambda x, z: 8.9)), (f, (lambda x, z: U(x, z)+.1, lambda x, z: 9.6))):
        for v in yy: A.tube([(x*1.002, v(x, z), z) for x, z in q if True], .035, 5, 'grey', closed=True)
    for h, i, dv in ((H1, 3, (.3, .72)), (H1, 4, (.5,)), (H1, 6, (.3, .8)), (H1, 9, (.3, .7)), (H1, 10, (.5,)), (H2, 2, (.5,)), (H2, 4, (.35,))):
        a, b = h[i], h[i+1]; l = math.dist(a, b); y0 = U((a[0]+b[0])/2, (a[1]+b[1])/2)+.1; doors(A, a, b, y0, dv, .72, 1.62); wall_gear(A, a, b, y0, HC-.15, [(t, .55/l) for t in dv], rng)
    # her mess decks' scuttles, three and three, square lights over them
    for h, i, ts in ((H1, 3, (.18, .44, .58, .86)), (H1, 4, (.1, .19, .28, .64, .73, .82)), (H1, 0, (.15, .35, .75)), (H1, 7, (.2, .5, .8)), (H1, 8, (.3, .6)), (H2, 4, (.6, .72, .84))): a, b = h[i], h[i+1]; ports(A, a, b, U((a[0]+b[0])/2, (a[1]+b[1])/2)+1.6, ts, .2)
    A.tube([(x*1.001, 9.35, z) for x, z in whole(H2[3:])], .03, 4, 'grey')
    for s in (1, -1):
        for x, z, w in ((6.72, -26.6, 1.8), (8.21, -6.6, 1.6)): A.push(T(s*x, U(x, z)+1.55, z) @ RY(s*pi/2)); A.box(w, 1.2, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.2, .04, .06, 0, -.48+.14*k, .09, 'dark') for k in range(8)]; A.pop()
        lines_on(A, side([(5.8, -44.0), (5.9, -40.0), (6.8, -32.2), (6.6, -30.6), (6.6, -23.0)], s), HC, every=1.5); lines_on(A, side([(3.3, -45.4), (4.8, -45.0), (5.75, -44.1)], s), HC, every=1.3); lines_on(A, side([(5.9, 14.2), (3.0, 16.5)], s), HF, every=1.3)
        for x, z in ((6.72, -28.9), (5.6, 11.0)): A.rungs(s*x, U(6.8, z)+.2, (HC if z < 0 else HF)-.1, z, 'x+' if s > 0 else 'x-', .42, .33, .11)
        # the ladder up from her deck abreast the funnel, its landing and the trunk beside it
        A.stairs((s*8.0, U(8, -27), -25.6), (s*7.1, HC, -28.4), .74); A.box(1.1, .08, 1.2, s*7.0, HC-.02, -28.9, .02, 'grey'); A.box(1.0, 1.3, 1.5, s*7.5, U(7.6, -29)+.65, -29.9, .05, 'grey')
        # the cable reels and the boxes on the roof; the engine of each boat's boom
        reel(A, s*5.1, HC, -12.4, .6, 1.5, s*.5); louvred(A, s*5.7, HC, -28.6, 1.5, .62, 1.1); louvred(A, s*4.9, HC, -33.8, 1.3, .6, 1.0); louvred(A, s*4.9, HC, -40.2, 1.9, .6, 1.2)
        with A.at(T(s*4.8, HC, -31.6)):
            A.box(1.5, .3, 1.3, 0, .15, 0, .03, 'grey'); [A.cyl(.62, .12, q*.42, .85, 0, 'x', 28, .02, 'grey') for q in (-1, 1)]; A.cyl(.44, .72, 0, .85, 0, 'x', 24, .01, 'wood'); A.box(.6, .6, .7, -.95*s, .6, .1, .05, 'grey'); A.cyl(.2, .5, -.95*s, 1.0, .1, 'x', 16, .02, 'dark'); A.cyl(.07, 1.7, 0, .85, 0, 'x', 12, .01, 'dark'); [A.beam((q*.62, .2, -.5), (q*.62, .9, 0), .08, .1, 'grey') for q in (-1, 1)]; A.ring(.3, .025, .78*s, .85, 0, 'x', 20, 5, 'dark'); [A.rod((.78*s, .85-c, -d), (.78*s, .85+c, d), .018, 5, 'dark') for c, d in ((.3, 0), (0, .3))]
        trestle(A, s*4.9, HC, -38.2, 0, 2.0, 1.15); trestle(A, s*4.9, HC, -41.8, 0, 2.0, 1.15)
        for x, z, r, h in ((2.2, -24.6, .4, .85), (3.0, -35.0, .44, .85), (1.2, -36.6, .38, .8)): fungo(A, s*x, HC+(.95 if z < -33.6 else 0), z, r, h)
        x, z, v = 5.0, -43.0, HC; A.lathe([(.8, -.02), (.8, .05), (0, .05)], s*x, v-.02, z, 'y', 28, 'grey')
        # what carries the platforms: round posts, the big one under each 152 mm director
        for x, z in ((8.7, 2.0), (8.9, -3.4), (7.4, 5.6)): pillar(A, s*x, U(x, z) if x > 8.1 else HC, FA-.1, z, .11)
        for x, z in ((7.5, 8.2), (7.4, 11.6)): pillar(A, s*x, U(x, z), FB-.45, z, .11)
        A.lathe([(1.18, 0), (1.18, .08), (1.0, .2), (1.0, FB-HF-.5), (1.25, FB-HF-.44)], s*5.0, HF, 13.7, 'y', 36, 'grey'); [psh(A, T(s*5.0, 0, 13.7) @ RY(s*a)) or A.cube(.5, 1.0, .03, 0, HF+1.1, 1.005, 'dark') or [A.cube(.5, .035, .05, 0, HF+.7+.13*k, 1.01, 'grey') for k in range(7)] and 0 or A.pop() for a in (-.5, .9)]
        pillar(A, s*3.2, HF, FB-.45, 16.2, .09); reel(A, s*1.7, HF, 15.2, .6, 1.5, s*.3); louvred(A, s*4.5, HF, 11.0, 1.2, .7, 1.6); louvred(A, s*4.7, HF, 8.2, 1.2, .6, 1.3)
    # the boats' deck: a step up inside the lower one, its low wall lit by a row of scuttles
    b = [(3.3, -49.9), (3.9, -42.0), (4.25, -34.6)]; A.prism(mirror(b), HC-.03, HC+.95, 'grey', top=False, bottom=False); deck_plate(A, mirror(b), HC+.95, .1); ports(A, b[1], b[2], HC+.5, [(k+.5)/5 for k in range(5)], .12); ports(A, b[0], b[1], HC+.5, [(k+.5)/5 for k in range(5)], .12); lines_on(A, [(-3.3, -49.8), (3.3, -49.8)], HC+.95, every=1.3)
    for s in (1, -1): A.stairs((s*3.9, HC, -33.0+.2), (s*3.3, HC+.95, -34.5), .6) if False else None


# ---- her gun platform amidships, on the house of her uptakes ----------------------------------------------------------------------------------
PA = smooth([(6.2, -8.5), (6.9, -6.6), (8.3, -5.0), (9.7, -3.6), (10.0, -2.4), (9.6, -.9), (9.95, .9), (9.6, 2.4), (8.4, 3.6), (7.8, 5.0), (7.5, 6.4)], 3)
UT = [(2.95, -1.8), (3.0, 2.9), (1.5, 3.6), (1.2, 5.3)]                                                                            # the house against her fore funnel, a storey over the guns
def platform_a(out):
    A = P('Gun_Platform'); out.append(A); o = [(3.6, -8.6)]+PA; deck_plate(A, mirror(o), FA, .1)
    for s in (1, -1): q = side(PA, s); scr(A, q, FA-.1, FA+.98, 1.5)
    lines_on(A, [(-6.0, -8.6), (6.0, -8.6)], FA, every=1.3)
    B = [(3.6, -11.4), (4.8, -10.4), (5.3, -7.0), (5.6, 1.0), (5.2, 5.2), (3.4, 6.4)]; A.prism(mirror(B), HC-.02, FA-.09, 'grey', top=False, bottom=False); edge_(A, mirror(B), HC+.06); rng = random.Random(5); A.prism(mirror(B[:2]+[(5.2, -8.6), (3.6, -8.6)]), FA-.12, FA-.09, 'grey', bottom=False)
    for i, dv in ((2, (.25, .7)), (3, (.5,))): a, b = B[i], B[i+1]; l = math.dist(a, b); doors(A, a, b, HC+.1, dv, .68, 1.6); wall_gear(A, a, b, HC+.1, FA-.12, [(t, .5/l) for t in dv], rng); n = max(1, round(l/1.7)); ports(A, a, b, HC+1.62, [(j+.5)/n for j in range(n) if min(abs((j+.5)/n-t) for t in dv) > .8/l], .15)
    for s in (1, -1):
        for z in (-5.4, -3.2, -1.2, .8, 2.6, 4.6):
            x = max(a for a, c in PA if abs(c-z) < 1.2)-.14; A.push(T(0, 0, z)); q = [(s*5.3, FA-.1), (s*x, FA-.1), (s*x, FA-.24), (s*(x-1.2), FA-.42), (s*5.3, FA-.95)]; q = q[::-1] if s > 0 else q; A.plate(q, .06, m=Matrix.Identity(4), c=0, mat='grey'); [A.cyl(.13, .065, s*lerp(5.7, x-1.3, t), FA-.34, 0, 'z', 12, .004, 'dark') for t in (.2, .6)]; A.pop()
    # the uptakes' house: plain plated walls, a railed roof, lockers all along its foot and the funnel's
    walls(A, UT, FA-.02, 15.3); fillet(A, mirror([(0, -1.8)]+UT+[(0, 5.5)])[1:-1] if False else mirror(UT), 15.3, .1); seam(A, UT, (.28, .5), FA, 15.25); edge_(A, mirror(UT), FA+.05)
    for s in (1, -1):
        lines_on(A, side([(2.88, -1.6), (2.93, 2.8), (1.45, 3.5), (1.15, 5.2)], s), 15.31, h=.95, wires=2, every=1.3)
        for k in range(8): z = 2.2-1.12*k; x = 3.02 if z > -2 else 3.02+.2*math.sin(min(1, (-2-z)/3)*pi); A.box(.42, .72, 1.02, s*(x+.2), FA+.38, z, .02, 'grey'); A.cube(.02, .5, .03, s*(x+.415), FA+.4, z+.3, 'dark'); A.box(.48, .04, 1.06, s*(x+.2), FA+.76, z, .01, 'grey')
        A.box(.16, .1, 3.2, s*3.06, FA+1.5, .4, .02, 'grey'); doors(A, UT[0], UT[1], FA+.1, (.86,), .66, 1.6, (s,)); A.rungs(s*3.0, FA+.9, 15.2, 2.1, 'x+' if s > 0 else 'x-', .4, .33, .1)
        for x, z in ((8.4, -2.4), (7.9, 1.2)): A.lathe([(1.0, -.02), (1.0, .05), (.86, .07)], s*x, FA-.02, z, 'y', 32, 'grey')
        A.lathe([(.8, -.02), (.8, .05), (0, .05)], s*6.5, FA-.02, 4.3, 'y', 28, 'grey')
        for x, z, a in ((5.0, 2.9, 1.57), (4.9, -6.4, 1.57)): ready_box(A, s*x, FA, z, 1.0, .8, .5, s*a)
        voicepipes(A, s*4.4, FA, 4.9, s*1.4, 3); cowl(A, s*3.9, FA, 5.7, 0, .3, 1.5)


# ---- the shelf round her tower's foot: lamps along its edge, the light guns' sight in the bay abaft them, the deck before her bridge ------------------
PB = smooth([(7.95, 7.15), (8.2, 7.9), (8.25, 9.6), (8.15, 12.0), (7.85, 14.0), (7.35, 15.5), (6.75, 16.5)], 2)
BK = [(2.6, 7.9), (3.9, 9.4), (4.35, 11.6), (4.9, 13.6), (5.75, 15.2), (6.05, 16.3), (6.05, 17.0), (3.25, 17.05)]           # the block under the deck before her bridge
def pod(p, x, y, z, yaw, tall=0.0):
    """One of the sights along her shelf: a round foot, a bell, a squared head of painted canvas with its window, a lead out of its back."""
    if tall: p.lathe([(.62, 0), (.62, tall), (0, tall)], x, y, z, 'y', 26, 'grey'); p.ring(.63, .03, x, y+tall*.5, z, 'y', 26, 4, 'grey'); y += tall
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.56, 0), (.56, .26), (.5, .34), (.36, .46), (.36, .6), (0, .6)], ax='y', seg=26, mat='grey'); p.ring(.565, .022, 0, .24, 0, 'y', 26, 4, 'grey')
        p.loft([[(a*.3, .56, b*.3) for a, b in ((-1, 1.1), (1, 1.1), (1, -1), (-1, -1))], [(a*.34, .8, b*.36) for a, b in ((-1, 1.1), (1, 1.1), (1, -1), (-1, -1))], [(a*.31, 1.02, b*.32) for a, b in ((-1, 1.1), (1, 1.1), (1, -1), (-1, -1))]], 'canvas'); p.push(T(0, .86, .4) @ RX(-.12)); p.cube(.3, .26, .03, 0, 0, 0, 'black'); p.tube([(-.2, -.15, .015), (.2, -.15, .015), (.2, .15, .015), (-.2, .15, .015)], .022, 4, 'canvas', closed=True); p.pop()
        p.tube([(.1, .8, -.36), (.25, .86, -.6), (.5, .7, -.66), (.58, .1, -.6)], .024, 5, 'dark')
def sight37(p, x, y, z, yaw=0.0):
    """Her light guns' control: a pillar with a broad yoke, two seats, the ringed sight over a box."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.5, 0), (.5, .1), (.2, .2), (.17, .9), (.3, .98), (.3, 1.06), (0, 1.06)], ax='y', seg=22, mat='grey'); p.box(1.3, .12, .2, 0, 1.12, 0, .02, 'grey'); p.box(.62, .5, .5, 0, 1.4, .05, .04, 'grey'); p.cube(.4, .24, .03, 0, 1.44, .31, 'glass'); [p.cyl(.07, .7, q*.52, 1.4, .1, 'z', 12, .01, 'dark') for q in (-1, 1)]
        for q in (-1, 1): p.beam((q*.5, 1.1, 0), (q*.7, .5, -.5), .06, .07, 'grey'); p.box(.34, .07, .32, q*.7, .5, -.55, .02, 'dark'); p.ring(.16, .012, q*.3, 1.8, .2, 'z', 14, 4, 'dark'); p.rod((q*.3, 1.62, .2), (q*.3, 1.66, .2), .012, 4, 'dark')
def director152n(p, x, y, z, yaw=0.0):
    """The 152 mm's director: a round house cut aslant, two periscopes' humps on the slope, the fat rangefinder's drums out of either bow, a hooded lookout on top."""
    with p.at(T(x, y, z) @ RY(yaw)):
        R, n = 1.88, 48; c = [(R*math.sin(a), R*math.cos(a)) for a in [2*pi*i/n for i in range(n)]]; top = lambda b: 2.42-.62*max(0, (b+.35)/(R+.35))**1.15; k = .94
        p.lathe([(2.2, -.12), (2.2, -.02), (0, -.02)], ax='y', seg=44, mat='grey'); p.loft([[(a, 0, b) for a, b in c], [(a, .5, b) for a, b in c], [(a, top(b)-.1, b) for a, b in c], [(a*k, top(b), b*k) for a, b in c], [(a*.5, top(b*.5)+.08, b*.5) for a, b in c], [(a*.02, top(0)+.1, b*.02) for a, b in c]], 'grey'); [p.ring(R+.008, .024, 0, v, 0, 'y', n, 4, 'grey') for v in (.06, .9)]
        for q in (-1, 1):
            with p.at(T(q*.52, 0, 0)):
                p.loft([[(a, top(b)-.08, b) for a, b in ((-.4, .95), (.4, .95), (.4, -.2), (-.4, -.2))], [(a, y_, b) for a, b, y_ in ((-.38, .62, top(.62)+.62), (.38, .62, top(.62)+.62), (.38, -.15, 2.52), (-.38, -.15, 2.52))]], 'grey'); p.push(T(0, top(.8)+.26, .8) @ RX(-.48)); p.cyl(.15, .05, 0, 0, .0, 'z', 16, .006, 'black'); p.ring(.17, .025, 0, 0, .02, 'z', 16, 4, 'grey'); p.pop()
            with p.at(T(0, 1.05, .35) @ RY(q*1.0)): p.lathe([(.46, 1.3), (.46, 1.98), (.43, 2.07), (.34, 2.12), (0, 2.15)], ax='z', seg=30, mat='grey'); p.ring(.47, .03, 0, 0, 1.94, 'z', 30, 5, 'dark'); p.ring(.52, .045, 0, 0, 1.74, 'z', 30, 5, 'grey')
            with p.at(RY(q*.3)): p.cyl(.1, .05, 0, 1.05, R+.0, 'z', 14, .006, 'black'); p.ring(.12, .022, 0, 1.05, R+.01, 'z', 14, 4, 'grey')
        with p.at(T(.1, 2.42, -.75)): p.box(.95, .62, .85, 0, .26, 0, .08, 'canvas'); p.cube(.66, .36, .03, 0, .3, .43, 'grey'); [p.cube(.17, .32, .03, q*.17, .3, .45, 'black') for q in (-1, 1)]
        p.rungs(0, .2, 2.2, -R, 'z-', .4, .33, .1); [psh(p, RY(a)) or p.cube(.05, 1.9, .02, 0, 1.1, R+.0, 'grey') or p.pop() for a in (1.9, 2.5, -1.9, -2.5)]
def tower_foot(out):
    B = P('Tower_Foot'); out.append(B); o = [(2.6, 7.0), (3.9, 7.6), (4.3, 9.0), (4.3, 13.6), (3.4, 15.0), (2.0, 15.6)]; B.prism(mirror(o), HF-.02, FB-.35, 'grey', top=False, bottom=False); edge_(B, mirror(o), HF+.06); rng = random.Random(9)
    for i, dv in ((2, (.3, .75)), (4, (.6,))): a, b = o[i], o[i+1]; l = math.dist(a, b); doors(B, a, b, HF+.1, dv, .68, 1.6); wall_gear(B, a, b, HF+.1, FB-.4, [(t, .5/l) for t in dv], rng)
    # the shelf: a deep plated edge, low along the lamps, the screen of the bay abaft them standing up from it
    f = [(2.6, 7.15)]+PB+[(6.6, 16.95), (3.25, 17.05)]; B.prism(mirror(f), FB-.6, FB, 'grey', top=False); B.prism(mirror(f), FB, FB+.001, 'deck', bottom=False); edge_(B, mirror(f), FB-.58, .045)
    for s in (1, -1):
        scr(B, side(PB, s), FB-.05, FB+.32, 1.6); i = next(k for k, q in enumerate(PB) if q[1] > 9.9); bay = [(6.9, 7.15)]+PB[:i]; scr(B, side(bay, s), FB, FB+1.45, 1.5); scr(B, side([PB[i-1], (6.3, 10.8)], s), FB, FB+1.9, 1.5); scr(B, side([(6.0, 7.6), (6.0, 9.0)], s), FB, FB+1.5, 1.5)
        sight37(B, s*6.95, FB, 8.5, s*1.2); stand_box(B, s*7.6, FB, 9.3, s*1.2, 1)
        for x, z, a in ((6.5, 15.4, .1), (6.95, 14.25, .25), (7.2, 13.1, .4), (7.25, 11.95, .5), (7.05, 10.85, .6)): pod(B, s*x, FB, z, s*a)
        pod(B, s*5.75, FB, 11.7, s*.5, .75); B.tube([(s*8.19, FB-.1, 11.9), (s*8.2, FB-.16, 13.4), (s*7.8, FB-.16, 14.6)], .03, 5, 'dark'); B.tube([(s*8.2, FB+.3, 12.9), (s*8.24, FB-.46, 12.9), (s*8.0, HF+.3, 12.8)], .03, 5, 'dark')
        # the post of the 152 mm's director up through it, its ladder, the trestles abaft her tower
        B.lathe([(1.15, 0), (1.05, .1), (1.05, FP-FB-.5), (1.5, FP-FB-.16), (1.5, FP-FB-.1)], s*5.55, FB, 14.1, 'y', 34, 'grey'); director152n(B, s*5.6, FP+.14, 14.25, s*.12)
        B.stairs((s*3.3, FB, 6.9+.5), (s*2.2, Y1-.05, 9.6), .6) if False else None
        for z in (8.2, 9.0): B.beam((s*3.0, FB, z), (s*3.0, FB+1.5, z), .07, .07, 'grey'); B.rod((s*3.0, FB+1.5, z), (s*3.9, FB, z), .035, 5, 'grey')
        B.beam((s*3.0, FB+1.5, 8.0), (s*3.0, FB+1.5, 9.2), .07, .07, 'grey')
    # the block before her bridge, the deck on it with its rail, and at either end a lookout's box in two bays, the recognition lamp's red shutter on its face
    walls(B, BK, FB-.01, FP); B.prism(mirror(BK), FP-.06, FP, 'grey', top=False); B.prism(mirror(BK), FP, FP+.001, 'deck', bottom=False); edge_(B, mirror(BK), FP-.02, .04, 1.001); seam(B, [BK[-1], (-BK[-1][0], BK[-1][1])], (.2, .5, .8), FB-.4, FP, .06, (1,)); ports(B, (3.2, 17.05), (-3.2, 17.05), FP-.75, (.3, .7), .15, (1,)); lines_on(B, [(3.15, 16.98), (-3.15, 16.98)], FP, h=.95, wires=3, every=.95)
    for s in (1, -1):
        # its front stands out over the wall below on a long flare, its outer end goes straight back; a tall screen behind the front and one across its back shut it in two
        lo, up_ = [(6.05, 16.3), (6.05, 17.0), (3.2, 17.05), (3.2, 16.9)], [(6.05, 16.3), (6.05, 17.82), (3.2, 17.7), (3.2, 16.9)]; B.loft([[(s*x, y, z) for x, z in (q if s > 0 else q[::-1])] for q, y in ((lo, FB+.25), (up_, 15.75), (up_, FP))], 'grey'); B.prism(side(up_[::-1], s), FP, FP+.001, 'deck', bottom=False)
        scr(B, side([(6.05, 16.35), (6.05, 17.82), (3.2, 17.7), (3.2, 16.6)], s), FP-.02, FP+.88, 3.0)
        for x0, x1, z, h in ((3.85, 4.8, 17.15, 1.68), (4.95, 6.05, 16.45, 1.25)): B.box(x1-x0, h, .05, s*(x0+x1)/2, FP+h/2, z, .01, 'grey'); B.tube([(s*x0, FP+h, z), (s*x1, FP+h, z)], .035, 5, 'grey')
        B.beam((s*3.22, FP+.88, 17.6), (s*3.9, FP+1.66, 17.15), .05, .06, 'grey'); glasses(B, s*3.75, FP, 16.75, s*.2, .95); glasses(B, s*5.4, FP, 17.15, s*.6, .9)
        B.push(T(s*6.05, FP+.5, 17.12) @ RY(s*pi/2)); B.box(1.1, .56, .12, 0, 0, .05, .02, 'grey'); [B.cube(.95, .1, .05, 0, -.18+.12*k, .12, 'red') for k in range(4)]; B.pop()


# ---- her bridge: two storeys of broad windows in one round front, a wing to each, the roof with the loop on its point --------------------------------
ARC = [(4.5*math.sin(a), 11.95+4.5*math.cos(a)) for a in [.56*(1-k/7) for k in range(7)]]                                       # the round front, its corner to the middle
BU = [(1.7, 8.6), (2.7, 9.5), (3.35, 10.7), (3.6, 12.0), (3.5, 13.2), (3.05, 14.2), (2.5, 14.95)]                             # the upper storey's side abaft it
BL = [(1.7, 8.8), (2.75, 9.7), (3.0, 10.8), (2.95, 12.6), (2.7, 14.2), (2.45, 15.0)]                                           # the lower one's
BASE = [(1.9, 8.4), (3.2, 9.6), (4.0, 11.2), (4.15, 12.6), (3.8, 14.0), (3.15, 15.1)]                                          # the trunk they stand on
W1 = smooth([(1.95, 7.35), (2.95, 8.5), (3.75, 9.9), (4.25, 11.4), (4.42, 12.8), (4.15, 14.2), (3.5, 15.1)], 3)
W2 = [(3.95, 7.4), (4.02, 9.6), (3.75, 11.4), (3.3, 13.4), (2.95, 15.15)]
RF = [(1.6, 7.4), (2.05, 7.45), (2.1, 9.0), (2.75, 9.5), (3.42, 10.7), (3.66, 12.0), (3.56, 13.2), (3.1, 14.25), (2.55, 15.1), (1.75, 16.0), (1.42, 16.7), (1.4, 17.6), (1.1, 18.35), (.45, 18.7)]
def panes(p, o, y, h, n, gap=.13):
    """A row of n broad lights let into a wall close together, each in its frame, a wiper on one in three."""
    for i in range(n):
        x, z, a = on_wall(o, (i+.5)/n); l = sum(math.dist(u, v) for u, v in zip(o, o[1:])); W = l/n-gap
        with p.at(T(x, y, z) @ RY(a)):
            p.cube(W, h, .03, 0, 0, .018, 'glass'); p.tube([(-W/2, -h/2, .035), (W/2, -h/2, .035), (W/2, h/2, .035), (-W/2, h/2, .035)], .03, 4, 'grey', closed=True)
            if i % 3 == 1: p.beam((-W*.25, h*.45, .05), (W*.2, -h*.2, .05), .014, .014, 'dark')
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 26; front = whole(ARC)[:-1] if False else ARC+[(0.0, 16.45)]; fr_ = front+[(-x, z) for x, z in reversed(front[:-1])]
    walls(B, BASE+front[:-1], FP-.02, Y1); walls(B, BL+front[:-1], Y1-.02, Y2); walls(B, BU+front[:-1], Y2-.02, YT-.05); B.prism(mirror(BASE+front[:-1]), Y1-.14, Y1-.05, 'grey'); B.prism(mirror(BU+front[:-1]), Y2-.12, Y2-.03, 'grey')
    for y in (FP+.06, FP+1.35, 18.72, 20.55): B.tube([(x*1.003, y, 11.95+(z-11.95)*1.003) for x, z in (mirror(BASE+front[:-1]) if y < Y1 else fr_)], .026, 5, 'grey', closed=y < Y1)
    for y in (19.02, 20.08, 20.92, 22.0): B.tube([(x*1.004, y, 11.95+(z-11.95)*1.004) for x, z in fr_], .03, 5, 'grey')
    panes(B, fr_, 19.55, .84, 9); panes(B, fr_, 21.45, .9, 9)
    for s in (1, -1):
        for y, h, o in ((19.55, .84, BL), (21.45, .9, BU)): a, b = o[-1], front[0]; q = [(s*a[0], a[1]), (s*b[0], b[1])] if s > 0 else [(s*b[0], b[1]), (s*a[0], a[1])]; panes(B, q, y, h, 1, .36)
        # the wings: a deck and a plain screen; the upper's fore part with the lamp's red shutter, its after part a canvas dodger
        w2 = W2; f2 = [(1.5, 7.4)]+w2+[(2.4, 15.3)]; B.prism(side(f2, s), Y1-.1, Y1, 'grey', top=False); B.prism(side(f2, s), Y1, Y1+.001, 'deck', bottom=False); scr(B, side(w2+[(2.45, 15.4)], s), Y1-.1, Y1+1.2, 1.5); lines_on(B, side([(1.6, 7.45), (3.9, 7.45)], s), Y1, h=1.0, wires=3, every=1.1)
        f1 = [(1.5, 7.5)]+W1+[(2.75, 15.6), (2.2, 15.6)]; B.prism(side(f1, s), Y2-.1, Y2, 'grey', top=False); B.prism(side(f1, s), Y2, Y2+.001, 'deck', bottom=False); j = len(W1)//2+2; scr(B, side(W1[j:]+[(2.75, 15.6), (2.42, 15.72)], s), Y2-.1, Y2+.92, 1.4); q = outset(side(W1[:j+1], s), .012, False); B.wall(q, Y2-.1, Y2+.92, .035, mat='canvas'); B.tube([(x, Y2+.92, z) for x, z in q], .042, 5, 'canvas'); B.tube([(x, Y2-.07, z) for x, z in q], .04, 5, 'grey')
        x, z = 4.36, 13.6; B.push(T(s*x, Y2+.5, z) @ RY(s*1.42)); B.box(1.05, .5, .12, 0, .08, .05, .02, 'grey'); [B.cube(.92, .09, .05, 0, -.08+.11*k, .13, 'red') for k in range(4)]; B.pop()
        # what stands on them: glasses, a lamp on the upper screen, pelorus, the slit and lamp on the wall, ladders, posts
        glasses(B, s*3.6, Y1, 8.4, s*1.7); glasses(B, s*3.45, Y1, 10.2, s*1.5); glasses(B, s*3.0, Y2, 9.4, s*2.0); signal12(B, s*3.55, Y2, 14.15, s*.5, .95); glasses(B, s*3.95, Y2, 11.2, s*1.6); stand_box(B, s*2.9, Y1, 9.2, s*2.0, 1)
        for o_, t_, y in ((BU, .78, 21.72), (BL, .62, 19.6)): x, z, a = on_wall(o_, t_); slit(B, s*x, y, z, s*a)
        for i_ in (1, 3): a, b = BU[i_], BU[i_+1]; ports(B, a, b, 21.3, (.5,), .15, (s,))
        doors(B, BU[1], BU[2], Y2+.1, (.5,), .62, 1.6, (s,)); doors(B, BL[1], BL[2], Y1+.1, (.5,), .62, 1.6, (s,)); doors(B, BASE[1], BASE[2], FP-1.98, (.5,), .62, 1.6, (s,)) if False else None
        pillar(B, s*3.75, FB, Y1-.1, 8.6, .09); pillar(B, s*1.85, Y1, YT-.1, 7.5, .06)
        B.stairs((s*3.1, FB, 5.9+.9), (s*3.1, Y1, 7.5+1.6), .62) if False else None
        for z in (9.4, 11.2, 13.0): bracket(B, (s*(3.9 if z > 10 else 3.1), z), (s*(4.0 if z < 11 else 3.5), z), Y1-.1, .6, .05) if z < 11 else None
        for z in (10.4, 12.2, 13.6): x = max(a for a, c in W1 if abs(c-z) < .9)-.1; bracket(B, (s*2.95, z), (s*x, z), Y2-.1, .62, .05)
        x, z, a = on_wall(BU, .9); B.push(T(s*x, 20.9, z) @ RY(s*a)); [B.box(.14, .2, .16, -.2+.2*k, .1, .1, .02, 'grey') for k in range(3)]; B.box(.8, .05, .24, 0, -.04, .1, .01, 'grey'); B.pop()
        x, z, a = on_wall(BU, .6); B.push(T(s*x, 21.55, z) @ RY(s*a)); B.box(.5, .06, .26, 0, .18, .13, .01, 'dark'); B.pop()
    B.stairs((3.1, FA+.02, 6.2), (2.9, FB, 7.5), .6); B.stairs((-3.1, FA+.02, 6.2), (-2.9, FB, 7.5), .6); B.stairs((.9, Y1, 4.9+1.4), (.9, Y2, 7.5), .6) if False else None
    # the roof: round over the front, out to a point ahead with the finder's loop on it, and a landing abaft
    fillet(B, mirror(RF), YT, .1); [lines_on(B, side([(2.0, 7.5), (2.05, 8.9)], s), YT, h=1.0, wires=2, every=1.0) for s in (1, -1)]; lines_on(B, [(-2.0, 7.48), (2.0, 7.48)], YT, h=1.0, wires=2, every=1.0); g = [(x*.965, z if z < 16 else z-.06) for x, z in RF if z > 14.9]; lines_on(B, whole(g), YT, h=1.0, wires=3, every=.8)
    with B.at(T(0, YT, 17.95) @ RY(.75)): B.lathe([(.26, 0), (.2, .25), (.12, 1.0), (.09, 1.3), (0, 1.3)], ax='y', seg=18, mat='grey'); B.ring(.44, .035, 0, 1.76, 0, 'z', 32, 6, 'dark'); B.box(.18, .16, .18, 0, 1.3, 0, .02, 'grey')
    B.locker(.75, YT, 17.2, .55, .75, .5, 0, 'grey'); B.locker(-.7, YT, 17.0, .5, .6, .45, 0, 'grey'); B.cyl(.14, .1, .75, YT+.84, 17.2, 'y', 16, .01, 'brass'); pelorus(B, -.6, YT, 17.3)
    for s in (1, -1): B.rod((s*1.3, YT+1.0, 17.5), (s*1.75, YT+2.1, 15.4), .025, 5, 'rail'); bracket(B, (s*.6, 16.4), (s*.9, 17.8), YT-.1, .8, .05)


# ---- her tower: an oval house, a round neck, two storeys each with its rangefinder's box out of either quarter, the open top with the domed house in it ----
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 30; n = 64
    o0, o1 = egg(2.16, 12.6, 3.1, 3.75), egg(2.24, 12.6, 3.1, 3.8); B.loft([[(x, YT-.02, z) for x, z in o0], [(x, 23.2, z) for x, z in o1], [(x, 24.33, z) for x, z in o1]], 'grey', caps=False); B.prism(o1, 24.2, 24.33, 'grey', top=False); B.prism(o1, 24.33, 24.331, 'deck', bottom=False); edge_(B, o1, 24.32, .04); edge_(B, o0, YT+.06); edge_(B, o1, 23.2, .022)
    for i in range(0, 44, 5): x, z = o1[i]; x2, z2 = o1[(i+1) % 44]; a = math.atan2(x/2.24**2, (z-12.6)/3.4**2); B.push(T(x, 0, z) @ RY(a)); B.cube(.05, 2.0, .016, 0, 23.25, .004, 'grey'); B.pop()
    for a_ in (.22, .8, 1.55, 2.4):
        for s in (1, -1): t = a_; x, z = s*2.24*math.sin(t), 12.6+math.cos(t)*(3.1 if math.cos(t) > 0 else 3.8); slit(B, x, 23.98, z, s*math.atan2(math.sin(t)/2.32, math.cos(t)/3.5), .5, .17)
    with B.at(T(0, 0, 8.84) @ RY(pi)): B.door(0, YT+.08, 0, 'z+', .62, 1.6)
    B.lathe([(1.78, 24.3), (1.71, 24.42), (1.71, 25.96)], 0, 0, 12.0, 'y', 52, 'grey'); [B.ring(1.72, .022, 0, y, 12.0, 'y', 52, 4, 'grey') for y in (24.5, 25.4)]
    # the sight on the oval house's roof before the neck: a pillar, its seat's plate standing out ahead
    with B.at(T(0, 24.33, 14.85)): B.lathe([(.42, 0), (.4, .3), (.28, .4), (.26, .95), (0, .95)], ax='y', seg=22, mat='grey'); B.box(.34, .75, .34, 0, 1.2, -.05, .03, 'grey'); B.prism([(-.55, .1), (-.2, 1.15), (.2, 1.15), (.55, .1)][::-1], .86, .92, 'grey'); [B.rod((q*.3, .9, -.1), (q*.2, 1.75, -1.1), .035, 5, 'grey') for q in (-1, 1)]
    for lo, y0, y1, r, zc, rb, cor in ((1, 25.94, 27.95, 3.11, 11.66, 2.75, (2.4, 11.9)), (2, 28.66, 30.9, 3.2, 11.6, 3.05, (2.45, 11.95))):
        B.lathe([(0, y0-.02), (rb-.2, y0-.02), (rb, y0+.02), (r-.03, y0+.2), (r, y0+.3), (r, y1-.05), (r-.06, y1), (0, y1)], 0, 0, zc, 'y', n, 'grey'); [B.ring(r+.008, .024, 0, y, zc, 'y', n, 4, 'grey') for y in (y1-.07,)]
        for a in (.0, .5, -.5, 1.02, -1.02, 2.6, -2.6): B.push(T(0, 0, zc) @ RY(a)); B.cube(.05, y1-y0-.75, .016, 0, (y0+y1)/2+.32, r+.002, 'grey'); B.pop()
        for s in (1, -1):
            # the box: its fore face with the shutters, its square outer face, its roof at the storey's own level
            Q = [(1.2, zc-2.45), (3.95, zc-2.35), (4.02, zc-2.25), (4.2, zc-.42), (4.14, zc-.3), (2.42, zc+.28)]; B.loft([[(s*x, y, z) for x, z in side([(x*k, zc+(z-zc)*k) for x, z in Q], 1)][::1 if s > 0 else -1] for y, k in ((y0+.12, .985), (y0+.22, 1.0), (y1-.1, 1.0), (y1-.012, .985))], 'grey'); [B.tube([(s*x*1.004, y, zc+(z-zc)*1.004) for x, z in Q[1:]], .028, 5, 'grey') for y in (y0+.22, y1-.06)]; [B.tube([(s*Q[i][0]*1.002, y0+.2, Q[i][1]), (s*Q[i][0]*1.002, y1-.08, Q[i][1])], .03, 5, 'grey') for i in (1, 4)]
            a, b = (4.14, zc-.3), (2.42, zc+.28); w = math.atan2(s*(a[1]-b[1])*-1, (a[0]-b[0])); m = (lerp(b[0], a[0], .62), lerp(b[1], a[1], .62)); nrm = math.atan2(s*(b[1]-a[1]), a[0]-b[0])
            with B.at(T(s*m[0], 0, m[1]) @ RY(nrm)):
                for yy, h in (((y0+1.12, 1.35),) if lo == 1 else ((y1-.68, .86), (y1-1.62, .86))): B.cube(.56, h, .03, 0, yy, .012, 'black'); B.tube([(-.3, yy-h/2, .03), (.3, yy-h/2, .03), (.3, yy+h/2, .03), (-.3, yy+h/2, .03)], .03, 4, 'grey', closed=True); B.push(T(-s*.08, yy+.06, .06) @ RX(-.06)); B.box(.44, h*.86, .05, 0, 0, 0, .02, 'grey'); B.pop()
            for z in (zc-1.9, zc-1.35, zc-.8): B.push(T(s*lerp(4.02, 4.2, (z-(zc-2.25))/1.83), 0, z) @ RY(s*(pi/2-.1))); B.cube(.05, y1-y0-.4, .016, 0, (y0+y1)/2+.06, .006, 'grey'); B.pop()
            # the eyes of it: two slits and a scuttle with its lid thrown back each side
            for k, a in enumerate((.2, .44, .84) if lo == 2 else (.2, .47, .84)):
                with B.at(T(0, y1-.52 if lo == 2 else y1-.28, zc) @ RY(s*a)):
                    if k < 2: (B.cube(.17, .38, .03, 0, 0, r+.012, 'black'), B.tube([(-.13, -.22, r+.03), (.13, -.22, r+.03), (.13, .22, r+.03), (-.13, .22, r+.03)], .026, 4, 'grey', closed=True), B.box(.16, .38, .05, .2*s, 0, r+.05, .015, 'grey')) if k or lo == 2 else None
                    else: B.cyl(.13, .03, 0, 0, r+.01, 'z', 16, .004, 'black'); B.ring(.15, .026, 0, 0, r+.02, 'z', 16, 5, 'grey'); B.cyl(.16, .04, s*.36, 0, r+.05, 'z', 16, .01, 'grey')
        with B.at(T(0, y1-.1, zc) @ RY(-.4)): B.box(.44, .3, .34, 0, 0, r+.12, .03, 'grey'); B.cube(.26, .13, .03, 0, .02, r+.3, 'glass'); B.box(.2, .42, .2, 0, -.34, r+.1, .03, 'grey')
        with B.at(T(0, 0, zc) @ RY(2.7)): B.rungs(0, y0+.5, y1-.05, r, 'z+', .36, .33, .1)
        with B.at(T(0, 0, zc) @ RY(pi)): B.door(0, y0+.7 if lo == 1 else y0+.6, r, 'z+', .56, 1.3)
    B.lathe([(2.55, 27.93), (2.55, 28.7)], 0, 0, 11.75, 'y', 52, 'grey')                                                            # the neck between the two
    # the open top: a round screen leaning out a little, its floor, the house in it under a low cone, slits all round
    zc = 11.75; B.lathe([(2.95, 30.86), (3.05, 30.92), (3.18, 32.58), (3.14, 32.62), (3.1, 32.58), (2.97, 31.05), (0, 31.05)], 0, 0, zc, 'y', n, 'grey'); [B.ring(3.1+.02*i, .03, 0, y, zc, 'y', n, 5, 'grey') for i, y in enumerate((30.98,))]; B.ring(3.14, .05, 0, 32.6, zc, 'y', n, 5, 'grey'); [psh(B, T(0, 0, zc) @ RY(2*pi*k/12)) or B.beam((0, 31.1, 2.95), (0, 32.5, 3.1), .05, .07, 'grey') or B.pop() for k in range(12)]; B.prism(circ(2.95, 0, zc, 48), 31.06, 31.065, 'deck', bottom=False)
    z = 12.0; B.lathe([(1.97, 31.05), (1.97, 33.32), (2.05, 33.36), (2.05, 33.44), (1.9, 33.5), (.75, 33.95), (0, 34.0)], 0, 0, z, 'y', 48, 'grey'); [B.ring(1.98, .022, 0, y, z, 'y', 48, 4, 'grey') for y in (31.6, 32.5)]
    for k, a in enumerate((.12, .72, -.5, 1.5, -1.3, 2.3, -2.2)): B.push(T(0, 0, z) @ RY(a)); slit(B, 0, 33.02, 1.97, 0, .46, .17); B.pop()
    for a in (.95, -.9): B.push(T(0, 0, z) @ RY(a)); B.cyl(.17, .26, 0, 32.55, 2.08, 'z', 18, .02, 'grey'); B.cyl(.13, .03, 0, 32.55, 2.22, 'z', 16, .004, 'dark'); B.pop()
    with B.at(T(0, 33.9, 12.5)): B.lathe([(.34, 0), (.34, .5), (.26, .62), (0, .66)], ax='y', seg=22, mat='grey'); B.cyl(.19, .14, 0, .34, .32, 'z', 18, .01, 'dark'); B.ring(.27, .03, -.35, .95, .1, 'z', 22, 5, 'dark'); B.rod((-.35, .2, .1), (-.35, .7, .1), .02, 5, 'dark')
    # the set: two boxes one on the other on a turning stool behind the cone, a small array over them, a railed stand
    B.lathe([(.22, 33.5), (.2, 34.5), (0, 34.5)], 0, 0, 10.7, 'y', 20, 'grey'); o = circ(1.15, 0, 9.95, 28); B.prism(o, 34.55, 34.72, 'grey', top=False); B.prism(o, 34.72, 34.721, 'deck', bottom=False); edge_(B, [(x, z) for x, z in o], 34.64, .05, 1.0); [B.rod((q*.1, 33.9, 10.55), (q*.5, 34.55, 9.3), .05, 6, 'grey') for q in (-1, 1)]; stanchions(B, [(x*.96, 34.72, 9.95+(z-9.95)*.96) for x, z in o[5:24]], h=.75, wires=2, every=.7)
    B.lathe([(.5, 0), (.46, .1), (.3, .2), (.26, .5), (0, .5)], 0, 34.72, 9.6, 'y', 24, 'grey')
    for y in (35.3, 36.36):
        B.box(1.6, .94, .12, 0, y+.47, 9.95, .01, 'dark'); w0, w1, h0, h1 = .8, .82, .47, .46; [B.box(.05, .96, 1.25, q*.8, y+.47, 9.3, .01, 'canvas') for q in (-1, 1)]; [B.box(1.6, .05, 1.25, 0, y+.47+q*.46, 9.3, .01, 'canvas') for q in (-1, 1)]; B.box(1.5, .86, .05, 0, y+.47, 8.72, .01, 'canvas')
        [B.rod((lerp(-.7, .7, i/5), y+.06, 10.03), (lerp(-.7, .7, i/5), y+.88, 10.03), .012, 4, 'grey') for i in range(6)]
    B.tube([(0, 37.28, 9.1), (0, 39.1, 9.1)], .045, 6, 'grey'); B.rod((-.5, 39.1, 9.1), (.5, 39.1, 9.1), .03, 5, 'grey'); [B.rod((q*.9, 38.0+k*.35, 9.1), (0, 38.0+k*.35, 9.1), .018, 4, 'grey') for k in range(3) for q in (-1,)]; B.rod((-.9, 37.95, 9.1), (-.9, 38.75, 9.1), .018, 4, 'grey')


# ---- her foremast: the house of her signal flags it stands on, the big lamps' platform, the lookouts' box, the yards --------------------------------------
MZ = 4.4
def foremast(out):
    M = P('Foremast'); out.append(M); M.lathe([(.9, 15.3), (.62, 15.42), (.56, 15.6), (.56, 17.7)], 0, 0, 4.2, 'y', 32, 'grey')
    o = circ(2.48, 0, 3.65, 40); M.lathe([(.56, 17.2), (1.2, 17.62), (2.36, 17.68)], 0, 0, 3.65, 'y', 40, 'grey'); fillet(M, o, 17.8, .12); stanchions(M, [(x*.975, 17.8, 3.65+(z-3.65)*.975) for x, z in o+o[:1]], h=1.0, wires=3, every=1.1)
    h = [(.75, 2.15), (1.3, 2.5), (1.62, 3.1), (1.72, 3.8), (1.66, 4.62)]; walls(M, h, 17.79, 19.75); fillet(M, mirror(h), 19.8, .09); edge_(M, mirror(h), 17.85)
    for s in (1, -1):
        for i in (0, 1, 2): a, b = h[i], h[i+1]; rows = 7; l = math.dist(a, b); [psh(M, T(s*x, 18.8, z) @ RY(s*w)) or M.cube(l*.92, 1.7, .02, 0, 0, .012, 'dark') or [M.cube(l*.92/rows*.72, .2, .03, -l*.46+l*.92*(c+.5)/rows, -.72+.245*r, .03, ('red', 'white', 'blue', 'yellow', 'canvas')[(c*3+r*2+i) % 5]) for c in range(rows) for r in range(7)] and 0 or M.pop() for x, z, w in (wallspot(a, b, .5),)]
        M.port(s*1.1, 19.05, 4.62, 'z+', .15)
    # the mast: a stout post to the lookouts' box, a pole over it
    pole(M, (0, 19.8, MZ), (0, 32.5, 5.3), lambda y: .52 if y < 29 else .46); [M.ring(.53, .03, 0, y, lerp(MZ, 5.3, (y-19.8)/12.7), 'y', 24, 5, 'grey') for y in (21.0, 27.2, 29.6)]; mz = lambda y: lerp(MZ, 5.3, (y-19.8)/12.7); [M.tube([(-.2, y, mz(y)+.48), (-.2, y, mz(y)+.58), (.2, y, mz(y)+.58), (.2, y, mz(y)+.48)], .016, 4, 'rail') for y in [25.6+.36*k for k in range(19)]]
    M.cyl(.24, 1.5, .78, 31.1, 5.2, 'y', 18, .03, 'grey'); M.rod((.4, 31.6, 5.2), (.78, 31.6, 5.2), .05, 6, 'grey')
    # the lamps' platform between mast and tower, its canvas dodger, a box out on the outboard corner, its struts
    a = smooth([(1.6, 3.7), (2.9, 4.2), (3.2, 5.3), (3.1, 6.8), (2.5, 8.2), (1.6, 9.9)], 3); v = 24.2; fillet(M, mirror([(.9, 3.6)]+a+[(1.3, 10.6)]), v, .12)
    for s in (1, -1):
        q = outset(side(a, s), .012, False); M.wall(q, v-.1, v+1.05, .035, mat='canvas'); M.tube([(x, v+1.05, z) for x, z in q], .042, 5, 'canvas'); M.tube([(x, v-.1, z) for x, z in q], .05, 5, 'grey'); [M.beam((x*.985, v, z), (x*.985, v+1.0, z), .05, .05, 'grey') for x, z in q[1::3]]
        M.lathe([(.7, 0), (.7, .04)], s*2.35, v, 6.3, 'y', 30, 'grey'); M.box(.5, .62, .95, s*4.95, v+.0, 6.05, .03, 'canvas'); [M.beam((s*3.3, v-.06, z), (s*4.75, v-.1, 6.05), .07, .08, 'grey') for z in (5.4, 6.7)]
        M.rod((s*.4, 22.3, mz(22.3)), (s*2.9, v-.12, 5.0), .06, 7, 'grey'); M.rod((s*.3, 22.9, mz(22.9)+.3), (s*2.0, v-.12, 8.0), .05, 6, 'grey'); M.box(.34, .8, .34, s*1.35, v+.4, 4.3, .03, 'grey')
    lines_on(M, [(-.9, 3.65), (.9, 3.65)], v, every=.9, h=1.0); M.prism([(.9, 10.3), (-.9, 10.3), (-.9, 11.2), (.9, 11.2)][::-1], v-.02, v+.02, 'grey')
    # the lookouts' box, the long trussed arms out from under it with the manoeuvring lanterns standing on their ends
    z = 5.35; o = [(.86, z-.75), (.86, z+.75), (-.86, z+.75), (-.86, z-.75)]; M.prism(o, 32.3, 32.48, 'grey'); M.prism(o, 32.45, 33.55, 'grey', top=False, bottom=False); M.tube([(x, 33.55, c) for x, c in o], .045, 5, 'grey', closed=True); M.prism([(x*.9, z+(c-z)*.9) for x, c in o], 33.3, 33.32, 'deck', bottom=False); M.cube(.05, 1.0, .03, 0, 33.0, z+.76, 'grey'); [M.cube(.03, 1.0, .05, q*.87, 33.0, z, 'grey') for q in (-1, 1)]
    for s in (1, -1):
        e = (s*5.5, 32.25, z-.1)
        for c in (-.42, .42): M.tube([(s*.5, 32.3, z+c), (s*5.5, 32.28, z-.1+c*.35)], .05, 6, 'grey')
        M.tube([(s*.4, 31.5, mz(31.5)), (s*3.0, 31.85, z-.05), e], .045, 6, 'grey')
        for k in range(8): x = .9+k*.58; w = .42*(1-.65*x/5.5); yb = lerp(31.55, 32.2, x/5.5); M.rod((s*x, 32.3, z-w), (s*x, 32.3, z+w), .018, 4, 'grey'); [M.rod((s*x, 32.3, z+q*w), (s*(x+.29), yb, z-.05), .018, 4, 'grey') for q in (-1, 1)]; M.rod((s*(x+.58), 32.3, z), (s*(x+.29), yb, z-.05), .018, 4, 'grey')
        for x in (1.48, 2.64, 3.8, 4.38): M.lathe([(.03, .1), (.08, -.08), (.08, -.16), (0, -.26)], s*x, 32.22, z, 'y', 8, 'grey')
        M.tube([(s*5.3, 32.3, z-.1), (s*5.3, 33.72, z-.1)], .05, 6, 'grey'); [M.ring(r, .02, s*5.3, 33.95+y, z-.1, 'y', 14, 4, 'dark') for r, y in ((.12, -.3), (.24, -.12), (.27, .1), (.2, .34), (.06, .5))]; M.lathe([(.14, -.3), (.2, 0), (.14, .36), (0, .4)], s*5.3, 33.95, z-.1, 'y', 12, 'glass')
        M.box(.3, .5, .3, s*1.1, 32.75, z+.5, .03, 'dark')
    pole(M, (0, 33.3, z-.55), (0, 47.2, 4.3), lambda y: lerp(.19, .07, (y-33.3)/13.9)); tz = lambda y: lerp(z-.55, 4.3, (y-33.3)/13.9); yard_on(M, 40.7, tz(40.7), 5.5, .08); yard_on(M, 45.5, tz(45.5), 3.0, .05, drops=(.5, .9))
    for s in (1, -1): M.lathe([(.1, 0), (.17, .08), (.17, .62), (.22, .66), (.1, .84), (0, .86)], s*5.1, 40.76, tz(40.7), 'y', 14, 'glass')
    for y in (34.8, 36.8, 38.2): [M.box(.2, .3, .2, q*.3, y, tz(y), .03, 'grey') for q in (-1, 1)]; M.beam((-.3, y-.1, tz(y)), (.3, y-.1, tz(y)), .05, .05, 'grey')
    M.lathe([(.07, 0), (.16, .08), (.16, .26), (.08, .38), (0, .4)], 0, 47.1, 4.3, 'y', 14, 'dark')


# ---- her funnels: a round-edged collar, and over it a narrower throat cut off on one slant, spokes across its mouth --------------------------------------------
def funnels(out):
    A = P('Funnels'); out.append(A); N = 64
    for zc, yb, yr, tf, ta in ((-4.3, FA, 22.85, 25.3, 23.6), (-18.72, HC, 21.3, 23.5, 22.1)):
        a = lambda y: lerp(2.5, 2.4, (y-yb)/(yr-yb)); b = lambda y: lerp(3.42, 3.3, (y-yb)/(yr-yb)); ring = lambda y, k=1.0, e=0.0: [(x*k+e*x/a(y), y, zc+q*k+e*q/b(y)) for x, q in oval(a(y), b(y), N, .3)]
        if yb == HC:                                                                                                                                              # the after one's foot swells out aft over her uptakes, and stands on a plain trunk
            sw = lambda t: [(x*(1+.1*t), HC+4.1*(1-t)**1.25, zc+q*(1+.03*t)-(2.5*t if q < 0 else 1.25*t)*min(1, abs(q)/2.6)) for x, q in oval(a(yb), b(yb), N, .3)]; A.loft([sw(1), sw(.85), sw(.65), sw(.45), sw(.25), sw(.1), sw(0)], 'grey', caps=False); A.tube(sw(1), .05, 6, 'grey', closed=True); [A.tube(sw(t), .022, 4, 'grey', closed=True) for t in (.65, .25)]; y00 = HC+4.1
        else: y00 = yb; A.tube(ring(yb+.08, 1.004), .04, 5, 'grey', closed=True)
        lv = [lerp(y00, yr-.2, i/8) for i in range(9)]; A.loft([ring(y) for y in lv], 'grey', caps=False)
        for y in lv[1:-1]: A.tube(ring(y, 1, .004), .018, 4, 'grey', closed=True)
        for j, y in enumerate(lv[:-1]): [A.tube([ring(u, 1, .002)[i] for u in (y+.03, lv[j+1]-.03)], .012, 4, 'grey') for i in range(j % 2*3, N, 6)]
        for y in (lerp(y00, yr, .78), lerp(y00, yr, .7)): A.tube(ring(y, 1, .05), .016, 4, 'rail', closed=True)                                                         # the painters' rails round her
        A.loft([ring(yr-.25), ring(yr-.2, 1, .1), ring(yr-.08, 1, .24), ring(yr+.1, 1, .28), ring(yr+.26, 1, .2), ring(yr+.32, 1, .04), ring(yr+.3, .8)], 'grey', caps=False)                          # the collar, rounded over
        ca, cb, cz = 2.08, 2.92, zc+.1; top = lambda q: lerp(ta, tf, (q+cb)/(2*cb)); O = oval(ca, cb, N, .22); f = lambda k, g, e=0.0: [(x*k, g(q), cz+q*k) for x, q in O]
        A.loft([f(1.03, lambda q: yr+.25), f(1.01, lambda q: yr+.4), f(.985, lambda q: lerp(yr+.4, top(q), .6)), f(.97, top)], 'grey', caps=False); A.loft([f(.97, top), f(.975, lambda q: top(q)+.03), f(.935, lambda q: top(q)+.02), f(.92, lambda q: top(q)-.55), f(.91, lambda q: yr+.3)], 'black', caps=False); A.prism([(x*.915, cz+q*.915) for x, q in O], yr+.28, yr+.3, 'black', bottom=False); A.tube(f(.97, top), .05, 5, 'grey', closed=True); [A.tube(f(.985, lambda q, t=t: lerp(yr+.4, top(q), t)), .018, 4, 'grey', closed=True) for t in (.5,)]
        hub = (0, top(0)+.06, cz); [A.tube([(hub[0], hub[1], hub[2]), (x*.96, top(q)+.05, cz+q*.96)], .035, 4, 'grey') for x, q in O[::4]]; A.lathe([(.16, -.06), (.16, .05), (0, .07)], *hub, 'y', 14, 'grey'); A.tube([(x*.55, top(q*.55)+.04, cz+q*.55) for x, q in O], .022, 4, 'grey', closed=True)
        for s in (1, -1):                                                                                                                                                  # what stands on the collar; ladders up the throat and the side; slim pipes up her fore face
            for i in (4, 12, 23): p = ring(yr, 1, -.12)[i if s > 0 else (N//2-i) % N]; A.cyl(.14, .42, p[0], yr+.52, p[2], 'y', 14, .03, 'dark'); A.cyl(.1, .2, p[0]+s*.1, yr+.58, p[2], 'x', 12, .01, 'dark')
            p = ring(lerp(y00, yr, .5), 1, .0)
        i0 = max(range(N), key=lambda i: O[i][1]); fx = [(x, z) for x, _, z in ring(yr-.5)]
        for s in (1, -1):
            for d, r_ in ((2, .07), (3, .05)):
                i = (i0+s*d) % N; A.tube([ring(y, 1, r_+.05)[i] for y in (y00+.1, lerp(y00, yr, .5), yr-.35)], r_, 7, 'grey'); [A.box(r_*2+.08, .05, r_*2+.1, *ring(lerp(y00, yr, t), 1, r_*.6)[i], .01, 'grey') for t in (.15, .4, .65, .88)]
        if yb == FA:                                                                                                                                                       # two horns of brass and the little stand under them
            for s in (1, -1):
                for d, yy in ((1.0, yr-1.3), (4.6, yr-1.6)): p = ring(yy, 1, .1)[int(i0+s*d) % N]; A.lathe([(.05, 0), (.05, .55), (.08, .6), (.15, .82), (.17, .84), (.12, .78), (0, .6)], p[0], yy-.3, p[2], 'y', 14, 'brass'); A.box(.1, .1, .2, p[0]*.98, yy-.2, p[2]-.05, .01, 'grey')
            y = yr-3.3; A.prism([(-1.0, zc+3.2), (1.0, zc+3.2), (1.0, zc+4.6), (-1.0, zc+4.6)], y-.08, y, 'dark'); [A.rod((q*.7, y-.05, zc+4.5), (q*.5, y-1.3, zc+3.62), .04, 5, 'grey') for q in (-1, 1)]; lines_on(A, [(1.0, zc+3.4), (1.0, zc+4.6), (-1.0, zc+4.6), (-1.0, zc+3.4)], y, h=.95, wires=2, every=.9)


# ---- the lookouts' bridge off the back of her fore funnel, on four legs ------------------------------------------------------------------------------------------
LB = smooth([(1.9, -13.55), (3.1, -13.35), (3.55, -12.6), (3.4, -11.4), (3.15, -10.4), (3.35, -9.0), (3.95, -7.6), (4.2, -6.4), (4.1, -5.4)], 3)
def lamp_bridge(out):
    A = P('Lamp_Bridge'); out.append(A); v = 18.3; fillet(A, mirror(LB+[(2.35, -5.3), (2.5, -7.4), (1.3, -8.2)]), v, .12)
    for s in (1, -1): scr(A, side(LB, s), v-.1, v+1.22, 1.5); scr(A, side([(4.1, -5.4), (2.3, -5.3)], s), v-.1, v+1.25, .9)
    lines_on(A, [(-1.9, -13.5), (1.9, -13.5)], v, h=1.1, wires=3, every=1.0)
    L = lambda s, z: ((s*3.35, v-.1, -6.1), (s*3.45, FA, -5.9)) if z else ((s*2.75, v-.1, -12.3), (s*3.0, HC, -12.3))
    for s in (1, -1):
        a, b = L(s, 1); A.beam(a, b, .42, .5, 'grey'); A.box(.75, .1, .8, s*3.45, FA+.05, -5.9, .02, 'grey'); c, d = L(s, 0); A.beam(c, d, .34, .4, 'grey'); A.box(.75, .1, .8, s*3.0, HC+.05, -12.3, .02, 'grey')
        m = (s*3.05, 15.55, -9.2); [A.beam(p, m, .14, .2, 'grey') for p in ((a[0], 17.8, -6.4), (b[0], 13.5, -6.2), (c[0], 17.8, -12.1), (s*2.9, 13.3, -12.1))]; A.box(.06, .8, .8, m[0], m[1], m[2], .01, 'grey')
        for x, z, k in ((3.5, -6.5, 1.5), (3.2, -8.3, 1.9), (2.5, -10.6, 1.6), (2.9, -12.4, 2.2), (1.4, -12.8, 2.9)): glasses(A, s*x, v, z, s*k)
        A.locker(s*1.0, v, -9.1, .8, .8, .5, 0, 'grey'); A.beam((s*2.4, v-.25, -6.1), (s*2.4, v-.25, -12.6), .12, .26, 'grey'); voicepipes(A, s*1.5, v, -10.4, s*1.2, 3, 1.0)
    m = (0, 15.3, -12.3); [A.beam((s*2.75, y, -12.3), m, .14, .18, 'grey') for s in (1, -1) for y in (17.9, 12.6)]; A.box(.8, .8, .06, *m, .01, 'grey'); A.beam((-2.8, v-.25, -12.3), (2.8, v-.25, -12.3), .16, .3, 'grey')
    A.rungs(0, HC+.2, v, -8.3, 'z-', .4, .33, .1) if False else None


# ---- the 90 mm's directors on their round tubs -----------------------------------------------------------------------------------------------------------------------
DX, DZ = 6.7, -11.6
def director90n(p, x, y, z, s):
    """A horseshoe of a house, round outboard and square inboard, flat-roofed; the rangefinder's box stands out of it ahead and abaft."""
    R = 1.85; o = [(.2+R*math.cos(a), R*math.sin(a)*1.0) for a in [lerp(-pi/2, pi/2, i/16) for i in range(17)]]+[(-1.75, 1.8), (-1.95, 1.65), (-1.95, -1.65), (-1.75, -1.8)]; q = side([(a, b) for a, b in o], s); q = [(x+a, z+b) for a, b in q]; r = lambda k: [(x+(a-x)*k, z+(b-z)*k) for a, b in q]
    p.lathe([(1.25, y-.45), (1.75, y-.1), (1.8, y)], x, 0, z, 'y', 40, 'grey'); p.loft([[(a, y, b) for a, b in r(.97)], [(a, y+.1, b) for a, b in q], [(a, y+1.72, b) for a, b in q], [(a, y+1.9, b) for a, b in r(.97)], [(a, y+2.08, b) for a, b in r(.6)], [(a, y+2.14, b) for a, b in r(.05)]], 'grey'); [p.tube([(a, v, b) for a, b in r(1.002)], .026, 5, 'grey', closed=True) for v in (y+.12, y+1.74)]
    for i in (3, 8, 13): a, b = q[i if s > 0 else -1-i]; p.push(T(a, 0, b) @ RY(math.atan2(a-x, b-z))); p.cube(.05, 1.6, .016, 0, y+.9, .004, 'grey'); p.pop()
    for d in (1, -1):
        zz = z+d*2.45-.15; p.box(1.15, .95, 1.5, x-s*(1.05 if d > 0 else .5), y+1.28, zz, .04, 'grey'); p.box(1.25, .06, 1.58, x-s*(1.05 if d > 0 else .5), y+1.77, zz, .02, 'grey'); xe = x-s*(1.05 if d > 0 else .5)+s*.585; p.cube(.03, .5, .42, xe, y+1.3, zz+d*.25, 'black'); p.tube([(xe, y+1.04, zz+d*.25-.24), (xe, y+1.04, zz+d*.25+.24), (xe, y+1.56, zz+d*.25+.24), (xe, y+1.56, zz+d*.25-.24)], .03, 4, 'grey', closed=True)
    for a, b, rr, h in ((.1, .2, .46, .14), (.9, -.9, .2, .34), (-.3, 1.3, .2, .34), (1.1, .9, .18, .3), (-.9, -1.2, .18, .3), (.0, -1.0, .36, .1)): p.lathe([(rr, 0), (rr, h*.8), (rr*.7, h), (0, h)], x+s*a, y+1.98, z+b, 'y', 18, 'grey')
    with p.at(T(x+s*(.2+R*math.cos(.9)), y+1.3, z+R*math.sin(.9)) @ RY(s*(pi/2-.9))): p.box(.3, .4, .12, 0, 0, .03, .03, 'grey'); p.cube(.17, .24, .03, 0, 0, .1, 'glass')
    with p.at(T(x+s*(.2+R*math.cos(-.9)), y+.14, z+R*math.sin(-.9)) @ RY(s*(pi/2+.9))): p.door(0, 0, 0, 'z+', .6, 1.45)
def directors(out):
    A = P('Directors'); out.append(A)
    for s in (1, -1):
        x = s*DX; A.lathe([(2.15, HC-.02), (2.15, FD-.3), (2.5, FD-.12)], x, 0, DZ, 'y', 52, 'grey'); A.ring(2.16, .035, x, HC+.05, DZ, 'y', 52, 5, 'grey'); [psh(A, T(x, 0, DZ) @ RY(2*pi*k/18)) or A.cube(.07, FD-HC-.5, .04, 0, (FD+HC)/2-.1, 2.16, 'grey') or A.pop() for k in range(18)]
        o = circ(3.02, x, DZ, 52); A.prism(o, FD-.14, FD, 'grey', top=False); A.prism(o, FD, FD+.001, 'deck', bottom=False); c = [(x+s*a, z) for a, z in [(3.0*math.sin(t), DZ+3.0*math.cos(t)) for t in [lerp(3.35, -.95, i/40) for i in range(41)]]]; c = c if s > 0 else c[::-1]; c_ = [c[k] for k in range(len(c))]; cut = [i for i in range(41)]; scr(A, c, FD-.15, FD+1.1, 1.5); d = [(x+s*a, z) for a, z in [(2.92*math.sin(t), DZ+2.92*math.cos(t)) for t in [lerp(-.95, -2.93, i/14) for i in range(15)]]]; lines_on(A, d if s > 0 else d[::-1], FD, h=1.0, wires=3, every=1.1)
        A.lathe([(1.45, FD), (1.3, FD+.08), (1.26, FD+.2), (1.26, 15.0), (1.36, 15.04), (1.36, 15.24), (1.26, 15.28), (1.26, 16.2)], s*6.6, 0, -10.2, 'y', 44, 'grey'); [psh(A, T(s*6.6, 0, -10.2) @ RY(2*pi*k/16)) or A.cube(.22, .16, .03, 0, 15.14, 1.365, 'dark') or A.pop() for k in range(16)]; director90n(A, s*6.8, 16.5, -10.15, s)
        A.lathe([(.8, -.02), (.8, .05), (0, .05)], s*7.3, FD-.02, -13.3, 'y', 28, 'grey'); ready_box(A, s*5.2, FD, -12.6, .9, .7, .45, s*1.2)
        n_ = 30; c2 = circ(2.1, s*6.85, -10.6, n_)[3:-6]; A.prism([(s*6.85, -10.6)]+[q for q in c2], 15.86, 15.92, 'grey') if False else None


# ---- her after tower: a column with a broader waist, a round house corbelled out over it, the lamps on its roof and wings, the thick post over all ---------------------
AZ = -31.6
def after_tower(out):
    B = P('After_Tower'); out.append(B); B.crease = 28; n = 56
    B.lathe([(2.05, HC-.02), (1.95, HC+.12), (1.95, 13.25), (2.22, 13.3), (2.22, 15.75), (2.5, 15.95), (3.0, 16.3), (3.27, 16.8), (3.35, 17.3), (3.35, 18.88), (0, 18.88)], 0, 0, AZ, 'y', n, 'grey'); [B.ring(r+.01, .028, 0, y, AZ, 'y', n, 5, 'grey') for r, y in ((1.96, HC+.1), (2.22, 13.36), (2.23, 15.7), (3.35, 17.3), (3.35, 18.8), (1.95, 11.9))]
    for k in range(10):
        with B.at(T(0, 0, AZ) @ RY(2*pi*(k+.5)/10)): B.cube(.05, 1.2, .016, 0, 17.9, 3.352, 'grey'); B.cube(.05, 2.3, .016, 0, 14.5, 2.222, 'grey')
    for s in (1, -1):
        for a, y, r in ((.5, 18.05, 3.35), (1.3, 18.05, 3.35), (2.2, 18.05, 3.35)): B.push(T(0, 0, AZ) @ RY(s*a)); slit(B, 0, y, r, 0, .5, .2); B.pop()
        for a, y, r in ((.9, 15.2, 2.22), (2.0, 14.6, 2.22), (1.4, 11.9, 1.95)): B.push(T(0, 0, AZ) @ RY(s*a)); B.port(0, y, r, 'z+', .15); B.pop()
        with B.at(T(0, 0, AZ) @ RY(s*1.9)): B.door(0, HC+.1+.95*0, 1.95, 'z+', .66, 1.6)
        with B.at(T(0, 0, AZ) @ RY(s*.55)): B.box(.5, 2.9, .34, 0, HC+1.55, 2.0, .04, 'grey'); B.cube(.4, .04, .02, 0, HC+1.6, 2.18, 'dark')
    # the roof, its wings out to either side with a lamp on each inside a canvas dodger, the after end square to the director
    v = 19.0; w = smooth([(1.9, AZ-3.4), (3.0, AZ-2.4), (3.5, AZ-1.2), (4.3, AZ+.35), (5.1, AZ+.9), (5.3, AZ+1.7), (4.95, AZ+2.5), (4.1, AZ+2.85), (3.1, AZ+2.6), (1.7, AZ+3.3)], 3); fillet(B, mirror([(1.0, AZ-3.7)]+w+[(.8, AZ+3.5)]), v, .12); i0, i1 = next(i for i, q in enumerate(w) if q[1] > AZ+.2), next(i for i, q in enumerate(w) if q[0] < 4.0 and q[1] > AZ+2)
    for s in (1, -1):
        q = outset(side(w[i0:i1+1], s), .012, False); B.wall(q, v-.1, v+1.1, .035, mat='canvas'); B.tube([(x, v+1.1, z) for x, z in q], .042, 5, 'canvas'); B.tube([(x, v-.1, z) for x, z in q], .05, 5, 'grey'); lines_on(B, side(w[i1:], s), v, h=1.0, wires=2, every=.9); lines_on(B, side(w[:i0+1], s), v, h=1.0, wires=2, every=.9); [B.locker(s*x, v, z, .5, .8, .4, s*a, 'grey') for x, z, a in ((2.9, AZ+2.2, .4), (1.5, AZ+2.9, .2))]
        for x, z in ((4.7, AZ+.3), (4.9, AZ+1.8)): bracket(B, (s*3.2, z), (s*x, z), v-.1, .9, .05)
        glasses(B, s*3.1, v, AZ-1.3, s*1.8); whip9(B, s*5.4, v-.05, AZ+1.0, 2.0) if False else None
    # the upper step with the two great lamps, round the mast
    u = 19.95; o = egg(3.25, AZ-.95, 1.7, 1.5, 40); B.prism(o, u-.9, u, 'grey', top=False, bottom=False); B.prism(o, u-.1, u, 'grey', top=False); B.prism(o, u, u+.001, 'deck', bottom=False); edge_(B, o, u-.02, .04); q = [(x*.98, u, AZ-.9+(z-AZ+.9)*.97) for x, z in o]; stanchions(B, q[24:]+q[:1], h=.95, wires=2, every=1.0); stanchions(B, q[:22], h=.95, wires=2, every=1.0) if False else None
    for s in (1, -1): B.lathe([(.7, 0), (.7, .04)], s*2.1, u, AZ-.9, 'y', 30, 'grey')
    # the post: lamps and aerial boxes on brackets, the trussed yard, the box on its head; the topmast and the gaff
    z = AZ-.8; pole(B, (0, u, z), (0, 25.1, z), lambda y: .56 if y < 21 else .5); B.lathe([(.85, 0), (.7, .1), (.58, .3)], 0, u, z, 'y', 30, 'grey'); B.rungs(0, u+.4, 25.0, z+.52, 'z+', .36, .33, .1)
    B.box(1.9, .5, 1.0, 0, 25.58, z, .08, 'grey'); B.box(1.5, .2, .8, 0, 25.9, z, .06, 'grey'); B.lathe([(.5, 24.7), (.8, 25.3), (.8, 25.35)], 0, 0, z, 'y', 24, 'grey')
    for s in (1, -1):
        [B.tube([(s*.45, 25.2, z+e), (s*3.1, 25.3, z+e*.3)], .045, 6, 'grey') for e in (-.3, .3)]; B.rod((s*.5, 24.5, z), (s*2.2, 25.24, z), .035, 5, 'grey'); [B.lathe([(.05, 0), (.1, .08), (.1, .3), (0, .36)], s*x, 25.34, z, 'y', 10, 'grey') for x in (1.5, 2.3, 3.0)]; [B.beam((s*x, 25.3, z-.28), (s*x, 25.3, z+.28), .12, .08, 'grey') for x in (1.5, 2.3, 3.0)]
        B.box(.16, 1.1, .5, s*.98, 23.3, z+.1, .03, 'grey'); B.cube(.03, .9, .36, s*1.07, 23.3, z+.1, 'dark'); [B.rod((s*.48, 23.3+e, z), (s*.95, 23.3+e, z+.1), .04, 5, 'grey') for e in (-.4, .4)]
        B.tube([(s*.45, 22.6, z+.1), (s*1.3, 22.4, z+.25)], .05, 6, 'grey'); B.cyl(.27, .22, s*1.45, 22.4, z+.28, 'x', 20, .03, 'grey'); B.ring(.29, .035, s*1.57, 22.4, z+.28, 'x', 20, 5, 'dark')
    B.tube([(0, 25.3, z+.3), (0, 25.35, z+3.0)], .05, 6, 'grey'); B.rod((0, 24.4, z+.4), (0, 25.3, z+2.2), .035, 5, 'grey')
    pole(B, (0, 25.9, z-.2), (0, 35.5, z+.6), lambda y: lerp(.15, .06, (y-25.9)/9.6)); t_ = lambda y: lerp(z-.2, z+.6, (y-25.9)/9.6); yard_on(B, 31.3, t_(31.3), 2.9, .055, drops=(.45, .85)); B.tube([(.3, 25.9, z), (.3, 28.4, z+.1)], .045, 6, 'grey'); B.tube([(0, 26.0, z-.45), (0, 28.75, AZ-6.4)], .06, 7, 'grey'); B.lathe([(.06, 0), (.15, .1), (.15, .28), (.08, .4), (0, .42)], 0, 35.45, z+.6, 'y', 12, 'dark')
    # the director on its own corbel abaft the house, pointing astern
    zz = AZ-3.1; B.lathe([(0, 15.6), (.5, 15.9), (1.0, 16.7), (1.1, 17.3), (1.1, 19.25), (1.25, 19.35), (1.25, 19.5), (0, 19.5)], 0, 0, zz, 'y', 40, 'grey'); [B.ring(1.11, .026, 0, y, zz, 'y', 40, 4, 'grey') for y in (17.4, 19.1)]; None
    with B.at(T(0, 19.5, zz) @ RY(pi)):
        c = [(1.2*math.sin(a), 1.2*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]]; top = lambda b: 2.0-.62*max(0, (b+.2)/1.4); B.loft([[(a, 0, b) for a, b in c], [(a, top(b)-.08, b) for a, b in c], [(a*.95, top(b), b*.95) for a, b in c], [(a*.03, top(0)+.05, b*.03) for a, b in c]], 'grey'); [B.ring(1.21, .024, 0, y, 0, 'y', 40, 4, 'grey') for y in (.06, .8)]
        for q in (-1, 1): B.push(T(0, .95, .3) @ RY(q*1.15)); B.lathe([(.34, .8), (.34, 1.42), (.3, 1.5), (0, 1.54)], ax='z', seg=26, mat='grey'); B.ring(.35, .028, 0, 0, 1.34, 'z', 26, 5, 'dark'); B.pop(); B.push(T(q*.34, 1.72, .62) @ RX(-.35)); B.cube(.13, .5, .04, 0, 0, .0, 'black'); B.pop()
        B.push(T(0, 1.72, .62) @ RX(-.35)); B.cyl(.11, .05, 0, 0, .02, 'z', 14, .006, 'black'); B.pop()


# ---- her boats, the post abaft them and the boom laid along between -------------------------------------------------------------------------------------------------------------
def barge(p, x, y, z, L=12.9, B=3.1, H=1.75, yaw=0.0):
    """A white-topped steam barge's hull with a long cabin: eight scuttles a side, a screened wheel before it, a well aft."""
    n, m = 26, 8; half = lambda t: B/2*(1-.97*max(0, t)**2.7)*(1-.24*max(0, -t)**2.5); sh = lambda t: H*(1+.3*max(0, t)**2+.1*max(0, -t)**2)
    def at(t, u): a = half(t); k = max(0, t); return max(.03, a*math.sin(pi/2*min(1, 1.15*u))**lerp(.62, 1.25, k)), lerp(.3*k**6, sh(t), u**1.25), t*L/2-.05*L*(1-u)*k
    T_ = [-1+2*i/n for i in range(n+1)]; w = m+1; R = [[at(t, j/m) for j in range(w)] for t in T_]
    with p.at(T(x, y, z) @ RY(yaw)):
        for lo, hi, mt in ((0, 4, 'dark'), (4, m, 'grey')):
            for sg in (1, -1): p.add([(sg*a, b, c) for r in R for a, b, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if sg > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(lo, hi)], mt)
        s = R[0]; p.add(list(s)+[(-a, b, c) for a, b, c in s], [(j+1, j, w+j, w+j+1) for j in range(m)], 'grey'); p.add([(sg*r[-1][0], r[-1][1]-.04, r[-1][2]) for r in R for sg in (1, -1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'wood')
        for sg in (1, -1): p.tube([(sg*(r[-1][0]+.02), r[-1][1], r[-1][2]) for r in R], .06, 6, 'wood'); p.tube([(sg*(at(t, .84)[0]+.03), *at(t, .84)[1:]) for t in T_], .045, 5, 'grey')
        p.tube([(-R[0][-1][0], R[0][-1][1], R[0][-1][2]), (R[0][-1][0], R[0][-1][1], R[0][-1][2])], .06, 6, 'wood')
        zt = lambda t: t*L/2; c = [(half(-.52)*.72, zt(-.52)), (half(-.2)*.74, zt(-.2)), (half(.2)*.72, zt(.2)), (half(.3)*.7, zt(.3))]; y1 = H+.82; p.prism(mirror(c), H-.05, y1, 'grey', top=False); p.prism(mirror([(a+.05, b) for a, b in c]), y1, lambda a, b: y1+.06+.05*math.cos(a*1.4), 'grey', bottom=False); p.tube([(a*1.0+(.05 if a > 0 else -.05), y1, b) for a, b in mirror(c)], .03, 5, 'grey', closed=True)
        for sg in (1, -1):
            for t in (-.46, -.32, -.18, -.04, .1): p.push(T(sg*(half(t)*.735+.02), H+.4, zt(t)) @ RY(sg*pi/2)); p.cyl(.2, .05, 0, 0, 0, 'z', 18, .006, 'brass'); p.cyl(.15, .03, 0, 0, .035, 'z', 16, .004, 'glass'); p.pop()
            p.beam((sg*half(.36)*.6, H, zt(.34)), (sg*half(.36)*.6, H+1.0, zt(.33)), .1, .5, 'wood'); p.tube([(sg*half(t)*.9, sh(t)+.3, zt(t)) for t in (.9, .78, .66, .5)], .018, 4, 'rail'); [p.rod((sg*half(t)*.9, sh(t), zt(t)), (sg*half(t)*.9, sh(t)+.3, zt(t)), .016, 4, 'rail') for t in (.9, .7, .5)]; [p.beam((sg*half(t)*.85, sh(t)-.1, zt(t)), (sg*half(t)*.85, sh(t)+.85, zt(t)), .04, .04, 'grey') for t in (-.6, -.78, -.94)]; p.tube([(sg*half(t)*.85, sh(t)+.85, zt(t)) for t in (-.6, -.78, -.94)], .022, 4, 'rail')
            for t in (-.3, .05): p.cyl(.16, .05, sg*half(t)*.4, y1+.16, zt(t), 'y', 14, .01, 'brass')
        h = [(half(.42)*.66, zt(.42)), (half(.56)*.64, zt(.56)), (half(.64)*.42, zt(.64))]; p.prism(mirror(h), H-.02, H+.66, 'grey', top=False); p.prism(mirror(h), H+.66, lambda a, b: H+.7+.05*math.cos(a*2), 'grey', bottom=False); [p.cyl(.15, .03, q*half(.5)*.66, H+.36, zt(.5), 'x', 16, .004, 'glass') for q in (-1, 1)]; o = [(half(.38)*.66, zt(.3)), (half(.42)*.66, zt(.42))]; p.wall(whole(o)[:], H+.6, H+1.12, .04, mat='dark'); p.cyl(.22, .05, 0, H+.8, zt(.36), 'z', 18, .01, 'wood'); p.beam((0, H-.05, zt(.36)+.12), (0, H+.95, zt(.36)+.04), .16, .12, 'wood')
        q = [(half(-.56)*.66, zt(-.56)), (half(-.92)*.62, zt(-.92))]; p.prism(mirror(q)[::-1], H-.3, H-.28, 'lino', bottom=False); p.prism(mirror(q)[::-1], H-.28, H+.02, 'lino', top=False, bottom=False); p.beam((0, .0, zt(-.85)), (0, .0, zt(.8)), .1, .14, 'dark'); p.beam((0, .1, zt(-1.01)), (0, H*.85, zt(-1.02)), .05, .36, 'dark')
def cutter(p, x, y, z, L=9.9, B=2.75, H=1.25, yaw=0.0):
    """Her admiral's fast boat: a low flared hull with a flat counter, a varnished cabin all windows, an open well."""
    n, m = 22, 5; half = lambda t: B/2*(1-max(0, t)**2.3*.985)*(1-.08*max(0, -t)); sh = lambda t: H*(1+.16*max(0, t)**1.5)
    R = [[(max(.03, half(t)*lerp(lerp(.72, .1, max(0, t)), 1, (j/m)**.6)) if j else .03, lerp(.32*max(0, t)**4, sh(t), j/m), t*L/2-.06*L*(1-j/m)*max(0, t)) for j in range(m+1)] for t in [-1+2*i/n for i in range(n+1)]]; w = m+1
    with p.at(T(x, y, z) @ RY(yaw)):
        for sg in (1, -1): p.add([(sg*a, b, c) for r in R for a, b, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if sg > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(m)], 'blue'); p.tube([(sg*r[-1][0], r[-1][1], r[-1][2]) for r in R], .045, 5, 'grey'); p.tube([(sg*(r[-2][0]+.015), r[-2][1], r[-2][2]) for r in R], .03, 4, 'grey')
        s = R[0]; p.add(list(s)+[(-a, b, c) for a, b, c in s], [(j+1, j, w+j, w+j+1) for j in range(m)], 'blue'); p.add([(sg*r[-1][0], r[-1][1]-.02, r[-1][2]) for r in R for sg in (1, -1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'blue')
        z0, z1 = -.26*L/2, .3*L/2; a0, a1 = half(-.26)*.74, half(.3)*.72; y0, y1 = H-.02, H+.92; o = [(a0, z0), (a1, z1)]; t_ = [(a0*.9, z0), (a1*.84, z1-.4)]; bot, top = mirror(o), mirror(t_); p.loft([[(a, y0, b) for a, b in bot], [(a, y1, b) for a, b in top]], 'wood'); p.prism([(a*1.05, b+(.08 if b > 0 else -.06)) for a, b in top], y1, y1+.07, 'blue'); p.ring(.3, .05, 0, y1+.12, (z0+z1)/2-.1, 'y', 22, 6, 'red')
        for sg in (1, -1):
            for k in range(4): zz = lerp(z0+.25, z1-.7, (k+.5)/4); q = .55; f = lerp(a0, a1, (zz-z0)/(z1-z0)); g = lerp(a0*.9, a1*.84, (zz-z0)/(z1-z0)); p.push(T(sg*(lerp(f, g, q)+.02), lerp(y0, y1, q), zz) @ RZ(sg*math.atan2(f-g, y1-y0))); p.cube(.03, .5, .62, 0, 0, 0, 'glass'); p.pop()
        for k in range(3): p.push(T((k-1)*a1*.58, lerp(y0, y1, .55), z1-.2) @ RX(-.4)); p.cube(a1*.5, .5, .03, 0, 0, .05, 'glass'); p.pop()
        e = [(half(-.3)*.76, -.28*L/2), (half(-.86)*.74, -.86*L/2)]; p.prism(mirror(e)[::-1], H-.28, H-.26, 'wood', bottom=False); p.prism(mirror(e)[::-1], H-.26, H+.05, 'wood', top=False, bottom=False); p.tube([(-half(-.5)*.72, H, -.5*L/2), (-half(-.5)*.72, H+.75, -.56*L/2), (half(-.5)*.72, H+.75, -.56*L/2), (half(-.5)*.72, H, -.5*L/2)], .03, 5, 'rail')
        [p.cyl(.07, .12, q*half(t)*.6, sh(t)+.05, t*L/2, 'y', 10, .01, 'brass') for t in (.45, .6, .78) for q in (-1, 1)]
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        cradle(A, s*2.35, HC+.94, -42.6, 11.4, .5); barge(A, s*2.3, HC+1.4, -42.85)
        x, z = 5.75, -21.4; cutter(A, s*x, HC+1.05, z); [A.beam((s*(x-1.2), HC, z+e), (s*(x-1.2), HC+1.2, z+e), .1, .12, 'grey') or A.beam((s*(x+.75), HC, z+e), (s*(x+.75), HC+1.2, z+e), .1, .12, 'grey') or A.beam((s*(x-1.3), HC+.62, z+e), (s*(x+.85), HC+.62, z+e), .12, .18, 'grey') or A.beam((s*(x-1.25), HC+1.2, z+e), (s*(x-.3), HC+1.02, z+e), .12, .14, 'grey') or A.beam((s*(x+.8), HC+1.2, z+e), (s*(x+.3), HC+1.02, z+e), .12, .14, 'grey') for e in (-3.0, .2, 2.9)]; [A.beam((s*(x+q), HC+.1, z-3.2), (s*(x+q), HC+.1, z+3.1), .1, .12, 'grey') for q in (-1.2, .75)]
        trestle(A, s*2.6, HC, -25.0, 0, 2.0, 1.2) if False else None
        # the smaller booms along the edge of the roof
        A.cyl(.17, 11.0, s*3.5, HC+.62, -20.4, 'z', 14, .03, 'grey') if False else None
    z = -47.6; A.box(1.3, .5, 1.3, 0, HC+1.2, z, .06, 'grey'); A.lathe([(.5, 0), (.44, .2), (.42, 5.2), (.5, 5.3), (.5, 5.5), (0, 5.55)], 0, HC+1.3, z, 'y', 32, 'grey'); [A.ring(.43, .026, 0, HC+y, z, 'y', 26, 5, 'grey') for y in (2.6, 4.2, 5.6)]; A.rungs(0, HC+1.9, 16.5, z-.42, 'z-', .36, .33, .12)
    A.tube([(0, 14.05, z+.4), (0, 14.25, -33.9)], .3, 14, 'canvas'); [A.ring(.315, .025, 0, lerp(14.06, 14.24, k/14), lerp(z+.8, -34.2, k/14), 'z', 14, 4, 'grey') for k in range(15)]; A.box(.5, .7, .5, 0, 13.95, z+.45, .05, 'grey'); [A.beam((q*.5, HC+.95, -36.2), (q*.16, 13.95, -36.2), .08, .1, 'grey') for q in (-1, 1)]; A.cyl(.26, .2, 0, 14.25, -33.8, 'x', 18, .02, 'dark'); [A.rod((q*.2, 16.7, z), (q*.1, 14.5, -34.2), .016, 4, 'rail') for q in (-1, 1)]


# ---- the crane at her stern: a stout post, its long open jib laid nearly level along her starboard quarter -------------------------------------------------------------------------
def stern_crane(out):
    A = P('Stern_Crane'); out.append(A); x0, z0 = 0.0, -117.9; v = U(x0, z0); A.lathe([(1.2, v-.1), (1.2, v+.04), (.98, v+.07), (.98, v+.2), (.8, v+.5), (.74, v+2.6), (.86, v+2.7), (.86, v+3.0), (1.05, v+3.15), (1.05, v+3.5), (0, v+3.5)], x0, 0, z0, 'y', 34, 'grey'); A.bolts(16, 1.08, x0, v+.04, z0, r=.028)
    a, b = Vector((-.5, v+3.9, z0+.7)), Vector((-9.9, 9.1, -102.2)); d = (b-a); u = d.normalized(); w_ = Vector((0, 1, 0)); w_ = (w_-u*w_.dot(u)).normalized(); s_ = u.cross(w_); n = 22; kt = .76; K = lambda t: lerp(.5, .3, t); c = lambda t, i: a+d*t+s_*(K(t)*(1 if i in (0, 1) else -1))+w_*(K(t)*(1 if i in (0, 3) else -1))
    A.box(1.7, .9, 1.3, x0-.1, v+3.75, z0+.1, .1, 'grey', RY(-math.atan2(u.x, u.z)*-1)); A.cyl(.45, .5, x0+.5, v+4.3, z0-.7, 'x', 26, .03, 'grey'); A.ring(.46, .04, x0+.77, v+4.3, z0-.7, 'x', 26, 5, 'grey')
    for i in range(4): A.tube([tuple(c(t*kt/n, i)) for t in range(n+1)], .05, 6, 'grey')
    for k in range(n):
        for i in range(4): j = (i+1) % 4; t0, t1 = k*kt/n, (k+1)*kt/n; A.rod(tuple(c(t0, i if (k+i) % 2 else j)), tuple(c(t1, j if (k+i) % 2 else i)), .024, 4, 'grey'); A.rod(tuple(c(t0, i)), tuple(c(t0, j)), .022, 4, 'grey')
    q0, q1 = [c(kt, i) for i in range(4)], [c(1, i) for i in range(4)]; A.add([tuple(q) for q in q0+q1], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0), (4, 5, 6, 7)], 'grey'); A.cyl(.38, .5, b.x, b.y, b.z, 'x', 24, .03, 'grey'); [A.rod((x0+e*.1, v+4.7, z0-.7), tuple(b+w_*.4+s_*e*.1), .016, 4, 'rail') for e in (-1, 1)]; A.lathe([(.42, 0), (.3, -.12), (.14, -.2), (.14, -.75), (0, -.8)], b.x, b.y-.5, b.z, 'y', 18, 'grey'); A.rod((b.x, b.y-.1, b.z), (b.x, b.y-.6, b.z), .14, 10, 'grey')
    p = a+d*.58; f = U(p.x*.9, p.z); [A.rod((p.x+e, f, p.z+g), (p.x+e*.2, p.y-.45, p.z+g*.2), .035, 5, 'grey') for e in (-.5, .5) for g in (-.5, .5)]; A.box(.9, .1, .5, p.x, p.y-.46, p.z, .02, 'grey')                                                          # the crutch it lies in


# ---- what lies about her decks ------------------------------------------------------------------------------------------------------------------------------------------------------
def frame_(A, x, y, z, w, l, h, top=.55):
    """One of the open stands on her quarterdeck the aeroplanes' gear is kept on: four legs, crossed stays, a railed tray."""
    c = [(x+a*w/2, z+b*l/2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; [A.beam((a, y, b), (a, y+h, b), .1, .1, 'grey') or A.box(.24, .04, .24, a, y+.02, b, .01, 'grey') for a, b in c]
    for i in range(4): (a, b), (e, f) = c[i], c[(i+1) % 4]; A.beam((a, y+h, b), (e, y+h, f), .09, .1, 'grey'); A.rod((a, y+.1, b), (e, y+h-.1, f), .03, 5, 'grey'); A.rod((a, y+h-.1, b), (e, y+.1, f), .03, 5, 'grey') if i % 2 else None
    if top: [A.rod((a, y+h, b), (a, y+h+top, b), .03, 5, 'grey') for a, b in c]; A.tube([(a, y+h+top, b) for a, b in c], .03, 5, 'grey', closed=True); [A.beam((x-w/2, y+h+.03, z+lerp(-l/2, l/2, k/5)), (x+w/2, y+h+.03, z+lerp(-l/2, l/2, k/5)), .06, .05, 'grey') for k in range(6)]
def gangway(A, pts, y, yaw=None):                                                                                                                                     # an accommodation ladder stowed on its edge along the rail
    (x0, z0), (x1, z1) = pts; l = math.dist(*pts); w = math.atan2(x1-x0, z1-z0)
    with A.at(T((x0+x1)/2, y, (z0+z1)/2) @ RY(w)): [A.beam((0, q, -l/2), (0, q, l/2), .07, .12, 'wood') for q in (.15, 1.0)]; [A.beam((0, .15, -l/2+.15+k*.28), (0, 1.0, -l/2+.15+k*.28), .1, .045, 'wood') for k in range(int((l-.2)/.28))]; A.cube(.05, .8, l*.18, .04, .57, l*.4, 'wood'); [A.beam((-.1, 0, e), (-.1, 1.05, e), .06, .06, 'grey') for e in (-l*.42, 0, l*.42)]
def buoy(A, x, y, z, yaw): A.push(T(x, y+.75, z) @ RY(yaw)); A.ring(.33, .075, 0, 0, 0, 'z', 24, 7, 'red'); [psh(A, RZ(pi/4+pi/2*k)) or A.box(.12, .17, .17, .33, 0, 0, .02, 'white') or A.pop() for k in range(4)]; A.pop(); A.rod((x, y, z), (x, y+1.1, z), .025, 5, 'rail')
def litter(out, MU, MQ, ME):
    """The boats' crutches, smoke floats and boxes on her weather deck; the rails, stands, reels and ladders on her quarterdeck."""
    A = P('Loose_Gear'); out.append(A)
    for s in (1, -1):
        for x, z, a in ((12.7, -23.4, .1), (10.5, -25.0, .2), (13.1, -27.3, 0), (10.1, -28.2, .2), (13.0, -31.1, 0), (13.0, -35.5, 0), (13.0, -39.6, 0), (12.9, -43.1, .1)): trestle(A, s*x, MU(x, z), z, s*a, 2.2, 1.05)
        for x, z in ((9.3, -25.9), (9.7, -30.1), (12.0, -30.0), (10.5, -31.3), (10.9, -32.5), (8.8, -41.1), (8.6, -62.6), (13.0, -4.4)): drum_(A, s*x, MU(x, z), z)
        A.box(1.7, .22, 1.1, s*7.6, MU(7.6, -34.4)+.12, -34.4, .03, 'grey'); A.box(1.0, 1.0, 1.0, s*9.5, MU(9.5, 14.0)+.5, 14.0, .04, 'grey'); A.box(1.06, .1, 1.06, s*9.5, MU(9.5, 14.0)+1.02, 14.0, .03, 'grey')
        gangway(A, [(s*(ME(33)-.55), 29.0), (s*(ME(36)-.55), 39.0)], MU(13, 34)); gangway(A, [(s*(ME(-91)-.5), -91.6), (s*(ME(-82)-.5), -82.2)], MQ(11, -87))
        for z in (-72.5, -79.6, -94.2, -104.6, -9.6, 24.0): x = ME(z)-.3; buoy(A, s*x, (MU if z > -66 else MQ)(x, z), z, s*(pi/2-.05))
        q = MQ(3, -70); reel(A, s*5.3, q, -70.0, .6, 1.5, s*.2); reel(A, s*3.4, q, -70.0, .6, 1.5, 0)
    f = lambda x, z: MQ(x, z)
    for x0, z0, x1, z1 in ((-.75, -70.9, -.75, -90.2), (.72, -70.9, .72, -89.0)): A.tube([(lerp(x0, x1, k/14), f(0, lerp(z0, z1, k/14))+.12, lerp(z0, z1, k/14)) for k in range(15)], .09, 7, 'grey'); [A.box(.3, .1, .2, lerp(x0, x1, (k+.5)/14), f(0, lerp(z0, z1, (k+.5)/14))+.05, lerp(z0, z1, (k+.5)/14), .02, 'grey') for k in range(14)]                            # the wagons' rails along her deck
    for x, z, w, l, h in ((1.2, -82.0, 2.2, 1.9, 2.0), (-5.6, -89.1, 1.8, 2.4, 2.0), (6.2, -89.6, 2.0, 2.3, 1.9)): frame_(A, x, f(x, z), z, w, l, h, .5)
    for x, z in ((3.7, -81.4), (-3.5, -81.2), (-2.8, -88.0)): A.lathe([(.85, -.03), (.85, .06), (.6, .14), (.42, .45), (.45, .8), (.64, 1.0), (.64, 1.2), (.5, 1.28), (0, 1.3)], x, f(x, z), z, 'y', 30, 'dark'); [psh(A, T(x, f(x, z), z) @ RY(2*pi*k/10)) or A.beam((0, .15, .58), (0, 1.0, .56), .05, .1, 'dark') or A.pop() for k in range(10)]
